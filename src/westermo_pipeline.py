"""DAT-06: session-level Westermo feature and suite preparation pipeline."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

import pandas as pd

from src.setup_mapping import westermo_components


ACTIONABLE_RESULTS = frozenset({0, 1})
RAW_COLUMNS = (
    "jid", "system", "sessiontype", "rel", "sstarted", "oid", "tid",
    "path", "parameters", "result", "ostarted", "oduration",
)
PARAMETER_PREFIX = re.compile(r"^([^0-9\s/_\-]+)")
PATH_TOKEN = re.compile(r"word\d+", re.IGNORECASE)


def load_westermo(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(
        path,
        sep="\t",
        usecols=list(RAW_COLUMNS),
        dtype={
            "jid": str,
            "system": str,
            "sessiontype": str,
            "rel": str,
            "oid": str,
            "tid": str,
            "path": str,
            "parameters": str,
        },
        parse_dates=["sstarted", "ostarted"],
    )
    frame["result"] = pd.to_numeric(frame["result"], errors="raise").astype(int)
    frame["oduration"] = pd.to_numeric(
        frame["oduration"], errors="raise"
    ).astype(float)
    if not set(frame["result"].unique()).issubset({0, 1, 2, 3}):
        raise ValueError("Westermo source contains unsupported result codes")
    if frame["oid"].duplicated().any():
        raise ValueError("Westermo outcome IDs must be unique")
    return frame


def parameter_prefix(parameters: object) -> str:
    value = str(parameters).strip()
    match = PARAMETER_PREFIX.match(value)
    return match.group(1).lower() if match else "unknown"


def cfg_signature(path: object, parameters: object) -> str:
    path_tokens = sorted(set(PATH_TOKEN.findall(str(path).lower())))
    prefix = parameter_prefix(parameters)
    return "|".join(path_tokens + [f"parameter_prefix:{prefix}"])


def derive_sys_profile(frame: pd.DataFrame) -> pd.DataFrame:
    """Derive rig capability constraints from result=3 unmappable executions."""
    unmappable = frame[
        frame["sessiontype"].eq("N")
        & frame["rel"].eq("M")
        & frame["result"].eq(3)
    ].copy()
    if unmappable.empty:
        raise ValueError("no result=3 records available for sys_profile")

    records: list[dict] = []
    for system, group in unmappable.groupby("system", sort=True):
        path_tokens = sorted({
            token
            for value in group["path"].astype(str)
            for token in PATH_TOKEN.findall(value.lower())
        })
        prefixes = sorted({
            parameter_prefix(value)
            for value in group["parameters"].astype(str)
        })
        records.append({
            "system": system,
            "unmappable_observations": int(len(group)),
            "path_tokens": "|".join(path_tokens),
            "parameter_prefixes": "|".join(prefixes),
            "sys_profile": (
                "path:" + "|".join(path_tokens)
                + ";parameter_prefix:" + "|".join(prefixes)
            ),
        })
    return pd.DataFrame(records)


def deduplicate_session(target: pd.DataFrame) -> pd.DataFrame:
    """Keep the final valid run for each (tid, parameters) in a session."""
    target = target[
        target["sessiontype"].eq("N")
        & target["rel"].eq("M")
        & target["result"].isin(ACTIONABLE_RESULTS)
    ].copy()
    target = target.sort_values(["ostarted", "oid"], kind="stable")
    return (
        target.drop_duplicates(
            ["tid", "parameters"],
            keep="last",
        )
        .sort_values(["ostarted", "oid"], kind="stable")
        .reset_index(drop=True)
    )


def select_recent_sessions(
    frame: pd.DataFrame,
    evaluation_window_days: int = 183,
    min_unique_tests: int = 10,
    sessions_per_system: int | None = None,
) -> pd.DataFrame:
    if evaluation_window_days < 1:
        raise ValueError("evaluation_window_days must be positive")
    if min_unique_tests < 1:
        raise ValueError("min_unique_tests must be positive")

    valid = frame[
        frame["sessiontype"].eq("N")
        & frame["rel"].eq("M")
        & frame["result"].isin(ACTIONABLE_RESULTS)
    ].copy()
    valid["completed_at"] = (
        valid["ostarted"]
        + pd.to_timedelta(valid["oduration"], unit="s")
    )
    valid_by_system = {
        system: system_frame
        for system, system_frame in valid.groupby("system", sort=True)
    }
    latest = valid["sstarted"].max()
    cutoff = latest - pd.Timedelta(days=evaluation_window_days)

    records: list[dict] = []
    for (system, jid), group in valid.groupby(["system", "jid"], sort=True):
        session_start = group["sstarted"].min()
        if session_start < cutoff:
            continue
        prior = valid_by_system[system]
        prior = prior[
            prior["completed_at"].lt(session_start)
        ]
        unique_configurations = group[
            ["tid", "parameters"]
        ].drop_duplicates()
        if prior.empty or len(unique_configurations) < min_unique_tests:
            continue
        records.append({
            "system": system,
            "jid": jid,
            "session_start": session_start,
            "unique_tests": int(len(unique_configurations)),
            "prior_observations": int(len(prior)),
        })
    if not records:
        raise ValueError("no eligible recent Westermo sessions")
    result = pd.DataFrame(records).sort_values(
        ["session_start", "system", "jid"], kind="stable"
    ).reset_index(drop=True)
    if sessions_per_system is not None:
        if sessions_per_system < 1:
            raise ValueError("sessions_per_system must be positive")
        selected: list[pd.DataFrame] = []
        for _, rig_sessions in result.groupby("system", sort=True):
            ordered = rig_sessions.reset_index(drop=True)
            count = min(sessions_per_system, len(ordered))
            positions = (
                __import__("numpy").rint(
                    __import__("numpy").linspace(0, len(ordered) - 1, count)
                ).astype(int)
            )
            selected.append(ordered.iloc[positions].copy())
        if not selected:
            return result
        result = pd.concat(selected, ignore_index=True)
    return result.sort_values(
        ["session_start", "system", "jid"], kind="stable"
    ).reset_index(drop=True)


def estimate_prior_features(
    target: pd.DataFrame,
    prior: pd.DataFrame,
) -> tuple[dict[str, float], dict[str, float], dict[str, str]]:
    exact = prior.groupby(["system", "rel", "tid", "parameters"], sort=False).agg(
        failures=("result", "sum"),
        observations=("oid", "count"),
        median_runtime=("oduration", "median"),
    )
    test = prior.groupby(["system", "rel", "tid"], sort=False).agg(
        failures=("result", "sum"),
        observations=("oid", "count"),
        median_runtime=("oduration", "median"),
    )
    rig = prior.groupby(["system", "rel"], sort=False).agg(
        failures=("result", "sum"),
        observations=("oid", "count"),
        median_runtime=("oduration", "median"),
    )

    fault_potential: dict[str, float] = {}
    runtimes: dict[str, float] = {}
    levels: dict[str, str] = {}
    system = str(target["system"].iloc[0])
    rel = str(target["rel"].iloc[0])
    for row in target.itertuples(index=False):
        oid = str(row.oid)
        exact_key = (system, rel, str(row.tid), str(row.parameters))
        test_key = (system, rel, str(row.tid))
        rig_key = (system, rel)
        if exact_key in exact.index:
            source, level = exact.loc[exact_key], "exact"
        elif test_key in test.index:
            source, level = test.loc[test_key], "test"
        elif rig_key in rig.index:
            source, level = rig.loc[rig_key], "rig"
        else:
            raise ValueError(f"no prior history for target outcome {oid}")
        fault_potential[oid] = float(source["failures"]) / float(
            source["observations"]
        )
        runtimes[oid] = float(source["median_runtime"])
        levels[oid] = level
    return fault_potential, runtimes, levels


def normalized_setup_costs(
    sequence: Iterable[str],
    components: dict[str, frozenset[str]],
    runtimes: dict[str, float],
    regime_ratio: float,
) -> dict[str, float]:
    """Set one uniform component-switch cost to reach the suite ratio exactly."""
    if regime_ratio < 0:
        raise ValueError("regime_ratio must be non-negative")
    sequence = list(sequence)
    active: frozenset[str] = frozenset()
    switch_count = 0
    for test_id in sequence:
        switch_count += len(components[test_id] - active)
        active = components[test_id]
    execution_total = sum(float(runtimes[test_id]) for test_id in sequence)
    if switch_count == 0:
        return {component: 0.0 for test_id in sequence for component in components[test_id]}
    component_cost = regime_ratio * execution_total / float(switch_count)
    return {
        component: component_cost
        for test_id in sequence
        for component in components[test_id]
    }


def build_session_suite(
    frame: pd.DataFrame,
    manifest_row: dict,
    regime_ratios: dict[str, float] | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    ratios = regime_ratios or {"low": 0.2, "mid": 1.0, "high": 5.0}
    system = str(manifest_row["system"])
    jid = str(manifest_row["jid"])
    session_start = pd.Timestamp(manifest_row["session_start"])

    group = frame[
        frame["system"].eq(system)
        & frame["jid"].eq(jid)
        & frame["sessiontype"].eq("N")
        & frame["rel"].eq("M")
    ].copy()
    target = deduplicate_session(group)
    if target.empty:
        raise ValueError(f"no valid deduplicated outcomes for {system}/{jid}")

    completed = (
        frame["ostarted"]
        + pd.to_timedelta(frame["oduration"], unit="s")
    )
    prior = frame[
        frame["sessiontype"].eq("N")
        & frame["rel"].eq("M")
        & frame["system"].eq(system)
        & frame["result"].isin(ACTIONABLE_RESULTS)
        & completed.lt(session_start)
    ].copy()
    if prior.empty:
        raise ValueError(f"no prior actionable history for {system}/{jid}")

    fault_potential, runtimes, levels = estimate_prior_features(target, prior)
    suite_rows: list[dict] = []
    for row in target.itertuples(index=False):
        oid = str(row.oid)
        components = westermo_components(
            str(row.system), str(row.path), str(row.parameters)
        )
        suite_rows.append({
            "suite_system": system,
            "suite_jid": jid,
            "oid": oid,
            "tid": str(row.tid),
            "path": str(row.path),
            "parameters": str(row.parameters),
            "cfg_signature": cfg_signature(row.path, row.parameters),
            "components": "|".join(sorted(components)),
            "observed_result": int(row.result),
            "observed_duration": float(row.oduration),
            "prior_fault_potential": fault_potential[oid],
            "prior_runtime": runtimes[oid],
            "history_level": levels[oid],
        })
    suite = pd.DataFrame(suite_rows)
    return suite, target
