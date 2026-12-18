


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
