"""Pareto-front compromise selection helpers for EXP-05."""

from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd


def pareto_front(frame: pd.DataFrame) -> pd.DataFrame:
    """Return prior-estimate nondominated candidates in predicted objective space."""
    required = {"predicted_makespan", "predicted_apfdc"}
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"missing Pareto columns: {missing}")

    candidates = frame[
        frame["predicted_makespan"].notna()
        & frame["predicted_apfdc"].notna()
    ].copy()
    dominated: set[int] = set()
    points = candidates.to_dict("records")
    for left, right in combinations(range(len(points)), 2):
        a = points[left]
        b = points[right]
        a_le_b = (
            float(a["predicted_makespan"]) <= float(b["predicted_makespan"])
            and float(a["predicted_apfdc"]) >= float(b["predicted_apfdc"])
        )
        b_le_a = (
            float(b["predicted_makespan"]) <= float(a["predicted_makespan"])
            and float(b["predicted_apfdc"]) >= float(a["predicted_apfdc"])
        )
        if a_le_b and (
            float(a["predicted_makespan"]) < float(b["predicted_makespan"])
            or float(a["predicted_apfdc"]) > float(b["predicted_apfdc"])
        ):
            dominated.add(candidates.index[right])
        elif b_le_a and (
            float(b["predicted_makespan"]) < float(a["predicted_makespan"])
            or float(b["predicted_apfdc"]) > float(a["predicted_apfdc"])
        ):
            dominated.add(candidates.index[left])
    return candidates.loc[~candidates.index.isin(dominated)].copy()


def compromise_selections(front: pd.DataFrame) -> dict[str, object]:
    """Select geometric-knee and nearest-ideal candidates from a Pareto front."""
    if front.empty:
        return {
            "status": "no-front",
            "knee_index": None,
            "ideal_index": None,
            "knee_distance": np.nan,
            "ideal_distance": np.nan,
        }

    point_values = front[
        ["predicted_makespan", "predicted_apfdc"]
    ].astype(float).to_numpy()
    makespan_min = point_values[:, 0].min()
    makespan_max = point_values[:, 0].max()
    apfdc_min = point_values[:, 1].min()
    apfdc_max = point_values[:, 1].max()

    m_range = makespan_max - makespan_min
    a_range = apfdc_max - apfdc_min
    if len(front) == 1 or m_range <= 1e-12 or a_range <= 1e-12:
        if len(front) == 1:
            chosen = front.index[0]
        else:
            # A degenerate front has no unique trade-off. Prefer neither
            # objective; nearest-to-ideal is a deterministic tie-break.
            normalized_makespan = (
                (point_values[:, 0] - makespan_min) / m_range
                if m_range > 1e-12
                else np.zeros(len(front))
            )
            normalized_apfdc = (
                (point_values[:, 1] - apfdc_min) / a_range
                if a_range > 1e-12
                else np.zeros(len(front))
            )
            ideal_distances = np.sqrt(
                normalized_makespan ** 2
                + (1.0 - normalized_apfdc) ** 2
            )
            chosen = front.index[int(np.argmin(ideal_distances))]
        return {
            "status": "degenerate",
            "knee_index": chosen,
            "ideal_index": chosen,
            "knee_distance": 0.0,
            "ideal_distance": 0.0,
        }

    normalized_makespan = (point_values[:, 0] - makespan_min) / m_range
    normalized_apfdc = (point_values[:, 1] - apfdc_min) / a_range

    min_makespan_index = int(np.argmin(point_values[:, 0]))
    max_apfdc_index = int(np.argmax(point_values[:, 1]))
    start = np.array([
        normalized_makespan[min_makespan_index],
        normalized_apfdc[min_makespan_index],
    ])
    end = np.array([
        normalized_makespan[max_apfdc_index],
        normalized_apfdc[max_apfdc_index],
    ])
    line = end - start
    if np.linalg.norm(line) <= 1e-12:
        ideal_distances = np.sqrt(
            normalized_makespan ** 2
            + (1.0 - normalized_apfdc) ** 2
        )
        ideal_position = int(np.argmin(ideal_distances))
        return {
            "status": "no-clear-knee",
            "knee_index": front.index[ideal_position],
            "ideal_index": front.index[ideal_position],
            "knee_distance": 0.0,
            "ideal_distance": float(ideal_distances[ideal_position]),
        }
    distances = np.empty(len(front), dtype=float)
    for position, point in enumerate(
        np.column_stack([normalized_makespan, normalized_apfdc])
    ):
        distances[position] = abs(
            np.cross(line, point - start)
        ) / np.linalg.norm(line)

    extreme_positions = {min_makespan_index, max_apfdc_index}
    interior_positions = [
        position for position in range(len(front))
        if position not in extreme_positions
    ]
    if not interior_positions:
        knee_position = int(np.argmax(distances))
        status = "no-clear-knee"
    else:
        knee_position = max(interior_positions, key=lambda position: (
            distances[position], -position
        ))
        max_distance = float(distances[knee_position])
        status = (
            "knee"
            if max_distance > 1e-12
            else "no-clear-knee"
        )

    ideal_distances = np.sqrt(
        normalized_makespan ** 2
        + (1.0 - normalized_apfdc) ** 2
    )
    ideal_position = int(np.argmin(ideal_distances))

    return {
        "status": status,
        "knee_index": front.index[knee_position],
        "ideal_index": front.index[ideal_position],
        "knee_distance": float(distances[knee_position]),
        "ideal_distance": float(ideal_distances[ideal_position]),
    }
