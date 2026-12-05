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
