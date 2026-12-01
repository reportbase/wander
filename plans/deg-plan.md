# DEG: what sets the kind of completion

*1 December 2026. SEC (R1365, R1366) placed the elliptic where a second length enters a curve; PND (R1367, R1368) found
it on one length turned once the turn is held against ticks, and Claude narrowed the reading to "a second length or a
count of ticks held against the turn". Claude then doubted that cut: a steady turn held against ticks gives only π. The
classical candidate is the degree of the polynomial under the root: an integrand rational in x and √P(x), P without
repeated roots, gives an elementary completion (π, a logarithm, roots) when P has degree 2 or less, the elliptic at
degree 3 or 4, the hyperelliptic past that, counted after any reduction a symmetry allows (the genus of y² = P(x): 0, 1,
2). Tom: "Yes and proceed". Predictions committed before any code.*

## Known beforehand

- Abel, Jacobi, Riemann: ∫ R(x, √P) dx is elementary when y² = P(x) has genus 0, and reduces to Legendre's K, E, Π when
  genus 1 (Legendre's reduction); genus 2 is hyperelliptic. An even P of degree 6 has genus 2 as a curve, but the
  integral ∫ dx/√P(x) with u = x² becomes ∫ du/(2√(u·P₃(u))), degree 4: the integral reduces to genus 1.
- The quartic-to-Legendre reductions (Byrd and Friedman 1971, 235.00 for three real roots, 259.00 for two real and two
  complex): the modulus and the factor in front are set by the roots.
- The lemniscate's quarter arc ∫₀¹ dr/√(1 − r⁴) = Γ(¼)²/(4√(2π)).
- Kepler's period: ∫₀^2π dθ/(1 + e cos θ)² = 2π/(1 − e²)^(3/2).

## The cases, sorted before any number

Each with its degree after reduction, the kind that degree predicts, and whether "a second length or ticks held
against the turn" applies (the cut under test).

| | case | integral | degree | kind | cut |
| --- | --- | --- | --- | --- | --- |
| C1 | a steady turn | ∫ ds/(1 + s²) over the line | none (rational) | π | ticks: yes |
| C2 | Kepler's period, e = 3/5 | ∫₀^2π dθ/(1 + e cos θ)² | none (rational in the half-slope) | π | ticks: yes |
| C3 | the parabola's arc on [−1, 1] | ∫ √(1 + 4x²) | 2 | root and logarithm | no |
| C4 | the ellipse's area, c = 1/2 | ∫ c·√(1 − x²) | 2 | π | two lengths: yes |
| C5 | the ellipse's rim, c = 1/2 | ∫ (1 − k²x²)/√((1 − x²)(1 − k²x²)), k² = 3/4 | 4 | elliptic | two lengths: yes |
| C6 | the lemniscate's arc | ∫ dr/√(1 − r⁴) | 4 | elliptic (lemniscatic) | one length: no |
| C7 | the large swing, k = 3/5 | ∫ dx/√((1 − x²)(1 − k²x²)) | 4 | elliptic | ticks: yes |
| C8 | Duffing, x″ + x + x³ = 0, amplitude 1 | ∫ dx/√(3/2 − x² − x⁴/2) | 4 | elliptic | ticks: yes |
| C9 | the cubic oscillator, x″ + x + x² = 0, E = 1/12 | ∫ dx/√(1/6 − x² − ⅔x³) | 3 | elliptic | ticks: yes |
| C10 | the even sextic oscillator, x″ + x + x⁵ = 0, E = ½ | ∫ dx/√(1 − x² − x⁶/3) | 6, even: 4 | elliptic | ticks: yes |
| C11 | the quintic oscillator, x″ + x + x⁴ = 0, E = ½ | ∫ dx/√(1 − x² − ⅖x⁵) | 5 | hyperelliptic | ticks: yes |

## Predictions

- **D1 (degree ≤ 2: elementary).** By quadrature at 300 digits and PSLQ (coefficients up to 10¹², rechecked at 600):
  C1 = π; C2 = 2π·125/64 (a relation of C2 with π); C3 = √5 + ½·ln(2 + √5); C4 = π/4 (a relation with π).
- **D2 (degree 3 or 4: elliptic, at the modulus the roots set).** C5 = 4E(3/4); C6 = Γ(¼)²/(4√(2π)) (half the
  interval's integral, as a quarter arc); C7 = 2K(9/25) over [−1, 1]; C8's period 4K(1/4)/√2; C9's by Byrd–Friedman
  235.00 from its three real roots; C10's by 259.00 from u = x² and its cubic's roots. Each closed form meets the
  quadrature to 10⁻²⁵⁰. And for C5, C7, C8, C9, C10 PSLQ on {I, 1, π, 1/π, π², √2, √3, √5, ln 2, ln 3, ln 5} finds no
  relation.
- **D3 (degree 5: past the elliptic).** C11's period has no relation with {1, π, 1/π, π², √2, √5, ln 2, ln 5,
  Γ(¼)²/π^(3/2)}. This cannot show it is not elliptic at some other modulus; it shows only that it is not elementary and
  not lemniscatic. Its hyperellipticity is classical and not tested here.
- **D4 (the verdict).** The degree after reduction sorts all eleven. The cut "a second length or ticks held against the
  turn" misplaces C1 and C2 (ticks, π), C4 (two lengths, π) and C6 (one length, elliptic), so my narrowed reading of PND
  is killed; what sets the kind of completion is the degree of the polynomial under the root, a second length or ticks
  being ways it rises.
  - *Killed* (and the degree rule with it) if any closed form in D1 or D2 misses its quadrature, if a degree-3 or 4 case
    has a real elementary relation, or if C11 has one.

D1, D2's closed forms and the genus classification are classical, so a kill there would be my code (most likely a
reduction's factor). D2's and D3's relation searches are what can fail within their bases; D4's cut is my own reading,
predicted killed.

## Runs

### Run 1 (1 December; `runs/deg/deg.py`, output `runs/deg/deg-run1.txt`)

Stopped at D3. D1 and D2 killed by my code, D3 not reached (my set-up), D4 not reached.

- **D1 killed by my check.** Every value was as predicted: C1 = π, C3 = √5 + ½·ln(2 + √5), C4 = π/4, and C2 = 12.27184630
  with the relation 32·I = 125·π, which is 2π·125/64. But my check accepted only [64, −250], and PSLQ returns the
  relation in lowest terms.
- **D2 killed by my reduction factor.** C5, C6, C7, C8 met their closed forms exactly, and C9 met Byrd–Friedman 235.00 to
  10⁻³²⁰. C10 missed by 2.65, exactly half its value: 259.00 over the whole interval runs its angle to π, so it gives
  2·g·K, not g·K. No elementary relation was found for C5, C7, C8, C9 or C10.
  Post hoc, not predicted: C9's roots are (√3 − 1)/2, −½ and −(√3 + 1)/2, so its modulus is exactly ½, the lemniscatic one.
- **D3 not reached: my set-up.** At E = ½ the quintic oscillator is above its barrier on the left (V = x²/2 + x⁵/5 peaks
  at 0.3 at x = −1). There is no left turning point and the motion escapes, so my code found no negative root and stopped.

## Run 2: predictions (committed before the run)

The same claims, the three faults repaired.
- D1′: the C2 check accepts the relation in lowest terms, [32, −125].
- D2′: C10's closed form is 4√3·K(m)/√(AB).
- D3′: C11 is taken at E = 1/10 (P = 1/5 − x² − ⅖x⁵), below the barrier, with turning points on both sides.

D4′ is D4.

### Run 2 (1 December; `runs/deg/deg.py`, output `runs/deg/deg-run2.txt`)

Nothing killed.

- **D1′ not killed.** Every degree-0-to-2 case is elementary:
  - C1 = π.
  - C2 = 125π/32 = 2π·125/64.
  - C3 = √5 + ½·ln(2 + √5).
  - C4 = π/4.
- **D2′ not killed.** Every degree-3-or-4 case meets its Legendre form at the modulus its roots set, to 10⁻³²⁰, and none
  has an elementary relation (up to 10¹² at 300 digits):
  - C5: 4E(3/4).
  - C6: Γ(¼)²/(4√(2π)).
  - C7: 2K(9/25).
  - C8: 4K(¼)/√2.
  - C9: 4√(3/2)·K(½)/√(e₁ − e₃), lemniscatic.
  - C10: 4√3·K(0.0329584…)/√(AB). It is a sextic reduced to a quartic by u = x².
- **D3′ not killed.** C11's period at E = 1/10 (6.30336805, turning points −0.45594 and 0.43979) has no relation with
  the elementary basis or Γ(¼)²/π^(3/2). That shows it is neither elementary nor lemniscatic, not that it is
  hyperelliptic.
- **D4′ not killed.** The degree after reduction sorts all eleven cases. The cut "a second length or ticks held against
  the turn" misplaces four:
  - C1, a steady turn: ticks, π.
  - C2, Kepler's period: ticks, π.
  - C4, the ellipse's area: two lengths, π.
  - C6, the lemniscate: one length, elliptic.

So my narrowed reading of PND is killed. What sets the kind of completion is the degree of the polynomial under the root,
after any reduction a symmetry allows (the genus, 0, 1 or 2):
- One length turned at a steady rate puts nothing under a root: π.
- One length's arc on a parabola puts a quadratic there: a logarithm.
- A second length on a curve, a swing's uneven rate, or a lemniscate's doubled angle each put a quartic there: the elliptic.

A second length and ticks are two of the ways the degree rises, not what decides. Classical throughout (Abel, Jacobi,
Legendre's reduction, Byrd and Friedman, Kepler); the sorting into reads and completions is Claude's. Since R1370 it is in *Reads and Writes* §9.
