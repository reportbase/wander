# LBR: the closed cycle on LIGO

*19 December 2026. Tom: "yes, plan and run the closed cycle on LIGO". Code LBR, checked free (no plan, no runs folder,
not in SPN). Predictions written and committed before the run.*

## The question

KSW ran `browse-cycle.html`'s closed cycle on the page's made-up stream: each act holds the whole stream in K equal-heat
slots, the balance tips to keep one, and the write takes a quarter of the next read. This plan puts the same code, the
page's own, on a measured stream: LIGO's strain, whose paint is not a Cauchy. It asks three things:
- does the closed cycle keep moving on real paint;
- does it find the stream's loudest moments, at a cost fixed from K;
- does it find them better than picks made at random, which read the same way?

The double vantage's route is the full scan: it reads all N samples to rank the loud places.

## The stream

**Data.** GWOSC open strain, H1 and L1, 4096 Hz, GPS 1258000000 to 1258000512, fetched by gwpy and cached outside the
repository (`/tmp/lbr`). The sha256 of each strain as fetched:
- H1 `1de4aa92ace306652da8c9d2143f37fd0a8142df9a37e5722705858b09ebbe45`;
- L1 `80c78cc647010480fea23b078f68b8b9cad945f477f783dfa481200c6fe435dc`.

These are FWD run 2's, BIT's and BTL's. The licence is GWOSC's: CC BY 4.0, cite LIGO Scientific Collaboration and Virgo
Collaboration.

**The paint.** Each channel is whitened as FWD (gwpy `whiten(fftlength=4, overlap=2)`, with 2 s cut at each end) and
divided by its IQR, giving w. The paint is the power less its mean over the record: e = w² − mean(w²).
- Position is time in seconds from the record's start, 0 to T ≈ 508 s.
- Each sample holds its value over its own 1/4096 s.
- Outside the record the paint is the level (0), so a slot reaching the horizon holds the record's share and no more.

**How the stream offers itself.** A slot's mean over [a, b] is the paint's integral over it, divided by b − a. The
integral comes from a running sum over the record, made once before the read. That running sum is the stream's, as
the page's closed form is for its sines: it is how the stream gives a span's mean. The read never sees N: it takes K
means an act. The page's `paintMean` is replaced by this one, and the marks are taken off as the page takes them.
Everything else is the page's own code: `read`, the two routes, `write` with the quarter, and `handover`.

**The browse.** It starts at the record's middle (pivot T/2, thumb 1 s), at K = 16, 32, 64 and 128, for 2,000 acts. The
floor is the page's (H_MIN, 10⁻⁶ s, below one sample). The stream does not change.

**The double vantage's route: the loud places.** The record is cut into non-overlapping windows of 1/8 s (4,064 of
them), each scored by its mean paint. The ten highest are the loud places.
- A loud place is **found** by an act whose pivot lies inside the window and whose thumb is at most 1/8 s.
- `found` is how many of the ten are found in 2,000 acts.

**The random browse.** It is the same, but the play picks a slot at random (the page's "any slot", `Math.random` made
seeded), with the writes and the quarter.
- It is run with twenty seeds (1 to 20) at each K and on each detector.
- Its spread across the seeds is the band: the null's own simulated samples (R1668), each a whole browse of 2,000
  acts. Twenty seeds give a 95th percentile only to about the second largest of twenty; the 19th of twenty in order is
  used.

## Predictions

- **B0.** In every write, the two routes keep the same slot. After every write, the quarter's span is at the level to
  within 10⁻⁹ · max(1, |v|), where v is the level taken.
- **B1.** Without the writes, at least 90% of acts rest at the floor, at every K and on both detectors. The balance is
  drawn into a loud sample and holds it.
- **B2.** With the writes (a quarter), the acts at the floor are at most half the unwritten count, at every K and on both
  detectors. The closed cycle keeps moving on real paint.
- **B3.** With the writes, the balance finds more of the ten loud places than the 19th of the twenty random browses' found
  counts, at every K and on both detectors.
- **B4.** With the writes, the balance finds at least one of the ten at every K on both detectors, reading 2,000 · K
  spans. The full scan reads all N ≈ 2.08 million samples.

## Kills

- **LBA** B0 fails. The code is wrong; the run is void.
- **LBB** B1 fails.
- **LBC** B2 fails. On real paint the quarter does not free the cycle.
- **LBD** B3 fails. The balance finds the loud places no better than chance.
- **LBE** B4 fails.

## Reported as measured

For each K and detector:
- the acts at the floor, with and without the writes;
- the half-decades of thumb visited;
- `found` for the balance and the random browses (median and the 19th of twenty);
- which of the ten were found, and the act each was first found at;
- the spans read.

## Runs

### Run 1 (19 Dec 2026)

`python3 -I runs/lbr/prep.py` (output `runs/lbr/prep.txt`) checked both strains' sha256 against FWD run 2, and they
matched. It made the paint and its running sum, and the full scan's ten loud places. `node runs/lbr/lbr.mjs` (output
`runs/lbr/run1.txt`, rows in `run1.json`, sha256 values in `run1-sha256.txt`) ran 176 browses of 2,000 acts in 7 s.

**Verdict: B0 was killed (LBA), so the run is void as planned. B3 (LBD) and B4 (LBE) were killed too; B1 and B2
held.** Because B0 fell, none of B1 to B4 counts as evidence. They are recorded as they fell, with what a look after the
run found.

