# BIT: where a read's K goes, in bits

*Plan, predictions and kills written 13 December 2026, before any script and before any value of the data below was
opened in this plan's set-up (Claude; Tom: "tying the sweep to the bit seems to be an important insight.", then "yes" to
recording R1644, a plan for a capacity run and a deeper search). Nothing above the "Runs" line is edited after the run.*

## The question

R1644 states one read–write cycle operationally: the sweep, the thumb's whole relation space, held in the reader's K
slots; the read one act; what it leaves a write whose record is 1 to log₂ K bits. It claims that the Cauchy's K slots,
fixed by K before any paint arrives (edges tan(jπ/2K), each holding 1/K of the heat), are the ones on which a read of an
even turn uses its whole capacity, and that other fixed allocations of the same K cost bits, each a measured amount
(R1628: "say where a read's K goes and what each allocation wins or costs, at the size measured"). This run measures
that on two sets of measured directions the series already holds, and checks that the Cauchy's slots for K a power of
two can be laid with square roots alone, no π (the count needing no total, R1644).

A reproduction under R1598. That equiprobable bins maximize entropy is classical (the quantile quantizer: Shannon;
Arandjelović and others, arXiv:1409.7289), and that these directions follow the turn's weight was found by FWD and ISO.
What is measured here is the cost, in bits, of the allocations that are not the Cauchy's, and whether the slots set by
K alone, without the data, reach log₂ K on real data. No amount enters; there is no bridge to name: every number is a
share of counts.

## Known beforehand

- **The allocations**, each K slots on the slope s ∈ [0, ∞), each symmetric under the exchange s ↔ 1/s, each putting an
  edge at the corner s = 1 for even K:
  - *Cauchy*: edges s_j = tan(jπ/2K), j = 1 … K − 1, equal steps of the turn (R1630);
  - *chord*: edges even on the chord h = 1/(1 + s), h_j = j/K, so s_j = j/(K − j) (the read's own frame, R1618; rational,
    no root, no π);
  - *doubling*: edges s_j = 2^(j − K/2), the levels as plain doublings (R189).
  An allocation even in s itself (edges j·c) is not exchange-symmetric and has no corner fixed by K; it is left out as no
  fair competitor.
- **What each allocation holds under the exact turn**, from the Cauchy's share 2/π·arctan between edges (exact
  arithmetic, computed before this plan was written; the deficit is log₂ K minus the entropy of the K shares):

  | K | log₂ K | Cauchy deficit | chord deficit | chord's slot shares × K, min to max | doubling deficit |
  | --- | --- | --- | --- | --- | --- |
  | 2 | 1 | 0 | 0 | 1 to 1 | 0 |
  | 4 | 2 | 0 | 0.0237 | 0.819 to 1.181 | 0.0237 |
  | 8 | 3 | 0 | 0.0292 | 0.723 to 1.248 | 0.1228 |
  | 16 | 4 | 0 | 0.0306 | 0.678 to 1.267 | 0.8254 |
  | 32 | 5 | 0 | 0.0309 | 0.657 to 1.272 | 1.8056 |
  | 64 | 6 | 0 | 0.0310 | 0.647 to 1.273 | 2.8055 |

  At K = 2 the three are one allocation, the corner. At K = 4 chord and doubling lose the same amount because
  arctan(1/3) + arctan(1/2) = π/4: their inner edges sit equally far, in turn, either side of the Cauchy's √2 − 1. As K
  grows the chord's deficit tends to ∫₀¹ p log₂ p dh with p = (2/π)/(h² + (1 − h)²), which is 0.0310378 (mpmath, 30
  digits): the chord's fixed slots cost at most about 0.031 bits a read whatever K, while the doublings, spending slots
  on tails the turn barely fills, lose about one bit a doubling of K past 16.
- **Sampling.** A plug-in entropy from N counts in K equal slots falls short of log₂ K by about (K − 1)/(2N ln 2) bits
  (Miller 1955): under 2·10⁻⁴ bits at K = 64 for N ≥ 2·10⁵.
