# BKT: buckets, and one turn seen twice

*Plan, predictions, kills and bands written 18 December 2026, before any test data are read (Claude; Tom: "yes, plan the
buckets test"). The bands were sized by simulation before this plan was committed (R1668; `runs/bkt/bands.py`,
`runs/bkt/bands.txt`). Nothing above the "Runs" line is edited after a run.*

## The question

KDT read h and v turned and found the Cauchy at i with nothing fitted (`plans/kdt2-plan.md`). That is only half a test
of the sort. If the Cauchy turned up in any ratio of two measured things, finding it in h and v would show nothing. R1692
says what should not carry it: buckets, two things each had alone, with nothing turning one into the other. Their ratio's
law is then set by each bucket's own law, not by a turn. So "find the z" is put where it should fail, with the failing
law written first.

The same tide gauges give both kinds of pair, read by the same method as KDT run 2. Only the anchoring differs:

- **B1, buckets.** Two tidal constituents at one station: M2 (the principal lunar, twice a day) and K1 (the lunisolar,
  once a day). Each is its own oscillation, its height and rate h and v. But the M2 height and the K1 height are two
  things: nothing turns one into the other, and their phases run at incommensurate rates. Their ratio is predicted
  **not** to be the turn's Cauchy, but the ratio of two independent sines, a law fixed exactly with nothing fitted.
- **B2, one turn seen twice.** M2 at two stations far apart. That looks like LIGO's case: two instruments, each had alone.
  But both are driven by one phase, the Moon's forcing, each seeing it with its own amplitude and lag. Under R1693 they
  are two components of one turned vector, in a skewed basis, so h and v. Their ratio is predicted to be the Cauchy, at a
  point z named in advance from the 2024 harmonic constants.

So the test is whether the anchoring, not the instrument count, says which law comes out. B1 is the pass predicted to
fail ("find the z" predicted absent); B2 is a fourth pass on h and v, where an instrument count would have said buckets.

Each part is a reproduction in its pieces: the ratio of two independent arcsine laws, and a Möbius map carrying a
Cauchy to a Cauchy, are classical. What is tested is the sorting.

## Probes made before this plan, declared

- The 2024 hourly heights at 8443970 (Boston), 8665530 (Charleston), 9410660 (Los Angeles) and 9447130 (Seattle) were read
  for KDT run 2 and are read again here, as calibration only. From them: each constituent's in-band residual r, and for B2
  each station's 2024 M2 amplitude and phase.
- The 2025 data at these stations were read by KDT run 2 for M2's own share only, which is why 2023 is the test year.
- KDT run 1 fetched Boston's 1–2 January 2023 (2 days) to check the archive answered, its content not printed.
- No ratio between constituents or between stations has been computed on any year.

## Data

NOAA CO-OPS (api.tidesandcurrents.noaa.gov), product `hourly_height`, datum MSL, metric, GMT, application=research,
2023-01-01 00:00 to 2023-12-31 23:00 (8,760 hours). Public domain (US government). Stations 8443970, 8665530, 9410660,
9447130. A station missing more than 1% of 2023's hours is left out and reported; a part whose stations are left out is
void. Shorter gaps are filled by linear interpolation, counted and reported. sha256 of each file recorded in the run.

## Method

Mean removed; each constituent kept by zeroing FFT bins outside its band; 720 hours dropped at each end (7,320 hours
left).

- M2: |f − 1.9322736 cpd| ≤ 0.012 cpd, as in KDT run 2.
- K1: |f − 1.0027379 cpd| ≤ 0.004 cpd. P1 (0.9972621 cpd, 0.0055 away) is outside; S1 (1 cpd, 0.0027 away) is inside, and
  is part of the band's noise as the 2024 r measures it.

## B1. Buckets: K1 over M2 at one station

**Stations.** Seattle (9447130) and Los Angeles (9410660), mixed tides with a strong K1.

**Prediction.** s = η_K1/η_M2. Over the year the two phases α and β fill their torus evenly and independently, so |s| is
the amplitude ratio times |cos α / cos β|. Normalised by its median, |s| has the law of |cos α / cos β| for α and β
independent and even: quartiles 0.5906 and 1.6946 (median 1 by the exchange s ↔ 1/s; Monte Carlo to 4·10⁶ pairs in
`runs/bkt/bands.py`). The turn's law would give tan(π/8) = 0.4142 and tan(3π/8) = 2.4142. Nothing fitted: the median
removes the amplitude ratio, the one free number.

**Bands** (R1668: 2,000 simulated years, two independent lines of random phase at M2 and K1, each with band-limited noise
at its own 2024 r, through the same method; the 0.05% to 99.95% range).

| Station | 2024 r, M2 and K1 | q25/median of ∣s∣ | q75/median of ∣s∣ | KS against the buckets' law | KS against the turn's |
| --- | --- | --- | --- | --- | --- |
| 9447130 | 0.0539, 0.0264 | 0.5827 to 0.5970 | 1.6485 to 1.7394 | ≤ 0.0125 | 0.0889 to 0.0977 |
| 9410660 | 0.0536, 0.0248 | 0.5827 to 0.5976 | 1.6442 to 1.7470 | ≤ 0.0125 | 0.0889 to 0.0982 |

The KS distances are of |s|/median|s|, against the buckets' law (its Monte Carlo CDF) and against the turn's
(2/π arctan u).

