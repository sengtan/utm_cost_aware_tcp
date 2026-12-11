"""Westermo DEC-11 session preparation and feature derivation."""

from __future__ import annotations

import re
from collections import defaultdict

import pandas as pd


_WORD_TOKEN = re.compile(r"^word\d+$")
_PARAMETER_PREFIX = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*)")


def prepare_n_main_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """Filter to nightly, main-branch Westermo outcomes."""
    required = {"sessiontype", "rel"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"missing Westermo columns: {sorted(missing)}")
    return frame[
        frame["sessiontype"].eq("N") & frame["rel"].eq("M")
    ].copy()


def deduplicate_valid_session(
    target: pd.DataFrame,
    key: str = "parameters",
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Keep final valid {0,1} run for each test identity.

    The default identity is ``(tid, parameters)``. Set ``key='tid'`` to
    deduplicate by test ID only.
    """
    if key not in {"tid", "parameters"}:
        raise ValueError("key must be 'tid' or 'parameters'")
    if "ostarted" not in target or "tid" not in target:
        raise ValueError("target session requires tid and ostarted")

    raw_counts = target["result"].value_counts(dropna=False).to_dict()
    valid = target[target["result"].isin({0, 1})].copy()
    if valid.empty:
        raise ValueError("session contains no valid result 0 or 1 runs")
    identity = ["tid"] if key == "tid" else ["tid", "parameters"]
    unique = (
        valid.sort_values(
            ["ostarted", "oid"] if "oid" in valid else ["ostarted"],
            kind="stable",
        )
        .drop_duplicates(identity, keep="last")
        .sort_values(["ostarted", "oid"] if "oid" in valid else ["ostarted"], kind="stable")
        .reset_index(drop=True)
    )
    counts = {
        "valid_outcomes": len(valid),
        "unique_tests": len(unique),
        "result_2_outcomes": int(raw_counts.get(2, 0)),
        "result_3_outcomes": int(raw_counts.get(3, 0)),
    }
    return unique, pd.DataFrame([counts])


def derive_sys_profile(frame: pd.DataFrame) -> dict[str, dict[str, object]]:
    """Derive a defensible rig capability summary from result 3 plus prefixes."""
    profiles: dict[str, dict[str, object]] = {}
    for system, rows in frame.groupby("system", sort=True):
        unmappable = rows[rows["result"].eq(3)]
        prefix_counts: defaultdict[str, int] = defaultdict(int)
        for value in unmappable["path"].fillna(""):
            for token in str(value).split():
                if _WORD_TOKEN.fullmatch(token):
                    prefix_counts[f"path:{token[:4]}"] += 1
                elif token:
                    prefix_counts[f"path:{token}"] += 1
        parameter_prefixes: defaultdict[str, int] = defaultdict(int)
        for value in unmappable["parameters"].fillna(""):
            match = _PARAMETER_PREFIX.match(str(value).strip())
            if match:
                parameter_prefixes[f"parameter-prefix:{match.group(1)}"] += 1
        profiles[str(system)] = {
            "unmappable_count": len(unmappable),
            "path_prefix_counts": dict(sorted(prefix_counts.items())),
            "parameter_prefix_counts": dict(sorted(parameter_prefixes.items())),
        }
    return profiles


def cfg_signature(path: object, parameters: object) -> tuple[str, ...]:
    """Create a deterministic functional/configuration signature."""
    words = tuple(sorted({
        f"path:{token}"
        for token in str(path).split()
        if _WORD_TOKEN.fullmatch(token)
    }))
    parameter_tokens = tuple(sorted({
        f"parameter:{token.strip()}"
        for token in str(parameters).split()
        if token.strip()
    }))
    return words + parameter_tokens


def recent_evaluation_sessions(
    frame: pd.DataFrame,
    recent_days: int = 365,
) -> pd.DataFrame:
    """Select sessions in the final 6-12 month evaluation window."""
    nightly = prepare_n_main_frame(frame)
    start = nightly["sstarted"].min()
    end = nightly["sstarted"].max()
    if recent_days < 1:
        raise ValueError("recent_days must be positive")
    recent_start = end - pd.Timedelta(days=recent_days)
    if start >= recent_start:
        recent_start = start
    return nightly[nightly["sstarted"].ge(recent_start) & nightly["sstarted"].le(end)]
