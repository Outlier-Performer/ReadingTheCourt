"""Run PYTHONPATH=src .venv/bin/python research/experiments/check_pilots.py."""

import json
import numpy as np
from readingthecourt.viewer import CACHE, read_run, measurements


def interval(game, source, high, low):
    directory = CACHE / game
    index = json.loads((directory / "index.json").read_text())
    run = max(
        (r for r in index["runs"] if source in r["windows"]), key=lambda r: r["size"]
    )
    return [r for r in read_run(directory, run) if low <= r[1] <= high]


def xy(row, pid):
    return np.array(next(p[2:4] for p in row[4] if p[1] == pid))


def gap(row, pid, other=-1):
    return np.linalg.norm(xy(row, pid) - xy(row, other))


def wade():
    rows = interval("0021500491", "207", 82.5, 71.35)
    print("Miami frames", len(rows))
    i, j = [
        min(range(len(rows)), key=lambda k: abs(rows[k][1] - clock))
        for clock in [74.17, 73.58]
    ]
    estimates = []
    for a in rows[i - 1 : i + 2]:
        for b in rows[j - 1 : j + 2]:
            estimates.append(
                np.linalg.norm(xy(b, -1) - xy(a, -1)) * 1000 / (b[0] - a[0])
            )
    print(
        "Wade pass ft/s nominal, min, max", estimates[4], min(estimates), max(estimates)
    )
    for clock in [74.17, 73.58, 72.79]:
        row = min(rows, key=lambda r: abs(r[1] - clock))
        print(
            "Bosh nearest Dallas",
            row[1],
            min((gap(row, 2547, p[1]), p[1]) for p in row[4] if p[0] == 1610612742),
        )


def cleveland():
    rows = interval("0021500622", "17", 530.37, 509.41)
    for clock in [530.37, 511.09, 510.13, 509.61]:
        r = min(rows, key=lambda r: abs(r[1] - clock))
        print(
            "Cleveland clock, ball x, gaps to Mozgov, Irving, Curry, Love",
            r[1],
            xy(r, -1)[0],
            *(round(gap(r, i), 2) for i in [202389, 202681, 201939, 201567])
        )
    for h in [1, 3, 5]:
        d = measurements(rows, h)
        j = d["ids"].index(201939)
        vals = [f["acc"][j] for f in d["frames"] if 509.61 <= f["clock"] <= 511.41]
        print(
            "Curry trailing acceleration p95 ft/s², frames", h, np.percentile(vals, 95)
        )


def indiana():
    rows = interval("0021500652", "270", 3.97, 0)
    print(
        "Indiana frames, final ball xyz",
        len(rows),
        next(r[2:] for r in rows[-1][4] if r[1] == -1),
    )


if __name__ == "__main__":
    wade()
    cleveland()
    indiana()
