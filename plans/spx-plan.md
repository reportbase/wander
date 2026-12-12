# SPX: what one star's parallax supports

*Plan, predictions and kills written 12 December 2026, before any star's interval was computed (Claude; Tom: "yes", to the
single-star Gaia distances offered as the next physics test). Looked at before this was committed: PLX's plan and runs
(`plans/plx-plan.md`, the same two clusters, the same queries and selection, whose results set the numbers below), and
whether the Gaia archive answers (a one-row query of no particular star). Nothing above the "Runs" line is edited after
the run.*

## The question

PLX asked what a cluster's parallaxes support together: the median, negatives kept, found both clusters' independent
distances at every fractional error f = σ_ϖ/ϖ, and Bailer-Jones et al.'s per-star distances, medianed over a bin, were
pulled toward their prior where the parallax is weak (P6b, P6b′). It did not ask what *one* star's parallax supports.
That is the seam the physics paper §13.2 lists as "a per-star distance with a mean needs a declared prior": here it is
put as calibration, star by star.

**The read's interval.** A parallax is a slope (R1609, R1610). One star's read is the interval ϖ ± k·σ_ϖ in slopes; its
distance interval is that interval through the exchange s ↔ 1/s on the line closed through ∞. Three cases, by the sign
of the ends: both ends positive, a finite distance interval [1/(ϖ + kσ), 1/(ϖ − kσ)]; the lower end at or below zero, an
interval from 1/(ϖ + kσ) through ∞ (no upper bound: past the vertical); both ends at or below zero, no positive distance
in it. The exchange keeps inclusion on the closed line, so the distance interval holds the true distance exactly when
the slope interval holds the true parallax: the read's coverage is the parallax error model's, the same at every f, with
no declaration. It says "no upper bound" where the parallax cannot give one.

**The carried interval.** Bailer-Jones et al. (2021) give each star r_lo_geo and r_hi_geo, the 16th and 84th
percentiles of a posterior with a declared Galactic prior (a length in each direction): always finite, always positive,
a 68% interval by construction of the posterior, calibrated over the prior's own population of stars, not for a star
at a fixed distance. Where the parallax is weak the prior sets it.

The test: stars whose true distance is known independently (members of a cluster with a distance not from Gaia), binned
by f, scored by the share of their intervals that hold the truth.

## Known beforehand

- PLX runs 1–2: on these members the parallax errors are Gaussian with a scale k = 1.06–1.16 times the catalogue's
  (P1); the share at or below zero is the Gaussian's (P2); a faint systematic of a few hundredths of a mas, of either
  sign by field (P7 killed); Bailer-Jones et al.'s r_med_geo, medianed over a bin, +0.7%, +6.6%, +32%, +93% off in
  NGC 6397 (prior longer) and −4.8%, −9.0%, −22.4%, −38.7%, −55.0% in 47 Tuc (prior shorter), by f.
- Bailer-Jones (2015), Bailer-Jones et al. (2021, AJ 161, 147): their distances are for single stars with no other
  information, the prior dominating at large f; for cluster members a cluster prior should be used instead. Luri et al.
  (2018): stay with the parallax.
- Vasiliev and Baumgardt (2021): crowded-field parallax errors underestimated by 1.1–1.3, a floor of about 0.011 mas.
- Neyman (1937) on coverage; the projective line and Cauchy's turn are the series' (R1609).

## Data

Exactly PLX's: `runs/plx/query.adql` (NGC 6397) and `runs/plx/query2.adql` (47 Tuc, fetched in eight parts by
`MOD(g.random_index, 8)`) on the Gaia archive's TAP service, Gaia DR3 (© ESA/Gaia/DPAC, CC BY-SA 3.0 IGO) joined to
Bailer-Jones et al.'s distances. Fetched again after this plan is committed; the sorted files' sha256 compared with
PLX's recorded ones (run 1 `af0298aa…`, run 2 `0d524160…`; if a hash differs the row counts and the difference are
recorded, and the run goes on). Not committed. The zero point by `gaiadr3-zeropoint` as in PLX (global −0.017 mas
elsewhere). Selection, members, control and bins in f = σ_ϖ/ϖ_ref exactly PLX's: [0, 0.1), [0.1, 0.2), [0.2, 0.5),
[0.5, 1), [1, 2), [2, ∞); a bin of fewer than 200 members is reported, not judged.

