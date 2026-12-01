# TPG: two pivots, and which rule brings the elliptic

*1 December 2026. Essay 36 (R1375) opens on a gardener's oval: two pegs and a loop of string, its area π·a·b, its rim no
closed form. The string is two pivots held together by a kept length. Claude proposed asking which way of combining the two
distances from two pivots raises the degree under the root, and named the sorting that could fail: the ratio of the two
distances is unmoved by scaling the world (a reading), the sum, the difference and the product are moved by it (amounts in
a unit). Tom: "yes and proceed". Predictions committed before any code.*

## Setting

Two pivots A = (−1, 0) and B = (1, 0), a point P, distances r₁ = |PA|, r₂ = |PB|. Four rules, each a curve:

| rule | constant | curve | moved by scaling the world (by k) |
| --- | --- | --- | --- |
| ratio r₁/r₂ = q | q | Apollonius's circle | no |
| sum r₁ + r₂ = 2a | 2a | ellipse, foci A, B | 2a → 2ka |
| difference \|r₁ − r₂\| = 2a | 2a | hyperbola, foci A, B | 2a → 2ka |
| product r₁·r₂ = β² | β² | Cassini's oval (β = 1 the lemniscate) | β² → k²β² |

Each curve's length is ∫ ds, and DEG's rule sorts its completion by the degree of the polynomial under the root of ds after
reduction. Two genera are kept apart here: the genus of the curve itself (does a walk of rational slopes or a rational
parametrization fill it), and the genus of the length element's curve, y² = P under the integral (DEG's).

## Known beforehand

- Apollonius's circle for q: centre (−(1 + q²)/(1 − q²), 0), radius 2q/|1 − q²| (classical). Its length 2π·radius.
- The ellipse's perimeter 4a·E(e²), e = 1/a, and the hyperbola's arc are elliptic (Legendre; Liouville; ARC and SEC here
  for the ellipse x²/4 + y² = 1 and xy = 1). Their areas (ellipse πab) are elementary (CPL).
