# TPS: two pivots in space, and whether the line carries to surfaces

*1 December 2026. TPG (R1376, R1377) found that of four rules on two pivots' distances only the ratio, a reading, keeps a
curve's length elementary; the sum, the difference and the product, amounts in a unit, give elliptic lengths. Claude
proposed carrying the same rules into space, each curve spun about the line through the pivots, and asking whether the
surfaces' areas follow the same line. Claude's expectation, stated as the thing to test: they do not, because spinning
adds one turn's measure (2π·y), and the factor y can take the second length out from under the root. Tom: "yes and
proceed". Predictions committed before any code.*

## Setting

Pivots A = (−1, 0, 0), B = (1, 0, 0). Each of TPG's curves, spun about the x-axis, is a surface of revolution with area
2π∫ y ds. With the curve written as a polynomial relation, y·ds is a root of a polynomial; DEG's rule is applied to the
degree under that root after reduction.

- **Ratio, q = ½:** the sphere of radius 4/3 (Apollonius's circle spun).
- **Sum, a = 5/3, b = 4/3 and a = 5/4, b = 3/4:** prolate spheroids.
- **Difference, a = 3/5, b = 4/5:** a cap of the hyperboloid of two sheets, from the vertex to x = a·109/100.
- **Product, β² = 1, 2, 4:** the surfaces spun from Cassini's ovals (β² = 1 the lemniscate's).

## Known beforehand

- The sphere's area 4πr².
- The prolate spheroid's area 2πb² + 2πab·arcsin(e)/e, e the eccentricity (classical). For a conic, y·ds =
  √(y² + (y·y′)²)·dx with y² quadratic in x and y·y′ linear, so a quadratic under the root: genus 0.
- The hyperboloid's cap, with u = cosh t: y·ds = b·√(u² − a²)·du when a² + b² = 1, a quadratic under the root;
  ∫√(u² − a²) du = (u·v − a²·ln(u + v))/2, v = √(u² − a²).
- The lemniscate r² = a²·cos 2θ (here a² = 2) has y·ds = a²·sin θ·dθ, so its spun area is 2πa²(2 − √2) = 4π(2 − √2)
  (both loops).
- A Cassini oval: with ρ = r², y·ds = β²·sin θ·(1 + cos 2θ/√(β⁴ − sin² 2θ))·dθ. With u = cos θ the root is
  √(4u⁴ − 4u² + β⁴) = √((2u² − 1)² + β⁴ − 1): a perfect square at β = 1, an even quartic otherwise.

## Predictions

PSLQ at 300 digits, coefficients up to 10¹², any relation checked again at 600 digits. Each area is computed by quadrature
of 2π·y·ds from the curve found from its rule (ray by ray from A for the ratio, the natural parameters for the conics,
polar r² from the rule for the Cassini ovals), not from the closed forms.

- **S1 (the ratio).** The sphere's area is 64π/9, found by PSLQ in {X, π}.
- **S2 (the sum).** The two spheroids' areas are 32π/9 + (200π/27)·arcsin(3/5) and 9π/8 + (75π/32)·arcsin(4/5), found
  by PSLQ in {X, π, π·arcsin(e)}: elementary, though the ellipse's rim (TPG T2) was not.
- **S3 (the difference).** The cap's area is (4π/5)·(1919/10000 − (9/25)·ln(10/9)), found by PSLQ in
  {X, π, π·ln 2, π·ln 3, π·ln 5}: elementary, though the hyperbola's arc (TPG T3) was not.
- **S4 (the product).** The lemniscate's surface is 4π(2 − √2), found in {X, π, π√2}: elementary, though its length
  (TPG T4) was lemniscatic. The β² = 2 and β² = 4 surfaces are related to nothing in
  {X, 1, π, π√2, π√3, π√5, π·ln 2, π·ln 3, π·ln 5, π·ln(1 + √2), π·Γ(¼)²/√π} (eleven numbers, chance relations near
  10²⁷).
- **S5 (the verdict).** Spinning sends the sum and the difference to genus 0 and leaves the product at genus 1 except at
  the lemniscate, so in space the read/write line does not sort the areas: two of the three rules built from amounts give
  elementary surfaces. DEG's degree under the root still decides; the ratio's place in TPG was a fact about lengths in
  the plane.
  - *Killed* if S1's, S2's, S3's or the lemniscate's relation is not found (my code), or if either general Cassini
    surface has a real relation holding at 600 digits (then the product too is elementary and the degree reading
    misplaced it), or if a spheroid's or the cap's area is not elementary (then the line carries to space after all).

S1–S3 and the lemniscate's surface are classical; the Cassini surfaces' absences are what can fail within the basis (bounded,
not proved); S5's sorting is the reading.

## Runs
