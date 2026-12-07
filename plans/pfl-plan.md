# PFL: the plain and the faced laws, and where a measurement's states fall

7 December 2026. Tom: "1 2 3", to Claude's three offers after "what did you learn that needs more attention"; this is
the first: "An exact run, predictions first as ISD was: the plain and faced laws across dimensions, with the
measurement's cases. Then one sentence scoping R1560, §8.1 and QRC."

The reading under test (Claude's, not ruled). R1560 put one stage under a look, a pull and a measurement. On a line that
is exact: one law, 1/(1 + s²). On a plane there are two laws, and each play has both. Counted plainly (every direction
once) an even spread lands as the 2D Cauchy; counted through a face (every direction weighted by the facing's cosine,
Lambert's) it lands as Born's weight squared. A measurement's even spread of states takes the first with real amplitudes
and the second with complex ones: the phase, a complex amplitude's second direction, does what a face does. The exchange
s ↔ 1/s and the corner as an exact median live in two of these laws only, the plain line and the faced plane, which is
where a two-outcome measurement's states fall.

## Known beforehand

- **ISD** (30 Nov): uniform directions land on a flat surface as the multivariate Cauchy (the plain law), its radial
  median at the corner only when the surface is a line, D = 2 (Q4); the Lambert share of a disc on its axis is
  (1 + s²)^(−(D−1)/2), its exchange and its half at s = 1 only when the surface is a plane, D = 3 (Q5).
- **QRC** (7 Dec): a rebit's ζ is the standard Cauchy; a complex qubit's ζ has density 1/(π(1 + |ζ|²)²), "not the 2D
  Cauchy", median |ζ| = 1; one ratio's law at every number of outcomes (R3).
- **FCL run 6, S4** (24 Nov): a faced take of an even sky, laid on the facing's flat screen one thumb out, has density
  1/(π(1 + r²)²), share within r of the foot r²/(1 + r²), half at r = 1, r and 1/r complementing; across one thumb the
  share within x is x/√(1 + x²), half at 1/√3. A faced take is that run's construct.
- **GRV, ISX, R1557, R1560**: a point mass's pull through a plane is 2πGM times the 2D Cauchy; a disc's light on its
  axis is 1/(1 + s²), s = d/a; Born's weight is the heat at one slope, h² = 1/(1 + |ζ|²); one stage under three plays.
- Classical, named and not searched further: the multivariate Student t (the plain law is its one-degree member, the
  multivariate Cauchy); the Fubini–Study volume of complex projective space in an affine chart, (1 + |ζ|²)^(−(k+1));
  Archimedes' hat-box (an even sphere is even in height); Nusselt's unit-sphere method (a hemisphere weighted by the
  cosine, seen along its axis, is an even disc). Not searched for: QRC's law and S4's named as one in the literature.

What is new here is only where the measurement's cases fall among the two laws, and what that does to R1557 and R1560.

## Set-up

A flat screen of n directions one thumb out along the facing; a direction of the hemisphere in front lands at the slope
point x, s = |x|; h² = 1/(1 + s²), v² = s²/(1 + s²) (the unit relations, h² + v² = 1). The facing's cosine of the
direction landing at x is h.
- **Plain law** on n directions: every direction once; density c_n·h^(n+1), c_n = Γ((n+1)/2)/π^((n+1)/2).
- **Faced law** on n directions: every direction weighted by h; density f_n·h^(n+2), f_n = Γ(n/2 + 1)/π^(n/2).
- **Real amplitudes**, n + 1 outcomes, even over their rays (a normalized Gaussian vector, as QRC): the n ratios
  t = (ψ₁/ψ₀, …, ψₙ/ψ₀).
- **Complex amplitudes**, k + 1 outcomes, even (Haar): the k ratios ζ = (ψ₁/ψ₀, …, ψ_k/ψ₀) as 2k real directions.
- **Born's weight** of the home outcome: |ψ₀|²/|ψ|² = h² at s = |t| or |ζ|.

Exact by sympy (symbolic integrals, rational points) and mpmath at 40 digits; the area element of the hemisphere in the
screen's coordinates by the Gram determinant of the map from the screen to the sphere, computed at rational points.

## Predictions (committed before any run)

- **P1 (real amplitudes are the plain law).** For n = 1 … 5 the ratios of real amplitudes with n + 1 outcomes have
  joint density c_n·h^(n+1), the plain law on n directions, constant and all. The plain law is derived separately, from
  the hemisphere's area element (the Gram determinant, at 20 rational points per n, against h^(2n+2) exactly). Kill: a
  difference not zero.
- **P2 (complex amplitudes are the faced law).** For k = 1 … 4 the k complex ratios have joint density
  (k!/π^k)·(1 + |ζ|²)^(−(k+1)), which is f_{2k}·h^(2k+2), the faced law on 2k directions, constant and all. At k = 1 it
  is QRC's law and FCL S4's at once. Kill: a difference not zero. Reported, not counted: 10⁶ Haar qubits against 10⁶
  cosine-weighted directions drawn by rejection, two-sample KS.
- **P3 (the half-slope).** One qubit, s = |ζ| the half-slope of the Bloch direction: the Bloch height is
  (1 − s²)/(1 + s²) = h² − v². An even Bloch sphere is an even height (Archimedes), so the share of states with |ζ| ≤ s
  is v², the faced share on the plane (Nusselt). Kill: the density of s from an even height not 2s·h⁴, the faced law's
  radial density.
- **P4 (Student's t with one and two degrees of freedom; each family keeps its marginals).** The plain law on n
  directions is the multivariate t with one degree of freedom; the faced law is the multivariate t with two, at scale
  1/√2, constants exact. Integrating out one direction takes each law on n directions to the same law on n − 1
  (n = 2 … 6). So one coordinate of the faced law, at every n, is ½·h³: half within 1/√3 of the foot, not within 1
  (where the plain law's one coordinate has it at every n, ISD Q3). For amplitudes the degrees of freedom are the home
  amplitude's real parts: one if real, two if complex. Kill: a constant off; a marginal not of its own family; the faced
  law's one-coordinate median not 1/√3 at some n ≤ 6.
- **P5 (Born's weight is a density's form on a line only).** h² totals π over the line (the heat totalled, R1557).
  Over the plane of complex ζ its total within |ζ| ≤ R is π·ln(1 + R²), with no finite whole: there it is a weight at
  one state, not a density. Among the two laws on n directions, h^(n+1) and h^(n+2), only the plain line's equals h².
  Kill: either total off.
- **P6 (where the exchange lives).** Over the plain and faced laws at n = 1 … 6, the share within s and the share
  within 1/s add to 1 at every s in exactly two: the plain line and the faced plane (share v², median 1). In the other
  ten the sum leaves 1 by more than 10⁻³ at one of 20 rational s at least, and the median is off the corner. The faced
  share within s is vⁿ. A two-outcome measurement's even spread falls on those two laws (P1 at n = 1, P2 at k = 1); with
  three outcomes it falls on laws that keep neither: real, plain on a plane, median √3; complex, faced on 4 directions,
  share v⁴, median 1/√(√2 − 1). Kill: a third law passing; either of the two failing at 10⁻³⁰.
- **P7 (the other plays' members).** A point mass's vertical pull over a plane at depth d is (GM/d²)·h³ (plain, n = 2),
  total 2πGM. A line mass's, by Newton's law integrated along the line, is (2Gλ/d)·h² (plain, n = 1). A faced take of an
  even sky (FCL S4) is faced, n = 2. A disc's light on a face on its axis is the faced share on the plane within slope
  1/s, which is 1/(1 + s²) at s = d/a (ISX). Kill: an identity off.

P1, P2, P3, P5 and P7 are identities and fail only by a slip. The claims are P2's constants (the same law, not only the
same power), P4's 1/√3 and P6's "exactly two".

What a pass shows. R1560's one stage is exact on a line: a look's heat per slope, a line mass's pull, Born's weight and
an even rebit are one law. On a plane the stage is a pair, the same pair under all three plays. Counted plainly: a
look's heat on a screen, one mass's pull over a plane, real three-outcome states. Through a face: light on a face (ISX),
a pull taken through a face (S4), complex qubit states. R1557's "heat per slope is Born's weight" is the line's
identity.

## Runs

(below this line, written after the run)
