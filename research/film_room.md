# Film Room • research handoff

Run `.venv/bin/python film_room.py` from the project root. Open
[Film Room](http://127.0.0.1:8733/) in a browser. The server is local.
If already running, just refresh the page.

## First exercise — who closed out on Bosh?

Select **Wade to Bosh**. The pass starts around Q2 1:14.17. Before
playing, predict whether Bosh is getting more or less open. Keep Pachulia
selected. Compare *Pair distance* with *Nearest opponent*, then choose
Nowitzki. The same frames answer three different questions.

| Game clock | Bosh to Pachulia | Bosh to Nowitzki | Nearest |
|---|---:|---:|---|
| 1:14.17 | 14.76 ft | 18.08 ft | Pachulia |
| 1:13.58 | 18.31 ft | 15.79 ft | Nowitzki |
| 1:12.79 | 21.06 ft | 6.29 ft | Nowitzki |

During the estimated pass the minimum gap grows 1.04 ft even though
Nowitzki closes 2.29 ft. Comparing the endpoints of the minimum conflates
two defender identities. Even a fixed pair's change includes Bosh's own
motion. Do not infer assignment, a contest, or intent from these distances.
This early-offense play stays outside a settled half-court test set.

## Controls and evidence

- The game and period menus list contiguous runs, with contributing window
  IDs. A run stops at a period or lineup change, a flagged frame or a gap
  above 60 ms. It can include multiple possessions. The game clock can
  freeze or jump. Frame stepping follows unique raw timestamps.
- Click a jersey or use Player. Opponent defaults to the closest opponent
  at selection and then stays fixed. The nearest readout updates separately.
  Mirror either axis to match camera orientation. This has no effect on distances.
- The time slider, graph and arrow buttons seek within one run. Space toggles
  playback when focus is outside the form fields. At a run boundary choose
  another run explicitly. A dash means insufficient history or missing data.
- Expand **Frame evidence & local annotations** to review source windows and
  save a short observation. Saved notes stay in browser local storage on
  this origin. Click a note to revisit its frame. Export before changing
  browsers or clearing local data. Exports are private JSON.
- **Mozgov to Irving** and **Curry & Love** share one Cleveland interval.
  Compare film loads the YouTube player over the network only on request.
  The user supplied 5:13 for the pass. We assigned it to Q1 8:50.37 as a
  working approximation. Uncheck Follow video to move independently, pause
  on the same landmark in each view, then Match current video to frame.
  Check drift around 8:31. No shift is applied to any other play.
- Use **Curry at the horn** to see the Indiana game stop at Q2 0.00 with
  ball height 17.82 ft. A known basket cannot fill in missing trajectory data.

## Mathematics to inspect

Let p be a two-dimensional center in feet. At index k use a trailing
interval of h observations (1, 3 or 5 frame steps). Compute

    dt = (ms[k] - ms[k-h]) / 1000
    v[k] = (p[k] - p[k-h]) / dt
    midpoint[k] = (ms[k] + ms[k-h]) / 2000
    a[k] = (v[k] - v[k-h]) / (midpoint[k] - midpoint[k-h])

The vector v has units ft/s. Its length is horizontal average displacement
per second. The arrow extends 0.3 seconds at that velocity, which is only
a visual scale. At constant acceleration the difference of interval
velocities recovers acceleration at irregular sampling times because
each interval average equals the velocity at its midpoint. For real motion
this estimate averages over recent history and amplifies position error.
It first becomes available after 2h steps. The ball speed trace always
uses one step. The player interval setting changes the player estimates.

Try the Curry & Love bookmark. Over Q1 8:31.41–8:29.61 the 95th percentile
of Curry's estimated acceleration magnitude falls from 21.87 to 16.82 to
15.10 ft/s² as h increases. A percentile in this short interval cannot
identify his physical limit. At 8:31.09 the ball is 2.66 horizontal feet
from Love and 7.58 ft high. Its x-coordinate falls 6.48 ft by 8:30.13.
The reported contact remains uncertain. Player z is a placeholder.

For receiver r and defender d, gap is the norm of d−r. Project the
relative velocity v_r−v_d onto the unit vector (d−r)/gap for closing
speed in ft/s. Positive means closing. Coincident centers have no unique
direction. For lane clearance, project a defender onto the pass segment
and clamp to the endpoints. This is planar geometry and ignores reach,
ball height and the time a defender has to react.

## Next experiment to discuss

Choose a settled possession without checking the outcome. Manually
mark possible pass start and catch intervals. Predict the receiver gap
at reception using current positions, then using trailing velocities and
a training-only duration. Compare errors on the same passes in feet.
Keep player and nearest-opponent traces separate, resample by game, and
preserve failed and ambiguous attempts in the rejection log. This viewer
does not train a model or label possessions automatically.

## Compare two opponents over the same interval

Refresh the viewer, choose **Wade to Bosh**, and scroll to **Compare
opponents** below the court. The two pilot landmarks are already set.
Choose ¼× speed and **Replay A → B**. Try to predict which line the
dashed minimum follows at reception before looking at the table.

![Bosh gap changes and timing sensitivity](experiments/bosh_closeout.png)

For any other run, select a player and one opponent. Expand the comparison,
choose another opponent, pause at your first frame, click **Set A here**,
then advance and click **Set B here**. The plot shows only this interval.
The dashed line can drop below both fixed traces when a third opponent is
closer. Click the plot to seek. Markers clear on changing runs. Save a
frame note to retain the pair of raw timestamps and the timing radius.
Follow video seeks are approximate, even with exact tracking endpoints.

### Which conclusions survive uncertain timing?

These are retrospective landmarks on a single early-offense play. Start
at Q2 74.17 remaining and end at 73.58. The raw elapsed time is 600 ms.
The last frame with Pachulia nearest is 73.82. The next at 73.78 has
Nowitzki closer by only about 0.02 ft. This is a sample-level ordering,
not evidence for an exact instant of defensive reassignment.

Move each endpoint independently by up to h frames in either direction.
There are (2h + 1)² ordered combinations for disjoint windows. Positive
changes mean a wider horizontal gap. Negative changes mean closing.

| Max shift per endpoint | Nearest gap widened | Nearest change (ft) | Nowitzki change (ft) |
|---|---:|---:|---:|
| 0 | 1/1 | +1.04 | −2.29 |
| 1 frame | 9/9 | +0.48 to +1.60 | −2.62 to −1.97 |
| 2 frames | 24/25 | −0.15 to +2.16 | −2.97 to −1.67 |
| 3 frames | 44/49 | −0.65 to +2.67 | −3.32 to −1.40 |

The bottom-right cell shifts both boundaries two frames later. The nearest
gap goes from 15.26 to 15.11 ft. The conclusion about that minimum reverses,
while both fixed-pair directions persist across all 49 choices. We have no
distribution for the true timing error. The counts are neither confidence
levels nor probabilities. No shot outcome is used in these calculations.

### Why the two movement components add up

For one fixed opponent let q = defender position − receiver position and
g = ‖q‖. Between adjacent observations use the dimensionless vector

    w = (q₁ + q₀) / (g₁ + g₀)
    g₁ − g₀ = (q₁ − q₀) · w = Δdefender · w − Δreceiver · w

The middle equality follows from the difference of squared norms. Summing
the signed terms across the 15 intervals exactly reconstructs the gap
change before rounding. If both gaps are zero, the split is undefined.

| Pair | Bosh motion (ft) | Opponent motion (ft) | Net (ft) |
|---|---:|---:|---:|
| Pachulia | +0.05 | +3.51 | +3.56 |
| Nowitzki | −0.11 | −2.18 | −2.29 |

The terms are projections in court coordinates. They are not path lengths,
intent or causal effects. Never splice two different defenders into this
identity. The browser and Python calculations are checked against the same
pilot. Reproduce with the private cache from the repository root.

~~~bash
PYTHONPATH=src .venv/bin/python research/experiments/closeout.py
~~~
