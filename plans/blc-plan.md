# BLC: the Pleiades route, frozen, run blind on two other clusters

*Plan, predictions and kills written 16 December 2026, before the run's script and before the stars were fetched
(Claude; Tom: "Run blind clusters", to "Shall I write the plan for the blind run on Praesepe and α Persei, with the
route frozen, and run it?"). The code was checked free first (no `plans/blc-plan.md`, no `runs/blc/`, no BLC in SPN).
Only Hunt & Reffert 2023's cluster table rows for the two clusters were looked at (centre, radii, mean motion and
parallax), to point the cones and to write the references below. Nothing above the "Runs" line is edited after a run.*

## The question

PLM found the Pleiades from Gaia DR3 by a route built over four runs (`plans/plm-plan.md`): the bearing's mode, the
speed's mode read from the field's median, the pivot moved to the cluster's speed, the pivot moved to the cluster's
parallax. Each run's prediction was set from the last run's numbers on the same data, so run 4's 99% purity says in part
how well the route was fitted to the Pleiades. Does the route, frozen, find other clusters it was never fitted to?

## The route, frozen (exactly PLM runs 3 and 4; `runs/plm/plm3.py`, `plm4.py`)

1. **Bearing slots.** Each star's (μα*, μδ) bearing by quadrant and 6 reads of PBY's parallax recurrence on the slope:
   256 slots of 1.40°.
2. **Candidates.** The most-filled bearing slot and two either side.
3. **The speed's mode.** Each candidate's r = q/q̃ (q = μα*² + μδ², q̃ the candidates' median), by 7 reads (128 slots,
   edges tan(jπ/256)); the most-filled r slot is the cluster's speed.
4. **The pivot moved to the speed.** q̃₂ the median q of the candidates in that slot; r₂ = q/q̃₂ by 7 reads; kept: slots
   57 to 70.
5. **The pivot moved to the parallax.** ϖ̃ the median parallax of what step 4 kept; p = ϖ/ϖ̃ by 7 reads (stars with
   ϖ ≤ 0 dropped); kept: slots 59 to 68. These are the members.

No threshold, slot range or count is changed. PLM run 3's assertion that the speed's mode is slot 126 is not carried:
the route takes whatever slot is most filled.

**The data, as PLM's.** Gaia DR3, G < 18, five-parameter solutions, in a cone about Hunt & Reffert's centre. The cone's
radius is PLM's 5° scaled by distance, 5° × ϖ_HR/7.361 (the same physical size as the Pleiades' cone), a writer's
choice, named:

| Cluster | Centre (RA, Dec) | Radius | HR mean (μα*, μδ) | HR ϖ | Bearing | 4.74·|μ|/ϖ |
| --- | --- | --- | --- | --- | --- | --- |
| Praesepe (NGC 2632) | 130.088°, +19.666° | 3.67° | (−35.943, −12.903) mas/yr | 5.404 mas | 199.75° | 33.50 km/s |
| α Persei (Melotte 20) | 51.332°, +49.119° | 3.90° | (+22.918, −25.463) mas/yr | 5.741 mas | 311.99° | 28.28 km/s |

**The reference.** Hunt & Reffert 2023's members of each (VizieR J/A+A/673/A114/members, DR3 source_ids, with a
probability), the list that held 98.3% of PLM run 4's selection. α Persei lies at b ≈ −7°, in a crowded field; Praesepe
at b ≈ +32°, in a sparse one. α Persei is the harder test.

## Predictions (each cluster separately)

- **B1.** The bearing's mode lies in the slot of HR's mean bearing or one beside it.
- **B2.** Recovery: at least 90% of the HR members with probability above 0.5 among the stars fetched are selected
  (Pleiades, run 4: 926 of 930).
- **B3.** Purity: at least 90% of the selected are HR members, any probability (Pleiades, run 4: 98.3%).
- **B4.** Among the selected with ϖ/σ_ϖ > 10, the median 4.74·|μ|/ϖ within 1 km/s of the table's value above.

**Kills:** for Praesepe KBP1 to KBP4, for α Persei KBA1 to KBA4, each the failure of B1 to B4. A failure says which
step was fitted to the Pleiades; it is not repaired in this run.

**Reported, no prediction:** the speed's mode slot and its neighbours; the counts after each step; recovery of all HR
members fetched; where the selected non-members lie in parallax.

A reproduction if it holds (membership from proper motion and parallax); the route as frozen is the reading.

## Runs

- **Run 1** (16 Dec 2026; `runs/blc/fetch.py`, `runs/blc/blc.py`, `runs/blc/run1.txt`; post hoc `runs/blc/blc_posthoc.py`,
  `run1-posthoc.txt`). **Praesepe: none killed. α Persei: all four killed** (KBA1 to KBA4).
  - **Data.** Praesepe's cone 67,541 stars, 892 of Hunt & Reffert's 1,314 members among them (666 with probability
    above 0.5). α Persei's cone 399,155 stars, 652 of their 938 (530 above 0.5).
  - **Praesepe, B1 held.** The bearing's mode is slot 142 (853 stars), the slot of HR's mean bearing, 199.75°.
  - **Praesepe, the steps.** The speed's mode is r slot 121 (629 candidates against 101 and 181 beside it), the slot of
    HR's speed. The pivot moved to the speed reads 38.01 mas/yr (HR 38.19), keeping 858; moved to the parallax, 5.401 mas
    (HR 5.404), keeping 814.
  - **Praesepe, B2 held.** 663 of the 666 members above 0.5 selected (99.55%); the 3 missed lie outside the bearing slots.
  - **Praesepe, B3 held.** 806 of 814 selected are HR members (99.02%); the other 8 sit within 1 mas of the cluster's
    parallax.
  - **Praesepe, B4 held.** 33.45 km/s against HR's 33.50.
  - **α Persei, B1 killed.** The bearing's mode is slot 208 (292.5° to 293.9°, 4,658 stars), 13 slots from HR's mean
    bearing (311.99°, slot 221). No HR member is among the candidates, so every later step reads the field: the speed's
    mode is the last slot, the parallax's pivot 3.512 mas against 5.741, 10 stars selected, none a member (B2, B3 killed),
    their speed 49.11 km/s against 28.28 (B4 killed).
  - **Post hoc (no prediction).** At α Persei's latitude (b ≈ −7°) the field fills every bearing slot nearly evenly, about
    4,000 to 4,660 a slot over a wide arc (the field's median slot 955), and the cluster adds at most 196 members to a
    slot of 4,334, less than the field's own spread from slot to slot. In Praesepe's sparse field the cluster's 299
    make the slot of 853 the mode. Among the stars faster than 20 mas/yr, α Persei's bearing mode is slot 222, the one
    holding most members.
  - **What it shows.** The route is not merely fitted to the Pleiades: on Praesepe, never seen, it gives 99.6% recovery
    and 99.0% purity with no setting changed. It fails where its first read is a count the field can win: the bearing's
    mode assumes the cluster outnumbers the field's own scatter in some slot. In the Pleiades the field shared the
    cluster's bearing and helped; in α Persei it buries it. The order of the reads matters there: speed then bearing
    would find α Persei's slot (post hoc above), but that is a new route and a new run, not this one.

- **Run 2's prediction** (written 16 Dec 2026 after run 1 and its post hoc, before run 2's script; Tom: "Run BLC run
  2"). Run 1's first read, the bearing's mode, is a count the field wins in α Persei. Run 2 changes that one read: the
  first read is a word of two parts, the bearing and the speed together, and its mode. Everything after is frozen as in
  run 1. It is set after run 1's post hoc (which showed α Persei's slot among fast stars, with a writer's cut at 20
  mas/yr not used here), so it is not blind on α Persei; it is blind on nothing it changes elsewhere, and it is run on
  all three clusters so that a fix for one is checked on the others.
  1. **The word.** Each star's bearing slot (6 reads, 256 slots, as before) and its speed slot: r₀ = q/q̃₀, q̃₀ the median
     q of every star in the cone (the field's thumb), by 7 reads (128 slots, edges tan(jπ/256)). The word is the pair of
     slots, 256 × 128 cells.
  2. **The mode.** The most-filled cell; its bearing slot is the bearing's mode. No cut on speed is set by hand: the
     cluster is a spike in both parts at once, the field spread in both.
  3. to 5. As run 1 (candidates the bearing slot ±2, the speed's mode from the candidates' median, the pivot moved to
     the speed, slots 57 to 70, the pivot moved to the parallax, slots 59 to 68).
  - The clusters: Praesepe and α Persei as run 1, and the Pleiades on PLM's cone (`/tmp/plm-cache/gaia.csv`, 5°), all
    checked against Hunt & Reffert 2023's members (for the Pleiades `hr23.tsv`, PLM run 4's), reference motions from
    their cluster table: Pleiades (Melotte 22) (+19.955, −45.457) mas/yr, ϖ 7.378 mas, bearing 293.70°, 4.74·|μ|/ϖ =
    31.89 km/s; Praesepe and α Persei as run 1's table.
  - **C1.** The word's bearing slot is HR's mean bearing's slot or one beside it.
  - **C2.** Recovery of HR members with probability above 0.5 among the stars fetched at least 90%.
  - **C3.** Purity against HR, any probability, at least 90%.
  - **C4.** The median 4.74·|μ|/ϖ of the selected with ϖ/σ_ϖ > 10 within 1 km/s of the reference.
  - **Kills:** KCL1 to KCL4 (Pleiades), KCP1 to KCP4 (Praesepe), KCA1 to KCA4 (α Persei).
  - **Reported:** the winning cell and its count against the next cells; for α Persei, the counts after each step and
    where the missed members are dropped.

- **Run 2** (16 Dec 2026; `runs/blc/blc2.py`, `runs/blc/run2.txt`). **None killed**: KCL1 to KCL4, KCP1 to KCP4, KCA1 to
  KCA4 not killed.
  - **The word's mode.** In every cone the fullest cell of (bearing, speed) is the cluster's: the Pleiades (208, 127)
    with 516 stars, 461 of them HR members; Praesepe (142, 124) with 199, 185 members; α Persei (222, 127) with 432,
    196 members, the next cells (221, 127) 379 and (220, 127) 288. The field, spread in both parts, fills no cell as
    full. Each bearing slot is HR's or, for α Persei, one beside it (222 against 221).
  - **The steps after, as run 1.** The pivot at the speed: Pleiades 49.63 mas/yr (HR 49.64), Praesepe 38.01 (38.19),
    α Persei 33.28 (34.26). At the parallax: 7.361 mas (7.378), 5.401 (5.404), 5.696 (5.741).
  - **Recovery of HR members above probability 0.5:** Pleiades 930 of 930 (100%), Praesepe 663 of 666 (99.55%), α
    Persei 498 of 530 (93.96%).
  - **Purity against HR:** 98.01%, 99.02%, 96.51%. Every selected non-member in all three lies within 1 mas of the
    cluster's parallax.
  - **Tangential speed:** 31.90 against 31.89, 33.45 against 33.50, 28.31 against 28.28 km/s.
  - **Reported.** Praesepe's selection is run 1's exactly (the same bearing slot). Of α Persei's 32 missed members, 28
    lie outside the five bearing slots: nearer and larger on the sky, its bearings spread wider than ±2.8°.
  - **What it shows.** One read changed, the first: a count of one part, which the crowded field wins, made a count of
    two parts at once, which it does not. The cluster is compact in both bearing and speed and the field is spread in
    both, so the two-part word's mode is the cluster in a sparse field and a crowded one alike, with nothing set by
    hand. The rest of the route, two moved pivots, is unchanged and finds all three. The run is not blind on α Persei
    (set after run 1's post hoc), and it holds on the two clusters it was also run on. A reproduction (membership from
    proper motion and parallax); the word and the moved pivots as the route are the reading.

