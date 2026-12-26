# BYT: a measured stream that holds a byte

*Plan, predictions and kills written 25 December 2026, before the run's script (Claude; Tom: "yes", to planning the
search for a measured stream that holds a byte). The code was checked free first (no `plans/byt-plan.md`, no
`runs/byt/`, no BYT in SPN or `docs/files.md`). Nothing above the "Runs" line is edited after a run.*

## The question

The chain left one item open from MBY on: whether any measured stream holds a byte. The cycle holds the depth its
stream's own first passages give (MBM, NTS), so the search can be made on the streams alone, before any cycle, and the
cycle run only to check.

## Worked first

**What a byte needs.** By the settled law n* = −¼ log₂ 6 − ½ log₂ σ, a depth of 8 needs a step per act of σ = 2^(−2(8 +
0.646)) = 6.2 × 10⁻⁶ of the stage or less, held for the cycle to settle, about 4⁸ = 65,536 acts. In a share read against
a median, u = (2/π) atan(x/median), a step of a fraction f of the amount is a step of f/π in u, so the amount must move
by less than 2 × 10⁻⁵ of itself per act.

**Every stream in the Jena file, measured from its own first passages** (MBM's n_m, from about 4,000 evenly spaced
starts, slot widths in half bits, a scratch run carried into the script): each column read against its median at 10
minutes, and the wind's direction round the ring. The deepest: pressure 6.24; potential temperature 5.17; air density
5.03; the rest 3.25 or less (humidity's pair 3.0 to 3.3, temperature 2.66, wind 1.65 to 2.10). Pressure moves 5.3 × 10⁻⁵
of the stage per act, eight times too much.

**One relation goes deeper.** The potential temperature is computed by the station from the temperature and the
pressure, Tpot = T_K (1000/p)^κ with κ = R/c_p ≈ 0.286. So the share of Tpot against T_K cancels the temperature
exactly, as NTS run 1's shared part cancelled, and keeps only the pressure's movement, times κ: a step a quarter as
large, ½ log₂(1/0.286) = 0.90 bits deeper than the pressure. Measured, n_m = 7.35, 1.11 deeper. It is a made relation,
the formula read back, and the cycle on it reads the pressure scaled.

So no stream here holds a byte. The search's answer, worked from the law, is that a byte needs a stream sampled finely
enough against its own movement: at a step of 6 × 10⁻⁶, which this file's 10-minute rows do not give.

## Measured

`runs/byt/byt.py`: the four deepest, pressure, potential temperature and air density each against its median and the
share Tpot/T_K, at 10 minutes; n_m from each stream's own first passages as above; RTM's moved-pivot cycle of NTS run 2,
the first tenth burned.

## Predictions

- **Y1 (each held to its law).** Each cycle's mean depth lies in [n_m − 0.5, n_m + 0.25].
- **Y2 (no byte).** No cycle's mean depth reaches 8; the deepest n_m + 0.25 is 7.60.
- **Y3 (the relation cancels the temperature).** The cycle on Tpot/T_K holds deeper than the cycle on the pressure, by
  the laws' gap to within 0.75 bits (the two bands together), and the gap is positive.

## Kills

Y1: the law from first passages does not set the depth on these streams; Y2: a stream holds a byte though its law says
it cannot, the law wrong at depth; Y3: the share of a made relation does not hold its formula's scaling.

## What it cannot show

One station's file; the relation Tpot/T_K is the station's formula, not two things in the world; a byte held on some
other stream is not searched for here. That a ratio cancels a common factor is classical.

## Runs

### Run 1 (25 Dec 2026)

`python3 -I runs/byt/byt.py <zip> | diff - runs/byt/run1.txt` (90 s), reproduced by diff. **All three held: no stream
here holds a byte; each holds its law; the relation is deeper than the pressure by the law's gap.**

- **Y1 held.** Depth less n_m: pressure −0.256 (n_m 6.238, depth 5.982), potential temperature −0.186 (5.171, 4.985),
  air density −0.126 (5.026, 4.900), Tpot/T_K −0.294 (7.352, 7.058). All inside [−0.5, +0.25], all below the law, as the
  humidity and the wind were.
- **Y2 held.** The deepest, Tpot/T_K, holds 7.06 bits; 0.94 short of a byte.
- **Y3 held.** Tpot/T_K less the pressure: cycle +1.076, law +1.114; the formula's κ alone gives +0.90.

**Seen after, not predicted.** The station gives T and Tpot to 0.01 K. That rounding alone moves the share Tpot/T_K by
6.5 × 10⁻⁶ per act (rms), against 1.51 × 10⁻⁵ from the pressure times κ; together 1.64 × 10⁻⁵, the 1.60 × 10⁻⁵ measured.
So about a sixth of the relation's movement per act is the station's rounding, not the air, and without it the relation
would hold about 0.1 bits deeper: still short of a byte.

**What it shows.** A byte needs a stream that moves less than about 6 × 10⁻⁶ of its stage per act, and in this file none
does: the pressure, the steadiest thing measured, moves eight times that at 10 minutes. A relation that cancels a common
part goes deeper than its parts by the law, here by the formula's exponent, the cycle meeting the law's gap to 0.04
bits. The search can be made, and was, on the streams alone: the law said before any cycle ran which stream went deepest
and by how much, and the cycles agreed.

**What it is not.** One station's file at one cadence; Tpot/T_K is the station's own formula read back, not two things
in the world; a stream sampled more finely against its own movement, or steadier, could hold a byte, and none was looked
for. That a ratio cancels a common factor is classical.


## Run 2 plan: a stream finer against its own movement (25 Dec 2026, before the run)

*Tom: "yes", to planning a search for a stream sampled finely enough to hold a byte. Written before the four stations'
data were fetched. Boulder's week was fetched and looked at first, as a scratch run, and is reported as seen, not
predicted.*

**The stream.** The Earth's field at the ground, its total intensity F, one value a second, from the USGS observatories
(`geomag.usgs.gov`, IAGA-2002, adjusted data, 1–7 January 2025, a week chosen by date, before its activity was looked
at; it holds the storm of 1 January). Each station's F is read as a share against its week's median, as in run 1; values
flagged 99999 take the one before (113 of 604,800 at Boulder). The files are not committed; the script asserts each
one's sha256, recorded with the run.

**Worked first.** A share u = (2/π) atan(F/m) moves 1/(π m) per nT, so the cycle at depth n holds while F stays within
±π m 2^−(n+1) nT of its pivot: at a byte about ±308 nT at Fredericksburg (m about 50,200 nT), ±211 at Honolulu (34,300),
±337 at Sitka (54,900), ±345 at College (56,200). The daily swing at middle and low latitudes is tens of nT and a storm
moves F by up to a few hundred. So the field's own depth lies far below a byte, and in a week of acts the cycle's depth
is set by how long it has written, not by the stream. With no miss, the credit rule reaches depth n at 0.405 × 4^n acts
for n ≥ 7, worked exactly: depth 8 at act 26,538 (7.4 hours), 9 at 106,218 (29.5 hours), 10 at 424,947 (118 hours); a
miss only delays it, so at the week's 604,800 acts the cycle can be at most at 10.

**Seen in the scratch run, at Boulder (m 51,223 nT, ±314 nT at a byte).** F ranged over 183 nT in the week, the storm
included. The cycle reached 8 at act 32,348 (1.22 times the no-miss act), 9 at 132,838, 10 at 557,141; at 8 or more in
every act of the second half; 9 at the end. From 2,000 evenly spaced starts, none left a slot of depth 8 within the
record: the law from first passages cannot place a depth here. X, Y and Z were looked at too: Y, the smallest, leaves a
byte's slot in about 9,000 acts and is not used.

**Predictions** (Fredericksburg FRD, Honolulu HON, Sitka SIT, College CMO; data not yet fetched):

- **Y4 (a byte within a day).** At each of the four the cycle on F first reaches depth 8 by act 53,076, twice the
  no-miss act. The factor 2 is a choice, not worked: Boulder, seen, took 1.22.
- **Y5 (a byte held).** Over the week's second half the depth is 8 or more in at least 99% of acts at FRD, HON and SIT.
  CMO, under the auroral zone, where F can move by more than ±345 nT within hours, is not predicted.
- **Y6 (the record sets the depth).** At the week's end the depth is 9 or 10 at FRD, HON and SIT: within one of the
  no-miss depth, the cycle as deep as its writing has had time for.
- **Y7 (the law cannot place it).** At FRD, HON and SIT more than half of 2,000 evenly spaced starts do not leave a slot
  of depth 8 within the record.

**Kills.** Y4: at a station the field moves too much for a byte within a day. Y5: a mid- or low-latitude stream leaves
the byte once held. Y6: the depth at the week's end is set by the stream, below what the writing allows. Y7: the stream
leaves the byte's slot often enough for its law to set the depth within the week.

**What it cannot show.** One week; four stations and one seen; the share against a week's median puts the stage at the
field's whole size, as run 1 put it at the pressure's, and a stage chosen otherwise gives other depths. That the main
field is steady against its daily swing is classical.


### Run 2 (25 Dec 2026)

`python3 -I runs/byt/byt2.py <dir> | diff - runs/byt/run2.txt` (11 s), reproduced by diff; the 35 files' sha256 are in
`runs/byt/obs2.sha256`. **Y4, Y6, Y7 held; Y5 killed at Sitka. A measured stream holds a byte: the Earth's field at
middle and low latitudes, where in a week it never left a byte's slot and the cycle's depth was set by how long it had
written.**

| station | range in the week (nT) | ± nT at a byte | first at 8 | first at 9 | first at 10 | 2nd half at 8 or more | end | starts never leaving 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BOU (seen) | 182.7 | 314 | 32,348 | 132,838 | 557,141 | 1.000 | 9 | 1.000 |
| FRD | 161.6 | 308 | 47,882 | 167,450 | 586,026 | 1.000 | 9 | 1.000 |
| HON | 139.2 | 211 | 35,613 | 115,293 | 541,118 | 1.000 | 9 | 1.000 |
| SIT | 1,510.6 | 337 | 26,631 | 252,558 | never | 0.912 | 9 | 0.548 |
| CMO (not predicted) | 1,374.0 | 345 | 38,838 | 166,851 | never | 0.831 | 8 | 0.260 |

The no-miss climb: 26,538, 106,218, 424,947 acts to depths 8, 9, 10.

- **Y4 held.** All four reached 8 by act 47,882, inside 53,076; Sitka at 26,631, within 93 acts of the no-miss act.
- **Y5 killed at Sitka.** FRD and HON held 8 or more in every act of the second half; Sitka in 91.2%. Its F ranged over
  1,511 nT in the week, 1,345 within one hour of the storm: the plan took Sitka for a quiet station and it is not,
  sitting under the auroral zone's edge in a storm. Its three drops in the second half (hours 110, 115, 144) each took
  it below 8 for hours.
- **Y6 held.** FRD, HON and SIT all ended at 9; BOU, FRD and HON had reached 10 and fallen back by one.
- **Y7 held,** at Sitka barely (0.548). At FRD and HON no start left a byte's slot in the week.

**Seen after, not predicted.** A drop costs hours, not acts. A miss takes one level and one unit of credit; at depth 7 a
unit takes about 20,000 holds to win back, so Sitka spent 31.8 hours below 8 after first reaching it, from 13 drops in
the week (one of them in the first climb), and College 34.0 from 13. Sitka had 20 hours, and College 41, in which F
ranged over more than the half-width of a slot at depth 9; which hours the drops fell in was not looked at.

**What it shows.** A measured stream holds a byte: the Earth's field read once a second at Fredericksburg, Honolulu and
Boulder, against its own size, held 8 or more through the week's second half, the storm of 1 January in the first. There
the stream sets no depth within the record: the cycle climbs at the no-miss pace, slowed a little, and its depth at the
end is the record's, 9, as the climb allows. Under the auroral zone the stream moves more than a byte's slot in an hour
and the cycle loses the byte for a day and more in the week. So whether a measured stream holds a byte is, as R1810 has
it, the stream's and the place's: here latitude.

**What it is not.** One week, five stations; the stage is the field's whole size, the share against its week's median,
and a stage set otherwise gives other depths; the depth reached is the record's, so a longer record would read deeper at
the quiet stations, and how deep the field itself goes is not found. That the main field is steady against its daily
swing, and storms strongest near the auroral zone, is classical.


## Run 3 plan: how deep the field itself goes (25 Dec 2026, before the run)

*Tom: "yes", to finding how deep the field itself goes from a longer record. Written before February's data were
fetched. Run 2's week was looked at again first, as a scratch run, and is reported as seen.*

**The question.** In run 2 the cycle's depth on the quiet field was the record's, 9 after a week. A longer record lets
the writing go deeper: with no miss, depth 11 at act 1,699,859 (19.7 days), 12 at 6,799,518 (78.7 days). So in a month
the writing allows 11, and the stream can show whether it stops the cycle sooner.

**Seen in the scratch run, run 2's week.** From 1,000 evenly spaced starts, the field leaves a slot of depth 11 (±39 nT
at Boulder, ±39 at Fredericksburg, ±26 at Honolulu) in a median of 11.8, 16.4 and 7.4 hours among starts that leave at
all (50%, 33% and 8% never left in the week); at depth 12 in 5.6, 6.6, 2.6 hours; at 13 in 2.5, 2.9, 1.0. Daily ranges
of F were 27 to 62 nT at Boulder and Fredericksburg after the storm's day, 37 to 94 at Honolulu. The law's times at
these depths are hundreds to thousands of hours: the field is far from a walk at the law's pace.

