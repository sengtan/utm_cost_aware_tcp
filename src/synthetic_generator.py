"""Reproducible synthetic testbed suite generator for sensitivity experiments."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable

import numpy as np
import pandas as pd


SETUP_RATIOS = {
    "low": 0.25,
    "medium": 1.0,
    "high": 2.0,
}

SHARING_DENSITIES = {
    "sparse": 0.05,
    "medium": 0.15,
    "dense": 0.35,
}

# Lower concentration creates a more heavily skewed fault-potential distribution.
FAULT_SKEWS = {
    "balanced": 10.0,
    "moderate": 1.0,
    "skewed": 0.15,
}

SUITE_SIZES = (50, 100, 200)


@dataclass(frozen=True)
class SyntheticConfig:
    n_tests: int
    setup_ratio: str
    sharing_density: str
    fault_skew: str
    seed: int = 42

    def __post_init__(self) -> None:
        if self.n_tests not in SUITE_SIZES:
            raise ValueError("n_tests must be one of 50, 100, or 200")
        if self.setup_ratio not in SETUP_RATIOS:
            raise ValueError("unknown setup_ratio")
        if self.sharing_density not in SHARING_DENSITIES:
            raise ValueError("unknown sharing_density")
        if self.fault_skew not in FAULT_SKEWS:
            raise ValueError("unknown fault_skew")
        if self.seed < 0:
            raise ValueError("seed must be non-negative")

    def suite_id(self) -> str:
        return (
            f"N{self.n_tests}_setup-{self.setup_ratio}"
            f"_sharing-{self.sharing_density}_fault-{self.fault_skew}"
            f"_seed{self.seed}"
        )


def format_components(components: Iterable[str]) -> str:
    return "|".join(sorted(components))


def generate_synthetic_suite(config: SyntheticConfig) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate test-level and component-level synthetic suite tables."""
    rng = np.random.default_rng(config.seed)
    n_tests = config.n_tests

    # One component count for sensitivity: 10 components for 50 tests and
    # proportional counts of 20/40 for 100/200 tests.
    n_components = n_tests // 5
    component_ids = [f"component:{index:03d}" for index in range(n_components)]

    median_execution = 100.0
    execution_times = rng.lognormal(mean=np.log(median_execution), sigma=0.35, size=n_tests)
    execution_times = np.round(execution_times, 3)

    membership_probability = SHARING_DENSITIES[config.sharing_density]
    component_sets: list[frozenset[str]] = []
    for test_index in range(n_tests):
        memberships = rng.random(n_components) < membership_probability
        if not memberships.any():
            memberships[test_index % n_components] = True
        component_sets.append(
            frozenset(
                component_id
                for component_id, belongs in zip(component_ids, memberships)
                if belongs
            )
        )

    concentration = FAULT_SKEWS[config.fault_skew]
    fault_potential = rng.dirichlet(
        np.full(n_tests, concentration),
        size=1,
    )[0]
    fault_potential /= fault_potential.sum()

    # Retain continuous fault potential and emit a reproducible binary fault mask.
    fault_mask = (
        rng.binomial(1, np.clip(fault_potential * n_tests * 0.5, 0.0, 0.95))
        if config.fault_skew == "skewed"
        else rng.binomial(1, np.clip(fault_potential * n_tests * 0.25, 0.0, 0.95))
    )
    if not fault_mask.any():
        fault_mask[int(np.argmax(fault_potential))] = 1

    setup_cost = SETUP_RATIOS[config.setup_ratio] * float(np.median(execution_times))
    component_costs = np.round(
        rng.lognormal(
            mean=np.log(setup_cost),
            sigma=0.15,
            size=n_components,
        ),
        3,
    )
    setup_by_component = dict(zip(component_ids, component_costs))

    tests = pd.DataFrame({
        "suite_id": config.suite_id(),
        "test_id": [f"T{index + 1:04d}" for index in range(n_tests)],
        "execution_time": execution_times,
        "fault_potential": np.round(fault_potential, 10),
        "fault_mask": fault_mask.astype(int),
        "component_count": [len(values) for values in component_sets],
        "component_ids": [format_components(values) for values in component_sets],
    })

    components = pd.DataFrame({
        "suite_id": config.suite_id(),
        "component_id": component_ids,
        "setup_time": component_costs,
    })
    return tests, components


def iter_full_factorial(
    *,
    n_tests: Iterable[int] = SUITE_SIZES,
    setup_ratios: Iterable[str] = ("low", "medium", "high"),
    sharing_densities: Iterable[str] = ("sparse", "medium", "dense"),
    fault_skews: Iterable[str] = ("balanced", "moderate", "skewed"),
    seeds: Iterable[int] = (42,),
) -> list[SyntheticConfig]:
    configs: list[SyntheticConfig] = []
    for n_tests_value in n_tests:
        for setup_ratio in setup_ratios:
            for sharing_density in sharing_densities:
                for fault_skew in fault_skews:
                    for seed in seeds:
                        configs.append(SyntheticConfig(
                            n_tests=n_tests_value,
                            setup_ratio=setup_ratio,
                            sharing_density=sharing_density,
                            fault_skew=fault_skew,
                            seed=seed,
                        ))
    return configs


def suite_summary(tests: pd.DataFrame, components: pd.DataFrame) -> dict:
    return {
        "suite_id": tests["suite_id"].iloc[0],
        "test_count": int(len(tests)),
        "component_count": int(len(components)),
        "median_execution_time": float(tests["execution_time"].median()),
        "mean_component_count": float(tests["component_count"].mean()),
        "max_component_count": int(tests["component_count"].max()),
        "fault_potential_sum": float(tests["fault_potential"].sum()),
        "fault_mask_count": int(tests["fault_mask"].sum()),
        "median_component_setup_time": float(
            components["setup_time"].median()
        ),
    }