**Kill.** Any statistic outside its band at either station. A KS against the turn below its band, or quartiles moved
toward 0.4142 and 2.4142, would mean the turn's law shows where buckets were predicted, which is the failure this part is
for.

## B2. One turn seen twice: M2 at two stations

**Pairs.** Seattle over Boston (9447130 / 8443970: two oceans, a continent apart) and Charleston over Boston
(8665530 / 8443970: one coast, 1,300 km apart).

**Prediction.** If η_A = a cos θ and η_B = b cos(θ − φ), with θ the M2 phase at A turning evenly, then
s = η_B/η_A = (b/a)(cos φ + sin φ tan θ). tan θ is the Cauchy at i, and the map is a Möbius map, so s is the Cauchy at
z = (b/a)e^{iφ}: median Re z, half the interquartile range |Im z|. a, b and the lag φ are fitted on 2024 (the best
constant sinusoid at f_M2 to each station's band-passed, trimmed year) and carried to 2023 unchanged:

| Pair | 2024 amplitudes | lag φ | predicted z |
| --- | --- | --- | --- |
| Seattle over Boston | 1.3383 and 1.0308 m | 261.35° | −0.1158 − 0.7614i |
| Charleston over Boston | 1.3383 and 0.7462 m | 260.26° | −0.0943 − 0.5496i |

The named alternative is LIGO's reading: two instruments as two buckets. Their ratio would then have B1's law, its
quartiles not at Re z ± |Im z|, and a KS against the Cauchy at z near B1's 0.09.

**Bands** (R1668: 2,000 simulations, each fitting z on a simulated 2024 and testing on a simulated 2023, so the
calibration's own error is carried; each station's line with band-limited noise at its own 2024 r, the two stations'
noise independent).

| Pair | median − Re z | half IQR − ∣Im z∣ | KS of arctan((s − Re z)/∣Im z∣)/π + ½ |
| --- | --- | --- | --- |
| Seattle over Boston | −0.0651 to +0.0726 | −0.0639 to +0.0620 | ≤ 0.0315 |
| Charleston over Boston | −0.0468 to +0.0476 | −0.0550 to +0.0497 | ≤ 0.0304 |

The bands are wider than KDT's because the ratio divides by η_A near its zeros, where both stations' in-band noise is
magnified. Physical changes in the harmonic constants from 2023 to 2024 (dredging, a changed gauge) are not in the
model; if they moved z, this part is killed and the reading says so.

**Kill.** Any statistic outside its band for either pair.

## What would count

- **B1 passes and B2 passes:** the law follows the anchoring. Two things each turned alone give the ratio of independent
  sines, not the Cauchy; one turn seen by two instruments gives the Cauchy at a z named a year ahead. "Find the z" then
  fails where it was predicted to fail and passes where an instrument count would have said buckets.
- **B1 shows the turn's law:** the Cauchy turns up in a ratio of buckets with non-normal marginals, and finding it in h
  and v says less than the series has claimed.
- **B2 fails at the quartiles:** the stations' ratio is not one turn's, or the constants moved; the reading says which.
- A kill is recorded as killed; a fix is a new run with its own prediction.

## Runs

**Run 1** (18 Dec 2026; Tom: "run BKT"; `runs/bkt/bkt.py`, output `runs/bkt/run1.txt`; data sha256 in
`runs/bkt/run1-sha256.txt`, the files kept out of the repository). Run exactly as planned. No station missed an hour of
2023. **Neither part is killed.**

- **B1, buckets: not killed.** K1 over M2 is the ratio of two independent sines, not the turn's Cauchy. Seattle (M2 1.040
  m, K1 0.921 m): |s|/median quartiles 0.5915 and 1.6907, KS 0.0062 against the buckets' law and 0.0911 against the
  turn's. Los Angeles (0.501, 0.375 m): 0.5906 and 1.7130, KS 0.0047 and 0.0911. The buckets' law is 0.5906 and 1.6946;
  the turn's would be 0.4142 and 2.4142. The Cauchy is absent where buckets were predicted.
- **B2, one turn seen twice: not killed.** The ratio of M2 at two stations is the Cauchy at the z named from 2024.
  Seattle over Boston: predicted z −0.1158 − 0.7614i; 2023's median −0.1229 and half interquartile range 0.7669 (off by
  −0.0071 and +0.0054), KS against the Cauchy at z 0.0042. Charleston over Boston: predicted −0.0943 − 0.5496i; median
  −0.0955, half IQR 0.5528 (−0.0013, +0.0032), KS 0.0024. Readings, not kill conditions: z fitted on 2023 itself is
  −0.1214 − 0.7664i and −0.0952 − 0.5529i, the harmonic constants moved by under 1% in a year; and the ratio about its
  median, against B1's law, is 0.0906 and 0.0903 away, as far as B1's is from the turn's.

**Where it stands.** On the same gauges and the same method the law follows the anchoring. Two constituents at one
station, each its own oscillation and nothing turning one into the other, give the ratio of independent sines to within
0.0062 in KS, and the Cauchy is not there (0.091). The same constituent at two stations a continent apart, two
instruments each had alone, gives the Cauchy at a z named a year earlier, to within 0.007, because one phase drives both.
So "find the z" fails where it was predicted to fail and passes where an instrument count would have said buckets: what
decides is what turns what, not how many instruments read it. A reproduction in its pieces: the ratio of independent
arcsine laws and a Möbius map carrying a Cauchy to a Cauchy are classical, and so are tidal harmonic constants.
