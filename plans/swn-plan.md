# SWN: the cycle on the solar wind, a measured stream that drifts

*Plan written 19 December 2026, before the test year is read (Tom, after KSC's gear thread closed and "Should I plan that
run?", meaning a measured stream that drifts through the cycle against a filter that carries a mean: "yes"). Code checked
free: no `plans/swn-plan.md`, no `runs/swn/`, no SWN in SPN.*

## Why

KSC learned on plays we drew that a one-bit gear keeps the median and that the whole, a sum, drifts from it by the mean's
excess (KSC run 7, R1605). The stage audit's second proposal (`plans/stage-audit.md`, "Tests that would explore the
hypothesis") is the cycle on a stream whose centre moves, against a carried filter. SWN puts a measured, drifting,
right-skewed stream through the cycle and asks what the read keeps that the carried mean does not, and what each pays.
No law is asked of the stream (R1695, R1696): the density is paint, and the question is about the read and the write.

## The data

NASA's OMNI2 hourly solar-wind proton density near Earth, cm⁻³ (field 24 of `omni2_YYYY.dat`,
https://spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/; NASA SPDF/OMNIWeb, public; King and Papitashvili 2005). Hours with
the fill value 999.9 are dropped; the stream is the valid hours in order. It drifts with the solar wind's streams and
rotation (27 days), and it is skewed to the right (2017 and 2018: median 5.3, mean 6.6, 99th percentile 25).
- **Training years** 2017 (8,750 valid hours, sha256 b53494bc…) and 2018 (8,758, 2f4b43cc…): read to build the bands.
- **Test year** 2019 (sha256 8f4e57f3…), fetched and checked by its hash and record count, its values not read. Two of its
  records (1 January, hours 0 and 1) were printed while the file's columns were checked; nothing else was looked at.
- The files are not committed; `runs/swn/swn_common.py` fetches each and checks its sha256 and record count.

## The keepers

Each holds a thumb, set after an hour arrives; an hour is read against the thumb held when it arrives
(`runs/swn/swn_common.py`).
- **The single vantage's route, one bit an hour:** fix2 and fix4, the sign rule with a fixed factor (the thumb times
  1 + 2⁻ᵉ if the hour is above it, divided if below, left if equal); log4, KSC's gear in the log of the thumb (the factor
  1 + d, d re-opening, floored at 2⁻⁴). They compare and multiply; no total, no transcendental call.
- **The double vantage's route, a carried mean:** ewma2 and ewma4 (m += 2⁻ᵉ(x − m)); logewma2 and logewma4, the carried
  mean of the log (a log and an exp an hour). The rates 2⁻² and 2⁻⁴ match the fixed gears' factors.
- **The whole window:** win24, the median of the last 24 hours (24 numbers held, sorted each hour).

The choices were made before 2019 was read, and none was tuned on 2017 or 2018: the rates are the two the gears use, the
gear is KSC's, the window a day.

## The measures

- **Balance A**, the read's own: (hours above the thumb held when they arrive − hours below) / hours. A read at the
  stream's corner has A = 0: half of what arrives on each side (R1580, R1644).
