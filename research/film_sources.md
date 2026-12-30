# Film candidates and measurement references

Reviewed 2026-12-29. The game IDs below come from local tracking.
Video titles and descriptions are leads for visual review. They do not establish
continuous coverage, rights to redistribute, or frame alignment. No footage
was downloaded. Highlights select unusual or successful plays and cannot
supply an unbiased sample of attempts.

| Game | Tracking ID | Film lead | Next check |
|---|---|---|---|
| GSW at CLE, Jan 18 | 0021500622 | [User video](https://www.youtube.com/watch?v=OC_uQytg8fA&t=313s) | User recognized Mozgov to Irving. Calibrate on the catch, then inspect Curry and Love independently. |
| IND at GSW, Jan 22 | 0021500652 | [Half-court shot](https://www.youtube.com/watch?v=AN6WZ0vsBRU) | Confirm Q2. The late Q1 attempt was a different play. |
| GSW at LAC, Nov 19 | 0021500177 | [Curry comeback](https://www.youtube.com/watch?v=mOdzeIdCf54) | Verify date and pick a visible pre-pass clock before matching. |
| GSW at BOS, Dec 11 | 0021500336 | [Boston game video](https://www.youtube.com/watch?v=QwMIWhcOCg4) | Check period labels, especially overtime. |
| CLE at GSW, Dec 25 | 0021500438 | [Christmas matchup](https://www.youtube.com/watch?v=-ZqhMTATTFc) | Compare broadcast orientation against the Cleveland home game. |
| LAL at GSW, Jan 14 | 0021500592 | [Lakers game video](https://www.youtube.com/watch?v=5pR-7X3NXNM) | Look for a continuous view with all ten players. |

## Methods to compare

These are reading notes from paper abstracts and project descriptions.
No published model has been reproduced in this sprint.

- [Franks et al., defensive skill](https://arxiv.org/abs/1405.0231).
  Spatial tracking can inform probabilistic defensive assignments. In the
  Bosh example the minimum switches identities. Before fitting assignments,
  record how often nearest identity changes and adjudicate with film. A fixed
  pair in the viewer identifies two tracks, not a coaching assignment.
- [Cervone et al., possession outcomes](https://arxiv.org/abs/1408.0777).
  The multiresolution model links continuous movement to discrete events.
  Our immediate problem is more limited. A pass changes separation in feet,
  while a possession return includes possible turnovers, rebounds and free
  throws. Estimate the former before using it in a points model.
- [Hauri et al., multiple NBA trajectories](https://ieeexplore.ieee.org/abstract/document/9423150).
  A recurrent model can predict multiple trajectories and their probabilities.
  First compare constant velocity against current separation on identical held-out
  receptions. Multiple plausible futures alone cannot establish what replacing
  the receiver would cause.
- [DeepSportradar basketball calibration challenge](https://github.com/DeepSportradar/camera-calibration-challenge).
  Camera calibration is a separate supervised problem. A mirrored court can
  match the direction of play while still being metrically wrong. Estimate
  a floor transform on visible landmarks and evaluate on held-out ones.
  Then compare player foot locations with time-aligned player centers, reporting
  the difference in reference points. Never apply a floor transform directly
  to an airborne ball.