- **Run 3's prediction** (written 16 Dec 2026 after run 2 and before run 3's data were fetched; Tom: "Run BLC run 3").
  Run 2's route, frozen in every part (`runs/blc/blc2.py`'s `route2`: the word's mode, the bearing slot ±2, the speed's
  mode from the candidates' median, the pivot moved to the speed, slots 57 to 70, the pivot moved to the parallax, slots
  59 to 68), run blind on four clusters it has not seen. Only Hunt & Reffert's cluster table rows were looked at, to
  point the cones (5° × ϖ_HR/7.361, as before) and to write the references:

  | Cluster | Centre (RA, Dec) | Radius | HR mean (μα*, μδ) | HR ϖ | Bearing | 4.74·|μ|/ϖ | HR N |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | IC 2602 | 160.973°, −64.393° | 4.48° | (−17.775, +10.669) | 6.600 | 149.03° | 14.89 km/s | 638 |
  | IC 2391 | 130.260°, −53.042° | 4.50° | (−24.797, +23.267) | 6.622 | 136.82° | 24.34 km/s | 376 |
  | NGC 2516 | 119.521°, −60.793° | 1.65° | (−4.634, +11.226) | 2.427 | 112.43° | 23.72 km/s | 3,784 |
  | Coma Berenices (Melotte 111) | 186.017°, +26.423° | 7.95° | (−12.155, −8.855) | 11.709 | 216.08° | 6.09 km/s | 271 |

  - **D1 to D4**, for each cluster: as run 2's C1 to C4 (the word's bearing slot HR's or one beside it; recovery of HR
    members above probability 0.5 at least 90%; purity against HR at least 90%; the median 4.74·|μ|/ϖ within 1 km/s).
  - **Kills:** KD1x to KD4x, x = a (IC 2602), b (IC 2391), c (NGC 2516), d (Coma Berenices): 16 in all.
  - **Expected strains, written before (not kills):** IC 2602 and IC 2391 lie near the plane (b ≈ −5° and −7°), in
    crowded fields as α Persei; IC 2602's speed (20.7 mas/yr) is slow enough that the field may share its cell. NGC 2516
    is far (412 pc), its proper motion small (12.1 mas/yr) and its field crowded: the speed's step is where it may fail.
    Coma Berenices is near (85 pc) and wide (7.95°): its bearings spread over more than ±2 slots, where α Persei lost 28
    members, and its speed (15 mas/yr) is slow, its 6.1 km/s barely apart from the field's own drift.
  - **Reported:** the word's five fullest cells; the steps' counts; where missed members are dropped.

- **Run 3** (17 Dec 2026; `runs/blc/fetch3.py`, `runs/blc/blc3.py`, `runs/blc/run3.txt`). **NGC 2516 none killed; IC
  2602, IC 2391 and Coma Berenices all four killed** (KD1c to KD4c not killed; KD1a to KD4a, KD1b to KD4b, KD1d to
  KD4d killed). The route frozen as written; nothing changed between the prediction and the run.
  - **NGC 2516.** The word's fullest cell (80, 98), 91 stars, 79 of them HR members, HR's own fullest cell; bearing
    slot 80 beside HR's 79. The pivot at the speed 12.25 mas/yr (HR 12.14), at the parallax 2.397 mas (2.427).
    Recovery 1,029 of 1,131 (90.98%), 99 of the 102 missed outside the five bearing slots; purity 1,336 of 1,353
    (98.74%), all 17 strays within 1 mas of the cluster's parallax; 23.78 against 23.72 km/s. The speed's step, where
    the strain was expected, held.
  - **IC 2602 and IC 2391.** The word's fullest cell is the field's: IC 2602 (111, 56) with 3,155 stars, none members,
    in a cone of 2,605,962; IC 2391 (93, 46) with 734, none members, in 1,093,127. The clusters' own fullest cells
    hold 42 members among 249 stars (105, 119) and 92 among 181 (97, 125): compact and apart from the field in both
    parts, but outnumbered. The field's cells lie at slow speeds, its distant stars bunched. Every step after reads
    the field: 0 members recovered, 0% purity, 145.46 and 122.52 km/s. Of the missed members 274 of 300 and 211 of 236
    lie outside the bearing slots.
  - **Coma Berenices.** The word's fullest cell (151, 1), 54 stars, none members, in the slowest speed slot, in a cone
    of 125,325 stars far from the plane (b ≈ +84°). The cluster's own fullest cell (153, 65) holds 8 members among 15:
    near (85 pc) and wide (7.95°), its 271 members spread over many cells in both parts. The parallax's step keeps no
    star.
  - **What it shows.** The two-part word's mode is the cluster where the cluster outnumbers the field's fullest cell;
    it is a count, not a contrast. Run 2's three and NGC 2516 are rich or compact enough (hundreds of members in one
    cell); IC 2602 and IC 2391 are poor in a crowded field, and Coma poor and spread in a sparse one. The radius
    scaled by parallax widens the cone for the near, which adds field and spreads the cluster at once. The expected
    strains named the crowded field (IC 2602, IC 2391) and the slow, wide Coma; they named NGC 2516's speed step,
    which held. The kills stand; a fix is a run of its own.
  - **The members not fetched** (checked 17 Dec 2026 against the archive by source_id; `runs/blc/blc3_missing.py`, `run3-missing.txt`): every HR member absent from a
    cone lies outside its radius or has G ≥ 18, the query's two cuts (IC 2602 128 and 40, IC 2391 40 and 41, NGC 2516
    490 and 1,636, Coma 109 and 11); none was lost in transfer.
  - **The data's transfer** (16 Dec 2026). The first fetch's IC 2602 and IC 2391 cones were cut short with no error,
    at multiples of 8,192 lines (strips of exactly 8,193 rows), by the session's proxy; a preview on them was
    discarded. `fetch3.py` now keeps a strip only when its rows equal the archive's own COUNT(*) for it, asks again
    when short, and halves the strip on a timeout. `runs/blc/verify.py` checked the earlier cones the same way, strip
    by strip: PLM's Pleiades (197,234), Praesepe (67,541), α Persei (399,155) and NGC 2516 (60,669) all whole, so
    PLM's and BLC's earlier runs stand.

- **Run 4's prediction** (written 17 Dec 2026 after run 3 and before any script for it; Tom: "yes", to writing the run
  4 plan). Run 3 showed the word's mode is a count, not a contrast: it takes the fullest cell, and where the field's
  slow, distant stars bunch the field's cell is fullest even when the cluster is compact and apart. Two reads change,
  the rest is frozen:
  1. **The first read, a contrast.** The word as run 2's (bearing slot × speed slot about the whole cone's median q,
     256 × 128 cells). For each cell, n its count and m the median count of the 16 cells on the ring two cells out
     (the border of the 5 × 5 block about it; bearings wrap, speed slots outside 0 to 127 are left out of the ring).
     The cell kept is the one with the largest (n − m)/√(n + m): the balance beam's tilt (n − m)/(n + m), the cell
     weighed against its surroundings, times the root of the load, so a large cell's chance excess does not outweigh a
     small cell's clear one; one root a cell. The ring skips the eight cells touching, so a cluster spread over
     neighbouring cells is not weighed against itself.
  2. **The candidates, about the kept cell in both parts.** The stars in the 5 × 5 block about the kept cell (bearing
     slot ±2 and speed slot ±2), not the bearing's ±2 slots alone: in run 3 every bearing band about a near cluster
     held hundreds of thousands of field stars, whose speed mode the next read would take.
  3. to 5. As run 2 (the speed's mode from the candidates' median, the pivot moved to the speed, slots 57 to 70, the
     pivot moved to the parallax, slots 59 to 68).
  - **The clusters:** all seven already fetched, with the cones and members as in runs 2 and 3 (the Pleiades on PLM's
    cone and `hr23.tsv`; Praesepe and α Persei as run 1; IC 2602, IC 2391, NGC 2516 and Coma Berenices as run 3), each
    cone already checked whole against the archive's count. **Not blind on any**: the change is made after seeing run
    3. Run 2's three and NGC 2516 test that the change loses nothing the count found; IC 2602, IC 2391 and Coma test
    whether it finds what the count lost. A blind test of the changed route, on clusters none of the runs has seen, is
    a run of its own after this one.
  - **E1 to E4**, for each cluster: as run 3's D1 to D4 (the kept cell's bearing slot HR's or one beside it; recovery
    of HR members above probability 0.5 at least 90%; purity against HR at least 90%; the median 4.74·|μ|/ϖ of the
    selected with ϖ/σ_ϖ > 10 within 1 km/s of the reference).
  - **Kills:** KE1x to KE4x, x = p (Pleiades), r (Praesepe), s (α Persei), a (IC 2602), b (IC 2391), c (NGC 2516), d
    (Coma Berenices): 28 in all.
  - **Prediction:** none killed on the Pleiades, Praesepe, α Persei, NGC 2516 and IC 2391. No prediction either way on
    IC 2602 and Coma Berenices beyond the strains below. The cluster's cell stands far above its ring (IC 2391's own
    cell 181 stars, 92 members, at a speed the field barely reaches), while the field's fullest cells sit in a smooth
    hump whose ring is nearly as full.
  - **Expected strains, written before (not kills):** IC 2602's own cell holds 42 members among 249 stars, so the
    field is dense even at its speed and its excess over the ring may be no larger than the field's chance peaks
    across 32,768 cells. Coma's members are spread by its nearness over many cells (its fullest 8 members among 15),
    so its excess is small in every cell, and its bearing and speed may each spread beyond ±2 slots (perspective over
    7.95°). α Persei lost 28 members beyond ±2 bearing slots in run 2, and the speed band now cuts as well, so its
    recovery may fall toward 90%. A large cell at the speed slots' ends (slot 0 or 127) has a ring of only nine cells,
    which may raise or lower its m.
  - **Reported:** for each cone the kept cell and its n, m and score against the next four; where the count's mode
    stood; the steps' counts; where missed members are dropped.

- **Run 4** (17 Dec 2026; Tom: "Run BLC run 4"; `runs/blc/blc4.py`, `runs/blc/run4.txt`). **The Pleiades, Praesepe and
  α Persei none killed; IC 2391 KE2 to KE4 killed (KE1 not); NGC 2516 KE2 killed; IC 2602 and Coma Berenices all four
  killed.** The prediction (none killed on five) is wrong on NGC 2516 and IC 2391. The script as the plan reads; one
  fault fixed before any result was read (a name, K, not carried from `blc2.py`; the bearing slots written as 256).
  - **Run 2's three hold.** The contrast keeps the count's own cell in each (Pleiades (208, 127) n 516, m 46, score
    19.83; Praesepe (142, 124) 199, 9, 13.17; α Persei (222, 127) 432, 132, 12.63). Recovery 100%, 99.55%, 94.72%;
    purity 98.02%, 99.02%, 96.56%; tangential speeds within 0.03 km/s.
  - **The contrast finds IC 2391.** The count's mode (93, 46), 734 stars against a ring of 627, scores 2.90; the
    cluster's cell (97, 125), 181 stars, 92 members, against 81, scores 6.18 and is kept, in HR's bearing and speed
    slots. The pivot at the speed, 33.92 mas/yr against HR's 34.00. **Then the parallax's read fails:** the speed's
    step keeps 636 stars, 272 of them members, and the pivot moved to their median parallax, 3.826 mas (HR 6.622), is
    the field's; 234 of 236 members are dropped at the parallax. The same flaw as the first read's, a count where the
    field outnumbers the cluster, met one read later.
  - **NGC 2516 loses members to the speed band.** The kept cell (79, 99), beside the count's (80, 98); 197 of the 293
    missed lie inside the bearing slots but outside the speed slots ±2. Recovery 74.09% (run 3 90.98%); purity 98.85%;
    23.86 against 23.72 km/s. The speed slots are equal in heat, not in speed: about the cone's median (slot 64) a
    slot is 1.2% in |μ|, at NGC 2516's slot 98 1.9%, at IC 2602's 119 6.1%, at IC 2391's 125 22%. Five slots about NGC
    2516 span about ±0.56 mas/yr of its 12.1, narrower than its members' spread; for the fast clusters, out in the
    slots' far reach, they are wide. The strain was written for α Persei's speed band, which held (its 28 missed all
    outside the bearing slots, as in run 2).
  - **IC 2602 and Coma Berenices: the contrast does not single them out.** IC 2602's cell (105, 119) scores 4.21 (249
    against 163.5), below the field's chance peaks (5.54, at (111, 53): 3,008 against 2,593.5). Coma's cell (153, 65)
    scores 1.00 (15 against 10), the field's slowest edge (151, 1) 5.33 (54 against 11, on a ring of nine). As the
    strains wrote.
  - **What it shows.** Weighing a cell against its ring, the beam's tilt times the root of the load, finds a cluster
    the count lost when the cluster's cell stands clear of its ring (IC 2391), and keeps every cell the count found.
    It does not find a cluster whose excess is within the field's chance (IC 2602) or spread thin by nearness (Coma).
    Two faults lie past the first read: the parallax's pivot is a median, a count, and a field that outnumbers the
    cluster after the speed's step moves it; and a band of slots has a width in speed set by where the cluster sits in
    the address, fine near the median and coarse far out, so a band of fixed count is too narrow for a slow cluster.
    The kills stand; a fix is a run of its own.

