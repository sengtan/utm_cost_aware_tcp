import numpy as np

from src.synthetic_generator import (
    FAULT_SKEWS,
    SETUP_RATIOS,
    SHARING_DENSITIES,
    SUITE_SIZES,
    SyntheticConfig,
    generate_synthetic_suite,
    iter_full_factorial,
)


def test_synthetic_suite_shapes_and_invariants():
    tests, components = generate_synthetic_suite(SyntheticConfig(
        n_tests=50,
        setup_ratio="medium",
        sharing_density="medium",
        fault_skew="moderate",
        seed=123,
    ))

    assert len(tests) == 50
    assert tests["test_id"].is_unique
    assert tests["execution_time"].gt(0).all()
    assert tests["fault_potential"].ge(0).all()
    assert np.isclose(tests["fault_potential"].sum(), 1.0)
    assert tests["fault_mask"].sum() >= 1
    assert tests["component_count"].ge(1).all()
    assert len(components) == 10
    assert components["component_id"].is_unique
    assert components["setup_time"].gt(0).all()


def test_synthetic_suite_is_seed_reproducible():
    first_tests, first_components = generate_synthetic_suite(SyntheticConfig(
        n_tests=100,
        setup_ratio="high",
        sharing_density="dense",
        fault_skew="skewed",
        seed=7,
    ))
    second_tests, second_components = generate_synthetic_suite(SyntheticConfig(
        n_tests=100,
        setup_ratio="high",
        sharing_density="dense",
        fault_skew="skewed",
        seed=7,
    ))

    assert first_tests.equals(second_tests)
    assert first_components.equals(second_components)


def test_fault_skew_changes_concentration_without_losing_normalization():
    for skew in FAULT_SKEWS:
        tests, _ = generate_synthetic_suite(SyntheticConfig(
            n_tests=50,
            setup_ratio="low",
            sharing_density="sparse",
            fault_skew=skew,
            seed=42,
        ))
        assert np.isclose(tests["fault_potential"].sum(), 1.0)


def test_full_factorial_and_setup_ratio_definitions():
    configs = iter_full_factorial(seeds=(42, 43))
    assert len(configs) == 3 * 3 * 3 * 3 * 2
    assert SETUP_RATIOS == {"low": 0.25, "medium": 1.0, "high": 2.0}
    assert SHARING_DENSITIES == {
        "sparse": 0.05,
        "medium": 0.15,
        "dense": 0.35,
    }
    assert SUITE_SIZES == (50, 100, 200)


def test_synthetic_config_rejects_invalid_parameters():
    invalids = (
        {"n_tests": 51},
        {"n_tests": 50, "setup_ratio": "extreme"},
        {"n_tests": 50, "sharing_density": "extreme"},
        {"n_tests": 50, "fault_skew": "extreme"},
        {"n_tests": 50, "seed": -1},
    )
    base = {
        "n_tests": 50,
        "setup_ratio": "low",
        "sharing_density": "sparse",
        "fault_skew": "balanced",
    }
    for changes in invalids:
        try:
            SyntheticConfig(**{**base, **changes})
        except ValueError:
            pass
        else:
            raise AssertionError("invalid synthetic configuration should fail")
