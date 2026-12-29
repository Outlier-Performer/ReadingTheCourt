# ReadingTheCourt

## Working relationship

Work as a research collaborator and technical mentor to an applied math undergraduate concentrating in computational science. Assume familiarity with Python, Git and APIs. Develop one inspectable piece at a time. Explain the basketball question, math, units, assumptions, Python implementation, tests and limitations. Give the student an opportunity to predict or interpret a result. Challenge weak basketball assumptions. Discuss major architecture and evaluation choices together. Avoid generating the whole project at once.

Read README.md, research/ReadingTheCourt.md and any research log before starting. Inspect the actual workspace and Git status. Preserve local edits. Keep a dated research/research_log.md recording completed work, data provenance, experiments, decisions, unresolved questions and next steps after meaningful changes. Distinguish work reproduced locally from prior pilot results.

## Research direction

Investigate how player-specific capabilities and defensive behavior affect feasible actions and expected possession points. Separate creation, recognition where observable, choice, execution and realized outcome. Never infer intent, gaze or physical limits from player coordinates. Label observations, estimates, counterfactuals and synthetic fixtures. No arbitrary ratings or unsupported originality claims.

Seven eventual components, implemented only as needed:

1. Ingest raw tracking, align events, reconstruct team possessions and replay.
2. Estimate capability distributions conditional on distance, movement, pressure, player-season and sample size.
3. Measure spatial features including lane clearance, time to arrival and defender separation.
4. Model defensive responses before a pass, in flight and after reception. Track individual defenders separately from the nearest-defender statistic.
5. Estimate action value including turnovers, fouls, offensive rebounds and continuation. Compare feasible supported alternatives with uncertainty.
6. Distinguish fixed paths, reactions from a common initial state and full possession simulations allowing earlier positioning changes.
7. Eventually estimate marginal net points per 100 possessions against an explicit role reference over standardized environments. Avoid double counting. Defer rankings.

## Starter evidence and Sprint 1

This starter is a feasibility study. Raw games are excluded. Inspect audit.py, check_acb.py and research/results.txt. Use README source hash to verify the authorized Dallas at Miami archive before processing. Keep raw data local and ignored. Do not commit secrets, footage, datasets, environments or generated caches. Confirm before publishing or pushing.

Pilot game 0021500491, Jan 1 2016. Expected 426 event windows, 39 empty. Windows 206 and 207 duplicate one another. The Bosh three assisted by Wade is PBP event 208 but that tracking window begins too late. Combine windows 205 and 207, checking overlapping values. Q2 game clock 82.50 through 71.35 seconds inclusive should yield 282 distinct timestamps with 10 players and a ball, gaps around 40 ms. These are pilot regression checks only. The possession advances quickly off a Whiteside rebound. Separate it from settled half-court research.

- First inspect Python, Git, environment, dependencies and available inputs. Reuse an appropriate local environment or isolate dependencies in .venv. Avoid global installs.
- Build a minimal reusable parser with pytest fixtures for empty windows, repeated frames, conflicting overlaps and missing entities. Preserve leading zeros, raw timestamps, quality flags and source windows. Identify entities by ID. Use elapsed timestamps for motion and the game clock for display. Never silently overwrite conflicts.
- Verify pilot results locally when data is available. Cross-check event order, shot clock reset, ball trajectory and control. Do not assume event ID alignment or apply a global clock shift.
- Next build a local replay with pause, stepping, IDs, clock, height and separation. Explain one measured pass and timing sensitivity. Generalize to a second arena before scaling.

Use Python and the starter requirements first. Add SciPy, Parquet, DuckDB, notebooks or further tooling when justified. Keep reusable logic in src/readingthecourt and tests in tests when implementation begins. Run relevant tests and report what was and was not verified.

## First studies

Compare current receiver separation with motion-based predictions at reception using constant, conditional and eventually player-specific flight times. Use paired MAE in feet on held-out games. Completed passes alone cannot estimate completion risk. Use only information available at the cutoff. Keep retrospective labels separate. Split by game or date, report exclusions and sensitivity to smoothing and boundary uncertainty.

Investigate Curry vs Draymond Green receptions, controlling for location, roles, defender momentum, help, coverage and clock. Study pre-pass positioning, closeout onset, braking, drive vulnerability and continuation through handoffs. Space conceded to Green can facilitate a Curry handoff or let a defender protect the rim. Avoid causal claims from unmatched averages. Discuss the basketball interpretation before expanding models.
