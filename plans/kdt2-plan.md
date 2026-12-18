# KDT run 2: h and v in two more plays, a tide and the pole

*Plan, predictions, kills and bands written 18 December 2026, before any of the run's data are read (Claude; Tom: "yes,
plan KDT run 2"). The bands were sized by simulation before this plan was committed (R1668; `runs/kdt/bands2.py`,
`runs/kdt/bands2.txt`). Nothing above the "Runs" line is edited after a run. KDT run 1 is in `plans/kdt-plan.md`; this is
its run 2, under the same code, in a file of its own because nothing above that plan's Runs line may change.*

## The question

KDT run 1 read three relations sorted by KFM's kept form (`plans/kfm-plan.md`). Since then R1692 and R1693 say what it
found: only the tide was a relation space, its height and rate anchored and turned, so h and v itself; the caesium pair
was two buckets and the GPS place a shear, neither a relation space. Run 2 therefore reads only h and v, in two more
plays, each with nothing fitted where the turn fixes it:

- **A2, the tide again, wider:** six coasts, a year none of run 1's data touched, the crossing count banded in whole
  numbers (run 1's one tidal kill was a count rounded at a band's edge).
- **E, the pole:** the Chandler wobble, Earth's free nutation, read as the pole's two coordinates x and y. A vector's two
  components turned by a free motion: h and v (R1693), in stuff that is neither light nor a wave on water.

In both the prediction is the same: the share s of the two parts, sampled evenly in time, is the Cauchy at i, quartiles
−1, 0, +1, and arctan s / π + ½ uniform. It is a reproduction: an evenly turning phase giving the Cauchy for its tangent is
classical (the ratio of a sinusoid's quadratures; the arcsine of a sine's values), and so are the tide and the wobble. What
is tested is that h and v, wherever it is found turned, carries the turn's weight with no parameter, and that the bands,
sized from each record's own earlier years, hold it.

Caesium and GPS are not repeated: they are not relation spaces (R1692), so they say nothing of h and v.

## Probes made before this plan, declared

- **Calibration years, read in full:** NOAA CO-OPS hourly heights for 2024 at the six stations below and at four others
  fetched as candidates (9414290 San Francisco, dropped: 4,944 hours missing; 9410230 La Jolla, 9418767 North Spit,
  9419750 Crescent City, not used); IERS EOP 20 C04 fetched whole, its rows 1962-01-01 to 1989-12-31 read for the sense of
  turning and nothing else. No 2025 tide hour and no C04 row of 1990 or after has been read. Run 1's 2024 data at Boston
  and Newport were read by run 1, which is why 2024 is the calibration year here and 2025 the test.
- **Searched, not used:** for a spin's free precession (an NMR free-induction decay, the first candidate), the metadata of
  Zenodo records 15051181 (an Earth-field NMR paper, a PDF only) and 8379543 (water-suppressed spectroscopy, many lines),
  BMRB's time-domain index, and the RRSG MRI phantom (`rrsg.zip`, an image's k-space, not a single line). No public
  single-line raw FID was found; the pole replaced it.

sha256 of every calibration file: `runs/kdt/bands2-sha256.txt`.

## A2. The tide, 2025, six coasts

**Relation.** As run 1: the sea level's M2 part η and its rate η′/ω, ω the M2 frequency; the forcing turns energy between
the two quadratures, d/dt (η, η′/ω) = ω (η′/ω, −η), keeping η² + (η′/ω)². h and v as an oscillation's height and rate
(R1693).

**Data.** NOAA CO-OPS (api.tidesandcurrents.noaa.gov), product `hourly_height`, datum MSL, metric, GMT, 2025-01-01 00:00
to 2025-12-31 23:00 (8,760 hours). Public domain (US government). Stations, all with a strong M2:

| Station | Place | Coast |
| --- | --- | --- |
| 8443970 | Boston, MA | Atlantic, Gulf of Maine |
| 8452660 | Newport, RI | Atlantic, south New England |
| 8418150 | Portland, ME | Atlantic, Gulf of Maine |
| 8665530 | Charleston, SC | Atlantic, south-east |
| 9410660 | Los Angeles, CA | Pacific, mixed tide |
| 9447130 | Seattle, WA | Pacific, Puget Sound, mixed tide |

A station missing more than 1% of hours in 2025 is left out and reported, not replaced (no other station was banded); the
part is judged on the rest if at least four remain, and is void otherwise. Shorter gaps are filled by linear interpolation,
counted and reported. sha256 of each file as fetched recorded in the run.

