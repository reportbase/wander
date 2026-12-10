# SHF: the field from faced reads alone, in slopes

*10 December 2026. Tom asked whether GEQ and TNS account for the SHV ("Do they account for the shv?"); Claude answered
that they do only at the two ends, the faced premise (SML, RAD) and the ray's integral, while the step between sums each
point's reads over the whole sphere, the sphere held whole, with its 4π; and proposed this run. Tom: "Yes". Predictions
below are written before any script is written or run.*

## What is known beforehand

- The gnomonic map (a hemisphere onto the plane tangent at its pole, x = (u₁, u₂)/u₀) carries the even measure on
  directions to the two-dimensional Cauchy, dΩ = ds₁ ds₂/(1 + |s|²)^{3/2}: OFS Proposition 5(e), "the wedge" (R312); in
  the literature the projective image of a uniform direction (the multivariate Cauchy, Student t with one degree of
  freedom).
- The spin face (1 + n·u)/2 = 1/(1 + t²) and its cancellation in balanced sets (SML, P5); the Lambert face's residue in
  finite sets (RAD).
- Newton, Gauss, Poisson from reads summed over the whole sphere (GEQ); linearized general relativity from a tensor paint,
  γ = 1, light bent 4M/b (TNS).
- A massive particle passing a mass M at speed β (impact parameter b) is bent by (1 + β²)·2M/(bβ²) in linearized general
  relativity, 4M/b for light (β = 1); in the textbooks and the PPN literature (Will 2014 and references there). Known.
- Nothing here claims a new result (R1598). What is tested is whether the chain closes in the SHV's own terms (one
  hemisphere a pivot, in slopes, π only at a declared total, R1619), and where it does not.

## The set-up

A point p. Each smallest thing at p has a face n and reads the hemisphere n·u > 0 in its own slope chart, s = (u₁, u₂)/u₀
taken about n; what arrives along a ray is ∫ρ dr (GEQ's read), and for the tensor paint ∫T_μν dr. A composite is a set
of faces. No sum over the whole sphere is taken: a field is a sum over pivots' hemispheres, each in its slopes.

## Predictions

- **Y1, the hemisphere in slopes.** In a pivot's gnomonic chart the even measure is ds₁ ds₂/(1 + |s|²)^{3/2} (no
  constant), every operation on it rational or a square root; its total over the plane, 2π, is the first place π
  enters, a declared total. Two opposite pivots (n, −n) tile the directions, so GEQ's whole-sphere sum is exactly two
  SHVs added, the equator of measure zero. Exact (sympy): the Jacobian, the total, and Newton's field of a point mass
  off the pole read as the two hemispheres' sum equal to GEQ's.
- **Y2, faces summed until they cancel.** Spin faces at p with Σnᵢ = 0 give the weight N/2 in every direction, so the
  field of a mass read through them is (N/2)·M/D² along its direction, exactly, for any mass placed (a point, a ball);
  with Σnᵢ ≠ 0 a dipole term (Σnᵢ · e)/2 · M/D² remains. Lambert faces at the vertices of a regular solid leave a residue
  in the field, nonzero for the octahedron's 6, the icosahedron's 12 and the dodecahedron's 20 vertices (RAD's spreads √3,
  1.17557, 1.09545 as the ratio of the largest to the smallest weight). Exact for spin; the Lambert residue numeric to 30 digits.
