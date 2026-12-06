"""Unit tests for cost-aware permutation NSGA-II."""

from __future__ import annotations

import pytest
from itertools import permutations

from src.cost_model import total_makespan
from src.cost_nsga2 import cost_aware_nsga2, run_cost_aware_nsga2
from src.metrics import apfdc
from src.cost_model import sequence_step_costs


TEST_IDS = ["T1", "T2", "T3", "T4", "T5"]
COMPONENTS = {
    "T1": frozenset({"C1"}),
    "T2": frozenset({"C1"}),
    "T3": frozenset({"C1"}),
    "T4": frozenset({"C2"}),
    "T5": frozenset({"C2", "C3"}),
}
SETUP = {"C1": 14.0, "C2": 14.0, "C3": 10.0}
RUNTIMES = {"T1": 3.0, "T2": 3.0, "T3": 3.0, "T4": 12.0, "T5": 6.0}
FAULTS = {"T1": 0.10, "T2": 0.20, "T3": 0.15, "T4": 0.26, "T5": 0.29}


@pytest.mark.parametrize("crossover", ["ox", "pmx"])
@pytest.mark.parametrize("mutation", ["swap", "inversion"])
def test_cost_aware_nsga2_returns_complete_unique_permutations(
    crossover: str,
    mutation: str,
):
    sequences = cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=12,
        n_generations=3,
        seed=42,
        crossover=crossover,
        mutation=mutation,
    )

    assert sequences
    assert all(sorted(sequence) == sorted(TEST_IDS) for sequence in sequences)
    assert len({tuple(sequence) for sequence in sequences}) == len(sequences)
    for sequence in sequences:
        assert total_makespan(sequence, COMPONENTS, SETUP, RUNTIMES) >= 0


def test_cost_aware_nsga2_is_seed_reproducible():
    options = dict(
        pop_size=12,
        n_generations=3,
        seed=19,
        crossover="pmx",
        mutation="swap",
    )
    first = cost_aware_nsga2(
        TEST_IDS, FAULTS, COMPONENTS, SETUP, RUNTIMES, **options
    )
    second = cost_aware_nsga2(
        TEST_IDS, FAULTS, COMPONENTS, SETUP, RUNTIMES, **options
    )
    assert first == second


def test_cost_aware_result_tracks_objectives_and_runtime():
    result = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=12,
        n_generations=3,
        seed=7,
    )

    assert result.runtime_seconds >= 0
    assert result.seed == 7
    assert result.pop_size == 12
    assert result.n_generations == 3
    assert result.sequences
    assert all(0 <= solution.apfdc <= 1 for solution in result.pareto_solutions)


def test_cost_aware_nsga2_rejects_invalid_configuration():
    with pytest.raises(ValueError):
        cost_aware_nsga2(
            TEST_IDS,
            FAULTS,
            COMPONENTS,
            SETUP,
            pop_size=12,
            n_generations=3,
            crossover="random",
        )

    with pytest.raises(ValueError):
        cost_aware_nsga2(
            TEST_IDS,
            FAULTS,
            COMPONENTS,
            SETUP,
            pop_size=12,
            n_generations=3,
            mutation="random",
        )


def test_cost_aware_nsga2_accepts_heuristic_initial_sequences():
    setup_sequence = ["T1", "T2", "T3", "T4", "T5"]
    result = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=12,
        n_generations=5,
        seed=23,
        initial_sequences=[setup_sequence],
    )

    assert result.initial_sequences == [setup_sequence]
    assert all(sorted(sequence) == sorted(TEST_IDS) for sequence in result.sequences)


def test_cost_aware_nsga2_rejects_invalid_initial_sequence():
    with pytest.raises(ValueError):
        run_cost_aware_nsga2(
            TEST_IDS,
            FAULTS,
            COMPONENTS,
            SETUP,
            RUNTIMES,
            pop_size=12,
            n_generations=3,
            initial_sequences=[["T1", "T2", "T3"]],
        )


def test_cost_aware_pareto_is_not_worse_than_seed_heuristics():
    setup_sequence = ["T1", "T2", "T3", "T4", "T5"]
    fault_sequence = ["T5", "T4", "T2", "T3", "T1"]
    result = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=20,
        n_generations=20,
        seed=42,
        initial_sequences=[setup_sequence, fault_sequence],
    )

    brute_solutions = []
    for candidate in permutations(TEST_IDS):
        sequence = list(candidate)
        step_costs = sequence_step_costs(sequence, COMPONENTS, SETUP, RUNTIMES)
        brute_solutions.append(
            (
                total_makespan(sequence, COMPONENTS, SETUP, RUNTIMES),
                apfdc(step_costs, [FAULTS[test_id] for test_id in sequence]),
            )
        )
    min_makespan = min(item[0] for item in brute_solutions)
    max_apfdc = max(item[1] for item in brute_solutions)

    assert any(
        abs(solution.makespan - min_makespan) < 1e-9
        for solution in result.pareto_solutions
    ) or any(solution.makespan <= min(
        total_makespan(sequence, COMPONENTS, SETUP, RUNTIMES)
        for sequence in (setup_sequence, fault_sequence)
    ) for solution in result.pareto_solutions)
    assert any(
        solution.apfdc >= max_apfdc - 1e-9
        for solution in result.pareto_solutions
    ) or any(
        solution.apfdc >= max(
            apfdc(
                sequence_step_costs(sequence, COMPONENTS, SETUP, RUNTIMES),
                [FAULTS[test_id] for test_id in sequence],
            )
            for sequence in (setup_sequence, fault_sequence)
        )
        for solution in result.pareto_solutions
    )
