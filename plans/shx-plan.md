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

## Results (9 December 2026, after the predictions above were committed)

Scripts and outputs in `runs/shx/`: `check.py` (Part 1, M1–M3; `check.txt`), `rounding.py` (X2, X4; `rounding.txt`),
`integers.py` (X3; `integers.txt`, first run `integers-first-run.txt`), `integers_diag.py` (a diagnostic after X3;
`integers_diag.txt`), `sampler.py` (M4; `sampler.txt`).

**X1 not killed.** E1–E5 hold, each expression scanned for π and every transcendental function and none found; E6, the
share as a number, is the only one with an arctangent and π. E4: the rational test and the arctangent agree on 4000
pairs of rational arcs. E3: q = √2 − 1 and the eighth point from g_e(e) = q, with g_e carrying each eighth point to the
next and the last to 1. E5: the order-three map keeps the weight and permutes the three regions; the check first asked
for the order A → B → C, an order guessed in the script and not in this plan, and failed; the map runs A → C → B (the
look's region goes to the second axis's), fixed and recorded in the script.

**X2 killed.** The float64 pair and the angle route are not within a factor of 3: the angle route's median error is
2.1 to 4.2 times the pair's in every bin, over 3 at N = 10⁴ (horizon, 3.01) and in all three bins at N = 10⁶ (3.38,
4.24, 3.31), and the gap grows with N. The second half stands: both are worse at home and at the horizon (about 10⁻¹²
to 10⁻¹¹) than at the corner (10⁻¹⁵ to 10⁻¹³), the (1 + s²)/s amplification. The reading: the pair is the more
accurate route on general float chains by a factor of 2 to 4, not "the same"; the correction made before writing this
plan (that the length-keeping pair's rounding is only a direction error like the angle's) was right about the form and
wrong about the size, and the claim first made in chat (smaller error) was nearer. Where the angle route loses its extra
factor (each step's atan rounding, the sum, the wrap by a rounded π) was not separated: unchecked. The reference, the
pair in 80-bit long double, agrees with mpmath at 60 digits to 1.4 × 10⁻¹⁸ on chains of 10⁴.

**X3 killed, both halves.** First run (`integers-first-run.txt`): the stop tested the integers after the powers of two
were taken out, and the angle route was counted by turns, not by chains as written; both fixed to the plan's words. Then:
the float64 pair erred on 20 turns (19 chains) of 597 866, and the diagnostic finds every first error where a product
a·v or a·h had passed 2⁵³ while the pair's integers had not: the pair is exact while its products stay below 2⁵³, a bound
the plan did not state. The angle route ended exactly on the exact slope on 8.7% of chains (prediction: at most 1%):
it lands by rounding on short floats (3, ±½, 0, the most common), not by exact arithmetic; per turn 13.6%. Fractions
and the integer pair agree on all 33 288 turns of 2000 chains.

**X4 not killed.** The pair makes no transcendental call; the angle route makes N + 2 (1002, …, 1 000 002).

**M1–M3 not killed.** The median is the corner by the exchange alone; ∫₀^X s·f(s) ds = (C/2) ln(1 + X²), unbounded for
every C; the angle mean on the quarter turn is π/4 (the scan finds π), its slope 1.

**M4 not killed.** With no π in the draws: the median's distance from 1 falls with fitted exponent −0.471 (−0.5 ± 0.1);
the spread of the batch means has exponent +0.011 (threshold for "does not fall", set in the script before it ran:
above −0.1), and their median grows by about 1.4 a decade (3.9 at 10², 9.5 at 10⁶), near (2/π) ln 10 = 1.47, the
half-Cauchy's logarithmic drift. The median's spread constant, sd × √n = 1.62 at 10⁶, against π/2 = 1.571 from
1/(2 f(1)): the total, recorded.

**Searched** (standard web search, snippet depth): the invariant measure on the projective line under Möbius turns is
the Cauchy, its constant a normalization (known); Cayley's rational parametrization of turns (known); Rider (1960, JASA
55, 322) for the median's variance, π²/(4n) for the full Cauchy (known; the half-Cauchy's here gives π/(2√n)). Not
found: a statement that a single vantage, the projective line without its total, closes under all its operations
without π, with the total the one door.

**What SHX shows.** The vantage exists as a structure of its own: turns, the corner, splits, comparison of arcs and the
plane's shares and thirds all close in rational and algebraic numbers, with π only where the share becomes a number on
the line (R1602). Rounding: on rational data the pair is exact while its products fit, and the angle route is not; on
general float data the pair is better by a factor of 2 to 4 and makes no transcendental call. The mean and the median:
the DHV's mean angle π/4 and the SHV's median slope 1 are the same point; the median is had with no π and settles as
n^(−1/2), the mean in slopes does not exist and its batches drift as a logarithm.
