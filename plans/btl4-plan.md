# BTL run 4: the fairer race

*Plan, predictions and kills written 14 December 2026, before any script touches data (Claude; Tom: "run btl 4", after
"should we update the unit rule papaer"). The race is the one *The Unit Rule*'s §10, item 5, left open
(`papers/unit-rule.md`, "Tested since: the tailored step after a jump"). Runs 1 to 3 (`plans/btl-plan.md`,
`plans/btl2-plan.md`, `plans/btl3-plan.md`) stay as they are. The calibration is `runs/btl4/predict.py`, output
`predict.txt`: the turn's weight alone (s = tan(πU/2), U uniform), no data. Nothing above the "Runs" line is edited after
a run.*

## The question

BTL run 3 gave a one-bit read a gear in its write and found it crosses five and ten decades in a quarter of the
constant-gain log filter's time, at the same steady error, with an overshoot of 1.3 to 6.2 in ln. R1627 now lists
recovery after a jump as the number that turned. But the race was not even: the gearshift carried a gear (72 states at
m = 4, about 6.2 bits), the filter one float and no gear. *The Unit Rule* ([§11] of the archived paper) found every such
margin halving as the race was made fairer. Two fairer races:

1. **Levels instead of a gear.** Give a memoryless read the gear's state as levels: run 2's log table at K = 64 and
   K = 128 (6 and 7 bits a cycle read). Does it buy back the gear's speed after a jump, as levels bought back the
   tailored step's median in the archive ([§10])? The prediction written in *The Unit Rule* §10, item 5: no. A
   memoryless read's reach a cycle grows as ln K; a gear multiplies its step by 2^g.
2. **A gear for the filter.** Give the log filter the gearshift's own gear: on each cycle the sign of (ln x − L) moves g by
   the same non-overlapping m-match trigger (c ← c + 1 on a like sign, g up one at c = m; g down one on a flip), and the
   gain is γ₀·2^g, capped at 1. γ₀ is tuned so its steady RMS is 0.200 like the others'. Does the gearshift's lead
   survive?

And across gaps: frames dropped, half of them at random or in bursts of 200, every reader holding all its registers
(hold, gear, counter, last bit) through a dropped frame. *The Unit Rule* [§14a] found a rule that carries a trend
through a gap 7 to 14 times worse; a held gear carries nothing, so the gaps should cost only the frames lost.

## Known beforehand

- **Runs 1 to 3** on BIT's LIGO and KiDS slopes: the turn's weight held to a few percent at rest; run 2's log tables at
  K = 2 to 16 within 20% of their predicted recoveries; run 3's gearshift within its calibrated bands at five and ten
  decades (N3, 0.20 to 0.26 of the filter's), its one-decade first hit early on KiDS (N5 killed), its overshoot at ten
  decades 6.2 (m = 3) and 1.3 to 2.2 (m = 4).
- **The archived *Unit Rule*** ([§10] to [§14], measured there and not run again): auto-exposure, a tailored step, 2.3×
  better in median and 3× worse in worst look; the advantage 5×, 2.34×, 1.15 to 1.18× as the race was made fairer.
- **The calibration** (`predict.txt`; 20 synthetic replicates of run 1's schedule, mean ± the replicates' standard
  deviation; seed 20261216):
  - the geared filter's γ₀ = 0.021136 at m = 3 and 0.026005 at m = 4 (the plain filter's 1/τ = 0.032423): a gear lets
    it rest slower and still cross fast;
  - run 2's log tables at K = 64 and 128: outermost ln-steps 0.153 and 0.175 (K = 16: 0.108), innermost 0.0008 and
    0.0004.

  | reader | steady RMS | 99th pct of \|e\| | first hit: 1, 5, 10 decades | settle: 1, 5, 10 | peak overshoot: 1, 5, 10 |
  | --- | --- | --- | --- | --- | --- |
  | gear m = 3 (run 3) | 0.1997 | 0.538 | 45, 35, 33 | 22, 26, 29 | 0.56, 2.50, 6.10 |
  | gear m = 4 (run 3) | 0.1992 | 0.527 | 57, 27, 30 | 26, 27, 33 | 0.52, 1.45, 3.12 ± 1.29 |
  | log K = 16 (run 2) | 0.1966 | 0.509 | 70, 154, 263 | 31, 121, 227 | 0.50, 0.50, 0.47 |
  | log K = 64 | 0.2002 | 0.519 | 68, 132, 212 | 31, 99, 174 | 0.50, 0.52, 0.49 |
  | log K = 128 | 0.2008 | 0.521 | 68, 127, 196 | 31, 93, 159 | 0.51, 0.52, 0.50 |
  | log filter | 0.2015 | 0.523 | 68, 115, 141 | 31, 80, 103 | 0.51, 0.53, 0.51 |
  | geared filter m = 3 | 0.2006 | 0.547 | 43, 24, 22 | 17, 16, 17 | 0.54, 0.68, 0.79 ± 0.20 |
  | geared filter m = 4 | 0.2006 | 0.532 | 52, 31, 26 | 20, 19, 19 | 0.53, 0.58, 0.60 ± 0.07 |

  Under gaps, scored per frame with the dropped frames counted: half dropped, the first hits at five and ten decades
  are 1.8 to 2.4 times each reader's unbroken ones (gear m = 4: 53, 63; log filter 234, 275; geared filter m = 4 56, 63;
  log K = 128 257, 392), steady RMS unmoved; in bursts (a fifth dropped) gear m = 4 43, 34, the geared filter 50, 35,
  the log filter 131, 157, K = 128 146, 224. No reader's steady error moves by more than 1.5%.

  So on the turn's weight: levels do not buy back slew (K = 128, seven bits read a cycle, crosses ten decades in 196
  cycles, the one-bit gearshift in 30, the filter in 141; doubling K from 64 to 128 saves 16 cycles), and the filter with
  a gear crosses as fast as the gearshift (26 against 30 at m = 4) with a fifth of its overshoot (0.60 against 3.12)
  and a 99th percentile 1% higher.
