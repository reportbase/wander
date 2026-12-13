# SWT: the sweep integrated directly on the triangle, against the round trip through the hemisphere

*Plan, predictions and kills written 13 December 2026, before any script (Claude; Tom: "whats next", then "yes" to SWD in
two dimensions). Nothing above the "Runs" line is edited after the run.*

## The question

SWD (`plans/swd-plan.md`, run 1) found that on the line the sweep's total, the one chart-free number the angle's chart
names π/2, is reached far more cheaply on the chord h + v = 1 than by the round trip, the hemisphere's arc halved: the chord
reached float64 rounding in 20 Gauss–Legendre points, each a fraction, while the round trip was still 0.014 off at 40.
The question here is whether that holds one dimension up. With two other parties the reader's space is the wedge, seen from
home as the sum's triangle h + v + v₂ = 1 (SPN R236, R240), and its even weight is the 2D Cauchy (OFS Proposition 3(f),
R1564). The direct route integrates that weight on the triangle; the round trip integrates the hemisphere over its disc
and takes the octant's share. The value does not change; the route does (Tom, SWD). A reproduction under R1598: the
number is known, the route is measured. No amount enters; there is no bridge to name.

## Known beforehand

- **The weight on a simplex.** For a point p on the plane x₁ + … + x_{d+1} = 1 in d + 1 dimensions, the solid angle it
  subtends is dΩ = (p·n̂) dA/|p|^{d+1}, with n̂ the plane's unit normal; p·n̂ = 1/√(d + 1) and dA = √(d + 1) dx₁ … dx_d,
  so dΩ = dx₁ … dx_d/(Σ xᵢ²)^{(d+1)/2}. On the line (d = 1) this is SWD's dh/(h² + v²); on the triangle (d = 2) it is
  dh dv/(h² + v² + v₂²)^{3/2}; on the tetrahedron (d = 3) dh dv dv₂/(h² + v² + v₂² + v₃²)². Elementary (the solid-angle
  element of a plane, central projection), written here so the predictions can use it.
- **The totals.** The simplex is one orthant of directions, so its total is the d-sphere's area over 2^{d+1}: π/2 for
  d = 1 (2π/4), π/2 again for d = 2 (4π/8, the octant), π²/8 for d = 3 (2π²/16). Classical (the spheres' areas).
- **The exponent.** (d + 1)/2 is a whole number for odd d and a half for even d: the weight is rational on the line and
  the tetrahedron and needs one square root on the triangle. Read off the element above; stated here as the reason T4
  and T5 are predicted, not found.
- **The round trip in two dimensions.** The hemisphere's area projected on its unit disc is ∫∫ dx dy/√(1 − x² − y²) =
  2π; the quarter disc gives the octant, π/2. With x = u, y = √(1 − u²)·w (Jacobian √(1 − u²)), the quarter disc maps to
  the unit square and the integrand becomes 1/√(1 − w²), independent of u: the 2D round trip is SWD's 1D round trip on
  [0, 1], singular at w = 1, with an exact u-integral. Elementary; it means T2 is SWD's W2 again, by construction.
- **The angle's route** (the octant in spherical coordinates, ∫₀^{π/2} dφ ∫₀^{π/2} sin θ dθ) has π/2 in its limits: the
  total is put in to be got out. It is the library's route here (π/2 as a constant), listed as such, not a computation.
- **Quadrature.** A tensor Gauss–Legendre rule converges geometrically for an integrand analytic in a neighbourhood of
  the square, at a rate set by the nearest complex singularity in each variable (Trefethen, *Approximation Theory and
  Approximation Practice*, ch. 19, applied variable by variable). The triangle maps to the square by the Duffy map
  h = u, v = (1 − u)w, v₂ = (1 − u)(1 − w) (Jacobian 1 − u); the integrand becomes (1 − u)/Q^{3/2} with
  Q = u² + (1 − u)²c, c = w² + (1 − w)² ∈ [½, 1], and Q ≥ ⅓ on the closed square (the triangle's nearest point to home is
  its centre, the triple corner, R238). For fixed w, Q = 0 at u = i√c/(1 + i√c) and its conjugate; mapped to [−1, 1] the
  nearest, at c = ½ (w = ½), has Bernstein parameter ρ ≈ 2.30, so ρ⁻² ≈ 0.189 a point; for fixed u the nearest in w is
  at u = 0, w = (1 ± i)/2, SWD's ρ = 1 + √2, 0.172 a point. The slower governs: about 0.19 a point. Worked by hand here,
  before any script; a branch point (power −3/2) rather than a pole changes only an algebraic factor.
- R1639: every route's value is a completion. Nothing here says the total has no π; what is compared is what each route
  needs on the way.

## Set-up

- **Reference:** π/2 and π²/8 to 50 digits (mpmath), named as the referee only.
- **D2, the triangle:** tensor Gauss–Legendre, n × n points on the unit square after the Duffy map, n = 2, 4, … 40;
  nodes and weights computed once to 50 digits (Newton on the Legendre polynomial, as SWD) and used in float64; the sum
  by `math.fsum`. Each point: products, sums, one `math.sqrt` (Q^{3/2} = Q·√Q), one division. Roots and transcendental
  calls counted by wrapping the functions.
- **H2, the round trip:** the same rule on ∫₀¹ du ∫₀¹ dw/√(1 − w²), n × n points, n = 2, 4, … 40.
- **D3, the tetrahedron:** tensor Gauss–Legendre n × n × n after the Duffy map h = u, v = (1 − u)w,
  v₂ = (1 − u)(1 − w)t, v₃ = (1 − u)(1 − w)(1 − t) (Jacobian (1 − u)²(1 − w)), integrand Jacobian/S², S = Σ xᵢ², against
  π²/8; n = 2, 4, … 24.
- **The library:** `math.pi/2` and `math.pi**2/8` in float64.
- Errors relative to the reference; rates fitted as SWD's (log error against n, least squares, n = 4 … the last n above
  10⁻¹⁴); semilog against log-log by R².

