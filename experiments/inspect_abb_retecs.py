import ast
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "raw" / "RETECS" / "DATA"
REPORT = ROOT / "data" / "processed" / "abb_retecs_inspection_report.md"


DATASETS = {
    "paintcontrol": DATA_DIR / "paintcontrol.csv",
    "iofrol": DATA_DIR / "iofrol.csv",
}


def describe(values: pd.Series) -> dict[str, float]:
    quantiles = values.quantile([0.25, 0.50, 0.75, 0.95, 0.99])
    return {
        "min": float(values.min()),
        "p25": float(quantiles.loc[0.25]),
        "median": float(quantiles.loc[0.50]),
        "mean": float(values.mean()),
        "p75": float(quantiles.loc[0.75]),
        "p95": float(quantiles.loc[0.95]),
        "p99": float(quantiles.loc[0.99]),
        "max": float(values.max()),
    }


def format_stats(stats: dict[str, float]) -> str:
    return (
        f"min={stats['min']:.3f}, P25={stats['p25']:.3f}, median={stats['median']:.3f}, "
        f"mean={stats['mean']:.3f}, P75={stats['p75']:.3f}, P95={stats['p95']:.3f}, "
        f"P99={stats['p99']:.3f}, max={stats['max']:.3f}"
    )


def inspect_dataset(name: str, path: Path) -> str:
    df = pd.read_csv(path, sep=";")
    cycles = df.groupby("Cycle").agg(
        suite_size=("Id", "size"),
        unique_tests=("Name", "nunique"),
        failures=("Verdict", "sum"),
        failure_rate=("Verdict", "mean"),
        duration_sum=("Duration", "sum"),
    )
    tests = df.groupby("Name").agg(
        executions=("Cycle", "count"),
        cycles=("Cycle", "nunique"),
        failures=("Verdict", "sum"),
        failure_rate=("Verdict", "mean"),
        median_duration=("Duration", "median"),
    )
    history_lengths = df["LastResults"].dropna().apply(
        lambda value: len(ast.literal_eval(value))
    )

    lines = [
        f"## {name}",
        "",
        f"- Rows: {len(df):,}",
        f"- Unique test names: {df['Name'].nunique():,}",
        f"- Unique execution IDs: {df['Id'].nunique():,}",
        f"- Cycles: {df['Cycle'].nunique():,} (range {df['Cycle'].min()}-{df['Cycle'].max()})",
        f"- Overall failures: {int(df['Verdict'].sum()):,} / {len(df):,} "
        f"({df['Verdict'].mean():.2%})",
        f"- Missing values: {int(df.isna().sum().sum())}",
        f"- Duplicate execution IDs: {int(df['Id'].duplicated().sum())}",
        f"- Duration (dataset-native units): {format_stats(describe(df['Duration']))}",
        f"- Per-cycle suite size: {format_stats(describe(cycles['suite_size']))}",
        f"- Per-cycle unique tests: {format_stats(describe(cycles['unique_tests']))}",
        f"- Per-cycle failures: {format_stats(describe(cycles['failures']))}",
        f"- Cycles with >=1 failure: {int((cycles['failures'] > 0).sum())}",
        f"- Cycles with zero failures: {int((cycles['failures'] == 0).sum())}",
        f"- Per-cycle observed makespan (sum of Duration): "
        f"{format_stats(describe(cycles['duration_sum']))}",
        f"- Executions per test: {format_stats(describe(tests['executions']))}",
        f"- Tests with zero observed failures: "
        f"{int((tests['failures'] == 0).sum())}",
        f"- Tests failing in every observed execution: "
        f"{int((tests['failures'] == tests['executions']).sum())}",
        f"- Test-level observed failure rate: "
        f"{format_stats(describe(tests['failure_rate']))}",
        f"- Parsed LastResults history length: "
        f"{format_stats(describe(history_lengths))}",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    sections = [
        "# ABB Robotics RETECS Dataset Inspection",
        "",
        "## Provenance",
        "",
        "- Primary source: `mregorova/RETECS`, commit "
        "`9980ab6035f7a961c56e3b33e202bf2c18d15e6f`",
        "- License: MIT (RETECS repository)",
        "- Inspection date: 2026-11-30",
        "- Files inspected:",
        "  - `DATA/paintcontrol.csv`",
        "  - `DATA/iofrol.csv`",
        "- Confirmation source: `AsmarMuqeet/BootQA`, commit "
        "`3569aebf5f0f240d49ef0e820fd9af8c2d27f26f3`",
        "",
        "BootQA's `code/dataset/*.csv` files contain only derived test `time` and "
        "`rate` fields, not the RETECS execution histories. Paint Control contains "
        "89 derived tests and IOF/ROL contains 1,941; the Paint Control and "
        "IOF/ROL values match the unique-test median duration aggregates and "
        "observed failure-rate aggregates from RETECS.",
        "",
    ]
    for name, path in DATASETS.items():
        sections.append(inspect_dataset(name, path))

    sections.extend([
        "## Suitability for this study",
        "",
        "- Both datasets provide test execution durations and historical/future "
        "pass-fail verdicts in repeated CI cycles.",
        "- Neither CSV contains native hardware setup components, rig identifiers, "
        "or setup-time measurements.",
        "- `Name` is only a numeric test identifier; `Id` identifies executions.",
        "- Therefore, ABB remains suitable for full-suite TCP evaluation and "
        "augmentation with transparent setup-component mappings, but it does not "
        "provide a defensible components field without synthetic or inferred "
        "mapping (to be documented in DAT-03).",
        "- The unit of `Duration` is not stated in the RETECS data documentation; "
        "all calculations use the raw dataset-native numeric values consistently.",
        "",
    ])

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(sections), encoding="utf-8")
    print(REPORT)


if __name__ == "__main__":
    main()
