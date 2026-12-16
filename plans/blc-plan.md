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