| detector | K | acts at the floor, unwritten | written | balance found | random found, median and 19th of 20 |
| --- | --- | --- | --- | --- | --- |
| H1 | 16 | 1,989 | 133 | 0 | 0, 0 |
| H1 | 32 | 1,992 | 80 | 0 | 0, 0 |
| H1 | 64 | 1,991 | 103 | 0 | 0, 0 |
| H1 | 128 | 1,993 | 94 | 0 | 0, 0 |
| L1 | 16 | 1,988 | 163 | 0 | 0, 0 |
| L1 | 32 | 1,991 | 70 | 0 | 0, 0 |
| L1 | 64 | 1,988 | 84 | 0 | 0, 0 |
| L1 | 128 | 1,991 | 88 | 0 | 0, 0 |

The full scan read 2,080,768 samples a detector. The balance read 32,000 to 256,000 spans.

The loud places are mild. In this segment the full scan's ten loudest 1/8-s windows stand 0.1 to 0.2 above the record's
mean power, against a median window near 0. H1 has no loud transient. L1's best four lie together at 409.25 to 409.9 s.

- **B0 killed (LBA): the routes parted once in 352,000 writes.** It was L1, K = 32, without the writes, act 10, with the
  thumb at 1.3·10⁻⁶ s, inside one sample. A look after the run found why:
  - inside a sample the paint is flat, so every finite slot holds the same mean (2.3411166524…);
  - the slots differ only in the running sum's rounding, about 10⁻¹⁰, and lie as a palindrome either side of home;
  - route A's root compared the halves as 35.116749786786 against 35.116749786786**01**, a tie broken by the last digit;
    route B, summing in another order, went the other way.

  HOV's guarantee is for exact arithmetic on a paint with no ties. On sampled data an exact tie is common below one
  sample, and float breaks it differently on the two routes. The guarantee is not contradicted. A run 2 must name a
  rule for ties.
- **B2 held, but hollow.** The written browse is at the floor in only 70 to 163 acts. But a look after the run (H1, K =
  16 and 128) found it never left the record's middle: every pivot was within 0.1 s of 254.7 s, and the thumb's
  quartiles were 10⁻⁵·⁴ to 10⁻⁴·⁴ s, below one sample (2.4·10⁻⁴ s).
  - It moves, but only within a sample or two, where the paint is flat and the only structure is its own marks and
    float rounding.
  - On sampled data a sample is the stream's finest grain, as the page's 10⁻⁶ thumb is its: below it the paint has
    nothing to read.
  - The bright-seeking dive found the start's brightest sample and stayed there.
- **B3 and B4 killed.** Neither the balance nor any random browse found any of the ten loud places. The browse never
  reached them; it stayed inside a sample at the start.

**For a run 2, with its own predictions:**
- the floor set at one sample, not 10⁻⁶ s;
- a tie rule both routes share, such as a slot that holds exactly what its neighbour holds keeps the side nearer home;
- the found count measured once the browse can travel.

Whether a floor at one sample frees the browse on real paint is open.

### Run 2: predictions (19 Dec 2026, Tom: "yes, plan and run LBR run 2"; written and committed before the run)

Run 2 makes the two changes run 1 called for. Everything else is run 1's: the same paint, starts, K, acts, loud places,
random seeds and measures.

**The floor at one sample.** The thumb's floor is one sample, 1/4096 s, not the page's 10⁻⁶ s. Below a sample the paint
is flat and holds nothing to read.
- The page's `nextOf`, the one place the floor is applied, which both the handover and the quarter use, is replaced by
  the same arithmetic with that floor.
- "At the floor" means a thumb at most one sample, times (1 + 10⁻⁷).

**A tie rule both routes share.** The read holds each slot's share to a fixed grain: each mean is rounded to the nearest
multiple of q = 2⁻³⁰ (about 10⁻⁹).
- Every sum of such numbers that the two routes form is then exact in float64, whatever the order. The largest is
  under 2⁵³ q.
- A tie is an exact tie, broken by the page's own comparisons (strictly more goes right), which keep the lower slot on
  both routes. Route B's handover is increasing on each side, so a kept half's left part stays left.
- The rounding is applied by wrapping the page's `read`. The routes' own code is unchanged.

**One more measure, reported and not predicted:** the pivots' range in seconds, and how many of the 4,064 windows are
visited (pivot inside, thumb at most 1/8 s).

**Predictions.**
- **C0.** In every write, the two routes keep the same slot. After every write, the quarter's span is at the level to
  within 10⁻⁹ · max(1, |v|).
- **C1.** Without the writes, at least 90% of acts rest at the floor, at every K and on both detectors.
- **C2.** With the writes, the acts at the floor are at most half the unwritten count, at every K and on both
  detectors.
- **C3.** With the writes, the browse leaves where it started: its pivots range over at least 10 s of the record, at
  every K and on both detectors.
- **C4.** With the writes, the balance finds more of the ten loud places than the 19th of the twenty random browses, at
  every K and on both detectors.
- **C5.** With the writes, the balance finds at least one of the ten, at every K and on both detectors.

**Kills.**
- **LBF** C0 fails. The run is void.
- **LBG** C1 fails.
- **LBH** C2 fails.
- **LBI** C3 fails. Even at a sample's floor the browse stays where it began.
- **LBJ** C4 fails. The balance finds the loud places no better than chance.
- **LBK** C5 fails.

### Run 2 (19 Dec 2026)

