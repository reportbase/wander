# OWJ: two streams, the criterion the cycle's own J (held with R1809's premise, not ruled)

*Written 24 December 2026 (Claude), on Tom's "a dynamically discovered j seems an interesting way to synchronize the
discreet and continuous. with no free parameters, and relation space than naturally could find the Nexus between two
continuous streams."; of the run offered, "plan the run". An internal working document (R1203). Predictions written and
committed before the script. The word "judge" is not used (23 Dec 2026).*

## The question

The balance finds where two streams are level with no size known (R1753, R1755), and a cycle finds how finely to hold
a thing from its own count (R1809, §4 "If a thing is written in levels"). One number is still chosen: the criterion,
how often a write may miss, and the K found goes as about 0.23 over it (CFK run 1). Can the criterion be the cycle's
own J, so that a write may miss as often as its read already misses of the whole, and nothing numeric is chosen? No read
notices its own J (R1804), so misses within it are within the distortion the read already carries. That closure is a
premise put in, with no number in it; this run asks what K it gives and whether a cycle settles there.

## The setting

Two continuous streams, a and b, their relation a place on the ring (the quarter turn joined, home to the horizon to
home; the angle is the writer's, R1697). Their sizes never enter: the cycle reads only how they stand. Each act the
relation drifts by a step drawn even about nothing, Gaussian with spread σ in turns of the ring (σ the streams', not the
cycle's).

The cycle, each act:
1. **Write** at K: read the relation in K slots about the pivot, the pivot an edge (the slots laid about the kept middle,
   as the handover lays them), keep the slot it lies in, and move the pivot to that slot's middle. The kept middle is where the
   two streams stand level about the read to within a slot: the cycle holds their nexus with its read.
2. The streams drift.
3. **Count**: read at 2K about the pivot; the leftover by home is a hold (the write still holds the streams), else a miss.
4. **Move K** by the count alone, in quarter bits (2^(1/4)): a miss, a step coarser; a hold, q/(1 − q) of a step finer.
   Here a finer K misses more, since a narrower slot is left sooner: the cycle settles at the finest K that holds at q.

The criterion q is either chosen (1/5, 1/10) or **the cycle's own J at the K it is using, q = J(K) = 1 − sinc²(π/2K)**.

## The argument

With the relation even over the kept slot and a drift small beside a slot, a miss is the drift carrying it out of its
slot: P(miss) = E|step| · K = √(2/π) σ K = 0.798 σ K.
- **A chosen q:** the cycle settles where 0.798 σ K = q, K = q/(0.798 σ): K as 1/σ, slope −1. Classical: an adaptive
  quantizer tracking a drifting signal (adaptive delta modulation, Jayant 1970).
- **q = J(K):** the cycle settles where 0.798 σ K = J(K) ≈ π²/(12K²), so K³ ≈ π²/(12 · 0.798 σ) = 1.03/σ: **K as
  σ^(−1/3)**, set by the streams' drift alone. Solved exactly: K = 10.09, 21.76, 46.89 for σ = 10⁻³, 10⁻⁴, 10⁻⁵, the
  miss rate then 0.0081, 0.0017, 0.00037.

The −1/3 is the closure's: J falling as 1/K² against a miss rate rising as K. A chosen criterion gives −1.

## Measured

Python, numpy, floats, the five seeds of a setting run side by side. Chosen q: 400,000 acts; q = J(K): 2,000,000 acts.
Settled values over the last half (K geometric), then the mean over five seeds.

## Predictions

- **H1.** Chosen q = 1/5 and 1/10 at σ = 10⁻³ and 10⁻⁴: K found within 15% of q/(0.798 σ) (250.7, 2,506.6; 125.3,
  1,253.3), and the slope in σ within [−1.05, −0.95] at each q.
- **H2.** q = J(K) at σ = 10⁻³, 10⁻⁴, 10⁻⁵: K found within 10% of 10.09, 21.76, 46.89.
- **H3.** q = J(K): the slope of log K against log σ within [−0.38, −0.29].
- **H4.** q = J(K): the settled miss rate within 25% of J at the K found, at each σ: the cycle misses as often as its
  read's own distortion.
- **H5.** The 2K count agrees with whether the relation is still in the kept slot in every act (an identity).

**Kills.** H1 killed: the tracking cycle does not follow the drift law, and nothing after it can be read. H2 or H3
killed: the J closure does not give K from the drift alone as argued. H4 killed: the cycle does not settle at its own
J. H5 killed: the count is not the cycle's own.

**What it cannot show.** Every check is on the series' own model, a drift put in. The closure is a premise; a run that
holds shows only that a cycle can settle there with nothing numeric chosen, not that anything in the world does. The
pieces are classical (adaptive delta modulation; the staircase, Levitt 1971); the closure, the criterion taken from J,
is to be searched before anything is called new (R1806).

## Runs

## Searched: has a criterion taken from J been written before? (24 Dec 2026)

*Tom: "yes", to searching it. Four web searches, thin, one each; references not opened, snippets only.*

- **The balance of two errors is classical, and so is the form of the exponent.** A finite difference takes the step
  where truncation error, falling with the step, meets rounding error, rising as it shrinks: the step goes as ε^(1/2)
  for a forward difference, ε^(1/3) for a central one, ε^(1/(k+2)) in general. A delta modulator's step lies between
  granular noise, growing with the step, and slope overload, growing as it shrinks, the best just short of overload.
  OWJ's balance is one of these: the misses, growing with K, against J, falling as K⁻². Its exponent, α/(α + 2), has the
  same form as ε^(1/(k+2)): any power balanced against K⁻² gives it.
- **Adaptive schemes reach a balance from their own bits.** Continuously variable slope delta modulation widens its step
  after runs of like bits and narrows it otherwise; zooming quantizers for networked control widen and narrow their bins
  to follow the state (Keeler, Linder and Yüksel); a single-bit tracker of a Wiener process trades bits against delay
  (Cosandal, Liyanaarachchi and Ulukus 2025). Each has its own rule and constants; none found sets its allowed miss rate
  to its own read's distortion.
- **Classically the balance is computed, or its constants are chosen.** A finite difference needs the function's higher
  derivatives, so a practical method aims at a chosen ratio of the two errors rather than equality (Curtis and Reid, as
  the R package `pnd` describes it). And the classical best is where the sum of the two errors is least, which for power
  laws is not where they are equal: equality is within a constant factor of the best.

**The verdict.** Not found on a thin search: a cycle that reaches the balance from its own count alone, its criterion
read from its own J, so that no constant is chosen. The balance itself, and the form of its exponent, are classical. So
what OWJ shows can be called new only as an assembly, on a thin search (R1806), and a deeper search in adaptive
quantization (Jayant and Noll 1984, not opened) is the likeliest place to find it written. Two cautions go with it. A
miss rate and J are not the same kind of quantity: one is how often a write fails, the other how much of the whole a
read misses, and setting them equal is the premise. And equality is not the least total error; it is a balance, not an
optimum.


### Run 1 (24 Dec 2026)

`python3 -I runs/owj/owj.py | diff - runs/owj/run1.txt` (80 s). H1, H4 and H5 held; **H2 and H3 killed**.

- **H1 held.** A chosen criterion: K found 250.4 and 2,499.1 at q = 1/5 (0.997 to 0.999 of the law), 112.6 and 1,126.7
  at 1/10 (0.90 of it), slope in σ −0.999 and −1.000.
- **H2 killed.** With q = J(K) the K found was 13.09, 39.15, 126.65 against 10.09, 21.76, 46.89 predicted: 1.30, 1.80,
  2.70 times, further off the smaller the drift.
- **H3 killed.** The slope of log K against log σ was −0.493, not −1/3.
- **H4 held.** The cycle missed 0.00523, 0.00059, 0.00005, against J at the K found 0.00479, 0.00054, 0.00005: 1.06 to
  1.09 times. It settles at its own J.
- **H5 held.** The 2K count agreed with the relation still in the kept slot in all 38,000,000 acts.

**Why H2 and H3 failed (seen after, not predicted).** The argument's miss law, 0.798 σ K, is right at a fixed K
(`runs/owj/bursts.py`: 0.01034 against 0.01037, 0.00294 against 0.00311, 0.00117 against 0.00101), but there half the
misses come within ten acts of the last (0.48 to 0.49): a relation that has just crossed a slot's edge sits at it and
crosses again. A cycle that moves its K after a miss re-lays its slots, and the relation is no longer at an edge, so
those re-crossings are lost and its misses go as first passages, the time a drift takes to cross a slot, about σ²K²
rather than σK (traced in one staircase at σ = 10⁻⁵: no miss at all at most Ks it used, where the fixed-K law gives
0.0006 to 0.0014). Against J ≈ π²/(12K²) that gives K⁴ proportional to 1/σ², K as σ^(−1/2), as the −0.493 found. That is
a reading after the data, to be predicted before it is believed: a run 2 would write the first-passage law down first
and test its slope and constant.

**What survives.** H4: a cycle whose criterion is its own J settles there, missing as often as its read's own
distortion, with nothing numeric chosen, and the K it finds is set by the streams' drift alone. The exponent that drift
sets is not the one argued; on the reading after, it is the cycle's own re-laying that makes it −1/2. So "no free
parameter" holds in this model as a premise with no number in it (the criterion is its own J), and the law K follows is
the cycle's, not only the drift's. All on the series' own model, a drift put in.


### Run 2: predictions (24 Dec 2026, Tom: "plan run 2"; written and committed before the run)

**The question.** Run 1's reading after the data: a cycle that moves its K after a miss re-lays its slots, so the
relation is no longer at an edge, the re-crossings that make half the misses at a fixed K are lost, and its misses are
first passages, the time a drift takes to cross a slot. Run 2 writes that law down first and tests it where run 1 did
not look.

**The first-passage law.** For a drift whose steps follow a symmetric stable law of index α and scale σ (α = 2 the
Gaussian, α = 1 the Cauchy), the mean time to leave an interval of width w goes as (w/σ)^α, so a cycle that is re-laid
fresh after each miss misses at a rate proportional to (σK)^α. With its criterion its own J ≈ π²/(12K²):

  (σK)^α ∝ K⁻², so **K ∝ σ^(−α/(α+2))**: −1/2 for the Gaussian, −3/7 = −0.429 for α = 3/2, −1/3 for the Cauchy.

Run 1's −1/3 came from the crossing law, which is what a Cauchy drift would give either way; the Gaussian's −1/2 is the
first-passage law's alone. For the Gaussian the constant is set from run 1: c σ²K² = J(K) with c = 28.0, 35.0, 32.0 at
the three drifts, taken as 32, gives K = 23.11 at σ = 3 × 10⁻⁴ and 73.10 at 3 × 10⁻⁵, drifts run 1 did not use.

**Measured.** As run 1 (the same cycle, the criterion its own J; 2,000,000 acts, five seeds side by side, the last half
settled), with three drift laws: the Gaussian (σ its spread) at σ = 10⁻³, 3 × 10⁻⁴, 10⁻⁴, 3 × 10⁻⁵, 10⁻⁵; the stable
law of index 3/2 and the Cauchy (σ their scale; Chambers, Mallows and Stuck 1976) at 10⁻³, 10⁻⁴, 10⁻⁵. Misses within
ten acts of the relation's previous miss are counted.

**Predictions.**
- **I1.** The slope of log K against log σ over 10⁻³ to 10⁻⁵: Gaussian within [−0.56, −0.465]; index 3/2 within
  [−0.465, −0.385]; Cauchy within [−0.385, −0.28]. The three in that order, steepest the Gaussian.
- **I2.** Gaussian at σ = 3 × 10⁻⁴ and 3 × 10⁻⁵: K within 10% of 23.11 and 73.10.
- **I3.** Gaussian: the share of misses within ten acts of the relation's previous miss below 0.05 at every σ (at a fixed
  K it is 0.48 to 0.49, `bursts.txt`).
- **I4.** Every law and σ: the settled miss rate within 25% of J at the K found.
- **I5.** The 2K count agrees with the relation still in the kept slot in every act.

**Kills.** I1 killed: the exponent is not the drift law's α/(α + 2), and the first-passage reading is wrong. I2 killed:
the constant does not carry to drifts it was not set on. I3 killed: the re-crossings are not what the cycle loses, and
the reading's cause is wrong even if its slope holds. I4 killed: the cycle does not settle at its own J under every law.

**What it cannot show.** The drift laws are put in, and every check is on the series' own model. The first-passage
exponents are classical (mean exit times of stable processes; Getoor 1961); what is tested is that a cycle setting its
criterion by its own J inherits them.

### Run 2 (24 Dec 2026)

`python3 -I runs/owj/owj2.py | diff - runs/owj/run2.txt` (3 min 42 s). All five held.

- **I1 held.** Slopes of log K against log σ: Gaussian −0.479 (−1/2 predicted), index 3/2 −0.410 (−0.429), Cauchy −0.320
  (−1/3), in the order predicted. Each runs 0.01 to 0.02 shallower than the law, the same way at every index (not
  explained).
- **I2 held.** The Gaussian constant set on run 1 carried to drifts it was not set on: K 23.10 against 23.11 at σ = 3 ×
  10⁻⁴, 72.80 against 73.10 at 3 × 10⁻⁵ (0.996 to 0.999).
- **I3 held.** Gaussian: misses within ten acts of the previous miss 0.038 at σ = 10⁻³ and 0.000 at the four smaller
  drifts, against 0.48 to 0.49 at a fixed K. (The heavier drifts keep some at their largest σ, 0.141 at index 3/2 and
  0.227 Cauchy, where the K found is 6 to 9.)
- **I4 held.** The cycle missed 1.08 to 1.11 times J at the K found, under every law and drift.
- **I5 held.** The 2K count agreed with the relation still in the kept slot in all 110,000,000 acts.

**What it shows.** Run 1's reading after the data, written down first, held: a cycle whose criterion is its own J is
re-laid after each miss, so its misses are first passages, and the K it settles at goes as σ^(−α/(α+2)) for a drift of
stable index α, the exponent the drift's law sets (−1/2, −3/7, −1/3), the constant carried to drifts it was not set on.
So with nothing numeric chosen the K a cycle finds is fixed by two things: the drift of the streams it holds, physics',
and its own way of moving its K, the cycle's. The Gaussian at σ = 10⁻⁵ found 118.7 here and 126.7 in run 1 on other
seeds: five seeds give K to about 6%.

**What it is not.** The drift laws are put in, and every check is on the series' own model. The exit-time exponents are
classical (Getoor 1961) and the staircase is classical (Levitt 1971); what is the series' here is the criterion taken
from J, and with it no number chosen. Whether a criterion taken from J has been written before is not searched (R1806).

