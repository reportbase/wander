# RTM: the two routes on a moving stream

*Plan, predictions and kills written 24 December 2026, before the run's script (Claude; Tom: "what's next", then "plan
the two routes"). The code was checked free first (no `plans/rtm-plan.md`, no `runs/rtm/`, no RTM in SPN or
`docs/files.md`). Nothing above the "Runs" line is edited after a run.*

## The question

A write is a synthesis of log₂ K reads, made by the paint moved (the handover) or the pivot moved (parallax), one write
bit for bit for a value held still (R1664, R1665, BYS run 1). MBY built a byte against a moving stream by the moved
paint: its slots fixed on the stage's grid, its bits an address. On a moving stream the two routes need not agree. The
moved pivot keeps no fixed slot: each write moves the pivot to the middle of the slot kept, and what is had is a record
of moves (R1708). So: against the same movement, with the same reads, does the moved pivot build as deep as the moved
paint, and do its misses come the same way?

## The two cycles

Both are MBY's cycle, the same reads and the same depth rule (a credit up by J(2ⁿ)/(1 − J(2ⁿ)) after a hold and down by
1 after a miss; a bit added after a hold when rint(d) > n; the finest dropped after every miss). Each act both read the
stream one bit finer about the kept slot's middle, which tells exactly whether it is still in the kept slot; adding a
bit is one read at K = 2 inside the kept slot. They differ only in where the slots lie.

- **P, the paint moved.** Slots on the stage's fixed grid, the kept slot an address b of n bits. A bit added keeps the
  half the stream is in; a bit dropped keeps the parent, b // 2. (MBY run 1's cycle.)
- **V, the pivot moved.** The kept slot is centred on a pivot p. A bit added keeps the half the stream is in and moves
  the pivot to its middle, p ± 2⁻ⁿ/4; a bit dropped doubles the slot about the same pivot. The pivot is the record of
  moves, a sum of ± quarter-widths.

So V's slots start on the grid and leave it at the first drop.

## Worked first

**The settled rate is the same.** Between a write and a miss each cycle's slot stands still, and a stream held in a
fixed slot of width w leaves it at the settled first-passage rate (π²/2)(σ/w)² whichever way the slot was laid. So
both have MBY's law, K = (6σ²)^(−1/4), n* = −¼ log₂ 6 − ½ log₂ σ, and the band [n* − 0.5, n* + 0.25] (MBY Y1).

**Where they differ is just after a miss.** P, having missed at width w, keeps the parent: the stream has crossed one
of the kept slot's two edges, and one of them is inside the parent and one is the parent's own edge. Crossing the inner
edge (half the time, by symmetry) leaves the stream in the parent's middle; crossing the outer one leaves it just outside
the parent too, a second miss next act, and so on up, the flapping at a coarse edge that killed MBY's Y4. V, having
missed, doubles the slot about the pivot, so the stream is always inside, half way from the middle to the edge. V
never misses twice running from one crossing; P does half the time.

## Measured

`runs/rtm/rtm.py`: MBY's six drifts and five seeds, both cycles on the same streams (the same steps for P and V),
sixty runs side by side; 4,000,000 acts, the last 2,000,000 settled (MBY's settling, worked there). Kept: the depth each
act, every miss, whether the count agreed with the truth, and for V whether the record of moves, read on the grid
(⌊p·2ⁿ⌋), is the stream's address there.

## Predictions

- **R1 (both find the depth).** Each cycle's mean depth, over the settled acts and the five seeds, lies in
  [n* − 0.5, n* + 0.25] at each of the six drifts.
- **R2 (the moved pivot holds deeper).** V's mean depth exceeds P's at every drift.
- **R3 (fewer misses in bursts).** The share of misses that come within 3 acts of the last miss is lower for V than for
  P at every drift.
- **R4 (both counts exact).** In every act of every run each cycle's count agrees with whether the stream is in its kept
  slot.

No number is predicted for how far V lies above P, nor for how often V's record read on the grid gives the address:
neither is worked from a law here. Both are reported.

## Kills

R1: the moved pivot is not held to the first-passage law (or MBY's paint is not, run again). R2 or R3: the frame does
not matter after a miss, or matters the other way; the flapping is not P's alone. R4: a script error.

## What it cannot show

The series' own model, the share's own coordinate, Gaussian steps; the closure on J a premise. That the routes differ on
a moving stream says nothing of which a thing uses. The pieces are classical (successive approximation; a tracking
loop re-centred on its last estimate; first passage out of an interval; hysteresis at quantizer edges), the assembly not
searched.

## Runs
