# CBU: Cauchy–bit uniqueness, and the root-free iterative BIT reader

*Plan, predictions and kills written 14 December 2026, before any script of the test and before any data (Claude, from a
specification Tom handed over in full on 14 December, "ready-to-hand-off", in the format of BTL and OCT). Two of
its predictions are changed here before the run, each with its reason: C4's k = 1 kill and C6's band. The changes are
listed under "Changes to the specification". Nothing above the "Runs" line is edited after a run.*

## The question

Are axioms about a finite capacity K's one-bit interface enough to force the standard Cauchy on the whole relation space
ℝP¹ = ℝ ∪ {∞}, with no circle, angle or π assumed? And does the 1-bit doubling cycle that results reproduce BIT run 1
on LIGO and KiDS with no square root, no transcendental call and no table of edges?

- **What this can establish (construction, checked):**
  - that the axioms A1–A3 + A4c below single out C(0, 1);
  - exact, root-free iterative slot reading on measured data.
- **What it does not establish:** that discrete objects in nature run on this interface. That is the world-is-cycles
  hypothesis (TCK), and nothing here bears on it.

This is a reproduction under R1598 throughout. The pieces are classical (Part D):
- the tangent doubling and Boole's map, and the Cauchy kept by them;
- the uniqueness of an absolutely continuous invariant law for an exact map;
- the ln 2 Lyapunov rate.

What may be unstated is the assembly: the axioms as a bit interface on ℝP¹, the rivals failing them, and BIT run as a
doubling cycle. It is claimed only as far as Part D's search reaches.

## Known beforehand

- **CHS (R833, `plans/chs-plan.md`), runs 1–2.** These already checked, exactly:
  - the turn doubled in three charts: s ↦ 2s/(1 − s²) in the slope; Boole's ½(c − 1/c) in the reciprocal slope, which
    is also Newton's step for c² + 1; the logistic map in the share;
  - each chart's law kept, the Cauchy by ½(c − 1/c), to 10⁻⁶⁰;
  - ln 2 a step in every chart;
  - a fixed fineness K losing one binary digit a step;
  - a p-digit orbit parting from the exact one at step p − 1 to p + 6 (C6′: at p = 53, steps 52 to 59).

  CBU's C1–C2 at k = 2 and C6 rest on these, and C6's band below is set from C6′.
- **BIT run 1 (`plans/bit-plan.md`, R1644).** Its K equal Cauchy slots on s > 0 have edges tan(jπ/2K). B5 laid them
  with no transcendental call, but by half-angle steps, each with a square root. KiDS holds 553 exact ties at s = 1;
  numpy's tan(π/4) is one ulp below 1.

  CBU asks whether the table, and its roots, can go: the read made bit by bit by the doubling itself.
- **The corpus on uniqueness:**
  - *V and H* item 33, "The Cauchy is forced": the only law the reader's moves cannot leave (Knight 1976, Letac 1977);
  - R476: the angle doubling keeps the Cauchy without being Möbius;
  - FCL's literature table: Letac 1977's abstract opened; Boole by way of Adler and Weiss 1973.

  CBU's uniqueness is the invariant law of one map under one symmetry, a narrower statement than Knight's.
- **Draw's labs (R342).** Searched `reportbase/draw/labs/*.js` for doubling, bisection, Boole, Letac and "inner
  function". `cauchy-tests.js` and `sampling-tests.js` hold the Cauchy's sampling and its median. No lab iterates the
  doubling as a reader, or tests a family of maps T_k.

## Axioms under test (on ℝP¹)

- **A1 (finite-K normalizability).** ∫ f(s) ds = 1 over ℝP¹, with f non-degenerate. This is a declared total, the
  π of 1/(π(1 + s²)) named there. The iterative reader in Part C needs no total: its slots' equality is a ratio, as in
  R1644.
- **A2 (bilateral and NOT symmetry).** s ↦ −s and s ↦ 1/s keep f(s) ds. This puts the median of |s| at the corner,
  |s| = 1.
- **A3 (smooth stage).** f is C^∞, finite and strictly positive on all of ℝP¹, including s = 0, ±1, and ∞ in the 1/s
  chart.
- **A4c (rational 1-bit cycle).** A cut at the corner (|s| < 1 against |s| > 1) emits one bit. It carries each side
  onto all of ℝP¹ by one odd, degree-2, surjective rational map T. T sends the corners s = ±1 to the horizon ∞, or to
  home 0, and keeps f(s) ds.