`node runs/lbr/lbr2.mjs` (run 1's script with the two changes, marked RUN 2) ran 176 browses of 2,000 acts in 7 s. Its
output is `runs/lbr/run2.txt`, with every row in `run2.json`; the sha256 values are in `run2-sha256.txt`. **C0 and C1
held. C2 (LBH), C3 (LBI), C4 (LBJ) and C5 (LBK) were killed.**

| detector | K | acts at the floor, unwritten | written | pivot range (s) | windows visited | balance found | random found, median and 19th of 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 16 | 1,994 | 1,929 | 0.82 | 1 | 0 | 0, 0 |
| H1 | 32 | 1,996 | 1,953 | 0.74 | 1 | 0 | 0, 0 |
| H1 | 64 | 1,994 | 1,945 | 0.87 | 2 | 0 | 0, 0 |
| H1 | 128 | 1,997 | 1,912 | 0.72 | 1 | 0 | 0, 0 |
| L1 | 16 | 1,992 | 1,986 | 1.72 | 1 | 0 | 0, 0 |
| L1 | 32 | 1,996 | 1,960 | 37.44 | 1 | 0 | 0, 0 |
| L1 | 64 | 1,992 | 1,925 | 1.30 | 1 | 0 | 0, 0 |
| L1 | 128 | 1,995 | 1,961 | 2.12 | 1 | 0 | 0, 0 |

- **C0 held.** With the shares held to 2⁻³⁰, the routes kept the same slot in every balance write: 64,000 writes with
  ties now exact. Every quarter's span was at the level after its write to within 1.8·10⁻¹⁵, relative.
- **C1 held.** Without the writes, 1,992 to 1,997 acts rest at one sample.
- **C2 killed (LBH).** With the writes and the floor at one sample, the browse still rests there in 1,912 to 1,986 acts,
  nowhere near half. The quarter frees the cycle on the page's stream but not on LIGO's.
- **C3 killed (LBI).** The pivots range over 0.7 to 2.1 s, except L1 at K = 32 with 37 s. The browse stays where it
  began.
- **C4 and C5 killed (LBJ, LBK).** Nothing finds any of the ten loud places: neither the balance nor any random browse.

**A look after the run, not a result.** The two streams differ in where their brightness lives.
- **The page's stream** has the same amplitude at every scale from 10⁻⁶ to 10⁶ thumbs. A span's mean there varies as
  much at a coarse scale as at a fine one, so zooming out can pay.
- **Whitened LIGO power** is flat by construction: e is about independent sample to sample. A span of n samples has a
  mean that varies only as 1/√n, while one sample's power varies by about its own size.
- **So on LIGO** the balance, comparing halves whose near slots are one or two samples, is always drawn to the brighter
  nearby sample. Coarse spans hold about the level. The quarter's mark, ±0.41 of a sample at the floor, darkens one
  sample, and the next is as bright.
- **The browse finds a sample's worth of brightness:** the scale where the paint varies most, which for white noise is
  the finest. The ten loud places, 1/8 s windows 0.1 to 0.2 above the level, are about the noise's own extremes at that
  scale, and nothing draws a read toward them.

That reading is not shown here. It would predict that a paint with structure at coarse scales draws the browse out. Two
candidates:
- LIGO's unwhitened power, dominated by low frequencies;
- a segment holding a loud event, such as GW150914.

A run 3 would have its own predictions.

### Run 3: predictions (19 Dec 2026, Tom: "Plan LBR run 3"; written and committed before the run)

Run 2 left a reading, not shown: on whitened LIGO power the brightness lives at one sample, so the balance is drawn to the
brightest nearby sample and stays there. The reading says that a paint with structure at coarse scales draws the browse
out. Run 3 tests that in two arms.
- **Arm U** changes the paint and keeps the data: it uses unwhitened power, which has structure at coarse scales.
- **Arm E** keeps the paint and changes the data: it uses a segment holding a loud event, which has structure only for
  the event's own fraction of a second.

Everything else is run 2's:
- the code, the page's own, with run 2's floor at one sample and its grain of 2⁻³⁰;
- K = 16, 32, 64 and 128, for 2,000 acts;
- the balance with and without the writes (a quarter);
- the twenty seeded random browses, with the writes, whose spread is the null's band (R1668);
- "at the floor", "found" (pivot inside, thumb at most 1/8 s) and the windows visited.

**Arm U: unwhitened power.**
- **Data.** Run 2's strain: the same files and sha256 values, with 2 s cut at each end as before.
- **Paint.** Each channel, less its mean, is divided by its IQR, giving u. The paint is e = u² − mean(u²), with no
  whitening.
  - GWOSC's strain is dominated below about 10 Hz by ground motion, so u² rises and falls over tenths of a second to
    seconds. Adjacent samples nearly agree.
- **Loud places and starts.** The full scan's ten loud places are this paint's ten highest non-overlapping 1/8-s windows,
  ranked as before. The browse starts as runs 1 and 2 did: pivot T/2, thumb 1 s.

**Arm E: a loud event, whitened.**
- **Data.** GWOSC open strain, H1 and L1, 4096 Hz, GPS 1126259206 to 1126259718. That is 512 s holding GW150914, whose
  merger is at GPS 1126259462.42.
  - The data are fetched by gwpy as before, with each strain's sha256 recorded at the fetch.
  - The licence is GWOSC's: CC BY 4.0. Cite the LIGO Scientific Collaboration and Virgo Collaboration, and the event's
    paper (Abbott et al. 2016, Phys. Rev. Lett. 116, 061102).
- **Paint.** Whitened as runs 1 and 2: gwpy `whiten(fftlength=4, overlap=2)`, 2 s cut at each end, divided by the IQR,
  e = w² − mean(w²). The record starts at GPS 1126259208, so the merger stands at 254.42 s.
- **The event.** The event is the span from 254.22 to 254.47 s: the chirp's last 0.2 s and the merger. It is **found** by
  an act whose pivot lies inside the span with a thumb of at most 1/8 s.
- **Starts.** The browse starts at six places, the merger ± 0.5 s, ± 4 s and ± 32 s, each with a thumb of 1 s. At each
  start it runs at every K, on both detectors, and with all twenty random seeds.
- **Loud places.** The full scan's ten loud places for this segment are reported, with the event's rank among the 4,064
  windows. Nothing is predicted of them.

**Why the reading predicts what follows.** The tree of beams compares sums of slot means.
- On whitened power a slot's mean varies as 1/√n with its n samples, so the slots nearest home, a sample or two wide at
  the floor, decide the tips.
- On unwhitened power the near slots nearly agree, and the far slots, seconds wide, differ by about the paint's own size,
  so the far slots decide.
- GW150914's whitened power stands above the level only over its last few tenths of a second. From 32 s away it adds to
  a slot holding it less than that slot's own noise. From 0.5 s away the event is in the first read's near field.

**Predictions.**
- **D0.** In both arms, in every write, the two routes keep the same slot. After every write, the quarter's span is at
  the level to within 10⁻⁹ · max(1, |v|).
- **Arm U:**
  - **D1.** Without the writes, at least 90% of acts rest at the floor, at every K and on both detectors. The balance
    still climbs to the brightest place it reaches and stays.
  - **D2.** With the writes, the acts at the floor are at most half the unwritten count, at every K and on both
    detectors. On run 2's data, this is what run 2 could not do.
  - **D3.** With the writes, the pivots range over at least 10 s of the record, at every K and on both detectors.
  - **D4.** With the writes, the balance finds more of the ten loud places than the 19th of the twenty random browses, at
    every K and on both detectors.
  - **D5.** With the writes, the balance finds at least one of the ten, at every K and on both detectors.
- **Arm E:**
  - **D6.** From 0.5 s away, the event is found by more of the balance's 16 written browses (± 0.5 s, 2 detectors,
    4 K) than by the 19th of the twenty seeds' counts over the same 16 browses.
  - **D7.** From 32 s away, none of the balance's 16 written browses (± 32 s, 2 detectors, 4 K) finds the event.

