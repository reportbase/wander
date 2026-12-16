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
