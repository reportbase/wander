# FDC: why the second LIGO segment departs from F(d, d)

14 December 2026. Tom: "yes", to "Want me to write the plan for option 1?", option 1 being "Find out why segment
1258000000 departs". The code FDC was checked free first: no `plans/fdc-plan.md`, no `runs/fdc/`, not in SPN.

## The question

FDD run 1 (`plans/fdd-plan.md`, runs §32) read FWD's two LIGO segments as ratios of totals of d squared whitened
samples, H over L, and predicted from F(d, d) alone each arm's lean D_m, its spending D_6(n) and what a pass forgets
H_1. On 1245000000 every prediction held. On 1258000000 KFL and KFE were killed: d = 2 leans 9% over F(d, d) at every
depth, d = 3 and 4 about 8% under, the shallowest depths up to 25% off. The control (d = 0, the Cauchy) and d = 1 held
on both. What in 1258000000 departs?

## What the moments already say

`runs/fdc/model.py` (output `runs/fdc/model.txt`) opened the two segments, whitened and IQR-scaled exactly as FDD, and
measured each channel's second moments: autocovariance at lags 0 to 3, kurtosis, the correlation of squares at lags 1
to 3, the variance of each 1 s block, and the H1–L1 correlation. It read no slope and computed no lean of the data.
From the moments alone it computed three models of each arm by OBP's cycle (Imhof's 1961 formula for the ratio of two
Gaussian quadratic forms, checked against F(d, d) to 2·10⁻¹⁶ at unit eigenvalues):

- **Z**: Gaussian, each channel at its measured variance, samples independent.
- **C**: Gaussian, each channel's measured d × d covariance (lags 0 to d − 1).
- **B**: Gaussian within each 1 s block at that block's measured variance, samples independent (a scale mixture of
  F(d, d) over the 508 blocks, H1's and L1's paired in time).

Set beside FDD run 1's numbers, already seen, they answer part of the question. This is a reading of numbers in hand,
not a test:

- **Correlation between samples is not the cause.** The largest correlation is L1's on 1258000000 (+0.067 at lag 1,
  −0.072 at lag 3). Any correlation lowers the effective number of squares below d (Satterthwaite), and F(ν, ν)'s lean
  is least near ν ≈ 2.55, so correlation would move d = 2 up and d = 3, 4 down, the signs seen. But at the measured
  size (d_eff 1.991, 2.980, 3.958 for L1) C moves the leans from F by at most 1.9% at m = 2 to 8, except d = 3 at m = 3
  (+7%, where the data moved −25%), against the 7 to 10% the data moved at m = 8.
- **Slow changes of variance explain 1245000000's small under-lean.** H1 on 1245000000 is loud in stretches: its 1 s
  block variances spread by 0.18 of their mean (0.022 for steady Gaussian noise, the largest 3.9 times the median), its
  squares correlated by 0.21 at every lag, its kurtosis 4.0. B on that segment lies within 2.2% of FDD's data at m = 8
  (d = 2 0.03256 against 0.03329, d = 3 0.01636 against 0.01623, d = 4 0.07187 against 0.07200), where F(d, d) was 2 to
  7% off.
