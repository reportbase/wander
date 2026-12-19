# TRV: does the closed cycle travel only on a stream with structure at every scale?

*19 December 2026. Tom: "yes", to planning a synthetic test of travel against the stream's spectrum, after "what have we
learned" from LBR runs 1 to 5. Code TRV, checked free (no plan, no runs folder, not in SPN; the letters appear only by
chance inside two PNG files in `runs/cty/`). Predictions written and committed before any run.*

## The question

`browse-cycle.html`'s closed cycle travels on the page's own stream (KSW): with the quarter, the browse leaves the floor
and keeps moving. On LIGO it did not (LBR runs 2 to 5):
- on whitened power the browse is drawn to the brightest nearby sample and rests there (run 2);
- on unwhitened power it leaves the floor but moves only milliseconds to tens of milliseconds (run 3);
- neither a coarser floor (run 4) nor a wider mark (run 5) made it travel.

A reading from those runs, not shown: covering a record is the stream's, not the cycle's. The page's stream has the same
amplitude at every scale. Whitened power has its brightness at the finest grain. Unwhitened power has its structure
in a band of scales, and is flat above and below that band.

TRV tests the reading on synthetic streams that differ only in how their amplitude is spread over scale. The data are
exact mathematics, not measured: every span's mean is a closed form, with no samples and no ties. The page's own code
runs unchanged: `read`, both routes, `write` with the quarter, and `handover`.

## The streams

The page's stream is 25 sines, one per scale λ_m = 10^(m/2) for m = −12 … 12, from 10⁻⁶ to 10⁶ thumbs. Each has a phase
and amplitude 1, all scaled by AMP = 1/5. A TRV stream is the same 25 sines with amplitude A_m set by a shape, then
scaled so that Σ A_m² = 25, as the page's are. Five shapes:

| shape | A_m, below the start thumb (λ ≤ 1) | above it (λ ≥ 1) | what it stands for |
| --- | --- | --- | --- |
| W, white | λ^(−1/2) | λ^(−1/2) | whitened LIGO power |
| P, the page's | 1 | 1 | the page's stream; KSW |
| RW, red then white | λ^(+1/2) | λ^(−1/2) | unwhitened LIGO power: structure in a band, flat beyond |
| PW, the page's then white | 1 | λ^(−1/2) | reported only |
| R, red | λ^(+1/2) | λ^(+1/2) | reported only |

**Why λ^(−1/2) stands for white.**
- A span of width w over white power has a mean whose spread falls as w^(−1/2).
- A sine of wavelength λ moves the mean of a span about λ wide by about its amplitude.
- So amplitudes falling as λ^(−1/2) make span means vary with width roughly as white power's do.

This is a rough correspondence, named and not shown. RW's peak at λ = 1 stands where unwhitened LIGO power varies most,
at about the start thumb (LBR started with a thumb of 1 s).

**The streams' phases** are KSW run 5's, set by seed:
- the forty test streams are seeds 5 to 44;
- the band's eight sets of forty fresh streams are seeds 1,000 to 1,319.

The stream does not change (`change` off, T = 0).

**How the page's code runs.** The page's `paintMean` is replaced by the same closed form with A_m in place of 1, and
the marks are taken off as the page takes them. For P the page's own `paintMean` is kept. Everything else is the page's
own:
- the floor (H_MIN = 10⁻⁶);
- the start at p = 0 with a thumb of 1;
- `write` with the quarter;
- K = 16, 32, 64 and 128, for 2,000 acts;
- the balance (the tree of beams, checked against route B every write).

## Measures

For each stream, shape and K, the written balance browse gives:
- **the acts at the floor:** acts ending with a thumb at most 10⁻⁶ · (1 + 10⁻⁷);
- **travel:** log₁₀ of the pivot's range over the 2,000 acts, in start thumbs;
- the median of log₁₀ thumb, reported.

For each shape and K, the statistic is the median over the forty test streams.

**The band (R1668).** The band is run before the test streams and written to its own file.
- The eight sets of forty fresh streams give, for each K, eight values of each difference of medians:
  - d_PRW = median travel (P) − median travel (RW);
  - d_PW = median travel (P) − median travel (W).
- The band b is twice their standard deviation across the eight sets.

## Predictions

