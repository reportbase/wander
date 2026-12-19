# THP: Thomas's ½ by the two routes

*Plan, predictions and kills written 18 December 2026, before any script (Claude; Tom, asked "Shall I plan the boost run
that reproduces Thomas's ½?": "yes"). The code was checked free first (no `plans/thp-plan.md`, no `runs/thp/`, no THP in
SPN). Nothing below has been computed by a script; every predicted value is an identity or a series stated before the
run, and the run checks it.*

## Why this run, under R1696

R1696 runs only tests that put a stream, the cycle or the two vantages' routes through the read's machinery and measure
what is held, kept, lost or paid. This is a route comparison (the audit's group D, `plans/stage-audit.md`): one known
number, Thomas's factor ½, reached by the single vantage's route (pairs composed in fractions, no root, no angle) and by
the double vantage's (rapidities, tanh, angles summed), with what each needs and keeps measured, and the composition run
as a cycle of writes (each step's leftover kept, the next laid on it).

The play is the boost. By R1692 a boost's anchored pair (an event's time and place, energy and momentum) is not a relation
space; the run uses the read's machinery on a play that is not one, and says nothing about relation space itself. It is a
reproduction (R1598), not a new result.

## Known beforehand (not counted as tests)

- TWG runs 1 to 3 (`plans/twg-plan.md`, 8 Nov 2026): the Thomas–Wigner turn fitted from star directions,
  tan(Ω/2) = ab·sin φ/(1 + ab·cos φ) with a = tanh(ζ₁/2), b = tanh(ζ₂/2); Ω the hyperbolic triangle's area; the small
  loops of boosts and turns (ε² sin φ, opposite axes; c_B = 1/3 + cos φ/4).
- CRV run 2 (`plans/crv-plan.md`): the boost's doubled points (β = 2m/(1 + m²), √(1 − β²) rational) and its corner pair.
- Möbius addition and its gyration, gyr[u, v] = (1 + u v̄)/(1 + ū v) on the disk (Ungar, *Analytic Hyperbolic Geometry*,
  2005, and earlier papers): P1 below is that identity read as a pair. Thomas (1926, *Nature* 117, 514; 1927, *Phil. Mag.*
  3, 1): the precession (γ − 1) per unit turn of the velocity, ½ (v/c)² at small speed, which halves the spin–orbit term and
  brings hydrogen's fine structure into line with g = 2.
- Draw's labs were searched for prior work (CLAUDE.md): none composes boosts.

## The route

A velocity is a half-slope in the disk, z = a + ib with |z| < 1 (|z| = tanh(ζ/2)); its speed β = 2|z|/(1 + |z|²) and
γ = (1 + |z|²)/(1 − |z|²), both rational at rational z: the doubled points. A boost by p acts on the disk as
z ↦ (z + p)/(1 + p̄z), held projectively as the matrix [[1, p], [p̄, 1]] (the root that normalizes it is dropped: a pair is
read by its ratio). Two boosts compose:

[[1, q], [q̄, 1]]·[[1, p], [p̄, 1]] = [[α, p + q], [conj(p + q), ᾱ]], α = 1 + q p̄,

a turn times a boost: the leftover turn is the pair α (its slope Im α / Re α is tan(Ω/2), Ω = 2 arg α). In fractions,
from rational p, q: no root, no angle, no π. The double vantage's route takes speeds to rapidities (atanh), adds or
composes them with tanh, and gets Ω from an arctangent; a run of steps sums angles.

**Thomas's step.** The velocity a (real, 0 < a < 1) is turned by a rational turn of slope t, the turn's pair
(1 + it)², to a' = a(1 + it)²/(1 + t²). The boost from frame a to frame a' composed with the boost back, T_{a'}∘T_{−a},
leaves α = 1 − a²(1 + it)²/(1 + t²). Worked out by hand before the run:

tan(Ω/2) / t = (1 − γ) / (1 + γt²) exactly, γ = (1 + a²)/(1 − a²),

so the ratio of the leftover's slope to the velocity turn's slope is 1 − γ at t → 0 and is a rational function of t at
every finite step. The angle ratio Ω/δ (δ = 2 arctan t) reaches 1 − γ only in the limit:
Ω/δ = (1 − γ)(1 − γ(1 + γ)t²/3 + O(t⁴)) (from arctan x = x − x³/3 + …). And γ − 1 = γ²β²/(γ + 1), so
(γ − 1)/β² = γ²/(γ + 1) = (1 + a²)²/(2(1 − a²)) = ½ + 3a²/2 + O(a⁴): the ½ at small speed.

A whole orbit's precession, 2π(γ − 1), is a total with π: rational turns never close a circle except by quarter turns
(Niven), so a closed orbit is declared, not composed (R1607, R1639). The single vantage states the rate as a slope ratio;
the per-orbit number is the double vantage's completion, named so.

## Predictions

- **P1. The leftover is the pair.** For 500 random Gaussian-rational p, q in the disk (numerators and denominators up to
  50, `random.Random(7)`), the product's (1,1) entry is α = 1 + q p̄ exactly in fractions, and Im α / Re α equals the
  double vantage's route (|p|, |q| to rapidities by atanh, φ by atan2, TWG's formula, mpmath at 60 digits) to 10⁻⁵⁰. The
  evidence block (fractions only) checks its own text for sqrt, atan, tanh, exp, log, pi, math, float, as CRV run 2's did.
- **P2. Thomas's step is exact in slopes.** tan(Ω/2)/t = (1 − γ)/(1 + γt²) exactly in fractions for a ∈ {1/10, …, 9/10}
  and t ∈ {1/2, 1/3, 1/10, 1/100, 1/1000}, and the same with the velocity at any rational direction (a times a Pythagorean
  pair (1 + iu)²/(1 + u²), u ∈ {1/2, 2/3, 3}): the step's leftover does not depend on the velocity's direction.
- **P3. The ½.** (γ − 1)/β² = γ²/(γ + 1) = (1 + a²)²/(2(1 − a²)) exactly at every a of P2; sympy gives its limit at
  a → 0 as ½ and its series ½ + 3a²/2 + O(a⁴).
- **P4. The angle route reaches it only in the limit.** With mpmath at 60 digits, ((Ω/δ)/(1 − γ) − 1)/t² is within
  10⁻⁶ of −γ(1 + γ)/3 at t = 10⁻⁴, for the nine a of P2.
- **P5. The cycle: what is kept and what is paid.** At a = 1/2, t = 1/100, N = 1000 steps, each step's leftover kept and
  the next laid on it, three ways:
  (a) fraction pairs (the frame's pair the product of the steps' α): the pair, scaled to length 1 by mpmath at 60 digits
  for the comparison only, equals (cos, sin)(NΩ₁/2) (Ω₁ the one step's angle) to 10⁻⁵⁰ at N = 250, 500 and 1000 (the
  pair keeps the turns past a quarter turn, which a slope would not: CRV run 4's diagnosis);
  (b) float64 pairs (multiplied and rescaled, no call) and (c) float64 angles (one atan per step, summed): each one's
  error in Ω_N against the 60-digit value lies between 10⁻¹⁶ and 10⁻¹¹ rad at N = 1000 (reported, not ranked);
  the price: the fraction pair's size in bits (numerator and denominator after reduction by their gcd) grows linearly,
  bits(1000)/1000 within 5% of bits(500)/500.
- **P6. The calls.** Counted, not banded: the single vantage's route uses no root and no transcendental call in P1, P2
  and P5(a), (b); the double vantage's uses two atanh and one atan2 a composition in P1 and N atan in P5(c).

## Kills

- P1, P2 or P3: any identity not exact, or the evidence block naming a banned word.
- P4: any of the nine outside 10⁻⁶ of −γ(1 + γ)/3.
- P5: (a) any mismatch beyond 10⁻⁵⁰; (b), (c) either error outside 10⁻¹⁶ to 10⁻¹¹ rad at N = 1000 (an error of exactly 0 is
  outside); the bit growth outside 5%.

## What it would show

If nothing is killed: Thomas's ½ is reached by the single vantage's route as an exact rational function of the step,
(1 − γ)/(1 + γt²), with no root, angle or π; the double vantage's angle route reaches the same 1 − γ only as the step
shrinks, and sums its angles with a call a step. The cycle keeps the leftover exactly as a pair, at a price paid in bits
that grows with every step; the floats keep a bounded size and lose a little each step. The per-orbit 2π(γ − 1) is a total
the single vantage does not compose: π enters there, declared. A reproduction of Thomas (1926) and of Ungar's gyration by
the read's machinery, on a play (the boost) that is not a relation space; no new number is expected.

## Runs

### Run 1 (19 Dec 2026, Tom: "yes"), `runs/thp/thp.py`, output `runs/thp/run1.txt`; killed: P4

- P1 held: the evidence block names no root, π or transcendental call; the product's diagonal is (1 + q p̄, its conjugate)
  exactly in 500/500; the pair's slope meets TWG's formula by the angle route (2 atanh, 2 tanh, 2 atan2, 2 roots a
  composition) to 4.6·10⁻⁵⁹.
- P2 held: tan(Ω/2)/t = (1 − γ)/(1 + γt²) exactly in 180/180 (9 speeds, 5 steps, 4 directions); at a = 1/2, t = 1/100 the
  leftover pair is 30005/40004 − (50/10001)i, slope/t = −4000/6001.
- P3 held: (γ − 1)/β² = γ²/(γ + 1) = (1 + a²)²/(2(1 − a²)) exactly at 9/9; limit ½, series ½ + 3a²/2.
- **P4 killed** on its band: ((Ω/δ)/(1 − γ) − 1)/t² at t = 10⁻⁴ lies within 6·10⁻⁹ of −γ(1 + γ)/3 at a = 1/10 and
  2.9·10⁻⁸ at 1/2, but 1.07·10⁻⁶ at 4/5 and 1.83·10⁻⁵ at 9/10, past 10⁻⁶. The band was fixed in absolute terms and did not
  allow the next term's growth with γ.
- P5 held: the frame's cycle (each step a pure boost in the frame's own terms, w = Λ⁻¹(v_next)) keeps the pair α^N
  exactly at N = 250, 500, 1000, meeting (cos, sin)(NΩ₁/2) to 7·10⁻⁶¹, |v| = 1/2 kept exactly; the pair costs 12.55 bits a
  step (3,138, 6,276, 12,551 bits; ratio 0.9999), 11 s in fractions. Float pairs, no call: error 1.6·10⁻¹⁴ rad in
  Ω₁₀₀₀ = −13.33; float angles (2,000 cos, 2,000 sin, 1,000 atan2): 9.8·10⁻¹⁵.
- P6: counted as above.

Diagnosis, written after the run (`runs/thp/thp-diag.py`, `run1-diag.txt`): at every speed the gap falls by 100.0 from
t = 10⁻⁴ to 10⁻⁵, so the coefficient −γ(1 + γ)/3 is right and the gap is the t⁴ term, its size growing with γ (gap/t² 0.61
at a = 1/10, 107 at 4/5, 1,829 at 9/10). The kill stands; a fix would be a new run with a band scaled to that term.

Reading: Thomas's ½ is reproduced by the single vantage's route as an exact rational function of the step, with no root,
angle or π; the angle route reaches the same 1 − γ only as the step shrinks. The cycle keeps the leftover exactly as a
pair, paying 12.55 bits a step without bound; floats keep a fixed size and lose about 10⁻¹⁷ rad a step, the pairs with no
call, the angles with five calls a step. A reproduction (Thomas 1926, Ungar's gyration), on the boost, a play that is not a
relation space.

## Run 2 plan: P4 with a band scaled to the next term (written 19 December 2026, before any script)

Tom, asked "Shall I plan THP run 2 with a band scaled to the next term?": "yes". Run 1's P4 stays killed; this is a new run
with its own predictions.

**Worked out before the run.** With R = (1 − γ)/(1 + γt²) (P2, exact), Ω/2 = arctan(Rt) and δ/2 = arctan t, sympy's series
(taken before this script, from the two arctangents' series) gives

(Ω/δ)/(1 − γ) = 1 + c₂t² + c₄t⁴ + c₆t⁶ + O(t⁸),
c₂ = −γ(γ + 1)/3, c₄ = γ(γ + 1)(9γ² + 4)/45, c₆ = −γ(γ + 1)(135γ⁴ + 72γ² + 44)/945.

Known beforehand, not counted: run 1's diagnosis measured the t⁴ term at the nine speeds a = 1/10 … 9/10 (gap/t² = 0.612 …
1,828.95), which c₄ matches (at a = 9/10, c₄ = 1,828.9); c₄ was derived after those numbers were seen. So the new tests
are at speeds and steps not used before, and c₆ is new.

**Predictions** (mpmath at 80 digits; a ∈ {1/20, 1/4, 3/4, 19/20, 99/100}, with γ up to 99.5; t ∈ {10⁻⁴, 10⁻⁵}):
- **Q1.** P4 again with the band scaled: |((Ω/δ)/(1 − γ) − 1)/t² − c₂| ≤ 2|c₄|t² at every a and t (10 cases).
- **Q2.** The t⁴ term at fresh speeds: |(((Ω/δ)/(1 − γ) − 1)/t² − c₂)/t² − c₄| ≤ 2|c₆|t² at every a and t.
- **Q3.** The t⁶ term, new: at t = 10⁻⁵, the estimate ((((Ω/δ)/(1 − γ) − 1)/t² − c₂)/t² − c₄)/t² lies within 10⁻³ of c₆
  relative, at all five speeds.
- **Q4.** The slope route needs none of this: tan(Ω/2)/t = (1 − γ)/(1 + γt²) exactly in fractions at the five speeds and
  t ∈ {1/10⁴, 1/10⁵} (P2's identity at fresh inputs); its expansion in t² is the geometric series (1 − γ)·Σ(−γt²)ᵏ, every
  coefficient a polynomial in γ with integer coefficients, where the angle route's carry the arctangents' 1/3, 1/5, ….

**Kills.** Any case of Q1, Q2 or Q3 outside its band; any Q4 case not exact.

**What it would show.** Q1 to Q3 holding: run 1's kill was the band's, and the angle route's departure from the slope route's
exact ratio is the arctangents' series, its terms growing as γ^(k+1)·t^(2k) at high speed. That is the price the angle route
pays to state Thomas's rate at a finite step, against the slope route's single rational function. A reproduction; nothing
new expected.

### Run 2 (19 Dec 2026, Tom: "yes"), `runs/thp/thp2.py`, output `runs/thp/run2.txt`; nothing killed

- Q1 held, 10/10: with the band 2|c₄|t², the gap from c₂ sat at half the band in every case (it is c₄t² itself), from
  5.9·10⁻¹¹ at a = 1/20, t = 10⁻⁵ to 0.198 at a = 99/100, t = 10⁻⁴.
- Q2 held, 10/10: the t⁴ term c₄ at the five fresh speeds, again at half its band (the gap is c₆t²); c₄ runs from 0.586 at
  a = 1/20 to 1.98·10⁷ at a = 99/100.
- Q3 held, 5/5: the t⁶ term c₆, new, within 9.5·10⁻¹¹ (a = 1/20) to 7.7·10⁻⁷ (a = 99/100) relative, from −0.543 to
  −1.40·10¹¹.
- Q4 held: the slope route's identity exact in fractions at the ten fresh inputs.

The angle route here took the leftover's slope from the exact ratio and turned it and the step into angles by two
arctangents; what it carries is the arctangents' series, its k-th term growing as γ^(k+1) at high speed. Run 1's kill was
the band's: with the band scaled to the next term the series holds at every speed tried, to γ ≈ 99.5. The slope route
states Thomas's rate at a finite step as one rational function, (1 − γ)/(1 + γt²), whose expansion is the geometric series
in γt²; the angle route needs every term of the arctangents' series to say the same at a finite step.