The counts from 4 s away are reported, and nothing is predicted of them.

**Kills.**
- **LBL** D0 fails. The arm where it fails is void.
- **LBM** D1 fails.
- **LBN** D2 fails. Coarse structure does not free the cycle either; the reading of run 2 is wrong.
- **LBO** D3 fails.
- **LBP** D4 fails. On a paint that draws it out, the balance finds the loud places no better than chance.
- **LBQ** D5 fails.
- **LBT** D6 fails. Near a loud event, the balance finds it no better than chance.
- **LBS** D7 fails. A loud event draws the browse from 32 s away, which the reading says it cannot.

**Reported as measured:** for every arm, K, detector and start, the same rows as run 2's table. For arm E, also how many
of each start's browses find the event, for the balance and for each seed.

### Run 3 (19 Dec 2026)

**Data and code.**
- `python3 -I runs/lbr/prep3.py`, output in `runs/lbr/prep3.txt`, made both arms' paints.
  - Arm U uses run 2's strain, whose sha256 values matched again.
  - Arm E fetched GW150914's segment with gwpy (`fetch_open_data`, 4096 Hz), with no gaps or NaNs. Its sha256 values,
    taken at the fetch:
    - H1 `0e19ea416893cb05718f7708b77627b0ef332a2678e3252014a3a8a1fbcf2716`
    - L1 `2ce6205a419cff3dd8ad977f374b01d0a7545b9815433cb034503fa15960a97b`
- `node runs/lbr/lbr3.mjs` is run 2's script with the two arms, marked RUN 3. It ran 1,232 browses of 2,000 acts in 26 s.
  - The output is `runs/lbr/run3.txt`, with every row in `run3.json`.
  - The sha256 values are in `run3-sha256.txt`.

**Verdict.** D0, D1, D2 and D7 held. D3 (LBO), D4 (LBP), D5 (LBQ) and D6 (LBT) were killed.

**The full scan's loud places.**
- **Arm U.** The ten loud places stand 2.5 to 4.0 above the mean in H1 and 6.5 to 9.0 in L1, against a median window of
  −0.16 and −0.29. They lie in a few clusters: H1 at 439 to 446 s, L1 at 405 to 410 s and 320 s.
- **Arm E, H1.** H1's loudest place is not the event. A burst at 384.9 to 386.1 s fills six of the ten, the loudest
  standing 0.58 above the mean. The merger's window, at 254.375 s with 0.30, ranks 7th of 4,064.
- **Arm E, L1.** L1's merger window holds 0.13 and ranks 306th. In L1's full-band whitened power, GW150914 is not
  among the loud places. L1's loudest place is at 37.1 s, with 0.84.

**Arm U: unwhitened power, started at the record's middle.**

| detector | K | acts at the floor, unwritten | written | pivot range (s) | windows visited | balance found | random found, median and 19th of 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 16 | 1,994 | 191 | 1.56 | 6 | 0 | 0, 0 |
| H1 | 32 | 1,995 | 134 | 1.19 | 5 | 0 | 0, 0 |
| H1 | 64 | 1,995 | 114 | 3.97 | 15 | 0 | 0, 0 |
| H1 | 128 | 1,997 | 152 | 4.75 | 12 | 0 | 0, 0 |
| L1 | 16 | 1,994 | 518 | 1.99 | 4 | 0 | 0, 0 |
| L1 | 32 | 1,995 | 180 | 2.05 | 5 | 0 | 0, 0 |
| L1 | 64 | 1,995 | 275 | 16.26 | 17 | 1 (the 10th, at act 4) | 0, 0 |
| L1 | 128 | 1,995 | 161 | 2.56 | 8 | 0 | 0, 0 |

**Arm E: GW150914, whitened.** The table gives how many of the balance's written browses found the event at each start,
of the 8 there (2 detectors, 4 K).

