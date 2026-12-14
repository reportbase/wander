# CBU run 6: the number system's shape, and what the read cannot do without a root

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "plan cbu6"). Runs 1
to 5 are in `plans/cbu-plan.md` to `plans/cbu5-plan.md`, and their kills stay as recorded there; KC5I stays killed, and
Part I′ below is its fix, a new run with its own prediction. Nothing above the "Runs" line is edited after a run.*

## The question

CBU run 5 found that on the Cauchy the slope is a number system: eight cycles read a byte, tangent addition adds mod 1
with carries, w ↦ ±wᵏ multiplies by a whole number, all exact under every law, and the Cauchy is the one law the
arithmetic leaves unchanged (R1649). This run asks what shape that number system has, in the read's own terms, and where
it stops:
- **Its structure.** Which slope is zero, which is the inverse of which, which slopes have finite order, and which of
  those are rational?
- **Its limits.** Does it halve, divide, or multiply two of its numbers, without a root or a transcendental call?
- **Its invariance, again.** Run 5's symbolic step (I1's wrap branch) is redone with the derivative kept factored; and
  is the Cauchy kept by every multiplication w ↦ ±wᵏ, not only k = 2 and 3?
- **Its depth in a float.** How fast do the digits of a long chain of tangent additions go wrong in float64?

## Known beforehand