- **On 1258000000 none of the three closes the gap.** Its block variances are near steady (spreads 0.025 and 0.060),
  so B ≈ Z ≈ C ≈ F: at m = 8 B gives 0.03293, 0.01700, 0.07412, and the data 0.03525, 0.01531, 0.06873 (+7.0%, −9.9%,
  −7.3%). What is left is dependence that second moments and slow variance do not carry: H1's squares are correlated
  at short lags (+0.028, +0.015, +0.002 at lags 1 to 3, where its sample correlations would give 0.0000, 0.0003,
  0.0000), or the shape of the marginal itself (H1's kurtosis 3.24).

## The test

Two arms that FDD did not run separate the two that are left.

- **Local shuffle, S64.** In each channel separately, permute the samples within each window of 64 consecutive samples
  (16 ms; 32,512 windows a channel, seed 20261214 for H1 and 20261215 for L1). This destroys any dependence shorter
  than 16 ms and keeps each sample's marginal and every change of variance slower than 16 ms, so it keeps what B
  describes. Then form FDD's arms d = 0 to 4 from the shuffled series exactly as FDD (blocks of d consecutive samples)
  and estimate D_m, D_6(n) and H_1 as FDD (tie-named float64 cycle, depth 12, plug-in with Miller–Madow).
- **Full shuffle, S∞**, reported, not predicted: each channel permuted whole (seeds 20261216, 20261217). It destroys
  every dependence and mixes loud stretches into quiet, so on 1245000000 it no longer follows B.

The reference for S64 is B, computed before any shuffled arm is read; the table is `runs/fdc/model.txt`.

## Predictions

Written before the shuffled arms are formed. Tolerance: |D̂ − D_B| ≤ max(5% of D_B, 3·10⁻⁴), at m = 2 to 8 and for
D_6(n), n = 0 to 4.

- **L1, the gap closes (1258000000).** Under S64, d = 2, 3 and 4 lie within the tolerance of B at every m and n, and
  Ĥ_1 within 0.002 bits of B's. If held: what departs in 1258000000 is dependence shorter than 16 ms, not the marginal.
- **L2, the shuffle changes nothing it should not (1245000000).** Under S64, d = 2, 3 and 4 lie within the tolerance of
  B and Ĥ_1 within 0.002 of B's (unshuffled, they already do but for d = 3 at m = 3, 4% over).
- **L3, the pairs are untouched (both).** Under S64 the d = 0 and d = 1 arms change from FDD's unshuffled values by at
  most 3·10⁻⁴ bits in each D_m and D_6(n), and by at most 0.001 in Ĥ_1: a single pair's law is the product of the two
  channels' local marginals, which a local shuffle keeps.

**Kills.**
- **KLS:** L1 fails. The cause survives a 16 ms shuffle: the marginal's shape, or structure slower than 16 ms and
  faster than the 1 s blocks B uses. Said as such, with S∞ beside it.
- **KLC:** L2 or L3 fails. The shuffle itself changes what it should keep, and L1's reading cannot stand.

## What it would and would not show

It would show where 1258000000's departure lives: below 16 ms (dependence a whitening of a 4 s window leaves at short
lags), or in the marginal. Either way FDD's model is the equal-scale normal, and the question is only which of its
assumptions the segment breaks. It would not rescue FDD's killed predictions: those stay killed. Nor would it say what
in the detector makes the dependence. Every tool is classical (Imhof's formula, Satterthwaite's effective degrees of
freedom, scale mixtures, permutation tests); the cycle's three quantities on them are OBP's and FDD's.

## Data

FWD's two segments as FDD (GWOSC, 512 s at 4096 Hz from GPS 1245000000 and 1258000000, CC BY 4.0), sha256s as
`plans/fdd-plan.md`; cached at `/tmp/bit-cache`, not committed. No KiDS arm.

Also in this change: `runs/bit/bit.py`'s run is put under `if __name__ == "__main__":`, so that importing it for
`ligo()` and `kids()` (as OBP's `obp.py` does) no longer runs BIT run 1 and rewrites `runs/bit/run1.txt`. No number
moves.

## Runs

### Run 1 (14 December 2026; Tom: "run fdc"; `python3 runs/fdc/fdc.py`, output `runs/fdc/run1.txt`)

**KLS and KLC killed.** L2 held; L1 and L3 failed.

- **L1 failed (1258000000).** The 16 ms shuffle leaves the gap where it was: at m = 8 S64 gives 0.03549, 0.01571,
  0.06911 for d = 2, 3, 4, against B's 0.03293, 0.01700, 0.07412 and the unshuffled 0.03525, 0.01531, 0.06873
  (+7.8%, −7.6%, −6.8% from B). Every depth from 2 to 8 is outside the 5% band for all three, and H_1 for d = 2 and 4.
- **The full shuffle (reported) says where the cause is.** S-inf, which removes every dependence and keeps only each
  channel's marginal, gives 0.03509, 0.01573, 0.07021: the same gap (+6.6%, −7.5%, −5.3%). On 1258000000 the departure
  is in the marginal of the whitened, IQR-scaled strain, the shape of a single sample's law, not in how samples
  depend on one another at any range. H1's kurtosis there is 3.24, against 3 for normal noise (`model.txt`).
- **L2 held (1245000000).** S64 within the band of B for d = 2, 3 and 4 at every m and n, and in H_1 (d = 4 at m = 8
  0.07212 against 0.07200). Unshuffled was within the band too. S-inf moves d = 4 to 0.07306 (+1.5%), the loud
  stretches mixed into the quiet.
- **L3 failed on d = 1.** d = 0 moved by at most 1.0·10⁻⁵ under S64, as predicted. d = 1 moved by up to 1.26·10⁻³ bits
  in a D_m on 1245000000 and 7.3·10⁻⁴ on 1258000000, and its Ĥ_1 by 7.6·10⁻⁴, over the 3·10⁻⁴ bound. The full
  shuffle moves d = 1 by about as much, so the change looks like the sampling noise of re-pairing two million
  samples, whose size grows with a lean near half a bit (d = 0's, near zero, barely moves); the bound was set below
  it. Not tested further; the kill stands.
- **What it says.** FDD's model is right where the strain is an equal-scale normal; 1245000000's small under-lean
  is H1's slow changes of loudness (B, as the plan's moments read); 1258000000's departure is the shape of the
  marginal itself. Correlation, slow variance and dependence under 16 ms are each ruled out as its cause by this run
  (the first by the moments, the second by B ≈ F there, the third by S64 and, with any range, S-inf).
