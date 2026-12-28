# BTL run 3: one bit a cycle, with a gear in the write

*Plan, predictions and kills written 14 December 2026, before any script touches data (Claude; Tom: "Go with BTL run 3
(the 1-bit gearshift / CVSD)", with the non-overlapping m-match trigger, P = 2, m = 3 and 4, a wide cap, and the
overshoot and the 99th percentile measured beside the RMS; and "calibrate the exact predicted steady RMS and recovery bands
on synthetic Cauchy draws first ... then freeze"). Runs 1 and 2 (`plans/btl-plan.md`, `plans/btl2-plan.md`) stay as they
are. The calibration is `runs/btl3/predict.py`, output `predict.txt`: the turn's weight alone (s = tan(πU/2), U uniform),
no data. Nothing above the "Runs" line is edited after a run.*

## The question

BTL runs 1 and 2 found the one number of the series that favours the DHV's route (R1627): after a jump in scale the
log-domain filter, which reads how far off it is, recovers faster than any finite read of the cycle checked, K = 2 to 16,
1.3 to 2 times as fast as the best at five and ten decades. Every reader there was stateless in its write: the step
depended on this cycle's slot alone. This run gives the 1-bit loop a few bits of write-side memory, a gear: the step
widens after a run of bits on one side and narrows on a flip. The read stays one bit a cycle; the write keeps a gear g and
a match counter c. Does memory in the write let one bit a cycle recover from ten decades as fast as the filter, at the
same steady error?

The rule (Tom's, with its reasons):
- on each bit b (+1 if the arriving amount is above the thumb): if b equals the last bit, c ← c + 1, and when c = m,
  g ← min(g + 1, G) and c ← 0; if b differs, g ← max(g − 1, 0) and c ← 0;
- then H ← H·α₀^(b·2^g), and the lattice count k ← k + b·2^g: P = 2, every step an integer on run 1's lattice;
- m = 3 and m = 4; cap G = 8 (the largest step 256 δ₀, about 7 to 9 in ln, so the cap never binds below ten decades).

Why not plain Jayant (one gear up on a match, one down on a flip): under the turn's weight the bits at rest are nearly a
fair coin, E[b_n b_(n−1)] ≈ −δ/π, so a symmetric gear walk has almost no pull downward and wanders up. The non-overlapping
m-match trigger at a fair coin climbs with probability 2^(−m) a trial whatever the gear, so the gears at rest are geometric
with ratio 1/(2^m − 1) (1/7 at m = 3, 1/15 at m = 4), and with P = 2 the steady variance stays finite (P²/(2^m − 1) < 1).

A reproduction under R1598, of known kinds: adaptive delta modulation (Jayant 1970) and continuously variable slope delta
modulation (Greefkes and Riemens 1970), whose step widens on runs of like bits; and Kesten's rule for stochastic
approximation (1958), whose step narrows on sign changes. The non-overlapping counter is the variant chosen here; it was
not searched for in that literature.

## Known beforehand

- **Runs 1 and 2.** On BIT's LIGO and KiDS slopes the turn's weight held to a few percent at rest (within 3.5% in run 2)
  and the integrated drift held the recoveries within 20%; the one-decade recoveries came early.
- **The calibration** (`predict.txt`; 40 synthetic replicates of run 1's schedule, mean ± the replicates' standard
  deviation; δ₀ tuned so the gearshift's stationary RMS is the log filter's 0.200 at τ = 30.843):
  - δ₀ = 0.02865 at m = 3 and 0.03636 at m = 4 (one bit's fixed step 0.05093). The coin-flip estimate δ₀ ≈ 0.043 at
    m = 4 (Tom's message) is high: the restoring pull at higher gears and the time each gear lasts both count.
  - Gears at rest: gear 0 0.865 (m = 3) and 0.941 (m = 4) of cycles, against the coin's 0.857 and 0.933; the bits
    anticorrelate a little, as E[b_n b_(n−1)] ≈ −δ/π says.

  | reader | steady RMS | 99th pct of \|e\| | first hit of \|e\| < 0.2: 1, 5, 10 decades | settle: 1, 5, 10 | peak overshoot: 1, 5, 10 |
  | --- | --- | --- | --- | --- | --- |
  | one bit (δ = 0.05093) | 0.2021 ± 0.0031 | 0.515 | 80 ± 6, 264 ± 7, 488 ± 6 | 43, 227, 452 | 0.52, 0.50, 0.47 |
  | gear m = 3 | 0.1996 ± 0.0041 | 0.540 | 50 ± 15, 31 ± 7, 33 ± 5 | 24, 25, 30 | 0.55, 2.53 ± 0.68, 6.06 ± 0.27 |
  | gear m = 4 | 0.1995 ± 0.0036 | 0.529 | 60 ± 10, 26 ± 5, 30 ± 2 | 29, 27, 33 | 0.53, 1.39 ± 0.65, 2.75 ± 1.43 |
  | log filter (τ = 30.843) | 0.2012 ± 0.0026 | 0.524 | 66 ± 6, 116 ± 7, 136 ± 5 | 31, 80, 101 | 0.51, 0.52, 0.52 |

  Settle is the first cycle n after a jump at which the RMS of e over [n, n + 200) is at most 0.3 (1.5σ); peak
  overshoot is the largest error past the target in the jump's direction within 1,000 cycles, in ln. Each is the median
  over the 12 jumps of a size. On the turn's weight, then, the gearshift crosses five and ten decades about four times as
  fast as the filter, at the same steady error and a 99th percentile within 3%, and pays for it in overshoot: 6 in ln
  (four hundred times in amount) at m = 3 after ten decades, 2.75 at m = 4, against the filter's 0.5. At one decade the
  gear's steps are already wide on arrival and it finds the band in 50 to 60 cycles, with a wide spread.
- **What the filter is.** The log filter here has constant gain, its state one float. A filter given its own memory (an
  adaptive gain) would also recover faster; this run compares the gearshift with the constant-gain filter of runs 1 and 2,
  not with every DHV estimator.
- **Draw's labs** (R342): searched for delta modulation, gearshifts, adaptive steps, Kesten and Jayant; the one hit,
  `labs/walls.js`, names Jayant's fixed quantiser, not a loop. Nothing there answers this.
- **Costs.** α₀ = exp(δ₀) once; the table α₀^(2^g), g = 0 … 8, by squaring (one multiplication each) and its inverses by
  one division each, at layout. Per cycle: one comparison, two integer updates (g, c), one multiplication; no
  transcendental call, no square root. State: the hold H (kept beside the count as in runs 1 and 2), the count k, g
  (4 bits), c (2 or 3 bits) and the last bit.

## Design

Data: BIT run 1's slopes by its loaders (LIGO 2,080,768; KiDS 597,661; hashes as run 1), each shuffled by a fresh seeded
permutation, **seed 20261215**; medians m as run 1. Run 1's schedule ([+1, −1, +5, −5, +10, −10] decades × 6, 3,000 cycles
apart, 111,000 cycles), V\* known to the run and never to the loop. Readers: one bit (δ = 0.05093), the gearshift at m = 3
(δ₀ = 0.02865) and m = 4 (δ₀ = 0.03636), the log filter (τ = 30.843), all as frozen here. Scored as the calibration:
steady RMS and the 99th percentile of |e| over cycles 1,000–3,000 after each jump; per jump size the medians of the first
hit, the settle and the peak overshoot; the fraction of cycles at rest (1,000–3,000 after each jump) in gear 0. LIGO in time
order reported, no prediction. Counts instrumented as runs 1 and 2; the lattice count against the hold.

## Predictions

On both streams, shuffled:

- **N1 (rest).** Each gearshift's steady RMS within 10% of 0.200.
- **N2 (tails).** Each gearshift's 99th percentile of |e| within 10% of the log filter's measured on the same stream.
- **N3 (the jump).** At five and ten decades each gearshift's median first hit and median settle below half the log
  filter's measured on the same stream (the calibration: 0.22 to 0.33 of it).
- **N4 (scaling).** Each gearshift's first hit at ten decades at most 1.4 times its first hit at five (calibration 1.06
  and 1.15; one bit's about 1.85).
- **N5 (one decade).** Each gearshift's median first hit at one decade between 0.5 and 1.3 times the log filter's.
- **N6 (the price, and the gears).** The median peak overshoot at ten decades above 4.0 in ln at m = 3 and above 1.0 at
  m = 4, the log filter's below 0.8; the fraction of resting cycles in gear 0 within 0.02 of 0.865 (m = 3) and 0.941
  (m = 4).
- **N7 (the counts).** No transcendental call and no square root a cycle; the lattice count gives the hold to rounding.

**Kill KB3** if N1 or N3 fails on either stream (a one-bit read with a gear in the write, at the filter's steady error,
crossing five and ten decades in under half the filter's time). N2, N4, N5, N6 and N7 are each killed alone if outside
their bands, and recorded so.

## What it would show

If KB3 stands: the one number that favoured the DHV came from the write's lack of memory, not from the read's one bit.
With a gear of a few bits in the write, one bit a cycle holds the scale as tightly as the constant-gain log filter at rest
and crosses ten decades in about a quarter of its time, with no transcendental call; the price is overshoot after a jump
(the binary search's first wide steps) and a slightly heavier tail. R1627's entry would then read: the DHV's constant-gain
filter is faster than any stateless finite read, and slower than a one-bit read whose write keeps a gear; memory buys slew
on either route. A reproduction of adaptive delta modulation on the turn's weight; nothing new claimed.

If KB3 is killed by N3: the gear's speed on the turn's weight does not carry to the measured slopes, and the DHV's number
stands as runs 1 and 2 left it.

## Runs

- **Run 1** (14 Dec 2026, Tom: "rum btl3"; `runs/btl3/btl3.py`, output `runs/btl3/run1.txt`). Kill KB3 **not killed**:
  N1 and N3 hold on both streams. N2, N4 and N6 hold; N5 killed on KiDS; N7 killed by the script's check on both.
  - N1: steady RMS 0.980 and 0.989 of 0.200 (LIGO, m = 3 and 4), 0.998 and 0.991 (KiDS); the filter 0.2031, 0.2026.
  - N2: 99th percentile 1.019 and 0.997 of the filter's (LIGO), 1.016 and 0.969 (KiDS).
  - N3: first hit at five and ten decades 0.20 to 0.26 of the filter's; settle 0.27 to 0.37. LIGO ten decades: 29 and 29
    cycles against 142 (settle 37, 33 against 102); KiDS 32.5 and 28.5 against 127.
  - N4: first hit ten over five decades 1.04 and 1.21 (LIGO), 1.18 and 1.14 (KiDS); one bit 1.95, 1.78.
  - N5: one decade 0.79 and 0.97 of the filter's (LIGO), holds; 0.38 and 0.62 (KiDS: 23 and 37 cycles against 60),
    killed, the gearshift faster at one decade than the band allowed. The calibration's spread at one decade was the
    widest (m = 3: 50 ± 15); the cause was not examined further.
    *Note, 28 December 2026:* the band is 0.5 to 1.3, so 0.62 is inside it. N5 was killed on KiDS by m = 3 alone.
  - N6: overshoot at ten decades 6.23 and 1.33 in ln (LIGO), 6.06 and 2.23 (KiDS), the filter 0.51, 0.52; gear 0 at rest
    0.862 and 0.940 (LIGO), 0.865 and 0.942 (KiDS). Top gear reached 8 (m = 3) and 7 (m = 4).
  - N7: the script counted 1 transcendental call and no square root in each 20,000-cycle run and marked it killed. The one
    call is α₀ = exp(δ₀) in the table, which the plan places at layout and which the script laid inside the counted run;
    the count is 1 at 1,000, 20,000 and 40,000 cycles alike (a diagnostic after the run), so none a cycle. Recorded as
    killed by the check as written; the lattice count gives the hold to 4·10⁻¹³ in ln.
  - LIGO in time order (no prediction): steady RMS 0.212 and 0.210 against the filter's 0.209, all 4–6% above the
    shuffle; ten decades 32 and 28.5 cycles against 132.5.
