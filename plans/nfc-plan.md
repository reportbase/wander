# NFC: the noise hypothesis against the clock model

*Plan, 29 December 2026 (Tom: "plan the C4.47 test", after an outside evaluation proposed testing C4.47). Written,
committed and merged before any run. The code was checked free first (no `plans/nfc-plan.md`, no `runs/nfc/`, no NFC
in SPN, `docs/files.md` or the paper). An internal document (R1203). Nothing here is a ruling, and no R number is
taken.*

## What it tests

C4.47, the noise hypothesis (R1945): K is the first count at which the fisheye next to home is no more than the
system's noise. As a share σ that is K ≈ π/√(8σ) = 1.11/√σ. As an amount, home's scale the unit, it is K ≈ 0.99/σ^⅓
(`runs/noise-fisheye/check.py`). The paper says the hypothesis "is a claim a measurement could fail, by a system whose
K, found some other way, is far from this".

The run before this one (`plans/k-layout.md`) held the noise against a place's *width*. That is what R1945 says the
hypothesis does not do, so that run was no test of it. This plan is the first that could fail it as it is now said.

## The system

**The q-state clock model.** It is a sheet of small magnets. Each has a direction, neighbours pull into line with
stiffness J, and the crystal favours q even directions. Heat jostles them. It is already in `plans/own-k.md`, item 3,
which gave the law from memory only: the q places hold only while q is below √(8πJ/T), J being the stiffness as heat
has already softened it (José, Kadanoff, Kirkpatrick and Nelson 1977). Above that count the q places pass for
continuous: the direction is ordered but which of the q places it is in is washed out. This is the paper's own question
(R1875, R1876): the first count at which the discrete passes for continuous under a noise.

It suits the test for four reasons:

- **The noise can be measured.** The spread of a magnet's direction against its neighbour's is the noise. It is
  measured in the run, not taken from J.
- **The count is found some other way.** The count at which the places wash out is found by the system's own
  behaviour, which tells whether the q-fold order survives at large size.
- **The places are even in the turn.** They are the Cauchy's equal-weight places, so the layout is the read's own.
- **Next to home the fisheye is first order.** There the slope and the turn agree, so the noise in the turn is the
  noise in the slope, and the fisheye there is the fisheye in the slope chart. The turn is the writer's translation
  (R1577, R1697); it is used here only to measure.

**What the clock model cannot test.** The crystal hands the system its q (R1811). So this tests the hypothesis's
*number*, the count at which the discrete passes for continuous under a noise. It does not test that physical space
*finds* a K. Never say from it that a magnet finds or sets K (R1809, R1958).

## Worked out before the run

Let s be the spread: the root-mean-square difference of neighbouring directions, in radians. By the law the clock's
first washed-out count goes as one over the spread, q* ≈ c/s. Here c is about 5.0 if s² is read as T/J, and about 3.5
if s is the neighbour spread, s² ≈ T/(2J) on a square lattice. Either way the exponent is −1.

**Which σ is s.** The fisheye is a share: outer half over inner half, less one. A noise "told as a share" is then a
spread over the scale, and next to home the scale is the thumb. So **σ = s** is the reading declared here, before the
run. Under it the hypothesis says K ∝ s^−½. As an amount it says K ∝ s^−⅓. The clock law says q* ∝ s^−1.

**The numbers differ as well as the exponents.** At the border for q = 6, s is near 0.6 to 0.8. There the hypothesis
gives K ≈ 1.3, under 2, so any count would pass for continuous. The clock law gives 6.

So if the law of 1977 holds, the hypothesis fails on this system under the reading declared. Re-reading σ as s²
afterwards would give exponent −1, with a prefactor 1.11 against about 3.5 to 5. That re-reading is named here so it
cannot be made later as a rescue. It is reported, and it does not change the verdict.

## The runs

**Run 1, the source (classical; web search, sources read).** Confirm the law from José et al. (1977) and the standard
accounts: the q-fold term is irrelevant when q²T/(8πJ_R) > 1, with J_R the renormalised stiffness. Confirm too that
for q ≥ 5 there is a stretch of heat in which the places are washed out. `plans/own-k.md` has the law from memory, so
this is owed anyway.