## Predictions

- **T1. The triangle converges geometrically, at about 0.19 a point.** D2's fitted factor a point (in n, the points per
  side) is between 0.14 and 0.24, the semilog fit better than the log-log, and the relative error under 10⁻¹⁴ by n = 30
  (900 points). **Killed if** any of the three fails.
- **T2. The round trip converges algebraically, as SWD's did.** H2's error at n = 40 is above 10⁻³, the log-log fit better
  than the semilog, its slope between −1.2 and −0.8. **Killed if** any fails.
- **T3. The same number.** D2 at n = 30 and `math.pi/2` agree within 8 ulps; D3 at its best n and `math.pi**2/8` within
  8 ulps. **Killed if** either is farther.
- **T4. The triangle needs one root a point and no transcendental call.** D2's count is exactly n² square roots and 0
  calls of any transcendental function; no rational rule on the triangle has a rational integrand (the exponent 3/2).
  **Killed if** the count differs.
- **T5. The tetrahedron is rational again.** D3's integrand needs no root and no transcendental call (count 0 and 0),
  converges geometrically (semilog better than log-log) and reaches relative error 10⁻¹² by n = 24. **Killed if** any
  fails.
- **Kill KT:** any of T1–T5 killed.

## What would follow

- Not killed: SWD's finding is not the line's alone. The chord's route generalises as the simplex: on the triangle it
  costs one root a point and still converges geometrically, the round trip still crawls, and on odd simplices the weight
  is rational again. Recorded as a reproduction (the totals are classical) with the routes' costs measured.
- T1 killed by its rate, with geometric convergence intact: the hand estimate of the singularity is wrong, recorded and
  worked out after; not refitted here.
- T2 killed: the 2D round trip does better than the 1D one, which the map above says it cannot; the script is suspect
  first.
- T4 or T5 killed: the exponent reading is wrong somewhere; look at the element first.

## Runs

### Run 1 (13 December 2026, Tom: "yes, run it")

`runs/swt/run1.txt`. **KT killed**, by T4 and T5, and by the instrument, not the integrands: the counter that wrapped the
transcendental functions was switched on before the Gauss–Legendre nodes were made, and mpmath's node routine calls
`math` functions itself (4 to 130 counted at each n, rising with n, the same in D3, whose integrand has no call at all).
T1, T2 and T3 not killed, with the numbers of run 1b below (the integrands and nodes were the same). The killed run stays
recorded as killed.

### Run 1b (the same day)

`runs/swt/swt.py` (the nodes made before the counter starts; nothing else changed), `runs/swt/run1b.txt`. The same
predictions, unedited. **KT not killed.**

| | Prediction | Found | Verdict |
| --- | --- | --- | --- |
| T1 | triangle geometric, 0.14–0.24 a point, under 10⁻¹⁴ by n = 30 | 0.1757 a point over n = 4 … 18; semilog R² 0.990 against log-log 0.935; under 10⁻¹⁴ at n = 20 (400 points), rounding (0 ulps) from n = 22 | not killed |
| T2 | round trip algebraic, above 10⁻³ at n = 40, slope −1.2 to −0.8 | 9.68·10⁻³ at n = 40 (1,600 points); log-log R² 0.9993, slope −0.943; semilog 0.883 | not killed |
| T3 | the same numbers within 8 ulps | D2(30) 1 ulp from `math.pi/2`; D3(24) 0 ulps from `math.pi**2/8` | not killed |
| T4 | triangle: n² roots, no transcendental call | exactly n² square roots and 0 calls at every n | not killed |
| T5 | tetrahedron: no root or call, geometric, under 10⁻¹² by n = 24 | 0 and 0 at every n; 0.1782 a point, semilog R² 0.986 against 0.949; under 10⁻¹² at n = 18, 0 ulps at n = 24 | not killed |

The rate: the hand estimate put the triangle at about 0.19 a point, from the u-direction's branch points at w = ½
(ρ ≈ 2.30); the run gave 0.176, nearer the w-direction's 0.172 (SWD's ρ = 1 + √2). The prediction's band held; why the
slower singularity did not govern was not worked out here. D3's errors alternate between neighbouring even n (6.5·10⁻⁵ at
n = 6, 1.3·10⁻⁵ at n = 8), and its fitted rate, 0.178, is the triangle's within 2%.

What it shows: SWD's finding is not the line's alone. Integrated directly on the simplex, the sweep's total converges
geometrically at nearly the line's rate in two and three dimensions; the round trip through the hemisphere, which in two
dimensions is the 1D round trip again, crawls as about 1/n and is still wrong in the third digit at 1,600 points. On the
triangle the direct route costs one square root a point; on the line and the tetrahedron it costs none, because the
weight's exponent (d + 1)/2 is whole for odd d. The tetrahedron's total, π²/8, came out to the last float64 digit in
13,824 rational evaluations with no root and no transcendental call. Every route ends on the library's number: the result
does not change, only the route (Tom, SWD), a completion on every route (R1639). The element, the totals and the quadrature
theory are classical; what is measured is the routes' cost.