| start | balance found the event (H1, L1) | balance found, unwritten | seeds finding it at all, of 20 per browse, summed | acts at the floor, written |
| --- | --- | --- | --- | --- |
| merger − 32 s | 0 (0, 0) | 0 | 0 | 1,839 to 1,989 |
| merger − 4 s | 4 (4, 0), by act 3 to 6 | 4 | 0 | 1,651 to 1,981 |
| merger − 0.5 s | 4 (4, 0), at act 2 | 4 | 22 | 1,644 to 1,986 |
| merger + 0.5 s | 4 (4, 0), at act 2 | 4 | 12 | 1,813 to 1,994 |
| merger + 4 s | 0 (0, 0) | 0 | 2 | 1,885 to 1,980 |
| merger + 32 s | 0 (0, 0) | 0 | 0 | 1,787 to 1,994 |

**The predictions, one by one.**
- **D0 held.** The routes kept the same slot in every balance write of both arms. The worst quarter span after a write
  was 1.8·10⁻¹⁵, relative.
- **D1 held.** Without the writes, arm U's balance rests at one sample in 1,994 to 1,997 acts, as on whitened power.
- **D2 held.** With the writes, arm U rests at the floor in only 114 to 518 acts: a tenth to a quarter of the unwritten
  count. On run 2's data, with the paint unwhitened, the quarter frees the cycle from the sample's floor.
- **D3 killed (LBO).** The browse does not travel. Its pivots range over 1.2 to 4.8 s, except L1 at K = 64 with 16 s. A
  look at the written browses' thumbs after the run, not a prediction:
  - the median thumb was 1 to 3 ms, 4 to 12 samples;
  - the 90th percentile was 6 to 70 ms;
  - the 99th percentile was 0.04 to 0.5 s.

  It lives a few samples to some tens of milliseconds up. That is below the tenths of a second over which the ground's
  motion makes the paint rise and fall, so it never stands back far enough to move along the record.
- **D4 and D5 killed (LBP, LBQ).** Only one written browse found a loud place: L1 at K = 64 found the 10th, at act 4,
  while it was still near the start. The others found none. No random browse found any.
- **D6 killed (LBT).** From 0.5 s away, the balance's 16 written browses found the event 8 times. The seeds' counts over
  the same 16, sorted, were 0 (thirteen times), 2, 2, 4, 4, 6, 8, 8, so the 19th of twenty is 8, and 8 is not more.
  - All 8 finds are H1's, every K from both sides, at act 2, with or without the writes.
  - L1 found the event in none, from any start. In L1's whitened power the event's window ranks 306th, so it is no
    brighter than the noise around it.
- **D7 held.** From 32 s away, no browse found the event: no balance and no seed, from either side.

**Reported, not predicted: from 4 s away.**
- H1's balance found the event from 4 s before the merger at every K, by act 3 to 6, written or not.
- It did not find it from 4 s after, nor did L1 from either side.
- Of the 320 seeded browses from 4 s, two found it.

**What run 3 shows.**
- **Unwhitening the paint frees the closed cycle from the floor** (D2). It does not make the browse travel or find the
  loud places (D3 to D5). On the paint the cycle was built for, it did both.
- **A loud event is found from close by and not from far.** H1 finds GW150914 from 0.5 s on either side and from 4 s
  before; nothing finds it from 32 s.
- **L1 finds nothing**, because the event does not stand out in L1's paint as made. Whether the balance beats chance near
  the event is not shown: the count tied the band (D6).
- What makes the browse cover the record is open. The look above suggests the thumb would have to climb to the tenths of
  a second where unwhitened power varies, and the cycle with a quarter rarely climbs that far. A run 4 would have its
  own predictions.

### Run 4: predictions (19 Dec 2026, Tom: "yes", to planning a run 4 that makes the thumb climb to the scale where unwhitened power varies; written and committed before the run)

Run 3 freed the closed cycle from the floor on unwhitened power, but the browse did not travel. A look after the run
showed its thumb at 1 to 3 ms, its 99th percentile at 0.04 to 0.5 s. That is below the tenths of a second over which
the ground's motion makes the paint rise and fall. Run 4 asks whether a thumb held at that scale makes the browse
travel and find the loud places.

The thumb is held there by its floor. Run 2 set the floor at one sample, the stream's finest grain. Run 4 sets it
coarser: the read's finest grain is then the paint's own scale. This holds the thumb at that scale rather than letting
it climb there by itself. If the browse travels with a coarse floor, what would make it climb unaided is a later
question.

**What changes.** Only the floor, in the page's `nextOf` as in runs 2 and 3. It takes three values:
- 1/512 s, 8 samples;
- 1/64 s;
- 1/8 s, the loud places' own width.

"At the floor" means a thumb at most the floor times (1 + 10⁻⁷).

**What stays run 3's.** Everything else:
- arm U's paint, made by `runs/lbr/prep3.py` from run 2's strain, with the same sha256 values;
- the start at the record's middle with a thumb of 1 s;
- K = 16, 32, 64 and 128, for 2,000 acts;
- the grain of 2⁻³⁰;
- the balance with and without the writes (a quarter);
- the twenty seeded random browses, with the writes, as the null's band (R1668);
- the ten loud places, "found" (pivot inside, thumb at most 1/8 s), the pivot range and the windows visited.

Arm E is not run again.

**Predictions.**
- **G0.** At every floor, in every write, the two routes keep the same slot. After every write, the quarter's span is at
  the level to within 10⁻⁹ · max(1, |v|).
- **G1.** Without the writes, at the 1/8-s floor, at least 90% of acts rest at the floor, at every K and on both
  detectors. Unwritten, the balance still climbs to the brightest place it reaches and stays.
- **G2.** With the writes, at the 1/8-s floor, the pivots range over at least 50 s of the record (a tenth of it), at
  every K and on both detectors. A thumb held at the paint's scale travels.
- **G3.** With the writes, the pivot range grows with the floor. On each detector, the median over K of the range is
  larger at 1/64 s than at 1/512 s, and larger at 1/8 s than at 1/64 s.
