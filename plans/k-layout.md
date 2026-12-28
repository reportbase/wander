# Which count follows from the noise

*Plan, 28 December 2026 (Tom, of R1940: "look for data"; asked whether to plan a check of equal-width against
equal-weight boxes on the Fermi photon data: "plan the check"). Written, committed and merged before the run. The code
was checked free first (no `plans/k-layout.md`, no `runs/k-layout/`).*

**What it checks.** R1940, the noise hypothesis, says physical space finds K by aggregating at a resolution finer than
its noise, and gave a number for it, about 0.8/σ², from equal-width boxes (R1939). Places of equal weight, the paper's K
places, give a count that grows as 1/σ instead. The KMS photons are the measured data on hand that set a noise. The
check is what those data set, and which count follows.

**Worked out before the run.** Data of this kind set one thing: how wide a box can be at the place the thing stands
before the noise moves it out. Both layouts share that width there, for near one place any layout is a box of some
width; they part only in how many boxes it takes to hold the rest. Equal weight reaches the horizon in K places, so its
count is the whole over the width; equal width needs about 4/w thumbs of reach, so its count is 8/w² and one more
(R1939, `plans/box-count.md`). So no measurement of the width can choose between the two counts: the count is the
layout's. What the data can check is the first step of R1940, that the finest width the thing allows is set by its
noise.

In a bin of n photons split at its middle, a in the first half and b in the second, the share q = b/(a + b) is binomial
about ½ given n, σ_q = 1/(2√n), if the photons are independent; KMS found V = SD(z)², z = (q − ½)·2√n, of 0.99, 0.98 and
1.11 on the first hour at T = 0.01, 0.1 and 1 s, and 1.00, 0.99 and 1.08 on the second, so σ_q is already known and is
not predicted here. For a still thing read twice, two draws with noise σ, the box width at which both land in the same
box half the time, the grid laid anywhere, is w½ = 2.0795 σ (the half a choice; from E[max(0, 1 − |d|/w)] = ½, d normal
with variance 2σ²). Consecutive bins are two reads of a thing held still if the rate does not change across them and
they are independent.

At the nexus, q = ½, a width w in the share is 2w in the read's angle (dq/dθ = ½) and 4w in the ratio (dq/dt = ¼). So
the counts that follow are K = (π/2)/(2w) = π/(4w) for equal weight, and 8/(4w)² + 1 = 1/(2w²) + 1 for equal width: with
w½ = 1.040/√n, about 0.76√n against about 0.46n. These are reported, not predicted.

**Set-up** (`runs/k-layout/check.py`). The two hourly Fermi GBM n0 TTE files of 14 August 2019 that KMS read
(`plans/kms-plan.md`), checked against KMS's sha256; bins as KMS's; T = 0.01, 0.1 and 1 s (at 10 s KMS found the rate
changing). σ_q from SD(z) on the mean n; w½ by bisection, boxes laid from home, q = 0, the share of consecutive bins in
the same box averaged over 16 offsets of the grid. The files come from NASA HEASARC (heasarc.gsfc.nasa.gov), which this
session's network does not allow, and need astropy; both are asked for at the run. Each file goes in its own new
directory, the script run with `python3 -I`, nothing large committed.

**Prediction.**

- P1. On both hours at T = 0.01, 0.1 and 1 s, w½ within 5% of 2.0795 σ_q (the 5% a choice; at n near 11 the share takes
  steps of about a tenth, which the 16 offsets smooth).

**Kill.** P1 false: the finest width at which two reads of a still thing keep one box is not set by the noise alone on
these data, consecutive bins being tied or the noise not normal, and R1940's first step fails here.

**What it would and would not say.** If it holds: on photons the finest width a still thing allows is set by its noise,
2.08 σ under this criterion, which is classical (shot noise), a reproduction and no number of the paper's own. The count
is the layout's and not the data's: no data of this kind choose between 0.8/σ² and a count as 1/σ. So R1940 would be
said by its width, w under about 2σ, with the count named for each layout. Never that the photons find a K (R1809,
R1854), nor that this tests the world-of-cycles hypothesis. No R number is taken; a wording goes to Tom.

## Results

*Run 28 December 2026 (Tom: "allow and run"; heasarc.gsfc.nasa.gov added to the environment, astropy installed), after
the plan was merged; the two files fetched to a new directory and matched KMS's sha256; `runs/k-layout/check.txt`, three
seconds.*

| Hour | T (s) | mean n | SD(z) | w½ / (2.0795 σ_q) | w½ √n | K, equal weight | count, equal width |
| --- | --- | --- | --- | --- | --- | --- | --- |
| first | 0.01 | 10.7 | 0.996 | 1.045 | 1.08 | 2.4 | 5.6 |
| first | 0.1 | 107 | 0.989 | 1.002 | 1.03 | 7.9 | 51 |
| first | 1 | 1,066 | 1.065 | **0.905** | 1.00 | 25.6 | 532 |
| second | 0.01 | 12.1 | 0.999 | 1.044 | 1.08 | 2.5 | 6.1 |
| second | 0.1 | 121 | 0.993 | 1.012 | 1.04 | 8.3 | 56 |
| second | 1 | 1,207 | 1.054 | 0.970 | 1.06 | 25.7 | 535 |

**P1 failed**, on one of six: the first hour at T = 1 s, w½ 9.5% under 2.0795 σ_q, the band being 5%. The other five
held, from 0.2% to 4.5%. The script printed "P1 FAILED" but exited 0, which it should not have.

*Written after the run, a reading and no rescue* (`runs/k-layout/robust.py`, output `robust.txt`). Where it failed, SD(z)
is 1.065, the noise read by the standard deviation being inflated by a few bins far out (one past 5); read by the median
absolute deviation it is 0.992, and against that w½ is 2.9% under. On all six the robust reading is within 3%. So the
width two reads keep one box at follows the bulk of the noise, and a few far bins move the standard deviation without
moving the width. At T = 0.01 s the median deviation is itself off by the share's steps of a tenth (1.048 on both). The
plan named the standard deviation, so P1 stands as failed.

**What it says.** On these photons the finest width a still thing allows goes with its noise, w½ √n between 1.00 and
1.08 across a hundredfold in n, the shot-noise law (classical, a reproduction). The counts that follow are the layout's:
equal weight about 0.76 √n (2.4 to 25.7), equal width about 0.46 n (5.6 to 535). The data set the width and choose no
layout. Never that the photons find a K. No R number is taken.

*Later the same day* (R1945; Tom: "fish eye is the distortion that noise is compared against"). The noise hypothesis
holds the noise against the fisheye next to home, and not against a place's width, which is what this run measured. So
the run stands as a run about width, P1 failed on one of six, and is no test of the hypothesis as it is now said. The
0.8/σ² it set out from is no longer the hypothesis's number.
