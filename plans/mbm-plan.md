# MBM: the moving byte on a measured stream

*Plan, predictions and kills written 24 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "plan a measured stream"). Of the record only its header, row count and hash had been read. The code was
checked free first (no `plans/mbm-plan.md`, no `runs/mbm/`, no MBM or Jena in SPN or `docs/files.md`). Nothing above the
"Runs" line is edited after a run.*

## The question

MBY run 1 built a byte against a moving stream on the series' own model: a cycle adds a bit after a hold and drops its
finest after a miss, its depth moved by its own count at its own J. It was built to the depth the movement allows, within
half a bit of K = (6σ²)^(−1/4) (Y1, Y2), and the count was the address in every act (Y3). Does a cycle build a byte the
same way on a measured stream, whose movement is not Gaussian, not steady and not chosen?

## The stream

The wind's direction at the weather station of the Max Planck Institute for Biogeochemistry, Jena, every 10 minutes from
2009 to 2016: 420,551 rows (`jena_climate_2009_2016.csv`, as served for the TensorFlow tutorials,
storage.googleapis.com/tensorflow/tf-keras-datasets/jena_climate_2009_2016.csv.zip, sha256 63d75750…8ba5b; not
committed, 13.6 MB; the script takes the zip's path). The direction is a slope, north over east, and its share of the
turn, u = wd/360, is the equal-heat share of that slope: the read's own coordinate, the handover u ↦ 2u, and circular as
the model's u was. One row is one act. The rows are taken in order as they stand; gaps and repeats in the clock are
counted and reported, not mended. The speed (wv; its −9999 entries are bad) is used only in Z4.

## The depth, from the law, on the stream's own movement

MBY's law, written without σ: the settled rate of leaving a slot is π²/(8T), with T the mean acts to leave it from its
middle (for Gaussian steps T = w²/4σ² and the rate (π²/2)(σ/w)², the same). Set equal to the criterion J(K), K = 2ⁿ:
**the cycle's depth is where the stream's own mean time to leave a slot of width 2⁻ⁿ from its middle is
T = π²/(8J(2ⁿ)) ≈ 1.5·4ⁿ acts.** So the depth is predicted from the stream's first passages alone, no step law assumed:
the script measures T(w) on the stream (every 10th act a start, the slot centred on its own u, acts counted until the
stream is half a width away round the circle) at n = 0.25, 0.5, … 10, and finds n_m where T(2⁻ⁿ) crosses π²/(8J(2ⁿ)),
log-linear between grid points, **before the cycle is run.** This is reading the stream to set the threshold, by a rule
fixed here.

The band is MBY's: the bursts after a miss lower the depth by up to a quarter bit, and MBY found 0.09 to 0.42 below. A
stream that jumps rather than diffuses leaves a slot at a rate nearer 1/T than π²/(8T), which would lift the depth by
at most ¼ log₂(π²/8) = 0.08 bit. So [n_m − 0.5, n_m + 0.25].

**Cadences.** The same stream read every 1, 2, 4 and 8 rows (10, 20, 40, 80 minutes), each with its own n_m. A
diffusing direction would lose a quarter bit per doubling of the act; how much this one loses is whatever its T says.

**Settling, worked first.** The credit rule climbs to depth n in Σ 1/J(2ᵏ) acts: 415 at n = 4, 1,660 at 5, 6,641 at 6,
26,562 at 7. The depth is averaged over all acts after the first tenth (42,055 acts at cadence 1, 5,257 at cadence 8),
which covers a climb to 6 bits at the slowest cadence and to 7 at the fastest; an n_m above those is reported as not
settled.

## Predictions

- **Z1 (the depth is the stream's).** At each of the four cadences the cycle's mean depth lies in [n_m − 0.5, n_m + 0.25].
- **Z2 (it follows the stream's movement across cadences).** The slope of the mean depth against log₂ cadence within
  0.05 of the slope of n_m against log₂ cadence (MBY's offset drifted by 0.05 per bit of depth; the cadences span about
  one).
- **Z3 (the count is the address).** In every act at every cadence the cycle's count agrees with whether the direction's
  share at 2ⁿ is the kept slot.
- **Z4 (steadier wind, deeper bits).** At cadence 1, acts split into thirds by the wind's speed (bad speeds left out):
  the mean depth held rises from the calmest third to the middle to the windiest. A direction is steadier in a strong
  wind; the depth should show it.

## Kills

Z1: on a measured stream the depth is not set by the stream's own first passages through the law. Z2: the depth does not
follow the movement across cadences. Z3: a script error. Z4: the depth does not order by the wind's steadiness.

## What it cannot show

One stream from one station; the closure on J a premise with no number in it (OWJ, CFK). The record is read in the
direction's share alone, not as a vector. The law is checked against the stream's own first passages, so it tests the
cycle's mechanism on a real movement, not a prediction of the wind. Eight bits a byte is a machine's convention; the
direction's recorded resolution (reported) bounds the depth from above.

## Runs
