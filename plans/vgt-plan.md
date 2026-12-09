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

### Run 2, results (8 December 2026)

Data: `ESA_SEOM_IAS_spectra_CO_2micronRegion.zip`, sha256
`ef8ecfa119e12a1df3b815834ea42688d2c97b5c66d125b907593137123faf7d`, 13,691,262 bytes, not committed. Five spectra:
pure CO 0.2002 mb; CO in air at 30.08, 100.94, 302.7, 1000.6 mb total (CO 0.18, 0.17, 0.61, 2.0 mb); 296.0 K; MOPD 150,
150, 150, 100, 50 cm. Script `runs/vgt/vgt2.py DATADIR [FOCAL_MM]`; outputs `runs/vgt/run2.txt` (focal length 418 mm)
and `run2-noaperture.txt` (none).

**What the plan did not say.** The ILS files give the modulation and phase against optical path difference (LINEFIT's
form), not a line shape; the kernel is their Fourier transform to the MOPD. They are relative to a nominal instrument
whose 1 mm aperture self-apodizes by a width ν α²/2, α = 0.5 mm / f, and f is not in the files: I took the Bruker
125HR's 418 mm and ran again with no aperture term. Every verdict is the same under both; the numbers below are 418 mm,
with the no-aperture value in brackets where it moves. The Rautian's narrowing β was bounded at 0.1 cm⁻¹ by the script.

| line | W1: (b) G/Dop, L/Dop at 0.2 mb | W2: (b) G/Dop at 30, 101, 303, 1001 mb | W3: (a) L = Γ₀ + γP; point deviations 30 → 1001 mb | W4: (c) worst; β at 30, 101 mb |
| --- | --- | --- | --- | --- |
| R(3) | 1.004 [1.019], 0.001 | 0.938, 0.834, 0, 0 | −0.00029 + 0.0689 P; +6.6, −1.4, −0.3, 0.0% | 3.4%; 0.00050, 0.00225 |
| R(6) | 1.004 [1.020], 0.001 | 0.938, 0.841, 0.253, 0 | −0.00028 + 0.0620 P; +7.6, −1.5, −0.4, 0.0% | 3.0%; 0.00052, 0.00211 |
| R(9) | 1.004 [1.019], 0.001 | 0.952, 0.846, 0.398, 0 | −0.00028 + 0.0593 P; +8.8, −1.9, −0.4, 0.0% | 3.4%; 0.00042, 0.00198 |
| P(3) | 1.003 [1.019], 0.002 | 0.955, 0.857, 0, 0 | −0.00034 + 0.0724 P; +8.0, −1.9, −0.3, 0.0% | 2.7%; 0.00036, 0.00188 |
| P(6) | 1.002 [1.016], 0.001 | 0.936, 0.843, 0.121, 0 | −0.00032 + 0.0638 P; +8.8, −1.7, −0.4, 0.0% | 2.5%; 0.00050, 0.00201 |
| P(9) | 1.002 [1.018], 0.001 | 0.947, 0.863, 0.193, 0 | −0.00029 + 0.0603 P; +7.7, −1.4, −0.4, 0.0% | 3.5%; 0.00044, 0.00165 |

(P in atm, Γ in cm⁻¹.)

- **W1 not killed on all six.** At 0.2 mb pure CO the free Gaussian is the thermal Doppler width to 0.2–0.4% (1.6–2.0%
  with no aperture term), and the Lorentzian is 0.1–0.2% of it. Where collisions are few the Doppler layer stands alone
  at its thermal width.
- **W2 not killed on all six.** At 30 mb of air the free Gaussian is 4.5–6.4% below Doppler (within the 10%), and it
  falls from there: 14–17% below at 101 mb, 60–100% at 303 mb, gone at 1001 mb. The narrowing comes in with pressure.
- **W3 KILLED on all six**, by its 5% bound at the lowest pressure only. With the Gaussian held at Doppler the
  Lorentzian lies on a straight line from 101 to 1001 mb (within 2%; slopes 0.059–0.072 cm⁻¹ atm⁻¹, inside the predicted
  range and falling with J; intercepts −0.0003 cm⁻¹, inside ±0.002), but at 30 mb it stands 6.6–8.8% above that line,
  0.00012–0.00014 cm⁻¹: the narrowing the Doppler-held Voigt cannot express goes into the Lorentzian, where the
  Lorentzian is only a third of the Doppler width.
- **W4 not killed in its letter, with a caveat.** The Rautian keeps the Lorentzian on its line within 3.5% at every
  pressure (intercepts within 0.0001 cm⁻¹), and β grows from 30 to 101 mb (0.0004–0.0005 to 0.0017–0.0023 cm⁻¹). At 303
  and 1001 mb β runs to the script's bound of 0.1 cm⁻¹: there the line is so nearly Lorentzian that the narrowing is not
  determined, and β's "growth" to the bound is not a measurement.

