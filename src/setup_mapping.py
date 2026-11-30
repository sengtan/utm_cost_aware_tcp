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


def format_components(components: Iterable[str]) -> str:
    """Serialize components deterministically for CSV output."""
    return "|".join(sorted(components))
