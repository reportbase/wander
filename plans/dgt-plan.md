# DGT: where a word's bits go, digit by digit

*Plan, predictions and kills written 15 December 2026, before any script of the run and before the data were read for
it (Claude; Tom: "yes, do the wording fixes then write the digit plan"). The predictions come from `runs/dgt/model.py`
(output `runs/dgt/model.txt`, seed 20261227): exact arithmetic on the laws, then the estimator's spread simulated at the
data's sizes; no data. The code was checked free first (no `plans/dgt-plan.md`, no `runs/dgt/`, no DGT in SPN).
Nothing above the "Runs" line is edited after a run.*

## The question

R1656: a write is a word, the read compressed to K equal-heat slots, log₂ K bits; the bit its first digit, the corner.
WRI run 1 measured the whole word: log₂ K bits less the contrast between the paint's heat and the stage's. DGT asks
where in the word, and where in the sweep, the missing bits lie.

With K = 2^m the word is m binary digits, each splitting every slot of the depth before into its two equal-heat halves
(edges tan(iπ/2^(j+1))). By the chain rule digit j carries 1 − ΔD_j bits, ΔD_j = D_(2^j) − D_(2^(j−1)) (FDD's D_m,
differenced), and ΔD_j is a sum over the 2^(j−1) parent slots: c_(j,p) = P(p)·(1 − h(q_p)), P(p) the paint's share
in parent p, q_p its share in p's lower half, h the binary entropy. That locates each digit's loss along the sweep. FDD
measured the ΔD_j already; DGT's new numbers are the c_(j,p), where the loss lives.

## The model's numbers (`model.txt`)

**Per digit, bits missed (ΔD_j, j = 1..8):**

| law | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T (the stage) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| d1 (Jeffreys) | 0 | 0.156 | 0.120 | 0.0825 | 0.0561 | 0.0385 | 0.0267 | 0.0187 |
| d2 (Bayes–Laplace) | 0 | 0.0213 | 0.00795 | 0.00223 | 5.7·10⁻⁴ | 1.4·10⁻⁴ | 3.6·10⁻⁵ | 9·10⁻⁶ |
| d3 | 0 | 4.1·10⁻⁴ | 0.00423 | 0.00546 | 0.00364 | 0.00184 | 8.1·10⁻⁴ | 3.3·10⁻⁴ |
| d4 | 0 | 0.0213 | 0.0256 | 0.0163 | 0.00723 | 0.00266 | 8.9·10⁻⁴ | 2.8·10⁻⁴ |

The first digit, the corner, misses nothing under any of these laws (the exchange, D₁ = 0). d1 loses most in digits 2
to 4 and keeps losing to the last; d2's loss is spent by digit 4; d3 and d4 peak at digits 3 to 4.

**Where in the sweep** (j = 3..8; E_j the share of ΔD_j in the two end parents, the slots touching home and the horizon;
C_j the share in the two parents touching the corner; R_j home end over horizon end):

| law | j = 3 E / C | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| d1 | 0.994 / 0.006 | 0.979 / 0.0002 | 0.972 / 0 | 0.971 / 0 | 0.971 / 0 | 0.972 / 0 |
| d2 | 0.941 / 0.059 | 0.703 / 0.006 | 0.447 / 0.001 | 0.256 | 0.137 | 0.071 |
| d3 | 0.975 / 0.025 | 0.994 / 0.001 | 0.978 / 0 | 0.928 | 0.869 | 0.816 |
| d4 | 0.9995 / 0.0005 | 0.976 / 0 | 0.898 / 0 | 0.787 | 0.674 | 0.575 |

R_j = 1 exactly for every law and digit (each law is unchanged by the exchange).

Read from the laws alone:
- **The loss lives at the two ends, never at the corner.** Past the first two digits, 82 to 99.9% of every digit's
  missed bits (wherever the digit misses more than 3·10⁻³) lie in the two slots touching home and the horizon, for
  paint hotter than the stage there (d1, tail index ½) and colder (d3, d4, tail indices 3/2 and 2) alike. The corner
  slots miss under 6% at digit 3 and nothing after. *This was not what was expected before the model was run:* the guess
  was that paint lighter in the tails than the stage would lose its bits near the corner. It does not, because any law
  the exchange leaves unchanged is even in ln s about the corner, as the stage is, so their ratio is flat there to second
  order and a fine slot near the corner splits fairly. The contrast is in the tails, where the laws' tail indices differ
  from the stage's 1.
- **Hot or cold, the same place.** d1 (more paint at the ends than the stage) and d4 (less) both lose at the ends; the
  entropy counts the mismatch, not its sign.
