# EVT: an event-driven integrator in the pool engine, as an option

4 Dec 2026. Tom: "proceed", to the next step after MPD: put PEB run 4's event-driven integrator into `pool-engine.js`. The
engine steps a fixed tick (FRAME/SUB); PEB found that the tick hides events (a slip ending within a tick, the cloth's pull
between a contact and the tick's end), which put jumps of the integrator's own into the shot maps (run 4 held 38% of the
pieces against the tick's fewer; run 5 87%, 19 unexplained). Run 4's engine (`runs/peb/peb4-engine.js`) was built for the old
table (four straight rails, the old cushion, no jaws, no Han, no jumps); it cannot be dropped in.

## What is built

`simulate` keeps its fixed tick and stays the default, so every game in games.html and every baked game plays bit for bit
as now. A switch, `useEvents(true)`, makes `simulate` hand the shot to `simulateEvents`, which returns the same record
(frames every FRAME, contacts, cushions, sunk, first). Between events every ball on the cloth moves in closed form (sliding:
its slip shrinks at 3.5·MU_S along a fixed direction; rolling: its speed falls at MU; at rest), and the next event is the least
root ahead of: a slip ending, a ball stopping, two balls touching (h + v = 1, a quartic in t), a ball touching a rail or a
jaw's facing (its centre's distance to the segment's line reaching R, a quadratic, or to the segment's end, a quartic), a
jaw's nose (a quartic), a pocket's hole (a quartic). At an event the engine's own responses act (`meet` at touching, Han's
`han`, the hole), so the physics is the tick engine's, only placed at its moment. The rest is handed back to the tick: a ball
off the cloth (a jump, the slate's bounce) is stepped by the tick until every ball is on the cloth again; a table with a
slope, a ball on a rail, a fixed ball, a TRAP hook or more than CROWD_N balls is played by the tick whole. Every tolerance is
a ratio of the top (lengths in R, times in √(R/G)). No trigonometric call in the loop.

## Predictions (committed before any code)

- **V1 (the default unchanged).** With the switch off, the fifteen challenges' reference shots and PEX's twenty seeded breaks
  give the same frames and final states bit for bit as `pool-engine.js` on `main` before this change.
- **V2 (one top).** With the switch on, `scaleTest(4, …)` on the same 35 shots: 35 of 35 the same game bit for bit.
- **V3 (the textbook).** With the switch on, `spinChecks()` all pass.
- **V4 (the challenges).** With the switch on, at least 13 of the 15 reference shots still solve their challenge (their
  windows were found on the tick engine, 0.33° to 4° wide), and each one that does not is solved by some shot within ±2° and
  ±3 of power of its reference.
- **V5 (the tick converges to it).** On the 15 reference shots, with the switch off and SUB = 4, 16, 64 (the frame kept), the
  greatest distance between a ball's final place under the tick and under events shrinks by a factor of at least 2 for each
  fourfold SUB, on at least 10 of the 15 shots (first order or better; chaotic multi-contact shots may not).
- **V6 (no trigonometry).** During `simulateEvents` on the 35 shots, no call to Math's sin, cos, tan, atan, atan2, asin or
  acos but the one asin per shot that records the first contact's cut (as the tick engine does).

Kill: any clause outside its bound. Reported, not predicted: the wall time of the two integrators, and how many shots
hand a part to the tick (a jump).

## Runs

(below this line, written after the run)

### Run 1 (`runs/evt/evt.mjs <pool-engine.js as on main>`, outputs `runs/evt/evt-run1.txt`, `evt-out.json`), 4 Dec 2026: V1, V2, V5 not killed; V4, V6 killed; V3 void by my set-up

- **V1 not killed.** With the switch off, 35 of 35 shots the same frames and final states bit for bit as `main`'s engine
  (the one change to the tick's code is `meet`'s new fourth argument, unused by it).
- **V2 not killed.** With the switch on, the scale test at four times the top: 35 of 35 the same game bit for bit.
- **V3 void.** `spinChecks` steps the tick's `own` and `pairs` itself and never calls `simulate`, so the switch cannot reach
  it (my set-up); it passed, as it does with the switch off.
- **V4 killed.** 12 of 15 reference shots solve. Massé (solved within the box, at 24.05° and power 27 against 26°, 26) and the
  break (5.75°, 51.5 against 7.5°, 50) do; the throw does not, within ±2° and ±3 of power on a 0.05° by 0.5 grid.
- **V5 not killed.** 10 of 15 shots close on the event engine by at least half each fourfold of the tick's substeps (e.g.
  half-ball 1.8·10⁻², 2.4·10⁻³, 2.9·10⁻⁴ R; two rails 0.20, 0.021, 0.0024 R). Not closing: jump and massé (their flight is
  the tick's in both), cannon (three contacts, the gap 1.3 → 0.46 R), the throw, the row (1.2·10⁻², 1.3·10⁻², 1.3·10⁻³).
  The break counts by the letter (a pocketing differs at SUB 4, then 1.94 → 0.107 R).
- **V6 killed in its letter.** `simulateEvents` calls cos and sin once each a shot to turn the strike's angle into the
  white's motion, as `simulate` does; my clause allowed only the asin. Inside the event loop no trigonometric call.
- Reported: on the 35 shots the event engine took 449 ms, the tick 460 ms.

Post hoc (`runs/evt/evt-posthoc.mjs`, output `evt-posthoc.txt`; written after the run). On the throw's reference shot both
integrators make the same three contacts (times 0.9 ms apart) and the 2 leaves at −36.862° under events against −36.854°
under the tick; the tick's 2 drops, the events' stays up. The challenge was set at 13° off the pocket so that only power
11–13 throws it in (PEX run 1), so its reference shot lies on the edge of a narrow window, and 0.008° moves it across; the
window on the event engine is narrower than my search grid or elsewhere, not found. Claude's reading, not ruled: nothing
here shows the event engine wrong; the challenge's reference shot belongs to the integrator it was found on, and a
challenge on so narrow a window will need its reference shot found again if the page plays by events.
