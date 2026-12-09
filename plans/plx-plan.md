# PLX: the reciprocal's missing mean, on Gaia's parallaxes of one cluster

*Plan, predictions and kills written 9 December 2026, before any Gaia value for the cluster was read (Claude; Tom: "Yes,
proceed", to a parallax run on measured data after R1610 and R1611). The only things looked at before this was committed:
Brown et al.'s abstract (for the reference parallax), whether the Gaia archive and the zero-point package answer (a one-row
query of no particular star), and a simulation of the stated error model (`runs/plx/presim.py`, `presim.txt`) to set two
bands. Nothing above the "Runs" line is edited after the run.*

## The claim

The physics paper §7.2 states it as exact: a parallax with a Gaussian error has a reciprocal with no mean, the median kept;
at the band's edge (σ = ϖ) 16% of the readings are at or below zero; inverting them as distances is Lutz and Kelker's bias.
GRH was GRV's measured case; this is §7.2's. In the read's terms (R1609, R1610, R1611): a parallax is a slope, the read of
one standpoint's move (the write; its size, the astronomical unit, the only scale). Distance is the exchange s ↔ 1/s. The
exchange keeps the median and does not keep the mean. A negative parallax is a slope past the vertical: the read keeps it
as a direction, while a distance cannot hold it. The read's estimate of a common distance is the median, needing no
declaration; a per-star distance with a mean needs a declared prior (a length scale, a V: R1607), and the answer then
leans on that prior where the parallax is weak.

The bridge from relation to amount: ϖ in mas is a read; 1/ϖ in kpc is an extent through the astronomical unit, an amount
fixed by agreement.

## Known beforehand

Every prediction below is a known result; the run is a reproduction on measured data (R1598), not a new one.
- Lutz and Kelker (1973); Bailer-Jones (2015, PASP 127, 994), "Estimating distances from parallaxes": the reciprocal of a
  Gaussian-noisy parallax has no finite moments; the mode or median with a prior is used instead.
- Luri et al. (2018, A&A 616, A9), "Using Gaia parallaxes": do not invert, do not drop negative parallaxes, and for a
  cluster average the parallaxes (not the distances) and invert once.
- Lindegren et al. (2021, A&A 649, A4): the EDR3/DR3 parallax zero point, a function of magnitude, colour and ecliptic
  latitude (the `gaiadr3-zeropoint` package, version as installed, recorded in the run).
- Vasiliev and Baumgardt (2021, MNRAS 505, 5978): Gaia EDR3 globular-cluster parallaxes; parallax errors in crowded
  fields underestimated by a factor of about 1.1–1.3; a systematic floor of about 0.011 mas on a cluster's mean.
- Bailer-Jones et al. (2021, AJ 161, 147): per-star geometric distances with a Galactic prior (`external.gaiaedr3_distance`).
- Brown et al. (2018, ApJL 856, L6; arXiv:1803.02927): the HST spatial-scan parallax of NGC 6397,
  **0.418 ± 0.013 (stat) ± 0.018 (sys) mas**, independent of Gaia. The reference here: ϖ_ref = 0.418 mas, σ_ref = 0.022.

## Data (to be fetched after this plan is committed)

Gaia DR3 (© ESA/Gaia/DPAC, CC BY-SA 3.0 IGO), from the Gaia archive's TAP service, joined to Bailer-Jones et al.'s
distances. NGC 6397 at (265.17538°, −53.67433°) (Harris 2010); proper motion (3.251, −17.650) mas/yr (Vasiliev and
Baumgardt 2021). It is chosen because it is near (so f = σ_ϖ/ϖ runs from about 0.05 to above 3 down the main sequence),
its proper motion stands about 15 mas/yr from the field's, and it has a parallax measured without Gaia.

Query (one cone of 1.0° and a proper-motion window of 3 mas/yr, the selection finished in the script):
source_id, ra, dec, parallax, parallax_error, pmra, pmdec, pmra_error, pmdec_error, phot_g_mean_mag,
nu_eff_used_in_astrometry, pseudocolour, ecl_lat, astrometric_params_solved, ruwe, ipd_frac_multi_peak,
astrometric_excess_noise_sig, visibility_periods_used, and r_med_geo, r_lo_geo, r_hi_geo.