## Part A: exact symbolic checks (SymPy and mpmath, no data)

- **C1 (classification).** Every odd, degree-2 rational map with T(±1) = ∞ is T_k(s) = ks/(1 − s²), k ≠ 0.

  The reason: the denominator vanishes at ±1, so it is c(1 − s²), which is even. Oddness then leaves the numerator an
  odd polynomial of degree ≤ 2, which is ks.

  With T(±1) = 0 instead, the map is B_k(s) = (s − 1/s)/k. For k > 0 each branch of T_k carries (−1, 1) and |s| > 1
  monotonically onto ℝ, so the cut and carry hold for every k > 0. k is fixed only by A2.

  Checked symbolically.
- **C2 (invariance and the k-bifurcation).**
  - **(a) k > 1.** The transfer operator L_{T_k} f(y) = Σ_{T_k(s) = y} f(s)/|T_k′(s)| fixes C(0, γ) exactly when
    γ² = k − 1. Likewise L_{B_k} fixes C(0, 1/√(k − 1)). The interior fixed point is T_k(iγ) = iγ.

    The check is symbolic where SymPy closes the two-root sum. Where it does not, the check is to 10⁻⁴⁰ at 20
    rational y, for k ∈ {3/2, 2, 5/2, 5} and for a grid of γ.
  - **(b) A2 fixes k.** C(0, γ) is kept by s ↦ 1/s only at γ = 1. With (a), A2 forces |k| = 2, giving
    T_2 = 2s/(1 − s²) and B_2 = ½(s − 1/s), and the standard Cauchy.

    Uniqueness among all absolutely continuous laws is a proof, not a check: T_2 is conjugate to the angle doubling,
    which is exact. This is cited from Letac 1977 and Aaronson 1978, the classical pieces of Part D.
  - **(c) k = 1.** With u = −1/s, T_1 = s/(1 − s²) becomes Boole's u ↦ u − 1/u. It keeps du = ds/s², an infinite
    measure, so it fails A1. It does not collapse.
  - **(d) 0 < k < 1.**
    - |T_k′(0)| = k < 1, so home is attracting.
    - T_k(s) = s also at s = ±√(1 − k), where |T_k′| = (2 − k)/k > 1, so those points repel.
    - The only invariant law is δ₀, which fails A1 and A3.
- **C3 (rivals fail, and reciprocal closure on every interval).**
  - **Bayes–Laplace,** 1/(2(1 + |s|)²):
    - it keeps A2;
    - it has a cusp at home, f′(0⁺) = −1 against f′(0⁻) = +1;
    - its doubling is piecewise, 2s/(1 − s) for s < 1 and (s − 1)/2 for s > 1 (on s > 0), not one rational map on ℝP¹.
  - **Jeffreys's arcsine,** 1/(2π√|s|(1 + |s|)):
    - it keeps A2;
    - |s|^(−1/2) is infinite at 0 and ∞;
    - its doubling s ↦ 4s/(1 − s)² is not odd, and sends s < 0 into [−1, 0).
  - **Posit/Pareto** (es = 0): ¼ on |s| ≤ 1 and 1/(4s²) beyond. It keeps A2, is continuous at ±1, and its derivative
    jumps there from 0 to ∓½.
  - **Reciprocal closure.** Both bisections satisfy m(1/b, 1/a) = 1/m(a, b) for every 0 < a < b < ∞, not only when an
    endpoint is 0 or ∞. Checked symbolically, and exactly at 50 rational pairs. The two bisections:
    - the Cauchy's, tan((arctan a + arctan b)/2), the writer's form;
    - the chord's, m(a, b) = (2ab + a + b)/(a + b + 2), the midpoint in the chord h = 1/(1 + s).

## Part B: collapse and mixing (synthetic ensembles)

N = 10⁵ draws from each of three non-Cauchy starts, Uniform[−1, 1], Bayes–Laplace and Posit/Pareto. Each is iterated by
s ↦ T_k(s) for 50 steps, at k ∈ {0.8, 1.0, 2.0, 5.0}, seed 20261219.

Scale is read π-free as the median of |s|, written γ̂: for C(0, γ) it is γ. KS is measured against C(0, γ̂). A state
reaching ±∞ or NaN is counted and dropped, and the count is reported.

