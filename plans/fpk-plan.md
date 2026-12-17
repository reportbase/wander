# FPK: a Fabry–Pérot cavity's K, by its width and by its contrast

Written 17 Dec 2026, before the spectra's intensities were read (Tom: "yes, find tests closer to the core", then "Write
the Fabry–Pérot plan and run it"). The code was checked free (no `plans/fpk-plan.md`, no `runs/fpk/`, no FPK in SPN).
Nothing above "Runs" is edited after a run.

## Question

R1659: K is measured only where routes sharing no premise agree; its corner step π/K and its reach (2K/π)² are tied,
and where they disagree the stage stops. A Fabry–Pérot cavity (two mirrors of reflectance R) is a physical thing on the
stage: its transmission, written in the slope u = tan(δ/2) of the round-trip phase δ, is the stage's heat at width
γ = (1 − R)/(1 + R) over the heat at width 1, and its finesse 𝓕 = π√R/(1 − R) plays K. Two routes measure 𝓕 with no
shared step: the **width** of a transmission line against the spacing of lines (the step), and the **contrast**,
brightest over dimmest (the reach). Do they give one K on a measured cavity?

## Known beforehand

- Classical (Born and Wolf, *Principles of Optics*, §7.6): the Airy function; the coefficient of finesse F = 4R/(1 − R)²;
  contrast 1 + F; 𝓕 = π√F/2. So contrast = 1 + (2𝓕/π)², exactly, and the lines' width in δ/2 is about π/𝓕. The Airy
  function is the wrapped Cauchy (the Poisson kernel), and the wrapped Cauchy goes to the Cauchy under u = tan(δ/2)
  (McCullagh 1996). What is ours is the reading: the cavity as a reader whose K is 𝓕, step and reach the stage's own.
- `runs/fpk/model.py` (`model.txt`), no data: through the OSA's 0.02 nm resolution (taken as a Gaussian of that full
  width, sampled at 0.01 nm), both routes read K low, the width route far more, and more so the longer the cavity (the
  closer its lines). At R = 0.7 the true 8.76 reads 7.57 by width and 8.33 by contrast at 1.3 mm, 4.20 and 6.46 at 4.8
  mm. So the raw routes are compared only through this blur, each inverted to R by the blurred model.
- Part E, exact (`fpk.py exact`, `exact.txt`, sympy, run while writing this plan, no data): the Airy function minus the
  heat ratio simplifies to 0; the contrast is ((1 + R)/(1 − R))² = 1 + (2𝓕/π)² exactly at R = 1/3, 1/2, 9/10, 99/100;
  the half-height slope is u_h = 1/√(C − 2), rational in the contrast but for one root.

## Data

Zenodo 17139355 (CC BY 4.0; the spectra behind "Resonance-free Fabry–Pérot cavity via unrestricted orbital-angular-
momentum ladder-up", Nature Communications 2025): the conventional cavity's transmitted spectra at L = 1.3 to 4.8 mm in
0.5 mm steps, eight files, a Yokogawa AQ6370 OSA, 1091 to 1101 nm, resolution 0.02 nm, sampled every 0.01 nm, through a
multimode fibre. md5 in `fpk.py` (Zenodo's own). Not committed. The gap is taken as air (FSR = λ²/2L at 1096 nm); the
mirrors are the same at every L, so one R holds for all eight. Seen before this plan: the header and the wavelength grid.

## Rule (`fpk.py run`)

The dark level (median of the first and last 0.5 nm) is taken off. Each free spectral range is one order; an order is
used if its peak stands above 100 times the ends' noise and above a fifth of the trace's peak, and its trough above 0.
In each, K by width (FWHM at half the peak, inverted exactly through the Airy function) and K by contrast (peak over
trough, inverted exactly); the median over orders. Each median is turned to an R through the blurred model's table
(R from 0.05 to 0.97).

## Predictions

- **E1, E2** held (above, exact).
- **D1.** One mirror: R by contrast lies within 0.05 of its median at every length. Killed if any is farther.
- **D2.** The two routes meet: R by width lies within 0.05 of the median R by contrast at every length. Killed if any
  is farther.
- **D3.** Raw K by width is below raw K by contrast at every length (the blur). Killed if not.
- **D4.** Raw K by width falls with L: Spearman's ρ over the eight ≤ −0.7. Killed if not.

The tolerance 0.05 is not from simulated draws (the run inverts a deterministic model; the noise is the trace's, small
beside the blur); it is set here and not moved. Named risks: light from the multimode fibre's other modes or scattered
light fills the troughs and lowers K by contrast (D1, D2); the source's spectrum sloping within an order shifts peak and
trough; the OSA's line shape not Gaussian. A kill of D2 with D1 held would say the step and the reach part on this cavity
by more than the blur explains: where, on this thing, the stage stops.

## Runs

### Run 1 (17 Dec 2026): D1 and D2 killed, D3 and D4 held

`fpk.py run`, `run1.txt`, after the plan (29f6f066). One fix before any number was read off: eight files' headers differ
(some carry NUL padding and no commas), so the loader reads the lines after `[TRACE DATA]` whatever the separator; the
rule is unchanged.

| L (mm) | orders | K width | K contrast | R by width | R by contrast |
| --- | --- | --- | --- | --- | --- |
| 1.3 | 4 | 5.94 | 17.59 | 0.619 | 0.860 |
| 1.8 | 5 | 3.34 | 5.67 | 0.420 | 0.593 |
| 2.3 | 9 | 2.77 | 4.48 | 0.359 | 0.520 |
| 2.8 | 12 | 2.42 | 4.13 | 0.315 | 0.498 |
| 3.3 | 13 | 2.17 | 3.35 | 0.282 | 0.428 |
| 3.8 | 14 | 2.04 | 2.95 | 0.267 | 0.388 |
| 4.3 | 13 | 1.79 | 2.14 | 0.226 | 0.279 |
| 4.8 | 1 | 1.74 | 1.88 | (below the table) | 0.243 |

- D1 killed: R by contrast falls from 0.860 to 0.243 as the cavity lengthens, 0.397 from its median; one mirror does
  not read as one R. The OSA's blur, modelled, explains none of this fall.
- D2 killed: R by width sits 0.15 to 0.24 below R by contrast at 1.3 to 3.8 mm and the two close only at the longest,
  where both are small; at 4.8 mm K by width falls below the blurred table's reach (no R).
- D3 held: raw K by width under raw K by contrast at all eight lengths. D4 held: raw K by width falls with L at every
  step (ρ = −1).
- Reading: on this cavity the stage stops. One Airy function, a single Cauchy in u, does not hold its lines: the
  measured K falls with length faster than the instrument explains, and the step (width) reads lower than the reach
  (contrast). Both are what a spread of round trips does (a beam not collimated, light through a multimode fibre, plane
  mirrors not parallel): a sum of Airy functions at slightly different phases, whose lines broaden more than their
  troughs fill, and more so as L grows. That is a known limit of plane-mirror cavities (the defect and aperture finesse,
  Born and Wolf §7.6), named here, not measured; the run had no handle on it. The exact part stands: for one Airy
  function the step and the reach are tied by 1 + (2𝓕/π)², and this cavity is not one Airy function.