**Run 2, made magnets (exact: a simulation on streams made for it, no evidence about the world).**
`runs/nfc/clock.py`, numpy, a square lattice with periodic edges. A checkerboard Metropolis update, seeded and named.

- **What is run.** q = 6, 8, 10 and 12, at sizes L = 16, 32 and 64. For each q there are about 12 heats round the
  expected border T₂ ≈ 8π/q² (in units of J), with 2×10⁴ sweeps to settle and 10⁵ to measure.
- **What is measured.**
  - The q-fold order: m_q = ⟨cos(qΦ)⟩, with Φ the direction of the whole sheet.
  - The spread s at each heat, measured directly as the root-mean-square neighbour difference wrapped to (−π, π].
- **The border.** T₂(q) is where m_q's curves for L = 32 and 64 cross. It is the heat above which the places wash out
  as the sheet grows. If no crossing is found in the range, the border is "not told" for that q.
- **What is scored.** s* = s at T₂(q), and the slope of ln q against ln s* over the four q.

## Predictions

- **P1 (run 1).** The sources give the border as q²T/(8πJ_R) = 1, and an intermediate stretch for q ≥ 5.
- **P2 (run 2).** T₂(q) is within 25% of 8π/q² for q = 8, 10 and 12. The 25% is a choice; at small q, J_R differs
  more from J.
- **P3 (run 2).** The slope of ln q against ln s* is within 0.15 of −1. It is not within 0.15 of −½ (σ = s) or of −⅓
  (σ an amount).
- **P4 (run 2).** At every q, q·s* lies between 2.5 and 6.

**What would fail the hypothesis.** P3 holding fails C4.47 on this system under σ = s, since the count follows the
spread against a place's width and not the fisheye. It fails as an amount too.

**What would save it.** The slope coming out within 0.15 of −½ would be a pass for the hypothesis here. It would also
put the law of 1977 in question, so it would be checked again before being believed.

**Not told.** Run 2 is not told if no border is told for two or more q, or if the simulation's two halves disagree on
T₂ by more than 10%.

## What it would and would not say

- **If P3 holds:** on the clock model, the count at which q even places pass for continuous goes as one over the
  noise, set by the place's width against the spread. It is not set by the fisheye next to home. That is one system,
  a model, and its law is classical; the run only checks it at the sizes made.
  - The paper's §4 "The noise hypothesis" would then need a sentence naming a system where the hypothesis, as said,
    fails, and C4.47's row would say "failed on the clock model (a model, classical law)". That wording goes to Tom.
    Nothing is changed in the paper by this plan.
- **It would not say** that a magnet finds K, nor anything of systems whose count is found and not handed. It would not
  say that the hypothesis fails everywhere: a measured system is still owed.
- **Next, if Tom wants it:** a measured system with a q-fold anisotropy washed out by heat, such as a two-dimensional
  magnet with a sixfold anisotropy or a layer adsorbed on a sixfold surface. It would be named from a search before its
  data are looked at, as a plan of its own.

## Results

*Run 29 December 2026 (Tom: "run both", then "score it when done"), after the plan was merged. Run 1 from web
search summaries, no paper read whole. Run 2: `runs/nfc/clock.py`, four processes, about 50 minutes; logs
`clock_q*.log`, output `clock_q*.json`, scored by `runs/nfc/score.py` (written before the output was read) into
`score.txt`.*

**Naming.** The literature calls this border T₁, the lower of the two; T₂ is where the direction itself is lost. This
plan's T₂ is the literature's T₁.

**Run 1: P1 held, from summaries.**

- **The border.** Tomita and Okabe's cluster study (cond-mat/0202161) confirms η = 4/q² at the lower border, which is
  q²T/(8πJ_R) = 1 said another way.
- **The stretch.** Ortiz, Cobanera and Nussinov (arXiv 1108.2276) prove a critical stretch for q ≥ 5.
- **The numbers.** For q = 6 the border is at T = 0.70 (0.7014(11), Tomita and Okabe), where 8π/36 = 0.698. Two more
  studies find the lower border going as 1/q² (J. Phys. A 52 (2019) 275002; arXiv 2407.17507).
