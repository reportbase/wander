# RGC: turns of space by their half-slopes (Rodrigues–Gibbs)

*Plan written 5 December 2026, before any code. SPN R1486. Tom: "Yes", to running the 3D half-slope composition, from
a pasted list of classical results.*

## What is tested

§1's turns in the plane compose by tangent addition of half-slopes, (s₁ + s₂)/(1 − s₁s₂), with no trigonometry. A turn
of space by θ about the unit axis n̂ has the half-slope vector g = n̂·tan(θ/2) (Rodrigues 1840, Gibbs 1901). Its matrix
is the Cayley transform

  R(g) = (I + G)(I − G)⁻¹ = I + 2(G + G²)/(1 + g·g),  G = [g]×,

rational in g, with no square root and no angle.

The question is whether, in exact rational arithmetic:
- composition in space is tangent addition plus one cross product;
- that one term is the whole of the non-commutativity;
- the half turn is where the chart meets its horizon.

## Method

Exact rational arithmetic (Python `fractions`). Half-slopes are rational vectors with components p/q, |p|, q ≤ 9, seeded,
1,000 pairs. Every claim is checked as an equality of fractions, with no tolerance.

## Predictions (fixed now)

- **Q1 (a turn).** For every rational g, R(g)ᵀR(g) = I and det R(g) = 1, exactly.
- **Q2 (axis and angle, with no angle).** R(g)·g = g, and trace R(g) = (3 − g·g)/(1 + g·g), which is 1 + 2cos θ with
  tan(θ/2) = ‖g‖ written in g·g alone.
- **Q3 (composition).** Applying R(g₁) first, then R(g₂):

    R(g₂)R(g₁) = R(g₁₂),  g₁₂ = (g₁ + g₂ + g₂ × g₁)/(1 − g₁·g₂),  whenever g₁·g₂ ≠ 1.

  The sign of the cross term is predicted from the quaternion product (1, g₂)(1, g₁). The pasted note's g₁ × g₂ is the
  other order. Killed if the opposite sign is the one that holds.
- **Q4 (the plane inside it).** For parallel g₁, g₂ (g₂ = t·g₁) the cross term vanishes, and along the axis the
  half-slope is tangent addition, ‖g₁₂‖ = (a + b)/(1 − ab) with signs.
- **Q5 (the one new term is the order).** The two orders' half-slopes differ by exactly 2(g₂ × g₁)/(1 − g₁·g₂), and
  R(g₂)R(g₁) = R(g₁)R(g₂) exactly when g₁ × g₂ = 0.
- **Q6 (the horizon).** For g₁·g₂ = 1 the composite is a half turn: trace −1, and R + I of rank one. No finite g gives
  it, since 1 + g·g > 0 makes trace R(g) > −1 for every g.
- **Q7 (two quarter turns).** Quarter turns about x and about y (g = (1, 0, 0), (0, 1, 0)) compose to g = (1, 1, −1) in
  one order and (1, 1, 1) in the other. Each is a turn of 120° (‖g‖² = 3, tan 60° = √3) about a body diagonal. That
  matches §8's "two quarter turns of space in two orders, 120° apart" (EUL, R582) as each composite's angle. It is
  unconfirmed whether that phrase meant the two composites' axes.
- **Q8 (the loop's leftover, rationally).** A small loop (g₁, g₂, −g₁, −g₂) with g₁ = ε·a, g₂ = ε·b comes back as a turn
  whose half-slope is ε²·(b × a) + O(ε³), the cross product of the two (BRL, TWG's turn loop in this chart). Checked
  exactly at ε = 1/100 and 1/1000, the leading term to within ε³ of the computed half-slope.

**Kill conditions:** each prediction is killed by its own number or sign.

Known beforehand: the composition rule is classical (Rodrigues 1840; Gibbs's vector algebra, 1901; Cayley 1846). The
corpus has the loops (TWG, BRL in quaternions) but not this chart. What is tested is that the plane's rule carries over
with one term, and where the chart stops.

## Runs

### Run 1 (5 Dec 2026; `runs/rgc/rgc.py`, output `runs/rgc/run1.txt`, 2 s): Q1–Q7 not killed, Q8 killed by my factor

All checks are equalities of fractions.
- **Q1, Q2 not killed.** For 1,000 rational g: RᵀR = I, det 1, R·g = g, and trace R = (3 − g·g)/(1 + g·g).
- **Q3 not killed, the sign as predicted.** R(g₂)R(g₁) = R((g₁ + g₂ + g₂ × g₁)/(1 − g₁·g₂)) on 999 of 999 pairs, the one
  pair with g₁·g₂ = 1 set aside. The opposite sign holds on only 2, both pairs whose cross product vanishes.
- **Q4 not killed.** For parallel pairs the cross term vanishes and the half-slope along the axis is tangent addition,
  |g₁|(1 + t)/(1 − t|g₁|²).
- **Q5 not killed.** The two orders differ by exactly 2(g₂ × g₁)/(1 − g₁·g₂), and they commute exactly when the cross
  product vanishes.
- **Q6 not killed.** At g₁·g₂ = 1 the composite is a half turn on all 199 pairs (trace −1, R + I of rank one), and no
  finite g reaches trace −1.
- **Q7 not killed.**
  - x then y gives g = (1, 1, −1); y then x gives (1, 1, 1).
  - Both are 120° turns (‖g‖² = 3).
  - Their axes are body diagonals with cosine ⅓ between them (70.5°).
  - The two end orientations differ by a 120° turn too: the relative half-slope is (1, −1, 1), g·g = 3, checked after
    the run. So §8's "ends 120° away from the same two in the other order" is right as written.
- **Q8 killed by my factor.** The loop (g₁, g₂, −g₁, −g₂) at ε comes back with half-slope **2**ε²(g₂ × g₁) + O(ε³), not
  ε²(g₂ × g₁).
  - Post hoc (`rgc-q8-posthoc.py`): the coefficient along g₂ × g₁ is 1.961–1.9998 at ε = 1/100 and 1.999996–2.0000 at
    1/10000, and the part off that line falls as ε³.
  - The factor is mine: the half-slope is the half-angle, and the group commutator of turns by 2εa and 2εb is a turn by
    4ε²(b × a), so a half-slope of 2ε²(b × a).

**What stands.** In space, turns compose in exact fractions with no angle, no root and no trigonometric call, by the
plane's tangent addition plus one term, g₂ × g₁. That term is the whole of the order dependence, and its leading
leftover round a small loop is the loop's own cross product, holonomy in this chart. The chart stops at the half turn
(g₁·g₂ = 1), its horizon; the double cover (unit quaternions) is the completed account. Classical throughout (Rodrigues
1840; Gibbs 1901; Cayley 1846); the sorting is ours.
