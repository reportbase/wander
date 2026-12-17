# OCB: one star's parallax in open clusters, blind

17 Dec 2026. Tom: "plan and run the open cluster blind test", after GCP run 1 (`plans/gcp-plan.md`), whose G1 was killed
at f ≥ 5 by its band's narrowness: each cluster's error scale was drawn on its own, so pooled over 32 clusters the band
sat close to their mean. OCB asks GCP's question of stars no run has looked at, with the band repaired, chosen by a
rule written here before any star is fetched. Code checked free first (no plan, no runs folder, not in SPN).

## The question

One star's parallax ϖ with its error σ_ϖ. The read's interval is ϖ ± 1.1σ_ϖ carried through the exchange onto distance,
reaching ∞ when ϖ − 1.1σ_ϖ ≤ 0 (SPX's, GCP's). Bailer-Jones et al.'s (2021) [r_lo_geo, r_hi_geo] is finite by a
declared prior. Against a truth not made from the star itself, how often does each hold it, as f = σ_ϖ/ϖ_true grows?
GCP answered in the halo; OCB asks in the disc, where the prior's length is set by a model of the disc, on clusters
from 1.5 to 6 kpc.

## Known beforehand

- GCP run 1 (the halo, 32 globular clusters): the read 66.6–69.3% at every f from 0.5 to past 5, its misses even; the
  carried interval 51.6%, 28.6%, 6.7% at f 1–2, 2–5, past 5, short in every far cluster. The faint stars' errors there
  read as a scale 1.14 falling to 1.08 on σ_ϖ.
- SPX (NGC 6397, 47 Tuc): the same split; the carried misses fall toward the prior on whichever side it lies.
- Coverage of a parallax interval is the error model's (Neyman 1937); the prior's pull at large f is Bailer-Jones et
  al.'s own caveat (not for cluster members). Gaia's faint errors are underestimated by roughly 1.0–1.3 (El-Badry et
  al. 2021 for wide binaries; Fabricius et al. 2021). A reproduction whichever way it falls.

## Data

- **The clusters.** Hunt and Reffert (2023; VizieR J/A+A/673/A114/clusters, CfA mirror), by this rule, applied before
  any star is fetched: Type `o` (open), 1.5 ≤ dist50 ≤ 6 kpc, |b| ≥ 3°, r50 ≤ 0.1°, the 40 richest by N. None of the
  clusters in PLM, BLC, PLX or SPX can pass (all within 1 kpc or globular).
- **The stars.** Gaia DR3 (© ESA/Gaia/DPAC, CC BY-SA 3.0 IGO) on the archive's TAP service, joined to Bailer-Jones et
  al.'s distances, one cone a cluster to 7 r50, a proper-motion window of 2 mas/yr about the cluster's (Hunt and
  Reffert's pmRA, pmDE), split into parts of 20,000 each checked against its own COUNT (GCP's fetch). Sources, row
  counts and sha256 recorded; not committed.

**Selection, fixed now, never on a faint star's parallax:**
- quality: PLX's (ruwe < 1.4, ipd_frac_multi_peak ≤ 2, astrometric_excess_noise_sig ≤ 2, visibility_periods_used ≥ 10);
- members: r ≤ 2 r50, |Δpm| < 1 mas/yr; control: 5 r50 ≤ r ≤ 7 r50, the same cuts, scaled by area;
- the truth: the members with G < 17 (the bright set); ϖ_true is the median of their zero-point-corrected parallaxes.
  A cluster needs at least 20 bright members and the truth's error, 1.2533 × median σ_ϖ / √n_bright, at most 5% of
  ϖ_true. Reading the bright set's parallaxes is reading the truth, as GCP read Harris; no faint star's parallax is read
  before the run;
- the test set: the members with G ≥ 17, at least 30; the control's scaled count at most 5% of them;
- zero point: Lindegren et al.'s where the package gives one, −0.017 mas elsewhere, for both sets;
- k = 1.1, not fitted;
- bins in f = σ_ϖ/ϖ_true, the test sets pooled: [0, 0.2) and [0.2, 0.5) reported; [0.5, 1), [1, 2), [2, 5), [5, ∞)
  judged, each when it holds at least 200 stars.

