# VPT: ten thousand balls, and a view of part of the table

31 Dec 2026. Tom, after PRW (`plans/prw-plan.md`), where the balls went on from the kept place and the play died: "the change is
that discreet things are embedded in continuous things.  it could be something like an endless pool table, but you can only
see one board at a time."; "let's say we just have a large pool table, with say 10000 balls. but you can only see a part of
the large pool table. at at time." Written before any table of this kind was made.

**The setup.** One table, 10,000 equal balls of width 1 covering a fifth of it (198 across), cushions round it, nothing lost,
mean square speed 1. It runs on in full, and nothing about a view touches it. A view is a square w across. One look at it
gives every ball in it: where it is and which way and how fast it goes. From that look alone the view is run on by the same
laws, as if nothing lay outside. A ball seen in the view later is *told* if that run has it within half a ball's width of where
it is. The look is exact, or keeps one of K places: K across the view each way for where a ball is, K from −3 to 3 for each part
of its velocity, the middle standing for the place.

**How long the view is its own**: the time until half of the balls seen in it are told.

A made table, its laws ours. It shows what follows from them and is no evidence about the world.

## Predictions
- **V1.** With an exact look, what is outside comes in from the edges at a steady pace, so the time goes up in proportion to w:
  each doubling of w (10, 20, 40, 80) multiplies it by between 1.7 and 2.3.
- **V2.** With K places the time goes up by a steady amount at each doubling of K, while it is well short of the exact look's
  (under 0.7 of it): the steps at w = 80 lie within 35% of their mean.
- **V3.** Then it stops: past some K a finer look tells nothing more, the time staying within 5% of the exact look's. So a finite K is
  as good as a look with no places, for a view of finite width.
- **V4.** The K at which the time first comes to 0.9 of the exact look's goes up as a power of 2 with w: its doublings rise by about twice as
  much from 40 to 80 as from 20 to 40 (between 1.4 and 2.8 times). An endless view would have no such K.

V3 failing kills the reading: that a discrete look at part of a continuous play loses nothing it could have had. V1 or V4 failing
kills only the rule for how it goes with width.

