# CBU run 4: the next read reads the last write

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom, of R1647: "so {0,1} is
read than written, but the next read will read the last write.", then "yes" to recording it and planning CBU4). Runs 1
to 3 are in `plans/cbu-plan.md`, `plans/cbu2-plan.md` and `plans/cbu3-plan.md`, and their kills stay as recorded there.
Nothing above the "Runs" line is edited after a run.*

## The question

R1647 says the pair {0, 1} is the same in the read and the write, and only its use changes:
- **read:** its ends bound the relation space between two parties, empty and full relative to each other;
- **write:** the record keeps one end, and the old corner becomes the other end of the next read.

It also says that only under the Cauchy is the next read's geometry the same as before. Runs 1 to 3 checked that as a
property of the law: k = 2, uniqueness, the corner's turn. This run asks it as a property of the *cycle*:
- **Does the next read depend on the last write?** Under the Cauchy it should not: each bit is fair given every bit
  before it. Under each rival the last write should bias the next read, by an amount that can be worked out exactly.
- **Do measured slopes behave as the Cauchy's cycle or as a rival's?** And how much of BIT's small deficit is unfair
  bits, and how much is bits leaning on each other?
- **Does the stage stay the same when the play's fill is uneven?** A split of two totals, read on the same stage.
- **Does the cycle exist with three values in place of two?** One rational map per slot, carrying each slot onto the
  whole.

## Known beforehand

