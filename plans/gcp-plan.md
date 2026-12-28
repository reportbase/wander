# GCP: one star's parallax, in every globular cluster

*Plan, predictions and kills written 17 December 2026, before any star was fetched and before any star's parallax was
compared with a distance (Claude; Tom: "plan and run the parallax test", then "use the globular clusters", after the
eclipsing binaries of Stassun and Torres were found too bright and near to reach weak parallaxes). The code was checked
free first (no `plans/gcp-plan.md`, no `runs/gcp/`, no GCP in SPN). Looked at before this was written: SPX's and PLX's
plans and runs, and the column definitions of the catalogues below (no rows). The bands are simulated from the selected
stars' parallax errors and the clusters' reference distances alone, before any parallax is compared with a reference
(`runs/gcp/bands.py`, `bands.txt`, R1668), and committed before the run. Nothing above the "Runs" line is edited after
a run.*

## The question

SPX asked what one star's parallax supports, in two clusters (NGC 6397, 47 Tuc), and found the read's interval
ϖ ± 1.1σ_ϖ, through the exchange s ↔ 1/s on the line closed through ∞, holding the cluster's independent distance at
its nominal rate at every fractional error f = σ_ϖ/ϖ_ref (65.6–69.3%), while Bailer-Jones et al.'s intervals, finite by
a declared Galactic prior, fell to 25–52% past f = 1, missing on the prior's side. The stock-take
(`plans/stock-take-dec-2026.md`, "Where to aim") asks for that result on new data. Here: every globular cluster far
enough from the plane, each with a distance owed nothing to Gaia, star by star, the stars pooled by f.

The read's interval and the carried interval are SPX's, unchanged (its plan, "The question").

## Known beforehand

- SPX run 1 (above); PLX runs 1–2 (on members the errors are Gaussian with scale 1.06–1.16 times the catalogue's; a
  faint systematic of a few hundredths of a mas).
- Bailer-Jones et al. (2021, AJ 161, 147): the distances are for single stars with no other information, the prior
  dominating at large f; a cluster prior should be used for members. Their prior's length is set per field from a
  mock Galaxy, at high latitude a few kpc.
- Vasiliev and Baumgardt (2021, MNRAS 505, 5978): in crowded fields the parallax errors are underestimated by 1.1–1.3,
  with a systematic floor of about 0.011 mas between clusters; the cluster proper motions used below.
- Lindegren et al. (2021, A&A 649, A4): the zero point (the `gaiadr3-zeropoint` package, 0.1.0).

## Data

- **The truth.** Harris (1996; VizieR VII/202, "Globular Clusters in the Milky Way", the 1999 revision as served):
  R_sun in kpc from the horizontal branch's magnitude, before Gaia, to 0.1 kpc. ϖ_ref = 1/R_sun mas. Its error, about
  6% (0.12 mag), is under 0.12 σ_ϖ at f ≥ 0.5 and is carried in the bands.
- **The clusters.** Harris's clusters with |b| ≥ 15°, R_sun, R_c, R_h and c given, matched by name to Vasiliev and
  Baumgardt's Table A1 (VizieR J/MNRAS/505/5978, for the cluster's proper motion). The tidal radius r_t = R_c·10^c.
- **The stars.** Gaia DR3 (© ESA/Gaia/DPAC, CC BY-SA 3.0 IGO) on the archive's TAP service, joined to Bailer-Jones et
  al.'s distances (`external.gaiaedr3_distance`), PLX's columns, one cone a cluster out to the control's outer radius,
  with a proper-motion window of 3 mas/yr about the cluster's (`runs/gcp/fetch.py`), split by `random_index` when
  large; each cluster's rows checked against the archive's own COUNT of the same query (a download cut short is refetched). Sources, row counts and sha256
  recorded in the run; not committed.

**Selection, fixed now, never on parallax:**
- quality: PLX's (ruwe < 1.4, ipd_frac_multi_peak ≤ 2, astrometric_excess_noise_sig ≤ 2, visibility_periods_used ≥ 10);
- members: max(2 R_h, 1.5′) ≤ r ≤ min(6 R_h, r_t), |Δpm| < 1.5 mas/yr; the crowded core left out;
- control: 1.5 r_t ≤ r ≤ 2 r_t (if 2 r_t > 90′, then 75′ to 90′, and a cluster with r_t > 75′ is dropped), the same
  cuts, scaled by area: the field stars among the members;
