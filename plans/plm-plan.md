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

- **Run 1** (16 Dec 2026; `runs/plm/fetch.py`, `runs/plm/plm.py`, `runs/plm/run1.txt`). **Killed**: KPB, KPC and KPD
  killed, KPA not killed.
  - **Data.** Gaia DR3 within 5°, G < 18, five-parameter solutions: 197,234 stars. Babusiaux's Pleiades members: 1,326,
    of which 1,129 are among the stars fetched by equal source_id (the rest renamed between DR2 and DR3, fainter than
    G 18 in DR3, or outside 5°).
  - **P1 held, but not for the reason meant.** The mode is slot 209 (293.91° to 295.31°), next to the published
    293.70° in slot 208. It holds 2,851 stars, and its neighbours hold 2,728 and 2,499. The peak is broad: the field's
    own stars move the same way, the Sun's reflex motion at this place on the sky lying close to the cluster's
    bearing. Of the 8,078 candidates in the three slots only 935 are members.
  - **P2, P3 and P4 killed.** The candidates' median q is the field's (53.0 (mas/yr)², 7.28 mas/yr), not the
    cluster's; the members sit at 43.8 to 49.4 times it (16th to 84th percentile), far outside the band ½ to 2. The
    band picked 2,140 field stars (median parallax 0.73 mas) and no member: recovery 0%, purity 0%, nothing for P4.
  - **Reported.** The members' bearings spread over 292.45° to 294.85° (16th to 84th percentile, a half-width of
    1.20°); 194 of the 1,129 lie outside the three slots. Their speeds spread over 48.20 to 51.20 mas/yr, 0.087 of a
    level. Bands ⅔ to 3/2 and ¼ to 4: recovery 0% too.
  - **What it shows.** The design's fault, not the data's. The median belongs to whoever is most numerous, and in the
    cluster's bearing the field outnumbers the cluster seven to one. The cluster stands apart in speed: a spike some 46
    times the field's median q. Bearing alone does not separate it, because the field shares it.

- **Run 2's prediction** (written 16 Dec 2026 after run 1 and before run 2's script; a new run, run 1's predictions
  untouched). The fix reads the speed as the bearing was read, by parallax, and takes its mode instead of the median.
  It is set from run 1's reported numbers, which is why it is a new run.
  1. Candidates: the bearing mode's slot and two slots either side (±2.8°, against the members' half-width of 1.20°).
  2. Each candidate's r = q/q̃, q̃ the candidates' median q (the thumb at the median, as before), addressed by 7 reads
     of parallax on [0, ∞): 128 equal-heat slots, edges tan(jπ/256), K set after the thumb.
  3. The mode of the r slots is read as the cluster's speed. Members: candidates in the mode's slot and its two
     neighbours.
  - **Q1.** The r slot holding the most candidates contains the published speed's r, 49.744²/q̃.
  - **Q2.** Recovery at least 85% of the 1,129 members fetched.
  - **Q3.** Purity at least 85%.
  - **Q4.** As P4: the median 4.74·|μ|/ϖ within 1 km/s of 32.02, and the slope of ln |μ| on ln ϖ between 0.7 and 1.3,
    among selected members with ϖ/σ_ϖ > 10.
  - **Kills:** KQA (Q1 fails), KQB (recovery under 85%), KQC (purity under 85%), KQD (Q4 fails).

- **Run 2** (16 Dec 2026; `runs/plm/plm2.py`, `runs/plm/run2.txt`; post hoc `runs/plm/plm2_posthoc.py`,
  `run2-posthoc.txt`). **Killed**: KQC killed; KQA, KQB and KQD not killed.
  - **Q1 held.** Among the 12,983 candidates (1,121 of them members) the most-filled r slot is 126 (r from 40.7 to
    81.5), with 1,452 candidates against 111, 171 and 112 in slots 124, 125 and 127. The published speed's r, 52.5,
    lies in it. The field fills the slots near the corner, about evenly, and the cluster stands out as one spike far
    out.
  - **Q2 held.** 1,121 of the 1,129 members selected (99.29%). The 8 missed lie at bearings 289.1° to 291.1°, outside
    the five slots.
  - **Q3 killed.** 1,121 of 1,735 selected are members (64.61%).
  - **Q4 held.** Among the 1,121 selected members with ϖ/σ_ϖ > 10 the median 4.74·|μ|/ϖ is 31.90 km/s (published
    32.02), spread 31.35 to 32.46 (16th to 84th percentile). The slope of ln |μ| on ln ϖ is 0.864 (Spearman 0.767):
    the speed carries the distance, as the moving-cluster relation says, diluted a little by the parallaxes' errors.
  - **Reported, post hoc (no prediction).** Of the 614 selected non-members:
    - 21 lie within 1″ of a Babusiaux member whose DR2 source_id is not in DR3 (renamed);
    - 212 have parallaxes within 1 mas of the cluster's, 181 of them in slot 126 (stars that move and sit like
      members but are not in the list, which used all five parameters and its own cuts);
    - 381 are field stars by parallax (median 3.97 mas), 251 of them in the wide neighbouring slots 125 (r from 27.2 to
      40.7) and 127 (r above 81.5).

    Counting the renamed as members, purity is 65.82%; counting also the near-parallax stars in slot 126, 76.25%.
  - **What it shows.** Read as a pair, the motion finds the Pleiades:
    - the bearing's mode is the cluster's direction, though the field shares that bearing;
    - the speed's mode, read by parallax from the field's median, is the cluster's speed;
    - nearly every member is found (99.3%), and the selected members give the cluster's tangential speed to 0.1 km/s,
      with the speed tracking the parallax.

    It does not reach the purity predicted. Proper motion alone cannot separate stars that move like the cluster from
    stars that are in it. And the thumb at the field's median put the cluster far from the corner, where slots are
    wide (R1661: the read is focused at the corner, diffuse past it), so the neighbouring slots took in field stars.
    The series' own fix is a moved pivot, the thumb set again at the cluster's speed found by run 2 (parallax, R1665).
    It is not run here.

