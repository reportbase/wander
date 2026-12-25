# A comet with a loss

*Working note, 25 December 2026 (Tom: "yes, look for the loss"). It goes on from `plans/cmt-plan.md`. Papers looked up,
some exact arithmetic and a simulation of a made Mercury (`runs/loss/check.py`, 8 seconds). No run on data, nothing ruled, the
paper unchanged.*

**The question.** Halley's comet keeps what a passage leaves, and that sets where Jupiter stands at the next. Nothing is lost,
so it never closes in on a place. Does anything in the world do the same and lose a share each time?

## In short

1. **Yes: Mercury, in how it turns.** The Sun pulls its long axis straight mostly at the closest passage. The spin keeps
   what the pull leaves, and that sets how the axis stands at the next passage. A little is lost inside the planet
   each time. It has closed in: at each closest passage one end of the axis is toward the Sun, and at the next one the other end.
2. **It also keeps one place of two, sharply.** The two ends are alike to the pull. Whichever was nearer when it was caught
   is the one it keeps, however far off it began.
3. **It is still no cycle.** The place it keeps is the same one every time, so a passage leaves nothing new. And where the axis goes
   next is set by how far off it was, an amount, and not by which end was kept.
4. **The share lost is how much home stays.** That ties the comet and Mercury to R1863's choice between a home that stays and a
   home that goes on.

## 1. Mercury

It turns three times in two rounds of the Sun, so from one closest passage to the next it makes a turn and a half. Worked for
its own long path and its own shape:

| | |
| --- | --- |
| Of the pull that straightens the axis, the part in the third of the time about the closest passage | 0.87 |
| One swing of the axis to and fro about its place | 48 rounds, 11.6 years |
| Nothing lost: how far off after 900 rounds, the middle one of the starts | 23 degrees |
| 1 part in 100 of its going lost each round | 0.3 degrees |
| 3 parts in 100 lost | under 0.0001 degrees |

The two shares lost are far larger than Mercury's, to make the run short. Peale (2005) worked the loss for Mercury itself: a
free swing dies down in about 100,000 years, mostly by the liquid core rubbing on the shell and less by tides. That is about 5
parts in a million each round, and very short beside the planet's age. What is seen fits. The swing the Sun forces each year
is 38.5 seconds of arc (Margot and others 2012), and what has been reported of slower ones is about 18 (a meeting abstract
of 2025, unsettled). So the axis is within a minute of arc or so of its place.

That Mercury is held this way is Goldreich and Peale's (1966), and settled. That it was caught in this turning and not another
was partly luck, and is not asked here.

*Which end.* In the made runs all 699 starts more than 3 degrees from half way ended on the end that was nearer. Among 801 starts
within a degree of half way the end kept changes once only, 0.4 degrees off the middle. So one of two is kept, sharply, by something
that has no sharp part in it. The two alike ends do it, and the loss makes it stay.

*Where it falls short of the comet.* Its acts are bunched and do not stand apart. The Sun pulls all the way round, a little.

## 2. Close double stars on long paths

Here the acts do stand apart. Each time the two stars pass close, the tide sets one of them ringing. The ringing takes its energy
from the path, so it changes the time to the next passage, and that time sets how far the ringing has got when the next blow comes.
Between passages some of it dies away. This is the comet with a loss, piece by piece. Vick and Lai (2018) worked it as a
map from passage to passage: without loss it can run wild, and with loss "even systems that experience chaotic mode growth
eventually settle into a quasi-steady state", the ringing about what one passage gives. The path goes on shrinking slowly and
meets a resonance now and then.

This was worked and not seen. Double stars that ring are seen in many (their "heartbeat stars"), but whether any has closed in this
way was not looked into. No place of a K is kept there.

*A lead not followed.* The Whillans ice stream in Antarctica slips once or twice a day, in step with the tide, and its bed grows
stronger the longer it waits (Winberry and others 2009, 2014; abstracts only).

## 3. The share lost is how much home stays

Take the plainest form. The place is x and the going kept is v. At each act v becomes (1 − l)v − Sx and then x becomes x + v,
where S is how strongly it answers and l the share lost.

- **l = 1:** all the old going is forgotten at each act. This is a home that stays until the next read (R1863).
- **l = 0:** all of it is kept. This is a home that goes on, and it is the comet.

What is off shrinks by √(1 − l) an act at the slow swinging Mercury has, so at l = 0 it never shrinks. A thing that goes on evenly is
told l/S of its move off: the less is lost, the better. One that moves by chance is the other way about, in moves of the thing:

| Share lost | Moves by chance, S = 0.5 | S = 1 | Goes on evenly, S = 1 |
| --- | --- | --- | --- |
| 0 | grows without end | grows without end | never settles |
| 0.1 | 2.36 | 2.55 | 0.10 |
| 0.5 | 1.18 | 1.17 | 0.50 |
| 1 | 1.15 | 1.00 | 1.00 |

So R1863's two homes are the two ends of one row, and something in the world stands near each end of it that keeps nearly all:
Mercury at five parts in a million.

One thing differs from the write. R1863's home that goes on is also put right by the kept place itself, and so it closes in. Here
only the going is put right, never the place, and so a loss is needed.

## Where section 5's list now stands

| | A fall toward a sheet (R1865) | A comet | Mercury |
| --- | --- | --- | --- |
| Acts that stand apart | no | yes | bunched, 0.87 of the pull in a third of the time |
| What is kept sets where things stand at the next act | no | yes | yes |
| An answer that turns | yes | yes | yes |
| It closes in | yes | no | yes |
| One place of the K kept sharply | no | no | yes, one of two, and always the same one |
| A new place kept at each act, which sets the next home | no | no | **no** |

What is missing is the last line alone, and it was found only for a thing that holds still, in the layer of rock (R1849).

## What it does not say

That Mercury reads or writes, or is a cycle (R1745). That its two ends are support for K = 2: they come from its shape. Anything
new: every piece is classical, and the table in 3 is textbook arithmetic for a thing held to a place with friction. No number of the
series' own (R1698).

## Sources

S. J. Peale 2005, [The free precession and libration of Mercury](https://arxiv.org/abs/astro-ph/0507117), read in part.
[Mercury's Internal Structure](https://arxiv.org/abs/1806.02024), for the 38.5 seconds, read in part.
M. Vick and D. Lai 2018, [Dynamical tides in highly eccentric binaries](https://arxiv.org/abs/1708.09392), read in part.
P. Goldreich and S. Peale 1966, from the first and from a search's summary. The 18 seconds: EPSC-DPS2025-325, a search's summary.

## A wording offered

*A comet keeps what a passage leaves, and that sets how things stand at the next.* Its acts stand apart, some 76 years for
Halley's, but nothing is lost and it never closes in. *Mercury does the same in its turning, and loses a little each round:* it has
closed in, and keeps one of its two ends toward the Sun at every other passage, sharply. Neither is a cycle: the comet keeps a sum,
and Mercury the same place every time, so no act leaves a new one. The share lost is how much home stays.
