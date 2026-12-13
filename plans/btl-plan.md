# BTL: one bit a cycle, closed into a loop

*Plan, predictions and kills written 13 December 2026, before any script and before any run on the data below
(Claude; Tom: "Yes—merge the one-sentence bit/write fix … and write the `BTL` plan before running anything.", with four
corrections to the first draft, each checked before it was taken in: the wander as √δ, the tie and the jump split against
the log-domain filter, two tracks instead of one race, and bits per cycle as bandwidth, the state a counter). Nothing
above the "Runs" line is edited after a run.*

## The question

R1644 measures one read–write cycle's capacity: K slots of the sweep, 1 to log₂ K bits a write (BIT run 1: the corner
split at K = 2 is the first bit, on LIGO and KiDS). R1645 says how a write sets up the next sweep: it moves the pivot,
and the next sweep's 0 and 1 are where the pivot now is. Neither has been run as a loop. This run closes it: a reader of
capacity K = 2 reads one bit a cycle, near or far of its corner (is the arriving slope's amount above or below its thumb
H?), and writes one move of its pivot, H ← H·α or H ← H/α. The question is what one bit a cycle buys in action, against
the DHV's estimators of the same scale, on measured directions, with the scale V\* placed anywhere across ten decades
and jumping during the run.

A reproduction under R1598, of a known kind. Stepping toward the short side settles on the median: Robbins and Monro's
sign rule (1951; `papers/unit-rule.md`, the archived *Observation from Somewhere* §7.6); with a multiplicative step it is
the up-and-down method (Dixon and Mood 1948), psychophysics' staircase, a random walk in ln H; a bang-bang loop in
control. MMT case 4 warns that a sign loop's edge over a mean-like loop can be smaller than it looks (1.12× under a
wrapped Cauchy, not the 2× predicted; killed). What is new to the series is the test: the loop scale-free across ten
decades, on measured slopes, against fair referees, its numbers predicted from the turn's weight alone.

**The bridge.** The slopes are measured; the scale is injected: each cycle's arriving amount is x_n = V\*_n · s_n, with
s_n a measured slope and V\*_n a known schedule. V\* is the amount a read never has (R1613); here the run holds it, so
each tracker's error, e_n = ln H_n − ln(V\*_n · m), can be scored. m is the stream's own median slope, a property of the
data computed in the run, not a free parameter (≈ 1 for both: LIGO's slopes are IQR-scaled, KiDS's |e₂/e₁| exchange-
symmetric).

**Bits.** "One bit a cycle" is the observation's bandwidth: what the read hands the write. The 1-bit loop's state needs
no float: H_n = H₀·α^{k_n}, k_n a signed integer, and ten decades at δ = ln α = 0.0509 are 452 steps, a counter of
10 bits (§1's "what is kept is a count laid over writes"). The log-domain referees read a 64-bit float each cycle and
keep one.

## Known beforehand

For the turn's weight on slopes, s half-Cauchy (density (2/π)/(1 + s²)), Y = ln s has the hyperbolic secant density
f(y) = 1/(π cosh y) (R1643): median 0, f(0) = 1/π, Var Y = π²/4, and the Fisher information for a shift of Y is
I = E[tanh² Y] = ½ (Cramér–Rao: variance 2/n). Derived before this plan, small-step and large-n asymptotics, classical:

- **The log mean** (a running mean of ln x): variance (π²/4)/n, efficiency 2/(π²/4) = 8/π² = 81.06%.
- **The sign rule's efficiency:** 4f(0)²/I = 8/π², the same. A decaying-step sign rule, δ_n = π/(2n) (the optimal
  1/(2f(0)n)), has variance (π²/4)/n: one bit a cycle ties the log mean on stationary data.
- **The fixed-step 1-bit loop**, e ← e + δ·sgn(Y − e): restoring drift 1 − 2F(e) ≈ −(2/π)e, step variance δ²; at
  stationarity E[e²] = πδ/4, so RMS e = √(πδ/4) = 0.886√δ (0.0886 at δ = 0.01, 0.198 at δ = 0.05). Its time constant is
  τ = π/(2δ).
- **The constant-gain log-domain filter** (an exponentially weighted mean of ln x, the steady-state Kalman filter of a
  random-walk level in the log domain), gain g = 1/τ: variance g·Var Y/2 = π²/(8τ). The fixed-step 1-bit loop at the same
  τ: π·π/(2τ)/4 = π²/(8τ). **At equal τ the two tie exactly.**
