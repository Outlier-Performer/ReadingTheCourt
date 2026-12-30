"""Local data checks. Skip only when the corresponding private cache is absent."""

import json
import numpy as np
import pytest
from readingthecourt.viewer import CACHE, read_run, measurements, response


def pilot(game, window, high, low):
    directory = CACHE / ("0021500" + game)
    if not directory.exists():
        pytest.skip("Local archive cache absent")
    index = json.loads((directory / "index.json").read_bytes())
    run = max(
        (r for r in index["runs"] if window in r["windows"]), key=lambda r: r["size"]
    )
    rows = [r for r in read_run(directory, run) if low <= r[1] <= high]
    return index["stats"], measurements(rows)


def test_dallas():
    stats, data = pilot("491", "207", 82.50, 71.35)
    assert (stats["windows"], stats["empty"]) == (426, 39)
    f = data["frames"]
    assert len(f) == 282
    dt = np.diff([r["ms"] for r in f])
    assert (dt.min(), dt.max()) == (39, 42)
    first, last = [min(f, key=lambda r: abs(r["clock"] - c)) for c in (74.17, 73.58)]
    dallas = [data["ids"].index(pid) for pid in [1717, 200826, 2585, 202083, 202718]]
    bosh = data["ids"].index(2547)
    for row, expected in [(first, 2585), (last, 1717)]:
        points = np.array(row["xyz"])[:, :2]
        nearest = min(dallas, key=lambda j: np.linalg.norm(points[bosh] - points[j]))
        assert data["ids"][nearest] == expected
    xy = lambda r: np.array(r["xyz"][0][:2])
    assert np.linalg.norm(xy(last) - xy(first)) * 1000 / (
        last["ms"] - first["ms"]
    ) == pytest.approx(24.076, abs=0.001)


def test_cleveland():
    _, data = pilot("622", "17", 530.37, 509.41)
    f = data["frames"]
    assert len(f) == 525
    assert {"15", "17"} <= set(f[0]["sources"])
    assert f[0]["v"] is None
    assert f[-1]["ms"] - f[0]["ms"] == 20959


def test_indiana():
    _, data = pilot("652", "270", 3.97, 0)
    f = data["frames"]
    assert len(f) == 100 and f[-1]["clock"] == 0
    assert f[-1]["xyz"][0][2] == pytest.approx(17.8, abs=0.1)


def test_route():
    with pytest.raises(FileNotFoundError):
        response("/game/../../README.md")


def test_trailing_velocity():
    rows = [
        [t, 720, None, ["1"], [[-1, -1, t / 100, 0, 1]]] for t in (0, 39, 80, 120, 159)
    ]
    f = measurements(rows, 2)["frames"]
    assert f[1]["v"] is None and f[2]["v"] == [[10, 0]]
    assert f[-1]["acc"] == [0]
    assert measurements(rows[:1])["frames"][0]["ballSpeed"] is None
