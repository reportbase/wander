# FWD: which fair weight, on measured data

*Plan, predictions and kills written 8 December 2026, before any strain of the segments named below was fetched
(Claude; Tom: "1 2 3" to the next steps offered after R1597: (1) SPN §14 "Burdens of proof" item 3, the weight on the
sweep is a choice; (2) the gradient per ln s, flat at the corner). Nothing above the "Runs" line is edited after the
run.*

## The question

SPN §14 item 3 leaves the weight on the sweep a choice: any weight fair to the facings, μ(1/s)/s² = μ(s), puts the
corner at the median and has no mean (R217, OFS Theorem 6(e)); only the exact shape tells the turn's weight from the
others. Three fair weights are named there, each with its own quartiles of s:

| weight (s > 0) | what is even | quartiles of s | density per x = ln s | at x = 0: height, relative curvature |
| --- | --- | --- | --- | --- |
| the turn, 2 ds/(π(1 + s²)) | the angle | tan(π/8) = 0.41421, tan(3π/8) = 2.41421 | (1/π) sech x | 1/π = 0.31831, −½ |
| the sum share, ds/(1 + s)² | the split h/(h + v) | 1/3, 3 | ¼ sech²(x/2) | ¼, −¼ |
| the line, swept evenly | the path along the two legs | 1/2, 2 | ½ e^(−\|x\|) | ½, a cusp (no gradient) |

No run has told these apart on data (search of the plans, 8 Dec: LGO, SMN, WND, GMF checked the median and the signed
quartiles ±1, which every fair weight shares; TCF killed the 2D Cauchy's p = ½ on seed kernels; nothing else compared
shapes). Fairness alone makes the density per ln s even about the corner, so its gradient there is zero wherever it is
smooth (R1597); the flat top does not pick the weight. Its **curvature** and its **height** do, and so do the
**quartiles**.

The reading to test: the weight is set by what kind of reading is taken, not by the geometry. A direction of two
amounts (their ratio, one each) is a turn and carries the turn's weight; a ratio of two totals, each the sum of two
squares, is a split and carries the sum share's. Both are fair, both put the median at the corner.

## Known beforehand

- Classical: for two independent centred normals of equal scale the ratio is Cauchy (any elliptical pair; SMN's note),
  and the ratio of two independent χ²₂ of equal scale is F(2, 2), whose law is dp/(1 + p)². A normal-noise analysis
  predicts every number below. The run checks that measured data carry these weights, not that a rival theory fails.
- Draw's HZT lab: a uniform turn gives the Cauchy whatever the figure. Draw's labs hold nothing on fair weights.
- LGO (`plans/lgo-plan.md`) on whitened LIGO strain: after each channel is divided by its own IQR (the drawing V = H,
  G8) the ratio's median |r| and signed quartiles sit within 0.4% of 1; the angle is detectably not uniform
  (KS 0.0076 and 0.0061 on two segments, the sampling scale 0.00094), a departure the 8-s time-shift reproduces, so it is
  each channel's own law. A KS gap of 0.0076 can move a quartile of |r| by up to about 3.5%; the tolerances below are
  set knowing that. H1's raw excess kurtosis is large (one loud transient at N = 1); whitened, the bulk is near normal.

## Keep the case

Strain is an amount. Each channel divided by its own IQR is a unit relation (the drawing at V = H, LGO G8), and the
ratio r = L/H of two such is a slope s, geometry. The power arm's P is a ratio of two such totals, also unitless. The
bridge to the amounts is the IQR division, named. Nothing here is in a unit.

## Data and set-up

GWOSC open strain, H1 and L1, 4096 Hz, 512-s segments found by LGO's rule (from a start, step 512 s until both
detectors have data with no gap or NaN, at most 40 tries), from two starts LGO did not use: **1245000000** and
**1255000000**. Whitened as LGO (gwpy `whiten(fftlength=4, overlap=2)`, 2 s cut at each end). sha256 of each strain
recorded; no data committed.

- **The turn arm.** H and L each divided by its own IQR; r = L/H sample by sample; |r|.
- **The sum arm.** The same scaled samples in disjoint pairs (2k, 2k + 1): P = (H₂ₖ² + H₂ₖ₊₁²)/(L₂ₖ² + L₂ₖ₊₁²).
- **Per ln s.** x = ln|r| and y = ln P, each counted in bins of width 0.02 over |x| < 1; fitted by weighted least
  squares (weights 1/count) to c₀ + c₁x + c₂x² + c₃x³ + c₄x⁴, with counts divided by (total × bin width) so c₀ is the
  height per unit of ln s.

## Predictions (each segment)

