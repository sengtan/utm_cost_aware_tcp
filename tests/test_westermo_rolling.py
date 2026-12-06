import pandas as pd
import pytest

from experiments.run_westermo_rolling import (
    estimate_prior_features,
    prior_history_for_session,
    run_target_session,
    select_target_sessions,
)


def _row(
    jid,
    system,
    rel,
    sessiontype,
    started,
    oid,
    tid,
    parameters,
    result,
    duration,
):
    started = pd.Timestamp(started)
    return {
        "jid": str(jid),
        "system": system,
        "rel": rel,
        "sessiontype": sessiontype,
        "sstarted": started,
        "completed_at": started + pd.Timedelta(seconds=duration),
        "oid": str(oid),
        "tid": str(tid),
        "parameters": parameters,
        "result": result,
        "oduration": float(duration),
        "path": "word100",
        "ostarted": started,
    }


def test_prior_estimates_use_only_supplied_matching_history_and_fallbacks():
    prior = pd.DataFrame([
        _row(1, "system1", "M", "N", "2020-01-01", 1, 7, "pA", 1, 10),
        _row(1, "system1", "M", "N", "2020-01-01", 2, 7, "pA", 0, 20),
        _row(1, "system1", "M", "N", "2020-01-01", 3, 8, "pB", 0, 30),
    ])
    target = pd.DataFrame([
        _row(2, "system1", "M", "N", "2020-02-01", 11, 7, "pA", 0, 999),
        _row(2, "system1", "M", "N", "2020-02-01", 12, 7, "pZ", 1, 999),
        _row(2, "system1", "M", "N", "2020-02-01", 13, 9, "pZ", 1, 999),
    ])

    faults, runtimes, counts, levels, setup_baseline = estimate_prior_features(
        target, prior
    )

    assert faults == {"11": 0.5, "12": 0.5, "13": 1 / 3}
    assert runtimes == {"11": 15.0, "12": 15.0, "13": 20.0}
    assert counts == {"11": 2, "12": 2, "13": 3}
    assert levels == {"11": "exact", "12": "test", "13": "rig"}
    assert setup_baseline == 20.0


def test_prior_estimates_reject_history_not_available_at_target_start():
    prior = pd.DataFrame([
        _row(2, "system1", "M", "N", "2020-02-01", 2, 7, "pA", 1, 10)
    ])
    target = pd.DataFrame([
        _row(2, "system1", "M", "N", "2020-02-01", 11, 7, "pA", 0, 10)
    ])

    with pytest.raises(ValueError, match="not completed before target"):
        estimate_prior_features(target, prior)


def test_prior_history_excludes_target_future_and_other_rig_rows():
    frame = pd.DataFrame([
        _row(1, "system1", "M", "N", "2020-01-01", 1, 7, "pA", 1, 10),
        _row(2, "system1", "M", "N", "2020-02-01", 2, 7, "pA", 1, 10),
        _row(3, "system2", "M", "N", "2020-01-01", 3, 7, "pA", 1, 10),
        _row(4, "system1", "M", "I", "2020-01-01", 4, 7, "pA", 1, 10),
    ])

    prior = prior_history_for_session(
        frame, "system1", "M", pd.Timestamp("2020-02-01")
    )

    assert prior["oid"].tolist() == ["1"]


def test_prior_estimates_reject_empty_history():
    target = pd.DataFrame([
        _row(2, "system1", "M", "N", "2020-02-01", 11, 7, "pA", 1, 10)
    ])
    with pytest.raises(ValueError, match="prior history"):
        estimate_prior_features(target, pd.DataFrame(columns=target.columns))


def test_target_session_sampling_is_even_and_requires_prior_rig_history():
    rows = []
    for index in range(6):
        rows.append(_row(
            index + 1,
            "system1",
            "M",
            "N",
            f"2020-01-0{index + 1}",
            index + 1,
            index,
            "p0",
            0,
            1,
        ))
    rows.append(_row(
        7, "system2", "M", "N", "2020-01-07", 7, 7, "p0", 0, 1
    ))
    frame = pd.DataFrame(rows)

    selected = select_target_sessions(
        frame, sessions_per_system=3, min_test_instances=1
    )

    assert selected.loc[selected["system"] == "system1", "jid"].tolist() == [
        "2", "4", "6"
    ]
    assert "system2" not in set(selected["system"])


def test_target_run_records_optimizer_parameters_and_runtime():
    prior = pd.DataFrame([
        _row(1, "system1", "M", "N", "2020-01-01", 1, 7, "pA", 1, 10),
        _row(1, "system1", "M", "N", "2020-01-01", 2, 8, "pB", 0, 20),
    ])
    target = pd.DataFrame([
        _row(2, "system1", "M", "N", "2020-02-01", 11, 7, "pA", 1, 15),
        _row(2, "system1", "M", "N", "2020-02-01", 12, 8, "pB", 0, 25),
    ])

    rows = run_target_session(
        target, prior, "suite", "low", [42], pop_size=2, n_generations=1
    )
    nsga_rows = [
        row for row in rows if row["algorithm"].endswith("nsga2")
    ]

    assert nsga_rows
    assert all(row["algorithm_runtime_seconds"] >= 0 for row in rows)
    assert all(row["optimizer_pop_size"] == 2 for row in nsga_rows)
    assert all(row["optimizer_generations"] == 1 for row in nsga_rows)
    assert all(row["crossover"] == "ox" for row in nsga_rows)
    assert all(row["mutation"] == "inversion" for row in nsga_rows)
    assert all(row["crossover_probability"] == 0.9 for row in nsga_rows)
    assert all(row["mutation_probability"] == 0.5 for row in nsga_rows)
