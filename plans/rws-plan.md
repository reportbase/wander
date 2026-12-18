# RWS: the read–write cycle on synthetic streams

*Plan, predictions and kills written 18 December 2026, before the run's script and before any stream was drawn for it
(Claude; Tom: "let's first show that it could be done on a synthetic stream", after `read-write.html`, the proof of
concept). The code was checked free first (no `plans/rws-plan.md`, no `runs/rws/`, no RWS in SPN). Nothing above the
"Runs" line is edited after a run.*

## The question

`read-write.html` runs the read–write cycle on a stream. Each value is read against the pivot, as a share r = x/p, on K
equal-heat slots fixed from K alone. The k = log₂ K reads, with the handover between them, are synthesized into a write
(R1664): one slot of K kept. The write is the record, and it moves the pivot by the slot it kept, with BTL run 3's gear.
The next value is read on the same stage from the new pivot. No value is stored, and the reader makes no transcendental
call.

The page's own probe ran one seed for 20,000 values; it shows the cycle and settles nothing. Before the cycle is put on a
measured stream, this run asks whether it does, on streams whose paint is known exactly, what the hypothesis says it
does:
- it holds the stream's centre at the corner;
- it keeps a record whose lean is the paint's;
- it pays a cost fixed from K whatever N;
- against the double vantage's routes, it is better where the stream moves and worse where it holds still.

The paint is synthetic because the run is about the machinery, not about any play. It is no evidence about a measured
stream (CLAUDE.md: real data or exact mathematics), and it puts a stream through the read's machinery, as R1696 asks. It
asks nothing of whether a stream falls as the Cauchy.

## The machinery (as `read-write.html`, unchanged)

- **The stage.**
  - Edges and middles are fixed from K alone: the 2K-slot corners, built level by level from their neighbours by square
    roots.
  - Each slot's factor F_j is its middle share rooted five times (F_j = mid_j^(1/32)).
- **The read.** r = x/p is read k times. The bit is r ≥ 1. The handover between reads is r ↦ 2r/(1 − r²) below the
  corner and r ↦ ½(r − 1/r) above it. The k bits are the slot j.
- **The write.**
  - The record keeps j.
  - The pivot moves: p ← p · F_j^(2^g).
  - The gear g goes up by one after three bits on one side (non-overlapping) and down by one on a flip, capped at 6.
  - p starts at 1.
