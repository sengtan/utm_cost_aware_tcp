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
    if any(cost < 0 for cost in step_costs):
        raise ValueError("step costs must be non-negative")
    if any(fault < 0 for fault in fault_potentials):
        raise ValueError("fault potentials must be non-negative")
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


def faults_at_budget(
    step_costs: Sequence[float],
    fault_potentials: Sequence[float],
    budget: float,
) -> float:
    """Return absolute fault potential detected within a time budget."""
    if len(step_costs) != len(fault_potentials):
        raise ValueError("step_costs and fault_potentials must have the same length")
    if budget < 0:
        raise ValueError("budget must be non-negative")
    if any(cost < 0 for cost in step_costs):
        raise ValueError("step costs must be non-negative")
    if any(fault < 0 for fault in fault_potentials):
        raise ValueError("fault potentials must be non-negative")

    detected = 0.0
    elapsed = 0.0
    for cost, fault in zip(step_costs, fault_potentials):
        if elapsed + cost > budget:
            break
        elapsed += cost
        detected += fault
    return detected


def apfd(fault_mask: Sequence[int]) -> float:
    """Return standard APFD for a binary fault-detection sequence."""
    if not fault_mask:
        return 0.0
    if any(value not in (0, 1) for value in fault_mask):
        raise ValueError("fault mask values must be 0 or 1")

    n_tests = len(fault_mask)
    n_faults = sum(fault_mask)
    if n_faults == 0:
        return 0.0

    detected_positions = sum(
        position
        for position, detected in enumerate(fault_mask, start=1)
        if detected
    )
    return 1.0 - detected_positions / (n_tests * n_faults) + 1.0 / (2.0 * n_tests)


def apfdc(
    step_costs: Sequence[float],
    fault_potentials: Sequence[float],
) -> float:
    """Return cost-cognizant APFDc for a prioritized sequence."""
    if len(step_costs) != len(fault_potentials):
        raise ValueError("step_costs and fault_potentials must have the same length")
    if not step_costs:
        return 0.0
    if any(cost < 0 for cost in step_costs):
        raise ValueError("step costs must be non-negative")
    if any(fault < 0 for fault in fault_potentials):
        raise ValueError("fault potentials must be non-negative")

    total_cost = sum(step_costs)
    total_fault = sum(fault_potentials)
    if total_cost == 0 or total_fault == 0:
        return 0.0

    numerator = sum(
        fault * (sum(step_costs[index:]) - 0.5 * cost)
        for index, (cost, fault) in enumerate(zip(step_costs, fault_potentials))
    )
    return numerator / (total_cost * total_fault)


calculate_apfd = apfd
calculate_apfdc = apfdc
average_percentage_faults_detected = apfd
average_percentage_faults_detected_cost = apfdc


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
