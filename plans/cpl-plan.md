# CPL: is a completion π, or only a limit?

*1 December 2026. WOS (R1359, R1360) found that the parts of a synthesis that are neither read nor kept write appear
only where the target needs a completion. Post hoc, both completions it met were π: the round's total and a circle's
hull. Claude proposed asking whether "needs a completion" means "needs π" or only "needs a limit", on three curved
targets. Tom: "yes". Exact fractions, WOS's tally of trigonometric, root, logarithm and exponential calls; predictions
committed before any code.*

## Known beforehand

- An ellipse is a circle stretched along one axis, so every area on it is the circle's times ab (affine maps keep ratios
  of areas). Its area is πab.
- Archimedes' *Quadrature of the Parabola*: a parabolic segment is 4/3 of its inscribed triangle; the triangles added
  at each step are a quarter of those before, so the partial sums are (4/3)(1 − 4⁻ᵏ). Simpson's rule (three points,
  weights 1, 4, 1) is exact for every cubic, so it gives the segment exactly from three reads.
- Gregory of Saint-Vincent and de Sarasa (1647–49): the area under xy = 1 from a to b depends only on b/a; it is ln(b/a),
  irrational for every rational b/a ≠ 1 (Lindemann: e^q is transcendental for rational q ≠ 0).
- π is transcendental (Lindemann), so no finite rational rule gives a circle's or a rational ellipse's area.

## What counts

As in WOS: reads (slopes, fractions of coordinates), kept writes, counts. A rule with rational weights applied to
finitely many reads is a finite cycle. A limit, π, a root of a non-square, a logarithm or an exponential is a part that
is neither, and is tallied.

## Predictions

- **P1 (the ellipse is the round again).** a = 2, b = 1. Tangent looks at the ellipse's rational points, the circle's
  rational points (from half-slopes k/n over the four facings) stretched by (a, b).
  - The circumscribed hull's area is exactly ab times the circle's from the same half-slopes, at every n tried
    (n = 4, 8, 16, 32, 64, 128, 256). Rational, above 2π, falling toward it.
  - The inscribed polygon on the same points: rational, below 2π.
  - Tallies zero. The limit is 2π, π again.
- **P2 (the parabola: a limit with a rational value, and a law that skips it).** y = x², cut by the chord y = 1.
  - Archimedes' exhaustion: after k steps the inscribed polygon's area is exactly (4/3)(1 − 4⁻ᵏ), k = 0 … 20, never 4/3.
  - The tangent hull from n + 1 rational points evenly across [−1, 1]: rational, above 4/3, its excess exactly a fraction
    falling as 1/n² (n = 2, 4, …, 256), never 0.
  - Simpson's rule on three reads (x = −1, 0, 1) gives 4/3 exactly, in one step.
  - Tallies zero throughout.
- **P3 (the hyperbola: a limit whose value is e's).** xy = 1 from x = 1 to x = 2.
  - Chords (inscribed, above the curve) and tangents at the midpoints (below it) on n equal pieces: both areas rational,
    the chords' above ln 2 and the tangents' below, at every n = 1 … 256, the gap falling as 1/n².
  - Scaling: the same pieces on [a, 2a] for a = 1/3, 7, 1000 give exactly the same two areas (an area under xy = 1 is a
    ratio, unmoved by scaling: a reading).
  - Simpson on any number of pieces: rational and never ln 2.
  - Tallies zero.
- **P4 (the verdict).** A curved target needs a limit only when the value it tends to is not a fraction.
  - The parabola's 4/3 is a fraction, and a finite rule with rational weights (Simpson's, or Archimedes' sum taken as a
    law, 1 + ¼ + ¼² + … = 4/3) reaches it exactly: a law in place of the limit (R864).
  - The round (circle, ellipse) and the hyperbola tend to π and ln 2, transcendental, and no finite cycle reaches them.
  - So what WOS called "a part that is neither" is a transcendental completion, and there are at least two of them: π
    for the turn, and the logarithm (e's inverse) for the scale. Not π alone.
  - *Killed* if any finite cycle in P1 or P3 gives its limit exactly, if P2's Simpson or exhaustion sums miss their
    stated values, or if any tally is not zero.

P1's ratio, P2's sums and P3's scaling are identities (Archimedes, Saint-Vincent), so a kill there would be my code.
What can fail is the sorting in P4 and the rates I stated (1/n² for the parabola's hull and the hyperbola's gap).

## Runs

### Run 1 (1 December; `runs/cpl/cpl.py`, output `runs/cpl/cpl-run1.txt`)

Nothing killed. Every construction's tally is zero (the 141 `log` calls counted are mpmath's, in the comparisons and
prints outside the constructions, as WOS run 3 arranged).

- **P1 not killed.** The ellipse's tangent hull is exactly ab = 2 times the circle's at every n (4 looks: 8 against 4).
  It is rational and above 2π, by 1.72 at 4 looks down to 3.5·10⁻⁴ at 256, fourfold a doubling. The inscribed polygon
  is below 2π by twice as much.
- **P2 not killed.**
  - Archimedes' exhaustion leaves exactly 4/3 · 4⁻ᵏ (1/3, 1/12, 1/48 … 1/824633720832 at k = 20).
  - The tangent hull's excess is exactly 2/(3n²) at every n: a fraction, never 0.
  - Simpson on three reads gives 4/3 exactly.
- **P3 not killed.**
  - Chords above ln 2 and midpoint tangents below it at every n, the gap times n² rising to 3/32.
  - Both areas exactly the same on [a, 2a] for a = 1/3, 7, 1000.
  - Simpson is rational and misses ln 2, by 1.3·10⁻³ at n = 1 down to 4.5·10⁻¹³ at 256, sixteenfold a doubling.
- **P4 not killed.** A curved target needs a limit only where its value is not a fraction.
  - The parabola's 4/3 is reached exactly by a finite rule with rational weights: a law in place of the limit.
  - The round (circle and ellipse, π) and the hyperbola (ln 2, e's inverse) are reached by no finite cycle.
  - So WOS's "part that is neither" is a transcendental completion, at least two of them: π for the turn and the
    logarithm for the scale. Not π alone.

Post hoc, not predicted: the hyperbola's area is a reading (unmoved by scaling, a function of the ratio b/a alone), as
the circle's angle is a reading of the turn. The two completions are the totals of the read's two charts, the turn's
and the scale's, which is where π and e sit in *Reads and Writes* §5 ("π with the direction, e with the distance").
P1, P2 and P3's identities are classical (Archimedes, Simpson, Saint-Vincent, Lindemann). The sorting is Claude's
reading and is not ruled. Since R1362 it is in *Reads and Writes* §9.
