# SHX: the single vantage exists, without π or a transcendental

9 December 2026. Tom: "The new idea is not that pi free derivations exist, it's that they prove the single hemispherical
vantage exists"; "Doing the same thing with out transcendentals is a win because of floating point rounding"; "Yes,
also the clarity around the mean median" (R1602). RCP proved the even weight with no π, up to a free constant. If the
SHV exists as a structure of its own, everything a read does must close without π and without a transcendental
function, and only the share as a number on the line (its total) may need π. Three parts: existence, rounding, and the
mean and the median. Exact mathematics and floating-point arithmetic, no data.

## Part 1: existence (each checked exactly in sympy; π may appear only where marked)

- **E1 turns.** Tangent addition g_a(s) = (s + a)/(1 − as) composes rationally: g_a ∘ g_b = g_((a+b)/(1−ab)).
- **E2 the corner.** The exchange s ↦ 1/s carries the heat to itself, f(1/s)·(1/s²) = f(s), and carries home-to-corner
  onto corner-to-horizon: the corner splits the heat in halves, with no integral and no total.
- **E3 splits.** The quarter point q is the turn that carries 0 to q and q to 1: g_q(q) = 1, so q² + 2q − 1 = 0,
  q = √2 − 1; the eighths are roots of the next doubling's polynomial. Turns keep heat, so the pieces are equal. Algebraic.
- **E4 comparison.** Arcs [a, b] and [c, d] carry equal heat exactly when the turn t = (c − a)/(1 + ac) also carries b to
  d: a rational test, checked against the arctangent on random rational arcs (the arctangent used only as the check).
- **E5 the plane.** With the 2D weight's constant free, the share inside slope r about the look is
  1 − 1/√(1 + r²) (the turn about the look's total is common to both and cancels), and the near field is a third because
  the rational map permuting the three axes, (s₁, s₂) ↦ (s₂/s₁, 1/s₁), keeps the weight and permutes the three regions.
- **E6 the line's share as a number.** The share of [0, b] on the quarter turn is arctan(b)/(π/2): the one place a
  transcendental and π enter.

**X1.** E1–E5 hold with no π and no transcendental function in any expression; E6 is the only one that needs them.
Killed if any of E1–E5 needs π or a transcendental, or fails.

## Part 2: rounding

A chain of turns run three ways: the SHV in exact fractions; the SHV as a float64 held pair (h, v), a turn by a being
(h, v) ↦ (h − a·v, v + a·h), divided once at the end; the DHV through angles, θ = atan(s₀) + Σ atan(aᵢ), s = tan θ. A
reference in mpmath at 60 digits. Thought through before writing this (and so not predicted as first said in chat): a turn
keeps the pair's length, so the pair's rounding is an error in direction of about one unit in the last place per step,
the same as the angle route's; both amplify in relative slope by (1 + s²)/s at home and at the horizon. The win is not
smaller error on general chains but exactness where the data are rational.

- **X2.** Random chains (aᵢ drawn as float64 slopes, N = 10³, 10⁴, 10⁵, 10⁶): the float64 pair and the angle route have
  median relative slope errors within a factor of 3 of each other in each of three bins of |s| (home under 0.01, corner
  0.1 to 10, horizon over 100), and both are larger at home and at the horizon than at the corner. Killed if the factor
  of 3 fails in any bin at any N.
- **X3.** Chains of small-integer turns (aᵢ drawn from ±1, ±2, ±3): the float64 pair is exact (zero error, rescaled by
  powers of two, which are exact) for as long as its integers stay below 2⁵³; the angle route is not exact after the
  first turn whose angle is not a float. Exact fractions agree with the pair throughout. Killed if the pair shows any
  error while its integers are below 2⁵³, or the angle route is exact on more than 1% of such chains.
- **X4.** The pair route uses no transcendental call; the angle route uses N + 2.

## Part 3: the mean and the median

- **M1.** The median of the quarter turn is the corner, s = 1, by E2's exchange alone: π-free.
- **M2.** There is no mean in slopes: ∫₀^X s·f(s) ds = (C/2)·ln(1 + X²), growing without bound for every C. The absence
  is π-free (only a logarithm, for any constant).
- **M3.** In the angle chart the quarter turn is uniform on (0, π/2) and its mean is π/4, whose slope is 1: the DHV's
  mean and the SHV's median land on the same point, the mean needing π and the median not.
- **M4.** Draws made with no π (a point uniform in the square [−1, 1]², kept if inside the unit disc, its slope |y/x|,
  the rejection test a comparison of squares): over n = 10² to 10⁶ the sample median's distance from 1 falls as
  n^(−1/2) (fitted exponent −0.5 ± 0.1), while the sample mean of the slopes does not settle (its spread over 200
  batches does not fall with n). Killed if either fails. The median's spread has a constant, 1/(2 f(1) √n) in the total's
  units, which carries π through the height f(1) = 1/π: a total, recorded, not a kill.

## Known beforehand

The projective line, its rotations, the invariant measure; the Cauchy's lack of a mean and its median's asymptotic
normality (Fisher; Rider 1960 on the median of Cauchy samples, from memory); exact rational geometry (Wildberger 2005),
homogeneous coordinates and quaternions in graphics for the same reason as X3; R1049 (the median the read's, the mean
the DHV's). Searched before calling anything new: a statement that a single vantage, the projective line without its
total, is closed under its operations without π.
