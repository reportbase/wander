# KMS: K from a thing's own parts

*Plan, predictions and kills written 15 December 2026, before any script of the run and before the data were read for
it (Claude; Tom: "we might be able to infer the size of k actual"; "there is probably multiple ways but maybe it simply
itself, or it's mass."; "yes, record the hypothesis and write the plan"). The predictions come from `runs/kms/model.py`
(output `runs/kms/model.txt`, seed 20261228); no data. The code was checked free first (no `plans/kms-plan.md`, no
`runs/kms/`, no KMS in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

R1657: K is the one thing a reader has, its own capacity. The open hypothesis (SPN, "The K-is-mass hypothesis"): a
thing's K is the thing itself, its count of parts or its mass. That can mean three things for a thing of n one-bit parts:
- **(a)** K = n, a write of log₂ n bits;
- **(b)** K = 2ⁿ, n bits, extensive;
- **(c)** the parts' faces summed (mass is faces summed until they cancel, R1641): the sum keeps H(Bin(n, ½)) bits, so
  K_eff = 2^H ≈ √(πen/2), and the smallest step at the corner, w = π/K_eff ≈ √(2π/(en)) = 1.520/√n, falls as n^(−½):
  the classical counting limit (shot noise; the de Vries–Rose law).

KMS tests reading (c) on measured parts: that a sum of n independent faced parts keeps the binomial's bits, so K_eff
grows as √(πen/2), and that correlation among the parts breaks it in the direction WRI found (more spread, more bits).

## The model's numbers (`model.txt`)

| n | (a) bits | (b) bits | (c) bits | K_eff | √(πen/2) | w = π/K_eff |
| --- | --- | --- | --- | --- | --- | --- |
| 16 | 4 | 16 | 3.0465 | 8.262 | 8.265 | 0.380 |
| 256 | 8 | 256 | 5.0471 | 33.06 | 33.06 | 0.0950 |
| 4096 | 12 | 4096 | 7.0471 | 132.2 | 132.2 | 0.0238 |
| 65536 | 16 | 65536 | 9.0471 | 529.0 | 529.0 | 0.00594 |

w√n tends to √(2π/e) = 1.52035 (exactly at n ≥ 64 to five figures). A 75% two-choice step on the same sum, in ln of
the faces' ratio, is 1.908/√n: the same law, its constant set by the criterion. The test statistic: with a bin of
length T holding n photons, each photon's face the half of the bin it arrived in, and S = first − second, independent
parts give Var(S | n) = n, so **V = ΣS²/Σn = 1**. Simulated at Poisson counts (400 hours a case), the band rule
**1 ± (4√(2/B) + 0.01)** for B bins covers the 99% spread with room (e.g. B = 300,000 bins of 20: spread 0.9925–1.0060,
rule ±0.020; B = 3,000 bins of 2,000: 0.936–1.068, rule ±0.113). A trend in the rate, a fraction g over one bin, adds
about n g²/16 to V: for a background drifting 5% in 600 s at 2,000 photons a second, 10⁻⁶ at T = 1 s, 10⁻³ at 10 s,
0.9 at 100 s, 23 at 300 s.

## Known beforehand

- WRI run 1: LIGO's turn faces summed in blocks keep the binomial's bits only when shuffled; in time order their
  sums' variance grew to 1.86 times the binomial's at n = 1024 (killed). Faces' independence is the play's.
- Classical: a Poisson process given n events in an interval places them independently and uniformly (the order
  statistics property), so the split between halves is Bin(n, ½); the binomial's entropy ½ log₂(πen/2) + O(1/n);
  shot noise and the de Vries–Rose law (a counting detector's step falls as n^(−½)). KMS reproduces these on measured
  photons. The reading, a thing's capacity set by its own parts' faces summed, is the hypothesis's; not tested here is
  whether any material thing's K is its mass (below).

## Keep the case

- A photon's face is which half of its bin it arrived in: one bit, a K = 2 split. The bin is the writer's choice of
  thing; n is a count of parts, not a write.
- V, Ĥ and K_eff are a writer's measures over many bins (N geometry's), not a read.

## The data

Fermi GBM NaI detector n0, continuous time-tagged events, two hourly files: `glg_tte_n0_190814_01z_v00.fit.gz` and
`glg_tte_n0_190814_02z_v00.fit.gz` (HEASARC, `FTP/fermi/data/gbm/daily/2019/08/14/current/`; NASA, public; sha256
recorded at the run). All energy channels; the TIME column; bins only wholly inside the file's good-time intervals (the
SAA passages out). Bins start at each interval's start; a partial last bin is dropped.

## Predictions

- **M1, the binomial's spread (independent parts).** On each hour, at T = 0.01, 0.1, 1 and 10 s, V lies in 1 ±
  (4√(2/B) + 0.01), B the bins counted. 8 numbers.
- **M2, the bits, K_eff.** At T = 0.01 and 0.1 s on each hour, for every count n held by at least 10,000 bins, the
  plug-in entropy of S | n with Miller–Madow is within 0.04 bits of H(Bin(n, ½)): K_eff within 3% of √(πen/2) where
  n ≥ 16.
- **M3, correlated parts.** At T = 300 s, V > 2 on each hour: the rate's drift over a bin makes the halves' faces
  agree, and the sum keeps more spread than its count of parts gives, as WRI's time order.
- **Reported:** the rate; V at T = 30 and 100 s (the crossover); the n-groups M2 covers; any bin over 5σ in n (a
  burst or a particle event), with M1 recomputed without them.

**Kills.**
- **KMA:** M1 fails anywhere. Measured photons summed over their faces do not keep the binomial's spread where the
  parts should be independent.
- **KMB:** M2 fails anywhere it claims. K_eff of a thing of n measured parts is not √(πen/2).
- **KMC:** M3 fails. Correlated parts do not depart in the predicted direction.

Named risks, not widened for:
- **Dead time** (about 2.6 μs an event) makes neighbouring arrivals repel; across the half's edge only, an O(rate·τ)
  effect on V, under 1% at a few thousand a second; the band's 0.01 is for it.
- **Bursts and particle events** in the hour: correlated parts, M1's risk at 1 and 10 s (reported and recomputed, the
  prediction judged on all bins).
- **The rate's drift** may be faster than 5% in 600 s (an orbit's background swings by tens of per cent): M1 at 10 s
  then fails, the crossover moved.

## What it would and would not show

It would show, at the size measured: that a thing of n measured independent parts, read by its faces summed, keeps
H(Bin(n, ½)) bits, K_eff = √(πen/2), its corner step falling as n^(−½) (a reproduction of the counting limit), and that
parts made to agree by a drifting rate keep more spread than their count gives.

It would not show that a material thing's K is its mass: a bin of photons is a writer's stand-in for a thing of parts,
and what a material thing's parts do is physics. It does not test readings (a) or (b), which need a thing whose parts'
states are counted, not summed. It does not compare the read's laws with the holographic bound (R1608).

## Data

Fermi GBM TTE (NASA HEASARC, public domain), two hourly files of 14 August 2019; downloaded to `/tmp/kms-cache`, sha256
recorded at the run; nothing large committed.

## Runs