- **The data, as FWD and ISO read them.** LIGO: GWOSC open strain, H1 and L1, segment 1258000000 (FWD run 2; sha256 H1
  `1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45`, L1
  `80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc`), whitened as FWD (gwpy `whiten(fftlength=4,
  overlap=2)`, 2 s cut at each end), s = |L/H| sample by sample, 2,080,768 samples; FWD found its quartiles 0.57% and
  0.13% off the turn's. KiDS-450 G9, rows 0–599,999, weight > 0 and fitclass = 0, e₁ and e₂ as given, rows with either
  exactly 0 dropped (ISO run 2; sha256 of the fetched bytes
  `91d89ea8ed066e7e82c436ce087f96c3369adda29ede7aa97226111687290020`), s = |e₂/e₁|. Both cached outside the repository,
  fetched again if absent and checked against those hashes. Departures from the turn of the size FWD and ISO measured
  (shares off by under about 2%) cost under about 3·10⁻⁴ bits a read (half the mean squared relative error, over ln 2).
- **Laying the slots without π.** For K = 2ⁿ the Cauchy's edges are tangents of jπ/2^{n+1}. Starting from the corner,
  tan(π/4) = 1, the half-angle step t ↦ t/(1 + √(1 + t²)) gives tan(π/2^{m+1}) for every m with one square root a step,
  and tangent addition (a + b)/(1 − ab) builds any j from its binary digits; the exchange tan(π/2 − x) = 1/tan x gives the
  upper half. No π, no transcendental call (identities, classical).

## Predictions

On each data set, at K = 2, 4, 8, 16, 32, 64, the entropy of the counts in each allocation's K slots (plug-in, bits):

- **B1 (the corner is the first bit).** At K = 2 all three allocations are one; the entropy is within 0.001 bits of 1 on
  both data sets.
