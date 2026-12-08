# VGT: stacking on measured lines (Lorentzian widths add, the Gaussian does not stack with them)

*Plan, predictions and kills written 8 December 2026, before any spectrum value was read (Claude; Tom: "Yes", to the
Voigt stacking test proposed in SPN R1573 and R1585, "to be planned with predictions before any data"). The data were
found by a search that read only descriptions, file names and column headers. Nothing above the "Runs" line is edited
after the run.*

## The claim

SPN R1573 (§2 of the physics paper): a weight set by the standpoint's height alone whose heights stack is the Cauchy, the
stable law of index 1, and independent Lorentzian causes of a line's width add their widths linearly; a spread whose
widths add as squares (thermal velocities, an instrument's noise) is the Gaussian, laid over the stage and never the
stage itself; a Voigt profile is the stage's Lorentzian with the Doppler Gaussian laid over it. On a line measured at
several pressures:
- the Lorentzian half-width is the sum of the pressure cause and the natural one, Γ_L(P) = Γ₀ + γP, with Γ₀ (natural,
  of order 10⁻⁹ cm⁻¹ here) negligible: linear through the origin;
- the Gaussian half-width is the Doppler width alone, set by temperature and mass, the same at every pressure.

## Known beforehand

- Textbook spectroscopy says the same (Voigt profile; pressure broadening linear in pressure in the impact limit). A
  normal line-shape analysis predicts every number below; the run checks the stage's stacking on measured lines, not a
  rival's failure (R950: where both apply they agree).
- CO₂ near 1.6 µm at 295 K: Doppler HWHM 0.00578–0.00580 cm⁻¹ (computed here from T and the mass of ¹²C¹⁶O₂ at 6230 and
  6255 cm⁻¹); HITRAN air broadening about 0.07 cm⁻¹ atm⁻¹, so Γ_L from about 0.005 cm⁻¹ at 50 Torr to 0.07 cm⁻¹ at
  750 Torr (general values, not from these files).
- The data's own paper (Mondelain et al., JQSRT 288, 2022, 108267) fits beyond Voigt: quadratic speed-dependent
  Nelkin–Ghatak with line mixing. In a free Voigt fit, Dicke narrowing and speed dependence are known to pull the fitted
  Gaussian width below the thermal value as pressure rises and to leave W-shaped residuals of 0.1–1%; weak line mixing
  from neighbours at 750 Torr. So a floated Gaussian is not expected to stay at the Doppler value at high pressure; the
  predictions say where.
- Draw's labs: nothing on line shapes.

## Keep the case

Wavenumber, widths and pressure are amounts (cm⁻¹, Torr). The test is on ratios: Γ_L/P's constancy, Γ_G against its
computed Doppler value, the shape's residuals relative to the peak. The bridge from the stage to the amounts is the
pressure (a count of collisions per time), named; the geometry gives only the forms (Lorentzian, linear stacking).

## Data and set-up

LIPhy CW-CRDS, CO₂ 30013–00001 band in synthetic air (398.9 ppm), Zenodo record 7685149 (CC-BY-4.0), files fetched one
by one through the Zenodo API; sha256 of each recorded; not committed. Lines R(6), R(12), R(16), R(18), R(20). The main
test uses the 295 K files (50, 100, 250, 500, 750 Torr; 700 where the record has it); the other temperatures are a
second test (V5). Columns: wavenumber (cm⁻¹), loss rate (10⁻⁶ cm⁻¹), T (°C), P (Torr). Several frequency-offset scans
of one condition are merged and sorted by wavenumber.

Per spectrum, least squares on the whole span given: a linear baseline plus one Voigt (centre, area, Γ_G, Γ_L), two ways:
**(a)** Γ_G fixed at the Doppler value computed from the file's T; **(b)** Γ_G free. Also a pure Lorentzian and a pure
Gaussian (baseline, centre, area, one width). Residuals in units of the peak height.

## Predictions

- **V1 (linear stacking).** Per line, fit (a)'s Γ_L against P with a straight line: intercept |Γ₀| ≤ 0.002 cm⁻¹ and every
  point within 4% of the line (relative to its own Γ_L); the slope, per atmosphere, between 0.05 and 0.09 cm⁻¹ atm⁻¹.
- **V2 (the Gaussian does not stack).** Fit (b)'s Γ_G at 50 and 100 Torr within 10% of the Doppler value; at every
  pressure Γ_G does not exceed the Doppler value by more than 10% (narrowing can lower it, nothing in the stacking raises
  it). Not a prediction: how far it falls at 500–750 Torr (Dicke narrowing, known).
- **V3 (the Voigt, not one law).** At 50 Torr the pure Gaussian's residual sum of squares is at least 3 times (a)'s; at
  750 Torr the pure Gaussian's at least 10 times (a)'s; at every pressure the pure Lorentzian's at least as large as (a)'s;
  and the pure Lorentzian's excess over (a), as a ratio, falls from 50 to 750 Torr (the stage's share growing).
- **V4 (the shape left over).** (a)'s largest residual ≤ 3% of the peak at every pressure (the known speed-dependence
  residual is 0.1–1%).
- **V5 (temperature: the Gaussian follows T, the stacking keeps linear).** At 250 and 320 K, V1's linearity (every point
  within 4%, |Γ₀| ≤ 0.002 cm⁻¹) holds; the slope at 250 K exceeds that at 320 K (fewer collisions' worth of width per
  Torr as T rises, the known T⁻ⁿ with n > 0).

A kill of V1 or V2's first clause on most lines would say the stacking does not hold on these lines in the Voigt's
terms. A kill of V3 or V4 says something about this data's shape (line mixing, a neighbour, the baseline) to be named.

## What would not be shown

That the impact theory or the Voigt is right in detail (the authors' own fits go beyond it). Not new spectroscopy: the
run checks that measured widths stack as the stage says, the Lorentzian linearly and the Doppler Gaussian apart.

## Runs
