# FHP: heaps on a slope, faster

*29 December 2026, Tom: "Speed up the heaps". Engine work. Not a test of the read–write hypothesis, and no evidence for it.*

A big heap let onto a slope takes the pool engine half a minute at worst (TLT, FXB). In the slowest table of heaps the pushes are gone through some two million times, and each time builds small arrays and looks each ball up in a map.

## Run 1. The same arithmetic, laid out for speed

The same sums in the same order, held as plain numbers. Written before the change:

1. Every heap, break and shot is bit for bit what it was. Killed by one.
2. The slowest heap of TLT's table (seeds 61 to 76) takes a fifth of the time it did, or less.

(The times given in TLT and FXB were taken with the engine loaded in Node's `vm`, where each word such as `Math` is looked up afresh, which a page does not do. Loaded as a page loads it, it took between a third and a half of them: 5.8 s and not 26 at the worst.
From here the times are of the engine so loaded.)

## Run 2. Longer pieces while nothing changes

A held heap goes by pieces of 0.02 √(R/G), about a millisecond, whatever it is doing. In about half of them the pushes are exactly those of the piece before. A piece can be longer
by how little the pushes change: if a ball's pull changes at the rate j, a steady pull puts it out by j·h³/6 in a piece h long, so h is the longest that keeps that under `RATIO.bend` of a radius, the measure a free ball's pieces have. It is never shorter than
now, never twice the last, never past `RATIO.long`, 0.32 √(R/G), about a frame, and it does not run past a ball's stop or a slip's end. Anything met puts it back to the short one. On a slope only: a level table is left as it is.

Written before the change:

3. On a level table every shot and break is bit for bit what it was.
4. The places the balls come to rest in are no farther from those found with pieces a quarter as long as now, in the middle, than one and a half times what today's are.
5. Every heap comes to rest: TLT's 80, and 96 with posts, none frozen, none given to the tick, none in another by more than 2·10⁻⁵ of a width.
6. The slowest of TLT's 80 takes a fifth or less of what it did.
7. A slope scaled is the same bit for bit.

Trying it: made longer whatever the grips do, the pieces had a heap creep and not come to rest, since a grip that ends a slide is sized to its piece. So a piece is long only while no slide is about to end, and has no end of its own while the whole heap stands.
Two other things were found. Touching balls were met again and again at 10⁻⁸ of a unit a second, which is what the pushes are solved to: on a slope a closing under a thousandth of `PRESS` is now none.
And a ball going straight down a slope too steep for the drag, which has no stop to come, was taken for one with nothing to come, and its shot ended in the first frame: a fault of TLT's, merged the same day, mended here. The pushes also step 1.3 times as far as each asks
(over-relaxation, classical: Young 1954), to the same answer in fewer goes.

## Run 3. A heap's piece twice as long

On 20 heaps with pieces of 0.04 √(R/G) the slowest took a quarter of what it did and the balls came to rest within 0.003 R of the finer ones, in the middle. Written before running it on fresh heaps (seeds 211 to 218), on a slope only, in place of 4 if 4 fails:

8. The places of rest are within 0.01 R in the middle, and three in four within 0.05 R, of those by pieces of 0.005.
9. Predictions 3, 5, 6 and 7 hold with it.

### What came out

`runs/fhp/heaps.txt`. 80 heaps, one engine at a time on the machine:

| | middle | nine in ten under | slowest | all |
| --- | --- | --- | --- | --- |
| before | 0.38 s | 1.5 s | 2.7 s | 49 s |
| run 1 | 0.21 s | 0.78 s | 1.4 s | 25 s |
| run 2 | 0.14 s | 0.55 s | 1.4 s | 18 s |

1. Killed: 58 heaps of 60. In two a step's length was asked after the hold had ended a ball's slip, not before; asked before, 40 of 40 on the same seeds. On a level table it is asked before, as it was; on a slope after, which goes by how the ball then is.
2. Killed: about half the time, not a fifth.
3. Held: 265 of 265, and the scale test.
4. Held: 0.0019 R in the middle against 0.0020 for the engine before, 388 balls; three in four within 0.019 for both.
5. Held: 80 heaps of TLT's seeds and 96 with posts, all at rest, deepest 8·10⁻¹⁵ of a width.
6. Killed: the slowest takes half of what it did, and all of them together 0.37.
7. Held: 15 of 15, and 200 putts of 200 on slopes.
8. Held (0.0045 R, and 0.029 for three in four), and not taken up, since 4 held: the pieces stay as short as they were. They would save another third.

What is left is spread evenly: no one part of the work is a quarter of it. Solving less finely saved nothing.
