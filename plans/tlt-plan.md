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

### What came out

`runs/tlt/one.txt`, three seeds of 200 shots.

1. **Held.** The end of a slip agrees with the exact form to 7·10⁻¹⁶ of it.
2. **Held.** The tick is off by about 0.025 R in the middle and 0.10 at most; half as long, by 0.50, 0.495 and 0.50 as much.
3. **Held.** Pieces of one length are off by 0.26 to 0.27 as much when half as long.
4. **Killed.** 157, 171 and 159 shots of 200. A piece cut by how far q turns is long where q is nearly straight up the slope, and there q can stop and swing
   round within it.

Found afterwards, so no prediction: cutting uphill pieces shorter was not enough either (160, 178 and 166 of 200). What does it is to cut each piece by the miss it would make, ε of R,
and to place its end by four looks at the law (Runge and Kutta). At ε = 10⁻⁵ all 200 of 200 are nearer than the tick with fewer steps, on each seed: 1.5·10⁻⁶ R off in the middle and about 28 pieces,
against 384 ticks.

## Run 2. The engine

If run 1 holds: the pieces in `simulateEvents`, the pull in `holdOf` (a ball held against others or a cushion by the slope), a shot that ends when every
ball is still.

Predictions.
5. A level table is bit for bit as it was.
6. Against the tick made finer, 1, 2, 4, 8 times: shots of one ball struck at another on a slope come nearer the events' end as the tick is finer, in the middle.
7. A heap of balls let onto a slope comes to rest against the low cushion: none frozen, none through a cushion, none sunk into another by more than 2·10⁻⁵.
8. The scale test holds bit for bit.

### What came out

`runs/tlt/table.mjs`, `table.txt`. The engine cuts its pieces at ε = 10⁻⁶ (`RATIO.bend`).

5. **Held.** 265 shots of 265 bit for bit: the 15 reference shots, 150 on scattered balls and 100 breaks.
6. **Held.** The tick from the events, in the middle of 40 shots, by three seeds: 1.0 to 1.3·10⁻² R; with a tick 2, 4 and 8 times as fine about 6.8, 3.0 and 1.6·10⁻³. It halves as the tick does, toward the events.
7. **Held**, once four faults it showed had been mended: 80 heaps of 80, all on seeds first used after the last change (31 to 38, and 41 to 48, which `table.txt` keeps). None frozen, none given to the tick, none past a cushion,
   none in another by more than 10⁻¹⁴ of a width.
8. **Held.** 15 of 15 bit for bit, on a slope.

What the heaps showed first:
- The pushes in a heap were found from nothing at every piece. On a slope they begin from the piece before's.
- After a meeting taken together the grips could leave a pair closing by a hair, and it met again at the same moment without end. The pushes are now taken once more, without grips.
- A ball gripped at three places was turned past its stop and back, piece after piece. A grip whose slip has turned round is now halved.
- A leaning ball crept on at about 10⁻³ R a second. That is no motion of the balls: a grip is sized to end its slip within a piece, so when slow it drags where it should hold.
  A heap no ball of which has gone 0.02 R in about a second is now at rest. This is a rule put in, and the resting place is uncertain by about that much.

*Later the same day:* a fifth fault, which these 80 heaps had not met, was found with posts on the slope and mended (FXB, `plans/fxb-plan.md`); 80 further heaps without posts,
on fresh seeds, come to rest (`heaps-again.txt`).

*And again:* a ball going straight down a slope too steep for the drag had its shot ended in the first frame, since it has no stop to come; mended in FHP (`plans/fhp-plan.md`), which also made heaps about three times as fast
and found that the times given here, taken in Node's `vm`, are two to three times what a page takes.

Limits. A big heap is slow: of the 80 heaps on seeds 31 to 48 the middle one took about a second, one 15 and one 37. The balls'
places in heaps were not set beside another engine; only the two-ball shots were, and those against the tick. The easing and the rest are used on a slope only.
