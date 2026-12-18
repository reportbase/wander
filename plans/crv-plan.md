# CRV: the relation creates the curve

*Plan, predictions and kills written 18 December 2026, before any script (Claude; Tom: "I think relation spaces are like
h and v, different, but anchored to each other, cant have one without the other", "think about it, that's were curved
space comes from", "the relation itself creates the curve", then "yes, record the ruling and plan the test"; SPN R1689, R1690).
The code was checked free first (no `plans/crv-plan.md`, no `runs/crv/`, no CRV in SPN). Draw's labs were searched for
prior work (CLAUDE.md): none computes a curvature. Nothing below has been computed; every predicted value is a theorem
stated before the run, and the run checks it exactly.*

## The question

R1689: a relation space is two relations anchored to each other; R1690: the relation itself creates the curve; flat space
is what has no relation, independent amounts (buckets). R1686 named four ways two relations compose: the turn,
s ⊕ t = (s + t)/(1 − st), whose weight is the Cauchy; adding, s + t, the even weight; scaling, s·t, the weight dx/x; and
(TWG) the boost, (s + t)/(1 + st). In two parties each gives a weight on a line, and a line has no curvature of its own:
the curve shows only as the weight read in a flat chart. Curvature of its own needs three parties.

So: take three parties (h, v, w), read from home in slopes (s, t) = (v/h, w/h) or on the chord h + v + w = 1. Let each
composition law act on the triple as its group (the turns of the triple; the boosts with a turn about home; adding as
shifts of the slopes; scaling as separate rescalings of the parties). Ask for the metric that composing relations leaves
unchanged, and its curvature. The prediction is that the law sets the curvature: the turn +1, the boost −1, and the two
laws that compose independent amounts (adding, scaling) 0. That is "the relation itself creates the curve" as a
statement that can fail.

## Worked out before the run

**The groups, rational.** A turn is given by a rational m, never an angle: c = (1 − m²)/(1 + m²), σ = 2m/(1 + m²)
(c² + σ² = 1 exactly). On the slopes:
- turn about home (h fixed): (s, t) ↦ (cs − σt, σs + ct);
- turn of h with v: (s, t) ↦ ((σ + cs)/(c − σs), t/(c − σs));
- turn of h with w: (s, t) ↦ (s/(c − σt), (σ + ct)/(c − σt)).
A boost by rational m: β = 2m/(1 + m²), with √(1 − β²) = (1 − m²)/(1 + m²) rational:
(s, t) ↦ ((s + β)/(1 + βs), t·√(1 − β²)/(1 + βs)), and the same with s and t swapped, on the disk s² + t² < 1.
Adding: (s, t) ↦ (s + p, t + q). Scaling: (s, t) ↦ (λs, μt). All maps rational; no root, no angle.

**The predicted invariant metrics**, with r² = s² + t²:
- the turn: g₊ = [(1 + r²)(ds² + dt²) − (s ds + t dt)²]/(1 + r²)², area element (1 + r²)^(−3/2) ds dt (the 2D Cauchy);
- the boost: g₋ = [(1 − r²)(ds² + dt²) + (s ds + t dt)²]/(1 − r²)² (Beltrami 1868, Klein's chart);
- adding: any constant metric in (s, t); scaling: any constant metric in (ln s, ln t).
For the turn and the boost, home is fixed by the turn about home, so the metric at home must be unchanged by it: a
multiple of the identity, one free scale; the group carries it everywhere. For adding and scaling nothing fixes home
but the identity, so every constant metric is invariant: three free numbers, and the claim is that all of them are flat.

**Curvature** by Brioschi's formula from g alone (Gauss's Theorema Egregium: no space around it, no embedding), as a
rational function of s and t, simplified exactly.

**The octant under the turn.** On the chord the three parties' octant is the triangle h, v, w ≥ 0; with g₊ pulled back
to the chord its edges (one party zero) are geodesics and its corners right angles. Kept as half-slopes (RGH), each
corner's half-slope is exactly 1, W = (1 + i)³ = −2 + 2i, and the excess over a flat triangle, Σθ − (half a turn), has
half-slope exactly 1: a quarter turn, as a count, rational. Its area, ∫∫ dh dv/(h² + v² + w²)^(3/2) over the triangle,
is a total and needs a completion: the one number the angle's chart names π/2. Gauss–Bonnet with K = 1 says the two
are one number: the excess named π/2 at the total, the area integrated to 1.5707963267948966.

## Known beforehand

Klein's Erlangen programme (1872): a geometry is fixed by its group. Helmholtz (1868) and Lie (1890): a space in which
figures move freely has constant curvature, positive, zero or negative; this run is that theorem's case for the
series' four composition laws, in rational charts. Beltrami (1868) for g₋; the gnomonic chart for g₊; Gauss (1828) for
the Theorema Egregium and Brioschi (1852) for the formula; Girard, Gauss and Bonnet for the excess. In the series:
R1686 (the four laws and their weights on a line), TWG (boosts' curvature −1 against turns' +1, from a small loop, to
10⁻⁵⁸), RGH (Gauss–Bonnet as a count of half-slopes, π-free), FLC (no flat chart keeps turns of space rigid), HLX, TLP
and MNY. This run is a reproduction (R1598). What is the series' own is the reading: the curvature is the relation's,
its sign the composition law's, and flat is what composes independent amounts.

## The route

`runs/crv/crv.py`, sympy 1.14 (exact rationals) and mpmath (30 digits), no float in any verdict but C5's.

## Predictions

- **C1 (invariance).** g₊ is unchanged, exactly, by each of the three turn maps at m = 1/2, 2/3 and 3/7; g₋ by the turn
  about home and both boosts at the same m; a general constant metric by adding at (p, q) = (1/3, 2/5), and a general
  constant metric in (ln s, ln t) by scaling at (λ, μ) = (2, 3/5). Residues simplify to 0.
- **C1′ (the controls).** g₊ is changed by adding and by scaling; the flat metric ds² + dt² is changed by the turn of h
  with v; g₊ and g₋ are changed by each other's group. Residues not 0.
- **C2 (one free scale).** The symmetric metrics at home unchanged by the turn about home form a space of dimension 1
  (a multiple of the identity). For adding and scaling the invariant metrics form a space of dimension 3.
- **C3 (curvature).** K(g₊) = +1 and K(g₋) = −1 exactly, at every (s, t); K = 0 exactly for the general constant metric
  (three symbols) in (s, t) and in (ln s, ln t). Under the general multiple, K(c·g₊) = 1/c: the scale is the one free
  number, the sign is not.
- **C4 (the octant, as a count).** g₊ pulled back to the chord: each edge's geodesic curvature exactly 0; at each corner
  the two edges' inner product exactly 0 (a right angle, no arccos); W = (1 + i)³ = −2 + 2i, the excess's half-slope
  exactly 1.
- **C5 (Gauss–Bonnet, two routes).** The area of the octant under g₊, integrated on the chord, equals the number the
  excess names: mpmath to 30 digits against π/2 (|difference| < 10⁻²⁵), and Gauss–Legendre on the triangle (collapsed
  square, n × n nodes) within 10⁻¹² of 1.5707963267948966 at n = 64.

**Reported, not predicted:** the two-party weights the same groups leave on a line (1/(1 + s²), 1/(1 − s²), 1, 1/s:
R1686's, TWG's), as the one-dimensional case with no curvature of its own; the node count at which C5's float first
reaches 10⁻¹⁵; the area of the boost's triangle with the same corners, if finite.

## Kills

- **KC1:** a residue in C1 not 0, or a control in C1′ that comes out 0.
- **KC2:** a dimension other than 1 (turn) or 3 (adding, scaling).
- **KC3:** a curvature other than the constant predicted, at any point, for any metric listed.
- **KC4:** a geodesic curvature or corner inner product not exactly 0, or an excess half-slope not exactly 1.
- **KC5:** the area off π/2 by 10⁻²⁵ at 30 digits, or off 1.5707963267948966 by more than 10⁻¹² at n = 64.

## What it would show

If C1 to C5 hold: in three parties the composition of relations fixes the metric up to one scale, and the metric's
curvature is set by the law alone: +1 for the turn, −1 for the boost, 0 for adding and scaling, the laws of independent
amounts. The curve is the relation's, needing no space around it to bend in (Gauss), and the 2D Cauchy is the turn's
curved space read in the flat slopes. The octant's excess is a quarter turn as a count, and only its total names π/2. A
reproduction of Helmholtz–Lie and Gauss–Bonnet in the series' charts; the reading is R1690's. It says nothing yet about
spacetime: general relativity's curvature read this way stays "a way to think about gravity" until a run measures it.

## Runs
