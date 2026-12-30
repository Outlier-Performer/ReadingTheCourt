"""Generate a human-readable table from local quality counts (no trajectories)."""

from pathlib import Path
import json

games = sorted(
    json.loads(Path("data/replays/catalog.json").read_text()), key=lambda g: g["date"]
)
lines = [
    "# SportVU archive audit",
    "",
    "Local audit, 2026-12-29. All 42 Warriors archive names in the README tree plus Dallas at Miami.",
    "A window is a source container. A run is a stretch of stable player IDs with consecutive gaps at most 60 ms.",
    "Runs can include dead time or multiple possessions. Neither count estimates possessions.",
    "Conflicts count distinct timestamps quarantined for mismatched content. Flags count other excluded frames.",
    "Gaps count intervals over 60 ms between adjacent nonconflicting timestamps within a period.",
    "Clock jumps count game-clock changes above 0.2 s within runs. Both cutoffs are provisional diagnostics.",
    "Usable counts include stopped clocks. They cannot establish live coverage or data quality on their own.",
    "",
    "|Date|Matchup|ID|Windows|Empty|Conflicts|Flags|Gaps|Clock jumps|Runs|Usable|",
    "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
]
keys = "windows empty conflicts flagged gaps clock_jumps runs usable".split()
for g in games:
    counts = "|".join(str(g[k]) for k in keys)
    lines.append(f"|{g['date']}|{g['title']}|{g['game']}|{counts}|")
lines.append(
    "|Total|||" + "|".join(f"{sum(g[k] for g in games):,}" for k in keys) + "|"
)
lines.extend(
    [
        "",
        "## SHA-256 ledger",
        "",
        "Check before reading. File names are from the pinned inventory, including the anomalous Toronto prefix.",
        "",
        "~~~text",
    ]
)
lines.extend(g["sha256"] + "  " + g["archive"] for g in games)
Path("research/archive_audit.md").write_text("\n".join(lines + ["~~~", ""]))