- **Mirrored.** The home end and the horizon end lose equally (R = 1), the exchange again. R1656's "fine near home and
  coarse toward the horizon" is the slots' widths in s; in what the word loses, home and the horizon are alike.
- **Spreading inward.** Where the paint is colder at the ends (d2 to d4) the end slots empty as the digits deepen and the
  loss moves to the next slots in (E falls to 0.58 for d4 by digit 8); for d1, hot at the ends, it stays at the ends.

**The estimator's spread at the data's sizes** (200 simulated datasets a law, plug-in with Miller–Madow per parent;
`model.txt` part 2): at the claimed digits E's 99% band is ±0.001 to ±0.004 for d1 (N = 2,080,768), ±0.01 to ±0.02 for
d2 to d4 (N 520,192 to 1,040,384); C's within ±0.01.

## Known beforehand

- FDD run 1: D_m (K = 2 to 256) on these readings, whose differences are the ΔD_j: within 15% of the laws on
  1245000000, the centre off on 1258000000 (d2 over, d3 and d4 under at small K), KiDS d1 at Jeffreys to 0.3%.
- WRI run 1: the whole word's bits, log₂ K − D_K, at K = 3 to 256; D₂₅₆/D_∞ lowest for d1 (0.919): the contrast left
  where the paint is hot at the horizon. DGT puts that within the word and along the sweep.
- BIT run 1: the turn's slots fill evenly to 3·10⁻⁵ to 2.6·10⁻⁴ bits.
- TIX run 1: the tail indices d/2 hold on both segments.
- Classical: the chain rule of entropy (a word's bits are its digits' conditional bits), the refinement of relative
  entropy over nested partitions, Taylor's theorem (two even laws agree to second order at their centre). The reading,
  the word's loss located by the stage's own slots, at the ends and mirrored, is ours.

## Keep the case

- Strain an amount, each channel over its IQR a unit relation, ratios and totals slopes (FDD, TIX).
- A digit is one split of a slot into its equal-heat halves, a K = 2 write within the slot; a word is m of them, one act.
- The entropies are a writer's measures of the record of writes (WRI, OBP); nothing here is the read's.
- "Home" and "the horizon" are the stage's ends (s = 0 and s → ∞), not the paint's or the play's.

## The data

- **LIGO** H1 and L1, 1245000000 and 1258000000, whitened, each channel over its IQR, by FDD's loader (sha256 as FDD run
  1): the five arms T, d1 to d4, all their values (N as FDD: 2,080,768 for T and d1, 1,040,384, 693,589, 520,192).
