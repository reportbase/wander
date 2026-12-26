# The two ways to K

*26 December 2026. Tom: "yes, work out how the two ways to K stand". Mathematics, and streams made for it; no evidence about
the world (R1864's kinds: an identity, and a measure of what is lost). The lines below were worked by hand and written before
the script. Ruled the same day (R1871): the end has what went into the paper.*

**The two ways.** R1870 (§3): a read's K is the first count at which the fisheye in the place next to home is too small to matter.
The write (first page, clause 3; §5, R1854, R1862): the next read's places are no wider than the step home has just taken.

**A first look, by hand.** For a step a tenth of the thumb the write asks for 16 places and a hundredth of fisheye asks for 12;
for a step a hundredth of the thumb, 158 and still 12. So as they stand they are not one count. The guess: they are one rule if
what matters is set by home's last step.

## Lines, written before the script

Let t be the slope of one of the K steps and d the slope of home's last step, both from home in thumbs. The fisheye in a place of
slope t next to home is √(1 + t²) − 1.

- **T1. One rule, with a blank and what fills it** (exact). t ≤ d just where √(1 + t²) − 1 ≤ √(1 + d²) − 1. So the least K the
  write's clause allows is the first at which the fisheye next to home is no more than the fisheye across home's last step.
  *Kill:* one K and one step where the two differ.
- **T2. It does not hang on how the fisheye is measured** (exact): by the place's halves, against the next place over, or as an
  amount, held each time against the step's own. *Kill:* one case off.
- **T3. A line that stays put is not the write's.** Let a fixed share be too small to matter. K stops there, a thing that holds
  still is told to half a place and never closer, and the loss stops at about two thirds of that share. *Kill:* K goes on
  growing, or the loss is off two thirds by more than a tenth of it at a hundredth.
- **T4. Nor is a line that falls only as the step does.** Let the share allowed be c times the step, or let the fisheye as an
  amount be no more than c times the step's length. Then K stops, at a place about 4c of a turn's unit wide by the first and
  √(8c) by the second (once round being 2π). To close in on a thing that holds still the share allowed has to fall as the
  step's square at least, and under half of it. *Kill:* K goes on growing by either, or stops by the square's rule under that line.
- **T5. A thing that moves.** The fisheye next to home settles, on the mean, at one and a half times the loss: 0.032 to 0.035 of
  what the move takes by the half, and 0.13 to 0.18 by the whole step. *Kill:* outside those.
- **T6. The third way, hits and misses** (§5a, R1809), asks the same thing (exact). Home goes j places and a half. If the place
  kept is one of the two beside home, the step is half a place, and the clause cannot be kept with K as it is. If it is any
  other, it can. *Kill:* one case off.
- **T7. Which read sees the fisheye** (exact). Cut the kept place into its two halves. From the old home the outer is wider. From
  the new home, at its middle, they are alike. For a thing that holds still, by the whole step, they are the next read's two
  places beside home. *Kill:* one case off, in fractions.

## What came out (`runs/k-two-ways/check.py`, five seconds)

**The answer.** They are one rule. R1870 leaves a blank, what is too small to matter, and the write fills it: *no more than the
fisheye across the step home has just taken.* They part only where something else fills the blank with a line of its own.

| Line | Came out |
| --- | --- |
| T1, T2 | As written. 4,000 steps from 0.002 to 3 thumbs, three measures of the fisheye, none off. |
| T3 | K stops, as written: at 4 for a tenth and 12 for a hundredth. **The two thirds is killed.** At a hundredth the loss stops at 0.57 of the share allowed, since K is whole and the places come out narrower than allowed. It is 0.66 of the fisheye at that K, which is the plain 3/2 of R1870 turned over. |
| T4 | As written. By the share K stops at 2 for the step itself and at 16 for a twentieth of it; by the amount at 2, and at 12 for a hundredth. By the square K goes on growing at 0.49 and at an eighth, and stops at 8 at 0.51. |
| T5 | The fisheye is 1.500 times the loss throughout. By the whole step it is 0.129 to 0.162 of M. By the half 0.0318, 0.0324 and 0.0337. **The first is under the 0.032 written, so by its own kill T5 is killed, by a hair:** the band was taken from runs with K the nearest whole number, and here K is the least that is large enough. |
| T6, T7 | As written, none off. |

**What is cheap in it and what is not.** Every K has one fisheye next to home, so any rule for K can be said in the fisheye's words;
T1 by itself is no more than that. What is not free is what the fisheye may be held against.

- *Held against the step's own fisheye,* it is the write's clause. For a small step that is an eighth of the step's square, once
  right round being 2π. By the half it is a thirty-second.
- *Held against a share that stays put,* it is a most to K (§5, "A most to K"). A thing that holds still is told to half a place
  and never closer.
- *Held against the step's length,* as a share or as an amount, K stops as well, only later. So "too small beside how far
  home has to go" is not enough. It has to fall with the step's square, and stay under half of it.

**Why it goes on mattering for a thing that holds still.** No read sees its own fisheye; only a finer one does (§3). For a thing that
holds still the next read is that finer one. By the whole step its two places beside home are the two halves of the place just
kept. Seen from the old home they are unlike, by the fisheye. Seen from the new home they are alike, since home has gone to the
middle of them. So as long as a next read is to come, the fisheye of this one has not stopped mattering.

**The third way asks nearly the same thing** (put right the same day; it said "the same thing"). T6 counts a hit whenever home goes
only to a place beside it, and as T6 has it that is exact: a hit is just when the clause cannot be kept with K as it is, a miss when
it can. §5a's test is narrower. There a write *holds* when it lands in the place just kept, and with home gone to the middle of that
place it reaches half a place each side of home, where the two places beside home reach a whole one. So with K as it was:

| How far the thing is from home, in places | Holds and misses (§5a) | Home's step, by the third clause |
| --- | --- | --- |
| Under a half | a hold: K goes up by one | half a place: K has to grow |
| From a half to a whole one | a miss: K goes down by one | half a place: K has to grow |
| Over a whole one | a miss: K goes down by one | a place and a half or more: K is enough as it is |

They part in the middle row. Which of them is right is no question of the stage's (R1874, below).

**The first look, again.** At a step of a hundredth of the thumb the write asks for 158 places and a hundredth of fisheye for 12. Both
are R1870's count, for two different lines: the step's own fisheye there is 0.00005.

## What this does not do

- It saves no premise. That the places are held against the step is still put in (R1862), and nothing was found in the world that
  does it (R1855).
- It does not make relation space give K. The step comes of how the thing moves, so what matters is still the world's (R1810,
  R1870). The K found is the cycle's on that thing and not the thing's own (R1854).