- **Y3, the reader's own slope.** A reader crossing the field at speed β has spacetime direction k = (1, βu): its
  time–space slope is β, and light stands at the corner, β = 1. Its coupling to the field is h_μν k^μ k^ν, and for a
  static mass:
  - tensor paint: (2M/r)(1 + β²);
  - mass into g_00 alone: (2M/r)·1;
  - Nordström's scalar: (2M/r)(1 − β²).
  Bends: (1 + β²)·2M/(bβ²), 2M/(bβ²), (1 − β²)·2M/(bβ²); at β = 1, 4M/b, 2M/b, 0 (TNS's three). For a null reader
  h_μν k k = h̄_μν k k, the trace reversal dropping out, so light reads the summed paint directly. Exact (sympy). The
  reading, marked as one: the tensor coupling is 1 + s², the arc's h² + v² with h = 1, v = β; Nordström's is 1 − s²,
  the boost's hyperbola (HYP); light's doubling is 1 + s² at the corner. Known as a formula; the reading is ours.
- **Y4, along the ray in slopes.** With s = z/b along the ray, the bend's integrand is (1/b)(1 + s²)^{-3/2}, its total
  over the ray 2 exactly, reached algebraically (s/√(1 + s²) at the ends), no π and no transcendental; the Shapiro
  integrand (1 + s²)^{-1/2} gives a logarithm (asinh), no π. Exact.
- **Y5, π's ledger.** Run the chain for a point mass of given M (no volume integral): faces → hemispheres in slopes →
  h_μν → the bend. π appears in no step except where a total is declared: a hemisphere's 2π and the sphere's 4π when a
  flux is totalled (Gauss), and a ball's (4π/3)a³ when M is computed from a density. The bend 4M/b, the coupling (Y3)
  and the field in terms of M hold no π. Checked by sympy: `has(pi)` on each step's expression.
- **Y6, what this does not do.** Stated, not tested. It does not derive why the paint is a tensor: the quadratic coupling
  is put in by k^μ k^ν, the reader's direction taken twice; the spin face is linear in u, and no face tried here is
  quadratic. Equal fall stays a premise; the nonlinear part (PPN β, the perihelion, strong fields) stays out of reach.
- Kill **KY**: any of Y1–Y5 fails in exact arithmetic (Y2's Lambert residue: zero, or a spread other than RAD's to 5
  digits).

## Runs

(Results below this line.)

**Run 1** (10 Dec 2026; `runs/shf/shf.py` → `shf.txt`, sympy exact, scipy quadrature for Y1's off-pole balls and Y2's
Lambert extremes, about 55 s). Not killed. The first run printed a kill from a fault in the check: Y1's off-pole balls
were integrated by `dblquad` over a fixed ±60 window in slopes, which missed the tilted ball's small image (it returned 0)
and under-counted the ball on the equator. Kept as `shf_first.txt`. The check now integrates in polar slopes,
ρ = q/(1 − q), with the ball's edges found by root-finding; the prediction is unchanged.
- **Y1 holds.** The Jacobian is (1 + |s|²)^{−3/2} exactly; its radial total is 1, with no π, and 2π comes in only with the
  angle's total, declared. A uniform ball on the pole read through one hemisphere in slopes gives M/D² exactly (sympy),
  no π in terms of M. Where the plan said a point mass off the pole, the script used balls, which test more (a point
  mass is one direction and trivial): a ball tilted off the pole, wholly in one hemisphere, gives Newton to 1.3 × 10⁻¹³;
  a ball on the equator, half in each, gives the two hemispheres' sum to 8 × 10⁻¹⁷. Each hemisphere alone gives exactly
  half the pull along the line, M/(2D²), with a sideways part ±0.00715 that the other hemisphere cancels.
- **Y2 holds.** Spin faces at the tetrahedron's 4, octahedron's 6, icosahedron's 12 and dodecahedron's 20 vertices
  weigh N/2 in every direction (2, 3, 6, 10), exactly; three faces along +x, +y, +z leave the dipole term, weight
  3/2 + (u_x + u_y + u_z)/2. Lambert faces leave RAD's residue: spreads 1.732051, 1.175571, 1.095445.
- **Y3 holds.** Couplings (2M/r)(1 + β²), 2M/r, (2M/r)(1 − β²); bends (1 + β²)2M/(bβ²), 2M/(bβ²), (1 − β²)2M/(bβ²),
  at β = 1 4M/b, 2M/b, 0. For a null reader h̄_μν k k = h_μν k k.
- **Y4 holds.** The bend's integrand in slopes is −(1/b)(1 + s²)^{−3/2}; its antiderivative s/√(1 + s²), algebraic; its
  total 2. The Shapiro antiderivative is asinh s.
- **Y5 holds.** No π in the field M/r², h_μν, the coupling, the bend, the ray's total, the slope measure, its radial total
  or the ball's field in M. π at the declared totals only: the hemisphere's flux 2πM, the sphere's 4πM (Gauss), and the
  ball's mass from its density, (4π/3)a³ρ₀.
- **Y6 stated.** The tensor is put in by k^μ k^ν; no face tried is quadratic.
