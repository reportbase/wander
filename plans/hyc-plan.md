# HYC: the Hyades' convergent point, from bearings alone

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were fetched
(Claude; Tom: "Yes, write the Hyades plan and run it"). The code was checked free first (no `plans/hyc-plan.md`, no
`runs/hyc/`, no HYC in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

PLM found that a cluster's proper motion, read as a pair, parts in two: the **bearing**, a direction with no scale,
which members share whatever their distance; and the **speed**, which carries the distance. The Hyades, close (about
47 pc) and wide on the sky, show the bearings' own geometry: the members' great circles of motion are not parallel but
meet at one point, the **convergent point**, where the cluster's space velocity points. That point is had from
bearings alone, with no distance. With it, each star's angle λ from the point splits the one space velocity into
the line of sight (v cos λ) and across it (v sin λ). So one measured speed along the line of sight, v_r, gives the speed
across it, v_r·tan λ. Set against the proper motion, that gives the star's distance (Boss 1908; the classical
moving-cluster method, a rung of the distance ladder):

  ϖ_cp = 4.74·μ / (v_r·tan λ)   (ϖ in mas, μ in mas/yr, v_r in km/s).

**Two routes in the same data.**
- **The series' route (bearings, then one bridge).** Each member's position p and its motion on the sky
  t = μα*·e + μδ·n (the writers' angles turned once to vectors, R1604) give the pole of its great circle,
  m = p × t, a direction with no scale. The convergent point C is the direction square to every pole: the least
  eigenvector of Σ m̂ m̂ᵀ (linear algebra, a root a star to make m̂, no call). tan λ = |p × C| / (p·C) is a slope, a
  pair. The one bridge to amounts is v_r (Gaia DR3's radial velocities). No parallax enters.
- **The DHV's route (every star placed, then the mean).** Each member's full velocity, v_r·p + (4.74/ϖ)·t, needs its
  parallax: every star placed in space first, the cluster's mean velocity then taken. Its direction is the convergent
  point and its size the space speed.

A reproduction: the convergent-point method (Boss 1908; for the Hyades, Perryman et al. 1998 among many) against the
same stars' Gaia parallaxes. The reading is ours: the bearings as the scale-free part, the convergent point as a
read of directions only, and v_r as the one bridge.

## Known beforehand

- PLM runs 1 to 3: bearing and speed part as described; the Pleiades' tangential speed reproduced.
- The Hyades' convergent point is quoted near (α, δ) ≈ (97°, +7°) and their space speed near 46 km/s (Perryman et al.
  1998, as recalled; not used as a prediction, because the paper's numbers were not checked here). The predictions
  are against the DHV's route in the same data.

## Data

- **Babusiaux et al. 2018**, table A1a, Cluster "Hyades": the members' DR2 source_ids (VizieR's CfA mirror, as PLM).
- **Gaia DR3** `gaiadr3.gaia_source` for those source_ids (DR2 ids equal to DR3's): ra, dec, parallax,
  parallax_error, pmra, pmdec, radial_velocity, radial_velocity_error, phot_g_mean_mag. ESA/Gaia/DPAC, CC BY-SA 3.0
  IGO; ESA's archive TAP, in batches of source_ids.
- Cached outside the repository (HYC_CACHE); sha256 in the run's output.

## Predictions

The convergent point uses every member with a five-parameter solution. The distances and the DHV's mean velocity use
the members with a radial velocity whose error is under 1 km/s.

- **H1 (the point).** The convergent point from bearings lies within 0.5° of the direction of the DHV's mean velocity
  (each component's median).
- **H2 (the distances).** The median of ϖ_cp / ϖ_Gaia is within 2% of 1.
- **H3 (the spread).** The ratio's robust spread (1.4826 × its median absolute deviation) is under 5%.
- **H4 (the speed).** The median of v_r / cos λ (the space speed by the series' route) is within 1 km/s of the size of
  the DHV's mean velocity.
- **Reported, not predicted:** the counts; the convergent point (α, δ) by both routes and the space speed; the ratio's
  dependence on λ and on G (gravitational redshift and convective shifts move v_r by a fraction of a km/s); the
  members far from the convergent point's great circles (|m̂·C| large), their share; the cluster's distance from
  the median ϖ_cp against the median ϖ_Gaia.

## Kills

- **KHA:** the two convergent points more than 0.5° apart.
- **KHB:** the median ratio off 1 by more than 2%.
- **KHC:** the robust spread 5% or more.
- **KHD:** the two space speeds more than 1 km/s apart.

## Runs

- **Run 1** (16 Dec 2026; `runs/hyc/fetch.py`, `runs/hyc/hyc.py`, `runs/hyc/run1.txt`). **None killed**: KHA, KHB, KHC,
  KHD not killed.
  - **Data.** Babusiaux's 515 Hyades members, from VizieR's IDIA mirror. The CfA mirror's database and CDS did not
    answer on the day: the same table, a change of route, not of data. 495 are in Gaia DR3 by equal source_id, and
    494 have five-parameter astrometry. 158 have radial velocities with errors under 1 km/s.
  - **The convergent point from bearings.** (α, δ) = (97.285°, +6.967°) from 494 great circles, no parallax. The least
    eigenvalue is 0.031 against 14.6 and 479.4: the great circles meet at one point. Each star's great circle passes
    the point at a median of 0.005 (as a sine, about 0.3°), none farther than 5.7°.
  - **H1 held.** The DHV's mean velocity points to (97.418°, +6.907°), 46.431 km/s. The two points are 0.145° apart.
  - **H2 held.** The median of ϖ_cp / ϖ_Gaia is 1.0068.
  - **H3 held.** Its robust spread is 0.0199 (2.0%), and no ratio lies outside 0.8 to 1.2.
  - **H4 held.** The space speed by bearings and v_r is 46.320 km/s against the DHV's 46.431.
  - **Reported.**
    - The cluster's distance: 46.17 pc by the convergent point against 46.62 pc by Gaia's parallaxes (medians).
    - The ratio by brightness: G < 8 1.016; 8–10 1.007; 10–12 1.007; 12–14 0.997. The brightest stars read about 1%
      far in parallax, as a radial velocity a few tenths of a km/s low would make them. Gravitational redshift and
      convective shifts move a star's v_r by about that much, and differently with its type.
    - By λ, from 16° to 46°, the ratio is flat to within about 1%.
  - **What it shows.** Bearings alone, a read of directions with no scale and no parallax, find where the Hyades are
    going. They agree with the direction the DHV gets by placing every star in space first, to 0.15°. One bridge to
    amounts, each star's radial velocity, then gives every star's distance, agreeing with Gaia's parallaxes to 0.7% in
    the median and 2% star by star, and the cluster's space speed to 0.1 km/s. Two routes, one answer, on measured
    data: one needs every star's distance before the motion, the other the motion's geometry before any distance. A
    reproduction (the convergent-point method, Boss 1908); the reading is ours: the bearings as the scale-free part,
    v_r as the one bridge.
