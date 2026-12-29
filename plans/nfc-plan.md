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

*None yet. Run 1 and run 2 wait on Tom's go-ahead.*
