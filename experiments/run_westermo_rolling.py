"""Chronological, session-based Westermo TCP evaluation."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
import time
from typing import Iterable

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.run_exp01 import evaluate_sequence  # noqa: E402
from src.baselines import (  # noqa: E402
    cost_unaware_nsga2,
    fault_potential_greedy,
    random_prioritization,
    setup_greedy,
)
from src.cost_model import total_makespan  # noqa: E402
from src.cost_nsga2 import run_cost_aware_nsga2  # noqa: E402
from src.setup_mapping import (  # noqa: E402
    calibrated_setup_costs,
    westermo_components,
)
from src.westermo_pipeline import (  # noqa: E402
    cfg_signature,
    deduplicate_valid_session,
    derive_sys_profile,
)


SOURCE = ROOT / "data/raw/westermo-test-results-dataset/data/test-results.csv"
OUTPUT = ROOT / "results/westermo_rolling"
RAW_COLUMNS = (
    "jid", "system", "sessiontype", "rel", "sstarted", "oid", "tid",
    "path", "parameters", "result", "ostarted", "oduration",
)
ACTIONABLE_RESULTS = (0, 1)


def load_westermo(path: str | Path = SOURCE) -> pd.DataFrame:
    """Load the fields needed for session evaluation and prior-history features."""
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
    frame["completed_at"] = frame["ostarted"] + pd.to_timedelta(
        frame["oduration"], unit="s"
    )
    if frame[list(RAW_COLUMNS)].isna().any().any():
        raise ValueError("Westermo source has missing values in required columns")
    if not set(frame["result"].unique()).issubset({0, 1, 2, 3}):
        raise ValueError("Westermo source contains unsupported result codes")
    if frame["oid"].duplicated().any():
        raise ValueError("Westermo outcome IDs must be unique")
    return frame


def select_target_sessions(
    frame: pd.DataFrame,
    sessions_per_system: int = 5,
    min_test_instances: int = 50,
) -> pd.DataFrame:
    """Select evenly spaced eligible nightly sessions per rig.

    Eligibility requires a preceding completed, actionable nightly execution on
    the same rig and release, so every target has a training-history fallback.
    """
    if sessions_per_system < 1:
        raise ValueError("sessions_per_system must be positive")
    if min_test_instances < 1:
        raise ValueError("min_test_instances must be positive")

    recent_start = frame["sstarted"].max() - pd.Timedelta(days=365)
    nightly = frame[
        frame["sessiontype"].eq("N")
        & frame["rel"].eq("M")
        & frame["sstarted"].ge(recent_start)
    ]
    session_table = (
        nightly.groupby(["jid", "system"], as_index=False)
        .agg(
            session_start=("sstarted", "min"),
            rel=("rel", "first"),
            test_instances=("oid", "count"),
        )
    )
    session_table = session_table[
        session_table["test_instances"] >= min_test_instances
    ].copy()

    historical = nightly[nightly["result"].isin(ACTIONABLE_RESULTS)]
    first_history = historical.groupby(["system", "rel"])["completed_at"].min()
    session_table["first_prior_completion"] = [
        first_history.get((system, rel), pd.NaT)
        for system, rel in zip(session_table["system"], session_table["rel"])
    ]
    session_table = session_table[
        session_table["first_prior_completion"].notna()
        & (session_table["first_prior_completion"] < session_table["session_start"])
    ]

    selected: list[pd.DataFrame] = []
    for _, rig_sessions in session_table.groupby("system", sort=True):
        ordered = rig_sessions.sort_values(
            ["session_start", "jid"], kind="stable"
        ).reset_index(drop=True)
        count = min(sessions_per_system, len(ordered))
        positions = np.rint(np.linspace(0, len(ordered) - 1, count)).astype(int)
        chosen = ordered.iloc[positions].copy()
        chosen["sample_position"] = positions
        chosen["eligible_sessions_on_rig"] = len(ordered)
        selected.append(chosen)

    if not selected:
        raise ValueError(
            "no eligible nightly sessions; lower min_test_instances or "
            "sessions_per_system"
        )
    result = pd.concat(selected, ignore_index=True)
    return result.sort_values(
        ["session_start", "system", "jid"], kind="stable"
    ).reset_index(drop=True)


def _aggregate_history(prior: pd.DataFrame, keys: list[str]) -> dict[tuple, dict]:
    grouped = prior.groupby(keys, dropna=False).agg(
        observations=("result", "size"),
        failures=("result", "sum"),
        median_runtime=("oduration", "median"),
    )
    return {
        tuple(index) if isinstance(index, tuple) else (index,): row
        for index, row in grouped.iterrows()
    }


def estimate_prior_features(
    target: pd.DataFrame,
    prior: pd.DataFrame,
) -> tuple[
    dict[str, float],
    dict[str, float],
    dict[str, int],
    dict[str, str],
    float,
]:
    """Estimate fault risk and duration using only supplied earlier outcomes.

    Fallback order is exact (rig, release, test, parameters), then the same test
    on that rig/release, then the rig/release-wide history.
    """
    prior = prior[
        prior["sessiontype"].eq("N")
        & prior["rel"].eq("M")
        & prior["result"].isin(ACTIONABLE_RESULTS)
    ]
    if prior.empty:
        raise ValueError("prior history must contain actionable nightly outcomes")
    target_systems = set(target["system"].astype(str))
    target_releases = set(target["rel"].astype(str))
    if len(target_systems) != 1 or len(target_releases) != 1:
        raise ValueError("target must contain one rig and one software release")
    if set(prior["system"].astype(str)) != target_systems:
        raise ValueError("prior history must match the target rig")
    if set(prior["rel"].astype(str)) != target_releases:
        raise ValueError("prior history must match the target software release")
    if prior["completed_at"].ge(target["sstarted"].min()).any():
        raise ValueError("prior history contains outcomes not completed before target")

    exact_history = _aggregate_history(
        prior, ["system", "rel", "tid", "parameters"]
    )
    test_history = _aggregate_history(prior, ["system", "rel", "tid"])
    rig_history = _aggregate_history(prior, ["system", "rel"])

    predictions: dict[str, float] = {}
    runtime_predictions: dict[str, float] = {}
    observations: dict[str, int] = {}
    history_levels: dict[str, str] = {}
    for row in target.itertuples(index=False):
        instance_id = str(row.oid)
        rig_key = (str(row.system), str(row.rel))
        test_key = (*rig_key, str(row.tid))
        exact_key = (*test_key, str(row.parameters))

        source = exact_history.get(exact_key)
        history_level = "exact"
        if source is None:
            source = test_history.get(test_key)
            history_level = "test"
        if source is None:
            source = rig_history.get(rig_key)
            history_level = "rig"
        if source is None:
            raise ValueError(
                f"no same-rig/release prior history for target {instance_id}"
            )
        predictions[instance_id] = float(source["failures"]) / int(
            source["observations"]
        )
        runtime_predictions[instance_id] = float(source["median_runtime"])
        observations[instance_id] = int(source["observations"])
        history_levels[instance_id] = history_level

    rig_key = (str(target.iloc[0]["system"]), str(target.iloc[0]["rel"]))
    setup_baseline = rig_history.get(rig_key)
    if setup_baseline is None:
        raise ValueError("no same-rig/release prior history for setup baseline")
    return (
        predictions,
        runtime_predictions,
        observations,
        history_levels,
        float(setup_baseline["median_runtime"]),
    )


def prior_history_for_session(
    frame: pd.DataFrame,
    system: str,
    rel: str,
    session_start: pd.Timestamp,
) -> pd.DataFrame:
    """Return only same-rig/release nightly outcomes completed before a target."""
    mask = (
        frame["sessiontype"].eq("N")
        & frame["rel"].eq("M")
        & frame["result"].isin(ACTIONABLE_RESULTS)
        & frame["system"].eq(system)
        & frame["rel"].eq(rel)
        & frame["completed_at"].lt(session_start)
    )
    return frame.loc[mask].copy()


def _component_mapping(target: pd.DataFrame) -> dict[str, frozenset[str]]:
    return {
        str(row.oid): westermo_components(
            str(row.system), str(row.path), str(row.parameters)
        )
        for row in target.itertuples(index=False)
    }


def run_target_session(
    target: pd.DataFrame,
    prior: pd.DataFrame,
    suite_name: str,
    regime: str,
    seeds: Iterable[int],
    pop_size: int,
    n_generations: int,
) -> list[dict]:
    """Prioritize one recorded session from past-only estimates and score outcomes."""
    target, _dedupe_counts = deduplicate_valid_session(
        target, key="parameters"
    )
    target = target.sort_values(["ostarted", "oid"], kind="stable").copy()
    if target.empty:
        raise ValueError("target session must not be empty")
    (
        predicted_faults,
        predicted_runtimes,
        history_counts,
        history_levels,
        setup_baseline,
    ) = estimate_prior_features(target, prior)

    test_ids = target["oid"].astype(str).tolist()
    components = _component_mapping(target)
    observed_faults = {
        str(row.oid): float(int(row.result) == 1)
        for row in target.itertuples(index=False)
    }
    observed_runtimes = {
        str(row.oid): float(row.oduration)
        for row in target.itertuples(index=False)
    }
    setup_costs = calibrated_setup_costs(
        test_ids,
        components,
        predicted_runtimes,
        test_ids,
        regime,
    )
    regime_cost = float(max(setup_costs.values())) if setup_costs else 0.0
    initial_order = test_ids
    predicted_baseline_makespan = total_makespan(
        initial_order, components, setup_costs, predicted_runtimes
    )
    baseline_makespan = total_makespan(
        initial_order, components, setup_costs, observed_runtimes
    )
    history_observations = int(
        prior[
            prior["sessiontype"].eq("N")
            & prior["result"].isin(ACTIONABLE_RESULTS)
        ].shape[0]
    )
    exact_history_instances = sum(
        level == "exact" for level in history_levels.values()
    )
    test_history_fallbacks = sum(
        level == "test" for level in history_levels.values()
    )
    rig_history_fallbacks = sum(
        level == "rig" for level in history_levels.values()
    )
    target_failures = int(target["result"].eq(1).sum())
    result_rows: list[dict] = []

    def add(
        algorithm: str,
        seed: int | None,
        sequence: list[str],
        candidate: int = 0,
        runtime_seconds: float | None = None,
    ) -> None:
        metrics = evaluate_sequence(
            sequence,
            observed_faults,
            components,
            setup_costs,
            observed_runtimes,
            baseline_makespan,
        )
        predicted_metrics = evaluate_sequence(
            sequence,
            predicted_faults,
            components,
            setup_costs,
            predicted_runtimes,
            predicted_baseline_makespan,
        )
        result_rows.append({
            "suite": suite_name,
            "algorithm": algorithm,
            "seed": "" if seed is None else seed,
            "candidate": candidate,
            "n_tests": len(test_ids),
            "target_failures": target_failures,
            "unoptimized_makespan": baseline_makespan,
            "predicted_unoptimized_makespan": predicted_baseline_makespan,
            "normalized_makespan": metrics["makespan"] / baseline_makespan,
            "predicted_normalized_makespan": (
                predicted_metrics["makespan"] / predicted_baseline_makespan
                if predicted_baseline_makespan
                else 0.0
            ),
            "setup_regime": regime,
            "setup_seconds_per_component": regime_cost,
            "algorithm_runtime_seconds": runtime_seconds,
            "optimizer_pop_size": (
                pop_size if algorithm.endswith("nsga2") else ""
            ),
            "optimizer_generations": (
                n_generations if algorithm.endswith("nsga2") else ""
            ),
            "crossover": "ox" if algorithm.endswith("nsga2") else "",
            "mutation": "inversion" if algorithm.endswith("nsga2") else "",
            "crossover_probability": (
                0.9 if algorithm.endswith("nsga2") else ""
            ),
            "mutation_probability": (
                1.0 / len(test_ids) if algorithm.endswith("nsga2") else ""
            ),
            "history_observations": history_observations,
            "mean_test_history_observations": float(
                np.mean(list(history_counts.values()))
            ),
            "exact_history_instances": exact_history_instances,
            "test_history_fallbacks": test_history_fallbacks,
            "rig_history_fallbacks": rig_history_fallbacks,
            **metrics,
            **{
                f"predicted_{name}": value
                for name, value in predicted_metrics.items()
            },
        })

    add("unoptimized", None, initial_order, runtime_seconds=0.0)
    started = time.perf_counter()
    fault_sequence = fault_potential_greedy(test_ids, predicted_faults)
    add(
        "fault-greedy",
        None,
        fault_sequence,
        runtime_seconds=time.perf_counter() - started,
    )
    started = time.perf_counter()
    setup_sequence = setup_greedy(
        test_ids,
        components,
        setup_costs,
        predicted_runtimes,
        predicted_faults,
    )
    add(
        "setup-greedy",
        None,
        setup_sequence,
        runtime_seconds=time.perf_counter() - started,
    )

    for seed in seeds:
        started = time.perf_counter()
        random_sequence = random_prioritization(test_ids, seed=seed)
        add(
            "random",
            seed,
            random_sequence,
            runtime_seconds=time.perf_counter() - started,
        )
        started = time.perf_counter()
        unaware = cost_unaware_nsga2(
            test_ids,
            predicted_faults,
            runtimes=predicted_runtimes,
            test_components=components,
            setup_costs=setup_costs,
            pop_size=pop_size,
            n_generations=n_generations,
            seed=seed,
        )
        unaware_runtime = time.perf_counter() - started
        for candidate, sequence in enumerate(unaware):
            add(
                "cost-unaware-nsga2",
                seed,
                sequence,
                candidate,
                unaware_runtime,
            )
        aware = run_cost_aware_nsga2(
            test_ids,
            predicted_faults,
            components,
            setup_costs,
            runtimes=predicted_runtimes,
            pop_size=pop_size,
            n_generations=n_generations,
            seed=seed,
            heuristic_seeding=[
                "unoptimized",
                "setup-greedy",
                "fault-greedy",
            ],
        )
        for candidate, solution in enumerate(aware.pareto_solutions):
            add(
                "cost-aware-nsga2",
                seed,
                solution.sequence,
                candidate,
                aware.runtime_seconds,
            )
    return result_rows


def write_outputs(
    rows: list[dict],
    manifest: pd.DataFrame,
    output_dir: Path,
    sessions_per_system: int,
    min_test_instances: int,
    seeds: list[int],
    pop_size: int,
    n_generations: int,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    frame = pd.DataFrame(rows)
    frame.to_csv(output_dir / "exp01_raw_results.csv", index=False)
    manifest.to_csv(output_dir / "target_sessions.csv", index=False)
    summary = frame.groupby(
        ["setup_regime", "algorithm"], as_index=False
    ).agg(
        n_sessions=("suite", "nunique"),
        mean_normalized_makespan=("normalized_makespan", "mean"),
        median_normalized_makespan=("normalized_makespan", "median"),
        mean_apfdc=("apfdc", "mean"),
        mean_recall_25=("recall_25", "mean"),
        mean_recall_50=("recall_50", "mean"),
        mean_recall_75=("recall_75", "mean"),
    )
    summary.to_csv(output_dir / "exp01_summary.csv", index=False)
    session_coverage = (
        frame[frame["algorithm"].eq("unoptimized")]
        .assign(
            session_id=lambda values: values["suite"].str.rsplit("-", n=1).str[0]
        )
        .drop_duplicates("session_id")
    )
    instance_total = int(manifest["test_instances"].sum())
    instance_sizes = manifest["test_instances"]
    denominator = max(1, int(session_coverage["n_tests"].sum()))
    exact_history_share = (
        session_coverage["exact_history_instances"].sum() / denominator
    )
    test_fallback_share = (
        session_coverage["test_history_fallbacks"].sum() / denominator
    )
    rig_fallback_share = (
        session_coverage["rig_history_fallbacks"].sum() / denominator
    )
    failing_count = int(manifest["target_failures"].sum())
    invalid_count = int(manifest["invalid_outcomes"].sum())
    unmappable_count = int(manifest["unmappable_outcomes"].sum())
    passing_count = instance_total - failing_count - invalid_count - unmappable_count
    lines = [
        "# EXP-01: Westermo Chronological Session Evaluation",
        "",
        "## Protocol",
        "",
        "- Evaluation unit: one nightly `(jid, system)` session; each `oid` is",
        "  one schedulable outcome instance, preserving parameterized repeats.",
        "- Target sessions are evenly spaced in chronological order per rig from",
        "  sessions with at least {min_tests} outcomes and prior same-rig/release",
        "  nightly history. The sample selects {samples} sessions per rig where",
        "  available; targets are listed in `target_sessions.csv`.",
        "- Sessions are drawn from the final 365-day evaluation window and from",
        "  `sessiontype='N'` + `rel='M'` only.",
        "- Prior ranking inputs use completed actionable nightly outcomes strictly",
        "  before the target session start, restricted to the same rig and release.",
        "- Failure risk and duration use exact `(tid, parameters)` history, then",
        "  same-test history, then rig/release history. Target outcomes never enter",
        "  these estimates.",
        "- Current-session ordering is the recorded `ostarted` order. The",
        "  prioritized suite keeps each test/configuration's final valid (`0` or",
        "  `1`) run. `result == 1` is a detected failing test; result `2` and `3`",
        "  rows are excluded from the prioritized sequence and counted in the manifest.",
        "- Component memberships are rebuilt per outcome from that session's",
        "  `path`, `system`, and `parameters`. Setup costs are calibrated to the",
        "  DEC-11 0.2x/1.0x/5.0x ratio using prior-history predicted runtimes and",
        "  recorded order; target runtimes/verdicts do not enter setup or",
        "  candidate scores. DEC-11 final-valid-run deduplication still uses",
        "  target result codes to define the retrospectively evaluated instances.",
        "- Each Pareto candidate's predicted metrics are computed from prior-only",
        "  fault/runtime estimates. EXP-02 selects candidates by those estimates",
        "  and reports their realized target-session metrics.",
        "- Seeds: {seeds}; NSGA-II population: {pop}; generations: {gens}.",
        "- Both NSGA-II variants use OX crossover (p=0.9), inversion mutation",
        "  (p=1/N), and record per-run algorithm runtime in the raw CSV.",
        "- This sampled rolling-origin run supplements rather than overwrites the",
        "  existing pooled-test-ID Westermo baseline.",
        "",
        "## Sample coverage",
        "",
        f"- {manifest['session_id'].nunique()} sessions across "
        f"{manifest['system'].nunique()} rigs; "
        f"{instance_total:,} outcome instances "
        f"({int(instance_sizes.min())}-{int(instance_sizes.max())} per session).",
        f"- Target verdicts: {passing_count:,} passing, {failing_count:,} failing, "
        f"{invalid_count:,} invalid, and {unmappable_count:,} unmappable outcomes.",
        f"- Prior-history level for target instances: {exact_history_share:.1%} "
        f"exact configuration, {test_fallback_share:.1%} same-test fallback, "
        f"{rig_fallback_share:.1%} rig/release fallback.",
        "",
        "## Results",
        "",
        "| Regime | Algorithm | Sessions | Mean normalized makespan | Median normalized makespan | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in summary.to_dict("records"):
        lines.append(
            "| {setup_regime} | {algorithm} | {n_sessions} | "
            "{mean_normalized_makespan:.4f} | "
            "{median_normalized_makespan:.4f} | {mean_apfdc:.4f} | "
            "{mean_recall_25:.4f} | {mean_recall_50:.4f} | "
            "{mean_recall_75:.4f} |".format(**row)
        )
    lines.extend([
        "",
        "## Interpretation limits",
        "",
        "- This is a deterministic chronological sample, not a census of all",
        "  nightly sessions. Do not generalize its means to all Westermo runs",
        "  without expanding the target-session sample.",
        "- `result == 1` denotes a failing test execution, not a distinct fault",
        "  identity. APFDc and Recall therefore describe failing-test detection.",
        "- Per-component setup times are modeled sensitivity values, not measured",
        "  Westermo setup durations.",
        "- Anonymized `path` tokens are configuration proxies; their real",
        "  protocol/component identities cannot be recovered.",
        "- The EXP-01 summary means pool all returned Pareto candidates. EXP-02",
        "  selects a candidate per seed and metric using its corresponding",
        "  prior-estimate score; these separate objective choices are not a",
        "  single combined operational utility rule.",
        "- Result `2` and `3` outcomes are excluded from the prioritized unique-test",
        "  sequence by the DEC-11 filter; the reported invalid/unmappable counts",
        "  describe raw target-session rows, not scored test instances.",
        "- The DEC-11 final-valid-run filter uses target result codes to define",
        "  test instances. This is a retrospective benchmark curation rule, not",
        "  a deployable pre-execution test-suite selection mechanism.",
        "",
    ])
    report = "\n".join(lines).format(
        min_tests=min_test_instances,
        samples=sessions_per_system,
        seeds=", ".join(str(seed) for seed in seeds),
        pop=pop_size,
        gens=n_generations,
    )
    (output_dir / "exp01_report.md").write_text(report, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sessions-per-system", type=int, default=5)
    parser.add_argument("--min-test-instances", type=int, default=50)
    parser.add_argument("--seeds", type=int, default=10)
    parser.add_argument("--seed-start", type=int, default=42)
    parser.add_argument("--pop-size", type=int, default=20)
    parser.add_argument("--generations", type=int, default=20)
    parser.add_argument("--output-dir", default=str(OUTPUT))
    args = parser.parse_args()
    if args.seeds < 1:
        raise ValueError("seeds must be positive")
    if args.pop_size < 2:
        raise ValueError("pop-size must be at least 2")
    if args.generations < 1:
        raise ValueError("generations must be positive")

    frame = load_westermo()
    sys_profiles = derive_sys_profile(
        frame[
            frame["sessiontype"].eq("N")
            & frame["rel"].eq("M")
        ]
    )
    targets = select_target_sessions(
        frame, args.sessions_per_system, args.min_test_instances
    )
    seeds = list(range(args.seed_start, args.seed_start + args.seeds))
    output_rows: list[dict] = []
    manifest_rows: list[dict] = []
    for target_meta in targets.itertuples(index=False):
        target_mask = (
            frame["jid"].eq(target_meta.jid)
            & frame["system"].eq(target_meta.system)
            & frame["sessiontype"].eq("N")
            & frame["rel"].eq("M")
        )
        target = frame.loc[target_mask].copy()
        target_start = target_meta.session_start
        prior = prior_history_for_session(
            frame,
            str(target_meta.system),
            str(target_meta.rel),
            target_start,
        )
        session_id = f"westermo-{target_meta.system}-jid{target_meta.jid}"
        unique_target, dedupe_counts = deduplicate_valid_session(
            target, key="parameters"
        )
        cfg_signatures = sorted({
            cfg_signature(str(row.path), str(row.parameters))
            for row in unique_target.itertuples(index=False)
        })
        profile = sys_profiles.get(str(target_meta.system), {})
        manifest_rows.append({
            "session_id": session_id,
            "jid": target_meta.jid,
            "system": target_meta.system,
            "rel": target_meta.rel,
            "session_start": target_start,
            "test_instances": len(target),
            "target_failures": int(target["result"].eq(1).sum()),
            "invalid_outcomes": int(target["result"].eq(2).sum()),
            "unmappable_outcomes": int(target["result"].eq(3).sum()),
            "prior_actionable_outcomes": len(prior),
            "eligible_sessions_on_rig": target_meta.eligible_sessions_on_rig,
            "sample_position": target_meta.sample_position,
            "valid_outcomes": int(dedupe_counts.iloc[0]["valid_outcomes"]),
            "unique_tid_parameters": int(dedupe_counts.iloc[0]["unique_tests"]),
            "result_3_profiles": int(profile.get("unmappable_count", 0)),
            "cfg_signature_count": len(cfg_signatures),
        })
        for regime in ("low", "medium", "high"):
            output_rows.extend(run_target_session(
                target=target,
                prior=prior,
                suite_name=f"{session_id}-{regime}",
                regime=regime,
                seeds=seeds,
                pop_size=args.pop_size,
                n_generations=args.generations,
            ))

    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    write_outputs(
        output_rows,
        pd.DataFrame(manifest_rows),
        output_dir,
        args.sessions_per_system,
        args.min_test_instances,
        seeds,
        args.pop_size,
        args.generations,
    )
    print(
        f"Westermo rolling evaluation wrote {len(output_rows)} result rows "
        f"for {len(manifest_rows)} sessions to {output_dir}"
    )


if __name__ == "__main__":
    main()
