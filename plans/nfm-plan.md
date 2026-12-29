# NFM: the noise hypothesis on a measured system

*Plan, 29 December 2026 (Tom: "plan a measured test of the noise hypothesis"). Written, committed and merged before
any search for the system or any look at its data. The code was checked free first (no `plans/nfm-plan.md`, no
`runs/nfm/`, no NFM in SPN, `docs/files.md`, the paper or the plans). An internal document (R1203). Nothing here is a
ruling, and no R number is taken.*

## Why a measured system

C4.47, the noise hypothesis (R1945), says K is the first count at which the fisheye next to home is no more than the
system's noise: K ≈ π/√(8σ) = 1.11/√σ for a noise σ given as a share, and K ≈ (π³/(32σ))^⅓ = 0.99/σ^⅓ as an amount.

NFC run 4 failed it on the q-state clock model (`plans/nfc-plan.md`). There the q places passed for continuous at
q·s* ≈ 3.7 to 4.0, one over the spread s*, and the hypothesis gave 3 to 6 times too few. That was a simulation, no
evidence about the world. The paper now says "No measured system has been tried". This plan is for one.

## What a system must have

All four are needed, and each is checked before any number is taken from the system.

1. **Even places on a ring.** q equal places that a thing's direction or phase is held to, with q ≥ 5, so that there is
   heat or noise at which the places pass for continuous while the direction is still held. The places may be handed
   (by a crystal) or found.
2. **A measured washing out.** A measured point at which the q-fold places stop mattering: a crossover or transition
   heat, or a measured q-fold order parameter falling away while the direction stays ordered.
3. **A measured spread.** The spread of the direction at that point, measured directly. That means a distribution of
   the angle or phase, or a root-mean-square deviation of it, from scattering, imaging or local probes, at or near the
   washing out. It must not be inferred from the clock law or from a fitted model, which would make the test circular.
4. **Sources that can be read.** The numbers have to come from published measured values or open data, read by this
   session. A source behind a login goes in `plans/to-do.md` for Tom, and is not guessed at.

**Which spread.** It is declared before any data are read. It is the root-mean-square deviation of the direction, in
radians, between neighbouring units where it is measured that way, as in NFC, and otherwise about the local mean. The
source's own definition is quoted and converted to this form. If it cannot be converted without a model, the system
fails criterion 3.

## Run 1: find the system (a search, no data scored)

- **Candidates to try first**, named here so they are not picked by their numbers:
  - the hexagonal manganites (RMnO₃), whose trimerization angle is held to 6 places and is reported to wash out into a
    continuous U(1)-like state near the ordering heat;
  - colloids or other particles on a substrate patterned with q-fold places, imaged directly;
  - two-dimensional magnets or adsorbed layers with a measured q-fold anisotropy, q ≥ 5;
  - any other measured realization of a q-state clock model with q ≥ 5 that the search turns up.
- **The search.** Web searches with sources read whole where they can be reached, by the web-fetch agent, and
  otherwise only from summaries, which is said.
- **The record.** Each candidate is listed in the results against the four criteria, met or not and why, with the
  source and the page or figure for each number.
- **The choice.** The first candidate that meets all four, in the order above, is chosen. A later one is used as a
  second system only if it also meets all four. If none does, run 1 says so, the plan stops there, and nothing is
  scored.
- **A ban.** No number from a candidate's washing out and spread together is written down until it has been chosen. A
  number read along the way to check a criterion is recorded as read, and the order kept.

## Run 2: score it (measured)

`runs/nfm/score.py`, written and committed after run 1 chose the system and before its two numbers are entered. Its
inputs, `runs/nfm/inputs.md`, are each number with its source, page or figure, units and conversion.

For each chosen system with q places, washing out where the measured spread is s*:

- the hypothesis's count under the σ declared, K_h = π/√(8s*), and as an amount, K_a = (π³/(32s*))^⅓;
- the clock law's product, q·s*.

Where the source gives a range or an error, the scoring is done at both ends.

## Predictions

- **M1, on the hypothesis.** K_h is under half of q, and so is K_a, at both ends of the measured range.
- **M2, the clock law, a reproduction.** q·s* is between 2.5 and 6.

**What would fail the hypothesis.** M1 holding: on a measured system the q places pass for continuous at a count more
than twice the one the hypothesis gives, under the σ declared and as an amount.

**What would save it.** K_h within a factor of 1.5 of q, at either end of the range, under the σ declared.

**The other way.** K_h more than 1.5 times q, at both ends, also fails it, by too many places.

**Between the two.** K_h between half of q and two thirds of q is "not told". Run 2 is also not told if the measured
spread's range runs across that band.

**Not told for run 1.** No candidate meets all four criteria.

## What it would and would not say

- **If M1 holds:** the hypothesis, as said, fails on one measured system, with what was measured named. The paper's §4
  sentence "No measured system has been tried" would change, and that wording goes to Tom.
- **What it never says.** A crystal hands its q, so a measured clock system tests the hypothesis's number and not that
  physical space finds K. Never say from it that a material finds or sets K (R1809, R1958), nor that this is a
  prediction of the series' own (R1805).
- **If it saves the hypothesis:** the two systems, the made and the measured, disagree. The measured one would be
  checked again, and the clock model's account of it asked about, before anything is written.

## Results

*None yet. Run 1 waits on Tom's go-ahead.*