- **Runs 1 to 5** (the plans' Runs; runs §17–21), and the scratch reasoning behind this plan, written here before any
  script:
  - On s ≥ 0 with the share φ = (2/π)arctan s (the writer's referee), φ(1/s) = 1 − φ(s), so the exchange s ↔ 1/s is the
    additive inverse mod 1, and a ⊕ 1/a = 0 (run 5's rule sends ab = 1 to 0). Home, s = 0, is zero. The corner, s = 1,
    is the element of order 2 (1 ⊕ 1 = 0). The horizon, φ = 1, is zero again: in the arithmetic the pair's two ends
    (R1648) meet, which a record keeps apart.
  - The elements of order dividing K are the slot edges tan(jπ/2K), j = 0 … K − 1: the K slots are the cyclic group
    Z/K, and a slot index is its element.
  - Halving: y = 2s/(1 − s²) gives s = (√(1 + y²) − 1)/y on the near branch and (√(1 + y²) + 1)/y on the far one; a
    root, and a choice between two branches, which is a write (one bit).
- **Classical pieces, named:** Niven's theorem (1956): tan(rπ) for rational r is rational only at 0 and ±1, so on the
  half-line the only rational slopes of finite order are home and the corner (R1619 already uses Niven for the angle);
  a continuous map of the circle to itself has an integer degree (Brouwer, Hopf), so x ↦ λx mod 1 is continuous only
  for integer λ, and no continuous map, rational or not, multiplies the circle by a non-integer; Haar measure kept by
  every w ↦ wᵏ.
- **Draw's labs (R342):** nothing on torsion slopes, halving, or chains of tangent additions; searched "torsion",
  "half-angle", "halv", "chain" in `reportbase/draw/labs/*.js`; "chain" hits are domino and leaf chains.

## Part S: the structure, exactly

In `fractions.Fraction` and SymPy:
- **S1 (the group's identities).** For 10⁴ random rational pairs and triples (seed 20261215): a ⊕ 0 = a; a ⊕ 1/a = 0;
  a ⊕ b = b ⊕ a; (a ⊕ b) ⊕ c = a ⊕ (b ⊕ c), each exact in fractions, with run 5's wrap and the rule ab = 1 ↦ 0.
- **S2 (the corner).** 1 ⊕ 1 = 0, and 1 ⊕ a = the corner's turn (a + 1)/(1 − a) (wrapped), run 3's map, exactly.
- **S3 (torsion).** For K = 1 to 32, the K edges tan(jπ/2K) form a group under ⊕ (closure checked at 50 digits, every
  sum within 10⁻⁴⁵ of an edge), and K ⊗ e = 0 for each, by repeated ⊕ at 50 digits.
- **S4 (Niven, on the half-line).** For every edge tan(jπ/2K) with K ≤ 32, SymPy's minimal polynomial has degree 1
  only at j/2K = 0 and 1/4 (home and the corner). This reproduces a classical theorem; it is not a test of it beyond
  K = 32.

## Part Q: what the read cannot do without a root

- **Q1 (halving needs a root).** 1 + y² is not a square in Q(y) (SymPy: `sqrt(1 + y**2)` does not simplify to a
  rational function; the discriminant of (1 − s²)y − 2s in s is 4(1 + y²), squarefree in Q[y]). So no rational map h
  has h ⊕ h = identity on any interval: halving costs a square root and a choice of branch.
- **Q2 (division by k).** w ↦ wᵏ has k inverse branches, s ↦ tan((θ + jπ)/k) in the writer's chart; on slopes each is
  algebraic of degree k over Q(y), not rational (SymPy: the polynomial in s of the k-fold map minus y is irreducible
  over Q(y) for k = 2, 3, 4, 5). So dividing by k costs a root of degree k and a k-way choice, log₂ k bits of write.
- **Q3 (no product of two numbers).** Stated from the classical degree theorem, not computed: no continuous map, and so
  no rational map, gives φ(a)·φ(b) mod 1, since for fixed b with φ(b) not an integer it would be x ↦ λx mod 1 with λ not
  an integer. Shown numerically only as an illustration: the map a ↦ (the slope whose share is 0.5·φ(a)) jumps at the
  horizon (its value at s → ∞ and at s = 0 differ), checked at 50 digits.

So the read's arithmetic, without a root, is the group Z-module: add, subtract (the exchange), multiply by whole
numbers. Halving, division and products cost roots or are impossible.

## Part I′: the invariance, again (the fix for KC5I's letter)

- **I1′.** The half-Cauchy 2/(π(1 + s²)) pushed by s ↦ s ⊕ c, both branches, with ds/dy kept in factored form
  ((1 + c²)/(1 + cy)² and (1 + c²)/(c − y)², both positive), simplifies to 0 difference symbolically.
- **I3.** For k = 2, 3, 4, 5, the whole-line transfer operator of the k-fold map (the slope form of w ↦ wᵏ, from the
  Chebyshev-like recurrence of tangent addition) keeps C(0, 1) exactly (SymPy RootSum over the k preimages, as run 4's
  K1 for k = 3).

## Part F: the depth of a chain of additions in float64

A chain t_n = t_{n−1} ⊕ x_n of n tangent additions of half-Cauchy floats (seed 20261215, 10⁴ chains), against the exact
share Σφ(x_i) mod 1 at 50 digits from the same float inputs; δ_n the share error of the float chain.
- **F1.** E|δ_n| grows as √n: least squares slope of log₂ E|δ_n| on log₂ n, n = 10 to 10⁴, 0.5 ± 0.1. Each addition's
  share error is bounded by a few units of 2⁻⁵³ (the share's derivative (2/π)/(1 + t²) cancels the growth of t near the
  horizon), and the roundings are independent. Scored.
- **F2.** E|δ_n|/(2⁻⁵³·√n) between 0.05 and 1 at every n. Scored.
- **F3.** The depth, the m at which 10⁻⁴ of chains have a wrong m-th digit, falls by about ½·log₂ n from the reader's
  38–41 bits: within ±2 bits of 40 − ½·log₂ n at n = 10², 10³, 10⁴. Scored.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KC6S** | any S1 or S2 identity fails in fractions, S3 fails, or S4 finds a rational edge other than home and the corner | the structure is not the circle group as stated |
| **KC6Q** | Q1 or Q2 finds a rational inverse branch | halving or division is rational after all; R1649's limits are wrong |
| **KC6I** | I1′ fails, or I3 fails for any k | the Cauchy is not kept by the arithmetic as stated |

F1 to F3 are scored. Q3 is quoted, not tested.

## What it would and would not show

If KC6S, KC6Q and KC6I hold:
- the read's number system is the circle group with integer multiples: home is zero, the exchange is negation, the
  corner is the one rational element of order 2, the K slots are its subgroup Z/K, and the only rational slopes of
  finite order are home and the corner (Niven);
- what it cannot do without a root: halve or divide (a root of degree k and a k-way choice, a write of log₂ k bits) or
  multiply two of its numbers (impossible by any continuous map);
- the Cauchy kept by every multiplication k = 2 to 5 and by every addition, symbolically.

F would give the depth of the arithmetic in a float, as run 3 gave the reader's.

It would not show:
- anything new as mathematics (the circle group, Niven, the degree theorem, Haar);
- that the weight is derived (R1649's restatement stands as a premise);
- anything about nature (TCK).

## Runs

### Run 1 (14 December 2026; Tom: "run cbu6"; `python3 runs/cbu6/cbu6.py`, output `runs/cbu6/run1.txt`): KC6S, KC6Q and KC6I not killed; F3 killed, the chains reading 2 to 5 bits deeper than predicted

The first launch stopped with a SymPy error at S4, after S1 to S3 had printed (the symbols x, s, y were not declared
real, so `im()` stayed symbolic); they were declared real and the whole script was run again from the start. No
prediction or tolerance was touched, and S1 to S3 printed the same.

- **S1: held.** 10⁴ random rational triples in fractions: a ⊕ 0 = a, a ⊕ 1/a = 0, commutativity and associativity, 0
  failures. The exchange is the minus sign; home is zero.
- **S2: held.** 1 ⊕ 1 = 0; 1 ⊕ a is the corner's turn (a + 1)/(1 − a), wrapped, on 10⁴ rationals.
- **S3: held.** For K = 1 to 32 the K edges tan(jπ/2K) are closed under ⊕ at 50 digits, and K ⊗ e = 0 for each: the K
  slots are the cyclic group Z/K.
- **S4: held.** For K = 1 to 32 the only rational edges are 0 at every K and 1 at every even K: home and the corner
  (Niven, reproduced to K = 32).
- **KC6S: not killed.**
- **Q1: held.** The discriminant of the doubling in s is 4(1 + y²), squarefree over Q: halving needs √(1 + y²).
- **Q2: held.** Im((1 + is)ᵏ) − y·Re((1 + is)ᵏ) is irreducible over Q for k = 2, 3, 4, 5, of degree k in s: no rational
  inverse branch; dividing by k needs a root of degree k and a k-way choice.
- **Q3 (illustration).** The halving branch is 5·10⁻³¹ at a = 10⁻³⁰ and 1.0 at a = 10³⁰: it jumps by 1 where home and
  the horizon meet.
- **KC6Q: not killed.**
- **I1′: held.** With ds/dy kept factored, both branches of the push equal the half-Cauchy symbolically. KC5I stays
  killed as recorded; this is its fix.
- **I3: held.** The whole-line transfer of tan(k·arctan s) keeps C(0, 1) exactly for k = 2, 3, 4, 5 (RootSum).
- **KC6I: not killed.**
- **F1: held.** E|δ_n| grows as n^0.506 over n = 10 to 10⁴.
- **F2: held.** E|δ_n|/(2⁻⁵³·√n) is 0.147 to 0.158 at every n: each addition's share error a sixth of a unit, the
  roundings independent.
- **F3: killed.** The first wrong digit in 1 chain of 10⁴ came at m = 41, 37, 38 for n = 10², 10³, 10⁴, against
  36.7, 35.0, 33.4 ± 2. Two causes, read from the printed numbers, no diagnostic run:
  - the prediction took the constant from the reader's depth (40 bits at n = 1); the measured per-step constant, 0.156,
    puts the depth about 2.7 bits deeper (the share wrong at m is about 2^m·E|δ|, which is 10⁻⁴ at m ≈ 39 for n = 10²
    and 35.7 for n = 10⁴);
  - a depth set by one chain in 10⁴ is a single event and noisy by 1 to 2 bits (it is 40, 43, 41, 40 for n = 10, 30,
    100, 300, not monotone).
  The median first wrong digit, a steadier statistic, fell from 54 to 49 over n = 10 to 10⁴, 5 bits against
  ½·log₂ 1000 = 5.0.

What it shows: the read's number system, without a root, is the circle group with whole-number multiples (home zero,
the exchange negation, the corner the one rational element of order 2, the K slots Z/K, Niven's rational edges only home
and the corner); halving and division by k cost a root of degree k and a k-way choice, a write of log₂ k bits, and a
product of two numbers is beyond any continuous map; every addition and every multiplication k = 2 to 5 keeps the
Cauchy, symbolically; and a chain of n float64 additions loses half a bit per doubling of n, about a sixth of a unit a
step, so 10⁴ additions still leave 37 or more bits right in every chain and 49 in the median.
