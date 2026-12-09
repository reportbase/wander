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
