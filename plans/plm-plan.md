# PLM: the Pleiades from their motion, read as a pair

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were fetched
(Claude; Tom: "Yea and run it", to "Shall I write the Pleiades plan?"). The code was checked free first (no
`plans/plm-plan.md`, no `runs/plm/`, no PLM in SPN; only the reference catalogue's column names were looked at, one row).
Nothing above the "Runs" line is edited after a run.*

## The question

A star cluster's members share one space motion, so on the sky they move together: the Pleiades drift at about
(+20, −45.5) mas/yr in (μα*, μδ), against a field of stars spread about zero. Finding the members from that motion is
an everyday job in astronomy (Gaia Collaboration, Babusiaux et al. 2018, used all five astrometric parameters). Can the
series' route find them, and what does it read?

**The proper motion as a pair.** Each star's (μα*, μδ) is a pair. Its **bearing**, which way the star moves, is a
direction: a ratio of the two parts, μδ/μα*, with no unit and no scale (R1604: a direction held as a pair). Its
**speed** needs a unit and, for a star's true velocity, a distance. For a cluster the two part in physics, not only in
geometry: members at different distances share one space velocity, so their bearings agree whatever their distance
(projection across a few degrees aside), while their speeds scale as their parallaxes, |μ| = ϖ·v_t/4.74. The bearing is
the read's kind of quantity (no scale); the speed is a ratio that carries a distance, a thumb read against a
baseline: the moving-cluster method, classical parallax again.

**The route.**
1. **Bearing slots.** Each star's bearing addressed by its quadrant (two signs) and 6 parallax reads on the slope
   |μδ|/|μα*| (PBY's recurrence, one root a read, no call): 256 equal-angle slots of 1.40°, K = 2⁶ a quarter turn,
   fixed from K alone.
2. **The mode.** The slot holding the most stars is read as the cluster's bearing (the mode, not a fit).
3. **Candidates.** The stars in that slot and its two neighbours (±2.1°).
4. **Speed against the median.** Among the candidates, each star's q = μα*² + μδ² is read against the candidates'
   median q, r = q/q̃ (no root; the thumb at the median, the corner on the thing read, R190). Members: r between ½ and
   2, one level either side of the corner (a writer's band, named: speeds within a factor √2 of the median, distances
   about 96 to 192 pc if the median member is at 136).

No parallax enters the selection. The parallaxes are kept for the check (P4).

**The reference (the DHV's route).** Babusiaux et al. 2018's Pleiades members (VizieR J/A+A/616/A10/tablea1a, Cluster
"Pleiades"), chosen with positions, parallaxes and proper motions together. Their DR2 source_ids are matched to DR3's
by equality (most are unchanged); the unmatched are counted.

A reproduction: membership by common proper motion, and the moving-cluster relation between proper motion and
parallax (Boss 1908; the classical moving-cluster method). The reading, bearing as the scale-free part and speed as
the part that carries distance, is ours.

## Known beforehand

- Babusiaux et al. 2018: 1,326 Pleiades members; mean (μα*, μδ) = (19.997, −45.548) mas/yr, ϖ = 7.364 mas, so the mean
  bearing (from +μα* toward +μδ) is −66.30° and the tangential speed 4.74 × 49.744 / 7.364 = 32.02 km/s.
- XMT run 1 (the same sky, the same centre).

## Data

- **Gaia DR3** `gaiadr3.gaia_source` within 5° of Alcyone (ra 56.871°, dec 24.105°): source_id, ra, dec, parallax,
  parallax_error, pmra, pmdec, phot_g_mean_mag; G < 18 and a five-parameter solution (pmra not null). ESA/Gaia/DPAC, CC
  BY-SA 3.0 IGO; ESA's archive TAP, in strips of declination.
- **Babusiaux et al. 2018**, table A1a, from VizieR's ASU service (the CfA mirror, as XMT).
- Cached outside the repository (PLM_CACHE); sha256 in the run's output.

## Predictions

- **P1 (the mode is the cluster).** The bearing slot holding the most stars contains, or neighbours, the published
  mean bearing −66.30°.
- **P2 (recovery).** Of Babusiaux's Pleiades members among the Gaia stars fetched, at least 80% are selected.
- **P3 (purity).** At least 85% of the stars selected are Babusiaux members.
- **P4 (the speed carries the distance).** Among the selected stars that are Babusiaux members with ϖ/σ_ϖ > 10:
  (a) the median of 4.74·|μ|/ϖ (the tangential speed; the root a writer's, named) is within 1 km/s of 32.02 km/s;
  (b) the slope of ln |μ| against ln ϖ (a least-squares line, a writer's) lies between 0.7 and 1.3, the moving-cluster
  relation's 1.
- **Reported, not predicted:** the counts; the bearing histogram's peak against its neighbours and the field's;
  the selected non-members (their parallaxes: field stars or members the reference left out); the missed members
  (their bearings and speeds); the bearings' spread among members (in degrees) against the speeds' spread (in
  levels); the result with the band set at r between ⅔ and 3/2 and at ¼ to 4.

## Kills

- **KPA:** the published bearing more than one slot from the mode's.
- **KPB:** recovery under 80%.
- **KPC:** purity under 85%.
- **KPD:** the median tangential speed off 32.02 km/s by more than 1 km/s, or the slope outside 0.7 to 1.3.

## Runs