- **The rational-score loop**, ln H ← ln H + η·r, r = (x² − H²)/(x² + H²) = tanh(Y − e) (the efficient score of f, the
  −cos 2θ of KAL run 2), held π-free and log-free as H ← H·(1 + ηr/2)/(1 − ηr/2) (= H·e^{ηr} to third order, with no
  even term, so no bias at second order): drift −e/2, step variance η²/2, variance η/2 = 1/τ at τ = 2/η, the Cramér–Rao
  rate; against the log filter's π²/(8τ), smaller by π²/8 (RMS ratio √8/π = 0.900). One division a cycle, no
  transcendental. With decaying gain η_n = 2/n, variance 2/n, RMS ratio to the log mean 0.900.
- **After a jump of Δ = |Δ ln V\*|,** matched at steady RMS σ = 0.2 (δ = 4σ²/π = 0.0509, τ = 30.8, g = 0.0324, η = 0.0649):
  - the 1-bit loop is slew-limited, δ a cycle once |e| ≫ 1, so it reaches |e| < σ after about (Δ − σ)/δ cycles, linear
    in decades: 41 at one decade, 222 at five, 448 at ten;
  - the log filter reads the error's size and decays as Δ·e^{−n/τ}, so it reaches σ after about τ·ln(Δ/σ) cycles,
    logarithmic in decades: 75 at one decade, 125 at five, 146 at ten;
  - they cross near two decades: the 1-bit loop is faster for small jumps, the log filter for large ones;
  - the rational-score loop's step is bounded by η (|r| < 1), so it too is slew-limited, at about (Δ − σ)/η: 32, 174, 352.
- **Amounts, not logs.** A running mean of x has no mean to settle on (the turn's weight has no first moment); an
  exponentially weighted mean of x (a linear-domain Kalman filter) is kicked by every far slope.
- **The data depart a little from the turn.** FWD found LIGO's quartiles within 0.6% of the turn's; ISO's KiDS slopes as
  close. A departure in f(0) of a few percent moves the 1-bit RMS by half as much; the tolerances below allow 10%.

## Design

Data: the slopes of BIT run 1, by its fetchers (LIGO: 2,080,768 slopes |L/H|, whitened as FWD, IQR-scaled, sha256 as
FWD run 2; KiDS-450 G9: 597,661 slopes |e₂/e₁|, sha256 as ISO run 2), cached outside the repository. Each stream is
shuffled once by a seeded permutation (seed 20261213) so that successive slopes are independent; LIGO in time order is run
as well, reported, with no prediction (whitened samples are close to but not exactly independent).

- **Track 1, stationary V\*.** Disjoint blocks of n = 1000 cycles (2,080 on LIGO, 597 on KiDS), each with its own V\*
  drawn log-uniform over 10⁻⁵ to 10⁵ and H₀ = V\*·m (a start at the target; the transient is Track 2's). Scored at n:
  RMS of e over blocks. Trackers: the running mean of x (A1); the running mean of ln x (A2); the decaying-step sign rule,
  δ_n = π/(2n) (A3); the decaying-gain rational-score loop, η_n = 2/n (A4); the fixed-step 1-bit loop at δ = 0.01 and
  0.05, scored as the RMS of e over the last 500 cycles of each block after a burn-in of 500 (A5).
- **Track 2, V\* jumping.** One long run per stream: V\* steps by ±1, ±5 and ±10 decades in a fixed sequence (up and down
  alternately, each size six times, 36 jumps), 3,000 cycles between jumps, H₀ = V\*₀·m. Trackers matched at σ = 0.2: the
  fixed-step 1-bit loop (δ = 0.0509), the constant-gain log filter (g = 0.0324), the rational-score loop (η = 0.0649), and
  the linear-domain filter, an exponentially weighted mean of x at the same g. Scored: steady RMS of e over cycles 1,000
  to 3,000 after each jump; recovery, the first cycle after a jump with |e| < σ, as the median over the jumps of each size.
- **Counts.** Transcendental calls and square roots counted per cycle for each tracker (the instrument of BIT run 1, on
  only inside the loop); the 1-bit loop's k range.

## Predictions

On both streams, shuffled:

- **L1 (amounts fail).** A1's |e| does not settle: its block RMS at n = 1000 is above 1 (more than five times A2's), and
  the linear-domain filter's steady RMS in Track 2 is above 0.6 (three times the log filter's).
- **L2 (the log mean).** A2's RMS at n = 1000 is (π/2)/√1000 = 0.0497, within 10%.
- **L3 (one bit ties the log mean).** A3's RMS over A2's is within 10% of 1.
- **L4 (the rational score beats it).** A4's RMS over A2's is between 0.85 and 0.95 (predicted 0.900).
- **L5 (the fixed-step wander).** A5's RMS is √(πδ/4) within 10%: 0.0886 at δ = 0.01, 0.198 at δ = 0.05.
- **L6 (the tie at equal τ).** In Track 2, the 1-bit loop's steady RMS over the log filter's is within 10% of 1, both
  within 10% of 0.200; the rational-score loop's over the log filter's is between 0.85 and 0.95.
