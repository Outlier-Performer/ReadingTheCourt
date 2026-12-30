"""Build a local game index and one compressed replay file per game."""

import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import gc

from .ingestion import parse, segments

CACHE = Path("data/replays")
DALLAS = "6945677b894d70551fff9beaa72af32e4f5d4ca143449f520906df035974c4b4"


def build(path, expected):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != expected:
        raise ValueError(f"Unexpected SHA-256 for {path}")
    raw = json.loads(subprocess.check_output(["tar", "-xOf", str(path)]))
    game = parse(raw)
    roster = {}
    for event in raw["events"]:
        for side in ("home", "visitor"):
            team = event[side]
            for p in team["players"]:
                roster[p["playerid"]] = [
                    p["lastname"],
                    p["jersey"],
                    team["abbreviation"],
                ]
    title = event["visitor"]["abbreviation"] + " @ " + event["home"]["abbreviation"]
    del raw
    runs = list(segments(game.frames))
    stats = dict(
        game=game.game_id,
        date=game.date,
        title=title,
        archive=path.name,
        sha256=digest,
        windows=game.windows,
        empty=len(game.empty),
        unique=len(game.frames),
        flagged=sum(bool(f.flags) for f in game.frames),
        conflicts=len(game.conflicts),
        invalid=len(game.rejected),
        repeats=game.repeats,
        runs=len(runs),
        usable=sum(map(len, runs)),
        gaps=sum(
            a.period == b.period and b.ms - a.ms > 60
            for a, b in zip(game.frames, game.frames[1:])
        ),
        clock_jumps=sum(
            abs(a.clock - b.clock) > 0.2 for r in runs for a, b in zip(r, r[1:])
        ),
    )
    if not game.game_id.isdigit():
        raise ValueError(game.game_id)
    directory = CACHE / game.game_id
    directory.mkdir(exist_ok=True)
    index = []
    with (directory / "runs.bin").open("wb") as out:
        for run in runs:
            first, end = run[0], run[-1]
            offset = out.tell()
            rows = [[f.ms, f.clock, f.shot, f.sources, f.rows] for f in run]
            out.write(
                gzip.compress(
                    json.dumps(rows, allow_nan=False).encode(), compresslevel=1
                )
            )
            index.append(
                dict(
                    period=first.period,
                    ms=first.ms,
                    start=first.clock,
                    end=end.clock,
                    size=len(run),
                    windows=sorted({s for f in run for s in f.sources}),
                    offset=offset,
                    length=out.tell() - offset,
                )
            )
    (directory / "index.json").write_text(
        json.dumps(dict(roster=roster, runs=index, stats=stats))
    )
    return stats


def main():
    CACHE.mkdir(exist_ok=True, parents=True)
    paths = {"01.01.2016.DAL.at.MIA.7z": DALLAS}
    paths.update(
        line.split()
        for line in Path("data/verified-warriors.txt").read_text().splitlines()
    )
    summary = []
    for name, digest in paths.items():
        try:
            row = build(Path("data/raw") / name, digest)
        except Exception as exc:
            print(name, repr(exc), flush=True)
            continue
        print(row["game"], row["title"], row["usable"], row["conflicts"], flush=True)
        summary.append(row)
        (CACHE / "catalog.json").write_text(json.dumps(summary, indent=2))
        gc.collect()
    if len(summary) != len(paths):
        raise SystemExit("Incomplete audit. See errors above.")


if __name__ == "__main__":
    main()
