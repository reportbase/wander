# MBM: the moving byte on a measured stream

*Plan, predictions and kills written 24 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "plan a measured stream"). Of the record only its header, row count and hash had been read. The code was
checked free first (no `plans/mbm-plan.md`, no `runs/mbm/`, no MBM or Jena in SPN or `docs/files.md`). Nothing above the
"Runs" line is edited after a run.*

## The question

MBY run 1 built a byte against a moving stream on the series' own model: a cycle adds a bit after a hold and drops its
finest after a miss, its depth moved by its own count at its own J. It was built to the depth the movement allows, within
half a bit of K = (6σ²)^(−1/4) (Y1, Y2), and the count was the address in every act (Y3). Does a cycle build a byte the
same way on a measured stream, whose movement is not Gaussian, not steady and not chosen?

## The stream

The wind's direction at the weather station of the Max Planck Institute for Biogeochemistry, Jena, every 10 minutes from
2009 to 2016: 420,551 rows (`jena_climate_2009_2016.csv`, as served for the TensorFlow tutorials,
storage.googleapis.com/tensorflow/tf-keras-datasets/jena_climate_2009_2016.csv.zip, sha256 63d75750…8ba5b; not
committed, 13.6 MB; the script takes the zip's path). The direction is a slope, north over east, and its share of the
turn, u = wd/360, is the equal-heat share of that slope: the read's own coordinate, the handover u ↦ 2u, and circular as
the model's u was. One row is one act. The rows are taken in order as they stand; gaps and repeats in the clock are
counted and reported, not mended. The speed (wv; its −9999 entries are bad) is used only in Z4.

## The depth, from the law, on the stream's own movement

MBY's law, written without σ: the settled rate of leaving a slot is π²/(8T), with T the mean acts to leave it from its
middle (for Gaussian steps T = w²/4σ² and the rate (π²/2)(σ/w)², the same). Set equal to the criterion J(K), K = 2ⁿ:
**the cycle's depth is where the stream's own mean time to leave a slot of width 2⁻ⁿ from its middle is
T = π²/(8J(2ⁿ)) ≈ 1.5·4ⁿ acts.** So the depth is predicted from the stream's first passages alone, no step law assumed:
the script measures T(w) on the stream (every 10th act a start, the slot centred on its own u, acts counted until the
stream is half a width away round the circle) at n = 0.25, 0.5, … 10, and finds n_m where T(2⁻ⁿ) crosses π²/(8J(2ⁿ)),
log-linear between grid points, **before the cycle is run.** This is reading the stream to set the threshold, by a rule
fixed here.

The band is MBY's: the bursts after a miss lower the depth by up to a quarter bit, and MBY found 0.09 to 0.42 below. A
stream that jumps rather than diffuses leaves a slot at a rate nearer 1/T than π²/(8T), which would lift the depth by
at most ¼ log₂(π²/8) = 0.08 bit. So [n_m − 0.5, n_m + 0.25].

**Cadences.** The same stream read every 1, 2, 4 and 8 rows (10, 20, 40, 80 minutes), each with its own n_m. A
diffusing direction would lose a quarter bit per doubling of the act; how much this one loses is whatever its T says.

**Settling, worked first.** The credit rule climbs to depth n in Σ 1/J(2ᵏ) acts: 415 at n = 4, 1,660 at 5, 6,641 at 6,
26,562 at 7. The depth is averaged over all acts after the first tenth (42,055 acts at cadence 1, 5,257 at cadence 8),
which covers a climb to 6 bits at the slowest cadence and to 7 at the fastest; an n_m above those is reported as not
settled.

## Predictions

- **Z1 (the depth is the stream's).** At each of the four cadences the cycle's mean depth lies in [n_m − 0.5, n_m + 0.25].
- **Z2 (it follows the stream's movement across cadences).** The slope of the mean depth against log₂ cadence within
  0.05 of the slope of n_m against log₂ cadence (MBY's offset drifted by 0.05 per bit of depth; the cadences span about
  one).
- **Z3 (the count is the address).** In every act at every cadence the cycle's count agrees with whether the direction's
  share at 2ⁿ is the kept slot.
- **Z4 (steadier wind, deeper bits).** At cadence 1, acts split into thirds by the wind's speed (bad speeds left out):
  the mean depth held rises from the calmest third to the middle to the windiest. A direction is steadier in a strong
  wind; the depth should show it.

## Kills

Z1: on a measured stream the depth is not set by the stream's own first passages through the law. Z2: the depth does not
follow the movement across cadences. Z3: a script error. Z4: the depth does not order by the wind's steadiness.

## What it cannot show

One stream from one station; the closure on J a premise with no number in it (OWJ, CFK). The record is read in the
direction's share alone, not as a vector. The law is checked against the stream's own first passages, so it tests the
cycle's mechanism on a real movement, not a prediction of the wind. Eight bits a byte is a machine's convention; the
direction's recorded resolution (reported) bounds the depth from above.

## Runs

### Run 1 (24 Dec 2026)

`python3 -I runs/mbm/mbm.py <zip> | diff - runs/mbm/run1.txt` (9 s). The record: 420,551 rows, 7 clock steps not 10
minutes (2 backwards, 5 gaps), taken as they stand; 18 bad speeds; the direction recorded to 0.01°, 15.1 bits of the
turn. Z1, Z3 and Z4 held; **Z2 killed**.

- **Z1 held.** n_m 2.115, 1.873, 1.647, 1.433 at cadences 1, 2, 4, 8; depth found 1.871, 1.735, 1.619, 1.518, offsets
  −0.24, −0.14, −0.03, +0.09, all inside [n_m − 0.5, n_m + 0.25].
- **Z2 killed.** Slope against log₂ cadence: depth found −0.118, n_m −0.227, a difference of 0.110 against 0.05 allowed.
  The offset rose steadily with the cadence; the plan allowed a jumping stream 0.08 bit of lift in all, and this is 0.33
  across the four.
- **Z3 held.** The count was the address in every act at every cadence (788,534 acts).
- **Z4 held.** Mean depth 1.48, 1.86, 2.28 bits in the calmest, middle and windiest thirds (cuts 1.23 and 2.43 m/s).

Seen after, not predicted: the stream does not diffuse. The time to leave a slot from its middle falls by about 2^1.3
for each halving of the slot, not 4 (from n = 2 to 2.25 at cadence 1: 31.8 to 25.3 acts), at every cadence: the
direction jumps, as a vane does in light air. The cycle missed 1.50 to 1.57 times its own J, against MBY's 1.00 to 1.21:
the misses come in bursts. Coarse bits outlast fine ones by less than MBY found (bit 1 lived 15 acts, bit 2 9, at
cadence 1). Why the offset rises with the cadence is not worked out here.

**What it shows.** On a measured stream the cycle builds its bits to the depth the stream's own first passages set,
through MBY's law, at each of four cadences, deeper in a steadier wind, the count exactly the address; how that depth
moves across cadences is not what the law gave. The wind's direction at Jena, read every 10 minutes, holds about two
bits, a quadrant: never more than five, never a byte. A byte would need the direction to take about 1.5·4⁸ ≈ 98,000
acts, near two years, to leave a 1/256 slot from its middle.

**What it is not.** One stream from one station, read in its share alone; the threshold set from the stream's own first
passages, so the run tests the cycle's mechanism on a real movement, not a prediction of the wind; the closure on J a
premise.


### Run 2: predictions (24 Dec 2026, Tom, of working out why the depth moves less across cadences than the law gave: "yes"; written and committed before the run)

**Worked from run 1's output alone** (no new reading of the stream): at the depth found, the cycle's miss rate,
(misses/J)·J(2ᵐ), over the law's rate there, π²/(8T(2⁻ᵐ)), is 2.59, 2.06, 1.64, 1.33 at cadences 1, 2, 4, 8. MBY's
Gaussian cycle at a like depth (σ = 10⁻², 2.59 bits) gave 1.53. With T going as w^1.2 here, the depth moves by
−log₂(ratio)/(2 + 1.2) for a ratio, so a ratio halving from cadence 1 to 8 lifts the depth found against n_m by about
0.3 bit: the 0.33 seen. So Z2's gap is the cycle missing more than the law at short cadences, the excess fading as the
act lengthens.

**The reading to test.** A vane's direction jitters about a heading: a step one way is followed by one back. When the
cycle's slot edge lies near the stream, the jitter carries it across and back, act after act, misses the law's first
passage from the middle does not count. Over a longer act the jitter is averaged into the heading's own wander and the
steps lose their memory. If so, the excess is in the order of the steps, not in their sizes: rebuilt from the same
one-act steps in shuffled order, the stream should lose the excess, and the law should follow it across cadences.

- **X1 (the steps jitter).** The lag-1 correlation of the one-act steps (round the circle) is negative, and at cadence 8
  (steps of 8 rows) smaller in size than at cadence 1.
- **X2 (the misses re-cross).** The share of the cycle's misses (after the first tenth) that come within 3 acts of its
  previous miss falls from cadence 1 to 2 to 4 to 8.
- **X3 (the order is the cause).** On the stream rebuilt from its own one-act steps in shuffled order (five shuffles,
  the first direction kept; the same steps, their order lost), with n_m from the surrogate's own first passages by run
  1's rule: the slope of the depth found against log₂ cadence within 0.05 of n_m's (Z2's test, mean over the shuffles),
  and every cadence and shuffle in Z1's band.
- **X4 (the excess is gone).** On the shuffled stream the cycle's miss rate over the law's rate at the depth found lies
  between 0.8 and 1.6 at every cadence (mean over shuffles): 8/π² for memoryless jumps times bursts of at least 1, up to
  MBY's 1.53 for Gaussian steps.

Kills: X1, the steps do not jitter; X2, the misses do not re-cross less over longer acts; X3 or X4, the excess is not in
the order of the steps (then in their sizes, or in the cycle). Script `runs/mbm/mbm2.py`, output `run2.txt`; the same
zip.


### Run 2 (24 Dec 2026)

`python3 -I runs/mbm/mbm2.py <zip> | diff - runs/mbm/run2.txt` (28 s). **X1, X2 and X3 killed; X4 held.** The reading
that the vane jitters about a heading is wrong; the excess is in the order of the steps all the same.

- **X1 killed.** The one-act steps' lag-1 correlation is negative, −0.068, but at cadence 8 it is −0.138, larger, not
  smaller.
- **X2 killed.** The share of misses within 3 acts of the last rises with the cadence, 0.559, 0.587, 0.611, 0.631, not
  falls.
- **X3 killed.** On the shuffled steps the slope gap is +0.079 (+0.075 to +0.083 over five shuffles) against +0.110
  recorded, not within 0.05; and the offsets, +0.24, +0.33, +0.41, +0.47, leave Z1's band above at cadences 2 to 8. The
  shuffled stream is far shallower (n_m 1.34 to 0.63) and its slots as wide as its steps.
- **X4 held.** On the shuffled steps the cycle misses 0.97, 0.89, 0.83, 0.82 times the law's rate, inside 0.8 to 1.6,
  against 2.59 to 1.33 recorded. The excess is gone when the order is.

Seen after (`spells.py`, `spells.txt`): the step sizes cluster. The correlation of |step| with the next is +0.43 at
cadence 1 (+0.37 at 8), +0.22 six acts on, +0.09 thirty-six on: spells of jittery direction in light air and steady
direction in wind, hours long, as Z4 showed from the speeds. What shuffling takes away is these spells, not a jitter
about a heading. A reading, not tested: the law's T is a mean over starts, long in steady spells, so π²/(8T) is near the
rate of the steady spells; the cycle misses at the average of the rates, which the jittery spells dominate. Why the
excess fades as the act lengthens is not worked out, nor why on independent steps the depth lies above the law at a bit
or less.

**What it shows.** Z2's gap is the cycle missing 2.6 to 1.3 times the law's rate on the wind as recorded, and that
excess is in the order of the steps: with the same steps shuffled it goes (X4). It is not a jitter about a heading (X1,
X2). The steps come in spells of size, which a single mean time to leave a slot does not carry. Shuffling did not mend
the slope (X3): at a bit or less, with slots as wide as the steps, the law runs off on independent steps too.


### Run 3: predictions (24 Dec 2026, Tom: "plan the spells test"; written and committed before the run)

**The law written over spells.** Run 2 found the wind's step sizes coming in spells, hours long, and the excess of
misses over the law going when the steps are shuffled. The law took one mean time to leave a slot, T, over all starts.
Written over spells, each spell k (a share p_k of the acts) has its own T_k(w) and rate r_k = π²/(8T_k). The spells are
classed by the wind's speed at the act, the variable Z4 used: thirds of the speeds over the record (bad speeds left
out), measured, not taken from the direction. At each cadence the script measures T_k(2⁻ⁿ) from the starts (every 10th
act) whose speed lies in class k, the stream followed on across class changes, on run 1's grid.

**Two limits, worked.** If the spells change faster than the cycle settles, it misses at the average of the rates, R(n)
= Σ p_k r_k(n), and settles where R meets J: **n_s**. If they are slow, it settles in each at its own **n_k**, where r_k
meets J, and its mean depth is **n̄ = Σ p_k n_k**. Near a depth the found n goes as −log₂(rate)/(2 + a), so by Jensen's
inequality n_s ≤ n̄ ≤ n_m: averaging the rates sits below averaging their logs, which sits below run 1's rate from the
mean T. The cycle settles to depth 2 in 25 to 100 acts and the spells last tens of acts (|step| correlation +0.22 six
acts on, +0.09 at thirty-six), so it is between the limits. With MBY's bursts lowering the depth by up to a quarter bit
and jumps lifting it by up to 0.08, the band is **[n_s − 0.25, n̄ + 0.08]**.

- **S1 (the spells carry the excess).** At each cadence the cycle's miss rate, (misses/J)·J(2ᵐ) at the depth found m,
  over the spell-written rate R(m), lies in [0.8, 1.6], X4's range (memoryless jumps 8/π² times bursts of at least 1, up
  to MBY's 1.53); run 1's ratio was 2.59 to 1.33.
- **S2 (the depth lies between the limits).** At each cadence the depth found lies in [n_s − 0.25, n̄ + 0.08].
- **S3 (each spell its own depth).** At cadence 1 the cycle's mean depth over the acts in each speed third lies in [n_k
  − 0.5, n_k + 0.25] (MBY's band about the slow limit for that third).

Kills: S1, the speed's spells do not carry the excess (the spells are in something the speed does not class, or the
reading is wrong); S2, the depth does not lie between the two limits; S3, a spell's depth is not set by its own first
passages. Run 2 left the law running off at a bit or less on independent steps (X3); at cadence 8, n_m was 1.43 and the
found depth above it, so S2 is least sure there. Script `runs/mbm/mbm3.py`, output `run3.txt`; the same zip.


### Run 3 (24 Dec 2026)

`python3 -I runs/mbm/mbm3.py <zip> | diff - runs/mbm/run3.txt` (8 s). Speed thirds cut at 1.23 and 2.43 m/s, as Z4. **S1
and S3 held; S2 killed at cadence 8.**

- **S1 held.** Written over the speed's spells, the cycle's miss rate over the law's is 1.58, 1.39, 1.22, 1.07 at
  cadences 1, 2, 4, 8, inside [0.8, 1.6] (the first by 0.02), against 2.59, 2.06, 1.64, 1.31 from the mean T. The spells
  take up most of the excess.
- **S2 killed at cadence 8.** n_s 1.891, 1.696, 1.515, 1.350; n̄ 2.022, 1.804, 1.600, 1.405; depth found 1.871, 1.735,
  1.619, 1.518. Cadences 1, 2 and 4 lie in [n_s − 0.25, n̄ + 0.08]; cadence 8 lies 0.033 above, where the plan said S2
  was least sure. The ordering n_s ≤ n̄ ≤ n_m held at every cadence.
- **S3 held.** At cadence 1 the depth held by third, 1.483, 1.855, 2.277, lies within each third's band about its own
  n_k, 1.622, 2.045, 2.402 (0.12 to 0.19 below, the side the bursts push).

Seen after: measured from n_s, the depth found is −0.020, +0.039, +0.104, +0.168, a slope of +0.063 per doubling of the
act, against Z2's +0.110 from n_m. The shuffled steps of run 2, with no spells, gave +0.079 (X3). So the spells take up
about the part of Z2's gap that the order of the steps carried, and what is left is about the drift the law shows at a
bit or less on independent steps, not worked out. A correction: run 2's cadence-8 ratio, 1.33, read T at the grid's last
point, 1.50, below the depth 1.518; read from the next point it is 1.31, as here.

**What it shows.** The wind's spells, classed by its speed, carry the excess of misses: with the law written over them,
each third's time to leave a slot its own, the cycle misses within the range the law allows at every cadence (S1), each
third holds near its own depth (S3), and the depth found lies between the fast-spell and slow-spell limits at three
cadences of four (S2). A moving byte's depth follows the stream's movement spell by spell; one mean movement for a whole
stream sets it too deep, by the spread of the spells.

