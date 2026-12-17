# CRS: the cosmic-ray energy spectrum, its steepness read by one bit an event

Tom, 17 December 2026: "plan and run the spectrum test", after AUG run 1. The same file as AUG.

## The question

Above a few EeV the cosmic-ray flux falls as a power law, J ∝ E^−γ, broken at the ankle and again higher up. The Pierre
Auger Collaboration (Phys. Rev. D 102 (2020) 062005; PRL 125 (2020) 121106) gives, with the counts unfolded for the
energy resolution: γ₁ = 3.29 ± 0.02 below the ankle at 5.0 EeV, γ₂ = 2.51 ± 0.03 between 5.0 and 13 EeV, γ₃ = 3.05 ±
0.05 between 13 and 46 EeV, γ₄ = 5.1 ± 0.3 above.

In a window [E₁, E₂) with a power law, t = ln(E/E₁) is exponential with rate α = γ − 1, cut at L = ln(E₂/E₁): a Pareto
in E, a law with a heavy tail. Two routes to α:

- **The DHV's: the maximum likelihood** (Hill 1975; truncated, Aban, Meerschaert and Panorska 2006). It sums ln E over
  the events (a mean, a transcendental call an event) and solves 1/α − L/(e^{αL} − 1) = mean(t).
- **The SHV's: one bit an event.** Is the event above the window's geometric middle √(E₁E₂)? A comparison of E with one
  number, no logarithm. The share above is p = 1/(1 + e^{αL/2}), so α = (2/L) ln((1 − p)/p): one logarithm, once, on the
  window's own count, where the share becomes a rate. The middle is the window's corner: the ratio E/E₁ against E₂/E,
  the exchange (R1648). Scale-free; no total, no mean.

Known before the run (worked out from the formulas, not the data): on a clean power law the likelihood is the
efficient route, and the bit pays. Its variance is 4/(N L² p(1 − p)) against the likelihood's 1/(N I), I = 1/α² −
L² e^{αL}/(e^{αL} − 1)². At Auger's indices the ratio, likelihood over bit, is 0.737 (3–5 EeV), 0.730 (5–13), 0.687
(13–46). So this test does not predict the bit doing better. It predicts the same steepness by the read's route at a
named price, and the breaks seen by bits alone. (Last message's hope, that the median wins on heavy tails, is about a
mean of E, which the likelihood does not take: it takes the mean of ln E, which settles. Said here before the run.)

## The data

As AUG: Auger Open Data release 3, `dataSummarySD1500.csv`, sha256
b5abfe82e8a280c1ce571e5d38c85ebc8393e2ba76054e4734e39ebe9d451e1b, CC BY-SA 4.0, DOI 10.5281/zenodo.4487612, outside the
repo. θ < 60°, each `id` once, `sd_energy` in EeV. Known before these predictions from AUG: 5,864 events between 4 and
8 EeV and 2,453 at 8 EeV and above. Nothing else of the energies has been computed.

## Route

- Windows: W1 = [3, 5), W2 = [5, 13), W3 = [13, 46) EeV, matching Auger's segments; the SD1500 array is fully
  efficient above 2.5 EeV at θ < 60°, so counts follow the flux with an exposure flat in energy.
- Per window: N, the likelihood's α and γ (a root by bisection), the bit's α and γ, 2,000 bootstrap resamples for each
  route's σ and for their difference, and the variance ratio.
- The breaks by bits: γ_bit in W1, W2, W3; differences with σ in quadrature (the windows share no event).
- Reported, not predicted: the bits' γ in octave windows from 3 to 96 EeV; W4 = [46, ∞) by the untruncated bit (the share
  above 92 EeV is 2^−α; reported only, too few events); a single power law fitted over 3–46 EeV by both routes, the break
  ignored, to show what each route makes of a law that is not one.
- Simplifications, named: no unfolding of the energy resolution (about 10 to 16 % here, which steepens or flattens raw
  counts near a break by a few hundredths in γ); the energy scale's 14 % systematic moves the breaks' places, not the
  indices.

## Predictions (written 17 December 2026, before any index or window count was computed)