- **Not found.** José et al. (1977) itself was not reached, so `plans/own-k.md`'s law now rests on these, not on
  memory.

**Run 2: not told, by the plan's own rule.**

- **What failed.** The border rule asked for the difference to stay negative at the next heat. Near the border the
  curves are noisy (m_q near 0 with errors of a few hundredths), and that pushed the border found past the first
  crossing.
- **How it fell.** On q = 6, 10 and 12 the two halves then disagreed by more than 10%, or one half found none. Only q =
  8 was told: border 0.399, 1.016 times 8π/q², s* = 0.445.
- **The verdict.** Two or more q not told makes the run not told, so P2 to P4 are not scored. (`score.py` exits 2 on
  this. Run through `tee`, the shell showed 0, which is the pipe's status and not the script's.)

*Written after the run, a reading and no rescue* (`runs/nfc/reading.py`, output `reading.txt`). Here the border is the
first crossing of the 32 and 64 curves, with no check of the next heat:

| q | border | over 8π/q² | halves apart | s* | q·s* | hypothesis K, σ = s* | as an amount | σ = s*² |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 0.654 | 0.94 | 5.5% | 0.588 | 3.53 | 1.45 | 1.18 | 1.89 |
| 8 | 0.399 | 1.02 | 4.4% | 0.445 | 3.56 | 1.67 | 1.30 | 2.50 |
| 10 | 0.253 | 1.01 | 7.3% | 0.340 | 3.40 | 1.90 | 1.42 | 3.26 |
| 12 | 0.178 | 1.02 | 15.1% | 0.284 | 3.40 | 2.09 | 1.51 | 3.92 |

- **What the reading shows.** The slope of ln q against ln s* is −0.94. q·s* stays between 3.40 and 3.56, near the
  √(4π) = 3.54 that the law gives for the neighbour spread. The border is within 6% of 8π/q² at every q.
- **What it says, as a reading only.** On the made magnets the count at which q places wash out goes as one over the
  noise, the width of a place against the spread. Where the clock washes out 6 to 12 places, the hypothesis, under the
  σ declared, gives 1.5 to 2.1. As an amount it gives 1.2 to 1.5, and re-read with σ = s*² it gives 1.9 to 3.9.
  - So on this model C4.47 as said is far off, by a factor of about 3 to 6 in the count, with a different exponent.
  - The q = 12 halves are 15% apart, and the first-crossing rule was chosen after seeing the data. So this is a
    reading, and the plan's verdict stands: not told.
- **Unchanged.** Nothing in the paper is changed. C4.47 stays open. Any wording, and whether to run again with a rule
  fixed beforehand (more sweeps, or a fit to the crossing instead of one heat), go to Tom.

## Run 3, the rerun: planned

*Plan, 29 December 2026 (Tom: "plan the rerun"). Written, committed and merged before run 3. Run 2's verdict, not
told, stands whatever run 3 gives.*

**What went wrong in run 2.**

- **The cause.** The border came from one pair of heats, and the rule asked the next heat to agree. High above the
  border m_q is near 0 with errors of a few hundredths, so a stray sign there moved the border.
- **The two halves.** They came from one chain, so they were not independent: a chain stuck in one place for long
  shows in both.
- **The coarse grid.** Run 2's twelve heats spanned 0.6 to 1.4 times 8π/q², about 7% apart, so only two or three fell
  where the curves cross.

**What changes.**

- **Heats.** Ten heats from 0.85 to 1.15 times 8π/q², evenly spaced, for q = 6, 8, 10 and 12. The window is chosen from
  run 2, where every first crossing fell within 0.94 to 1.02 of 8π/q². That is said here, and it is why border-against-
  8π/q² is no longer a prediction.
- **Sizes.** L = 32 and 64, with 16 kept for the record.
- **Independent chains.** Each point is four chains with their own seeds. Each settles 10⁴ sweeps from the ordered start
  and measures 7.5×10⁴, so 3×10⁵ measured sweeps a point, three times run 2's.
