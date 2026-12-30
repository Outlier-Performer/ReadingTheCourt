"""Court vectors in feet, time in seconds. No inferred possession or intent."""

import numpy as np


def displacement(start, end):
    return np.asarray(end, float) - np.asarray(start, float)


def speed(v):
    return np.linalg.norm(v, axis=-1)


def distance(a, b):
    return speed(displacement(a, b))


def velocity(seconds, positions):
    """Average velocity on each interval, available at its right endpoint."""
    t = np.asarray(seconds, float)
    x = np.asarray(positions, float)
    dt = np.diff(t)
    if (
        t.ndim != 1
        or x.ndim < 2
        or len(t) != len(x)
        or not np.isfinite(t).all()
        or np.any(dt <= 0)
    ):
        raise ValueError("Expected increasing times and corresponding position vectors")
    return np.diff(x, axis=0) / dt.reshape((-1,) + (1,) * (x.ndim - 1))


def acceleration(seconds, positions):
    """Difference of adjacent interval velocities at their actual midpoints."""
    v = velocity(seconds, positions)
    t = np.asarray(seconds, float)
    return velocity((t[:-1] + t[1:]) / 2, v)


def unit(v):
    norm = speed(v)
    if np.any(norm == 0):
        raise ValueError("Undefined direction at zero distance")
    return v / np.expand_dims(norm, -1)


def rim_components(position, v, rim):
    """Signed inward and perpendicular components in the original court axes."""
    u = unit(displacement(position, rim))
    v = np.asarray(v, float)
    return np.sum(u * v, axis=-1), u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]


def closing_speed(a, b, va, vb):
    """Positive when separation decreases."""
    return np.sum(unit(displacement(a, b)) * displacement(vb, va), axis=-1)


def lane_clearance(start, end, defender):
    line = displacement(start, end)
    along = unit(line)
    projection = np.sum(displacement(start, defender) * along, axis=-1)
    length = np.clip(projection, 0, speed(line))
    return distance(defender, start + along * np.expand_dims(length, -1))


def gap_contributions(receiver, defender):
    """Signed feet per interval from two (T,2) paths. Positive widens the gap.

    Project each step onto the sum of endpoint relative vectors divided
    by the sum of their lengths. This splits the observed distance change
    exactly, with no constant sampling assumption. No causal attribution.
    """
    r, d = np.asarray(receiver, float), np.asarray(defender, float)
    if r.shape != d.shape or r.ndim != 2 or r.shape[1] != 2 or len(r) < 2:
        raise ValueError(
            "Expected two matching (time, 2) paths with at least two frames"
        )
    if not np.isfinite(r).all() or not np.isfinite(d).all():
        raise ValueError("Positions must be finite")
    q = d - r
    g = speed(q)
    denom = g[1:] + g[:-1]
    if np.any(denom == 0):
        raise ValueError("No separation direction at either endpoint")
    weight = (q[1:] + q[:-1]) / denom[:, None]
    return np.sum(-np.diff(r, axis=0) * weight, axis=1), np.sum(
        np.diff(d, axis=0) * weight, axis=1
    )
