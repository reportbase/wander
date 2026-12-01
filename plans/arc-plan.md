# ARC: does length need a third completion?

*1 December 2026. CPL (R1361, R1362) found that the part of a synthesis that is neither read nor kept write is a
completion whose value no fraction is, at least two of them: π for the turn, the logarithm for the scale. CPL tested
areas only. Claude proposed testing lengths, where an ellipse's rim is classically an elliptic integral, neither π-type
nor logarithmic. Tom: "yes". Exact fractions where they hold, a tally of square roots of non-squares and of
trigonometric, logarithm and exponential calls; predictions committed before any code.*

## Known beforehand

- A segment between two rational points has length √(rational), a root unless the sum of squares is a square
  (Pythagoras). So a polygon's perimeter is a sum of roots, where its area is rational (CPL). R814 and R793: the one root
  a read has is √(1 + s²).
- A tangent polygon round the unit circle at the rational points of half-slopes t₁ < t₂ has the side 2·(t₂ − t₁)/(1 + t₁t₂)
  between them (twice the tangent of the half-gap, composed by tangent subtraction): rational, no root.
- The parabola's arc length is √(1 + 4x²) integrated: √5 + ½·ln(2 + √5) on [−1, 1], a root plus a logarithm.
- The ellipse's perimeter is 4a·E(m), the complete elliptic integral of the second kind (Legendre); not expressible
  in elementary functions (Liouville), and transcendental for algebraic m ≠ 0 (Schneider 1937). The arc of xy = 1 is an
  elliptic integral too.
- An integer-relation search (PSLQ) that finds no relation proves nothing beyond its bounds: it says no relation with
  coefficients up to its norm bound at its working precision.

## What counts

Reads, kept writes and counts, as in WOS and CPL. Tallied separately: **roots** (a square root of a rational that is not a
square of a rational) and **trigonometric, logarithm and exponential calls** inside the constructions. Comparisons with the
limits, and the PSLQ searches, are checks, made outside the tallied sections.

## Predictions

