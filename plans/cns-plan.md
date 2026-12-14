# CNS: the Cauchy as a number system for the read–write cycle

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "do what you need to
do to establish the cauchy as a number system that could be used in the read-write cycle.   A full historical search of
cauchy is not needed, just pull out the useful parts."). One probe was made before this plan and is declared below.
Nothing above the "Runs" line is edited after a run.*

## The question

CBU runs 5 to 7 built the pieces: on slopes a byte in eight rational cycles, tangent addition the sum with its carries,
w ↦ ±wᵏ the multiple, the exchange the minus sign, the K slots Z/K, halving and division needing a root and a choice,
a word on the plane (R1649). R1650 says what is ours: the Cauchy explained as part of the read–write cycle, its facts
classical. To call it a number system the cycle can use, three things are still to be shown in one place:

- **S, the type.** The laws a number system needs, held exactly on the read's own representation (slopes on one facing,
  s ≥ 0, with the wrap): a commutative group under tangent addition, whole-number multiples that distribute over it,
  and digits that are a homomorphism with carries. Runs 5 and 6 checked most of this piecewise; here it is stated and
  checked as one type, so this part is a consolidation and a reproduction (the circle group through the Cayley map).
- **R, the cycle runs backwards.** The read's step, the doubling, drops one bit (the digit read); the write keeps it.
  Run 6 found that halving needs √(1 + y²), not a square in Q(y). But on what a read leaves, y = double(a) with a
  rational, 1 + y² is a perfect square: 1 + (2a/(1 − a²))² = ((1 + a²)/(1 − a²))², and 1 + ((a² − 1)/(2a))² =
  ((a² + 1)/(2a))². So given the bit the write recorded, the doubling is undone exactly in fractions, with no irrational
  root: a = (√(1 + y²) − 1)/y on bit 0 (y > 0; a = 0 at y = 0) and a = y + √(1 + y²) on bit 1. Read m bits, keep them,
  and the m writes give back the slope exactly. The number system's digits are exactly what passes between read and
  write, and the cycle loses nothing. As far as found this is not stated in this form; the pieces are classical (the
  tangent half-angle formula, the doubling map's inverse branches).
- **A, why the Cauchy and not another law.** The Gaussian is the attractor of ordinary addition (the central limit
  theorem); the uniform law on the circle is the attractor of addition on the circle (Lévy 1939; Kawada and Itô 1940),
  and through the Cayley map that law is the Cauchy. So tangent addition of any slopes, whatever their law, tends to the
  Cauchy, geometrically, as |c_k|ⁿ, where c_k = E[w^{2k}] are the law's Fourier coefficients on the facing (w =
  (1 + is)/(1 − is), so w² = e^{2πiφ} with φ the share; c_k is rational per sample, no call). The Cauchy is to the read's
  sum what the Gaussian is to the writer's sum, and it is reached faster: geometrically against 1/√n. This moves the
  premise once more (R1649): the Cauchy is the law the read's arithmetic leaves unchanged and the law it drives any
  input to. Tom's "the counterpart to gaussian" (R1650) is this, read in the cycle.

## The useful classical parts

Not a history (Tom: "just pull out the useful parts"); each is what the number system uses.