- **Run 5's prediction** (written 17 Dec 2026 after run 4 and before any script for it; Tom: "Write the run 5 plan and
  run it"). Run 4 found two faults past the first read, and run 5 changes those two reads; the first read (run 4's
  contrast) and the speed's step stay as run 4:
  1. **The first read:** as run 4 (the word's cell kept by (n − m)/√(n + m), m the median of the ring two cells out).
  2. **The candidates, a band in speed, not in slots.** The stars in the kept cell's bearing slot ±2 whose speed, read
     from the pivot moved to the kept cell's median q, lies in slots 57 to 70 of `address(q/q_cell, 7)`: the corner's
     slots, so the band is the same in speed for every cluster, |μ| from 0.917 to 1.090 times the cell's, wherever the
     cell sits in the whole cone's address. This is the route's own move (the pivot moved to the speed), made at the
     second read; in run 4 a band of five slots was 1.9% a slot in |μ| at NGC 2516's speed and 22% at IC 2391's.
  3. **The speed's step:** as run 4 (the speed's mode about the candidates' median, the pivot moved there, slots 57 to
     70).
  4. **The parallax's read, a contrast.** The stars kept with positive parallax are laid on `address(ϖ/ϖ̃, 7)`, ϖ̃
     their median. For each slot, n its count and m the median of the four slots two and three away on either side
     (slots outside 0 to 127 left out); the slot kept is the one with the largest (n − m)/√(n + m), as the first read.
     The pivot is moved to the median parallax of the stars in the kept slot and its two neighbours, and the stars in
     slots 59 to 68 about it are kept, as before (ϖ from 0.884 to 1.131 times the pivot's). In run 4 the median of 636
     stars of which 272 were members was the field's.
  - **The clusters:** the seven of run 4, the same cones and members. Not blind on any. A blind test, on clusters no
    run has seen, follows as a run of its own with the route frozen.
  - **F1 to F4**, for each cluster: as run 4's E1 to E4. **Kills:** KF1x to KF4x, x = p, r, s, a, b, c, d as run 4: 28
    in all.
  - **Prediction:** none killed on the Pleiades, Praesepe, α Persei, IC 2391 and NGC 2516. IC 2602 and Coma Berenices
    all four killed: their first read is run 4's, unchanged and deterministic, and it kept the field's cell in both,
    so every step after reads the field; they are kept in the run as a check that nothing else moves.
  - **Expected strains, written before (not kills):** NGC 2516's bearing: in run 4, 96 of its 1,131 members lay
    outside the kept cell's five bearing slots, so recovery can reach at most about 91.5% and any further loss at the
    speed or the parallax brings it under 90%. IC 2391's parallax: its members are 272 of 636 after the speed's step,
    and the field's parallax spread is broad; if the field fills a slot near its own median more than the cluster
    fills its own over its ring, the contrast picks the field. The speed's band at 57 to 70 about the cell (±9% in
    |μ|) is wider than run 4's for the slow and narrower for the fast: the Pleiades (slot 127 in run 4, 22% and more a
    slot) may lose members whose speeds lie more than 9% from the cell's median.
  - **Reported:** the kept cell; the candidates and their members; the parallax slot kept, its n, m and score against
    the next four, and the slot the median would have given; where missed members are dropped.

- **Run 5** (17 Dec 2026; `runs/blc/blc5.py`, `runs/blc/run5.txt`). **As predicted: none killed on the Pleiades,
  Praesepe, α Persei, IC 2391 and NGC 2516; IC 2602 and Coma Berenices all four killed.** The script as the plan
  reads; nothing changed between the prediction and the run.
  - **IC 2391 found.** The kept cell as run 4's; the band in speed keeps 627 stars, 272 of them members, at 34.25
    mas/yr (HR 34.00). The parallax's median, 3.907 mas, is the field's, as in run 4; the contrast keeps slot 84
    instead (140 stars against a median of 7.5, score 10.91; the next 5.85), and the pivot moved there is 6.610 mas
    (HR 6.622). Recovery 234 of 236 (99.15%), purity 272 of 284 (95.77%), 24.39 against 24.34 km/s; the 12 strays lie
    within 1 mas of its parallax.
  - **NGC 2516 back over 90%.** The band in speed keeps 1,341 of the 1,387 members in the bearing slots (run 4's five
    slots kept 1,041). Recovery 1,026 of 1,131 (90.72%), 96 of the 105 missed outside the bearing slots, as the strain
    said; purity 99.02%; 23.70 against 23.72 km/s.
  - **Run 2's three hold:** recovery 99.78%, 99.40%, 94.72%; purity 97.98%, 98.99%, 96.88%; tangential speeds within
    0.06 km/s. Where the cluster outnumbers the field after the speed's step the contrast keeps the median's own slot
    (64), so nothing moves. The Pleiades lose 2 members at the speed's step, not at the band.
  - **IC 2602 and Coma Berenices** read the field from the first read on, as run 4, and keep no member.
  - **What it shows.** With every read that chose a place made a contrast (the cell against its ring, the parallax
    slot against its neighbours) and every band set about a moved pivot (the corner's slots, the same width in speed
    and in parallax for every cluster), the route finds five of seven clusters at 91% to 100% recovery and 96% to 99%
    purity, with nothing set by hand per cluster. The two it misses are lost at the first read: IC 2602's excess is
    within the field's chance and Coma's members are spread thin. Not blind: the route is now frozen for a blind run
    on clusters none of the runs has seen. A reproduction (membership from proper motion and parallax); the contrast
    as the beam's tilt and the moved pivots as the route are the reading.

- **Run 6's prediction, the blind run** (written 17 Dec 2026 after run 5 and before run 6's stars were fetched; Tom:
  "Write the blind run plan and run it"). Run 5's route, frozen in every part (`runs/blc/blc5.py`'s `route5`, taken
  unchanged: the first read a contrast, the candidates a band in speed about the kept cell, the speed's step, the
  parallax's read a contrast, slots 59 to 68), run on six clusters no run has seen. They were chosen from Hunt &
  Reffert's cluster table alone, to span latitude, distance, richness and speed, among clusters whose cones (5° ×
  ϖ_HR/7.361, as before) hold well under IC 2391's 1.1 million stars at G < 18 (sized from runs 3's densities:
  whole-cone counts time out at the archive). No member list was looked at; the table's rows give the cones and the
  references:

  | Cluster | Centre (RA, Dec) | b | Radius | HR mean (μα*, μδ) | HR ϖ | Bearing | 4.74·|μ|/ϖ | HR N |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | Blanco 1 | 0.915°, −30.011° | −79.1° | 2.87° | (+18.725, +2.593) | 4.232 | 7.88° | 21.17 km/s | 841 |
  | NGC 2547 | 122.533°, −49.195° | −8.6° | 1.75° | (−8.568, +4.331) | 2.574 | 153.19° | 17.68 km/s | 675 |
  | NGC 3532 | 166.394°, −58.694° | +1.4° | 1.42° | (−10.402, +5.229) | 2.088 | 153.31° | 26.44 km/s | 3,414 |
  | NGC 2682 (M67) | 132.850°, +11.817° | +31.9° | 0.78° | (−10.965, −2.906) | 1.150 | 194.84° | 46.75 km/s | 1,844 |
  | Ruprecht 147 | 289.141°, −16.269° | −12.8° | 2.22° | (−0.949, −26.672) | 3.275 | 267.96° | 38.63 km/s | 279 |
  | NGC 6633 | 276.805°, +6.559° | +8.4° | 1.73° | (+1.204, −1.804) | 2.540 | 303.73° | 4.05 km/s | 515 |
  - **G1 to G4**, for each cluster: as run 5's F1 to F4 (the kept cell's bearing slot HR's or one beside it; recovery
    of HR members above probability 0.5 at least 90%; purity against HR at least 90%; the median 4.74·|μ|/ϖ of the
    selected with ϖ/σ_ϖ > 10 within 1 km/s of the reference).
  - **Kills:** KG1x to KG4x, x = e (Blanco 1), f (NGC 2547), g (NGC 3532), h (NGC 2682), i (Ruprecht 147), j (NGC
    6633): 24 in all.
  - **Prediction:** none killed on Blanco 1, NGC 2547, NGC 3532, NGC 2682 and Ruprecht 147; NGC 6633 all four killed.
    Each of the five moves at a speed or in a bearing the field fills thinly and is rich or compact enough for its
    cell to stand above its ring: Blanco 1 in a sparse field far from the plane (as Coma, but three times as far, so
    compact, and three times as rich); NGC 2547 as NGC 2516 and IC 2391, in the plane at moderate speed; NGC 3532 rich
    (3,414) in a small cone; M67 rich in a small cone at b = +32°; Ruprecht 147 fast (26.7 mas/yr, due south). NGC
    6633 moves at 2.2 mas/yr, inside the field's own hump of slow, distant stars, where a cell's excess over its ring
    is within the field's chance, as IC 2602's was.
  - **Expected strains, written before (not kills):** M67 is far (837 pc): at G near 18 a parallax error near 0.1 mas
    is 9% of its 1.150, against the parallax band's 0.884 to 1.131, and the speed band's ±9% is ±1.0 mas/yr, so faint
    members may fall out of either and recovery may dip under 90%. Ruprecht 147 is poor (279) and spread (r50 0.64°)
    toward the inner Galaxy, where the field is dense: its cell may not stand clear. NGC 3532 lies at b = +1.4°, the
    densest field of the six. NGC 2547's speed (9.6 mas/yr) is slow enough that the field shares its cell, as IC
    2602's did. Blanco 1's members may spread beyond ±2 bearing slots over its 2.87° cone, as α Persei's 28 did.
  - **Reported:** for each cone the kept cell (n, m, score) against the next four and HR's own; the parallax slot kept
    against the median's; the steps' counts; where missed members are dropped. Each strip of each cone is checked
    against the archive's COUNT(*), as run 3's fetch.

