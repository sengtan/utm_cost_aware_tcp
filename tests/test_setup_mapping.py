from pathlib import Path

from src.setup_mapping import (
    abb_components,
    calibrated_setup_costs,
    setup_time,
    setup_times,
    westermo_components,
)


def test_westermo_components_are_deterministic_and_complete():
    components = westermo_components(
        "system96",
        "word3774 word1638",
        "p0-2",
    )
    assert components == frozenset({
        "path:word3774",
        "path:word1638",
        "rig:system96",
        "parameter:p0-2",
    })
    assert westermo_components(
        "system96",
        "word3774 word1638",
        "p0-2",
    ) == components


def test_westermo_duplicate_words_are_not_duplicate_components():
    components = westermo_components(
        "system96",
        "word3774 word3774",
        "p0-2",
    )
    assert "path:word3774" in components
    assert len(components) == 3


def test_westermo_ignores_noncanonical_path_tokens():
    components = westermo_components("system96", "foo word3774", "")
    assert components == frozenset({
        "path:word3774",
        "rig:system96",
    })


def test_abb_proxy_uses_stable_modulo_partition():
    assert abb_components("33", cluster_count=16) == frozenset({
        "abb_proxy_cluster:1"
    })
    assert abb_components("49", cluster_count=16) == abb_components(
        "33",
        cluster_count=16,
    )


def test_abb_proxy_rejects_invalid_cluster_count_and_name():
    try:
        abb_components("abc")
    except ValueError:
        pass
    else:
        raise AssertionError("non-numeric ABB name should fail")

    try:
        abb_components("1", cluster_count=0)
    except ValueError:
        pass
    else:
        raise AssertionError("zero cluster count should fail")


def test_setup_regimes_scale_median_baseline():
    assert setup_times(79.0) == {
        "low": 19.75,
        "medium": 79.0,
        "high": 158.0,
    }
    assert setup_time(100.0, "low") == 25.0


def test_setup_time_rejects_unknown_regime_and_negative_baseline():
    try:
        setup_time(79.0, "extreme")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown regime should fail")

    try:
        setup_time(-1.0, "low")
    except ValueError:
        pass
    else:
        raise AssertionError("negative baseline should fail")


def test_dec11_calibrated_setup_costs_match_suite_ratio():
    ids = ["a", "b"]
    components = {
        "a": frozenset({"rig:system1", "path:word100"}),
        "b": frozenset({"rig:system1", "path:word200"}),
    }
    runtimes = {"a": 10.0, "b": 10.0}
    costs = calibrated_setup_costs(
        ids, components, runtimes, ["a", "b"], "medium"
    )
    scale = 20.0 / 3.0
    assert costs["rig:system1"] == scale
    assert costs["path:word100"] == scale
    assert costs["path:word200"] == scale


def test_project_dependencies_and_mapping_pipeline_do_not_require_nlp():
    root = Path(__file__).resolve().parents[1]
    dependency_files = [
        (root / "requirements.txt").read_text(encoding="utf-8").lower(),
        (root / "pyproject.toml").read_text(encoding="utf-8").lower(),
    ]
    nlp_terms = ("nltk", "spacy", "transformers", "bert")
    assert not any(
        term in dependency_file
        for dependency_file in dependency_files
        for term in nlp_terms
    )
