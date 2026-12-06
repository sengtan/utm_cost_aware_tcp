"""Summarize how synthetic testbed factors affect experiment outcomes."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


FACTORS = ("n_tests", "setup_ratio", "sharing_density", "fault_skew")
LEVEL_ORDER = {
    "n_tests": (50, 100, 200),
    "setup_ratio": ("low", "medium", "high"),
    "sharing_density": ("sparse", "medium", "dense"),
    "fault_skew": ("balanced", "moderate", "skewed"),
}
METRICS = (
    "makespan",
    "makespan_per_test",
    "makespan_savings_pct",
    "apfdc",
    "recall_25",
    "recall_50",
    "recall_75",
)


def summarize_factor_effects(
    results: pd.DataFrame,
    manifest: pd.DataFrame,
) -> pd.DataFrame:
    """Aggregate per-seed outcomes, then summarize across each factor level.

    Pareto-front metrics are reduced independently to their best observed
    value, matching the endpoint analysis used for EXP-02.
    """
    required_results = {
        "suite", "algorithm", "seed", "makespan", "apfdc",
        "recall_25", "recall_50", "recall_75",
    }
    required_manifest = {"suite_id", *FACTORS}
    missing_results = required_results - set(results.columns)
    missing_manifest = required_manifest - set(manifest.columns)
    if missing_results:
        raise ValueError(f"Experiment results missing columns: {sorted(missing_results)}")
    if missing_manifest:
        raise ValueError(f"Synthetic manifest missing columns: {sorted(missing_manifest)}")

    result_frame = results.copy()
    if "n_tests" in result_frame.columns:
        size_by_suite = manifest.set_index("suite_id")["n_tests"]
        result_sizes = result_frame["suite"].map(size_by_suite)
        if result_sizes.isna().any() or not result_frame["n_tests"].eq(result_sizes).all():
            raise ValueError("Result suite sizes do not match the synthetic manifest")
        result_frame = result_frame.drop(columns=["n_tests"])

    joined = result_frame.merge(
        manifest[["suite_id", *FACTORS]],
        left_on="suite",
        right_on="suite_id",
        how="left",
        validate="many_to_one",
    )
    if joined["suite_id"].isna().any():
        missing_suites = sorted(joined.loc[joined["suite_id"].isna(), "suite"].unique())
        raise ValueError(f"Results contain suites absent from manifest: {missing_suites}")

    joined["seed_key"] = joined["seed"].fillna("deterministic").astype(str)
    per_run = joined.groupby(
        ["suite", "algorithm", "seed_key", *FACTORS],
        as_index=False,
        dropna=False,
    ).agg(
        makespan=("makespan", "min"),
        apfdc=("apfdc", "max"),
        recall_25=("recall_25", "max"),
        recall_50=("recall_50", "max"),
        recall_75=("recall_75", "max"),
    )
    baseline = (
        per_run[per_run["algorithm"] == "unoptimized"]
        .set_index("suite")["makespan"]
    )
    if baseline.empty:
        raise ValueError("Experiment results must include the unoptimized baseline")
    per_run["baseline_makespan"] = per_run["suite"].map(baseline)
    if per_run["baseline_makespan"].isna().any():
        raise ValueError("Every result suite must have an unoptimized baseline")
    per_run["makespan_per_test"] = per_run["makespan"] / per_run["n_tests"]
    per_run["makespan_savings_pct"] = (
        1.0 - per_run["makespan"] / per_run["baseline_makespan"]
    ) * 100.0

    summaries: list[pd.DataFrame] = []
    for factor in FACTORS:
        summary = per_run.groupby(
            [factor, "algorithm"],
            as_index=False,
            dropna=False,
        ).agg(
            n_suites=("suite", "nunique"),
            n_suite_seed_runs=("suite", "size"),
            **{
                f"mean_{metric}": (metric, "mean")
                for metric in METRICS
            },
            **{
                f"sd_{metric}": (metric, "std")
                for metric in METRICS
            },
        )
        summary.insert(0, "factor", factor)
        summary = summary.rename(columns={factor: "level"})
        level_order = {level: index for index, level in enumerate(LEVEL_ORDER[factor])}
        summary["_level_order"] = summary["level"].map(level_order)
        summary = summary.sort_values(
            ["_level_order", "algorithm"]
        ).drop(columns="_level_order")
        summaries.append(summary)

    return pd.concat(summaries, ignore_index=True)


def write_report(summary: pd.DataFrame, output_path: Path) -> None:
    lines = [
        "# Synthetic Factor Sensitivity Analysis",
        "",
        "## How to read this report",
        "",
        "- Each factor is varied while results are averaged over the other three factors.",
        "- The experiment contains 81 suites: 3 sizes × 3 setup ratios × 3 sharing levels × 3 fault patterns.",
        "- Higher makespan savings (%) means less time than the original test order.",
        "- Higher APFDc and Recall mean more fault potential detected earlier.",
        "- For NSGA-II, each metric uses its best Pareto-front value per seed; these values may come from different schedules.",
        "- The generated suite data uses generator seed 42. The 10 experiment seeds vary algorithm randomness, not the generated test data.",
        "- APFDc and Recall use continuous fault-potential weights. Generated binary fault masks are not used in this experiment.",
        "- Synthetic results show sensitivity to the stated assumptions; they are not measurements of industrial systems.",
        "",
        "## Cost-aware NSGA-II by factor",
        "",
    ]
    proposed = summary[summary["algorithm"] == "cost-aware-nsga2"]
    for factor in FACTORS:
        factor_rows = proposed[proposed["factor"] == factor]
        lines.extend([
            f"### {factor.replace('_', ' ').title()}",
            "",
            "| Level | Suites | Mean makespan savings (%) | Makespan per test | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ])
        for row in factor_rows.to_dict("records"):
            lines.append(
                f"| {row['level']} | {int(row['n_suites'])} "
                f"| {row['mean_makespan_savings_pct']:.2f} "
                f"| {row['mean_makespan_per_test']:.2f} "
                f"| {row['mean_apfdc']:.3f} "
                f"| {row['mean_recall_25']:.3f} "
                f"| {row['mean_recall_50']:.3f} "
                f"| {row['mean_recall_75']:.3f} |"
            )
        lines.append("")
    lines.extend([
        "## Full results",
        "",
        "The companion CSV includes every factor level and all six approaches, plus means and standard deviations.",
        "Read `mean_makespan_per_test` alongside total makespan when comparing suite sizes, because larger suites naturally take longer.",
        "",
    ])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def write_plot(summary: pd.DataFrame, output_path: Path) -> None:
    import matplotlib.pyplot as plt

    algorithms = list(summary["algorithm"].drop_duplicates())
    fig, axes = plt.subplots(4, 2, figsize=(15, 17))
    for row_index, factor in enumerate(FACTORS):
        subset = summary[summary["factor"] == factor]
        levels = list(subset["level"].drop_duplicates())
        for column_index, metric in enumerate(
            ("makespan_savings_pct", "apfdc")
        ):
            axis = axes[row_index, column_index]
            for algorithm in algorithms:
                algorithm_rows = subset[subset["algorithm"] == algorithm]
                algorithm_rows = algorithm_rows.set_index("level").reindex(levels)
                axis.plot(
                    levels,
                    algorithm_rows[f"mean_{metric}"],
                    marker="o",
                    label=algorithm,
                )
            axis.set_title(
                f"{factor.replace('_', ' ').title()} — "
                f"{'Makespan savings (%)' if metric == 'makespan_savings_pct' else 'APFDc'}"
            )
            axis.set_xlabel(factor.replace("_", " ").title())
            axis.set_ylabel("Higher is better")
            axis.grid(alpha=0.25)
            if row_index == 0 and column_index == 0:
                axis.legend(fontsize="small")
    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", default="results/exp01_synthetic_full/exp01_raw_results.csv")
    parser.add_argument("--manifest", default="data/synthetic/synthetic_manifest.csv")
    parser.add_argument("--output-dir", default="results/synthetic_sensitivity")
    args = parser.parse_args()

    results = pd.read_csv(ROOT / args.results)
    manifest = pd.read_csv(ROOT / args.manifest)
    summary = summarize_factor_effects(results, manifest)
    output_dir = ROOT / args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "synthetic_factor_effects.csv"
    summary.to_csv(csv_path, index=False)
    write_report(summary, output_dir / "synthetic_factor_effects.md")
    write_plot(summary, output_dir / "synthetic_factor_effects.png")
    print(f"Wrote factor sensitivity results to {output_dir}")


if __name__ == "__main__":
    main()