## The bands (`bands.py`), repaired

GCP's fault was a scale drawn per cluster and none shared. Here, in each of 2,000 whole samples:
- a scale shared by every star, k_g even in [1.0, 1.3], and each cluster's own, k_c = k_g · exp(N(0, 0.05));
- each cluster's true parallax ϖ_c is its bright median as measured; its bright members are drawn ϖ_c + k_c σ N(0, 1)
  and their median is the sample's truth, so the truth's own error is carried;
- each test star ϖ_c + o_c + k_c σ N(0, 1), with o_c ~ N(0, 0.011 mas), the faint-to-bright offset left by the zero
  point;
- a share of each cluster's test stars equal to its control's estimate is the field: drawn ϖ_c·U(0, 3) + k_c σ N(0, 1);
- the 0.5% and 99.5% points of each statistic are its band.

**The bands, computed 17 Dec 2026 before any test star's parallax was read** (`runs/ocb/bands.txt`). All 40 clusters
fetched whole (856,425 rows, each part matching its count; `runs/ocb/fetch.txt`). The selection keeps 6: NGC 6791,
NGC 2506, NGC 2243, Berkeley 39, Pismis 2 and Berkeley 8, 3.1 to 4.2 kpc, truths from 62 to 657 bright members, 7,304
test members. Of the 34 dropped, 33 for the field's share of the faint set (5% to 85%: the disc's stars share the
clusters' motions at G ≥ 17 within 1 mas/yr) and NGC 1193 for its truth's error (8%). By bin: [0, 0.2) 9, [0.2, 0.5)
3,010, [0.5, 1) 2,153, [1, 2) 1,524, [2, 5) 575, [5, ∞) 33, so three bins are judged and [5, ∞) is not.

| bin in f | O1 the read covers | O2 the read reaches ∞ |
| --- | --- | --- |
| [0.5, 1) | 0.5741 to 0.7394 | 0.3279 to 0.4176 |
| [1, 2) | 0.5781 to 0.7467 | 0.5768 to 0.6575 |
| [2, 5) | 0.5670 to 0.7600 | 0.6730 to 0.7983 |

O3, the share of the read's misses at f ≥ 1 too near: 0.4493 to 0.5666. The O1 bands are wide: the scale shared by
every star, even in [1.0, 1.3], moves all six clusters together, which is the repair, and leaves O1 a weak test here.

## Predictions

- **O1 (the read is calibrated at every f).** In each judged bin the share whose ϖ ± 1.1σ_ϖ holds ϖ_true lies in its
  band.
- **O2 (where the read says "no upper bound").** In each judged bin the share with ϖ − 1.1σ_ϖ ≤ 0 lies in its band.
- **O3 (the read's misses are not one-sided).** Of the test stars at f ≥ 1 whose interval misses, the share too near
  (ϖ − 1.1σ_ϖ > ϖ_true) lies in its band.
- **O4 (the carried interval is not calibrated where the prior speaks).** In each judged bin with f ≥ 2 the share whose
  [r_lo_geo, r_hi_geo] holds 1/ϖ_true is below 53.3%.
- **O5 (the carried interval misses to one side).** In every kept cluster with at least 30 carried misses at f ≥ 1, at
  least 80% of them fall on one side (all short or all long; which side not predicted).

**Reported, not predicted:** the [1, 2) bin's carried coverage; each cluster's coverages and the side of its carried
misses against its distance; the read's coverage as an error scale per bin; the median widths in ln d; the members with
ϖ ≤ 0; the clusters dropped and why.

## Kills

- **OK1, OK2, OK3:** a judged bin's statistic outside its band.
- **OK4:** a judged bin with f ≥ 2 where the carried coverage is 53.3% or more.
- **OK5:** a cluster as O5 describes with under 80% of its carried misses on either side.

A reproduction whichever way it falls (R1598). What the run adds: GCP's split, blind, in the disc, with a band that
carries a shared scale. Kind Q (what each needs), the physics paper §13.2.

## Runs
