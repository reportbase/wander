# EOS: the hard-disc equation of state on the pool engine's tick

*Plan, predictions and kills written 11 December 2026, before any script (Claude; Tom: "yes, do the search then the
equation of state", to Claude's offer after HAF: elastic discs from area fraction 0.1 to about 0.66, the pressure against the
published hard-disc values). Nothing above the "Runs" line is edited after the run.*

## The question

HAF tested the engine on a dilute gas (area fraction 0.1), where a disc meets another about once in eighty ticks. This
run takes the engine into crowded packings, up to about one contact for every three discs each tick, with gaps a tenth of
a radius. There a fixed tick is at most risk: several contacts of one disc met in turn within a tick, and overlaps carried
from one tick to the next and pushed apart without momentum. The hard-disc equation of state is known to six figures. If
the engine's pressure matches it as the packing closes, the tick holds in a dense fluid. Where it does not, the density at
which it parts is the engine's limit.

## Known beforehand

- Kolafa and Rottner 2006 (Mol. Phys., DOI 10.1080/00268970600967963; arXiv cond-mat/0608356), Table 1: molecular dynamics
  of hard discs, N up to 50,000, corrected to the thermodynamic limit. Z = pA/(NkT) against ρ = Nσ²/A (area fraction
  η = πρ/4): 0.40 → 2.1514393, 0.45 → 2.4276680, 0.50 → 2.7601235, 0.55 → 3.1647878, 0.60 → 3.663691, 0.65 → 4.287926,
  0.70 → 5.082362, 0.75 → 6.113391, 0.80 → 7.476491, 0.83 → 8.494891, 0.84 → 8.866011, 0.85 → 9.245785, 0.86 → 9.621609,
  0.87 → 9.96782 (standard errors 5e−6 to 1.3e−4). The fluid ends near ρ = 0.89 (the hexatic).
- Henderson 1975 (Mol. Phys. 30, 971): Z = (1 + η²/8)/(1 − η)², used below ρ = 0.40, where it is within 0.1% of the
  virial series.
- The contact theorem: on a flat hard wall the pressure is kT times the density of centres at contact. It is exact in
  equilibrium, so the push the walls take per unit length is the fluid's pressure.
- The virial in a box: with the walls at the line the centres reach, the region the centres may occupy has area A and
  ∮ r·n dl = 2A, so pA = NkT + (1/2t)Σσ|J| over the pair contacts, exactly. Here J is a contact's impulse and t the time.
  Locally, over a central region of area A_c holding n_c centres: p = n_c kT + (1/2tA_c)Σσ|J|, over contacts whose point
  of touching lies in it.
- POL runs 11–18 (`plans/pol-plan.md`): the engine's gas at area fraction 0.15 matched Enskog's contact rate to 0.1% and
  Henderson's S(0). HAF: its contact is exact and its tick not the cause of anything at 0.1.

## Set-up

A copy of `pool-engine.js`'s text, in a separate context. As in HAF: no pockets, cloth, grip and spin wear 0, the cushion
met at the equator, elastic and frictionless (`RATIO.cushH = 1`, `E_RAIL = 1`, `MU_RAIL = 0`, `muB = 0`), and here
`E_BALL = 1`. The page's top, R = 0.45, a tick of 1/240. A square table 100 R a side, so the centres' room is 98 R a side.
Five fillings, the area fraction η of that room 0.10, 0.30, 0.50, 0.60 and 0.66: N = 306, 917, 1,528, 1,834 and 2,017.
The discs start on a square lattice filling the room (the densest has gaps of 0.18 R), each nudged by up to a tenth of the
gap, with velocities Gaussian at 4 units a second each way and the mean taken off. A square lattice is unstable and melts.
Each filling runs 5 s to settle, then 20 s measured (4,800 ticks). Two seeds each.

Measured over the 20 s:
- T = ⟨v²⟩/2 a disc (m = 1; kT per degree of freedom).
- The wall pressure p_w: each wall contact turns the normal motion v_n into −v_n, giving the wall 2|v_n|. Summed, it is
  divided by the four walls' length, 4 × 98 R, and by t.
- The centre region: the middle square of side 49 R (a quarter of the room). Its density n_c is the time-mean count of
  centres in it over its area. Its local virial pressure is p_c = n_c T + Σσ|J|/(2tA_c), over pair contacts whose point
  of touching lies in it, with |J| = |Δv| of one disc at the contact.