- **L7 (the jump split).** Median recovery within 20% of: 1-bit loop 41, 222, 448 cycles; log filter 75, 125, 146; the
  rational-score loop 32, 174, 352, at one, five and ten decades. So the 1-bit loop's ten-decade recovery is about twice
  its five-decade one (linear), the log filter's about 1.17 times (logarithmic), and the 1-bit loop is the faster at one
  decade and the slower at five and ten.
- **L8 (the counts).** The 1-bit loop: no transcendental call and no square root a cycle, its k within ±452 of its start
  over Track 2 plus the wander. The rational-score loop: no transcendental call. The log filter: at least one (ln x) a
  cycle.

**Kill KBT.** The run's claim, one bit a cycle ties the 64-bit log-domain filter at equal τ and splits from it after a
jump as predicted, is killed if L6 or L7 fails on either stream. L1 to L5 and L8 are each killed alone if outside their
bands, and recorded so.

## What it would show

If L3 and L6 hold: on measured slopes, a read of capacity two, its state a counter, holds a scale anywhere across ten
decades as well as the log-domain Kalman filter does at equal response, because the turn's weight makes the median and
the mean of ln s equally efficient (8/π² each); the difference is one bit a cycle in, against a float. If L4 holds, the
turn's own score, rational and log-free, beats both by π²/8. If L7 holds, the DHV's filter wins large jumps by reading the
error's size, and the 1-bit loop wins small ones: the price of one bit is the slew. A reproduction of known estimators
read as the cycle (R1644, R1645), not a new result; the rational-score loop's form was not searched for beyond KAL's
search.

## Runs

### Run 1 (13 December 2026; `python3 runs/btl/btl.py`, output `runs/btl/run1.txt`): KBT killed by L7 on both streams; L6, the tie at equal τ, holds on both

