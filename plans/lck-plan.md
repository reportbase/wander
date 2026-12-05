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