**Selection, fixed now, never on parallax:**
- quality: ruwe < 1.4, ipd_frac_multi_peak ≤ 2, astrometric_excess_noise_sig ≤ 2, visibility_periods_used ≥ 10;
- members: 2′ ≤ r ≤ 15′ from the centre (the collapsed core left out for crowding), |Δpm| < 1.5 mas/yr from the cluster's;
- control: the same cuts at 45′ ≤ r ≤ 60′, scaled by area, estimates the field stars among the members, by bin;
- zero point: Lindegren et al.'s correction where the package gives one (6 < G < 21 and its colour ranges); elsewhere the
  global −0.017 mas; ϖ means the corrected parallax below;
- bins in f = σ_ϖ/ϖ_ref (catalogue σ_ϖ): [0, 0.1), [0.1, 0.2), [0.2, 0.5), [0.5, 1), [1, 2), [2, ∞); a bin with fewer than
  200 members is reported and not judged.

Raw data is not committed: its query, row count and sha256 are recorded here.

## Predictions

Let ϖ̂ be the median of all members' ϖ, negatives kept, and z = (ϖ − ϖ̂)/σ_ϖ.

- **P1. The errors are Gaussian, slightly inflated.** In every judged bin the robust scale k = 1.4826·MAD(z) lies in
  [1.0, 1.4], and the share of |z| > 3k is at most 1.5% (Gaussian 0.27%; room for the field and binaries).
  **Killed if** either fails in any judged bin.
- **P2. The share at or below zero is the Gaussian's.** In each judged bin the share of members with ϖ ≤ 0 equals the mean
  over its stars of Φ(−ϖ̂/(k·σ_ϖ)), k from P1 for all members, within the larger of 2 percentage points and three binomial
  standard errors. In [0.5, 1) it is roughly 10–16%, in [1, 2) roughly 25–35%. **Killed if** any judged bin misses.
- **P3. The reciprocal's tail is of index 1.** In each judged bin with f ≥ 1, the Hill estimate of the tail index of
  |1/ϖ| on its largest max(50, N/10) values lies in [0.75, 1.25] (the error model gives 0.80–1.28 at N = 500, 0.89–1.12
  at N = 2000, 5–95%). In [0, 0.1) no member has ϖ ≤ 0 and the largest 1/ϖ is under twice the median. **Killed if** any fails.
- **P4. The carried mean never settles; the median does.** Members of a bin in a random order (seed 1), cut into disjoint
  groups of n: the interquartile range of the group means of 1/ϖ at n = 64 over that at n = 4. Finite variance gives
  0.25. In each judged bin with f ≥ 1 and at least 1000 members it is above 0.5 (the model: median 0.95–0.98, 5% 0.46–0.62);
  the same ratio for the group medians of ϖ is below 0.45 (model 0.24–0.27, 95% 0.34–0.39); in [0, 0.1) the mean's
  ratio is below 0.45. **Killed if** any fails.
- **P5. The read's estimate is the median, and it finds Brown's parallax.** |ϖ̂ − 0.418| ≤ 2·√(0.022² + 0.011² + s²), s
  the median's standard error (1.2533·k·median(σ_ϖ)/√N, all members). In each judged bin the bin's median lies within
  3 standard errors plus 0.015 mas of ϖ̂ (the median kept at every f, R1609). **Killed if** either fails.
  The identity 1/median(ϖ) = median(1/ϖ), with 1/ϖ ordered on the line closed through ∞ (a negative parallax past the
  vertical), is checked to the last digit and is not a prediction: it holds by construction.
- **P6. What the carried route needs.** (a) Dropping the non-positive parallaxes and averaging 1/ϖ (the naive route) in
  each judged bin with f ≥ 0.5 overshoots 1/ϖ_ref = 2.39 kpc by more than 30%. (b) Bailer-Jones et al.'s r_med_geo,
  medianed over a bin: within 5% of 2.39 kpc in [0, 0.1) and [0.1, 0.2); more than 15% off it (either way) in every
  judged bin with f ≥ 1, the declared prior taking over where the parallax is weak. **Killed if** either fails.

Contamination by the field: the control's scaled count is expected under 3% of the members in every judged bin; if it is
more, the bin is reported with it and still judged.

## What it would and would not show

Not killed, it is §7.2's exact statement found on measured parallaxes, a reproduction of Bailer-Jones's and Luri et al.'s
advice, and a measured seam (R1606): the read's median needs no declaration and holds at every f, while a per-star
distance with a mean needs a declared prior, and shows it where the parallax is weak. It does not show that the SHV
estimates distances better than the DHV's standard practice (averaging parallaxes, then inverting), which also uses the
read's side: Luri et al.'s own advice is to stay with the parallax.

## Runs

