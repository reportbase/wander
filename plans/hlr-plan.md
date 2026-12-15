# HLR: the beam's tail meter raced against Hill's estimator

*Plan, predictions and kills written 15 December 2026, before any script of the run and before the data were read for
it (Claude; Tom: "yes, write the plan for the Hill race", after TIX). The predictions come from `runs/hlr/model.py`
(output `runs/hlr/model.txt`, seed 20261224): the laws alone, no data. The code was checked free first (no
`plans/hlr-plan.md`, no `runs/hlr/`, no HLR in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

TIX showed one register reads a stream's tail index α with no record kept: the beam's wide hold band, its steady
variance δ/(2α) in the limit. That was a feasibility result; the physics paper's §13.2 row says "not raced". The
standard way to read α is Hill's estimator (Hill 1975), which keeps the largest values of the stream, sorts them and
takes a logarithm of each. HLR races the two on the same streams and asks what the store-nothing read costs against a
stored one:
1. **At what memory does Hill match the beam?** Hill's error falls as the number k of stored values grows (about
   α/√k from its variance, plus a bias from the law's shape as k reaches into the body). The beam stores six numbers.
2. **Which wins at large k, and by how much?**
3. **What does each spend?** Memory, comparisons, and calls (Hill k + 1 logarithms; the beam none).

The race could go either way at a given k, and the model says where it turns.

## The two readers

- **The beam**: TIX's W4 (step δ = ln 2/16, band w = 4 ln 2, b = 16 exact), pivot H from the corner H = 1, its exponent
  an exact count K of 2^−40 doublings, as RTD and TIX. Its meter is now self-contained, unlike TIX's, which measured e
  from the arm's median (a writer's number): α_B = δ/(2·Var), Var the variance of ln H about its own mean over the
  measured cycles, from two running sums of K and K² (exact integers; one conversion and one division at the end). It
  stores the pivot, the band's two edges, K and the two sums. A cycle is two comparisons and at most three
  multiplications.
- **Hill**: on the same values, folded by the exchange, z = max(s, 1/s) (a comparison and at most one division; z has
  the same tail index α as s, both tails together). The k + 1 largest z are kept in a heap as the stream passes (a
  comparison a value, log k more on an entry). At the end α_H(k) = k / Σ_{i≤k} ln(z_(i)/z_(k+1)): k + 1 logarithms.
  k = 4, 16, 64, 256, 1024, 4096.

Both read the same 480,000 values of each arm: cycles 20,001 to 500,000 of TIX's protocol (the beam's first 20,000
cycles settle it and are not measured; Hill skips the same values).

## The data

TIX's: LIGO H1 and L1, segments 1245000000 and 1258000000, whitened and IQR-scaled (FDD's loader, by name; sha256 as FDD
run 1); five arms a segment (T = |L/H|, α = 1; d1 to d4, ratios of totals of d squares, α = d/2), each shuffled with
TIX's seed 20261223 and its first 500,000 values read. The same values TIX read, so the beam's own numbers repeat TIX's
streams with the self-contained meter.

## The model's numbers (`model.txt`, 1,000 streams of each exact law)

α̂/α, median (0.5th–99.5th percentile):

| reader | T | d1 | d2 | d3 | d4 |
| --- | --- | --- | --- | --- | --- |
| beam | 1.000 (0.918–1.090) | 0.961 (0.902–1.038) | 0.940 (0.864–1.011) | 0.931 (0.854–1.029) | 0.922 (0.809–1.051) |
| Hill 64 | 1.007 (0.767–1.360) | 1.009 (0.735–1.392) | 1.009 (0.749–1.387) | 1.000 (0.749–1.420) | 1.002 (0.743–1.447) |
| Hill 256 | 1.004 (0.868–1.170) | 1.001 (0.861–1.182) | 1.001 (0.853–1.173) | 0.994 (0.844–1.193) | 0.992 (0.852–1.178) |
| Hill 1024 | 1.001 (0.925–1.082) | 1.001 (0.927–1.081) | 1.000 (0.917–1.086) | 0.993 (0.920–1.076) | 0.984 (0.916–1.069) |
| Hill 4096 | 1.000 (0.963–1.041) | 1.001 (0.962–1.042) | 0.997 (0.959–1.037) | 0.987 (0.948–1.029) | 0.967 (0.928–1.004) |

