# KDT: the kept form on measured data, one relation of each class

*Plan, predictions, kills and bands written 18 December 2026, before any data are read (Claude; Tom: "yes, plan the data
test", after KFM's "apply cautchy to relations other than geometry"). The bands were sized by simulation before this plan
was committed (R1668; `runs/kdt/bands.py`, `runs/kdt/bands.txt`). Nothing above the "Runs" line is edited after a run.*

## The question

KFM (`plans/kfm-plan.md`) found, in exact mathematics, that a relation whose two parts are recombined continuously keeps
one quadratic form Q, and its share s = b/a, sampled evenly in time, carries the weight 1/|Q(1, s)|: the Cauchy where Q is
definite (the parts turn into each other), an even law where Q is a square (one thing kept), a law flat in a logarithm
where Q is two lines (the parts pull apart). The rule predicts a law from a relation's equations alone. KDT puts that on
measured data: one relation outside geometry from each class, its class read from its physics **before** the data, its law
and the numbers that go with it written here, and the other two classes' signatures predicted absent.

This is a reproduction throughout: the tide's phase turning evenly, radioactive decay, a plate moving steadily are each
classical. What is tested is the sorting: that the class read from the equations names the law the data carry, with no
fitted parameter where the class fixes one.

## Probes made before this plan, declared

To check that the archives answer, three requests were made and their content not printed or read: NOAA CO-OPS hourly
heights at Boston for 1–2 January **2023** (2 days; 2024 is used below, so those hours are not in the test); JPL Horizons
vectors for Voyager 1 for 1–3 January 2000 (not used); PANGAEA's metadata for dataset 928594 (title, parameters, date
range, licence, abstract; no values). The NGL station files were asked for their size only.

## A. Definite: a tide's height and its rate

**Relation.** The sea level's M2 part η and its rate η′/ω (ω the M2 frequency): a forced oscillation in which energy
turns between the two quadratures; the recombination d/dt (η, η′/ω) = ω (η′/ω, −η) keeps η² + (η′/ω)². Class: definite.

**Data.** NOAA CO-OPS (api.tidesandcurrents.noaa.gov), product `hourly_height`, datum MSL, metric, GMT, 2024-01-01 to
2024-12-31 (8,784 hours), stations 8443970 (Boston, MA) and 8452660 (Newport, RI), both semidiurnal. Public domain (US
government). If a station misses more than 1% of hours, it is replaced by 8418150 (Portland, ME); shorter gaps are filled by
linear interpolation, counted and reported. sha256 of each file as fetched recorded in the run.

**Method.** Mean removed; FFT; all bins outside |f − f_M2| ≤ 0.012 cycles per day zeroed (f_M2 = 1.9322736 cpd; N2, S2,
ν2 and λ2 lie outside); η back by inverse FFT, η′ by multiplying the kept bins by 2πif first; 30 days dropped at each end;
s = η′/(ω η) at every remaining hour (7,344 per station).