- a cluster is kept when its members number at least 30 and its control's scaled count is at most 5% of them;
- zero point: Lindegren et al.'s where the package gives one, −0.017 mas elsewhere;
- k = 1.1, as SPX, not fitted;
- bins in f = σ_ϖ/ϖ_ref, stars of all kept clusters pooled: [0, 0.2) and [0.2, 0.5) reported (the truth's error and
  Gaia's small-scale systematics are comparable to σ_ϖ there); judged: [0.5, 1), [1, 2), [2, 5), [5, ∞), each when it
  holds at least 200 stars.

## The bands (`bands.py`)

Each kept cluster c is given a scale k_c drawn evenly in [1.0, 1.3], a truth error δ_c ~ N(0, 0.06) in distance and an
offset o_c ~ N(0, 0.011 mas); each of its stars a parallax ϖ_ref(1 + δ_c)⁻¹ + o_c + k_c σ_ϖ·N(0, 1), σ_ϖ the star's
own. 2,000 such whole samples; the 0.5% and 99.5% points of each statistic, per bin, are the bands. The model is
stated; the bands carry its range of scales, truth errors and offsets, not one value of each.

**The bands, computed 17 Dec 2026 before any parallax was read** (`runs/gcp/bands.txt`; only σ_ϖ and ϖ_ref enter).
The selection keeps 32 clusters and 175,368 members (28 dropped after selection, 27 by the field's share or too few
members: listed there); by bin [0, 0.2) 4,362, [0.2, 0.5) 20,894, [0.5, 1) 30,285, [1, 2) 40,080, [2, 5) 51,805,
[5, ∞) 27,942, so all four judged bins are judged.

| bin in f | G1 the read covers | G2 the read reaches ∞ |
| --- | --- | --- |
| [0.5, 1) | 0.6202 to 0.7030 | 0.3460 to 0.4415 |
| [1, 2) | 0.6280 to 0.6961 | 0.6059 to 0.6523 |
| [2, 5) | 0.6374 to 0.6871 | 0.7338 to 0.7599 |
| [5, ∞) | 0.6395 to 0.6840 | 0.7877 to 0.8128 |

G3, the share of the read's misses at f ≥ 1 that are too near: 0.4820 to 0.5219.

**The fetch's correction, before the bands.** 47 Tuc (NGC 104, 116,264 rows) came back cut short twice with no error
(100,000 in two parts, 110,249 in three); `fetch.py` now splits into parts of 20,000 and checks each part against its
own COUNT, and the refetch matched. The other 59 clusters matched their counts the first time. The stars' files,
sha256 of their sorted per-file hashes `ac821cb1…73e2bd` (`runs/gcp/fetch.txt`).

## Predictions

- **G1 (the read is calibrated at every f).** In each judged bin the share of stars whose interval ϖ ± 1.1σ_ϖ holds
  ϖ_ref lies in its band.
- **G2 (where the read says "no upper bound").** In each judged bin the share whose interval reaches ∞
  (ϖ − 1.1σ_ϖ ≤ 0) lies in its band.
- **G3 (the read's misses are not one-sided).** Of the stars at f ≥ 1 whose interval misses, the share missing with
  ϖ − 1.1σ_ϖ > ϖ_ref (the read too near) lies in its band.
- **G4 (the carried interval is not calibrated where the prior speaks).** In each judged bin with f ≥ 1 the share whose
  [r_lo_geo, r_hi_geo] holds R_sun is below 53.3% (15 points under 68.3%).
- **G5 (the carried interval misses toward its prior).** In every kept cluster with R_sun ≥ 6 kpc and at least 30
  members at f ≥ 1 whose carried interval misses, at least 80% of those misses are short (r_hi_geo < R_sun): far
  above the plane the prior's length is a few kpc.

**Reported, not predicted:** each bin's and each cluster's coverages; the nearer clusters' side of the carried misses;
the median widths in ln d; the members with ϖ ≤ 0 and Bailer-Jones et al.'s distances for them; the clusters dropped
and why.

## Kills

- **GK1, GK2, GK3:** a judged bin's statistic outside its band.
- **GK4:** a judged bin with f ≥ 1 where the carried coverage is 53.3% or more.
- **GK5:** a cluster as G5 describes with under 80% of the carried misses short.

A reproduction whichever way it falls (R1598): coverage of a parallax interval is the error model's (Neyman 1937), and
the prior's pull is Bailer-Jones et al.'s own caveat. What would be the series': the read's interval, declaring
nothing, calibrated star by star across every cluster and every f, against an interval that needs a declared prior to
be finite and is off where the prior speaks; kind Q, the seam being what each needs (the physics paper §13.2).

## Runs

### Run 1 (17 Dec 2026; `runs/gcp/gcp.py`, `run1.txt`)

**G1 killed (GK1, at f ≥ 5); G2, G3, G4 and G5 held.** 32 clusters, 175,368 members, every one with a Bailer-Jones
interval; the package's zero point for 166,846 (`gaiadr3-zeropoint` 0.1.0), −0.017 mas for the rest.

| bin in f | N | the read covers | reaches ∞ | BJ covers | BJ misses short |
| --- | --- | --- | --- | --- | --- |
| [0, 0.2) | 4,362 | 53.46% | 0.00% | 52.25% | 66.83% |
| [0.2, 0.5) | 20,894 | 65.27% | 8.50% | 63.81% | 58.09% |
| [0.5, 1) | 30,285 | 66.62% (band 62.02 to 70.30) | 41.35% (34.60 to 44.15) | 63.54% | 77.04% |
| [1, 2) | 40,080 | 67.31% (62.80 to 69.61) | 64.54% (60.59 to 65.23) | 51.62% | 93.75% |
| [2, 5) | 51,805 | 67.87% (63.74 to 68.71) | 75.41% (73.38 to 75.99) | 28.57% | 98.97% |
| [5, ∞) | 27,942 | **69.28%** (63.95 to 68.40) | 80.87% (78.77 to 81.28) | 6.70% | 99.92% |

- **G1, killed at f ≥ 5 by 0.88 points over its band's upper edge**; in the other three judged bins. The read covers
  more than the band allowed, not less: 69.28% against 72.87% for errors exactly as stated (k = 1). Read as a scale on
  σ_ϖ, the four judged bins give 1.138, 1.122, 1.109, 1.077, falling as the stars grow fainter. The band's fault, found
  by the kill: each cluster's k_c was drawn evenly in [1.0, 1.3] on its own, so pooled over 32 clusters the scale sat
  near their mean, 1.15, and the band was narrow about it; the model carried the range per cluster but not a scale
  shared by all, and the faintest stars' errors are nearer their stated size than that mean. Not fitted afterwards; the
  kill stands. A band with one shared scale drawn as well would be a new run with its own prediction.
- **G2 held** in every judged bin: the read says "no upper bound" for 41% to 81% of the stars, as the stated errors
  give.
- **G3 held:** of 38,327 read misses at f ≥ 1, 49.63% too near (band 48.20 to 52.19): the read's misses fall either side.
- **G4 held:** Bailer-Jones et al.'s interval holds Harris's distance for 51.62%, 28.57% and 6.70% at f ≥ 1, falling as f
  grows, where the read holds 67% to 69%.
- **G5 held in all 27 clusters** with R_sun ≥ 6 kpc and at least 30 carried misses at f ≥ 1: 99.5% to 100% of the
  misses short (NGC 6093, 8.7 kpc, at 100%; NGC 2419, 82.3 kpc, 419 of 419 members missed, all short). Reported: the
  nearer clusters' misses lie the other way where the prior's length is beyond them (NGC 6121, 2.2 kpc, 7.5% short;
  NGC 6254, 4.3 kpc, 77%; 47 Tuc, 4.3 kpc, 98.6%).
- **Reported:** median widths in ln d where finite, the read's against the carried, 0.28 to 0.25 at f < 0.2 rising to
  1.74 to 1.04 at f ≥ 5 (the carried interval narrower because the prior fills it, and so it misses); 47,138 members
  with ϖ ≤ 0, for which Bailer-Jones et al. give a median 3.94 kpc (16% to 84%: 2.47 to 6.05) where their clusters'
  median R_sun is 7.30. At f < 0.2 both intervals cover about 53%, as the plan said the truth's error and Gaia's
  small-scale systematics would make them; not judged.

A reproduction: the read's coverage is the error model's (Neyman 1937), the carried interval's pull to its prior is
Bailer-Jones et al.'s own caveat (2021), measured here star by star against distances made before
Gaia. What the run shows for the series: the read's interval, declaring nothing, keeps its coverage within about five
points of 68% at every f to f ≥ 5 (the kill is the band's narrowness, the read covering more, not less), with its
misses even on both sides; the interval that needs a declared prior to be finite holds the truth for 7% of the stars at
f ≥ 5, missing short for all but 0.08%. Kind Q (what each needs), physics paper §13.2.

*28 December 2026, from the cold reading of the physics paper (`plans/physics-cold-9.md`): "all 27 clusters" under G5 is
26. The run's own output judges 26, and 26 of the 32 stand at 6 kpc or more. Of the 175,368 members, 50,013 are 47
Tucanae's, which SPX had used. No verdict changes.*
