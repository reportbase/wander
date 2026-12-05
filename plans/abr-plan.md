# ABR: Brewster on an absorbing material, where the exchange breaks

*Plan written 5 December 2026, before any code. SPN R1490. Tom: "Yes", to the absorbing-material Brewster test after BLS
(R1487, R1488), framed as the twin of CNB's air-drag ratio β.*

## What is tested

BLS found Brewster's angle to be the exchange: on a lossless material the p-reflection vanishes exactly when the incident
and refracted slopes multiply to 1, t₁·t₂ = 1, at tan θ_B = n, in fractions with no angle and no π. A real material
absorbs: its index is n + ik. The question is how the exchange gives way.

The framing is CNB's. There, air entered a cannonball's flight only through one ratio of two writes, β = v₀²/(gL), and
moved the best slope off the corner by an amount set by β. Here the material's loss enters only through κ = k/n, the
loss over the index, a ratio unmoved by scaling (wavelength, every length). κ is the extra write that breaks t₁·t₂ = 1.

## Derived by hand before any code

Incidence from vacuum, angle θ from the normal, c = cos θ, s = sin θ, w = √(n² − s²) (the branch with Im w ≥ 0 when n is
complex), r_p = (n²c − w)/(n²c + w) (Born and Wolf's sign).

At a real n and its Brewster angle (tan θ = n): c = 1/√(1 + n²), w = n²c, so r_p = 0 and the denominator is 2n²c. Its
derivative in n there is (2nc − n/w)/(2n²c) = (n² − 1)/(2n³). Give n a small imaginary part, n ↦ n + ik. Near θ_B,
r_p ≈ A·(θ − θ_B) + i·k·(n² − 1)/(2n³) with A real, so |r_p|² is least at θ − θ_B of order k² and there equals
(k(n² − 1)/(2n³))². In κ = k/n:

  R_p,min ≈ ((n² − 1)/(2n²))²·κ²,

and against the s-wave there, R_s = ((n² − 1)/(n² + 1))²,

  R_p,min / R_s ≈ ((n² + 1)/(2n²))²·κ².

So the floor R_p reaches is second order in the loss, and the angle of least R_p moves only at second order.

## Method

Exact where the claim is exact (sympy), mpmath at 50 digits elsewhere. n in {3/2, 2, 7/2, 4} (glass to silicon's real
part), κ from 10⁻⁴ to 1 in decades and at 0.3. The minimum over θ found by solving dR_p/dθ = 0 (findroot from θ_B).
Stage 2 (measured data) only after stage 1, and only if a material is found with n, k and an angle-resolved
p-reflectance measured independently (see below).

## Predictions (fixed now)

### Stage 1, exact
- **A1 (one write).** R_p(θ) depends on the material only through n and κ: scaling n's and k's units together (both are
  ratios already) and every length moves nothing; written in t₁ = tan θ, n and κ, R_p is algebraic with no angle.
- **A2 (no zero).** For every κ > 0 and every θ in (0°, 90°), R_p > 0: r_p = 0 would need tan²θ = n² with n² not real.
- **A3 (the floor).** R_p,min / [((n² − 1)/(2n²))²·κ²] → 1 as κ → 0 at each n, its departure from 1 falling at least as
  fast as κ.
- **A4 (the shift is second order).** (tan θ_pB − n)/κ² tends to a finite limit at each n as κ → 0. Its sign and size
  are not predicted.
- **A5 (against R_s).** R_p,min / R_s(θ_pB) → ((n² + 1)/(2n²))²·κ² likewise.
- **A6 (the exchange broken at first order).** At θ_pB the slope product t₁·t₂ (t₂ the complex refracted slope
  t₁/√(n² + (n² − 1)t₁²)) departs from 1 by an amount proportional to κ: |t₁t₂ − 1|/κ tends to a finite non-zero limit.
  So the floor R_p,min is the square of the exchange's breaking.
- **A7 (where the law stops).** The leading form of A3 is within 10% of R_p,min for every κ ≤ 0.1 at all four n, and
  more than 10% off at κ = 1 for at least one n (a metal-like loss, where k is the index's size).

Kill conditions: each by its own number. A3's "at least as fast as κ" is killed if the departure at κ = 10⁻⁴ is more
than 10⁻³ at any n.

### Stage 2, measured (planned, not designed)
Wanted: one material (a semiconductor such as silicon or GaAs in an absorbing band, or a metal) with n and k measured by
one method and p-reflectance against angle measured by another, with stated errors. The prediction would be the depth and
place of the minimum from n and k alone. If only n, k tables exist (refractiveindex.info, Palik) and the reflectance has
to be read off a figure, that is said, and the test is weaker; if no such pair is found, stage 2 is not run.

Known beforehand, and classical: the pseudo-Brewster angle and the non-zero minimum of R_p on absorbing media (Humphreys-
Owen 1961; Azzam and Bashara's *Ellipsometry and Polarized Light*, 1977), and that the minimum is second order in the
loss. The closed leading form above was derived here and not looked up first; it may well be in print. What is ours is
only the sorting: κ the one extra write, the floor the square of the exchange's breaking.

## Runs
