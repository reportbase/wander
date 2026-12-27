# What rolls the place across, for a thing that spins

*Plan, 27 December 2026 (Tom: "back to the cycle"; asked whether to look at what sets the place across, "yes"; asked
whether to plan the search and a check of a spinning thing's roll, "yes"). Made-up waits and draws from the even
weight, no data: what follows from the premises, never evidence about the world. Script: `runs/what-rolls/spin.py`,
not yet run; predictions written and pushed first.*

**The question.** R1783: nothing in relation space sets which place lies across from one act to the next, no record
tells what did, and so the rule is kept with the record. Of the rules tried a quarter roll every act divides the
narrowing most evenly between a direction's two ways (0.491 at K = 2), and a roll drawn at random from outside gives
0.376 (`plans/place-across.md`). What sets it for a thing in the world is open (the Closing's "Open questions").

**What two searches found first** (26 December, summaries only). Machines made by people do both halves of R1783.
Sequential lobing, the first way a radar tracked, steps its beam through usually four places, up, right, down and left,
and compares them in two planes to steer the antenna (FAS, *Fundamentals of Naval Weapons Systems*, part 5; US
patents 5,025,493 and 4,501,399): a quarter roll an act. Conical scan turns the beam on without a stop (US 3,243,804).
A spinning spacecraft's spin axis is found first and its spin phase has to be measured besides, by a sun sensor,
before the whole attitude is known (US 7,665,695; Bar-Itzhack and Harman, NASA 20040171688): the roll kept beside the
record. All are made by people; nothing not made by people turned up.

**Kind.** A measure of what is kept or lost (R1698, R1864), with kills the hypothesis could fail. The rule is the
place-across script's act at K = 2, unchanged, with the place across rolled about home between acts by a spin w times
that act's wait, w dt.

**What the laws give beforehand.**
- A roll by a half turn about home only changes over b and c's signs, which the act does not see, so a roll of g and of
  g + 180° divide the narrowing alike (the old script's "the same at 180 less the roll" is the mirror of this).
- With even waits the roll is the same every act: a fixed roll, w dt taken by the half turn.
- With waits drawn at random the roll taken by the half turn is spread over the half turn. For waits drawn as
  exponential with mean τ, its second harmonic, which is all that is left of where it lies, is 1/√(1 + (2wτ)²): at
  wτ = 4π, 0.04, so nearly even. An even roll is "rolled at random, from outside".
- Waits a quarter turn long on the mean, each off by up to d of itself, give a roll even over π/2 ± (π/2)d: at d = 1
  that is the whole half turn, evenly.
- A rule that does not look at the paint gives records alike (R1783), and a spin and a wait do not look at it.

**Predictions** (thresholds marked *choice* are not given by the laws).
- **W1.** Even waits: the spinning thing's share is the fixed roll's, at w dt = 90°, 30° and 200° (against 20°), within
  four standard errors. Killed if any differs by more.
- **W2.** Waits at random, wτ = 4π: within 0.01 of 0.376 (*choice*: 0.01 is a quarter of the 0.04 left of the
  harmonic, in shares). Killed outside.
- **W3.** Even waits a quarter turn on the mean: at d = 0 within 0.002 of 0.491 (the fixed quarter roll); at d = ½
  between 0.366 and 0.491; at d = 1 within 0.01 of 0.376. Killed outside any.
- **W4.** A slow spin, waits at random, wτ = 0.05 (about 3° on the mean): under 0.1 (*choice*; a fixed roll of 5° gives
  0.025). Killed at 0.1 or more.
- **W5.** Records of ten acts on a million places under four of these (even quarter; random 4π; jittered by 1; slow):
  chi-squared on 1,023 between 843 and 1,203, chance's 1,023 ± four of its 45. Killed outside.

**What it would show, if it holds.** For a thing that spins about home the roll is the spin times the wait. The best
roll tried, a quarter, then needs the waits even and a quarter turn long. With no beat (R1877) and waits set by the
thing (R1866) nothing makes them even, and the share falls to what a roll from outside gives. What sets the place across
would then be the spin and the waits together, and the waits are the beat's question again. **What it would not
show:** that anything in the world reads so; which waits a thing has; anything of the stage.

**The search, after the run.** About ten web searches, summaries only, the depth recorded as in
`plans/assembly-claims.md`. S1, predicted found: a radar text saying conical scan keeps its scan's phase as a reference
to split the error into two directions. S2, predicted found: a second source that a spinning spacecraft's spin phase is
measured apart from its axis. S3, predicted not found on a thin search: anything not made by people and not living
that rolls a direction about another by a set part at each step and keeps the roll.

## Results (27 December 2026, run after the plan was pushed)

`python3 -I runs/what-rolls/spin.py`, about 11 seconds; output in `runs/what-rolls/spin.txt`. **All five held.**

| | prediction | found | |
| --- | --- | --- | --- |
| W1 | even waits act as the fixed roll w dt (mod 180°) | 90°: 0.4915 and 0.4915; 30°: 0.4282 and 0.4281; 200°: 0.2659 and the fixed 20°'s 0.2655, all within 4 s.e. | held |
| W2 | random waits, wτ = 4π, within 0.01 of 0.3757 | 0.3756 ± 0.0003 | held |
| W3 | a quarter turn on the mean; d = 0, ½, 1 | 0.4915; 0.4526; 0.3761 | held |
| W4 | slow spin, wτ = 0.05, under 0.1 | 0.0123 | held |
| W5 | records chance's, chi2 843 to 1,203 on 1,023 | 976, 969, 999, 1,046 | held |

**What it shows.** For a thing that spins about home, the roll from one act to the next is the spin times the wait, and
the share is then a fixed roll's when the waits are even and a roll from outside's when they are spread over more than
a half turn. Between the two, jitter of half a quarter turn's wait already gives up a third of what the quarter roll
gains over the random roll (0.453 against 0.491 and 0.376). A slow spin barely divides the narrowing at all. The records
are chance's under every one, as R1783 says of any rule that does not look at the paint. **What it does not show:** that
anything reads so, what any thing's waits are, or anything of the stage. A measure of what is kept, on made-up waits.

**The search** (seven web searches on 26 and 27 December, summaries only; patents and reports, no textbook text).
- **S1, held.** A conical-scan tracker's error comes as a wave at the scan's rate, its size how far off and its phase
  which way, and it is split into its two directions by detectors fed a reference at the scan's rate, in step with the
  scan (US 4,173,762, reference signal generating apparatus; US 4,122,454; US 4,224,622). The roll is kept beside what
  is measured. The last adds: a shift in that phase, here from fast gain control, mixes the two directions' errors
  ("cross-coupling"): a record read under a wrong roll places another direction, as §4 of `plans/place-across.md` has
  it. Skolnik's own text was not reached.
- **S2, held.** A spinning craft's sun sensor puts its axis on a cone about the sun line, a second sensor fixes the
  axis, and the sun-line crossings separately start a clock in step with the spin that gives its phase (NASA NTRS
  19750022162; NTRS 20040171688, where the spin angle is the "phase angle" and the craft carries no gyros).
- **S3, killed as worded.** Something not made by people does roll a direction by a set part at each step and keep it:
  a crystal grown about a screw dislocation twists, each layer turned from the last by the same small part, the twist
  per length going as the dislocation's step over the crystal's cross-section (Eshelby 1953, *J. Appl. Phys.* 24, 176;
  measured in grown InP, PbS and SiC whiskers and nanowires, arXiv 1409.3522; layered crystals twisting "predictably
  from one layer to the next", Nature 2019 via OSTI 1530336). Twisted quartz in Alpine veins ("gwindel") turns about an
  a-axis as it grows, its cause unsettled. Neither is a cycle: no place of the K is kept, nothing is read between, and
  the roll is set by sizes (a step and a width), not a part of a turn. The roll is small, of W4's kind.

**What follows for the question.** What sets the place across, where it is set and kept in the world, is something
beside the record that turns in step with the acts: a scan's reference, a sun sensor's clock, a crystal's dislocation.
In every case found it is a separate thing, which is R1783's "kept with the record". Nothing found sets a quarter roll by
itself; a spinning thing gives one only with even waits a quarter turn long.
