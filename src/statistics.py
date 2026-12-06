"""Statistical tests and effect sizes for experiment comparisons."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
import math

from scipy import stats


def vargha_delaney_a12(
    algorithm_a: Sequence[float],
    algorithm_b: Sequence[float],
    lower_is_better: bool = False,
) -> float:
    """Return Vargha-Delaney A12: probability A is better than B."""
    if not algorithm_a or not algorithm_b:
        raise ValueError("A12 samples must be non-empty")

    a_values = [float(value) for value in algorithm_a]
    b_values = [float(value) for value in algorithm_b]
    if any(not math.isfinite(value) for value in a_values + b_values):
        raise ValueError("A12 samples must contain finite values")

    wins = 0.0
    for a_value in a_values:
        for b_value in b_values:
            if a_value == b_value:
                wins += 0.5
            elif lower_is_better:
                wins += 1.0 if a_value < b_value else 0.0
            else:
                wins += 1.0 if a_value > b_value else 0.0
    return wins / (len(a_values) * len(b_values))


def wilcoxon_signed_rank(
    algorithm_a: Sequence[float],
    algorithm_b: Sequence[float],
) -> tuple[float, float]:
    """Run a two-sided paired Wilcoxon signed-rank test."""
    if len(algorithm_a) != len(algorithm_b):
        raise ValueError("paired samples must have the same length")
    if not algorithm_a:
        raise ValueError("paired samples must be non-empty")

    a_values = [float(value) for value in algorithm_a]
    b_values = [float(value) for value in algorithm_b]
    if any(not math.isfinite(value) for value in a_values + b_values):
        raise ValueError("paired samples must contain finite values")

    differences = [a_value - b_value for a_value, b_value in zip(a_values, b_values)]
    if all(difference == 0.0 for difference in differences):
        return 0.0, 1.0
    try:
        result = stats.wilcoxon(
            a_values,
            b_values,
            zero_method="wilcox",
            alternative="two-sided",
            method="auto",
        )
        statistic = float(result.statistic)
        p_value = float(result.pvalue)
        if not math.isfinite(p_value):
            p_value = 1.0
        return statistic, p_value
    except ValueError:
        return 0.0, 1.0


def mann_whitney_u(
    algorithm_a: Sequence[float],
    algorithm_b: Sequence[float],
) -> tuple[float, float]:
    """Run a two-sided independent Mann-Whitney U test."""
    if not algorithm_a or not algorithm_b:
        raise ValueError("Mann-Whitney samples must be non-empty")
    a_values = [float(value) for value in algorithm_a]
    b_values = [float(value) for value in algorithm_b]
    if any(not math.isfinite(value) for value in a_values + b_values):
        raise ValueError("Mann-Whitney samples must contain finite values")

    result = stats.mannwhitneyu(
        a_values,
        b_values,
        alternative="two-sided",
        method="auto",
    )
    return float(result.statistic), float(result.pvalue)


def holm_adjust(p_values: Iterable[float]) -> list[float | None]:
    """Apply the Holm step-down correction to a list of p-values."""
    values = [None if value is None else float(value) for value in p_values]
    finite_indices = [
        index for index, value in enumerate(values)
        if value is not None and math.isfinite(value)
    ]
    ordered = sorted(
        finite_indices,
        key=lambda index: float(values[index]),
    )
    adjusted = [None] * len(values)
    running_max = 0.0
    for rank, index in enumerate(ordered):
        raw = float(values[index])
        candidate = (len(ordered) - rank) * raw
        running_max = max(running_max, candidate)
        adjusted[index] = min(1.0, running_max)
    return adjusted
