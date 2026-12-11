"""Unit tests for baseline test prioritizers."""

from __future__ import annotations

import pytest

from src.baselines import (
    cost_unaware_nsga2,
    fault_potential_greedy,
    random_prioritization,
    setup_greedy,
)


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


def test_random_prioritization_is_seeded_and_complete():
    first = random_prioritization(TEST_IDS, seed=7)
    second = random_prioritization(TEST_IDS, seed=7)

    assert first == second
    assert sorted(first) == sorted(TEST_IDS)
    assert len(first) == len(TEST_IDS)


def test_random_rejects_negative_seed():
    with pytest.raises(ValueError):
        random_prioritization(TEST_IDS, seed=-1)


def test_fault_potential_greedy_sorts_descending():
    sequence = fault_potential_greedy(TEST_IDS, FAULTS)
    assert sequence == ["T5", "T4", "T2", "T3", "T1"]


def test_fault_potential_greedy_accepts_sequence_values():
    sequence = fault_potential_greedy(TEST_IDS, [0.1, 0.5, 0.2, 0.05, 0.15])
    assert sequence == ["T2", "T3", "T5", "T1", "T4"]


def test_setup_greedy_reuses_nearest_component_cluster():
    sequence = setup_greedy(
        TEST_IDS,
        COMPONENTS,
        SETUP,
        RUNTIMES,
        FAULTS,
    )
    assert set(sequence[:3]) == {"T1", "T2", "T3"}
    assert set(sequence[:3]) == {"T1", "T2", "T3"}
    assert sorted(sequence) == sorted(TEST_IDS)


def test_setup_greedy_uses_fault_potential_before_suite_position_on_ties():
    ids = ["A", "B", "C"]
    components = {
        "A": frozenset({"C1"}),
        "B": frozenset({"C2"}),
        "C": frozenset({"C3"}),
    }
    setup = {"C1": 1.0, "C2": 1.0, "C3": 1.0}
    runtimes = {"A": 1.0, "B": 1.0, "C": 1.0}
    faults = {"A": 0.1, "B": 0.8, "C": 0.5}

    sequence = setup_greedy(ids, components, setup, runtimes, faults)

    assert sequence[0] == "B"


def test_setup_greedy_detects_missing_mapping():
    incomplete = {"T1": frozenset({"C1"})}
    with pytest.raises(ValueError):
        setup_greedy(TEST_IDS, incomplete, SETUP, RUNTIMES, FAULTS)


def test_setup_greedy_rejects_negative_setup():
    with pytest.raises(ValueError):
        setup_greedy(
            TEST_IDS,
            COMPONENTS,
            {"C1": -1.0, "C2": 14.0, "C3": 10.0},
            RUNTIMES,
            FAULTS,
        )


def test_cost_unaware_nsga2_returns_complete_unique_permutations():
    sequences = cost_unaware_nsga2(
        TEST_IDS,
        FAULTS,
        RUNTIMES,
        test_components=COMPONENTS,
        setup_costs=SETUP,
        pop_size=12,
        n_generations=3,
        seed=42,
    )

    assert sequences
    assert all(sorted(sequence) == sorted(TEST_IDS) for sequence in sequences)
    assert len({tuple(sequence) for sequence in sequences}) == len(sequences)


def test_cost_unaware_nsga2_is_seed_reproducible():
    options = dict(
        fault_potentials=FAULTS,
        runtimes=RUNTIMES,
        fixed_setup_cost=10.0,
        pop_size=12,
        n_generations=3,
        seed=19,
    )
    first = cost_unaware_nsga2(TEST_IDS, **options)
    second = cost_unaware_nsga2(TEST_IDS, **options)
    assert first == second