- **Run 3's prediction** (written 16 Dec 2026 after run 2 and its post hoc, before run 3's script; Tom: "if we are
  making progress, please proceed"). The pivot moved (R1665): the thumb set again at the cluster's speed that run 2
  found, so the cluster sits at the corner, where the read is focused (R1661). It is set from run 2's reported and
  post-hoc numbers, so it is a new run, not a test blind to them.
  1. Candidates: as run 2 (the bearing mode's slot and two either side).
  2. The new thumb: q̃₂, the median q of the candidates in run 2's speed mode (r slot 126).
  3. Each candidate's r₂ = q/q̃₂, by 7 reads of parallax (128 slots, edges tan(jπ/256), the corner at slot 64's lower
     edge, r₂ = 1). Members: r₂ in slots 57 to 70, edges tan(57π/256) = 0.840 to tan(71π/256) = 1.190, about a quarter
     level either side of the corner (speeds within about 9%).
  - **R1.** Recovery at least 95% of the 1,129 members fetched.
  - **R2.** Purity at least 75% (run 2: 64.61%).
  - **R3.** Selected non-members whose parallax lies 1 mas or more from 7.364 (field stars by parallax): at most 100
    (run 2: 381).
  - **R4.** As P4: the median 4.74·|μ|/ϖ within 1 km/s of 32.02, and the slope of ln |μ| on ln ϖ between 0.7 and 1.3.
  - **Kills:** KRA (recovery under 95%), KRB (purity under 75%), KRC (more than 100 field stars by parallax), KRD (R4
    fails).
  - **Not expected:** run 2's 212 stars at the cluster's parallax that the list leaves out move like members, so no
    cut on motion removes them; R2 is set below 85% for that reason.

- **Run 3** (16 Dec 2026; `runs/plm/plm3.py`, `runs/plm/run3.txt`). **None killed**: KRA, KRB, KRC, KRD not killed.
  - **The pivot moved.** The median q of the 1,452 candidates in run 2's speed mode is 2,463.2 (mas/yr)², a speed of
    49.63 mas/yr against the published 49.744. Read from there, the candidates pile about the corner: slots 60 to 66
    hold 66, 118, 169, 212, 203, 176 and 105, against about 20 to 40 further out on either side.
  - **R1 held.** 1,085 of 1,129 members selected (96.10%). Of the 44 missed, 8 lie outside the bearing slots and 36
    move more than about 9% faster or slower than the cluster.
  - **R2 held.** 1,085 of 1,312 selected are members (82.70%; run 2: 64.61%).
  - **R3 held.** 63 of the 227 selected non-members lie 1 mas or more from the cluster's parallax (run 2: 381). 164 lie
    within 1 mas: stars that sit and move like members and are not in the list.
  - **R4 held.** The median 4.74·|μ|/ϖ is 31.90 km/s (published 32.02), and the slope of ln |μ| on ln ϖ is 0.808
    (Spearman 0.745). The band about the corner now trims the speeds, and with them a little of the slope.
  - **What it shows.** One cycle of the series' read–write, done on a star cluster:
    - the read from the field's median found where the cluster was, far out where the read is diffuse;
    - the write moved the pivot there;
    - the read again from the new pivot holds the cluster at the corner, where the read is focused.

    The field stars caught fell from 381 to 63, purity rose from 65% to 83%, and recovery stayed at 96%. What is left
    is mostly stars that move and sit like members, which motion alone cannot separate from members, and which the
    reference list leaves out. The physics is the classical moving cluster: one space velocity, 31.9 km/s across the
    line of sight, the speed scaling with the parallax. A reproduction; the moved pivot as the route is the reading.

