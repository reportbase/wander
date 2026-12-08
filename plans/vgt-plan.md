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

### Run 1 (8 December; `python3 -I runs/vgt/vgt.py <files>`, output `runs/vgt/run1.txt`): V1, V4, V5 hold on every line; V2 and V3 killed on every line

All 344 spectra files of the record fetched (1.8 MB; the record's 345th entry is ReadMe.txt); one sha256 over all files
sorted by name in `run1.txt`; not committed. Each condition's offset scans merged: 69 to 207 points over about 0.6 cm⁻¹.

| line | V1 at 295 K: Γ_L = Γ₀ + γP (γ in cm⁻¹ atm⁻¹; worst point) | V2: fit (b)'s Γ_G / Doppler at 50, 100, 250, 500, 750 Torr | V3: pure Lorentzian / (a), SS, 50 → 750 Torr | V4: (a)'s worst residual | V5: γ at 250 K, 320 K |
| --- | --- | --- | --- | --- | --- |
| R(6) | −0.00017 + 0.0819 P (1.18%) | 0.892, 0.826, 0.628, 0, 0 | 19.4, 5.6, 0.52, 0.50, 0.83 | 0.84% | 0.0912, 0.0771 |
| R(12) | −0.00017 + 0.0759 P (1.20%) | 0.889, 0.830, 0.716, 0.590, 0 | 16.6, 4.8, 1.07, 0.90, 0.82 | 1.12% | 0.0846, 0.0714 |
| R(16) | −0.00019 + 0.0732 P (1.07%) | 0.888, 0.824, 0.652, 0, 0 (700) | 20.0, 5.7, 0.61, 0.10, 0.38 | 1.11% | 0.0818, 0.0690 |
| R(18) | −0.00022 + 0.0724 P (0.63%) | 0.890, 0.828, 0.650, 0, 0 | 20.9, 6.0, 0.62, 0.27, 0.53 | 1.04% | 0.0809, 0.0681 |
| R(20) | −0.00019 + 0.0714 P (1.05%) | 0.892, 0.828, 0.659, 0, 0 (700) | 21.7, 6.1, 0.66, 0.09, 0.33 | 1.06% | 0.0797, 0.0670 |

- **V1 not killed on all five.** The Lorentzian width (Γ_G held at Doppler) is a straight line in pressure through the
  origin: intercepts −0.00017 to −0.00022 cm⁻¹ (bound 0.002), every point within 1.2% of the line (bound 4%), slopes
  0.071–0.082 cm⁻¹ atm⁻¹, falling with rotational number as HITRAN's do.
- **V2 KILLED on all five.** Fit (b)'s Gaussian is already 11% and 17% below the Doppler width at 50 and 100 Torr (bound
  10%), 28–37% below at 250 Torr, and at 500 and 750 Torr it goes to zero (the fit is then a pure Lorentzian). It never
  exceeds the Doppler value (the second clause holds). The narrowing named as known beforehand begins lower than my
  bound allowed: from the first pressure.
- **V3 KILLED on all five** by the same: with Γ_G held at the Doppler width, (a) fits worse than a pure Lorentzian at 250
  Torr and above (ratios 0.09 to 0.90; R(12) at 250 Torr 1.07). The Gaussian's dominance at low pressure (45–71 times)
  and at high (1000–2100 times) holds, and the Lorentzian's share grows with pressure as predicted.
- **V4 not killed**: (a)'s worst residual 0.15–1.19% of the peak, largest at 50 Torr.
- **V5 not killed**: linear at 250 K and 320 K (worst 1.46%), the slope larger at 250 K on every line (ratio 1.18–1.19).

**What it says.** On five measured lines at three temperatures the Lorentzian widths stack as the stage says: the
collisional width adds to the natural one linearly, the line through the origin to 0.0002 cm⁻¹ and within 1.2% at every
pressure. The other half of the account, the Doppler Gaussian laid over the stage as a separate layer at its thermal
width, fails on these lines: collisions narrow the Gaussian too (Dicke narrowing and speed dependence, which the data's
own paper fits), already 11–17% at 50–100 Torr and wholly at 500 Torr and above, so a fixed Doppler layer fits worse
than none at high pressure. The two causes are not independent here: the collisions that stack the Lorentzian also
reach into the Gaussian. The stacking of the stage's widths is checked; the Voigt's picture of a separate Gaussian layer
is killed in its letter at the 10–20% level, as the beyond-Voigt profiles in use already say.

