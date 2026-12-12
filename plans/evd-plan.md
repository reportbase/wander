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

### Run 1 (11 December 2026; `runs/evd/evd.mjs`, `runs/evd/run1.txt`)

| η | N | events (8 seeds) | contacts measured | ρ_c | Z wall − KR | standard error | wall vs centre virial |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.50 | 1,529 | 6.57 M | 3.46 M | 0.6226 | −1.17% | 0.60% | +0.28% |
| 0.60 | 1,834 | 11.75 M | 7.12 M | 0.7444 | −1.60% | 0.61% | +0.10% |
| 0.66 | 2,018 | 16.92 M | 10.83 M | 0.8139 | −0.34% | 0.35% | +0.02% |

- **V1 holds.** |T(end)/T(start) − 1| at most 5.0e−14.
- **V2 killed.** −1.17% and −1.60% at η 0.50 and 0.60, outside 0.75% (2.0 and 2.6 standard errors); −0.34% at 0.66 holds.
- **V3 holds.** No contact had |hvC − 1| over 1e−9 (the worst 5.4e−14) in 21.4 million, and no overlap was left at the end.
- **V4 holds.** The wall's and the centre virial's pressures agree within 0.28%.
- Each filling's eight seeds took 75 s, 194 s and 319 s.

Readings, not verdicts:
- The interpolation in Kolafa and Rottner's table (ln Z linear in ρ between rows 0.05 apart) runs high. On Henderson's curve,
  standing in for theirs, it is 0.15%, 0.09% and 0.11% over at these densities, so V2's shortfalls are about 0.1% smaller
  than read: about −1.0%, −1.5% and −0.2%. The weighted mean of the three is about −0.8% ± 0.3%.
- EOS run 2 at half the tick gave −0.23%, −0.70% and −0.86% (four seeds). That is the same size as here, within noise. The
  page's tick adds 1–2.5% on top (EOS), and meeting every contact on time removes that and no more.

What EVD shows. With every contact met at its exact moment by the engine's own `meet` and `han`, nothing is lost (5e−14), and
nothing is met late or left overlapping over 21 million contacts. The two pressures agree to 0.3%. So the engine's contact
law is exact in a dense fluid once it is met on time. What remains, about −0.8% ± 0.3% against the thermodynamic limit, is
shared with the half tick and is not the contact's. The set-up is the candidate, not shown: a box 49 diameters wide with
hard walls, 1,500–2,000 discs, five seconds of settling from a lattice, and a centre of a quarter of the room. The engine's
`simulateEvents` cannot run this fluid (more than 40 balls go to the tick; every pair is asked at every event; with no
cloth it stops at its first event, since no ball will come to rest). A crowd on exact events needs a scheduler like this
run's: own times, a heap and cells. 17 million events took five minutes.

### Run 2: predictions (written 11 December 2026, after run 1, before run 2; Tom: "proceed")

Is run 1's remainder, about −0.8% ± 0.3%, the set-up's? At η = 0.60, where it was largest, on eight new seeds (31–38),
with the same scheduler and the engine's `meet` and `han`, in three arms:
- A: run 1's set-up (a 100 R box, 1,834 discs, 5 s settling, 20 s measured);
- B: the same box, 20 s settling;
- C: a box 200 R a side (7,487 discs), 5 s settling, its centre square again a quarter of the room.

The reference is read by cubic interpolation of ln Z on Kolafa and Rottner's four nearest rows. On Henderson's curve that
is within 0.001%, where run 1's linear one was 0.09–0.15% high.

- **W1 (the remainder repeats).** A's Z is below the reference by more than 0.4%.
- **W2 (the box).** C's |Z/Z_KR − 1| is under half of A's.
- **W3 (not the settling).** B and A differ by under 0.5 points.

Kill: any outside its bound.

### Run 2: results (12 December 2026; `runs/evd/evd2.mjs`, `runs/evd/run2.txt`)

| arm | box | settling | N | ρ in the centre | Z (wall) against Kolafa–Rottner | centre virial |
| --- | --- | --- | --- | --- | --- | --- |
| A | 100 R | 5 s | 1,834 | 0.7415 | −0.10% ± 0.43 | −0.13% ± 0.30 |
| B | 100 R | 20 s | 1,834 | 0.7416 | −0.29% ± 0.19 | −0.26% ± 0.23 |
| C | 200 R | 5 s | 7,487 | 0.7564 | −2.01% ± 0.33 | −1.62% ± 0.27 |

Energy held to 6e−14 in every run; no contact late.

