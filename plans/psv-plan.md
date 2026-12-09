# PSV: the pool engine as SHV in code

9 December 2026. Tom: "Ok, let's move back to the pool engine.  That is shv in code." (R1604), then "Yes, proceed" to
the audit and proposal below. The engine's contact (h + v = 1 from inside), cushions, cloth, spin and event integrator
already use no angle and no transcendental function: square roots only. Angles enter where a shot is given and where it is
reported: `simulate`, `simulateEvents` and `firstStop` take the aim as an angle and begin with cos and sin; `strikeOf`
takes the aim and the cue's rise as angles, turns them to vectors with cos and sin, does its physics on vectors, then
turns the result back to an angle (`dir = atan2(vz, vx)`), which `simulate` turns back to a vector: angle → vector →
angle → vector on every shot. The record's `cut` (asin) and the strike's `turn` (atan2, sin, cos) are readouts.

## The change

- `strikeOf(aim, fx, fy, pw, mu, el)`: `aim` an angle (as before) or a direction pair [x, z] (any length); `el` an angle
  (as before) or a pair [run, rise]. It returns `u`, the white's direction as a unit pair, besides `speed`, `w`, `vy`,
  `grip`; `dir` and `turn` stay as getters, computed only when read, so old callers work and a shot that reads `u` calls
  no transcendental.
- `simulate`, `simulateEvents`, `firstStop`: the aim an angle (as before) or a pair.
- The record's `first.cut` a getter (the asin only when read); `first.slope` added, the cut as a slope (across over
  along), with no function.
- `refShots`, `scaleTest`, `spinChecks` and the engine's own layouts pass pairs where the engine makes the direction; a
  challenge's reference shot stays written in degrees (the writer's boundary: one cos and one sin to turn it to a pair).
- wander's `play-trick.html` and games' callers pass `st.u` (games in its own PR: the verbatim copy, and `st.dir` →
  `st.u` where a strike goes into a simulation; `firstStop(…, Math.atan2(dz, dx))` → `firstStop(…, [dx, dz])`).
- `gripOf`'s exponential stays: Alciatore's measured fit for throw, a law laid on the stage, not the geometry.

## Predictions (before any code is changed)

- **Q1 calls.** On a shot given as a pair (strike, then simulate on either integrator), no call to sin, cos, tan, asin,
  acos, atan or atan2; the exponential's count (the throw's fit) unchanged from before the change. Before the change each
  reference shot makes at least 9 trigonometric calls (strike: cos, sin of aim and rise, sin and cos for the side, two
  atan2, a sin and a cos in `turn`; simulate: a cos and a sin; the record: an asin at the first contact). Killed if any
  trigonometric call remains on the path.
- **Q2 the challenges.** All 15 reference shots still solve their challenges (goal null), on the event integrator (the
  default) and on the fixed tick (`useEvents(false)`) wherever they solved before the change. Killed if any shot that
  solved before fails.
- **Q3 the scale test.** `scaleTest(4, refShots())` equal bit for bit on all 15, as before. Killed if any is not.
- **Q4 how far shots move.** The pair route changes a shot's start by about one unit in the last place (cos(atan2(z, x))
  against x/√(x² + z²)). Each contact multiplies an aim difference by about a ball's distance over its radius (POL runs
  8–9): over the 14 reference shots other than the break the final positions move by at most 10⁻⁹ of a table length;
  the break (15 balls, dozens of contacts) may move by anything and is recorded. Killed if a non-break shot moves more.
- **Q5 the checks.** Every number `spinChecks()` returns is unchanged to 10⁻¹² relative (they are one- and two-ball shots).
- **Q6 the readouts.** `first.cut` read through its getter equals the old value bit for bit on all 15 (same asin of
  the same sinPhi, when the contact is the same); `first.slope` equals tan of it to 10⁻¹².

Not tested here, a reading: square roots and arithmetic are correctly rounded under IEEE 754 in every JavaScript
engine, and sin, cos and atan2 are not required to be, so a shot given as a pair should play bit for bit alike in every
conforming browser (games' docs note that a browser whose sines differ in the last digit plays a shot differently).

Method: `runs/psv/check.mjs` loads `pool-engine.js` in Node (vm), wraps Math's functions to count calls, and runs the
reference shots before (the file at `origin/main`) and after; outputs in `runs/psv/`.

## Results (9 December 2026, after the predictions above were committed)

`runs/psv/check.mjs ENGINE OUT` (the engine before, `origin/main` at the plan's commit, gave `before.json`; the changed
engine `after.json`), `runs/psv/compare.mjs` (`compare.txt`). The engine before is the file at `origin/main` when this plan
was committed (eb1018e's parent); it is not kept in the folder.

**Q1 killed, on its second clause.** No trigonometric call on any of the 15 reference shots, on either integrator, where
each made 13 before (the strike's cos and sin of the aim and of the side, two atan2, the turn's sin and cos and atan2;
simulate's cos and sin; the record's asin). The exponential's count (the throw's fit) is unchanged on 14 shots and
went from 80 to 78 on the break: the break's path moved (Q4), and with it the number of slow, gripping contacts. The
prediction tied a count to a path it also said may move; the clause was wrong, the trigonometric clause stands.

**Q2 not killed.** All 15 reference shots solve, on the event integrator and on the fixed tick, as before.

**Q3 not killed.** `scaleTest(4, refShots())` bit for bit on all 15.

**Q4 not killed.** The 14 shots other than the break moved by at most 3.0 × 10⁻¹⁵ of a table length (9 of them not at
all); the break by 6.8 × 10⁻¹¹ (events) and 5.6 × 10⁻¹⁵ (tick), far less than allowed for.

**Q5 not killed.** Every number `spinChecks()` returns within 2.8 × 10⁻¹⁶ relative.

**Q6 killed by its letter.** `first.cut`, read through its getter, equals the old value bit for bit on the 9 shots whose
paths did not move and differs on all 6 that moved by a few units in the last place (bank, massé, blind cut, throw, row,
break): the contact moved, not the readout. `first.slope` equals tan of the cut within 2.2 × 10⁻¹⁶ relative on all 15.
The prediction said "on all 15" and "when the contact is the same"; read by its first words it fails.

**`play-trick.html`** passes `st.u` to `simulate`, `firstStop` and `trial`: one headless probe on the bank challenge, the
reference shot solving through `window.__trick.trial(54.9, 12)`, `firstStop` answering, no page error. `npm test` not run.

**The reading on browsers, checked as far as a search goes.** fdlibm's `sqrt` is correctly rounded and its `hypot`
within one ulp (not correctly rounded); what ECMA-262 requires of each was not confirmed. The engine still makes some 40
`Math.hypot` calls in its physics, so a shot given as a pair is free of trigonometric functions but not yet of
library-rounded ones: bit-for-bit play across browsers would need `hypot` replaced by the square root of a sum, a change
of every path's last digits, not made here.

**What PSV shows.** The engine was SHV in its physics (ENG, PEX); now its shots are too. A shot given as a direction pair
goes from the strike to rest with no angle and no trigonometric function, and the angle stays where a writer writes one:
the challenges' degrees, the player's aim on the page, the readouts (`dir`, `turn`, `cut`) worked out only when read.