- **F1 (the turn's quartiles).** The quartiles of |r| lie within 5% of 0.41421 and 2.41421, and each is more than 12%
  from the sum share's (1/3, 3) and the line's (1/2, 2).
- **F2 (the sum share's quartiles).** The quartiles of P lie within 5% of 1/3 and 3, and each more than 12% from the
  turn's and the line's.
- **F3 (both corners).** Median |r| and median P within 2% of 1.
- **F4 (flat at the corner per ln s).** For both arms |c₁/c₀| ≤ 0.03 (the line's cusp has one-sided gradients ±1 in
  these units).
- **F5 (the curvature picks the weight).** c₂/c₀ within 15% of −½ for x (the turn) and within 15% of −¼ for y (the
  sum share).
- **F6 (the height).** c₀ within 4% of 1/π = 0.31831 for x and of ¼ for y.

A kill of F1, F2, F5 or F6 on either segment is said as a kill. If the turn arm comes out nearer another fair weight
than the turn's, the reading "a direction carries the turn" fails on this instrument.

## What would not be shown

That the turn is forced on the sweep: the run shows two fair weights on one instrument, each where the kind of reading
puts it, so item 3's choice is shown to be made by the reading's kind, on these data. Not that a rival theory fails (a
normal-noise analysis predicts the same). Not an instrument's own log chart: the bins per ln s are chosen here; no open
instrument binned natively in ln s on a fair ratio was found to test R1597's flat top in its own chart.

## Runs

### Run 1 (8 December; `python3 runs/fwd/fwd.py`, output `runs/fwd/run1.txt`): one segment, every prediction holds; the second start had no data

**Segment 1245000000** (the rule's first start). sha256 of the strain as fetched: H1
`9cd4d190c332edb337b0af605204b63cc12c35ea84a1cbc3926491cfb44e09a4`, L1
`9bf16e378db8c3b1c9ab4e432885fb1b02cdc13672d28e5e322d323765034dcb`. 2,080,768 samples, 1,040,384 pairs.

| arm | quartiles | off its own | off the other two | median | per ln: height c₀ | c₁/c₀ | c₂/c₀ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \|r\| (a direction) | 0.41366, 2.41393 | 0.13%, 0.01% (turn) | sum 24%, 20%; line 17%, 21% | 1.00006 | 0.31834 (1/π = 0.31831) | +0.0042 ± 0.0035 | −0.486 ± 0.009 (−½) |
| P (a split of totals) | 0.33370, 3.00487 | 0.11%, 0.16% (sum share) | turn 19%, 24%; line 33%, 50% | 0.99852 | 0.24972 (¼) | −0.0134 ± 0.0058 | −0.243 ± 0.016 (−¼) |

F1 to F6 not killed. The direction carries the turn's weight and the split the sum share's, each within 0.2% at its
quartiles and each more than 17% from the other fair weights; per ln s both are flat at the corner (|c₁/c₀| ≤ 0.013) and
their curvatures are the turn's −½ and the sum share's −¼ to within 3%; the heights are 1/π and ¼ to 0.1%.

**Segment from 1255000000: none.** All 40 tries (GPS 1255000000 to 1255020480) failed to fetch. The start lies in the
break between O3a (ended GPS 1253977218) and O3b (began 1256655618), which was not checked when the start was chosen. A
fault of the plan, not of the data; nothing was substituted in this run.

### Run 2, planned 8 December before any fetch: the second segment

The same script, predictions F1 to F6 unchanged, on one start in O3b chosen now by the same rule: **1258000000**. Not
fetched or opened before this line was committed.

### Run 2 (8 December; `python3 runs/fwd/fwd2.py`, output `runs/fwd/run2.txt`): every prediction holds

**Segment 1258000000.** sha256: H1 `1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45`, L1
`80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc`. 2,080,768 samples, 1,040,384 pairs.

| arm | quartiles | off its own | off the other two | median | height c₀ | c₁/c₀ | c₂/c₀ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| \|r\| | 0.41186, 2.41731 | 0.57%, 0.13% (turn) | sum 24%, 19%; line 18%, 21% | 0.99833 | 0.31638 | +0.0019 ± 0.0035 | −0.466 ± 0.009 |
| P | 0.33212, 3.05012 | 0.36%, 1.67% (sum share) | turn 20%, 26%; line 34%, 53% | 1.00426 | 0.24718 | +0.0020 ± 0.0058 | −0.236 ± 0.016 |

F1 to F6 not killed.

**Where FWD stands.** On two segments of measured strain, not opened before the predictions, one instrument carries two
fair weights at once, each where the kind of reading puts it: the direction of two amounts the turn's, the ratio of two
totals (each two squares) the sum share's. Both have their median at the corner, both are flat there per ln s, and
their quartiles, curvature and height per ln s tell them apart by margins of 17% to 50% against errors under 2%. The
largest departures (the curvature −0.466 against −½, 7%, in run 2; P's upper quartile 1.7% high) lie inside the
tolerances and in the direction LGO run 3's non-uniform angle allows. A normal-noise analysis predicts the same numbers;
what is checked is that on these data the weight on the sweep follows the kind of reading. SPN §14 item 3 stays a
choice in the geometry; on data the choice is made by what is read.