**What it says.** Run 1's boundary is found from the other side. Where collisions are few (0.2 mb) the Gaussian is the
thermal Doppler width itself, a separate layer as the Voigt's picture has it; from the first tens of millibars of air
the collisions reach into it, 5% at 30 mb, 15% at 100 mb, and by a few hundred millibars it cannot be told apart. With a
narrowing term (the Rautian) the Lorentzian widths stack linearly in pressure through the origin across the whole range;
with the Doppler layer held fixed they do too except at the lowest air pressure, where what the narrowing removes is
put into the Lorentzian. The stage's stacking holds once the narrowing is allowed for; the separate Doppler layer holds
only below a few tens of millibars.

## Run 3, planned 8 December 2026 before any fetch: the Doppler width goes as √T

Run 2 found the Gaussian layer at its thermal width where collisions are few, at one temperature. Run 3 asks the
known law itself: the Doppler half width is ν√(2kT ln 2/(mc²)) (Maxwell's velocity spread seen along the line of
sight), so at two temperatures the widths stand in the ratio √(T₁/T₂), with no constant fitted. This is a
reproduction (R1598): the result is Maxwell's and Doppler's, and the run asks only whether the stage's reading, the
Gaussian a separate layer at low pressure, gives it back on measured lines at two temperatures.

**Keep the case.** The widths are amounts (cm⁻¹); T is a thermometer's amount (K), m the molecule's mass (¹²CH₄,
16.0313 u), ν the line's position. The bridge is the formula above, all of whose inputs are measured beforehand;
nothing in it is a unit relation, and the ratio √(T₁/T₂) is a ratio of two amounts in one unit.

**Data.** ESA SEOM-IAS, CH₄ 2.3 µm region, FTS spectra (Zenodo record 1009122,
`ESA_SEOM_IAS_spectra_CH4_2micronRegion.zip`, 160 MB, CC-BY-SA-4.0), the same instrument as run 2 (Bruker IFS 125HR,
whose 41.8 cm focal length the record's readme now confirms, so the 1 mm aperture's self-apodization is taken with
f = 418 mm and no second run without it). Pure CH₄:
- 295.9 K: `1_FTS_CH4_0mb2_14m6_295K9` (0.2 mbar, 14.6 m), and for D4 the files 0 to 4 (0.2–0.5 mbar, 14.6–168 m).
- 198.2 K: `8_FTS_CH4_0mb2_14m6_198K2` (0.2 mbar, 14.6 m).
Each file's own temperature and pressure are read from its info file. The data are not committed (sha256 with the run).

**Lines, chosen by rule before the spectra are read.** From the dataset's own line list
(`CH4_sigma_S_air_broadening_Tdep_May17_V3.hit`, Zenodo record 1009126; only its positions and intensities are used):
¹²CH₄ lines between 4200 and 4330 cm⁻¹, taken strongest first, keeping a line only if no other line of the list within
±0.03 cm⁻¹ (about five Doppler half widths) has more than 1% of its intensity at 296 K; the first eight kept. A line is
the transmittance minimum within ±0.01 cm⁻¹ of its listed position. Doppler half widths near 4300 cm⁻¹: 0.00662 cm⁻¹ at
295.9 K, 0.00541 at 198.2 K.

**Model.** As run 2: transmittance = linear baseline × exp(−A · profile), convolved with the file's ILS; (b) the Voigt
with Gaussian and Lorentzian both free, over ±0.08 cm⁻¹ (narrower than run 2's window, because CH₄'s lines are
crowded; a neighbour inside the window is not modelled, which is why the rule keeps lines with none).

**Predictions (from the account alone: where collisions are few the Gaussian is the thermal Doppler layer itself).**
- **D1.** At 295.9 K, 0.2 mbar, (b)'s Gaussian is within 3% of the Doppler width on every line, its Lorentzian under
  0.2 × Doppler. Killed if any line misses either.
- **D2.** The same at 198.2 K, 0.2 mbar. Killed if any line misses either.
- **D3.** Line by line, G(198.2 K)/G(295.9 K) = √(198.2/295.9) = 0.818 within 2%. Killed if any line misses.
- **D4.** At 295.9 K across files 0–4 (0.2–0.5 mbar, path 14.6–168 m), each line's G/Doppler spreads by under 3%: the
  width does not depend on how much is absorbed. A line whose fitted peak transmittance in a file is under 0.05 is left
  out of that file (saturated), and the count left out is reported. Killed if any line's spread over its kept files
  exceeds 3%.

