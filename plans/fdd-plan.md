# FDD: the cycle on readings that are not Cauchy

*Plan, predictions and kills written 14 December 2026, before any script of the run and before the data were read for
it (Claude; Tom: "yes, write the plan for non-Cauchy data", after OBP). The model's numbers below were computed from the
model's formula before writing (`runs/fdd/model.py`, output `model.txt`; mpmath, 30 digits); no data were opened for them. Nothing above the "Runs" line is
edited after a run.*

## The question

OBP checked the cycle's bookkeeping on three textbook laws: the stretch, the lean and the forgetting. Real data entered
only as near-Cauchy slopes: LIGO's |L/H| and KiDS's |e₂/e₁|, which lean by almost nothing. This plan puts measured
readings that are *not* Cauchy through the cycle, with the lean, the drive and the forgetting predicted from theory
first.

The readings come from FWD. A direction taken from two parts, one amount each, carries the turn's weight (the
Cauchy). A split of two totals, each the sum of two squares, carries the sum share's (Bayes–Laplace). Both were checked
on LIGO's strain within 0.2% at their quartiles (FWD runs 1 and 2). Generalising: for two independent centred normals
of equal scale, the ratio of two totals of d squares each is F(d, d), with density

  f_d(s) = s^(d/2 − 1)(1 + s)^(−d) / B(d/2, d/2) on s ≥ 0.

It is exchange-symmetric, so every first bit is fair. Its CDF is the regularized incomplete beta I_{s/(1+s)}(d/2, d/2).
- d = 1 is Jeffreys: the square of a Cauchy slope, one power against another.
- d = 2 is Bayes–Laplace: FWD's split.
- d = 3 and d = 4 are new arms here.

The reading to test: how a reading is taken sets its law, and the cycle's lean, drive and forgetting follow from that
law alone, at the sizes OBP's identities give.

## The model's numbers (predictions, from f_d alone)

D_m is the depth-m lean (bits): m − H_m, with the Cauchy's 2ᵐ slots. D₆(n) is the depth-6 lean after n passes, the
digits n + 1 to n + 6. H₁ is H(b₁ | digits 2 to 7), what a pass forgets, read at depth 7.

| d | D₂ | D₄ | D₆ | D₈ | D₆(1) | D₆(2) | D₆(3) | D₆(4) | H₁ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 (Jeffreys) | 0.15584 | 0.35835 | 0.45293 | 0.49836 | 0.2463 | 0.1324 | 0.0709 | 0.03775 | 0.76663 |
| 2 (Bayes–Laplace) | 0.02134 | 0.03152 | 0.03224 | 0.03228 | 0.003968 | 3.33·10⁻⁴ | 2.3·10⁻⁵ | 1.5·10⁻⁶ | 0.97169 |
| 3 | 0.000409 | 0.01010 | 0.01558 | 0.01672 | 0.007834 | 0.00220 | 3.98·10⁻⁴ | 5.8·10⁻⁵ | 0.99144 |
| 4 | 0.02134 | 0.06328 | 0.07317 | 0.07433 | 0.01763 | 0.00231 | 1.91·10⁻⁴ | 1.3·10⁻⁵ | 0.94358 |

D₁ = 0 for every d (the exchange). Under the Cauchy every entry is 0, and H₁ = 1.

Read from theory, with no data:
- Of these readings, d = 3 leans least: 0.0167 bits against d = 2's 0.0323. The lean then rises again (d = 6 0.217,
  d = 8 0.349: the totals concentrate at the corner).
- d = 2 and d = 4 have the same D₂ (0.02134) exactly. At the half-Cauchy's lower quartile edge (√2 − 1, so the share
  p = 1 − 1/√2) their CDFs sit equally far either side of ¼, since p + (3p² − 2p³) = ½ there: d = 2 is too heavy in
  the outer slots and d = 4 too light.
- The passes spend the lean at rates set by smoothness. Jeffreys, singular at the fixed points, about halves a pass. The
  others fall fast: d = 6 and 8 fall by 10 and 50 in one pass (reported in the run, not predicted).

## Known beforehand

- FWD: on segments 1245000000 and 1258000000, |r| carries the turn's weight and P the sum share's, the quartiles within
  0.11% to 0.36% except P's upper quartile on the second segment, 1.67% high (FWD run 2).
