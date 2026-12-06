"""Baseline test prioritizers for cost-aware TCP experiments."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
import random
from typing import Any

from src.cost_model import test_step_cost
from src.metrics import apfdc


@dataclass(frozen=True)
class BaselineResult:
    """A complete prioritized permutation and optional reproducibility metadata."""

    sequence: list[str]
    algorithm: str
    seed: int | None = None


def _test_ids(test_ids: Sequence[str] | int) -> list[str]:
    if isinstance(test_ids, int):
        if test_ids < 0:
            raise ValueError("test count must be non-negative")
        return [f"T{index + 1:04d}" for index in range(test_ids)]
    ids = list(test_ids)
    if len(set(ids)) != len(ids):
        raise ValueError("test_ids must not contain duplicates")
    return ids


def _sequence_or_mapping(
    values: Sequence[float] | Mapping[str, float] | None,
    test_ids: Sequence[str],
    default: float,
) -> dict[str, float]:
    if values is None:
        return {test_id: default for test_id in test_ids}
    if isinstance(values, Mapping):
        missing = set(test_ids).difference(values)
        if missing:
            raise ValueError(f"missing values for tests: {sorted(missing)}")
        return {test_id: float(values[test_id]) for test_id in test_ids}
    if len(values) != len(test_ids):
        raise ValueError("sequence values must have the same length as test_ids")
    return {
        test_id: float(value)
        for test_id, value in zip(test_ids, values)
    }


def _validate_non_negative(values: Mapping[str, float]) -> None:
    for test_id, value in values.items():
        if value < 0:
            raise ValueError(f"value for {test_id} must be non-negative")


def random_prioritization(
    test_ids: Sequence[str] | int,
    seed: int = 42,
) -> list[str]:
    """Return a uniformly shuffled complete permutation."""
    if seed < 0:
        raise ValueError("seed must be non-negative")
    ids = _test_ids(test_ids)
    rng = random.Random(seed)
    rng.shuffle(ids)
    return ids


def random_ordering(
    test_ids: Sequence[str] | int,
    seed: int = 42,
) -> list[str]:
    """Backward-friendly descriptive alias for random prioritization."""
    return random_prioritization(test_ids=test_ids, seed=seed)


def fault_potential_greedy(
    test_ids: Sequence[str],
    fault_potentials: Sequence[float] | Mapping[str, float],
) -> list[str]:
    """Return a complete permutation ordered by descending fault potential."""
    ids = _test_ids(test_ids)
    faults = _sequence_or_mapping(fault_potentials, ids, 0.0)
    _validate_non_negative(faults)
    return sorted(ids, key=lambda test_id: (-faults[test_id], ids.index(test_id)))


def fault_greedy(
    test_ids: Sequence[str],
    fault_potentials: Sequence[float] | Mapping[str, float],
) -> list[str]:
    """Short alias for :func:`fault_potential_greedy`."""
    return fault_potential_greedy(test_ids, fault_potentials)


def setup_greedy(
    test_ids: Sequence[str],
    test_components: Mapping[str, Sequence[str]],
    setup_costs: Mapping[str, float],
    runtimes: Sequence[float] | Mapping[str, float] | None = None,
    fault_potentials: Sequence[float] | Mapping[str, float] | None = None,
) -> list[str]:
    """Return a nearest-setup permutation with deterministic tie-breaking.

    The algorithm greedily selects the remaining test with the minimum next
    component setup cost plus runtime, the same incremental cost used by
    :mod:`src.cost_model`. If incremental costs tie, fault potential is used
    first and original suite position second.
    """
    ids = _test_ids(test_ids)
    missing_components = set(ids).difference(test_components)
    if missing_components:
        raise ValueError(
            f"missing component mappings for tests: {sorted(missing_components)}"
        )

    runtime_map = _sequence_or_mapping(runtimes, ids, 0.0)
    fault_map = _sequence_or_mapping(fault_potentials, ids, 0.0)
    _validate_non_negative(runtime_map)
    _validate_non_negative(fault_map)

    component_map = {
        test_id: frozenset(test_components[test_id])
        for test_id in ids
    }
    unknown_components = set().union(*component_map.values()).difference(setup_costs)
    if unknown_components:
        raise ValueError(
            f"missing setup costs for components: {sorted(unknown_components)}"
        )
    if any(cost < 0 for cost in setup_costs.values()):
        raise ValueError("setup costs must be non-negative")

    remaining = set(ids)
    previous = frozenset()
    sequence: list[str] = []
    while remaining:
        candidates = sorted(
            remaining,
            key=lambda test_id: (
                test_step_cost(
                    test_components=component_map[test_id],
                    runtime=runtime_map[test_id],
                    setup_costs=setup_costs,
                    previous_components=previous,
                ),
                ids.index(test_id),
                -fault_map[test_id],
            ),
        )
        selected = candidates[0]
        sequence.append(selected)
        remaining.remove(selected)
        previous = component_map[selected]
    return sequence


def nearest_setup_greedy(
    test_ids: Sequence[str],
    test_components: Mapping[str, Sequence[str]],
    setup_costs: Mapping[str, float],
    runtimes: Sequence[float] | Mapping[str, float] | None = None,
    fault_potentials: Sequence[float] | Mapping[str, float] | None = None,
) -> list[str]:
    """Descriptive alias for :func:`setup_greedy`."""
    return setup_greedy(
        test_ids,
        test_components,
        setup_costs,
        runtimes,
        fault_potentials,
    )


def _permutation_repair(row: Sequence[int], n_tests: int) -> list[int]:
    """Turn a candidate row into a complete permutation of 0..n_tests-1."""
    repaired: list[int] = []
    seen: set[int] = set()
    for raw_index in row:
        index = int(raw_index)
        if 0 <= index < n_tests and index not in seen:
            repaired.append(index)
            seen.add(index)
    repaired.extend(index for index in range(n_tests) if index not in seen)
    return repaired


def cost_unaware_nsga2(
    test_ids: Sequence[str],
    fault_potentials: Sequence[float] | Mapping[str, float],
    runtimes: Sequence[float] | Mapping[str, float] | None = None,
    test_components: Mapping[str, Sequence[str]] | None = None,
    setup_costs: Mapping[str, float] | None = None,
    fixed_setup_cost: float | None = None,
    pop_size: int = 50,
    n_generations: int = 100,
    seed: int = 42,
    crossover_prob: float = 0.9,
    mutation_prob: float | None = None,
) -> list[list[str]]:
    """Run a standard cost-unaware permutation NSGA-II baseline.

    Under this baseline, component sharing is ignored. Each test pays the
    same fixed setup component (the supplied fixed cost, or its standalone
    component setup sum when mappings are supplied). Objective 1 is full-suite
    fixed cost plus execution time; objective 2 is cost-cognizant APFD using
    fixed step costs, but not sequence-dependent component transitions.
    """
    ids = _test_ids(test_ids)
    n_tests = len(ids)
    if n_tests == 0:
        return []
    if pop_size < 2:
        raise ValueError("pop_size must be at least 2")
    if n_generations < 1:
        raise ValueError("n_generations must be positive")
    if not 0 <= crossover_prob <= 1:
        raise ValueError("crossover_prob must be between 0 and 1")
    if seed < 0:
        raise ValueError("seed must be non-negative")

    runtime_map = _sequence_or_mapping(runtimes, ids, 0.0)
    fault_map = _sequence_or_mapping(fault_potentials, ids, 0.0)
    _validate_non_negative(runtime_map)
    _validate_non_negative(fault_map)

    fixed_setup_map: dict[str, float] = {}
    if fixed_setup_cost is not None:
        if fixed_setup_cost < 0:
            raise ValueError("fixed_setup_cost must be non-negative")
        fixed_setup_map = {test_id: float(fixed_setup_cost) for test_id in ids}
    elif test_components is not None:
        if setup_costs is None:
            raise ValueError("setup_costs required when test_components is supplied")
        if any(cost < 0 for cost in setup_costs.values()):
            raise ValueError("setup costs must be non-negative")
        for test_id in ids:
            if test_id not in test_components:
                raise ValueError(
                    f"missing component mappings for tests: {test_id}"
                )
            unknown = set(test_components[test_id]).difference(setup_costs)
            if unknown:
                raise ValueError(
                    f"missing setup costs for components: {sorted(unknown)}"
                )
            fixed_setup_map[test_id] = float(
                sum(setup_costs[component] for component in test_components[test_id])
            )
    else:
        fixed_setup_map = {test_id: 0.0 for test_id in ids}

    try:
        import numpy as np
        from pymoo.core.problem import Problem
        from pymoo.algorithms.moo.nsga2 import NSGA2
        from pymoo.operators.crossover.ox import OrderCrossover
        from pymoo.operators.mutation.inversion import InversionMutation
        from pymoo.core.repair import Repair
        from pymoo.optimize import minimize
    except ImportError as exc:
        raise RuntimeError(
            "cost_unaware_nsga2 requires the pymoo and numpy dependencies"
        ) from exc

    fixed_step_map = {
        test_id: fixed_setup_map[test_id] + runtime_map[test_id]
        for test_id in ids
    }

    class CostUnawarePermutationProblem(Problem):
        def __init__(self) -> None:
            super().__init__(
                n_var=n_tests,
                n_obj=2,
                n_constr=0,
                xl=0,
                xu=n_tests - 1,
                type_var=int,
            )

        def _evaluate(self, x: Any, out: dict[str, Any], *args: Any, **kwargs: Any) -> None:
            objectives = np.empty((len(x), 2), dtype=float)
            for row_index, row in enumerate(x):
                permutation = _permutation_repair(row, n_tests)
                sequence = [ids[index] for index in permutation]
                fixed_step_costs = [
                    fixed_step_map[test_id] for test_id in sequence
                ]
                fault_values = [fault_map[test_id] for test_id in sequence]
                makespan = sum(fixed_step_costs)
                detected = apfdc(fixed_step_costs, fault_values)
                objectives[row_index] = (makespan, -detected)
            out["F"] = objectives

    actual_mutation_prob = mutation_prob
    if actual_mutation_prob is None:
        actual_mutation_prob = 1.0 / n_tests

    class PermutationRepair(Repair):
        def _do(self, problem: Any, x: Any, **kwargs: Any) -> Any:
            repaired = np.empty_like(x, dtype=int)
            for row_index, row in enumerate(x):
                permutation = _permutation_repair(row, n_tests)
                repaired[row_index] = permutation
            return repaired

    algorithm = NSGA2(
        pop_size=pop_size,
        crossover=OrderCrossover(prob=crossover_prob),
        mutation=InversionMutation(prob=actual_mutation_prob),
        repair=PermutationRepair(),
        eliminate_duplicates=True,
    )
    result = minimize(
        CostUnawarePermutationProblem(),
        algorithm,
        ("n_gen", n_generations),
        seed=seed,
        verbose=False,
    )

    pareto_sequences: list[list[str]] = []
    seen: set[tuple[str, ...]] = set()
    for row in np.atleast_2d(result.X):
        permutation = _permutation_repair(row, n_tests)
        sequence_tuple = tuple(ids[index] for index in permutation)
        if sequence_tuple not in seen:
            seen.add(sequence_tuple)
            pareto_sequences.append(list(sequence_tuple))
    return pareto_sequences


standard_cost_unaware_nsga2 = cost_unaware_nsga2
cost_unaware_nsga_ii = cost_unaware_nsga2
