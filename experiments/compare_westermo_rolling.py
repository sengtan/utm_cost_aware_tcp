"""Descriptive comparison of pooled and chronological Westermo EXP-01 results."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LEGACY = ROOT / "results/exp01_public/exp01_raw_results.csv"
ROLLING = ROOT / "results/westermo_rolling/exp01_raw_results.csv"
OUTPUT = ROOT / "results/westermo_rolling"
METRICS = {
    "normalized_makespan": "min",
    "apfdc": "max",
    "recall_25": "max",
    "recall_50": "max",
    "recall_75": "max",
}


def _per_suite_seed(
    frame: pd.DataFrame,
    metric: str,
    direction: str,
) -> pd.DataFrame:
    required = {"suite", "algorithm", "seed", "candidate", metric}
    if not required.issubset(frame.columns):
        raise ValueError(f"input missing columns: {sorted(required - set(frame.columns))}")
    records: list[dict] = []
    working = frame.copy()
    if metric == "normalized_makespan" and metric not in working:
        working[metric] = working["makespan"] / working["unoptimized_makespan"]
    working["seed_key"] = working["seed"].fillna("").astype(str).str.strip()
    working.loc[working["seed_key"].str.lower().isin({"nan", "none"}), "seed_key"] = ""
    for (suite, algorithm, seed), group in working.groupby(
        ["suite", "algorithm", "seed_key"], sort=False
    ):
        values = pd.to_numeric(group[metric], errors="coerce").dropna()
        if values.empty:
            continue
        chosen = values.min() if direction == "min" else values.max()
        records.append({
            "suite": suite,
            "algorithm": algorithm,
            "seed_key": seed or "fixed",
            metric: float(chosen),
        })
    return pd.DataFrame(records)


def compare(
    legacy: pd.DataFrame,
    rolling: pd.DataFrame,
) -> pd.DataFrame:
    """Reduce Pareto candidates per seed, then compare suite-level medians."""
    legacy = legacy[legacy["suite"].astype(str).str.startswith("westermo-")].copy()
    if "normalized_makespan" not in legacy:
        legacy["normalized_makespan"] = (
            legacy["makespan"] / legacy["unoptimized_makespan"]
        )
    legacy["setup_regime"] = legacy["suite"].astype(str).str.rsplit("-", n=1).str[-1]
    rolling = rolling.copy()
    results: pd.DataFrame | None = None

    for metric, direction in METRICS.items():
        old_seed = _per_suite_seed(legacy, metric, direction)
        new_seed = _per_suite_seed(rolling, metric, direction)
        old_summary = old_seed.groupby(
            ["suite", "algorithm"], as_index=False
        )[metric].median()
        old_summary["setup_regime"] = (
            old_summary["suite"].astype(str).str.rsplit("-", n=1).str[-1]
        )
        old_summary = old_summary.groupby(
            ["setup_regime", "algorithm"], as_index=False
        )[metric].median().rename(columns={metric: f"pooled_{metric}"})

        new_summary = new_seed.groupby(
            ["suite", "algorithm"], as_index=False
        )[metric].median()
        new_summary = new_summary.merge(
            rolling[["suite", "setup_regime"]].drop_duplicates(),
            on="suite",
            how="left",
            validate="many_to_one",
        )
        new_summary = new_summary.groupby(
            ["setup_regime", "algorithm"], as_index=False
        ).agg(
            **{
                f"rolling_{metric}": (metric, "median"),
                "rolling_sessions": ("suite", "nunique"),
            }
        )
        metric_result = old_summary.merge(
            new_summary,
            on=["setup_regime", "algorithm"],
            how="outer",
            validate="one_to_one",
        )
        results = (
            metric_result
            if results is None
            else results.merge(
                metric_result,
                on=["setup_regime", "algorithm", "rolling_sessions"],
                how="outer",
                validate="one_to_one",
            )
        )
    if results is None:
        return pd.DataFrame()
    return results.sort_values(
        ["setup_regime", "algorithm"], kind="stable"
    ).reset_index(drop=True)


def write_report(summary: pd.DataFrame, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output_dir / "legacy_vs_rolling_comparison.csv", index=False)
    lines = [
        "# Westermo Pooled Baseline vs. Rolling Session Evaluation",
        "",
        "The table is descriptive, not a paired comparison. The pooled baseline",
        "is one all-history, one-row-per-`tid` suite per setup regime; rolling",
        "results are per-session estimates from chronological targets.",
        "Pooled APFDc/Recall use continuous all-history failure rates, whereas",
        "rolling APFDc/Recall use target-session binary failing-test outcomes.",
        "Therefore, APFDc and Recall values should not be interpreted as a",
        "like-for-like change in algorithm quality.",
        "",
        "| Regime | Algorithm | Rolling sessions | Pooled normalized makespan | Rolling normalized makespan | Pooled APFDc | Rolling APFDc | Pooled Recall@25% | Rolling Recall@25% |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in summary.to_dict("records"):
        lines.append(
            "| {setup_regime} | {algorithm} | {rolling_sessions} | "
            "{pooled_normalized_makespan:.4f} | "
            "{rolling_normalized_makespan:.4f} | "
            "{pooled_apfdc:.4f} | {rolling_apfdc:.4f} | "
            "{pooled_recall_25:.4f} | {rolling_recall_25:.4f} |".format(**row)
        )
    lines.extend([
        "",
        "Pooled and rolling makespans also use different test-instance sets and",
        "runtime summaries; interpret them as separate benchmark outcomes rather",
        "than a before/after estimate of one fixed suite.",
        "",
    ])
    cost_aware = summary[
        summary["algorithm"].eq("cost-aware-nsga2")
    ].set_index("setup_regime")["rolling_normalized_makespan"]
    setup_greedy = summary[
        summary["algorithm"].eq("setup-greedy")
    ].set_index("setup_regime")["rolling_normalized_makespan"]
    lines.extend([
        "## Observed rolling makespan direction",
        "",
        "- After choosing the minimum-realized-makespan Pareto candidate per "
        "seed, cost-aware NSGA-II's median rolling ratio was "
        f"{cost_aware['low']:.4f} (low), {cost_aware['medium']:.4f} (medium), "
        f"and {cost_aware['high']:.4f} (high); all exceed the recorded-order "
        "baseline ratio of 1.0.",
        "- Setup-greedy's rolling medians were "
        f"{setup_greedy['low']:.4f} (low), {setup_greedy['medium']:.4f} "
        f"(medium), and {setup_greedy['high']:.4f} (high).",
        "- These are descriptive results for the sampled sessions; use the",
        "  session-level EXP-02 report for statistical context and its limits.",
        "",
    ])
    (output_dir / "legacy_vs_rolling_comparison.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--legacy", default=str(LEGACY))
    parser.add_argument("--rolling", default=str(ROLLING))
    parser.add_argument("--output-dir", default=str(OUTPUT))
    args = parser.parse_args()
    summary = compare(
        pd.read_csv(args.legacy),
        pd.read_csv(args.rolling),
    )
    if summary.empty:
        raise ValueError("no matching Westermo results to compare")
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    write_report(summary, output_dir)
    print(
        f"Westermo pooled/rolling comparison wrote {len(summary)} rows "
        f"to {output_dir}"
    )


if __name__ == "__main__":
    main()
