# CBU run 3: the quadrature fixed, the corner's turn, the ceiling's law, against the arctangent reader

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "plan cbu 3"). Runs 1
and 2 are in `plans/cbu-plan.md` and `plans/cbu2-plan.md`, and their kills stay as recorded there. This run is a new one
with its own predictions, not an edit of theirs. Nothing above the "Runs" line is edited after a run.*

## The question

Run 2 left four things open:

- **KC2A was killed by two tolerances, not by the argument.** Every identity was exact, every start's moments fell, and
  the rates were as predicted. E1 missed 10⁻³⁰ on Jeffreys alone (2.2·10⁻²⁴, its |θ|^(−1/2) at the split points), and
  E2(a) missed 10⁻²⁵ on the second mixture at four pieces a period (2·10⁻¹⁸; eight pieces gave 5·10⁻⁴⁸).
- **Pareto's moments were Bayes–Laplace's with the sign of m₂ flipped,** seen in passing. The posit's Pareto looked like
  Bayes–Laplace carried by u = (1 + s)/(1 − s), checked at six rational points, not symbolically.
- **The ceiling's saturation was slower than predicted.** C6′ expected 1 − exp(−c·2^m) and got 98.2% wrong at m = 62,
  against at least 99%. Read from run 2's counts, the share *right* fell by a ratio of 0.74, 0.63, 0.58, 0.56, 0.55,
  0.55, 0.53 a bit from m = 55 to 62: toward ½, a power law in 2^m, not a double exponential.
- **No route was set beside the reader for depth.** R1602 claims a float gain for π-free arithmetic. The table-free
  reader's depth has not been measured against the obvious float64 arctangent reader, the DHV's route.

Run 3 takes each in turn:
- the quadrature, with tolerances set by it;
- the corner's turn, symbolically;
- the ceiling's law, from each step's rounding;
- the two readers' depth, side by side.

## Known beforehand