### Run 1 (9 December 2026, `runs/plx/plx.py`, output `plx.txt`)

Data: the query in `runs/plx/query.adql` on the Gaia archive's TAP service (sync, CSV), 9 December 2026: 37,209 rows,
sha256 `af0298aa6aa86dec1ef3e8c1b6544b662f67afa494d63d8e61c738356a1b34bc`; not committed. `gaiadr3-zeropoint` 0.1.0 gave the
zero point for 34,632 stars (median −0.0204 mas), the global −0.017 the other 2,577. Members 21,009; control 152, scaled
by area 0.1403, the field under 0.25% of every bin.

| | prediction | result | |
|---|---|---|---|
| P1 | k in [1.0, 1.4], share of \|z\| > 3k ≤ 1.5%, every bin | k 1.056–1.126; 0.33–0.82% | not killed |
| P2 | share ϖ ≤ 0 is the Gaussian's | 0, 0, 1.03 (0.78), 9.96 (10.03), 23.83 (25.16), 34.46 (36.55)% | not killed |
| P3 | tail index of \|1/ϖ\| in [0.75, 1.25] for f ≥ 1; none ≤ 0 and max < 2 × median for f < 0.1 | 0.955 and 1.010; none, 1.31 | not killed |
| P4 | IQR ratio 64/4: mean of 1/ϖ > 0.5, median of ϖ < 0.45 for f ≥ 1; mean < 0.45 for f < 0.1 | 1.116, 0.307; 0.939, 0.349; 0.239 | not killed |
| P5 | the median within 2σ of Brown's 0.418; each bin's within 3 se + 0.015 | 0.4232 (bound ±0.049); bins −0.0067 to +0.0368 | not killed |
| P6a | dropping ϖ ≤ 0 and averaging 1/ϖ overshoots by > 30% for f ≥ 0.5 | +272%, +159%, +55% | not killed |
| P6b | Bailer-Jones r_med_geo within 5% for f < 0.2; > 15% off for f ≥ 1 | +0.7%, **+6.6%**; +93%, +92% | **killed** (f 0.1–0.2) |