Known beforehand: the Doppler width formula (Maxwell's distribution, standard in every spectroscopy text); run 2's
0.2–0.4% on CO at one temperature; the dataset's paper fits these spectra with beyond-Voigt profiles with the Doppler
width held at its thermal value. Self-broadening of CH₄ near 0.08 cm⁻¹ atm⁻¹ puts the Lorentzian at 0.5 mbar near
4 × 10⁻⁵ cm⁻¹, under 1% of Doppler.

### Run 3, results (8 December 2026; `python3 -I runs/vgt/vgt3.py SPECTRA_DIR LINELIST.hit`, output `runs/vgt/run3.txt`): D3 holds on every line; D1 and D2 killed, each by named lines; D4 not tested

Data: `ESA_SEOM_IAS_spectra_CH4_2micronRegion.zip` sha256 76fb939d7ddaa0c0015ad0ce5e1124e4e26b11bab0da8a722a67a549e4de0cd9;
`CH4_sigma_S_air_broadening_Tdep_May17_V3.hit` sha256 c998390845aa1fd140d4f4f8b5c5e0aa3f5f9275d082b8c8ec3bd41711c962ca.
The rule gave 4315.6847, 4239.2507, 4244.8188, 4216.4729, 4254.4801, 4253.5181, 4219.1577, 4272.8263 cm⁻¹. File 0 is at
294.14 K, not 295.9 (its own temperature was used, as the plan said). A few rows of the spectra carry Fortran's overflow
mark in a column; they are read as missing and left out (not in the plan; no fitted window is changed by it).

| line (cm⁻¹) | D1: G/Dop at 295.9 K, 0.17 mb (peak T) | D2: G/Dop at 198.2 K, 0.17 mb (peak T) | D3: G(198)/G(296), against 0.8183 |
| --- | --- | --- | --- |
| 4315.6847 | 0.976 (0.095) | **0.962** (0.001) | 0.8063 (−1.47%) |
| 4239.2507 | 1.003 (0.106) | 1.003 (0.002) | 0.8183 (0.00%) |
| 4244.8188 | 1.002 (0.110) | 1.003 (0.004) | 0.8187 (+0.05%) |
| 4216.4729 | 1.002 (0.163) | 1.004 (0.010) | 0.8206 (+0.28%) |
| 4254.4801 | 0.984 (0.185) | 0.981 (0.036) | 0.8156 (−0.33%) |
| 4253.5181 | 0.997 (0.189) | 1.002 (0.040) | 0.8226 (+0.53%) |
| 4219.1577 | **0.918** (0.224) | **0.926** (0.045) | 0.8246 (+0.77%) |
| 4272.8263 | 0.999 (0.236) | 1.003 (0.017) | 0.8210 (+0.33%) |

The Lorentzian is under 0.007 × Doppler everywhere.

- **D3 not killed on all eight.** The width ratio between 198.2 K and 295.9 K is √(T₁/T₂) = 0.8183 to within 0.8% on
  seven lines and 1.5% on the eighth; on the six clean lines (below) within 0.53%. The Doppler width goes as √T.
- **D1 KILLED** by one line, 4219.1577 (0.918; χ² 7306). **D2 KILLED** by the same line (0.926) and by 4315.6847
  (0.962; χ² 6718). The causes are in the plan, not the law: the isolation rule looked ±0.03 cm⁻¹ round a line but the
  window fitted was ±0.08, and 4219.1577 has a neighbour at +0.044 with 47% of its intensity inside the window,
  unmodelled; 4315.6847 at 198 K is saturated to a peak transmittance of 0.001 and has an 8.5% neighbour at −0.077. On
  the other six lines G/Dop is 0.984–1.003 at 295.9 K and 0.981–1.004 at 198.2 K, inside the 3%, with χ² near 1–40
  except 4254.4801 (χ² 400–2600; a 7.7% neighbour at +0.044, also inside the window). The kill stands; a fix would be a
  new run with the rule matched to the window, and its own prediction.
- **D4 not tested.** In files 0 and 2–4 every line is saturated (fitted peak transmittance under 0.05), so by the plan's
  own rule each line keeps only file 1 and no spread can be read. The plan's choice of the strongest lines and its
  saturation rule together left D4 nothing; it is not counted as held.

**What it says.** Maxwell's and Doppler's law is given back on measured lines: where collisions are few the Gaussian
layer is the thermal width at both temperatures, and from 296 K to 198 K it narrows as √T to half a percent on the clean
lines, nothing fitted to the temperature. A reproduction (R1598), of a law known since the nineteenth century. Two
lines missed the 3% because the plan's isolation rule did not match its fitting window.

## Run 4, planned 8 December 2026 before any line is chosen: run 3 with the rule matched to the window

Run 3's √T held; its 3% predictions were killed by two lines, one with a neighbour inside the fitting window that the
isolation rule did not look at, one saturated, and D4 had nothing to read, every strong line saturated in the long
paths. Run 4 is a new run with its own predictions (run 3's kills stand). Same data, script and model as run 3; what
changes is how lines are chosen, and the choice is made by rule from the line list alone, never from the spectra.

**Isolation, matched to the window.** A ¹²CH₄ line in 4200–4330 cm⁻¹ is kept only if no other line of the list (any
isotopologue) within ±0.08 cm⁻¹, the fitting window, has more than 1% of its intensity at 296 K.

**Depth, predicted from the list.** For each file the peak optical depth is predicted as
τ = S(T) · N · √(ln 2/π) / γ_D, with N = P·L/(kT) from the file's info (pressure, path, temperature), γ_D the thermal
Doppler half width, and S(T) the list's 296 K intensity carried to T by the Boltzmann factor of the lower-state energy
E″ and a partition function taken as Q ∝ T^1.5 (CH₄'s rotational sum; the vibrational part is under 1% at 296 K). The
predicted peak transmittance is e^(−τ). Run 3's eight lines are not chosen or excluded by name; how many the new rules
keep is reported.

- **Set A (for E1–E3):** predicted peak transmittance between 0.1 and 0.8 in both file 1 (295.9 K) and file 8
  (198.2 K); the eight strongest at 296 K.
- **Set B (for E4):** predicted peak transmittance between 0.1 and 0.8 in file 4 (168 m); the eight strongest. In each
  of files 0–4 a line of set B is fitted only where its predicted peak transmittance is between 0.1 and 0.95; a line
  with fewer than two such files is reported and left out of E4.

**Predictions (from the account alone: where collisions are few the Gaussian is the thermal Doppler layer itself, at
any temperature and whatever the amount absorbed).**
- **E1.** Set A at 295.9 K (file 1): (b)'s Gaussian within 3% of Doppler on every line, its Lorentzian under
  0.2 × Doppler. Killed if any line misses either.
- **E2.** The same at 198.2 K (file 8).
- **E3.** Line by line, G(198.2 K)/G(295.9 K) = 0.8183 within 2%. Killed if any line misses.
- **E4.** Set B: on every line, in every file it is fitted in, G/Doppler within 3% of 1, and its spread across those
  files under 3%. Killed if any line misses either.

Known beforehand: run 3 (√T to 0.53% on six clean lines; G/Dop 0.98–1.00 on them), and the Doppler width itself.

### Run 4, results (9 December 2026; `python3 -I runs/vgt/vgt4.py SPECTRA_DIR LINELIST.hit`, output `runs/vgt/run4.txt`): E1–E4 not killed; E4 rests on one line

Same data and sha256 as run 3. Of the list's ¹²CH₄ lines in range, 45 are isolated within ±0.08 cm⁻¹; set A took
eight, set B only one (4328.4331: no other isolated line has a predicted peak transmittance of 0.1–0.8 in the 168 m
file). None of run 3's lines is in either set.

| line (cm⁻¹) | E1: G/Dop, 295.9 K | E2: G/Dop, 198.2 K | E3: ratio, against 0.8183 |
| --- | --- | --- | --- |
| 4258.6945 | 0.998 | 0.999 | 0.8189 (+0.07%) |
| 4216.6740 | 0.993 | 0.999 | 0.8239 (+0.69%) |
| 4253.6445 | 0.996 | 1.001 | 0.8227 (+0.53%) |
| 4240.1731 | 1.001 | 1.002 | 0.8198 (+0.18%) |
| 4210.6335 | 1.001 | 0.999 | 0.8166 (−0.22%) |
| 4201.8470 | 0.998 | 1.002 | 0.8221 (+0.46%) |
| 4266.4954 | 0.993 | 0.993 | 0.8190 (+0.08%) |
| 4273.7542 | 0.999 | 1.002 | 0.8210 (+0.32%) |

- **E1, E2 not killed.** Every Gaussian is the thermal Doppler width to 0.75% at both temperatures (0.993–1.002), the
  Lorentzian under 0.005 × Doppler; χ² 0.5–24 except 4216.6740 (160 and 74).
- **E3 not killed.** The ratio is √(198.2/295.9) = 0.8183 to within 0.7% on all eight, the mean +0.30%.
- **E4 not killed, on one line.** 4328.4331 in files 0, 2, 3, 4 (peak transmittance 0.92 down to 0.40, absorbing path
  14.6 to 168 m): G/Dop 0.982–0.990, spread 0.8%. That the width does not depend on the amount absorbed is shown on one
  line only; the plan's rules left no other.
- Not predicted, seen: the peak transmittances predicted from the list (intensity, lower-state energy, Q ∝ T^1.5)
  match the fitted ones to within 0.005 in every file.

**What it says.** With the lines chosen so that the fit sees one line alone and unsaturated, Maxwell's Doppler width
comes back on eight new lines at two temperatures to under 1%, and its √T law to 0.7%. Run 3's two kills were the
choice of lines, as it said. A reproduction (R1598).