- **Imbalance I** and **ratio R** over the next day (the share of the next 24 hours above the thumb, |b − ½| averaged;
  the median of max(H/m, m/H) with m the next day's median): how well a thumb stands for what comes next. Reported, not
  killed on: worked out on the training years, they mostly reward speed (a log mean carried at rate ½ beats every gear),
  so they do not separate the vantages.
- **Costs:** transcendental calls an hour, numbers held.

## The bands (R1668)

`runs/swn/band1.py` (sha256 4fc2a008…), output `runs/swn/band1.txt` (sha256 933d6005…), committed with this plan, from
2017 and 2018 only. The model: a year of solar wind is 2017 and 2018 rearranged by rotations, the valid training hours cut
into 27 consecutive blocks of 648 hours (27 days) and 14 drawn with replacement, joined and cut to 8,760 hours; 2,000
simulated years (seed 20261219). A band is the least and greatest of the 2,000. An AR(1) in the log was tried first and
dropped: it shrank the gaps between keepers seen in the training years tenfold, so its bands would have tested the model,
not the keepers. The rotation model keeps the streams' shape and loses the solar cycle: 2019 is near solar minimum and
2017 and 2018 were on the way down, a mismatch the run may show.

## Predictions

The theory first. A sign rule with a fixed factor moves the thumb up by one factor for each hour above it and down by the
same factor for each hour below, so after T hours the thumb is its start times (1 + d)ᵏ with k = hours above − hours
below, exactly. Over a year k is bounded by how far the stream's level moved in factors of 1 + d, so the read's balance
is k/T, near 0, whatever the paint: the write keeps the read at the corner without a total. A carried mean has no such
count: on a right-skewed stream it sits above the corner (the mean exceeds the median, R1605) and fewer than half of the
hours arrive above it. The carried mean of the log sits where the paint is balanced in its log, which is the corner only
if the paint is symmetric in the log, so its balance is not fixed by the method. The re-opening gear's factor changes,
so its count is not exact.

- **P1. The read's balance is a count, exactly.** For fix2 and fix4 on 2019: the thumb at the last hour equals its start
  times (1 + 2⁻ᵉ)ᵏ, in fractions, with k = hours above − hours below; and A in its band: fix2 [−0.00171, +0.00126],
  fix4 [−0.00537, +0.00468].
- **P2. The carried mean sits above the corner.** ewma4 A in [−0.17363, −0.07295] (between 41% and 46% of hours above
  it); ewma2 in [−0.06906, +0.00765].
- **P3. The carried log mean's balance is the paint's.** logewma2 in [−0.01473, +0.05263], logewma4 in
  [−0.05126, +0.04874]: either sign, set by the stream's skew in the log, not by the method.
- **P4. The re-opening gear is near the corner, not on it.** log4 A in [+0.00011, +0.02249].
- **P5. The whole window lags the drift.** win24 A in [−0.00753, +0.08139].
- **P6. Costs, exactly.** fix2, fix4, log4: no transcendental call, compare and multiply only, one to three numbers held;
  ewma: none, one number; logewma: one log and one exp an hour; win24: 24 numbers held and sorted an hour.
- **Reported, not killed:** every keeper's I and R on 2019 against their bands in `band1.txt`. On the training years at
  rate 2⁻⁴ the sign gear followed the next day better than either carried mean (I 0.320 against 0.340 and 0.346), at 2⁻²
  slightly worse (0.325 and 0.322 against 0.317 to 0.320).

## Kills

- P1 to P5: a 2019 balance outside its band (8 bands, each at about the 1-in-2,000 edges; chance of one outside by
  chance alone under the model about 1%); P1 also if the count identity fails.
- P6: a transcendental call in a gear.

## What SWN would show

If nothing is killed: on a measured, drifting, skewed stream, the one-bit write keeps the read at the stream's corner by
a count, with no total and no call, where a carried mean sits above it by the mean's excess and a carried log mean is
balanced only as far as the paint is; the whole-window median pays 24 numbers and still lags. That is R1605 on paint we
did not make: the median is the read's, the mean the double vantage's, and the measured gap is the carried mean's
balance. What it would not show: anything about the Cauchy (the paint is not asked to follow a law), a new number (the
sign rule's median and the mean's excess are classical), or that the gear follows the next day better (that is speed).

## Runs

### Run 1 (19 December 2026; Tom: "yes"), `runs/swn/swn1.py` (sha256 34e179e0…), output `runs/swn/run1.txt` (sha256 fc273844…); nothing killed

- **P6 held.** The three gears ran with every transcendental function of math and numpy trapped; none was called.
- **P1 held, 2/2.** In fractions the fixed sign rule's last thumb is its start times (1 + 2⁻ᵉ)ᵏ with k = hours above −
  hours below (k = 2 at 1 + 2⁻², 14 at 1 + 2⁻⁴). The float64 gears' balance +0.00023 and +0.00149, in their bands.
- **P2 held, 2/2.** The carried mean sits above the corner: −0.05089 (rate 2⁻²), −0.13406 (2⁻⁴, 43.3% of hours above).
- **P3 held, 2/2.** The carried log mean: +0.00735, −0.00528, one of each sign.
- **P4 held.** log4 +0.00540. **P5 held.** win24 +0.01781.
- **Reported.** Every I and R inside its band; at rate 2⁻⁴ the sign rule's imbalance 0.31529 against the carried means'
  0.33303 and 0.32965, at 2⁻² 0.31874 against 0.31567 and 0.31441.
- **The first output.** `swn1.py` as first written also required the float64 gear's count to equal the exact gear's, a
  condition the plan does not state, and printed P1 KILLED for fix4 (`run1-first.txt`, sha256 729cceda…). The two are
  different runs: in fractions the thumb returns exactly to measured values (the density is given to 0.1 and the thumb
  starts on one), 19 ties at 1 + 2⁻⁴ where the float64 thumb moves, and after the first they part on 675 of 8,705 hours,
  their counts 14 and 13. Each keeps its own count exactly. The comparison is now reported, not a verdict, and the script's
  docstring says so. Under the plan's kills P1 held; the change was made after seeing the output, and is recorded here.

What stands: on a measured, drifting, skewed stream the one-bit write keeps the read at the stream's corner by a count,
with no total and no call; the carried mean at the same rate sits above it, 43% of hours above where the read has half
(R1605), and the carried log mean is balanced only as far as the paint is in its log. Following the next day is speed's,
not the vantage's. A reproduction of classical behaviour (the sign rule's median, the mean's excess) on paint we did not
make, no new number.