## Run 2, planned 8 December 2026 before any fetch: where the Doppler layer stands alone

Run 1 drew a boundary: the Lorentzian widths stack linearly, but a Gaussian held at the thermal Doppler width is not a
separate layer once collisions are many (narrowed 11–17% already at 50–100 Torr). Run 2 tests the boundary's other
side: where collisions are few, the Gaussian should be the Doppler width itself, and the narrowing should come in as
pressure rises.

**Data.** ESA SEOM-IAS, CO 2-0 band, Fourier-transform spectra (Zenodo record 1009122,
`ESA_SEOM_IAS_spectra_CO_2micronRegion.zip`, 13.7 MB, CC-BY-SA-4.0): pure CO at 0.2 mbar, and CO in air at about 30,
101, 303 and 1001 mbar total, at 296 K, path 14.6 m. Each spectrum comes with its instrument line shape (`_ils.dat`) and
an info file (MOPD, aperture, contaminants). Columns: wavenumber, transmittance, noise, 3900–4475 cm⁻¹. The CO set only;
the data are not committed (sha256 recorded with the run).

**Lines.** Six, from the band's constants (ν₀ = 4260.0627, B₀ = 1.92253, B₂ = 1.88753 cm⁻¹), with the thermal Doppler
half widths at 296 K (¹²C¹⁶O, ν·√(2kT ln 2/(mc²))):

| line | position (cm⁻¹) | Doppler HWHM (cm⁻¹) |
| --- | --- | --- |
| R(3) | 4274.743 | 0.00498 |
| R(6) | 4285.018 | 0.00499 |
| R(9) | 4294.663 | 0.00500 |
| P(3) | 4248.318 | 0.00495 |
| P(6) | 4235.942 | 0.00493 |
| P(9) | 4222.937 | 0.00492 |

A line is the transmittance minimum within ±0.1 cm⁻¹ of its position.

**Model.** Transmittance = linear baseline × exp(−A · profile), convolved with the file's ILS (if the ILS cannot be read,
a sinc at the stated MOPD, said so). Profiles: (a) Voigt, Gaussian held at Doppler; (b) Voigt, Gaussian free; (c)
Rautian (Gaussian at Doppler, a free narrowing z). Fitted by least squares over ±0.15 cm⁻¹ (wider where the Lorentzian
is wide: ±(0.15 + 10 Γ_L) once known from a first pass).

**Predictions (from the account alone: the stage's widths add, the Doppler Gaussian a separate layer where collisions
are few).**

- **W1.** At 0.2 mbar pure CO, (b)'s Gaussian is within 5% of the Doppler width on every line, and its Lorentzian under
  0.2 × Doppler. Killed if any line misses either.
- **W2.** In air, (b)'s Gaussian / Doppler is within 10% of 1 at 30 mbar, and does not rise with pressure from 30 to 303
  mbar. Killed if a line misses the 10% at 30 mbar, or rises by more than 3% from 30 to 303 mbar.
- **W3.** (a)'s Lorentzian is linear in the total pressure of the air mixtures (30–1001 mbar): intercept within ±0.002
  cm⁻¹, every point within 5% of the line, slope 0.04–0.08 cm⁻¹ atm⁻¹ (air broadening of CO). Killed if any line misses
  any of the three.
- **W4.** (c) keeps the Lorentzian linear within 5% of its line, and its narrowing z grows with pressure. Killed if a
  line's (c) Lorentzian misses the 5% or z falls from 30 to 1001 mbar.

Known beforehand: run 1's narrowing (from 50 Torr ≈ 67 mbar in pure CO2), and Dicke narrowing in CO, measured and
fitted with beyond-Voigt profiles by this dataset's own paper; HITRAN's CO air broadening near 0.05–0.07 cm⁻¹ atm⁻¹ at
low J. What is ours is only the reading: the boundary of the separate layer.