Data as planned, both hashes matched (BIT run 1's loaders, taken from `runs/bit/bit.py` by name). Medians m: LIGO
0.99833, KiDS 1.00188. Jumps as 36 (each of ±1, ±5, ±10 decades six times up and six times down, `[+1, −1, +5, −5, +10,
−10] × 6`: the plan's "each size six times, 36 jumps" read so that the count is 36), 3,000 cycles apart, 111,000 cycles.

Track 1 (RMS of e at n = 1000; 2,080 LIGO blocks, 597 KiDS):

| tracker | predicted | LIGO | KiDS |
| --- | --- | --- | --- |
| A1 mean of x | > 1 | 1.929 | 1.750 |
| A2 mean of ln x | 0.0497 | 0.0491 | 0.0528 |
| A3 sign rule, δ_n = π/(2n) | A3/A2 ≈ 1 | 0.0503 (1.024) | 0.0474 (0.898) |
| A4 rational score, η_n = 2/n | A4/A2 0.85–0.95 | 0.1280 (2.605) | 0.0584 (1.106) |
| A5 1-bit, δ = 0.01 | 0.0886 | 0.0894 | 0.0875 |
| A5 1-bit, δ = 0.05 | 0.198 | 0.2013 | 0.1993 |

Track 2, shuffled (steady RMS over cycles 1,000–3,000 after each jump; median recovery to |e| < 0.2, cycles, at 1, 5, 10
decades):

| tracker | LIGO steady | LIGO recovery | KiDS steady | KiDS recovery | predicted recovery |
| --- | --- | --- | --- | --- | --- |
| 1-bit loop | 0.2064 | 78, 262, 491 | 0.2041 | 92, 263, 489 | 41, 222, 448 |
| log filter | 0.2037 | 77, 118, 133 | 0.2056 | 68, 115, 132 | 75, 125, 146 |
| rational score | 0.1851 | 74, 213, 402 | 0.1853 | 96, 228, 386 | 32, 174, 352 |
| linear filter | 1.673 | none in 3,000 | 1.613 | none in 3,000 | |

In time order (reported, no prediction) the steady RMS was within 3% of the shuffled on both streams and the recoveries
within 20 cycles but one (LIGO 1-bit at one decade, 94).

- **L1 not killed.** A1 1.93 and 1.75; the linear filter's steady RMS 1.67 and 1.61, and it never came within σ of any
  target in 3,000 cycles.
- **L2 not killed.** A2 0.989 and 1.064 of (π/2)/√1000.
- **L3 not killed on LIGO (1.024); killed on KiDS (0.898,** 0.002 past the band). The sign rule beat the log mean.
- **L4 killed on both** (2.605 and 1.106).
- **L5 not killed.** All four within 2% of √(πδ/4). The counter and the multiplied float agreed to 4·10⁻¹⁵ in ln H.
- **L6 not killed, on both.** 1-bit over log 1.013 (LIGO) and 0.993 (KiDS), both near 0.200; rational over log 0.909 and
  0.901 (predicted 0.900).
- **L7 killed, on both.** Within 20%: the log filter at every size, the 1-bit loop at five and ten decades (+18%, +10%
  LIGO; +18%, +9% KiDS). Outside: the 1-bit loop at one decade (78 and 92 against 41), the rational score at one decade
  (74, 96 against 32) and five (213, 228 against 174). The split's form held: the 1-bit loop's ten-decade recovery is
  1.87 times its five-decade one on both (predicted about 2), the log filter's 1.12 and 1.15 (predicted 1.17). Its
  claim that the 1-bit loop is the faster at one decade failed: 78 against 77 (LIGO), 92 against 68 (KiDS).
- **L8 counts not killed:** per cycle, the 1-bit loop 0 transcendental calls and 0 square roots, the rational score 0
  and 0, the log filter 1 (ln x) and 0. **L8's k range killed** at the band the script set (|k| ≤ 463.9, 452.1 plus 3σ/δ of
  wander; the plan said "plus the wander" with no number): k reached 464 (LIGO) and 466 (KiDS).
- **Kill KBT: killed,** by L7 on both streams. The tie at equal τ (L6) held.

**Why, diagnosed after the run.**
- *L7: the approach.* The plan's recoveries took each loop at its full step all the way down (Δ − σ)/δ. Near the target
  the mean step is smaller: the 1-bit loop's mean drift is δ·(2/π)·gd(e) (gd the Gudermannian, the turn's CDF at e), the
  rational score's η·E[tanh(Y − e)], both ≈ e/2 per unit gain near 0. Integrated from Δ to σ (`runs/btl/approach.py`,
  `approach.txt`): the 1-bit loop 87, 271, 497; the rational score 82, 227, 405; the log filter 75, 125, 146. These are
  within 17% of every recovery measured, the log filter's crossing a little early from the noise at large jumps. So at
  σ = 0.2 the 1-bit loop is never the faster: the crossing near two decades does not exist, and the log filter is as fast
  at one decade and nearly four times as fast at ten. The price of one bit is the slew at every size, not only past two
  decades.
- *L4: the start.* At n = 1, η = 2, and the rational form is then exactly (1 + r)/(1 − r) = x²/H²: H₁ = x₁²/H₀, a jump
  of 2Y₁ in ln H, which a bounded score at gain 2/n cannot undo in 1,000 cycles (16 of LIGO's 2,080 blocks ended with
  |e| > 0.3, 3 of KiDS's 597; LIGO's largest first jump 16.6 in ln H). The other blocks give 0.0511 and 0.0525. A gain
  started at 2/(n + 10), not planned and not a verdict, gave 0.905 (LIGO) and 0.849 (KiDS) of A2. A fix is a new run with
  its own prediction.
- *L3 on KiDS: the median's mass and the sampling.* With 597 blocks each RMS carries about 3% sampling error (1/√(2B));
  A2 came out 6% high and A3 5% low. KiDS's ln s density at the median is 1.03/π without its 553 exact ties at s = 1
  (BIT run 1's), 1.17/π with them at a bin of 0.01; that mass at the median is what a sign rule reads and a log mean does
  not.
- *L8 k: the band.* The excess is 12 to 16 steps, 0.6 to 0.8 in ln H, 3 to 4σ of the wander: the expected largest
  excursion over 111,000 cycles at τ ≈ 31 (about 3,600 stretches, √(2 ln 3600)σ ≈ 4σ). The plan's words hold; the script's
  number was too tight.

What stands: on measured slopes, across ten decades, a loop reading one bit a cycle, its state a counter moved by one
multiplication and no transcendental call, held the scale to the same RMS as the log-domain filter at equal τ, as the
turn's weight predicts (8/π² each); the turn's rational score, also with no transcendental call, held it 10% tighter,
the π²/8 predicted; amounts failed. After a jump the log filter, reading the error's size, is as fast at one
decade and faster at five and ten, logarithmically against the 1-bit loop's linear. A reproduction of known estimators (the up-and-down method,
Robbins–Monro, the constant-gain Kalman filter in the log domain) read as the cycle; nothing new claimed.