- Z = p_w/(n_c T), compared at ρ_c = n_c σ² (σ = 2R) with Kolafa and Rottner (ln Z interpolated linearly in ρ between
  their rows; Henderson below ρ = 0.40).

## Predictions

- **E1 (nothing lost).** At every filling, |T(end)/T(start) − 1| < 1e−9.
- **E2 (two pressures, one fluid).** At every filling, p_w and p_c agree within 1.5% (pooled over the two seeds).
- **E3 (the equation of state, a reproduction).** Z against the reference within 1% at η = 0.10, 0.30 and 0.50, and
  within 2% at 0.60 and 0.66.
- **E4 (the tick's own measure).** Of the logged contacts, those with no moment of contact found inside the tick (an
  overlap carried over and pushed apart without momentum) are under 0.1% at η ≤ 0.50. At 0.60 and 0.66 this is recorded,
  not predicted.

Kill: any of E1–E4 outside its bound. A fault in a check (not in the engine) is corrected with the first output kept as
`run1_first.txt`; the predictions stay as written.

## Runs

### Run 1 (11 December 2026; `runs/eos/eos.mjs`, `runs/eos/run1.txt`)

The check had two faults, corrected in turn. The first output (`run1_first.txt`) read the walls' push over their whole
length. The contact theorem is a flat wall's, and the corners, where two walls meet, hold more centres at contact, so the
wall pressure stood 0.7–1.5% above the centre's virial at every filling. The push is now read on the middle half of each
wall. The second output (`run1_second.txt`) counted a contact as carried over when `respond` gave no `hvC`, but `respond`
sets it on the overlap path too (to h + v), so it counted nothing. A carried contact is now a hit whose hvC is not 1. The
predictions are unchanged.

| η (set) | N | ρ_c | Z wall | Z centre virial | reference | wall − ref | carried over | contacts per disc per tick |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.10 | 306 | 0.1268 | 1.2218 | 1.2382 | 1.2350 (H) | −1.07% | 0.25% | 0.009 |
| 0.30 | 917 | 0.3715 | 2.0270 | 2.0264 | 2.0151 (H) | +0.59% | 1.43% | 0.043 |
| 0.50 | 1,529 | 0.6221 | 3.8892 | 3.8680 | 3.9279 (KR) | −0.98% | 4.03% | 0.119 |
| 0.60 | 1,834 | 0.7432 | 5.8626 | 5.8615 | 5.9617 (KR) | −1.66% | 6.81% | 0.200 |
| 0.66 | 2,018 | 0.8116 | 7.7930 | 7.8051 | 7.8549 (KR) | −0.79% | 9.34% | 0.277 |

- **E1 killed.** At η = 0.66, |T(end)/T(start) − 1| = 2.7e−8 on one seed; every other filling was under 1e−13. Traced, as a
  reading: one contact in about 2.7 million, at tick 3,368 of seed 1. Its moment of contact was exactly one tick back. Each
  disc works that moment out in its own frame. B's rounding put it at the tick and took the exact path; A's put it just past
  and took the overlap path, which responds along the present line of centres. The two were pushed along lines that differ,
  and the pair lost 2.8e−5 of its energy and some momentum. This is an asymmetry in `respond` at τ = tick, in the engine.
