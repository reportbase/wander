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

- **Run 1** (18 Dec 2026; `runs/rws/rws.mjs`, `runs/rws/check.py`, `runs/rws/run1.json`, `runs/rws/run1.txt`, sha256s in
  `runs/rws/run1-sha256.txt`; 13 s for 18 streams of 10⁶). **Killed by KS3** on one paint. S1, S2, S4, S5 and S6 were
  not killed.
  - **S1 held.** The handover and the stage's edges named the same slot on all 18 million values (0 mismatches).
  - **S2 held.**
    - The reader's per-value code calls no Math function (checked on its text).
    - It keeps 3 numbers.
    - Its work per value (reads plus gear squarings) was 1.292, 4.311 and 8.312 in the first tenth of the steady stream
      and 1.296, 4.316 and 8.318 in the last (0.07% to 0.28% apart).
    - The exact median of all kept 10⁶ values.
  - **S3: killed on the skewed paint at K > 2.**
    - Every other case held:
      - the share below the corner was 0.4996 to 0.5003;
      - the pivot's median ln(p/m) was −0.012 to +0.003.
    - **The skewed paint at K > 2.** The pivot settled below the median, as predicted, but nearer to it than the
      gear-free balance point:
      - ln(p/m): −0.143 against −0.188 at K = 16, and −0.159 against −0.210 at K = 256;
      - the share below the corner: 0.4525 and 0.4472, against 0.4368 and 0.4300.

      Both readings are outside their bands (± 0.03 and ± 0.01). The plan left the gear out of the balance, as
      symmetric in the two sides. It is not, on a paint that is not symmetric in ln: the runs on the two sides differ,
      and the gear moved the balance about a quarter of the way back toward the median.

    The finding stands as killed. A balance with the gear in it would be a new run with its own prediction.
  - **S4 held.**
    - **(a)** The pivot was 0.109 to 0.139 off on the drift and 0.271 to 0.386 on the jumps. The carried mean was 1.807
      and 2.887 off, and the median of all 1.477 and 2.454.
    - **(b)** Over 660 jumps the pivot's median first hit was 15 values at K = 2 and 11 at K = 16 and 256. It settled
      in 17, 12 and 12. The log filter's first hit was 70, the window's 152. The carried mean and the median of all
      never came within 0.5 inside a segment.
    - **(c)** On the drift, the pivot's error was 1.137 times the better rival's (the log filter, 0.122) at K = 2, and
      0.894 and 0.891 times at K = 16 and 256.
  - **S5 held.**
    - Heavy tails: the pivot was 0.072 to 0.102 off, the carried mean 3.979.
    - The stage's own paint: the pivot was 0.222 to 0.268 off, the mean 2.496.
  - **S6 held.** The record's lean was the paint's, less what the pivot's jitter folds in. Measured against the value
    with the jitter folded in:

    | paint | K = 16 | K = 256 |
    | --- | --- | --- |
    | steady | 0.7371 (0.7370) | 0.7501 (0.7498) |
    | skewed | 0.1013 (0.1042) | 0.1116 (0.1164) |
    | heavy | 1.2774 (1.2764) | 1.3108 (1.3080) |
    | the stage's own | 0.0003 | 0.0006 |

    The bits held a write were 3.26 to 4.00 at K = 16 and 6.69 to 7.999 at K = 256.
  - **Reported.**
    - **The steady paint.** Every stored route beat the pivot (0.088 to 0.133): the median of all (0.0008), the window
      of 256 (0.040) and the log filter (0.063). The carried mean (0.125) sat between the pivot's K = 2 and K = 16
      errors.
    - **The window of 256** beat the pivot on all four stationary paints. It lost to the pivot on the drift (0.416) and
      the jumps (1.266), where its 256 values lag.
    - **The gear** sat at 0 for 73% of the steady stream and at 1 for 23%. It reached 3 for 0.2 to 0.4%.
  - **What it shows.**
    - On streams of known paint, the cycle of `read-write.html` does what the hypothesis says of it:
      - two routes name one slot;
      - the cost is fixed from K whatever N, with no value kept and no transcendental call;
      - the pivot sits at the median whenever the paint is symmetric in ln, and at K = 2 on every paint;
      - the record's lean is the paint's (ENS run 4's finding again, here predicted to the third decimal once the
        pivot's jitter is folded in).
    - Where the stream moves, the cycle beats every route that carries history. After a jump it is back in 11 to 15
      values, against the log filter's 70 and the window's 152; on the drift it ties the filter.
    - Where the stream holds still, keeping values wins plainly, as the double vantage should.
    - The kill shows where a K > 2 cycle is not a median reader. On paint skewed in ln it balances the slots'
      log-middles, and its gear pulls that balance partway back toward the median. The run predicted the first and
      not the second.
  - **A reproduction.** The pieces are Robbins–Monro stochastic approximation, the frugal streaming median (Ma,
    Muthukrishnan and Sandler 2013), Jayant's adaptive step, and the quantile quantizer's lean as relative entropy
    (Cover and Thomas §5.4). The cycle on the stage, read and written as one machine, is the reading, ours. The paint is
    synthetic: this run shows the machinery works as stated, and is no evidence about a measured stream.
