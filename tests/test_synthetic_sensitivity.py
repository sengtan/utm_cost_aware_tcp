import pandas as pd
import pytest

from experiments.analyze_synthetic_sensitivity import summarize_factor_effects


def test_sensitivity_summary_uses_pareto_endpoints_and_baseline_savings():
    manifest = pd.DataFrame([
        {
            "suite_id": "N50_setup-low_sharing-sparse_fault-balanced_seed42",
            "n_tests": 50,
            "setup_ratio": "low",
            "sharing_density": "sparse",
            "fault_skew": "balanced",
        },
    ])
    results = pd.DataFrame([
        {
            "suite": manifest.iloc[0]["suite_id"],
            "algorithm": "unoptimized",
            "seed": None,
            "makespan": 100.0,
            "apfdc": 0.4,
            "recall_25": 0.2,
            "recall_50": 0.4,
            "recall_75": 0.8,
        },
        {
            "suite": manifest.iloc[0]["suite_id"],
            "algorithm": "cost-aware-nsga2",
            "seed": 42,
            "makespan": 70.0,
            "apfdc": 0.5,
            "recall_25": 0.3,
            "recall_50": 0.5,
            "recall_75": 0.8,
        },
        {
            "suite": manifest.iloc[0]["suite_id"],
            "algorithm": "cost-aware-nsga2",
            "seed": 42,
            "makespan": 80.0,
            "apfdc": 0.7,
            "recall_25": 0.4,
            "recall_50": 0.7,
            "recall_75": 0.9,
        },
    ])

    summary = summarize_factor_effects(results, manifest)
    selected = summary[
        (summary["factor"] == "setup_ratio")
        & (summary["algorithm"] == "cost-aware-nsga2")
    ].iloc[0]

    assert selected["mean_makespan_savings_pct"] == pytest.approx(30.0)
    assert selected["mean_makespan_per_test"] == pytest.approx(1.4)
    assert selected["mean_apfdc"] == pytest.approx(0.7)
    assert selected["mean_recall_25"] == pytest.approx(0.4)


def test_sensitivity_summary_rejects_missing_unoptimized_baseline():
    manifest = pd.DataFrame([
        {
            "suite_id": "suite",
            "n_tests": 50,
            "setup_ratio": "low",
            "sharing_density": "sparse",
            "fault_skew": "balanced",
        },
    ])
    results = pd.DataFrame([
        {
            "suite": "suite",
            "algorithm": "random",
            "seed": 42,
            "makespan": 80.0,
            "apfdc": 0.5,
            "recall_25": 0.2,
            "recall_50": 0.4,
            "recall_75": 0.7,
        },
    ])

    with pytest.raises(ValueError, match="unoptimized baseline"):
        summarize_factor_effects(results, manifest)