- **E2 holds.** The wall and the centre virial agree within 1.35% (η = 0.10), and within 0.55% from 0.30 up.
- **E3 killed.** At η = 0.10 the wall's Z is 1.07% under Henderson, where the centre virial is 0.26% over. Twenty seconds on
  two seeds put few contacts on the walls' middle halves, and the plan did not estimate the noise. From 0.30 to 0.66 the
  wall is within 0.59%, 0.98%, 1.66% and 0.79% (the last two inside E3's 2%). The dense three are all low.
- **E4 killed.** The share of contacts carried over is 0.25% at η = 0.10, 1.43% at 0.30 and 4.03% at 0.50, rising to 9.34%
  at 0.66, against a bound of 0.1%. The likely cause is one disc meeting two in a tick: the second contact is traced back
  with the velocity the first gave it, its moment of touching falls outside the tick, and the overlap is pushed apart in
  place. Momentum and energy still hold, since both sides take the present line. That is a reading, not shown.

Correction to HAF: its run 2 reading "none was an overlap carried over" used the same faulty test. Read again with the
corrected one (`runs/haf/haf2-carried.mjs`, `run2-carried.txt`), 0.16% (e = 0.9) and 0.15% (e = 0.95) of contacts were
carried over. HAF's conclusions rest on run 4 (the tick halved) and stand.

### Run 2: predictions (written 11 December 2026, after run 1, before run 2)

Is the dense shortfall the tick's? The same set-up at η = 0.50, 0.60 and 0.66, four new seeds (11–14), once at four
substeps a frame and once at eight (`RATIO.sub = 8`, the tick halved), the same starts in both. η = 0.10 is run again on
eight new seeds (21–28) at four substeps, measured 40 s, to read its noise.

- **E5 (carried, by the tick).** At each of the three, the share carried over at eight substeps is under 0.6 of the share at
  four (a share set by contacts within one tick falls about as the tick does).
- **E6 (the shortfall, by the tick).** At each of the three, |Z_wall/Z_KR − 1| at eight substeps is under 0.6 of the same
  at four. Kill if it is not, at any of them.
- **E7 (the dilute point).** At η = 0.10, Z_wall within 1% of Henderson, with the seeds' standard error reported.

### Run 2 (11 December 2026; `runs/eos/eos2.mjs`, `runs/eos/run2.txt`)

| η | substeps | ρ_c | Z wall − KR | seeds' standard error | carried over |
| --- | --- | --- | --- | --- | --- |
| 0.50 | 4 | 0.6224 | −1.38% | 0.74% | 3.99% |
| 0.50 | 8 | 0.6199 | −0.23% | 0.44% | 2.03% |
| 0.60 | 4 | 0.7415 | −1.27% | 1.15% | 6.82% |
| 0.60 | 8 | 0.7423 | −0.70% | 0.24% | 3.50% |
| 0.66 | 4 | 0.8150 | −2.45% | 0.35% | 9.31% |
| 0.66 | 8 | 0.8138 | −0.86% | 0.40% | 4.86% |
| 0.10 | 4 (8 seeds, 40 s) | 0.1271 | −0.43% (Henderson) | 0.76% | 0.33% |

- **E5 holds.** The share carried over at eight substeps is 0.509, 0.513 and 0.522 of the share at four: it goes as the
  tick.
- **E6 holds.** |d| at eight substeps is 0.170, 0.546 and 0.353 of that at four. At η = 0.60 the four-substep seeds scatter
  (standard error 1.15%), so that ratio is loose.
- **E7 holds.** −0.43% ± 0.76% at η = 0.10: run 1's −1.07% there was noise, as read.
- Energy held to 1e−13 at every filling on these seeds. Run 1's 2.7e−8 was a single contact at τ = tick.

### What EOS shows

The pool engine carries the hard-disc fluid's equation of state from area fraction 0.1 to 0.64, against Kolafa and
Rottner's molecular dynamics, with energy held to 1e−13. That is a reproduction. At the page's tick, Z is low by up to 2.5%
at the densest fluid. The shortfall goes with the tick: halving the tick halves the contacts met after their moment (4% to
2% at η 0.50, 9% to 5% at 0.66) and brings Z to within 0.2–0.9%. The fixed tick's limit is now measured. It meets a disc's
second contact in a tick late when that disc has already been struck, about 0.1 to 0.35 of contacts per disc per tick,
and pushes the overlap apart in place. It keeps momentum and energy, and loses a little of the pressure. That is enough
for the games, whose tables are far from 0.6. A dense physics test on the engine should halve the tick or use the event
integrator (`useEvents`), and name which.

Two things found in the engine, recorded and not changed here:
- `respond`'s boundary at τ = tick is decided by each disc's own rounding. One contact in about 2.7 million at η 0.66 was
  met as exact by one disc and as an overlap by the other, pushed along two lines, and lost 2.8e−5 of the pair's energy
  (E1, run 1). Computing τ once for the pair, or letting both sides take the same path, would close it.
- The overlap path's `hvC` reports h + v, not nothing. Any reading of "carried" contacts must test hvC against 1 (HAF's
  and EOS's first test did not).

### The engine's edge closed (11 December 2026; Tom: "yes, do the engine fix")

`respond` now takes the pair's first ball's path (`want`: exact or overlap, and its τ), and the second ball uses it only
where its own rounding would have taken the other path. Every other contact is computed as before. The checks:
- the reference shots on both integrators (`runs/psv/check.mjs`) give records identical to the engine before the change;
- `scaleTest(4, refShots())` is bit for bit on both;
- run 1's densest filling, both seeds (`runs/eos/eos-fix-check.mjs`): |T(end)/T(start) − 1| is 8.8e−14, where it was 2.7e−8,
  with no tick's energy jumping.
