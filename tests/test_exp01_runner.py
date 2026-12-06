from experiments.run_exp01 import (
    evaluate_sequence,
    load_synthetic_suite,
    load_public_suite,
)


def test_exp01_synthetic_loader_is_complete():
    test_ids, faults, components, runtimes, setup_costs = load_synthetic_suite(
        "data/synthetic/N50_setup-low_sharing-sparse_fault-balanced_seed42_tests.csv",
        "data/synthetic/N50_setup-low_sharing-sparse_fault-balanced_seed42_components.csv",
    )
    assert len(test_ids) == 50
    assert len(set(test_ids)) == 50
    assert set(test_ids) == set(faults)
    assert set(test_ids) == set(runtimes)
    assert set(test_ids) == set(components)
    assert all(components[test_id] for test_id in test_ids)
    assert all(setup_costs[component] >= 0 for test_id in test_ids
               for component in components[test_id])


def test_exp01_public_loader_supports_regimes():
    test_ids, faults, components, runtimes, setup_costs = load_public_suite(
        "data/processed/westermo_test_setup_mapping.csv",
        "tid",
        "median_runtime_seconds",
        "setup_{regime}_seconds",
        "failure_rate",
        "medium",
    )
    assert test_ids
    assert set(test_ids) == set(faults)
    assert set(test_ids) == set(runtimes)
    assert all(components[test_id] for test_id in test_ids)
    assert all(cost > 0 for cost in setup_costs.values())


def test_exp01_evaluate_sequence_returns_required_metrics():
    test_ids = ["A", "B"]
    faults = {"A": 0.25, "B": 0.75}
    components = {"A": frozenset({"C1"}), "B": frozenset({"C2"})}
    setup_costs = {"C1": 10.0, "C2": 10.0}
    runtimes = {"A": 5.0, "B": 5.0}
    result = evaluate_sequence(
        ["A", "B"], faults, components, setup_costs, runtimes, 40.0
    )
    assert set(result) == {
        "makespan", "apfdc", "recall_25", "recall_50", "recall_75"
    }
    assert result["makespan"] == 30.0
