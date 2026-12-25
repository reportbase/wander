# Something in the world whose places are as wide as its moves

25 December 2026 (Tom, asked whether to look for something in the world that sets its places by its last step: "Look
for one"). R1854 has the next read's places as wide as home's last step, and left open whether anything in the world
does that. Things people make and things that live are left out (R1747). Seven searches were made, one paper read in
part, two more searched for the lines that bear on this, and four pages read. Script: `runs/ripples/check.py` (three
seconds). Ruled the same day (R1856), and *Reads and Writes* §5 "The width by many steps" has it.

**Read with R1855.** Another session looked for the same thing at the same time, and its answer was ruled first
(`plans/step-wide.md`). The two agree: ripples have places as wide as a part of a step, the step is the water's and
not home's, and nothing was found that does the whole. What this note adds is that ripples follow many strokes and not
the last, what the layer of rock does and does not have, and what a width that follows many steps does for the rule.

## The layer again: the widths agree, and the step does not make them

R1849's layer of rock breaks at its middle, and each piece at its own middle after. Take one grain of it. From a piece
L long home goes L/4, to the middle of the half the grain is in. That half has two halves of its own, and each is L/4
long. So the next places are just as wide as the step home took, at every break, and a place is kept each time. But
the step does not make the width. Both come from how long the piece is. R1855 asks that the width follow because of
the step, and by that the layer is not the rule. It only gives the same places, for a thing that holds still, till a
piece is too short to break.

## Found in part, for a thing that moves: ripples in sand

Waves send the water at the sea floor to and fro, and the sand heaps up in ripples. From crest to crest is about 0.65
of the length of the water's stroke, in many tanks and on many shores (Nienhuis and others 2014, read in part, and
what they cite). So the places are as wide as a fixed part of the move.

- **It is a ratio with no size.** The same 0.65 holds over a wide range of strokes. It is lower where the water is
  fast, and it fails past some length that goes with the sand.
- **The move itself makes the place.** Behind each crest the water curls back in an eddy, and the longer the stroke
  the longer the eddy. At 0.65 the eddy reaches just to the next crest before the water turns. Nothing holds a number
  or a rule, and nobody tells the sand how far the water goes.
- **K goes up by halving, or near it.** When the stroke is cut enough, two small crests come up in every trough and as
  a rule one of them grows. Each place is then two. A smaller cut only slides the crests closer.
- **K comes down.** When the stroke grows, crests bend, break up and join their neighbours.
- **It is kept.** When the water is too slow to move sand the ripples stay as they were, and old ones in rock are read
  for the waves that made them.

**Where it is not the rule.**

- **It follows many strokes and not the last.** In one run a new crest was well up after 15 minutes, some 700 strokes.
  A lag is seen on a tidal flat too.
- **It keeps no place.** Nothing in the ripples holds which trough a thing in the water is in, and no next read is
  taken from there. So the first two clauses of what the write needs are not met, only the third.
- **It does not tell a still thing more finely.** With no stroke the ripples stay as wide as the last ones that moved
  the sand. K does not double.

## Two others, weaker

- **Beach cusps.** Some beaches have even bays and horns along the shore. One account has them about 1.63 times as far
  apart as the swash runs up the beach, with values from 1 to 3 or so found (Daly and others 2021, searched for these
  lines; what sets them is still disputed). The water that runs up is parted at a horn, goes into one bay or the other
  and runs out from there. So a place is kept for as long as one wave lasts, and home goes to the bay. But the step is
  up the beach and the places lie along it, and the next wave holds nothing of the one before.
- **Columns of basalt.** The cracks go down in steps, each leaving a band on the column's side, and the bands are in
  proportion to the column's width (Goehring and Morris 2008, its abstract). But both are set by how fast the rock
  cooled, the step is down and the places are across, and no place is kept. It is left out.

## What the ripples teach the rule

Ripples follow the moves on the mean over many strokes. So let the width follow home's steps on the mean over T reads:
its square goes 1/T of the way to the last step's square. What is kept is no more than before, home and one width. T =
1 is R1854. The loss over the move's mean square M:

| How the thing moves | T = 1 | T = 10 | T = 30 |
| --- | --- | --- | --- |
| by a bell | 0.101 | 0.100 | 0.100 |
| rests 90 reads in 100 | 0.112 | 0.110 | 0.110 |
| 3 moves in 100 twenty times larger | 0.122 | 0.105 | 0.103 |
| + + − and three rests, over and over | 0.166 | 0.102 | 0.104 |
| to and fro by the same | 0.069 | 0.269 | 0.311 |

