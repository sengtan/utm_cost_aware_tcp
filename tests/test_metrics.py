"""Unit tests for time-budget post-evaluation metrics."""

from __future__ import annotations

import pytest

from src.metrics import (
    apfd,
    apfdc,
    faults_at_budget,
    recall_at_budget,
    standard_time_budgets,
)


def test_standard_budget_calculation():
    assert standard_time_budgets(107) == {
        0.25: 26.75,
        0.5: 53.5,
        0.75: 80.25,
    }


def test_recall_counts_only_completed_steps():
    assert recall_at_budget([10, 10, 10], [0.2, 0.3, 0.5], 25) == 0.5


def test_recall_at_exact_cumulative_budget_is_inclusive():
    assert recall_at_budget([10, 10], [0.25, 0.75], 20) == 1.0


def test_recall_empty_sequence():
    assert recall_at_budget([], [], 10) == 0.0


def test_recall_zero_total_fault():
    assert recall_at_budget([5], [0.0], 5) == 0.0


def test_recall_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        recall_at_budget([5, 5], [1.0], 10)


def test_recall_rejects_negative_budget():
    with pytest.raises(ValueError):
        recall_at_budget([5], [1.0], -1)


def test_standard_budgets_reject_negative_makespan():
    with pytest.raises(ValueError):
        standard_time_budgets(-1)


def test_apfd_empty_and_zero_faults():
    assert apfd([]) == 0.0
    assert apfd([0, 0, 0]) == 0.0


def test_apfd_one_test_detected():
    assert apfd([1]) == 0.5


def test_apfd_known_fault_positions():
    assert apfd([1, 0, 1, 0]) == pytest.approx(0.625)


def test_apfd_rejects_invalid_mask():
    with pytest.raises(ValueError):
        apfd([1, 2, 0])


def test_apfdc_empty_zero_fault_and_one_test():
    assert apfdc([], []) == 0.0
    assert apfdc([5.0], [0.0]) == 0.0
    assert apfdc([10.0], [1.0]) == 0.5


def test_apfdc_uses_completion_time_weights():
    assert apfdc([10.0, 20.0], [0.75, 0.25]) == pytest.approx(0.7083333333)


def test_apfdc_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        apfdc([10.0], [0.5, 0.5])


def test_faults_at_budget_absolute_count():
    assert faults_at_budget([10.0, 10.0, 10.0], [0.2, 0.3, 0.5], 20.0) == 0.5