**The truth.** ϖ_ref = 0.418 mas, d_ref = 2.392 kpc (NGC 6397, Brown et al. 2018, HST); ϖ_ref = 0.2198 mas,
d_ref = 4.55 kpc (47 Tuc, Thompson et al. 2020, eclipsing binaries). The clusters' depths (tens of pc) are under 1.5% of
d_ref and are ignored. The references' own errors (5% and 1.6%) are comparable to a star's σ_ϖ only at f < 0.2, so
the read's coverage is judged at f ≥ 0.2 and reported below it.

**k.** Fixed now at 1.1 (inside both PLX's measured 1.06–1.16 and Vasiliev and Baumgardt's 1.1–1.3), not fitted here.

## Predictions

- **S1 (the read is calibrated at every f).** The share of members whose slope interval ϖ ± 1.1·σ_ϖ holds ϖ_ref lies
  in [62%, 74%] in every judged bin with f ≥ 0.2, in both clusters (nominal 68.3% if 1.1 is the true scale; 66.5–70.5%
  for true scales 1.06–1.16; a few points' room for the faint systematic, about 0.1–0.15 σ_ϖ there). The spread of the
  share across those bins within a cluster is at most 8 points.
- **S2 (where the read says "no upper bound").** In each judged bin, the share of members whose interval reaches ∞
  (ϖ − 1.1·σ_ϖ ≤ 0) equals the mean over its stars of Φ(1 − 1/(1.1·f_i)) (ϖ drawn about ϖ_ref with scale 1.1·σ_ϖ),
  within the larger of 3 points and three binomial standard errors. It is 0 at f < 0.2 and, at f ≥ 1, about half or
  more.
- **S3 (the carried interval is not calibrated where the prior speaks).** The share of members whose [r_lo_geo,
  r_hi_geo] holds d_ref departs from 68% by more than 15 points in every judged bin with f ≥ 1, in both clusters. At
  f < 0.1 it is within 15 points of the read's share in the same bin (both rest on the same parallax there).
- **S4 (the carried interval misses on the prior's side).** In every judged bin with f ≥ 1, of the members whose
  [r_lo_geo, r_hi_geo] misses d_ref, at least 80% miss on the prior's side: r_lo_geo > d_ref in NGC 6397, r_hi_geo <
  d_ref in 47 Tuc.
- **Reported, not predicted:** the median width of each interval in ln d by bin (the read's is infinite where it reaches
  ∞); the members with ϖ ≤ 0, for whom the read gives no positive distance and Bailer-Jones et al. give a finite one.

**Kill KS:** S1 outside [62%, 74%] in any judged bin with f ≥ 0.2, or its spread above 8 points; S2 off by more than its
tolerance in any judged bin; S3's share within 15 points of 68% in any judged bin with f ≥ 1, or more than 15 points from
the read's at f < 0.1; S4 under 80% in any judged bin with f ≥ 1.

## What it would and would not show

Not killed: star by star, the read's interval holds the truth at its nominal rate at every f and says where the parallax
gives no upper bound, needing no declaration; the carried interval, finite by its prior, holds the truth at its nominal
rate only where the parallax dominates, and misses toward the prior where it does not. That is Bailer-Jones et al.'s own
caveat (their distances are not for cluster members) measured as coverage: a reproduction (R1598), kind Q in §13's table
(what each needs: the read nothing, the carried interval a declared length), not a claim that the DHV's practice is wrong.
Its practice with a cluster prior, or Luri et al.'s advice to stay with the parallax, is on the read's side.

## Runs

(Results below this line.)
