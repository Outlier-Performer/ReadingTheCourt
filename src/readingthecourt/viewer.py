"""Local, read-only research viewer. No arbitrary filesystem paths are served."""

import gzip
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re

import numpy as np

from .audit_games import CACHE
from .geometry import speed, velocity

PAGE = Path(__file__).with_name("viewer.html")


def read_run(directory, run):
    with (directory / "runs.bin").open("rb") as source:
        source.seek(run["offset"])
        return json.loads(gzip.decompress(source.read(run["length"])))


def measurements(rows, stride=5):
    """Average over the preceding stride intervals. Never borrow future observations."""
    if stride < 1:
        raise ValueError("stride must be positive")
    ms = np.array([r[0] for r in rows])
    t = (ms - ms[0]) / 1000
    ids = sorted(row[1] for row in rows[0][-1])
    xyz = np.array([[p[2:] for p in sorted(r[-1], key=lambda p: p[1])] for r in rows])
    xy = xyz[:, :, :2]
    v = [None] * len(rows)
    acc = [None] * len(rows)
    if len(rows) > stride:
        dt = (t[stride:] - t[:-stride])[:, None, None]
        values = (xy[stride:] - xy[:-stride]) / dt
        v[stride:] = values.round(4).tolist()
        if len(values) > stride:
            mid = (t[stride:] + t[:-stride]) / 2
            a = (values[stride:] - values[:-stride]) / (mid[stride:] - mid[:-stride])[
                :, None, None
            ]
            acc[2 * stride :] = speed(a).round(3).tolist()
    raw = [None] + speed(velocity(t, xy[:, 0])).round(3).tolist()
    return dict(
        ids=ids,
        frames=[
            dict(
                t=int(ms[k] - ms[0]),
                ms=row[0],
                clock=row[1],
                shot=row[2],
                sources=row[3],
                xyz=xyz[k].tolist(),
                v=v[k],
                acc=acc[k],
                ballSpeed=raw[k],
            )
            for k, row in enumerate(rows)
        ],
    )


def response(path):
    if path == "/":
        return PAGE.read_bytes(), "text/html"
    if path == "/catalog":
        return (CACHE / "catalog.json").read_bytes(), "application/json"
    match = re.fullmatch(r"/game/(\d{10})(?:/(\d{1,6})/(1|3|5))?", path)
    if not match:
        raise FileNotFoundError
    game, index, stride = match.groups()
    directory = CACHE / game
    raw = (directory / "index.json").read_bytes()
    if not index:
        return raw, "application/json"
    run = json.loads(raw)["runs"][int(index)]
    data = measurements(read_run(directory, run), int(stride))
    return json.dumps(data, allow_nan=False).encode(), "application/json"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") != "127.0.0.1:8733":
            return self.send_error(403)
        try:
            data, mime = response(self.path)
        except (FileNotFoundError, IndexError):
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    print("Open http://127.0.0.1:8733/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8733), Handler).serve_forever()
