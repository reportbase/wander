# WVD: a weak value as the far reading 1/s, on measured data

7 December 2026. Tom: "1 then 2", the second of Claude's two quantum tests after QRC (R1548). Predictions committed
before any point of the figure below was read.

## Data

Iinuma, Suzuki, Taguchi, Kadoya, Kitajima, Nagata, Teramoto and Hofmann, "Weak measurement of photon polarization by
back-action-induced path interference", New J. Phys. 13, 033041 (2011), arXiv:1012.0896, CC BY (open access). The weak
value of the diagonal Stokes operator, read from conditional count probabilities, post-selection fixed (H), the
pre-selection angle φ varied; the paper's prediction 1/tan φ, diverging at φ = 0, and a back-action-corrected curve that
caps it there. Fig. 2 of the arXiv source (`figure2.eps`, CorelDRAW vector PostScript, about 26 markers) read from its
vectors; axes from the tick marks and labels. A search for deposited tables found none (Sponar et al. 2015's sweep is a
raster figure; Zhou et al. 2014 has no separate gain).

## The reading

With real states, the pre-selection at slope s = tan φ against the post-selection, the weak value 1/tan φ = 1/s is the
exchange's far reading (R1043): the reading of the pre-selection taken from the post-selection's side. Its divergence at
φ = 0 is the horizon, and A_w·tan φ = 1 is s × (1/s) = 1. Nothing here is new quantum mechanics; the test is whether the
measured points carry the reading's form, and where they stop (the horizon is never reached: back-action caps it).

## Predictions

W1. The markers read from the vectors: a φ axis and a weak-value axis fixed by labelled ticks; at least 20 points.
W2. For |φ| ≥ 4°: A_w·tan φ (the product s × 1/s) has median within 0.10 of 1, and every point within 0.35 of 1.
W3. Odd: pairing ±φ, A_w(−φ) = −A_w(φ) with median |A_w(φ) + A_w(−φ)| / |A_w(φ)| below 0.15 over the pairs found.
W4. For |φ| < 4°: every point has |A_w| below |1/tan φ| (the horizon not reached; capped).

Kill: any of W1–W4 failing as stated. No error bars are expected in the figure; none are invented. What a pass shows:
the weak value behaves as the far reading of the pre-selection, its product with the slope 1, its divergence a horizon
that back-action keeps from being reached. Quantum mechanics passing; the sorting a reading.

## Runs

(below, as they come out; nothing above this line edited after the run)

### Run 1 (7 December 2026; `python3 runs/wvd/wvd.py <figure2.eps>`, output `runs/wvd/run1.txt`, points `runs/wvd/iinuma-fig2.json`)

- **W1, not killed.** 27 markers read from the vectors (the legend's excluded): φ from −50° to 50°, at 5° steps and
  closer near 0 (±2.1°, ±3.9°, ±6.1°, ±7.9°, 0); the tick fits exact to 0.014° and 0.010. No error bars in the figure.
- **W2, killed.** For |φ| ≥ 4° (22 points) A_w·tan φ has median 1.155, not within 0.10 of 1, and ranges 0.58 (±50°) to
  1.45 (25°): the measured points run 15–30% above 1/tan φ for |φ| between 10° and 45°, and below it at ±50°.
- **W3, not killed.** Odd: over 13 pairs, median |A(φ) + A(−φ)|/|A| 0.116.
- **W4, killed** by one point: at φ = −3.94°, |A_w| = 15.96 against |1/tan φ| = 14.52 (at my 4° boundary). The two at
  ±2.1° (−19.3, 20.95) are below 1/tan φ (about 27), the horizon not reached; the point at φ = 0 reads 7.1, finite.

Post hoc, not counted: the figure's legend has three entries, experimental values, a theoretical prediction and the
theoretical weak value. Read from the vectors, one curve is 1/tan φ (the weak value: 1.20, 2.85, 5.71 at 40°, 20°, 10°);
the paper's prediction for the measured quantity runs above it (about 1.43, 3.33, 6.91), by the same 15–30% as the data.
So the measured quantity is not the bare weak value: the paper's model of its finite-strength measurement predicts the
excess, and my predictions were set against the wrong curve (my reading of the paper, from its abstract and figure, not
its model). The data's form, odd, diverging toward φ = 0 and capped there, holds; the bare reading 1/s is the
infinitesimal-strength limit, which this experiment does not reach. A fair test would set the predictions against the
paper's own back-action formula, or use data taken nearer the weak limit. Not in any paper.

*Note, 28 December 2026* (`plans/physics-cold-13.md`): "the measured points run 15–30% above 1/tan φ for |φ| between 10°
and 45°" is true of seven of those sixteen. They run from 0.71 to 1.45 of it, with a middle of 1.20, and over the
paper's own curve from 0.59 to 1.20, with a middle of 0.99. The verdicts stand.
