"""Deterministic setup-component mappings for public TCP benchmarks.

These mappings intentionally augment datasets that contain no native setup-time
fields.  They are experiment instrumentation, not claims of measured hardware
reconfiguration times.
"""

from __future__ import annotations

import re
from typing import Iterable


SETUP_REGIME_FACTORS = {
    "low": 0.25,
    "medium": 1.0,
    "high": 2.0,
}

DEC11_SETUP_TO_EXECUTION_RATIOS = {
    "low": 0.2,
    "medium": 1.0,
    "high": 5.0,
}

_WESTERMO_WORD = re.compile(r"^word\d+$")


def westermo_components(
    system: str,
    path: str,
    parameters: str,
) -> frozenset[str]:
    """Map a Westermo test to transparent configuration components."""
    words = {
        f"path:{token}"
        for token in str(path).split()
        if _WESTERMO_WORD.fullmatch(token)
    }
    components = set(words)
    components.add(f"rig:{str(system).strip()}")
    if str(parameters).strip():
        components.add(f"parameter:{str(parameters).strip()}")
    return frozenset(sorted(components))


def abb_components(test_name: object, cluster_count: int = 16) -> frozenset[str]:
    """Assign the numeric ABB test name to a deterministic proxy cluster."""
    if cluster_count <= 0:
        raise ValueError("cluster_count must be positive")
    try:
        numeric_name = int(str(test_name).strip())
    except (TypeError, ValueError) as exc:
        raise ValueError("ABB test_name must be numeric") from exc
    return frozenset({f"abb_proxy_cluster:{numeric_name % cluster_count}"})


def setup_time(
    baseline_duration: float,
    regime: str,
) -> float:
    """Scale one component setup time by a median-duration-based regime."""
    if regime not in SETUP_REGIME_FACTORS:
        raise ValueError(f"unknown setup regime: {regime}")
    if baseline_duration < 0:
        raise ValueError("baseline_duration must be non-negative")
    return float(baseline_duration) * SETUP_REGIME_FACTORS[regime]


def setup_times(
    baseline_duration: float,
) -> dict[str, float]:
    """Return low, medium, and high setup times for a baseline duration."""
    return {
        regime: setup_time(baseline_duration, regime)
        for regime in SETUP_REGIME_FACTORS
    }


def calibrated_setup_costs(
    test_ids: Iterable[str],
    components: dict[str, frozenset[str]],
    runtimes: dict[str, float],
    sequence: Iterable[str],
    regime: str,
) -> dict[str, float]:
    """Calibrate equal per-component costs to a suite-level switch/execution ratio.

    The DEC-11 ratios are normalized across the recorded sequence: total
    sequence-dependent setup cost divided by total execution/runtime cost.
    """
    if regime not in DEC11_SETUP_TO_EXECUTION_RATIOS:
        raise ValueError("unknown setup regime")
    ids = list(test_ids)
    if not ids:
        raise ValueError("test_ids must not be empty")
    execution_cost = sum(float(runtimes[test_id]) for test_id in ids)
    if execution_cost < 0:
        raise ValueError("execution runtimes must be non-negative")

    previous = frozenset()
    switch_units = 0.0
    for test_id in sequence:
        switch_units += len(set(components[test_id]) - previous)
        previous = components[test_id]
    target_ratio = DEC11_SETUP_TO_EXECUTION_RATIOS[regime]
    scale = (
        target_ratio * execution_cost / switch_units
        if switch_units
        else 0.0
    )
    all_components = set().union(*(set(components[test_id]) for test_id in ids))
    return {component: float(scale) for component in all_components}


def format_components(components: Iterable[str]) -> str:
    """Serialize components deterministically for CSV output."""
    return "|".join(sorted(components))
