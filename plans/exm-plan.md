# EXM: exoplanet masses, the median and the weighted mean against the latest solution

*Plan, predictions and kills written 17 December 2026, before any mass value was read (Claude; Tom: "plan and run the
exoplanet mass test", the stock-take's second field for KNV's design, `plans/stock-take-dec-2026.md`). The code was
checked free first (no `plans/exm-plan.md`, no `runs/exm/`, no EXM in SPN). Before writing, only the design was read:
which planets have how many solutions, each solution's quoted errors, its reference and its date. No mass was fetched.
The bands below come from whole samples simulated on that design (R1668), run before the masses were fetched
(`runs/exm/design.py`, `runs/exm/bands.txt`). Nothing above the "Runs" line is edited after a run.*

## The question

KNV scored the read's median and the carried weighted mean of particle-physics measurements against values known
later. The weighted mean was nearer in five quantities of eight (K1 held), its quoted intervals failed (K2 held), and
where it failed the median failed with it (K3 and K4 killed): the older measurements leaned together. The stock-take
asked for a second field where the carried route must declare σ and the samples may be contaminated. Exoplanet masses
are such a field: one planet's mass is published again and again, each solution with its own quoted errors, and the
errors are known to be understated by stellar activity, the adopted stellar mass and the choice of orbital model.

The SHV side: the median, read from the order of the solutions alone, declaring no σ (R1609, R1580). The DHV side: the
inverse-variance weighted mean, every quoted σ taken as a declared amount. Neither estimate is new (Stigler 1977). No
bridge from unit relations to amounts is crossed: every number is a mass in Jupiter masses, scored in quoted σ.

## Known beforehand

- KNV run 1 (above): weighted mean nearer 0.628; its 1σ interval held 0.471; where z_w > 3 the median was nearer in
  0.500; the median's interval held 0.599 against a nominal 0.821, the older values leaning together.
- HMD: on H₀ the median and the weighted mean part (68 against 66.4), errors Student's t with ν about 2.
- Bailey (2017) and Henrion and Fischhoff (1986): quoted errors are too small across the sciences.
- In the exoplanet literature, mass solutions are known to scatter beyond their errors between teams (stellar
  activity in radial velocities, the adopted stellar mass, the number of planets fitted); later solutions often reuse
  earlier radial velocities with new ones added.
- R1668 itself: the median interval's nominal confidence (0.826 here) is not what it should hold against a latest value
  that has noise of its own: on this design, with honest errors, it holds 0.62 (below). Only the simulation says this.

## Data

The NASA Exoplanet Archive, table `ps` (Planetary Systems: one row per planet per reference), through its TAP service
(`https://exoplanetarchive.ipac.caltech.edu/TAP/sync`), fetched 17 December 2026. The archive's data are public
(NASA/IPAC; acknowledgement requested). Rows with `pl_bmassprov = 'Mass'` (a true mass, not M sin i), `pl_bmassj > 0`
and both errors present.
- The design (no masses): `select pl_name, pl_refname, pl_pubdate, default_flag, pl_bmassjerr1, pl_bmassjerr2 from ps
  where …`, 4,771 rows, sha256 `8bfd9bd0bf498f416c19d6a5162f88e085edfbbe1efcf97c174e764abc0096a1`.
- The masses: the same query with `pl_bmassj` added, fetched after this plan is pushed; its sha256 goes in the run.

## The rule, fixed before the run

1. A solution is a planet's row from one reference (`refstr` in `pl_refname`), with both errors above 0 and a
   publication month. Its σ is the mean of its two errors. Where a reference gives a planet several rows, the default
   row is taken if it is one of them, else the one with the smallest σ.
2. A planet takes part when it has at least 4 solutions. They are ordered by `pl_pubdate`; the latest is today's value
   T with σ_T, the earlier n ≥ 3 the older set. A planet whose latest month is shared by two solutions is left out.
   **No precision cut on T** (KNV's σ_T ≤ σ_w/3): on this design σ_T ≤ σ_w leaves 31 planets, and the simulated bands
   on 31 are too wide to test anything (E1's 0.42 to 0.77). T is noisy, so it is scored with its own σ.
3. The design: **252 planets, 1,109 older solutions** (3 to 16 a planet; 89 with 3).
4. On the older set: the median m; the weighted mean w = Σ(xᵢ/σᵢ²)/Σ(1/σᵢ²), σ_w = (Σ1/σᵢ²)^(−1/2), unscaled; the
   median's order-statistic interval [x₍ₖ₎, x₍ₙ₊₁₋ₖ₎], largest k with binomial (n, ½) confidence ≥ 68.27%.
5. Scored against T: z_w = |w − T|/√(σ_w² + σ_T²); "nearer" compares |m − T| and |w − T|.

## The bands (R1668)

2,000 whole samples of the 252 planets, each solution and T drawn as a Gaussian about one value with its own quoted σ
(the declarations taken as honest), every statistic computed as on the data (`runs/exm/bands.txt`, seed 20261217):

| Statistic | Honest mean | 2.5% | 97.5% |
| --- | --- | --- | --- |
| E1: share where w is nearer than m | 0.562 | 0.504 | 0.623 |
| E2: share with z_w ≤ 1 | 0.684 | 0.627 | 0.738 |
| E4: share of T inside the median's interval | 0.625 | 0.568 | 0.679 |
| planets with z_w > 3 | 0.67 | 0 | 3 |

## Predictions

- **E1 (the declared σ carry nothing the order lacks).** The weighted mean is nearer to T in at most the honest band's
  lower edge, 0.504 of the planets: where quoted errors are understated by different amounts from team to team, their
  weights rank the solutions wrongly, and the median is at least level. This is the opposite of KNV's K1, and is
  predicted because this field's errors are known to be understated unevenly.
- **E2 (the declarations fail).** z_w ≤ 1 in fewer than 0.627 of the planets (below the honest band).
- **E3 (where the declaration fails, the read holds).** Among planets with z_w > 3 (the honest model expects under one),
  the median is nearer to T in more than half. Void with fewer than 10 such planets.
- **E4 (the order alone holds).** The median's interval holds T at a share inside the honest band, 0.568 to 0.679: the
  solutions scatter independently, so the order keeps its confidence while the declared σ lose theirs. Named risk, as
  in KNV: later solutions reuse earlier radial velocities and stellar masses, a shared lean, which would put it below.

**Reported, not predicted:** the medians and 90th percentiles of z_w and z_m; the results with σ_T ≤ σ_w (31 planets)
and σ_T ≤ 2σ_w; the share of E1 by the number of older solutions (3, 4, 5 or more).

## Kills

- **EK1:** the weighted mean is nearer in more than 0.504 of the planets.
- **EK2:** z_w ≤ 1 in 0.627 or more.
- **EK3:** among z_w > 3, the median nearer in half or fewer (void below 10 such planets).
- **EK4:** the median interval's share outside 0.568 to 0.679.

A reproduction whichever way it falls: robust against weighted estimation on a real record, and understated errors,
are classical (Stigler 1977; Henrion and Fischhoff 1986; Bailey 2017). The run's piece is whether the split KNV found
in particle physics (the declaration wins where it holds; where it fails the order fails too) holds in a field whose
errors fail differently.

## Runs

- **Run 1** (17 Dec 2026; `runs/exm/exm.py`, `runs/exm/run1.txt`). **EK1 and EK2 killed; E3 and E4 held.**
  - **The data.** The masses' file, 4,771 rows, sha256 `b6604d6d5ea21d45a7243bb3cf3f86011007dd4e1710ff4f032e6bd405b0f092`,
    the same rows as the design. The rule gives the design's 252 planets and 1,109 older solutions.
  - **E1 killed.** The weighted mean is nearer to T in 0.544 of the planets, above the 0.504 the prediction allowed and
    inside the honest band (0.504 to 0.623): 0.573 with three older solutions, 0.528 with four, 0.527 with five or more.
    The declared σ carry as much as honest errors would, not less.
  - **E2 killed.** z_w ≤ 1 in 0.722, inside the honest band (0.627 to 0.738), not below it. The core of the declarations
    holds. Their tail does not: z_w ≤ 2 in 0.861 (against 0.954) and z_w ≤ 3 in 0.921 (against 0.997); 20 planets miss
    by more than 3σ where the honest model expects 0.67. z_w has median 0.55 and 90th percentile 2.43; z_m 0.66 and 2.91.
    A median z_w of 0.55, below a Gaussian's 0.67, is what a T sharing radial velocities with the older solutions gives.
  - **E3 held.** Of the 20 planets with z_w > 3, the median is nearer in 14 (0.700). Under ½ that many or more has
    chance 0.058, so it does not clear a two-sided 95% point on its own. KNV's K3 was killed on the same test (0.500).
  - **E4 held.** The median's interval holds T in 0.591, inside the honest band (0.568 to 0.679), against a nominal 0.826
    that the honest model itself does not reach, T having noise of its own.
  - **Reported.** With σ_T ≤ σ_w (31 planets): E1 0.581, E2 0.355, E3 4 of 4, E4 0.548. With σ_T ≤ 2σ_w (167): E1 0.581,
    E2 0.677, E3 10 of 15, E4 0.587.
  - **What it shows.** In this field the declarations hold at their core and fail in the tail: about one planet in
    twelve misses by more than 3σ, some thirty times the honest share. There the median is nearer in seven of ten, and
    the order's interval keeps its simulated confidence across all 252. So the misses here are scatter, single
    solutions off by themselves, which the order holds (R1609), not KNV's shared lean, which it could not. The weighted
    mean is still ahead overall (0.544), by what honest errors would give it. Both predictions against the declaration's
    core (E1, E2) were killed; the two about the tail and the order held.
  - A reproduction: robust against weighted estimation and understated errors (Stigler 1977; Henrion and Fischhoff 1986;
    Bailey 2017). The split by field, a lean in KNV and scatter here, is the run's own piece, at 20 planets in the tail.
    R1668 earned its place: the median interval's nominal 0.826 would have killed E4 at 0.591 had it been the band.
