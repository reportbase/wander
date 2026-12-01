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
