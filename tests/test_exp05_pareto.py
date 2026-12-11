import numpy as np
import pandas as pd

from src.pareto_selection import compromise_selections, pareto_front


def test_pareto_front_selects_nondominated_tradeoff_points():
    frame = pd.DataFrame({
        "predicted_makespan": [100.0, 90.0, 95.0, 92.0],
        "predicted_apfdc": [0.4, 0.8, 0.6, 0.7],
    })
    front = pareto_front(frame)
    assert list(front.index) == [1]


def test_compromise_selects_geometric_knee_and_nearest_ideal():
    frame = pd.DataFrame({
        "predicted_makespan": [100.0, 90.0, 95.0, 92.0],
        "predicted_apfdc": [0.4, 0.8, 0.6, 0.7],
    })
    front = pareto_front(frame)
    result = compromise_selections(front)
    assert result["knee_index"] in front.index
    assert result["ideal_index"] in front.index
    assert np.isfinite(result["knee_distance"])


def test_compromise_marks_one_point_degenerate():
    front = pd.DataFrame({
        "predicted_makespan": [100.0],
        "predicted_apfdc": [0.8],
    })
    result = compromise_selections(front)
    assert result["status"] == "degenerate"
    assert result["knee_index"] == front.index[0]


def test_compromise_marks_no_clear_knee_when_front_is_range_degenerate():
    front = pd.DataFrame({
        "predicted_makespan": [100.0, 100.0],
        "predicted_apfdc": [0.7, 0.8],
    })
    result = compromise_selections(front)
    assert result["status"] == "degenerate"
