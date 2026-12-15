# WRI: the write's information

*Plan, predictions and kills written 15 December 2026, before any script of the run and before the data were read for
it (Claude; Tom: "yes, write the plan for the write's information", after "but we can frame the write in terms of
information theory."). The predictions come from `runs/wri/model.py` (output `runs/wri/model.txt`, seed 20261225): exact
arithmetic on the laws, no data. The code was checked free first (no `plans/wri-plan.md`, no `runs/wri/`, no WRI in
SPN). Nothing above the "Runs" line is edited after a run.*

## The question

The writes are physics problems: what a thing does with its collisions is the play's, not the framing's. But the write
can be framed in information theory without saying what happens physically, because information theory counts only
what is kept. In that frame:
- **A write keeps one slot of K**, so its capacity is log₂ K bits (R1644), set by K alone.
- **What it carries** is the entropy of the slot it keeps. The paint arrives continuously, with its own heat, and lands
  in the stage's equal-heat slots. Where the play's heat matches the stage's the slots fill evenly and every write
  carries its full log₂ K. Where they differ, the write carries log₂ K − D_K, where D_K is the relative entropy of the
  fills against the stage's even 1/K: **the contrast of the two heats, in bits.** The contrast is not the reader's (a
  read distinguishes nothing); it is what the record of writes shows a writer.
- **A sum keeps few bits.** A whole made of n parts, each a faced one-bit write, carries only the sum of the faces when
  the faces cancel. The parts' record holds n bits; the sum holds H(Binomial(n, ½)), about ½ log₂(πen/2): eleven bits
  of a million. What the sum drops no later step recovers (the data processing inequality). Kept apart, in g groups,
  the faces keep g·H(Bin(n/g)) bits, from 6 (one sum) to n (all apart).

WRI tests both pieces on measured data, with the numbers written first.

## The model's numbers (`model.txt`)

**1. Bits a write carries**, H_K = log₂ K − D_K, D_K in bits (the stage's equal-heat slots, edges tan(jπ/2K) about the
pivot; FDD's D_m are the K = 2^m entries; D₁ = 0 for every law by the exchange):

| law | K = 3 | 4 | 5 | 8 | 16 | 64 | 256 | D_∞ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T (the stage) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| d1 (Jeffreys) | 0.0938 | 0.156 | 0.199 | 0.276 | 0.358 | 0.453 | 0.498 | 0.5431 |
| d2 (Bayes–Laplace) | 0.0144 | 0.0213 | 0.0250 | 0.0293 | 0.0315 | 0.0322 | 0.0323 | 0.0323 |
| d3 | 4.4·10⁻⁵ | 4.1·10⁻⁴ | 0.00132 | 0.00464 | 0.0101 | 0.0156 | 0.0167 | 0.0169 |
| d4 | 0.0110 | 0.0213 | 0.0300 | 0.0470 | 0.0633 | 0.0732 | 0.0743 | 0.0744 |

Read from the laws alone:
- **Where the contrast lives.** At K = 256 the write has caught all of d2's contrast, 99.8% of d4's and 98.7% of d3's,
  but only 91.7% of d1's. d1 is the one law hotter than the stage at the horizon (its tail index ½, TIX), and the
  horizon is where the slots are widest: its contrast is in the far field, where a write of K slots says "it is hot
  there" with a single slot. The others' contrast is at the centre and is caught early.
- **The odd slot.** At K = 3 the write carries 1.585 bits on the stage's own paint; d3's contrast is nearly nothing
  there (4·10⁻⁵ bits), while d1 loses 0.094 bits and d2 and d4 about 0.01.

**2. Bits a sum keeps**, n fair faced bits summed: H(S) = 1, 1.5, 2.031, 3.047, 4.047, 5.047, 6.047 bits at n = 1, 2,
4, 16, 64, 256, 1024; 11.05 at n = 2²⁰. Grouped, 1,024 faces: 6.0 bits as one sum, 20.2 in 4 groups, 64.8 in 16, 195
in 64, 520 in 256, 1,024 all apart.

## Known beforehand

- BIT run 1: the turn's slots on LIGO and KiDS fill evenly to within 3·10⁻⁵ to 2.6·10⁻⁴ bits up to K = 64.
- FDD run 1: the leans D_m (K = 2 to 256) on these readings: within 15% of the law's on 1245000000; off by up to a
  quarter at the shallowest depths on 1258000000; KiDS d1 matches Jeffreys to 0.3% at K = 256. WRI's K = 2^m entries
  repeat FDD's; K = 3 and 5 are new, as is reading them as the write's bits.
- TIX run 1: the tail indices (d1 ½, the turn and d2 1, d3 3/2, d4 2) hold on both segments.
- Classical: Shannon's entropy, the maximum-entropy quantizer (equal-probability slots), relative entropy and its
  refinement under finer partitions, the data processing inequality, the binomial's entropy (½ log₂(πen/2) + O(1/n)).
  The assembly (the write's bits as capacity less the two heats' contrast; a whole's cancelled faces as a sum's lost
  bits) is the reading, not a result.

## Keep the case

- Strain an amount, each channel over its IQR a unit relation, ratios and totals slopes (FDD, TIX).
- A face is the side of the corner a slope fell on, s > 1 or s < 1: one bit, a K = 2 write. Its sum over a block is a
  count, not a write (R1421).
- Entropies and relative entropies are the writer's measures of the record of writes (OBP); nothing here is the read's.

## The data

- **LIGO** H1 and L1, 1245000000 and 1258000000, whitened, each channel over its IQR (FDD's loader by name; sha256 as FDD
  run 1). Part 1: TIX's five arms, all their values. Part 2: the turn's faces, b = [|L/H| > 1], one a sample, about
  2,080,000 a segment, in blocks of n consecutive samples (time order) and, separately, after a shuffle (seed 20261226).
- **KiDS-450 G9** (BIT's rows, sha256 `91d89ea8…`): T = |e₂/e₁| and d1 = (e₂/e₁)², part 1 only; the 553 exact ties at
  s = 1 set aside, as FDD.

Each part-1 estimate is the plug-in relative entropy with the Miller–Madow correction, D̂_K = log₂ K − Ĥ_K, Ĥ_K =
−Σ p̂ log₂ p̂ + (K_obs − 1)/(2N ln 2) (FDD's rule). Each part-2 estimate is the plug-in entropy of the blocks' sums with
the same correction.

## Predictions

- **W1, the write's bits (part 1), FDD's rule.** On 1245000000 for T and d1 to d4, and on KiDS for T and d1, at K = 3,
  4, 5, 8, 16, 64, 256: D̂_K within 15% of the table's wherever the table's is at least 3·10⁻³; |D̂_K| ≤ 10⁻³ wherever it
  is below 3·10⁻⁴; no claim between (d3 at K = 4 and 5).
- **W2, where the contrast lives.** On 1245000000, D̂₂₅₆/D_∞ is lowest for d1 of the four F arms, and below 0.95 for d1
  only. 1258000000 reported (FDD found its centre off; the far-field share is what W2 reads).
- **W3, the sum's bits (part 2).** On both segments, in time order and shuffled, the blocks' sum entropy at n = 1, 2, 4,
  16, 64, 256, 1024 lies in its band (`model.txt` part 3: e.g. n = 64, 4.0320–4.0607; n = 1024, 5.9790–6.0958). In time
  order this is a claim about the strain: whitening leaves consecutive samples' faces independent enough that a block's
  sum keeps the binomial's bits. 28 numbers; if exact, about 0.3 out by chance.
- **Reported:** 1258000000's part 1 against the table; KiDS d2; the grouped bits (exact, no data needed); each segment's
  share of faces up (about ½).

**Kills.**
- **KWA:** W1 fails anywhere it claims. The write's bits are not log₂ K less the laws' contrast on measured data.
- **KWB:** W2 fails.
- **KWC:** three or more of W3's 28 numbers out. A sum of measured faces does not keep the binomial's bits: the faces
  are not independent, and the cancellation keeps more or fewer bits than the count of parts says.

Named risks, not widened for:
- **Time order.** Whitening flattens the spectrum (no second-order correlation) but the face is a nonlinear function of
  two channels; a line or a glitch left in the strain makes neighbouring faces agree, and the sum's spread wider: its
  entropy rises by ½ log₂ of the variance ratio. At n = 1024 the band allows about ±8% in variance.
- **1258000000's centre**, off in FDD, moves part 1 at small K (reported there).
- **The coarsest slot.** At K = 256 the last slot runs from s = 163 to infinity; few values land there for d3 and d4.

## What it would and would not show

It would show, at the size measured:
- that a write's bits are log₂ K less the contrast between the play's heat and the stage's, on measured paint, at odd K
  too, and that the contrast a write of K slots misses lies where the play is hot near the stage's horizon;
- that a sum of measured faces keeps the binomial's bits, so a whole whose faces cancel keeps about ½ log₂ n of its
  parts' n bits, and the rest is gone from the record.

It would not show what any thing does with its writes (physics), nor that nature keeps records or sums faces: the
aggregation is the play's. It does not test K against N (the write of a frame of many arrivals needs a rule for which
slot is kept, which is the play's); nor the stage on a plane.

## Data

LIGO H1 and L1, 1245000000 and 1258000000 (GWOSC, CC BY 4.0; sha256 as FDD run 1); KiDS-450 G9 rows (sha256
`91d89ea8…`). Cached at `/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "run wri"; `runs/wri/wri.py`, `runs/wri/run1.txt`)

**KWC killed**: 15 of W3's 28 numbers out, 13 of them the faces summed in time order. KWA and KWB not killed: W1 held at
all 47 claimed numbers, W2 held.

- **W1 held: 0 of 47 missed.** On 1245000000 every arm's D̂_K at K = 3 to 256 matched the law's: d1 0.09382, 0.15533,
  0.19887 at K = 3, 4, 5 (law 0.09383, 0.1558, 0.1991), 0.49918 at 256 (0.4984); d2 0.01434 at K = 3 (0.01441); d4
  0.01029 at K = 3 (0.0110, within 7%); the turn under 10⁻⁵ at every K. KiDS: the turn under 2·10⁻⁴, d1 0.09268 at K = 3
  and 0.49991 at 256. The odd K, 3 and 5, behaved as the powers of two had in FDD. The write's bits on measured paint are
  log₂ K less the two heats' contrast, at odd K too.
- **W2 held on 1245000000.** D̂₂₅₆/D_∞: d1 0.919 (law 0.918), d2 1.008, d3 0.966, d4 0.965: the contrast still missing at
  K = 256 is d1's, the paint hot at the stage's horizon. On 1258000000 (reported) d3 and d4 also read under 0.95 (0.905,
  0.923): FDD's off centre there, not the horizon.
- **W3: killed in time order.** Shuffled, every n from 2 to 1024 was in band on both segments (variance against the
  binomial's 1.000 to 1.024). In time order the faces of neighbouring samples agree: the block sums' variance against
  the binomial's grew with n, 1.006, 1.033, 1.120, 1.329, 1.855 at n = 4 to 1024 on 1245000000 (1.008 to 1.425 on
  1258000000), and the sums' entropy rose above the binomial's by up to 0.28 bits (6.330 against 6.047 at n = 1024).
  Which detector is louder, after whitening and the IQR scaling, drifts over tens to thousands of samples: an amplitude
  modulation the whitening's flat spectrum does not remove, the named risk. The kill stands.
- **The band at n = 1 was written wrong.** The plan printed it as 1.0000–1.0000 (four decimals); the Miller–Madow term
  alone puts an estimate a few 10⁻⁷ above 1, so all four n = 1 numbers (time order and shuffled, both segments) fall
  out by the band's rounding, not by the data (each 1.0000 to four decimals; faces up 0.500017 and 0.499449). They are
  counted, as the plan's letter says; without them time order still misses 11 of 12.
- **Reported.** 1258000000's part 1: d2 9% over the law at every K, d3 and d4 under by 8 to 20% at small K (FDD's
  finding). KiDS d2 25% over Bayes–Laplace (FDD: isotropy fixes only d = 0 and 1).

What it shows, at the size measured: on measured paint a write's bits are log₂ K less the contrast between the paint's
heat and the stage's, at K = 3 to 256, odd K included, to within the 15% FDD set and mostly within 1%; and the contrast a
write of K slots still misses is where the paint is hot at the stage's horizon (d1). What it does not show is the sum:
the faces of measured strain are not independent in time, so a sum over consecutive samples keeps more spread, and up
to 0.28 more bits, than the count of parts says. How measured faces aggregate depends on how the play correlates them:
the write's side, physics, as Tom said. A fix is a new run with its own prediction (the sums against the faces' measured
correlation, or blocks spaced apart).
