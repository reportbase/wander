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