| Piece | Source | What it gives the number system |
| --- | --- | --- |
| The Cayley map w = (1 + is)/(1 − is) | Cayley 1846 | slopes as points of the circle, rational both ways |
| Tangent addition, the k-fold tangent | classical trigonometry | the sum and the multiple as rational maps |
| Haar measure on the circle | Haar 1933, Weil | the one law sums leave unchanged; through Cayley, the Cauchy |
| Möbius maps carry the Cauchy family into itself | Knight 1976; Letac 1977; McCullagh 1996 | the angle-free side: one complex parameter, no angle |
| The doubling map preserves the Cauchy; uniqueness | Boole 1857 (x − 1/x); Chin, Jung and Markowsky 2019 | fair, independent digits, and only under the Cauchy |
| Sums on the circle tend to the uniform law | Lévy 1939; Kawada and Itô 1940 | the Cauchy as the attractor of the read's sum (A) |
| Discrepancy from Fourier coefficients | Erdős and Turán 1948 | a bound on how far a sum's law is from the Cauchy (A3) |
| Rational edges only at 0 and the corner | Niven 1956 | why slot edges past the corner are not fractions |
| Shift-and-add rotation by tangents 2⁻ᵏ | Volder 1959 (CORDIC) | the engineering precedent: rotation by tangent addition, no angle stored |
| The projective reals with x ↔ 1/x symmetry | Gustafson 2016 (type II unums), Gustafson and Yonemoto 2017 (posits) | a number format on the projective line, the exchange built in |
| Rational trigonometry | Wildberger 2005 | π-free geometry, with no even weight on directions |

Ours (R1650): the assembly into the read–write cycle, the read taking digits out by the doubling, the write keeping
them and choosing branches, and the Cauchy as the stage that makes the digits fair (S), lossless between the two acts
(R) and the law the read's sums tend to (A).

## Keep the case

Every s here is a unit relation's ratio (a slope, v/h), no breadth. In Part A the durations T90 are amounts in seconds,
a writer's; s = T90/(1 s) and s = T90/median(T90) are two choices of the thumb, the second the median (R1631). The
ordinary sum of Part A4 is the writer's sum of amounts; the tangent sum is the read's, of slopes. No conclusion crosses
from one to the other without naming that the slope is the amount over a chosen thumb.

## The probe declared

Before this plan, one probe fetched the GBM T90 column (4,440 finite values to GRB261213999) and computed |c_k| for
s = T90/median, k = 1 to 5: 0.135, 0.039, 0.080, 0.109, 0.118 (1,937 distinct values: T90 is quantized). The
predictions below take c_k from the data at run time and predict the relation |ĉ_k(n)| = |c_k|ⁿ, not a number fitted
to the probe; no probe of the seconds unit, of the sums, of LIGO or KiDS was made.

## Data

