# CBU run 2: uniqueness checked, the corner's tie named, the ceiling's saturation, the prior art opened

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "plan cbu 2"). Run 1 is
in `plans/cbu-plan.md`, and its kills stay as recorded there. This run is a new one with its own predictions, not an
edit of run 1's. Nothing above the "Runs" line is edited after a run.*

## The question

Run 1 left four things open:

- **Uniqueness was cited, not checked.** The script checked the Cauchy family and three rivals. Uniqueness among every
  absolutely continuous law rested on Letac 1977 and Aaronson 1978.
- **The corner's tie.** C5 was killed on KiDS by the 553 slopes exactly 1. The reader sends them up. BIT's count and the
  50-digit reference send them down. No convention had been named before the run.
- **The ceiling's last clause.** C6 predicted at least 90% of indices wrong by m = 55, and 24.7% were. The share ran
  about 2^(m − 57), so the saturation lies past where run 1 read.
- **Part D.** None of the prior art was opened.

Run 2 takes each in turn:
- uniqueness as an exact, angle-free check;
- the tie as a named convention;
- the ceiling read past saturation;
- the sources opened.

Run 1's C4 ordering (k = 2 no slower than k = 5, start by start) is not carried forward. It was a coarse threshold, and
nothing in the theory orders it start by start.

## Known beforehand

- **Run 1's results** (the plan's Runs section, and runs §17).
- **CHS run 2's C6′:** a float64 orbit parts from the exact one at step 52 to 59.
- **The doubling in the Cayley variable.** w(s) = (1 + is)/(1 − is) takes the line onto the unit circle, home to 1 and
  the horizon to −1. The doubling squares it: w(T₂(s)) = w(s)², and w(B₂(s)) = −w(s)². Both were checked symbolically
  before this plan (SymPy, a one-line check) and are classical: the double-angle formula written as a Möbius
  conjugacy.
- **The Poisson formula:** ∫ h dC(0, γ) = h(iγ) for h bounded and holomorphic in the upper half-plane. w^n has its only
  pole at s = −i, so the n-th moment of C(0, γ) is ((1 − γ)/(1 + γ))^n, which is 0 for every n ≥ 1 at γ = 1.
- **Draw's labs (R342):** nothing on the Cayley variable or on moments under a map (searched for "Cayley", "moment",
  "Fourier" in `reportbase/draw/labs/*.js`, as for run 1).

## Part E: uniqueness, checked in rational functions

**The argument, π-free and angle-free.** Write a law's moments as m_n(f) = ∫ w(s)^n f(s) ds, n ≥ 1, with |w| = 1 on
the line.
1. The transfer operator moves moments by the squaring: m_n(L_{T₂} f) = m_{2n}(f).
2. An invariant law therefore has m_n = m_{2n} = m_{4n} = …, which tends to 0 (Riemann–Lebesgue on the circle,
   through the Cayley variable).
3. So every m_n is 0.
4. The only law on the circle with all moments zero is the even one, which pulls back to C(0, 1).

The argument needs no A2: T₂ alone admits one absolutely continuous invariant law. A2's work is to pick k = 2 among the
T_k, which run 1 checked. The only analysis is Riemann–Lebesgue, which is the writer's: it is a limit.

A2-symmetric laws have every odd moment zero: s ↦ −s conjugates w, and s ↦ 1/s sends w to −w̄, so m_n = (−1)^n m_n. The
checks below therefore use even moments, m₂ above all.

- **E1 (the identity, exact).**
  - w(T₂(s)) = w(s)² and w(B₂(s)) = −w(s)², symbolically.
  - m_n(L_{T₂} f) = m_{2n}(f), shown symbolically through the change of variable: ∫ w(T₂(s))^n f(s) ds = ∫ w^{2n} f.
  - m_n(L_{T₂} f) = m_{2n}(f) checked numerically on the five starts below at n = 2, 4, 6, to 10⁻³⁰. The left side is
    computed by applying the two-preimage transfer operator, the right side directly.
- **E2 (moments decay, on five absolutely continuous starts).** The starts:
  - two analytic A2-symmetric mixtures, ½C(0, 2) + ½C(0, ½) and ⅓C(0, 3) + ⅓C(0, 1) + ⅓C(0, ⅓);
  - Bayes–Laplace, posit/Pareto and Jeffreys, from run 1.

  Predictions:
  - **(a) The mixtures.** m_n is exact by the Poisson formula: q = (1 − γ)/(1 + γ) for each part, and
    m_n(L^j f) = Σ c_i q_i^(2^j n). It is checked against the numerical moments of L^j f to 10⁻²⁵ for j = 0 to 3,
    n = 2, 4. Its decay is doubly exponential: m₂ is 1/9 and 1/6 at j = 0, and |m₂(L^j f)| < 10⁻³⁰ by j = 6.
  - **(b) The rivals.** |m_{2^(j+1)}(f)| = |m₂(L^j f)| falls as 2^(−a·j). For Bayes–Laplace and posit/Pareto, a = 2 (a
    derivative jump, at home and at the corner). For Jeffreys, a = ½ (its |s|^(−1/2) singularities at home and at the
    horizon). The slope of log₂|m₂(L^j f)| against j, by least squares over j = 4 to 12, is within ±0.35 of a.
  - **(c) No start with a nonzero moment is fixed.** For each of the five, m₂ ≠ 0 at j = 0 (|m₂| > 10⁻³).
