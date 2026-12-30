"""Analytic synthetic paths and one optional private-archive regression."""

import numpy as np
import pytest
from readingthecourt.geometry import gap_contributions
from research.experiments.closeout import endpoint_changes


def test_fixed_and_minimum_changes_can_disagree():
    gaps = [[3, 8], [5, 6], [7, 4]]
    np.testing.assert_allclose(endpoint_changes(gaps, 0, 2, 0), [[4, -4, 1]])
    with pytest.raises(ValueError):
        endpoint_changes(gaps, 0, 2, 1)


def test_endpoint_grid_uses_all_opponents():
    gaps = [[10, 8, 2], [11, 8, 3], [12, 9, 4], [13, 10, 3], [14, 11, 4], [15, 12, 5]]
    delta = endpoint_changes(gaps, 1, 4, 1)
    assert delta.shape == (9, 4)
    assert (delta[:, -1].min(), delta[:, -1].max()) == (-1, 3)


def test_opposite_motion():
    r, d = gap_contributions([[0, 0], [1, 0]], [[8, 0], [6, 0]])
    np.testing.assert_allclose([r, d], [[-1], [-2]])


def test_curve_identity_and_mirrors():
    rng = np.random.default_rng(44)
    a, b = rng.normal(size=(2, 50, 2))
    r, d = gap_contributions(a, b)
    np.testing.assert_allclose(
        r + d, np.diff(np.linalg.norm(b - a, axis=1)), atol=1e-12
    )
    np.testing.assert_allclose(gap_contributions(a * [-1, 1], b * [-1, 1]), (r, d))
    np.testing.assert_allclose(gap_contributions(b, a), (d, r))


def test_parallel_motion_and_undefined():
    r, d = gap_contributions([[0, 0], [1, 0]], [[2, 0], [3, 0]])
    np.testing.assert_allclose(r + d, 0)
    with pytest.raises(ValueError):
        gap_contributions([[0, 0], [0, 0]], [[0, 0], [0, 0]])


def test_bosh_timing():
    from readingthecourt.viewer import CACHE

    if not (CACHE / "0021500491").exists():
        pytest.skip("Private Miami archive unavailable")
    from research.experiments.check_pilots import interval, xy

    frames = interval("0021500491", "207", 82.50, 71.35)
    a, b = [next(i for i, r in enumerate(frames) if r[1] == t) for t in (74.17, 73.58)]
    paths = {
        pid: np.array([xy(r, pid) for r in frames])
        for pid in (2547, 1717, 2585, 200826, 202083, 202718)
    }
    gaps = np.column_stack(
        [np.linalg.norm(paths[2547] - paths[p], axis=1) for p in paths if p != 2547]
    )
    for h, wider in enumerate([1, 9, 24, 44]):
        changes = endpoint_changes(gaps, a, b, h)
        assert (changes[:, -1] > 0).sum() == wider
        assert (changes[:, 0] < 0).all() and (changes[:, 1] > 0).all()
    r, d = gap_contributions(paths[2547][a : b + 1], paths[1717][a : b + 1])
    np.testing.assert_allclose([r.sum(), d.sum()], [-0.10757, -2.1804], atol=0.0001)
