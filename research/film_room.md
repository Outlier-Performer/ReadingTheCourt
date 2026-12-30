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
