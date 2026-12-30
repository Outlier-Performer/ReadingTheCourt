"""All observations in this file are synthetic."""

import pytest
import numpy as np
from readingthecourt.ingestion import parse, segments
from readingthecourt.geometry import (
    velocity,
    acceleration,
    rim_components,
    distance,
    lane_clearance,
    closing_speed,
)


def moment(ms=100, period=1):
    rows = [[-1, -1, 1, 2, 3]] + [[i // 5, i, 5, 6, 0] for i in range(10)]
    return [period, ms, 720, None, None, rows]


def fixture(*windows):
    return parse(
        dict(
            gameid="0001",
            gamedate="synthetic",
            events=[dict(eventId=str(i), moments=w) for i, w in enumerate(windows)],
        )
    )


def test_empty_reordered_and_repeat():
    other = moment()
    other[5].reverse()
    g = fixture([], [moment(), moment()], [other])
    assert g.game_id == "0001" and g.empty == ["0"]
    assert g.frames[0].sources == ["1", "1", "2"] and g.repeats == 2
    assert g.frames[0].ms == 100 and not g.frames[0].flags


@pytest.mark.parametrize("index", [2, 3, 4, 5])
def test_conflicts_never_return_to_timeline(index):
    bad = moment()
    if index == 5:
        bad[5][0][2] += 1
    else:
        bad[index] = 123
    g = fixture([moment()], [bad], [moment()])
    assert not g.frames and len(g.conflicts[1, 100]) == 3


@pytest.mark.parametrize("index,flag", [(0, "missing_ball"), (3, "player_count")])
def test_missing(index, flag):
    bad = moment(140)
    bad[5].pop(index)
    g = fixture([moment(), bad, moment(180)])
    assert flag in g.frames[1].flags
    assert [len(r) for r in segments(g.frames)] == [1, 1]


def test_sort_period_gap_substitution():
    sub = moment(300)
    sub[5][1][1] = 55
    g = fixture([moment(140), moment(100), moment(260), sub, moment(300, 2), []])
    assert [len(r) for r in segments(g.frames)] == [2, 1, 1, 1]
    assert g.rejected == [("0", 5, "invalid_layout")]


def test_duplicate_and_bad_coordinates():
    m = moment()
    m[5][-1] = m[5][-2]
    m[5][0][2] = None
    assert {"duplicate_id", "coordinates"} <= set(fixture([m]).frames[0].flags)


def test_irregular_time():
    t = np.array([0, 0.039, 0.080, 0.12, 0.16])
    x = np.column_stack([3 * t, 4 * t])
    np.testing.assert_allclose(velocity(t, x), np.tile([3, 4], (4, 1)))
    np.testing.assert_allclose(acceleration(t, x**2), np.tile([18, 32], (3, 1)))
    assert not velocity(t, 0 * x).any()
    with pytest.raises(ValueError):
        velocity([0, 0], x[:2])


def test_geometry():
    assert distance([0, 0], [3, 4]) == distance([94, 0], [91, 4]) == 5
    assert rim_components([0, 0], [2, -3], [10, 0]) == (2, -3)
    assert closing_speed([0, 0], [10, 0], [4, 0], [1, 0]) == 3
    np.testing.assert_allclose(
        lane_clearance([0, 0], [10, 0], [[5, 3], [13, 4]]), [3, 5]
    )
    with pytest.raises(ValueError):
        lane_clearance([0, 0], [0, 0], [1, 1])
