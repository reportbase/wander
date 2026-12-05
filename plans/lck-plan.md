# LCK: the pool engine with no table-wide clock (5 Dec 2026)

SPN R1472. Tom: "Yes", to: drop the global "least root"; give each ball its own clock and let events interleave, with no
table-wide ordering; predict beforehand whether every shot comes out the same, and whether contacts at one moment still
resolve the same whatever the order.

## Why

EVT's integrator (`simulateEvents`, on by default since R1471) removed the tick, but it keeps one clock for the table: each
step finds the least root over every pair, rail, nose and hole, and advances every ball to it. Ordering every event on one
line of time is a synthesis no ball holds (the DHV's, in the papers' words; RWC run 4 found three bodies keep their laws
with a clock per pair). The question is whether the table needs it. The classical answer is the conservative asynchronous
simulation of Chandy, Misra and Bryant (1979) and Lubachevsky's asynchronous event-driven hard spheres (1991): an event may be
committed by itself once nothing can reach it first. That needs one shared number, a bound on speed, and no shared time.

## The local engine (`runs/lck/lck.mjs`, appended to `pool-engine.js` in a vm, the engine unchanged)

- Each ball carries its own time t_i and its state at t_i; between events its motion is `motionOf`'s closed form.
- Each ball's next event is the earliest of: its slip ending or stopping, a rail, facing, nose or hole (as `simulateEvents`
  finds them), and a touch with any other ball j, computed from both brought (in closed form, on copies) to max(t_i, t_j).
- The one shared number: V, a bound on any ball's speed for the whole shot, √(2·E₀/m_min) from the energy at the strike
  (translation and spin; friction and contacts only lose energy), a ratio of the top like everything else.
- An event at τ with participants S (one ball, or a pair) may be committed when, for every other ball k whose next event is
  before τ, k is out of reach: |x_i(t_i) − x_k(t_k)| > r_i + r_k + V·(τ − t_i) + V·(τ − t_k) for every i in S. Nothing is
  compared with a ball out of reach; there is no least event over the table.
