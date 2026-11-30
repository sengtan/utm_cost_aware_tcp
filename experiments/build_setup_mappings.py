from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.setup_mapping import (
    SETUP_REGIME_FACTORS,
    abb_components,
    format_components,
    setup_times,
    westermo_components,
)

WESTERMO = (
    ROOT
    / "data"
    / "raw"
    / "westermo-test-results-dataset"
    / "data"
    / "test-results.csv"
)
ABB_DIR = ROOT / "data" / "raw" / "RETECS" / "DATA"
OUTPUT_DIR = ROOT / "data" / "processed"
REPORT = OUTPUT_DIR / "dat03_setup_component_mapping_report.md"


def build_westermo() -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(WESTERMO, sep="\t")
    actionable = df[df["result"].isin([0, 1])]
    tests = actionable.groupby("tid").agg(
        executions=("oid", "count"),
        failures=("result", "sum"),
        median_runtime_seconds=("oduration", "median"),
    )
    metadata = df.groupby("tid").agg(
        system=("system", "first"),
        path=("path", "first"),
        parameters=("parameters", "first"),
    )
    tests = tests.join(metadata)

    tests["components"] = [
        westermo_components(row["system"], row["path"], row["parameters"])
        for _, row in tests.iterrows()
    ]
    tests["component_count"] = tests["components"].map(len)
    tests["component_ids"] = tests["components"].map(format_components)
    tests["failure_rate"] = tests["failures"] / tests["executions"]

    baseline = float(df["oduration"].median())
    for regime in SETUP_REGIME_FACTORS:
        tests[f"setup_{regime}_seconds"] = setup_times(baseline)[regime]

    tests = tests.reset_index()
    tests.to_csv(
        OUTPUT_DIR / "westermo_test_setup_mapping.csv",
        index=False,
    )
    summary = {
        "test_count": int(len(tests)),
        "baseline_median_runtime_seconds": baseline,
        "component_count": int(
            len(set().union(*tests["components"].tolist()))
        ),
        "median_component_count": float(tests["component_count"].median()),
        "max_component_count": int(tests["component_count"].max()),
    }
    return tests, summary


def build_abb(name: str, filename: str) -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(ABB_DIR / filename, sep=";")
    tests = df.groupby("Name").agg(
        executions=("Id", "count"),
        failures=("Verdict", "sum"),
        median_runtime_native=("Duration", "median"),
    )
    tests["components"] = [
        abb_components(test_name, cluster_count=16)
        for test_name in tests.index
    ]
    tests["component_count"] = tests["components"].map(len)
    tests["component_ids"] = tests["components"].map(format_components)
    tests["failure_rate"] = tests["failures"] / tests["executions"]

    baseline = float(df["Duration"].median())
    for regime in SETUP_REGIME_FACTORS:
        tests[f"setup_{regime}_native"] = setup_times(baseline)[regime]

    tests = tests.reset_index().rename(columns={"Name": "test_name"})
    tests.to_csv(
        OUTPUT_DIR / f"{name}_test_setup_mapping.csv",
        index=False,
    )
    summary = {
        "test_count": int(len(tests)),
        "baseline_median_runtime_native": baseline,
        "component_count": int(
            len(set().union(*tests["components"].tolist()))
        ),
        "median_component_count": float(tests["component_count"].median()),
        "max_component_count": int(tests["component_count"].max()),
    }
    return tests, summary


