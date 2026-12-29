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
