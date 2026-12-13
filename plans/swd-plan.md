# SWD: the sweep integrated directly, against the round trip through the hemisphere

*Plan, predictions and kills written 13 December 2026, before any script (Claude; Tom: "good example is pi/2.   integrates a
full hemisphere that divided it by 2.   it works, but it might be better to integrate the sweep directly, without the round
trip into a full hemisphere", "right, the result does not change just the route to it", then "write the plan for integrating
the sweep directly"). Nothing above the "Runs" line is edited after the run.*

## The question

The sweep's total, the relation space from horizontal to vertical in one facing, is the one chart-free number the angle's
chart names π/2 (R1603, R1633, R1639). The DHV reaches it by a round trip: it draws the unit circle (V = H), takes the
half-turn π as the hemisphere's arc, and halves it. The direct route integrates the sweep itself on the chord h + v = 1:

  ∫₀¹ dh/(h² + v²), v = 1 − h,

a proper integral (both ends reached, no ∞ declared) of a rational integrand with no root. The value does not change; only
the route does (Tom). The question is what each route costs and how each fails when the number is actually computed: how
fast each converges under quadrature, where rounding enters, and what each must be handed (a library's π or arctangent, a
circle, a hemisphere). A reproduction under R1598: the number is known; what is measured is the route.

## Known beforehand

- The chord form is the Cauchy on a symmetric interval: with x = 2h − 1, h² + (1 − h)² = (1 + x²)/2 and dh = dx/2, so the
  sweep's total is ∫₋₁¹ dx/(1 + x²), the heat over slopes −1 to 1. Elementary (a substitution); written here so the
  predictions can use it.
- Gauss–Legendre quadrature on [−1, 1] converges geometrically for a function analytic inside a Bernstein ellipse, the error
  falling as ρ^(−2n) for n nodes, ρ the ellipse's parameter at the nearest singularity (Trefethen, *Approximation Theory and
  Approximation Practice*, ch. 19). For 1/(1 + x²) the poles are at ±i, so ρ = |i + √(i² − 1)| = 1 + √2 ≈ 2.414.
- For an integrand with endpoint singularities (1 − x²)^(−1/2), Gauss–Legendre converges only algebraically. Gauss–Chebyshev
  integrates exactly that weight, but its nodes are cos((2k − 1)π/2n): the circle's own chart, π at every node.
- The near field equals the far field by the exchange s → 1/s; on the chord the corner is h = ½, and the total is twice the
  integral from h = ½ to 1 (R1617, R1618).
- R1639: evaluating the total is a completion whatever the route; writing 1.5707963… renames π/2 and does not remove it.
  Nothing here says the total has no π; what is compared is what each route needs on the way.

## Set-up

- **Reference:** the total to 50 digits by mpmath (`mpmath.pi/2`), itself a completion, named as the referee only.
- **The direct route (D):** Gauss–Legendre with n nodes on ∫₀¹ dh/(h² + (1 − h)²), n = 2, 4, 6, … 40, nodes and weights
  computed once to 50 digits by mpmath and then used in float64 (the integrand evaluated in float64: two products, a sum, one
  division). Also **D½**, twice the same rule on [½, 1] (the corner split).
- **The round trip (H):** the hemisphere's arc ∫₋₁¹ dx/√(1 − x²) = π by Gauss–Legendre with the same n, halved; the
  integrand evaluated in float64 (one square root and one division per node).
- **The library routes (L):** `Math.PI / 2` (a stored constant), `2 * Math.atan(1)`, `Math.atan2(1, 0)` in float64, for
  their error and their call counts.
- **Exact rationals (Q):** composite Simpson on the chord with m panels, m = 2, 4, 8, … 1024, in Python `fractions.Fraction`
  (no float, no π, no root), giving a rational approximant; its error against the reference, and its rate in m.
- **Counts:** for each route, the number of divisions, square roots and transcendental calls to reach a float64 error under
  1e-15 (or the least error reached).
- Script `runs/swd/swd.py`, output `run1.txt`.

## Predictions

- **W1, the direct route converges geometrically at the rate the poles set.** D's float64 error falls as (1 + √2)^(−2n)
  within a factor of 10 for n from 4 until it reaches rounding, and is under 1e-15 by n = 22. Killed if the error at n = 22
  is above 1e-15, or if the fitted rate per node differs from (1 + √2)^(−2) by more than 20% over n = 4 … 16.
- **W2, the round trip converges only algebraically.** H's error at n = 40 is above 1e-3 (relative to π/2), and its fitted
  rate in n is a power, not geometric (log error against log n straighter than log error against n). Killed if H's error at
  n = 40 is under 1e-3.
- **W3, at the end the routes agree to rounding.** D at its best n, D½ at its best n, and the three library routes all lie
  within 4 units in the last place of the float64 nearest the reference. Killed if any lies farther.
- **W4, the exact rationals converge at Simpson's rate.** Q's error falls as m⁻⁴ within a factor of 2 in the fitted
  exponent's range (exponent between −4.4 and −3.6 over m = 8 … 1024). Killed outside that range.
- **W5, the corner split is exact.** D½ at n equals D at n to within 2 units in the last place for every n ≥ 22 (the
  exchange symmetry as a check of the arithmetic, not a gain). Killed by a larger difference.

**Kill KW:** any of W1–W5 killed. Each is reported on its own; a fix is a new run with its own predictions.

## What it would and would not show

- With KW not killed: the sweep integrated directly, on the chord, reaches the total to float64 rounding in about twenty
  rational evaluations with no root and no transcendental call, while the round trip through the hemisphere, taken by the
  same rule, is still wrong in the third digit at forty: the hemisphere's endpoints are where its integrand blows up, and the
  chord has none. The one way to rescue the round trip by quadrature is Gauss–Chebyshev, whose nodes are cosines of
  multiples of π: the circle's chart brought back to integrate the circle. In exact rationals the chord gives the total's
  rational approximants with no π, no root and no float, at Simpson's rate. The number at the end is the same, as it must be.
- It would not show that the total has no π (R1639), nor that the direct route is new: the substitution and the quadrature
  theory are classical; what is ours is setting the two routes side by side as the read's and the DHV's ways to the one
  number, and measuring what each costs.
- A library's `Math.PI` is a stored constant: it costs nothing at run time because the completion was done beforehand,
  elsewhere. Counted as such, not as a route.

## Runs

Not run.