- **G4.** With the writes, at the 1/8-s floor, the balance finds more of the ten loud places than the 19th of the twenty
  random browses at that floor, at every K and on both detectors.
- **G5.** With the writes, at the 1/8-s floor, the balance finds at least one of the ten, at every K and on both
  detectors.

**Kills.**
- **LBU** G0 fails. The run is void.
- **LBW** G1 fails.
- **LBX** G2 fails. Even with its thumb held at the paint's scale, the browse does not travel.
- **LBY** G3 fails.
- **LBZ** G4 fails. Travelling, the balance finds the loud places no better than chance.
- **LCA** G5 fails.

**Reported as measured:** for each floor, K and detector, run 3's rows: the acts at the floor with and without the
writes, the half-decades, the pivot range, the windows visited, and `found` for the balance and the random browses
(median and the 19th of twenty), with which places were found and when.

### Run 4 (19 Dec 2026)

`node runs/lbr/lbr4.mjs` is run 3's script, arm U only, with the floor at 1/512, 1/64 and 1/8 s (marked RUN 4). It ran
528 browses of 2,000 acts in 16 s. The output is `runs/lbr/run4.txt`, with every row in `run4.json`; the sha256 values
are in `run4-sha256.txt`.

**Verdict.** G0 and G1 held. G2 (LBX), G3 (LBY), G4 (LBZ) and G5 (LCA) were killed.

| floor | detector | K | acts at the floor, unwritten | written | pivot range (s) | windows visited | balance found | random found, median and 19th of 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1/512 s | H1 | 16 | 1,995 | 795 | 1.19 | 5 | 0 | 0, 0 |
| 1/512 s | H1 | 32 | 1,997 | 771 | 2.21 | 12 | 0 | 0, 0 |
| 1/512 s | H1 | 64 | 1,997 | 930 | 2.18 | 13 | 0 | 0, 0 |
| 1/512 s | H1 | 128 | 1,997 | 744 | 2.18 | 15 | 0 | 0, 0 |
| 1/512 s | L1 | 16 | 1,996 | 639 | 2.05 | 5 | 0 | 0, 0 |
| 1/512 s | L1 | 32 | 1,996 | 763 | 2.03 | 7 | 0 | 0, 0 |
| 1/512 s | L1 | 64 | 1,997 | 702 | 13.50 | 13 | 1 (the 10th, at act 4) | 0, 0 |
| 1/512 s | L1 | 128 | 1,997 | 768 | 2.09 | 5 | 0 | 0, 0 |
| 1/64 s | H1 | 16 | 1,997 | 1,785 | 1.56 | 8 | 0 | 0, 0 |
| 1/64 s | H1 | 32 | 1,997 | 1,691 | 2.23 | 14 | 0 | 0, 0 |
| 1/64 s | H1 | 64 | 1,997 | 1,492 | 194.16 | 41 | 5 (the 1st, 3rd, 6th, 8th and 10th, at acts 830 to 1,659) | 0, 0 |
| 1/64 s | H1 | 128 | 1,998 | 1,617 | 25.37 | 17 | 0 | 0, 0 |
| 1/64 s | L1 | 16 | 1,996 | 1,438 | 2.10 | 5 | 0 | 0, 0 |
| 1/64 s | L1 | 32 | 1,998 | 1,373 | 2.09 | 8 | 0 | 0, 0 |
| 1/64 s | L1 | 64 | 1,998 | 1,277 | 13.52 | 13 | 1 (the 10th, at act 4) | 0, 0 |
| 1/64 s | L1 | 128 | 1,997 | 1,243 | 2.09 | 7 | 0 | 0, 0 |
| 1/8 s | H1 | 16 | 1,999 | 1,995 | 1.14 | 0 | 0 | 0, 0 |
| 1/8 s | H1 | 32 | 1,998 | 1,990 | 4.72 | 0 | 0 | 0, 0 |
| 1/8 s | H1 | 64 | 1,999 | 1,996 | 1.55 | 0 | 0 | 0, 0 |
| 1/8 s | H1 | 128 | 1,999 | 1,960 | 1.13 | 0 | 0 | 0, 0 |
| 1/8 s | L1 | 16 | 1,998 | 1,864 | 1.96 | 0 | 0 | 0, 0 |
| 1/8 s | L1 | 32 | 1,999 | 1,817 | 2.04 | 0 | 0 | 0, 0 |
| 1/8 s | L1 | 64 | 1,999 | 1,666 | 13.47 | 0 | 0 | 0, 0 |
| 1/8 s | L1 | 128 | 1,999 | 1,811 | 1.96 | 0 | 0 | 0, 0 |

The written balance's pivot range, as the median over K:

| detector | floor 1/512 s | 1/64 s | 1/8 s |
| --- | --- | --- | --- |
| H1 | 2.18 s | 13.80 s | 1.35 s |
| L1 | 2.07 s | 2.10 s | 2.00 s |

**The predictions, one by one.**
- **G0 held.** At every floor, the routes kept the same slot in every balance write. The worst quarter span after a
  write was 1.8·10⁻¹⁵, relative.
- **G1 held.** Unwritten at the 1/8-s floor, 1,998 to 1,999 acts rest at the floor.
- **G2 killed (LBX).** At the 1/8-s floor the written browse rests at the floor in 1,666 to 1,996 acts, and its pivots
  range over only 1.1 to 4.7 s (13.5 s for L1 at K = 64). Held at the paint's scale, it moves less, not more.
- **G3 killed (LBY).** The range does not grow with the floor.
  - In H1 the median rises from 2.2 s at 1/512 s to 13.8 s at 1/64 s, then falls to 1.4 s at 1/8 s.
  - In L1 it is about 2 s at every floor.
  - The coarser the floor, the more of the written acts rest at it: about 700 of 2,000 at 1/512 s, 1,240 to 1,790 at
    1/64 s, and 1,666 to 1,996 at 1/8 s.
