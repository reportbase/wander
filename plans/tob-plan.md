# TOB: the beam with a third outcome

*Plan, predictions and kills written 15 December 2026, before any script touches data (Claude; Tom: "2", to "write the
three-outcome beam plan" after reading* The Unit Rule *again). The predictions come from the closed form below and from
`runs/tob/model.py` (output `runs/tob/model.txt`): the turn's weight alone, half-Cauchy slopes drawn, no data. The code
was checked free first (no `plans/tob-plan.md`, no `runs/tob/`, no TOB in SPN). Nothing above the "Runs" line is
edited after a run.*

## The question

RTD's beam reads one bit a cycle, which side of the pivot the paint fell, and always moves: K = 2. *The Unit Rule* (§8;
`papers/unit-rule.md`, "Odd and even K") says an even register has no level for *nothing changed* and must twitch on a
still scene. RTD measured that twitch: the fixed step's steady error √(πδ/4), 0.18 at δ = ln 2/16, which only a smaller
step lowers, and a smaller step follows a jump more slowly in the same proportion. So the two-outcome beam has a fixed
product: steady variance times recovery time does not move with the step (levels do not buy it).

TOB gives the beam a third outcome, a band about the pivot where it holds: up by δ if x > H·b, down if x < H/b, hold
otherwise, b = e^w. Three questions:
1. **Does the third slot settle closer at the same step?** It should: the pivot is moved only by arrivals outside the
   band, and those balance about the median with less spread per move.
2. **Does it beat a finer step at the trade?** Steady variance times recovery: the band should lower it, a finer step
   should leave it where it was.
3. **What does it cost?** A second comparison, the band's two edges carried as floats, and a larger bill: the read is
   now one of three outcomes, up to log₂ 3 bits.

## Known beforehand

**The closed form.** At the level, a fixed step δ moves up with p(e) = 1 − F(e + w) and down with q(e) = F(e − w),
F the law of y = ln(s/m). Linearised, the drift is −2f(w)·e per cycle and the moves' variance δ²·2(1 − F(w)), so
the steady variance is

  Var(e) = δ·(1 − F(w)) / (2 f(w)) = δ·(1 − F(w))·π·cosh(w)/2 for the half-Cauchy (f(y) = 1/(π cosh y)).

- w = 0: πδ/4, RTD's √(πδ/4).
- w → ∞: δ/2. The limit is set by the law's tail: ln s falls as e^(−|y|), which is the Cauchy's tail index 1. A law of
  index α would give δ/(2α). So the widest band reads the tail, not the centre.
- The variance falls monotonically with w; the band costs nothing at the level. Its cost is at the end of a recovery,
  where the band swallows arrivals the bare beam would have stepped on.

The exact steady state (a birth-death chain on the lattice, its stationary law in product form, averaged over the
lattice phase, which is uniform because the scale is continuous) agrees with the closed form within 1%
(`model.txt`, part 1).

**Classical pieces.** Stochastic approximation of a quantile by its sign (Robbins–Monro 1951; Kesten 1958); a dead zone
in a sign-error adaptive filter (the dead-zone quantizer of signal processing); *The Unit Rule*'s hysteresis band (archive
§7) and FPV run 5's hold band, which R508 read as one device. Not searched in depth: claim the reading only (the band as
the register's odd slot, its limit as the tail index, the trade against levels), not the rule.

## The rules

All hold the pivot H as a float and its exponent as an exact count of 2^−40 doublings, as RTD. The step multipliers
2^(±2^−j) come from a table built once by repeated square roots. Each band edge H·b and H/b is a float carried with H
by the same multiplier. A cycle is two comparisons and at most three multiplications, no call.

| rule | step δ | band w | b | outcomes |
| --- | --- | --- | --- | --- |
| F0 | ln 2/16 | 0 | 1 | two (RTD's FIX; a tie reads up) |
| B8 | ln 2/16 | ln 2/8 | 2^(1/8), a table entry | three |
| B2 | ln 2/16 | ln 2/2 | √2, a table entry | three |
| W2 | ln 2/16 | 2 ln 2 | 4, exact | three |
| F0/2 | ln 2/32 | 0 | 1 | two: the finer step, *The Unit Rule*'s "levels instead" |

## The data

Three streams, each loaded by BIT's own loader (taken by name from `runs/bit/bit.py`, as RTD) and shuffled with seed
20261220:
- **LIGO 1258000000**, s = |L1/H1| on whitened strain (BIT run 1, RTD run 1);
- **LIGO 1245000000**, the same loader with the segment and FDD's hashes changed (RTD run 2);
- **KiDS-450 G9**, s = |e₂/e₁| (BIT run 1).

**The jumps**, as RTD's P2: one stream of 111,000 cycles from each, after 3,000 to settle jumps of [+1, −1, +5, −5,
+10, −10] decades, six times each, 3,000 cycles apart. Measured per rule:
- **steady RMS** of e = ln H − ln(V\*·m) over cycles 2,000 to 3,000 after each jump (not RTD's 1,000 to 3,000: the
  finer step takes over 1,000 cycles to settle from ten decades), m the stream's median;
- **hold share**, the fraction of those cycles on which the band held;
- **recovery**, the median over each size's 12 jumps of the first cycle with |e| < 0.2;
- **the trade**, steady variance times the 10-decade recovery.

