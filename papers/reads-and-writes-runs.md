


## 75. The fold that ends on a fraction (EUC run 1)

`plans/euc-plan.md`, `runs/euc/euc.py`, `run1.txt`; SPN "EUC run 1". Integers and fractions for the identities, numpy
for the slots, mpmath at 40 digits. Predictions E0 to E9 written first and merged before the script.

- Run 1 (18 Dec 2026, Tom: "yes, write the EUC plan and run it"): **nothing killed.** Euclid's subtraction as a fold
  with the exchange, s/(1 − s) below the corner and s − 1 above, set beside the doubling. It ends on every fraction
  with a + b ≤ 1,000 (304,191), the kept bits written back the fraction; the word as a binary number is Minkowski's
  ?(b/(a + b)) (27,397 fractions). It keeps ds/s and, of ds/s^p, nothing else; with a factor λ on it,
  ds/((s + c)(1 + cs)), c = λ − 1, the sum's paint at λ = 2; the square's fold keeps the line's law (200 rational
  points each, exact). A law with a total drains to the ends under it: the heat between ½ and 2 falls from 1/3 to
  0.185 in twenty passes from Bayes–Laplace and from 0.410 to 0.187 from the Cauchy. Its n-th bit holds 0.918, 0.865,
  … 0.596 (n = 24) under Bayes–Laplace and 0.976, 0.919, … 0.602 under the Cauchy, the shortfall 7.03 and 6.61 bits
  of 24 and rising, against the doubling's 0.0323; its slots' heats run 2·10⁸ to 1 at n = 24 (end slot against the
  alternating word, a₁a₂ + b₁b₂ = n against F₂ₙ). Mean word 58.535 and 72.632 bits over the fractions with
  a + b ≤ 10⁴ and 3·10⁴ (predicted 58.51 and 72.60), against 24.9 and 28.0 to name one. Along the family the total is
  2 ln(1/c)/(1 − c²) and a pass's entropy times ln(1/c) tends to π²/6 (within 1.6·10⁻¹¹ at c = 2⁻⁴⁰).
- E0: BIT's limit 0.0310378 bits is (4G/π − ln π)/ln 2, G Catalan's constant, to 10⁻⁴⁰.
- A reproduction (Euclid; Stern 1858; Brocot 1861; Minkowski 1904; Salem 1943; Parry 1962; Thaler 1983; Yao and
  Knuth 1975; Giampieri and Isola 2005). The reading: Euclid's fold works on the counts and ends at their common
  unit; a heat, a total and a whole bit a pass come together only for the doubling of the two.

## 74. The curve found without V (CRV runs 2 to 4)

`plans/crv-plan.md` (Run 2), `runs/crv/crv2.py`, `run2.txt`; SPN "CRV run 2". Fractions only in the evidence; sympy for
the corner's derivation; mpmath at 40 digits as referee.

- Run 2 (18 Dec 2026, Tom: "yes, run crv run 2"): **C0 to C4 and C6 held; C5 killed on one halving-factor band.** Each
  corner's turn under the turn's metric kept as a slope (a pair), a triangle's three composed by tangent addition; at
  doubled points (1 + s² + t² a square) every number a fraction. Flat corners close to a half turn exactly; the turn
  leaves a positive leftover, the boost a negative one; a full turn about a point closes with no 2π; 8 to 128 triangles
  compose, by tangent addition of their leftovers, to the patch's leftover exactly. Leftover over (vertex weight × plain
  area) → 1 (turn) and −1 (boost), within 1.6·10⁻⁵ to 7.3·10⁻⁴ at d = 1/256; at (1/5, 1/7) under the turn the halving
  factor came 4.395, 4.197, 4.098, the first outside the predicted 4 ± 0.25 (a large next-order term near home). The
  leftover equals the tangent of run 1's 2D Cauchy area to 10⁻⁴¹. Off the doubled points a corner costs one root, never π.
- Run 3 (18 Dec 2026, Tom: "run crv3"): **nothing killed.** Run 2's triangles carried to d = 1/4096: the halving
  factors within 4 ± 0.05 in all four cases (turn and boost, two centres), |R ∓ 1| 6·10⁻⁸ to 3·10⁻⁶; near home the
  factor's distance from 4 halves each halving (ratios 2.0018 to 2.0005), the d³ term behind run 2's kill. The rate d²
  holds; run 2's band was too tight.
- Run 4 (18 Dec 2026, Tom: "run crv run 4"): **E1, E2, E3, E5 held; E4 killed on a sign.** Read in half-slopes
  z = a + ib, the turn's metric needs no square and an edge's direction at A toward B is (B − A)(1 + A·B̄), the
  composition (z − A)/(1 + Āz) in two dimensions: every corner and leftover a fraction at any rational point, the
  leftover the same fraction as the slope route on all 44 run 2 and 3 triangles, and → weight × area at rate d with
  chord areas (edges bow). Killed: on 200 large random triangles the slope L had the law's sign for 176 (turn) and 163
  (boost); exactly where the corners miss by more than a quarter turn the slope flips, while the pair (Re W, Im W) keeps
  it (one turn triangle past a half turn). The root of runs 2 and 3 was the chart's, not the route's.
- A reproduction of Gauss–Bonnet, local and additive, by the single vantage's route.

## 73. The relation creates the curve (CRV run 1)

`plans/crv-plan.md`, `runs/crv/crv.py`, `run1.txt`; SPN "CRV run 1"; R1690, R1691. Exact in sympy, areas in mpmath at
40 digits and float64 Gauss–Legendre. Predictions written first, C6 added before the script.

- Run 1 (18 Dec 2026, Tom: "yes, add it and run crv"): **C1 to C6′ held.** In three parties each composition law's
  group, as rational maps on the slopes (turns and boosts by rational m), keeps one metric up to scale: curvature +1 for
  the turn (the 2D Cauchy's chart), −1 for the boost (Beltrami's), 0 for adding and scaling, exact identities; the
  octant under the turn has geodesic edges, right corners and an excess of half-slope 1 as a count, its area the number
  named π/2 at 40 digits (Gauss–Bonnet, two routes). Small triangles inside one facing (d = 1/4 to 1/128, two centres):
  excess over the 2D Cauchy's area 1 to 2·10⁻³³ at every size, the excess quartering per halving; the plain slope area
  off by the weight at the centre, (1 + s₀² + t₀²)^(3/2), to 10⁻⁵.
- A reproduction (Helmholtz 1868, Lie 1890, Beltrami 1868, Gauss 1828, Bonnet 1848). The reading (R1692): +1 is the one
  relation space's own curve, h and v, present in every piece; the boost's −1 and the flat laws belong to laws that are
  not relation spaces.
