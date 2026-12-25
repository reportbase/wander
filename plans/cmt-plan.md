# CMT: a comet's next wait, set by what it keeps

*Plan, 25 December 2026 (Claude; Tom: "the horizon session is working on some interesting ideas. why dont you take that
session as a starting point"). Scripts `runs/cmt/cmt.py` (the kick from mechanics, and the sizing, 5 seconds) and
`runs/cmt/run.py`. The predictions were written and committed before any date of a passage was put into the scripts.*

## Where it starts

The Horizon session got a byte from a swing by letting **what is kept set the next wait** (`plans/swing-byte.md`). It put
that in, and wrote: "What in the world would do that is not said." And `plans/stretch.md` has "none was found" of a thing
that sets its own waits.

A comet does it. It comes past the Sun once in a long while. Jupiter is somewhere on its round by then, and gives the
comet a little energy or takes a little, by where it stands. The comet keeps that. How long it is away hangs on its
energy and on nothing else. So what is kept at one passage sets the wait to the next, and the wait sets where
Jupiter will stand then.

| The swing's byte | The comet |
| --- | --- |
| a read | a passage |
| what is told | where Jupiter stands on its round, against the line of the passage |
| what is kept | the energy, all the kicks added up |
| the next wait, set by what is kept | the time to come round, set by the energy |

## What the mechanics says, before any date

Worked for the Sun, Jupiter on a round path and a weightless comet on Halley's path of today (`runs/cmt/size.txt`):

- **The kick tells the side.** With Jupiter in one half of its round past the line of the passage the comet gains and
  comes back sooner, in the other half it loses and comes back later. The next wait is up to 2.6 years shorter or 2.3
  longer. The change of side at one end is slow and at the other, near 175 degrees, sudden.
- **Over 0.88 of the places the next wait brings Jupiter back toward the place it had,** as the swing's wait does. In a
  narrow band about the sudden end it is flung off, by up to 8 to 1.
- Saturn does the same at about a sixth of the size.

## What kind of run it is (R1864)

A reproduction, and a measure of what is kept. That Halley's waits go by such a map is known: Chirikov and
Vecheslavov (1989) drew the kick *out of* the dates, and Rollin, Haag and Lages (2015) worked it from mechanics. Here the
kick is worked first, nothing is fitted, and the dates are asked what this thread asks: does keeping pay? If all of
it stands it is ordinary mechanics that stands, and no evidence for the series over it.

**Known beforehand.** I know the two papers' results, and I have seen the dates before, though I have worked nothing out
from them. *A weakness of the data:* the dates before 837 were worked back with the help of mechanics and put right by
Chinese sightings (Yeomans and Kiang 1981), so they are partly computed. From 837 on they rest on better sightings. So the same is
asked of those by themselves.

## The predictions

The figures are the root mean square miss of the next wait, in years. The sizes are from 480 made comets carried through
30 passages under the Sun, Jupiter and Saturn; the bands are wider, since the true Jupiter's path is not round, the
comet's path has changed a little in 2,200 years, its own jets push it, and the other planets are left out.

- **D1, the side.** The next wait is shorter or longer as Jupiter's half says, at 24 of the 28 passages or more. *(Made: 0.89 to
  1 of them.) Killed if fewer.*
- **D2, the miss.** Told by the kept wait, Jupiter and Saturn, the next wait is missed by 0.40 years or less. *(Made: 0.03 to
  0.33.) Killed if more.*
- **D3, keeping pays, and so does the read.** That miss is under 0.4 of the miss with even waits, under 0.4 of that by
  Jupiter and Saturn's place with no wait kept (`Jupiter alone` in the script, the mean wait in place of the kept one), and
  under 0.3 of that by the kept wait with no read. *(Made: under 0.23, 0.26 and 0.19.) Killed if any fails.*
- **D4, not looking again.** Run on from two dates with no more dates given, Jupiter's place is told to within a quarter round for
  5 to 20 passages, the middle of all starts. *(Made: 6 to 19.) Killed if outside.*
- **D5.** D2 and D3 stand for the dates from 837 on by themselves. *Killed if not.*

**The dates** will be the thirty from 240 BC to 1986, as Yeomans and Kiang's list is given in public sources; the source is
written in `runs/cmt/dates.txt`.

## Run 1 (25 December 2026; `runs/cmt/run1.txt`, and after the fact `runs/cmt/after.txt`)