**Worked first.** A swing of amplitude A crosses a slot much narrower than itself at its own speed, so its time to leave
a slot from its middle goes as the slot's width: twice as long for each level up, where a walk's goes as the width
squared, four times. And a swing whose range is smaller than a slot's width, the pivot near its middle, does not leave
it at all. So the stream's own depth is set by its daily range: the deepest level whose slot, ±π m 2^−(n+1) nT, is wider
than about half the daily range. From the seen week's ranges, half of 27 to 62 nT is 14 to 31, inside ±39 and not inside
±19: depth 11 at Boulder and Fredericksburg; at Honolulu half of 37 to 94 is 19 to 47, inside ±53 and not inside ±26:
depth 10.

**Measured.** `runs/byt/byt3.py`: F at Boulder, Fredericksburg and Honolulu, February 2025, a month chosen by date
(2,419,200 one-second values a station), from `geomag.usgs.gov` as in run 2, each against its month's median, flagged
values taking the one before; 2,000 evenly spaced starts; the stream's depth d_s the deepest n at which more than half
the starts do not leave the slot within one day (86,400 acts); and run 2's cycle.

**Predictions:**

- **Q1 (a swing, not a walk).** At each station the median time to leave, among starts that leave, rises by a factor in
  [1.5, 3] from depth 13 to 12 and from 12 to 11. Worked: 2; the band is a choice; the seen week gave 2.1 to 2.8.
