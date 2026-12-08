# GRH: a pull measured at two heights, carried by the stage's law

Code GRH (GRV, "gravity sorted by direction", 23 November, is the exact check of the same kernel; this is its test on measured data).

Planned 8 December 2026, before either data file was fetched (Tom: "Yes", to the second of the stacking tests named in
R1573 and R1585: "a pull measured at two heights should carry from the lower to the upper by the stage's law at the
difference of the heights, with nothing fitted"; physics paper §12.2).

## The law

A pull's disturbance δg, harmonic above the ground, is carried from a level below to a level Δz above by Poisson's
integral: δg_up(P) = ∫ K(r) δg(Q) dA, K(r) = Δz / (2π (r² + Δz²)^{3/2}). K is the two-dimensional Cauchy (the stage's
law on a plane, laid at scale Δz, R1564); its transform is e^(−kΔz). Its scale is the difference of the heights, given
by the measurement, and nothing in it is fitted. Known beforehand: this is classical potential theory (upward
continuation, used in every airborne-gravity comparison); what is ours is only the reading, the stage's law at the
heights' difference.

## Data

NGS, the Colorado 1 cm geoid experiment (IAG WG 2.2.2, Wang et al. 2021), https://www.ngs.noaa.gov/GEOID/research/co-cm-experiment/,
public (US government):
- `Colorado_gravity_data.dat` (3 MB): 59,303 surface points, free-air anomalies; columns latitude, longitude,
  orthometric height, gravity anomaly, survey ID, year (readme); 35–40° N, 250–258° E.
- `GRAVD_ms05_median_debiased_1hz.txt` (21 MB): GRAV-D airborne block MS05, columns block, line, time, lat, lon,
  ellipsoidal height h (m), total gravity g (mGal). I read its first 200 bytes for the columns, which showed one row
  (h 5376 m, g 978431.8 mGal); no other value has been read.
- `Colorado_GPSBM_v2.2_08Feb18.txt` (37 KB): GPS on benchmarks, giving the geoid height N = h − H at 509 marks.
The data are not committed; sha256 recorded with the run.

"Debiased" in the airborne file's name says a bias was removed against something not stated; so the mean difference is
reported and not counted.

## Method (fixed before fetching)

1. Airborne disturbance: δg = g − γ(φ, h), GRS80 normal gravity at the ellipsoidal height (Somigliana with the
   second-order height term).
2. Surface disturbance: δg = Δg_FA + 0.3086 N mGal (N in m from the nearest GPS-benchmark mark), and ellipsoidal height
   H + N.
3. The surface points are block-averaged onto a 1′ grid (value and height); empty cells take the nearest filled cell.
   The area mean of δg is removed before continuing and added back after (a constant continues unchanged), so the
   truncation of the area costs nothing at zeroth order.
4. Each airborne point used (every 10th 1 Hz point, at least 0.5° inside the surface area's edges) gets
   δg_up = Σ K(r, Δz) δg_cell · area, with Δz its own ellipsoidal height minus the cell's, r the great-circle distance,
   over a cap of 1.5°; the discrete weights are scaled to the cap's analytic mass, 1 − Δz̄/√(R² + Δz̄²) (a quadrature
   correction, not a fit). Planar kernel; the Earth's curvature inside the cap's effective part is a few tens of metres.
5. The airborne data are low-pass filtered along track by GRAV-D; both the measured and the predicted series get the
   same further running mean of 15 points (~20 km) along each line, so neither is smoother than the other.
6. Statistics over all points used: the mean difference (reported, not counted), the RMS of the difference after it,
   and the correlation.

Alternatives, the same steps with another kernel:
- **N0, no continuation:** the surface grid's value under the aircraft.
- **NG, a Gaussian of the same half-width at half maximum** (0.766 Δz), normalized the same way.
- **The law at the wrong height:** Poisson with Δz × 0.5 and Δz × 2.

## Predictions

- **U1.** Poisson's prediction against the measured δg: correlation ≥ 0.95 and RMS (after the mean) ≤ 6 mGal. Killed if
  either misses. (Published remove-compute-restore comparisons with a global model reach 2–4 mGal; here there is no
  model, a planar kernel and a rugged surface, so the bound is wider.)
- **U2.** Poisson beats no continuation: N0's RMS ≥ 1.5 × Poisson's. Killed otherwise.
- **U3.** The heavy-tailed law beats the light-tailed one: Poisson's RMS < NG's. Killed otherwise.
- **U4.** The difference of the heights is the right scale: Poisson's RMS at Δz is lower than at 0.5 Δz and at 2 Δz.
  Killed if either is lower.

## Run 1, results (8 December 2026)

sha256: `Colorado_gravity_data.dat` d1013c51dc0d9454e9ed2afa936bed249c425a447ef46c0694f912fdb34d0b96;
`GRAVD_ms05_median_debiased_1hz.txt` 08e60788a425d6937d3eb27e370ff61967ea4e58c285d644c82f99b15e904815;
`Colorado_GPSBM_v2.2_08Feb18.txt` d0a1c04d8c66e81d10925239f6dac3935ccb8510232cdf3f78fb52311060dd15. Script
`runs/grh/grh.py DATADIR` (56 s), output `runs/grh/run1.txt`.

**What the plan did not say.** The surface file's fourth column is observed gravity (about 979,220 mGal), not the
free-air anomaly the readme names; the surface disturbance is therefore g − γ at the ellipsoidal height H + N, the same
formula as the airborne side (step 2's 0.3086 N is that formula's linearization, not needed). N from the nearest of the
509 GPS-benchmark marks runs −27.0 to −13.2 m. The 1′ grid is 21.5% filled from data, the rest by the nearest filled
cell. Airborne: 283,716 points on 56 lines at 5,209–7,906 m; 20,071 compared after every tenth point, the edges, and
the 15-point running mean. (A dead line writing the series to /dev/null was removed from the script after the run; no
output changes.)

| prediction from the surface | mean difference (not counted) | RMS after the mean (mGal) | correlation |
| --- | --- | --- | --- |
| N0, no continuation | −5.20 | 12.76 | 0.9212 |
| **Poisson at Δz** | −5.27 | **8.10** | 0.9667 |
| Poisson at 0.5 Δz | −5.37 | 9.17 | 0.9523 |
| Poisson at 2 Δz | −5.06 | 9.43 | 0.9727 |
| Gaussian, same HWHM | −5.44 | 11.12 | 0.9365 |

The measured airborne disturbance: mean 10.66, sd 30.01 mGal.

- **U1 KILLED**: correlation 0.967 (≥ 0.95 holds), but RMS 8.10 mGal against the bound of 6. The surface field carried
  up by Poisson's law with nothing fitted follows the flight's measured field, 30 mGal in spread, to 8 mGal; the
  published comparisons' 2–4 mGal need what this run left out (a global model removed and restored, the terrain's
  own pull, a spherical kernel, the 78% of cells with no measurement).