- **The border, by a fit.** d(T) = m_q(64) − m_q(32), averaged over the four chains. A cubic is fitted to d over the
  ten heats, by least squares, each heat weighted by one over its chain-to-chain variance.
  - The border is the cubic's root in the window at which d goes from positive to negative. If there is none, or more
    than one, the border is not told.
  - The same fit is made on each chain alone, which gives four borders. Their standard deviation is the border's
    error.
  - A border is **told** when the root exists, all four chains give one, and their standard deviation is no more than
    5% of the border.
- **The spread.** s* is the L = 64 spread at the border, by a straight line between heats.
- **The scripts.** `runs/nfc/clock3.py` and `runs/nfc/score3.py`, both written and committed before any of run 3's
  output is read. About 1.5 hours on four cores.

**Predictions for run 3.**

- **R1.** A border is told for all four q.
- **R2.** The slope of ln q against ln s* is within 0.15 of −1, and not within 0.15 of −½ or −⅓.
- **R3.** At every q, q·s* is between 2.5 and 6.
- **R4, on the hypothesis.** At every q, the hypothesis's count under the σ declared, π/√(8s*), is under half of q.
  As an amount, (π³/(32 s*))^⅓, it is under half of q too.

**What it would say.** R2, R3 and R4 holding would fail C4.47 on the clock model under the σ declared and as an amount.
The count would be shown to follow the place's width against the noise, not the fisheye next to home. That is one
model, with a classical law and a handed q. Never say from it that a magnet finds K. A wording for §4's "The noise
hypothesis" and C4.47's row goes to Tom; nothing in the paper is changed by this plan.

**What would save the hypothesis.** R2's slope coming out within 0.15 of −½, or R4 failing at two or more q.

**Not told.** Run 3 is not told if R1 fails for two or more q. In that case R2 to R4 are scored on the q told only if
at least three are told; with fewer, nothing is scored.

### Run 3 results

*Run 29 December 2026 (Tom: "start run 3", then "score it when done"), after its plan was merged. The scripts were
committed before any output, `runs/nfc/clock3.py` and `score3.py`; four processes, about 77 minutes; logs
`clock3_q*.log`, output `clock3_q*.json` and `score3.txt`.*

**R1 failed: told for 2 of 4 q, so run 3 is not told and nothing is scored.** The script exits 2.

| q | border, mean d | over 8π/q² | chain borders | chain sd | s* | told |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 0.684 | 0.98 | 0.675, 0.685, 0.685, 0.688 | 0.8% | 0.623 | yes |
| 8 | 0.433 | 1.10 | 0.436, none, 0.446, 0.415 | | 0.481 | no |
| 10 | 0.286 | 1.14 | 0.278, 0.283, none, none | | 0.382 | no |
| 12 | 0.195 | 1.12 | 0.196, 0.193, 0.199, 0.192 | 1.8% | 0.309 | yes |

**Why it fell.**

- **Noisy single chains.** Past the crossing a single chain's m_q moves by about 0.1 from chain to chain (the logs
  show it). At L = 64 the whole sheet's direction wanders slowly, so 7.5×10⁴ sweeps a chain are too few there.
- **No root, or two.** A cubic fitted to one chain then had no root, or more than one, in the window.
- **The window.** It was set from run 2's first crossings, at 0.94 to 1.02 of 8π/q². The fitted borders fell higher, at
  0.98 to 1.14, so the window's top held only two or three heats past the crossing.
- **The method.** Local Metropolis steps, kept from run 2, are slow at large L. A cluster update would not be.

*A reading of the two q told, no rescue.* At q = 6, q·s* = 3.74; at q = 12, 3.71. The slope of ln q against ln s*
through the two is −0.99. The hypothesis's count under the σ declared is 1.41 and 2.00 there, and as an amount 1.24
and 1.47, all under half of q. That agrees with run 2's reading, but two points make no slope that tells, and the run
is not told.

**Where the test stands.**

- **The verdicts.** Runs 2 and 3 are both not told by their own rules.
- **The readings.** Both put the clock model's washing out at q·s* ≈ 3.4 to 3.7, one over the noise. The hypothesis's
  count there is 3 to 6 times too small.
