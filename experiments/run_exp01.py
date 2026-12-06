"""EXP-01: multi-seed public-benchmark and synthetic TCP experiments."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Iterable

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.baselines import (  # noqa: E402
    cost_unaware_nsga2,
    fault_potential_greedy,
    random_prioritization,
    setup_greedy,
)
from src.cost_model import sequence_step_costs, total_makespan
from src.cost_nsga2 import run_cost_aware_nsga2
from src.metrics import apfdc, recall_at_budget, standard_time_budgets


PUBLIC_SUITES = (
    ("westermo", "data/processed/westermo_test_setup_mapping.csv",
     "tid", "median_runtime_seconds", "setup_{regime}_seconds", "failure_rate"),
    ("paintcontrol", "data/processed/paintcontrol_test_setup_mapping.csv",
     "test_name", "median_runtime_native", "setup_{regime}_native", "failure_rate"),
    ("iofrol", "data/processed/iofrol_test_setup_mapping.csv",
     "test_name", "median_runtime_native", "setup_{regime}_native", "failure_rate"),
)


def _components(value: str) -> frozenset[str]:
    if not isinstance(value, str):
        return frozenset()
    return frozenset(item for item in value.split("|") if item)


def load_public_suite(path: str, id_column: str, runtime_column: str,
                      setup_column_template: str, fault_column: str,
                      regime: str) -> tuple[list[str], dict[str, float],
                                           dict[str, frozenset[str]],
                                           dict[str, float], dict[str, float]]:
    frame = pd.read_csv(path)
    setup_column = setup_column_template.format(regime=regime)
    test_ids = [str(value) for value in frame[id_column].tolist()]
    runtimes = {
        test_id: float(row[runtime_column])
        for test_id, row in zip(test_ids, frame.to_dict("records"))
    }
    faults = {
        test_id: float(row[fault_column])
        for test_id, row in zip(test_ids, frame.to_dict("records"))
    }
    setup_value = float(frame[setup_column].iloc[0])
    components = {
        test_id: _components(row["component_ids"])
        for test_id, row in zip(test_ids, frame.to_dict("records"))
    }
    setup_costs = {
        component: setup_value
        for test_id in test_ids
        for component in components[test_id]
    }
    return test_ids, faults, components, runtimes, setup_costs


def load_synthetic_suite(test_path: str, component_path: str):
    tests = pd.read_csv(test_path)
    components_frame = pd.read_csv(component_path)
    test_ids = [str(value) for value in tests["test_id"].tolist()]
    runtimes = {
        test_id: float(row["execution_time"])
        for test_id, row in zip(test_ids, tests.to_dict("records"))
    }
    faults = {
        test_id: float(row["fault_potential"])
        for test_id, row in zip(test_ids, tests.to_dict("records"))
    }
    components = {
        test_id: _components(row["component_ids"])
        for test_id, row in zip(test_ids, tests.to_dict("records"))
    }
    setup_costs = {
        str(row["component_id"]): float(row["setup_time"])
        for row in components_frame.to_dict("records")
    }
    return test_ids, faults, components, runtimes, setup_costs


def evaluate_sequence(sequence: list[str], faults: dict[str, float],
                      components: dict[str, frozenset[str]],
                      setup_costs: dict[str, float],
                      runtimes: dict[str, float],
                      unoptimized_makespan: float) -> dict[str, float]:
    step_costs = sequence_step_costs(sequence, components, setup_costs, runtimes)
    fault_values = [faults[test_id] for test_id in sequence]
    makespan = total_makespan(sequence, components, setup_costs, runtimes)
    budgets = standard_time_budgets(unoptimized_makespan)
    return {
        "makespan": makespan,
        "apfdc": apfdc(step_costs, fault_values),
        "recall_25": recall_at_budget(step_costs, fault_values, budgets[0.25]),
        "recall_50": recall_at_budget(step_costs, fault_values, budgets[0.50]),
        "recall_75": recall_at_budget(step_costs, fault_values, budgets[0.75]),
    }


def run_suite(suite_name: str, test_ids: list[str], faults: dict[str, float],
              components: dict[str, frozenset[str]], setup_costs: dict[str, float],
              runtimes: dict[str, float], seeds: Iterable[int],
              pop_size: int, n_generations: int) -> list[dict]:
    rows: list[dict] = []
    unoptimized = test_ids
    unoptimized_makespan = total_makespan(
        unoptimized, components, setup_costs, runtimes
    )

    def add_result(algorithm: str, seed: int | None,
                   sequence: list[str], candidate: int = 0) -> None:
        metrics = evaluate_sequence(
            sequence, faults, components, setup_costs, runtimes,
            unoptimized_makespan,
        )
        rows.append({
            "suite": suite_name,
            "algorithm": algorithm,
            "seed": "" if seed is None else seed,
            "candidate": candidate,
            "n_tests": len(test_ids),
            "unoptimized_makespan": unoptimized_makespan,
            **metrics,
        })

    add_result("unoptimized", None, unoptimized)
    add_result("fault-greedy", None,
               fault_potential_greedy(test_ids, faults))
    add_result("setup-greedy", None,
               setup_greedy(test_ids, components, setup_costs, runtimes, faults))

    for seed in seeds:
        add_result("random",
                   seed,
                   random_prioritization(test_ids, seed=seed))

        unaware = cost_unaware_nsga2(
            test_ids,
            faults,
            runtimes=runtimes,
            test_components=components,
            setup_costs=setup_costs,
            pop_size=pop_size,
            n_generations=n_generations,
            seed=seed,
        )
        for candidate, sequence in enumerate(unaware):
            add_result("cost-unaware-nsga2", seed, sequence, candidate)

        aware = run_cost_aware_nsga2(
            test_ids,
            faults,
            components,
            setup_costs,
            runtimes=runtimes,
            pop_size=pop_size,
            n_generations=n_generations,
            seed=seed,
        )
        for candidate, solution in enumerate(aware.pareto_solutions):
            add_result("cost-aware-nsga2", seed, solution.sequence, candidate)
    return rows


def write_outputs(rows: list[dict], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    raw_path = output_dir / "exp01_raw_results.csv"
    pd.DataFrame(rows).to_csv(raw_path, index=False)

    frame = pd.DataFrame(rows)
    summary = frame.groupby(
        ["suite", "algorithm", "seed"], as_index=False
    ).agg(
        candidate_count=("candidate", "count"),
        mean_makespan=("makespan", "mean"),
        min_makespan=("makespan", "min"),
        mean_apfdc=("apfdc", "mean"),
        max_apfdc=("apfdc", "max"),
        mean_recall_25=("recall_25", "mean"),
        mean_recall_50=("recall_50", "mean"),
        mean_recall_75=("recall_75", "mean"),
    )
    summary.to_csv(output_dir / "exp01_seed_summary.csv", index=False)

    aggregate = frame.groupby(["suite", "algorithm"], as_index=False).agg(
        n_rows=("candidate", "count"),
        mean_makespan=("makespan", "mean"),
        min_makespan=("makespan", "min"),
        mean_apfdc=("apfdc", "mean"),
        max_apfdc=("apfdc", "max"),
        mean_recall_25=("recall_25", "mean"),
        mean_recall_50=("recall_50", "mean"),
        mean_recall_75=("recall_75", "mean"),
    )
    aggregate.to_csv(output_dir / "exp01_summary.csv", index=False)

    try:
        generate_plots(frame, output_dir)
    except Exception as exc:
        print(f"Plot generation skipped: {exc}")


def generate_plots(frame: pd.DataFrame, output_dir: Path) -> None:
    import matplotlib.pyplot as plt

    algorithms = sorted(frame["algorithm"].unique())
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    for algorithm in algorithms:
        subset = frame[frame["algorithm"] == algorithm]
        axes[0].boxplot(
            subset["makespan"].dropna(),
            positions=[algorithms.index(algorithm) + 1],
            widths=0.6,
            patch_artist=True,
        )
        axes[1].boxplot(
            subset["apfdc"].dropna(),
            positions=[algorithms.index(algorithm) + 1],
            widths=0.6,
            patch_artist=True,
        )
    axes[0].set_xticks(range(1, len(algorithms) + 1), algorithms, rotation=30, ha="right")
    axes[1].set_xticks(range(1, len(algorithms) + 1), algorithms, rotation=30, ha="right")
    axes[0].set_title("Makespan distribution")
    axes[1].set_title("APFDc distribution")
    axes[0].set_ylabel("Makespan")
    axes[1].set_ylabel("APFDc")
    fig.tight_layout()
    fig.savefig(output_dir / "exp01_algorithm_distributions.png", dpi=180)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=10)
    parser.add_argument("--seed-start", type=int, default=42)
    parser.add_argument("--pop-size", type=int, default=30)
    parser.add_argument("--generations", type=int, default=50)
    parser.add_argument("--synthetic-limit", type=int, default=81)
    parser.add_argument("--public-only", action="store_true")
    parser.add_argument("--synthetic-only", action="store_true")
    parser.add_argument("--output-dir", default="results/exp01")
    args = parser.parse_args()

    if args.seeds < 1:
        raise ValueError("seeds must be positive")
    if args.synthetic_limit < 1:
        raise ValueError("synthetic_limit must be positive")

    seeds = range(args.seed_start, args.seed_start + args.seeds)
    rows: list[dict] = []

    if not args.synthetic_only:
        for name, path, id_col, runtime_col, setup_template, fault_col in PUBLIC_SUITES:
            for regime in ("low", "medium", "high"):
                test_ids, faults, components, runtimes, setup_costs = load_public_suite(
                    str(ROOT / path), id_col, runtime_col, setup_template,
                    fault_col, regime,
                )
                suite_name = f"{name}-{regime}"
                rows.extend(run_suite(
                    suite_name, test_ids, faults, components, setup_costs,
                    runtimes, seeds, args.pop_size, args.generations,
                ))

    if not args.public_only:
        manifest = pd.read_csv(ROOT / "data/synthetic/synthetic_manifest.csv")
        for record in manifest.head(args.synthetic_limit).to_dict("records"):
            test_ids, faults, components, runtimes, setup_costs = load_synthetic_suite(
                str(ROOT / "data/synthetic" / record["test_file"]),
                str(ROOT / "data/synthetic" / record["component_file"]),
            )
            rows.extend(run_suite(
                record["suite_id"], test_ids, faults, components, setup_costs,
                runtimes, seeds, args.pop_size, args.generations,
            ))

    write_outputs(rows, ROOT / args.output_dir)
    print(
        f"EXP-01 wrote {len(rows)} result rows to "
        f"{(ROOT / args.output_dir / 'exp01_raw_results.csv').as_posix()}"
    )


if __name__ == "__main__":
    main()