Known before: a finite speed for what comes in from outside, and the logarithm of the fineness for how long a stretch can be
followed, are each classical in kind (weather's limits, Lorenz 1969). Not searched for together.

## Results (31 Dec 2026)

`runs/vpt/view.cpp`, `read.py`, `out.txt`: 24 tables, 40, 20, 8 and 4 views of each by width. One change on the way: a first try stuck
where a place was wide enough to put two balls in one spot, so places wider than half a ball were left out. A ball meets another
0.91 times in a unit of time.

| View, across | Its own for, exact look | Doublings of K to 0.9 of that | to within 5%, for good |
| ---: | ---: | ---: | ---: |
| 10 | 2.41 ± 0.01 | 7.0 | 8 |
| 20 | 3.70 ± 0.02 | 10.7 | 12 |
| 40 | 5.66 ± 0.03 | 16.0 | 18 |
| 80 | 8.89 ± 0.05 | 23.9 | 27 |

- **V1 missed.** A view twice as wide is its own only 1.53, 1.53 and 1.57 times as long, not twice. The pace is not steady: what is outside
  comes in faster the longer it has been coming, 0.6, 0.8, 1.0 and 1.3 a unit of time on the mean. The likely reason, not tested, is that a
  chain of contacts has time to find its way through the fastest balls; if so the pace has a limit and the ratio goes to 2 for wider
  views. This table is too small to say.
- **V2 held.** Each doubling of K adds about 0.40 of a unit of time at w = 80, the steps falling slowly, none over 14% from their mean.
- **V3 held.** At every width a K was reached past which a finer look tells no more, to 5%.
- **V4 held, near its edge.** The doublings needed rise by 5.3 from 20 to 40 and by 7.9 from 40 to 80, 1.50 times as much.

**What it says.** Two things end what a view can tell: what comes in from outside, and the places being too wide. The first is set by the
view's width and the second by K, and each doubling of K buys only a fixed amount of time. So a view of finite width has a finite K
that is as good, to any set error, as a look with no places at all; a wider view needs more, and one without end would have none.
The play is the same throughout: it runs on without a break, and the places are only the look's. In PRW the play went on from
the places and lost its stretch. Here K and velocity's range (3 each way) are ours, and the error is put in, so no K is picked out by the table alone.

## Run 2: the look laid as the toolbar

31 Dec 2026. Tom: "do you use cauchy" (run 1 did not: its places were of one width and stopped at the view's edges); then, offered the
same table with a Cauchy look: "see the games toolbar for how to do it." Written before the run.

**The look.** As the toolbar (`draw.html` and `games.html`, `makeRing`; `fisheye-dial.html`; the note's F3, F4): K places share a half turn, place k
at x = P·tan(kπ/K) from the focus, P = b/tan(π/K), so that the places next to the focus are b apart; across and down alike. P is the thumb. A ball is
kept at its place's middle; one past the last place's inner edge is kept at that edge. Velocity as in run 1, the same for every look.
Three looks of one K, run on by the same laws:
- **cut**: run 1's flat view, w across, nothing outside;
- **ruler**: K places of one width over the whole table;
- **toolbar**: P = w/π, so its places at the focus are as fine as the cut view's; it takes in the whole table.

**Asked of the middle only**: of the balls in the square ten across about the focus, how long until half are not told. Balls kept
nearer than touching pass through each other until they are apart (run 1 left such places out). 12 tables, 3 focuses each, away from the cushions.

**Predictions.** w = 20 and 40; K = 2⁸ to 2²⁶.
- **C1.** With K = 2²⁰ at w = 20 the toolbar stays right about the middle at least 1.4 times as long as the cut view does with an exact look.
- **C2.** At no K is the toolbar's time under the cut view's by more than 5%.
- **C3.** It beats the ruler of the same K, at w = 20, by log₂(198/20) = 3.3 doublings' worth, 1.3 of a unit of time, within 35%, where both are over 2.
- **C4.** Where the cut view's time stops, the toolbar's goes on rising, by 0.3 to 0.5 for each doubling, to K = 2²⁶.
- **C5.** The thumb: at K = 2¹² and 2¹⁶, of thumbs P = ½, 1, 2, 4, 8, 16, 32 and 64, the best is neither the least nor the largest, and is the same at
  both K to within one step. On paper: a ball s away is kept to (π/K)(P + s²/P), and has about s units of time before it
  matters, in which the middle's own errors grow e^(1.7 s) times; so what is far costs little, and the best P is a few balls wide, set by the play and not by K.

C1 or C2 failing kills the claim that the toolbar's look does better for the same K. C5 failing kills the reading of the thumb.

### Run 2: what came (31 Dec 2026)

`runs/vpt/out2.txt`, 12 tables, 3 focuses each, about a minute. Time until half the middle's balls are not told, w = 20:

| K | cut view | toolbar | ruler |
| --- | --- | --- | --- |
| 2⁸ | 3.07 | 2.79 | 1.57 |
| 2¹² | 4.54 | 4.75 | 3.45 |
| 2¹⁶ | 5.33 | 6.34 | 5.30 |
| 2²⁰ | 5.45 | 8.17 | 7.14 |
| 2²⁶ | 5.45 | 10.80 | 9.87 |
| exact | 5.45 | | |

Errors are 0.04 to 0.16.

- **C1 held.** 8.17 against 5.45, 1.50 times.
- **C2 missed.** At K = 2⁸ the toolbar is 9% behind the cut view at w = 20 and 5% at w = 40. **So the claim as set down, that the toolbar's look does no worse at every K, is killed.** What the run shows
  is less: with few places the cut view is the better; at w = 20 the toolbar passes it at 2¹², and at w = 40 it draws level and passes it only from about 2²⁴.
- **C3 held**, low: 1.26, 1.30, 1.26 at 2¹⁰ to 2¹⁴, then 0.89 to 1.04, against 1.3 foretold and a band down to 0.85.
- **C4 held**: 0.43 for each doubling from 2¹⁸ to 2²⁶. One step before that, 2¹⁶ to 2¹⁸, is 0.50 ± 0.07, at the band's edge.
- **C5 held.** The best thumb is 4 balls wide at both K, 4.74 and 6.52; at half a ball 3.74 and 5.47, at 64 balls 3.43 and 5.21. It is broad: 2 to 16
  are within 10% of the best. Only the middle ten were asked about, and the best thumb may go with that; not tried.

What does it is having no edge: the ruler, over the whole table too, also outlasts the exact cut view, from 2¹⁸. The Cauchy's own part is the 0.9 to 1.3 over the ruler,
two to three doublings of K, that is, the same time with about a quarter to an eighth of the places. No other uneven way of laying the places was tried, so
nothing here says the Cauchy is the best of them. A fact of this table, made for it, and no evidence about the world.

**A fault put right.** In the first go four of the twelve tables ran out of memory part way: two balls sliding past each other in contact were struck again without end by rounding. An approach
slower than 10⁻¹² is now let by, and all twelve were run again; no time moved by more than 0.24, and no outcome changed.
