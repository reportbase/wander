# LCV: the curve in every part of the relation

18 Dec 2026 (Tom, after R1689 and the Cayley–Klein reading: "think about it, that's were curved space comes from", then
"the relation itself creates the curve", then "yes, record it and write the note"). A note with exact checks, no
measured data; SPN R1690, R1691. Follows KFM (the kept form) and the relation-space catalog (`plans/relation-spaces.md`).

*Renamed from CRV the same day.* This note was written as CRV on the branch `claude/rcc`, with its predictions
committed before the script (commit "CRV plan: the relation creates the curve (predictions first)"). Meanwhile another
session merged R1690 and its own `plans/crv-plan.md` (#1372): a different test, three parties and the metric's
curvature. So the code here is LCV, and R1690 is that session's entry. The two tests are companions:
- **CRV:** the curvature of the space that three parties make;
- **LCV:** the one-line law that composes two shares, and the curve it carries in every small part (R1691).

## The claim

An anchored pair's shares do not add. Moving the pivot by one share and then another composes as

  s ⊕ t = (s + t)/(1 − κ s t),

one constant κ fixed by the trade (KFM's kept form): a turn κ > 0, a shear κ = 0, a boost κ < 0. Buckets, each had alone,
add (s + t): nothing bends. The denominator is the curve, and it is the relation's own, not a space's the relation sits
in: the curvature of the space is a reading of how its relations compose (R1682's order: relation space, then
geometry). Flat is the limit κ → 0, where the relation has no corner and no scale.

Classical pieces: Riemann (1854, curvature as one number per pair of directions at a point, the sectional curvature);
Beltrami (1865, the charts in which geodesics are straight exactly for constant curvature, the gnomonic and Klein charts);
Cayley (1859) and Klein (1871, the measures elliptic, parabolic and hyperbolic); Girard (1626) and Gauss (1827, the
turn left over round a loop is the curvature times the area); Varićak (1910, relativistic velocities compose as
distances in hyperbolic space of radius c); Yaglom (1979, the parabolic case). What is ours is the reading: curvature as
the trade constant of a relation space, composed from pivot to pivot.

## Predictions (written before the script)

Each is an identity or a number, checked exactly in sympy where it is algebra, to 30 digits in mpmath where it is an
integral. Any one failing kills it.

1. **The three charts compose by the one rule.** On a sphere of radius R, the gnomonic coordinate along a great circle,
   u = R tan(d/R), composes under a move of the pivot by w = R tan(β/R) as (u + w)/(1 − uw/R²): κ = 1/R². In hyperbolic
   space, u = R tanh(d/R), as (u + w)/(1 + uw/R²): κ = −1/R². Velocities, u = c tanh(φ) with rapidities adding, as
   (u + w)/(1 + uw/c²): κ = −1/c². The flat chart adds: κ = 0.
2. **The curve's own weight.** For every κ, the weight ds/(1 + κ s²) is unchanged by s ↦ s ⊕ t, because
   d(s ⊕ t)/ds = (1 + κt²)/(1 − κst)² and 1 + κ(s ⊕ t)² = (1 + κs²)(1 + κt²)/(1 − κst)². At κ = 1 it is the Cauchy's heat:
   the Cauchy is the curve's own measure.
3. **The curve is the shortfall from a sum.** s ⊕ t − (s + t) = κ s t (s + t) + O(5): the curvature is the first term
   by which composing misses adding; buckets have none.
4. **The corner tells the sign.** s ⊕ s = 2s/(1 − κs²). Turn (κ = 1): the corner s = 1 doubles to the horizon, 1 ⊕ 1 = ∞
   (the handover). Boost (κ = −1): the corner is fixed, 1 ⊕ 1 = 1 (c added to c is c; the light cone is the corner and
   the horizon at once, and KFM's 1/Q, with Q = 1 − s², is infinite there). Shear (κ = 0): s ⊕ s = 2s, no fixed point
   but 0, no corner.
5. **The loop's leftover turn is κ times the area.** For geodesic triangles (five drawn by a fixed seed on the unit
   sphere, five in the unit hyperbolic plane), the angle sum minus π equals κ × area, with the area integrated
   independently in the gnomonic (Klein) chart, element ∣det(p, p_u, p_v)∣/∣⟨p, p⟩∣^{3/2} on the cone from a vertex,
   and the angles from tangent vectors at the vertices: agreement to 25 digits.
6. **Geodesics are straight in the slope chart.** The gnomonic chart sends great circles to straight lines (a plane
   through the centre meets the chart plane in a line); the read's slope chart is the circle's gnomonic chart, so the
   read's own composition, tangent addition, is κ = 1 with the thumb as radius.

## Runs

**Run 1** (18 Dec 2026, `runs/lcv/lcv.py`, `run1.txt`). Predictions 2 to 6 pass. **Prediction 1 killed**:
- **Passed in 1:** the hyperbolic chart and velocities.
- **Failed in 1:** the sphere's chart. The script wrote the moved pivot as tan((d + β)/R), and sympy's `expand_trig` leaves that unexpanded, so the difference never simplified to 0. That is a fault of the script's form; the identity itself was not tested.

The other results:
- **2.** The weight ds/(1 + κs²) is unchanged under ⊕ for every κ.
- **3.** The shortfall's first term is exactly κ s t (s + t).
- **4.** Turn: 1 ⊕ 1 → ∞. Boost: 1 ⊕ 1 = 1, with fixed points −1, 0, 1. Shear: fixed point 0 only.
- **5.** Ten geodesic triangles (five spherical, five hyperbolic): the angle excess equals κ × area, with the area integrated separately in the gnomonic or Klein chart. The worst difference is 1.2·10⁻³⁹ against the band of 10⁻²⁵.
- **6.** Great circles are straight in the gnomonic chart.

**Run 2** (18 Dec 2026, `runs/lcv/lcv2.py`, `run2.txt`). A new run for prediction 1's sphere chart. Its prediction is run 1's, unchanged. The moved pivot is written as d/R + β/R, and the identity is also checked at 20 random points to 30 digits. **Passes**: the symbolic difference is 0 and the worst numeric difference is 2.8·10⁻⁴⁰.

**Verdict.** All six hold. The three charts compose by the one rule (s + t)/(1 − κst), and the weight that rule leaves unchanged is 1/(1 + κs²), the Cauchy at κ = 1. Composing falls short of adding by κ s t (s + t), so buckets, which add, carry no curve. The corner tells the sign. The turn a loop leaves over is κ times its area.

**Every part (R1691).** Prediction 3 is the local statement. Two small shares, ε s and ε t, compose with a shortfall of
ε³ κ s t (s + t), so the curve is present at every scale down to the smallest, at every pivot. The weight's own
curvature at home is the same κ: 1/(1 + κs²) = 1 − κs² + …. Nothing in either needs the full circle. The circle, its
total and π come only when the whole is completed (R1639). Prediction 5 says the same about area: any small loop's
leftover turn is κ times its area.

**A point to settle with CRV and R1690.** R1690, as merged, calls flat space "what has no relation: independent amounts
(buckets)", and CRV puts adding among the laws of independent amounts. R1689's catalog lists a free particle's place
and momentum as anchored (a momentum is the rate of that place) and sheared, which is flat. This note follows R1689:
anchoring allows a curve, and flat is the limit κ → 0. Tom's ruling is needed on whether a shear's pair counts as
anchored.

This is a **reproduction** throughout: Riemann, Beltrami, Cayley–Klein, Girard–Gauss and Varićak, each identity checked exactly. The reading is ours: the relation's own composition creates the curve, and the space's curvature is a reading of it.

**Closed (18 Dec 2026, R1692).** The point to settle above is closed in R1690's favour. Only h and v is identified as a relation space; a shear's pair, though anchored, is not one. The κ < 0 and κ = 0 cases here are how other pairs compose; κ = +1 is the relation space's own.