- **U2 not killed, narrowly**: no continuation 12.76 against Poisson's 8.10, a ratio of 1.58 (bound 1.5).
- **U3 not killed**: the light-tailed Gaussian of the same half-width does worse, 11.12 against 8.10.
- **U4 not killed**: the law at the difference of the heights does better than at half (9.17) or twice (9.43) that
  difference. (At twice the correlation is higher, 0.973, and the RMS worse: post hoc, not counted, the amplitude of the
  carried field is right only at Δz.)

**What it says.** A pull measured on the ground and carried to the aircraft by the stage's law on a plane, the
two-dimensional Cauchy at the scale of the heights' difference, matches the pull the aircraft measured better than no
carrying, better than a light-tailed law of the same width, and better at the measured difference of heights than at
half or twice it, with nothing fitted. The accuracy predicted was not reached: 8 mGal where 6 was promised, with the
largest omissions named above.

## Run 2, planned 8 December 2026 before the model or the DEM is fetched: the omissions put back

Tom: "Yes", to putting back what run 1 named as left out. The law is unchanged (Poisson's integral, the 2D Cauchy at the
heights' difference, nothing fitted); what changes is what it is asked to carry. Remove–compute–restore, the method the
published comparisons use: remove from the surface δg a global model's field and the residual terrain's pull, carry the
rest up by the law, restore the model and the terrain at the flight point, compare.

**Inputs added.**
- The experiment's global model, `Cnm_refB_v050317a_s2-2190zt_4` (same NGS page, 132,073,480 bytes; columns n, m,
  C̄nm, S̄nm, fully normalized; I read its first 600 bytes for the format). Constants taken as EGM2008's (GM
  3.986004415e14 m³ s⁻², a 6378136.3 m); the GRS80 normal field's zonals (J2 to J8) are subtracted. **Degrees 2 to 200
  only** (half-wavelength about 100 km): above that a combined model is built from the same terrestrial gravity, and
  using it would carry the surface data up by the model's own series instead of by the law under test.
- Topography: NOAA ETOPO1 (1′), from ERDDAP `etopo180`, 34–41° N, 111–101° W. I read three values to check the service.

