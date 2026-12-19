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
