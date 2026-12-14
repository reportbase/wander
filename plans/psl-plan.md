# PSL: the perihelion in slopes, gravity's first nonlinear order by the SHV's own method

*Plan and predictions written 14 December 2026, before any script was written or any value read (Claude; Tom: "what's
next", then "yes, write the plan for nonlinear gravity"). PRH reproduced β = 1 and Mercury's 42.98″ a century, and TWB
the Einstein–Infeld–Hoffmann equations, but both summed the paint with the whole-sphere Green's function, the sphere held
whole, its 4π built in: the physics paper says they "show the framing's reach into nonlinear gravity, not the SHV's
method there, which would read one hemisphere at a time in slopes (SHF)". This run does that for PRH's static field. It
is a reproduction (R1598) if it holds; where it needs more than a read, that is the seam to record (R1606, R1627). Known
beforehand: PRH's operator and its value, S[|∇U|²] = 4πM²/(Rr) − 2πM²/r² outside a ball (shell by shell); SHF's
hemisphere in slopes (the even measure ds₁ ds₂/(1 + |s|²)^{3/2}, OFS Proposition 5(e)) and its Y1, GEQ's whole-sphere
sum is exactly two pivots' hemispheres; the source τ^{00} = −(7/8π)|∇U|², τ^{kk} = −(1/8π)|∇U|² outside the mass and
the gothic metric's conversion, general relativity's (Landau and Lifshitz 1975 §96; Poisson and Will 2014, ch. 6–7), put
in as in PRH. Nothing above the "Runs" line is edited after the run.*

## The set-up

Units G = c = 1. A uniform ball of mass M and radius R; the reader at distance D > R from its centre. Its pivot faces the
centre (the read aimed at the next pivot, R1405); a second pivot faces away. Each pivot reads its hemisphere in its own
gnomonic slopes, s = (u₁, u₂)/u₀ about the pivot, with the even measure ds₁ ds₂/(1 + |s|²)^{3/2} and no constant. Along
a ray of direction u the read is A(u) = ∫ P(x + ru) r dr over the ray's length (distance-weighted, PRH's S read ray by
ray: S[P](x) = ∫ dΩ ∫ P r dr). The field at second order is the two pivots' reads added; no sum over the sphere held
whole is taken. The axial symmetry about the pivot leaves the azimuth's total, 2π, declared, and a polar slope q = |s|.
The paint: the first-order pull's own |∇U|², M²/r′⁴ outside the ball (PRH's paint) and M²r′²/R⁶ inside.

## Predictions

- **L0, first order in one hemisphere.** The ball's mass paint ρ read through the pivot facing it gives the potential
  M/D exactly, and the far pivot reads nothing: at first order one hemisphere holds the whole pull of a mass in front of
  it (as SHF Y1 found for the field). Exact (sympy).
- **L1, the ray's read carries an angle.** Outside the ball the ray's read of M²/r′⁴ is, for D = 1 and c the cosine
  between u and the outward line from the centre, ∫ r dr/(r² + 2cr + 1)²: an algebraic part plus an algebraic multiple of
  arctan((r + c)/√(1 − c²)), the angle the ray subtends at the mass's centre. So at second order each ray's read needs
  one transcendental call, where first order's bend along a ray was algebraic (SHF Y4, total 2) and its delay one
  logarithm. In the pivot's slopes √(1 − c²) is algebraic in q; the angle is not removed. Exact (sympy: the
  antiderivative's form).
- **L2, the paint is in both hemispheres.** No ray of the far hemisphere meets the ball, so its read is a pure M²/D²
  term with coefficient c_far > 0; the near hemisphere carries the 1/(RD) term and the rest. So neither pivot alone gives
  β: at second order the paint surrounds the reader and two pivots' reads are needed, where at first order one sufficed
  (L0). A seam of kind needs (§13.1): the SHV reaches the second order only as two hemispheres added, which is GEQ's whole
  sphere (SHF Y1). c_far and the near share are reported, not predicted.
- **L3, the two hemispheres reproduce PRH's operator.** Near plus far, for the outside paint: 4πM²/(RD) − 2πM²/D², exact
  where sympy closes the polar integral in q, otherwise to 30 digits (mpmath, 40-digit working) at D/R = 2, 3, 10. The
  inside paint M²r′²/R⁶ read the same way gives 4πM²/(5RD), a pure 1/D term (the shell theorem, read in slopes), so it
  only renormalizes the mass and does not reach β.
- **L4, any pivot.** With the pivot tilted from the centre's direction by slope 1/2 (and its opposite as the second), the
  two hemispheres' sum is L3's to 30 digits while the split between them changes: the pivot is the reader's choice, the
  sum is not (R1405, the reading).
- **L5, β = 1 by the hemispheres.** τ^{00} and τ^{kk} are multiples of |∇U|², so L3 gives h^{00} = 4M/D + 4·(the
  hemispheres' read of τ^{00}) and h^{kk} likewise; PRH's conversion gives g_00 = −1 + 2M/D − 2M²/D² after
  renormalization, β = 1, exactly. π's ledger (sympy `has(pi)`): the source's 1/(8π) (Gauss's 4π in the field equation's
  normalization, put in) and the azimuth's declared 2π cancel; g_00 in terms of M holds no π.
- **L6, the advance as a share of a turn.** With γ = 1 (TNS) and β = 1 (L5), the advance per orbit is (2 + 2γ − β)M/p =
  3M/p of a turn, rational in M/p. A turn is 1,296,000″, a count, so Mercury's advance is 3·GM/(c²p)·1,296,000·(orbits a
  century) with no π anywhere, equal to PRH's 42.9806″ a century to float rounding (relative 10⁻¹²). Mercury's values
  are PRH's, already read (JPL's elements and period; GM_sun the IAU 2015 nominal). The formula for the advance in β and
  γ is the textbook's (Will 2014), put in, not derived here.
- **L7, what this does not reach.** Stated, not tested: TWB's moving and two-body terms by hemispheres; why the source
  is −7/(8π)|∇U|² (general relativity's, put in, as the tensor was in TNS); radiation and strong fields.
- Kill **KPS**: L0, L3 or L5 fails in exact arithmetic or to 30 digits; L1's ray read is algebraic (no arctangent); L2's
  far coefficient is zero or negative; L4's sum moves past 10⁻²⁵ with the pivot; L5's g_00 carries π; L6 differs from
  PRH's value by more than 10⁻¹⁰ relative.

## What a hold would mean

If L0–L6 hold, the first nonlinear order of the static field and Mercury's perihelion come out by the SHV's method: two
pivots' reads in slopes, π only at the azimuth's declared total, cancelled by the source's, and the advance a rational
share of a turn. A reproduction (R1598), with the source still put in. The seams it would record, each a cost the SHV pays
here and the DHV hides in its 4π: at second order a ray's read needs an angle (L1), and the paint fills both hemispheres,
so no single read holds it (L2). It would not be a new number.

## Runs

(Results below this line.)