- **C4 (the transition across k = 1).**
  - **k = 0.8:** median |s₅₀| < 10⁻², for all three starts.
  - **k = 1.0:** no stable law. γ̂ falls as the infinite measure spreads the mass toward home: Boole's wandering rate,
    √n (Aaronson). Prediction: γ̂₅₀/γ̂₁₀ between 0.3 and 0.75 for all three starts (√(1/5) = 0.45 in the scaling
    limit). KS at n = 50 is reported, not a kill (changed: see below).
  - **k = 2.0 and 5.0:**
    - KS < 0.01 against C(0, 1) and C(0, 2), at γ fixed, not fitted, by n = 20, for all three starts;
    - γ̂₅₀ within 2% of 1 and of 2;
    - k = 2 reaches KS < 0.01 in no more steps than k = 5, start by start. T_2′(i) = 0 is superattracting, while
      |T_5′(2i)| = 0.6.

## Part C: the root-free iterative BIT reader on LIGO and KiDS

BIT run 1's streams, s = |L/H| and s = |e₂/e₁| (`ligo()`, `kids()` in `runs/bit/bit.py`, taken by ast), all s > 0. m
bits a sample, K = 2^m, m = 1 to 6. No table:

```python
idx = 0
for _ in range(m):
    if s < 1.0:
        bit = 0
        s = (2.0 * s) / ((1.0 - s) * (1.0 + s))   # T_2, carrying (0, 1) onto (0, inf), increasing
    else:
        bit = 1
        s = 0.5 * (s - 1.0 / s)                   # -1/T_2 = B_2, carrying [1, inf) onto [0, inf), increasing
    idx = (idx << 1) | bit
```

How it works:
- Both branches keep s > 0 and keep order, so b₁…b_m is the slot index counted from home.
- 1 − s is exact near the corner (Sterbenz).
- Large s halves, rather than overflowing.
- s = 1 goes to the upper slot, as numpy's searchsorted(side="right") put BIT's ties. s = 0 stays in slot 0.

The reference is the writer's binning, ⌊K·(2/π)·arctan s⌋ in mpmath at 50 digits, against which the reader's indices
are compared.

- **C5 (BIT run 1 reproduced).**
  - At K = 2, 4, 8, 16, 32 and 64, on both streams, the reader's index equals the reference for every sample farther
    than 10⁻¹² (relative) from a slot edge. Samples inside the band, the KiDS ties at s = 1 among them, are counted
    and listed.
  - The slot counts equal BIT run 1's counts from its laid edges (B5), apart from samples inside the band. The Cauchy
    deficits log₂ K − H agree with run 1's to 10⁻¹² bits.
  - The reader, instrumented as in BIT (`instrument`), counts 0 transcendental calls, 0 square roots and 0 edge
    lookups. Its arithmetic is m comparisons, and m divisions and m or 2m multiplications.
- **C6 (the precision ceiling, ln 2 a bit).**
  - **Set-up:** 10⁵ synthetic C(0, 1) draws, s > 0, seed 20261220, read to m = 55. The reference is the exact binning
    of each float64 value at 50 digits.
  - **The estimate:** a float64 orbit parts from the exact one at step 52 to 59 (CHS C6′). So a sample's index is wrong
    by depth m with chance about c·2^(m − 53), c of order one, and 10⁵ ≈ 2^16.6 samples put the first wrong index near
    m ≈ 36.
  - **Predictions:**
    - no disagreement through m = 30;
    - the first between m = 31 and 41;
    - the share of samples with a wrong index growing by a factor between 1.5 and 2.5 a bit while it is between 10⁻³
      and 0.3;
    - at least 90% of indices wrong by m = 55.

  Hardware precision caps sequential depth: m = log₂ K ≤ 53, less the log₂ of the sample count.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KCA** | C1 or C2 fails: another member of the family fixed by L_{T_k} besides γ² = k − 1, or the A2-symmetric member not γ = 1 alone, or a rival in C3 fixed by L_{T_2} | the uniqueness under A4c is false; drop it and keep T_2 as an example |
| **KCB** | C4 fails at k = 0.8 or at k = 2 (any start: no collapse, or KS ≥ 0.01 by n = 20, or γ̂₅₀ off by more than 2%) | the bifurcation picture is wrong; re-examine the basins |
| **KCC** | C5 fails: any index off the reference at K ≤ 64 outside the 10⁻¹² band, on either stream, or any root, call or lookup | the root-free iterative BIT reader fails; keep run 1's laid table |

C4 at k = 1 and 5, C3's reciprocal closure and C6 are scored and reported. A failure among them kills its own
prediction, not the plan.