- Among the events that may be committed, one is taken at random (a seeded order); its participants alone are advanced to τ
  and the engine's own response acts (`meet(…, true)`, `han`, the hole). Events of one ball within TOL of each other are one
  event (as `simulateEvents`'s `found`), applied in a fixed order.
- No frames; compared are the final state, the pots (ball, pocket, in order of time) and the contacts' pairs in order of time.
- Shots: the 15 reference shots and PEX's twenty seeded breaks (as `runs/evt/evt.mjs`); a shot whose global run leaves the
  cloth (air ticks) is left out, since a ball in the air is the tick's in both.

The rounding baseline: the two engines advance a ball by different sums of time pieces, so they cannot agree bit for bit,
and a break is chaotic. So the global engine is also run with the cue's aim moved by one part in 2⁵⁰, and the local engine
is held to that baseline, not to bitwise sameness.

## Predictions (written before any code)

- **L1, the same games.** On the shots kept, the local engine gives the same pots (balls and pockets, in order) as the
  global engine on at least as many shots as the perturbed global engine does, less two; and its median final-position
  difference from the global run is within a factor of ten of the perturbed run's.
- **L2, order-free.** Over five seeds of the random order, the local engine's final states and contact lists are bit for bit
  the same on every shot (committed events touch disjoint balls, out of each other's reach, so no number depends on which
  goes first).
- **L3, the bound is needed.** A naive local engine (any ball's next event committed at random, no reach check) breaks
  causality, a committed event found later to lie before a participant's own time or two balls found overlapping by more
  than 10⁻⁶ R, on at least half the breaks, and its pots differ from the global engine's on more shots than the perturbed
  engine's do.
- **L4, local consultation.** Over all committed events on the breaks, the median share of the other balls that had to be
  compared (those in reach with an earlier next event, plus those in reach at all) is under one half.
- **L5, one top.** The local engine at four times the top (R·4, G kept, places ×4, speeds ×2, spins ÷2) gives the same final
  state ÷4 and the same pots bit for bit on every shot kept.

Kill: L1 if the local engine's pot agreement is more than two shots below the perturbed engine's, or its median difference
more than ten times the perturbed run's; L2 if any seed differs in any bit; L3 if causality holds on more than half the
breaks or the naive pots agree as often as the perturbed; L4 if the median share is a half or more; L5 if any shot differs.

My expectations: L1 and L2 hold; L3 holds (on a break the cue ball races ahead of the rack); L4 is doubtful, since V is a
bound from the strike's whole energy and so its reach is wide early in a break; L5 holds if every tolerance is of the top.

## Runs

### Run 1 (`runs/lck/lck.mjs`), 5 Dec 2026: stopped by my code, nothing measured

The run hung on break4 and was stopped at the half hour. A sliding ball's slip ended within one rounding of its own clock:
τ = t_i + T rounded to t_i, `advanceBall` skips dt = 0, so the slip never ended and the same event was committed without end
(commit 300 on: ball 12's end, again and again). The global engine does not meet it, since it advances the table by its least
root and its end flag carries the snap. Fixed: a law that ends at an event is run its own whole length (dt = T). The
predictions above are unchanged for run 1b.

### Run 1b, 5 Dec 2026: stopped by my code again, nothing recorded

Through break9 in order, then hung on break10: a ball rolling along the line tangent to a still ball, touching it to a
rounding, was read as closing (2·P·Q < 0 by about 10⁻¹⁹) while `meet` found it not approaching and changed nothing, so the
same touch was committed without end. The global engine uses the same test but happened not to meet this graze. Fixed: a
touch now counts as closing only above 10⁻¹² √(GR), a tolerance of the top. Predictions unchanged for run 1c.

### Run 1c (`runs/lck/lck.mjs`, output `lck-run1c.txt`, `lck-out.json`), 5 Dec 2026: L1, L3, L5 not killed; L2, L4 killed

33 shots kept (jump and massé left out: the ball leaves the cloth). Each line of the output gives the pots of the global
engine (G), the global engine with its aim moved by 2⁻⁵⁰ (P), the local engine (L) and the naive one, the largest final
difference as a share of the table, and the commits against the global engine's events.

- **L1 not killed.** The local engine pots the same balls in the same pockets as the global engine on 33 of 33 shots, as
  does the perturbed global engine. Median final difference 6.8·10⁻¹⁵ of the table against the perturbed engine's
  5.0·10⁻¹⁴: the local engine sits closer to the global than a rounding of the aim does. Its largest differences are on
  breaks with a pair chattering (break9 1.7·10⁻⁴, break11 2.3·10⁻⁵, break6 1.8·10⁻⁵), pots still the same.
- **L2 killed** on one shot of 33. Over five random orders, 32 shots are the same bit for bit; break6 is not: 160 contacts
  alike, then the touch of balls 4 and 12 falls 2·10⁻⁷ later in four orders out of five, final places 5·10⁻¹¹ of the table
  apart, the pots the same. Balls 4 and 12 chatter there (the local engine commits 601 events where the global engine takes
  1,039). My reasoning that no number depends on the order is wrong somewhere; the cause is not found. Post hoc
  (`runs/lck/lck-b6.mjs`): the five orders give 599–601 commits.
- **L3 not killed.** Without the reach check, 20 of 21 breaks end with balls overlapping (up to 1.4 R); the naive engine
  pots as the global does on 16 of 33 shots, against 33 for the perturbed. My violation count (an event before a
  participant's own clock) never fired: the naive engine breaks causality by passing balls through each other, not by
  going back in time.
- **L4 killed.** The median share of the other balls in reach is 0.93 on the breaks (0.93 over all). As I doubted: V, the
  bound from the strike's whole energy, makes the reach the whole table for most of a break, so the rule consults nearly
  every ball. A local reach needs a bound on speed that is itself local (each ball's own energy, or the speed of what can
  reach it), not one number for the table.
- **L5 not killed.** At four times the top, 33 of 33 the same bit for bit (final places ÷ 4, pots).

So the table does not need one clock: each ball keeping its own time, committing an event when nothing in reach is
earlier, plays the same games as the global least root, to rounding, and plays them alike at every scale. It does need a
shared bound on speed, and with the strike's energy as that bound the reach is the table: no clock is shared, but nearly
every ball is still consulted. The order of commits is free in all but one shot, where a chattering pair let it move a
contact by 2·10⁻⁷.

### Post hoc on run 1c: where break6's orders part (`runs/lck/lck-b6trace.mjs`)

Traced commit by commit, seeds 1 and 2 agree until τ = 1.47400141915, where five contacts fall at one instant in a cluster of
touching balls (8, 9, 11, 12): 8 with 12, then, made by that response at the same instant, 8 with 9 and 11 with 12. Those two
share no ball, so each is committed by itself, and the random order takes them either way round; but 8 and 12 touch, so the
second sees the first's response. My premise for L2 (committed events touch disjoint balls, so no number depends on which goes
first) was wrong in this case: balls that touch are not independent at the instant they touch, and a push crosses a ball at once.
The same hole is in the reach rule for events at different times: a ball at rest between k and i carries k's push across its
own diameter instantly, which `reachOf` (radii of k and i only) does not allow for. Run 1c's L1 held, so it was not met in a way
that changed a pot, but the rule is not safe as written.

## Run 2: events at one instant joined through touching balls, and a local reach (predictions written before the code)

Two changes to the local engine, as options, the engine itself unchanged:

1. **One instant, one cluster, one event.** Candidates within TOL of one another in time whose participants touch (gap at τ
   under 10⁻⁹ R, joined transitively) are one event: their items are resolved together in the fixed order run 1 used (holes,
   ball pairs by index, rails, ends). The random order chooses only among events that do not touch.
2. **A local reach (rule 2).** Each ball's path is exact until its own next event (closed form: travel at most
   |v|·dt + |a|·dt²/2). A ball k whose next event comes before τ is *disturbed*: after its event it may be anywhere within
   V·(τ − e_k) of where its exact path puts it, V now from the table's **current** energy (the sum of every ball's energy at its
   own clock, translation and spin; friction, rails, pockets and contacts only lose it), not the strike's. A ball whose exact
   path to τ can meet a disturbed region becomes disturbed itself (a push crosses it at once), its region growing by V from the
   earliest disturbance; repeated until nothing changes. An event is committed when no participant's exact path meets a
   disturbed region. The share consulted is the disturbed balls over the other balls.

Predictions, on run 1's 33 shots and baselines:

- **L1′** as L1: pots the same as the global engine's on at least as many shots as the perturbed engine's less two; median
  final difference within ten times the perturbed run's.
- **L2′** with change 1 alone (rule 1's reach) and with both: over five orders every shot bit for bit the same, break6 included.
- **L4′** with rule 2: the median share of other balls disturbed at a commit, on the breaks, under one half. I am not sure of
  this: the energy falls slowly in a break and V stays large; I expect 0.3 to 0.6.
- **L5′** as L5: bit for bit at four times the top on every shot.
- **L6** rule 2 is safe: no committed event lies before a participant's own clock, no two balls end overlapping by more than
  10⁻⁶ R, and the summed energy never rises from one commit to the next by more than 10⁻¹² of itself.

Kill as before; L2′ if any shot differs in any bit under either configuration; L4′ at a half or more; L6 on any violation.

### Run 2 (`runs/lck/lck.mjs group` and `both`, outputs `lck2-group.txt`, `lck2-both.txt`, `.json`), 5 Dec 2026: nothing killed

Before the full run, break6 alone under change 1 was run once as a check of the code (bit for bit over five orders); the
predictions were already written.

- **L2′ not killed.** With one instant's events joined through touching balls, all 33 shots are the same bit for bit over five
  orders, under rule 1's reach and under rule 2. Break6's difference was the instantaneous cascade in a touching cluster.
- **L1′ not killed.** 33 of 33 pots the same as the global engine's (as the perturbed engine's); median final difference
  8.7·10⁻¹⁵ of the table against the perturbed run's 5.0·10⁻¹⁴. The two configurations give the same numbers to the last
  digit.
- **L4′ not killed.** Rule 2's median share disturbed is 0 (mean 0.009) on the breaks.
- **L5′ not killed.** 33 of 33 bit for bit at four times the top, under both.
- **L6 not killed.** No violation, no overlap, the summed energy never rising.
- (Run 1's L3, rerun with change 1: the naive engine still ends 18 of 21 breaks overlapping and pots as the global engine on
  19 of 33.)

Post hoc (`runs/lck/lck2-share.mjs`, `lck2-share.txt`, the 21 breaks under rule 2, 4,170 commits): L4′ passing so easily
says more about the measure than the rule. At only 1.7% of commits does any other ball have an earlier next event; at the
rest the event committed is the table's earliest, and nothing needs consulting under either rule. Run 1's share (0.93,
every ball in reach at all) counted balls the rule never consulted, since it compares only with balls whose next event is
earlier: L4's kill was in part my measure. The current energy halves V on average (V now over V at the strike: median
0.44). So the local engine keeps no clock and consults almost nothing, but it also has almost nothing to do out of order: a
pool table's events are rarely independent enough to run apart.

