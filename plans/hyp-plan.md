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
