# CPV: the Hyades' convergent point by votes

*Plan, predictions and kills written 17 December 2026, before the run's script and before the field stars were fetched
(Claude; Tom: "proceed with the convergent point", after "each sweep and parallax results in a bit, we should be able
to use this set up to do interesting things"). The code was checked free first (no `plans/cpv-plan.md`, no `runs/cpv/`,
no CPV in SPN). The member data are HYC's, already read there. They were refetched into an empty cache with
`runs/hyc/fetch.py`, and `runs/hyc/hyc.py` gave HYC run 1's output line for line (the files' sha256s differ because
VizieR's header carries the date of the fetch). Nothing above the "Runs" line is edited after a run.*

## The question

HYC found the Hyades' convergent point from bearings alone. Each member's motion on the sky gives the pole m̂ of its
great circle, a direction with no scale. The point is the least eigenvector of Σ m̂m̂ᵀ, a least-squares fit, the mean's
kind. It agreed with the DHV's mean velocity to 0.145°.

Here the point is found as the series' setup finds things, a bit at a time.
- **A sweep:** for the candidate point C, each star gives one bit: which side of its great circle C lies on,
  bᵢ = sign(m̂ᵢ·C).
- **Parallax:** the pivot is moved by the votes. Each star pushes C toward its own circle, along its pole's direction in
  the tangent plane, with weight ±1 whatever its distance from it.

The point where the votes balance is the least-absolute point, Σ|m̂ᵢ·C| least: the median's kind (R1609). It has no
squares, no eigen-solver and no total. What a vote cannot be moved by is a far star's size, only its side.

KNV showed the read's robustness does not reach a lean the data share, so this plan tests robustness against a real
lean. Field stars near the Hyades move by the Sun's reflex motion, which converges on another point. They are added to
the members at known shares, and both points are watched as they move.

## Known beforehand

- HYC run 1 (494 members, Babusiaux et al. 2018; Gaia DR3): the eigenvector point is (97.285°, +6.967°). The DHV's mean
  velocity points to (97.418°, +6.907°), at 46.431 km/s. The convergent point's distances match Gaia's parallaxes
  (median ratio 1.0068, spread 2.0%). Every great circle passes the point within 5.7°.
- Least squares and least absolute deviations are classical (Boscovich 1757 and Laplace for the absolute; Legendre and
  Gauss for the squares). The least-absolute point is robust to a share of outliers but not beyond about half. Sign
  descent is the subgradient method.
- The convergent-point method's own robust variants (for example de Bruijne 1999's maximum-likelihood method with
  member rejection) exist. This run does not compete with them: it asks what bits alone give.

## Data

- **The members:** HYC's, as above (494 with five-parameter astrometry; 158 with radial velocities whose errors are
  under 1 km/s).
- **The field:** Gaia DR3 (ESA/Gaia/DPAC, CC BY-SA 3.0 IGO) stars within 20° of (66.75°, +15.87°), with parallax 10 to
  40 mas, G < 14, five-parameter astrometry, and not in Babusiaux's member list. Fetched by `runs/cpv/fetch.py` into
  the cache, sha256 recorded. Named risk: unlisted Hyades stars (the tidal tails) may be among them. They move with the
  cluster and would not pull the point.

## The routes, fixed before the run

- **The vote point:**
  - Start at C₀ = the direction (66.75°, +15.87°), the cluster's place on the sky (about 31° from the answer, chosen
    from positions alone).
  - Each step:
    - the bits bᵢ = sign(m̂ᵢ·C);
    - the push g = Σ bᵢ(m̂ᵢ − (m̂ᵢ·C)C);
    - the step C ← normalize(C − η·g/|g|).
  - η starts at 0.1 rad and halves whenever the push reverses (g·g_prev < 0). Stop when η < 10⁻⁸, or after 5000 steps.
  - The sense is chosen, as in HYC, so that the stars move toward it.
- **The eigenvector point:** HYC's route, unchanged.
- **Field shares:** f = 10%, 25% and 40% of the sample. f is the field's share, so 494·f/(1 − f) field stars are drawn
  at random (seed 1) from the fetched field and added to all 494 members.

## Predictions

