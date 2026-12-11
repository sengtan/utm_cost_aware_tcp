"""Cost-aware permutation NSGA-II for test case prioritization."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
import time
from typing import Any

from src.cost_model import sequence_step_costs, total_makespan
from src.metrics import apfdc


@dataclass(frozen=True)
class ParetoSolution:
    """One unique Pareto-front permutation and its objective values."""

    sequence: list[str]
    makespan: float
    apfdc: float


@dataclass(frozen=True)
class CostAwareNSGA2Result:
    """Pareto candidates plus reproducibility and runtime metadata."""

    pareto_solutions: list[ParetoSolution]
    runtime_seconds: float
    seed: int
    pop_size: int
    n_generations: int
    crossover: str
    mutation: str
    initial_sequences: list[list[str]] = field(default_factory=list)

    @property
    def sequences(self) -> list[list[str]]:
        return [solution.sequence for solution in self.pareto_solutions]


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
    return {test_id: float(value) for test_id, value in zip(test_ids, values)}


def _validate_non_negative(values: Mapping[str, float]) -> None:
    if any(value < 0 for value in values.values()):
        raise ValueError("values must be non-negative")


def _permutation_repair(row: Sequence[int], n_tests: int) -> list[int]:
    repaired: list[int] = []
    seen: set[int] = set()
    for raw_index in row:
        index = int(raw_index)
        if 0 <= index < n_tests and index not in seen:
            repaired.append(index)
            seen.add(index)
    repaired.extend(index for index in range(n_tests) if index not in seen)
    return repaired


def _ox_crossover(parent_a: Sequence[int], parent_b: Sequence[int], rng: Any) -> list[int]:
    """Order crossover for permutations."""
    n_tests = len(parent_a)
    if n_tests < 2:
        return list(parent_a)
    start, end = sorted(rng.integers(0, n_tests, size=2).tolist())
    if end == start:
        end = min(n_tests - 1, start + 1)
    child = [-1] * n_tests
    child[start:end + 1] = list(parent_a[start:end + 1])
    inherited = set(child[start:end + 1])
    fill = [item for item in parent_b if item not in inherited]
    cursor = 0
    for position in list(range(end + 1, n_tests)) + list(range(0, start)):
        child[position] = fill[cursor]
        cursor += 1
    return child


def _pmx_crossover(parent_a: Sequence[int], parent_b: Sequence[int], rng: Any) -> list[int]:
    """Partially matched crossover for permutations."""
    n_tests = len(parent_a)
    if n_tests < 2:
        return list(parent_a)
    start, end = sorted(rng.integers(0, n_tests, size=2).tolist())
    if end == start:
        end = min(n_tests - 1, start + 1)
    child = list(parent_a)
    mapping = {
        parent_b[index]: parent_a[index]
        for index in range(start, end + 1)
    }
    reverse_mapping = {
        parent_a[index]: parent_b[index]
        for index in range(start, end + 1)
    }
    for index in range(n_tests):
        if start <= index <= end:
            child[index] = parent_b[index]
        else:
            candidate = parent_b[index]
            while candidate in reverse_mapping:
                candidate = reverse_mapping[candidate]
            child[index] = candidate
    return _permutation_repair(child, n_tests)


def run_cost_aware_nsga2(
    test_ids: Sequence[str],
    fault_potentials: Sequence[float] | Mapping[str, float],
    test_components: Mapping[str, Sequence[str]],
    setup_costs: Mapping[str, float],
    runtimes: Sequence[float] | Mapping[str, float] | None = None,
    pop_size: int = 50,
    n_generations: int = 100,
    seed: int = 42,
    crossover_prob: float = 0.9,
    mutation_prob: float | None = None,
    crossover: str = "ox",
    mutation: str = "inversion",
    heuristic_seeding: Sequence[str] | str | None = None,
    initial_sequences: Sequence[Sequence[str]] | None = None,
) -> CostAwareNSGA2Result:
    """Run bi-objective cost-aware permutation NSGA-II.

    Objective 1 minimizes the complete-sequence makespan using
    sequence-dependent setup cost. Objective 2 minimizes negative APFDc,
    equivalently maximizing early fault detection under the same step costs.
    """
    ids = _test_ids(test_ids)
    n_tests = len(ids)
    if n_tests == 0:
        return CostAwareNSGA2Result(
            [],
            0.0,
            seed,
            pop_size,
            n_generations,
            crossover,
            mutation,
            [],
        )
    if pop_size < 2:
        raise ValueError("pop_size must be at least 2")
    if n_generations < 1:
        raise ValueError("n_generations must be positive")
    if not 0 <= crossover_prob <= 1:
        raise ValueError("crossover_prob must be between 0 and 1")
    if seed < 0:
        raise ValueError("seed must be non-negative")
    if mutation_prob is not None and not 0 <= mutation_prob <= 1:
        raise ValueError("mutation_prob must be between 0 and 1")
    if crossover.lower() not in {"ox", "pmx"}:
        raise ValueError("crossover must be 'ox' or 'pmx'")
    if mutation.lower() not in {"swap", "inversion"}:
        raise ValueError("mutation must be 'swap' or 'inversion'")

    runtime_map = _sequence_or_mapping(runtimes, ids, 0.0)
    fault_map = _sequence_or_mapping(fault_potentials, ids, 0.0)
    _validate_non_negative(runtime_map)
    _validate_non_negative(fault_map)

    missing_components = set(ids).difference(test_components)
    if missing_components:
        raise ValueError(
            f"missing component mappings for tests: {sorted(missing_components)}"
        )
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
    heuristic_sequences: list[list[str]] = []
    if initial_sequences is not None:
        for candidate in initial_sequences:
            sequence = list(candidate)
            if sorted(sequence) != sorted(ids):
                raise ValueError(
                    "initial_sequences entries must be complete permutations of test_ids"
                )
            if len(sequence) != len(set(sequence)):
                raise ValueError(
                    "initial_sequences entries must not contain duplicate test_ids"
                )
            heuristic_sequences.append(sequence)

    try:
        import numpy as np
        from pymoo.core.problem import Problem
        from pymoo.core.repair import Repair
        from pymoo.core.crossover import Crossover
        from pymoo.core.mutation import Mutation
        from pymoo.core.sampling import Sampling
        from pymoo.algorithms.moo.nsga2 import NSGA2
        from pymoo.optimize import minimize
    except ImportError as exc:
        raise RuntimeError(
            "cost-aware NSGA-II requires the pymoo and numpy dependencies"
        ) from exc

    class CostAwarePermutationProblem(Problem):
        def __init__(self) -> None:
            super().__init__(
                n_var=n_tests,
                n_obj=2,
                n_constr=0,
                xl=0,
                xu=n_tests - 1,
                type_var=int,
            )

        def _evaluate(
            self,
            x: Any,
            out: dict[str, Any],
            *args: Any,
            **kwargs: Any,
        ) -> None:
            objectives = np.empty((len(x), 2), dtype=float)
            for row_index, row in enumerate(x):
                permutation = _permutation_repair(row, n_tests)
                sequence = [ids[index] for index in permutation]
                step_costs = sequence_step_costs(
                    sequence,
                    component_map,
                    setup_costs,
                    runtime_map,
                )
                faults = [fault_map[test_id] for test_id in sequence]
                objectives[row_index] = (
                    total_makespan(sequence, component_map, setup_costs, runtime_map),
                    -apfdc(step_costs, faults),
                )
            out["F"] = objectives

    class PermutationRepair(Repair):
        def _do(self, problem: Any, x: Any, **kwargs: Any) -> Any:
            repaired = np.empty_like(x, dtype=int)
            for row_index, row in enumerate(x):
                repaired[row_index] = _permutation_repair(row, n_tests)
            return repaired

    heuristic_sequences: list[list[str]] = []
    if initial_sequences is not None:
        for sequence in initial_sequences:
            sequence_ids = list(sequence)
            if sorted(sequence_ids) == sorted(ids):
                heuristic_sequences.append(sequence_ids)

    if heuristic_seeding is not None:
        from src.baselines import fault_greedy, setup_greedy

        names = (
            [item.strip().lower() for item in heuristic_seeding.split(",")]
            if isinstance(heuristic_seeding, str)
            else [str(item).strip().lower() for item in heuristic_seeding]
        )
        for name in names:
            if name in {"unoptimized", "original", "recorded"}:
                heuristic_sequences.append(list(ids))
            elif name in {"setup-greedy", "setup_greedy", "nearest_setup"}:
                heuristic_sequences.append(setup_greedy(
                    ids, test_components, setup_costs, runtime_map, fault_map
                ))
            elif name in {"fault-greedy", "fault_greedy"}:
                heuristic_sequences.append(fault_greedy(ids, fault_map))
            else:
                raise ValueError(
                    "heuristic_seeding must contain unoptimized, setup-greedy, "
                    "or fault-greedy"
                )

    unique_heuristics: list[list[str]] = []
    seen_heuristics: set[tuple[str, ...]] = set()
    for sequence in heuristic_sequences:
        key = tuple(sequence)
        if key not in seen_heuristics:
            seen_heuristics.add(key)
            unique_heuristics.append(sequence)

    class PermutationSampling(Sampling):
        def __init__(self) -> None:
            super().__init__()
            self.rng = np.random.default_rng(seed)

        def _do(self, problem: Any, n_samples: int, **kwargs: Any) -> Any:
            population = np.empty((n_samples, n_tests), dtype=int)
            row_index = 0
            for sequence in unique_heuristics:
                if row_index >= n_samples:
                    break
                index_by_id = {test_id: index for index, test_id in enumerate(ids)}
                population[row_index] = [index_by_id[test_id] for test_id in sequence]
                row_index += 1
            while row_index < n_samples:
                population[row_index] = self.rng.permutation(n_tests)
                row_index += 1
            return population

    class PermutationCrossover(Crossover):
        def __init__(self) -> None:
            super().__init__(2, 2, prob=crossover_prob)
            self.rng = np.random.default_rng(seed)
            self.rng = np.random.default_rng(seed)

        def _do(self, problem: Any, X: Any, **kwargs: Any) -> Any:
            offspring = np.empty_like(X)
            for mating_index in range(X.shape[1]):
                parent_a = X[0, mating_index]
                parent_b = X[1, mating_index]
                if crossover.lower() == "ox":
                    first = _ox_crossover(parent_a, parent_b, self.rng)
                    second = _ox_crossover(parent_b, parent_a, self.rng)
                    first = _ox_crossover(parent_a, parent_b, self.rng)
                    second = _ox_crossover(parent_b, parent_a, self.rng)
                else:
                    first = _pmx_crossover(parent_a, parent_b, self.rng)
                    second = _pmx_crossover(parent_b, parent_a, self.rng)
                    first = _pmx_crossover(parent_a, parent_b, self.rng)
                    second = _pmx_crossover(parent_b, parent_a, self.rng)
                offspring[0, mating_index] = first
                offspring[1, mating_index] = second
            return offspring

    class PermutationMutation(Mutation):
        def __init__(self) -> None:
            super().__init__()
            self.rng = np.random.default_rng(seed)
            self.rng = np.random.default_rng(seed)

        def _do(self, problem: Any, X: Any, **kwargs: Any) -> Any:
            result = np.array(X, copy=True)
            probability = mutation_prob if mutation_prob is not None else 1.0 / n_tests
            for row_index, row in enumerate(result):
                for i in range(n_tests):
                    if self.rng.random() >= probability:
                        continue
                    j = int(self.rng.integers(0, n_tests))
                    if i == j:
                        continue
                    if mutation.lower() == "swap":
                        result[row_index, i], result[row_index, j] = (
                            result[row_index, j],
                            result[row_index, i],
                        )
                    else:
                        start, end = sorted((i, j))
                        result[row_index, start:end + 1] = (
                            result[row_index, start:end + 1][::-1]
                        )
                        start, end = sorted((i, j))
                        result[row_index, start:end + 1] = (
                            result[row_index, start:end + 1][::-1]
                        )
            return result

    algorithm = NSGA2(
        pop_size=pop_size,
        crossover=PermutationCrossover(),
        mutation=PermutationMutation(),
        repair=PermutationRepair(),
        sampling=PermutationSampling(),
        eliminate_duplicates=True,
    )
    rng = np.random.default_rng(seed)
    initial_population: list[list[int]] = []
    seen_initial: set[tuple[int, ...]] = set()
    for sequence in heuristic_sequences:
        row = tuple(ids.index(test_id) for test_id in sequence)
        if row not in seen_initial:
            seen_initial.add(row)
            initial_population.append(list(row))
    while len(initial_population) < pop_size:
        row = tuple(rng.permutation(n_tests).tolist())
        if row not in seen_initial:
            seen_initial.add(row)
            initial_population.append(list(row))
    initial_population = initial_population[:pop_size]

    minimize_kwargs: dict[str, Any] = {}
    if heuristic_sequences:
        minimize_kwargs["X0"] = np.asarray(initial_population, dtype=int)

    started = time.perf_counter()
    result = minimize(
        CostAwarePermutationProblem(),
        algorithm,
        ("n_gen", n_generations),
        seed=seed,
        verbose=False,
        **minimize_kwargs,
    )
    runtime_seconds = time.perf_counter() - started

    pareto_solutions: list[ParetoSolution] = []
    seen: set[tuple[str, ...]] = set()
    for row in np.atleast_2d(result.X):
        permutation = _permutation_repair(row, n_tests)
        sequence = [ids[index] for index in permutation]
        sequence_tuple = tuple(sequence)
        if sequence_tuple in seen:
            continue
        seen.add(sequence_tuple)
        step_costs = sequence_step_costs(
            sequence,
            component_map,
            setup_costs,
            runtime_map,
        )
        pareto_solutions.append(ParetoSolution(
            sequence=sequence,
            makespan=total_makespan(sequence, component_map, setup_costs, runtime_map),
            apfdc=apfdc(step_costs, [fault_map[test_id] for test_id in sequence]),
        ))

    return CostAwareNSGA2Result(
        pareto_solutions=pareto_solutions,
        runtime_seconds=runtime_seconds,
        seed=seed,
        pop_size=pop_size,
        n_generations=n_generations,
        crossover=crossover.lower(),
        mutation=mutation.lower(),
        initial_sequences=heuristic_sequences,
    )


def cost_aware_nsga2(
    test_ids: Sequence[str],
    fault_potentials: Sequence[float] | Mapping[str, float],
    test_components: Mapping[str, Sequence[str]],
    setup_costs: Mapping[str, float],
    runtimes: Sequence[float] | Mapping[str, float] | None = None,
    **kwargs: Any,
) -> list[list[str]]:
    """Return unique complete Pareto permutations using the cost-aware objective."""
    result = run_cost_aware_nsga2(
        test_ids=test_ids,
        fault_potentials=fault_potentials,
        test_components=test_components,
        setup_costs=setup_costs,
        runtimes=runtimes,
        **kwargs,
    )
    return result.sequences


cost_nsga2 = cost_aware_nsga2
cost_aware_nsga_ii = cost_aware_nsga2
standard_cost_aware_nsga2 = cost_aware_nsga2