- **C1 (two routes, one answer).** In each of W1, W2, W3 the bit's γ lies within 2 bootstrap σ of the difference from
  the likelihood's.
- **C2 (the bit's price).** In each window the bootstrap variance ratio, likelihood over bit, lies within 0.10 of the
  formula's value at the likelihood's α (0.10 is about three times the ratio's own error from 2,000 resamples,
  0.73·√(4/2000) ≈ 0.033).
- **C3 (Auger's indices).** In each window the likelihood's γ lies within 3σ + 0.15 of Auger's (3.29, 2.51, 3.05), σ
  its bootstrap σ, 0.15 the named allowance for no unfolding.
- **C4 (the breaks by bits).** γ_bit(W2) is below γ_bit(W1) and below γ_bit(W3), each by more than 2σ of the
  difference: the ankle and the second break, found by one comparison an event.

## Kills

- **KC1:** a window's difference beyond 2σ. **KC2:** a ratio more than 0.10 from the formula. **KC3:** a window's γ
  outside its band. **KC4:** either break not seen by bits at 2σ.

## Runs

### Run 1 (17 December 2026): none killed; the same steepness by one comparison an event, both breaks seen by bits

`runs/crs/crs.py`, output `runs/crs/run1.txt`. 22,727 events at θ < 60°, 14,572 at 3 EeV and above.

| window (EeV) | N | likelihood γ | bits γ | difference (σ of it) | variance ratio (formula) | Auger γ |
| --- | --- | --- | --- | --- | --- | --- |
| [3, 5) | 9,046 | 3.204 ± 0.075 | 3.162 ± 0.085 | −0.042 (0.97) | 0.779 (0.738) | 3.29 ± 0.02 |
| [5, 13) | 4,564 | 2.586 ± 0.057 | 2.585 ± 0.066 | −0.001 (0.04) | 0.756 (0.728) | 2.51 ± 0.03 |
| [13, 46) | 922 | 3.153 ± 0.102 | 3.093 ± 0.123 | −0.060 (0.83) | 0.687 (0.681) | 3.05 ± 0.05 |

- **C1 holds** in all three windows: the bit's γ within 1σ of the likelihood's.
- **C2 holds**: the variance ratios lie 0.006 to 0.041 from the formula's. The bit pays what was worked out beforehand,
  about a quarter to a third of the information, as predicted; it is not the better route on a clean power law.
- **C3 holds**, with room: the likelihood's γ is 0.086, 0.076 and 0.103 from Auger's, about one of its own σ, inside
  bands of 0.32 to 0.46 (most of them the named 0.15 for no unfolding, which was not needed at this precision).
- **C4 holds**: by bits alone the index falls at the ankle by 0.58 (5.4σ) and rises past 13 EeV by 0.51 (3.7σ). Both
  breaks of the spectrum, from one comparison an event with the window's geometric middle and one logarithm a window.

Reported: the octaves give the same picture (3.12, 2.54, 3.24, 3.10 by bits, the likelihood within 0.2 each), and the
octave above 48 EeV, 26 events, steepens to about 5.9 by bits and 5.4 by the likelihood, the suppression (γ₄ = 5.1 ±
0.3); its bootstrap σ failed where resamples held no event in the upper half. Above 46 EeV the untruncated bit gives
3.51 and Hill 4.43 on 40 events: a law that is not a power law (the suppression bends inside the window) gives each
route its own number, and neither is a γ. One law forced over 3 to 46 EeV likewise: 2.860 by the likelihood, 2.790 by
bits.

What the run shows: the steepness of a power law, a scale-free quantity, read by the read's own question, which side
of the window's corner (√(E₁E₂), where E/E₁ and E₂/E exchange) each event falls, with no logarithm per event and no
mean, gives the likelihood's number within noise and finds both breaks, at a price in variance fixed beforehand from the
formulas. A reproduction (Auger 2020; Hill 1975; Aban, Meerschaert and Panorska 2006; the quantile estimator of a
Pareto's index is classical). The hope said before the plan, that the read wins on heavy tails, does not apply here: the
likelihood takes the mean of ln E, which settles. No new rule.

### Run 2: from one bit to K slots (predictions written 17 December 2026, before the script)

Tom, 17 December 2026: "plan and run the K-slot test". Run 1 read each event by one bit (K = 2) and paid about a
quarter to a third of the information. R1662 says K trades between the geometries: small K near K geometry, large K
toward N. Here the same events in the same three windows are read in K slots equal in the ratio, edges
E₁ (E₂/E₁)^{j/K}: an event's slot is found by comparisons with the edges (log₂ K of them by halving, a word of log₂ K
reads, R1664), no logarithm per event. α is then fitted to the K counts (the grouped likelihood, one root a window; at
K = 2 it is run 1's closed form).

Worked out before the run, from the formulas alone: the grouped Fisher information over the full one, at Auger's
indices,

| window | K = 2 | 4 | 8 | 16 | 64 |
| --- | --- | --- | --- | --- | --- |
| [3, 5) | 0.737 | 0.933 | 0.983 | 0.996 | 1.000 |
| [5, 13) | 0.730 | 0.931 | 0.983 | 0.996 | 1.000 |
| [13, 46) | 0.687 | 0.917 | 0.979 | 0.995 | 1.000 |

The shortfall falls about four times a doubling of K (1/K², Sheppard's grouping correction's order): one bit holds 0.7
of what the logarithms hold, two bits 0.93, three 0.98. The prediction is that measured events follow the curve.

- **K5 (one answer at every K).** For each window and each K in {2, 4, 8, 16, 64}, the grouped γ lies within 2
  bootstrap σ of its difference from the likelihood's γ.
- **K6 (the curve).** For each window and K, the bootstrap variance ratio (likelihood over grouped, 2,000 resamples, the
  same resamples for both) lies within 3 standard errors of the formula's value at the likelihood's α; the standard
  error from the resamples themselves, the ratio's spread over 20 batches of 100 divided by √20, with a floor of 0.01.
- **K7 (rising).** In each window the measured ratio rises from K = 2 to 4 and from 4 to 8.

Kills: **KK5** any difference beyond 2σ; **KK6** any ratio outside its band; **KK7** a fall from 2 to 4 or 4 to 8 in any
window. Reported, not predicted: the ratio per bit of the word (log₂ K), and slots of equal count (edges at the
likelihood's quantiles, fixed from the data, so not a prediction).

#### Run 2 results (17 December 2026): K5 and K7 hold; K6 killed in one cell of fifteen

`runs/crs/crs2.py`, output `runs/crs/run2.txt`; after the run `runs/crs/after2.py`, `after2.txt`.

Variance ratio, likelihood over K slots (measured / formula worked out first):

| window | K = 2 | 4 | 8 | 16 | 64 |
| --- | --- | --- | --- | --- | --- |
| [3, 5) | **0.779** / 0.738 | 0.958 / 0.934 | 0.992 / 0.983 | 0.997 / 0.996 | 1.000 / 1.000 |
| [5, 13) | 0.756 / 0.728 | 0.937 / 0.931 | 0.983 / 0.983 | 0.995 / 0.996 | 1.001 / 1.000 |
| [13, 46) | 0.687 / 0.681 | 0.906 / 0.915 | 0.976 / 0.978 | 0.996 / 0.995 | 1.000 / 1.000 |

- **K5 holds**: at every K and window the grouped γ is within 1.6σ of the likelihood's (most within 1σ); at K = 8 and
  above within 0.012 of it in γ.
- **K6 killed** in [3, 5) at K = 2: 0.779 against 0.738, 4.0 of its band's standard errors. The other fourteen cells
  hold, nine of them within 0.5 se.
- **K7 holds**: the ratio rises from K = 2 to 4 to 8 in every window.

After the run (`after2.py`): the window is a power law (χ² of 16 slots against the likelihood's law 11.1 on 14 degrees
of freedom), and the ratio on the sample itself by the delta method is 0.753. Ten fresh bootstraps of 2,000 give the
K = 2 ratio 0.723 to 0.778, mean 0.745, sd 0.016: the run's seed drew 0.779, 2.1 of that sd above the mean, and the
mean is within half an sd of the formula. The band's standard error, from 20 batches of 100 within the one bootstrap,
came out below its floor of 0.010, where the ratio's own spread is 0.016: the band was set too narrow, the fifth time a
band on a mean of draws has been set without the draws' real spread (GPD runs 1, 2, 5, 7). The kill stays. The curve
itself is followed: across the three windows and five K, the measured ratios trace 1 − c/K², the information of a word of
log₂ K reads climbing 0.69–0.78, 0.91–0.96, 0.98–0.99, 0.995–0.997, 1.000.

Reported: per bit of the word the ratio falls (0.78, 0.48, 0.33, 0.25, 0.17 in [3, 5)): the first bit holds most, each
further bit less, and three bits hold 98 % of what a logarithm an event holds. Slots of equal count (edges at the
likelihood's quantiles) carry slightly less here than slots equal in the ratio (K = 2: 0.700 to 0.721 against 0.728 to
0.738): for estimating a rate from a cut exponential the most informative cut is not the median.

What the run shows: R1662's trade-off between K and N geometry, on measured events, as a curve worked out before the
run: one comparison an event holds about three quarters of the information, a word of three comparisons 98 %, six
comparisons all of it, with no logarithm an event at any K. A reproduction (grouped estimation and its Fisher
information, Sheppard 1898, Fisher 1922; the quantile estimators of a Pareto index). No new rule; the band lesson is
recorded again.

### Run 3: the blind run on the SD750 array (predictions written 17 December 2026, before the file's events were read)

Tom, 17 December 2026: "plan and run the blind run on SD750". The routes of runs 1 and 2 frozen as they stand (one bit
an event above the window's geometric middle with γ = 1 + (2/L) ln((1 − p)/p); K slots equal in the ratio fitted by the
grouped likelihood; the truncated likelihood beside them) and taken unchanged to events none of them has seen, from
Auger's denser array, reaching down to 0.1 EeV, where the spectrum turns over at the second knee.

**The data.** `dataSummarySD750.csv`, Auger Open Data release 3 (as run 1: CC BY-SA 4.0, DOI 10.5281/zenodo.4487612),
https://opendata.auger.org/releases/3/summary/dataSummarySD750.csv, 14,061,795 bytes, 54,482 lines with the header,
sha256 47b12544c123cf75137d2f4d2f8010784b580095be470327109ebd001da7e3af, outside the repo. Only the header has been
read: the same columns as SD1500's, `sd_energy` taken in EeV as there (the run prints the median to show it), and also
`fd_xmax` for the hybrid events (not used here).

**The reference.** The Pierre Auger Collaboration, Eur. Phys. J. C 81 (2021) 966, arXiv:2109.13400, from 2014 to 2019,
θ < 40°, full efficiency (> 98 %) from 10¹⁷ eV. Above a smooth turn-over the SD750 flux is a power law with γ₁ = 3.34 ±
0.02 up to the ankle at 3.9 ± 0.8 EeV (Table 6, text); the turn-over itself, the second knee, is only partly seen: E₀₁ ≈
0.124 EeV, γ₀ = 2.64, a width ω₀₁ = 0.43, fixed in the fit and "not to be considered as true measurements". With those
the unfolded local index is 2.90 at 0.1 EeV, 3.07 at 0.15, 3.17 at 0.2, 3.26 at 0.3, 3.31 at 0.5, 3.34 at 1. The raw
counts below about 0.25 EeV are shaped also by the energy bias and resolution near threshold (the paper's "slight
roll-off"), so the raw index there is not expected to match the unfolded one.

**Route, fixed.** θ < 40°, each `id` once. Windows: W_low = [0.1, 0.2) EeV, the turn-over; W_high = [0.3, 3) EeV, clear of
it and below the ankle. In each: the truncated likelihood's γ, the bit's γ, K slots for K = 2, 4, 8, 16, 64. The noise,
learning from run 2's kill: the variance ratio and every σ from ten independent bootstraps of 1,000 resamples each
(seeds 0 to 9); a ratio is the mean of the ten, its standard error their spread over √10, with a floor of 0.01.

- **B1 (one answer, unseen events).** In both windows the bit's γ lies within 2 σ of its difference from the
  likelihood's.
- **B2 (Auger's index).** In W_high the likelihood's γ lies within 3σ + 0.15 of 3.31 (the published local index's mean
  over the window, weighted by the counts the law predicts, rounded; 0.15 for no unfolding as in run 1). W_low gets no
  such band: its raw index is shaped by the threshold.
- **B3 (the second knee by bits).** γ_bit(W_high) − γ_bit(W_low) is positive and more than 2 σ of the difference: the
  spectrum steeper above the turn-over, found by one comparison an event on events the route has not seen.
- **B4 (the curve, unseen events).** In both windows, for every K, the variance ratio lies within 3 standard errors of
  the grouped Fisher information over the full one at the likelihood's α.

Kills: **KB1** a difference beyond 2 σ; **KB2** W_high's γ outside its band; **KB3** no step, or one under 2 σ; **KB4** a
ratio outside its band. Reported, not predicted: N per window, the bits' γ in half-decade windows from 0.1 to 3 EeV
beside the published local index, and the ankle region in this array.

#### Run 3 results (17 December 2026): B1, B2, B4 hold; B3 killed

`runs/crs/crs3.py`, output `runs/crs/run3.txt`. 54,481 distinct events, 54,473 at θ < 40° with an energy, median
0.137 EeV (so `sd_energy` is in EeV, as taken). W_low holds 43,013 events, W_high 4,513.

| window | likelihood γ | bits γ (K = 2) | K = 2, 4, 8, 16, 64: ratio measured / formula |
| --- | --- | --- | --- |
| [0.1, 0.2) | 3.165 ± 0.025 | 3.192 ± 0.030 (1.74 σ) | 0.715/0.729, 0.941/0.931, 0.979/0.983, 0.994/0.996, 0.995/1.000 |
| [0.3, 3) | 3.296 ± 0.037 | 3.267 ± 0.051 (0.80 σ) | 0.517/0.505, 0.841/0.844, 0.959/0.958, 0.991/0.989, 1.002/0.999 |

- **B1 holds** in both windows (1.74 σ and 0.80 σ).
- **B2 holds**: W_high's γ 3.296 against the published 3.31, 0.014 apart, within about half its own σ.
- **B4 holds**: all ten ratios within 1.4 se of the formula, the noise now taken from ten independent bootstraps (the
  ten's spread 0.03 to 0.06 at K = 2, so run 2's kill was the band's). In the wide window W_high one bit holds only
  half (L = ln 10: the middle is far from where the events are), and the curve still climbs to 1 as worked out.
- **B3 killed**: the step by bits from W_low to W_high is +0.076, 1.3 σ, where the published turn-over gives about 0.28
  between the windows' unfolded means. W_low's single index came out 3.16 to 3.19, not near 3.0.

What killed it, read after: W_low is not one power law, and a single index over it is a weighted average dominated by
its upper part. The windows of a fifth of a decade (reported, not predicted) show the turn-over plainly: by bits 3.02 ±
0.05 in [0.100, 0.158) against the published local index 3.00, then 3.27 ± 0.08, 3.25, 3.32 against 3.17, 3.27, 3.31.
The bend inside W_low shows also as the routes parting at large K (the grouped γ 3.6 to 5.3 σ of their small difference
from the likelihood's at K = 8, 16, 64, where they agree in W_high): when the law is not a power law, each route gives
its own number, as above 46 EeV in run 1. The prediction chose a window twice too wide for the feature. The kill stays;
a narrower window would be a new run with its own prediction, and the fifth-decade table, having been seen, could not
be its blind test.

Reported, not predicted: above 0.63 EeV the bits fall to 2.29 ± 0.37, 2.80 ± 0.62, 2.71 ± 1.04 on 514, 191 and 72
events, below the published 3.33 to 3.34 by up to 2.8 σ in the first of them, well below the ankle at 3.9 EeV. Not
looked into; the SD750's own spectrum there carries the small array's few events, and this is not a measurement.

What the run shows: the routes frozen in runs 1 and 2, taken unchanged to 54,000 events none of them had seen, give
Auger's SD750 index above the turn-over to 0.014 and follow the information curve worked out beforehand in both
windows; the second knee was not found by the window the prediction chose, though narrower windows read after show it.
A reproduction where it held; a misjudged window where it did not. No new rule.
