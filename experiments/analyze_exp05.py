"""EXP-05: prior-only Pareto knee and compromise analysis."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.pareto_selection import compromise_selections, pareto_front  # noqa: E402


def parse_suite(suite: str) -> tuple[str, str]:
    match = re.match(r"^westermo-(.+)-(low|medium|high)$", str(suite))
    if match:
        return match.group(1), match.group(2)
    return str(suite), "all"


def write_outputs(raw_results: pd.DataFrame, output_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    required = {
        "suite", "algorithm", "seed", "candidate", "target_failures",
        "predicted_makespan", "predicted_apfdc",
        "makespan", "apfdc", "recall_25", "recall_50", "recall_75",
    }
    missing = sorted(required.difference(raw_results.columns))
    if missing:
        raise ValueError(f"missing EXP-05 columns: {missing}")

    selections: list[dict] = []
    realized: list[dict] = []
    aware = raw_results[
        raw_results["algorithm"].eq("cost-aware-nsga2")
    ].copy()

    baselines = ("unoptimized", "setup-greedy", "fault-greedy")
    plot_dir = output_dir / "pareto_plots"
    plot_dir.mkdir(parents=True, exist_ok=True)

    for suite in sorted(raw_results["suite"].dropna().unique()):
        suite_frame = raw_results[raw_results["suite"].eq(suite)]
        base_name, regime = parse_suite(suite)
        target_failures = float(suite_frame["target_failures"].dropna().iloc[0])
        suite_aware = aware[aware["suite"].eq(suite)]
        for seed_value in sorted(
            suite_aware["seed"].dropna().astype(float).astype(int).unique()
        ):
            seed_frame = suite_aware[
                suite_aware["seed"].astype(float).eq(seed_value)
            ]
            front = pareto_front(seed_frame)
            compromise = compromise_selections(front)
            knee_index = compromise["knee_index"]
            ideal_index = compromise["ideal_index"]

            minimum_makespan_index = (
                seed_frame["predicted_makespan"].idxmin()
                if not seed_frame.empty
                else None
            )
            maximum_apfdc_index = (
                seed_frame["predicted_apfdc"].idxmax()
                if not seed_frame.empty
                else None
            )

            def row_at(index: object) -> pd.Series | None:
                if index is None:
                    return None
                return seed_frame.loc[index]

            knee = row_at(knee_index)
            ideal = row_at(ideal_index)
            minimum_makespan = row_at(minimum_makespan_index)
            maximum_apfdc = row_at(maximum_apfdc_index)

            selections.append({
                "suite": suite,
                "session": base_name,
                "setup_regime": regime,
                "seed": seed_value,
                "target_failures": target_failures,
                "front_size": len(front),
                "knee_status": compromise["status"],
                "knee_candidate": (
                    None if knee is None else int(knee["candidate"])
                ),
                "knee_distance": compromise["knee_distance"],
                "nearest_ideal_candidate": (
                    None if ideal is None else int(ideal["candidate"])
                ),
                "nearest_ideal_distance": compromise["ideal_distance"],
                "minimum_predicted_makespan_candidate": (
                    None if minimum_makespan is None
                    else int(minimum_makespan["candidate"])
                ),
                "maximum_predicted_apfdc_candidate": (
                    None if maximum_apfdc is None
                    else int(maximum_apfdc["candidate"])
                ),
            })

            policy_frames = {
                "geometric-knee": knee,
                "nearest-ideal": ideal,
                "minimum-predicted-makespan": minimum_makespan,
                "maximum-predicted-apfdc": maximum_apfdc,
            }
            for baseline in baselines:
                baseline_rows = suite_frame[
                    suite_frame["algorithm"].eq(baseline)
                ]
                if not baseline_rows.empty:
                    policy_frames[baseline] = baseline_rows.iloc[0]

            for policy, policy_row in policy_frames.items():
                if policy_row is None:
                    continue
                realized.append({
                    "suite": suite,
                    "session": base_name,
                    "setup_regime": regime,
                    "seed": seed_value,
                    "target_failures": target_failures,
                    "policy": policy,
                    "normalized_makespan": (
                        float(policy_row["normalized_makespan"])
                        if "normalized_makespan" in policy_row
                        else float(policy_row["makespan"])
                        / float(suite_frame["unoptimized_makespan"].iloc[0])
                    ),
                    "realized_makespan": float(policy_row["makespan"]),
                    "realized_apfdc": (
                        None if target_failures <= 0
                        else float(policy_row["apfdc"])
                    ),
                    "realized_recall_25": (
                        None if target_failures <= 0
                        else float(policy_row["recall_25"])
                    ),
                })

            if front.empty:
                continue
            plt.figure(figsize=(7, 5))
            plt.scatter(
                front["predicted_makespan"],
                front["predicted_apfdc"],
                s=45,
                label="Pareto candidates",
            )
            sorted_front = front.sort_values("predicted_makespan")
            plt.plot(
                sorted_front["predicted_makespan"],
                sorted_front["predicted_apfdc"],
                color="tab:blue",
                alpha=0.7,
            )
            if knee is not None:
                plt.scatter(
                    [knee["predicted_makespan"]],
                    [knee["predicted_apfdc"]],
                    marker="*", s=220, color="tab:red", label="Geometric knee",
                )
            if ideal is not None:
                plt.scatter(
                    [ideal["predicted_makespan"]],
                    [ideal["predicted_apfdc"]],
                    marker="D", s=90, color="tab:green",
                    label="Nearest ideal",
                )
            plt.xlabel("Predicted makespan (lower is better)")
            plt.ylabel("Predicted APFDc (higher is better)")
            plt.title(f"{suite} | seed {seed_value}")
            plt.grid(alpha=0.25)
            plt.legend(fontsize=8)
            plt.tight_layout()
            safe_suite = re.sub(r"[^A-Za-z0-9_.-]+", "_", suite)
            plt.savefig(plot_dir / f"{safe_suite}_seed_{seed_value}.png", dpi=120)
            plt.close()

    selection_frame = pd.DataFrame(selections)
    realized_frame = pd.DataFrame(realized)
    output_dir.mkdir(parents=True, exist_ok=True)
    selection_frame.to_csv(output_dir / "exp05_candidate_selections.csv", index=False)
    realized_frame.to_csv(output_dir / "exp05_realized_metrics.csv", index=False)

    summary = pd.DataFrame()
    if not realized_frame.empty:
        summary = realized_frame.groupby(
            ["setup_regime", "policy"], as_index=False
        ).agg(
            n_rows=("suite", "size"),
            mean_realized_normalized_makespan=("normalized_makespan", "mean"),
            median_realized_normalized_makespan=("normalized_makespan", "median"),
            mean_realized_apfdc=("realized_apfdc", "mean"),
            median_realized_apfdc=("realized_apfdc", "median"),
        )
    summary.to_csv(output_dir / "exp05_summary.csv", index=False)

    stability = pd.DataFrame()
    if not selection_frame.empty:
        stability = selection_frame.groupby(
            ["session", "setup_regime"], as_index=False
        ).agg(
            n_seeds=("seed", "nunique"),
            front_size_median=("front_size", "median"),
            knee_agreement_count=("knee_candidate", "nunique"),
            ideal_agreement_count=("nearest_ideal_candidate", "nunique"),
            degeneracy_count=("knee_status", lambda values: int(
                values.isin(["degenerate", "no-clear-knee"]).sum()
            )),
        )
    stability.to_csv(output_dir / "exp05_selection_stability.csv", index=False)

    report_lines = [
        "# EXP-05 Pareto Knee / Compromise Analysis",
        "",
        "## Method",
        "",
        "- Candidate front: Pareto-nondominated `cost-aware-nsga2` candidates in prior-only predicted makespan (minimize) and predicted APFDc (maximize).",
        "- Within each `(session, regime, seed)` front, normalize both objectives to `[0, 1]`.",
        "- Primary knee: maximum perpendicular distance from the line joining the normalized minimum-makespan and maximum-APFDc extremes.",
        "- Sensitivity check: nearest normalized ideal point `(0, 1)`.",
        "- A one-point or range-degenerate front is marked degenerate; fronts with no interior non-extreme point or zero perpendicular distance are marked no-clear-knee.",
        "- Selection is prior-only. Realized target metrics are reported only after selection.",
        "- Zero-failure target sessions are excluded from APFDc and Recall, but retained for makespan.",
        "",
        "## Rig/session dependence",
        "",
        "- Rows from the 45 chronologically sampled Westermo sessions are not independent: adjacent sessions and setup regimes can share prior-history data.",
        "- Reported stability and distributions are descriptive; no unique operational maximum is claimed.",
        "",
    ]
    if not summary.empty:
        report_lines.extend([
            "## Regime summary",
            "",
            "| Regime | Policy | N | Mean normalized makespan | Median normalized makespan | Mean realized APFDc | Median realized APFDc |",
            "|---|---|---:|---:|---:|---:|---:|",
        ])
        for row in summary.to_dict("records"):
            apfdc_mean = row["mean_realized_apfdc"]
            apfdc_median = row["median_realized_apfdc"]
            report_lines.append(
                f"| {row['setup_regime']} | {row['policy']} | {int(row['n_rows'])} "
                f"| {row['mean_realized_normalized_makespan']:.6f} "
                f"| {row['median_realized_normalized_makespan']:.6f} "
                f"| {'' if pd.isna(apfdc_mean) else f'{apfdc_mean:.6f}'} "
                f"| {'' if pd.isna(apfdc_median) else f'{apfdc_median:.6f}'} |"
            )
    if not selection_frame.empty:
        knee_ideal_agreement = int(
            (selection_frame["knee_candidate"]
             == selection_frame["nearest_ideal_candidate"]).sum()
        )
        status_counts = selection_frame.groupby(
            ["setup_regime", "knee_status"], as_index=False
        ).size()
        status_text = ", ".join(
            f"{row['setup_regime']}={row['knee_status']}:{int(row['size'])}"
            for row in status_counts.to_dict("records")
        )
        report_lines.extend([
            "",
            "## Selection stability",
            "",
            f"- Knee/ideal candidate agreement: {knee_ideal_agreement} / "
            f"{len(selection_frame)} selections "
            f"({knee_ideal_agreement / len(selection_frame):.1%}).",
            f"- Front status counts: {status_text}.",
            "- Candidate IDs are seed-local; stability should be interpreted "
            "through realized-metric distributions and unique candidate counts "
            "in `exp05_selection_stability.csv`, not as a claim of identical "
            "orders across rigs.",
        ])
    (output_dir / "exp05_report.md").write_text(
        "\n".join(report_lines) + "\n",
        encoding="utf-8",
    )
    return selection_frame, realized_frame


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--raw",
        default="results/westermo_exp04_prior_only/exp01_raw_results.csv",
    )
    parser.add_argument(
        "--output-dir",
        default="results/exp05_pareto_knee",
    )
    args = parser.parse_args()
    raw_path = Path(args.raw)
    if not raw_path.is_absolute():
        raw_path = ROOT / raw_path
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    frame = pd.read_csv(raw_path)
    selections, realized = write_outputs(frame, output_dir)
    print(
        f"EXP-05 wrote {len(selections)} selections and "
        f"{len(realized)} realized policy rows to {output_dir}"
    )


if __name__ == "__main__":
    main()
