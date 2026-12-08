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
