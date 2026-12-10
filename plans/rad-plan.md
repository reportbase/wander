# RAD: reads all the way down, step 2 in exact arithmetic

*Plan and predictions written 10 December 2026, before the script was written or run (Claude; Tom: "Run the exact check of
step 2", of essay 38 §7). Every piece is classical: Lambert's cosine (1760), the hemisphere integral of the cosine, the
stereographic chart. What is checked is the essay's step: that every facing's read at a place, summed, is the faceless
take. Nothing above the "Runs" line is edited after the run.*

## The claim (essay 38 §7, step 2)

A face at a place weights the directions of its hemisphere by Lambert's cosine, w(n, u) = max(0, n · u) for a facing n and
a direction u. Sum (integrate) over every facing n on the sphere. The claim: the result is the same constant, π, for every
direction u, so the faces cancel and what is left is a plain count over the whole sky (the take), keeping the falloff and
losing the corner; the constant π is a declared total, while each facing's read closes without π.

## Predictions

- **S1, the sum over facings is π in every direction.** ∫ max(0, n · u) dΩ(n) = π exactly, for u on the axis and for a
  general u (by computing in a frame turned to u, and directly for u off the axis by a second route).
- **S2, the take.** Summed over facings, a disc of radius a at distance d on the axis is weighted by π times its plain
  solid angle: its share of the whole sky is T = (1 − cos α)/2 with cos α = s/√(1 + s²), s = d/a, the physics paper
  §6.1's faceless take.
- **S3, falloff kept.** Far off, T → 1/(4s²) (the inverse square in d), and a faced read's share 1/(1 + s²) falls the same
  way, 1/s²: the sum keeps the falloff, with the constant ¼ against 1.
- **S4, corner gone.** The faced read pairs near and far: E(s) + E(1/s) = 1, half at the corner s = 1. The take does not:
  T(s) + T(1/s) is not constant in s, and T(1) = (1 − 1/√2)/2, an algebraic number with a root, not ½.
- **S5, π only in the total.** In the stereographic chart (a facing n given by two half-slopes), the summed weight's
  integrand is rational, with no π and no root; π appears only when it is totalled over the chart. And no single facing's
  weight on u needs π: it is n · u, a polynomial.
- **S6, a counted set of facings leaves a residue.** Summed over a finite set of facings instead of every facing, the faces
  do not cancel: Σ max(0, n · u) depends on u. Prediction for the facings of the octahedron's 6 vertices (± axes), the
  icosahedron's 12 and the dodecahedron's 20: the ratio of the largest sum to the smallest over u is above 1 for each
  (√3 for the 6 exactly) and falls as the set grows (6, 12, 20), never reaching 1. Only the whole sphere of facings,
  declared, cancels the faces exactly; a count leaves the residue.
- Kill **KR**: S1–S5 fail in exact arithmetic, or in S6 any ratio is 1 or the three do not fall in order.

## What would matter

If S1–S5 hold, step 2 of essay 38 §7 is exact: a take is every read at a place summed, its constant π the one total
declared, the reads themselves π-free. S6 sharpens it: the cancellation that makes a take faceless needs the whole sphere
of facings, a declared total (R1607); any counted set of facings leaves a trace of the faces. Either way it is a reading of
classical integrals, not new.

## Runs

(Results below this line.)

### Run 1 (10 December 2026)

`runs/rad/rad.py` → `runs/rad/rad.txt` (sympy 1.14 exact; mpmath at 40 digits for S1 off the axis; S6 by a grid of 400,000
directions refined by Nelder–Mead, about 10 s). **Not killed:** S1–S6 hold. The first run printed a kill from a fault in
S1's second route (the positive interval of cos(θ − δ) was not wrapped past −π, so at 2.5 rad it returned 1.880); kept as
`runs/rad/rad_first.txt`, the check corrected to take the wrapped copy, the prediction unchanged.

- **S1 holds.** On the axis the sum over facings is π exactly; at 0.3, 1.0, 1.4 and 2.5 rad off it, π to 30 digits.
- **S2 holds.** Summed over facings a disc's share of the sky is T = 1/2 − s/(2√(1 + s²)), the faceless take.
- **S3 holds.** s²T → ¼, s²E → 1: the falloff kept.
- **S4 holds.** E(s) + E(1/s) = 1; T(s) + T(1/s) = (2√(1 + s²) − s − 1)/(2√(1 + s²)), 0.2929 at s = 1 and 0.3292 at s = 2,
  not constant; T(1) = 1/2 − √2/4 = 0.1464, a root, not ½. The corner gone.
- **S5 holds.** In the stereographic chart the integrand per dr dφ is 4r(1 − r²)/(1 + r²)³, rational; its radial total
  is ½ exactly, rational, and π enters only as the full turn, 2π × ½.
- **S6 holds.** Over u the finite sums range: 6 facings (octahedron) 1 to √3, ratio √3 to 4 × 10⁻¹⁶; 12 (icosahedron)
  2.7528 to 3.2361, ratio 1.17557; 20 (dodecahedron) 4.7799 to 5.2361, ratio 1.09545. Falling, never 1. The mean over u is
  N/4 for each (1.5, 3.0, 5.0 to the grid's sampling): a counted set of facings has the whole sphere's average and keeps
  a spread, the residue of the faces. (The ratios agree with 2 sin 36° and √(6/5) to the printed digits; not claimed exact.)