- **Run 6, the blind run** (17 Dec 2026; `runs/blc/fetch6.py`, `runs/blc/blc6.py`, `runs/blc/run6.txt`). **As
  predicted on all 24: none killed on Blanco 1, NGC 2547, NGC 3532, NGC 2682 and Ruprecht 147; NGC 6633 all four
  killed.** The route as run 5's, taken from `blc5.py` by its definitions; the cones fetched after the prediction was
  committed, every strip equal to the archive's count (four came back short and were asked again).
  - | Cluster | Kept cell (n, m, score) | Recovery | Purity | 4.74·|μ|/ϖ (HR) |
    | --- | --- | --- | --- | --- |
    | Blanco 1 | (5, 84): 51, 4, 6.34 | 310 of 310 (100%) | 99.28% | 21.21 (21.17) |
    | NGC 2547 | (108, 100): 52, 12.5, 4.92 | 289 of 297 (97.31%) | 96.81% | 17.58 (17.68) |
    | NGC 3532 | (109, 101): 208, 111.5, 5.40 | 1,419 of 1,502 (94.47%) | 97.48% | 26.45 (26.44) |
    | NGC 2682 (M67) | (138, 67): 178, 6, 12.68 | 736 of 744 (98.92%) | 99.61% | 46.67 (46.75) |
    | Ruprecht 147 | (190, 124): 128, 14.5, 9.51 | 164 of 164 (100%) | 93.94% | 38.72 (38.63) |
    | NGC 6633 | (202, 120): 17, 5, 2.56, field | 0 of 303 | 0% | 47.55 (4.05) |
  - **Each kept cell is in HR's bearing slot and its speed slot or the next**, for the five found. Every selected
    non-member lies within 1 mas of its cluster's parallax.
  - **The parallax's contrast does work blind.** In NGC 3532's cone, at b = +1.4°, the speed's step keeps 4,719 stars
    of which 1,776 members; their median parallax is 0.692 mas, the field's, and the contrast keeps slot 101 (822
    stars against 27), the pivot at 2.087 mas against HR's 2.088. Run 4's route would have lost NGC 3532 there, as it
    lost IC 2391.
  - **The strains:** M67 lost 8 members at the parallax, not enough to matter (98.92%); Ruprecht 147, poor and spread
    toward the inner Galaxy, stands clear (score 9.51) and is found whole, its purity the lowest (93.94%); NGC 3532's
    dense field and NGC 2547's slow speed cost nothing; Blanco 1's bearings stayed within the band.
  - **NGC 6633, as predicted.** At 2.2 mas/yr it sits in the field's slow hump: its own fullest cell (213, 14) holds 6
    members among 16 stars against a ring of 11 (score 0.96), and the kept cell is a chance peak of 17 stars
    elsewhere.
  - **What it shows.** Frozen after run 5 and run on six clusters it had never seen, the route finds the five whose
    cell stands clear of its ring at 94% to 100% recovery and 94% to 100% purity, the tangential speed within 0.1
    km/s, and misses the one whose motion lies inside the field's, as written beforehand. With runs 2 and 5, ten of
    thirteen clusters are found by one route with nothing set per cluster; the three missed (IC 2602, Coma Berenices,
    NGC 6633) are lost at the first read, a cluster whose cell does not stand above the field's chance. A reproduction
    (membership from proper motion and parallax, as Hunt & Reffert's, who use a density contrast too); the contrast as
    the beam's tilt and the moved pivots as the route are the reading.

- **Run 7's prediction, a first read of motion and distance together** (written 17 Dec 2026 after run 6 and before any
  script for it or any star of its new cones was fetched; Tom: "Write the run 7 plan and run it"). The three clusters
  missed (IC 2602, Coma Berenices, NGC 6633) are lost at the first read, a word of motion alone, where the field's
  stars at every distance share a cluster's cell. Run 7 changes the first read only: its word becomes three parts,
  motion and distance read at once, and the candidates are bounded in all three of its parts. Everything after is run
  5's, unchanged (`route5` from the speed's step on, `pcontrast` as it stands).
  - **The first read.** Over the stars with ϖ > 0: the bearing in 128 slots (`bearing_slot` >> 1, the quadrant and
    five reads, 2.8° a slot), the speed `address(q/q₀, 6)` and the parallax `address(ϖ/ϖ₀, 6)` (64 slots each, q₀ and
    ϖ₀ the medians of those stars; one read fewer than run 2's speed slot), the word their 19 bits, 524,288 cells.
    Each cell is scored as run 4's: n its count, m the median of its ring two cells out (the border of the 5 × 5 × 5
    block, 98 cells; bearings wrap, speed and parallax slots past 0 and 63 left out), the score (n − m)/√(n + m); the
    cell with the highest score is kept.
  - **The candidates.** The fine bearing slot (256) holding most of the kept cell's stars, ±2 as run 5; the speed band
    about the cell's median q, `address(q/q_c, 7)` in slots 57 to 70, as run 5; and new, the parallax bounded by the
    first read's own slots: the kept cell's parallax slot ±2. From there run 5's route word for word: the speed's
    step, the parallax's contrast, slots 59 to 68.
  - **The clusters.** All thirteen of runs 2 to 6, the cones and members as fetched (a check, not blind: the three
    misses shaped this change), and six new ones, blind. They were chosen from Hunt & Reffert's cluster table
    (`J/A+A/673/A114/clusters`, rows with ϖ > 2 mas, sha256 fbed5df8…) by a rule set before looking: open clusters
    (type o) with N ≥ 200 and |b| ≥ 5°, not among the thirteen, of two kinds, the three richest of each: slow, |μ| < 3
    mas/yr (NGC 6633's kind): Collinder 69, NGC 1662, NGC 1980; near, ϖ > 5 mas (the kind of IC 2602 and Coma): NGC
    2451A, HSC 2907, HSC 2636. Cones as before, 5° × ϖ_HR/7.361, G < 18, every strip checked against the archive's
    count.

  | Cluster | Centre (RA, Dec) | b | Radius | HR mean (μα*, μδ) | HR ϖ | Bearing | 4.74·|μ|/ϖ | HR N |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | Collinder 69 | 83.814°, +9.888° | −12.0° | 1.70° | (+1.215, −2.047) | 2.504 | 300.69° | 4.51 km/s | 1,247 |
  | NGC 1662 | 72.114°, +10.904° | −21.1° | 1.66° | (−1.154, −1.966) | 2.439 | 239.60° | 4.43 km/s | 384 |
  | NGC 1980 | 83.801°, −5.921° | −19.6° | 1.77° | (+1.265, +0.472) | 2.600 | 20.48° | 2.46 km/s | 364 |
  | NGC 2451A | 115.971°, −38.241° | −7.1° | 3.53° | (−20.987, +15.327) | 5.196 | 143.86° | 23.71 km/s | 407 |
  | HSC 2907 | 244.773°, −24.450° | +18.1° | 4.32° | (−10.679, −21.702) | 6.361 | 243.80° | 18.02 km/s | 349 |
  | HSC 2636 | 204.889°, −44.482° | +17.6° | 5.08° | (−25.972, −19.412) | 7.472 | 216.77° | 20.57 km/s | 284 |

  - **H1 to H4**, for each cluster: as run 6's G1 to G4 (the kept cell's bearing within one fine slot of HR's, the
    kept fine slot standing for the cell; recovery of HR members above probability 0.5 at least 90%; purity against HR
    at least 90%; the median 4.74·|μ|/ϖ of the selected with ϖ/σ_ϖ > 10 within 1 km/s of the reference).
  - **Kills:** KH1x to KH4x, x = p, r, s, a, b, c, d (run 5's seven), e, f, g, h, i, j (run 6's six), k (Collinder
    69), l (NGC 1662), m (NGC 1980), n (NGC 2451A), o (HSC 2907), q (HSC 2636): 76 in all.
  - **Prediction.** (1) The ten found stay found, none of their 40 killed: where a cluster stood clear in motion alone
    it stands clearer with distance added, and the parallax bound (±2 slots of 64) is no narrower than run 5's own
    parallax band. (2) IC 2602, Coma Berenices, HSC 2907, HSC 2636 and NGC 2451A found, none killed: a near cluster's
    parallax is far out in the cone's (ϖ/ϖ₀ near 10), where the field is thin, so its cell stands above its ring
    however many field stars share its motion. (3) The four slow clusters (NGC 6633, Collinder 69, NGC 1662, NGC 1980)
    found at the first read (KH1 not killed) and lost at the bands after it (KH2 killed): at 1.4 to 2.4 mas/yr a
    dispersion of a few tenths of a mas/yr spreads the members over ±5° or more of bearing and ±10% or more of speed,
    wider than run 5's bands (±2 fine slots, 2.8° each; ±9% in |μ|), which run 7 leaves as they were. Their purity and
    tangential speed are not killed (KH3, KH4).
  - **Expected strains, written before (not kills).** NGC 2451A's cone holds NGC 2451B (ϖ 2.68, |μ| 10.5), and the
    first read may keep B: KH1n then killed. NGC 1980 lies in Orion's young groups at one distance and one motion, and
    Collinder 69 near them: the kept cell may be a neighbouring group's, KH1 or KH3 killed. Run 6's M67 is far (ϖ
    1.15) where the 6-read parallax slots are narrow (about 7% of ϖ a slot): the bound of ±2 slots may cut faint
    members. The 3D ring is mostly empty in the cone's far tails, where a handful of stars scores √n: a chance cell
    may outscore a poor cluster.
  - **Reported:** for each cone the kept cell (bearing, speed, parallax slots; n, m, score) against the next four and
    against HR members' own fullest cell, the candidates at each step, the parallax slot kept, and where missed
    members are dropped.

- **Run 7, a first read of motion and distance together** (17 Dec 2026; `runs/blc/fetch7.py`, `runs/blc/blc7.py`,
  `runs/blc/run7.txt`). **27 of 76 killed, 23 of them against the prediction; its three parts each killed in part.**
  The six new cones fetched after the prediction was committed, every strip equal to the archive's count (HSC 2636's
  cone, 810,803 stars, ran past two two-hour limits; `fetch7.py` now keeps each strip as it comes and resumes).
  - | Cluster | Kept cell (n, m, score) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- |
    | Pleiades | (104, 63, 60): 965, 2, 30.97 | 99.78% | 98.00% | 31.90 (31.89) | none |
    | Praesepe | (71, 62, 57): 298, 1, 17.18 | 99.25% | 99.00% | 33.46 (33.50) | none |
    | α Persei | (110, 63, 60): 330, 1, 18.08 | 95.66% | 97.25% | 28.32 (28.28) | none |
    | IC 2602 | (60, 56, 59): 222, 10, 13.92, another group | 0% | 0% | 29.45 (14.89) | all four |
    | IC 2391 | (48, 62, 61): 198, 9, 13.14 | 99.15% | 95.73% | 24.38 (24.34) | none |
    | NGC 2516 | (40, 49, 55): 253, 0.5, 15.86 | 90.98% | 98.74% | 23.78 (23.72) | none |
    | Coma Berenices | (76, 32, 60): 13, 0, 3.61, HR's own | 78.18% | 98.99% | 6.13 (6.09) | KH2 |
    | Blanco 1 | (2, 41, 54): 100, 0, 10.00 | 100% | 99.28% | 21.21 (21.17) | none |
    | NGC 2547 | (43, 54, 58): 77, 0, 8.77, another group | 0% | 0% | 18.94 (17.68) | all four |
    | NGC 3532 | (54, 50, 58): 448, 1, 21.10 | 92.94% | 97.48% | 26.43 (26.44) | none |
    | NGC 2682 (M67) | (69, 33, 33): 223, 1, 14.83 | 98.92% | 99.61% | 46.66 (46.75) | none |
    | Ruprecht 147 | (95, 62, 59): 158, 2, 12.33 | 100% | 93.43% | 38.73 (38.63) | none |
    | NGC 6633 | (109, 7, 58): 10, 0, 3.16, near HR's | 11.88% | 100% | 4.45 (4.05) | KH1, KH2 |
    | Collinder 69 | (107, 63, 59): 11, 0, 3.32, chance | 0% | 0% | 55.56 (4.51) | KH2 to KH4 |
    | NGC 1662 | (84, 8, 53): 13, 0, 3.61, HR's own | 31.28% | 100% | 4.27 (4.43) | KH2 |
    | NGC 1980 | (7, 6, 50): 20, 0, 4.47, HR's own | 12.27% | 57.14% | 2.57 (2.46) | KH2, KH3 |
    | NGC 2451A | (54, 57, 58): 137, 2, 11.45, NGC 2451B | 0% | 0% | 18.55 (23.71) | all four |
    | HSC 2907 | (84, 60, 35): 732, 3, 26.89, M4's numbers | 0% | 0% | 203.04 (18.02) | all four |
    | HSC 2636 | (76, 61, 61): 130, 4.5, 10.82, HR's own | 79.19% | 66.54% | 20.67 (20.57) | KH2, KH3 |
  - **Part (1) killed: nine of the ten stay found, NGC 2547 is lost.** The nine come out as in runs 5 and 6, within
    two points of recovery (NGC 3532 94.47% to 92.94%). In NGC 2547's cone the first read keeps a cell of 77 stars and
    no members, its pivots at 11.6 mas/yr and 2.90 mas against NGC 2547's 9.6 and 2.57: another group in the cone,
    standing higher than NGC 2547's own cell (70 members among 72, score 8.49 against 8.77). Not identified here.
  - **Part (2) killed: of the five near clusters one is found and four are not.** HSC 2636's own cell is kept
    (recovery 79.19%, purity 66.54%: 40 members fall outside ±2 bearing slots, and 88 non-members inside, likely
    Sco-Cen's neighbouring groups, not checked). Coma's first read now keeps HR members' own cell (KH1 not killed), and purity is 98.99%; recovery stays 78.18%, 20 members outside the bearing slots. The
    other three lose to a second cluster in their cones: NGC 2451A to NGC 2451B (the pivots 10.75 mas/yr and 2.745 mas,
    B's 10.5 and 2.68, the strain written before); HSC 2907 to a cell of 732 stars at 22.9 mas/yr and 0.50 mas with a
    tangential speed of 203 km/s, the numbers of the globular cluster M4 (NGC 6121), 2.3° from the cone's centre (not
    checked against a member list); IC 2602 to a group at 15.8 mas/yr and 2.52 mas, not identified here.
  - **Part (3) killed in KH1 and KH3, held in KH2.** KH2 killed on all four slow clusters, as written. NGC 1662 and NGC
    1980 are found at the first read, each kept cell HR members' own; NGC 6633's kept cell is two cells from HR's (10
    stars, all members), its fine slot 219 against HR's 215: KH1 killed by two slots. Collinder 69's kept cell is a
    chance one, 11 stars at the speed's top slot (42 mas/yr) and none a member: KH1 not killed only because its bearing
    falls one slot from HR's; KH3 and KH4 killed. NGC 1980's purity is 57.14%, the Orion strain written before. NGC
    1662's purity is 100% and its tangential speed within 0.16 km/s.
  - **What it shows.** With distance in the first read, a compact group stands clear of its ring in all three parts:
    five clusters whose own cell motion alone could not lift (Coma, NGC 6633, NGC 1662, NGC 1980, HSC 2636) are found or
    found beside at the first read. But the route holds nothing of which cluster is asked, and in a cone holding two it
    keeps the one standing higher: NGC 2451B, M4's numbers and two unnamed groups took four cones. Run 5's motion-only
    read was kept from them by the field that shared their motion. The first read became a finder of clusters, not of
    the cluster; the bands after it are unchanged and stay too narrow for the slow ones. A reproduction where it holds
    (membership from motion and parallax, as Hunt & Reffert's, whose 5D clustering finds every group and names them
    after). No fix is proposed here: a next run would need its own prediction before it is run.

