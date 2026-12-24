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


### Run 3: predictions (24 Dec 2026, Tom: "what's next", then "plan what each write tells of the place"; written and committed before the run)

Runs 1 and 2 asked how deep each route holds. This asks how near each write puts the stream: the error e, the circular
distance from the write's middle (P's (b + ½)/2ⁿ, V's pivot p) to the stream, at every act, before the act's update.
R1708 left open whether the write is the slot kept or the record of moves. If the record of moves, which is the stage's
address in only about 0.8 of its holds, still places the stream nearer, the place is in the record and not in the
address. The same streams, steps and cycles as runs 1 and 2: `runs/rtm/rtm3.py`, on the model and, given the zip, on the
Jena wind.

**Worked.** A stream held in a fixed slot of width w and conditioned on not having left it settles to the first-passage
shape, the density (π/2w) cos(πx/w) on |x| < w/2, whose root mean square distance from the middle is w √(1/4 − 2/π²) =
0.2176 w. A stream spread evenly over the slot has w/√12 = 0.2887 w. V's slot, at each of its writes, starts no tighter
than the settled shape: a bit added keeps the half the stream is in, so the stream lies evenly over the new slot as far
as the cycle knows (0.2887 w); a bit dropped doubles the slot about the pivot with the stream half way from the middle
to the old edge, a quarter of the new width (0.25 w). From either start the stream settles toward 0.2176 w, about three
times faster than it leaves (the next mode's rate is four times the first). So over V's held acts the root mean square
of e/w lies in [0.2176, 0.2887]. P has no such floor: after a miss across the inner edge the stream lies at the parent's
middle, e near 0. On the wind the settled shape is not worked (the steps jump), so no band is given there.

Over all acts V's slots are narrower than P's by about 2^(V − P) (run 1: 0.18 to 0.42 bits on the model; run 2: 0.04 to
0.08 on the wind), and its misses, where e passes w/2, are fewer. So V should place the stream nearer at every drift, on
the model by about 2^(V − P), 1.13 to 1.34 times; how near on the wind, where the gap is a tenth of a bit, is less sure.

- **W1 (the record of moves places nearer, on the model).** V's root mean square error over all settled acts below P's
  at each of the six drifts.
- **W2 (the settled shape bounds V).** On the model V's root mean square of e/w over its held settled acts lies in
  [0.2176, 0.2887] at each drift.
- **W3 (on the wind too).** V's root mean square error over all settled acts below P's at each of the four cadences.
- **W4 (P's error comes from its misses).** On the model the share of P's summed square error that falls on its miss
  acts is greater than V's at each drift.

Reported, not predicted: each route's error against 2^(−mean depth), its error on held and on miss acts, P's e/w over
its held acts, and the error ratio P/V beside 2^(V − P).

Kills: W1 or W3, the deeper record does not place the stream nearer, and the address carries the place better than the
depth suggests; W2, V's stream is not held in the first-passage shape, the law V met in depth not the law of where the
stream lies; W4, P's larger error is not from its bursts. Script `runs/rtm/rtm3.py`, output `run3.txt`.


### Run 3 (24 Dec 2026)

`python3 -I runs/rtm/rtm3.py <zip> | diff - runs/rtm/run3.txt` (4 min). **All four held.**

- **W1 held.** On the model V's root mean square error is below P's at every drift, by 1.51, 2.16, 2.47, 2.38, 4.45 and
  4.43 times.
- **W2 held.** V's root mean square of e/w over its held acts is 0.2459, 0.2327, 0.2248, 0.2301, 0.2232 and 0.2205,
  inside [0.2176, 0.2887] and nearing the settled shape as the drift slows.
- **W3 held.** On the wind V's error is below P's at every cadence, by 1.109, 1.102, 1.073 and 1.034 times: 46.7°
  against 51.8° at 10 minutes, 64.1° against 66.3° at 80.
- **W4 held.** The share of P's square error falling on its miss acts is 0.205 to 0.001 on the model, V's 0.062 to
  0.000.

Seen after, not predicted: on the model V places the stream 1.5 to 4.4 times nearer, where its depth alone gives only
1.13 to 1.34 (2^(V − P)). Error times 2^(mean depth) is 0.25 to 0.30 for V at every drift and 0.40 to 0.92 for P. The
gap is not in the misses, which carry little of P's error at the finer drifts (0.001 at 10⁻⁶), nor in the held slots,
where P's e/w is 0.25 to 0.28 against V's 0.22 to 0.25. By elimination it lies in the depth's steadiness, a reading not
measured directly here: a mean square error is ruled by the acts at the coarsest slots, and P's depth swings (its seeds
spread over 1.1 bits at 10⁻⁶, run 1) where V's holds. On the wind the gain is about what depth gives (1.03 to 1.11
against 1.03 to 1.06), and both cycles' misses carry half the error or more.

**What it shows.** The record of moves, the stage's address in only about 0.8 of its holds, places the stream nearer
than the address does, on the model by more than its depth gives, because it holds its depth steadily; on the wind by
about what its depth gives. Between the slot kept and the record of how the pivot moved, the place is in the record
(R1708, held, not ruled). Where the stream lies inside V's held slot is set by the first-passage shape, between it and
an even spread, as worked.

