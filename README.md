# ReadingTheCourt

Phase 1 research snapshot. See [the feasibility report](research/ReadingTheCourt.md). No game data included.

## Reproduce the NBA audit

Use a permitted local copy of the [Jan 1 Dallas–Miami archive](https://github.com/linouk23/NBA-Player-Movements/blob/master/data/2016.NBA.Raw.SportVU.Game.Logs/01.01.2016.DAL.at.MIA.7z). Check SHA-256 against the ledger below. Extract the JSON with 7-Zip into a private folder. From this directory run:

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python audit.py /path/to/0021500491.json
~~~

Use the actual extracted path. The script checks known sample invariants and writes Wade-Bosh.png. Compare console output with research/results.txt. It is deliberately specific to this game. Run with assertions enabled. The CSV link and event matching are manual cross-checks described in the report.

## Input ledger

- Archive SHA-256 6945677b894d70551fff9beaa72af32e4f5d4ca143449f520906df035974c4b4
- Season CSV SHA-256 b10a0e3ff6870d9a7559281e910ebaed12fd244938049b7384480be64dd0d21f
- Archive inventory Git tree f7d4cf2c7e607029abfd5715a0d4073bedae328e
- Secondary check: run python check_acb.py with paths to the compressed JSONL and dynamic events JSON from [game 114243](https://github.com/SkillCorner/opendata-basketball/tree/main/data/matches/114243). Download actual LFS media. Credit SkillCorner, copyright 2026. No source data redistributed.

This is a private working snapshot. Choose a code license and review data rights before public release.

## Local multi-game Film Room

From the project root with the private replay cache already built, run
`.venv/bin/python film_room.py` and open [the viewer](http://127.0.0.1:8733/).
See the [walkthrough and math](research/film_room.md), [game audit](research/archive_audit.md)
and [research log](research/research_log.md). Keep all raw inputs and
generated tracking caches in ignored `data/`. No additional Python packages
are required beyond the starter requirements and pytest for development.

For a clean local rebuild on macOS, first place the permitted Dallas archive
in `data/raw/01.01.2016.DAL.at.MIA.7z`. The optional downloader reads the
pinned public inventory, checks each Warriors archive against its Git blob ID,
and reuses matching archives. Run it only for data you may access. The
audit uses a tar binary with 7z support (macOS bsdtar worked locally).
Stop the viewer before rebuilding its cache.

~~~bash
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
mkdir -p data/raw
python research/experiments/warriors.py > data/verified-warriors.tmp && mv data/verified-warriors.tmp data/verified-warriors.txt
PYTHONPATH=src python -m readingthecourt.audit_games
python -m pytest -q
PYTHONPATH=src python research/experiments/check_pilots.py
python film_room.py
~~~

In a second terminal, optional `node tests/viewer_smoke.cjs` (Node 18+)
checks the local HTTP responses and controls with a simulated DOM.
Run `python research/experiments/inventory.py` only to regenerate the
tracked audit table from a complete local catalog. Private-cache tests
skip when their inputs are unavailable. No video is downloaded by the
rebuild. The Cleveland comparison uses an optional YouTube embed.
