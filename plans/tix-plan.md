# TIX: the beam's band as a meter of the tail, on readings that are not Cauchy

*Plan, predictions and kills written 15 December 2026, before any script of the run and before the data were read for
it (Claude; Tom: "yes, write the plan for non-Cauchy streams", after asking whether the beam tests were more than
trivial). The predictions come from the closed form below and from `runs/tix/model.py` (output `runs/tix/model.txt`,
seed 20261222): the laws alone, no data. The code was checked free first (no `plans/tix-plan.md`, no `runs/tix/`, no
TIX in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

RTD, TOB and BGR raced the beam on Cauchy streams only (LIGO's |L/H|, KiDS's |e₂/e₁|), and the bands came from Cauchy
draws. Much of the agreement was the model checked against itself: a sign rule settles on the median of any symmetric
stream, and BIT had already shown these slopes are Cauchy. TOB's closed form made one claim that could fail and that
reaches past the Cauchy: the hold band's steady variance

  Var(e) = δ·(1 − F(w)) / (2 f(w)),  F the law of y = ln(s/m), f its density,

tends to δ/(2α) as the band widens, α the rate at which the law of y falls in its tails (f ∝ e^(−α|y|)). So the widest
band reads the tail and nothing else, and the plain beam (w = 0, Var = δ/(4 f(0))) reads the centre and nothing else.
TIX tests that on streams whose laws differ in both, with the numbers written first.

The streams are FDD's: ratios of totals of d squares of LIGO strain, F(d, d) for equal-scale normal noise. The law of
y = ln s has density e^(d y/2)/(1 + e^y)^d / B(d/2, d/2):
- its tail falls as e^(−(d/2)|y|): **α = d/2**;
- its centre is f(0) = 2^(−d)/B(d/2, d/2).

Three questions:
1. **Does the wide band read the tail index?** The meter α̂ = δ/(2·Var) at the widest band should come out near d/2 for
   each reading, in order.
2. **Do the centre and the tail come apart as the closed form says?** The turn (|L/H|, the Cauchy) and d = 2 (the sum
   share, logistic in ln) have the same tail, α = 1, and different centres (1/π against ¼). The plain beam's error
   should differ between them by √(4/π) = 1.128; the wide band's should come together, to 1.03 at the widest band tried.
3. **Does the tail hold where the centre does not?** On segment 1258000000 FDD found the F(d, d) law off at the
   shallowest depths, the centre (FDD run 1, KFL and KFE killed there). The tail index does not need the normal: a total
   of d squares has density ∝ t^(d/2 − 1) near zero whenever the d samples' joint density is positive and finite at the
   origin, normal or not, so the ratio's tail falls as s^(−d/2) all the same. The meter should hold on both segments.

## Known beforehand

**The closed form** (TOB): linearised at the level, the drift is −2f(w)·e a cycle and the moves' variance δ²·2(1 − F(w)),
so Var = δ(1 − F(w))/(2 f(w)). At w = 0 it is δ/(4 f(0)); as w → ∞, with f ∝ e^(−α y), (1 − F)/f → 1/α and
Var → δ/(2α). The exact stationary chain (`model.txt` part 1) agrees with it within 0.9% for every arm and rule here.

The exact numbers (part 1), steady RMS by rule, and the meter at W4:

| arm | law of y | α | F0 | B2 | W2 | W4 | α̂ at W4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T | hyperbolic secant (the turn) | 1 | 0.1860 | 0.1694 | 0.1504 | 0.1474 | 0.997 |
| d1 | Jeffreys | ½ | 0.2620 | 0.2490 | 0.2247 | 0.2126 | 0.479 |
| d2 | logistic (Bayes–Laplace) | 1 | 0.2093 | 0.1933 | 0.1650 | 0.1518 | 0.939 |
| d3 | F(3, 3) | 3/2 | 0.1856 | 0.1679 | 0.1380 | 0.1248 | 1.392 |
| d4 | F(4, 4) | 2 | 0.1712 | 0.1522 | 0.1215 | 0.1085 | 1.840 |

The meter reads 0.92 to 1.00 of α at W4 (w = 4 ln 2): the band's finite width. d1 is the turn doubled in ln, so its
row is the turn's rescaled (a control: α̂ halves, as it must).

**Classical pieces.** Stochastic approximation by sign (Robbins–Monro 1951; Kesten 1958); the dead zone; the tail index
and its estimators (Hill 1975 reads it from the largest order statistics of a stored sample; the beam stores none).
That a sign rule with a dead zone has a steady variance set by the law's density at the band's edge is a standard
linearisation. Not searched in depth: claim the reading only (the beam's band as a meter of α, read in one register
with no record and no call, and the centre and the tail parting by the band's width), not the rule.

**What FDD measured on these readings.** On 1245000000 the F(d, d) law held at every depth (worst gap 6.7% in a lean,
d = 4 at depth 2; d = 3 and 4 lean 2 to 7% under the model). On 1258000000 it failed at the shallowest depths (d = 2
leans 9% over, d = 3 and 4 8% under). FWD's quartiles matched within 0.1 to 0.4%, but P's upper quartile on that segment
was 1.67% high. That is the centre, and it is a named risk below.

## Keep the case

- Strain is an amount; each channel divided by its own IQR is a unit relation (LGO, FWD, FDD); a ratio of two such, or
  of totals of their squares, is a slope s, unitless. The bridge is the IQR division, named.
- F(d, d), its α and its f(0) are laws of slopes. The normals behind them are the amounts' model, the writer's.
- ln, δ, w, the variance and α̂ are the writer's account of the beam. The beam itself compares and multiplies: the band's
  edges are table entries (√2 for B2) or exact (4, 16), the step 2^(±1/16) a table entry built once by square roots.

## The rules

Each beam holds its pivot H as a float and its exponent as an exact count of 2^−40 doublings, as RTD. Up by δ if
x > H·b, down if x < H/b, hold otherwise. A cycle is two comparisons and at most three multiplications, no call.

| rule | step δ | band w | b | outcomes |
| --- | --- | --- | --- | --- |
| F0 | ln 2/16 | 0 | 1 | two (RTD's FIX; a tie reads up) |
| B2 | ln 2/16 | ln 2/2 | √2, a table entry | three |
| W2 | ln 2/16 | 2 ln 2 | 4, exact | three |
| W4 | ln 2/16 | 4 ln 2 | 16, exact | three |

## The data and the protocol

GWOSC strain H1 and L1, segments 1245000000 and 1258000000, whitened, each channel divided by its own IQR, as FDD (its
loader taken by name; sha256 as FDD run 1). Five arms on each segment, as FDD's, from disjoint blocks of consecutive
samples:

| arm | reading | values |
| --- | --- | --- |
| T | \|L/H\| sample by sample | about 2,080,000 |
| d1 | H²/L² sample by sample | about 2,080,000 |
| d2 | ΣH²/ΣL² over pairs | about 1,040,000 |
| d3 | over triples | about 694,000 |
| d4 | over quads | about 520,000 |

Each arm is shuffled (seed 20261223) and its first 500,000 values read, one a cycle. Every beam starts at the corner,
H = 1: the exchange's fixed point, so the beam is told nothing of the stream. The first 20,000 cycles are dropped. Over
the other 480,000:
- **steady RMS** of e = ln H − ln m, m the arm's median over its 500,000 values;
- **hold share**, the fraction of cycles on which the band held;
- **the meter**, α̂ = δ/(2·RMS²) at W4.

The bands are `model.txt` part 2: the 0.5th to 99.5th percentile over 1,000 simulated streams of each arm's exact law,
the same protocol (RTD run 2's rule).

## Predictions (each segment)

- **X1, the meter reads the tail.** α̂ at W4 is ordered d1 < T, d2 < d3 < d4, and lies in its band:

  | arm | α | α̂ band |
  | --- | --- | --- |
  | T | 1 | 0.904–1.093 |
  | d1 | ½ | 0.450–0.514 |
  | d2 | 1 | 0.876–1.005 |
  | d3 | 3/2 | 1.267–1.537 |
  | d4 | 2 | 1.626–2.123 |

- **X2, the centre and the tail part by the band's width.** The ratio of d2's steady RMS to T's lies in its band at F0
  (1.101–1.152, the centre's √(4/π)) and at W4 (0.977–1.093, the shared tail), and falls from F0 to W4. The bands are for
  independent streams; d2 and T here come from the same strain, which can only narrow the spread.
- **X3, the law's numbers for the steady error.** Each arm's steady RMS at F0, B2 and W2 lies in its band (W4's is X1):

  | arm | F0 | B2 | W2 |
  | --- | --- | --- | --- |
  | T | 0.1832–0.1897 | 0.1666–0.1724 | 0.1469–0.1538 |
  | d1 | 0.2558–0.2678 | 0.2433–0.2547 | 0.2189–0.2302 |
  | d2 | 0.2060–0.2131 | 0.1896–0.1969 | 0.1616–0.1687 |
  | d3 | 0.1825–0.1887 | 0.1652–0.1704 | 0.1345–0.1409 |
  | d4 | 0.1686–0.1733 | 0.1498–0.1542 | 0.1190–0.1242 |

  Fifteen numbers a segment. If the law were exact about 0.15 would fall out by chance, and three or more well under 1%
  of the time.
- **X4, the cost.** Inside the loops no ln, exp, root or power: two comparisons and at most three multiplications a
  cycle; each pivot within 10⁻⁹ of its exact count in ln H.

**Reported, not killed:** the hold shares, against their bands (T 0.212–0.215, 0.683–0.687, 0.919–0.921 at B2, W2, W4;
d1 0.108–0.110, 0.406–0.409, 0.685–0.688; d2 0.169–0.171, 0.596–0.599, 0.880–0.882; d3 0.214–0.217, 0.711–0.714,
0.951–0.953; d4 0.251–0.254, 0.788–0.791, 0.979–0.980). A hold share is the law's CDF at the band's two edges, read to
about 0.1%. FDD and FWD already measured these laws' CDFs on this strain, and they agree only to 0.1 to 1.7%: the hold
shares test FDD's question again, not the beam's. They are given with the run, each in or out.

**Kills.**
- **KXA:** X1 or X2 fails on either segment. The wide band does not read the tail index, or the centre and the tail do
  not part as the closed form says.
- **KXB:** on 1245000000, three or more of X3's 15 numbers fall outside their bands. The closed form does not carry
  from the Cauchy to these laws at the centre, where FDD found the laws good.
- **KXC:** X4 fails.

On 1258000000, X3 is reported against the same bands and not killed: FDD found its centre off, so a miss there is the
law's, already measured. What X3 shows there is read with X1: if the centre misses and the meter holds, the meter reads
the tail where the law's centre is wrong, which is question 3.

Named risks, not widened for:
- **The finite band.** At W4 the meter reads 0.92 to 1.00 of α, not α; the approach to the limit depends on the law
  near y = ±2.8, s about 16 or 1/16, which is still the near tail. A law right at the far tail and off there moves α̂.
- **Slow settling.** At W4 d4 holds 98% of cycles and the pivot relaxes over about a thousand; 480,000 cycles hold a few
  hundred independent stretches, which is why its α̂ band runs from 1.63 to 2.12.
- **Correlated samples.** The d samples of a block are consecutive, and whitening leaves them nearly but not exactly
  independent. That changes f(0) and the near tail, not the far-tail index.
- **The median.** e is measured from the arm's sample median, and the beam starts at s = 1. The arms are exchange-
  symmetric only if H1 and L1 have equal scale after the IQR division; a wide band on a skewed law settles off the
  median.

## What it would and would not show

It would show, at the size measured:
- whether one register, two comparisons and a multiplication a cycle, with no stored sample and no call, reads a
  stream's tail index to within its band, on readings whose α runs from ½ to 2;
- whether the band's width is what moves the beam from reading the centre to reading the tail, on two laws with the same
  tail and different centres;
- whether the tail reading survives where the law's centre is wrong (1258000000).

This test can fail where TOB could not: the model is no longer the stream's own law checked against itself, and the
tail index is a number set by how the reading was taken (d squares to a total), not by the Cauchy. It would not show that
nature uses the beam, nor that the meter is a good estimator of α against Hill's and others (not raced); and W4 is one
band width.

## Data

- LIGO H1 and L1, 1245000000 and 1258000000, 512 s (GWOSC, CC BY 4.0; sha256 as FDD run 1), cached at
  `/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "run tix"; `runs/tix/tix.py`, `runs/tix/run1.txt`)

KXA, KXB and KXC not killed. X1, X2 and X4 held on both segments; X3 held on 1245000000 (0 of 15 out). On 1258000000 two
of X3's centre numbers fell out, reported as the plan said.

- **X1 held on both.** The meter at W4 read α̂ = 1.007, 0.491, 0.909, 1.417, 1.877 on 1245000000 and 0.980, 0.470,
  0.943, 1.363, 1.787 on 1258000000 (T, d1, d2, d3, d4; α = 1, ½, 1, 3/2, 2). Each was in its band and the order was
  d1 < T, d2 < d3 < d4. That is 0.89 to 1.01 of α, against the model's 0.92 to 1.00. On 1258000000 every arm read a little
  under its model median (d3 0.909 of α, d4 0.893), all still in band.
- **X2 held on both.** d2 over T at F0, B2, W2, W4: 1.116, 1.144, 1.109, 1.052 (1245000000) and 1.116, 1.133, 1.092,
  1.019 (1258000000). The centre's √(4/π) = 1.128 at w = 0, closing toward 1 at the widest band, as the closed form says.
  The two laws share a tail and part at the centre, and the beam's band moves it from one reading to the other.
- **X3.** 1245000000: 0 of 15 out; the steady error at F0, B2 and W2 matched the laws' bands for every arm. 1258000000:
  d3's F0 (0.1897 against 0.1825–0.1887) and B2 (0.1721 against 0.1652–0.1704) out, every arm's W4 in. The centre missed
  where FDD found the law's centre off, and the tail read true there: question 3, answered at the size measured.
- **X4 held.** No call inside the loops (5 arms × 4 rules × 500,000 cycles a segment); each float pivot within 1.9·10⁻¹²
  of its exact count.
- **Hold shares (reported).** 1245000000: all in but d4's three (0.251, 0.788, 0.979, each at or one step past the
  band's edge). 1258000000: 11 of 15 out (T's all in; d2's W2 0.593 against 0.596–0.599, d3's W2 0.706 against
  0.711–0.714). The CDFs again, read to 0.1%: on 1258000000 the readings of totals are not F(d, d) near the centre, as
  FDD found.
- **Named risks.** The finite band showed as the plan said: the meter reads under α, by more on 1258000000. Slow
  settling did not move d4 out. The median: the wide band settled off it by up to +0.019 in ln (d4, 1258000000), +0.010
  on the other segment, small against its 0.11 RMS.

What it shows, at the size measured: one register, two comparisons and at most three multiplications a cycle, no stored
sample and no call, read the tail index of five laws whose α runs from ½ to 2, on two segments of LIGO strain, within
0.89 to 1.01 of α, from the band's width alone. The plain beam read the centre (d2 over T at √(4/π)), the wide band the
tail (closing to 1), and on the segment where the law's centre was wrong the centre numbers missed and the tail held.
This could have failed where TOB could not: α was set by how the reading was taken, not by the Cauchy. The resolution is
coarse: the bands run ±10 to 15%, so the meter tells α = ½, 1, 3/2 and 2 apart, not 1 from 1.1. It was not raced
against Hill's estimator or any stored-sample method. The rule is classical (a sign rule with a dead zone); the
reading is ours: the band's width as the dial between the centre and the tail. A reproduction of what the laws predict.
