# Can a byte be had from a swing that only goes round?

*Working note, 25 December 2026 (Tom: "Let's see if this mechanism can create bytes from just rotating the swing").
Exact arithmetic, and two parts computed; the swing is made, and nothing here is evidence about the world. Nothing
ruled, nothing changed in the paper. Script and output `runs/swing-byte/`; shown on `swing-byte.html`.*

## In short

1. **Yes, if what is kept sets the next wait.** Eight reads of a swing that nothing touches leave a byte: all 256 come
   out, each from one place of 256 alike in weight, and none is named wrong.
2. **No, by going round alone.** With the waits set beforehand, whatever they are, eight reads leave at best 16 of the
   256, half a byte. So the swing turns, and it is the keeping that makes the byte.
3. **What it costs is a steady pace, known beforehand,** to about 3 parts in 100,000 for nine bytes right in ten.

## How it goes

A swing's height and rate go round the pair's ring once a crossing, so waiting turns it, and nothing else has to. Home
stays where it is, at the middle of the path. A read has K = 2, four places right round. A byte is one of the 256
places from home to what lies across, and the first read tells which half of the crossing as well, the bit the first
page leaves out of its counts. So eight reads can tell 512 places right round at most.

*The wait set by the place kept.* Each wait is one crossing, and as much more or less as brings the middle of what is
left to home. The next read's edge then cuts it in half. After the first, the waits differ from a crossing by 1/16,
1/32, 1/64, 1/128, 1/256 and 1/512, and whether by more or by less is the bit the read before it left. The eight reads
take 6.5 to 7.5 crossings. This is R1836's way on: by a move, home at the middle of what the kept places leave
together, one bit a read, with the swing turned to home in place of home to the swing. No place is stretched.

*Waits set beforehand.* A read has four edges right round and a wait only moves them, so eight reads cut the ring in 32
places at most: 16 of the 256. Even waits of a crossing and 1/32 reach that, all alike. Doubled waits do no better for
where the swing is. This is the paper's bound (§5, "What a kept place saves"; claim C5.24), met by a swing.

*Doubled waits tell something else.* Let the swing go from home, and read after 1, 2, 4 … 128 goes. That leaves a byte
too, of its pace and not of its place (R1832). What is put in there is the known start, and that the goes are alike.

*With K left free,* by the first page's write (R1862, places half as wide as home's last step for the example), a byte
is told in 6.6 reads on the mean, and nearly always in 5 to 10: a thing near an edge of the 256 takes longer.

## Does it scale?