- **Run 8's prediction, the first read held to the cone's centre** (written 17 Dec 2026 after run 7 and before any
  script for it was run; Tom: "yes priceed", to "Write run 8 with the target's own position in the first read?"). Run
  7's three-part read keeps whichever group in the cone stands highest; the route holds nothing of which cluster is
  asked. The question names it by its place: each cone is centred on the cluster asked (HR's centre), radius R = 5° ×
  ϖ_HR/7.361. Run 8 changes the first read only: its word and contrast are run 7's, read over the stars within R/2 of the
  cone's centre (a quarter of its area). Everything after is run 7's: the fine bearing mode and q_c from the kept cell's
  stars (all inside R/2), then the candidates over the whole cone (bearing ±2, speed band, the parallax bound ±2 of the
  kept cell's slot, now that slot's edges set by the inner stars' median ϖ₀), and run 5's route from the speed's step,
  word for word.
  - **Known before, from run 7's output (this is a check, not blind: all nineteen cones have been seen).** With each
    cone's fetched centre and radius, the fraction of HR members (p > 0.5) within R/2 is 0.56 (Collinder 69) to 0.97
    (IC 2391, Blanco 1), 0.57 to 0.64 for the two HSC groups, against 0.19 to 0.40 of all stars. Run 7's kept cells
    that were not the cluster asked lie mostly outside: IC 2602's 0.03 within R/2, NGC 2547's 0.16, HSC 2907's (M4's
    numbers) 0.08, Collinder 69's chance cell 0.27; NGC 2451B's lies inside, 0.75.
  - **H1 to H4 and the kills** as run 7's: KH1x to KH4x on the same nineteen, 76 in all.
  - **Prediction.** (1) The nine found in run 7 (Pleiades, Praesepe, α Persei, IC 2391, NGC 2516, Blanco 1, NGC 3532,
    M67, Ruprecht 147) stay found, none of their 36 killed. (2) IC 2602 and NGC 2547 found, none killed: the groups that
    took them lie outside R/2, and both clusters were found at 97% (NGC 2547, run 6) or move at 21 mas/yr, clear of the
    slow field (IC 2602). (3) HSC 2907 found (KH1 not killed), KH2 killed: its members are spread (0.64 within R/2) as
    HSC 2636's, which lost 21% outside ±2 bearing slots in run 7; KH3 and KH4 not killed, M4's bearing five fine slots
    off. (4) Collinder 69's first read finds HR members' own cell (KH1 not killed), KH2 killed as a slow cluster, KH3
    and KH4 not killed. (5) NGC 2451A still lost to NGC 2451B, all four killed. (6) Coma, NGC 6633, NGC 1662, NGC 1980
    and HSC 2636 as in run 7: Coma KH2, NGC 6633 KH1 and KH2, NGC 1662 KH2, NGC 1980 KH2 and KH3, HSC 2636 KH2 and
    KH3 killed, the rest not. In all, 14 kills: 2451A's four and ten among the slow and spread.
  - **Expected strains, written before (not kills).** The inner read holds a quarter of the stars, so its cells are
    thinner and a chance cell scores √n against an empty ring: poor clusters with half their members outside R/2
    (Collinder 69, HSC 2636, HSC 2907) may lose their cell to one. The parallax bound's slots move with the inner
    stars' median ϖ₀; a cluster whose ϖ sat near a slot edge may lose members at it. NGC 6633's kept cell may move to
    HR's own (0.81 of its members inside), which would leave KH1 not killed.
  - **Reported:** as run 7's, with each kept cell's fraction of stars within R/2.

- **Run 8, the first read held to the cone's centre** (17 Dec 2026; `runs/blc/blc8.py`, `runs/blc/run8.txt`). **19 of
  76 killed against 14 predicted; 69 of the 76 as written, 7 not: six kills unpredicted (KH2a, KH1l, KH1o, KH3o, KH3k,
  KH4k) and one predicted kill not made (KH1j).** No new fetch: the nineteen cones of runs 2 to 7, their sha256 checked.
  - | Cluster | Kept cell (n, m, score) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- |
    | Pleiades | as run 7 | 99.78% | 98.00% | 31.90 (31.89) | none |
    | Praesepe | | 99.40% | 99.01% | | none |
    | α Persei | | 94.72% | 96.72% | | none |
    | IC 2602 | (52, 59, 62): 83, 1, 8.95, HR's own | 68.00% | 96.41% | 14.89 (14.89) | KH2 |
    | IC 2391 | | 99.15% | 95.73% | | none |
    | NGC 2516 | | 90.80% | 99.02% | | none |
    | Coma Berenices | (77, 32, 60): 12, 0, 3.46, beside HR's | 73.64% | 98.94% | 6.14 (6.09) | KH2 |
    | Blanco 1 | | 100% | 99.28% | | none |
    | NGC 2547 | (54, 50, 58): 94, 0, 9.70, HR's own | 97.31% | 96.81% | 17.58 (17.68) | none |
    | NGC 3532 | | 94.54% | 97.43% | | none |
    | NGC 2682 (M67) | | 98.92% | 99.61% | | none |
    | Ruprecht 147 | | 100% | 93.43% | | none |
    | NGC 6633 | (108, 6, 58): 9, 0, 3.00, beside HR's | 12.21% | 100% | 4.02 (4.05) | KH2 |
    | Collinder 69 | (106, 63, 50): 6, 0, 2.45, chance | 0% | 0% | 126.55 (4.51) | KH2 to KH4 |
    | NGC 1662 | (84, 8, 52): 14, 0, 3.74, beside HR's | 27.49% | 100% | 4.26 (4.43) | KH1, KH2 |
    | NGC 1980 | (7, 15, 33): 7, 0, 2.65, beside HR's | 15.03% | 57.65% | 2.60 (2.46) | KH2, KH3 |
    | NGC 2451A | (54, 57, 58): 151, 0, 12.29, NGC 2451B | 0% | 0% | 18.49 (23.71) | all four |
    | HSC 2907 | (90, 61, 61): 103, 0, 10.15, another group | 0% | 0% | 17.80 (18.02) | KH1 to KH3 |
    | HSC 2636 | (76, 61, 61): 91, 1, 9.38, HR's own | 79.19% | 66.54% | 20.67 (20.57) | KH2, KH3 |
    (The nine found in run 7: recovery and purity within 1.6 points of run 7's, blank cells as run 7's table.)
  - **Part (1) held: the nine stay found, none of their 36 killed.**
  - **Part (2) held for NGC 2547 and in part for IC 2602.** Both first reads now keep HR members' own cell. NGC 2547
    comes out as in run 6, 97.31% and 96.81%. IC 2602's purity is 96.41% and its tangential speed 14.89 against 14.89
    km/s, but recovery is 68.00%: 96 members fall outside ±2 bearing slots, the cluster spread over a 4.5° cone at 150
    pc. KH2a killed, against the prediction.
  - **Part (3) killed.** M4's cell is gone from HSC 2907's first read, but the read keeps another group, 103 stars
    within R/2 at 27.7 mas/yr and HR's parallax slot, eight fine slots from HSC 2907's bearing, none an HR member of HSC
    2907: KH1, KH2, KH3 killed, KH4 not (17.80 against 18.02 km/s, a group at the same distance moving alike). Hunt &
    Reffert split that part of the sky (Upper Scorpius, ρ Ophiuchi) into several groups; which one this is was not
    checked.
  - **Part (4) killed.** Collinder 69's first read again keeps a chance cell at the speed's top slot (6 stars, none a
    member); KH1 not killed only because its bearing is HR's; KH3 and KH4 killed.
  - **Part (5) held:** NGC 2451A lost to NGC 2451B, all four killed; B's cell lies over A's on the sky (0.79 of it
    within R/2).
  - **Part (6) held but for two.** Coma, NGC 1980 and HSC 2636 as written. NGC 6633's kept cell moves next to HR's own,
    its fine slot 216 against 215, so KH1j, predicted killed, is not (the strain written before). NGC 1662's moves the
    other way, its fine slot 168 against 170: KH1l killed, against the prediction. Their recoveries (12% and 27%) are
    lost at the bands, as written.
  - **What it shows.** Holding the first read to the cone's centre names the cluster asked wherever the rival lies off
    it: IC 2602 and NGC 2547 found at HR members' own cell, M4's numbers gone. It cannot where the rival lies over the
    cluster (NGC 2451B) or beside it at the same distance and motion (HSC 2907's neighbour). The first read now keeps
    the cluster's own cell or the one beside it in 16 of 19 cones; recovery reaches 90% in 10. What is lost now is lost
    at the bands after the first read, fixed in slots: near clusters wide on the sky (IC 2602, Coma, HSC 2636) spread
    in bearing beyond ±2 slots, slow ones (NGC 6633, NGC 1662, NGC 1980) beyond both bearing and speed. A reproduction
    where it holds; the centred read is the question's place put into the read, not found by it. No fix is proposed
    here.

- **Run 9's prediction, the motion band sized by the cluster's own spread** (written 17 Dec 2026 after run 8 and before
  any script for it was run; Tom: "Write the run 9 plan and run it"). Run 8's first read keeps the asked cluster's cell
  or the one beside it in 16 of 19 cones; what it loses after is lost at the bands, fixed in slots (bearing ±2 fine
  slots, speed slots 57 to 70 twice): too narrow for near clusters wide on the sky and for slow ones, whose members
  spread in motion by their own dispersion and by projection, not by a fixed share of |μ|. Run 9 keeps run 8's first
  read and its parallax bound and replaces the two motion bands, and run 5's speed's step, by one band in the motion's
  plane, its radius read from the data.
  - **The motion's pivot.** μ_c = the medians of μα* and μδ over the kept cell's stars.
  - **The ring read.** Over the stars within R/2 of the cone's centre with ϖ > 0 (run 8's read), d50 is the median of
    d = |μ − μ_c|. The stars of those inside the parallax bound (the kept cell's 6-read slot ±2) with d < d50 are laid
    in 256 rings of equal area about μ_c, ring j = ⌊256·d²/d50²⌋ (no root: d² is compared). The field level F is the
    median count of rings 64 to 255; each ring's score is (n_j − F)/√(n_j + F), run 4's contrast against the field's
    level; J is the first ring, from ring 0, scoring under 2 (J at least 1). The band's radius D = d50·√(J/256).
  - **The candidates and after.** Over the whole cone: ϖ > 0, inside the parallax bound, d² < D². Then the parallax's
    read as run 5's (`pcontrast`, its pivot, slots 59 to 68), word for word; no speed's step.
  - **H1 to H4 and the kills** as runs 7 and 8: KH1x to KH4x on the same nineteen cones, 76 in all. A check, not
    blind: all nineteen seen. H1 is run 8's first read unchanged, so its outcomes are run 8's.
  - **Prediction.** (1) H1 as run 8: killed only on NGC 1662, NGC 2451A, HSC 2907. (2) The ten at 90% recovery in
    run 8 (Pleiades, Praesepe, α Persei, IC 2391, NGC 2516, Blanco 1, NGC 2547, NGC 3532, M67, Ruprecht 147) none
    killed. (3) IC 2602, Coma Berenices and HSC 2636 rise to 90% recovery (KH2 not killed): their losses were outside
    the bearing slots, which the ring does not have; HSC 2636's purity stays under 90% (KH3q killed), its Sco-Cen
    neighbours moving alike. (4) The slow three found at the first read: NGC 1662 reaches 90% (KH2l not killed);
    NGC 6633 (inside the field's slow stars) and NGC 1980 (in Orion's groups) do not (KH2j, KH2m killed), NGC 1980's
    purity still under 90% (KH3m killed), NGC 6633's not (KH3j not killed). (5) The three lost at the first read stay
    lost: Collinder 69 KH2 to KH4, NGC 2451A all four, HSC 2907 KH1 to KH3. In all 15 kills: KH1l; KH2j; KH2m, KH3m;
    KH2k, KH3k, KH4k; KH1n to KH4n; KH1o, KH2o, KH3o; KH3q.
  - **Expected strains, written before (not kills).** A rich cluster whose parallax bound holds few field stars has F
    near 0, and its ring scores fall under 2 only where its own tail thins to under four stars a ring: the band may run
    wide and take field stars at the cluster's distance (purity). Where projection over a wide cone moves μ by more
    than the inner stars' spread (IC 2602, Coma: |μ| × R up to 1.6 mas/yr), members in the cone's outer half may fall
    outside D. A dense field near μ_c (slow clusters, NGC 3532 at b = +1.4°) sets F high and D small.
  - **Reported:** for each cone μ_c, d50, F, the first rings' counts and scores, J and D, the candidates, and where
    missed members are dropped (outside the parallax bound, outside D, at the parallax).

- **Run 9, the motion band sized by the cluster's own spread** (17 Dec 2026; `runs/blc/blc9.py`, `runs/blc/run9.txt`).
  **14 of 76 killed against 15 predicted; 73 of the 76 as written, 3 not: KH2j and KH2m predicted killed and not,
  KH2h (M67) killed and not predicted.** No new fetch.
  - | Cluster | J, D (mas/yr) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- |
    | Pleiades | 4, 5.79 | 100% | 97.30% | 31.89 (31.89) | none |
    | Praesepe | 5, 4.90 | 100% | 97.99% | 33.43 (33.50) | none |
    | α Persei | 5, 4.60 | 100% | 93.67% | 28.32 (28.28) | none |
    | IC 2602 | 12, 3.08 | 97.00% | 93.35% | 14.92 (14.89) | none |
    | IC 2391 | 5, 3.95 | 100% | 93.55% | 24.39 (24.34) | none |
    | NGC 2516 | 15, 1.64 | 100% | 97.52% | 23.73 (23.72) | none |
    | Coma Berenices | 4, 1.68 | 92.73% | 99.16% | 6.15 (6.09) | none |
    | Blanco 1 | 3, 1.99 | 100% | 99.30% | 21.20 (21.17) | none |
    | NGC 2547 | 4, 0.80 | 99.66% | 97.73% | 17.60 (17.68) | none |
    | NGC 3532 | 15, 1.30 | 100% | 96.83% | 26.44 (26.44) | none |
    | NGC 2682 (M67) | 35, 0.30 | 73.39% | 99.72% | 46.68 (46.75) | KH2 |
    | Ruprecht 147 | 2, 2.03 | 99.39% | 93.33% | 38.71 (38.63) | none |
    | NGC 6633 | 8, 0.85 | 97.69% | 96.41% | 4.15 (4.05) | none |
    | Collinder 69 | 1, 2.18 | 0% | none kept | — (4.51) | KH2 to KH4 |
    | NGC 1662 | 6, 0.74 | 97.16% | 98.61% | 4.41 (4.43) | KH1 |
    | NGC 1980 | 28, 0.67 | 95.40% | 26.36% | 2.45 (2.46) | KH3 |
    | NGC 2451A | 14, 1.93 | 0% | 0% | 18.49 (23.71) | all four |
    | HSC 2907 | 27, 7.44 | 51.94% | 11.76% | 17.63 (18.02) | KH1 to KH3 |
    | HSC 2636 | 5, 3.74 | 95.02% | 59.66% | 20.63 (20.57) | KH3 |
  - **Parts (1), (3) and (5) held; (2) and (4) killed in one kill each.** The H1 outcomes are run 8's. IC 2602 (97.00%),
    Coma (92.73%) and HSC 2636 (95.02%) now pass 90%, HSC 2636's purity 59.66% as written. Of the slow three all pass
    90%: NGC 1662 as predicted, NGC 6633 (97.69%, purity 96.41%) and NGC 1980 (95.40%) against it; NGC 1980's purity is
    26.36%, 869 non-members at its distance and motion, Orion's young stars.
  - **M67, the one new kill.** M67's cone is small (0.78°) at b = +32°, and the cluster is most of its inner stars at
    their distance: d50, meant as the field's scale, falls inside the cluster (0.81 mas/yr), the field's level F is 0,
    and the rings stop at the 35th, D = 0.30 mas/yr, where the members' own spread (errors near 0.1 to 0.2 mas/yr at G
    near 18, 837 pc) runs past it: 190 members outside D. The strain written before expected a rich cluster's band to
    run wide; here d50 set it narrow.
  - **HSC 2907.** The first read keeps the neighbouring group's cell, as in run 8; its band (7.44 mas/yr, both groups'
    scale) and the parallax's re-pivot (7.19 mas) take in 147 of HSC 2907's 283 members among 1,250 stars.
  - **What it shows.** With the motion band read from the cluster's own rings, twelve of nineteen clusters pass all four
    tests, and recovery reaches 90% in 15 of 19, slow clusters and near, wide ones included; the motion's spread was
    the limit run 8 named. What is left is what no motion band can mend: a cone where another group shares the
    cluster's distance and motion (NGC 1980's Orion stars, HSC 2636's and HSC 2907's Sco-Cen neighbours, NGC 2451B), a
    first read that keeps a chance cell (Collinder 69), and a scale meant as the field's that the cluster itself sets
    (M67). A reproduction where it holds (membership from motion and parallax, as Hunt & Reffert's); the contrast in
    rings, cells and slots is the reading. No fix is proposed here.

- **Run 10's prediction, run 9's route frozen and run blind** (written 17 Dec 2026 after run 9 and before any star of
  its cones was fetched; Tom: "Write the blind run plan and run it"). Run 9's route (`route9` in `runs/blc/blc9.py`)
  taken unchanged, by its text, on six clusters no run has seen.
  - **The clusters, by a rule set before looking at any star.** From Hunt & Reffert's cluster table (the rows with ϖ >
    2 mas, sha256 fbed5df8…, as run 7's): open clusters (type o) with N ≥ 150, |b| ≥ 5°, 2 < ϖ < 5 mas (cones under
    3.4°, fetched in hours, not days), not among the nineteen; the six richest. Sixty-seven rows qualify. Cones as
    before, 5° × ϖ_HR/7.361, G < 18, each strip checked against the archive's count and kept as it comes
    (`runs/blc/fetch10.py`, fetch7's).

  | Cluster | Centre (RA, Dec) | b | Radius | HR mean (μα*, μδ) | HR ϖ | 4.74·|μ|/ϖ | HR N |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | NGC 1039 (M34) | 40.548°, +42.722° | −15.6° | 1.36° | (+0.652, −5.791) | 2.003 | 13.79 km/s | 1,095 |
  | Alessi 34 | 120.062°, −50.655° | −10.7° | 1.39° | (−5.010, +5.743) | 2.045 | 17.66 km/s | 857 |
  | BH 164 | 222.323°, −66.392° | −6.2° | 1.61° | (−7.437, −10.696) | 2.375 | 26.00 km/s | 819 |
  | IC 4756 | 279.627°, +5.437° | +5.3° | 1.43° | (+1.284, −4.968) | 2.108 | 11.54 km/s | 718 |
  | Mamajek 4 | 276.371°, −50.637° | −16.8° | 1.51° | (+3.659, −21.670) | 2.219 | 46.95 km/s | 655 |
  | NGC 2451B | 116.176°, −37.942° | −6.8° | 1.82° | (−9.400, +4.744) | 2.676 | 18.65 km/s | 615 |

  - **I1 to I4**, for each: as H1 to H4 (the kept fine bearing slot within one of HR's; recovery of HR members above
    probability 0.5 at least 90%; purity against HR at least 90%; the median 4.74·|μ|/ϖ of the selected with ϖ/σ_ϖ >
    10 within 1 km/s of the reference).
  - **Kills:** KI1x to KI4x, x = t (NGC 1039), u (Alessi 34), v (BH 164), w (IC 4756), x (Mamajek 4), y (NGC 2451B):
    24 in all.
  - **Prediction: none of the 24 killed.** Each is rich (615 to 1,095 members), off the plane, and moves at 5.1 to 22
    mas/yr; run 9 found every cluster whose first read kept its own cell, at 92.7% recovery or more, but M67. None of
    the six is slow as Collinder 69 or NGC 1980, or shares its cone with a group at its distance as run 9's losses
    did, so far as the table shows: NGC 2451A lies in NGC 2451B's cone but at twice its parallax, outside the parallax
    bound.
  - **Expected strains, written before (not kills).** NGC 1039 is the richest of all twenty-five: as M67, it may be
    most of the inner stars at its distance, set d50 inside itself and cut its band narrow (KI2t). IC 4756 lies at b =
    +5.3° toward l = 36°, a dense field, and moves at 5.1 mas/yr, NGC 6633's neighbour on the sky (purity, KI3w).
    NGC 2451A, near and spread over B's cone, may take B's first read as B took A's (KI1y). Alessi 34 and BH 164 lie
    in the southern Milky Way's crowded fields at b = −10.7° and −6.2°.
  - **Reported:** as run 9's.

- **Run 10, the blind run of run 9's route** (17 Dec 2026; `runs/blc/fetch10.py`, `runs/blc/blc10.py`,
  `runs/blc/run10.txt`). **5 of 24 killed against none predicted: KI2u, KI1x, KI2x, KI4x, KI3y.** Run 9's route
  frozen (`route9`, asserted equal to `blc9.py`'s text); the six cones fetched after the prediction was committed, every
  strip equal to the archive's count.
  - **The members, fetched twice.** The first member lists, from VizieR's IDIA mirror, came back empty for NGC 1039
    and NGC 2451B and cut short for Alessi 34 (703 of 857 rows), with no error; a first pass of the script scored
    against them and was not taken as the run (the route reads no member, so its selections were the same; only the
    tallies against HR were wrong). `fetch10.py` now keeps a member list only when its rows equal the cluster table's
    N, asked of the CfA mirror by Name and then by position (10° about the centre, kept by the Name column: a query by
    Name finds no row of NGC_1039 on any mirror, and Alessi 34 has 20 members past 5°). All six then came whole.
  - | Cluster | Kept cell (n, score) | J, D (mas/yr) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- | --- |
    | NGC 1039 (M34) | (98, 48, 53): 33, 5.74 | 7, 0.87 | 489 of 489 (100%) | 98.64% | 13.78 (13.79) | none |
    | Alessi 34 | (47, 42, 56): 19, 4.36 | 3, 0.44 | 104 of 177 (58.76%) | 99.09% | 17.48 (17.66) | KI2 |
    | BH 164 | (83, 52, 58): 74, 8.60 | 4, 0.96 | 200 of 205 (97.56%) | 96.48% | 25.91 (26.00) | none |
    | IC 4756 | (100, 31, 57): 23, 4.80 | 10, 0.81 | 349 of 353 (98.87%) | 95.28% | 11.52 (11.54) | none |
    | Mamajek 4 | (100, 60, 56): 40, 6.32 | 1, 1.08 | 111 of 132 (84.09%) | 98.31% | 45.75 (46.95) | KI1, KI2, KI4 |
    | NGC 2451B | (54, 57, 58): 113, 10.63 | 4, 1.03 | 266 of 277 (96.03%) | 86.35% | 18.58 (18.65) | KI3 |
  - **Every first read keeps the cluster's own cell or the one beside it**, all of its stars HR members but one in
    Alessi 34's, two in BH 164's and one in IC 4756's. NGC 1039, the richest of the twenty-five, did not set its own
    band narrow as M67 did (d50 5.26 mas/yr, D 0.87). NGC 2451B's first read is its own, not NGC 2451A's.
  - **The band ran narrow on the two poorest in their cones.** Alessi 34 has 95 members above probability 0.5 within
    R/2, Mamajek 4 71; at a field level of 0 or 2 a ring needs four stars or more to score 2, and their tails thin
    below that within a ring or three: D 0.44 and 1.08 mas/yr, 73 and 21 members outside it. Mamajek 4's motion pivot,
    the median of its kept cell (4.57, −20.87), lies 1.2 mas/yr from HR's (3.66, −21.67), half a 2.8° cell's width at
    22 mas/yr; its fine slot is two from HR's (KI1x) and its tangential speed 1.2 km/s off (KI4x). The strain written
    for a rich cluster was the other way.
  - **NGC 2451B's purity is 86.35%**: 43 non-members at its distance and motion; which they are was not checked.
  - **What it shows.** Frozen and blind, run 9's route finds all six clusters at the first read, three of them whole
    on every test (NGC 1039 100% and 98.64%, BH 164, IC 4756) and NGC 2451B but for purity; the band's stopping rule,
    a ring under two roots above the field, stops early where a poor cluster's tail thins to a few stars a ring and
    the field is empty. With runs 2 to 9: of twenty-five clusters, the route's first read keeps the asked cluster's own
    cell or the one beside it in twenty-two. A reproduction where it holds; no fix is proposed here.

- **The plan restored** (17 Dec 2026, before run 11's prediction was written). The commits of runs 8, 9 and 10 wrote
  each new entry over the whole file instead of after it, so `main` held run 10's result alone. The file is put back
  from the run branches' own commits (`claude/blc-run8` to `claude/blc-run10`), each entry word for word as committed
  and in the order committed. Run 10's prediction stands as its second commit left it, which the entry did not say:
  the reference speeds in its table were recomputed from HR's own means before any star of its cones was fetched
  (13.80, 17.62, 26.08, 11.53, 47.13, 18.61 km/s became 13.79, 17.66, 26.00, 11.54, 46.95, 18.65); nothing else
  changed.

- **Run 11's prediction, the band's edge read from the cumulative excess** (written 17 Dec 2026 after run 10 and
  before any script for it was run or any star of its new cones fetched; Tom: "Write the run 11 plan and run it", to
  "Want me to write the run 11 plan, with the cumulative-excess radius rule, the outer-annulus background and a new
  blind set of six to eight Hunt & Reffert clusters, and run it?"). One step of run 9's route changes, the band's
  stopping rule; everything before it (the first read held to R/2, the parallax bound, the motion's pivot, d50, the
  256 equal-area rings over d < d50) and after it (the candidates over the whole cone, run 5's parallax read) is
  run 9's, by its text.
  - **Why.** Run 10 lost Alessi 34 and Mamajek 4, and run 9 M67, to one cause: the band stopped at the first ring
    scoring under 2 against the field, and where a cluster's tail thins to a few stars a ring (at a field level of 0
    to 2 a ring needs four stars to score 2) one thin ring ends it, with members beyond it. The field level was the
    median of rings 64 to 255, which is 0 wherever most of those rings are empty, though the field is not.
  - **The rule.** The field level F is the mean count of rings 64 to 255 (their stars counted over the outer three
    quarters of the disc's area, divided by 192), not their median. The band's edge is read from the rings taken
    together: for each j, C_j the stars in rings 0 to j and B_j = (j + 1)·F, the cumulative score
    Z_j = (C_j − B_j)/√(C_j + B_j), the ring score's form on the running totals; J = 1 + the first j where Z_j is
    greatest, D = d50·√(J/256). A ring adds to the band while its stars lift the whole's score above the field's, so
    one thin ring does not end it and a run of field rings does. What was meant by an annulus fixed outside d50, for
    M67, is not taken: the rings stay within d50, so members past d50 stay lost; written as a strain, not a step.
  - **Part A, the twenty-five clusters already seen** (runs 2 to 10; the same cones, sha256 checked): L1 to L4 as H1
    to H4 (the kept fine bearing slot within one of HR's; recovery of HR members above probability 0.5 at least 90%;
    purity against HR at least 90%; the median 4.74·|μ|/ϖ of the selected with ϖ/σ_ϖ > 10 within 1 km/s of the
    reference). Kills KL1x to KL4x with each cluster's letter from runs 2 to 10 (a to y): 100 in all. Not evidence:
    the rule was written after these were seen; it shows only what the change does to them.
  - **Prediction, part A: 15 of 100 killed.** The first read is run 9's, so L1 falls as H1 and I1 did: KL1l, KL1n,
    KL1o, KL1x. The clusters whose first read or parallax read went elsewhere stay lost: KL2k, KL3k, KL4k (Collinder
    69), KL2n, KL3n, KL4n (NGC 2451A), KL2o, KL3o (HSC 2907). Purity stays under 90% where the band was not the
    cause: KL3m (NGC 1980, 26%), KL3q (HSC 2636, 60%), KL3y (NGC 2451B, 86%, its band if anything wider). The four
    band losses are predicted mended: KL2h (M67, 73%), KL2u (Alessi 34, 59%), KL2x (Mamajek 4, 84%) and KL4x (its
    speed, 1.2 km/s off with 21 members missed) not killed.
  - **Expected strains, written before (not kills).** M67: run 9's field level was 0, rings 0 to 7 held 20 to 30
    stars each and the band stopped at ring 35 (D 0.30 mas/yr); with F a mean the band should run on while rings hold
    two or three times F, toward d50 (0.81), but its members past d50 are lost whatever the rule, so KL2h may stay
    killed. Mamajek 4's motion pivot is 1.2 mas/yr from HR's and its ring 0 is 1.08 mas/yr wide; recovery may stay
    short of 90% and its speed off (KL2x, KL4x). A wider band costs purity where the field is level with the tail:
    alpha Persei, IC 2602, IC 2391 and Ruprecht 147 were at 93.3% to 93.7% (KL3s, KL3a, KL3b, KL3i). The Pleiades'
    band should stop where run 9's did (J 4: ring 4's 6 stars against a field of about 2 lower the whole's score).
  - **Part B, blind: six clusters no run has seen, by run 10's rule set before looking at any star.** From Hunt &
    Reffert's cluster table (the rows with ϖ > 2 mas, sha256 fbed5df8…, as runs 7 and 10): open clusters (type o)
    with N ≥ 150, |b| ≥ 5°, 2 < ϖ < 5 mas, not among the twenty-five; the six richest. Sixty-one rows qualify.
    Cones as before, 5° × ϖ_HR/7.361, G < 18, each strip checked against the archive's count, and the member lists
    kept only when their rows equal the table's N, from the CfA mirror (`runs/blc/fetch11.py`, fetch10's).

  | Cluster | Centre (RA, Dec) | b | Radius | HR mean (μα*, μδ) | HR ϖ | 4.74·|μ|/ϖ | HR N | r50 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | UPK 545 | 130.975°, −58.784° | −9.9° | 2.01° | (−8.417, +2.531) | 2.953 | 14.11 km/s | 597 | 1.91° |
  | Gulliver 9 | 127.204°, −47.925° | −5.3° | 1.36° | (−5.931, +6.935) | 2.000 | 21.63 km/s | 444 | 0.53° |
  | NGC 752 | 29.160°, +37.793° | −23.3° | 1.54° | (+9.772, −11.824) | 2.269 | 32.04 km/s | 442 | 0.40° |
  | LISC 3534 | 12.088°, +49.906° | −13.0° | 1.49° | (+7.368, −3.082) | 2.189 | 17.30 km/s | 430 | 0.99° |
  | FoF 2383 | 95.380°, −16.097° | −13.8° | 1.83° | (−5.370, +5.049) | 2.692 | 12.98 km/s | 422 | 0.51° |
  | OC 0470 | 117.375°, −46.368° | −10.1° | 1.73° | (−4.684, +8.975) | 2.540 | 18.89 km/s | 415 | 0.76° |

  - **M1 to M4**, for each: as L1 to L4. Kills KM1x to KM4x, x = A (UPK 545), B (Gulliver 9), C (NGC 752), D (LISC
    3534), E (FoF 2383), F (OC 0470): 24 in all. This part is the evidence; the route is frozen at this commit.
  - **Prediction, part B: 2 of 24 killed, KM2A and KM3B.** UPK 545 is spread over its whole cone (r50 1.91° in a
    cone of 2.01°), so the first read within R/2 holds about a quarter of its members and the band's rings few; its
    recovery is predicted under 90%. Gulliver 9 lies at b = −5.3° in Vela, NGC 2547's and Alessi 34's sky, where
    groups at like distances crowd; its purity is predicted under 90%. The other four are compact (r50 0.40° to 0.99°)
    and well off the plane and are predicted whole on all four tests.
  - **Expected strains, written before (not kills).** These six are poorer than run 10's (415 to 597 members against
    615 to 1,095): fewer stars a ring, which is what the rule is for, and what would show it failing. OC 0470 lies
    near NGC 2451A and B on the sky and may lose its first read to them (KM1F). LISC 3534 is spread (r50 0.99°) at b =
    −13° (KM2D). FoF 2383 moves at 7.4 mas/yr, the slowest of the six (KM3E).
  - **Reported:** as run 9's, with F, the rings' counts, Z_J and J; part A beside run 9's and run 10's D and outcomes.

- **Run 11, the band's edge read from the cumulative excess** (17 Dec 2026; `runs/blc/fetch11.py`,
  `runs/blc/blc11.py`, `runs/blc/run11.txt`). **Part A: 19 of 100 killed against 15 predicted; every predicted kill
  made, four unpredicted (KL3s, KL3b, KL3i, KL3j). Part B, blind: 3 of 24 killed against 2 predicted (KM3A, KM3E, KM3F
  killed; KM2A and KM3B, predicted, not); 19 of 24 as written.** `route11` is `route9`'s text with the two lines of the
  stopping rule replaced, by asserted replacements; the six new cones were fetched after the prediction was committed,
  every strip equal to the archive's count and every member list equal to the table's N (the CfA mirror sent UPK
  545's list empty five times, then whole on the fetch's second start).
  - **The band losses mended, as predicted.** M67 90.86% (73.39% in run 9; J 70, D 0.42 mas/yr against 0.30; 60
    members still outside D, 8 outside the parallax bound), Alessi 34 93.22% (58.76%; D 1.25 against 0.44), Mamajek 4
    100% (84.09%; D 1.86 against 1.08), its speed 45.99 km/s against 46.95, inside 1 km/s; its bearing slot two from
    HR's, as predicted. Coma Berenices 100% (92.73%), IC 2602 98.00% (97.00%). Recovery reaches 90% in every one of the
    twenty-five whose first read and parallax read were its own, 22 of 25 (19 in runs 9 and 10).
  - **The cost is purity.** The band widened in nearly every cone (the Pleiades J 9 and D 8.69 mas/yr, not run 9's 4
    and 5.79 as written), and purity fell below 90% in alpha Persei (89.19%), IC 2391 (88.02%), Ruprecht 147 (89.05%)
    and NGC 6633 (88.11%), the strain written for three of them (IC 2602 held at 92.81%); NGC 2451B fell from 86.35% to
    68.38% (D 2.19 against 1.03), NGC 1980 from 26% to 17%.
  - | Blind | J, D (mas/yr) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- |
    | UPK 545 | 22, 1.77 | 163 of 179 (91.06%) | 165 of 192 (85.94%) | 14.34 (14.11) | KM3 |
    | Gulliver 9 | 12, 0.94 | 100% | 209 of 230 (90.87%) | 21.76 (21.63) | none |
    | NGC 752 | 11, 2.86 | 100% | 270 of 297 (90.91%) | 31.98 (32.04) | none |
    | LISC 3534 | 4, 1.13 | 98.80% | 168 of 183 (91.80%) | 17.32 (17.30) | none |
    | FoF 2383 | 21, 2.01 | 100% | 231 of 357 (64.71%) | 12.83 (12.98) | KM3 |
    | OC 0470 | 13, 1.36 | 100% | 317 of 523 (60.61%) | 19.03 (18.89) | KM3 |
  - **Blind, every first read the cluster's own** (M1 none killed), recovery 91% or more in all six, the speed within
    1 km/s in all six. UPK 545, spread past its cone (182 of its 597 members inside it), was recovered (the prediction wrong: its 16
    missed members are lost at the parallax read, not the band), and Gulliver 9 was pure enough (the prediction wrong again); FoF 2383
    and OC 0470, unpredicted, take in 126 and 206 stars HR does not count as theirs. Which those stars are was not
    checked.
  - **What it shows.** The stopping rule was the recovery's limit: read from the rings taken together it holds every
    cluster's members the first read finds, seen and blind. It now stops late where the field near the cluster's motion
    is denser than the rings' mean, which is a reading, not checked: the field's level is one number over the disc
    within d50, and the field in motion is not flat. Both rules are one statistic of the rings; neither sets the band
    by the field's own shape. A reproduction of HR's membership on recovery; on purity, 3 of 6 blind and 15 of 25 seen
    at 90% or more. No fix is proposed here.

- **Run 11, after: who the extra stars are** (17 Dec 2026; Tom: "Run the check on who the extra stars are";
  `runs/blc/blc11_extra.py`, `runs/blc/run11-extra.txt`). No prediction: a look at run 11's selections, its kills
  unchanged. In the eight cones where purity fell under 90%, the stars the route kept that HR does not count as the
  target's were matched against HR's members of every cluster in the cone (VizieR's CfA mirror by position, each list
  asked twice and kept when the two agreed).
  - **653 of the 655 belong to no HR cluster**; 2, in IC 2391's cone, are HSC 2156's. The route does not merge a
    neighbouring group HR names apart: what it takes in is field.
  - | Cone | Extra | In no HR cluster | Their median distance from the pivot (mas/yr) | The members' | D | Extra past D/2 |
    | --- | --- | --- | --- | --- | --- | --- |
    | alpha Persei | 79 | 79 | 4.37 | 1.34 | 7.70 | 61% |
    | IC 2391 | 40 | 38 | 3.79 | 1.18 | 5.58 | 68% |
    | Ruprecht 147 | 23 | 23 | 1.96 | 0.55 | 2.49 | 83% |
    | NGC 6633 | 46 | 46 | 1.30 | 0.40 | 1.64 | 80% |
    | NGC 2451B | 129 | 129 | 1.25 | 0.33 | 2.19 | 64% |
    | UPK 545 | 27 | 27 | 1.38 | 0.44 | 1.77 | 89% |
    | FoF 2383 | 126 | 126 | 1.04 | 0.28 | 2.01 | 52% |
    | OC 0470 | 206 | 206 | 0.73 | 0.25 | 1.36 | 52% |
  - **The band is several times wider than the members.** The target's members lie at a median of a fifth to a
    third of D from the motion's pivot, and almost none past D/2 (0% to 15%); the extra stars lie at three to four
    times the members' distance, half or more past D/2. The cumulative score, (C − B)/√(C + B), keeps rising while a
    ring holds a few stars more than the field's mean level, so a field a little above that level near the cluster's
    motion carries the edge out well past the members, as read after run 11.
  - **What it shows.** Purity's losses are the band's, not a naming difference with HR: a run 12 would mend the
    edge, not the comparison. Half the extras in FoF 2383 and OC 0470 lie inside D/2, nearer the members; whether
    some are cluster stars HR left out (fainter, or poorer astrometry) was not checked.

- **Run 12's prediction, the field's level read beside the cluster in parallax** (written 17 Dec 2026 after the
  check on run 11's extra stars and before any script for it was run or any star of its new cones fetched; Tom:
  "yes", to "Should I write and run BLC run 12 with a tighter band edge, or close BLC?"). One step of run 11's route
  changes, the background the band's edge is read against; everything else is `route11`'s text.
  - **Why.** After run 11, 653 of the 655 stars it took in beyond HR's members were field, at three to four times the
    members' distance from the motion's pivot: the band ran on because the field near a cluster's motion is denser
    than the mean level of rings 64 to 255, which is one number over the whole disc.
  - **The rule.** The field's shape is read from stars that share the cluster's sky and nearly its distance but not
    its parallax slots: the sidebands, ϖ > 0 with 3 ≤ |P6 − p6| ≤ 5 (the six 6-read slots just outside the bound of
    ±2), within R/2 and d < d50, counted in the same 256 rings (sb_j). Their level is set to the bound's own on the
    outer rings: s = Σ rn_j / Σ sb_j over rings 64 to 255, and B_j = s·(sb_0 + … + sb_j), the field expected in rings 0
    to j with the shape it has near the cluster's motion. Z_j = (C_j − B_j)/√(C_j + B_j), J = 1 + the first j where it
    is greatest, as run 11. Where the sidebands hold no star in rings 64 to 255, B_j is run 11's, (j + 1)·F. Like the
    parallax's read, the contrast is with the neighbouring slots.
  - **Part A, the thirty-one clusters already seen** (runs 2 to 11, the same cones, sha256 checked): N1 to N4 as L1
    to L4. Kills KN1x to KN4x with each cluster's letter (a to y, A to F): 124 in all. Not evidence.
  - **Prediction, part A: 17 of 124 killed.** N1 is run 9's first read: KN1l, KN1n, KN1o, KN1x. Lost before the
    band, as before: KN2k, KN3k, KN4k, KN2n, KN3n, KN4n, KN2o, KN3o. Purity under 90% where the extras sit near the
    core or a group shares the cluster's motion and distance: KN3m (NGC 1980), KN3q (HSC 2636), KN3y (NGC 2451B, 86%
    even at run 9's narrow band), KN3E (FoF 2383) and KN3F (OC 0470), half of whose extras lay inside D/2. Mended:
    alpha Persei, IC 2391, Ruprecht 147, NGC 6633 and UPK 545 back over 90% pure (KN3s, KN3b, KN3i, KN3j, KN3A not
    killed), and every recovery run 11 brought over 90% kept there.
  - **Expected strains, written before (not kills).** A cluster's own stars whose parallaxes scatter past the bound
    fall in the sidebands near the pivot and raise B where the members are: the band may stop short in a far cluster
    or a nearby wide one (M67 at 1.15 mas, KN2h; the Pleiades and Praesepe, whose sidebands lie at the address's top
    end). Alessi 34 and Mamajek 4, mended by run 11, may lose members again (KN2u, KN2x).
  - **Part B, blind: six clusters no run has seen, by run 10's rule set before looking at any star** (open, N ≥ 150,
    |b| ≥ 5°, 2 < ϖ < 5 mas, not among the thirty-one; the six richest; fifty-five rows qualify). Cones, checks and
    member lists as run 11's (`runs/blc/fetch12.py`).

  | Cluster | Centre (RA, Dec) | b | Radius | HR mean (μα*, μδ) | HR ϖ | 4.74·|μ|/ϖ | HR N | r50 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | OC 0450 | 118.138°, −42.432° | −7.7° | 2.07° | (−11.398, +4.659) | 3.051 | 19.13 km/s | 398 | 3.14° |
  | CWNU 1044 | 129.930°, −51.859° | −6.2° | 1.84° | (−11.640, +9.761) | 2.706 | 26.61 km/s | 377 | 2.30° |
  | Alessi 24 | 260.978°, −62.818° | −14.7° | 1.39° | (−0.430, −8.963) | 2.042 | 20.83 km/s | 371 | 0.41° |
  | Pozzo 1 | 122.375°, −47.354° | −7.7° | 1.93° | (−6.364, +9.437) | 2.847 | 18.95 km/s | 365 | 0.42° |
  | Teutsch 35 | 294.084°, +35.708° | +7.2° | 1.36° | (−0.630, −2.477) | 2.000 | 6.06 km/s | 337 | 0.52° |
  | CWNU 1024 | 104.286°, −27.392° | −11.0° | 1.70° | (−5.545, +6.018) | 2.495 | 15.54 km/s | 336 | 1.93° |

  - **O1 to O4**, for each: as N1 to N4. Kills KO1x to KO4x, x = G (OC 0450), H (CWNU 1044), I (Alessi 24), J (Pozzo
    1), K (Teutsch 35), L (CWNU 1024): 24 in all. This part is the evidence; the route is frozen at this commit.
  - **Prediction, part B: 1 of 24 killed, KO3K.** Teutsch 35 moves at 2.6 mas/yr, inside the field's own peak of
    motion, where the field outnumbers a poor cluster in every ring and any band takes it in (NGC 1980, NGC 6633 and
    Collinder 69 were the slow ones before). The three spread past their cones (OC 0450, CWNU 1044 and CWNU 1024, r50
    1.9° to 3.1°) are predicted found and recovered as UPK 545 was.
  - **Expected strains, written before (not kills).** Pozzo 1 lies in Vela with NGC 2547 and Gulliver 9 and the Vela
    OB2 groups at like distances and motions (KO1J, KO3J). OC 0450's members are spread over more than its whole cone
    (r50 3.14° against R 2.07°), so few stand within R/2 (KO1G, KO2G).
  - **Reported:** as run 11's, with s, the sidebands' rings and B_J.

