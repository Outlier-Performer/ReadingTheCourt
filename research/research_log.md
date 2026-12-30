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

## 2026-12-28 — Sprint 1, first SportVU frame

Downloaded the Jan 1 Dallas–Miami archive from the linouk23 GitHub source
in the README. SHA-256 matched the README ledger before extraction with
macOS bsdtar. Kept archive and 0021500491.json in ignored data/raw/.

Local Python inspection reproduced 426 windows (39 empty), identical
206 and 207, and 150 shared timestamps with equal moments in 205 and 207.
Their Q2 interval from 82.50 to 71.35 seconds yielded 282 unique frames
with stable entity IDs and gaps of 39–42 ms. Window 207 index 155 shows
74.17 seconds remaining. Window 208 starts at 67.03 seconds.

The pass start remains an estimate. Play-by-play alignment and control
have not been independently verified. Next compare adjacent moments and
design parser tests for missing entities and conflicting overlaps.

## 2026-12-29 — Ball separation in one frame

Rechecked the Dallas–Miami archive hash against README. In window 1,
moment 0 (Q1 11:46.62), NumPy row-wise norms across ten unique player
IDs gave Bosh 30.754 ft horizontally and 31.241 ft to his floor point
using ball height. Player 201609 was closest horizontally at 5.244 ft.
Player z is a placeholder. Neither distance establishes control.
Next compare the nearest two players across consecutive timestamps.

### Window 1 time series

Ran research/experiments/window_1.py on the hash-verified game and inspected
research/window_1.png. All 150 frames had the same ten player IDs and ball.
Gaps were 39–41 ms over 5.96 s. Seven nearest-player changes occurred,
including four at ball heights above 10 ft from 3.60 to 4.32 s. These
are horizontal proximity changes only. Raw horizontal speed peaked at
56.83 ft/s near 1.74 s with an immediate direction reversal. Retain this
possible tracking artifact and compare longer intervals before interpreting
speed. The apparent shot and rebound require play-by-play review.

### Offline replay of window 1

Rechecked the archive hash. Shared window_data.py between the chart and
replay. Run .venv/bin/python research/experiments/replay.py from the root
to rebuild data/window_1.html. Keep it private because it embeds tracking
observations. All entities stay in the right half. Speed uses the preceding
interval, so frame 45 displays 56.83 ft/s. The trail covers up to 400 ms.
Rebuilt the chart and tested the replay script with a simulated DOM in Node
(all forward steps, bounds, back, rewind, both jumps and three rates).
Browser appearance and play-by-play interpretation remain unverified.
Next inspect frames 44–46 for the reversal before choosing any smoothing.

### Deng and Matthews — retrospective movement check

Student hypothesis: post-up into a fade or step-back. Rechecked archive
hash and used window_data.py, IDs 2736 and 202083. At manually selected
0.80, 2.24 and 3.20 s, horizontal distances in feet from Deng to the
right rim (88.75,25) were 15.36, 11.09, 14.10, to the near elbow
(75,17) 11.27, 9.48, 4.70 and to Matthews 2.03, 1.85, 5.30.
Matthews was the closest other player throughout frames 21–89.
Both initially approached the rim. Deng then retreated toward the elbow
as the gap widened. Check footage for facing, contact, footwork and
lean before assigning a shot subtype. No exact release frame assigned.

### Opening play cross-check