The bands come from `model.txt` part 2: the 0.5th to 99.5th percentile over 1,000 simulated streams (RTD run 2's rule).

## Predictions

- **T1, the band settles closer at the same step.** On each of the three streams, steady RMS is ordered W2 < B2 < F0.
  B8 (2.6% below F0 on the law, inside the sampling noise of one stream) is reported, not ordered.
- **T2, the band beats a finer step at the trade; the finer step does not.** On each stream:
  - W2's trade over F0/2's is below 1 (model 0.606–0.921), and B2's over F0/2's below 1 (0.748–0.949);
  - F0/2's trade over F0's lies within 0.904–1.091.
- **T3, the law's numbers.** Each rule's steady RMS, hold share (B8, B2, W2) and three recovery medians lie in their
  bands:

  | rule | steady RMS | hold share | recovery at 1, 5, 10 decades |
  | --- | --- | --- | --- |
  | F0 | 0.1760–0.1965 | 0 | 77–115, 293–331, 559–596 |
  | B8 | 0.1715–0.1917 | 0.051–0.057 | 78–115, 294–332, 560–595 |
  | B2 | 0.1597–0.1798 | 0.209–0.219 | 80–118, 298–337, 563–599 |
  | W2 | 0.1377–0.1623 | 0.679–0.691 | 136–202, 355–426, 620–686 |
  | F0/2 | 0.1211–0.1416 | 0 | 165–228, 596–662, 1127–1192 |

  That is 23 banded numbers a stream, 69 in all. If the law were exact, about 0.7 would fall out by chance, and four or
  more about 0.5% of the time (treating the 69 as independent, which they are not quite).
- **T4, the cost.** Inside the loops no ln, exp, root, arctangent, tangent or power: two comparisons and at most three
  multiplications a cycle; the table 40 square roots, once; each pivot within 10⁻⁹ of its exact count in ln H. The bill
  at the level, reported from the measured shares: F0 and F0/2 1 bit, B8 1.25, B2 1.54, W2 1.21 on the law.

**Kills.**
- **KTA:** T1 or T2 fails on any stream. The third slot does not buy what the closed form says it buys.
- **KTB:** four or more of T3's 69 numbers fall outside their bands. The law does not describe these streams well
  enough to price the band.
- **KTC:** T4 fails.

Named risks, not widened for:
- The hold share is the number most sensitive to the law's shape near the median. LIGO 1258000000's whitened strain is
  not normal (FDC: H1's kurtosis 3.24), which moves the law of |L1/H1| off the Cauchy near its centre.
- A wide band balances tails, not halves: on a law not symmetric in ln s about its median, W2 settles off the median.
  The exchange s ↔ 1/s makes these laws symmetric only if the two parties are exchangeable (equal scale).
- KiDS's 553 exact ties at s = 1 fall inside every band and add holds (about 0.1%).

## What it would and would not show

It would show, at the size measured:
- whether the odd slot *The Unit Rule* asked for buys anything on measured streams, and what: a lower steady error at the
  same step, and a better trade than a finer step, paid in a second comparison and up to half a bit more a cycle;
- that the widest band's limit is the law's tail index, read off a decision rule.

It would not show that nature's beams have a band, nor that the band is the best third outcome; the band's width is
one free parameter, and three values are tried. The bill is not matched: the band reads more bits than the bare beam.
The rule is classical (a dead zone in a sign rule); the reading is ours.

## Data

- **LIGO** H1 and L1 1258000000 and 1245000000 (GWOSC, CC BY 4.0; sha256 as BIT run 1 and FDD run 1).
- **KiDS-450 G9** rows 0–599,999 (sha256 `91d89ea8…`).

All are cached at `/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "Run tob"; `runs/tob/tob.py`, `runs/tob/run1.txt`)

KTA, KTB and KTC not killed. T1 to T4 held on all three streams; none of the 69 banded numbers fell outside its band.

- **T1 held.** Steady RMS fell with the band on every stream: F0 0.1882, 0.1803, 0.1842; B2 0.1754, 0.1645, 0.1685; W2
  0.1534, 0.1439, 0.1507 (LIGO 1258000000, LIGO 1245000000, KiDS). B8 was below F0 on all three, reported. W2 over F0:
  0.815, 0.798, 0.818, against the law's 0.809 and the limit √(2/π) = 0.798.
- **T2 held.** The trade (steady variance times the 10-decade recovery), W2 over the finer step F0/2: 0.709, 0.694,
  0.768; B2 over F0/2: 0.819, 0.809, 0.854; F0/2 over F0: 1.062, 1.051, 0.992. The band bought the trade; the finer step
  did not.
- **T3 held: 0 of 69 out.** Hold shares 0.055, 0.055, 0.054 (B8), 0.212, 0.217, 0.215 (B2), 0.681, 0.687, 0.685 (W2),
  each in its band. W2's recoveries 168, 409, 652 (LIGO 1258000000), 144, 374, 646 and 136, 385, 648: the band's cost at
  the end of a recovery, as the model said.
- **T4 held.** No call inside the loops on any stream; each pivot within 4.8·10⁻¹³ of its exact count. The bill from the
  measured shares: 1.25 (B8), 1.53 to 1.54 (B2), 1.21 to 1.22 (W2) bits a cycle, against 1 for the bare beam.
- **The named risks did not bite.** LIGO 1258000000's non-normal strain left its hold shares in band; no wide band
  settled off the median past its band; KiDS's ties did not show.

What it shows, at the size measured: the third outcome *The Unit Rule* asked for buys something on measured streams, and
it is not what a finer step buys. At the same step the band lowers the steady error toward √(δ/2), the limit set by the
Cauchy's tail index; at the trade between settling and following it beats a finer step by 0.69 to 0.85, where the finer
step changes nothing (0.99 to 1.06). It pays in a second comparison and 0.2 to 0.5 bits more a cycle, and in a slower
finish after a small jump. The rule is classical (a dead zone in a sign rule); the reading is ours: the odd slot as the
register's level for nothing changed, its limit as the tail index, and its trade against levels. A reproduction of what
the law predicts, not a new number.
