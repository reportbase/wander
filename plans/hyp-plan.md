# HYP: the package on the hyperbola, boosts and the sign beside the 1

*Plan and predictions written 10 December 2026, before the script was written or run (Claude; Tom: "What did you learn
from this assembly", then "Yes", to carrying FRM parts C and D from the turn to the boost). Every piece below is classical:
rapidity (Varićak 1910, Robb 1911), Bondi's k-calculus (1964), light-cone coordinates (Dirac 1949), the hyperbola's
rational parametrization. The predictions are derived here from the package (R1617–R1619) alone and checked in exact
arithmetic. Nothing above the "Runs" line is edited after the run.*

## The question

Turns compose by tangent addition, (a + b)/(1 − ab); boosts compose by velocity addition, (a + b)/(1 + ab). The sign beside
the 1 separates the circle, h² + v² = 1, from the hyperbola, h² − v² = 1. Does the package (one weight on a relation space,
rational in every chart but one, carried by the chain rule, a total that is the integral) carry over to boosts, and what
becomes of π?

**Prediction in one line:** it carries over whole, with one difference: the boost's weight has no finite total, so there is
nothing to declare and no π anywhere. The flat chart is rapidity, whose coordinate is a logarithm, as the turn's flat chart
is the angle, whose coordinate is an arctangent.

## Predictions

The slope of a boost is β = v/c in (−1, 1); write σ = (1 + β)/(1 − β) (Bondi's k², the Doppler factor squared).

- **B1, the invariant weight.** From the composition law alone (a small boost ε: β ⊕ ε = β + (1 − β²)ε + …), the weight
  unmoved by boosts is dβ/(1 − β²): rational, as the turn's ds/(1 + s²) is from (1 + s²)ε.
- **B2, the Doppler chart.** Boosts compose by multiplying σ: σ(β ⊕ β′) = σ(β)·σ(β′), exactly, rational. The weight is
  dσ/(2σ), the scale weight (R243's dκ/κ, halved). The turn's counterpart is w(s) = (1 + is)/(1 − is), which also
  multiplies; β → is takes σ to w.
- **B3, the chord.** Hold a boost as shares of its sum, h = 1/(1 + σ) = (1 − β)/2, v = σ/(1 + σ) = (1 + β)/2 (the
  light-cone shares): h + v = 1, no root. The weight on it is dh/(2hv): rational, symmetric in h ↔ v (the exchange σ ↔ 1/σ,
  β ↔ −β), 2 at the corner h = ½ (rest, β = 0) and unbounded at both ends (the light cone).
- **B4, two weights on one chord.** The turn's weight is 1/(h² + v²) and the boost's 1/(2hv). Their denominators add to
  (h + v)² = 1. Both are 2 at the corner; the turn's is its maximum there and the boost's its minimum.
- **B5, no total.** The turn's weight totals π/2 end to end; the boost's diverges at both ends, logarithmically: from rest
  to β it totals ½ ln σ = artanh β, the rapidity. There is no finite total to declare, so no π. The flat chart is the
  rapidity φ, weight dφ, its coordinate transcendental (a logarithm), as the angle is for the turn.
- **B6, the hyperbola by half-slope.** With t = tanh(φ/2), the legs γ = (1 + t²)/(1 − t²) and γβ = 2t/(1 − t²) lie on
  γ² − (γβ)² = 1, rational; β = 2t/(1 + t²); the weight is 2dt/(1 − t²); and the hyperbola's own length element,
  √(dγ² − d(γβ)²), is that weight (FRM D4's counterpart, with the minus sign).
- **B7, composition in integers.** Rational velocities compose to rational velocities, and σ multiplies: ½ ⊕ ½ = 4/5
  (σ: 3 · 3 = 9); ½ ⊕ ½ ⊕ ½ = 13/14 (σ 27); ⅓ ⊕ ⅕ = ½ (σ: 2 · 3/2 = 3); and β ⊕ (−β) = 0, the
  corner, for every rational β.
- Kill **KB**: any of B1–B7 fails in exact arithmetic.

## What would matter

If B1–B7 hold, the package's account of π sharpens. π is the turn's total, not the package's: the boost has the same
structure (one weight, rational charts, a transcendental flat chart, the chain rule) and no π at all, because its relation
space has no far end to sum to. The sign beside the 1 decides whether there is a total to declare.

## Runs

(Results below this line.)

### Run 1 (10 December 2026)

`runs/hyp/hyp.py` → `runs/hyp/hyp.txt` (sympy 1.14, exact; fractions for B7). **Not killed:** B1–B7 all hold.

- B1: a small boost moves β by (1 − β²)ε, a small turn moves s by (1 + s²)ε; dβ/(1 − β²) is unmoved by every boost.
- B2: σ(β ⊕ β′) = σ(β)σ(β′); the weight per unit σ is 1/(2σ); the turn's w(s) = (1 + is)/(1 − is) multiplies the same
  way, and σ(is) = w(s).
- B3: on the chord h = (1 − β)/2 the weight is 1/(2hv), symmetric, 2 at the corner (rest), unbounded at both ends.
- B4: (h² + v²) + 2hv = 1; the turn's and the boost's weights are both 2 at the corner, the turn's a maximum (second
  derivative −16) and the boost's a minimum (+16).
- B5: the turn's total is π/2; the boost's from rest is artanh β = ½ ln σ, the rapidity, unbounded as β → 1.
- B6: γ = (1 + t²)/(1 − t²), γβ = 2t/(1 − t²) lie on γ² − (γβ)² = 1; the weight is 2dt/(1 − t²); dγ² − d(γβ)² is
  −(2dt/(1 − t²))², the timelike length element squared.
- B7: ½ ⊕ ½ = 4/5 (σ 9), three halves 13/14 (σ 27), ⅓ ⊕ ⅕ = ½ (σ 3); β ⊕ (−β) = 0 for 80 rationals; σ multiplies on
  825 rational pairs.

One fault in the checks, not the predictions, kept on the record: the first run printed B3 False and "KB killed: True"
(`hyp_first.txt`), because sympy was told only h > 0 and kept |h − 1| where 1 − h was meant; the same run printed the
boost's partial total with a branch term iπ/2 that cancels, from integrating with β only positive. The checks were
changed to work on 0 < h < 1 and −1 < β < 1; the predictions and the arithmetic are unchanged.

**What this shows, plainly (R1203).** The package carries over to boosts whole: one weight, unmoved by the group;
rational in the slope, the Doppler chart, the chord and the half-slope; carried by the chain rule; a flat chart (the
rapidity) whose coordinate is transcendental, a logarithm where the turn's is an arctangent. The one difference is the
total. The turn's relation space has a far end and its weight sums to π/2; the boost's has none (the light cone is never
reached) and its weight has no finite total, so there is nothing to declare and π does not appear. So π is the turn's
total, not the package's. The sign beside the 1 decides it: with (1 − ab) the relation space closes and has a total;
with (1 + ab) it is open. On one chord the two weights are the two parts of (h + v)² = 1, h² + v² and 2hv, and they meet
at the corner at 2. Every piece is classical (rapidity, Bondi's k-calculus, light-cone shares); the side-by-side on one
chord is not found stated, in the sense of R1619. A reading, with its arithmetic checked.
