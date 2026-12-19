# QRT: the spread held in K = 4 slots by one bit a pivot

*Plan, predictions and kills written 19 December 2026, before any script on the data below and after the band
(`runs/qrt/band.py`, simulated streams only, R1668) (Claude; Tom: "proceed", to looking into BIT and BTL for a core test,
then "yes", to writing the spread test's plan and predictions). Nothing above the "Runs" line is edited after a run.*

## The question

BTL closed one read–write cycle into a loop at K = 2: one bit a cycle, near or far of the corner, moves the pivot one
step, and the pivot settles on the stream's median, the stream's location in thumbs, whatever its scale. It said nothing
about the stream's spread. This run asks what the same machinery holds of the spread at K = 4: three pivots, started at
the edges of four equal-heat slots about the thumb, each read at K = 2 (one comparison, one bit) and each written by one
move, so that the outer two rest where a quarter of the stream lies beyond them. The spread is then the ratio of the two
outer pivots, a quantity of the record (three counters), held at a cost fixed by K, never by N.

It is put against the double vantage's route twice. In Track 1 against the full scan: the stream sorted, its quartiles
read off, N held. In Track 2 against the running moments: a constant-gain mean of ln x and of |ln x − μ|, a 64-bit float
read and kept each cycle, while the stream's spread jumps. Each is judged against its own full-scan target; the
quartiles are judged against the stream's own sorted quartiles, never against the stage's.

R1696: the test puts measured streams through the read's machinery (slot edges, one bit, the write moving a pivot) and
measures what is held, lost and paid against the double vantage's route. One of the three streams is not Cauchy paint
(LIGO's whitened amplitudes, close to half-normal), and on it the read keeps the stage's constants unchanged: the stage
is fixed, the paint varies (R1695). Nothing here asks whether a stream falls as the Cauchy.

A reproduction under R1598, of a known kind: a sign rule with unequal steps settles on a quantile (Robbins and Monro
1951; with the step 1/k, the stochastic-approximation quantile, asymptotically as efficient as the sample quantile, by
Bahadur's representation, 1966); with unequal up and down steps it is the weighted up-down rule of psychophysics
(Kaernbach 1991; Derman 1957 for the biased coin, Wetherill 1963 for the transformed rule); a quantile ratio as a
measure of spread is the interquartile range read in logs. What the run adds to the series is the test: the read's own
K = 4 slot edges as the start, scale-free, on measured streams, against fair referees, with each band sized by simulation
before the data are read.

## Known beforehand

- **The K = 4 slot edges.** Four equal-heat slots about the thumb H have edges H(√2 − 1), H and H(√2 + 1): roots only, no
  angle (the corner's halvings, CBU). They are the stage's quartiles, so the outer pivots start where the stage puts a
  quarter beyond each, and the writes carry them to where the paint puts it.
- **The rule.** The lower pivot steps up one when x > H₁ and down three when not; it rests where P(x > H₁) = ¾. The upper
  steps up three when x > H₃ and down one when not; it rests where P(x > H₃) = ¼. The middle ±1, the median (BTL). All
  comparisons strict.
- **The wander** (small step δ, classical OU approximation). A loop with steps +aδ and −bδ about a quantile where ln x
  has density f_Y: drift −(a + b)δf_Y·e, step variance abδ², so Var e ≈ abδ/(2(a + b)f_Y). At the median, a = b = 1,
  Var = δ/(4f_Y) = πδ/4 under the stage (BTL). Under the stage, ln s has density 1/(π cosh y), and at a quartile
  cosh y = √2, f_Y = 1/(π√2). The two outer loops share their input: their steps' covariance is δ² (the three
  cases x < H₁, between, x > H₃, at ¼, ½, ¼: steps (−3, −1), (+1, −1), (+1, +3)), each step's variance 3δ², and both decay
  at λ = 4δf_Y. So Var(e₃ − e₁) = (2·3 − 2)δ²/(2λ) = δπ/√2: at BTL's δ = 0.0509, RMS 0.336 in ln, or 0.191 of the stage's
  log quartile ratio 2 asinh 1 = 1.7627. The band's simulation gives 0.1955 (2.5% above, the nonlinearity).
- **Scale and spread.** The spread is injected as a power about the median, x = m(s/m)^γ: every log spread times γ, the
  median kept. The read's fixed step is a fixed part of a thumb, so its wander in ln grows as √γ (f_Y falls as 1/γ) and
  its error as a share of the spread falls as 1/√γ; the DHV's constant-gain moments scale with γ, so their relative error
  is flat in γ. The two must cross: the read better on wide spreads, worse on narrow ones. The read's location wander
  grows as √γ, the DHV's mean of ln x as γ.
- **After a spread jump** the read's outer pivots move at most 3δ a cycle, so a jump to a wide spread is slow (γ 1 to 16:
  the lower quartile moves 13.2 in ln, the band's median 432 cycles), and the DHV's moment, reading the error's size,
  is logarithmic (45). A jump to a narrow spread is a first passage: the read's error crosses the recovery line on its
  way down and wanders about a level above it (at γ = ¼ its steady relative error, 0.44, is above the line, 0.25).
- **The moments against the quartiles at n = 1000.** Under the stage, the mean absolute deviation of ln s is a more
  efficient measure of spread than the log quartile ratio (the full scans' own block errors: 0.0286 against 0.0398, the
  band). So against the DHV's running moment the read pays both the measure (quartiles, 1.39×) and the running
  (1.12×): the band's median 1.54.

## Design

**Data.** Three streams, cached outside the repository (BIT_CACHE):
- *LIGO slopes:* BIT run 1's 2,080,768 slopes |L/H| (whitened as FWD, IQR-scaled), by `runs/bit/bit.py`'s `ligo()`
  taken unchanged by name, as BTL did; sha256 as FWD run 2.
- *KiDS slopes:* BIT run 1's 597,661 slopes |e₂/e₁| from KiDS-450 G9, by its `kids()`; sha256 as ISO run 2.
- *LIGO |H|:* the same whitened, IQR-scaled H1 series that `ligo()` builds (the same files, sha256 and lines; exact
  zeros dropped), its absolute values: amplitudes, close to half-normal, not Cauchy paint.

Each stream is shuffled once by a seeded permutation (seed 20261213, BTL's), so that successive samples are independent.
The full scan of the whole shuffled stream gives its targets: m (median), W₀ = ln(q₃/q₁) (numpy's linear quantiles),
M₀ (mean of ln s) and A₀ (mean |ln s − M₀|). The trackers are `runs/qrt/trackers.py`, the same lines the band ran.

- **Track 1, stationary.** Disjoint blocks of n = 1000 cycles over the whole stream (2,080, 597 and 2,080 blocks), each
  with its own V\* drawn log-uniform over 10⁻⁵ to 10⁵ (seed 20261219) and the thumb at V\*m. The read: three pivots from
  the K = 4 edges, decaying steps (the stage's Robbins–Monro constants, named: π/(2k) at the median, π√2/(4k) a unit at a
  quartile). The DHV: running means of ln x and of |ln x − μ|. Scored over blocks: R₁, the RMS of ln(ŵ/W₀) (ŵ the read's
  ln(H₃/H₁)); E₀, the RMS of ln(w_b/W₀) (w_b the block's own sorted quartile ratio, the full scan of the 1,000); R_b, the
  RMS of ln(ŵ/w_b); D₁, the RMS of the DHV's ln(â/A₀); the median's RMS.
- **Track 2, spread jumping.** The first 108,000 samples of the shuffled stream in 36 segments of 3,000 cycles, γ
  running 1, 4, 1, 16, 1, ¼ six times. Fixed steps at BTL's matching, δ = 0.0509 (the median's steady RMS 0.2) and the
  DHV's gain g = 2δ/π = 0.0324 (the same τ). The read's state is three integer counters k with H = H₀α^k, kept by one
  multiplication a move; it starts at the K = 4 edges about m, the DHV at ln m and A₀. Scored per γ: the steady RMS over
  cycles 1,000 to 3,000 of each segment of the read's relative spread error ln(ŵ/γW₀) (ŵ floored at δ/2) and of the DHV's
  ln(â/γA₀), their ratio, and both location errors (ln H₂ − ln m; μ − ln m − γ(M₀ − ln m)). Per jump kind, the median
  over its six jumps of the first cycle with relative spread error under 0.25.
- **Counts.** What each tracker does a cycle, from its lines (no float needed for the read's state), and the largest |k|
  any counter reached in Track 2.
- **Reported, no prediction:** Track 2 on LIGO's slopes in time order (whitened samples are close to but not exactly
  independent); the recoveries into γ = ¼ and back from it (a first passage, above).

**The band** (R1668; `python3 runs/qrt/band.py`, run 19 December 2026 before any data were read; outputs
`runs/qrt/band.txt` and `band.json`, sha256 `c9131c44…85db5a` and `fc430753…6d716`, see `runs/qrt/band-sha256.txt`):
the same trackers on streams of the data's sizes, half-Cauchy (|z₁/z₂|) for the two slope streams and half-normal (|z|)
for |H|, 40 replicates of Track 1's blocks and 200 of Track 2. Each band below is the simulation's 0.5% to 99.5% points
across replicates, widened for the data's departure from the model by 10% at each end (×0.9 below, ×1.1 above) for the
error statistics and their ratios, and by 20% for recoveries (BTL's allowances). Medians in brackets.

## Predictions

On the three streams, shuffled (LIGO slopes; KiDS slopes; LIGO |H|):

- **Q1 (the read holds the spread as the scan does).** Track 1, R₁/E₀ in [0.977, 1.267] (1.12); [0.951, 1.311] (1.13);
  [0.973, 1.263] (1.11). Three counters and a stream of comparisons hold the log quartile ratio within about an eighth
  of what sorting the 1,000 does.
- **Q2 (the moments against the quartiles).** Track 1, R₁/D₁ in [1.338, 1.784] (1.54); [1.285, 1.837] (1.55);
  [1.200, 1.582] (1.38).
- **Q3 (the read's spread wander).** Track 2, the read's steady relative spread error:

  | γ | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | 0.168 to 0.224 (0.196) | 0.168 to 0.225 (0.195) | 0.203 to 0.268 (0.234) |
  | 4 | 0.075 to 0.121 (0.096) | 0.077 to 0.122 (0.096) | 0.090 to 0.143 (0.113) |
  | 16 | 0.033 to 0.075 (0.049) | 0.033 to 0.073 (0.049) | 0.039 to 0.081 (0.057) |
  | ¼ | 0.375 to 0.505 (0.438) | 0.374 to 0.505 (0.435) | 0.478 to 0.633 (0.552) |

- **Q4 (the DHV's is flat in γ).** The DHV's steady relative spread error, at every γ: 0.097 to 0.146 (0.119) on both
  slope streams, 0.104 to 0.155 (0.128) on |H|.
- **Q5 (the split).** The ratio of the two (read over DHV):

  | γ | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | 1.375 to 1.898 (1.63) | 1.406 to 1.918 (1.64) | 1.560 to 2.136 (1.83) |
  | 4 | 0.642 to 1.018 (0.80) | 0.643 to 1.032 (0.80) | 0.715 to 1.090 (0.88) |
  | 16 | 0.278 to 0.596 (0.41) | 0.281 to 0.578 (0.41) | 0.309 to 0.623 (0.45) |
  | ¼ | 2.991 to 4.387 (3.68) | 2.931 to 4.430 (3.67) | 3.477 to 5.249 (4.32) |

  So the read is the worse at γ = 1 and ¼ and the better at 16 on every stream; at γ = 4 the bands straddle 1.
- **Q6 (the jump split).** Median recovery, read and DHV, in cycles:

  | jump | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | to 4 | read 49 to 142 (85); DHV 19 to 67 (38) | read 50 to 148 (84); DHV 19 to 64 (38) | read 34 to 114 (58); DHV 19 to 76 (40) |
  | 1 from 4 | read 49 to 119 (78); DHV 46 to 95 (68) | read 50 to 116 (78); DHV 47 to 98 (69) | read 34 to 91 (58); DHV 47 to 115 (73) |
  | to 16 | read 296 to 608 (432); DHV 24 to 80 (45) | read 302 to 584 (432); DHV 25 to 70 (44) | read 210 to 433 (308); DHV 26 to 83 (48) |
  | 1 from 16 | read 215 to 389 (292); DHV 87 to 158 (120) | read 217 to 374 (292); DHV 87 to 160 (120) | read 164 to 320 (236); DHV 88 to 173 (127) |

- **Q7 (the location, BTL's tie again).** At γ = 1 the read's and the DHV's steady location RMS are each in
  [0.173, 0.234] (0.20) on the slope streams; on |H| the read's in [0.150, 0.198] (0.17) and the DHV's in
  [0.121, 0.164] (0.14).
- **Q8 (the counts).** The read: three comparisons, three counter steps and three multiplications a cycle, no
  transcendental call and no root; its largest |k| in [278, 391]; [276, 397]; [234, 345], a counter of 10 bits. The DHV:
  one ln a cycle (and an absolute value).

**Kill KQR.** The run's claim, that three pivots started at the K = 4 slot edges and moved by one bit each hold the
stream's spread as its own full scan does and wander as predicted, is killed if Q1, or Q3 at γ = 1, fails on any of the
three streams. Q2, the rest of Q3, and Q4 to Q8 are each killed alone if outside their bands, and recorded so.

## What it would show

If Q1 and Q3 hold: the read's record, three counters at K = 4, holds a measured stream's spread (not only its location)
nearly as the full scan of N does, at a cost fixed by K, on Cauchy paint and on paint that is not, with the stage's own
constants. If Q5 and Q6 hold, the price is located: a fixed step is a fixed part of a thumb, so the read resolves wide
spreads better than the DHV's moments and narrow ones worse, and recovers slowly from a spread that widens (slew) and
quickly into one that narrows; the DHV's moments read the error's size and pay a float and a logarithm a cycle. Q2 says
how much of the read's handicap at n = 1000 is the measure (quartiles against moments) and how much is the running.
A reproduction of known estimators read as the cycle, not a new result.

## Runs

### Set aside, not run (19 December 2026)

Tom asked whether QRT helps the read–write thesis, and on reading it again it helps only a little. It runs three
independent one-bit loops beside each other. The K = 4 slot edges only set where they start: no slot is kept as one
write and nothing is handed over. Its outcome is also largely fixed in advance by classical quantile tracking, which the
band reproduced to within 2.5%. Tom chose the cycle itself instead: `plans/apr-plan.md` (APR), one read in the stage's
four slots, a two-bit write and the next read laid from it. The plan, the band and its hashes above stay as the record.
