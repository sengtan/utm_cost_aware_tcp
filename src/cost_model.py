"""Sequence-dependent setup-cost calculations for test prioritization."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import TypeAlias


ComponentSet: TypeAlias = Iterable[str]


def _components(value: ComponentSet | None) -> frozenset[str]:
    if value is None:
        return frozenset()
    return frozenset(value)


def test_step_cost(
    test_components: ComponentSet,
    runtime: float,
    setup_costs: Mapping[str, float],
    previous_components: ComponentSet | None = None,
) -> float:
    """Return setup cost for new components plus test runtime."""
    if runtime < 0:
        raise ValueError("runtime must be non-negative")

    current = _components(test_components)
    previous = _components(previous_components)
    unknown = current.difference(setup_costs)
    if unknown:
        raise ValueError(f"missing setup costs for components: {sorted(unknown)}")

    new_components = current if previous is None else current - previous
    setup = sum(setup_costs[component] for component in new_components)
    if setup < 0:
        raise ValueError("setup costs must be non-negative")
    return float(setup + runtime)


def step_cost(
    test_components: ComponentSet,
    runtime: float,
    setup_costs: Mapping[str, float],
    previous_components: ComponentSet | None = None,
) -> float:
    """Backward-friendly descriptive alias for :func:`test_step_cost`."""
    return test_step_cost(
        test_components=test_components,
        runtime=runtime,
        setup_costs=setup_costs,
        previous_components=previous_components,
    )


def calculate_test_cost(
    test_components: ComponentSet,
    previous_components: ComponentSet,
    setup_costs: Mapping[str, float],
    runtime: float,
) -> float:
    """Calculate one test step using the analytical-proof argument order."""
    return test_step_cost(
        test_components=test_components,
        runtime=runtime,
        setup_costs=setup_costs,
        previous_components=previous_components,
    )


def sequence_step_costs(
    sequence: Sequence[str],
    test_components: Mapping[str, ComponentSet],
    setup_costs: Mapping[str, float],
    runtimes: Mapping[str, float],
) -> list[float]:
    """Calculate each test's step cost for a complete test permutation."""
    if len(set(sequence)) != len(sequence):
        raise ValueError("sequence must not contain duplicate test identifiers")

    unknown_tests = set(sequence).difference(test_components)
    if unknown_tests:
        raise ValueError(f"missing component mappings for tests: {sorted(unknown_tests)}")
    missing_runtimes = set(sequence).difference(runtimes)
    if missing_runtimes:
        raise ValueError(f"missing runtimes for tests: {sorted(missing_runtimes)}")

    costs: list[float] = []
    previous = frozenset()
    for test_id in sequence:
        cost = test_step_cost(
            test_components=test_components[test_id],
            runtime=runtimes[test_id],
            setup_costs=setup_costs,
            previous_components=previous,
        )
        costs.append(cost)
        previous = _components(test_components[test_id])
    return costs


def total_makespan(
    sequence: Sequence[str],
    test_components: Mapping[str, ComponentSet],
    setup_costs: Mapping[str, float],
    runtimes: Mapping[str, float],
) -> float:
    """Return the sum of all sequence-dependent step costs."""
    return float(sum(sequence_step_costs(
        sequence=sequence,
        test_components=test_components,
        setup_costs=setup_costs,
        runtimes=runtimes,
    )))


def calculate_sequence_cost(
    sequence: Sequence[str],
    test_components: Mapping[str, ComponentSet],
    setup_costs: Mapping[str, float],
    runtimes: Mapping[str, float],
) -> float:
    """Descriptive alias for :func:`total_makespan`."""
    return total_makespan(
        sequence=sequence,
        test_components=test_components,
        setup_costs=setup_costs,
        runtimes=runtimes,
    )


def calculate_step_cost(
    test_components: ComponentSet,
    runtime: float,
    setup_costs: Mapping[str, float],
    previous_components: ComponentSet | None = None,
) -> float:
    """Common descriptive alias for :func:`test_step_cost`."""
    return test_step_cost(
        test_components=test_components,
        runtime=runtime,
        setup_costs=setup_costs,
        previous_components=previous_components,
    )


def calculate_makespan(
    sequence: Sequence[str],
    test_components: Mapping[str, ComponentSet],
    setup_costs: Mapping[str, float],
    runtimes: Mapping[str, float],
) -> float:
    """Common descriptive alias for :func:`total_makespan`."""
    return total_makespan(
        sequence=sequence,
        test_components=test_components,
        setup_costs=setup_costs,
        runtimes=runtimes,
    )