## Part D: prior art to check (R1598, R1619)

Each piece is to be opened, not cited from memory, before any paper says it. Status at this plan: from the
specification; Letac's abstract opened in FCL; the rest not yet opened.

- **G. Letac (1977),** "Which functions preserve Cauchy laws?", *Proc. Amer. Math. Soc.* 67(2), 277–286: the functions
  keeping Cauchy laws, and Lebesgue measure at k = 1.
- **J. Aaronson (1978),** "Ergodic theory for inner functions of the upper half plane", *Ann. Inst. H. Poincaré B*
  14(3), 233–253. With R. Adler and B. Weiss (1973), *Israel J. Math.* 16, 263–278 (Boole's map). Exactness, and the
  unique invariant harmonic (Cauchy) law, for inner functions with an interior fixed point. Dissipation to a boundary
  fixed point when the derivative there is below 1. Boole's wandering rate.
- **P. Lindstrom (2019),** "Universal coding of the reals using bisection", CoNGA '19 (OSTI 1526855). With
  J. Gustafson (2017) on posits: recursive bisection of (−∞, ∞) inducing densities (posits to Pareto). To check: the
  specification's report that it notes reciprocal closure holding in general only with an endpoint 0 or ∞.
- **The assembly to search for as unstated:**
  - A1–A3 + A4c on ℝP¹ isolating the Cauchy as the one smooth, self-similar, reciprocally closed bit-interface law,
    against Bayes–Laplace, Jeffreys and posit/Pareto;
  - BIT run as a root-free iterative doubling.

## Changes to the specification (made before the run)

- **C4 at k = 1.** The specification killed on "best-fit KS stays above 0.05". Under Boole's map the mass in u = −1/s
  spreads flat (Lebesgue, the invariant measure) over a range growing as √n. In s that is a 1/s² tail with a flat core
  near home, the shape of a Cauchy of small scale. So a best-fit Cauchy may match the shape at n = 50 while the law
  never settles. The theory's own signature is the falling scale, γ̂ ∝ n^(−1/2), which is what is predicted. KS is
  reported.
- **C6's band.** The specification put the first disagreement between m = 45 and 52, with none through m = 40.
  CHS C6′ found a single float64 orbit parting from the exact one at step 52 to 59. Over 10⁵ samples the first wrong
  index comes about log₂ 10⁵ ≈ 17 bits earlier. The band is moved to m = 31 to 41, with none through m = 30. "Saturates"
  is made a share: 90% of indices wrong by m = 55.
- **C2(d).** At 0 < k < 1 the failure is A1 as well as A3: the only invariant law is δ₀.
- **The arctan binning.** Named as the reference, the writer's route (DHV), against which the reader's route (SHV) is
  compared. The reader itself holds no angle (R1577).

## What it would and would not show

If KCA and KCC hold:
- the 1-bit doubling is the Cauchy's own cycle, forced by A2 within A4c's family;
- BIT's equal slots are read with the arithmetic of tangent addition alone, no π and no root, a reproduction of BIT run
  1 by another route.

It would not show:
- that A4c is the right axiom, since dropping rationality lets Bayes–Laplace's piecewise doubling in;
- anything new about the Cauchy, whose invariance under these maps is Boole's and Letac's;
- anything about nature (TCK).

C6 shows what a sequential read costs: depth capped by precision, at ln 2 a bit.

## Runs

### Run 1 (14 December 2026; Tom: "run cbu"; `python3 runs/cbu/cbu.py`, output `runs/cbu/run1.txt`): KCA and KCB not killed; KCC killed by C5's deficit clause on KiDS, through the 553 exact ties at s = 1 alone; C4's k = 2 against k = 5 and C6's last clause killed

- **Part A (KCA not killed).** C1: the odd degree-2 maps with poles at ±1 are ks/(1 − s²), with zeros at ±1 (s − 1/s)/k,
  symbolically. C2(a): by RootSum, exact, L_{T_k} fixes C(0, γ) only at γ = √(k − 1) and L_{B_k} only at 1/√(k − 1),
  for k = 3/2, 2, 5/2, 5, γ left free; T_k(i√(k − 1)) = i√(k − 1). C2(b): s ↦ 1/s keeps C(0, γ) only at γ = 1. C2(c):
  −1/T_1(−1/u) = u − 1/u; Boole keeps du, T_1 keeps ds/s², exactly. C2(d): at k = 4/5, T′(0) = 4/5, T′ = 3/2 at ±1/√5.
  C3: each rival keeps A2; the cusp, the piecewise doubling, the infinities, the odd failure and the kink as predicted;
  |L_{T_2} f − f| at y = 1/3 and 3 is 0.061 (Bayes–Laplace), 0.107 (Jeffreys), 0.019 (Pareto), the Cauchy's 3·10⁻⁵².
  The chord's bisection is the midpoint in h and reciprocally closed, symbolically and at 50 rational pairs exactly; the
  Cauchy's to 9·10⁻⁵¹. What was checked is the Cauchy family and the rivals; uniqueness among all densities stays the
  cited proof (exactness), not a check.
- **Part B (KCB not killed).**
  - k = 0.8: median |s₅₀| 5.6·10⁻⁶, 4.2·10⁻⁶, 5.6·10⁻⁶ (Uniform, Bayes–Laplace, Pareto). Held.
  - k = 1: γ̂ at n = 10, 20, 50 about 0.21, 0.15, 0.098; γ̂₅₀/γ̂₁₀ = 0.463, 0.500, 0.467 (band 0.3–0.75, √(1/5) = 0.447).
    Held. KS against C(0, γ̂₅₀) was 0.0016 to 0.0024: a Cauchy of falling scale fits the shape, so the specification's
    "KS stays above 0.05" would have been killed. The change made before the run was the right one.
  - k = 2: KS against C(0, 1) at n = 20 0.0044, 0.0055, 0.0015; γ̂₅₀ 1.01, 1.01, 0.996. Held. k = 5: KS against C(0, 2)
    at n = 20 0.0025, 0.0024, 0.0029; γ̂₅₀ 2.00, 2.02, 2.00. Held.
  - k = 2 no slower than k = 5: killed. First n with KS < 0.01: 3, 3, 3 at k = 2; 6, 2, 5 at k = 5. From the
    Bayes–Laplace start k = 5 got there first: one step of T_5 carries that start near C(0, 2) already. The
    superattracting fixed point does not order a threshold this coarse, start by start.
- **Part C, C5 (KCC killed).**
  - Every index equals the 50-digit reference outside the 10⁻¹² band: 0 of 2,080,768 (LIGO) and 0 of 597,661 (KiDS)
    at each K = 2 to 64. The reader counted 0 transcendental calls and 0 square roots, no table; vectorized equals scalar.
  - LIGO: no sample in the band; counts equal B5's at every K, deficits equal to the printed digit (off 0). Held.
  - KiDS: the band holds exactly the 553 ties at s = 1. The reader sends them to the upper slot. BIT's
    `counts_entropy` (edges searched into the samples, side "right") counts a sample equal to B5's laid edge 1 in the
    lower slot, and the 50-digit reference's ⌊K·(2/π)·arctan 1⌋ rounded low as well. The plan's "as numpy's
    searchsorted(side='right') put BIT's ties" had the convention backwards. Counts differ by the 553 moved (1106 in
    the sum), as allowed, but the deficits differ by 8·10⁻⁸ to 2.8·10⁻⁵ bits against the 10⁻¹² predicted. Killed in its
    letter, by the ties alone. A tie at the corner is a convention, which no reader resolves (R1644).
- **C6: killed in its last clause.** No wrong index through m = 38; the first at m = 39 (band 31–41). Held. The share
  wrong grew 1.89 to 2.04 a bit, geometric mean 1.97. Held: ln 2 a bit. At m = 55 only 24.7% wrong, against at least 90%
  predicted. The share runs about 2^(m − 57), not c·2^(m − 53) with c of order one: a bit goes wrong when the orbit's
  error crosses the corner, a smaller chance than CHS C6′'s "apart". Saturation lies near m = 57.
- **Reading.**
  - Under A1–A3 + A4c the Cauchy family's one A2-symmetric member is C(0, 1) at k = 2.
  - Boole's k = 1 keeps a Cauchy's shape while its scale falls as n^(−1/2).
  - The iterative reader reproduces every one of BIT run 1's slot assignments on LIGO and KiDS off the corner's ties,
    with no root, no call and no table, where B5's laid edges paid a square root at each half-angle step.

  The kill stands as recorded. A fix (the tie convention named, or the deficit compared off the band) is a new run with
  its own prediction. A reproduction under R1598: Boole, Letac, the doubling's ln 2. Part D's prior art is not yet
  opened.
