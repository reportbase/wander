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

### Run 1 addendum (written 18 December 2026, before any script; Tom: "I think this may be the reason the full circle is not necessariy needed, the relation is curved by definition at every part", then "yes, add it and run crv")

Curvature is local (Gauss): it is had at a point from the weight there and nearby, so a piece of one facing should carry
the curve with no circle in view. Added before run 1:

- **C6 (the curve in a piece).** Small triangles inside one facing, their corners rational slopes, their edges straight
  in the slope chart (great circles are straight lines there, the gnomonic chart's own property). Centres (s, t) =
  (1/3, 1/5) and (2, 3/2); corners at the centre plus d·(1, 0), d·(0, 1), d·(−1, −1), d = 1/4, 1/8, …, 1/128 (six sizes).
  The excess (the three corners' angles from the triple's own vectors, less half a turn, at 40 digits) equals the area
  (the 2D Cauchy's weight (1 + s² + t²)^(−3/2) integrated over the triangle, 40 digits) to 10⁻²⁵ at every size and both
  centres: excess per unit area 1, however small the piece. The excess falls by a factor within 4 ± 0.05 per halving over
  the last three halvings.
- **C6′ (control: the flat area).** The triangle's plain area in the slope chart, with no weight, divided by the excess,
  tends to (1 + s₀² + t₀²)^(3/2) at the centre (within 1% at the smallest size): about 1.235 and 19.52, not 1. The curve
  is in the weight, point by point.
- **KC6:** a ratio off 1 by more than 10⁻²⁵, or a halving factor outside 4 ± 0.05 over the last three halvings; **KC6′:**
  the control off its predicted limit by more than 1% at the smallest size, or within 10% of 1.

### Run 1 (18 December 2026, Tom: "yes, add it and run crv")

`runs/crv/crv.py` (sha256 `9f57ae77c30b73ff…`), output `run1.txt` (`96857d00beb1d0d5…`), 62 s. The C6 addendum above was written before the
script. **C1 to C6′ all held; nothing killed.**

- **C1, C1′:** g₊ unchanged exactly by the three turns at m = 1/2, 2/3, 3/7; g₋ by the turn about home and both boosts;
  a general constant metric by adding, and one constant in (ln s, ln t) by scaling. All five controls changed.
- **C2:** the metrics at home kept by the turn about home are a·I, dimension 1 (m = 1/2 and 2/3); adding and scaling
  keep every constant metric, dimension 3.
- **C3:** K(g₊) = 1, K(g₋) = −1, K = 0 for the general constant metric in (s, t) and in (ln s, ln t), and K(c·g₊) = 1/c,
  each an exact identity.
- **C4:** on the chord K = 1; the three edges' geodesic curvature exactly 0; each corner's inner product 0 and
  half-slope 1; W = −2 + 2i, the excess's half-slope 1.
- **C5:** the area at 40 digits 1.5707963267948966192313216916398, equal to the number named π/2 to the last digit
  carried; Gauss–Legendre 4.3·10⁻¹³ off at n = 16, 1.1·10⁻¹⁵ at n = 32, 1.8·10⁻¹⁵ at n = 64 (float64's floor; none
  reached 10⁻¹⁵ exactly, so the reported "first n" is none).
- **C6:** at both centres and all six sizes the excess over the 2D Cauchy's area is 1 to within 2·10⁻³³ (from
  d = 1/4 to 1/128: excess 0.0747 down to 7.4·10⁻⁵ at (1/3, 1/5), 0.00485 down to 4.7·10⁻⁶ at (2, 3/2)); the halving
  factor 3.953, 3.989, 3.997, 3.9993, 3.9998 and 4.030, 4.007, 4.002, 4.0005, 4.0001.
- **C6′:** the plain slope-chart area over the excess at d = 1/128: 1.23504 against (1 + s₀² + t₀²)^(3/2) = 1.23503, and
  19.521 against 19.5212.
- **Reported:** on a line each law's group keeps R1686's weight (1/(1 + s²), 1/(1 − s²), 1, 1/s), checked exactly.

**Read:** composing relations fixes the metric up to one scale, and its curvature by the law alone: +1 for the turn,
−1 for the boost, 0 for adding and scaling, the laws of independent amounts. The curve is in every piece: a triangle a
hundredth of a slope across, deep inside one facing, has excess equal to its weighted area, as at the octant; the plain
area of the slope chart misses by exactly the weight at that point. A reproduction of Helmholtz–Lie, Beltrami and
Gauss–Bonnet; the reading is R1690's and R1691's.

### Run 1 read again under R1692 (18 Dec 2026)

R1692 (another session, the same day; Tom: "yes, h and v") names one relation space, h and v composed by the turn. Run
1's numbers stand. Their reading narrows: the turn's +1 is that relation space's own curve; the boost's −1 (an anchored
pair under another law) and the flat laws of adding and scaling (buckets) are curvatures of composition laws that are
not relation spaces. *Reads and Writes* §10 and the runs file say so.

## Run 2 plan: the curve found without V (written 18 December 2026, before any script)

*Tom: "the interesting question is how the shv finds the curve without V.", then "yes, write the plan for crv run 2".
Nothing below has been computed; every predicted value is a theorem or an estimate stated before the run.*

**Why a second run.** Run 1's octant (C4) was the single vantage's route: corners kept as slopes, W = (1 + i)³, exact.
Its small triangles (C6) were not: `excess()` sums an arctangent a corner, the double vantage's route. Run 2 does C6
again by the single vantage's route: every corner's turn as a slope, the corners composed by tangent addition (as a
pair, RGH's correction 1), the leftover compared with the weight. No V, no π, no arctangent, no root in the evidence.

**The leftover.** Three parties read from home in slopes, P = (s, t). In g₊ (run 1's turn metric) the turn at a corner
P between edges u and w (straight in the slope chart, which is gnomonic, so the edges are geodesics) has the slope

  T = (u × w)·q / [(1 + r²)(u · w) − (P · u)(P · w)],  q = √(1 + r²), r² = s² + t²,

read from g₊ as √(det g)·(u × w)/g(u, w). The corner is kept as the pair z = ([(1 + r²)(u · w) − (P · u)(P · w)],
(u × w)·q). A triangle's three corners compose to W = z₁z₂z₃. If the relation were flat the corners would close to a
half turn: W real and negative. The leftover L = Im W / Re W is the turn by which they miss, a slope; Gauss–Bonnet
says it is the slope of the weighted area, L = tan(∫∫ (1 + r²)^(−3/2) ds dt).

**Where it is rational.** q is a root at a general vertex: one root a vertex, never π, and not V (it is the arc
chart's normalization of the three parties, the 1 being h over itself). It is rational exactly where 1 + s² + t² is a
square: the doubled points, s = 2a/(1 − a² − b²), t = 2b/(1 − a² − b²) for rational half-slopes (a, b) with a² + b² < 1
(the handover s ⊕ s in two dimensions, R1686; one hemisphere), where q = (1 + a² + b²)/(1 − a² − b²). They are dense.
The run puts every vertex there, so every number in the evidence is a `Fraction`. The weight at a vertex is 1/q³,
rational too.

**The boost control.** g₋ in Klein's chart, the same formula with 1 + r² → 1 − r² and the sign of (P · u)(P · w)
flipped, q₋ = √(1 − r²); its doubled points s = 2a/(1 + a² + b²), t = 2b/(1 + a² + b²), q₋ = (1 − a² − b²)/(1 + a² + b²).
The flat control: the plain corner pair (u · w, u × w).

**Known beforehand.** Girard (1626) and Gauss–Bonnet; the tangent of half a spherical triangle's excess from its vertex
vectors (Eriksson 1990), which carries |A||B||C|, roots at general vertices; Wildberger's rational spherical
trigonometry, whose spreads (sin²) are rational at every rational vertex but compose by the triple-spread formula, not by
adding; rational points dense on the sphere (stereographic). In the series: RGH (Regge deficits as composed half-slopes,
flat triangles, one root a corner from Heron), TWG, run 1. What run 2 adds is the curved metric's own excess read as a
composed slope at every size, in fractions, with additivity as tangent addition. A reproduction (R1598).

**The route.** `runs/crv/crv2.py`: Python `fractions` for C1 to C5 (the script's evidence part imports no `math`,
`mpmath`, `sympy` or `numpy`, checked by the script reading its own text); sympy for C0; mpmath at 40 digits for C6
only, the double vantage's route kept as referee.

### Run 2 predictions

- **C0 (the corner from the metric).** Symbolically, (u × w)·q / [(1 + r²)(u · w) − (P · u)(P · w)] equals
  √(det g₊)·(u × w)/g₊(u, w) for general P, u, w; the same for g₋ with its formula. Simplifies to 0 difference.
- **C1 (all fractions).** Every vertex of every triangle below has 1 + r² (1 − r² for g₋) an exact square; every corner
  pair, W, L, weight and area is a `Fraction`; the evidence part contains no root, π or transcendental call.
- **C2 (the sign is the law's).** For every triangle in C4 and C5: under the flat corner pair, W is real and negative
  exactly (L = 0); under g₊, L > 0; under g₋, L < 0.
- **C3 (the full turn closes at a point).** Around an interior doubled vertex with k = 3 to 8 doubled neighbours (a fan),
  the product of the k corner pairs at that vertex under g₊ is real and positive exactly: the turns compose back to home,
  with no 2π named.
- **C4 (additivity, an identity of the composition).** A patch in the half-slope chart, n × n squares of side 1/(8n)
  at (a, b) = (1/5, 1/7), each split into two triangles, n = 2, 4, 8, mapped to doubled points. The product of the
  2n² triangles' W divided by the product of the patch's boundary corners under g₊ is a positive rational, exactly; so the
  patch's leftover is the small leftovers composed by tangent addition. (This follows from the algebra; the check is of
  the code and of the claim that the parts add with no total.)
- **C5 (the leftover is the weighted area, rational).** Triangles with half-slope vertices (a₀, b₀) + d·(−1, −1),
  d·(1, 0), d·(0, 1) at (a₀, b₀) = (1/5, 1/7) and (1/2, 1/3), d = 1/4, 1/8, …, 1/256. R(d) = L/(w̄·A), with w̄ the mean of
  the three vertex weights 1/q³ and A the plain (shoelace) area in (s, t): |R − 1| shrinks as d², the factor per
  halving within 4 ± 0.25 over the last three halvings, and |R − 1| < 10⁻³ at d = 1/256. Under g₋ the same with
  w̄₋ = mean of 1/q₋³ and (a₀, b₀) the same: R₋ → −1 at the same rate.
- **C6 (two routes, one number; referee).** For each C5 triangle under g₊ with d ≥ 1/32, the rational L equals the
  tangent of the 2D Cauchy area of the triangle in (s, t) computed by run 1's `area_tri` at 40 digits, within 10⁻³⁰.

**Reported, not predicted:** at a non-doubled vertex (1/3, 1/3), the corner slope written in Q(√11), one root; R(d) with
the weight's 1 at home replaced by c (weight c/q³), giving R → 1/c: the scale is the heat's 1 at home, the curvature +1
with no radius; the exact L of the triangle home, (3/4, 0), (0, 3/4) (all doubled points).

### Run 2 kills

- **KC0:** a difference in C0 not simplifying to 0.
- **KC1:** a vertex not a doubled point, or a non-`Fraction` value, root, π or transcendental call in the evidence part.
- **KC2:** a flat W not real and negative, or a sign of L other than the law's.
- **KC3:** a fan's product not real and positive.
- **KC4:** a ratio in C4 not a positive rational.
- **KC5:** a halving factor outside 4 ± 0.25 over the last three halvings, or |R − 1| ≥ 10⁻³ at d = 1/256 (R₋ + 1 for g₋).
- **KC6:** |L − tan(area)| ≥ 10⁻³⁰ for any triangle in C6.

**What it would show.** The single vantage finds the curve with no V: it composes each triangle's corner turns as
slopes, by tangent addition, and the corners fail to close by a leftover slope that is its weight times its area, the
weight's 1 at home the only scale. The sign is the law's; the parts compose with no total; the octant's π/2 is not
needed for any of it. Off the doubled points it costs one root a vertex, never π.

### Run 2 (18 December 2026, Tom: "yes, run crv run 2")

`runs/crv/crv2.py` (sha256 `c434d82d4d670221…`), output `run2.txt` (`564e406e8fc37513…`), 9.7 s. **C0 to C4 and C6
held; C5 killed on one band, at one centre.**

- **C0:** for g₊ and g₋, det g = (1 ± r²)⁻³ and g(u, w)(1 ± r²)² equals the corner pair's real part, exactly: the
  corner's slope is (u × w)·q / re.
- **C1:** every vertex a doubled point, every value a `Fraction`; the evidence block names no root, π or transcendental
  (the self-check found none).
- **C2:** flat corners closed to a half turn exactly (W real, negative) for all 28 triangles; L > 0 under the turn and
  L < 0 under the boost for all 14 each.
- **C3:** fans of k = 3 to 8: the product of the corners at the interior vertex real and positive exactly.
- **C4:** patches of 8, 32 and 128 triangles: product of the triangles' W over the boundary's W a positive rational
  exactly; the patch's L equal, as a fraction, to the small leftovers composed by tangent addition (0.05055, 0.05052,
  0.05051).
- **C5:** R = L/(w̄·A) → 1 under the turn and → −1 under the boost at both centres; |R ∓ 1| at d = 1/256: 1.6·10⁻⁵ and
  4.6·10⁻⁴ (turn), 1.7·10⁻⁴ and 7.3·10⁻⁴ (boost), all under 10⁻³. Halving factors over the last three halvings: turn
  (1/2, 1/3) 3.956, 3.995, 4.002; boost 3.913, 3.960, 3.981 and 3.783, 3.906, 3.957, all within 4 ± 0.25. **Killed:**
  turn at (1/5, 1/7), 4.395, 4.197, 4.098; the first is outside the band. The factors' distance from 4 halves each step
  (0.395, 0.197, 0.098), as it does when |R − 1| = a·d² + b·d³ with b/a large: near home the weight is flat enough that
  the d² term is small and the next order is still seen at d = 1/64. The band was set too tight for that, not the order
  wrong; the kill stands as recorded.
- **C6:** L equal to the tangent of the 2D Cauchy area (run 1's quadrature) to 10⁻⁴¹ or better at all eight triangles.
- **Reported:** at the non-doubled vertex (1/3, 1/3) the corner slope is −3√11, one root, no π. With the weight's 1
  replaced by c, R → 1/c (0.500008, 0.333339 at d = 1/256): the curvature +1 has its scale from the heat's 1 at home. The
  triangle home, (3/4, 0), (0, 3/4): W = (−3645/8192, −6561/65536), L = 9/40 exactly.

**Read:** the single vantage finds the curve without V. Corner turns kept as slopes, composed by tangent addition, fail
to close by a leftover slope; that leftover is the weight times the area as the triangles shrink, positive for the
turn, negative for the boost, zero for flat corners; parts compose to the whole by tangent addition with no total; a
full turn about a point closes with no 2π named. All in fractions at doubled points; off them, one root a vertex, never
π. The angle route (C6) agrees to 40 digits. A reproduction of Gauss–Bonnet, local and additive, by the single vantage's
route. A fix of C5's band would be a new run with its own prediction (more halvings, or the d³ term predicted).

## Run 3 plan: C5's rate settled (written 18 December 2026, before any script)

*Tom: "run crv3". Run 2's C5 was killed on one band: under the turn at half-slope centre (1/5, 1/7) the halving factors
4.395, 4.197, 4.098, the first outside 4 ± 0.25. The kill stands. Run 3 is a new run with its own predictions, reading
run 2's numbers as the model: |R − 1| = a·d² + b·d³ + …, with b/a large near home, so the factor's distance from 4
halves each halving.*

**The route.** `runs/crv/crv3.py`: run 2's evidence functions unchanged (fractions only, doubled points, the same corner
pairs and triangles), d = 1/4, 1/8, …, 1/4096 (eleven sizes), the same four cases: turn and boost, half-slope centres
(1/5, 1/7) and (1/2, 1/3). The self-check of the evidence block for roots and transcendentals is kept.

### Run 3 predictions

- **D1 (the rate).** In all four cases the halving factors over the last three halvings (to d = 1/1024, 1/2048, 1/4096)
  lie within 4 ± 0.05.
- **D2 (the limit).** |R ∓ 1| < 10⁻⁵ at d = 1/4096 in all four cases (run 2's values at 1/256 divided by 4⁴, about
  6·10⁻⁸ to 3·10⁻⁶).
- **D3 (the next order, near home).** Under the turn at (1/5, 1/7), the factor's distance from 4 halves each halving:
  the ratio of consecutive distances within 2 ± 0.15 over the last three.
- **D4 (all fractions).** Every vertex a doubled point, every value a `Fraction`, the evidence block naming no root, π or
  transcendental.

**Reported, not predicted:** the factors' approach to 4 at the other three cases (run 2 showed (1/2, 1/3) under the turn
crossing 4, so no rule is predicted there); a and b fitted exactly from the two smallest sizes at each case.

### Run 3 kills

- **KD1:** a factor outside 4 ± 0.05 over the last three halvings in any case.
- **KD2:** |R ∓ 1| ≥ 10⁻⁵ at d = 1/4096 in any case.
- **KD3:** a ratio of consecutive distances outside 2 ± 0.15 over the last three, at (1/5, 1/7) under the turn.
- **KD4:** a non-doubled vertex, a non-`Fraction` value, or a root, π or transcendental named in the evidence block.

### Run 3 (18 December 2026, Tom: "run crv3")

`runs/crv/crv3.py` (sha256 `db218c2f9010d6de…`), output `run3.txt` (`cc492d24d5a48ea1…`), under a second. **D1 to D4
held; nothing killed.**

- **D1:** last three halving factors (to d = 1/4096): turn (1/5, 1/7) 4.0245, 4.0122, 4.0061; turn (1/2, 1/3) 4.0012,
  4.0007, 4.0004; boost (1/5, 1/7) 3.9955, 3.9978, 3.9989; boost (1/2, 1/3) 3.9901, 3.9951, 3.9976.
- **D2:** |R ∓ 1| at d = 1/4096: 6.2·10⁻⁸, 1.8·10⁻⁶, 6.6·10⁻⁷, 2.9·10⁻⁶.
- **D3:** at (1/5, 1/7) under the turn the distances from 4 (0.0490, 0.0245, 0.0122, 0.0061) halve, ratios 2.0018,
  2.0009, 2.0005.
- **D4:** every vertex doubled, every value a `Fraction`, nothing named in the evidence block.
- **Reported:** fitted exactly from the two smallest sizes, R ∓ 1 ≈ a·d² + b·d³ with (a, b) = (1.03, 6.48) for the turn at
  (1/5, 1/7), b/a = 6.3; (−30.3, −10.9) for the turn at (1/2, 1/3); (11.1, −12.6) and (48.2, −119.6) for the boost. The
  turn's d² coefficient near home is thirty times smaller than at (1/2, 1/3), where the weight bends more across the
  triangle; that is why the d³ term showed at run 2's sizes there. At (1/2, 1/3) under the turn the factor crossed 4 and
  its distances' ratios rise toward 2 (1.57, 1.81, 1.91), the d⁴ term still seen.

**Read:** the leftover over the vertex-weighted area goes to ±1 at the rate d², in all four cases, in fractions. Run 2's
kill was the band, not the rate: near home the weight is so flat across a triangle that the d² error is small and the
next order shows longer. CRV's small-triangle result now stands whole by the single vantage's route.

## Run 4 plan: the curve in half-slopes (written 18 December 2026, before any script)

*Tom: "yes, write the plan for crv run 4". Nothing below has been computed.*

**The question.** Runs 2 and 3 found the curve with no V and no π, every number a fraction, but only at doubled points
(1 + s² + t² a square); at a general rational slope point a corner costs √(1 + s² + t²). Run 4 reads the three parties
in half-slopes z = a + ib, the coordinates the doubled points came from, and asks whether there the curve needs no root
at any rational point.

**Worked out before the run.**
- *The chart and its weight.* In half-slopes the turn's metric is 4|dz|²/(1 + |z|²)²: rational, and the same in every
  direction at a point, so a corner's turn is the plain turn between the two edges' directions. The weight
  4/(1 + |z|²)² needs no square at any rational point. The boost's is 4|dz|²/(1 − |z|²)² on |z| < 1; flat is |dz|².
- *An edge's direction.* The geodesic from A to B is the circle through A, B and A's opposite point −1/Ā (a line when
  A = 0). Sending A to 0 and −1/Ā to ∞ straightens it, and its direction at A toward B comes out, up to a positive
  factor, as τ_AB = (B − A)(1 + A·B̄). This is the turn's composition in two dimensions: z ↦ (z − A)/(1 + Āz) is the
  complex form of (s − t)/(1 + st), the composition carried one dimension up. For the boost τ_AB = (B − A)(1 − A·B̄);
  flat, τ_AB = B − A. All polynomial in the vertices: rational at every rational point.
- *A corner and the leftover.* The corner at A is the pair conj(τ_AB)·τ_AC (its slope Im/Re the corner's slope). A
  counterclockwise triangle's three corners multiply to W; L = Im W / Re W, the leftover, as in run 2.
- *What it implies about the root.* Every rational half-slope point is a doubled slope point (s = 2a/(1 − |z|²) has
  1 + s² + t² = ((1 + |z|²)/(1 − |z|²))²), and a doubled point has rational half-slopes back (a = s/(1 + q)). A
  rational slope point that is not doubled has irrational half-slopes. So the root is not a cost of the single vantage's
  route; it marks which chart's rational points are taken. If the identities below hold, half-slopes are the chart in
  which every rational point carries the curve in fractions.
- *The area.* A geodesic edge bows in this chart (Euclidean curvature 2|z × u|/(1 + |z|²) for an edge in direction u
  at z), so the straight-chord (shoelace) area misses the curved triangle's by about Σ κℓ³/12, relative order d. With
  run 2's vertex offsets and centres the signed sum is not zero (−1.03 and −2.5 in units of d³, before the factor), so
  R − 1 should fall as d, not d².

**Known beforehand.** Stereographic projection is conformal and sends circles to circles (Hipparchus, Ptolemy); the
sphere's turns act as the Möbius maps z ↦ (αz + β)/(−β̄z + ᾱ), and the disk's as (z − A)/(1 − Āz) (Poincaré); rational
points on the sphere are the stereographic images of rational points. RGH kept corners as half-slopes; run 2's doubled
points are this chart's rational points. A reproduction (R1598); what would be the series' is the reading: the
composition law carried to two dimensions gives each edge's direction, and the curve in fractions at every rational point.

**The route.** `runs/crv/crv4.py`: fractions only in the evidence block (self-checked, as in runs 2 and 3), run 2's
functions imported unchanged for E2; sympy for E1.

### Run 4 predictions

- **E1 (the direction from the circle).** Symbolically, for general A and B (A ≠ 0), τ_AB = (B − A)(1 + A·B̄) is tangent
  at A to the circle through A, B and −1/Ā, pointing along the arc toward B (the Möbius map sending A to 0 and −1/Ā to ∞
  sends B to a positive multiple of τ_AB times a positive real); the same for the boost with −1/Ā replaced by 1/Ā and
  1 + A·B̄ by 1 − A·B̄.
- **E2 (two routes, one fraction).** For every triangle of runs 2 and 3 (two centres, d = 1/4 to 1/4096, turn and boost),
  the half-slope route's L equals run 2's slope route L exactly, as a `Fraction`.
- **E3 (every rational point).** 200 triangles with vertices drawn (seed 4) as rational half-slopes with denominators up
  to 50 inside |z| < 0.9: every corner pair, W and L a `Fraction`, no square tested or needed; each vertex sent to slopes
  is a doubled point, and each doubled point sent back returns the vertex exactly.
- **E4 (the sign is the law's; closing; additivity).** For the 200: flat W real and negative exactly, turn L > 0, boost
  L < 0 (each triangle counterclockwise and inside |z| < 0.9). Fans of k = 3 to 8 about (1/5, 1/7) close to a positive
  real; a patch of 2n² triangles (n = 2, 4, 8) composes to its boundary's W up to a positive rational.
- **E5 (the limit, with the chord area).** R = L/(w̄·A_chord), w̄ the mean of 4/(1 + |z|²)² at the three vertices,
  A_chord the shoelace area in (a, b), for run 2's triangles to d = 1/4096: R → 1 (turn), → −1 (boost); halving factors
  within 2 ± 0.1 over the last three halvings in all four cases (the rate d, from the bowing edges); |R ∓ 1| < 10⁻³ at
  d = 1/4096.

**Reported, not predicted:** the sign of R ∓ 1 against the sign of the bowing sum; the coefficient of d fitted exactly
from the two smallest sizes; the digits of L in each route.

### Run 4 kills

- **KE1:** a difference in E1 not simplifying to 0, or a direction pointing away from B.
- **KE2:** any triangle whose two L differ.
- **KE3:** a non-`Fraction` value, a root, π or transcendental named in the evidence block, or a vertex not returned.
- **KE4:** a flat W not real and negative, a sign of L other than the law's, a fan not closing to a positive real, or a
  patch ratio not a positive rational.
- **KE5:** a halving factor outside 2 ± 0.1 over the last three halvings, or |R ∓ 1| ≥ 10⁻³ at d = 1/4096.

**What it would show.** The single vantage needs no root to find the curve, only the right chart's rational points:
in half-slopes each edge's direction is the composition law carried to two dimensions, every corner and leftover is a
fraction at any rational point, and the leftover is the curve, agreeing exactly with the slope route where both apply.

### Run 4 (18 December 2026, Tom: "run crv run 4")

`runs/crv/crv4.py` (sha256 `fd0b695b5acbb03e…`), output `run4.txt` (`5e08ce50673b64f7…`), 1.2 s. **E1, E2, E3 and E5
held; E4 killed on the sign of L for the 200 random triangles.**

- **E1:** the direction from the geodesic circle times conj(τ) is real, exactly: |B − A|²(1 + |A|²) for the turn,
  |B − A|²(1 − |A|²) for the boost, positive (inside the disk), so τ_AB = (B − A)(1 ± A·B̄) points along the edge toward B.
- **E2:** all 44 triangles of runs 2 and 3 (turn and boost, two centres, d = 1/4 to 1/4096): the half-slope route's L
  equals the slope route's exactly, as the same fraction.
- **E3:** every value a `Fraction`, nothing named in the evidence block; all 600 random vertices doubled slope points and
  returned exactly from slopes. No square tested or needed in the half-slope route.
- **E4:** flat W real and negative for all 200; fans k = 3 to 8 close to a positive real; patches of 8, 32, 128
  triangles compose to their boundary (patch L = small leftovers by tangent addition, exactly, the same fractions as run
  2). **Killed:** turn L > 0 for 176 of 200, boost L < 0 for 163 of 200.
- **E5:** R → ±1 with the chord area, the factors over the last three halvings 1.954, 1.977, 1.989; 1.9987, 1.9993,
  1.9997; 1.928, 1.964, 1.982; 1.927, 1.964, 1.982, all within 2 ± 0.1; |R ∓ 1| at d = 1/4096 2.6·10⁻⁵ to 1.1·10⁻⁴.
  Fitted R ∓ 1 = c₁d + c₂d²: c₁ = −0.108, −0.204, −0.122, −0.435 (the bowing edges); the factors crossed through 0 and
  negative values at d = 1/32 to 1/64 where the d² and d terms cancel, then settled.

**The kill, diagnosed after the run** (`runs/crv/crv4-diag.py`, exact, output `run4-diag.txt`; sha256 `fde1464cab0545f0…`,
`d623400cccce4f85…`). The 200 triangles have vertices drawn independently in |z| < 0.9, so many are large. The slope
L = Im W / Re W keeps the leftover only up to a half turn and flips sign once the corners miss closing by more than a
quarter turn (Re W > 0): turn 25 such, the slope's sign wrong at exactly those but one; boost 37, wrong at exactly those.
The one turn exception misses by more than a half turn (Im W of the wrong sign too). The pair (Re W, Im W) carries the
quarter and half turns the slope drops (RGH's correction 1, which run 2 applied and this prediction forgot). The
prediction should have been put on the pair, or on small triangles; the kill stands as recorded.

**Read:** in half-slopes the single vantage finds the curve with no root at any rational point. An edge's direction is
the turn's composition carried to two dimensions, (B − A)(1 + A·B̄); every corner, W and L is a fraction; the leftover is
the same fraction the slope route gives where both apply, and goes to the weight times the area (at rate d with chord
areas, the edges bowing). The root of runs 2 and 3 was the chart's choice of rational points, not a cost of the route.
A reproduction (Poincaré's and the sphere's Möbius maps, stereographic projection); the reading is the series'. And a
second lesson on slopes: a leftover larger than a quarter turn must be kept as the pair.