**Predictions** (each station). The share is the Cauchy at z = i, no parameter fitted: quartiles −1, 0, +1; arctan s / π + ½
uniform. The class's other signature: s passes through the horizon twice a period, so η's zero crossings come at
2 f_M2 = 3.8645 a day. And it is the turn, not normality: η is far from normal, its excess kurtosis near −1.5 (a sine's).

**Bands** (R1668: 1,000 simulated years of the stated model, an M2 cosine with a 3% annual modulation and band-limited noise
of 0.20 of the M2 r.m.s. inside the band, through the same method; 99.9% ranges; the model with 0.05 noise is narrower):

| Statistic | Band | Killed outside |
| --- | --- | --- |
| first quartile of s | −1.0111 to −0.9864 | yes |
| median of s | −0.0076 to +0.0070 | yes |
| third quartile of s | +0.9895 to +1.0112 | yes |
| KS distance of arctan s / π + ½ from uniform | ≤ 0.0037 | yes |
| zero crossings of η a day | 3.8627 to 3.8660 | yes |
| excess kurtosis of η | −1.4985 to −1.2485 | yes |

**Kill.** Any statistic outside its band at either station. If only the noise-dependent statistics (kurtosis, KS) fail while
the quartiles hold, the model's 0.20 in-band noise was too small: recorded as killed all the same, the fix a new run.

## B. Two lines: the activities of Cs-134 and Cs-137

**Relation.** The two activities in a sample, each decaying at its own rate: d/dt (A137, A134) = diag(−λ137, −λ134)(A137,
A134). The trace (their common decay) moves no share; the rest keeps A137·A134 (KFM P1, P8). Class: two lines, the share
s = A134/A137 flat in ln s, ln s falling at λ134 − λ137 with nothing fitted but where it starts.

**Data.** PANGAEA 928594 (Evrard et al., "Radioactive dose rates and fallout radionuclide activities in sediment deposits
along rivers draining the main Fukushima radioactive pollution plume, Japan", 2021; CC-BY-4.0): sediment deposits sampled
2011-11-17 to 2020-10-31, HPGe gamma spectrometry, activities **decay-corrected to the sampling date** (the abstract),
uncertainties about 5–10% at 95%. The source is Fukushima Daiichi's release of March 2011.

**Selection, fixed now.** Every sample with both activities reported and positive and Cs-137 ≥ 1,000 Bq/kg (so the
pre-2011 fallout Cs-137 in the region's soils, tens of Bq/kg, is under a few per cent of the sample's and cannot drift the
ratio). t in years from 2011-03-11 to the sampling date. The same test on every sample with both activities positive is
reported, not counted.

**Predictions.** Half-lives 2.0652 y (Cs-134) and 30.08 y (Cs-137) (ENSDF): ln(A134/A137) = ln R₀ − 0.31259 t.
- The least-squares slope of ln s on t is −0.31259 within the band for the sample's size.
- R₀ = e^intercept between 0.85 and 1.10 (the release's ratio, about 0.9 to 1.0 in the literature; wider to allow a
  campaign's bias).
- The even law's signature is absent: a straight line fitted to s itself (not ln s) leaves residuals positive on average
  in the first and last fifths of dates and negative in the middle fifth (the U of an exponential).

**Bands** (2,000 simulated samples for each size: 40% of dates in the first 13 months, the rest even to 2020-10-31, the
scatter in ln s 0.10, wider than the stated uncertainties; 99.9% ranges). The band used is that of the largest listed size
not above the selection's count:

| Samples | Slope band (per year) | U left by a line in s |
| --- | --- | --- |
| 50 | −0.3291 to −0.2957 | in all 2,000 |
| 100 | −0.3242 to −0.3019 | in all |
| 200 | −0.3197 to −0.3041 | in all |
| 400 | −0.3181 to −0.3067 | in all |
| 800 | −0.3169 to −0.3083 | in all |

**Kill.** Slope outside its band, R₀ outside 0.85 to 1.10, or the U absent. Fewer than 50 samples selected: not run, the
selection widened in a new plan.

## C. A square: a GPS station's place

**Relation.** A point moving at a steady velocity, (v, x): v kept, x gaining v each year (a free particle; KFM P8). Class:
a square, Q = v², the share x/v flat in time: the place even in time, its line straight, no curve.

**Data.** Nevada Geodetic Laboratory daily solutions, IGS20 frame, `tenv3` files (geodesy.unr.edu), stations ALGO
(Algonquin Park, Ontario, North American plate interior) and TIDB (Tidbinbilla, Australia, Australian plate), east and
north, 2015.0 to 2025.0. NGL's own steps file (equipment and earthquake steps) fixes the offsets estimated; a station with
an earthquake step in the window is replaced by BRAZ (Brasília).

**Method.** Least squares on each component: offset, velocity, a quadratic term, annual and semiannual terms, and an offset
at each listed step. The acceleration is twice the quadratic coefficient.

**Predictions.** Each component's acceleration is within the band; the residual r.m.s. is within the band. The two-lines
signature (an exponential approach, a curve) is absent by the same number.

**Bands** (2,000 simulated decades, daily: a 15 mm/yr line, a 2 mm annual term, white noise 1.5 mm and flicker noise of
about 3 mm/yr^¼, typical horizontal values (Williams et al. 2004); 99.9% ranges): acceleration −0.466 to +0.419 mm/yr²;
residual r.m.s. ≤ 3.10 mm.

**Kill.** Any component's acceleration or residual r.m.s. outside its band. This part is a control: the square is the
plain class, and a straight line in time is what geodesy assumes; it is here so that each class is met once.

## What would count

All three pass: the class read from each relation's equations named its law on data, the Cauchy where the parts turn
into each other, a logarithm where they pull apart, an even place where one is kept. A kill in A is the one that would
matter most: the tide's share, with nothing fitted, would not be the Cauchy at i. Reproductions in every part (the tide's
even phase, Rutherford and Soddy's decay, plate motion); the sorting is the series' (KFM). Nothing here claims a new
result (R1598).

## Runs