- LGO: each channel's own law departs from normal detectably (KS 0.0076 and 0.0061, the sampling scale 0.00094).
- BIT run 1 and OBP run 1, on segment 1258000000 and KiDS: the turn arm leans by 3·10⁻⁵ to 2.6·10⁻⁴ bits up to K = 64,
  and forgets within 3·10⁻⁵ (LIGO) and 1.1·10⁻⁴ (KiDS, ties aside) of a bit.
- ISO: the turn goes with isotropy, not normality. So for KiDS, whose ellipticities are bounded and not normal, d = 0
  and d = 1 follow from isotropy, but d ≥ 2 would need normality.
- A 1.7% quartile shift moves a depth-2 mass by about 3·10⁻³, and the lean by about 5% of d = 2's. The 15% tolerances
  below are set knowing that.
- Draw's labs (R342): nothing on F laws, relative entropy or the doubling's lean (searched for OBP the same day).

## Keep the case

- Strain is an amount. Each channel divided by its own IQR is a unit relation (the drawing at V = H, LGO G8, FWD).
- A ratio of two such, or of two totals of their squares, is a slope s: unitless, geometry. The bridge is the IQR
  division, named.
- F(d, d) is a law of slopes; its normals are the amounts' model, the writer's.
- Logarithms and entropies are a writer's measures of the cycle (OBP).

## Data and set-up

GWOSC strain H1 and L1, segments 1245000000 and 1258000000, 512 s at 4096 Hz, whitened as FWD and BIT, each channel
divided by its own IQR. The sha256 of each is checked against FWD's (runs 1 and 2). Cache outside the repository.

Five arms on each segment, from disjoint blocks of consecutive samples (block k, samples dk to dk + d − 1):

