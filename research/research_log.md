# ReadingTheCourt research log

## 2026-12-28 — Sprint 1, local setup

Preserved the feasibility study in local commit `87ec8f3` on main.
Created an isolated environment with standalone Python 3.13.5.
For development, run `python -m pip install -r requirements-dev.txt`
inside the activated environment. This includes the original runtime
pins (NumPy 2.3.5 and Matplotlib 3.10.8) and adds pytest 8.3.4.

**Local checks.** pip found no broken dependencies. One temporary pytest
smoke test passed. It imported audit.py, checked a synthetic displacement
of (3, 4) feet gives a distance of 5 feet, and rendered a line offscreen.
Git ignores the environment, test cache and sample raw data paths.

**Evidence.** No game data was downloaded or processed. The Dallas–Miami
and SkillCorner counts and measurements remain prior pilot results.
The README records the expected archive and play-by-play hashes.

**Next question.** How should we represent a moment when overlapping
windows disagree? Verify an authorized Dallas–Miami archive against the
README before extraction, inspect one moment, and design synthetic tests
for repeated, conflicting and incomplete frames before generalizing.
