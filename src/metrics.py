"""Black-box test prioritization metrics."""

from __future__ import annotations

from collections.abc import Iterable, Sequence


def recall_at_budget(
    step_costs: Sequence[float],
    fault_potentials: Sequence[float],
    budget: float,
) -> float:
    """Return the fraction of total fault potential detected within a time budget."""
    if len(step_costs) != len(fault_potentials):
        raise ValueError("step_costs and fault_potentials must have the same length")
    if budget < 0:
        raise ValueError("budget must be non-negative")
    if not step_costs:
        return 0.0

    detected = 0.0
    elapsed = 0.0
    total = sum(fault_potentials)
    if total == 0:
        return 0.0

    for cost, fault in zip(step_costs, fault_potentials):
        if elapsed + cost > budget:
            break
        elapsed += cost
        detected += fault
    return detected / total


def standard_time_budgets(
    unoptimized_makespan: float,
    fractions: Iterable[float] = (0.25, 0.50, 0.75),
) -> dict[float, float]:
    """Map 25/50/75% (or caller-supplied) fractions to absolute budgets."""
    if unoptimized_makespan < 0:
        raise ValueError("unoptimized_makespan must be non-negative")
    result: dict[float, float] = {}
    for fraction in fractions:
        if not 0 <= fraction <= 1:
            raise ValueError("budget fraction must be between 0 and 1")
        result[fraction] = unoptimized_makespan * fraction
    return result
