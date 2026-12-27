# When the thing's own moves bring the reads, does that beat set the place across?

*Plan, 27 December 2026 (Tom: "Back to the cycle"; asked whether to plan the beat-and-across run, "Yes"). Made-up
moves and draws from the even weight, no data: what follows from the premises, never evidence about the world. Script:
`runs/beat-across/beat.py`, not yet run; predictions written and pushed first.*

**The question.** Two open questions of the Closing meet here. *What gives the beat:* a beat is for rests alone, and
need not be even; the reads can come when the thing leaves a place (§5 "What a beat is for"; R1866). *What sets which
place lies across:* for a thing that spins about home the roll is the spin times the wait, and the quarter roll, the
best of those tried, needs the waits even and a quarter turn long; waits spread over more than a half turn give the roll
from outside (§10; R1783; `plans/what-rolls.md`, C10.14). So: when a thing's own moves bring the reads, are the waits
even enough for a spin to set a steady roll?

**Kind.** A measure of what is kept or lost (R1698, R1864), with kills. The act is `runs/what-rolls/spin.py`'s, unchanged.
The waits are a thing's on a line, x = v t + σ B(t), a read each time it has gone one place either way from where the
last read found it, places of width 1 and K held. Put in: the waits are independent of the direction being placed
(the roll does not look at the paint); a thing whose own waits lean with where its direction lies is not tried.

**What the laws give beforehand** (worked in the plan's commit, exact).
- Going on steadily (σ = 0) the waits are all 1/v: a fixed roll.
- Wandering (v = 0, σ = 1) the wait is the time to leave (−1, 1): mean 1, spread var/mean² = 2/3, its transform
  1/cosh √(2s). With the spin set so the mean roll is a quarter turn, what is left of where the roll lies (its harmonic
  taken by the half turn) is |1/cosh √(−2πi)| = 0.349. At a spin of 4π a mean wait it is 0.013.
- Going on with noise, the wait is nearly the inverse Gaussian, var/mean² = σ²/v; harmonic 0.952, 0.642, 0.432 and
  0.399 at σ²/v = 0.01, 0.1, 0.3 and 1 (the last a little off, the thing going back a place 12% of the time).
- For comparison, what-rolls' even waits jittered by half had harmonic 0.637 and share 0.4526; jittered fully, 0, and
  0.3761.
- The tables are made in steps of 10⁻³, which moves the edge out by 0.5826 of a step's spread (Broadie, Glasserman and
  Kou 1997): the wandering mean wait is then 1.037, the harmonic unchanged (the same walk, scaled).

**Predictions** (*choice* where the laws do not give the threshold).
- **B0.** The tables: the wandering mean within 1% of 1.037, its harmonic within 0.02 of 0.349; going on at σ²/v = 0.1,
  harmonic within 0.02 of 0.642 (*choice*: 0.02). Killed outside: the tables are then not the motions said.
- **B1.** Going on steadily: within 0.002 of the quarter roll's 0.4914.
- **B2.** Going on with noise, a quarter on the mean: the share falls as σ²/v goes 0.01, 0.1, 0.3, 1; at 0.01 within
  0.01 of 0.4914 (*choice*: 0.01). Killed if the order breaks or the first is off.
- **B3.** Wandering, a quarter on the mean: between the roll from outside, 0.3757, and what-rolls' half jitter, 0.4526,
  since its harmonic (0.349) is below that one's (0.637). *Choice:* that the share goes with the harmonic; it is not
  derived. Killed outside.
- **B4.** Wandering, a spin of 4π a mean wait: within 0.01 of 0.3757.
- **B5.** Records of ten acts on a million places, steady, wandering at a quarter and wandering at 4π: chi-squared on
  1,023 between 843 and 1,203.

**What it would show, if it holds.** The beat a thing's own moves give sets a steady roll only so far as the thing goes
on steadily; a thing that wanders gives waits too uneven for any spin to hold the quarter roll, and a fast spin on them
is the roll from outside. So where reads come by the thing's leaving a place, what sets the place across would still
have to be kept beside the record, unless the thing goes on evenly. **What it would not show:** what any thing's waits
are; that anything reads so; anything of the stage; a thing whose waits depend on its direction.

## Results (27 December 2026, run after the plan was merged)

`python3 -I runs/beat-across/beat.py`, about 34 seconds; output in `runs/beat-across/beat.txt`. **All six held.**

| | prediction | found | |
| --- | --- | --- | --- |
| B0 | the tables are the motions said | wandering mean 1.0352 (1.0372 said), spread 0.665 (2/3), harmonic 0.3485 (0.3491); with noise at 0.1, 0.6446 (0.6423) | held |
| B1 | steady pace: 0.4914 within 0.002 | 0.4913 | held |
| B2 | with noise, falling; at 0.01 within 0.01 of 0.4914 | 0.4834, 0.4538, 0.4292, 0.4066 | held |
| B3 | wandering, a quarter on the mean: 0.3757 to 0.4526 | 0.3996 | held |
| B4 | wandering, 4π a mean wait: within 0.01 of 0.3757 | 0.3748 | held |
| B5 | records chance's | 1,008, 1,033, 950 | held |

At σ²/v = 1 the harmonic was 0.363, not the inverse Gaussian's 0.399: the thing goes back a place about one time in
eight, as the plan said it would be a little off.

**B3's choice, looked at after.** Put in order of the harmonic, every share found here and in `plans/what-rolls.md`
falls in the same order: 0.349 gives 0.3996, 0.363 gives 0.4066, 0.432 gives 0.4292, 0.637 (what-rolls, half jitter)
gives 0.4526, 0.645 gives 0.4538, 0.952 gives 0.4834, and 1 the quarter's 0.4914. Two families of waits, one order. That
the share goes with the harmonic is then met on seven cases, not derived, and the share is not a straight line in it.

**What it shows.** Where the thing's own moves bring the reads, a spin about home holds the quarter roll only so far as
the thing goes on steadily: a spread of a hundredth in its waits costs 0.008 of the share, a tenth costs 0.038, and a
thing that wanders, whose waits spread by two thirds whatever its size, gives up four fifths of what the quarter roll
has over the roll from outside (0.3996 against 0.4914 and 0.3757). A fast spin on a wandering thing's waits is the roll
from outside. The records are chance's under all. So a beat of the thing's own does not set the place across for a
thing that wanders: what sets it has still to be kept beside the record (R1783); for a thing that goes on evenly the
beat and a spin would do it. **What it does not show:** what any thing's waits are; that anything reads so; a thing
whose waits lean with where its direction lies; anything of the stage. A measure of what is kept, on made-up moves.
