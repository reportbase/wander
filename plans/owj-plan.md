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