- The lemniscate (x² + y²)² = 2(x² − y²) (β = 1) has perimeter 2√2·ϖ = Γ(¼)²/√π (ϖ the lemniscate constant, Gauss), and
  area 2 (the petals ½∫ 2cos 2θ dθ over |θ| < π/4, twice). It is a rational curve (genus 0: a node at the origin),
  parametrized x = √2(t + t³)/(1 + t⁴), y = √2(t − t³)/(1 + t⁴) (Bernoulli's form, a = √2).
- A Cassini oval with β ≠ 1 is a bicircular quartic of genus 1 (classical); its area ½∫ √(β⁴ − sin²2θ) dθ is a complete
  elliptic integral of the second kind.
- Conics are genus 0: the lines of every rational slope through one rational point meet them again at rational points (RPT).

## Predictions

Bases for "no relation" (mpmath PSLQ at 300 digits, coefficients up to 10¹², any relation found checked again at 600):
{X, 1, π, √2, √3, √5, ln 2, ln 3, ln 5, π√2, Γ(¼)²/√π} (eleven numbers, so chance relations sit near 10^(300/11) ≈ 10²⁷,
far above the bound).

- **T1 (the ratio, a read).** q = ½ and q = ⅓: the curve's length, by quadrature of |γ′| over the circle found from the
  rule (not from the formula), equals 2π·(4/3) and 2π·(3/4); PSLQ returns exactly that relation. Its length element is
  the radius times dθ: nothing under a root, genus 0.
- **T2 (the sum, the gardener's string).** a = 5/3 (b = 4/3) and a = 5/4 (b = 3/4): area π·a·b found by PSLQ; perimeter
  related to nothing in the basis.
- **T3 (the difference).** a = 3/5 (b = 4/5): the arc from the vertex (3/5, 0) to the rational point (3/4, 3/5) related to
  nothing in the basis.
- **T4 (the product).** β = 1 (the lemniscate): perimeter = Γ(¼)²/√π, found by PSLQ; area exactly 2. β² = 2 and β² = 4:
  perimeter related to nothing in the basis (Γ(¼)²/√π included, so not lemniscatic either); β² = 2: area related to
  nothing.
- **T5 (the curves' own genus).** The ellipse x²/(25/9) + y²/(16/9) = 1 is filled by the slope walk from (5/3, 0): every
  slope p/q with |p|, q ≤ 20 gives a rational point on it (exact fractions). The lemniscate's Bernoulli parametrization
  with a = 1 satisfies (x² + y²)² = x² − y² exactly at every rational t tried (and symbolically). So the curve's genus does
  not follow the read/write line: the sum's curve is genus 0, its length element genus 1; the lemniscate is genus 0, its
  length element genus 1.
- **T6 (the verdict).** Of the four rules, only the ratio (the reading) gives a length with no root under it; the sum,
  the difference and the product (amounts in a unit) give elliptic lengths, the lemniscate's the lemniscatic one. The
  areas do not follow the line (ellipse πab, lemniscate 2 elementary; the general Cassini oval's area elliptic). What the
  read/write line sorts is the genus of the length element, not the genus of the curve or of its area.
  - *Killed* if T1's relation is not found (my code), or if T2, T3 or T4's β² = 2, 4 perimeters have a real relation
    (holding at 600 digits): a rule built from amounts would then give an elementary length; or if the lemniscate's length
    is not Γ(¼)²/√π or its area not 2; or if a slope p/q misses the ellipse or the parametrization fails.

T1, T2's area, T4's lemniscate and T5 are classical; T2–T4's absences are what can fail within their bases (bounded, not
proved); T6's sorting is the reading.

## Runs

### Run 1 (1 December; `runs/tpg/tpg.py`, output `runs/tpg/tpg-run1.txt`)

Nothing killed. 3 minutes 15 seconds.

- **T1 not killed.** The ratio's curve, found from the rule ray by ray from A, has length 8π/3 at q = ½ (3X − 8π = 0) and
  3π/2 at q = ⅓ (2X − 3π = 0), each holding at 600 digits: 2π times the radius 4/3 and 3/4.
- **T2 not killed.** The ellipse a = 5/3, b = 4/3 has area 20π/9 = πab (holding at 600 digits). Its perimeter 9.45388929…
  and that of a = 5/4, b = 3/4 (6.38174971…) are related to nothing in the basis.
- **T3 not killed.** The hyperbola's arc from (3/5, 0) to (3/4, 3/5), 0.62323289…, is related to nothing in the basis.
- **T4 not killed.** The lemniscate's length is Γ(¼)²/√π (7.41629870…) and its area exactly 2, both holding at 600 digits.
  The Cassini ovals β² = 2 and 4 have lengths 9.04045637… and 12.61670037… and the β² = 2 oval area 5.86984883…, each
  related to nothing in the basis, Γ(¼)²/√π included.
- **T5 not killed.** Every slope p/q with |p|, q ≤ 20 from (5/3, 0) lands on the ellipse at a rational point (511 distinct,
  none missing). Bernoulli's form satisfies (x² + y²)² = x² − y² symbolically and at every rational t tried.
- **T6 not killed.** Of the four rules only the ratio, the one scaling the world leaves alone, gives a length with no root
  under it. The sum, the difference and the product give lengths of the elliptic kind (the lemniscate's the lemniscatic
  one). The curves' own genus does not follow the line (the ellipse and the lemniscate are rational curves), and neither
  do the areas (πab and 2 elementary, the β² = 2 oval's not).

Two cautions. The ellipse's area was computed as ½∫(x dy − y dx), whose integrand is the constant ab/2, so T2's area checks
the arithmetic, not a completion; CPL had already shown the ellipse's hull reaching π. The absences are bounded by the basis
and the 10¹² norm, not proved; that these lengths are not elementary is classical (Legendre, Liouville). The read/write
sorting of the four rules is Claude's reading. Since R1377 it is in *Reads and Writes* §9.