*Added the same day (Tom: "does this scale. interesting that we can create bytes from a pendulum", then "yes, add the
scaling figures to the plan"). `runs/swing-byte/scale.py`, a second.*

**More swings: yes. More bits from one place of one swing: only as far as it is steady.**

*More bits in one go.* A bit more is one read more, about a crossing. But the last places are half as wide and the swing
has gone on a little longer, so its pace has to be known a little more than twice as well. For n bits to come out right
nine times in ten:

| Bits in one go | The pace known to 1 part in | Right at that pace, of 10,000 drawn |
| --- | --- | --- |
| 4 | 680 | 0.904 |
| 8 | 31,000 | 0.907 |
| 12 | 820,000 | 0.901 |
| 16 | 18 million | 0.907 |
| 24 | 7.4 billion | 0.900 |
| 32 | 2.6 trillion | 0.900 |

The middle column is worked by hand. The last read is n − 1 crossings or so after the first, and by then a pace off by e
has put the swing out by (n − 1)e. What is left to it is 1/2ⁿ of a round wide and lies even about home, so it is on the
wrong side with the chance 2ⁿ(n − 1)e. The read before has half that, and a crossing less to go wrong in, and so on back.
Together they come to about 2ⁿ(2n − 4)e. The bits go up as the logarithm of how steady the swing is: ten times steadier
is about three bits more.

*Bytes in turn.* This is how the page takes a number over 255. Each byte is begun afresh, so none asks for a steadier swing
than another, and m bytes take m times as long. That is for each byte by itself. At the pace that gets one byte right
nine times in ten, four in a row are all right two times in three, and for all four nine times in ten the pace has to be
known four times as well. That still beats 32 bits in one go by about twenty million times. The time adds up. A swing that
crosses once a second gives a byte in about eight seconds and a thousand bytes in over two hours.

*Swings side by side.* A thousand swings give a thousand bytes in the time of one.

*What does not grow.* A swing that nobody touches, its pace known, has one place to tell. After that everything it will do
is known. To read on gives more digits of the same number and never a new one. Each new byte has to be put in, by a push or
by when the first read is taken. So the reads find a byte, and the swing does not make one.

*Measured swings* are well short of this. They kept 3 to 6 of the 8 bits as planned (`plans/swb-plan.md`), since their
pace changes as they die down and their crossings are uneven. Nothing here is a pendulum's alone: whatever goes round
steadily would do.

*Classical:* halving is how many converters turn an amount into bits, and that each bit more asks for twice the steadiness is
common knowledge there (both from memory, not searched). No number of the series' own (R1698).

## What is put in

- The pace, steady and known. Off by 1 part in 10,000 the byte is right seven times in ten and otherwise the next one;
  off by 1 in 1,000 it is wrong. A real swing goes a little quicker as it dies down, so its pace would have to be told
  at the same time.
- That what is kept sets the wait. What in the world would do that is not said (R1713, R1835, R1849).
- Sharp reads.

## What it does not say

That the swing holds a byte by itself: the byte is where it was when it was first read, told against home. That these
bits are writes in the world: they are bookkeeping about a made swing (R1746). Anything new: halving, and the bound on
cuts, are classical, and there is no number of the series' own (R1698).

## Two measured swings (25 December 2026; Tom: "return to the demo")

What the runs on measured swings found is on the page now, beside the made one. "The swing" is Made, an arm, or a string, the last two real recordings read before
(`plans/swb-plan.md`, recording B of run 1 and the 57.3 cm string of run 3). It is a demonstration of those runs, found after the fact, and no test.

- *What changes.* The pace is no longer known. The reader has only the crossings just gone, and has to take something to be the same again: the last crossing, the last two, one for each side of home, or the
  last four, each round changing as the last one did. That is put in, and the three buttons are the three choices.
- *What is seen.* The dark line goes at the pace told and the swing at its own, so they part. A wrong bit is struck through, and the place the swing was truly at is outlined. The recording's own figure gives, for every crossing,
  the bits a byte begun there has right at least half the time, over 24 places in it and in the two crossings either side. On the arm the last four do far better than the last one from 90 degrees down to 20. Past 90 they do better too, but waits always the same do as well there. On the string they do worse than the last two by side.
- *What the drawing puts in.* Between two crossings of home the swing is drawn as going on evenly, since the page has only the times. A read asks only the side of home, so no read uses that.
- *Checked.* The page's reader names the same middle miss as the run's in all twelve settings (`node runs/swb/page-check.mjs`, on what `runs/swb/page.py` writes). With the string's recording itself read, and not its crossing times,
  the last two by side miss by 4.2 and not 4.8: that is the camera's roughness.

## A slider for a + b = 1 (25 December 2026; Tom: "show a linear slider that shows a+b=1")

Under the swing is one bar of one length, a in blue and b in red, cut where the swing stands: a/(a + b) of it blue, from how far out the swing is and how fast it goes, each as a part of its own most. More of one is less of the other, and
nothing is added. The swing drives it, and it can be taken hold of, which moves the swing and begins the eight reads again. *Checked:* over four crossings the blue is a/(a + b) to within the drawing's rounding.

## A made swing that is not perfect (25 December 2026; Tom: "return to the demo", then "yes, add all three to the byte demo")

What the measured swings taught (`plans/swb-plan.md`) comes of two things the made one had not: home off the middle, and dying down. Now each
can be put in by hand on the made swing, one at a time, and the page's three paces go for it too. How many of the 256 come back right
(`runs/swing-byte/uneven.py`, about a second):

| Home off, as a part of the width | Lost a crossing | By the last crossing | By the last two, by side | By the last four, changing |
| --- | --- | --- | --- | --- |
| 0 | none, or a hundredth | 256 | 256 | 256 |
| 0.02 | none | 2 | 256 | 256 |
| 0.02 | a hundredth | 2 | 227 | 217 |
| 0.05 | none | 2 | 256 | 256 |
| 0.05 | a hundredth | 2 | 132 | 132 |
| 0.10 | none | 2 | 256 | 256 |
| 0.10 | a hundredth | 2 | 78.5 | 82 |

Each place is tried four ways, on either side of home, going out and coming back, and each counts a quarter. The width is what it is as the
byte begins; as the swing dies down home is farther off for how wide it is, so 0.05 at full width is 0.10 at half.

- *By side* puts right all that home does by itself, wherever it is, and not what dying down adds: the long side is longer still the next time
  round. That is SWB run 6's finding shown on a made swing, and no evidence for it.
- *The last four* are no better here. What they allow for is the whole round growing shorter, and this swing's round does not.
- *The last two halved*, both sides alike, is not on the page: 15.5 of 256 with home off by 0.05, and 9 by 0.10.
- *Put in:* the pace is the same at any width, as a thing's on springs is and a wide pendulum's is not, so that nothing else goes wrong. At half
  its width the swing is drawn out again.

## What is left

A measured swing, whose pace drifts as it dies down. PDM run 2 read one (an encoder on a pendulum's arm, 1 kHz, 149
degrees to 2; Kaheman and others 2022). It would tell how many of the eight bits outlast the drift. Planned and
run the same day (`plans/swb-plan.md`): on that recording 3 bits while the swing is wide and 6 when it is small. The one
nobody had opened was only the tail of a swing and decided nothing. Run 2, on thirty swings nobody here had opened, killed most
of what was said: a middle off by a fifth of a degree makes the crossings long and short by turns, and a pace taken from
one of them spoils every wait after. Timed by a there-and-back it is told far better, which is still to be put to a
swing not yet seen. Run 3 did, on thirteen string pendulums seen by a
camera, home being an app's guess: 5.5 of 512 there and back against 28 by one crossing, and keeping pays while home is within about a
twentieth of the width. Runs 4 and 5 put it to a load under a crane the same day. Run 4 was void, too few of its swings having room. Run 5, on 100 swings
nobody had opened and with six reads, stands: timed there and back the kept place holds six bits of six from 8 to 20 degrees and five from 3
to 8, where waits set beforehand hold four, and it stands a middle a fiftieth of the width out, but not a twentieth.
Then that limit went too (the same day, on swings already read): the long and the short crossing tell the reader how far off home is, and with its waits put right by them a
twentieth out costs next to nothing. Said beforehand of swings nobody had opened, a bridge deck let go on springs (run 6), that was killed in part. The limit moves out past a tenth of
the width and does not go: as a swing dies down its long side is longer still the next time round.