- **Runs 1 to 3** (the plans' Runs sections; runs §17–19).
- **BIT run 1's slots.** On LIGO (2,080,768 slopes) and KiDS (597,661), equal Cauchy slots within 3·10⁻⁵ to 2.6·10⁻⁴
  bits of log₂ K at K = 2 to 64. With the tie named (CBU run 2) the table-free reader matched them exactly.
- **An identity, exact.** For the m bits of an address, the deficit log₂ K − H(b₁…b_m) equals Σ_j (1 − H(b_j)) plus
  the total correlation Σ_j H(b_j) − H(b₁…b_m). The first part is the bits' unfairness one by one, the second their
  leaning on each other. Both are nonnegative. This is a textbook identity: the chain rule for entropy.
- **The rivals' second bit, worked by hand before this plan.** On s > 0 the second bit, given the first is 0, is 1
  exactly when s ≥ √2 − 1 (the corner of the near half); given the first is 1, exactly when s ≥ √2 + 1. So:

  | Law | P(b₂ = 1 given b₁ = 0) | P(b₂ = 1 given b₁ = 1) |
  | --- | --- | --- |
  | Cauchy | ½ | ½ |
  | Bayes–Laplace | √2 − 1 = 0.41421 | 2 − √2 = 0.58579 |
  | posit's Pareto | 2 − √2 = 0.58579 | √2 − 1 = 0.41421 |
  | Jeffreys | 0.27189 | 0.72811 |

  Each rival keeps the exchange, so its bits are fair one by one (P(b₂ = 1) = ½). They are not independent: under each
  rival the last write leans the next read. Bayes–Laplace and Pareto lean by the same amount in opposite directions, as
  the corner's turn (CBU run 3) predicts.
- **The triple-angle map.** On s ≥ 0, three Cauchy slots have edges tan(π/6) = 1/√3 and tan(π/3) = √3. They are
  irrational, but s² < 1/3 and s² < 3 decide the slot with rational arithmetic. The map
  T₃(s) = (3s − s³)/(1 − 3s²) (with −1/T₃ on the middle slot) carries each slot onto the whole half-line, and
  w(T₃(s)) = ±w(s)³ in the Cayley variable, checked by hand. With three slots the corner is inside the middle slot, not
  on an edge, so there is no tie at s = 1.
- **Draw's labs (R342):** nothing on bit dependence under a map, splits of totals, or a three-slot reader. Searched for
  "ternary", "triple", "tan(3" in `reportbase/draw/labs/*.js`; the hits on "triple" are about triples of readers.

## Part J: the cycle's bits on data

BIT run 1's slopes, read by run 2's tie-named table-free reader to m = 6 (K = 64). From the counts:
- **J1 (the identity).** At each m from 1 to 6, the deficit equals per-bit unfairness plus total correlation, to
  10⁻¹² bits.
- **J2 (the next read against the last write).** P(b₂ = 1 given b₁) on both data sets within 0.003 of ½, against the
  rivals' 0.086 (Bayes–Laplace, Pareto) and 0.228 (Jeffreys). The sampling error is about 0.0005 on LIGO and 0.0009 on
  KiDS.
- **J3 (deeper).** Every conditional P(b_{j+1} = 1 given b₁…b_j), for j = 1 to 5 and every prefix holding at least
  10⁴ samples, within 0.01 of ½.
- **J4 (the split of the deficit).** At m = 6 the total correlation is at most the whole deficit (2.6·10⁻⁴ bits on
  KiDS, 3.1·10⁻⁵ on LIGO), and so is the unfairness. Scored: which part is the larger, on each data set.

J re-reads BIT's counts. Equal slots at K = 2^m and fair, independent bits are the same fact. What it adds is the
cycle's form of that fact, set against each rival's exact lean.

## Part R: the rivals' lean, deeper, exactly

For each rival f on s > 0, the lean at depth j is λ_j(f) = Σ P(p)·|P(b_{j+1} = 1 given p) − ½|, summed over the 2^j
prefixes p of length j. It is computed in mpmath at 30 digits from the closed-form distribution functions at the slot
edges tan(kπ/2^(j+2)), which are the writer's referee, named.
- **R1.** At j = 1, the table above to 10⁻²⁰.
- **R2 (the lean fades as the reads repeat).** λ_j falls with j, since L^j f tends to the Cauchy (runs 2–3).
  Predicted, by least squares of log₂ λ_j on j over j = 2 to 8: slopes −2 ± 0.4 for Bayes–Laplace and Pareto, and
  −½ ± 0.2 for Jeffreys. These are the moment rates of CBU run 2, carried to the lean. Scored.
- **R3.** λ_j(BL) = λ_j(PA) at every j, to 10⁻²⁰: the corner's turn carries one onto the other.

## Part P: a split of two totals on the same stage

Two independent Poisson counts n₁, n₂ with equal means λ = 10, 100, 1000, read as s = n₁/n₂ (n₂ > 0), with the tie
named (n₁ = n₂ goes up). Exact by summation. This is a play whose fill is uneven: the ratio piles up at the corner.
- **P1.** P(b₁ = 0) = (1 − P(n₁ = n₂))/(2(1 − e^(−λ))), exactly: n₁ < n₂ already implies n₂ > 0. The tie's whole weight
  goes up.
- **P2.** P(b₂ = 1 given b₁ = 0) rises toward 1 with λ: above 0.9 at λ = 100, above 0.99 at λ = 1000. Values pile
  just below the corner, inside the near half's far quarter.
- **P3.** The deficit at K = 64 is above 1 bit at λ = 100.

The stage is the same as on the slopes. Only the fill differs, and the bits show it. P is scored, not a kill.

## Part K: three values a cycle

The ternary reader on s ≥ 0, with no table, no root and no call:
- slot 0 if 3s² < 1, slot 2 if s² ≥ 3, slot 1 otherwise (the edges are not floats, so no exact ties);
- s ↦ T₃(s) on slots 0 and 2, s ↦ −1/T₃(s) on slot 1, carrying each onto [0, ∞);
- the index in base 3, read to depth m.

Predictions:
- **K1 (the identities).** w(T₃(s)) = w(s)³ and w(−1/T₃(s)) = −w(s)³, symbolically. The transfer operator of the
  three-branch map keeps the half-Cauchy on s > 0 exactly (SymPy, as run 1's Part A).
- **K2 (on data).** On LIGO and KiDS at K = 3, 9, 27, 81, every index equals the 50-digit reference
  ⌊K·(2/π)·arctan s⌋, apart from any slope within 10⁻¹⁴ (relative) of an edge, each reported. Predicted none. 0
  transcendental calls and 0 square roots.
- **K3.** Each data set's deficit at K = 81 is within the band BIT's slots had (at most 4·10⁻⁴ bits on KiDS and 10⁻⁴ on
  LIGO, the sampling bias at K = 81 being about 10⁻⁴ and 3·10⁻⁵). Scored.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KC4J** | J1 fails, or J2 off ½ by more than 0.003 on either data set | the data's cycle is not the Cauchy's at depth 2; look at BIT again |
| **KC4R** | R1 or R3 fails | the rivals' lean was worked wrongly, or the corner's turn does not carry it |
| **KC4K** | K1 fails, or any K2 index off the reference other than a reported near-edge slope, or any call or root | three values a cycle is not rational, or the reader is wrong |

J3, J4, R2, P1–P3 and K3 are scored and reported. A failure among them kills its own prediction, not the plan.

## What it would and would not show

If KC4J and KC4R hold:
- on measured slopes, the next read does not lean on the last write, as R1647 says of the Cauchy's cycle. Each rival
  would lean by an exact amount (0.086 to 0.228 at depth 2), which the data rule out by tens of standard errors.

If KC4K holds:
- the cycle exists with three values, one rational map per slot, with no table and no root. Its pair is the same
  {0, 1} at the read's two ends, and the record is one of three.

P would show:
- the stage unchanged where the play's fill is uneven: same corner, same edges, bits far from fair.

It would not show:
- anything J does not already hold in BIT's counts (J is their re-reading in the cycle's form);
- anything new about the Cauchy, the triple-angle formula or the chain rule for entropy (classical pieces);
- anything about nature (TCK).

## Runs

### Run 1 (14 December 2026; Tom: "run cbu4"; `python3 runs/cbu4/cbu4.py`, output `runs/cbu4/run1.txt`): KC4J, KC4R and KC4K not killed; J3 killed on one KiDS prefix by the corner's ties; R2 killed for Bayes–Laplace and Pareto, the lean halving a depth, not quartering

- **J1: held.** At every m from 1 to 6, on both data sets, the deficit equals the unfairness plus the total correlation,
  within 3·10⁻¹⁶.
- **J2: held.** P(b₂ = 1 given b₁):
  - LIGO: 0.49800 and 0.50115 (standard error 0.00049).
  - KiDS: 0.50106 and 0.49992 (0.00092).

  All within 0.003 of ½, against the rivals' leans of 0.086 and 0.228.
- **KC4J: not killed.** On measured slopes the next read does not lean on the last write.
- **J3: killed, on one KiDS prefix.**
  - LIGO's worst of 62 prefixes: 0.0055, at 00000 (n = 65,341). Held.
  - KiDS's worst: 0.0232, at 10000 (n = 19,480), against 0.01.
  - A diagnostic after the verdict (`runs/cbu4/diag1.py`, changing nothing): all 553 of KiDS's slopes exactly 1.0 lie
    in that prefix. The named tie sends them to b₁ = 1 and then every later bit 0. Without them, 0.0092 (n = 18,927,
    standard error 0.0036).
  - The kill is the corner's tie again: a property of KiDS's float32 values, not of the cycle.
- **J4: held, and the split is scored.** At m = 6 most of each deficit is the bits leaning on each other, not unfair
  bits:

  | Data | Deficit | Unfairness | Total correlation |
  | --- | --- | --- | --- |
  | LIGO | 3.05·10⁻⁵ | 3.5·10⁻⁶ | 2.71·10⁻⁵ |
  | KiDS | 2.58·10⁻⁴ | 9.6·10⁻⁶ | 2.49·10⁻⁴ |

  The marginals are fair to 10⁻⁵ and what departs is in the joint cells, as BIT's slot counts already held.
- **R1: held.** The table to 2·10⁻³¹: Bayes–Laplace √2 − 1 and 2 − √2, Pareto the reverse, Jeffreys 0.27189 and
  0.72811. The Cauchy's lean is 0 to 2·10⁻²⁹ through j = 10.
- **R3: held.** λ_j(BL) = λ_j(PA) to 7·10⁻³¹ at every j from 1 to 10.
- **KC4R: not killed.**
- **R2: killed for Bayes–Laplace and Pareto.** The slope of log₂ λ_j over j = 2 to 8 was −0.992, against −2 ± 0.4:
  the lean halves a depth (0.0858, 0.0471, 0.0243, …, 1.9·10⁻⁴ at j = 10). Jeffreys: −0.463, held.
  - The plan carried the moment rates of the *pushed* law L^j f over to the lean. The lean is a sum of absolute
    imbalances, prefix by prefix. Each prefix's conditional law differs from the Cauchy's at first order in the cell's
    width, by the density's slope in the share chart, so the lean falls as the width, 2^(−j).
  - The pushed law averages the prefixes, and their imbalances cancel in its moments, which fall faster.
  - So the next read's lean on the last write fades as 2^(−j) under a smooth rival. The cancellation that makes L^j f
    tend to the Cauchy fast is not in any single cycle.
- **P1: held,** exactly (to 10⁻¹²) at λ = 10, 100, 1000. P(n₁ = n₂) = 0.0898, 0.0282, 0.0089.
- **P2: held.** P(b₂ = 1 given b₁ = 0) = 0.923 at λ = 10, and 1.000000 at 100 and 1000.
- **P3: held.** The deficit at K = 64 is 0.93, 2.43 and 4.02 bits at λ = 10, 100, 1000. The stage is unchanged and
  the play's uneven fill shows in the bits.
- **K1: held.**
  - w(T₃) = w³ and w(−1/T₃) = −w³, symbolically, with T₃′ = 3(1 + s²)²/(3s² − 1)².
  - The whole-line transfer keeps C(0, 1) exactly (RootSum).
  - The half-line three-branch transfer keeps 2/(π(1 + s²)) at six points, to 10⁻⁵¹.
- **K2: held.** On LIGO and KiDS at K = 3, 9, 27, 81, every index equals the 50-digit reference. No slope lay within
  10⁻¹⁴ of an edge. 0 transcendental calls, 0 square roots.
- **K3: held.** Deficits at K = 81: LIGO 3.97·10⁻⁵, KiDS 2.78·10⁻⁴.
- **KC4K: not killed.** Three values a cycle, one rational map per slot, no table, no root, no call.