- **W1 killed.** On new seeds and with the reference read by cubic interpolation, run 1's set-up is 0.10% ± 0.43 low, not
  over 0.4%. Run 1's remainder does not repeat: at this filling it was the interpolation (0.1%) and the seeds' spread.
- **W2 killed, the other way.** The box twice as wide is 2.0% low, nineteen times A's gap, not half of it.
- **W3 holds.** Four times the settling moves the 100 R box by −0.19 points.

Reading. In the 100 R box the hard-disc equation of state is reproduced on exact events within the noise (0.1–0.3%). The
200 R box is low by 2%, by the wall and by the centre's own virial alike, and its centre is 2% denser than the small box's at
the same filling. W3 tested the settling only in the small box: a lattice start in four times the discs, its density across
the box set by the walls, may take longer than 5 s to relax (a profile's relaxation grows with the box). That is a
candidate, not shown; the next run gives the large box the long settling and reads the density across it.

### Run 3: predictions (written 12 December 2026, after run 2, before run 3; Tom: "yes, settle the 200 R box longer")

Run 2's 200 R box was 2.0% ± 0.3 low, its centre 2% denser than the 100 R box's at the same filling. The candidate: the
start is not relaxed in 5 s. The lattice start lays ⌈√N⌉ rows (87 for 7,487 discs, 7,569 places), so its last row lacks
82 discs, a thin strip along one wall, and density evens out across a box by collective diffusion, slower as the box
grows (as its width squared: the 200 R box four times the 100 R box's 5 s). Run 3 plays the 200 R box at η = 0.60 on
eight new seeds (41–48), now by the engine's own `flyEvents` (FLY, checked bit for bit against run 1's scheduler), in two
arms: 5 s settling (run 2's C again) and 40 s; 20 s measured in each. It reads, beside Z, the density in bands by a
centre's distance from the nearest wall line, in diameters: [3, 10), [10, 17), [17, 24.75) and the centre square (24.75 on),
and the centre square's density in the first and second halves of the measured time.

- **X1 (settled, the pressure).** With 40 s settling, Z by the wall is within 0.6% of Kolafa and Rottner (cubic).
- **X2 (settled, flat).** With 40 s settling, the band [10, 17) and the centre square differ in density by under 0.5%.
- **X3 (unsettled, not flat).** With 5 s settling, they differ by over 1%.
- **X4 (unsettled, still moving).** With 5 s settling, the centre square's density changes between the halves of the
  measured time by over 0.3%.

Kill: any outside its bound.

### Run 3: results (12 December 2026; `runs/evd/evd3.mjs`, `runs/evd/run3.txt`; the engine's `flyEvents`)

| settling | ρ in the centre | Z (wall) against Kolafa–Rottner | centre virial | bands [3,10) [10,17) [17,24.75) centre | [10,17) against the centre | centre, second half against first |
| --- | --- | --- | --- | --- | --- | --- |
| 5 s | 0.7576 | −2.64% ± 0.25 | −2.06% ± 0.23 | 0.7526 0.7515 0.7538 0.7576 | −0.80% ± 0.09 | −0.64% ± 0.07 |
| 40 s | 0.7518 | +0.49% ± 0.24 | +0.31% ± 0.22 | 0.7564 0.7525 0.7524 0.7518 | +0.10% ± 0.10 | +0.01% ± 0.05 |

Energy held to 1e−13; no contact late.

- **X1 holds.** Settled 40 s, the 200 R box is +0.49% ± 0.24 from the thermodynamic limit (run 2's 5 s: −2.0%).
- **X2 holds.** Settled, the density is flat to 0.10% ± 0.10 from 10 diameters in to the centre, and still in time.
- **X3 killed.** Unsettled, the band and the centre differ by 0.80% ± 0.09, not over 1%.
- **X4 holds.** Unsettled, the centre's density is still falling, 0.64% ± 0.07 between the halves of the measured time.

Reading. Run 2's large-box shortfall was the start not relaxed: the lattice lays ⌈√N⌉² places for N discs, about 1.1%
denser than the box's mean away from one wall's empty strip, and in a box 98 diameters wide that excess has not spread in 5
s (the centre still dense and thinning, the walls' push below the centre's density). Settled 40 s the box is flat and the
equation of state is reproduced, by the wall and by the centre's virial, within 0.5%. The 100 R box relaxes the same
excess within 5 s (run 2's A and B agree). With runs 2 and 3 no remainder is left against Kolafa and Rottner at η 0.60.