- **Runs 1 and 2** (the plans' Runs sections, and runs §17–18).
- **The turn by the corner is tangent addition with slope 1.** u = (s + 1)/(1 − s) is the turn by the corner's slope:
  in the Cayley variable w ↦ iw. A turn by two corners is s ↦ −1/s, which every A2-symmetric law keeps.
- **The doubling and the turn.** In the Cayley variable the doubling squares w, so it carries a turn by the corner to a
  turn by two corners: w ↦ iw becomes w² ↦ −w². So m_n of a law turned by the corner is iⁿ times m_n of the law, and for
  even n its size is unchanged. That was worked by hand, before this plan.
- **The writer's chart for the ceiling.** In the share φ = (2/π)·arctan s ∈ [0, 1) on s ≥ 0, the reader's two branches
  are exactly φ ↦ 2φ mod 1, and bit j is the j-th binary digit of φ. That is the writer's route (an arctangent), used
  only as the referee, named.
- **Draw's labs (R342):** nothing on float rounding in a map, shadowing or a corner turn of a law. Searched for "ulp",
  "roundoff", "shadow", "Pareto", "Bayes" in `reportbase/draw/labs/*.js`; the two hits on "ulp" are inside encoded data.

## Part E′: the quadrature, with tolerances set by it

The same five starts and the same identities as run 2's E1 and E2(a). Only the numerics change:
- mpmath at 50 digits;
- every piece adjacent to a singularity of Jeffreys (θ = 0, ±π/4, ±π/2 for L g; 0, ±π/2 for g) taken with θ = a + t² (or
  b − t²), so the integrand is bounded;
- eight pieces a period for every moment;
- mpmath's own error estimate (`error=True`) recorded for each integral.

Predictions:
- **E1′.** m_n(L g) against m_{2n}(g) at n = 2, 4, 6, on all five starts: every |difference| below 10⁻⁴⁰, and below
  ten times the sum of the two estimates.
- **E2(a)′.** Both mixtures' numeric moments of L^j g against the Poisson formula, j = 0 to 3, n = 2, 4: every
  |difference| below 10⁻⁴⁰.

## Part F: the corner's turn, symbolically

With f_BL(s) = 1/(2(1 + |s|)²) and f_PA(s) = ¼ on |s| ≤ 1, 1/(4s²) beyond, on the whole line, and the turn
u = (s + 1)/(1 − s), each a piecewise rational function checked in SymPy piece by piece:
- **F1.** Bayes–Laplace turned by the corner is Pareto, and Pareto turned is Bayes–Laplace, exactly.
- **F2.** The Cauchy C(0, 1) turned is itself. Jeffreys turned is none of the four (Cauchy, Bayes–Laplace, Pareto,
  Jeffreys): it differs from each at s = 2.
- **F3.** m_n(f turned) = iⁿ·m_n(f), shown symbolically through w(u(s)) = i·w(s); with F1 it gives m_n(PA) = iⁿ·m_n(BL),
  run 2's sign flip at n = 2.

So, of the three rivals, two are one law in two places, a turn by the corner apart. The Cauchy is the one of the four
the turn keeps.

## Part G: the ceiling's law, from each step's rounding

10⁵ fresh C(0, 1) draws on s > 0, seed 20261222 (run 2 used 20261221), read by the same float64 reader to m = 70. The
reference is run 2's tie-named binning, at 50 digits (166 bits).

**The decomposition, exact.** Let s̃₀ = s (a float, exact) and s̃_i the float reader's value after step i. Define the
local error δ_i = φ(s̃_i) − (2φ(s̃_{i−1}) mod 1), taken in (−½, ½], each at 50 digits. Then the float reader's state is
φ(s̃_j) = 2^j·Φ_j mod 1, with Φ_j = φ₀ + Σ_{i ≤ j} 2^(−i)·δ_i, and its bit j + 1 is the (j + 1)-th binary digit of Φ_j.
Since 2^(−i)·δ_i shrinks with i, the float's index is set by Δ = Σ 2^(−i)·δ_i, nearly all of it from the first steps:
**the ceiling is the first steps' rounding, carried, not an error grown over m steps.** Under the turn's weight the fine
digits of φ₀ are even, so the share wrong at depth m should be p(m) = E[min(1, 2^m·|Δ|)]: about 2^m·E|Δ| while small,
and a share right of about f_Δ(0)·2^(−m) in the tail, halving each bit, where f_Δ(0) is the density of Δ at 0, which is
positive since Δ is a continuous sum through 0.

Predictions:
- **G1 (the decomposition).** For every sample and every m ≤ 70, the float reader's index equals the one read from the
  Φ_j digits. An identity, so with no band.
- **G2 (the local errors).** Every |δ_i| below 1.3·2^(−53) (four roundings of relative size 2^(−53) at most, times
  (2/π)·s/(1 + s²) ≤ 1/π). The mean |δ_i| over all samples and steps between 0.03 and 0.3 of 2^(−53).
- **G3 (the first steps set it).** Δ₁₀ = Σ_{i ≤ 10} 2^(−i)·δ_i predicts each sample's first wrong depth (the first m
  with ⌊2^m(φ₀ + Δ₁₀)⌋ ≠ ⌊2^m·φ₀⌋) exactly for at least 99% of the samples that go wrong by m = 70.
- **G4 (the curve).** The mean over samples of min(1, 2^m·|Δ|), with Δ summed to i = 70, matches the observed share at
  every m from 40 to 70, within 0.01 absolute, and within 15% where the share is at least 10⁻³.
- **G5 (the tail).** The share right halves each bit: its per-bit ratio lies in [0.40, 0.62] at each m from 59 to 66,
  and 2^m times it is constant within ±25% over m = 60 to 66.

## Part H: against the arctangent reader