- **The band comes back.** The second check of R1854 found that a twelfth to a ninth of M is not exact for it, since
  after a short step the places narrow and the thing is spread over two. When the width hardly changes from one read
  to the next, a thing spread evenly over its place stays so whatever its moves are (exact), and that is what the band
  asks. All the laws run came inside it but one.
- **The one is to and fro.** The width there comes to twice the move and stays, and the loss is 4/12 of M. A strict
  pattern can lock with the width.
- **It misses less for a thing that mostly rests,** 1.11 M and not 1.28 M just before the next read.
- **It costs speed.** A thing that holds still is told by 1 bit a read at T = 1, 0.056 at T = 10 and 0.018 at T = 30.
  So the last step is best for a thing that holds still and the mean of many for one that moves. No one T is best for
  both.

Where the moves themselves make the width, as strokes make ripples, the loss is f²/12 of M on the mean for every
stream alike, to and fro as well: 0.035 at f = 0.65. That is exact, since the width's square is then f² times a mean
of the moves' squares. But then the thing gives the size, and by acting, not by being read.

A width that follows a running mean of the steps is known in signal coding, I believe (backward adaptation; Jayant and
Noll's book of 1984 was named by a search and not opened). There is no new number (R1698), and the streams were made
for this and are no evidence about the world.

## Tried harder before it was ruled

Eight more laws, picked to break the band, were run in `runs/ripples/more.py` (four seconds). With the width a mean
over 3 to 100 reads the loss came out from 0.099 to 0.112 of M, so past the ninth, 0.111, by a hundredth of it at the
most. The largest were for a thing that rests 99 reads in 100, more reads in a row than the mean is over. The band
asks that the width hardly change, and over so long a rest it does. The same laws put R1854's own range right: by the
last step the loss goes to 0.145 for moves all of one size after rests of 99 in 100, where 0.128 had been the largest
found. (Put right the same day: that was rounding. With nothing rounded but K it is 0.109, `runs/one-rule/rests.py`.)

## What this means

Nothing here goes against R1855. The ripples have the third clause by itself, with 0.65 where the rule has 1. The
keeping of a place is found by itself, in the layer of rock and, by shares, in the grain of dust (R1846, R1849).
Nothing was found that has them together for a thing that moves. The ripples' law is their own, paint, and no support
for the stage (R1695).

One wording of R1855 was too narrow, and is corrected (Tom: "Record and correct"). It had the ripples a part of the
water's *last* stroke. The run read here took some 700 strokes to raise a new crest, and Dingler and Clifton saw a
lag. So it is the strokes of some while.

## Ruled, 25 December 2026 (R1856; Tom: "Record and correct")

> The places can be as wide as home's steps on the mean over many reads, and not as the last one. No more is kept,
> home and one width. Where no move is told by the ones before, the loss is then between a twelfth and a ninth of what
> the move takes, and a thing that mostly rests is missed by less. A thing that holds still is told more slowly, and a
> strict to and fro is told badly. So the last step suits a thing that holds still, and the mean of many one that
> moves. That is computed. Ripples in sand follow the water's strokes so, over many and not the last, though the
> strokes are not home's.

Whether one rule can suit both was worked out next, in `plans/one-rule.md`.

## Sources

- Nienhuis, J. H., Perron, J. T., Kao, J. C. T. and Myrow, P. M. (2014). Wavelength selection and symmetry breaking in
  orbital wave ripples. *Journal of Geophysical Research: Earth Surface* 119, 2239–2257.
  https://dspace.mit.edu/handle/1721.1/97905 (read in part).
- Dingler, J. R. and Clifton, H. E. (1984), the lag on a tidal flat:
  https://www.usgs.gov/publications/tidal-cycle-changes-oscillation-ripples-inner-part-estuarine-sand-flat (abstract).
- MIT News, 27 September 2018, on Perron and others in *Geology*:
  https://news.mit.edu/2018/beach-sand-ripples-ancient-weather-0928 (read).
- Daly, C. and others (2021). Morphodynamic modelling of beach cusp formation. *Geomorphology* 389, 107798.
  https://hal.univ-brest.fr/hal-03342411v1/document (searched for the ratio and the flow).
- Beach cusps, Wikipedia: https://en.wikipedia.org/wiki/Beach_cusp (read; how the water runs).
- Goehring, L. and Morris, S. W. (2008), columns in basalt:
  https://www.physics.utoronto.ca/~nonlin/preprints/GM_JGR08.pdf (abstract, and searched).
