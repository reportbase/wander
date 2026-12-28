# How many boxes, and the thumb's value

*Plan, 28 December 2026 (Tom: "the box widths are the same, their height is what changes"; "the first box then has no
height"; "it is where the thumb is assigned a value. that's where the relation space connects to the physics. but from
the read side, its still 1, from the write side, it's the value assigned."; "so how many boxes is optimal. it must then
depend on the value assigned to the thumb."; asked whether to write a plan with predictions: "yes, write the plan").
Written, committed and merged before the run.*

**What it checks.** Tom's proposal, not ruled: the read is the Cauchy, and the write lays boxes on it, all as wide as
the first, which is centred at home, each as tall as the Cauchy at its middle. The first box is where the thumb is given
a value: to the read it is 1, to the write a length A. The check is how many boxes there should be, and whether that
count depends on A. Widths here are in thumbs, the read's; δ is the smallest length the write can notice, physics' and
put in (R1803), so a box can be no narrower than δ/A thumbs.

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

From the write's side the width is held at δ/A. Then the gap inside cannot go under δ/(2πA), and what lies past the last
box falls to that floor at L = 4A/δ, that is at N = 8 (A/δ)², the 8 being (2√2)². Past that count a box more buys less
than the floor: this is the count meant (a choice of what "enough" means: the tail no more than the floor). The count
depends on A only as A/δ, two lengths of the write's against each other; that is by construction and is not a
prediction.

**Set-up** (`runs/box-count/check.py`). Floats; each box's gap exact through the arctangent, the curve crossing the flat
top once in each box but the first, at its middle. The floor is the gap inside every box out to 10⁴ thumbs. The best
width by a grid of 2,001 widths from 10⁻³ to 10 and a golden-section search about the least.

**Predictions.**

- P1. The gap inside every box, over w, is within 2% of 1/(2π) at w = 0.1, 0.05 and 0.02, closer at each (the 2% a
  choice; the leading term is exact as w goes to 0).

- P2. For N = 41, 81, 161, 321 and 641 boxes, w*√N within 3% of 2√2 = 2.828 and E*√N within 3% of 2√2/π = 0.900 (the
  3% a choice; what is left over falls as 1/L², about 1% at N = 41).

- P3. For A/δ = 2, 4, 8, 16 and 32, with boxes δ/A wide, the first odd N whose tail is no more than the floor is within
  5% of 8 (A/δ)²: 32, 128, 512, 2,048 and 8,192 (the 5% a choice).

**Kills.** P1 false: the gap inside is not w/(2π), and the 8 goes with it. P2 false: the two gaps do not trade as said,
and the best width is not 2√2/√N. P3 false: the count is not 8 (A/δ)².

**What it would and would not say.** If all hold: from the read's side no count of equal boxes is best, the gap only
falling as 1/√N; a count comes with the thumb's value, as 8 (A/δ)², under this counting of gaps and this meaning of
enough. Never that the count is the thing's, nor relation space's (R1870), nor that a read lays boxes (the proposal is
the write's, and not ruled), nor that this finds a tick (R1877). Not yet how it stands to the K places of equal weight
the paper now has, whose count is set by the fisheye next to home (R1870). No R number is taken; a wording goes to Tom.