- **Run 12, the field's level read beside the cluster in parallax** (17 Dec 2026; `runs/blc/fetch12.py`,
  `runs/blc/blc12.py`, `runs/blc/run12.txt`). **Part A: 24 of 124 killed against 17 predicted; every predicted kill
  made, seven unpredicted (KN3s, KN2h, KN3i, KN3j, KN2m, KN2u, KN3A). Part B, blind: 8 of 24 killed against 1
  predicted (KO3G, KO1H to KO4H, KO3J, KO1L, KO3L killed; KO3K, predicted, not); 15 of 24 as written.** `route12` is
  `route11`'s text with its background replaced, by asserted replacements; the six new cones fetched after the
  prediction was committed, every strip equal to the archive's count and every member list equal to the table's N.
  - **Part A, a trade and no gain.** IC 2391 mended (94.85% pure against 88.02%), and NGC 1039, Gulliver 9, NGC 752
    and NGC 2547 purer; but alpha Persei (86.59%), Ruprecht 147 (79.32%, worse than run 11's 89.05%), NGC 6633
    (86.99%) and UPK 545 (83.84%) stay or fall under 90%, the sidebands' scale s carrying the band wider there (J 22,
    9, 35, 25). M67 lost again as the strain written (81.85%; s 7.86, its own stars scattered past the bound raising
    B where its members are; D 0.34), Alessi 34 to 89.27% and NGC 1980 to 89.88%. Across the thirty-one, purity 90%
    or more in 19 (run 11's rule 18) and recovery 90% or more in 25 (run 11's 28).
  - | Blind | Kept cell (HR's) | J, D (mas/yr) | Recovery | Purity | 4.74·|μ|/ϖ (HR) | Killed |
    | --- | --- | --- | --- | --- | --- | --- |
    | OC 0450 | (56, 57, 59) (same) | 65, 4.80 | 94 of 94 (100%) | 27.25% | 18.99 (19.13) | O3 |
    | CWNU 1044 | (48, 62, 61) ((49, 57, 58)) | 1, 1.76 | 0 of 117 | 0% | 24.33 (26.61) | O1 to O4 |
    | Alessi 24 | (94, 42, 56) ((95, 42, 56)) | 9, 1.02 | 96.60% | 91.82% | 20.62 (20.83) | none |
    | Pozzo 1 | (44, 55, 58) ((44, 54, 58)) | 20, 2.02 | 94.29% | 33.22% | 18.93 (18.95) | O3 |
    | Teutsch 35 | (90, 7, 57) (same) | 13, 0.87 | 98.20% | 94.38% | 6.03 (6.06) | none |
    | CWNU 1024 | (48, 57, 57) ((47, 57, 57)) | 22, 2.01 | 100% | 58.29% | 15.90 (15.54) | O1, O3 |
  - **Blind.** Teutsch 35, slow at 2.6 mas/yr, was found whole (the prediction wrong), and Alessi 24. CWNU 1044's
    first read kept IC 2391's cell, (48, 62, 61), the same as in IC 2391's own cone: IC 2391 stands about a degree
    away, inside CWNU 1044's R/2, and outnumbers it. CWNU 1024's fine slot is two from HR's. OC 0450 (r50 3.14° in a
    cone of 2.07°: 94 members fetched) and CWNU 1024 (109) are poor in their cones and take in field over a wide band;
    Pozzo 1, in Vela, takes in 210 stars beside its 105 members kept; which they are was not checked.
  - **What it shows.** Reading the field beside the cluster in parallax does not fix the edge: it moves purity one
    way in some cones and the other in others, and costs recovery where a cluster's own parallaxes scatter into the
    sidebands. Runs 9, 11 and 12 set the band three ways; each mends what the last broke and breaks something else,
    and blind each loses half the poor clusters' purity. Across runs 2 to 12, the first read keeps the asked cluster's
    cell or the one beside it in 33 of 37, and with run 11's rule recovery reaches 90% in 28 of the 31 run with it;
    purity against HR does not follow from any of the three. No fix is proposed here.