## Run 3: the table's energy taken out, and a crowded table (predictions written before the code)

5 Dec 2026, Tom: "What's next for events.  Is it helping or thesis?", then "Yes" to this test. Run 2's rule 2 consults
almost nothing, but its bound on speed is still the table's *total* energy, summed over every ball: no ball can read that
from where it is, so a number of the whole table stays under the local rule. And a 15-ball table has almost nothing to run
out of order (1.7% of commits). Run 3 changes both, as options, the engine unchanged:

1. **A constant cap in place of the energy (`cap`).** Rule 2's flood grows a disturbed region by a speed c fixed for the
   table before the shot, never read from its state: c = 2·v₆₀, twice the white's speed at the strongest strike the game
   allows (power 60; the factor 2 for a heavy ball meeting a light one, which can leave at up to 2/(1 + m′/m) of its speed).
   It is an amount carried in, as light's speed is, not a read.
2. **Crowded tables.** Crowd pool's racks, built as the games page builds them (`rackCr`): balls half a pool ball across and
   an eighth of its weight in a triangle of 9 rows (45 balls) and 11 rows (66), the white a full ball on the head string, six
   breaks (three a size, seeded aim within ±3°, power 52). The global reference is the engine's own `simulateEvents` called
   directly (the engine sends crowds past 40 balls to the tick; the event integrator itself runs on any number).