- **The double vantage's routes, beside it:**
  - the carried mean of all values;
  - the log filter L ← L + (ln x − L)/32 (one logarithm a value; BTL's rival);
  - the exact median of all N (every value kept);
  - the exact median of the last W = 256 values (a window kept), new here.

## The streams

N = 1,000,000 values each. The first 10,000 are burn-in, left out of every statistic; the count n = 990,000 is what is
scored. Each stream is drawn by mulberry32 from seed 20261219 + 100·i, i the paint's index in this list. The same stream
is read at K = 2, 16 and 256. The value is x = c(n)·Z, with c(n) the paint's median at value n and Z a factor with
median 1:

| i | paint | c(n) | Z |
| --- | --- | --- | --- |
| 0 | steady | 3 | lognormal, σ = 0.5 |
| 1 | skewed | 2 | exponential / ln 2 |
| 2 | heavy | 5 | lognormal σ = 0.3, ×10⁴ with chance 0.005, ×10⁻⁴ with chance 0.005 |
| 3 | the stage's own | 1 | ∣u/w∣, (u, w) even in the unit disc |
| 4 | drifting | exp(2 sin(2πn/5000) + 0.6 sin(2πn/900)) | lognormal, σ = 0.5 |
| 5 | jumping | 1 and 100, alternating every 1,500 values | lognormal, σ = 0.5 |

The paint's functions (the logarithms, the sines) are the stream's, drawn by the script. They are not the reader's, and
they are not counted.

## Known beforehand

- **The page's probe** (seed 20261218, 20,000 values; `docs/files.md`, 18 Dec 2026):
  - drift: the pivot 0.09 to 0.13 off in ln (the log filter 0.105);
  - jumps: the pivot 0.29 to 0.42, the filter 0.57, the carried mean 2.85, the median of all 2.76;
  - heavy tails: the pivot 0.06 to 0.11, the mean 3.96;
  - steady streams: the stored median best, and the filter better than the pivot;
  - the handover and the stage's edges agreed on all 360,000 slots.
- **BTL runs 3 and 5:**
  - a one-bit read with a gear recovers from a jump four to five times faster than the constant-gain log filter;
  - a gear and 128 Cauchy slots recover at the geared filter's pace.
- **ENS run 4:** on a leaning stream K slots give up balance, never place; the shortfall floors at the paint's lean.
- **CBU run 3:** the table-free reader (the handover) names BIT's slots exactly.
- **The theory, worked in `runs/rws/predict.py` before any stream was drawn** (`runs/rws/predict.txt`):
  - **The balance point.** The pivot settles where the write's mean move is nothing: Σ q_j(b) ln mid_j = 0.
  - **At K = 2** the two factors are reciprocal, so b is the median for every paint.
  - **At K > 2, paint symmetric in ln about its median.** The exchange pairs the middles (mid_j · mid_(K−1−j) = 1),
    so b is again the median. This covers the steady, heavy and Cauchy paints.
  - **At K > 2, skewed paint.** It is not symmetric in ln, and b falls below its median:
    - K = 16: ln(b/m) = −0.1884, with 0.4368 of writes below the corner;
    - K = 256: ln(b/m) = −0.2095, with 0.4300 below.

    A K > 2 cycle balances the quantized log-ratios, which is the median only when the paint is symmetric in ln.
  - **The record's lean** at b, with the pivot held still (log₂ K − H of the slot shares):

    | paint | K = 2 | K = 16 | K = 256 |
    | --- | --- | --- | --- |
    | steady | 0 | 0.7545 | 0.7672 |
    | skewed | 0 | 0.1187 | 0.1314 |
    | heavy | 0 | 1.3112 | 1.3787 |
    | the stage's own | 0 | 0 | 0 |

    A pivot that jitters widens the paint the slots see. A side check in planning found that 0.15 of jitter in ln takes
    the steady paint's lean at K = 16 from 0.7545 to 0.7063.

## Predictions

Each prediction is scored at every K unless it says otherwise.

- **S1, two routes to one slot.**
  - **Prediction.** The handover's slot equals the stage's edge search on every value, except values within rounding of
    an edge: at most 10 of each million at K = 16 and 256, and none at K = 2.
  - **Kill KS1:** more.
- **S2, cost fixed from K.**
  - **Prediction.** The reader keeps 3 numbers and makes 0 transcendental calls. Its work per value (k reads plus g
    squarings) is the same in the first and the last tenth of the scored steady stream, within 10%.
  - **Kill KS2:** a transcendental call, or work per value differing by more than 10%.
  - **Reported:** the exact median of all keeps N values; the window keeps 256.
- **S3, place.**
  - **Prediction, the share of writes below the corner:**
    - **K = 2, every stationary paint** (steady, skewed, heavy, the stage's own): 0.5 ± 0.0020, the band 4 sd of a fair
      coin over 990,000 writes. The loop's bits are anti-correlated, which narrows their spread, so the band is
      generous.
    - **K > 2, the three paints symmetric in ln** (steady, heavy, the stage's own): the same band.
    - **K > 2, the skewed paint:** predict.txt's share ± 0.01.
  - **Prediction, the pivot's median over the scored values**, ln(p/m): predict.txt's ln(b/m) ± 0.03 (0 except the
    skewed paint at K > 2).
  - **Kill KS3:** any of these outside its band. In particular, a K > 2 cycle on the skewed paint settling at the median
    (ln(p/m) within 0.03 of 0) kills it.
- **S4, a moving stream** (drifting, jumping):
  - **(a)** The pivot's r.m.s. ln-error from c(n) is at most a third of the carried mean's and of the exact median of
    all's.
  - **(b)** After each jump past the burn-in (660 of them), the median count of values until the pivot first comes within 0.5 in ln
    of the new centre is at most 30. Its median count until it stays within 0.5 for 50 values running is at most 100. Its
    first hit is faster than both the window's and the log filter's.

    From the arithmetic:
    - K = 2 steps 0.0275 in ln at gear 0, doubling each gear, and needs about 15 to 20 values to cover ln 100;
    - the window needs W/2 = 128 values;
    - the filter needs about 70.
  - **(c)** On the drift, the pivot's r.m.s. ln-error is within 1.5 times the better of the window's and the log
    filter's.
  - **Kill KS4:** any of (a), (b) or (c) failing at any K.
- **S5, heavy tails and the stage's own paint.**
  - **Prediction.** The pivot's r.m.s. ln-error from the median is at most 0.35, and the carried mean's at least 1.
  - **Kill KS5:** either failing.
- **S6, the record is the paint's** (stationary paints, K = 16 and 256).
  - **Prediction.** The measured lean, log₂ K − H of the record's slot shares over the scored values, lies between two
    bounds:
    - **above:** predict.txt's lean − 0.03 with the pivot's measured jitter folded in (the paint seen through a normal
      in ln of the measured sd of ln(p/b), by Gauss–Hermite, in `runs/rws/check.py`);
    - **below:** predict.txt's lean + 0.01.

    On the stage's own paint, the lean is at most 0.01.
  - **Kill KS6:** outside.

**Reported, not scored:**
- each route's r.m.s. ln-error on every paint, and the steady paint's ranking (the hypothesis expects the double
  vantage's stored routes to win when the stream holds still);
- the bits held per write (H of the record);
- the gear's share of time at each level.

## What the run does

1. `runs/rws/rws.mjs` (Node) draws each stream and runs the cycle and the four routes. It writes the statistics as JSON
   (`runs/rws/run1.json`).
2. `runs/rws/check.py` scores S1 to S6 against this plan and `predict.txt` (`runs/rws/run1.txt`).

Neither is written yet.

## Runs
