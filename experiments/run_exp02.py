"""EXP-02: statistical significance and effect-size analysis for EXP-01."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.statistics import (  # noqa: E402
    holm_adjust,
    mann_whitney_u,
    vargha_delaney_a12,
    wilcoxon_signed_rank,
)


METRICS = {
    "makespan": True,
    "apfdc": False,
    "recall_25": False,
    "recall_50": False,
    "recall_75": False,
}
STOCHASTIC_BASELINES = ("random", "cost-unaware-nsga2")
FIXED_BASELINES = (
    "unoptimized",
    "fault-greedy",
    "setup-greedy",
)


def seed_observations(
    frame: pd.DataFrame,
    suite: str,
    algorithm: str,
    metric: str,
    lower_is_better: bool,
    selection_metric: str | None = None,
) -> dict[int | str, float]:
    subset = frame[
        (frame["suite"] == suite)
        & (frame["algorithm"] == algorithm)
    ].copy()
    if subset.empty:
        return {}
    def normalize_seed(value: object) -> str:
        if pd.isna(value):
            return ""
        text = str(value).strip()
        if text.lower() in {"", "nan", "none"}:
            return ""
        try:
            return str(int(float(text)))
        except (TypeError, ValueError, OverflowError):
            return text

    subset["seed_key"] = subset["seed"].apply(normalize_seed)
    selection_column = selection_metric or metric
    if selection_column not in subset.columns:
        selection_column = metric

    observations: dict[int | str, float] = {}
    for seed_key, group in subset.groupby("seed_key", sort=True):
        if seed_key == "":
            key: int | str = "fixed"
            value = float(group[metric].iloc[0])
        else:
            key = int(seed_key)
            columns = (
                [metric]
                if selection_column == metric
                else [metric, selection_column]
            )
            eligible = group[columns].dropna().astype(float)
            if eligible.empty:
                continue
            selected_index = (
                eligible[selection_column].idxmin()
                if lower_is_better
                else eligible[selection_column].idxmax()
            )
            value = float(group.loc[selected_index, metric])
        observations[key] = value
    return observations


def analyze(raw_results: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict] = []
    required = {"suite", "algorithm", "seed", "candidate", "makespan", "apfdc"}
    if not required.issubset(raw_results.columns):
        missing = sorted(required.difference(raw_results.columns))
        raise ValueError(f"missing EXP-01 columns: {missing}")

    for suite in sorted(raw_results["suite"].dropna().unique()):
        suite_frame = raw_results[raw_results["suite"] == suite]
        algorithms = set(suite_frame["algorithm"].dropna().unique())
        if "cost-aware-nsga2" not in algorithms:
            continue

        for metric, lower_is_better in METRICS.items():
            if metric not in suite_frame.columns:
                continue
            selection_metric = f"predicted_{metric}"
            if selection_metric not in suite_frame.columns:
                selection_metric = metric
            if metric != "makespan" and "target_failures" in suite_frame.columns:
                suite_target_failures = suite_frame["target_failures"].dropna()
                if suite_target_failures.empty:
                    continue
                if float(suite_target_failures.iloc[0]) <= 0:
                    continue
            aware = seed_observations(
                suite_frame,
                suite,
                "cost-aware-nsga2",
                metric,
                lower_is_better,
                selection_metric,
            )
            aware_values = [aware[seed] for seed in sorted(
                seed for seed in aware if isinstance(seed, int)
            )]
            if not aware_values:
                continue

            baseline_names = [
                name for name in STOCHASTIC_BASELINES + FIXED_BASELINES
                if name in algorithms
            ]
            for baseline in baseline_names:
                baseline_obs = seed_observations(
                    suite_frame,
                    suite,
                    baseline,
                    metric,
                    lower_is_better,
                    selection_metric,
                )
                if baseline in STOCHASTIC_BASELINES:
                    common_seeds = sorted(
                        set(aware).intersection(
                            seed for seed in baseline_obs if isinstance(seed, int)
                        )
                    )
                    if len(common_seeds) < 2:
                        continue
                    aware_paired = [aware[seed] for seed in common_seeds]
                    baseline_paired = [baseline_obs[seed] for seed in common_seeds]
                    statistic, p_value = wilcoxon_signed_rank(
                        aware_paired, baseline_paired
                    )
                    test_name = "wilcoxon_signed_rank"
                    n_observations = len(common_seeds)
                    baseline_values = baseline_paired
                else:
                    baseline_values = [
                        value for key, value in baseline_obs.items()
                        if key == "fixed"
                    ]
                    if not baseline_values:
                        continue
                    statistic, p_value = mann_whitney_u(
                        aware_values, baseline_values
                    )
                    test_name = "mann_whitney_u"
                    n_observations = len(aware_values)

                a12 = vargha_delaney_a12(
                    aware_values,
                    baseline_values,
                    lower_is_better=lower_is_better,
                )
                rows.append({
                    "suite": suite,
                    "setup_regime": (
                        str(suite_frame["setup_regime"].dropna().iloc[0])
                        if "setup_regime" in suite_frame.columns
                        and not suite_frame["setup_regime"].dropna().empty
                        else "all"
                    ),
                    "comparison": f"cost-aware-nsga2_vs_{baseline}",
                    "baseline": baseline,
                    "metric": metric,
                    "direction": "lower" if lower_is_better else "higher",
                    "candidate_selection_basis": (
                        "prior-estimate"
                        if selection_metric != metric
                        else "legacy-realized-metric"
                    ),
                    "test": test_name,
                    "n_observations": n_observations,
                    "statistic": statistic,
                    "p_value": p_value,
                    "a12_cost_aware_vs_baseline": a12,
                    "cost_aware_median": float(pd.Series(aware_values).median()),
                    "baseline_median": float(pd.Series(baseline_values).median()),
                })

    tests = pd.DataFrame(rows)
    if tests.empty:
        return tests

    adjusted: list[float | None] = [None] * len(tests)
    for (suite, metric), group in tests.groupby(["suite", "metric"], sort=False):
        positions = group.index.tolist()
        values = holm_adjust(group["p_value"].tolist())
        for position, p_adjusted in zip(positions, values):
            adjusted[position] = p_adjusted
    tests["p_value_holm"] = adjusted
    return tests


def write_outputs(raw_results: pd.DataFrame, output_dir: Path) -> pd.DataFrame:
    tests = analyze(raw_results)
    output_dir.mkdir(parents=True, exist_ok=True)
    tests.to_csv(output_dir / "exp02_statistical_tests.csv", index=False)

    if tests.empty:
        summary = pd.DataFrame()
    else:
        summary = tests.groupby(
            ["setup_regime", "baseline", "metric", "direction"], as_index=False
        ).agg(
            n_suites=("suite", "nunique"),
            median_p_value=("p_value", "median"),
            median_p_value_holm=("p_value_holm", "median"),
            median_a12=("a12_cost_aware_vs_baseline", "median"),
            significant_unadjusted_suites=("p_value", lambda values: int((values < 0.05).sum())),
            significant_holm_suites=("p_value_holm", lambda values: int((values < 0.05).sum())),
        )
    summary.to_csv(output_dir / "exp02_summary.csv", index=False)

    report_lines = [
        "# EXP-02 Statistical Significance and Effect Sizes",
        "",
        "Cost-aware NSGA-II is the reference algorithm (`A`) in every A12 result.",
        "For makespan, lower is better; for APFDc and Recall, higher is better.",
        "",
        "## Analysis convention",
        "",
        "- Paired Wilcoxon signed-rank tests are used for random and cost-unaware NSGA-II because both have seed-matched observations.",
        "- Mann-Whitney U tests are used for deterministic baselines.",
        "- Pareto candidates are selected per seed by the corresponding prior-estimate metric; the selected candidate's realized target-session metric is used in each comparison.",
        "- Holm correction is applied across baselines within each suite and metric.",
        "",
        "## Summary",
        "",
    ]
    if "predicted_makespan" in raw_results.columns:
        candidate_selection_notes = [
            "- Candidate selection uses prior-only predicted scores: predicted "
            "makespan for makespan comparisons, and predicted APFDc/Recall for "
            "detection comparisons. Realized target metrics evaluate the selected candidate.",
            "- Objective-specific candidate selection is not one combined "
            "utility rule; the selected order can differ by metric.",
        ]
    else:
        candidate_selection_notes = [
            "- This input has no prior-estimate score columns; Pareto candidate "
            "selection falls back to realized metrics and is not leakage-safe."
        ]
    if summary.empty:
        report_lines.append("No statistical comparisons were produced.")
    else:
        report_lines.append(
            "| Regime | Baseline | Metric | N suites | Median p | Median Holm p | "
            "Median A12 | Significant (raw) | Significant (Holm) |"
        )
        report_lines.append(
            "|---|---|---|---:|---:|---:|---:|---:|---:|"
        )
        for row in summary.to_dict("records"):
            report_lines.append(
                "| {setup_regime} | {baseline} | {metric} | {n_suites} | "
                "{median_p_value:.6g} | {median_p_value_holm:.6g} | "
                "{median_a12:.4f} | {significant_unadjusted_suites} | "
                "{significant_holm_suites} |".format(**row)
            )
    if {"setup_regime", "history_observations"}.issubset(raw_results.columns):
        report_lines.extend([
            "",
            "## Rolling Westermo interpretation limits",
            "",
            "- Sessions with `target_failures == 0` are excluded from APFDc "
            "and Recall comparisons because these detection metrics are undefined "
            "for a suite with no target failures; they remain in makespan comparisons.",
            *candidate_selection_notes,
            "- The three setup regimes reuse the same target sessions, and "
            "chronologically nearby sessions can share training history. "
            "Suite-level significance counts are descriptive, not counts of "
            "independent systems.",
            "- Deterministic-baseline Mann-Whitney tests have one fixed "
            "baseline observation per suite; non-significance is inconclusive "
            "and should not be read as evidence of equivalence.",
        ])
    (output_dir / "exp02_report.md").write_text(
        "\n".join(report_lines) + "\n",
        encoding="utf-8",
    )
    return tests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--raw",
        action="append",
        default=[],
        help="EXP-01 raw CSV path; may be supplied more than once",
    )
    parser.add_argument(
        "--output-dir",
        default="results/exp02",
    )
    args = parser.parse_args()

    raw_paths = args.raw or [
        "results/exp01_public/exp01_raw_results.csv",
        "results/exp01_synthetic/exp01_raw_results.csv",
    ]
    frames = []
    for raw_path in raw_paths:
        path = Path(raw_path)
        if not path.is_absolute():
            path = ROOT / path
        frames.append(pd.read_csv(path))
    raw_results = pd.concat(frames, ignore_index=True)
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    tests = write_outputs(raw_results, output_dir)
    print(
        f"EXP-02 wrote {len(tests)} statistical comparisons to "
        f"{(output_dir / 'exp02_statistical_tests.csv').as_posix()}"
    )


if __name__ == "__main__":
    main()
