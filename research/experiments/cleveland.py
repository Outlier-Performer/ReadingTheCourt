"""Run from the repository root. Serve only the comparison page on loopback."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


def sequence():
    with open("data/raw/0021500622.json") as source:
        game = json.load(source)
    assert game["gameid"] == "0021500622"
    events = {e["eventId"]: e for e in game["events"]}
    event = events["17"]
    anchor = event["moments"][0][1]
    frames = {}
    for key in ("15", "17"):
        for m in events[key]["moments"]:
            t = m[1] - anchor
            if t < -1400:
                continue
            if t in frames and frames[t]["moment"] != m:
                raise ValueError(f"Conflicting overlap at {t}")
            frames.setdefault(t, dict(t=t, moment=m, sources=[]))["sources"].append(key)
    ordered = sorted(frames.values(), key=lambda f: f["t"])
    assert all(39 <= b["t"]-a["t"] <= 41 for a,b in zip(ordered,ordered[1:]))
    ids = {r[1] for r in ordered[0]["moment"][5]}
    assert len(ids) == 11 and -1 in ids
    players = {p["playerid"]: [p["lastname"], p["jersey"], team]
               for team in ("home","visitor") for p in event[team]["players"]
               if p["playerid"] in ids}
    assert players.keys() == ids - {-1}
    for f in ordered:
        period, _, clock, _, _, rows = f.pop("moment")
        assert period == 1 and len(rows) == 11 and {r[1] for r in rows} == ids
        f.update(clock=clock, xy={r[1]: r[2:] for r in rows})
    return players, ordered


if __name__ == "__main__":
    payload = json.dumps(sequence(), allow_nan=False).replace("<", r"\u003c")
    page = Path(__file__).with_suffix(".html").read_text().replace("/*DATA*/", payload).encode()

    class Viewer(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != "/" or self.headers.get("Host") != "127.0.0.1:8732":
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(page)

    HTTPServer(("127.0.0.1", 8732), Viewer).serve_forever()