- **Draw's labs** (R342): searched for delta modulation, gearshifts, adaptive gain and Kesten in run 3's plan; nothing
  there answers this.
- **Costs.** The log tables: the edges laid with no transcendental call (BIT's lay); a cycle one division, a bisection
  among K − 1 edges (6 or 7 comparisons) and one multiplication. The geared filter: a cycle one ln (as the plain
  filter's), a subtraction, a sign, the gear's integer updates and one multiplication; its gains γ₀·2^g laid once. The
  gearshift as run 3: no transcendental call a cycle.

## Design

Data: BIT run 1's slopes by its loaders (LIGO 2,080,768; KiDS 597,661; hashes as run 1), each shuffled by a fresh seeded
permutation, **seed 20261216**; medians m as run 1. Run 1's schedule ([+1, −1, +5, −5, +10, −10] decades × 6, 3,000 cycles
apart, 111,000 cycles), V\* known to the run and never to a reader. Readers, all as frozen here: the gearshift at m = 3
(δ₀ = 0.02865) and m = 4 (δ₀ = 0.03636); run 2's log tables at K = 16, 64 and 128 (γ from τ = 30.843); the log filter
(τ = 30.843); the geared filter at m = 3 (γ₀ = 0.021136) and m = 4 (γ₀ = 0.026005). Gaps for gear m = 4, the log filter,
the geared filter m = 4 and K = 128: masks drawn by predict.py's `masks` from a generator seeded 20261217, one draw a
stream, the same masks for every reader on that stream. Scored as run 3: steady RMS and the 99th percentile of |e| over
cycles 1,000–3,000 after each jump; per jump size the medians of the first hit (|e| < 0.2), the settle and the peak
overshoot; under gaps per frame. LIGO in time order reported, no prediction.

## Predictions

On both streams, shuffled:

- **P1 (rest).** The steady RMS of log K = 64, log K = 128 and both geared filters within 10% of 0.200.
- **P2 (levels do not buy slew).** At five and ten decades, the median first hit of log K = 64 and of log K = 128 more
  than three times gear m = 4's and above the plain log filter's (calibration: 4.6 to 7.2 times the gear's; 1.1 to 1.5
  times the filter's).
- **P3 (a gear for the filter).** At five and ten decades, each geared filter's median first hit and median settle below
  half the plain filter's and at most 1.5 times the gearshift's at the same m (calibration: 0.16 to 0.27 of the filter's;
  0.58 to 1.12 of the gearshift's).
- **P4 (the price).** The median peak overshoot at ten decades of the geared filter below 1.2 in ln at m = 3 and below
  1.0 at m = 4, and at m = 3 below half the gearshift's (calibration 0.79 against 6.10; 0.60 at m = 4).
- **P5 (tails).** The 99th percentile of |e| of log K = 64, log K = 128 and both geared filters within 10% of the plain
  filter's on the same stream.
- **P6 (half the frames dropped).** For each of the four readers under gaps, the first hits at five and ten decades
  between 1.4 and 2.8 times its own unbroken ones, and its steady RMS within 10% of 0.200.
- **P7 (bursts).** Under bursts, the four readers' steady RMS within 10% of 0.200, and the first hit at ten decades of
  gear m = 4 and of the geared filter m = 4 below half the log filter's.

**Kill KB4** if P2 or P3 fails on either stream (the two halves of *The Unit Rule*'s item 5: levels do not buy back slew,
and a gear on the filter does). P1, P4, P5, P6 and P7 are each killed alone if outside their bands, and recorded so.

## What it would show

If KB4 stands, R1627's "one that turned" turns again, the way *The Unit Rule*'s fairer races went. Recovery after a jump
goes to memory in the write, on either route. Levels cannot stand in for that memory: reach grows as ln K. With a gear
each, the DHV's filter matches the one-bit gearshift's speed with a fifth to an eighth of its overshoot. What the SHV's
gearshift keeps is cost: one bit read and no transcendental call a cycle, against the filter's float and one ln a
cycle. R1627 would then list recovery after a jump as favouring the DHV's filter where both carry a gear, at the cost of
a logarithm a cycle. That is a reproduction of adaptive-gain estimation (Kesten 1958) beside adaptive delta modulation;
nothing new is claimed.

If KB4 is killed by P2, levels do buy slew on the measured slopes. If it is killed by P3, the filter's gear does not
carry to them, and run 3's lead stands.

## Runs

- **Run 1** (14 Dec 2026, Tom: "run btl 4"; `runs/btl4/btl4.py`, output `runs/btl4/run1.txt`). Kill KB4 **killed**, by
  P3 on LIGO alone: one ratio of sixteen outside its band. P2 holds on both streams; P1, P4, P5 and P7 hold; P6 killed on
  both.
  - P1: steady RMS 1.030 to 1.038 of 0.200 (LIGO, where every reader sits 3–4% high, the filter 1.040), 0.991 to 1.001
    (KiDS).
  - P2: at five and ten decades log K = 64 and K = 128 first hit 4.7 to 7.8 times gear m = 4's and 1.12 to 1.60 times the
    filter's. LIGO ten decades: K = 128 200.5 cycles, K = 64 218.5, K = 16 269, the filter 139.5, gear m = 4 28. Levels
    do not buy back slew.
  - P3: every geared filter's first hit and settle at five and ten decades under half the plain filter's (0.14 to 0.42),
    and its settle 0.50 to 0.94 of the gearshift's at the same m on both streams. Its first hit at five decades on LIGO
    was 49.5 cycles at m = 4 against the gearshift's 27.5 (1.80, the band 1.5) and 34.5 at m = 3 against 25.5 (1.35); on
    KiDS 0.40 to 1.34. Killed on LIGO by the m = 4 first hit at five decades. The calibration had shown that cell's
    spread the widest of the geared filter's (31 ± 11).
  - P4: overshoot at ten decades 0.91 and 0.63 in ln (LIGO, m = 3 and 4), 0.67 and 0.57 (KiDS), against the gearshift's
    6.16 and 1.09, 6.09 and 1.69.
  - P5: 99th percentile 0.997 to 1.020 of the filter's.
  - P6: gear m = 4, the log filter and K = 128 under half the frames dropped at 1.77 to 2.20 times their unbroken first
    hits, steady within 5.2%. The geared filter's ratios fell outside: 1.11 and 2.34 (LIGO), 4.35 and 1.22 (KiDS), its
    first hit at five decades again the unsteady cell (KiDS 87 cycles under gaps against 20 unbroken). Killed on both.
  - P7: under bursts steady within 8.7%; at ten decades gear m = 4 28 and 29 cycles, the geared filter 19 and 46.5,
    against the filter's 140.5 and 140.
  - LIGO in time order (no prediction): steady RMS 0.203 to 0.212; ten decades gear m = 4 28.5, geared filter m = 4 26.5,
    K = 128 186.5, the filter 132.5; overshoot at ten decades gear m = 4 2.27, geared filter 0.64.
  - The reading, beside the kill: levels do not buy slew (P2); the filter given the gearshift's gear crosses five and ten
    decades in under half the plain filter's time, settles faster than the gearshift in every case, and overshoots a
    fifth to a tenth as far. Its first arrival in the band at five decades is the least steady of its numbers and was
    slower than the gearshift's on LIGO. Run 3's lead survives the fairer race only in that one cell and in cost (one bit
    and no transcendental call a cycle, against a float and one ln).
