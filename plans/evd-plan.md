# EVD: the dense hard-disc fluid with the engine's contacts met at their moments

*Plan, predictions and kills written 11 December 2026, before any script (Claude; Tom: "yes", to Claude's offer after the
engine fix: put EOS's dense fluid on the event integrator, to see whether the engine has an exact path for dense physics).
Nothing above the "Runs" line is edited after the run.*

## The question

EOS found the fixed tick's limit in a dense fluid: a disc already struck in a tick meets its second contact late (4% to 9% of
contacts at area fraction 0.49 to 0.64), and the pressure falls 1–2.5% below Kolafa and Rottner's. Halving the tick halves
both. If every contact is met at its own moment, with the engine's own response, does the pressure come out exact?

## What the engine's event integrator can and cannot do (read before writing this)

`simulateEvents` (EVT) places the engine's physics at its moments, but it was built for shots:
- `eventsFit` hands any table of more than `CROWD_N` = 40 balls to the tick;
- each event asks every pair of balls (n²/2 questions an event);
- it stops when no ball will come to rest (`if (!isFinite(Tm)) break`). A frictionless ball never comes to rest, so a gas
  with no cloth ends at its first event.

So this run does not test `simulateEvents`. It tests the engine's contact and cushion responses met at exact moments, with
the scheduling done by the run's script: a standard event-driven loop for hard discs (Alder and Wainwright 1959). It keeps
each disc's own time, a heap of predicted events (pair contacts, walls, cell crossings) checked against counts so stale ones
drop out, and square cells at least a diameter wide. At a contact both discs are brought to the moment and the engine's
`meet(A, B, log, true)` acts, its touch path, the one `simulateEvents` uses. At a wall it is the engine's `han(b, n)`. The
scheduler is the run's; the physics of every contact is the engine's. If V1–V3 hold, the engine has an exact dense path,
and what `simulateEvents` lacks for it is named above.

## Known beforehand

- EOS runs 1–2 (`plans/eos-plan.md`): the set-up, the measures (the walls' middle halves, the centre virial, the centre's
  density), Kolafa and Rottner's Table 1, and at the page's tick Z low by 1.4%, 1.3% and 2.5% at η 0.50, 0.60, 0.66 (0.2%,
  0.7% and 0.9% at half the tick).
- The engine's edge at τ = tick is closed (wander #973). At a touch the pair takes one path.

## Set-up

As EOS run 2 at η = 0.50, 0.60 and 0.66: the same copy settings, the same table (100 R), the same lattice starts and seeds,
here eight (11–18), with the cells' side the room divided into ⌊room/σ⌋, 5 s settling and 20 s measured. The walls' push is
read on their middle halves, each wall contact giving 2|v_n|. The centre virial is σ|Δv| over contacts touching in the
middle square. The density is read at times 1/240 apart. The same measures and the same reference interpolation as EOS.

## Predictions

- **V1 (nothing lost).** At every filling, |T(end)/T(start) − 1| < 1e−12.
- **V2 (the equation of state, met on time).** At each of η 0.50, 0.60 and 0.66, Z from the walls is within 0.75% of
  Kolafa and Rottner (eight seeds pooled).
- **V3 (none late).** No contact is met with its moment outside the touch: every logged contact has |hvC − 1| < 1e−9.
- **V4 (two pressures).** At each filling the wall's and the centre virial's pressures agree within 0.75%.

Kill: any of V1–V4 outside its bound. A fault in the scheduler or the check (not in the engine) is corrected with the
first output kept as `run1_first.txt`; the predictions stay as written.

## Runs