**Method.** Exactly `tide_stats` in `runs/kdt/bands2.py`: mean removed; FFT; all bins outside |f − f_M2| ≤ 0.012 cycles a
day zeroed (f_M2 = 1.9322736 cpd); η back by inverse FFT, η′ by multiplying the kept bins by 2πif first; 720 hours (30
days) dropped at each end; s = η′/(ω η) at each of the 7,320 remaining hours. Run 1 used the same method.

**Predictions** (each station). Quartiles of s at −1, 0, +1 and arctan s / π + ½ uniform, nothing fitted. η crosses zero
twice a period, 2 f_M2 × 305 days = 1,178.7 times in the 7,320 hours. η is far from normal: excess kurtosis near −1.5, a
sine's (the turn, not normality).

**Bands** (R1668). Each station's band is from its own 2024: the in-band residual r, the spread left in η (2024, trimmed)
about the best constant sinusoid at f_M2, as a share of that sinusoid's spread. 2,000 years of 2025's length are then
simulated, each an M2 cosine of random phase plus band-limited Gaussian noise, the noise's gain set (two passes of 100
samples) so the simulated years' own r has the data's median; each statistic's band is the 0.05% to 99.95% range over the
2,000. Seed 20261218.

| Station | 2024 r | q25 | median | q75 | KS ≤ | crossings | excess kurtosis |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8443970 | 0.0537 | −1.0075 to −0.9898 | −0.0042 to +0.0044 | +0.9909 to +1.0075 | 0.0022 | 1,178 to 1,179 | −1.4969 to −1.4843 |
| 8452660 | 0.0534 | −1.0079 to −0.9909 | −0.0043 to +0.0038 | +0.9907 to +1.0077 | 0.0021 | 1,178 to 1,179 | −1.4971 to −1.4847 |
| 8418150 | 0.0536 | −1.0079 to −0.9910 | −0.0041 to +0.0038 | +0.9903 to +1.0077 | 0.0022 | 1,178 to 1,179 | −1.4968 to −1.4834 |
| 8665530 | 0.0628 | −1.0080 to −0.9910 | −0.0044 to +0.0039 | +0.9908 to +1.0079 | 0.0022 | 1,178 to 1,179 | −1.4981 to −1.4783 |
| 9410660 | 0.0536 | −1.0078 to −0.9891 | −0.0037 to +0.0042 | +0.9909 to +1.0079 | 0.0021 | 1,178 to 1,179 | −1.4970 to −1.4840 |
| 9447130 | 0.0539 | −1.0080 to −0.9899 | −0.0040 to +0.0038 | +0.9915 to +1.0075 | 0.0020 | 1,178 to 1,179 | −1.4968 to −1.4829 |

The crossing count is a whole number and its band is in whole numbers, both ends included.

**A floor, noted before the run.** A pure cosine with no noise, put through the band and trimmed, already has r = 0.0636:
the band's own edge ringing. The simulated years' r therefore cannot fall below about 0.064, and sits at 0.068 to 0.073,
while the 2024 data's r is 0.053 to 0.063. The data have less in-band disturbance than the method's own floor gives a
simulated year, so the simulations are, if anything, noisier than the data, and the bands no narrower than the data
warrant. Said here so a kill cannot be put down to it afterwards.

**Kill.** Any statistic outside its band at any station judged. If only KS or the kurtosis fail while the quartiles and the
count hold, it is recorded as killed all the same; the reading says which.

## E. The pole, 1990–2015: the Chandler wobble