| Arm | Reading | Law |
| --- | --- | --- |
| d = 0 (the control) | s = \|L/H\| sample by sample | the Cauchy |
| d = 1 | s = H²/L² sample by sample | Jeffreys |
| d = 2 | s = ΣH²/ΣL² over pairs | Bayes–Laplace (FWD's P) |
| d = 3 | s = ΣH²/ΣL² over triples | F(3, 3) |
| d = 4 | s = ΣH²/ΣL² over quads | F(4, 4) |

N runs from 2,080,768 (d = 0, 1) to 520,192 (d = 4).

KiDS G9 (BIT's loader, its sha256), all reported, d = 2 not predicted:
- d = 0: |e₂/e₁|;
- d = 1: (e₂/e₁)²;
- d = 2: (e₂,ₐ² + e₂,ᵦ²)/(e₁,ₐ² + e₁,ᵦ²) over consecutive pairs of galaxies.

KiDS's 553 exact ties at s = 1 (d = 0 and 1) are set aside for the predictions and reported with them too.

Digits come from OBP's tie-named cycle: 2s/(1 − s²) below the corner, ½(s − 1/s) at and above it, in float64, to depth
12. Every lean is a plug-in estimate with the Miller–Madow correction: D̂ = m − Ĥ − (K_obs − 1)/(2N ln 2).

## Predictions (each LIGO segment, each arm)

- **F0, the control (d = 0).** |D̂_m| ≤ 10⁻³ bits for m = 1 to 8, and Ĥ₁ ≥ 1 − 10⁻³.
- **F1, the lean.**
  - |D̂₁| ≤ 10⁻³ for d = 1 to 4.
  - For m = 2 to 8, D̂_m lies within 15% of the table's wherever the table's value is at least 3·10⁻³. The one
    exclusion is d = 3 at m = 2, where the model is 4·10⁻⁴ and there is no claim.
- **F2, the order.** At m = 8, D̂ for d = 3 is the smallest of d = 1 to 4, and D̂ for d = 2 the next.
- **F3, the drive.** D̂₆(n), for d = 1 to 4 and n = 0 to 4:
  - within 15% of the table's wherever the table's is at least 3·10⁻³;
  - at most 10⁻³ in absolute value wherever the table's is below 3·10⁻⁴ (there the data should sit at the control's
    floor);
  - no claim in between.

  Each arm's D̂₆(n) is non-increasing in n while above 10⁻³.
- **F4, the forgetting.** Ĥ₁ lies within 0.005 bits of the table's H₁ for d = 1 to 4. For d = 1, 2 and 4 it is short of
  a bit by more than 0.01: these readings' passes do not forget a whole bit.
- **Reported, not predicted:**
  - KiDS d = 0 and d = 1, against the Cauchy and Jeffreys;
  - KiDS d = 2, against Bayes–Laplace (ISO says isotropy fixes only d = 0 and 1);
  - the model's leans for d = 6 and 8;
  - each arm's quartiles.

**Kills.**
- **KFC:** F0 fails on either segment (the instrument is not near-Cauchy where it was).
- **KFL:** F1 or F2 fails on either segment.
- **KFD:** F3 fails.
- **KFE:** F4 fails.

A kill on the second segment alone is said as such. FWD found its P 1.67% off at the upper quartile, the known risk.

## What it would and would not show

**It would show** OBP's bookkeeping on measured readings that are not Cauchy:
- the lean is the reading's relative entropy to the Cauchy at the size its law gives;
- each pass spends it at that law's rate;
- what a pass forgets falls short of a bit by the lean the pass spends.

All of it is predicted from how the reading was taken (how many squares to a total), not fitted.

**It would not show** anything new about the strain. F(d, d) for normal noise is classical, and FWD already showed the
d = 0 and d = 2 laws. What FDD adds is the cycle's three quantities on them, and the theory-first claim that the
reading's kind sets its lean (least at d = 3 among these). The weight stays a premise (R1645). That the Cauchy is the
one law with nothing to lean on (OBP) is what makes the control the floor.

## Runs

### Run 1 (14 December 2026; Tom: "run fdd"; `python3 runs/fdd/fdd.py`, output `runs/fdd/run1.txt`)

KFC and KFD not killed. **KFL and KFE killed, on the second segment alone** (1258000000); on 1245000000 F0–F4 all hold.

- **F0 (control) held** on both: |D̂_m| ≤ 9·10⁻⁶, Ĥ₁ 0.999999 and 0.999997.
- **F2 held** on both: at m = 8 d = 3 leans least (0.01636, 0.01531), then d = 2 (0.03256, 0.03525), d = 4 (0.07187,
  0.06873), d = 1 (0.49918, 0.50300).
- **F3 held** on both: D̂₆(n) within 15% where the model is ≥ 3·10⁻³, under 10⁻³ where it is < 3·10⁻⁴, non-increasing.
- **F1**: 1245000000 held at every m and d (worst gaps where the model is ≥ 3·10⁻³: d = 1 0.3%, d = 2 1.1%, d = 3
  3.7%, d = 4 6.7% at m = 2; d = 3 and 4 lean under the model at every depth, by 2 to 7%). **1258000000 failed**: d =
  3's D̂₃ 0.00349 against 0.00464 (−25%), d = 4's D̂₂ 0.01760 against 0.02134 (−17.5%). Its d = 2 leans 9% over the
  model at every depth (0.03525 against 0.03228), its d = 4 7.5% under, d = 3 8.4% under; within 15% from m = 3 on for
  d = 4 and m = 4 on for d = 3. The under-lean of d ≥ 3 is on both segments, about three times larger on the second.
- **F4**: 1245000000 held (differences −0.00029, −0.00017, +0.00054, +0.00233). **1258000000 failed** at d = 4:
  Ĥ₁ 0.94941 against 0.94358 (+0.00583, over the 0.005 bound); d = 1, 2 and 3 held (−0.00187, −0.00244, +0.00123).
  Short of a bit by more than 0.01 for d = 1, 2 and 4 on both.
- **Reported.** KiDS d = 0 leans 1.8·10⁻⁴ bits at m = 8 ties aside (3.7·10⁻⁴ with them), Ĥ₁ 0.99996; d = 1 matches
  Jeffreys to 0.3% at m = 8 (0.49991 against 0.49836), Ĥ₁ 0.76843 against 0.76663; d = 2 (consecutive catalogue pairs)
  leans 0.04032 against Bayes–Laplace's 0.03228 (+25%), Ĥ₁ 0.96692, so KiDS's pairs of totals are not F(2, 2), as ISO
  said isotropy fixes only d = 0 and 1. The model's d = 6 and 8: D₈ 0.21718 and 0.34882, Ĥ₁ 0.80012 and 0.65909.
- **What it says.** On 1245000000 the cycle's three quantities follow from how the reading was taken, d squares to a
  total, at every depth and pass checked. On 1258000000 the order and the spending hold but the sizes are off by up to
  a quarter at the shallowest depths, the d = 2 lean over and d ≥ 3 under: that segment's whitened strain is not the
  equal-scale normal F(d, d) assumes, the risk the plan named (FWD's P 1.67% off). What in it departs was not examined.
  A fix is a new run with its own prediction.
- The KiDS loader reads BIT's cache directly (rows sha256 91d89ea8…, as ISO run 2) rather than importing
  `runs/bit/bit.py`, whose top level runs BIT run 1 and rewrites its output.
