import pandas as pd

from experiments.compare_westermo_rolling import compare


def test_comparison_reduces_pareto_candidates_per_seed_before_suite_medians():
    legacy = pd.DataFrame([
        {
            "suite": "westermo-low",
            "algorithm": "cost-aware-nsga2",
            "seed": 42,
            "candidate": 0,
            "makespan": 120,
            "unoptimized_makespan": 100,
            "apfdc": 0.4,
            "recall_25": 0.3,
            "recall_50": 0.5,
            "recall_75": 0.8,
        },
        {
            "suite": "westermo-low",
            "algorithm": "cost-aware-nsga2",
            "seed": 42,
            "candidate": 1,
            "makespan": 90,
            "unoptimized_makespan": 100,
            "apfdc": 0.6,
            "recall_25": 0.4,
            "recall_50": 0.6,
            "recall_75": 0.9,
        },
    ])
    rolling = legacy.assign(
        suite="westermo-system1-jid1-low",
        setup_regime="low",
    ).copy()
    rolling["makespan"] = rolling["makespan"] + 10
    rolling["normalized_makespan"] = rolling["makespan"] / 100

    result = compare(legacy, rolling).iloc[0]

    assert result["pooled_normalized_makespan"] == 0.9
    assert result["rolling_normalized_makespan"] == 1.0
    assert result["pooled_apfdc"] == 0.6
    assert result["rolling_apfdc"] == 0.6
    assert result["rolling_sessions"] == 1