**Relation.** The pole's place on the crust, x and y (IERS: x toward Greenwich, y toward 90° W). For a rigid body nearly
symmetric about its axis of figure, the free motion turns the axis about the figure's in one sense at a steady rate, the
Chandler period (433 days for the elastic, oceaned Earth); d/dt (x, y) is a turn of (x, y), and the kept form is
x² + y² (KFM's definite class). h and v as a vector's two components (R1693), the play the Earth's rotation.

**Data.** IERS Earth Orientation Centre (Paris Observatory), EOP 20 C04, daily, 1962 to now
(https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now; free to use with the IERS cited; sha256 ac02cdf6…be543, in full
in `runs/kdt/bands2-sha256.txt`). Columns 5 and 6, x and y in arcseconds. Test span 1990-01-01 to 2015-12-31, 9,496 days,
no gaps in the series. The span ends in 2015 by choice: the wobble's amplitude is reported to have fallen steeply in recent
years, and that question is not this test's.

**Method.** Exactly `polar_stats` in `runs/kdt/bands2.py`: each of x and y has its mean removed and is kept only in
0.803 to 0.883 cycles a year (the Chandler band; the annual wobble at 1 cpy and the long drift are outside), by zeroing FFT
bins; 365 days dropped at each end; s = y/x at each of the 8,766 remaining days, about 20.2 turns.

**Calibration.** From 1962–1989 only the sense of turning: the band's energy in x + iy at negative frequency exceeds that at
positive, so the wobble turns with sense −1 in these coordinates. Nothing else is taken.

**Predictions.** A circle turned in one sense: quartiles of s at −1, 0, +1, arctan s / π + ½ uniform, nothing fitted.
x crosses zero twice a turn, about 40 times in the span.

**The named alternative.** Earth is slightly triaxial and its oceans and mantle respond unevenly, so the free wobble is
expected slightly elliptical: x and y of unequal amplitude, b/a ≠ 1, which makes s a Cauchy of scale b/a, quartiles at
∓b/a. A retrograde part in the band does the same. The bands below are wide enough to pass an ellipticity of a few percent;
a quartile outside them reads as an ellipticity beyond that, and the run would report b/a from the quartiles.

**Bands** (R1668). 2,000 spans of 9,496 days simulated: complex Gaussian noise in the band's frequencies of sense −1 only,
inverse FFT, x and y its two parts, through `polar_stats`. That is a circle in one sense whose radius and pace wander as a
narrow band's do, and no ellipse. Each band the 0.05% to 99.95% range. Seed as above.

| Statistic | Band |
| --- | --- |
| first quartile of s | −1.0714 to −0.9475 |
| median of s | −0.0432 to +0.0364 |
| third quartile of s | +0.9478 to +1.0671 |
| KS distance of arctan s / π + ½ from uniform | ≤ 0.0170 |
| zero crossings of x | 38 to 41 |

**Kill.** Any statistic outside its band.

## What would count

- Both parts pass: h and v turned carries the Cauchy at i with nothing fitted on six coasts in a year not read before, and in
  the Earth's own pole; a reproduction, as above.
- The tide fails at some coasts and not others: the reading says what differs there (a mixed tide, a river, a gap).
- The pole fails at the quartiles: the free wobble's ellipse is large enough to show in 20 turns, and its b/a is read from
  the data; the turn's weight is then the Cauchy of that scale, the drawing at V = H (R215) not met by this stuff's two
  parts. Recorded as killed.
- A kill is recorded as killed; a fix is a new run with its own prediction (R1668, the lab guide).

## Runs

**Run 2** (18 Dec 2026; Tom: "run KDT run 2"; `runs/kdt/kdt2.py`, output `runs/kdt/run2.txt`; data sha256 in
`runs/kdt/run2-sha256.txt`, the files kept out of the repository). Run exactly as planned, the methods `bands2.py`'s copied
unchanged. A first call stopped at a wrong data path before any statistic was computed. **Neither part is killed.**

- **A2, the tide: not killed.** All six stations judged, none missing an hour in 2025. Every statistic is inside its band
  at every station, with nothing fitted. Quartiles of s = η′/(ωη): Boston −0.9997, +0.0001, +0.9989; Newport −0.9991,
  −0.0002, +0.9994; Portland −0.9972, +0.0008, +1.0009; Charleston −1.0017, −0.0014, +0.9965; Los Angeles −1.0028,
  −0.0001, +0.9999; Seattle −0.9998, −0.0004, +0.9981. KS 0.0008 to 0.0015; crossings 1,178 or 1,179; excess kurtosis
  −1.4918 to −1.4941. The M2 band holds 0.44 (Seattle) to 0.91 (Portland) of each year's variance: the share is the
  Cauchy at i on the Pacific's mixed tides as on the Atlantic's semidiurnal ones.
- **E, the pole: not killed.** 9,496 days, no gaps. Quartiles of s = y/x −0.9560, +0.0167, +0.9996; KS 0.0091; 41
  crossings of x, the band's upper end. The band's r.m.s. is 96.7 mas in x and 95.4 mas in y, a ratio of 0.987: the
  wobble is a circle to about 1% over these 20 turns, so the triaxial ellipse named as the alternative is not seen at this
  size (a reading, not a kill condition).

**Where it stands.** h and v turned, read in two more plays, carries the Cauchy at i with nothing fitted: an oscillation's
height and rate on six coasts in a year not read before (quartiles within 0.003 of ∓1 and 0.002 of 0), and the Earth's
pole's two coordinates in its free wobble (within 0.05 of ∓1 and 0.02 of 0, in bands sized for 20 turns). A reproduction
throughout: an evenly turning phase giving the Cauchy for its tangent is classical, and the tide and the wobble are known.
What it adds is the sorting R1692 and R1693 asked for: where two parts are anchored and turned, the turn's weight is
there, with no parameter, in stuff other than light and ground motion.