- **T0.** The code is right:
  - in every balance write the two routes keep the same slot;
  - after every write the quarter's span is at the level to within 10⁻⁹ · max(1, |v|);
  - P run with KSW run 5's own hand-written mark (c = tan(π/8)) gives, for every one of the forty test streams at every
    K, exactly the acts at the floor that `runs/ksw/run5.json` records for a quarter;
  - the replaced `paintMean`, given A_m = 1, equals the page's to the last bit on 10,000 random spans.
- **T1.** On W, the written browse rests at the floor in a median of at least 1,800 acts of 2,000, at every K. White
  paint holds it as whitened LIGO power did (LBR run 2).
- **T2.** On RW, the written browse rests at the floor in a median of at most half W's, at every K. Paint with its
  structure in a band frees it from the floor, as unwhitened LIGO power did (LBR run 3).
- **T3.** P travels farther than RW. d_PRW on the test streams exceeds its band b, at every K.
- **T4.** P travels farther than W. d_PW on the test streams exceeds its band b, at every K.

PW and R are reported, with nothing predicted of them.

## Kills

- **TVB** T0 fails. The run is void.
- **TVC** T1 fails.
- **TVD** T2 fails.
- **TVE** T3 fails. Structure confined to a band of scales does not stop the browse travelling: the reading is wrong for
  RW.
- **TVG** T4 fails. White paint does not stop it travelling either.

## Reported as measured

For each shape and K:
- the median and range over the forty streams of the acts at the floor, the travel and the median log₁₀ thumb;
- the band's eight set medians;
- d_PRW and d_PW with their bands.

## Runs

### Run 1 (19 Dec 2026, Tom: "yes", to running TRV once and then stopping the series)

**What ran.**
- `node runs/trv/trv.mjs band` ran the band first: 3,840 browses (shapes P, RW and W, 4 K, 320 fresh streams) in
  731 s. Its output is `runs/trv/run1-band.txt`, with rows in `run1-band.json`.
- `node runs/trv/trv.mjs test` then ran the code checks and the forty test streams: 960 browses in 163 s. Its output is
  `runs/trv/run1.txt`, with rows in `run1.json`.
- The sha256 values are in `run1-sha256.txt`.

**Verdict.** T0 and T2 held. T1 (TVC), T3 (TVE) and T4 (TVG) were killed.

| shape | K | acts at the floor, median [range] | travel (log₁₀ pivot range, start thumbs), median [range] | median log₁₀ thumb |
| --- | --- | --- | --- | --- |
| W | 16 | 1,680 [1,389–1,988] | −0.04 [−1.01 to 2.52] | −6.00 |
| W | 32 | 1,830 [1,449–1,960] | 0.06 [−1.31 to 1.18] | −6.00 |
| W | 64 | 1,935 [1,547–1,990] | 0.05 [−1.61 to 2.48] | −6.00 |
| W | 128 | 1,916 [1,732–1,990] | 0.16 [−1.30 to 2.44] | −6.00 |
| P | 16 | 518 [163–952] | 1.01 [−0.45 to 5.28] | −5.38 |
| P | 32 | 118 [8–1,720] | 1.24 [−1.17 to 5.65] | −3.43 |
| P | 64 | 61 [0–816] | 1.35 [−0.72 to 6.14] | −2.52 |
| P | 128 | 35 [0–1,104] | 1.27 [−0.67 to 6.15] | −2.29 |
| RW | 16 | 18 [2–37] | 0.69 [−0.58 to 2.04] | −2.57 |
| RW | 32 | 0 [0–7] | 0.64 [−0.44 to 2.66] | −1.81 |
| RW | 64 | 0 [0–5] | 1.08 [−0.44 to 2.63] | −1.65 |
| RW | 128 | 0 [0–1] | 1.19 [−0.57 to 3.64] | −1.67 |
| PW | 16 | 530 [417–791] | 0.14 [−0.66 to 2.16] | −5.40 |
| PW | 32 | 234 [160–353] | 0.33 [−0.64 to 1.63] | −4.31 |
| PW | 64 | 143 [51–257] | 0.72 [−0.59 to 2.33] | −3.66 |
| PW | 128 | 117 [61–195] | 0.69 [−0.64 to 3.36] | −3.50 |
| R | 16 | 11 [0–1,991] | 3.47 [1.01 to 6.15] | 1.12 |
| R | 32 | 0 [0–1,993] | 3.48 [1.31 to 5.71] | 1.97 |
| R | 64 | 0 [0–1,993] | 4.30 [1.61 to 5.71] | 2.75 |
| R | 128 | 0 [0–1,994] | 4.44 [1.91 to 5.71] | 2.91 |