**In short.** *All five stand.* But 25 of the 30 dates were themselves worked back by mechanics, so most of the match is
mechanics against mechanics. On the passages told from sightings alone it also holds: five waits, missed by 0.13 years. **What is
kept does set the next wait. It never closes in on anything, since nothing is lost.**

**The dates.** JPL's Horizons keeps an orbit for each return, with the moment it passes the Sun (`runs/cmt/dates.txt`). For the
first 25, 240 BC to 1607, each record says it rests on 161 sightings from 1607 to 1759. So what the plan said of the dates from
837 on, that they rest on better sightings, is wrong, and D5 is a weaker check than it claimed.

| | All 28 next waits | From 837, 14 of them | From 1607, 5 of them (after the fact) |
| --- | --- | --- | --- |
| D1, the side told right | 28 | 14 | 5 |
| D2, the miss by the kept wait and both planets, years | 0.23 | 0.14 | 0.13 |
| by the kept wait and Jupiter | 0.34 | 0.33 | |
| by the kept wait and no kick | 1.60 | 1.63 | 1.50 |
| by even waits | 1.27 | 1.33 | |
| by Jupiter's place and no kept wait | 1.34 | 1.47 | |
| D4, passages told ahead, the middle | 15 | 8 | |

- **D3 stands:** the miss is 0.18 of that with even waits, 0.17 of that with no wait kept and 0.15 of that with no kick. The plan
  said Jupiter *and Saturn* for the second and the script has Jupiter alone; with both it is 0.18, and nothing changes.
- The miss leans to one side, the waits being told 0.08 years too long. Why was not looked into.

**What was after the fact: why it does not close in.** What is kept is a sum, and nothing is taken off it. Put as a step,
a passage first shifts the energy by an amount that hangs on Jupiter's place, and then Jupiter's place by an amount that
hangs on the energy. Each of these keeps areas exactly, so the two together do. A patch of comets can be drawn out one way
only by being pressed another, and it is never made smaller. So Jupiter's place is brought back, overshoots, and is brought
back again, or is flung off, and no passage leaves it told better than the last.

Now let a share l of what is kept be lost each passage. Near the place where the kick changes side slowly, what is off is
multiplied by √(1 − l) a passage, on the whole. Without loss, made comets are some 20 degrees off after 400 passages. With
3 parts in 100 lost, or 10, or 30, the middle one is within about a degree. So there it closes in, and its waits come out a
whole number of Jupiter's rounds.

## What it gives the thread

Section 5 looks for something in the world that comes act by act and keeps a place, for a thing that moves. Set side by side:

| | A fall toward a sheet (R1865) | A comet |
| --- | --- | --- |
| Acts that stand apart | no | **yes,** some 76 years |
| What one act leaves is kept, and sets the next wait | no, home goes on between | **yes** |
| An answer that turns | yes | yes |
| It closes in | yes, by a share lost | no, nothing is lost |
| One place of the K is kept | no | no, a sum of kicks |

So the Horizon session's open question, what in the world lets a kept thing set the next wait, has an answer: anything
that comes round in a time that hangs on its energy, and is pushed only at one part of its round.

*Not from it:* that a comet reads or writes. It asks nothing, and "the side told" is our table's word. That the kick is the
swing's halving: its size hangs on where Jupiter stands and does not go down by halves.

**Classical.** The map is Petrosky's and Chirikov and Vecheslavov's (1989, for Halley, drawn out of the dates), and
[Rollin, Haag and Lages (2015)](https://arxiv.org/abs/1410.3727) worked the kick from mechanics as here; the first two are
cited from that paper and not read. That such a map keeps areas, and that a loss makes it close in, are textbook matters. No
number of the series' own (R1698), and no evidence for the series over mechanics.

## What is left

- **One with a loss.** Something pushed at one part of its round, whose time to come round hangs on its energy, and that loses a share
  each time. A pendulum with a magnet at its tip, pushed only near the bottom, does this in the workshop
  ([Doubochinski's](https://en.wikipedia.org/wiki/Doubochinski%27s_pendulum); a search's summary only). One nobody built was
  not found on two short searches.
- What would keep one place of the K, and not a sum.

## A wording offered

*A comet's next wait is set by what its last passage left.* It comes by the Sun, is given or robbed of a little energy
by where Jupiter stands, and is away as long as its energy says. So the acts stand apart and what is kept sets the next
wait. Nothing is lost, so it never closes in; it would, with a share lost each time. It is no cycle, since what is kept is a
sum and no place of the K.
