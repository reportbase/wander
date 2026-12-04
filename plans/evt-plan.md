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

### Run 2 predictions (4 Dec 2026, Tom: "yes", to finding the throw's reference shot again; written before the run)

The throw challenge's reference shot (−68°, power 12) solves on the tick and not on events (run 1, V4). Search the throw's
own set-up only, the engine unchanged, on a grid of aim −72° to −64° by 0.01° and power 9 to 15 by 0.25, under both
integrators, with the challenge's own goal.

- **R1.** Under events some shot solves the throw; the set of shots both integrators solve is not empty.
- **R2.** At the power where the joint set is widest in aim, its widest unbroken run of aims is at least 0.05° wide, and
  the new reference shot is its middle (so at least 0.025° from a miss on either side, under both).
- **R3.** With the new reference shot, the throw is solved on both integrators, and the challenge's premise holds: with the
  grip off (`grip(0)`), the new shot misses under both.
- **R4.** The other 14 challenges are untouched (their reference shots unchanged; the tick still solves all 15).

Kill: R1 if no shot solves under events (or none under both); R2 if the widest joint run is under 0.05°; R3 if the new
shot misses on either integrator, or pots with the grip off on either; R4 if any other challenge fails on the tick.
My expectation: R1 and R3 hold; R2 is the doubtful one, since run 1 found the window narrower than 0.05° on events near −68°.

### Run 2 (`runs/evt/evt2.mjs`, output `evt2-run.txt`, `evt2-out.json`), 4 Dec 2026: R1, R2, R3 killed; R4 not killed

- **R1 killed.** On the grid (aim −72° to −64° by 0.01°, power 9 to 15 by 0.25; 20,025 shots), the events solve none; the
  tick 222. R2 and R3 fall with it (no joint run, no new shot).
- **R4 not killed.** The tick solves all 15 challenges as set.

Post hoc (written after the run). `evt2-posthoc.mjs` (p 10, 12, 14): both integrators send the 2 to the same corner, its
final places a few hundredths of a ball apart, the 1–2 contact 0.9 ms apart; the 2 reaches the jaws and stays out.
`evt2-posthoc2.mjs` (`evt2-posthoc.txt`): the tick's 222 solves are not a window but a comb, 1 to 9 hundredths of a degree
wide, about 0.12° apart (longest 0.09°), at powers 10.75 to 13; read as the fixed tick's rounding at the jaw, which the
event engine does not have. `evt2-posthoc3.mjs` (`evt2-posthoc3.txt`): the set-up rebuilt at 8° to 13° off the pocket,
aim −80° to −56° by 0.05°, power 8 to 16 by 0.5. At 8° about half the pots need no grip; at 9° to 11° wide windows
(10–14°), a few pots with the grip off; at 12° windows of 6.6° (events) and 7.2° (tick) and no pot at all with the grip off;
at 13° (the page's) 30 solves under events and 52 under the tick, the widest 0.35° on both, near −60° at power 15–16,
outside run 2's grid (my set-up chose the grid round the old shot).

### Run 3 predictions (4 Dec 2026; written before the run)

The page's set-up kept at 13°. Search aim −62° to −58° by 0.01°, power 14 to 16 by 0.25, both integrators.

- **S1.** A joint unbroken run in aim at least 0.1° wide exists; the new reference shot is its middle.
- **S2.** The new shot misses on both with the grip off.
- **S3.** The tick still solves all 15 with it; nothing else changes.

Kill: S1 if the widest joint run is under 0.1°; S2 if it pots with the grip off on either; S3 if any challenge fails on the
tick. If S1 is killed, the set-up is the question (12° gives the widest clean window), and that is Tom's to rule.

### Run 3 (`runs/evt/evt3.mjs`, output `evt3-run.txt`, `evt3-out.json`), 4 Dec 2026: S1, S2, S3 not killed

- **S1 not killed.** The widest joint run in aim at each power: 0.17° (14) rising to 0.33° (16), −60.21° to −59.89° at power 16;
  the new reference shot its middle, −60.05° at power 16 (the grid's top power: wider may lie above it, unsearched).
- **S2 not killed.** With the grip off the new shot misses on both.
- **S3 not killed.** The tick solves all 15 with it.

Set in `pool-engine.js` (the throw's `sol`, and its comment). With the switch on, 13 of 15 reference shots solve; massé and
the break still do not with their own shots (run 1 found shots beside them that do, 24.05° at 27 and 5.75° at 51.5).

### Run 4 predictions (4 Dec 2026, Tom: "continue", after the throw; written before the run)

Massé (26°, power 26, cue up 66°, tip −0.3 across) and the break (7.5°, power 50) solve on the tick and not by events with
their own reference shots (run 1). Search each set-up only, the engine unchanged, both integrators, each challenge's own
goal: massé aim 22° to 30° by 0.05°, power 22 to 30 by 0.5, elevation and tip held; the break aim 3° to 12° by 0.05°,
power 40 to 60 by 1.

- **M1.** Massé has a joint unbroken run in aim at least 0.2° wide at some power; its middle is the new reference shot.
- **B1.** The break has a joint unbroken run in aim at least 0.2° wide at some power; its middle is the new reference shot.
- **A1.** With both set, all 15 challenges solve on the tick and all 15 by events.

Kill: M1 or B1 if the widest joint run is under 0.2°; A1 if any challenge fails on either integrator. My expectation: M1
holds (the massé's flight is the tick's in both, so they should agree where it lands); B1 is doubtful, since a break of
sixteen balls may part between the integrators shot to shot, its solves a scatter, not a window.

### Run 4 (`runs/evt/evt4.mjs`, output `evt4-run.txt`, `evt4-out.json`), 4 Dec 2026: M1, B1, A1 not killed

- **M1 not killed.** Massé: the tick solves 257 of the grid, events 252; the widest joint run 0.9° (22.70° to 23.55°, power 28),
  0.4–0.9° at every power from 23 to 30. New reference shot 23.15° at power 28 (cue up 66°, tip −0.3 as before).
- **B1 not killed.** The break: the tick solves 566, events 306; the joint runs 0.1–0.4° wide, the widest 0.4° at power 45
  (3.05° to 3.4°, at the grid's low edge). New reference shot 3.25° at power 45. My doubt held in part: the integrators part
  on about half the tick's breaks, and the joint windows are narrow beside massé's.
- **A1 not killed.** All 15 challenges solve on the tick and all 15 by events; the scale test at four times the top on the
  15 reference shots bit for bit on both.

Set in `pool-engine.js` (massé's and the break's `sol`). With runs 3 and 4 every challenge's reference shot solves on both
integrators, so the switch can be turned on without a challenge failing; whether to turn it on is Tom's.