[Basketball Reference](https://www.basketball-reference.com/boxscores/pbp/201601010MIA.html)
lists Deng missing an 11-foot two-point jumper at Q1 11:40 and Parsons
rebounding at 11:39. The sequence supports the window 1 match. The window
ends at 11:40.64, so it does not reach the listed rebound time. Preserve
the published distance separately from tracked center distances. No
verified footage yet. Review the opening possession for backdown, foot
placement before takeoff and torso movement during flight.

### 2026-12-29 — Warriors footage candidate

Counted 42 GSW filenames in the README Git tree (11 in January).
Downloaded 01.22.2016.IND.at.GSW.7z from the same linouk23 archive.
Verified Git blob 595ce6fa466fdf9f45ddf943a694f7526bf71c30 before
extraction. SHA-256 8ecd0c11fd8a9de4cc59cfc406d9287612c85a021936c8a05f344ec115936594.
Game 0021500652, windows 270 and 271 share identical last 100 moments
(Q2 3.97–0.00). Curry ID 201939. At zero the ball was still airborne
at (73.2,32.2,17.8) ft. [Report](https://www.foxsports.com/stories/nba/steph-curry-hits-half-court-shots-at-buzzer-until-one-counts)
distinguishes the made halftime bank from a late Q1 attempt. [YouTube
candidate](https://www.youtube.com/watch?v=AN6WZ0vsBRU) identified from
metadata only. Verify quarter, sideline and midcourt crossing visually
before using the clip. Highlight selection unsuitable for rate estimation.

### Film inventory — Spurs at Warriors

[User-supplied video](https://www.youtube.com/watch?v=vPjxsNMMgXA)
title via YouTube oEmbed matches [NBA game 0021500675](https://www.nba.com/spurs/game/0021500675-spurs-vs-warriors-oakland-ca-01-25-2016),
Jan 25, 2016. No matching archive in the README tree. Keep as a candidate
for film-only annotation. Video completeness and frames not verified.

### Warriors at Cleveland — Jan 18, 2016

[User video](https://www.youtube.com/watch?v=OC_uQytg8fA) oEmbed title
matches game 0021500622. Film completeness and synchronization unverified.
Downloaded 01.18.2016.GSW.at.CLE.7z from linouk23. Verified Git blob
2eec3479a128c3db8d3e02023b55a45988eb20c1 against README tree before
extraction. SHA-256 bf8d324c90bde9de5c6b5309a0d2677c9a077c7dbda01a2985e873714b0bc147.
448 windows, 164 empty. Window 17 has 525 stable 11-entity observations
39–41 ms apart, Q1 8:50.37–8:29.41. Check Irving, James and Curry
sequence on film. Shot clock drops 21.77 to 14.01 in one second, so
avoid using it for alignment. No possession labels assigned.

### Q1 film landmark — Mozgov to Irving

User reports Andrew Bogut missed a free throw followed by Mozgov passing
to Irving around 8:50. Rechecked archive SHA-256. Window 15 moments
288–322 (zero-based) equal window 17 moments 0–34. Horizontal ball gaps
to Mozgov / Irving in feet: 8:50.97 1.91 / 13.05, 8:50.37 8.74 / 5.78,
8:49.97 15.47 / 0.35. Consistent with the reported pass. Use the local
continuous segment of 15 before 17, avoiding the earlier gap. Video
elapsed time, control boundaries and free throw remain unverified locally.

### Cleveland film comparison — provisional 5:13 anchor

User identified YouTube 313 s for the pass. Chose Q1 8:50.37 (midflight
estimate, frame 36) as local reference, not an exact release or game-wide
offset. Rechecked archive SHA-256. Window 15 and 17 agree on 150 shared
frames in total, extending the earlier 35-frame check. Retained 560 unique
frames from 8:51.77 through 8:29.41 with 39–41 ms gaps. No shot clock
alignment. Run .venv/bin/python research/experiments/cleveland.py from root
and visit http://127.0.0.1:8731/. Checked HTTP response, stepping and offset
using simulated player controls. Embedded playback and visual agreement
remain unverified. Compare Irving reception and a later landmark for drift.

### Curry and Love — Q1 review

User screenshot suggests a near/far reversal with attacking basket still
right. Viewer on port 8732 now defaults to SVG (x,y), with independent
axis mirrors. Checked HTTP response, jump and mirror-invariant distances
in a simulated DOM. User suspects a deflection. At 8:31.09 the ball was
2.66 ft horizontally from Love and 7.58 ft high. By 8:30.13 its x fell
from 55.78 to 49.30 ft. At 8:29.61 ball–Curry gap was 0.89 ft.
Inspect film around 5:32 for contact and timing error. No touch assigned.

## 2026-12-29 — Multi-game ingestion and geometry

Preserved the pilot viewer and notes at 9c002cd. Retrieved the remaining
40 Warriors archives from linouk23 and verified all 42 GSW Git blob IDs
against README tree f7d4cf2c7e607029abfd5715a0d4073bedae328e. Rechecked
Dallas–Miami SHA-256. See [archive ledger](archive_audit.md) for game-level
counts and SHA-256 values. Inputs, cache and exports remain private.

Across 43 game IDs, 20,440 source windows included 1,052 empty. The parser
set aside 377 conflicting timestamp keys across 18 games and flagged 19,241
additional observations. The remaining 3,595,702 frames form 6,208 runs.
All runs passed cache, spacing and initial roster checks. No malformed
layouts were rejected in this snapshot. More frames can mean extra dead
time. These counts cannot establish live coverage. Gap cutoff 60 ms
and clock jump threshold 0.2 s are provisional. Original bytes remain
available for review. In-memory parser retains conflict versions.
Synthetic fixtures check identifiers, reordered entities, irregular
derivatives, repeats, conflicts, gaps, substitutions and geometry.

### Film Room and replicated measurements

Added the read-only loopback viewer on 8733, selectable players, fixed and
nearest opponent gaps, motion estimates, trails, local notes, four named
landmarks and optional Cleveland film comparison. The earlier experimental
servers are unchanged. No broadcast media stored. [Walkthrough](film_room.md)
and [film candidates](film_sources.md) explain defaults and limitations.

Local checks recovered the 282 Miami timestamps and nominal Wade pass
24.076 ft/s (22.135–26.453 under independent ±1 frame endpoints). The
nearest opponent changed from Pachulia to Nowitzki while Nowitzki closed
2.29 ft. The Cleveland ball retreat was 6.48 longitudinal ft, with contact
still uncertain. The last 100 Indiana observations end with the ball at
17.82 ft. Curry's short-interval acceleration p95 varied from 21.87 to
15.10 ft/s² over 1 vs 5 frame steps. The interval is a display choice.
No player limit, intent, pressure attribution or outcome inferred.

17 pytest checks passed locally including all indexed runs. Node exercised
the live HTTP routes and controls with a simulated DOM. Browser access host
unavailable, so visual layout and film synchronization still require review.
Next verify two local film landmarks, discuss eligibility and label the
first settled direct pass before expanding the modeling scope.

User reported the display looked good. Final HTTP/simulated-DOM checks
passed on all four bookmarks. No frame-level alignment claim follows.

### 2026-12-29 — Does the direction of a closeout depend on timing?

Used the verified local Dallas–Miami cache (0021500491, source 207,
Q2 74.17 to 73.58 game seconds, 600 ms elapsed). Reproduced with
research/experiments/closeout.py. Added a two-opponent interval plot,
replay, per-player motion components and endpoint shifts to Film Room.
Saved notes now retain valid interval markers, second ID and shift radius.

At the pilot endpoints the minimum rose 1.04 ft. Shifting each endpoint
independently up to 1, 2 and 3 frames gave 9/9, 24/25 and 44/49 increases.
The fixed Nowitzki gap shrank for all 49 choices. Its nominal change was
−2.29 ft, including −2.18 from Nowitzki and −0.11 from Bosh by interval
projection. These are descriptive, correlated perturbations of one play.
The 0.02 ft ordering at 73.78 seconds is especially sensitive to position
error. No assignment or contest inferred. See [walkthrough](film_room.md).

23 pytest checks passed, plus the Node simulated-DOM test against the
live server. Inspected the generated chart. New browser controls have not
been visually checked. Next compare with a film-marked settled pass and
test spatial sensitivity before interpreting any near tie.
