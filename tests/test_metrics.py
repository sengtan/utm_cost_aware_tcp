"""Unit tests for time-budget post-evaluation metrics."""

from __future__ import annotations

import pytest

from src.metrics import recall_at_budget, standard_time_budgets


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
