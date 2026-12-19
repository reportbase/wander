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
