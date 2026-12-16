# ENS: the parallax index on an endless stream

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "yes, write it and then run it.", to the index on a stream with no end). The code was checked free first (no
`plans/ens-plan.md`, no `runs/ens/`, no ENS in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

PBY run 1 laid the parallax index on one LIGO segment of 512 s, about 2 million slopes. Each slope got its exact
equal-heat address from moved pivots, and the slots filled as evenly as chance allows, with every edge fixed from K alone
before any value was read. PIW run 1 then found that edges taken from one stream's data carry that sample's chance into
the other stream.

That was on a fixed sample. The claim is about a stream with no N (R1658, R1666): K geometry costs the same whatever N,
and its edges never need rebuilding, while an index balanced on data must see the whole, or settle for a sample, and
keep the sample's error. The question here is whether that holds as N grows two thousandfold on one measured stream:

1. **No N.** At K = 2¹⁶ the parallax index stays as even as chance allows at every N from 2²⁰ to the whole stream,
   about 2²⁶, with no rebuild and the same work per value.
2. **The rival keeps its sample's error.** An index balanced on the stream's first 2²⁰ values, its edges then fixed,
   stops improving as N grows: its shortfall levels at the sample's chance.
3. **Drift.** LIGO's noise changes over hours. The stage's edges are fixed and the paint is not, so the place this can
   fail is a segment whose slopes lean from the stage.

A reproduction: a radix tree on a known CDF against one built from a sample (bucket sort with a known distribution,
Knuth vol. 3, §5.2; the sample's error as Miller's bias on the sample). The reading, an index of moved pivots that
needs no N, is ours.

## Known beforehand

- PBY run 1: on LIGO 1245000000 (2,080,768 slopes) the parallax address equals the equal-heat reference at 8, 16 and 24
  bits on every slope, address order is slope order, and the shortfall at K = 2¹⁶ is 0.02284 bits against Miller's
  0.02272.
- PIW run 1: edges from one stream's data, sent to another, double the lookup shortfall; the stage's edges add none.
- Miller (1955): the plug-in entropy of N draws from K equal slots falls short of log₂ K by about (K − 1)/(2N ln 2).
  At K = 2¹⁶ that is 0.04508 bits at N = 2²⁰, 0.002818 at 2²⁴ and 0.000704 at 2²⁶. The formula is first order and
  is used only where the mean load is 16 or more.
- Edges set at the quantiles of a sample of M values miss the true equal-heat edges by the sample's own scatter. Their
  slots' true shares then differ from 1/K, and that adds about (K − 1)/(2M ln 2) to the shortfall, whatever N. At
  M = 2²⁰ that is 0.0451 bits.

## Data

LIGO, the open data at 4096 Hz from GWOSC (CC BY 4.0), H1 and L1, 32 contiguous segments of 512 s from GPS 1245000000
(to 1245016384, 4.55 hours). Each segment is fetched, whitened and scaled as in FDD and PBY (`fetch`, `white`, `iqr`
taken by name from `runs/fdd/fdd.py`), and the slopes are s = |L/H|. That scaling sees each segment whole; the stream's
index does not. A segment GWOSC cannot serve is skipped and named. The first segment must match FDD's sha256s
(H1 9cd4d190…, L1 9bf16e37…). The cache is `/tmp/bit-cache`, outside the repository and not committed. The other
segments' sha256s are recorded in the run.

The stream is the segments in time order, slope by slope, as they arrive.

## The indexes

- **The parallax index**, K = 2¹⁶: each slope's address from 16 reads, each read from a moved pivot at the equal-heat
  middle of the slot kept so far, by roots alone (PBY's `parallax`). Edges fixed from K alone. No pass over the data.
- **The sample-edge index**, K = 2¹⁶: the edges at the quantiles of the first M = 2²⁰ slopes, then fixed.
- **Reported beside them**: equal steps in ln s between the first M slopes' smallest and largest values (PBY's rival);
  and a balanced index rebuilt at each doubling of N, which is even by construction. For that one, the values it
  re-sorts are counted.

Loads are counted at each checkpoint N = 2²⁰, 2²¹, …, 2²⁶ and at the whole stream.

## Predictions

- **E1 (no N).** The parallax index's shortfall from 16 bits is at most twice Miller's at every checkpoint from 2²⁰ to
  the whole stream.
- **E2 (the sample's error stays).** At the whole stream the sample-edge index's shortfall is at least 4 times the
  parallax index's.
- **E3 (drift).** In at least 90% of the segments taken alone (about 2 million slopes each), the parallax index's
  shortfall is at most twice Miller's.
- **E4 (the addresses).** Every slope's parallax address equals the slot found by searching the 65,535 equal-heat edges
  built by PBY's recurrence, but for values lying exactly on an edge, which go up in both.
- **Reported, not predicted:**
  - the shortfalls of all four indexes at each checkpoint;
  - the largest and smallest loads against the mean;
  - each segment's median slope and its shortfall, so drift can be seen;
  - the rebuilt index's values re-sorted;
  - the work per slope, in reads and roots, and seconds.

## Kills

- **KE1:** the parallax index's shortfall above twice Miller's at any checkpoint from 2²⁰ to the whole stream.
- **KE2:** the sample-edge index's shortfall at the whole stream below 4 times the parallax index's.
- **KE3:** fewer than 90% of the segments within twice Miller's.
- **KE4:** any slope off an edge whose parallax address differs from the edge search's.

## Runs

- **Run 1** (16 Dec 2026; `runs/ens/ens.py`). **Stopped by my code, no verdict.** Segment 0 reproduced PBY (2,080,768
  slopes, shortfall 0.02284 against Miller's 0.02272, the sha256s FDD's). Segment 1 (GPS 1245000512) was served with a gap:
  H1 has 1,339,392 of its 2,097,152 samples NaN, the detector out of observing for most of it. Whitened, every slope came
  out NaN, the script dropped them all, and it divided by zero on an empty segment. The plan's rule ("a segment GWOSC
  cannot serve is skipped and named") meant a segment with no usable data, and my code read it only as a failed fetch.
- **Run 2** (to be run; predictions E1–E4 and kills KE1–KE4 unchanged): a segment with any NaN in H1 or L1 is skipped and
  named, as not served. Whether enough segments remain is reported; the checkpoints are counted only up to the N reached.
- **Run 2** (16 Dec 2026; `runs/ens/ens.py`, `runs/ens/run2.txt`). **Void by my set-up.** The stretch I chose holds one
  usable segment: segment 0 (2,080,768 slopes, ratio to Miller's 1.01, as PBY); in segments 1 to 6 H1 is NaN (out of
  observing), and GWOSC serves nothing for 7 to 31. The stream reached 2²⁰, not 2²⁶, so E1 to E3 were not tested. E4 held
  (0 addresses differing from the edge search). KE2 reads killed in its letter (the sample-edge index 0.02205 against the
  parallax index's 0.02284), but the rival's edges were taken from half of the same 2 million slopes it was scored on: E2
  was written for a stream 64 times its sample, which this was not.
- **Run 3** (to be run; predictions E1–E4 and kills KE1–KE4 unchanged): the stretch chosen from GWOSC's timeline alone,
  before any slope of it was read: the longest O3a stretch with both H1_DATA and L1_DATA, GPS 1243393026 to 1243509652
  (32.4 hours); 32 segments of 512 s from GPS 1243394048. A segment with a gap is still skipped and named. The first
  segment's sha256 check (FDD's segment) does not apply; every segment's sha256s are recorded.
- **Run 3** (16 Dec 2026; `runs/ens/ens.py`, `runs/ens/run3.txt`). **None killed**: KE1, KE2, KE3, KE4 not killed.
  - **The stream.** All 32 segments served, none with a gap: 66,584,576 slopes, 4.55 hours, GPS 1243394048 to 1243410432.
    Each segment's sha256s are in the run's output.
  - **E1 held.** The parallax index's shortfall from 16 bits is Miller's at every checkpoint, the ratio 1.00 or 1.01 from
    2²⁰ to the whole stream: 0.045378 at 2²⁰ (Miller 0.045084), 0.002836 at 2²⁴ (0.002818), 0.000715 at the whole stream
    (0.000710). The loads close in on the mean as N grows (largest 2.13, 1.27, 1.13 times the mean; smallest 0.19, 0.75,
    0.87). There were no rebuilds, and the work was the same for every slope: 16 reads, 16 roots, 0 transcendental calls,
    38 s for all 67 million.
  - **E2 held.** The sample-edge index stops improving: 0.0220 at 2²¹, 0.0386 at 2²³, 0.0437 at the whole stream,
    levelling at the sample's own chance (0.0451). At the whole stream it falls short 61.2 times as far as the parallax
    index. Its shortfall grows at first, because its own sample is diluted as the stream outgrows it.
  - **E3 held.** 32 of 32 segments, taken alone, lie within twice Miller's, their ratios 0.99 to 1.02. The segments'
    median slopes run from 0.9985 to 1.0022: over 4.5 hours LIGO's slopes stayed on the stage's corner.
  - **E4 held.** No slope's parallax address differs from the edge search (none lies on an edge).
  - **Reported.** Equal steps in ln s set by the first million's extremes fall 2.11 bits short throughout. A balanced
    index kept even by rebuilding at each doubling re-sorts 132,644,864 values over the stream (1.99 a slope, more if kept
    even between doublings); the parallax index re-sorts none.
  - **What it shows.** On a measured stream growing 64 times past its first checkpoint, the parallax index, its edges
    fixed from K alone before any value arrived, stays exactly as even as chance allows at every N, with the same work
    per value and nothing rebuilt: it needs no N (K geometry). An index balanced on data has two ways to go. It can fix
    its edges from a sample, and then it keeps that sample's error for ever (here 61 times the parallax index's by the
    end). Or it can rebuild as N grows, and then it must see the whole again each time (N geometry). The stream gave the
    stage's index no reason to fail: the segments' slopes stayed Cauchy about the corner for 4.5 hours. A stream whose
    paint leans from the stage would show in E3's ratios; this one did not.
  - A reproduction: bucket sort with a known distribution against one built from a sample (Knuth vol. 3, §5.2), the
    sample's error as Miller's bias. The reading, an index of moved pivots that needs no N, is ours.

### Run 4: a stream that leans (predictions and kills written 16 December 2026, before its script and before its readings were taken; Tom: "yes, write it and run it")

Run 3's stream gave the stage no reason to fail: LIGO's slopes stayed Cauchy about the corner. Run 4 feeds the same
index a stream whose paint leans from the stage by a known amount, to see what K geometry costs when the paint is not the
stage's, and where an index balanced on data wins instead.

- **The stream.** The same 32 segments as run 3 (GPS 1243394048 on, the same files from the cache, the same whitening and
  scaling), read as FDD's ratios of totals: s = (sum of d squares of H) / (sum of d squares of L), over consecutive
  blocks of d samples. For equal-scale normal noise this is F(d, d), the exchange-symmetric law
  f_d(s) = s^(d/2 − 1)(1 + s)^(−d) / B(d/2, d/2). Two arms:
  - d = 2 (Bayes–Laplace, FWD's split): about 33.3 million values;
  - d = 6: about 11.1 million values. Its totals concentrate at the corner.
  The same indexes as run 3, at K = 2¹⁶: the parallax index (edges from K alone), and the sample-edge index (the
  quantiles of the arm's first M = 2²⁰ values, then fixed). Checkpoints at 2²⁰, 2²¹, … up to the N reached, and the whole arm.
- **The model's lean**, computed before writing from f_d alone at the 2¹⁶ equal-heat edges (PBY's recurrence, scipy's
  regularized incomplete beta, float64): D₁₆ = 0.032286 bits for d = 2 and 0.217223 for d = 6. At depth 8 these give
  FDD's table (0.03228, 0.21718).
- **Known beforehand.**
  - FDD run 1 on 1245000000 found the data's leans within 1.1% (d = 2) to 6.7% (d = 4) of the model, with d ≥ 3 leaning under.
  - On 1258000000, d = 2 leaned 9% over and d = 3 and 4 up to 8% under from depth 4 on.
  - Plug-in shortfall is about the lean plus Miller's bias.
  - The sample-edge index's floor is its sample's chance, (K − 1)/(2M ln 2) = 0.0451 bits, whatever the law. Run 3
    measured 0.0437 at a stream 64 times its sample.

Predictions:
- **L1 (the lean is the floor).** For each arm, at every checkpoint and at the whole arm, the parallax index's shortfall
  less Miller's is within 15% of the model's D₁₆.
- **L2 (where each wins).** At the whole arm:
  - d = 2: the parallax index falls short less than the sample-edge index (about 0.034 against about 0.044).
  - d = 6: the sample-edge index falls short less than the parallax index, by at least 3 times (about 0.041 against about 0.218).
- **L3 (the addresses).** Every value's parallax address equals the edge search's, off an edge, in both arms. The lean
  changes how the slots fill, never where a value goes.

Reported, not predicted:
- each segment's lean (shortfall less Miller's);
- the arms' medians;
- the sample-edge index at each checkpoint;
- the loads against the mean.

Kills:
- **KL1:** an arm's parallax shortfall less Miller's off the model's D₁₆ by more than 15% at any checkpoint or at the whole arm.
- **KL2:** either half of L2 fails.
- **KL3:** any value off an edge whose parallax address differs from the edge search's.

A reproduction: a fixed-CDF bucket index on data of another law loses the relative entropy between the two (the code
length's redundancy, Cover and Thomas §5.4), while an index from a sample loses the sample's chance whatever the law. What
the run adds is where the two cross on measured streams: below a lean of about 0.045 bits at K = 2¹⁶ and M = 2²⁰, the
stage's edges win without seeing a value; above it, the sample's.

- **Run 4, first attempt** (16 Dec 2026; `runs/ens/ens4.py`). **Stopped by my code, no verdict.** It set the sample-edge
  index's edges inside the first segment, which in the d = 2 arm holds 1,040,384 values, fewer than M = 2²⁰. Nothing was
  counted. The script now keeps each arm's values and counts them in stream order once read, the sample-edge index's
  sample the arm's first 2²⁰ values across segments, as the plan says. Predictions L1–L3 and kills KL1–KL3 unchanged.
- **Run 4** (16 Dec 2026; `runs/ens/ens4.py`, `runs/ens/run4.txt`). **None killed**: KL1, KL2, KL3 not killed.
  - **The stream.** Run 3's 32 segments, none with a gap: 33,292,288 values in the d = 2 arm, 11,097,408 in d = 6.
  - **L1 held.** The parallax index's shortfall less Miller's stays at the model's lean at every checkpoint, never
    falling with N:
    - d = 2: 0.032157 at 2²⁰ to 0.032316 at the whole arm, 0.982 to 1.003 of the model's 0.032286;
    - d = 6: 0.211812 to 0.216020, 0.975 to 0.994 of 0.217223, leaning under the model by 1 to 2.5%, as FDD's d ≥ 3 did.
    The segments' own leans run 0.0316 to 0.0370 (d = 2) and 0.2028 to 0.2216 (d = 6).
  - **L2 held, both halves.**
    - d = 2: at the whole arm the parallax index falls short 0.033736 against the sample-edge index's 0.043044. The
      stage's edges win by 1.28 times, without seeing a value.
    - d = 6: the sample-edge index falls short 0.041006 against the parallax index's 0.218069, so the sample's edges win
      by 5.3 times. The parallax index leaves slots empty (the least load 0 at every checkpoint): F(6, 6)'s totals
      gather at the corner and leave the far slots unpainted.
  - **L3 held.** No address in either arm differs from the edge search (none lies on an edge). The lean changed how the
    slots fill, never where a value goes.
  - **What it shows.** With the paint off the stage, K geometry pays the paint's relative entropy to the stage, exactly
    and for ever: the shortfall floors at the lean, not at chance, and no N lowers it. An index balanced on a sample pays
    its sample's chance whatever the paint. The crossing is where the lean equals that chance: about 0.045 bits at
    K = 2¹⁶ and M = 2²⁰, measured here on each side, d = 2 below it and d = 6 above.
    The stage's index still needs no value to set its edges, and its addresses stay exact and in order. What it gives up
    on a leaning stream is balance, not place. A reading taken as a direction (run 3, d = 0) leans by nothing, and there
    the stage wins by 61 times.
  - A reproduction: a code fitted to one law and used on another loses the relative entropy between them (Cover and
    Thomas §5.4), and an index from a sample loses its sample's chance. The crossing, measured on one stream read three
    ways, is the run's own.
