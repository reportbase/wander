# How many boxes, and the thumb's value

*Plan, 28 December 2026 (Tom: "the box widths are the same, their height is what changes"; "the first box then has no
height"; "it is where the thumb is assigned a value. that's where the relation space connects to the physics. but from
the read side, its still 1, from the write side, it's the value assigned."; "so how many boxes is optimal. it must then
depend on the value assigned to the thumb."; asked whether to write a plan with predictions: "yes, write the plan").
Written, committed and merged before the run.*

*Amended before the run, the same day (Tom: "I don't think the thumb has any thing to do with k. the relation space is
connected to physical space when a value from the physical space is assigned to the thumb. k is the resolution, that is
a different setting, also assigned from physical space. k has different properties at different sizes, these must be
considered before the resolution is determined. k is never chosen, just more or less resolution is the dial."; "yes,
amend then run"). The first version tied the count to the thumb's value, as 8 (A/δ)². That was wrong: A entered only as
δ/A, the box width in thumbs, and that width is the resolution, a setting of its own. With the resolution set, A drops
out. So there are two settings, both given from physical space and not tied to each other: the thumb's value, 1 to the
read and a length to the write, and the resolution, w, turned finer or coarser and never chosen. P3 is now said of w,
its numbers unchanged, and a table across resolutions is added, reported and not predicted.*

**What it checks.** Tom's proposal, not ruled: the read is the Cauchy, and the write lays boxes on it, all as wide as
the first, which is centred at home, each as tall as the Cauchy at its middle. The first box is where the thumb is given
a value: to the read it is 1, to the write a length. The width w of the boxes, in thumbs, is the resolution, a second
setting from physical space that has nothing to do with the thumb's value. The check is how the gaps the boxes leave go
with the resolution, and how many boxes a resolution needs before more stop helping.

Kind: a measure on made-up boxes, with an identity; never evidence about the world (R1698). The pieces are classical
(the midpoint rule, and its error as the curve's total variation); what would be the paper's is the reading.

**Worked out before the run.** The Cauchy's weight is f(t) = 1/(π(1 + t²)) on the ratio t, from home to t arctan(t)/π.
Two gaps are left, counted as plain shares of the weight and added (a choice: another way of counting changes the
numbers below):

- *Inside the boxes.* In a box of width w the flat top misses the curve by about |f′| w²/4, the curve being nearly
  straight across a narrow box. Added over every box this is (w/4) ∫|f′| dt, and ∫|f′| dt = 2 f(0) = 2/π, the curve
  rising to home and falling after. So the gap inside is w/(2π) for narrow boxes, at any count, and no count of boxes
  of width w goes under it.
- *Past the last box.* With N = 2n + 1 boxes the reach is L = Nw/2 thumbs each side, and what lies past it is 1 −
  (2/π) arctan L, about 2/(πL) = 4/(πNw).

With N given, the sum w/(2π) + 4/(πNw) is least at w² = 8/N: w* = 2√2/√N, and there the two gaps are equal and their sum
E* = w*/π = 2√2/(π√N). So from the read's side, in thumbs, more boxes always leave less, by 1/√N, and no count is best.

With the resolution set, w is held. Then the gap inside cannot go under w/(2π), and what lies past the last box falls to
that floor at L = 4/w, that is at N = 8/w², the 8 being (2√2)². Past that count a box more buys less than the floor:
this is the count meant (a choice of what "enough" means: the tail no more than the floor). It follows from the
resolution and is no second setting.

**Set-up** (`runs/box-count/check.py`). Floats; each box's gap exact through the arctangent, the curve crossing the flat
top once in each box but the first, at its middle. The floor is the gap inside every box out to 10⁴ thumbs. The best
width by a grid of 2,001 widths from 10⁻³ to 10 and a golden-section search about the least.

**Predictions.**

- P1. The gap inside every box, over w, is within 2% of 1/(2π) at w = 0.1, 0.05 and 0.02, closer at each (the 2% a
  choice; the leading term is exact as w goes to 0).

- P2. For N = 41, 81, 161, 321 and 641 boxes, w*√N within 3% of 2√2 = 2.828 and E*√N within 3% of 2√2/π = 0.900 (the
  3% a choice; what is left over falls as 1/L², about 1% at N = 41).

- P3. At resolutions w = 1/2, 1/4, 1/8, 1/16 and 1/32, the first odd N whose tail is no more than the floor is within 5%
  of 8/w²: 32, 128, 512, 2,048 and 8,192 (the 5% a choice).

- Reported, not predicted: across w = 2, 1, 1/2, 1/4, 1/10 and 1/20, the floor against w/(2π), the count found against
  8/w², the reach, and the gap left there, so that how the boxes behave coarse and fine is in view before any resolution
  is set.

**Kills.** P1 false: the gap inside is not w/(2π), and the 8 goes with it. P2 false: the two gaps do not trade as said,
and the best width is not 2√2/√N. P3 false: the count a resolution needs is not 8/w².

**What it would and would not say.** If all hold: no count of equal boxes is best, the gap only falling as 1/√N; a
resolution w sets the gap that stays, w/(2π), and the count past which more boxes stop helping, 8/w², under this
counting of gaps and this meaning of enough. The thumb's value enters none of it. Never that the resolution is chosen,
nor that the count is the thing's or relation space's (R1870), nor that a read lays boxes (the proposal is the write's,
and not ruled), nor that this finds a tick (R1877). Not yet how it stands to the K places of equal weight the paper now
has, whose count is set by the fisheye next to home (R1870). No R number is taken; a wording goes to Tom.
## Results

*Run 28 December 2026 (Tom: "yes, amend then run"), after the amended plan was merged; `runs/box-count/check.txt`, under
two seconds.*

| | Found |
| --- | --- |
| P1, gap inside over w against 1/(2π) | off by 0.042%, 0.010%, 0.002% at w = 0.1, 0.05, 0.02 |
| P2, w*√N against 2√2; E*√N against 2√2/π, N = 41 to 641 | 0.20% down to 0.00%; 1.24% down to 0.08%, from below |
| P3, count at resolution w against 8/w², w = 1/2 to 1/32 | 33, 129, 513, 2,049, 8,193: 8/w² and one more at each |

**Held:** P1, P2, P3. The one more in P3 is the box at home: the counts are odd and 8/w² is even, so the first odd count
past it is 8/w² + 1 at every resolution tried. That it is always so is not shown.

**Coarse to fine** (reported, not predicted):

| w | gap inside, all boxes | w/(2π) | count | 8/w² | reach (thumbs) | gap left |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 0.282 | 0.318 | 3 | 2 | 3.0 | 0.456 |
| 1 | 0.150 | 0.159 | 9 | 8 | 4.5 | 0.282 |
| 1/2 | 0.0787 | 0.0796 | 33 | 32 | 8.3 | 0.154 |
| 1/4 | 0.0397 | 0.0398 | 129 | 128 | 16 | 0.0790 |
| 1/10 | 0.0159 | 0.0159 | 801 | 800 | 40 | 0.0318 |
| 1/20 | 0.00796 | 0.00796 | 3,201 | 3,200 | 80 | 0.0159 |

Coarse, the boxes leave less inside than w/(2π) (11% less at w = 2), since the curve is not straight across a wide box;
from w = 1/2 the rule holds to about a percent. At every resolution the gap left at the count is about twice the gap
inside, w/π, and the reach about 4/w thumbs. So a resolution twice as fine halves the gap left and takes four times the
boxes. The thumb's value enters nothing. What it says and does not say is as above; no R number is taken.