The median of all 21,009 parallaxes, negatives kept, is 0.4232 mas (se 0.0022), 0.005 from Brown's HST parallax; the
inverse-variance mean (Luri et al.'s route, not judged) 0.4198. 1/median(ϖ) and the median of 1/ϖ ordered on the line
closed through ∞ agree to every printed digit (2.363190824921 kpc), as they must. Every bin's median stays at the cluster's
parallax while f runs from 0.05 to past 2; the reciprocal's tail has index 1 (0.96, 1.01), and the mean of 1/ϖ in groups of
64 is no steadier than in groups of 4 (ratio 1.1 and 0.94 where finite variance gives 0.25), while the median's ratio is
0.31 and 0.35. Dropping the non-positive parallaxes and inverting overshoots by 55–270%.

P6b is killed by its letter: the prior's pull starts earlier than predicted, 6.6% at f 0.1–0.2 and 32% at 0.2–0.5. Where
predicted it is large (+93% at f ≥ 1: the per-star distances sit near 4.6 kpc, the prior's, not the cluster's 2.4). The
kill is the threshold, not the direction. Two notes: the two faint bins' medians sit 0.034–0.037 mas above the whole's
(inside P5's bound, at about 3 standard errors in [1, 2)); a magnitude term in the zero point at G ≳ 19.5 is a known
possibility (Lindegren et al. 2021) and is not chased here. P2's faint bins come in 1.3–2.1 points under the Gaussian's
share, within the tolerance, the same direction as the higher medians.

**Reading.** §7.2's exact statement holds on measured parallaxes: a reproduction of Lutz and Kelker, Bailer-Jones (2015)
and Luri et al. (2018), nothing new. The seam (R1606): the read's median needs no declaration and finds the cluster at every
f; a per-star distance with a mean needs a declared prior, and there the prior, not the parallax, sets the answer, sooner
than predicted. The DHV's own standard route (average the parallaxes, invert once) stays on the read's side and also
finds it (0.4198).

### Run 2: plan (9 December 2026, written before any Gaia value for 47 Tucanae was read)

Tom: "Yes", to a second cluster. Run 1 left three things open: the faint bins' medians sat high, P6b's threshold was
killed, and one cluster is one case. Run 2 is the same test on 47 Tucanae (NGC 104), a cluster about twice as far, so
more of its stars lie at f ≥ 1, where the claim is hardest. Run 1's predictions and kill stand. What follows is new and is
not edited after the run. Looked at before this was written: Thompson et al.'s abstract (for the reference distance),
Baumgardt's online cluster table (for the centre and the proper motion only), and run 1's own data, binned by magnitude,
for P7's number (`runs/plx/faint1.py`, `faint1.txt`).

**Reference.** Thompson et al. (2020, MNRAS 492, 4254; arXiv:2001.01481), "The Cluster AgeS Experiment (CASE). VIII":
47 Tuc's distance from two detached eclipsing binaries (E32 and V69) is 4.55 ± 0.03 kpc from the components' distance
moduli, and 4.50 ± 0.07 kpc from a colour–surface-brightness calibration. Neither uses Gaia. Their erratum (MNRAS 494, 846)
gives the modulus as 13.288, which is 4.54 kpc. Here ϖ_ref = 1/4.55 = **0.2198 mas** and σ_ref = **0.0035 mas**: the
statistical 0.0014 and the two methods' spread (0.0024) in quadrature.

**Data.** Gaia DR3 joined to Bailer-Jones et al.'s distances, the same columns and query as run 1. The centre is
(6.023792°, −72.081306°) and the proper motion (5.253, −2.557) mas/yr (Vasiliev and Baumgardt 2021, from Baumgardt's
table). The cone is 1.25°, with a proper-motion window of 3 mas/yr. The Small Magellanic Cloud lies about 2.5° away, its
stars near ϖ ≈ 0.016 and pm (0.7, −1.2): faint ones can enter the window, so the field control counts more here.

**Selection, fixed now, never on parallax:**
- quality: as in run 1;
- members: 5′ ≤ r ≤ 20′ (47 Tuc's centre is denser than NGC 6397's, so the inner cut is wider);
- control: 60′ ≤ r ≤ 75′, outside the tidal radius (about 42′, Harris 2010);
- zero point: as in run 1;
- bins in f = σ_ϖ/0.2198: as in run 1; a bin with fewer than 200 members is reported and not judged.

**Predictions.** P1–P5 and P6a as run 1 wrote them, with 0.2198 and 0.0035 in place of 0.418 and 0.022. In P2 the bands
"roughly 10–16%" and "roughly 25–35%" are descriptions, not limits, as before. Then:

- **P6b′. The prior's pull, its threshold read from run 1's curve.** Run 1's curve: +0.7% (f < 0.1), +6.6% (0.1–0.2),
  +32% (0.2–0.5), +93% (f ≥ 1). The median of Bailer-Jones et al.'s r_med_geo over a bin is within 5% of 4.55 kpc in
  [0, 0.1); more than 5% off (either way) in every judged bin with f ≥ 0.2; and more than 15% off in every judged bin
  with f ≥ 1. **Killed if** any fails. A risk named now: the size of the pull depends on how far the prior's own length,
  in this direction (b = −44.9°), sits from 4.55 kpc. If they are close, the pull is small, and a kill would show the
  prior's placement here, not that the prior was not leant on.
- **P7. Run 1's faint offset is Gaia's, not the cluster's.** In run 1, the members' median parallax at 19.5 ≤ G < 21 sat
  **+0.0376 ± 0.0103 mas** above the median at G < 19 (`faint1.txt`). If this comes from Gaia (the zero point's
  magnitude term, or the six-parameter solutions that dominate there), it repeats in another field at the same magnitudes.
  Prediction: in 47 Tuc, the same difference, Δ₂ (median at 19.5 ≤ G < 21 minus the median at G < 19, members, corrected
  ϖ), is positive and within 3·√(se₁² + se₂²) of +0.0376. **Killed if** Δ₂ ≤ 0 or it misses. Judged only if the
  control's scaled count at 19.5 ≤ G < 21 is under 3% of the members there: field stars at ϖ near zero would pull Δ₂
  down. Otherwise it is reported and not judged.

If P7 holds, P5's faint bins may miss their 3 se + 0.015: the offset is about that size. Then the kill is recorded as
P5's, and P7 names its cause. Neither is retuned.

### Run 2 (9 December 2026, `runs/plx/plx2.py`, output `plx2.txt`)

Data: `runs/plx/query2.adql` on the Gaia archive's TAP service. The archive returns at most 50,000 rows a query (the
first try stopped at exactly that), so the query was fetched in eight parts by `MOD(g.random_index, 8)`. Some downloads
were cut short and were fetched again; three parts fetched twice agreed row for row. The merged file, sorted by
source_id: 114,760 rows, no duplicates, sha256 `0d524160df74a024fc36dd3eec2195f713bc86ea1950df760b94da2328140ca8`; not
committed. `gaiadr3-zeropoint` 0.1.0 gave the zero point for 107,653 stars (median −0.0228 mas), the global −0.017 the
rest. Members 58,529; control 523, scaled by area 0.1852. The field, the Small Magellanic Cloud included, is under 0.4% of
every bin and 0.26% at 19.5 ≤ G < 21, so P7 is judged.

| | prediction | result | |
|---|---|---|---|
| P1 | k in [1.0, 1.4], share of \|z\| > 3k ≤ 1.5%, every bin | k 1.064–1.160; 0.36–1.13% | not killed |
| P2 | share ϖ ≤ 0 is the Gaussian's | 0, 0, 1.25 (1.22), 12.20 (11.34), 27.86 (26.25), 39.19 (37.61)% | not killed |
| P3 | tail index of \|1/ϖ\| in [0.75, 1.25] for f ≥ 1; none ≤ 0 and max < 2 × median for f < 0.1 | 1.001 and 0.980; none, 1.39 | not killed |
| P4 | IQR ratio 64/4: mean of 1/ϖ > 0.5, median of ϖ < 0.45 for f ≥ 1; mean < 0.45 for f < 0.1 | 1.104, 0.303; 1.012, 0.272; 0.296 | not killed |
| P5 | the median within 2σ of 0.2198; each bin's within 3 se + 0.015 | 0.2189 (bound ±0.023); bins +0.0115 to −0.0386 | not killed |
| P6a | dropping ϖ ≤ 0 and averaging 1/ϖ overshoots by > 30% for f ≥ 0.5 | +283%, +145%, +70% | not killed |
| P6b′ | r_med_geo within 5% for f < 0.1; > 5% off for f ≥ 0.2; > 15% off for f ≥ 1 | −4.8%; −9.0%, −22.4%; −38.7%, −55.0% | not killed |
| P7 | Δ₂ > 0 and within 3σ of run 1's +0.0376 | **−0.0299 ± 0.0044** | **killed** |

The median of all 58,529 parallaxes, negatives kept, is 0.2189 mas (se 0.0011), 0.0009 from the eclipsing binaries'
0.2198; 1/median(ϖ) and the median of 1/ϖ on the line closed through ∞ agree to every printed digit (4.568560595766 kpc).
The inverse-variance mean (Luri et al.'s route, not judged) is 0.2265, pulled by the bright stars. Every claim of run 1
holds on a cluster twice as far, with 43,362 members at f ≥ 0.5. The reciprocal's tail has index 1 (1.00, 0.98); the mean
of 1/ϖ in groups of 64 is no steadier than in groups of 4 (1.10, 1.01); the median's ratio is 0.30 and 0.27. The prior's
pull here runs the other way from run 1: toward a shorter distance, 2.0 kpc at f ≥ 2, the prior's length in this
direction being shorter than 4.55 kpc. Its threshold, read from run 1's curve, held: under 5% for f < 0.1, past it from
f ≥ 0.2, past 15% from f ≥ 1.

P7 is killed, and by sign, not by size. In 47 Tuc the faint members' median sits 0.030 mas **below** the bright ones'
(G 19.5–20: −0.027; 20–20.5: −0.023; 20.5–21: −0.090 ± 0.021). In NGC 6397 it sat 0.038 above. Run 1's offset was
therefore not a field-independent magnitude term of Gaia's zero point. What remains is a faint-star systematic of a few
hundredths of a mas whose sign changes with the field, the same size as the small-scale systematics Vasiliev and Baumgardt
(2021) and Lindegren et al. (2021) describe. Crowding, background, or the zero point's colour and position terms could
each give it; this run does not tell them apart, and nothing is chased here. In both clusters it moves the bins' medians
by up to 0.04 mas from bright to faint. P5's tolerance (3 se + 0.015) held in both, the faintest bin here by 0.002 mas.
So "the median holds at every f" is measured to about 0.04 mas at f ≥ 2, not better. The median of all members lands
within 0.005 mas of the independent reference in both clusters, partly because the bright and faint offsets pull against
each other.

**Reading.** Run 2 reproduces run 1 on a second cluster with an independent distance: §7.2's exact statement holds again,
nothing new (R1598). The seam is as in run 1, with one thing added: where the parallax is weak, a declared prior sets the
answer *in the prior's direction*, shorter here and longer there. The read's median, needing no declaration, leans neither
way beyond Gaia's own few-hundredths systematic.