The DHV's obvious route on the same draws: index = ⌊np.arctan(s)·(2/π)·2^m⌋ in float64, one transcendental call a
sample, the tie at 1 named as before (s = 1.0 to slot 2^(m−1)). Its error is one rounding of φ, relative to φ, not
carried. The table-free reader's error is the first steps' rounding scaled by (2/π)·s/(1 + s²) ≤ 1/π, on an input that
is exact. Predictions:
- **H1.** The arctangent reader's first wrong index (any of 10⁵) at m between 36 and 45.
- **H2.** Its head constant, p(m)/2^m averaged over m where 10⁻³ ≤ p ≤ 0.1, is 2 to 12 times the table-free
  reader's.
- **H3.** The table-free reader's half-wrong depth (the first m with p ≥ ½) is 1 to 3.5 bits deeper than the
  arctangent reader's.
- **H4.** Calls: the table-free reader 0 transcendental calls and 0 square roots, the arctangent reader 10⁵.

## Part D′: Letac, verbatim

Letac 1977 (*Proc. AMS* 67(2), 277–286) is opened if any route reaches it (ams.org, JSTOR, a mirror), and its theorem
recorded verbatim. Expected: stated as run 2 had it second-hand from Aaronson 1978. If no route opens it, it stays
second-hand, recorded as such.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KC3A** | E1′ or E2(a)′ off by more than 10⁻⁴⁰ on any start, n or j | the quadrature, not the tolerance, was run 2's trouble; look again at the route |
| **KC3F** | F1 or F3 fails symbolically | the sign flip was not the turn; Pareto and Bayes–Laplace are two laws |
| **KC3G** | G1 fails for any sample at any m, or G3 below 95% | the ceiling is not the first steps' rounding carried |

G2, G4, G5, H1–H4 and D′ are scored and reported. A failure among them kills its own prediction, not the plan.

## What it would and would not show

If KC3A holds:
- run 2's KC2A kill was its tolerances, and the uniqueness identity's numerical check stands at 10⁻⁴⁰.

If KC3F holds:
- the posit's Pareto and Bayes–Laplace are one law a turn by the corner apart, and the Cauchy is the one the turn keeps.
  The comparison of rivals in runs 1 and 2 had three laws, not four.

If KC3G holds, with G4 and G5:
- the table-free reader's depth is set by its first steps' rounding, carried exactly by the doubling, and the share
  right falls as 2^(−m), not as a double exponential. That is a reading of float error with the writer's chart as
  referee, not a claim about nature.

If H2 and H3 hold:
- on float64, the π-free reader reads deeper than the obvious arctangent reader by the margin measured. That is R1602's
  float gain at a measured size.

It would not show:
- anything against a careful arctangent (compensated arithmetic, a reduced argument for s > 1, or more precision): H is
  the obvious route against the obvious route;
- anything new about the Cauchy, the corner's turn or the doubling (classical pieces);
- anything about nature (TCK).

## Runs

### Run 1 (14 December 2026; Tom: "run cbu3"; `python3 runs/cbu3/cbu3.py`, output `runs/cbu3/run1.txt`): KC3G not killed; KC3A killed again on Jeffreys and by the estimate clause; KC3F killed in the script's letter by SymPy's form of one moment, the identities holding; H1 and H3 killed, the doubling reader deeper than predicted

- **E1′: killed.**
  - Four starts: every |difference| 3·10⁻⁵² to 2.3·10⁻⁵¹, below 10⁻⁴⁰. But mpmath's estimates were 10⁻⁹¹ to
    10⁻⁹⁸, under the 50-digit rounding floor, so the clause "below ten times the estimates" could not hold at 50 digits.
    That clause was a plan error: it named the quadrature's error and left out the working precision's.
  - Jeffreys: 1.9·10⁻²⁶, 8.5·10⁻²⁷, 3.0·10⁻²⁶ at n = 2, 4, 6, as in run 2. mpmath's own estimate at n = 2 was
    2.0·10⁻²⁶, so the quadrature knew it had not converged.
  - Two diagnostics after the verdict, changing nothing, rule out cancellation: L g at 120 working digits
    (`runs/cbu3/diag1.py`) and the arguments a + t² and b − t² formed at 130 digits (`diag2.py`) give the same
    1.94·10⁻²⁶. The cause is open.