def format_setup_table(baseline: float, unit: str) -> list[str]:
    lines = [
        "| Regime | Scale of median test runtime | Setup time per component |",
        "|---|---:|---:|",
    ]
    for regime, factor in SETUP_REGIME_FACTORS.items():
        lines.append(
            f"| {regime} | {factor:.2f}x | {baseline * factor:.3f} {unit} |"
        )
    return lines


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    westermo, westermo_summary = build_westermo()
    paint, paint_summary = build_abb("paintcontrol", "paintcontrol.csv")
    iofrol, iofrol_summary = build_abb("iofrol", "iofrol.csv")

    sections = [
        "# DAT-03: Public-Benchmark Setup-Component Mapping",
        "",
        "## Status",
        "",
        "- Mapping date: 2026-11-30",
        "- These are transparent augmented mappings; neither public source dataset",
        "  provides measured component setup times.",
        "- Runtime $R(T_i)$ uses observed test duration (Westermo: seconds; ABB:",
        "  RETECS native duration units).",
        "",
        "## Canonical equations",
        "",
        r"$A(T_i)$ = test component set",
        "",
        r"$C(T_i \mid T_{i-1}) = \sum_{c \in A(T_i) \setminus A(T_{i-1})} S(c)$",
        "",
        r"$R(T_i) = E(T_i)$ for public-benchmark augmentation",
        "",
        "## Westermo mapping",
        "",
        "- Primary components: every unique `wordNNNN` token in `path`.",
        "- Rig component: `rig:<system>`.",
        "- Parameter component: `parameter:<parameters>`.",
        "- $A(T_i)$ is the union of these components.",
        "- Rationale: `path` is persistent test metadata for protocol/feature",
        "  requirements; `system` identifies the test rig; `parameters` encodes",
        "  topology/configuration variants.",
        "- `parameters=p0-2` is common and therefore mostly acts as a shared",
        "  configuration component rather than a distinguishing topology.",
        "",
    ]
    sections.extend(format_setup_table(
        westermo_summary["baseline_median_runtime_seconds"],
        "seconds",
    ))
    sections.extend([
        "",
        "## ABB robotics proxy mapping",
        "",
        "- Numeric `Name` values have no semantic subsystem metadata.",
        "- $A(T_i)=\\{abb_proxy_cluster:(\\text{Name}\\bmod16)\\}$.",
        "- The 16-cluster deterministic partition is a reproducible sharing proxy;",
        "  it is not a claim that each residue represents an identified robot",
        "  subsystem or rig.",
        "- This secondary benchmark therefore has one component per test and only",
        "  transition reuse through tests in the same numeric cluster.",
        "- Use ABB for cross-domain comparability and sensitivity, not as evidence",
        "  of semantically measured ABB setup times.",
        "",
    ])
    sections.extend(format_setup_table(
        paint_summary["baseline_median_runtime_native"],
        "Paint Control native units",
    ))
    sections.extend([
        "",
        "## Generated artifacts",
        "",
        "- `westermo_test_setup_mapping.csv`: test-level Westermo components,",
        "  median duration, failure rate, and three setup costs.",
        "- `paintcontrol_test_setup_mapping.csv`: test-level ABB proxy components",
        "  and setup costs.",
        "- `iofrol_test_setup_mapping.csv`: test-level ABB proxy components",
        "  and setup costs.",
        "",
        "## Observed mapping coverage",
        "",
        "| Benchmark | Test cases | Unique components | Median components/test |",
        "|---|---:|---:|---:|",
        f"| Westermo | {westermo_summary['test_count']} | "
        f"{westermo_summary['component_count']} | "
        f"{westermo_summary['median_component_count']:.3f} |",
        f"| Paint Control | {paint_summary['test_count']} | "
        f"{paint_summary['component_count']} | "
        f"{paint_summary['median_component_count']:.3f} |",
        f"| IOF/ROL | {iofrol_summary['test_count']} | "
        f"{iofrol_summary['component_count']} | "
        f"{iofrol_summary['median_component_count']:.3f} |",
        "",
        "## Limitations",
        "",
        "- Setup values are model parameters, not measurements.",
        "- Westermo path tokens and parameter names are anonymized.",
        "- ABB component clusters are synthetic and should be reported explicitly.",
        "- The low/medium/high factors isolate sensitivity to setup-to-execution",
        "  ratio and must not be interpreted as validated hardware distributions.",
        "",
    ])

    REPORT.write_text("\n".join(sections), encoding="utf-8")
    print(REPORT)


if __name__ == "__main__":
    main()
