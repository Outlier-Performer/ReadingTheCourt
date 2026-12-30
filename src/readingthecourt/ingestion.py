"""One SportVU game at a time. Original coordinates are in feet."""

from collections import Counter
from dataclasses import dataclass, field
import math


@dataclass(slots=True)
class Frame:
    period: int
    ms: int
    clock: float
    shot: float | None
    auxiliary: object
    rows: list
    sources: list[str]
    flags: tuple[str, ...]

    def agrees(self, m):
        # Rows may be reordered. Compare every field, including the unused slot.
        return (
            self.clock == m[2]
            and self.shot == m[3]
            and self.auxiliary == m[4]
            and (
                self.rows == m[5]
                or sorted(self.rows, key=repr) == sorted(m[5], key=repr)
            )
        )


@dataclass
class Game:
    game_id: str
    date: str
    windows: int
    empty: list[str] = field(default_factory=list)
    frames: list[Frame] = field(default_factory=list)
    conflicts: dict = field(default_factory=dict)
    rejected: list = field(default_factory=list)
    repeats: int = 0


def quality(rows):
    flags = []
    ids = set()
    teams = Counter()
    for team, pid, x, y, z in rows:
        if pid in ids:
            flags.append("duplicate_id")
        ids.add(pid)
        if pid != -1:
            teams[team] += 1
        elif team != -1:
            flags.append("ball_team")
        if not all(type(v) in (int, float) and math.isfinite(v) for v in (x, y, z)):
            flags.append("coordinates")
    if -1 not in ids:
        flags.append("missing_ball")
    if len(ids - {-1}) != 10:
        flags.append("player_count")
    if sorted(teams.values()) != [5, 5]:
        flags.append("team_count")
    return tuple(sorted(set(flags)))


def parse(game):
    """Merge exact repeats. A disagreement quarantines ALL versions of the key."""
    if not isinstance(game["gameid"], str):
        raise ValueError("Expected string gameid")
    result = Game(game["gameid"], game["gamedate"], len(game["events"]))
    merged = {}
    for event in game["events"]:
        source = str(event["eventId"])
        if not event["moments"]:
            result.empty.append(source)
        for index, m in enumerate(event["moments"]):
            if not (
                isinstance(m, list)
                and len(m) == 6
                and type(m[0]) is int
                and type(m[1]) is int
                and type(m[2]) in (int, float)
                and math.isfinite(m[2])
                and isinstance(m[5], list)
                and all(
                    isinstance(r, list)
                    and len(r) == 5
                    and type(r[0]) is int
                    and type(r[1]) is int
                    for r in m[5]
                )
            ):
                result.rejected.append((source, index, "invalid_layout"))
                continue
            key = (m[0], m[1])
            first = merged.get(key)
            if first and first.agrees(m):
                first.sources.append(source)
                result.repeats += 1
                continue
            frame = Frame(*m, [source], quality(m[5]))
            if first:
                result.conflicts[key] = [merged.pop(key), frame]
            elif key in result.conflicts:
                result.conflicts[key].append(frame)
            else:
                merged[key] = frame
    result.frames = [merged[key] for key in sorted(merged)]
    return result


def segments(frames, max_gap_ms=60):
    """Yield continuous, stable-lineup runs. A run can contain several possessions."""
    run = []
    previous = None
    for f in frames:
        lineup = frozenset((r[0], r[1]) for r in f.rows)
        if run and (
            f.flags
            or previous != (f.period, lineup)
            or not 0 < f.ms - run[-1].ms <= max_gap_ms
        ):
            yield run
            run = []
        if not f.flags:
            run.append(f)
            previous = f.period, lineup
    if run:
        yield run
