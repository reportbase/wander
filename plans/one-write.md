# One write for a thing that moves and one that holds still

*25 December 2026 (Claude; Tom: "yes, look for the rule"). Exact mathematics and paths made for it, so no predictions
were written. No measured data and no evidence about the world. Ruled the same day (R1866). `runs/one-write/check.py`, two
seconds.*

**The answer.** Yes, with a beat, and never without one. The rule is the first page's third clause with "the step home
has just taken" read as "how far home has gone since the last beat". It is no better a write. What it shows is that a
beat is for rests alone.

## Why not without a beat

If only the order of the places come to is used, a path and the same path with rests put in leave the same record. So
nothing in the record can say that the thing rested, and a thing that has stopped for good is told no better than when
it stopped. Something has to go on while the thing does not: a beat, or home going by itself, which is a beat by
another name.

## The rule

A read at a beat, or as soon as the thing is a place from home. At a beat home goes to the middle of the kept place,
w/2. At a leaving it goes w. The next places are as wide as the farthest home has been, since the last beat, from
where it stood at that beat. With no leaving that is w/2, so the places halve. The first leaving in a beat leaves them
alone, the next ones along the same way double them.

## The bound, by hand

Let D be the most the thing covers in one beat, a how far off it is just after a beat, and W the places' width then.
In a beat with leavings home stands, at the last of them, where the thing is, so the width is at most D + a. At the
next beat home goes half a place on, so the new a is at most (D + a)/2 and the new W at most 3(D + a)/2. In a beat
with none both the most a can be and W are halves of the old W. So in the long run a is at most the larger of (D +
a)/2 and 3(D + a)/4, which gives a ≤ 3D, and W ≤ 6D. The widest found in 1,500 paths chosen to be hard was 2.14 D.

## Computed

Home's mean square off between reads, and the loss, both over M, the mean square move in a beat:

| The path | This rule: off, loss | Reads a beat | First page by the half, a read a beat: off, loss | The same worked to as many reads: off |
| --- | --- | --- | --- | --- |
| evenly | 0.168, 0.100 | 1.70 | 0.346, 0.022 | 0.119 |
| by chance, a bell | 0.267, 0.154 | 2.09 | 0.523, 0.022 | 0.251 |
| rests nine beats in ten | 0.314, 0.196 | 2.23 | 0.576, 0.023 | 0.259 |
| keeps its way a while | 0.187, 0.102 | 1.70 | 0.350, 0.022 | not worked |
| to and fro each beat | 0.081, 0.053 | 2.00 | 0.348, 0.020 | not worked |

The last column goes as one over the reads for a path by chance and one over their square for an even one, by hand.

## Not claimed

That it is the better write, or that the first page should change. That anything in the world does it. A jump inside a
beat was not run: the places are all there, and home goes to the middle of the one it is in. Answers that lean, the
ring and a whole K were not worked.

## Ruled, 25 December 2026 (R1866)

Tom, asked whether to record this wording: "yes".

> A beat is for rests alone. While a thing goes on without a jump, the order of the places it comes to is enough; with
> no beat, a rest leaves nothing in the record. The beats need not be even, nor their length known.