- **The paper.** C4.47 stays open and nothing in it is changed. A run that could tell would need a cluster update
  (Wolff's), so single chains decorrelate at L = 64; that would be a new plan, for Tom.

## Run 4, with a cluster update: planned

*Plan, 29 December 2026 (Tom, asked whether to plan run 4 with a cluster update or leave C4.47 open: "yes"). Written,
committed and merged before run 4. The verdicts of runs 2 and 3, not told, stand whatever run 4 gives.*

**Why runs 2 and 3 could not tell.** Both moved one magnet at a time. At L = 64 near the border, the direction of the
whole sheet then wanders so slowly that a chain of 7.5×10⁴ sweeps does not explore it. Past the crossing, single
chains differed by about 0.1 in m_q.

**What changes.**

- **The update.** Each step is one Metropolis sweep, as before, followed by Wolff clusters until about L² magnets have
  been flipped.
  - A cluster is grown about one of the 2q mirror lines at the places' own angles, πj/q, chosen at random. A mirror
    there takes a place to a place: k → (j − k) mod q.
  - A neighbour joins with probability 1 − exp(−2(r·sᵢ)(r·sⱼ)/T) where that product is positive, r being the line's
    direction (Wolff 1989; for clock models, e.g. Tomita and Okabe).
  - The kernel is in C, compiled at run time with gcc and called from Python, since a cluster grown in Python is too
    slow at L = 64. The C is a few dozen lines and is committed with the scripts.
- **A check on the chains.** For each chain and point, the integrated autocorrelation time of cos(qΦ) is estimated by
  the usual windowed sum. A point is **flagged** if it is more than a hundredth of the chain's measured steps.
- **Heats.** Twelve heats from 0.85 to 1.25 times 8π/q², evenly spaced. Run 3's borders fell at 0.98 to 1.14, so the
  window now leaves room above them. Said here, it is why border-against-8π/q² is not a prediction.
- **Sizes and chains.** L = 32 and 64, with 16 kept for the record. Four independent chains a point, each settling 2×10³
  steps from the ordered start and measuring 2×10⁴ steps.
- **The border.** As in run 3: a cubic fitted to d = m_q(64) − m_q(32) over the heats, weighted by the chains' standard
  error; one root going from positive to negative, or not told. Each chain fitted alone gives four borders, and the
  border is told when all four exist and their standard deviation is at most 5% of the border.
- **The scripts.** `runs/nfc/clock4.py`, its C kernel and `runs/nfc/score4.py`, written and committed before any of run
  4's output is read. If the run passes four hours it is stopped and is not told.

**Predictions for run 4.**

- **R0, that the method works.** The border at q = 6 is within 5% of 0.701, the literature's lower border (Tomita and
  Okabe, 0.7014). At these sizes the crossing can sit off the large-sheet value, and 5% allows for that. Also, no more
  than one point in eight is flagged.
- **R1.** A border is told for all four q.
- **R2.** The slope of ln q against ln s* is within 0.15 of −1, and not within 0.15 of −½ or −⅓.
- **R3.** At every q, q·s* is between 2.5 and 6.
- **R4, on the hypothesis.** At every q, the hypothesis's count, π/√(8s*) under the σ declared and (π³/(32 s*))^⅓ as an
  amount, is under half of q.

**Not told.** Run 4 is not told if R0 fails, or if R1 fails for two or more q. If exactly one q is not told, R2 to R4
are scored on the other three.

**What it would say.** R0 to R4 holding would fail C4.47 on the clock model, under the σ declared and as an amount. On
this model the count follows the width of a place against the noise, not the fisheye next to home. It is one model, a
simulation with a classical law and a handed q. It is no evidence about the world, and never says that a magnet finds
K. A wording for §4 and C4.47's row would then go to Tom.

**What would save the hypothesis.** R2's slope within 0.15 of −½, or R4 failing at two or more q.

### Run 4 results

*Run 29 December 2026 (Tom: "yes"), after its plan was merged. The kernel, driver and scorer were committed before any
output (`runs/nfc/clock4.c`, `clock4.py`, `score4.py`); four processes, about 10 minutes; logs `clock4_q*.log`,
output `clock4_q*.json` and `score4.txt`. The script exits 0.*