Predictions:

- **M1 (the cap is enough on the 33 shots).** Under change 1 and rule 2 with the cap: 33 of 33 pots the same as the global
  engine's, every shot bit for bit the same over five orders, no violation (L6 as in run 2).
- **M2 (and on the crowd).** On the six crowd breaks, with the cap: pots the same as `simulateEvents` on all six, five orders
  bit for bit on all six, no violation, no overlap past 10⁻⁶ R.
- **M3 (the crowd tests it).** On the crowd breaks the share of commits at which any other ball has an earlier next event is
  over 10% (run 2's 15-ball breaks: 1.7%).
- **M4 (still local).** At those commits, the median share of the other balls disturbed is under one half. I am not sure of
  this: a cap of twice the strongest strike is generous and the crowd is dense, so a disturbance may flood most of it.
- **M5 (the cap has to be a true bound).** With c set to the struck white's own speed in that shot (no room for a light ball
  leaving faster than the white), at least one crowd break differs from `simulateEvents` (in pots or by more than 10⁻⁹ of
  the table in a final place) or records a violation; on the 33 equal-mass shots it changes nothing. If no crowd break
  differs, M5 is killed and the cap's size was not tested by these breaks.

Kill: M1, M2 on any shot differing in pots or between orders, or any violation; M3 at 10% or less; M4 at a half or more.
If M1 or M2 is killed, no constant of the table I chose stands in for its energy, and the strong statement ("no table-wide
number at all") does not hold for this engine.

### Run 3 (`node runs/lck/lck.mjs run3 shots|crowd`, outputs `lck3-shots.txt`, `lck3-crowd.txt`, `.json`), 5 Dec 2026

The cap c = 2·v₆₀ = 120 (v₆₀ = 60 in the engine's units). The 33 shots ran in about 1 minute, the six crowd breaks in
4 minutes.

- **M1 not killed.** With the constant cap in place of the table's energy: 33 of 33 pots the same as the global engine's,
  33 of 33 bit for bit over five orders, no violation, median final difference 8.7·10⁻¹⁴ of the table.
- **M2 killed.** On the crowd: pots the same as `simulateEvents` on 4 of 6 (crowd9-2 one ball's fate differs, crowd11-1 two
  pots in another order, its final places 2·10⁻¹¹ apart); bit for bit over five orders on 4 of 6 (crowd9-0, crowd11-1 not).
  No violation and no overlap on any.
- **M3 killed.** Out of order at 3.6% of the crowd's commits (0.5% on the 15-ball shots here). A crowd of small balls adds
  little: its events still mostly come one after another, each set off by the last.
- **M4 not killed.** Where something was out of order, the median share of the other balls disturbed was 0.17.
- **M5 killed in substance.** Its letter is met (two crowd breaks differ from the global engine with c the white's own speed),
  but with that cap every shot, crowd and 15-ball alike, comes out exactly as with 2·v₆₀: the differences are not the cap's,
  and these breaks did not test how large the cap must be. (On the 15-ball shots my 10⁻⁹ line also caught break6, break9 and
  break11, which differ from the global engine by 2·10⁻⁵ to 2·10⁻⁴ under either cap and did in run 2.)

### Post hoc (`runs/lck/lck3-posthoc.mjs`, `node runs/lck/lck.mjs run3post`, output `lck3-posthoc.txt`)

Each crowd break under the table's energy (run 2's rule 2) and under the cap, two orders each, against `simulateEvents` and
against `simulateEvents` with the aim turned by 2⁻⁵⁰:

- **The cap and the energy give the same game to the last digit on all six** (final places 0 apart). So M2's failures are
  not the cap's: run 2's rule, with the table's energy, fails the same two breaks. Taking the table's energy out cost nothing.
- **The global engine is not itself on a knife edge there**: turned by 2⁻⁵⁰ it keeps every pot on all six.
- **Where the local engine parts from the global one**, it is the same contact a little earlier or later: crowd9-2's balls
  20 and 44 at τ = 2.62537410 in the global engine and 2.62537416 in the local one (5·10⁻⁸ apart), crowd11-1's white and
  ball 39 by 9·10⁻⁸, and in crowd11-1 two orders of the local engine part at that same contact. Five to nine parts in 10⁸
  is far above rounding at one step (10⁻¹⁵ of the time). My reading, not tested: each ball's place is carried on its own
  clock in pieces (to a partner's time, then on), so the arithmetic is done in a different order than the global engine's
  one step for all; at a nearly grazing contact the time of touching goes as the square root of the gap, so a difference of
  10⁻¹⁵ in places becomes about 3·10⁻⁸ in time, and in a crowd one such contact can change which ball goes down.

So: a constant of the table stands in for its total energy exactly, here and on the crowd, and the global energy number is
not needed. What a shared clock does still buy on a crowded table is one order for the arithmetic: without it the game is
the same physics, with no event out of causal order, but not the same digits, and a near graze can carry the digits into a
pot. That is a reproducibility the blueprint's one order gives, not a causality it gives. Untested: that grazes are the
cause (a run forcing the global engine's order of arithmetic on the local one, or exact arithmetic, would show it).

## Run 4: is it the order of arithmetic? (predictions written before the code)

5 Dec 2026, Tom: "Merge, what is next", then "Yes" to this test. Run 3's post hoc reading: the local engine parts from the
global one on two crowd breaks because each ball's place is carried on its own clock in pieces, an order of arithmetic the
global engine does not use, and a near graze amplifies the difference. Two options isolate the two things the local engine
changes, the order of commits and the order of arithmetic, on run 3's six crowd breaks (under change 1, rule 2 and the cap):

- `earliest`: always commit the earliest candidate (the global engine's order of events; ties by the lowest ball), each ball
  still carried on its own clock.
- `sync`: after each commit, every other ball whose next event is later is carried to the commit's time, as the global
  engine carries every ball from event to event (the arithmetic's order the global engine's; the commit order still free).

And each ball-pair contact is logged with how square it is: the closing speed along the line of centres over the relative
speed (1 head on, 0 a graze).

Predictions:

- **G1 (the commit order is not the cause).** With `earliest` alone, crowd9-2 still parts from `simulateEvents` in its pots
  and crowd11-1 still differs from it by more than 10⁻¹⁵ of the table in a final place.
- **G2 (the arithmetic is).** With `earliest` and `sync`, all six crowd breaks keep `simulateEvents`'s pots, and every final
  place is within 10⁻¹² of the table of its place.
- **G3 (and orders agree once it is shared).** With `sync` and a random order, all six are bit for bit the same over five
  orders and keep the global pots. I am less sure of this one: commits out of order can still carry two balls to one time by
  different routes.
- **G4 (a graze).** Where run 3's local engine first parts from the global one (crowd9-2's balls 20 and 44, crowd11-1's white
  and ball 39), the contact is a graze: closing over relative speed under 0.1.

Kill: G1 if crowd9-2 keeps the global pots under `earliest` (then the order of commits mattered); G2, G3 on any break that
parts as stated; G4 at 0.1 or more for either contact (then the amplifier is not a graze, and the reading is wrong).

### Run 4 (`node runs/lck/lck.mjs run4`, output `lck4.txt`, `lck4.json`), 5 Dec 2026

- **G1 not killed.** Under `earliest` crowd9-2 still parts from `simulateEvents` in its pots and crowd11-1 by 2·10⁻¹¹ of the
  table; `earliest` gives exactly the default engine's numbers on all six. The order of commits is not the cause.
- **G2 killed.** With `earliest` and `sync` (the global order of events and the global carrying of every ball) crowd9-2 and
  crowd11-1 still part from the global pots. The order of arithmetic is not the cause either.
- **G3 killed.** With `sync` and a random order, no break is bit for bit over five orders and three part from the global pots:
  carrying balls to the times of commits made out of order makes the arithmetic depend on the order, as I half expected.
- **G4 killed.** The contacts run 3 named as the parting point are not grazes: crowd9-2's 0.97 (nearly head on), crowd11-1's
  0.12. Run 3's reading (a graze amplifying rounding) is wrong.

### Post hoc (`lck4-posthoc.mjs`, `node runs/lck/lck.mjs run4post` and `run4post b|c|d`; `lck4-holes.mjs`)

- Resolving every event within TOL of the earliest at one instant, as the global engine does (`lumpAll`), changes nothing:
  the same two breaks part (`lck4-posthoc.txt`).
- The global engine is not fragile there: with the balls listed reversed or shuffled it sinks the same balls in the same
  pockets on all six (`lck4-posthoc-b.txt`).
- Compared as sets (ball and pocket), crowd11-1's pots are the same in both engines; only the times differ, by up to 0.47 s
  for one ball, while every final place agrees to 2·10⁻¹¹ (`lck4-posthoc-c.txt`). Run 3's contact times were no locator
  either: the two engines log some contact times 10⁻⁷ apart where their places agree to 10⁻¹⁰.
- **Where each engine says a ball went down** (`lck4-posthoc-d.txt`): the local engine sinks each ball as its centre reaches
  the hole's edge (1.00 to 1.03 hole radii a frame before). The global engine sinks crowd11-1's ball 29 when the global
  frames already had it 0.55 hole radii from the pocket's centre, and ball 36 at 0.92; in crowd9-2 it never sinks ball 4,
  which its own frames bring to 1.004 radii and the local engine sinks.
- **The cause is a bug in `simulateEvents`**, not the clocks: it asks for a ball's rails, noses *and holes* only when the
  ball is outside `CUSH_BOX` less its radius and its reach, a test that holds for every rail and nose (the box is drawn so)
  but not for the holes, whose corner circles reach inside the box. For a full ball the box's corner lies 0.90 hole radii from
  the corner pocket's centre (a sliver of the hole inside the box); for crowd pool's half-size balls 0.53. A ball there is
  not asked about the hole until it leaves the box's margin, and can roll across the pocket's circle without falling. The
  tick checks holes before its box test and has no such gap. The global engine's horizon is the whole table's next event, so
  its reach is small in a crowd and the test skips often; the local engine's horizon is the ball's own, and its larger reach
  mostly escapes the same code.
- **Patched in a copy** (`lck4-holes.mjs`: the hole loop out of the box test, the engine file unchanged): on the 35 full-size
  shots of runs 1–3 nothing changes; on the six crowd breaks the global engine now sinks crowd9-2's ball 4 (the local
  engine's pots) and moves a sinking's time on six breaks, crowd11-1's by 0.47 s, to where the local engine had it.

So the crowd's partings in run 3 were the global engine's error, which the local engine, run another way, did not make. Run
3's M2 kill stands in its letter (the engines did part) but its account is replaced: nothing found here costs the local
engine causality or needs a shared clock. Games play crowds (past 40 balls) on the tick, which has no gap, and full-size
balls lose at most a sliver; the engine's fix is put to Tom, not made here.

**Fixed (5 Dec, SPN R1477; Tom: "Yes fix it and merge").** The hole loop in `simulateEvents` now runs for every moving
ball, outside the box test. The fifteen challenges solve as before on both integrators and `scaleTest(4, refShots())` is
bit for bit on both. `lck4-holes.mjs` reads the engine as it stood before the fix (`git show 7129217:pool-engine.js`).