Hill at k = 4 and 16 spreads over factors of 2 to 10 (bands in `model.txt`). The beam's error is mostly its finite
band's bias (0.92 to 1.00 of α), not its spread; Hill's is spread at small k and bias (from the law's shape) at the
largest.

**The race's measure**: the RMS over the ten arm-streams (five arms, two segments) of α̂/α − 1, one number per reader:

| reader | stored values | median | band | Hill below the beam |
| --- | --- | --- | --- | --- |
| beam | 6 numbers | 0.0641 | 0.0351–0.0947 | |
| Hill 4 | 5 | 0.727 | 0.243–3.131 | 0.000 of pairs |
| Hill 16 | 17 | 0.262 | 0.119–0.608 | 0.000 |
| Hill 64 | 65 | 0.124 | 0.063–0.222 | 0.022 |
| Hill 256 | 257 | 0.0594 | 0.0291–0.1024 | 0.566 |
| Hill 1024 | 1025 | 0.0312 | 0.0145–0.0486 | 0.990 |
| Hill 4096 | 4097 | 0.0215 | 0.0127–0.0308 | 1.000 |

Read from the laws alone: Hill matches the beam at about 256 stored values and 257 logarithms; with fewer it loses, by
a factor of 2 at 64 and 4 at 16; with 1,024 or more it wins, by a factor of 2 to 3. At equal memory (a handful of
numbers) the beam is better by more than a factor of 10.

## Known beforehand

- Hill's estimator and its trade between variance (α/√k) and bias (second-order regular variation) are classical
  (Hill 1975; Hall 1982; de Haan and Ferreira 2006). Streaming top-k by a heap is classical. Nothing about the beam as a
  tail meter was found in TIX's search; not searched further here.
- TIX run 1 on these streams: the beam's meter from the median read 0.89 to 1.01 of α, in band and ordered.
- FDD and TIX: on 1258000000 the laws' centres are off; the tails held at the beam's coarse resolution. Hill at k = 1024
  and 4096 reads the top 0.2% and 0.85% of z, at a resolution of ±4 to 8%: finer than anything yet applied to these
  tails.

## Keep the case

As TIX: strain an amount, each channel over its IQR a unit relation, ratios and totals slopes; α, ln and the variance the
writer's account. Hill's logarithms are the writer's too, and they are inside the reader: that is the cost counted.

## Predictions (written before the run)

- **H1, the race turns where the laws say.** The RMS over the ten arm-streams lies in its band for the beam and for
  Hill at 64, 256, 1024 and 4096 (the table above), and orders Hill 64 > beam > Hill 1024 > Hill 4096 (the beam against
  Hill 256 reported, a coin flip on the model: 0.566).
- **H2, each reading in its band.** Each α̂ on each segment lies in its band from the table: the beam and Hill at 64 and
  256, 30 numbers (Hill at 4 and 16 reported). If the laws were exact about 0.3 would fall out by chance; three or more
  well under 1% of the time.
- **H3, the tail index holds at fine resolution.** Hill at 1024 and 4096, 20 numbers, each in its band. This tests
  TIX's question 3 more finely than TIX could: that a total of d squares has tail index d/2 whatever the centre, on both
  segments.
- **H4, the cost.** The beam: no ln, exp, root or power inside its loop, each pivot within 10⁻⁹ of its exact count, six
  numbers stored. Hill: no call while the stream passes, k + 1 logarithms at the end, k + 1 values stored. Counted and
  reported.

**Kills.**
- **KHA:** H1 fails: the beam's RMS or any of Hill's (64 to 4096) out of band, or the order fails. The laws do not
  price the race on measured streams.
- **KHB:** three or more of H2's 30 numbers out.
- **KHC:** three or more of H3's 20 numbers out. The tail index of a total of d squares is not d/2 on this strain at a
  resolution of ±4 to 8%; that would also bear on TIX's reading, and would be a finding about the strain, not the race.
- **KHD:** H4 fails.

Named risks, not widened for:
- **Correlated samples.** Consecutive samples in a block are nearly independent; a correlation changes how many
  independent values the top-k holds, so Hill's spread on data can be wider than the model's.
- **Hill's bias on the real law.** At k = 4096 Hill already reads 0.967 of α for d4 on the exact law; a real law whose
  near tail differs moves Hill's largest k first.
- **The beam's meter about its own mean** differs from TIX's (about the median) by the square of the beam's offset
  (up to 0.019 in ln on 1258000000, a shift under 3% in Var for d4).

## What it would and would not show

It would show, at the size measured: what a read that keeps nothing costs against a standard read that keeps the top of
the record, on measured streams whose tail index is known from how they were taken. The model's answer, to be tested:
the beam equals Hill with about 256 stored values and 257 logarithms, and loses to Hill with a thousand or more by a
factor of 2 to 3. Either way it says where the SHV's route is preferred (memory, no calls, one register) and where the
DHV's is (resolution, given the record), at the size measured (R1627).

It would not show which is better for a stream that changes: following a change of α was not raced (Hill over the whole
record would follow slowly, a sliding Hill needs a sorted window; the beam relaxes in about a thousand cycles). Nor is
the beam's band width tuned: one width, TIX's W4. Hill's k is shown at six values, not chosen by a rule.

## Data

As TIX: LIGO H1 and L1, 1245000000 and 1258000000, 512 s (GWOSC, CC BY 4.0; sha256 as FDD run 1), cached at
`/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "run hlr"; `runs/hlr/hlr.py`, `runs/hlr/run1.txt`)

**KHA killed**, by one number: Hill at k = 4096's RMS over the ten arm-streams, 0.0341, above its band (0.0127–0.0308).
KHB, KHC and KHD not killed. The order H1 asked for held.

- **The race (H1).** RMS of α̂/α − 1 over the ten arm-streams: beam 0.0588; Hill at 4, 16, 64, 256, 1024, 4096:
  2.24, 0.239, 0.165, 0.0649, 0.0346, 0.0341. All in band but Hill 4096. Order Hill 64 > beam > Hill 1024 > Hill 4096
  held. Hill at 256 came out just above the beam (1.10 of it; the model's coin flip). Over the beam: Hill 64 2.8, Hill
  1024 0.59, Hill 4096 0.58.
- **What killed it.** Hill at 4096 gained almost nothing over 1024 on the data (0.0341 against 0.0346), where the model
  said 0.022 against 0.031. It read low on most arms (T 0.975 and 0.978 of α, d1 0.975 and 0.978, d4 0.927 and 0.941):
  at the top 0.85% of the stream the real laws' near tail bends Hill down more than the exact F(d, d) does. That is the
  named risk "Hill's bias on the real law", at a size the model did not give it.
- **H2 held: 0 of 30 out.** The beam read 1.007, 0.981, 0.912, 0.946, 0.947 of α on 1245000000 and 0.980, 0.941, 0.944,
  0.913, 0.921 on 1258000000, every one in band; Hill at 64 and 256 all in band.
- **H3 held: 1 of 20 out.** Hill at 4096 for d4 on 1245000000, 0.927 against 0.928–1.004. Hill at 1024 all in band: the
  tail index d/2 holds on both segments at ±8%, finer than TIX's beam could resolve.
- **H4 held.** The beam's loop: no call, pivots within 3.6·10⁻¹³ of their counts, six numbers stored. Hill: no call while
  the stream passed, 4,097 values stored, 4,097 logarithms at the end of each stream.
- **Reported.** Hill at 4 and 16: 1 of 20 out of its (wide) band (d4 at k = 4 read 8.0 of α).

What it shows, at the size measured: the model priced the race well up to k = 1024. On ten measured streams the beam,
keeping six numbers and calling nothing, matched Hill keeping about 256 values and taking 257 logarithms (Hill 256 at
1.10 of the beam's error), and lost to Hill keeping 1,024 by a factor of 1.7. Past 1,024 Hill gained nothing on these
streams, so the beam's deficit on measured data is about 1.7, not the model's 2 to 3: the stored read's extra
resolution runs into the real law's shape before its variance runs out. Where each route is preferred: the beam for
memory (forty times less at equal error) and calls (none against 257); Hill, given the record, for resolution, by a
factor under two. The kill stands; a run that prices Hill's bias on the real law first would be a new run with its own
prediction.