**One change before the run, found by the kernel's own check.** `runs/nfc/kernel_check.py` (output
`kernel_check.txt`) ran outside run 4's heats, before any run-4 output.

- **What it found.** Flipping clusters until L² magnets had flipped, as the plan said, biased the spread. At q = 2,
  the Ising model, at T = 2.0, s came out 0.786 where Onsager's energy gives 0.7923 and Metropolis alone gave 0.792.
  The cause: a count of clusters that hangs on their sizes skews what is measured.
- **The fix.** While settling the clusters still run until L² have flipped. From there on the count is fixed, so that
  about L² flip a step.
- **After it.** The kernel gives 0.7921 at q = 2, and agrees with Metropolis alone at q = 6 to within 0.0007 in s.
  This keeps the plan's "about L²"; it is said here as a change made before the run.

**R0 held.** q = 6's border is at 0.722, 3.0% above the literature's 0.701, within 5%. No point of 144 was flagged:
the largest autocorrelation time was about 18 steps, against 200 allowed.

**R1 held: a border is told for all four q.**

| q | border | over 8π/q² | chains' sd | s* | q·s* | hypothesis K, σ = s* | as an amount | half of q |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 0.722 | 1.03 | 0.4% | 0.661 | 3.97 | 1.37 | 1.14 | 3 |
| 8 | 0.420 | 1.07 | 0.8% | 0.468 | 3.75 | 1.62 | 1.27 | 4 |
| 10 | 0.280 | 1.11 | 3.0% | 0.375 | 3.75 | 1.81 | 1.37 | 5 |
| 12 | 0.196 | 1.13 | 0.4% | 0.311 | 3.73 | 1.99 | 1.46 | 6 |

**R2 held.** The slope of ln q against ln s* is −0.92: within 0.15 of −1, and 0.42 and 0.59 from −½ and −⅓.

**R3 held.** q·s* is between 3.73 and 3.97 at every q.

**R4 held.** At every q the hypothesis's count is under half of q: 1.4 to 2.0 under the σ declared, and 1.1 to 1.5 as
an amount, where the clock washes out 6 to 12 places.

**What it says.**

- **On this model C4.47 as said fails.** Under the σ declared beforehand and as an amount, the count at which q even
  places pass for continuous goes as one over the noise, q·s* ≈ 3.7 to 4.0. That is the width of a place against the
  spread, and not the fisheye next to home. Where the clock washes out 6 to 12 places, the hypothesis gives 1 to 2.
- **The re-reading named beforehand.** With σ = s*², the exponent would be −1, with the hypothesis's count 1.7 to 3.6
  (π/√8 over s*; given as 1.6 to 3.3 until 30 Dec 2026, corrected after a cold read), still under half of q at every q
  (said as "under the clock's" until the same day; both hold). It does not change the verdict.
- **Its limits.** It is one model, a simulation with a classical law (José et al. 1977) and a handed q. It is no
  evidence about the world, and it says nothing of whether anything finds a K. Never say from it that a magnet finds
  or sets K.
- **The borders.** They sit 3% to 13% above 8π/q², higher at larger q. At these sizes the crossing of 32 and 64 is a
  finite-size border, and the plan named this as no prediction.
- **The earlier runs.** Runs 2 and 3 stay not told. Their readings agree with run 4.
- **Next.** A wording for §4's "The noise hypothesis" and for C4.47's row goes to Tom. Nothing in the paper is changed
  here, and no R number is taken.

## Retired (30 Dec 2026)

Tom: "retire our fisheye hypothesis if a better theory is available". Run 4's border is the model's own law: η = 4/q²
(José, Kadanoff, Kirkpatrick and Nelson 1977) gives q·s = √(4π) = 3.54 for the spread between neighbours on the square
lattice, against 3.7 to 4.0 measured, and for a quantizer the same rule is Widrow's (1956). So the width rule that held
is classical, and the fisheye hypothesis (R1945, R1940) is retired. §4 is now "The noise hypothesis, retired"; C4.47 is
kind classical. No further run is planned.