- **E2(a)′: held.** Both mixtures within 3·10⁻⁵³ to 1.2·10⁻⁵¹ of the Poisson formula, j = 0 to 3, n = 2, 4. Run 2's
  2·10⁻¹⁸ was its four pieces a period.
- **KC3A: killed,** by Jeffreys and by the estimate clause. Every identity stays exact. The numerical check stands at
  10⁻⁵¹ on four starts and at 10⁻²⁶ on Jeffreys.
- **F1: held.** Bayes–Laplace turned by the corner is Pareto, and Pareto turned is Bayes–Laplace, exactly, on all four
  regions of u.
- **F2: held.** The Cauchy turned is itself. Jeffreys turned is √3/(12π) at u = 2, none of the four there.
- **F3: killed in the script's letter.**
  - The planned identity w(u(s)) = i·w(s) holds symbolically, and with it m_n(f turned) = iⁿ·m_n(f).
  - The script added an exact moment check. m₄(BL) = m₄(PA) = 19/3 − 2π held. m₂(PA) = 3 − π. SymPy left m₂(BL) as
    three Meijer G functions and could not simplify the difference.
  - A diagnostic after the verdict evaluates SymPy's m₂(BL) against π − 3: zero to 160 digits.
  - So m₂(BL) = π − 3 and m₂(PA) = −(π − 3), run 2's ±0.1416. The moments carry π, being totals.
- **KC3F: killed in its letter,** by the script's own added check, and only by its form. Every identity the plan named
  holds.
- **G1: held.** Every sample's bits, at every m ≤ 70, equal the digits of Φ_j: 0 off. The float states stayed finite and
  never reached 0 or exactly 1.0.
- **G2: held.** max |δ_i| = 0.725·2^(−53); mean 0.102·2^(−53).
- **G3: held.** Of 99,991 samples wrong by m = 70, Δ₁₀ gives the first wrong depth exactly for 99.48%.
- **KC3G: not killed.** The ceiling is the first steps' rounding, carried exactly by the doubling.
- **G4: held.** E[min(1, 2^m·|Δ|)] matches the observed share at every m from 40 to 70: 0.24194 against 0.24362 at 55,
  0.98227 against 0.98230 at 62, 0.99991 against 0.99994 at 70. Within 0.01 throughout, and within 15% wherever the share
  is at least 10⁻³.
- **G5: held.** The share right falls by 0.557, 0.547, 0.537, 0.538, 0.540, 0.514, 0.520, 0.465 a bit over m = 59 to 66.
  2^m times it runs from 7.1 to 9.4 (·10¹⁶), within ±25% of its mean. Counts right: 6129 at 60, 492 at 64, 9 at 70.
- **|Δ|.** Mean 0.061·2^(−53), median 0.047·2^(−53). 3.4% lie below 2^(−62), the tail's source.
- **H1: killed.** The arctangent reader's first wrong index came at m = 35, against 36–45. The doubling reader's came at
  39.
- **H2: held.** Head constants 6.68·10⁻¹⁸ (doubling, m = 48–53) and 6.62·10⁻¹⁷ (arctangent, m = 45–50): ratio 9.9,
  about 3.3 bits.
- **H3: killed.** Half-wrong at m = 57 (doubling) and m = 53 (arctangent): 4 bits, against 1 to 3.5. The arctangent
  reader's share jumps at m = 53 (0.306 to 0.558), where its float runs out of digits for φ ≥ ½.
- **H4: held.** 0 transcendental calls and 0 square roots, against 10⁵ arctangent calls.
- **D′: not opened.** A fetch of ams.org, JSTOR and Crossref for Letac 1977 was refused in this session, and no other
  route was tried. Letac stays second-hand, from Aaronson 1978.