- **V1 (members only, the two fits agree).** The vote point lies within 0.3° of the eigenvector point.
- **V2 (members only, against the DHV).** The vote point lies within 0.5° of the DHV's mean velocity's direction.
- **V3 (members only, the distances).** With the vote point in place of the eigenvector point, the median of
  ϖ_cp/ϖ_Gaia is within 2% of 1, and its robust spread is under 5%.
- **V4 (the lean, at f = 25%).** The vote point moves less from its members-only place than the eigenvector point does
  from its own.
- **V5 (how far, at f = 25%).** The vote point stays within 1° of its members-only place.

**Reported, not predicted:**
- both points at f = 10% and 40%;
- the field's own vote point (field alone);
- the steps taken and the bits used;
- the share of members' bits on each side at the end;
- the calls: one root a star for m̂, then no root and no call in the votes but the normalization's root a step; the
  eigenvector point's eigen-solver.

## Kills

- **KV1:** the vote point more than 0.3° from the eigenvector point, members only.
- **KV2:** more than 0.5° from the DHV's direction.
- **KV3:** the median ratio off 1 by more than 2%, or the spread 5% or more.
- **KV4:** at f = 25% the vote point moves as far as the eigenvector point, or farther.
- **KV5:** at f = 25% the vote point moves more than 1°.

A reproduction: the convergent-point method (Boss 1908) found by least absolute deviations (Boscovich), the subgradient
moved by signs. The reading is the series': a point found by sweeps and parallax, one bit a star a step, with no squares
and no total.

## Runs

- **Run 1** (17 Dec 2026; `runs/cpv/fetch.py`, `runs/cpv/cpv.py`, `runs/cpv/run1.txt`). **KV1 to KV4 not killed; KV5
  killed.**
  - **Data.** HYC's 494 members (refetched; HYC run 1's output reproduced line for line). The field: 3,700 Gaia DR3
    stars under the plan's cut, 3,416 of them not listed members (sha256 d02e0e64…62c5).
  - **V1 held.** The vote point is (97.252°, +6.977°), reached from the cluster's own place 31° away in 193 steps (95,342
    bits in all). It lies 0.034° from the least-squares eigenvector point. At the end the members' bits split 248 to 246.
  - **V2 held.** It is 0.179° from the DHV's mean velocity (the eigenvector point's distance is 0.145°).
  - **V3 held.** With the vote point, the 158 stars' distances give a median ϖ_cp/ϖ_Gaia of 1.0082, with spread 2.0%.
  - **V4 held.** At a 25% field share the vote point moves 17.66° and the eigenvector point 25.71°.
  - **V5 killed.** At 25% the vote point moves 17.66°, far beyond 1°.
  - **Where the break lies.**
    - At a 10% field share (55 stars) the vote point moves 0.74°, while the eigenvector point moves 17.65°, 24 times as
      far.
    - At 25% both are carried off: the vote point to (80.40°, +13.03°), where the eigenvector point already was at 10%.
    - At 40% both lie near the field's own point.
  - **What the field leans toward.** The plan expected the field to lean toward the Sun's reflex motion. Its own points
    are (68.89°, +15.54°) by votes and (68.20°, +15.58°) by squares: the field's own centre on the sky. Every star's great
    circle passes through the star, so stars gathered within 20° of one place have circles that crowd there, whatever
    their motions. The field's lean is that geometry, a lean shared by every field star, stronger than its reflex motion.
  - **What it shows.**
    - Members only: a point found by sweeps and parallax, one bit a star a step, with no squares, no eigen-solver and no
      total, matches the least-squares point to 0.03° and the DHV's direction to 0.18°. Every star's distance then
      follows as in HYC.
    - Against a shared lean, the votes hold where the squares give way: at a tenth of the sample, 0.7° against 17.6°.
      Least squares moves as soon as any lean enters.
    - The votes have their own breaking point, between a tenth and a quarter. Past it a crowd whose circles share one
      place outvotes the cluster. That is what KNV found in another form: no read of the data alone holds against a lean
      shared by enough of them.
    - The kill stands as recorded. The plan's 1° at 25% asked more than the least-absolute point's breakdown allows
      against a lean this coherent.
  - A reproduction: the convergent-point method (Boss 1908) found by least absolute deviations (Boscovich 1757), the
    subgradient stepped by signs. Its robustness and its breakdown are classical. The reading, a point found one bit a
    star a step, is the series'.
