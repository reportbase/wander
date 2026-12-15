# BGR: the hold band with the gear

*Plan, predictions and kills written 15 December 2026, before any script touches data (Claude; Tom: "Band with gear
plans", after TOB run 1). The predictions come from `runs/bgr/model.py` (output `runs/bgr/model.txt`): the turn's weight
alone, half-Cauchy slopes drawn, no data. The code was checked free first (no `plans/bgr-plan.md`, no `runs/bgr/`, no BGR
in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

Two runs found two halves of the beam's trade between settling and following:
- **RTD:** the gear (the step halved on a flip, doubled after three moves the same way) follows a jump in tens of
  cycles, and pays a steady error about seven times the lock's.
- **TOB:** the hold band (up past H·b, down below H/b, hold between) settles closer at the same step, toward √(δ/2), the
  limit set by the Cauchy's tail index, and beats a finer step at the trade; it follows a small jump more slowly.

Can one beam settle like the band and follow like the gear? BGR puts them together: three outcomes, and the gear on the
step. The one new choice is what a hold does to the gear:
- **n, a hold is neutral:** the gear reads moves only; a hold leaves the step and the run as they were.
- **r, a hold resets the run:** three moves the same way double the step only with no hold between them.

## Known beforehand

From the model, on the exact law (`model.txt`), medians over 1,000 streams:

| rule | steady RMS | recovery at 1, 5, 10 decades | trade (steady variance × 10-decade recovery) |
| --- | --- | --- | --- |
| F0, fixed step, two outcomes | 0.186 | 92, 309, 574 | 19.9 |
| W2, fixed step, band 2 ln 2 | 0.150 | 164, 386, 648 | 14.6 |
| GEAR, two outcomes | 0.127 | 96, 38, 54 | 0.89 |
| BGn-B2, band ln 2/2, holds neutral | 0.115 | 74, 38, 53 | 0.70 |
| BGn-W2, band 2 ln 2, holds neutral | 0.101 | 58, 42, 56 | 0.58 |
| BGr-W2, band 2 ln 2, holds reset the run | 0.080 | 288, 44, 57 | 0.37 |

- **The combination settles below both parents.** BGn-W2's steady error is 0.69–0.94 of the gear's and 0.62–0.75 of the
  band's, stream by stream.
- **It follows like the gear.** Its 5- and 10-decade recoveries (42, 56) are the gear's (38, 54), an eighth of the band
  alone's; its 1-decade recovery (58) is faster than either parent's (96, 164). At rest the band holds most cycles, so the
  run that grows the step after a small jump is not broken by flips near the level.
- **A hold that resets the run settles closer still (0.080) and follows a small jump slowly (288):** a run of three moves
  is rare when holds fall between them, so the step seldom grows near the level. The trade's median falls further
  (0.37), but its spread is wide.
- **The trade crosses 1 stream by stream.** The gear's recovery varies widely from stream to stream (its 10-decade
  median 48–134), so the trade's ratio to the gear's, though its median is 0.66 (BGn-W2), spans 0.26–1.23 per stream. It
  is reported, not predicted in direction.

**Classical pieces.** A sign rule with a dead zone; step control by runs of the sign (PEST, Taylor and Creelman 1967;
Kesten 1958). Not searched in depth for the combination: claim the reading only.

## The rules

All hold the pivot H as a float and its exponent as an exact count of 2^−40 doublings, as RTD and TOB. Steps are
ln 2/2^j; the multipliers 2^(±2^−j) come from a table built once by 40 square roots; a band's edges are floats carried
with H by the same multiplier (b = 4 exactly for 2 ln 2, √2 a table entry for ln 2/2). The gear, as RTD: j starts at 4;
a move opposite to the last move sets j + 1 (at most 6); a move the same way adds one to the run, and at three the run
restarts and j − 1 (at least 0). The step taken is the one after the update. A tie at w = 0 reads up.

| rule | band w | gear | a hold |
| --- | --- | --- | --- |
| F0 | 0 | no (j = 4) | none |
| W2 | 2 ln 2 | no (j = 4) | holds |
| GEAR | 0 | yes | none |
| BGn-B2 | ln 2/2 | yes | neutral |
| BGn-W2 | 2 ln 2 | yes | neutral |
| BGr-W2 | 2 ln 2 | yes | resets the run |

## The data

As TOB: three streams, each by BIT's own loader (taken by name from `runs/bit/bit.py`; the second LIGO segment with its
segment and FDD's hashes put in), shuffled with a new seed, 20261221:
- **LIGO 1258000000**, s = |L1/H1| on whitened strain;
- **LIGO 1245000000**;
- **KiDS-450 G9**, s = |e₂/e₁|.

From each, one stream of 111,000 cycles with RTD's jumps: after 3,000 to settle, [+1, −1, +5, −5, +10, −10] decades six
times, 3,000 cycles apart. Measured per rule: the steady RMS of e = ln H − ln(V\*·m) over cycles 2,000 to 3,000 after
each jump, m the stream's median; the hold share there; the median recovery (first cycle with |e| < 0.2) over each
size's 12 jumps; the trade.

## Predictions

- **G1, the combination settles below both parents.** On each stream, BGn-W2's steady RMS over GEAR's lies within
  0.689–0.938, and over W2's within 0.615–0.749.
- **G2, it follows like the gear.** On each stream, BGn-W2's median recoveries at 5 and at 10 decades are each below 120
  cycles (W2's are above 355 and 619, F0's above 293 and 556).
- **G3, the law's numbers.** Each rule's steady RMS, hold share (the three banded rules) and three recovery medians lie
  in their bands:

  | rule | steady RMS | hold share | recovery at 1, 5, 10 decades |
  | --- | --- | --- | --- |
  | F0 | 0.1755–0.1960 | 0 | 78–114, 294–332, 557–594 |
  | W2 | 0.1388–0.1624 | 0.679–0.692 | 135–201, 357–423, 619–680 |
  | GEAR | 0.1144–0.1395 | 0 | 30–170, 32–130, 48–134 |
  | BGn-B2 | 0.1028–0.1281 | 0.209–0.221 | 28–157, 32–112, 48–110 |
  | BGn-W2 | 0.0882–0.1164 | 0.681–0.693 | 33–216, 35–117, 49–118 |
  | BGr-W2 | 0.0686–0.0929 | 0.681–0.694 | 49–446, 35–240, 50–206 |

  That is 28 numbers a stream, 84 in all. If the law were exact about 0.8 would fall out by chance, and four or more
  about 1% of the time (as if independent).
- **G4, the cost.** Inside the loops no ln, exp, root, arctangent, tangent or power: two comparisons, at most three
  multiplications and a few integer counts a cycle; the table 40 square roots, once; each pivot within 10⁻⁹ of its exact
  count in ln H.
- **Reported, not predicted in direction:** each banded rule's trade over GEAR's (BGn-W2 0.26–1.23 per stream, median
  0.66; BGn-B2 0.34–1.48; BGr-W2 0.17–1.30), and the bill read from the measured hold shares.

**Kills.**
- **KGA:** G1 or G2 fails on any stream. The band and the gear do not combine as the law says.
- **KGB:** four or more of G3's 84 numbers fall outside their bands.
- **KGC:** G4 fails.

Named risks, not widened for: the gear's numbers vary widely from stream to stream, so G3's gear bands are wide and a
real departure there could pass unseen; the risks TOB named (LIGO 1258000000's non-normal strain, an asymmetric law under
a wide band, KiDS's ties) stand, and did not bite in TOB.

## What it would and would not show

It would show, at the size measured, whether one beam can settle below the band and follow like the gear, on one bit
of memory more than the gear (the band), with no call: the two halves of the trade, bought by two different devices (a
slot for settling, a gear for following), held together. It would not show the combination is best: the band's width
and the gear's rule are fixed by hand, and the hold's effect on the gear is one of two choices tried. The rules are
classical (a dead zone, a run rule); the reading is ours.

## Data

- **LIGO** H1 and L1 1258000000 and 1245000000 (GWOSC, CC BY 4.0; sha256 as BIT run 1 and FDD run 1).
- **KiDS-450 G9** rows 0–599,999 (sha256 `91d89ea8…`).

All are cached at `/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "Run bgr"; `runs/bgr/bgr.py`, `runs/bgr/run1.txt`)

KGA, KGB and KGC not killed. G1, G2 and G4 held on all three streams; G3 held with 1 of 84 numbers out (W2's 10-decade
recovery on KiDS, 685 against 619–680), as chance allows.

- **G1 held.** BGn-W2's steady RMS over the gear's: 0.926, 0.778, 0.733 (LIGO 1258000000, LIGO 1245000000, KiDS; band
  0.689–0.938); over the band alone's: 0.747, 0.692, 0.645 (0.615–0.749). It settled below both parents on every stream
  (0.115, 0.105, 0.095 against the gear's 0.124, 0.135, 0.130 and the band's 0.154, 0.152, 0.147). On LIGO 1258000000
  both ratios sat near their bands' tops, and the narrower band (BGn-B2, 0.113) settled as low as the wide one.
- **G2 held.** BGn-W2's recoveries at 5 and 10 decades: 47, 53; 50, 64; 40, 66, against the band alone's 360 to 685. Its
  1-decade recoveries 78, 40, 97 were faster than the gear's (88, 118, 128) on all three.
- **G3 held, 1 of 84 out.** Hold shares as the law on every stream (0.684–0.690 for the wide band, 0.216–0.219 for the
  narrow).
- **G4 held.** No call inside the loops; each pivot within 4.7·10⁻¹³ of its exact count.
- **Reported:** the trade (steady variance times the 10-decade recovery) over the gear's: BGn-W2 0.927, 0.407, 0.338;
  BGn-B2 0.840, 0.502, 0.586; BGr-W2 0.576, 0.246, 0.246. Below 1 on every stream for every combination, though the
  model's per-stream spread crossed 1. Holds that reset the run settled closest (0.078 to 0.088) and recovered from 1
  decade slowly (272 to 364), as the model said.

What it shows, at the size measured: one beam can settle below the band and follow like the gear. The two halves of the
trade are bought by two devices, the odd slot for settling and the run rule for following, and they combine: on one bit
of state more than the gear (the band), no call, and 1.2 bits a cycle. The rules are classical (a dead zone, a run
rule); the combination's numbers are the law's, reproduced on three streams; the reading is ours.