- "The first" is still part of what K is said to be. The clause lets K be larger.
- It names no number of the series' own (R1698). The pieces are arithmetic; the reading was not searched for.

## Offered for §5, after "A part that is not fixed" (ruled, below)

> **The two ways to K are one.** A read's K is the first count at which the fisheye next to home is too small to matter (§3;
> R1870), and that leaves open what matters. The write says it. Places no wider than the step home has just taken are places whose
> fisheye, next to home, is no more than that step's own, however the fisheye is measured (exact). So the least K the clause
> allows is that first count, and for a small step what is too small to matter is an eighth of the step's square, once right round
> being 2π. Held against a share that stays put instead, K has a most ("A most to K", below); held against the step's length
> and not its square, K stops as well. For a thing that holds still the fisheye never stops mattering, since the next read's
> places cut the place just kept in two. For one that moves it settles, by the half, at about a thirtieth of what the move takes.
> The step comes of the thing's moves, so what matters is still the world's, and that the places are held against it is
> still put in.

## Ruled, 26 December 2026

Tom, of the passage above: "yes, record the ruling and add the passage to section 5". It is R1871, and §5 "The two ways to K are one"
(C5.66). One sentence was made exact on the way in. "The next read's places cut the place just kept in two" holds by places as wide as
the step (T7), and not by every narrower rule, so the paper says which. T6, on hits and misses, was not in the passage and is not ruled.

Later the same day Tom, asked whether to add a sentence on hits and misses to §5a: "how k is found is the paints concern." So no
sentence is added, and which way to a K a thing follows is not relation space's to say. Of the wording then offered: "yes,
record the ruling and make the four edits". It is R1874 (§4, "Whether K is too small is physics' to say"; C4.17).