- **B2 (the Cauchy's slots reach the capacity).** The Cauchy deficit is under 0.005 bits at every K on both data sets.
- **B3 (the chord's cost).** The chord deficit equals the exact value in the table within 0.005 bits at every K on both,
  so under 0.036 bits at K = 64.
- **B4 (the doublings' cost).** The doubling deficit equals the exact value in the table within 0.01 bits at every K on
  both, so above 2.79 bits at K = 64.
- **B5 (no total needed).** For K = 2, 4, …, 64 the edges laid by the construction above (half-angle steps from the corner,
  tangent addition, the exchange) agree with numpy's tan(jπ/2K) to 16 ulps or better, with exactly one square root per
  half-angle step and no transcendental call counted (a wrapper on `math` and numpy's ufuncs, on only while the edges are
  laid; the instrument as SWT run 1b, nothing else running inside it), and the counts in those slots give the same
  entropies as B2's to 10⁻¹² bits.

**Kill KB** if any of B1–B5 fails on either data set. A kill stays recorded; a fix is a new run with its own predictions,
or a 1b with the instrument fixed and these predictions unchanged (the SCI and SWT precedent).

## What it would and would not show

Not killed: on two kinds of measured directions, strain ratios and galaxy shapes, the slots the Cauchy fixes from K alone
use a read's whole capacity, log₂ K bits, to the sampling floor; the read's own rational frame, the chord, costs a bounded
0.031 bits; the doublings lose about a bit for each doubling of K; and the Cauchy's slots for K a power of two need no π.
That is R1628's "where a read's K goes" in numbers, and R1644's count needing no total, checked. It would not test the
hypothesis that the world is read–write cycles (TCK stays its handle), and it would add nothing to FWD's and ISO's finding
that these directions carry the turn's weight: if they did not, B2 would fail and say so in bits.

Killed by B2 or B3 on one data set only: that set departs from the turn by more than FWD or ISO saw, a finding about the
data. Killed by B5: the π-free lay is less exact than claimed, and R1644's count-without-a-total needs rewording.

## Runs

### Run 1 (13 December 2026; `python3 runs/bit/bit.py`, output `runs/bit/run1.txt`): KB killed by B5, on KiDS only, by 553 exact ties at the corner; B1–B4 hold

Data as planned, both hashes matched (LIGO H1 `1de4aa92…`, L1 `80c78cc6…`, 2,080,768 slopes; KiDS G9 rows `91d89ea8…`,
598,791 kept, 1,130 dropped for an exact 0, 597,661 slopes). Deficits in bits (log₂ K minus the entropy of the counts):

| K | LIGO Cauchy | LIGO chord (exact) | LIGO doubling (exact) | KiDS Cauchy | KiDS chord | KiDS doubling |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 0.00000 | 0.00000 (0) | 0.00000 (0) | 0.00001 | 0.00000 | 0.00000 |
| 4 | 0.00001 | 0.02282 (0.02368) | 0.02446 (0.02368) | 0.00001 | 0.02374 | 0.02334 |
| 8 | 0.00001 | 0.02822 (0.02917) | 0.12084 (0.12285) | 0.00002 | 0.02927 | 0.12354 |
| 16 | 0.00001 | 0.02961 (0.03057) | 0.82189 (0.82537) | 0.00006 | 0.03067 | 0.82164 |
| 32 | 0.00002 | 0.02993 (0.03092) | 1.80182 (1.80556) | 0.00011 | 0.03106 | 1.80162 |
| 64 | 0.00003 | 0.03003 (0.03101) | 2.80174 (2.80548) | 0.00026 | 0.03123 | 2.80162 |

Miller's sampling floor at K = 64: 2.2·10⁻⁵ bits (LIGO), 7.6·10⁻⁵ (KiDS). The Cauchy's slot shares × K ran 0.983–1.017
(LIGO) and 0.972–1.091 (KiDS) at K = 64.

- **B1 not killed.** At K = 2, the corner alone, every deficit is under 10⁻⁵ bits on both: one bit, to the fifth place.
- **B2 not killed.** The Cauchy's slots, fixed from K alone, are within 3·10⁻⁵ bits of log₂ K on LIGO at every K (near
  the sampling floor) and within 2.6·10⁻⁴ on KiDS (largest at K = 64, the far tail's slots 9% over a share).
- **B3 not killed.** The chord's cost is its exact value to within 0.001 bits on both (LIGO 0.00086–0.00099 under, KiDS
  0.00006–0.00022 over): about 0.03 bits a read at every K from 8 up.
- **B4 not killed.** The doublings' cost is its exact value to within 0.004 bits on both: 2.80 bits lost at K = 64.
- **B5 killed, on KiDS only.** The lay itself held: 1 to 5 half-angle steps, one square root each, no transcendental call,
  every edge within 12 ulps of numpy's tan(jπ/2K) (16 allowed). The entropies with the laid edges matched B2's exactly on
  LIGO (0 at every K) but differed on KiDS by 8·10⁻⁸ to 2.8·10⁻⁵ bits, over the 10⁻¹² predicted.

**Why B5 failed (diagnosed after the run).** KiDS's ellipticities are stored as float32, and 553 galaxies have |e₁| = |e₂|
exactly, so their slope is exactly 1, the corner. The laid edge at the corner is exactly 1.0; numpy's tan(π/4) is
0.9999999999999999, one ulp low. With counts taken as s ≤ edge, the 553 fall below the laid corner and above numpy's: every
one of the points that moved, at every K, is one of the 553 (checked: 553 at K = 4, 16 and 64). The prediction assumed no
data point sits within a few ulps of an edge, which holds for LIGO's continuous float64 ratios and fails for quantized
shapes at the one edge both are given exactly by a symmetry. In this one place the π-free lay is the more exact of the two:
the corner is 1, and the reference built from π misses it. KB stays killed; a test of B5 that allows for ties at exact
edges is a new run with its own prediction.

**Fall-outs.**
- The corner is the first bit on measured data: at K = 2 the split at s = 1 holds half the counts to 0.1% on LIGO and
  0.3% on KiDS.
- The chord, the read's own frame, rational with no root and no π, keeps all but about 0.03 bits of the read's capacity
  at every K measured, as the exact arithmetic said (its limit 0.0310378); the doublings lose about a bit for each doubling
  of K past 16. Where a read's K goes, in bits (R1628): on the Cauchy's slots, all of it; on the chord's, all but 0.03; on
  the doublings', a fraction that falls as K grows.
- The departures FWD and ISO measured as quartile offsets are, in bits, 3·10⁻⁵ (LIGO) and 2.6·10⁻⁴ (KiDS) a read.
