# CRV: the relation creates the curve

18 Dec 2026 (Tom, after R1689 and the Cayley–Klein reading: "think about it, that's were curved space comes from", then
"the relation itself creates the curve", then "yes, record it and write the note"). A note with exact checks, no
measured data; SPN R1690. Follows KFM (the kept form) and the relation-space catalog (`plans/relation-spaces.md`).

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
