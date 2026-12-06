"""Unit tests for sequence-dependent test cost equations."""

from __future__ import annotations

import pytest

from src.cost_model import (
    calculate_sequence_cost,
    calculate_test_cost,
    sequence_step_costs,
    test_step_cost as calculate_step_cost,
    total_makespan,
)


SETUP = {"C1": 14.0, "C2": 14.0, "C3": 10.0}
COMPONENTS = {
    "T1": frozenset({"C1"}),
    "T2": frozenset({"C1"}),
    "T3": frozenset({"C1"}),
    "T4": frozenset({"C2"}),
    "T5": frozenset({"C2", "C3"}),
}
RUNTIMES = {"T1": 3.0, "T2": 3.0, "T3": 3.0, "T4": 12.0, "T5": 6.0}


def test_first_test_pays_full_standalone_setup():
    assert calculate_step_cost({"C1"}, 3.0, SETUP) == 17.0


def test_identical_components_reuse_setup():
    assert calculate_step_cost({"C1"}, 3.0, SETUP, {"C1"}) == 3.0


def test_disjoint_components_pay_full_new_setup():
    assert calculate_step_cost({"C2"}, 12.0, SETUP, {"C1"}) == 26.0


def test_superset_pays_only_new_component():
    assert calculate_step_cost({"C2", "C3"}, 6.0, SETUP, {"C2"}) == 16.0


def test_subset_pays_no_new_setup():
    assert calculate_step_cost({"C2"}, 12.0, SETUP, {"C2", "C3"}) == 12.0


def test_sequence_cost_for_clustered_order():
    costs = sequence_step_costs(
        ["T1", "T2", "T3", "T4", "T5"],
        COMPONENTS,
        SETUP,
        RUNTIMES,
    )
    assert costs == [17.0, 3.0, 3.0, 26.0, 16.0]
    assert total_makespan(["T1", "T2", "T3", "T4", "T5"], COMPONENTS, SETUP, RUNTIMES) == 65.0
    assert calculate_sequence_cost(["T1", "T2", "T3", "T4", "T5"], COMPONENTS, SETUP, RUNTIMES) == 65.0


def test_calculate_test_cost_argument_order():
    assert calculate_test_cost({"C2", "C3"}, {"C2"}, SETUP, 6.0) == 16.0


def test_empty_sequence_has_zero_makespan():
    assert total_makespan([], {}, {}, {}) == 0.0


@pytest.mark.parametrize("runtime", [-1.0, -0.01])
def test_negative_runtime_rejected(runtime):
    with pytest.raises(ValueError):
        calculate_step_cost({"C1"}, runtime, SETUP)


def test_missing_component_setup_cost_rejected():
    with pytest.raises(ValueError):
        calculate_step_cost({"C9"}, 1.0, SETUP)


def test_negative_setup_cost_rejected():
    with pytest.raises(ValueError):
        calculate_step_cost({"C1"}, 1.0, {"C1": -1.0})


def test_duplicate_test_in_sequence_rejected():
    with pytest.raises(ValueError):
        sequence_step_costs(["T1", "T1"], COMPONENTS, SETUP, RUNTIMES)