- **A1 (the circle's rim, rational).** Tangent polygons at the circle's rational points from half-slopes k/n, n = 1 … 64
  (4n sides). The perimeter is rational at every n, above 2π, the excess falling about fourfold a doubling. Roots 0,
  other calls 0. The limit is 2π: the turn's completion again.
- **A2 (the parabola's arc: roots, and a logarithm at the limit).** y = x² on [−1, 1], chords between n + 1 rational
  points evenly spaced, n = 2 … 256. Each chord needs a root (n roots for n chords, none a square but the middle ones
  where x₁ + x₂ = 0, which are rational), the sum below the arc length L, the shortfall falling about fourfold a doubling.
  Other calls 0. PSLQ at 60 digits on {L, 1, √5, ln(2 + √5)} finds L = √5 + ½·ln(2 + √5). The limit is a root plus a
  logarithm: the scale's completion.
- **A3 (the ellipse's rim: a third kind).** a = 2, b = 1. Tangent polygons at the circle's rational points stretched by
  (a, b). Vertices rational, sides roots, perimeter above P = 4a·E(3/4) = 9.68844822…, the excess falling about fourfold a
  doubling. PSLQ at 80 digits on {P, 1, π, π², √3, π√3, ln 2, ln 3, ln(2 + √3), √3·ln(2 + √3)} finds no relation with
  coefficients up to 10¹⁰.
- **A4 (the hyperbola's arc: a third kind again).** y = 1/x on [1, 2]. Chords between rational points evenly spaced: roots,
  sum below the arc length Λ, shortfall falling about fourfold a doubling. PSLQ at 80 digits on {Λ, 1, √2, √5, √17, ln 2,
  ln(1 + √2), ln(1 + √5), ln(4 + √17), π} finds no relation with coefficients up to 10¹⁰.
- **A5 (the verdict).** For area the completions were π and the logarithm (CPL). For length a finite polygon already needs
  roots, except where its sides lie along rational directions of the circle (A1), and the limits are of three kinds: the
  turn's (π, A1), the scale's (a logarithm, A2) and the elliptic (A3, A4), which is neither. So "the part that is
  neither" is not two numbers but a family, and length reaches further into it than area.
  - *Killed* if A1 needs a root, if A2's relation is not found, or if a relation is found for A3 or A4 (then the ellipse's
    or hyperbola's rim would be π-type or logarithmic after all, within the basis).

A1 and A2's relation are classical identities, so a kill there would be my code. What can fail is A3 and A4: a relation
inside the stated basis would mean the third kind is not needed for these two curves.

## Runs

### Run 1 (1 December; `runs/arc/arc.py`, output `runs/arc/arc-run1.txt`)

A1 not killed. A2, A3, A4 and so A5 killed, by my code and my set-up.

- **A1 not killed.** The circle's tangent polygon is rational at every n, the same rational from tangent subtraction and
  from the vertices' distances, with no root and no call; 2π exceeded by 1.72 at 4 sides down to 3.5·10⁻⁴ at 256,
  fourfold a doubling.
- **A2 killed by my code.** The relation came out as predicted, L = √5 + ½·ln(2 + √5), and the shortfall fell exactly
  fourfold a doubling. But the tally counted 2n − 1 calls a run: mpmath's own `math` calls while adding the roots' values
  inside the tallied section (the same fault as WOS runs 1–2). The roots are counted correctly; their evaluation is a
  check, not part of the construction. Also wrong in the letter: more chords than the middle one have rational length,
  where 1 + (x₁ + x₂)² is a square (x₁ + x₂ = ±3/4 gives 5/4), so 6 roots at n = 8, not 7.
- **A3, A4 killed by my set-up.** PSLQ found "relations" with coefficients near 10⁷ for both. Checked at 200 digits
  afterwards they leave residuals of 3.7·10⁻⁶⁰ and 1.3·10⁻⁶⁰, where a true relation would leave about 10⁻¹⁹⁵: spurious.
  Ten numbers at 80 digits admit chance relations near 10⁸, so my bound of 10¹⁰ was beyond what the precision supports.
  The polygons behaved as predicted: the ellipse's above P = 9.68844822 by 2.31 at 4 sides down to 6.7·10⁻⁴ at 256, the
  hyperbola's chords below Λ = 1.13209039 by 1.4·10⁻² down to 2.6·10⁻⁷, both fourfold a doubling. Two chords of the
  hyperbola happened to be rational (n = 4, 32).

## Run 2: predictions (committed before the run)

The same claims, the two faults repaired.

- The constructions keep each side as its squared length, a fraction, and count it as a root when that is not a square;
  the values are summed outside the tallied section. Every tally zero.
- PSLQ at 300 digits with coefficients up to 10¹² (ten numbers then admit chance relations only near 10³⁰). Any relation
  found is checked at 600 digits; a relation is real only if it holds there to 10⁻⁵⁸⁰.
- **A1′–A4′** as A1–A4 with those changes; A2′ predicts the relation [2, 0, −2, −1] again and no count of rational
  chords. **A5′** as A5: killed if A1′ needs a root, if A2′'s relation is not found, or if a real relation is found for
  A3′ or A4′.

### Run 2 (1 December; `runs/arc/arc2.py`, output `runs/arc/arc-run2.txt`)

Nothing killed. Every construction's tally is zero; the roots are counted and evaluated outside.

- **A1′ not killed.** The circle's tangent polygon is rational at every n, with no root. Its sides are twice the tangent
  of a rational half-gap, composed by tangent subtraction, so not even the read's one root √(1 + s²) is needed.
- **A2′ not killed.** The parabola's chords need about one root each (2, 4, 6, 14, 32, … at n = 2, 4, 8, 16, 32: a few
  chords come out rational), the shortfall falls fourfold a doubling, and PSLQ at 300 digits finds
  2L − 2√5 − ln(2 + √5) = 0.
- **A3′ not killed.** The ellipse's tangent polygon needs a root for every side off the axes (252 of 256 at n = 64); its
  perimeter exceeds P = 9.68844822 fourfold less a doubling; PSLQ at 300 digits finds no relation of P with 1, π, π², √3,
  π√3, ln 2, ln 3, ln(2 + √3) and √3·ln(2 + √3) with coefficients up to 10¹².
- **A4′ not killed.** The hyperbola's chords likewise (a root each, but for two rational ones); PSLQ finds no relation of
  Λ = 1.13209039 with 1, √2, √5, √17, ln 2, ln(1 + √2), ln(1 + √5), ln(4 + √17) and π up to 10¹².
- **A5′ not killed.** For area the completions were the turn's and the scale's (CPL). For length:
  - a polygon already needs roots, unless its sides lie along rational directions of the circle, where tangent
    subtraction gives each side as a fraction;
  - the limits are of three kinds: the turn's (π, the circle), the scale's (a logarithm with a root, the parabola) and a
    third, the elliptic (the ellipse and the hyperbola), with no relation to the other two within the bases searched.

The absence of a relation is bounded (the bases and the 10¹² norm at 300 digits), not proved. That these perimeters are
not elementary is classical (Liouville; their transcendence, Schneider 1937); the run reproduces it inside a read–write
construction and does not prove it. Post hoc: the ellipse's polygon at 4 sides is the bounding rectangle, all four sides
along the axes, so no root. A reading, Claude's. Since R1364 it is in *Reads and Writes* §9.
