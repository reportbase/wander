# K held under a most: what the write loses

*25 December 2026 (Claude; Tom, asked "Should I work out what the write loses when K has a most?": "yes"). Exact
mathematics and streams made for it. No measured data and no evidence about the world.*

**The answer.** A floor. The loss stops at the quantization loss of the most K, w²/12 with w = π/K. It is hardly felt
while the thing's moves are four narrowest places or more, and is most of the loss once they are one place or less.
The floor comes of home going to the middle of a kept place, so a home that steps less goes under it, at a price.

## Worked by hand

**A most is a narrowest place.** The read's places are alike right round, so K under a most J means places of π/J at
the least, with none missing.

**At rest.** Home is an edge. The thing is in the place next to home on one side, home goes to that place's middle,
w/2 off, and the thing is again in a place next to home. From then on home goes between two points w/2 apart with the
thing between them, or stands to one side of it by less than w/2 and turns. All the kept places have edges on one
lattice of step w/2, so together they never leave less than w/2.

**The bound.** Let p be a read's width, no more than the larger of w and half the last step D. So p² is at most D²/4 +
w². The step is from one place's middle to the next, so D is at most the move and half of each of the two widths. By
the root mean square, with r for the moves and W for the widths, W² ≤ (r + W)²/4 + w², which gives W ≤ (r + 2√(r² +
3w²))/3. At w = 0 this is W ≤ r, the bound with no most, and at r = 0 it is 1.155 w, where the truth is w.

## Computed

The loss over M, by the half, with 0.022 and 0.023 where there is no most:

| r, in narrowest places | bell's moves | rests nine in ten |
| --- | --- | --- |
| 1/2 | 0.333 | 0.342 |
| 1 | 0.086 | 0.099 |
| 2 | 0.032 | 0.041 |
| 4 | 0.0231 | 0.0270 |
| 8 | 0.0219 | 0.0238 |
| 16 | 0.0218 | 0.0231 |

With no most the width's root mean square is about 0.51 r, a K of about 6/r. Four narrowest places to r is a most of
about 12.6/r. Hence "about twice".

The worst width found over 400 goes with many laws of move was 0.87 of the bound.

Home's miss after a read, over M, with every place w wide, for r from a thousandth to a tenth of a place:

| Way | bell's moves | rests nine in ten |
| --- | --- | --- |
| to the kept place's middle | w²/12 over M, without end | the same |
| a step of r | 0.59 | 1.6 to 1.8 |
| a step that grows by 1.33 or shrinks to 0.7 | 1.08 | 3.2 to 3.8 |

The first column is the square of the paper's own 1.26 σ and 1.44 σ before a read, less the move between.

## Not claimed

That anything has a most to its K, or goes from one way to the other. That the way with the growing step is the best
under a most: it is the one the paper had. Uneven places, narrow by home and wide far off, were not worked, since the
first page's read has its places alike. The moves are taken small beside the whole round. Whether the floor was stated
before was not looked up; for a fixed step it is the classical loss of an even place. No new number (R1698).
