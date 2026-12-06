import pandas as pd

from experiments.run_exp02 import analyze, seed_observations, write_outputs
from src.statistics import (
    holm_adjust,
    vargha_delaney_a12,
    wilcoxon_signed_rank,
)


def test_vargha_delaney_a12_respects_metric_direction():
    assert vargha_delaney_a12([1.0, 2.0], [3.0, 4.0], lower_is_better=True) == 1.0
    assert vargha_delaney_a12([3.0, 4.0], [1.0, 2.0], lower_is_better=False) == 1.0
    assert vargha_delaney_a12([1.0, 3.0], [1.0, 3.0]) == 0.5


def test_wilcoxon_and_holm_edge_cases():
    statistic, p_value = wilcoxon_signed_rank([1.0, 1.0], [1.0, 1.0])
    assert statistic == 0.0
    assert p_value == 1.0
    assert holm_adjust([0.01, 0.04, 0.2]) == [0.03, 0.08, 0.2]


def test_seed_observations_use_front_extremes():
    frame = pd.DataFrame({
        "suite": ["S", "S", "S"],
        "algorithm": ["cost-aware-nsga2"] * 3,
        "seed": [42, 42, 42],
        "makespan": [100.0, 90.0, 95.0],
        "apfdc": [0.4, 0.6, 0.5],
    })
    assert seed_observations(frame, "S", "cost-aware-nsga2", "makespan", True) == {42: 90.0}
    assert seed_observations(frame, "S", "cost-aware-nsga2", "apfdc", False) == {42: 0.6}


def test_exp02_analyze_pairs_stochastic_and_fixed_baselines():
    rows = []
    for seed in range(42, 47):
        aware_makespan = 90.0 + seed
        unaware_makespan = 100.0 + seed
        random_makespan = 110.0 + seed
        rows.append({
            "suite": "S",
            "algorithm": "cost-aware-nsga2",
            "seed": seed,
            "candidate": 0,
            "makespan": aware_makespan,
            "apfdc": 0.8,
            "recall_25": 0.5,
            "recall_50": 0.7,
            "recall_75": 0.9,
        })
        rows.append({
            "suite": "S",
            "algorithm": "cost-unaware-nsga2",
            "seed": seed,
            "candidate": 0,
            "makespan": unaware_makespan,
            "apfdc": 0.7,
            "recall_25": 0.4,
            "recall_50": 0.6,
            "recall_75": 0.8,
        })
        rows.append({
            "suite": "S",
            "algorithm": "random",
            "seed": seed,
            "candidate": 0,
            "makespan": random_makespan,
            "apfdc": 0.6,
            "recall_25": 0.3,
            "recall_50": 0.5,
            "recall_75": 0.7,
        })
    for algorithm, makespan in (
        ("unoptimized", 120.0),
        ("fault-greedy", 115.0),
        ("setup-greedy", 105.0),
    ):
        rows.append({
            "suite": "S",
            "algorithm": algorithm,
            "seed": "",
            "candidate": 0,
            "makespan": makespan,
            "apfdc": 0.5,
            "recall_25": 0.2,
            "recall_50": 0.4,
            "recall_75": 0.6,
        })

    tests = analyze(pd.DataFrame(rows))
    assert set(tests["baseline"]) == {
        "random",
        "cost-unaware-nsga2",
        "unoptimized",
        "fault-greedy",
        "setup-greedy",
    }
    assert set(tests["test"]) == {
        "wilcoxon_signed_rank",
        "mann_whitney_u",
    }
    assert len(tests) == 5 * 5


def test_rolling_report_states_post_hoc_and_dependence_limits(tmp_path):
    rows = []
    for seed, makespan in ((42, 90.0), (43, 95.0)):
        rows.append({
            "suite": "session-low",
            "setup_regime": "low",
            "history_observations": 20,
            "algorithm": "cost-aware-nsga2",
            "seed": seed,
            "candidate": 0,
            "makespan": makespan,
            "apfdc": 0.6,
            "recall_25": 0.5,
            "recall_50": 0.7,
            "recall_75": 0.9,
        })
    rows.append({
        "suite": "session-low",
        "setup_regime": "low",
        "history_observations": 20,
        "algorithm": "unoptimized",
        "seed": "",
        "candidate": 0,
        "makespan": 100.0,
        "apfdc": 0.5,
        "recall_25": 0.4,
        "recall_50": 0.6,
        "recall_75": 0.8,
    })

    write_outputs(pd.DataFrame(rows), tmp_path)
    report = (tmp_path / "exp02_report.md").read_text(encoding="utf-8")

    assert "post-hoc frontier summary" in report
    assert "share training history" in report
    assert "one fixed baseline observation" in report