- **Run 4's prediction** (written 16 Dec 2026 after run 3 and before run 4's script; Tom: "Yes, write the PLM run 4 plan
  and run it"). Run 3 left 227 selected stars outside Babusiaux's list: 63 field stars by parallax and 164 that sit and
  move like members. Run 4 reads the parallax as a second moved pivot, and asks a second list made by another method
  whether the 164 are members. It is set from run 3's numbers, so it is a new run. The second list, Hunt & Reffert
  2023's Melotte 22 (VizieR J/A+A/673/A114/members, DR3 source_ids, HDBSCAN on five parameters; `runs/plm/fetch4.py`),
  was fetched before this was written: 1,721 rows, sha256 6a0700bc…; only its count and header were looked at.
  1. Run 3's selection, as run 3 (1,312 stars).
  2. The parallax's thumb: ϖ̃, the median parallax of run 3's selection. Each selected star with ϖ > 0 read as
     p = ϖ/ϖ̃ by 7 reads of parallax (128 slots, edges tan(jπ/256), the corner at p = 1). Members: p in slots 59 to 68,
     edges tan(59π/256) = 0.884 to tan(69π/256) = 1.131, about ±12% in distance (the cluster's depth across 5°, some
     ±8%, with the faint stars' parallax errors, some 2 to 4%, a writer's band, named). Stars with ϖ ≤ 0 are dropped.
  3. Members are also matched by position: a selected star within 1″ of a Babusiaux member whose DR2 source_id is not in
     DR3 counts as that member (renamed).
  - **S1.** Recovery at least 93% of the 1,129 members fetched (run 3: 96.10%).
  - **S2.** Selected non-members 1 mas or more from 7.364: at most 15 (run 3: 63).
  - **S3.** Of the selected stars in neither Babusiaux's list (by source_id or the 1″ match), at least half are in Hunt &
     Reffert's (any probability).
  - **S4.** Purity against the two lists together (a star counts as a member if either list holds it) at least 95%.
  - **Kills:** KSA (recovery under 93%), KSB (more than 15 field stars by parallax), KSC (S3 fails), KSD (purity under
    95% against both lists).
  - **Reported, no prediction:** purity against Babusiaux's list alone (at most about 1,085/1,249 = 87% if the 164 stay);
    the unlisted stars' magnitudes against the members'; Hunt & Reffert's probabilities for them; recovery of Hunt &
    Reffert's members within the 5° field.

- **Run 4** (16 Dec 2026; `runs/plm/fetch4.py`, `runs/plm/plm4.py`, `runs/plm/run4.txt`; post hoc
  `runs/plm/plm4_posthoc.py`, `run4-posthoc.txt`). **None killed**: KSA, KSB, KSC, KSD not killed.
  - **The parallax's pivot.** The median parallax of run 3's 1,312 is 7.361 mas (135.9 pc). Read from there the
    selection piles about the corner: slots 60 to 66 hold 18, 59, 130, 390, 405, 143 and 65; 50 lie below slot 54 and
    5 above 73. No star has ϖ ≤ 0.
  - **S1 held.** 1,085 of 1,129 members kept (96.10%, as run 3): the parallax band dropped no member run 3 held. With
    the 21 renamed (1″ from a member whose DR2 source_id is not in DR3), 1,105 of 1,150.
  - **S2 held.** No selected non-member lies 1 mas or more from 7.364 (run 3: 63). The band dropped 66 of run 3's
    non-members, 3 of them in Hunt & Reffert's list.
  - **S3 held.** 140 selected stars are in neither Babusiaux list; Hunt & Reffert hold 129 of them (92.1%).
  - **S4 held.** 1,234 of 1,245 selected are in one list or the other (99.12%).
  - **Reported.** Purity against Babusiaux alone 88.76% (by source_id alone 87.15%); against Hunt & Reffert alone
    98.31%. The unlisted are not faint: median G 14.83 against the listed members' 15.98, parallax/error median 92 against
    131, none under 10. Hunt & Reffert give the 129 a median probability 0.435 (55 above 0.5, 3 above 0.9). 11 are in
    neither list (median parallax 7.33 mas). Of Hunt & Reffert's members fetched, 1,224 of 1,370 selected (89.34%), and
    926 of their 930 with probability above 0.5. Tangential speed of the selected listed members 31.89 km/s.
  - **Post hoc (no prediction).** The unlisted lie as the members do, concentrated to the centre (median 1.22° from it
    against the members' 1.40°; 61 within 1°), so they are not a halo the older list missed. Why Babusiaux's cuts leave
    them out is not measured here.
  - **What it shows.** A second cycle: the speed's pivot held the cluster at the corner of its motion, the parallax's
    pivot holds it at the corner of its distance, and the field stars left fall from 63 to none. What remains is what
    two lists made by other methods disagree about: 129 of the 140 stars outside the older list are in the newer one,
    mostly at its lower probabilities, and 11 in neither. Against both, the route's selection is 99% members. A
    reproduction (membership from proper motion and parallax); the two moved pivots as the route are the reading.
