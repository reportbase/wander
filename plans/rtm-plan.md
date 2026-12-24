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

### Run 1 (24 Dec 2026)

`python3 -I runs/rtm/rtm.py | diff - runs/rtm/run1.txt` (6 min 27 s). **All four held.** P is MBY run 1's cycle on MBY
run 1's draws, and its depths came out the same to the last digit.

- **R1 held.** P 2.591, 4.054, 5.669, 7.240, 7.694, 8.930; V 2.766, 4.328, 5.999, 7.656, 8.023, 9.270; n* 2.68, 4.34,
  6.00, 7.66, 8.00, 9.32. Both inside [n* − 0.5, n* + 0.25].
- **R2 held.** V deeper than P by 0.175, 0.273, 0.330, 0.417, 0.329, 0.340 bits.
- **R3 held.** Misses within 3 acts of the last: P 0.226 to 0.363, V 0.013 at σ = 10⁻² and 0.000 at every other drift. V
  missed about half as often as P at 10⁻², a third to a tenth as often below.
- **R4 held.** Both counts agreed with the truth in all 120,000,000 acts each.

Seen after, not predicted: V lies on the settled law itself, within 0.09 of n* at every drift (+0.086, −0.012, −0.001,
−0.004, +0.023, −0.050), its seeds within 0.13 of each other at 10⁻⁶ where P's spread over 1.1 bits. MBY's shortfall
below n*, put down then to bursts after a miss, is P's alone: the flapping at the fixed grid's coarse edges. The moved
pivot holds a whole byte at σ = 6.23 × 10⁻⁶ (8.02 bits), where the paint moved held 7.69. Read on the grid, V's record
of moves gives the stream's address in 0.78 to 0.81 of its held acts: the place is in the record, within half a slot,
but not as the grid's address, its slots off the grid after a drop.

**What it shows.** For a value held still the two routes are one write (BYS). Against a moving stream they part: with
the same reads, the same count and the same rule for depth, the moved pivot builds about a third of a bit deeper than
the moved paint, on the first-passage law with no shortfall, and its misses never come in bursts; the moved paint's
fixed slots flap at their edges. What the moved pivot gives up is the address: its write is a record of moves, the place
had within half a slot and not as a slot of the stage's grid.

**What it is not.** The series' own model, Gaussian steps, the closure on J a premise; nothing of which route a thing
uses. Classical pieces (a tracking loop re-centred on its estimate against a fixed quantizer; hysteresis at quantizer
edges), the assembly not searched.


### Run 2: predictions (24 Dec 2026, Tom, of trying the moved pivot on the Jena wind: "yes"; written and committed before the run)

Both routes of run 1 on MBM's stream, the Jena wind's direction (u = wd/360, the same zip, sha256 checked), at cadences
of 1, 2, 4 and 8 rows, one run each. P is MBM run 1's cycle and should give its depths again (1.871, 1.735, 1.619,
1.518). The stream's own limits are MBM run 3's, measured from its first passages over the speed's thirds before any
cycle: the fast-spell n_s 1.891, 1.696, 1.515, 1.350 and the slow-spell n̄ 2.022, 1.804, 1.600, 1.405.

**Worked.** On the model V sat on the settled law within 0.09 bits, with no shortfall from bursts (run 1). So on the
wind V is expected between the two spell limits with that tolerance, [n_s − 0.09, n̄ + 0.09]: [1.801, 2.112], [1.606,
1.894], [1.425, 1.690], [1.260, 1.495]. Least sure at the longer cadences: there P already lay above n̄ (MBM S2, killed
at 80 minutes) and the law drifted above itself on independent steps at a bit or less (MBM X3). The wind jumps as well
as drifts, so a doubled slot can miss again at once; V's bursts are expected fewer than P's, not none.

- **Q1 (the moved pivot holds deeper on the wind).** V's mean depth above P's at each cadence.
- **Q2 (fewer bursts).** V's share of misses within 3 acts of its last below P's at each cadence.
- **Q3 (between the spell limits).** V's mean depth in [n_s − 0.09, n̄ + 0.09] at each cadence.
- **Q4 (both counts exact).** Each cycle's count agrees with the truth in every act.

Kills: Q1 or Q2, on a measured stream that jumps the frame does not help after a miss, or helps the moved paint; Q3, the
moved pivot on the wind is not held between the stream's own spell limits; Q4, a script error. Script
`runs/rtm/rtm2.py`, output `run2.txt`.


### Run 2 (24 Dec 2026)

`python3 -I runs/rtm/rtm2.py <zip> | diff - runs/rtm/run2.txt` (7 s). **Q1, Q2 and Q4 held; Q3 killed at 80 minutes.** P
gave MBM run 1's depths again, to the digit.

- **Q1 held.** V deeper than P at every cadence: 1.953, 1.805, 1.682, 1.562 against 1.871, 1.735, 1.619, 1.518, by
  0.082, 0.070, 0.063, 0.044 bits, the gap shrinking as the steps grow.
- **Q2 held.** Misses within 3 acts of the last: V 0.443, 0.468, 0.503, 0.538; P 0.559, 0.587, 0.611, 0.631. V missed
  0.75 to 0.83 as often as P. On the wind V's misses do come in bursts, about four fifths of P's share, where on the
  model they did not.
- **Q3 killed.** V within [n_s − 0.09, n̄ + 0.09] at cadences 1, 2 and 4 (at 4 by 0.008), above it at 8: 1.562 against
  1.495. P was already above n̄ there (MBM S2).
- **Q4 held, after a script error.** The script's first run tested V's truth in floating point with the slot open at
  both ends, while the read keeps the lower edge; 175, 40, 60 and 39 acts with the stream exactly on V's lower edge (the
  wind is read to 0.01°) were counted as disagreements, and Q4 came out killed. The truth was then tested in whole
  numbers, the slot half-open as the read's, and both counts agreed in every act. The depths, bursts and misses did not
  change.

Seen after, not predicted: V lies above the slow-spell limit n̄ at cadences 2, 4 and 8 (by 0.001, 0.082, 0.157), as P
lies above it at 8. At a bit or two the spell limits, built from the settled law, fall below what either cycle holds, as
the law fell below itself on independent steps at that depth (MBM X3).

**What it shows.** On the measured wind the moved pivot still holds deeper than the moved paint and misses less in
bursts, but by less than on the model: a tenth of a bit, not a third. The wind jumps, so a slot doubled about the pivot
can be left at once, and the moved pivot's gain shrinks as the steps grow. The order holds on both streams; the size is
set by the stream.