| K | d_PRW on the test streams | its band b | d_PW | its band b |
| --- | --- | --- | --- | --- |
| 16 | 0.32 | 0.26 | 1.05 | 0.28 |
| 32 | 0.60 | 1.50 | 1.18 | 1.53 |
| 64 | 0.27 | 2.34 | 1.29 | 2.15 |
| 128 | 0.08 | 2.20 | 1.12 | 2.26 |

**The predictions, one by one.**
- **T0 held.** The code is right:
  - the routes kept the same slot in every balance write;
  - the worst quarter span after a write was 4.4·10⁻¹⁶, relative;
  - P run with KSW run 5's own mark reproduced its acts at the floor in 160 of 160 browses;
  - the shaped closed form, all A_m = 1, equalled the page's to the bit on 10,000 of 10,000 spans.
- **T1 killed (TVC), at one K.** On W the written browse rests at the floor in a median of 1,830 to 1,935 acts at
  K = 32 to 128, but only 1,680 at K = 16. Its median thumb is the floor itself at every K. White paint holds the browse
  as whitened LIGO power did, except at K = 16, where it rests a little less than predicted.
- **T2 held.** On RW the written browse rests at the floor in a median of 0 to 18 acts, far under half W's. Paint with
  its structure in a band frees the browse from the floor, as unwhitened LIGO power did.
- **T3 killed (TVE).** P travels farther than RW beyond the band only at K = 16 (0.32 against 0.26). At K = 32 to 128,
  d_PRW is 0.08 to 0.60 against bands of 1.5 to 2.3.
- **T4 killed (TVG).** P travels farther than W by 1.05 to 1.29 in log₁₀ (eleven to nineteen times) at every K. That
  exceeds the band at K = 16 (0.28) but not at K = 32 to 128 (1.5 to 2.3).

**Why the bands at K ≥ 32 are wide.** P's travel has a heavy tail.
- Of P's 160 browses (40 streams × 4 K), 48 range past 1,000 start thumbs. Only 1 of RW's does, and none of W's.
- A set of forty fresh streams can therefore have a median of 0.6 or of 4.1. The band, sized as planned from the
  spread of eight set medians, is wider than the differences the medians show.
- The plan's statistic, a median, misses the tail where P and the others differ most. That is recorded, not counted:
  the verdicts stand as planned.

**Reported, not predicted: R, red at every scale, travels farthest.**
- Median travel is 3.5 to 4.4 in log₁₀, 3,000 to 28,000 start thumbs, and 85 of its 160 browses range past 1,000.
- Its median thumb is 10 to 800 start thumbs. Most of its browses rest at the floor almost never, but a few rest there
  in nearly every act (up to 1,994 of 2,000).
- PW (the page's below the start thumb, white above) travels about as little as RW, 0.1 to 0.7. It rests at the floor
  in a median of 117 to 530 acts.

**What run 1 shows.**
- **Where the browse's thumb settles follows where the stream's amplitude lies:**

  | shape | median thumb |
  | --- | --- |
  | W, its brightness finest | the floor |
  | PW | 10⁻⁵·⁴ to 10⁻³·⁵ |
  | P | 10⁻⁵·⁴ to 10⁻²·³ |
  | RW, peaked at the start thumb | 10⁻²·⁶ to 10⁻¹·⁷ |
  | R, brightest at the coarsest scales | 10¹ to 10³ |

  The pivot's range grows with that thumb.
- **So how far the browse travels is the stream's.** The write frees it from the floor wherever the stream has
  structure above the finest grain (T2, and PW and R). How far it then goes is set by the scales where the stream is
  bright.
- **The reading behind LBR runs 2 to 5 was half right:** travel is the stream's, not the cycle's. Its stronger form,
  that only a stream with the same amplitude at every scale makes the browse travel, is not shown. A stream red at every
  scale travels farther than the page's. What the page's stream adds is a heavy tail: some of its browses go far.
- This ends the browsing series (KSW, LBR, TRV), as planned before the run.
