import pandas as pd

from src.westermo_pipeline import (
    cfg_signature,
    deduplicate_session,
    derive_sys_profile,
    normalized_setup_costs,
)


def _row(
    oid,
    tid,
    parameters,
    result,
    started,
    duration=10.0,
    path="word100",
    system="system1",
):
    return {
        "jid": "20",
        "system": system,
        "sessiontype": "N",
        "rel": "M",
        "sstarted": pd.Timestamp("2020-02-01"),
        "oid": str(oid),
        "tid": str(tid),
        "path": path,
        "parameters": parameters,
        "result": result,
        "ostarted": pd.Timestamp(started),
        "oduration": duration,
    }


def test_deduplicate_keeps_final_valid_tid_parameters_run():
    frame = pd.DataFrame([
        _row("1", "7", "pA", 0, "2020-01-01"),
        _row("2", "7", "pA", 1, "2020-01-02"),
        _row("3", "7", "pB", 0, "2020-01-03"),
        _row("4", "8", "pA", 2, "2020-01-04"),
        _row("5", "9", "pA", 3, "2020-01-05"),
    ])

    result = deduplicate_session(frame)

    assert result["oid"].tolist() == ["2", "3"]


def test_cfg_signature_uses_path_tokens_and_parameter_prefix():
    assert cfg_signature(
        "rfc/routing word100 word200",
        "serial-9600",
    ) == "word100|word200|parameter_prefix:serial"


def test_sys_profile_tracks_result_three_by_rig():
    frame = pd.DataFrame([
        _row("1", "7", "serial-9600", 3, "2020-01-01", path="word100"),
        _row("2", "7", "serial-19200", 3, "2020-01-02", path="word100"),
        _row("3", "7", "pA", 0, "2020-01-03", path="word200"),
    ])

    profile = derive_sys_profile(frame)

    assert profile.iloc[0]["unmappable_observations"] == 2
    assert profile.iloc[0]["path_tokens"] == "word100"
    assert profile.iloc[0]["parameter_prefixes"] == "serial"


def test_normalized_setup_cost_reaches_requested_suite_ratio():
    sequence = ["a", "b", "c"]
    components = {
        "a": frozenset({"rig", "one"}),
        "b": frozenset({"rig", "two"}),
        "c": frozenset({"rig", "one"}),
    }
    runtimes = {"a": 10.0, "b": 20.0, "c": 30.0}

    costs = normalized_setup_costs(sequence, components, runtimes, 0.2)

    active = frozenset()
    setup_total = 0.0
    for test_id in sequence:
        setup_total += sum(
            costs[component]
            for component in components[test_id] - active
        )
        active = components[test_id]

    assert setup_total / sum(runtimes.values()) == 0.2