- **BLC closed** (17 Dec 2026; Tom: "yes", to "Should I write the BLC closing entry?"). Twelve runs on thirty-seven
  clusters from Hunt & Reffert 2023, five blind sets fetched after their predictions were written. No further run is
  planned under this code.
  - **Reproduced.** Clusters found and their members recovered from slopes, medians and contrasts alone, with no mean,
    total or angle in the route: the first read (a word of bearing, speed and parallax, held to the inner half of the
    cone, the cell weighed against its ring by (n − m)/√(n + m)) keeps the asked cluster's cell or the one beside it in
    33 of 37; with run 11's band, members recovered at 90% or more in 28 of 31, all six of run 11's blind set among
    them; the tangential speed within 1 km/s wherever the cluster was found.
  - **Not reproduced.** Hunt & Reffert's edges. Purity at 90% or more in 19 of 25 under run 9's band (runs 9 and 10),
    18 of 31 under run 11's and 19 of 31 under run 12's, and half or fewer of each blind set's poor clusters; the stars taken in are field (653 of
    655 in no HR cluster, run 11). The route reads the band as a cut of whole rings; HR weigh each star against a model
    of the field; where a cluster thins into a field of like density, no cut matches both (a reading, not checked).
  - **Where it fails at the first read.** A richer group or a chance cell in the cone outscores the asked cluster
    (NGC 2451A, HSC 2907, Collinder 69, CWNU 1044): the read answers what stands out most in the cone, not which one was
    named.
  - **Kept for any later work.** The fetches check every strip against the archive's count and every member list
    against the cluster table's N (`fetch10.py` to `fetch12.py`); a plan entry is appended, never written over the file
    (runs 8 to 10 overwrote it; restored before run 11).
