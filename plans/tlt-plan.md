# TLT: a sloping table by events

*29 December 2026, Tom: "yes, start on the sloping table". Engine work. Not a test of the read–write hypothesis, and no evidence for it.*

By events the pool engine places every hit at its moment (EVT), but not on a slope: there the shot is stepped, 60 frames of several ticks a second.
The reason given was that a path on a slope is no parabola.

## What the cloth does on a slope

Let a be the pull along the table, G times the slope. A sliding ball's slip u and a rolling ball's going v obey one law,

  q′ = A − K q/|q|,

with A = a and K = 3.5·MU_S for the slip, A = (5/7)a and K = MU for the going. It is the skier's problem, classical: a steady pull and a drag
of one size against the motion. Three things follow, and none needs an angle.

1. K|q| + A·q falls at the steady rate K² − |A|². So where the drag is the larger, q is gone at exactly
   T = (K|q₀| + A·q₀)/(K² − |A|²). Where it is not, it need never be gone. A slip ends, and a ball stops, at a known moment.
2. Let τ be how far q lies across A over how far along it, taken with |q|: τ = q⊥/(|q| + q∥). (It is the slope of half the turn between them.)
   With κ = K/|A|, |q| = C·τ^(κ−1)·(1 + τ²), and the time is a sum of two powers of τ.
3. So is the place, of four. The path has an exact form, but in powers of τ, and where two paths touch is no polynomial's root.

So between events the engine must still go by pieces. What it need not do is step: the moments a slip ends and a ball stops are had from (1), and the
pieces only have to follow the bend.

## Run 1. One ball

`runs/tlt/one.mjs`. A ball struck on a slope, sliding, then rolling, against the exact form (2, 3) worked to 10⁻¹² or better.

Three ways: the engine's tick; pieces of steady pull, each with the pull that carries q rightly to the piece's end; the same with pieces cut so that q turns by
no more than a share δ in one.

Predictions.
1. (1) holds of the exact form to rounding. Killed if it misses by more than 10⁻⁹ of T.
2. The tick is off by a share of a radius that halves with the tick: first order. Killed if halving it leaves less than 0.4 or more than 0.6 of the miss,
   in the middle of 200 shots.
3. The pieces are off by a quarter as much when half as long: second order. Killed outside 0.2 to 0.3.
4. With δ = 0.05 the pieces are nearer the exact path than the tick is, with fewer steps. Killed if not in 95 of 100 shots.

## Run 2. The engine

If run 1 holds: the pieces in `simulateEvents`, the pull in `holdOf` (a ball held against others or a cushion by the slope), a shot that ends when every
ball is still.

Predictions.
5. A level table is bit for bit as it was.
6. Against the tick made finer, 1, 2, 4, 8 times: shots of one ball struck at another on a slope come nearer the events' end as the tick is finer, in the middle.
7. A heap of balls let onto a slope comes to rest against the low cushion: none frozen, none through a cushion, none sunk into another by more than 2·10⁻⁵.
8. The scale test holds bit for bit.