- **E3 (the reach of the claim).** With E1–E2 holding, uniqueness among all absolutely continuous laws is checked as an
  identity plus Riemann–Lebesgue, not only cited. A paper may then say "checked" for the identity and name
  Riemann–Lebesgue as the one limit taken.

The moments of the rivals at n up to 2¹³ are computed by quadrature in the turn's share chart, where w^n is e^(2inθ), and
split at each singularity. That is the writer's route for the number, named as such. The identity itself is rational.

## Part C′: the corner's tie, named

- **The convention, named before the run:** slots are half-open, [e_j, e_{j+1}), counted from home, so a value on an
  edge goes up. The reader already does this: s = 1 gives bit 1.
  - Among the edges tan(jπ/2K), only j = K/2, the corner, is a float exactly, since the others are irrational. So the
    only possible exact ties are s = 1.0.
  - The reference sends s = 1.0 to slot K/2 exactly, rather than through ⌊K·(2/π)·arctan 1⌋ at 50 digits, which rounded
    low in run 1.
  - BIT's laid edges (B5) are counted with numpy's searchsorted(side = "left") on the edges, which also sends an equal
    value up.
- **C5′.** On LIGO and KiDS at K = 2 to 64:
  - every index equals the tie-named reference, with no band;
  - the slot counts equal B5's laid-edge counts under the named convention, exactly;
  - the Cauchy deficits agree to 10⁻¹² bits;
  - 0 transcendental calls and 0 square roots, as before.

  If a slope other than 1.0 lands within 10⁻¹² of an edge, it is reported. Run 1 found none.

## Part C6′: the ceiling, read past saturation

10⁵ fresh C(0, 1) draws on s > 0, seed 20261221 (run 1 used 20261220), read to m = 62. The reference is the exact
binning at 50 digits, with the tie at 1 named as above.

From run 1, the share wrong by depth m is p(m) ≈ 1 − exp(−c·2^m), with c·2⁵⁵ ≈ 0.28. Predictions:
- the first wrong index between m = 35 and 43;
- the share's growth, by geometric mean of per-bit ratios over shares 10⁻³ to 0.3, between 1.8 and 2.2;
- the share at m = 55 between 0.15 and 0.40;
- the first m with a share of at least 0.9 between 57 and 60;
- the share at m = 62 at least 0.99.

## Part D: the prior art, opened

Each source is opened, and what it states is recorded. These predictions are about the literature, written from the
specification and from memory, and are to be confirmed or refuted on reading:

- **D1. Letac 1977**, *Proc. AMS* 67(2), 277–286. It characterizes the functions that carry Cauchy laws to Cauchy laws,
  and T_k (k > 0) falls under it. Expected: stated, or immediate.
- **D2. Aaronson 1978**, *Ann. IHP B* 14(3), 233–253, with Adler and Weiss 1973. Expected:
  - an inner function of the upper half-plane with an interior fixed point is exact, with the harmonic measure at that
    point its unique invariant law;
  - with the Denjoy–Wolff point on the boundary and derivative below 1 there, it is dissipative;
  - Boole's map is conservative and ergodic, with an infinite measure.
- **D3. Lindstrom 2019**, CoNGA '19 (OSTI 1526855), with Gustafson 2017. Expected: recursive bisection coding of the
  reals, the posit as a case. Open: whether it notes that reciprocal closure holds in general only when an endpoint is 0
  or ∞, as the specification reported. Not assumed.
- **D4. The assembly.** A search for the axioms A1–A3 + A4c as a one-bit interface on ℝP¹ singling out the Cauchy against
  Bayes–Laplace, Jeffreys and the posit, and for the doubling used as a table-free slot reader. Search terms:
  "Cauchy" with "bisection", "Boole map", "binary expansion", "posit", "quantizer", "arctangent-free". Expected: the
  pieces found, the assembly not. Recorded as searched, with the queries, and claimed only as far as they reach.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KC2A** | E1 fails (an identity not exact, or the transfer's moments off m_{2n} beyond 10⁻³⁰), or E2(a) fails, or any start's m₂(L^j f) fails to fall below 10⁻³ by j = 24 | uniqueness stays cited only; the Cayley route is wrong somewhere |
| **KC2C** | C5′ fails: any index off the tie-named reference, any count off B5's under the named convention, or a deficit off by more than 10⁻¹² | the tie was not the whole of run 1's kill; look again at the reader |

E2(b)'s rates, C6′ and D1–D4 are scored and reported. A failure among them kills its own prediction, not the plan.

## What it would and would not show

If KC2A holds:
- uniqueness of the absolutely continuous invariant law of the doubling is checked by a rational identity and one limit,
  with no angle, and A2's role is narrowed to picking k = 2.

If KC2C holds:
- run 1's kill was the tie, and the table-free reader reproduces BIT exactly once the convention is named.

It would not show:
- that A4c is the right axiom;
- anything new about the Cauchy (the double-angle formula, Boole and Letac);
- anything about nature (TCK).

D4 bounds the "assembly ours".

## Runs

(none yet)