- **KiDS-450 G9** (BIT's rows, sha256 `91d89ea8…`): T and d1, the 553 exact ties at s = 1 set aside (N = 597,108).

Counts in the stage's slots at K = 2, 4, …, 256 (the corner exactly 1, a value on an edge goes up, as WRI); per parent
the split's entropy with Miller–Madow (two cells), c_(j,p) = P̂(p)(1 − ĥ(q̂_p)); Ê_j, Ĉ_j, R̂_j as the model.

## Predictions

The claimed cells are those where the law's ΔD_j ≥ 3·10⁻³ and j ≥ 3: d1 j = 3 to 8; d2 j = 3; d3 j = 3 to 5; d4 j = 3
to 5 (13 cells a LIGO segment); on KiDS, d1 j = 3 to 8 (6 cells).

- **G1, the ends (1245000000 and KiDS).** At every claimed cell Ê_j ≥ 0.85 and Ĉ_j ≤ 0.10. And for d1, the sharpest,
  |Ê_j − E_j| ≤ 0.02 at j = 3 to 8 on both. 19 cells for the first claim, 12 for the second.
- **G2, the corner digits full (1245000000).** For each of d1 to d4 the loss in the two corner parents summed over j = 3
  to 8, Σ_j Ĉ_j·ΔD̂_j, is at most 2·10⁻³ bits (the laws: d1 7.8·10⁻⁴, d2 4.8·10⁻⁴, d3 1.1·10⁻⁴, d4 1.3·10⁻⁵).
- **G3, mirrored (1245000000 and KiDS).** At every claimed cell R̂_j, the home end's loss over the horizon end's, lies in
  [0.85, 1/0.85 = 1.176].
- **Reported:** 1258000000 against all three (FDD's off centre there should show as corner loss and an R away from 1);
  the turn's ΔD̂_j (expected under 10⁻³, BIT); d2 at j ≥ 4 and d3, d4 at j ≥ 6 (below the claim threshold); each law's
  profile of c_(j,p) by parent at j = 5.

**Kills.**
- **KGA:** G1 fails anywhere it claims. The word's missed bits do not lie at the sweep's ends on measured paint.
- **KGB:** G2 fails. Measured paint loses bits at the corner where every law the exchange holds loses none.
- **KGC:** G3 fails. The home end and the horizon end do not lose alike: the exchange does not hold for that reading.

Named risks, not widened for:
- **The centre.** A reading whose centre is off (FDD's 1258000000) loses at the corner: digit 1 and the corner parents.
  1245000000 and KiDS were near centre in FDD; if they are not at the sizes G2 claims, it is killed.
- **The coarsest slots.** At j = 8 the end slots hold 1/256 of the stage's heat each; for d3 and d4 they hold far less
  paint, which is why the claim stops at j = 5 for them.
- **KiDS's exchange.** |e₂/e₁| ↔ |e₁/e₂| is the components swapped; a PSF residual that favours one component would show
  as R away from 1 (G3 claims it does not, at d1's cells).

## What it would and would not show

It would show, at the size measured:
- that what a word misses of the paint lies at the two ends of the stage, home and the horizon, mirrored, and that the
  corner and its neighbours carry their full bits for every paint the exchange leaves unchanged, hot or cold at the ends;
- that WRI's whole-word contrast is located, digit by digit and slot by slot, by the stage's own slots, with no data
  needed to place them.

It would not show what any thing does with its words (physics), nor that a write's digits are acts in time (one word,
one act; the digits are the chain rule's bookkeeping). It does not test paint the exchange does not hold (an off
centre is the play's, reported on 1258000000), nor K against N.

## Data

LIGO H1 and L1, 1245000000 and 1258000000 (GWOSC, CC BY 4.0; sha256 as FDD run 1); KiDS-450 G9 rows (sha256
`91d89ea8…`). Cached at `/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "proceed"; `python3 runs/dgt/dgt.py`, output `runs/dgt/run1.txt`)

**KGA, KGB and KGC not killed.** G1, G2 and G3 held at every claimed number.

- **G1 held**, 19 of 19 cells: Ê_j from 0.898 (d4, j = 5) to 0.9996 (d4, j = 3), Ĉ_j at most 0.061 (d2, j = 3, the law's
  0.059). d1 against the law, 12 of 12 within 0.02: on 1245000000 0.9932, 0.9800, 0.9727, 0.9698, 0.9719, 0.9701 at j =
  3 to 8 (the law 0.9937, 0.9793, 0.9724, 0.9707, 0.9711, 0.9719); on KiDS 0.9947, 0.9794, 0.9740, 0.9725, 0.9699,
  0.9710.
- **G2 held** on 1245000000: the corner parents' loss over j = 3 to 8 is d1 8.4·10⁻⁴, d2 5.2·10⁻⁴, d3 1.4·10⁻⁴, d4
  1.0·10⁻⁵ bits (the laws 7.8·10⁻⁴, 4.8·10⁻⁴, 1.1·10⁻⁴, 1.3·10⁻⁵).
- **G3 held**, 19 of 19: R̂_j from 0.935 (d2, j = 3) to 1.101 (d3, j = 3) on 1245000000, 0.947 to 0.994 on KiDS (d1, its
  lowest at j = 8).
- **Reported.** 1258000000 would hold G1 and G2 at its 13 cells, and G3 at 12 of 13 (d3 at j = 3 1.184, just past 1.176;
  d2 there 0.875): FDD's off centre on that segment did not show as corner loss (d1 7.8·10⁻⁴, d2 5.4·10⁻⁴, d3 1.6·10⁻⁴,
  d4 under 10⁻⁵). The turn's ΔD̂_j under 5·10⁻⁶ on LIGO and 7·10⁻⁵ on KiDS. Below the claim threshold the end shares
  follow the laws inward (d2 0.73, 0.43, 0.31 at j = 4 to 6 against 0.70, 0.45, 0.26; d4 0.79, 0.65, 0.66 at j = 6 to 8
  against 0.79, 0.67, 0.58), and R̂ there scatters (0.08 to 4.2) where the digit misses 10⁻⁴ bits or less. At j = 5
  every law's profile is largest in the two end slots and falls toward the corner on both sides.
- **What it says.** On measured paint, what a word misses lies at the stage's two ends, home and the horizon, alike, for
  paint hotter than the stage there (Jeffreys's) and colder (d3, d4); the corner slots carry their full bits. WRI's
  whole-word contrast is located by the stage's own slots, as the laws placed it, to 0.01 in the share. A reproduction
  of what the laws give (the chain rule, Taylor at the corner); the reading, the word's loss at the ends and mirrored,
  is ours.
