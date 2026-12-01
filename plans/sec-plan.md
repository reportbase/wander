# SEC: where the elliptic completion comes from

*1 December 2026. ARC (R1363, R1364) found that length needs a third completion beside the turn's (π) and the scale's (a
logarithm): the elliptic, met on the ellipse's rim and the arc of xy = 1. The two have something in common. The ellipse
is the one-length circle drawn with two lengths (V = cH, c ≠ 1; R533). The hyperbola is the boost's curve, the circle's
rule with the sign turned (PYK's κ = −1). The circle itself, one length turned, needed only π. Claude proposed testing
whether the elliptic appears exactly when a second length (a stretch, or the boost's sign) enters the curve. Tom: "yes".
Predictions committed before any code.*

## Known beforehand

- An ellipse of half-axes 1 and c has perimeter 4·E(1 − c²) (Legendre), for c < 1 not elementary (Liouville) and
  transcendental for algebraic c (Schneider 1937). At c = 1 it is 2π.
- The Gauss–Kummer series: P = π(1 + c)·Σ (binom(½, n))²·hⁿ with h = ((1 − c)/(1 + c))², every coefficient a fraction
  (Gauss 1812, Kummer 1836; Ivory 1796). Its first terms give P ≈ π(1 + c)(1 + h/4 + h²/64 + …), so the departure from
  the arithmetic mean's π(1 + c) is second order in 1 − c.
- The arc of xy = 1 is unchanged by the exchange x ↦ 1/x (reflection in y = x), and the unit hyperbola's arc from its
  vertex is ∫√(cosh 2t) dt, an elliptic integral.
- PSLQ's reach: as ARC run 1 showed, ten numbers at D digits admit chance relations near 10^(D/10); 300 digits with a bound
  of 10¹² is far inside that.

## Predictions

- **S1 (one length: the turn's alone).** c = 1: PSLQ at 300 digits on {P, 1, π} finds P = 2π.
- **S2 (two lengths: the elliptic).** c = 1/2, 1/3, 2/3, 9/10: PSLQ at 300 digits on {P, 1, π, π², s, πs, ln c,
  ln(1 + s), s·ln((1 + s)/c)}, s = √(1 − c²), finds no relation with coefficients up to 10¹² for any of the four.
- **S3 (the second length enters smoothly).** (P(c) − π(1 + c))/(1 − c)² tends to π/8 as c → 1: within 10⁻³ of π/8
  at c = 1 − 10⁻⁶, and the gap shrinking with 1 − c at c = 1 − 10⁻², 10⁻³, 10⁻⁴, 10⁻⁶.
- **S4 (the elliptic is π times a completed count).** At c = 1/2 the Gauss–Kummer partial sums, every term a fraction,
  reach P/(π(1 + c)) with an error falling about as h^N (h = 1/9: roughly a factor 9 a term), never zero at any finite N
  (checked to N = 40).
- **S5 (the boost's sign: the elliptic again, and the exchange kept).**
  - The arc of xy = 1 on [1/2, 1] equals its arc on [1, 2] to 10⁻²⁵⁰.
  - The unit hyperbola's arc from (1, 0) to (5/4, 3/4), a rational point, is related to none of {1, √2, √3, ln 2, ln 3,
    ln(1 + √2), π, π√2} up to 10¹².
- **S6 (the verdict).** The elliptic completion appears where a second length enters (the stretch c, or the boost's
  sign) and never on the one length turned. It is π times a completed series of fractions in h, departing from the
  turn's π(1 + c) at second order.
  - *Killed* if S1 fails, if a real relation (holding at 600 digits) is found for any c in S2 or for the hyperbola in
    S5, or if S3's limit misses π/8.

S1, S3, S4 and S5's exchange are classical, so a kill there would be my code. S2 and S5's relation search are what can
fail within their bases, and S6's location of the elliptic in the second length is the reading under test.

## Runs

### Run 1 (1 December; `runs/sec/sec.py`, output `runs/sec/sec-run1.txt`)

Nothing killed.

- **S1 not killed.** At c = 1, PSLQ finds P = 2π.
- **S2 not killed.** At c = 1/2, 1/3, 2/3, 9/10 (P = 4.84422411, 4.45496441, 5.28847986, 5.97316043) no relation with
  π, π², the root s = √(1 − c²), πs or the logarithms ln c, ln(1 + s), s·ln((1 + s)/c), up to 10¹² at 300 digits.
- **S3 not killed.** (P − π(1 + c))/(1 − c)² is 0.394673, 0.392896, 0.392719, 0.392699 at 1 − c = 10⁻², 10⁻³, 10⁻⁴,
  10⁻⁶, against π/8 = 0.392699, the gap falling tenfold with 1 − c (2.0·10⁻⁷ at the last).
- **S4 not killed.** At c = 1/2 (h = 1/9) the Gauss–Kummer partial sums, each a fraction, miss P/(π(1 + c)) by
  2.0·10⁻⁴, 5.6·10⁻⁶, 2.2·10⁻¹⁵, 9.9·10⁻⁴⁶ at N = 1, 2, 10, 40, never zero; the ratio a term falls toward 1/h = 9
  (9.69 at N = 40).
- **S5 not killed.** The arc of xy = 1 on [1/2, 1] equals its arc on [1, 2] exactly at 320 digits (the exchange). The
  unit hyperbola's arc from (1, 0) to (5/4, 3/4), 0.80050879, has no relation in its basis up to 10¹².
- **S6 not killed.** The elliptic completion appears where a second length enters (the stretch c, or the boost's sign),
  never on the one length turned. It is π(1 + c) times a completed series of fractions in h, departing from the arithmetic
  mean's π(1 + c) at second order, with coefficient π/8.

Classical throughout (Legendre, Gauss–Kummer, Ivory, Liouville, Schneider). What is the reading: placing the elliptic in
the second length (V = cH, a drawing with two lengths, not the read's; R533), with the one length turned needing π alone.
The absence of a relation is bounded by the bases and the 10¹² norm, not proved. A reading, Claude's. Since R1366 it is in *Reads and Writes* §9.