**What it is not.** The series' own model and one measured stream, Gaussian steps, the closure on J a premise; nothing
of which route a thing uses. A tracking loop re-centred on its estimate placing better than a fixed quantizer is
classical; the assembly is not searched.


### Run 4: predictions (24 Dec 2026, Tom, of testing why the model's gain exceeds what depth gives: "yes"; written and committed before the run)

Run 3 found the moved pivot placing the stream 1.5 to 4.4 times nearer on the model where its depth gives 1.13 to 1.34,
and read the excess, by elimination, as the moved pivot's steadier depth. This tests that reading directly. Over the
held acts the square error is w² (e/w)², so with G the ratio of the two routes' error over all acts it splits exactly
into four factors: the held slots' widths, R_w = √(E_P[4⁻ⁿ]/E_V[4⁻ⁿ]); where the stream sits in them, ρ_P/ρ_V (run 3's
rms e/w); how far the two vary together, C; and the misses, M. The widths split again: R_w = 2^(V − P) · S_P/S_V, where
S = √(E[4⁻ⁿ]) · 2^(E[n]) ≥ 1 (Jensen's inequality) is how much a cycle's depth swings, 1 for a depth that never moves.

**Worked.** A miss drops a bit and the credit by 1; a burst of k misses drops k bits. Getting them back takes the credit
rising k, at J(2ⁿ)/(1 − J(2ⁿ)) ≈ π²/(12·4ⁿ) a held act, so about 1.2k·4ⁿ acts, near the slot's own time to leave
(1.5·4ⁿ, MBY). So each burst leaves a cycle shallow for about as long as a slot lasts, and the moved paint has bursts
(run 1: 0.23 to 0.36 of its misses within 3 acts of the last) where the moved pivot has almost none. Its depth should
swing more, and its coarse spells carry its mean square error. On the wind both have bursts (run 2: 0.44 to 0.54 against
0.56 to 0.63), and run 3's numbers give G within 3% of 2^(V − P) · ρ_P/ρ_V at every cadence, against 1.29 or more on the
model: there should be little to explain.

- **T1 (the moved paint's depth swings more).** S_P > S_V at each of the six drifts on the model.
- **T2 (the swings carry the excess).** On the model the swing ratio carries at least half of the excess over depth, in
  bits: log₂(S_P/S_V) ≥ ½ (log₂ G − (V − P)) at each drift.
- **T3 (not so on the wind).** S_P/S_V on the wind is below its least value on the model, at each of the four cadences.
- **T4 (the moved paint spends longer shallow).** On the model the share of settled acts at two or more bits below
  rint(n*) is greater for P than for V at each drift.

Half is the reading's own criterion for "carries the excess", not an allowance. Reported, not predicted: C, M, the four
factors' product against G (exact, a check of the script), the depth's spread in bits, and the longest shallow spell.
Kills: T1 or T2, the excess is not in the depth's swings and run 3's reading is wrong; T3, the wind's depth swings as
the model's and something else cancels it; T4, the swings are not shallow spells. Script `runs/rtm/rtm4.py`, output
`run4.txt`.


### Run 4 (24 Dec 2026)

`python3 -I runs/rtm/rtm4.py <zip> | diff - runs/rtm/run4.txt` (5 min). **T1, T3 and T4 held; T2 killed at σ = 10⁻², by
0.004 of the excess.** The four factors' product equals G to six places at every drift and cadence, as it must. The
first run printed the verdict without T2's margins, which the rounded table could not settle; a line printing them was
added and the run repeated, every number the same.

- **T1 held.** The moved paint's depth swings more at every drift: S_P/S_V 1.162, 1.341, 1.518, 1.509, 2.302, 2.439; its
  depth's spread 0.65 to 1.03 bits against the moved pivot's 0.45 to 0.52.
- **T2 killed.** The swings' share of the excess over depth, in bits, is 0.4963, 0.5017, 0.6157, 0.7097, 0.6590, 0.7116:
  under half at 10⁻², and at 10⁻³ over it by 0.002. The rest is where the stream sits in the slot (ρ_P/ρ_V 1.04 to
  1.27), how that varies with the slot's width (C 1.05 to 1.35) and, at 10⁻² only, the misses (1.09).
- **T3 held.** On the wind S_P/S_V is 1.076, 1.074, 1.064, 1.055, below the model's least, 1.162.
- **T4 held.** The moved paint spends 0.036 to 0.153 of its settled acts two or more bits below rint(n*), the moved
  pivot 0.000 to 0.003; its longest such spell grows from 15 acts at 10⁻² to 82,965 at 10⁻⁶, where the moved pivot has
  none.

Seen after, not predicted: C above 1 for the moved paint means its stream sits relatively farther from the middle in its
coarse slots, those it falls back to after a burst. On the wind C runs the other way (0.88 to 0.92), and the misses, not
the swings, are the second factor (1.05 to 1.08).

**What it shows.** Run 3's reading was half right. The moved paint's depth does swing more, in long shallow spells after
its bursts, and on the finer drifts that carries 0.62 to 0.71 of the excess. At the coarser drifts it carries about
half, the rest in where the stream sits in the moved paint's slots. So the address places the stream worse for two
reasons, its coarse spells and its off-centre stream after a drop, and the record of moves avoids both. On the wind
neither matters much.