- **G4 and G5 killed (LBZ, LCA), as the script measured them.** At the 1/8-s floor no browse found a loud place and no
  window was visited.
- **A flaw in the measure, found after the run.**
  - The script reads the thumb back as `exp(log(H))`, which gives 0.12500000000000003 for 1/8 s.
  - So at that floor its tests of "thumb at most 1/8 s", for `found` and the windows visited, could never pass.
  - Run again after the run with those tests allowed 10⁻⁷, as "at the floor" is (a look, not a result), the written
    balance visited 3 to 10 windows. It found one loud place in eight browses (L1 at K = 64, the 10th at act 4, near
    the start). The random browses found none (median and 19th of twenty both 0).
  - G4 and G5 would have been killed the same way. The other floors are unaffected (1/64 s reads back as
    0.015625000000000007, under 1/8).

**Reported, not predicted.** One browse travelled: H1 at K = 64 with the 1/64-s floor.
- Its pivots ranged over 194 s, and it visited 41 windows.
- It found five of the ten loud places (the 1st, 3rd, 6th, 8th and 10th), first at act 830 and last at act 1,659.
- No other browse at any floor ranged past 26 s. It is one browse of 24 and shows only that travel can happen here, not
  how often.

**What run 4 shows.** Holding the thumb at the paint's scale does not make the closed cycle travel.
- The coarser the floor, the more the written browse sits on it.
- At 1/8 s it rests there almost always and moves 1 to 5 s in 2,000 acts.
- The quarter's mark at that thumb is ±0.05 s, a fraction of the tenths of a second over which a rise in the ground's
  motion lasts. The next read's near slots are then still bright, as they were on the page's stream before a write took
  a quarter (KSW runs 1 to 3).

That is a reading, not shown. With run 3 it leaves open what would make the browse cover the record on this paint:
- a mark sized to the paint's scale rather than the thumb's;
- a longer memory (GROW);
- or nothing within the cycle as the page has it.

### Run 5: predictions (19 Dec 2026, Tom: "yes", to planning a run 5 that sizes the write's mark to the paint's scale instead of the thumb's; written and committed before the run)

Run 4's reading was not shown. It held that the quarter's mark is sized to the thumb (±(√2 − 1)·thumb about the next
pivot), so at the thumbs the browse keeps on unwhitened power it covers milliseconds. A rise of the ground's motion
lasts tenths of a second, so the next read's near field stays bright and the browse stays. Run 5 tests that by sizing
the mark to the paint's scale.

**The mark.** A write takes the paint over [p₁ − w, p₁ + w] about the next pivot p₁, where
w = max((√2 − 1)·H₁, M):
- the quarter of the next read, as the page has it, whenever that is wider;
- otherwise a fixed half-width M, in seconds.

M is the play's: how wide a span a write takes from this stream. It is set in seconds of the record, as the floor and
the loud places' width are, and is not read. M takes three values: 1/8 s, 1/2 s and 2 s. The page's `write` is replaced
by the same code with that width; the routes, `read`, `handover` and `nextOf` are untouched.

**What stays run 3's.** Everything else:
- arm U's paint (`runs/lbr/prep3.py`, run 2's strain unwhitened, the same sha256 values);
- the floor at one sample;
- the start at the record's middle, thumb 1 s;
- K = 16, 32, 64 and 128, for 2,000 acts;
- the grain of 2⁻³⁰;
- the twenty seeded random browses, with the same mark, as the null's band (R1668);
- the ten loud places, the pivot range and the windows visited.

The unwritten balance does not depend on M and is run once.

**One fix to the measure.** Run 4 found that the script reads the thumb back as exp(log H), a hair above an exact
1/8 s. "Thumb at most 1/8 s", for `found` and the windows visited, is now tested as at most 1/8 · (1 + 10⁻⁷), as "at the
floor" is.

**Predictions.**
- **H0.** At every M, in every write, the two routes keep the same slot. After every write, the mark's span is at the
  level to within 10⁻⁹ · max(1, |v|).
- **H1.** With M = 1/2 s, the written acts at the floor are at most half the unwritten count, at every K and on both
  detectors.
- **H2.** With M = 1/2 s, the pivots range over at least 50 s of the record, at every K and on both detectors. A mark as
  wide as a rise of the paint frees the browse to travel.
- **H3.** The pivot range grows from M = 1/8 s to M = 1/2 s. On each detector, the median over K of the range is larger
  at 1/2 s than at 1/8 s.
- **H4.** With M = 1/2 s, the balance finds more of the ten loud places than the 19th of the twenty random browses with
  that mark, at every K and on both detectors.
- **H5.** With M = 1/2 s, the balance finds at least one of the ten, at every K and on both detectors.

M = 2 s is reported, with nothing predicted of it.

**Kills.**
- **LCB** H0 fails. The run is void.
- **LCC** H1 fails.
- **LCD** H2 fails. A mark sized to the paint's scale does not make the browse travel either.
- **LCE** H3 fails.
- **LCF** H4 fails. Travelling or not, the balance finds the loud places no better than chance.
- **LCG** H5 fails.

**Reported as measured:** run 4's rows for each M, K and detector, and the written thumbs' 10th, 50th, 90th and 99th
percentiles, the look run 3 took after its run, now taken as a measure.

### Run 5 (19 Dec 2026)

`node runs/lbr/lbr5.mjs` is run 4's script with the floor back at one sample and the page's `write` replaced by the same
code with the mark at half-width max((√2 − 1)·H₁, M) (marked RUN 5). It ran 512 browses of 2,000 acts in 18 s. The
output is `runs/lbr/run5.txt`, with every row in `run5.json`; the sha256 values are in `run5-sha256.txt`.

