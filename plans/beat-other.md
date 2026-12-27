# Can another thing's leavings be the beat?

*Plan, 27 December 2026 (Tom: "Look at the beat", then, asked whether to write the plan for the beat as another thing's
leaving, "yes"). Made-up moves, never evidence about the world. Script: `runs/beat-other/check.py`, seeds 7 and 11.
Written and merged before it is run.*

**The question.** A rest leaves nothing in a record that is the same at any pace, so something has to go on while the
thing does not, and §5 puts in a beat for that (§5, "What a beat is for"; R1866). What would be that beat is open (the
Closing). In this framing the only things that go on are things read. So: one cycle reads two things, A and B, and
each time B leaves a place, A has a read at a beat. Does that do all a beat does, with nothing more put in? This asks
what in the framing can be a beat, never what in the world gives one (R1866).

**The set-up.** On a line, moves small beside the whole round, as `runs/one-write/check.py` has them, whose `Home` is
used as it is. A is read by R1866's rule: a read at a beat, or as soon as A has gone one place from home; at a beat home
goes to the middle of the place A is in, at a leaving the one place; the next places as wide as home has gone, at the
farthest, since the last beat. A has no beat of its own: its beats are B's leavings. B is read either with K held (home
one place at each leaving, the places never narrowing; §5, "When the thing has gone a place"), or by R1866's rule with
A's leavings as its beats, so that each is the other's beat. Within one step A moves first and then B; each leaving of B
is a beat for A at once.

## Predictions

Exact, in fractions:

- **P1. A still, B going on with K held.** A at 3/11, B evenly over 60 of its places. B leaves 60 times, A's place is
  1/2⁶⁰ of the first, and A's home is within one place of it. The reason: at a beat a still thing's home goes half a
  place, so the next places are half as wide (R1866, "told by a bit at every beat").
- **P2. Both rest.** A path of both things, and the same path with both resting fifty steps in every seven, leave the
  same record, whether B's leavings are A's beats or each is the other's. The reason: with neither moving there is no
  leaving, so no read; R1866's "a rest leaves nothing" for the two together.
- **P3. The cost when B has no beat of its own.** A still, so A never leaves and B is never beaten; B by R1866's rule
  goes on evenly from 0 to 2ᵏ of its first places. B's places then double at each leaving (R1866, "the places double at
  each leaving"), so it leaves at 1, 2, 4, …, 2ᵏ: k + 1 times, and A is told k + 1 bits: 5, 11 and 15 at k = 4, 10 and 14.
  So a still thing is told without end, but only as the log of how far the other has gone.

By chance, 100 paths of 500 units, 32 looks a unit, the last half kept; each moves by a bell of spread 1 a unit:

- **P4a. B by chance, K held.** B leaves 0.78 to 0.88 times a unit, about 0.83. The reason: B is home ± one place, and a
  bell of spread 1 a unit takes w² units on the mean to leave (−w, w) from the middle. Looked at a thirty-second of a
  unit apart, a leaving is seen late, as if the ends were 0.58/√32 ≈ 0.10 farther out (the classical shift for a walk
  looked at in steps), and B is then that much past its new home, which costs 0.10² back: 1.10² − 0.10² ≈ 1.21 units a
  leaving, so 0.83 a unit. The band about it is a choice.
- **P4b. Each the other's beat, both by chance.** Reported, not foretold: beats a unit, A's loss, and beside it A
  beaten evenly from outside at the same rate, for comparison only.
- **P5. B rests nine units in ten** (moving by a bell of spread √10 in the tenth), A by chance, each the other's beat.
  A's loss is larger than in P4b: while B rests A has no beat, and its places do not narrow.
- **P6. A rests nine units in ten**, B by chance, each the other's beat. A has fewer beats a unit than in P4b: while A
  rests B has no beat, so its places double at each leaving and its leavings thin.

In every case of P4 to P6, as R1866 has it for any beats:

- **A's home is never more than one place off** after a step (R1866, exact for its own beats).
- **A's widest place is never more than six times the most A has covered between two beats so far** (R1866, argued; the
  widest it found was about twice).

**Kills.** P1, P2 or P3 not as stated. P4a's rate outside 0.78 to 0.88. In any of P4 to P6, A's home more than one place
off, or a place more than six times the most covered between two beats. P5's loss not above P4b's, or P6's beats not
below P4b's.

**What it would show, if it holds.** A second thing that goes on does what R1866's beat does: a still thing is told by
a bit at each of its leavings, a rest of both leaves nothing, and its leavings need not be even. Nothing is put in for
the beat beyond a second thing read by the same cycle. What it costs is that thing's own going on: read with K held it
leaves at a steady rate while it moves; read by R1866's rule with no beat of its own, its leavings thin as the log of
its distance. **What it would not show:** what in the world is that second thing, nor that anything reads two things;
that one cycle reads two things is put in. A clock would be the case of a B declared even, and declaring it even is one
of a tick's two declarations (R1788). Worked on a line, K not held whole for A.

**Run:** `python3 -I runs/beat-other/check.py`, about a few minutes; output in `runs/beat-other/check.txt`.

## Results (27 December 2026, Tom: "Run the check")

Run as merged, about 16 seconds; output in `runs/beat-other/check.txt`. **Every prediction held and no kill was met.**

- **P1, P2, P3 held exactly.** B left 60 times and A's place was 1/2⁶⁰ of the first, home within one place. Both resting
  left the same record both ways. With no beat of its own B left 5, 11 and 15 times by 2⁴, 2¹⁰ and 2¹⁴, and A was told
  5, 11 and 15 bits.

- **P4a held:** 0.83 beats a unit, at the middle of the band foretold. A's loss, 0.215 of its mean square move a unit,
  against 0.180 under an even outside beat at that rate.

- **P4b, reported:** with each the other's beat, 8.48 beats a unit, ten times P4a's, and a loss of 0.374, against 0.017
  under an even outside beat at that rate. So the beats come bunched: a leaving narrows the other's places, which brings
  it more leavings, which narrow the first's. At the same rate even beats lose some twenty times less. That each is the
  other's beat does not tell A better than one beaten by a B with K held; it tells it worse, while giving far more
  beats.

- **P5 held:** with B resting nine units in ten, A's loss 0.693, above P4b's 0.374. **P6 held:** with A resting, 6.52
  beats a unit, below P4b's 8.48; A's loss 0.019, about as under even beats (0.021), since a resting A needs few.

- **The bounds held in every case:** A's home at most 0.99999 of a place off (to full precision, printed by a one-line
  call to the script's `paths` after the run, not kept as a script); A's widest place at most 1.72 times the most it
  covered between two beats, against the bound of 6.

**What it shows.** Within the framing a second thing read by the same cycle can be the beat: a still thing is told a bit
at each of its leavings, a rest of both leaves nothing, and the beats need not be even. What it costs is the second
thing's own going on, and, where each beats the other, beats that come bunched and a loss far above even beats at the
same rate. Nothing here says what in the world is that second thing, nor that anything reads two things.