**Method added (fixed now).**
1. Model disturbance δg_M = Σ_{n=2}^{200} (GM/r²)(n + 1)(a/r)^n Σ_m (ΔC̄nm cos mλ + S̄nm sin mλ) P̄nm(sin φ_c), at each
   point's own geocentric r, φ_c, λ.
2. Residual terrain (RTM, Forsberg 1984): a reference surface h_ref, the DEM's mean over a 1° box about each cell
   (matching degree 200); residual mass between h_ref and the DEM at ρ = 2670 kg m⁻³, its vertical pull summed over a
   1° radius on the 1′ cells, as exact prisms within 5 km and as vertical line masses beyond. At a surface point below
   h_ref the harmonic correction 4πGρ(H − h_ref) is added. The prism code is checked first against the Bouguer plate
   (2πGρ t = 0.1119 mGal m⁻¹).
3. Surface residual δg_r = δg − δg_M − δg_RTM per point; then run 1's steps 3–6 on δg_r (grid, mean removed, Poisson
   at each point's own Δz, the same running mean); at the flight point δg_M and δg_RTM are added back.

Stages reported: **A**, the model alone (no RTM); **B**, the model and the RTM.

**Predictions.**
- **U5.** Stage B: RMS (after the mean) ≤ 4 mGal and correlation ≥ 0.98. Killed if either misses.
- **U6.** Stage A's RMS is below run 1's 8.10. Killed otherwise.
- **U7.** Stage B's RMS is below stage A's. Killed otherwise.
- **U8.** On stage B the law still matters: no continuation of the residual (its nadir value, model and RTM restored at
  the flight) has an RMS ≥ 1.2 × Poisson's; the same-HWHM Gaussian and Poisson at 0.5 Δz and 2 Δz each do worse than
  Poisson at Δz. Killed if any of the four misses.

### Run 2, results (8 December 2026)

sha256: `Cnm_refB_v050317a_s2-2190zt_4` 318feb7f10f855fdb8dca31e06cff69791d1fc7be2211c1d478eb3cffbdcba05; `etopo.csv`
(ERDDAP `etopo180`, 34–41° N, 111–101° W, 421 × 601 nodes) 55cf84b33083330e1f749431fc06ac9aff7458d80cc19d169d381af23dddbe0c.
Script `runs/grh/grh2.py DATADIR`, output `runs/grh/run2.txt`. The prism check: a 100 m plate gives 11.1918 mGal
against 2πGρt = 11.1969 (the first try gave −11.19, the formula's sign for z up; flipped before the run). The script
first repeats run 1 (stage 0, the same numbers to the last digit). The model (2–200) at the surface: mean 12.99, sd
30.52 mGal; at the flight 10.48, 21.60. The RTM at the surface: mean −15.71, sd 29.05; at the flight 0.27, 21.35.

| stage | N0 | Poisson at Δz | at 0.5 Δz | at 2 Δz | Gaussian | Poisson's correlation |
| --- | --- | --- | --- | --- | --- | --- |
| 0 (run 1) | 12.76 | 8.10 | 9.17 | 9.43 | 11.12 | 0.9667 |
| A (model) | 13.10 | 8.00 | 9.36 | 8.82 | 11.51 | 0.9677 |
| B (model + RTM) | 6.15 | **4.58** | 4.97 | 4.87 | 5.66 | 0.9944 |

(RMS after the mean, mGal; mean differences −5.3 in stages 0 and A, +4.1 in B, reported and not counted.)

- **U5 KILLED**: correlation 0.9944 (≥ 0.98 holds), RMS 4.58 against the bound of 4.
- **U6 not killed, barely**: the model alone takes run 1's 8.10 to 8.00. Above 100 km the surface data were already
  carried well; the model adds little.
- **U7 not killed**: the residual terrain takes 8.00 to 4.58. Run 1's miss was the terrain's pull: the surface points
  stand on mountains whose own mass the plane law cannot carry, since its field is not harmonic between the points
  and the flight.
- **U8 not killed on all four**: on the residual the law still matters. No carrying 6.15 (ratio 1.34 ≥ 1.2), the
  Gaussian 5.66, the law at 0.5 Δz 4.97 and at 2 Δz 4.87, each worse than Poisson at Δz.

**What it says.** With the terrain's own pull taken out and put back, the surface pull carried up by the stage's law
on a plane, at the measured difference of heights, matches the flight's to 4.6 mGal with correlation 0.994, nothing
fitted; the published comparisons' 2–4 mGal are near but the 4 promised was not reached. In every stage the heights'
own difference is the best scale and the heavy-tailed law beats the light-tailed one of the same width; what run 1
lacked was not in the law but in what it was asked to carry.
