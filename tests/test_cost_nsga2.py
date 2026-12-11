"""Unit tests for cost-aware permutation NSGA-II."""

from __future__ import annotations

import pytest
from itertools import permutations

from src.cost_model import total_makespan
from src.cost_nsga2 import cost_aware_nsga2, run_cost_aware_nsga2
from src.baselines import fault_greedy, setup_greedy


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


def test_cost_aware_nsga2_accepts_heuristic_seeding():
    result = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=20,
        n_generations=5,
        seed=42,
        heuristic_seeding=["unoptimized", "setup-greedy", "fault-greedy"],
    )

    assert result.sequences
    assert result.runtime_seconds >= 0


def test_cost_aware_nsga2_accepts_explicit_initial_sequences():
    initial = [
        setup_greedy(TEST_IDS, COMPONENTS, SETUP, RUNTIMES, FAULTS),
        fault_greedy(TEST_IDS, FAULTS),
    ]
    first = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=12,
        n_generations=3,
        seed=23,
        initial_sequences=initial,
    )
    second = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=12,
        n_generations=3,
        seed=23,
        initial_sequences=initial,
    )

    assert first.sequences == second.sequences


def test_cost_aware_pareto_solutions_are_mutually_non_dominated():
    result = run_cost_aware_nsga2(
        TEST_IDS,
        FAULTS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        pop_size=30,
        n_generations=12,
        seed=31,
        heuristic_seeding=["setup-greedy", "fault-greedy"],
    )

    for index, candidate in enumerate(result.pareto_solutions):
        for other_index, other in enumerate(result.pareto_solutions):
            if index == other_index:
                continue
            dominated = (
                other.makespan <= candidate.makespan
                and other.apfdc >= candidate.apfdc
                and (
                    other.makespan < candidate.makespan
                    or other.apfdc > candidate.apfdc
                )
            )
            assert not dominated