**Verdict.** H0 held. H1 (LCC), H2 (LCD), H3 (LCE), H4 (LCF) and H5 (LCG) were killed.

| M | detector | K | acts at the floor, unwritten | written | pivot range (s), written | unwritten | balance found | random found, median and 19th of 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1/8 s | H1 | 16 | 1,994 | 1,993 | 1.07 | 0.95 | 0 | 0, 0 |
| 1/8 s | H1 | 32 | 1,995 | 1,995 | 1.04 | 1.04 | 0 | 0, 0 |
| 1/8 s | H1 | 64 | 1,995 | 1,995 | 1.55 | 1.07 | 0 | 0, 0 |
| 1/8 s | H1 | 128 | 1,997 | 1,997 | 1.01 | 1.01 | 0 | 0, 0 |
| 1/8 s | L1 | 16 | 1,994 | 1,994 | 1.87 | 1.87 | 0 | 0, 0 |
| 1/8 s | L1 | 32 | 1,995 | 1,995 | 1.76 | 1.76 | 0 | 0, 0 |
| 1/8 s | L1 | 64 | 1,995 | 1,994 | 13.30 | 1.83 | 1 (the 10th, at act 4) | 0, 0 |
| 1/8 s | L1 | 128 | 1,995 | 1,994 | 1.82 | 1.82 | 0 | 0, 0 |
| 1/2 s | H1 | 16 | 1,994 | 1,994 | 0.94 | 0.95 | 0 | 0, 0 |
| 1/2 s | H1 | 32 | 1,995 | 1,995 | 1.04 | 1.04 | 0 | 0, 0 |
| 1/2 s | H1 | 64 | 1,995 | 1,995 | 1.07 | 1.07 | 0 | 0, 0 |
| 1/2 s | H1 | 128 | 1,997 | 1,997 | 1.01 | 1.01 | 0 | 0, 0 |
| 1/2 s | L1 | 16 | 1,994 | 1,994 | 1.87 | 1.87 | 0 | 0, 0 |
| 1/2 s | L1 | 32 | 1,995 | 1,995 | 1.76 | 1.76 | 0 | 0, 0 |
| 1/2 s | L1 | 64 | 1,995 | 1,994 | 13.30 | 1.83 | 1 (the 10th, at act 4) | 0, 0 |
| 1/2 s | L1 | 128 | 1,995 | 1,995 | 1.82 | 1.82 | 0 | 0, 0 |
| 2 s | H1 | 16 | 1,994 | 1,994 | 0.94 | 0.95 | 0 | 0, 0 |
| 2 s | H1 | 32 | 1,995 | 1,995 | 1.04 | 1.04 | 0 | 0, 0 |
| 2 s | H1 | 64 | 1,995 | 1,995 | 1.07 | 1.07 | 0 | 0, 0 |
| 2 s | H1 | 128 | 1,997 | 1,997 | 1.01 | 1.01 | 0 | 0, 0 |
| 2 s | L1 | 16 | 1,994 | 1,994 | 1.87 | 1.87 | 0 | 0, 0 |
| 2 s | L1 | 32 | 1,995 | 1,995 | 1.76 | 1.76 | 0 | 0, 0 |
| 2 s | L1 | 64 | 1,995 | 1,995 | 1.83 | 1.83 | 0 | 0, 0 |
| 2 s | L1 | 128 | 1,995 | 1,995 | 1.82 | 1.82 | 0 | 0, 0 |

The written thumbs' 10th, 50th, 90th and 99th percentiles were one sample (2.4·10⁻⁴ s) in every row.

**The predictions, one by one.**
- **H0 held.** The routes kept the same slot in every balance write. The worst mark span after a write was
  4.4·10⁻¹⁶, relative.
- **H1 to H5 killed (LCC, LCD, LCE, LCF, LCG).** With the mark at half a second the written browse rests at one sample
  as often as the unwritten one (1,994 to 1,997 acts). Its pivots range over 1 to 2 s, and it finds nothing. M = 1/8 s
  and 2 s do the same.
  - In 20 of the 24 written browses the pivot range equals the unwritten balance's to the last digit shown. In 4 it
    is a little wider: H1 at K = 16 and 64 with M = 1/8 s, and L1 at K = 64 with M = 1/8 s and 1/2 s (13.3 s).
  - The mark sized to the paint undoes what run 3's quarter did: run 3, at one sample and with the quarter alone,
    rested at the floor in only 114 to 518 acts.

**A look after the run, a reading, not shown.**
- **The two marks act differently.** The tree of beams compares sums of slot means, and a write takes a constant from
  every moment of its span.
  - A mark wider than the next read's near field takes the same constant from every slot it covers on both sides of
    home. That cancels in every comparison among those slots.
  - Only the few far slots it covers in part are changed, and on this paint they hold about the level already.
- **So the next read tips as if nothing had been written.** The written browse retraces the unwritten one: to the
  brightest nearby sample, where it rests.
- **Run 3's quarter, ±0.41 of the next thumb**, darkened part of the next read's near field and not the rest. That is
  what moves the balance off a bright sample.
- **On this reading, a write redirects the next read only by darkening part of it.** Its mark has to be narrower than
  the next read's near field. A mark at the paint's scale is that only if the thumb is at the paint's scale too, which
  run 4's floors forced and which did not travel either.

**What runs 3 to 5 leave.**
- On unwhitened LIGO power the closed cycle, with the quarter, moves off the sample's floor (run 3).
- It does not cover the record whether its thumb is held at the paint's scale (run 4) or its mark is sized to it (run 5).
- One of the 56 written balance browses on arm U across runs 3 to 5 travelled far: run 4's H1, K = 64, floor 1/64 s, over 194 s.
- What would make it cover this paint is open.