- **Q2 (the field's own depth).** d_s is 11 at Boulder and Fredericksburg and 10 at Honolulu.
- **Q3 (which binds).** The cycle's depth never exceeds 11, the writing's limit in a month, and at the month's end is 10
  or 11 at Boulder and Fredericksburg, 9 or 10 at Honolulu.
- **Q4 (the stream stops the cycle).** At no station is the cycle deeper than d_s for more than one day of the month.

**Kills.** Q1: the field leaves deep slots as a walk does, or faster than a swing. Q2: the daily range does not set the
field's depth. Q3: the cycle is stopped below what the stream and the writing allow, or goes past the writing's limit (a
fault). Q4: the cycle holds deeper than the field's own depth.

**What it cannot show.** One month at three stations; the stage is the field's whole size; the day as the time for d_s
is a choice, and another gives another depth; the daily swing is classical, and that it sets the depth is its reading
here.


**Amended before the run** (25 Dec 2026, after the data were fetched and their flags counted, before any exit time or
cycle was computed). Honolulu's adjusted F is flagged 99999 from 11 February to the month's end (1,538,852 values);
taking the one before would make 17 days of one value. So Honolulu is read over 1 to 10 February only, 864,000 values,
none flagged; its predictions stand, Q3's writing limit there 10 (depth 11 needs 1,699,859 acts). Boulder and
Fredericksburg are flagged for 67,265 and 67,273 values, all on 25 February, about 18.7 hours; the plan's rule stands
for them, and the run reports how the flat stretch bears on the results.

### Run 3 (25 Dec 2026)

`python3 -I runs/byt/byt3.py <dir> | diff - runs/byt/run3.txt` (90 s), reproduced by diff; the 84 files' sha256 are in
`runs/byt/obs3.sha256`. **Q2, Q3, Q4 held; Q1 killed. The field's own depth, by the day's measure, is 11 at Boulder and
Fredericksburg and 10 at Honolulu, the deepest slot that holds half its daily range; in a month the writing reaches the
same depth, and the cycle never held deeper than the field.**

| station | daily range, median (nT) | median time to leave at 13, 12, 11 (h) | not left within a day at 11 | d_s | first at 11 | held 11 | end |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Boulder | 41.1 | 3.24, 8.30, 74.71 | 0.816 | 11 | 2,162,160 | 3.3 h | 10 |
| Fredericksburg | 38.1 | 4.04, 9.05, 68.56 | 0.772 | 11 | 2,160,225 | 4.0 h | 10 |
| Honolulu (10 days) | 43.5 | 1.75, 4.31, 13.32 | 0.324 | 10 | never | — | 9 |

- **Q1 killed.** From 13 to 12 the time to leave rose 2.56, 2.24, 2.46 times, by the swing's 2; from 12 to 11 it rose
  9.00, 7.57, 3.09 times. The plan applied a law worked for slots much narrower than the swing to a slot as wide as half
  the daily range, where the swing stops leaving it: that was the planning's error, not the field's. The jump at 11 is
  the same fact Q2 tests.
- **Q2 held.** d_s is 11, 11, 10, as worked from half the daily range against the slots' half-widths.
- **Q3 held.** The cycle reached 11 at Boulder and Fredericksburg on 26 February, about 1.27 times the no-miss act, held
  it 3.3 and 4.0 hours and fell back to 10; at Honolulu, in ten days, it reached 10 and ended at 9. None went past 11.
- **Q4 held.** No act at any station had the cycle deeper than d_s.

**The flagged stretch.** Boulder's and Fredericksburg's 25 February, acts 2,073,600 to 2,140,872, were filled with one
value. The cycle sat at 10 throughout and those acts counted as holds; no start anywhere in the month left a depth-10
slot at Boulder, and 2 of 2,000 at Fredericksburg, so the real field would likely have held there too, which is not
known. 58 of 2,000 starts fell inside it; Q2's shares at 11, 0.816 and 0.772, do not hang on them.

**Seen after, not predicted.** The cycle left 11 at both stations within 600 acts of each other, the field moving less
than 6 nT in the hour before at each: the miss came from where the field sat in the slot, not from a fast move. Why both
at once was not looked at.

**What it shows.** How deep the field itself goes is set by its daily swing: the deepest slot that holds half the day's
range, 11 bits at the two middle-latitude stations against the field's whole size, 10 at Honolulu, where the swing is
wider against a smaller field. Below that depth the field leaves a slot in hours, the time halving with each level as a
swing's does; above it, in days or not at all. The cycle, writing once a second, reaches 11 in about 25 days and is
pushed back by the field within hours: in a month the writing's limit and the stream's meet at 11, and the cycle holds
no deeper than the field.

**What it is not.** One month; Honolulu ten days; the day as the time for d_s is a choice; the stage is the field's
whole size. That the field's daily variation is tens of nT, larger at low latitudes against a smaller field, is
classical.


## Run 4 plan: does reading more often go deeper? (25 Dec 2026, before the run)

*Tom: "yes", to checking whether ten-a-second data are to be had and planning the read-rate test. Written before
February's ten-a-second data were fetched; one hour and four hours of 1 March 2025 at Boulder were fetched to learn the
service's limits, and were not looked at further.*

**The question.** Run 3 found the field's own depth set by its daily range, 11 bits at Boulder and Fredericksburg, and
the cycle reaching it at one act a second only after about 25 days. If the depth is the range's, reading ten times as
often lets the cycle reach 11 sooner and no deeper. If the field were a walk, reading ten times as often would put it
deeper.

**Worked first.** For a walk the settled law gives n* = −¼ log₂ 6 − ½ log₂ σ, and the step per act σ goes as the root of
the time between acts, so a read r times as often holds ¼ log₂ r bits deeper: 0.83 bits at ten times. (Said in
conversation first as half a bit a doubling; it is a quarter.) For the cycle, with no miss, depth n comes at 0.405 × 4^n
acts: at ten acts a second 11 at 1,699,859 acts (47 hours), 12 at 6,799,518 (7.9 days), 13 at 27,198,075, past
February's 24,192,000. So the writing allows 12 from the eighth day on. To climb from 11 to 12 the cycle needs about 1.2
× 4^11, five million, holds at 11 without a miss: six days at ten a second. At 12 the slot is ±19 nT, and in February
the field left one from its middle in a median 8.3 and 9.1 hours (run 3): about 300,000 acts, where holding 12 against
the climb would need the field to stay twenty million.

**Measured.** `runs/byt/byt4.py`: the field's vector at Boulder and Fredericksburg, February 2025, ten values a second,
from `geomag.usgs.gov` (variation data, components U, V, W, four-hour requests, the service's limit being 1,296,000
values a request), its length |B| = √(U² + V² + W²) taken as the field's total intensity, read as a share against its
median; flagged values take the one before, and a gap of more than a day would be dealt with by an amendment before the
run, as in run 3. The same series taken every tenth value gives the one-a-second stream. Run 2's cycle on both.

**Predictions:**

- **R1 (sooner).** At ten a second the cycle first reaches 11 by act 3,399,718, twice the no-miss act, at both stations.
  The factor 2 is a choice; run 3 at one a second took 1.27.
- **R2 (no deeper).** At ten a second the cycle spends less than one day of acts (864,000) in all at 12 or more, at each
  station, though the writing allows 12 from the eighth day.
- **R3 (not a walk).** At ten a second the cycle's mean depth over the month's second half is at least 10.5 and below
  11.5 at each station. A walk, deeper by 0.83 bits than the field's 11, would be at 11.5 or more.
- **R4 (the read rate moves only the writing).** The one-a-second stream from the same series reaches 11 no sooner than
  act 1,699,859, about 20 days, as in run 3; at ten a second the cycle is at 11 or more for a larger share of the second
  half than at one a second, at each station.

**Kills.** R1: reading more often does not bring the depth sooner. R2 or R3: the field read more often holds deeper than
its own depth, as a walk would. R4: the two rates hold the same depth, the writing not binding at one a second.

**What it cannot show.** One month, two stations; the length of the variation vector, not the adjusted F of runs 2 and
3, though at one a second the two agree to within a few nT; a walk is not run beside it, its 0.83 bits being the law's.
That reading faster finds the same range is close to obvious; what is tested is that the cycle does not read past it.


### Run 4 (25 Dec 2026)

`python3 -I runs/byt/byt4.py <dir> | diff - runs/byt/run4.txt` (2 min), reproduced by diff; the 336 files' sha256 are in
`runs/byt/obs4.sha256`. No value was flagged at either station. One Boulder file (24 February, 12:00) first came back as
the service's not-found page; the script's row count stopped the run, the file was fetched again whole and the run
started over, before any output was looked at. **R1, R2, R3, R4 held. Read ten times as often, the field brings the
cycle to its depth ten times sooner, in acts at the same pace, and holds it there: the mean depth stays near 11, not the
walk's 11.8; at ten a second the cycle reaches 12 and is pushed back within hours.**

| station | rate | first at 10, 11, 12 (acts) | first at 11 | acts at 12 or more | max | end | 2nd half mean | 2nd half at 11 or more |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Boulder | 10/s | 560,108; 2,171,708; 19,591,777 | 2.5 days | 116,202 (3.2 h) | 12 | 11 | 10.875 | 0.866 |
| Boulder | 1/s | 533,775; 2,162,022; never | 25.0 days | 0 | 11 | 10 | 10.010 | 0.010 |
| Fredericksburg | 10/s | 636,106; 2,278,561; 8,787,591 | 2.6 days | 690,501 (19.2 h) | 12 | 10 | 10.806 | 0.754 |
| Fredericksburg | 1/s | 555,612; 2,160,198; never | 25.0 days | 0 | 11 | 10 | 10.012 | 0.012 |

- **R1 held.** At ten a second the cycle first reached 11 at acts 2,171,708 and 2,278,561, 1.28 and 1.34 times the
  no-miss act, below the plan's 2.
- **R2 held.** At 12 or more, 116,202 and 690,501 acts in all, 3.2 and 19.2 hours, against the limit of a day; at
  Fredericksburg the cycle reached 12 on the eleventh day, at Boulder on the twenty-third.
- **R3 held.** The second half's mean depth is 10.875 and 10.806, in [10.5, 11.5); the walk's law would put it at 11.8.
- **R4 held.** One value in ten, the same series reached 11 at 2,162,022 and 2,160,198, 1.27 times the no-miss act, on 26
  February, as run 3's adjusted F did (2,162,160 and 2,160,225); its share at 11 or more in the second half is
  0.010 and 0.012, against 0.866 and 0.754 at ten a second: at one a second the month ends before the writing reaches the
  field's depth.

**Seen after, not predicted.** Counted in acts, the climb has the same pace at both rates: depth 10 at 1.26 to 1.50 times
the no-miss act, 11 at 1.27 to 1.34. Reading more often brings the depth sooner in time only because there are more acts
in the time. The plan's no-miss act for 13 was written 27,198,075; the script gives 27,198,165, and no prediction used
it.

**What it shows.** The field's own depth, found in run 3 from its daily swing, is where the cycle settles when the
writing does not bind: at ten a second it reaches 11 in two and a half days and its mean over the second half stays near
11, at 12 only for hours. Reading more often moves only the writing's limit; a walk read so would have settled 0.83 bits
deeper. Run 3's "never holding deeper" stands of once a second: at ten a second the cycle reaches 12, the slot of ±19 nT,
and is pushed back within hours.

**What it is not.** One month, two stations; |B| of the variation vector, not the adjusted F; the walk is the law's, not
run beside it. That a faster read of a swing finds the same range is close to obvious; what was tested is that the cycle
does not settle past it.


## Run 5 plan: is the day the right time to set the field's depth by? (25 Dec 2026, before the run)

*Tom: "yes", to planning a test of whether the day is the right time to set the field's depth by. Written before 2024's
data were fetched; one hour of 1 June 2024 at Boulder and Fredericksburg was fetched to see that one-second F is served
for the year, and was not looked at further. The account below was worked after run 4, on run 4's data; there it is a
check, not a prediction.*

**The question.** Run 3 set the field's own depth by a day: the deepest slot that more than half of starts do not leave
within 86,400 seconds. The day was a choice. The cycle has a time of its own: at depth n it wins one unit of credit in
(1 − J)/J holds, J = J(2^n), and a miss costs a level and a unit. So after a miss from n + 1 it waits at n until it has
won that unit back, less what it won while at n + 1. If that is the time that matters, the depth the cycle settles at is
the deepest n at which the field stays in an n-slot for longer than the cycle needs to win back the level below, and it
depends on how often the field is read, where the day does not.

**Worked first.** Holds to win one unit: 318,728 at depth 9, 1,274,915 at 10, 5,099,662 at 11; at one act a second 88.5
hours, 354 hours (14.8 days) and 59 days; at ten a second a tenth of that. On run 4's data at ten a second the field
stays in an 11-slot about 70 hours (run 3's median time to leave from the middle, 74.7 and 68.6 hours; the cycle's own
stays at 11 there, 72.2 and 70.6 hours). In 70 hours at ten a second the cycle wins 0.49 of a unit at 11, so after the
miss it waits 0.51 × 35.4 = 17.9 hours at 10: at 11 or more a share of 70/(70 + 17.9) = 0.80, against 0.866 and 0.754
measured; its stays at 10 were 22.6 and 25.7 hours. At one a second it wins 0.05 of a unit in 70 hours and waits 337
hours at 10: a share at 11 of 0.17. So read once a second for long enough that the writing does not bind, the cycle
should settle at 10, not at the day's 11: the depth is set by the field's time in a slot against the cycle's own time,
and the read rate moves both the writing's limit and, by one level here, the depth.

**Measured.** `runs/byt/byt5.py`: F at Boulder and Fredericksburg, all of 2024 (366 days, 31,622,400 seconds), one-second
adjusted data from `geomag.usgs.gov`, fetched in half-month files (1st to 15th, 16th to the end), read as a share against
its median; a flagged value takes the one before, and a gap of more than a day is dealt with by an amendment before the
run, as in run 3. From 2,000 evenly spaced starts (the last start 1,274,915 acts before the end), for depths 8 to 13: the
share of starts that do not leave an n-slot within a day, and within W(n − 1), the holds to win a unit at n − 1. d_day
is the deepest n at which the first share exceeds one half (run 3's measure); d_c the deepest at which the second does.
Run 2's cycle on the whole year at one act a second.

**Predictions:**

- **T1 (the day's measure).** d_day is 11 at both stations, as in February 2025.
- **T2 (the cycle's measure).** d_c is 10 at both stations: more than half of starts stay in a 10-slot for 88.5 hours,
  fewer than half in an 11-slot for 14.8 days.
- **T3 (where the cycle settles).** The cycle's mean depth from 1 March to the year's end is at least 9.5 and below
  10.5 at each station: nearer d_c than d_day. The midpoint 10.5 is a choice; the account gives about 10.2.
- **T4 (how often at the day's depth).** Over the same span the cycle is at 11 or more for less than 0.35 of acts at each
  station. The account gives 0.17 from February's 70 hours; the factor 2 is a choice.

**Kills.** T1: the day's measure moves in another year. T2: the cycle's measure is not 10 at one a second. T3 or T4: the
cycle settles at the day's depth when read once a second for a year, and the cycle's own time is not what sets it.

**What it cannot show.** One year, two stations, one rate over the year; the account was found after run 4, and its 70
hours are February's, not 2024's; it leaves out misses at 10 and drops to 9, which storms bring. Whether the account holds
for a walk is not asked.

**Amendment before the run** (25 Dec 2026). Only the flags were looked at, never a value of the field. Fetching: a
16-day half of a 31-day month is more than the service's 1,296,000 values, so those months are fetched as 1st to 15th,
16th to 30th and the 31st (files `-a`, `-b`, `-c`). Both stations have flagged runs of more than a day: Boulder 7.29 days
from day 189.76 (8 July) and two of 1.11 and 1.22 days in September and November; Fredericksburg 12.82 days from day 94.81
(4 April). So each station is read over its longest stretch of 2024 with no flagged run longer than a day: Boulder from
1 January to day 189.76 (189.8 days), Fredericksburg from day 107.62 (17 April) to the year's end (258.4 days). Shorter
flagged runs are filled from the value before, as planned (Boulder 58,736 values in its stretch, Fredericksburg 175,884,
the longest 0.73 days). The cycle runs over the stretch from its first act; T3 and T4 are taken from 60 days after the
stretch's start, as 1 March is 60 days into the year, to its end; the 2,000 starts lie in the stretch, the last
1,274,915 acts before its end. The predictions are unchanged.

**Amendment after the run, before the corrected run** (25 Dec 2026). Run 5 ran as planned (recorded below), and its
output showed a daily range at Boulder of 51,354.6 nT, the field's whole size. Looked at then: the service's files hold
values that are wrong and not flagged: at Boulder 7,871 of them, runs of −22.0 nT and others near zero, 190 inside its
stretch (174 seconds on 14 March, straight after a flagged run, the rest single seconds and short runs on 24 May, 14 and
18 June and 3 July); at Fredericksburg three single seconds on 12 July about 1,900 nT below the field and back within
the second. The cycle took each as the field: every such act is a miss, and a miss at depth 10 costs a level and a unit,
14.8 days of holds at one a second; 174 of them take it to depth 0. So run 5's verdicts rest in part on bad values. The
corrected run treats an unflagged value more than 1,000 nT from the station's median as flagged, filled from the one
before like the rest. The threshold was chosen after the bad values were seen: it lies above the field's largest
departure from its median in either stretch, bad values set aside (596 nT, at Fredericksburg), and below the nearest bad
value there (1,443 nT). The stretches do not change. The predictions T1 to T4 are unchanged; this run is not blind,
since run 5's output had been seen.

### Run 5 (25 Dec 2026)

`python3 -I runs/byt/byt5.py <dir> | diff - runs/byt/run5.txt` and `python3 -I runs/byt/byt5b.py <dir> | diff -
runs/byt/run5b.txt` (about 15 minutes each), both reproduced by diff; the 62 files' sha256 are in
`runs/byt/obs5.sha256`. `run5.txt` is the run as planned and amended before it; `run5b.txt` is the corrected run, under
the amendment after the run. **T1 to T4 held in both. Read once a second over half a year and more, the field holds the
cycle near 10, the cycle's own measure, not at the day's 11: the time that tells where the cycle settles is its own time
to win back a level.**

The corrected run (`run5b.txt`), from 60 days into each stretch:

| station | stretch | not leaving an 11-slot within a day | within 14.8 days | not leaving a 10-slot within 88.5 h | d_day | d_c | first at 11 | mean | at 11 or more | at 10 | at 9 or less |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Boulder | 1 Jan to 8 Jul | 0.704 | 0.147 | 0.928 | 11 | 10 | 28.5 days | 9.923 | 0.065 | 0.819 | 0.116 |
| Fredericksburg | 17 Apr to 31 Dec | 0.543 | 0.045 | 0.725 | 11 | 10 | 61.1 days | 9.689 | 0.121 | 0.469 | 0.409 |

- **T1 held.** By the day's measure the field's depth is 11 at both, as in February 2025.
- **T2 held.** By the cycle's measure it is 10 at both: more than half of starts stay in a 10-slot for 88.5 hours, and
  0.147 and 0.045 of them in an 11-slot for 14.8 days.
- **T3 held.** The mean depth is 9.923 and 9.689, in [9.5, 10.5): nearer d_c than d_day. The account gave about 10.2;
  at Fredericksburg the cycle spent 0.409 of the time at 9 or less, which the account left out.
- **T4 held.** At 11 or more for 0.065 and 0.121 of the time, below 0.35; the account gave 0.17.

**The run as first made** (`run5.txt`), on the same data with the unflagged bad values taken as the field: T1 to T4
held as well. At Boulder the bad values cost depth: mean 9.562, at 11 or more 0.047, at 9 or less 0.380; Fredericksburg's
three seconds changed its numbers in the third decimal (mean 9.687). Boulder's shares of starts were also moved by them
(at 10, 0.844 not leaving within 88.5 hours against 0.928). Its verdicts are recorded, and the corrected run is the one
the account below rests on.

**Seen after, not predicted.** Fredericksburg's field in this stretch leaves an 11-slot sooner than in February 2025: a
median of 28.6 hours against 68.6. The cycle there first reached 11 only after 61 days, 3.1 times its no-miss climb,
against 1.45 at Boulder and 1.27 in February 2025.

**What it shows.** The day is a choice that gives 11 in both years; where the cycle settles is given by the cycle's own
time to win back the level below, 88.5 hours at 10 and 14.8 days at 11 at one act a second, against which the field
holds a 10-slot and not an 11-slot. At one act a second, given time, the cycle does not settle at the day's 11: it is
at 11 or more for 6 to 12 percent of the time, against 75 to 87 percent at ten a second in February 2025 (run 4).

**What it is not.** The two rates were not run on one span: ten a second was read in February 2025, one a second here
in 2024, and Fredericksburg's field in this stretch is busier than in February 2025, so how much of the difference is
the rate and how much the field is not settled by this run. Two stations; each over its longest clean stretch, not the
whole year; the bad-value threshold chosen after run 5 was seen. The account's 70 hours are February 2025's.


## Run 6 plan: the read rate on one span (25 Dec 2026, before the run)

*Tom: "Plan the rate test", to reading the 2024 seconds against every tenth second. Written before either cycle was run
at one read in ten seconds; the data are run 5's, already fetched and checked, and run 5b's printed shares are used
below.*

**The question.** Runs 4 and 5 read the field at ten a second and at one a second in different months, so how much of
the level between them is the rate was not settled. Here the same stretches of 2024 as run 5 (Boulder 1 January to 8
July, Fredericksburg 17 April to the year's end, the bad values treated as flagged as in run 5b) are read at one act a
second and at one act every ten seconds, the second taking every tenth second's value. If the read rate moves only the
writing's limit, the two settle at the same depth once the writing does not bind; if the cycle's own time to win back a
level sets the depth, the slower read settles lower; a walk read ten times less often would settle 0.83 bits lower.

**Worked first.** Holds to win one unit: 79,682 at depth 8, 318,728 at 9, 1,274,915 at 10; at one read in ten seconds
9.2, 36.9 and 147.6 days. With no miss the slower read reaches 9 in 12.3 days and 10 in 49.2; the stretches are 189.8
and 258.4 days, so their second halves start on day 94.9 and 129.2. From run 5b, the field leaves a 10-slot in a median
of 702 hours (29 days) at Boulder and 137 hours (5.7 days) at Fredericksburg, and a 9-slot in 813 and 301 hours (34 and
12.5 days). The account: at Boulder the slower cycle wins 0.20 of a unit in 29 days at 10, waits 29.6 days at 9 after a
miss, and is at 10 for about half the time; at Fredericksburg 0.14. So its mean should lie about 0.5 below the one-a-
second mean at Boulder and 0.7 at Fredericksburg, before the drops below 9 the account leaves out. The cycle's measure,
the deepest slot more than half of starts stay in for the time to win back the level below: at 9 against 9.2 days,
which both fields' medians exceed (34 and 12.5 days); at 10 against 36.9 days, which both fall short of (29 and 5.7);
so 9 at both, against 10 at one a second.

**Measured.** `runs/byt/byt6.py`: run 5's files, checked against `runs/byt/obs5.sha256`, each station over its stretch
with run 5b's treatment of flagged and bad values; run 2's cycle at one act a second and on every tenth value; the mean
depth and the shares at each depth over the stretch's second half, the same days at both rates; for the slower read,
from 2,000 evenly spaced starts (the last 3,187,280 seconds, 36.9 days, before the end), the share of starts that do not
leave an n-slot within ten times W(n − 1) seconds, for n = 8, 9, 10, and d_c10, the deepest n at which it exceeds one
half.

**Predictions:**

- **U1 (the rate moves the depth).** At each station the second-half mean depth at one read in ten seconds is lower
  than at one a second by at least 0.25. Moving only the writing's limit gives 0, a walk 0.83, the account 0.5 and 0.7;
  0.25 is a choice.
- **U2 (the cycle's measure at the slower rate).** d_c10 is 9 at both stations. Both are near the line: Boulder's
  field leaves a 10-slot in a median 29 days against 36.9, Fredericksburg's a 9-slot in 12.5 against 9.2.
- **U3 (the writing does not bind).** At one read in ten seconds the cycle first reaches 10 before the second half
  begins, at each station.

**Kills.** U1: on one span the slower read settles where the faster does, and the read rate moves only the writing's
limit after all. U2: the cycle's measure is not 9 at the slower rate. U3: the comparison is writing-bound and U1's
verdict cannot be read as the rate's.

**What it cannot show.** Two stations, one stretch each; the slower stream is every tenth value, not an average of ten;
the account's times are medians of run 5b, its drops below the level are left out; a walk is not run beside it.

### Run 6 (25 Dec 2026)

`python3 -I runs/byt/byt6.py <dir> | diff - runs/byt/run6.txt`, reproduced by diff, on run 5's files. **U1, U2, U3 held.
On one span, read ten times less often, the cycle settles lower: by 1.00 at Boulder and 0.71 at Fredericksburg, near 9
where one a second holds it near 10; the read rate moves the depth, through the cycle's own time to win back a level.**

| station | rate | first at 10 | 2nd half mean | at 11 or more | at 10 | at 9 | at 8 or less |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Boulder | 1/s | 4.9 days | 9.912 | 0.057 | 0.833 | 0.082 | 0.028 |
| Boulder | 1/10 s | 67.7 days | 8.914 | 0 | 0.190 | 0.575 | 0.236 |
| Fredericksburg | 1/s | 6.4 days | 9.869 | 0.172 | 0.540 | 0.274 | 0.015 |
| Fredericksburg | 1/10 s | 71.9 days | 9.158 | 0 | 0.205 | 0.748 | 0.047 |

- **U1 held.** The second-half mean is lower at one read in ten seconds by 0.998 and 0.711, against at least 0.25.
- **U2 held.** At the slower rate more than half of starts stay in a 9-slot for 9.2 days (0.882 and 0.701), and fewer
  than half in a 10-slot for 36.9 days (0.426 and 0.129): d_c10 is 9 at both, against 10 at one a second (run 5b).
- **U3 held.** The slower read first reached 10 on day 67.7 and 71.9, before the second halves began (days 94.9 and
  129.2); neither reached 11.

**Against the plan's account.** It gave a drop of about 0.5 at Boulder and 0.7 at Fredericksburg. Fredericksburg's
0.71 is as given; Boulder's 1.00 is twice it, and more than a walk's 0.83: at the slower rate Boulder's cycle was at 10
for 0.19 of the time where the account gave about half, and at 8 or less for 0.24, which the account leaves out. The
account's Boulder figure was wrong; why Boulder dropped further than its field's medians gave is not looked at.

**What it shows.** Read on one span, the rate moves the depth, by 0.7 to 1.0 of a level for a tenth of the rate, as the
cycle's measure says: the slower read needs ten times as long to win back a level, and from most starts the field does
not stay in a 10-slot that long. The day's measure, 11, names no rate and cannot say this; where the cycle settles on
the field is told by the field's time in a slot against the cycle's own time at the rate it reads.

**What it is not.** Two stations, one stretch each; the slower stream is every tenth value, not an average of ten; one
ratio of rates; a walk is not run beside it, so whether a swing and a walk part in how the depth moves with rate is not
asked.


## Run 7 plan: why Boulder's slower read dropped a whole level (25 Dec 2026, before the run)

*Tom: "Plan the Boulder test". Written before run 6's cycles were looked at past its printed lines; the field's own
daily ranges, drift and times in a slot were measured on run 5's data first, as below, with no cycle run.*

**The question.** In run 6 the slower read (one act in ten seconds) settled 1.00 lower than one a second at Boulder and
0.71 at Fredericksburg; the account gave 0.5 and 0.7. Boulder's slower cycle was at 8 or less for 0.236 of its second
half, Fredericksburg's for 0.047. Two causes were looked for in the field first. The field's slow drift over the second
half is −22 nT at Boulder and −42 at Fredericksburg, so drift would act the wrong way round. Starting off the slot's
middle, as the pivot rule leaves the field after a climb, shortens the field's time in a 10-slot by about the same
factor at both (median 31.6 to 11.8 days at Boulder, 6.9 to 2.2 at Fredericksburg), so it does not part them either.
What does part them is a storm: Boulder's second half (4 April to 8 July) holds 10 May 2024, a daily range of 993 nT,
from 506 nT below the median to 488 above; Fredericksburg's (24 August to 31 December) has none larger than 262 nT, from
175 below to 133 above.

**Worked first.** A slot's half-width at depth n is π·m·2^−(n+1): about ±630 nT at 7, ±315 at 8, ±157 at 9, ±79 at 10.
Boulder's storm day spans 993 nT, wider than an 8-slot's whole 630, so it leaves an 8-slot wherever the pivot stands,
and a cycle at 10 falls one level an act until its slot holds the swing: to 7 or less. Fredericksburg's largest days
stay inside an 8-slot about a pivot within 130 nT of its median. A miss costs a level and a unit, so climbing back from
7 to 10 takes W(7) + W(8) + W(9) holds with no miss: 4.84 days at one a second and 48.4 days at one in ten seconds. In
Boulder's second half of 95 days that is about half the span at the slower rate and a twentieth at one a second: the
storm costs the slower read ten times the time, and by the law about 11.5 days of it at 8 or less with no further miss,
half the 22 measured.

**Measured.** `runs/byt/byt7.py`: run 6's data and treatment, both rates, both stations. In each second half: the
lowest depth at each rate and the day it is first reached; at Boulder, the window from 10 May for 49 days (48.4
rounded up), and outside it, the same days at both rates, the mean depth at each rate and the slower read's share at 8
or less; at one a second, the days from 10 May until the cycle is first back at 10.

**Predictions:**

- **V1 (the storm takes it down).** At Boulder the slower read's lowest depth in the second half is 7 or less and is
  first reached on 10 May; so is the faster read's.
- **V2 (outside the storm, Boulder is like Fredericksburg).** Outside the 49 days from 10 May, Boulder's slower read is
  at 8 or less for less than 0.05 of the time (Fredericksburg's whole second half 0.047; 0.05 is a choice).
- **V3 (the drop outside the storm).** Outside those days Boulder's drop from one a second to one in ten seconds is at
  least 0.25 and below 0.83, a walk's: the rate's own drop, as at Fredericksburg, without the storm's cost.
- **V4 (no such storm at Fredericksburg).** In Fredericksburg's second half neither rate goes below 8.
- **V5 (the faster read recovers in days).** At one a second Boulder's cycle is back at 10 within 10 days of 10 May
  (4.84 days with no miss; the factor 2 is a choice).

**Kills.** V1 or V4: the storm is not where the drops are. V2 or V3: outside the storm Boulder still drops further,
and the cause is something else. V5: the faster read is held down by more than the storm's climb.

**What it cannot show.** One storm, one station; the window is the climb with no miss, and misses during the
recovery are not counted out; the 49 days leave 46 of Boulder's second half, so V2 and V3 rest on a shorter span.

### Run 7 (25 Dec 2026)

`python3 -I runs/byt/byt7.py <dir> | diff - runs/byt/run7.txt`, reproduced by diff, on run 5's files. **V1 to V5 held.
Boulder's further drop is the 10 May storm's: it took both rates down to 7, and the slower read needed ten times as
long to climb back. Outside the storm's 49 days Boulder's slower read was never at 8 or less and dropped 0.67 below one
a second, as Fredericksburg's 0.71.**

| | Boulder 1/s | Boulder 1/10 s | Fredericksburg 1/s | Fredericksburg 1/10 s |
| --- | --- | --- | --- | --- |
| lowest depth in the 2nd half, first on | 7, 10 May | 7, 10 May | 8, 8 September | 8, 10 October |
| 2nd half mean | 9.912 | 8.914 | 9.869 | 9.158 |
| at 8 or less | 0.028 | 0.236 | 0.015 | 0.047 |
| outside 10 May to 27 June (45.9 days): mean | 10.059 | 9.393 | — | — |
| outside it: at 8 or less | — | 0 | — | — |

- **V1 held.** Both rates first reached their lowest, 7, on 10 May.
- **V2 held.** Outside the 49 days from 10 May the slower read was at 8 or less for none of the time, against 0.05.
- **V3 held.** Outside them the drop is 0.666, in [0.25, 0.83), beside Fredericksburg's whole second half's 0.711.
- **V4 held.** Neither rate went below 8 in Fredericksburg's second half.
- **V5 held.** At one a second the cycle left 10 0.73 days into 10 May and was back at 10 after 8.14 days, against
  10.

**Seen after, not predicted.** All of the slower read's 22 days at 8 or less fall in the storm's 49 days; the law with
no miss gives 11.5 of them, so about as many again came from misses during the climb back, not looked at. The faster
read took 8.14 days to be back at 10 where the law with no miss gives 4.84.

**What it shows.** A storm costs the cycle levels at once, down to the same depth at either rate; winning them back
takes the cycle's own time, ten times as long at a tenth of the rate. So a stream's depth at a rate carries its storms
in it, as long as the climb back lasts: outside the storm the two stations drop alike from one rate to the other, by
0.67 and 0.71.

**What it is not.** One storm at one station; the window is the climb with no miss; Boulder's span outside it is 46
days.


## Run 8 plan: does the field step with the rate as a walk would? (25 Dec 2026, before the run)

*Tom: "Plan the walk test". The question left open when §4's field passage was rewritten under R1810: whether the
depth steps with the rate as a walk's would, a quarter of log₂ 10 for each tenth. The field's own times in a slot and its
one-second steps were measured first, on the field alone, with no cycle run (scratch scripts, not committed).*

**Worked first: the law.** The cycle's time to win back level n from n−1 is W(n−1) acts, W(n−1)/r seconds at r acts a
second, and grows by 4.00 a level (W(8)/W(7) = 79,682/19,920). It settles where the field's time in a slot, T(n), meets
that time. If T shrinks by a factor b a level, T(n) ∝ b^−n, the settling depth moves with the rate as log r / log(4b),
by log₂ 10/(2 + log₂ b) for each tenth of the rate. A walk leaves a slot in a time that goes as its width squared,
b = 4: 3.32/4 = 0.83 a tenth, the same at every level. A swing whose range a slot holds has b without bound there, and
there the step is 0.

**Worked first: the field.** Over each second half (run 6's data and treatment), the median time to leave a slot from
a start offset uniformly within it, as the pivot rule leaves the field after a climb, starts each hour:

| | at 12 | 11 | 10 | 9 | 8 |
| --- | --- | --- | --- | --- | --- |
| Fredericksburg | 0.25 d | 0.68 d | 4.7 d | 19.1 d | more than half never leave |
| Boulder, starts outside the storm | 0.22 d | 0.58 d | 10.6 d | 24.5 d | 28.6 d |

The ratio a level is 2.6 to 2.7 from 12 to 11, 7 to 18 from 11 to 10, and 4 to 2.3 from 10 to 9: the daily swing makes
10 a step, not a walk's even 4. Set against the cycle's times W(n−1)/r at Fredericksburg: 10 holds at one a second (3.7
days < 4.7) and not at one in two (7.4 > 4.7); 9 holds from one in two to one in twenty (0.9/r days: 18.4 at one in
twenty < 19.1) and not at one in thirty (27.7 > 19.1); 8 then holds. So the account by time in a slot puts the field's
drops between one a second and one in two, and between one in twenty and one in thirty, and none between: a staircase
where a walk steps evenly. The margins are thin (4.7 days against 3.7 and 7.4; 19.1 against 18.4).

**The control.** A walk with the field's own steps: each station's one-second steps in u, shuffled (seed 7) and summed
from the stretch's first value. Its steps' spread is 0.059 nT at Boulder and 0.31 at Fredericksburg; by the walk's mean
time from a uniform start, (2/3)(half-width)²/spread², it settles about 10.5 and 9.3 at one a second, near the field.
The climb to 9 with no miss at one in thirty seconds takes 36.9 days, inside each first half (95 and 129 days).

**Measured.** `runs/byt/byt8.py`: run 6's data and treatment, both stations, the field and its shuffled walk, each read
at one act in 1, 2, 3, 5, 10, 20 and 30 seconds (`u[::k]`), run 2's cycle; for each, the mean depth over the second
half, each act's depth held for its k seconds; the least-squares slope of the mean depth on log₁₀ of the rate; D(1/k)
for the mean at one in k seconds.

**Predictions:**

- **Y1 (the law holds for a walk under this cycle).** On the shuffled walk at both stations the slope is in [0.70,
  0.96] (0.83; ±0.13 for the levels' discreteness, a choice), its middle drop D(1/2) − D(1/10) is 0.29 or more and its
  lower drop D(1/10) − D(1/30) is less than 0.70 (a walk's 0.58 and 0.40; the lines as in Y2 and Y3).
- **Y2 (the field's middle is flat).** At Fredericksburg D(1/2) − D(1/10) is less than 0.29, half a walk's 0.58, where
  the account gives 0. With D(1) = 9.869 and D(1/10) = 9.158 from run 6, that is D(1/2) below 9.45, where a walk's
  step would put it at 9.62.
- **Y3 (the field's lower step is a level).** At Fredericksburg D(1/10) − D(1/30) is 0.70 or more, midway between a
  walk's 0.40 and the account's one level.
- **Y4 (run 6 again).** D(1) and D(1/10) for the field are run 6's to the third decimal at both stations.

Boulder's field is measured and printed with no prediction: its storm's climb back at one in thirty seconds would last
about 145 days, longer than the second half.

**Kills.** Y1: a walk does not step by its law under this cycle, and the test cannot tell the field from a walk. Y2 or
Y3: the field steps as a walk's would there, and the account by time in a slot fails. Y4: the script is not run 6's.

**What it cannot show.** One station's field for the predictions; the account's margins are thin; the shuffled walk
keeps the steps' sizes, not their order, so it says what the order does, not which of the field's motions.

### Run 8 (25 Dec 2026)

`python3 -I runs/byt/byt8.py <dir> | diff - runs/byt/run8.txt`, reproduced by diff, on run 5's files. **Y1 and Y4 held;
Y2 and Y3 were killed. The shuffled walk steps by its law, 0.81 and 0.90 a tenth of the rate. The field at
Fredericksburg shows no staircase: it steps 0.90 a tenth, as its own shuffled walk does, 0.90. The account by the
field's median time in a slot, which put the drops at the ends and none between, is wrong there.**

| D(1/k), mean depth over the second half | k = 1 | 2 | 3 | 5 | 10 | 20 | 30 | slope a tenth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fredericksburg, field | 9.869 | 9.798 | 9.394 | 9.359 | 9.158 | 8.852 | 8.463 | 0.904 |
| Fredericksburg, shuffled walk | 9.125 | 8.820 | 8.673 | 8.364 | 8.352 | 7.885 | 7.774 | 0.896 |
| Boulder, field (no prediction) | 9.912 | 9.695 | 9.492 | 8.995 | 8.914 | 8.252 | 8.117 | 1.271 |
| Boulder, shuffled walk | 9.946 | 10.051 | 9.767 | 9.538 | 9.183 | 9.167 | 8.839 | 0.806 |

- **Y1 held.** The walk's slopes are 0.806 at Boulder and 0.896 at Fredericksburg, in [0.70, 0.96]; its middle drops
  0.869 and 0.468, 0.29 or more; its lower drops 0.343 and 0.578, less than 0.70.
- **Y2 killed.** At Fredericksburg the field's middle drop, D(1/2) − D(1/10), is 0.641, against less than 0.29; D(1/2)
  is 9.798, not below 9.45. The account said 10 would not hold at one in two seconds (7.4 days against the field's
  median 4.7); the cycle held it nearly as at one a second, and the drop came between one in two and one in three.
- **Y3 killed.** The field's lower drop, D(1/10) − D(1/30), is 0.695, against 0.70 or more: by 0.005, and so killed.
- **Y4 held.** The field's D(1) and D(1/10) are run 6's to the third decimal at both stations.

**Seen after, not predicted.** The walk's own local drops scatter widely about a walk's (middle 0.47 to 0.87 against
0.58; lower 0.34 to 0.58 against 0.40), so drops over one or two factors of the rate are not where a walk and the field
part; Y2's and Y3's lines were drawn inside that scatter. The field at Fredericksburg sits 0.69 to 1.00 of a level
deeper than its walk at each rate (0.74 at one a second), with the same slope. Boulder's field steps 1.27 a tenth
against its walk's 0.81; its storm's climb back is in each slower read's second half, and no line was set for it.

**What it shows.** At Fredericksburg over one to one in thirty seconds, the field's depth steps with the rate as a
walk made of its own steps does, 0.90 a tenth beside 0.90, near the law's 0.83, though its time in a slot does not go as
a walk's level by level. The median time in a slot, set against the cycle's time, does not give the steps.

**What it is not.** One station for the field with no storm in its second half; the walk keeps the steps' sizes, not
their order; one shuffle; the slope over 1.5 decades of the rate.


## Run 9 plan: why the field's step is a walk's (25 Dec 2026, before the 2023 data were fetched)

*Tom: "Plan that test". Run 8 found the field at Fredericksburg stepping with the rate as a walk of its own steps does,
though its median time in a slot from a random start does not shrink as a walk's. This plan names a cause, found on
run 8's data, and tests it on a year not yet fetched.*

**Set aside first, on run 8's data, field alone, no cycle run.** Splitting the field into its one-day running mean
(slow) and the rest (fast): over the second half the slow part spans 55 nT at Fredericksburg and 129 at Boulder, and
holds an 11-slot more than half the time; the fast part has the field's own times in a slot (at Fredericksburg the
median at 10 is 5.5 days against the field's 4.8; at 9, 14.9 against 18.4). So the step is not the slow wander's; it is
in motions shorter than a day. A plan to shuffle steps within each day, offered after run 8, would have broken the daily
swing, not kept it, and turned the second's noise into wander; it is not used.

**The candidate, found after the fact.** The cycle averages over long holds, so what should count is how often the
field leaves a slot over the whole span, the rare wide excursions with their full weight, not the median time from a
random start. Measured as the mean time between leaves, M(n): the second half's length over the number of leaves of a
slot of depth n re-centred on the value at each leave. On run 8's data M shrinks by 3.5 to 3.9 a level from 9 to 12 at
Fredericksburg and 3.0 to 3.1 at Boulder, near a walk's 4, where the median from a random start shrinks by 2.7 to 13.6.
Where M(n) meets the cycle's time W(n−1)/r, interpolated in log between levels, gives n\*(r). At Fredericksburg n\* is
9.87, 9.03 and 8.74 at one act in 1, 10 and 30 seconds, against the cycle's 9.869, 9.158 and 8.463; at Boulder 9.59,
8.73 and 8.39 against 9.912, 8.914 and 8.117; the largest miss at any of the seven rates is 0.32. The slope of n\* is
0.772 at Fredericksburg (the cycle's 0.904) and 0.802 at Boulder (1.271, with its storm). This was found on data whose
answers were known: it is a candidate, not a result.

**The test.** 2023 at Boulder and Fredericksburg, one-second adjusted F from geomag.usgs.gov, fetched as run 5's 2024
was, checked by sha256 (`runs/byt/obs9.sha256`), treated as run 5b (values more than 1,000 nT from the median
flagged), each station over its longest stretch with no flagged run over a day. A station whose stretch is shorter than
80 days is dropped and said so (the climb to 9 with no miss at one act in thirty seconds takes 36.9 days and has to
fall in the first half). Then, before any cycle runs on 2023, from the field alone: M(n), the median time from a
uniform start, n\*(1/k) at k = 1, 2, 3, 5, 10, 20 and 30, n\*'s slope, and whether the second half holds a day wider
than an 8-slot's whole width (2π·m·2^−9, about 617 nT); these are committed as an amendment. Then
`runs/byt/byt9.py` runs run 2's cycle on each stretch at the seven rates, as run 8.

**Predictions** (lines set now; the numbers they apply to come from the field alone in the amendment):

- **Z1 (the mean time between leaves is a walk's).** At each station M(n)/M(n+1) is in [2.5, 4.5] for n = 9, 10 and 11
  (a walk's 4; run 8's data 3.0 to 3.9; the band a choice).
- **Z2 (the median from a random start is not).** At each station the median's ratio exceeds 6 at one or more of those
  levels, or the median at 9 is not reached (more than half of starts never leave).
- **Z3 (M gives the depth).** At each station and each of the seven rates the cycle's mean depth over the second half
  is within 0.35 of n\* (run 8's data's largest miss 0.32; the line a choice).
- **Z4 (M gives the step).** At a station whose second half holds no day wider than an 8-slot, the cycle's slope is
  within 0.15 of n\*'s (Fredericksburg's run 8 miss 0.13; the line a choice). A station with such a day is printed with
  no line.

**Kills.** Z1: the mean time between leaves is not a walk's, and the candidate's reason fails. Z2: the median is as
walk-like as the mean in 2023, and the two do not part there. Z3 or Z4: the mean time between leaves does not give the
cycle's depth or step on data it was not found on.

**What it cannot show.** Two stations, one year; M is one count over each second half; the interpolation in log
between levels is a choice; why the field's leaves come as a walk's do is not asked.

### Run 9, the field alone (25 Dec 2026; the cycle not run)

`python3 -I runs/byt/byt9a.py <dir> | diff - runs/byt/run9a.txt` on the 2023 files (`runs/byt/obs9.sha256`, 62 files;
every file's rows whole; 2,144,996 seconds flagged at Boulder and 4,833,911 at Fredericksburg). Stretches: Boulder 7
March to 9 December, 277.8 days; Fredericksburg 1 January to 21 August, 232.7 days. **As planned, Z1 and Z2 were
killed.** M(n)/M(n+1) at 9, 10 and 11 is 1.50, 19.67 and 6.02 at Boulder and 1.76, 1.93 and 1.95 at Fredericksburg,
against [2.5, 4.5]; the median from a uniform start does not reach 9 at Boulder, but at Fredericksburg its ratios are
2.54, 2.76 and 2.12, none above 6.

**Found after, before the cycle ran: the data are not the field's at Fredericksburg.** Its second half (27 April to 21
August) holds 1,285 one-second changes over 20 nT, swings of 100 nT within seconds, and its five widest days, all in
August, spanning 1,494 to 1,718 nT; by month over 2023 such changes number 1,040 in August on 16 days and 3,490 in
November. The service did not flag them. Boulder's second half (24 July to 9 December) is quiet, its widest days 113 nT
and less besides 1 August, but holds three single seconds off by −29, −59 and +229 nT, unflagged; the +229 is wide
enough to be a leave at 9 from a slot about the value before it, and M at 9 and 10 rests on 2 and 3 leaves. So Z1's and
Z2's kills were read on data not the field's at one station and on a handful of leaves, some of them single bad seconds,
at the other; they stand as recorded, and say nothing on the candidate.

**Worked from the law since, no cycle run.** With Boulder's quiet year n\* is 10.58 at one act a second; the climb to
10 with no miss takes 49 days at one in ten seconds and 148 at one in thirty, longer than its first half of 139 days,
so at the slower rates the cycle's depth there would be its climb's, not the field's, and Z3 would test the climb.

**Also found: runs 5 to 8's data.** Fredericksburg's 2024 holds 26 to 52 one-second changes over 20 nT a month from
August to October, in the second half runs 6 to 8 read; whether they are the field's (the storm of 10 October 2024 among
them) or the instrument's was not looked at in those runs and is not here.

The cycle was not run on 2023. What next is Tom's.


## Run 10 plan: runs 6 to 8 on the field cleaned of local bursts (25 Dec 2026, before the run)

*Tom: "Check the 2024 jumps". Run 9 found Fredericksburg's 2024, read by runs 6 to 8, holding one-second changes over
20 nT that were not looked at. They were checked first, with no cycle run; this plan reruns runs 6 to 8 with them
taken out.*

**The check.** In run 6's stretches the one-second changes over 20 nT fall in 9 clusters at Boulder and 21 at
Fredericksburg (clusters joined when under 300 seconds apart). Boulder's are single values thousands of nT off (from
near 0 to about 20,000 nT), which run 5b's treatment already takes out, and two single seconds on 12 May (46 and 118 nT)
that return to their value. Fredericksburg's are bursts of back-and-forth changes, the largest of each 29 to 86 nT a
second (1,926 on 12 July), over seconds to minutes, ending where they began, nearly all between 16 and 22 UTC. Each of
the 21 was set against the same window, from 5 minutes before to 5 minutes after, at Tucson, Newport and Bay St. Louis
(one-second adjusted F from geomag.usgs.gov, not committed): Fredericksburg spans 30 to 251 nT (2,235 on 12 July) and
the three span 0.3 to 5.3 nT, but on 11 May during the storm (13 to 46 nT against 244) and at Tucson on 28 July (10 and
34 nT, Tucson's own one-second changes of 9 and 30 nT). None of the 21 is the field's; they are local to Fredericksburg.
At Boulder during the year's largest storm, 10 and 11 May, the largest one-second change is 7.2 nT.

**The rule** (set now): on top of run 6's treatment, a second is bad if it lies from 5 minutes before the first to 5
minutes after the last of a cluster of one-second changes over 20 nT, clusters joined when under 300 seconds apart; bad
seconds are filled from the one before. The 20 nT line stands above Boulder's 7.2 in the storm and the three stations'
changes in the windows (to 3.2 nT but Tucson's 30 on 28 July, not looked at); the line and the margins are choices.
It takes out 1,512 seconds at Boulder (911 in the second half) and 16,349 at Fredericksburg (7,915).

**Worked first, the field alone.** Leaves of a re-centred slot over the second half, before and after the rule: at
Boulder 24 and 24 at 9, 72 and 70 at 10; at Fredericksburg 13 and 3 at 9, 50 and 13 at 10, 191 and 90 at 11. Most of
Fredericksburg's leaves at 9 and 10 that runs 6 to 8 read were the bursts. On the cleaned field the mean time between
leaves (run 9's candidate) gives n\* at Fredericksburg of 10.30, 10.09, 9.96, 9.78, 9.54, 9.30 and 9.16 at one act in
1, 2, 3, 5, 10, 20 and 30 seconds, a slope of 0.782 a tenth of the rate; Boulder's is 9.59 to 8.39 and 0.806, as before
the rule. The climb to 10 with no miss at one act in thirty seconds takes 148 days, longer than Fredericksburg's first
half of 129, so its slowest rates may sit low for the climb.

**Measured.** `runs/byt/byt10.py`: run 8 on the cleaned field, both stations: the field and a walk of its own cleaned
one-second steps (shuffled, seed 7), each at one act in 1, 2, 3, 5, 10, 20 and 30 seconds, the mean depth over the
second half, the slope a tenth of the rate; and n\* from the cleaned field.

**Predictions:**

- **C1 (Boulder as before).** At each rate Boulder's field D(1/k) is within 0.05 of run 8's.
- **C2 (Fredericksburg deeper).** At each rate Fredericksburg's field D(1/k) is at least 0.2 above run 8's (its leaves
  at 10 fall from 50 to 13; the line a choice).
- **C3 (the candidate on the cleaned field).** At Fredericksburg D(1/k) is within 0.35 of n\* at each rate (run 9's
  line). Boulder's field is nearly run 8's and is no test of it.
- **C4 (the step).** Fredericksburg's slope is within 0.15 of n\*'s 0.782, in [0.632, 0.932] (run 9's line).
- **C5 (the walk control holds).** The walk of the cleaned steps has a slope in [0.70, 0.96] at both stations (run 8's
  Y1).

**Kills.** C1: the rule changes more than the bursts at Boulder. C2: the bursts did not hold Fredericksburg's cycle
down. C3 or C4: the mean time between leaves does not give the depth or the step on the cleaned field. C5: the walk
control fails on the cleaned steps.

**What it bears on.** *Reads and Writes* §4's field passage and C4.32 to C4.35 give Fredericksburg's 2024 numbers from
runs 5b to 8, read with the bursts in. Whatever this run gives, what they say of Fredericksburg will be put to Tom.

**What it cannot show.** One rule, one year; the bursts' cause is not known; Tucson's own changes on 28 July are not
looked at.

### Run 10 (25 Dec 2026)

`python3 -I runs/byt/byt10.py <dir> | diff - runs/byt/run10.txt`, reproduced by diff, on run 5's files. **C1 held; C2,
C3, C4 and C5 were killed. Boulder is as before. Fredericksburg cleaned of its local bursts settles at 10.28 at one act
a second, not 9.87, and steps 1.22 a tenth of the rate over one to thirty seconds, not 0.90; the walk control fails,
and a walk read by this cycle steps anywhere from 0.63 to 1.00 from one step set to the next.**

| D(1/k), mean depth over the second half | k = 1 | 2 | 3 | 5 | 10 | 20 | 30 | slope a tenth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fredericksburg, field cleaned | 10.280 | 9.967 | 9.760 | 9.435 | 9.135 | 8.694 | 8.517 | 1.217 |
| Fredericksburg, run 8 (bursts in) | 9.869 | 9.798 | 9.394 | 9.359 | 9.158 | 8.852 | 8.463 | 0.904 |
| Fredericksburg, n\* (cleaned) | 10.298 | 10.090 | 9.962 | 9.783 | 9.540 | 9.297 | 9.155 | 0.782 |
| Fredericksburg, walk of cleaned steps | 10.683 | 10.265 | 10.154 | 9.859 | 9.894 | 9.913 | 9.512 | 0.631 |
| Boulder, field cleaned (as run 8) | 9.912 | 9.695 | 9.492 | 8.995 | 8.914 | 8.252 | 8.117 | 1.271 |
| Boulder, walk of cleaned steps | 10.316 | 10.291 | 9.853 | 9.761 | 9.514 | 8.975 | 9.000 | 0.995 |

- **C1 held.** Boulder's field is run 8's to the third decimal at every rate.
- **C2 killed.** Fredericksburg rose by 0.411, 0.169 and 0.366 at one act in 1, 2 and 3 seconds, and by 0.076, −0.023,
  −0.158 and 0.054 at 5, 10, 20 and 30, against at least 0.2 at each.
- **C3 killed.** Fredericksburg is within 0.35 of n\* at one act in 1, 2, 3 and 5 seconds (−0.019 to −0.348) and not at
  10, 20 and 30 (−0.405, −0.603, −0.638).
- **C4 killed.** Fredericksburg's slope is 1.217, against n\*'s 0.782 ± 0.15.
- **C5 killed.** The walks' slopes are 0.995 at Boulder and 0.631 at Fredericksburg, against [0.70, 0.96].

**Seen after, not predicted.** The four walks read so far, from the same two stretches' steps with and without the
bursts, step 0.806, 0.896, 0.995 and 0.631 a tenth: over one to thirty seconds one walk's slope is no fixed 0.83, and
run 8's Y1 held within that spread. Cleaned, Fredericksburg drops 1.145 from one act a second to one in ten, against
run 6's 0.711 with the bursts in; Boulder's 0.998 is unchanged. Outside Boulder's storm run 7 found Boulder dropping
0.67, set beside Fredericksburg's 0.71; cleaned, Fredericksburg's is 1.145.

**What it shows.** What runs 5b to 8 said of Fredericksburg in 2024 was read with local bursts in, and most of its
leaves at 9 and 10 were theirs. Cleaned, it settles at 10.28 at one act a second and steps 1.22 a tenth of the rate,
close to Boulder's 1.27 with its storm and above a walk's 0.83; the walk this cycle reads steps 0.63 to 1.00, so run 8's
"as its own walk does" does not stand. The mean time between leaves gives the cleaned depth at one act in one to five
seconds and not at ten to thirty.

**What it is not.** One rule; the bursts' cause is not known; run 5b's own measures (its means over each second half
and shares at 11 or more and 9 or less) were not rerun; run 4's ten-a-second data at Fredericksburg in February 2025
were not looked at for bursts.

**What it bears on, for Tom.** *Reads and Writes* §4's field passage ends with run 8's sentence that the depth "steps
0.90 for each tenth of the rate, as a walk made of the field's own steps does"; it does not stand. C4.32 to C4.35 give
Fredericksburg's 2024 numbers with the bursts in; C4.34's setting of Boulder's 0.67 beside Fredericksburg's 0.71 does
not stand. CLAUDE.md's R1810 clause "A stream's step with rate can be a walk's where its time in a slot is not" rests
on run 8. None of it is changed here.

**Fixed** (25 Dec 2026, Tom: "Fix and record"): §4's sentence replaced by run 10's, C4.32 to C4.35 corrected or
marked, C4.36 added, and CLAUDE.md's R1810 clause and the full rule changed; see SPN, R1810.

### Runs 2 to 4's data checked for bursts (25 Dec 2026)

*Tom: "Check run 4's data". Run 10's line, one-second changes over 20 nT, on the data runs 2 to 4 read; no cycle run, no
prediction. `python3 -I runs/byt/bursts.py <run 2 dir> <run 3 dir> <run 4 dir> | diff - runs/byt/bursts.txt`, reproduced
by diff.*

- **Run 4 (ten a second, February 2025): none.** Neither Boulder's nor Fredericksburg's |B| changes by more than 20 nT
  in any second. What §4 says from it, about 11 bits read ten times a second, stands as read.
- **Run 2 (1 to 7 January 2025, five stations): none,** College near the auroral zone through the storm of 1 January
  included.
- **Run 3 (February 2025): one burst, at Honolulu.** On 1 February at 23:28 UTC its F rises 292 nT above its value
  within ten seconds and comes back, a change of 237 nT in one second; Boulder and Fredericksburg have no change over 20
  nT in the month. It is in Honolulu's ten days that run 3 read: its widest day, 321 nT, is the burst's (71.6 without
  it), and the 0.109 of starts that left a slot at 8 and 9 within a day left at it. Run 3's day measure at Honolulu is
  10 with it and without it (not within a day at 10: 0.835 with it, 0.901 without; at 11: 0.324 both). C4.30's "10 at
  Honolulu" stands; no recorded text gives the figures the burst made.


## Run 5c plan: run 5b on the field cleaned of local bursts (25 Dec 2026, before the run)

*Tom: "Rerun run 5b". C4.32 gives run 5b's figures with Fredericksburg's local bursts in (run 10, C4.36); this reruns
run 5b's script with run 10's rule added to its treatment and nothing else changed: the same stretches, the same
measures (the day measure, the account's depth d_c, the cycle at one act a second, its mean and shares from 60 days
in).*

**Worked first.** Run 10, on the same stretches: the rule takes out 1,512 seconds at Boulder and 16,349 at
Fredericksburg; the cycle's second-half mean at one act a second was unchanged at Boulder to the third decimal and rose
0.411 at Fredericksburg (9.869 to 10.280); Fredericksburg's leaves of a re-centred slot over the second half fell from
50 to 13 at 10 and 191 to 90 at 11. Run 5b's mean is taken from 60 days in, which holds part of the first half too,
where Fredericksburg's bursts of April to July fall.

**Predictions:**

- **U1 (Boulder as run 5b).** Boulder's mean from 60 days in and its shares at 11 or more, at 10 and at 9 or less are
  within 0.005 of run 5b's (9.923; 0.0646, 0.8191, 0.1164).
- **U2 (run 5's T1 and T2 again).** d_day is 11 and d_c is 10 at both stations.
- **U3 (Fredericksburg deeper).** Fredericksburg's mean from 60 days in is at least 0.2 above run 5b's 9.689 (run 10's
  second half rose 0.411; the line a choice).
- **U4 (Fredericksburg less often low).** Fredericksburg's share at 9 or less is below half of run 5b's 0.4092 (a
  choice).

**Kills.** U1: the rule changes Boulder's cycle. U2: the day measure or the account's depth moves with the bursts out.
U3 or U4: the bursts did not hold Fredericksburg's cycle down over run 5b's span.

**What it bears on.** C4.32's figures for Fredericksburg (mean 9.69, at 11 or more 0.121); any change to it is put to
Tom.

### Run 5c (25 Dec 2026)

`python3 -I runs/byt/byt5c.py <dir> | diff - runs/byt/run5c.txt`, reproduced by diff, on run 5's files. **U1 to U4 held.
With its local bursts out, Fredericksburg's cycle at one act a second still settles near 10, the account's depth, but
higher than run 5b had it: a mean of 10.051 from 60 days in, not 9.689.**

| from 60 days in | mean | at 11 or more | at 10 | at 9 or less | d_day | d_c |
| --- | --- | --- | --- | --- | --- | --- |
| Boulder, run 5b | 9.923 | 0.0646 | 0.8191 | 0.1164 | 11 | 10 |
| Boulder, cleaned | 9.923 | 0.0646 | 0.8191 | 0.1164 | 11 | 10 |
| Fredericksburg, run 5b | 9.689 | 0.1214 | 0.4694 | 0.4092 | 11 | 10 |
| Fredericksburg, cleaned | 10.051 | 0.2100 | 0.6378 | 0.1522 | 11 | 10 |

- **U1 held.** Boulder's mean and shares are run 5b's to the printed figure.
- **U2 held.** d_day is 11 and d_c 10 at both stations.
- **U3 held.** Fredericksburg's mean rose 0.362, against at least 0.2.
- **U4 held.** Fredericksburg's share at 9 or less is 0.1522, below half of 0.4092.

**Seen after, not predicted.** Cleaned, Fredericksburg first reaches 11 at act 4,177,639, not 5,278,195; its median
time to leave a slot at 9 and 10 from its middle is 908 and 398 hours, not 301 and 137; at 8 it is 276, not 513, from
fewer starts that leave. Its widest day is still 1,073 nT, inside the cleaned stretch, and was not looked at here.

**What it bears on, for Tom.** C4.32 gives Fredericksburg's mean as 9.69 and its share at 11 or more as 0.121, run 5b's
with the bursts in, and is marked so; cleaned they are 10.05 and 0.210. Its sentence that the cycle settles near 10,
the account's depth, holds at both stations.

**Fixed** (25 Dec 2026, Tom: "Fix and record"): C4.32 gives the cleaned figures, 10.05 and 0.210, and run 5b's in a
clause; the thirteenth chain update has a **Fixed** note. §4 gives no figures and is not changed.


## Run 11 plan: why the field's depth steps 1.22 a tenth of the rate (25 Dec 2026, before the run)

*Tom: "Plan the step test". Run 10: cleaned, Fredericksburg's depth steps 1.217 a tenth of the rate over one act in one
to thirty seconds, against n\*'s 0.782, where n\* is the depth at which the field's mean time between leaves of a
re-centred slot meets the cycle's time to win back the level below. The cycle is within 0.35 of n\* at one act in 1 to 5
seconds and falls 0.405, 0.603 and 0.638 below it at 10, 20 and 30. This plan names a cause, found by reading the cycle,
not the data, and tests it on run 10's data with two controls. The controls are not offered as a new cycle; the cycle in
the paper is not changed.*

**Worked first, from the cycle.** On a miss run 2's cycle drops a level and keeps its pivot. When it has won back the
level, it steps deeper and moves the pivot a quarter of the old slot, the new slot's half-width, toward the read value.
n\* counts leaves of a slot re-centred at each leave, so it holds only where that move centres the value:

- If the value is still where it left, at the edge of the deeper slot, the move puts it at the centre.
- If it has come back to the pivot, the move puts it at the deeper slot's edge, and it leaves again sooner.

The climb back takes W(n − 1) acts, W(n − 1)·k seconds at one act in k: to win back 9 it takes 22.1 hours at one a second
and 27.7 days at one in thirty; to win back 10, 3.7 days and 111 days. The field comes back after a storm over days,
and over a year it stays near its median. A walk does not come back. So, if this is the cause, the slower the read, the
more often the field has come back before the cycle steps deeper. The move then lands it off-centre, and the cycle falls
below n\* more the slower it reads: the extra step. With the pivot set on the value at each step deeper, the cycle should
meet n\*.

**The test.** `runs/byt/byt11.py`: run 10's data and treatment at Boulder and Fredericksburg; the cleaned field and run
10's walk of its cleaned steps (seed 7); the seven rates. Each is read by three cycles that differ only in the pivot at a
step deeper:

- **move:** run 2's cycle, as run 10. It is to give run 10's figures to the third decimal; if it does not, the run is
  void.
- **centre:** the pivot set on the read value.
- **stay:** the pivot left where it is. It starts at 0.5, each stream's median share, so this is a slot fixed at the
  median.

It prints the mean depth over the second half, its slope a tenth of the rate, and, for each, the mean offset of the value
from the new pivot just after each step to 9 or deeper in the second half, in the new slot's half-widths. The offset is
printed with no line. For a value held still it follows a tent map, |2f − 1|, from one step to the next; for a moving
one it was not worked out, and a made-up walk gave 0.77.

**Predictions:**

- **V1 (re-centring gives n\*'s step).** At Fredericksburg the centre cycle's slope on the cleaned field is within 0.15
  of n\*'s 0.782 (run 9's Z4 line, a choice).
- **V2 (re-centring gives n\*'s depth).** At Fredericksburg the centre cycle on the cleaned field is within 0.35 of n\*
  at each of the seven rates (run 10's C3 line, a choice).
- **V3 (the field comes back; a walk does not).** At both stations, at one act in 10, 20 and 30 seconds, the stay cycle
  is deeper than the move cycle on the field and shallower on the walk (signs, no line).

Boulder is held to V3 only: run 10 had its field 0.32 to 0.39 above n\* at one act in one to three seconds with the move.
Re-centring is not expected to lower that, so V1 and V2 there would not bear on this cause. Its figures are printed.

**Kills.** V1 or V2: re-centring does not bring the cycle to n\*, and where the move lands the value is not why the field
steps more than n\*. V3: at slow reads a fixed slot does no better on the field than on its walk, so the field's coming
back is not there to land off-centre.

**What it cannot show.** One year, two stations, one walk per station. n\* is run 10's, with its interpolation in log. A
held V1 says the extra step is the cycle's move meeting a field that comes back, not why the field comes back.

### Run 11 (25 Dec 2026)

`python3 -I runs/byt/byt11.py <dir> | diff - runs/byt/run11.txt`, reproduced by diff, on run 5's files. The move cycle gives run 10's
figures to the third decimal, so the run stands. **V1 held; V2 and V3 were killed. With the pivot set on the value at
each step deeper, Fredericksburg's field steps 0.891 a tenth of the rate, not 1.217, near n\*'s 0.782. Most of its extra
step is where run 2's cycle puts its pivot, not the field's times in a slot. That the field coming back is why was not
shown.**

| mean depth over the second half | k = 1 | 2 | 3 | 5 | 10 | 20 | 30 | slope a tenth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fredericksburg n\* | 10.298 | 10.090 | 9.962 | 9.783 | 9.540 | 9.297 | 9.155 | 0.782 |
| field, move (run 10) | 10.280 | 9.967 | 9.760 | 9.435 | 9.135 | 8.694 | 8.517 | 1.217 |
| field, centre | 10.247 | 10.034 | 10.008 | 9.863 | 9.519 | 8.891 | 9.145 | 0.891 |
| field, stay | 9.998 | 9.883 | 9.716 | 9.726 | 9.267 | 8.891 | 8.877 | 0.842 |
| walk, move (run 10) | 10.683 | 10.265 | 10.154 | 9.859 | 9.894 | 9.913 | 9.512 | 0.631 |
| walk, centre | 10.578 | 10.148 | 10.164 | 9.843 | 9.782 | 9.126 | 9.171 | 0.964 |
| walk, stay | 9.674 | 9.580 | 9.499 | 9.415 | 9.266 | 9.030 | 9.066 | 0.458 |
| Boulder n\* | 9.592 | 9.310 | 9.145 | 8.952 | 8.733 | 8.515 | 8.388 | 0.806 |
| field, move (run 10) | 9.912 | 9.695 | 9.492 | 8.995 | 8.914 | 8.252 | 8.117 | 1.271 |
| field, centre | 10.056 | 9.876 | 9.724 | 9.493 | 9.005 | 8.765 | 8.553 | 1.073 |
| field, stay | 9.941 | 9.728 | 9.717 | 9.382 | 8.891 | 8.766 | 8.553 | 0.997 |
| walk, move (run 10) | 10.316 | 10.291 | 9.853 | 9.761 | 9.514 | 8.975 | 9.000 | 0.995 |
| walk, centre | 10.452 | 10.062 | 10.175 | 9.848 | 9.384 | 9.558 | 9.146 | 0.820 |
| walk, stay | 9.663 | 9.611 | 9.486 | 9.410 | 9.201 | 9.005 | 9.189 | 0.424 |

- **V1 held.** Fredericksburg's centre slope is 0.891, 0.109 from n\*'s 0.782, against 0.15.
- **V2 killed, at one rate.** The centre cycle is within 0.08 of n\* at six of the seven rates (−0.051, −0.056, +0.046,
  +0.080, −0.021 and −0.010) and 0.406 below it at one act in 20 seconds, against 0.35.
- **V3 killed, at Boulder.** At Fredericksburg the fixed slot is deeper than the move on the field and shallower on the
  walk at all three slow rates. At Boulder it is 0.023 shallower on the field at one act in 10 seconds, and deeper on
  the walk at 20 and 30 (9.005 against 8.975, 9.189 against 9.000).
- **A slip in the script.** The script also prints a "V4": at one act in 30 seconds, the field's mean offset after a
  move step over 0.5 and over its walk's. The plan dropped V4 before the run, since the offset could not be worked out,
  but it was left in the script. It is not a prediction; it printed killed.

**Seen after, not predicted.** Re-centring raises Fredericksburg's field little at one act a second (−0.033) and most at
the slow rates (+0.384, +0.197 and +0.628 at 10, 20 and 30). At Boulder, with its storm, it raises the field at every
rate, 0.091 to 0.513, and leaves it 0.17 to 0.58 above n\*, so the slope falls only to 1.073. Re-centring moves the
walks' slopes too, 0.631 to 0.964 and 0.995 to 0.820. The mean offset just after a move step is 0.32 to 0.64 at
Fredericksburg, with no trend over the rates, and at Boulder it rises from 0.31 at one act a second to about 0.5 at the
slow rates, the mean for a value placed at random, not toward 1, the edge; each rests on 2 to 8 steps. So the offsets do
not show the field landing at the slot's edge when read slowly, the picture the plan gave. The fixed slot about the
median steps 0.842 and 0.997 on the field and 0.458 and 0.424 on the walks.

**What it shows.** At Fredericksburg, setting the pivot on the value at a step deeper takes the cycle from 1.217 a tenth
of the rate to 0.891, and to within 0.08 of n\* at six of seven rates. So where run 2's cycle lands its pivot accounts
for most of the step above n\*, there. Why that matters more at slow reads is not shown: the offsets are too few, and
do not reach the edge, and at Boulder the field and its walk do not part as the plan's reason has them.

**What it is not.** One year, two stations, one walk each. The controls are controls, not a new cycle. The offsets rest
on 1 to 19 steps a rate. Boulder's field above n\* at the fast rates is not explained.

**What it bears on, for Tom.** *Reads and Writes* §4 says the depth "steps 1.22 for each tenth of the rate at one
station once local bursts are taken out". That is the cycle's measure and stands. Run 11 adds that most of the step
above n\*, at that station, comes from where the cycle sets its pivot when it steps deeper, not from the field alone.
Nothing is changed here.

## Run 12 plan: how much of Boulder's step is its storm (25 Dec 2026, before the run)

*Tom: "Plan the Boulder step". Run 11: with the pivot set on the value at each step deeper ("centre"), Fredericksburg's
cleaned field steps 0.891 a tenth of the rate, near n\*'s 0.782, but Boulder's steps 1.073 against its n\*'s 0.806, its
10 May storm in the span. This plan asks how much of Boulder's 0.27 above n\* is the storm, by taking the storm out.
The centre cycle is run 11's control, not a new cycle; the paper's cycle is not changed.*

**Worked first, on the field alone and from the law; no cycle run** (scratch, not committed).
- *Where the storm is.* Boulder's second half runs from 4 April to 8 July 2024. The only days in it that a 10-slot does
  not hold are 10 May (none finer than an 8-slot holds it) and 11 May (none finer than a 7-slot). Before it, 24 March, in
  the first half, is the only one (a 9-slot). Fredericksburg's second half (24 August to 31 December) has one, 10 October
  (a 9-slot).
- *n\* by part.* Over the 35.12 days before 10 May Boulder's n\* is 10.527 at one act a second down to 9.172 at one in
  thirty, slope 0.891; over the 59.76 days from it, 9.461 to 8.257, slope 0.806. The field after the storm is a level
  shallower at every rate (1.07 at one a second, 0.92 at one in thirty): the parts differ nearly alike at every rate, so
  the parting adds little to the step. Their mean weighted by days steps 0.838; run 11's centre depths lie +0.20 to +0.25
  above it at one act in 1 to 3 seconds and −0.12 to −0.02 at 10 to 30.
- *Why a split alone cannot answer.* A mean over the half is the days-weighted mean of the means over its parts, so the
  slopes of the parts average to 1.073 (0.370 of the part before, 0.630 of the part after) whatever the cause. So the
  storm is taken out instead.
- *The fastest climb back* (run 2's rule, every act a hold, from depth 7 and credit 7): 9,960 acts to 8, 89,642 to 9,
  408,369 to 10, 1,683,282 to 11. At one act a second that is 0.1, 1.0, 4.7 and 19.5 days; at one in thirty 3.5, 31.1,
  141.8 and 584.5 days. The part after the storm is 59.76 days, so at one act in thirty the cycle cannot be back at 10
  in the span.
- *The law's least cost.* Let the cycle sit at 7 through 10 and 11 May, then climb as fast as the rule allows, never
  above the part's n\*. Below n\* that costs the mean over the 59.76 days 0.138, 0.142, 0.133, 0.146, 0.182, 0.221 and 0.234
  at one act in 1, 2, 3, 5, 10, 20 and 30 seconds. That adds 0.072 to the slope after the storm, and 0.046 to the slope
  over the half.
- *Misses in the climb cost more.* Run 7: the move cycle took 8.14 days to be back at 10 at one a second, where the
  fastest climb takes 4.84, and spent about twice the climb's days at 8 or less at one in ten seconds. The upper line is
  2.5 times the least cost, a choice above run 7's 1.7 and 1.9.

**The test.** `runs/byt/byt12.py`, on run 5's files (run 10's data and treatment): the centre cycle at one act in 1, 2,
3, 5, 10, 20 and 30 seconds, on the field as it is ("with") and on the field with its storm days taken out ("without";
Boulder 10 and 11 May, Fredericksburg 10 October). Taking them out joins the field at 00:00 of the first day out to 00:00
of the day after the last, shifted to meet, so no step is made at the join. Printed for each: the mean depth over the
second half, over the part before the storm and over the part after, with slopes a tenth of the rate; the storm's cost
after it (without − with), and the slope it adds after it and over the half; with the storm, the lowest depth after it
and the days to be back at 9 and at 10.

**Checks** (not predictions): "with" gives run 11's centre depths over the half to the third decimal; before the storm
the depths are the same both ways, act for act.

**Predictions:**
- **B1 (the storm costs the climb back).** At Boulder the storm adds between 0.072 and 0.180 to the slope over the part
  after it: one to 2.5 times the law's least cost.
- **B2 (the storm is not most of the step).** At Boulder, with the storm taken out, the centre cycle's slope over the
  half is between 0.958 and 1.027: 1.073 less one to 2.5 times the law's 0.046. That leaves it at least 0.15 above n\*'s
  0.806.

**Printed, not predicted:** Fredericksburg's figures. How far its cycle drops in its 10 October storm was not worked
out. If it drops to 8 at every rate, the law's least cost would add 0.284 to the slope after it and 0.183 over the half,
more than its whole 0.109 above n\*. So its drop is a question for the run, not a line.

**Kills.** B1: the storm costs the slope after it less than the fastest climb back allows, or more than 2.5 times it.
B2 below 0.958: the storm is a larger part of Boulder's step than its climb back gives. B2 above 1.027: taking it out
moves the step less than the law's least cost.

**Thresholds.** The least cost, 0.072 and 0.046, is worked from the law, on the field's n\* by part. The upper factor
2.5 is a choice, above run 7's 1.7 and 1.9. Taking the cycle's level after the storm as the part's n\* is an
approximation, and so is setting the storm at 7 for both days: run 11's centre cycle sits 0.2 to 0.6 above n\* at
Boulder.

**What it is not.** One storm at one station; the centre cycle is a control; the join removes two days and the field
after it is shifted, the field's own later course unchanged.

### Run 12 (25 Dec 2026)

`python3 -I runs/byt/byt12.py <dir> | diff - runs/byt/run12.txt`, reproduced by diff, on run 5's files. Both checks
passed: with the storm, the depths over the half are run 11's to the third decimal, and before the storm they are the
same both ways, act for act. **B1 and B2 were killed, the other way from the plan. The storm is all of Boulder's step
above n\*, not a small part of it. With 10 and 11 May taken out, Boulder's centre cycle steps 0.763 a tenth of the rate,
not 1.073, below n\*'s 0.806.**

| Boulder, centre cycle, mean depth | k = 1 | 2 | 3 | 5 | 10 | 20 | 30 | slope a tenth |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| n\* over the half (run 10) | 9.592 | 9.310 | 9.145 | 8.952 | 8.733 | 8.515 | 8.388 | 0.806 |
| half, with the storm | 10.056 | 9.876 | 9.724 | 9.493 | 9.005 | 8.765 | 8.553 | 1.073 |
| half, without it | 10.096 | 9.955 | 9.816 | 9.674 | 9.265 | 9.287 | 8.949 | 0.763 |
| before the storm (both) | 10.098 | 10.019 | 9.857 | 9.574 | 9.083 | 9.000 | 8.864 | 0.936 |
| after it, with | 10.082 | 9.839 | 9.686 | 9.499 | 8.983 | 8.654 | 8.387 | 1.177 |
| after it, without | 10.094 | 9.917 | 9.792 | 9.735 | 9.375 | 9.461 | 9.000 | 0.657 |

- **B1 killed.** The storm adds 0.519 to the slope after it, against one to 2.5 times the law's least cost, 0.072 to
  0.180. Its cost to the mean after it is 0.012 at one act a second, rising to 0.807 and 0.613 at one in 20 and 30.
- **B2 killed.** Without the storm the slope over the half is 0.763, against 0.958 to 1.027; the storm adds 0.311 to it.

**Why the line was wrong, worked after the run.** The climb itself was near the fastest the rule allows. At every rate
the cycle fell to 7, 0.90 days into 10 May. It was back at 9 after 2.29 days at one act a second (fastest 1.0) and 32.63
at one in thirty (fastest 31.1), and back at 10 after 5.98, 10.06, 14.45, 24.58 and 48.35 days at one in 1 to 10 seconds
(fastest 4.7, 9.5, 14.2, 23.6, 47.3). At one in 20 and 30 it was not back at 10 in the span. What the plan got wrong was
the level the cycle climbs back to. It took that level as the part's n\*, which the plan named as an approximation.
Without the storm the cycle sits 0.6 to 1.1 above n\* after it (9.461 against 8.392 at one in twenty seconds), so it has
more to win back. With that level, seen after, the fastest climb from 7 at 0.90 days costs 0.093 to 0.822 and adds 0.438
to the slope after the storm, against the 0.519 measured. The threshold was worked from the law on a level that was not
worked: say so.

**Fredericksburg, printed and not predicted.** Its cycle fell only to 9 in the 10 October storm, and to 8 at one in
twenty seconds. Taking that one day out does not lower its step: it steps 0.970 over the half without it, against 0.891
with it. The differences after it run −0.010 to −0.425: taking a storm out could only raise the depths after it if its
climb were all, and instead they fell. They are the cycle's later course taking another path once one day is gone, so a
with-and-without comparison carries noise of up to about 0.4 a rate and 0.1 in a slope. Boulder's 0.311 over the half is
about four times Fredericksburg's 0.079.

**What it shows.** Boulder's step above n\* is its storm. At every rate the storm sends the cycle down to 7, and the
climb back takes the cycle's own time, ten times as long at a tenth of the rate, as run 7 found with the moving pivot.
With the storm's two days taken out, Boulder's centre cycle steps 0.76 against n\*'s 0.81. Fredericksburg's, whose storm
cost it about a level, steps 0.89 with it and 0.97 without, the difference the path's noise, against n\*'s 0.78. So with
the pivot set on the value and Boulder's storm out, Boulder steps under what its times in a slot give and Fredericksburg
0.11 to 0.19 above.

**What it is not.** One storm at one station. The control cycle, not the paper's. n\* over the half was not recomputed
without the storm days. Taking a day out changes the cycle's later path, and at Fredericksburg that moved the means by up
to 0.43.

**What it bears on, for Tom.** *Reads and Writes* §4 now says of the cycle with the pivot set on the value, "though at
the other station it still steps 1.07 against 0.81 (`runs/byt/byt11.py`)". Run 12 finds that 1.07 is the storm's climb
back: without the storm's two days it is 0.76. The clause could become: "and at the other station 1.07, which is the
climb back from its storm: with the storm's two days taken out it steps 0.76 (`runs/byt/byt11.py`, `runs/byt/byt12.py`)".
That would extend C4.35 and be recorded under R1810. It is Tom's to rule; until then the paper stands as it is.

**Added** (25 Dec 2026, Tom: "Add and record"): the clause in §4 as offered, with C4.35 extended; recorded under R1810.

## Run 12b plan: n\* without the storm (26 Dec 2026, before the run)

*Tom: "Recompute n star". Run 12 set Boulder's centre cycle without its storm (slope 0.763) against n\* over the
half with the storm days in (0.806), which is not quite like with like. This recomputes n\* on run 12's "without"
field, the field alone and no cycle run, at both stations.*

**Worked first.** n\* at a rate is where the field's mean time between leaves meets the cycle's time to win back the
level below. The storm adds leaves at every level, and most of all at the coarse levels, since few days leave a coarse
slot at all: 10 and 11 May are two of the three days in Boulder's whole span that a 10-slot does not hold. Taking them
out lengthens the mean time between leaves most at the coarse levels, which set n\* at the slow rates. So n\* should
rise more at one act in thirty seconds than at one a second, and its slope should fall.

**The test.** `runs/byt/byt12b.py`: n\* over the second half by date, as runs 10 and 11 work it, on run 12's field with
and without the storm days, with the leaves counted at depths 6 to 13. Check (not a prediction): with the storm days,
n\* is run 10's to the third decimal at both stations.

**Predictions:**
- **N1.** Without the storm, Boulder's n\* steps less than 0.806 a tenth of the rate.
- **N2.** Boulder's centre cycle without the storm (0.763, run 12) is within 0.15 of that n\*'s slope.

**Printed, not predicted:** Fredericksburg's n\* without its 10 October day, against its centre cycle's 0.970.

**Thresholds.** N1's direction is worked from how the storm's leaves fall; N2's 0.15 is a choice, run 11's V1 line.

### Run 12b (26 Dec 2026)

`python3 -I runs/byt/byt12b.py <dir> | diff - runs/byt/run12b.txt`, reproduced by diff; the field alone. The check
passed: with the storm days, n\* is run 10's to the third decimal at both stations. **N1 and N2 held. Without its storm,
Boulder's n\* steps 0.695 a tenth of the rate, and its centre cycle's 0.763 is 0.068 above it. But the two days were
most of n\*: without them it rises about a level at every rate, and the leaves it rests on at depths 9 and 10 fall from
24 and 70 to 1 and 4.**

| n\* over the second half | k = 1 | 2 | 3 | 5 | 10 | 20 | 30 | slope a tenth | leaves at 9, 10, 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Boulder, with the storm (run 10) | 9.592 | 9.310 | 9.145 | 8.952 | 8.733 | 8.515 | 8.388 | 0.806 | 24, 70, 222 |
| Boulder, without it | 10.459 | 10.286 | 10.185 | 10.057 | 9.833 | 9.583 | 9.437 | 0.695 | 1, 4, 55 |
| Fredericksburg, with (run 10) | 10.298 | 10.090 | 9.962 | 9.783 | 9.540 | 9.297 | 9.155 | 0.782 | 3, 13, 90 |
| Fredericksburg, without 10 October | 10.426 | 10.242 | 10.134 | 9.998 | 9.790 | 9.582 | 9.460 | 0.657 | 1, 7, 75 |

The measure floors a count of leaves at 1, as runs 10 and 11 did, so a 1 in the table may be none.

- **N1 held.** Boulder's n\* without the storm steps 0.695, below 0.806.
- **N2 held.** The centre cycle without the storm, 0.763, is 0.068 above it, within 0.15.

**Seen after, not predicted.**
- *n\* rests on a few events.* At the depths that set it at these rates, Boulder's leaves over 95 days are 24 at 9 and 70
  at 10 with the storm, and 1 and 4 without. Two days carry nearly all of them. Fredericksburg's one day carries 2 of 3
  at 9 and 6 of 13 at 10. Where n\* falls between 9 and 10 it is set by one to a few dozen leaves, and a day or two
  moves it by a level.
- *The cycle's level against it.* Without the storm, Boulder's centre cycle sits 0.30 to 0.57 below n\* at every rate,
  not 0.6 to 1.1 above, as against n\* with the storm (run 12). Fredericksburg's sits 0.20 to 0.70 below its n\* without
  its day. So "above n\*" in runs 11 and 12 was n\* lowered by the storms' leaves.
- *Fredericksburg's step.* Its centre cycle without its day steps 0.970, against n\*'s 0.657 without it, 0.31 above. With
  the day in, 0.891 against 0.782, 0.11 above. Its cycle's two figures differ by the path's noise (run 12).

**What it shows.** Like with like, Boulder's cycle steps about as n\* does, 0.76 against 0.70. But n\* at these depths
is a thin measure: its leaves at 9 and 10 come in a few events, and a storm of two days decides it. So a step set against
n\* says little more than the leaves at those depths over the span, and should be given with their count.

**What it bears on, for Tom.** §4 gives Fredericksburg's centre step as "near what its times in a slot give (0.78)",
which rests on 3 leaves at 9 and 13 at 10. Nothing in the paper compares Boulder's 0.76 with n\*. No change is offered
to the paper here; if one is wanted, the 0.78 could carry its leaf count.

**Left** (26 Dec 2026, Tom: "Leave the paper"): §4 keeps its 0.78 without a leaf count; the count stays in this record.
