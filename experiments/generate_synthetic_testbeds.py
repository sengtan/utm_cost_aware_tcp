import argparse
import json
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.synthetic_generator import (
    iter_full_factorial,
    suite_summary,
    generate_synthetic_suite,
)

OUTPUT_DIR = ROOT / "data" / "synthetic"
MANIFEST = OUTPUT_DIR / "synthetic_manifest.csv"
SUMMARY = OUTPUT_DIR / "synthetic_summary.json"
REPORT = OUTPUT_DIR / "synthetic_testbed_report.md"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate parameterized synthetic TCP testbeds.",
    )
    parser.add_argument("--seed", type=int, action="append", default=None)
    args = parser.parse_args()

    seeds = tuple(args.seed) if args.seed is not None else (42,)
    configs = iter_full_factorial(seeds=seeds)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    manifest: list[dict] = []
    suite_summaries: list[dict] = []
    all_tests: list[pd.DataFrame] = []
    all_components: list[pd.DataFrame] = []

    for config in configs:
        tests, components = generate_synthetic_suite(config)
        summary = suite_summary(tests, components)

        suite_summaries.append(summary)
        manifest.append({
            "suite_id": config.suite_id(),
            "n_tests": config.n_tests,
            "setup_ratio": config.setup_ratio,
            "sharing_density": config.sharing_density,
            "fault_skew": config.fault_skew,
            "seed": config.seed,
            "test_file": f"{config.suite_id()}_tests.csv",
            "component_file": f"{config.suite_id()}_components.csv",
        })
        tests.to_csv(
            OUTPUT_DIR / f"{config.suite_id()}_tests.csv",
            index=False,
        )
        components.to_csv(
            OUTPUT_DIR / f"{config.suite_id()}_components.csv",
            index=False,
        )
        all_tests.append(tests)
        all_components.append(components)

    pd.DataFrame(manifest).to_csv(MANIFEST, index=False)
    SUMMARY.write_text(
        json.dumps(suite_summaries, indent=2),
        encoding="utf-8",
    )

    REPORT.write_text(
        "\n".join([
            "# DAT-04: Parameterized Synthetic Testbed Generator",
            "",
            "## Status",
            "",
            "- This report describes a synthetic sensitivity-test generator.",
            "- It has known ground-truth component structure and no claims of",
            "  physical measurement or industrial distribution.",
            "",
            "## Factorial design",
            "",
            "- Suite sizes: 50, 100, 200 tests.",
            "- Setup-to-execution ratios: low=0.25x, medium=1x, high=2x.",
            "- Sharing density: sparse=0.05, medium=0.15, dense=0.35 membership",
            "  probability per component.",
            "- Fault-potential skew: balanced, moderate, and highly skewed.",
            "",
            "## Generated artifacts",
            "",
            "- `synthetic_manifest.csv`: one row per generated suite.",
            "- `synthetic_summary.json`: numerical invariants and suite summaries.",
            "- `<suite_id>_tests.csv`: test execution time, fault potential, binary",
            "  fault mask, and serialized component set.",
            "- `<suite_id>_components.csv`: component setup times.",
            "",
            "## Experiment use",
            "",
            "- EXP-01/EXP-03 use continuous normalized fault-potential weights for APFDc and Recall; the generated binary fault mask is not used.",
            "- EXP-03 evaluates all 81 suites across 10 algorithm seeds (42-51), population 20, and 20 generations.",
            "- Factor summaries are marginal averages over the other three factors and are sensitivity results, not industrial measurements.",
            "",
            "## Interpretation",
            "",
            "- Component setup costs are varied relative to median synthetic execution",
            "  time to isolate makespan sensitivity.",
            "- Fault-potential values are normalized Dirichlet samples.",
            "- Binary fault masks are available as generated data but are not used",
            "  by the current EXP-01/EXP-03 metrics.",
            "- Shared components are sampled independently with the selected probability;",
            "  each test is guaranteed at least one component.",
            "",
        ]),
        encoding="utf-8",
    )
    print(f"Generated {len(configs)} synthetic suites")
    print(f"Manifest: {MANIFEST}")


if __name__ == "__main__":
    main()