- **LIGO and KiDS**, as in BIT run 1 and CBU runs 1 to 6 (`runs/bit/bit.py`'s loaders, its caches): the slopes as exact
  rationals (each float is a dyadic fraction). 2,000 of each, every ⌊N/2000⌋-th, for Part R.
- **Fermi GBM T90** from HEASARC's TAP service (`fermigbrst`, column `t90`), frozen to names up to GRB261213999 as in
  CBU run 7; its sha256 recorded; not committed.

## Part S: the type, exactly

On s ≥ 0 rational: a ⊕ b = (a + b)/(1 − ab), wrapped to −1/q when ab > 1, and 0 when ab = 1; zero 0; neg(a) = 1/a
(neg(0) = 0); k·a the k-fold map (the bit cycle's doubling at k = 2, run 5's triple map at k = 3); digits(a) the m-bit
index by the tie-named bit cycle.
- **S1.** Closure, commutativity, associativity, identity and inverse hold exactly on 10⁴ random triples of rationals
  (numerators and denominators to 10⁶, a seeded generator) and on the corner, 0 and pairs with ab = 1.
- **S2.** k·(a ⊕ b) = k·a ⊕ k·b for k = 2 and 3, and 2·a = a ⊕ a, 3·a = a ⊕ a ⊕ a, exactly, on 10⁴ pairs.
- **S3.** The digits carry: digits₈(a ⊕ b) = digits₈(a) + digits₈(b) + c mod 256 with c ∈ {0, 1}; and the doubling
  is the shift: digits₈(2·a) = digits₉(a) mod 256 (the top bit dropped). Exactly, on 10⁴ pairs.
- **Kill KCNS:** any of S1 to S3 fails on any case.

## Part R: the cycle runs backwards, exactly

- **R1.** SymPy: 1 + double(a)² is the square of (1 + a²)/(1 − a²) on the bit-0 branch and of (a² + 1)/(2a) on the
  bit-1 branch, and undo(double(a), bit(a)) = a symbolically on each branch's domain.
- **R2.** For every slope of the two samples, m = 8: read eight bits (the doubling eight times, the bits kept), then
  write eight times back (undo with the kept bit), in exact fractions. Prediction: every slope comes back exactly, every
  1 + y² met is the square of a rational (checked by integer square roots of numerator and denominator), and the eight
  kept bits equal digits₈ of the slope.
- **R3.** The converse, where a root enters: for rationals y ≥ 0 in general (y = 0, 1, 2, 1/2, 3/4 and 10⁶ random y
  with numerators and denominators to 10³), 1 + y² is the square of a rational exactly when y = double(a) for some
  rational a ≥ 0 (y = 3/4: 1 + 9/16 = 25/16, left by a = 1/3 and by a = 2; y = 1: 1 + 1 = 2, left by no rational).
  Checked by finding a from the formula when the root is rational and doubling it back, and, when it is not, by the
  identity's converse (no rational a can leave y, since 1 + double(a)² is always a square).
- **Kill KCNR:** any slope not recovered exactly, any root irrational on the image, any kept bits differing from
  digits₈, or R3's equivalence failing once.

## Part A: the read's sum tends to the Cauchy, as the writer's tends to the Gaussian

Draws with replacement from the T90 values (a seeded generator, M = 2·10⁵ chains, n = 1 to 8 terms), for each thumb
(seconds and the median): S_n = s₁ ⊕ … ⊕ s_n in float64; the writer's sum T_n = T90₁ + … + T90_n of the same draws.
- **A1.** |ĉ_k(n)|, the mean of w(S_n)^{2k} over the chains (rational per chain), equals |c_k|ⁿ (c_k from all values)
  within 4/√M + 10⁻¹², k = 1 to 4, n = 1 to 8. (The identity in expectation is exact; this checks that the float
  tangent sum keeps the circle's group law over the measured law.)
- **A2.** The Kolmogorov–Smirnov distance of S_n's share to the uniform (the Cauchy on the facing) is at most the
  Erdős–Turán bound 6/(K + 1) + (4/π)Σ_{k≤K}(1/k − 1/(K + 1))|c_k|ⁿ (K chosen to minimise it, c_k from the data) plus
  2/√M, for every n.
- **A3.** The read's sum reaches its attractor and the writer's does not reach its own: at n\*, the first n ≤ 8 with
  max_{k≤64} |c_k|ⁿ < 10⁻³ (from the data at run time, per thumb), KS(S_n\*'s share, uniform) < 0.005, while
  KS(T_n\* standardized, the normal) > 0.03 and the skewness of T_n\* is within 10% of γ₁/√n\*, γ₁ the skewness of
  T90 (measured at run time). If no n ≤ 8 qualifies for a thumb, A3 is killed for it (the law too lumpy to reach the
  stage in eight terms). The read's sum forgets its input law geometrically, the writer's as 1/√n.
- **Kill KCNA:** A1 or A2 fails at any (k, n, thumb), or A3 fails.

## What it would and would not show

It would show the Cauchy as a number system the cycle can carry: a commutative group with whole multiples and carrying
digits (S), whose digits pass from read to write with nothing lost and nothing irrational (R), and whose law is the
one the read's sums tend to (A), as the Gaussian is the writer's. It would not remove the premise: the read's sum tends
to the Cauchy only because the read adds by tangent addition, the even turn's group law; that is still chosen. It is not
new mathematics: S and A reproduce the circle group, Haar and Lévy–Kawada–Itô; R is the tangent half-angle formula read
as the write's inverse. Nothing here tests physics beyond A's use of a measured law as input; the physics is that a
measured, lumpy, heavy-tailed law (T90) is driven to the stage by the read's sum.

## Runs
