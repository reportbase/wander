# VSK: the Vicsek flock as SHV in code

9 December 2026. Tom: "What about swarms", then "Yes, Vicsek first". A reproduction (R1598): the Vicsek model's
published transition (Vicsek, Czirók, Ben-Jacob, Cohen and Shochet, *Phys. Rev. Lett.* 75, 1226 (1995); arXiv
cond-mat/0611743, read 9 Dec 2026), run with each heading held as a pair and the noise as a turn composed by tangent
addition in pair form, against the paper's own angle route, the same seeds and sizes.

## The published model and numbers (from the arXiv text)

- N points in a square of side L, periodic; r = 1 the unit, Δt = 1; all speeds v; "the velocities {v_i} of the particles
  were determined simultaneously at each time step" (synchronous); x_i(t + 1) = x_i(t) + v_i(t)Δt.
- θ(t + 1) = ⟨θ(t)⟩_r + Δθ, the average over the particles within r "including particle i", given "by the angle
  arctg[⟨sin θ(t)⟩_r / ⟨cos θ(t)⟩_r]"; Δθ uniform on [−η/2, η/2].
- v = 0.03 for every figure ("in a wide range of the velocities (0.003 < v < 0.3) the actual value of v does not affect
  the results"); ρ = N/L².
- v_a = |Σ v_i| / (N v), the order parameter.
- Fig. 2a: v_a against η at fixed ρ (0.4, per Fig. 3a's caption), N = 40 (L = 3.1), 100 (5), 400 (10), 4000 (31.6),
  10000 (50); errors about 5% near the transition for the two largest, from 5 runs. Fig. 2b: L = 20, η fixed (2.0, per
  Fig. 3b), ρ increased.
- v_a ∼ (η_c(ρ) − η)^β and v_a ∼ (ρ − ρ_c(η))^δ; η_c(L), ρ_c(L) chosen where the log–log plot is straightest;
  **β = 0.45 ± 0.07, δ = 0.35 ± 0.06**; finite-size scaling gives **η_c(∞) = 2.9 ± 0.05 at ρ = 0.4**.

The text's arctg of a quotient is the half-turn ambiguous arctangent; the run takes it as the two-argument atan2, the
only reading under which "the average direction of the velocities" is a direction. When the sums both vanish the angle
route's atan2(0, 0) returns 0, a heading of +x chosen silently (the 0/0 a later comment on the model names). Later work
(Grégoire and Chaté 2004; Chaté, Ginelli, Grégoire and Raynaud 2008) finds the transition discontinuous at larger sizes
and speeds; this run reproduces the 1995 paper at its own sizes and speed, and does not settle that.

## The two routes

- **Angle route** (the paper's): θ held; each step sums sin θ and cos θ over the neighbours, takes atan2, adds a uniform
  angle, moves by (v cos θ, v sin θ).
- **Pair route** (SHV): a heading held as a unit pair (c, s). Each step sums the neighbours' pairs (C, S) (the sum the
  angle route builds and then turns to an angle), divides by √(C² + S²) once, composes the noise turn (p, q) as
  (cp − sq, cq + sp), and moves by v(c, s). The noise turn is drawn as a point uniform in the sector of the unit disc
  |angle| ≤ a, a = η/2, by rejection from the sector's bounding box, tested by one cross product against the bound pair
  (cos a, sin a), then divided by its length: a point uniform in a sector has its angle uniform. The bound pair is the
  writer's (η is given as an angle by the paper): one cos and one sin per η, outside the steps. The 0/0 (C = S = 0) keeps
  the particle's own heading, and is counted.

Uniform noise in the angle is the paper's declared law, kept here; it is not the stage's (an even weight in the slope).
That swap would be another model and is not run.

## Predictions (before any script)

- **V1 calls.** The pair route's steps make no trigonometric call (sin, cos, tan, atan2, asin, acos, atan; counted per
  element on numpy's functions); its whole run makes one cos and one sin per η value. The angle route makes 5 per particle
  per step (sin and cos for the sums, atan2, cos and sin for the move). Killed if any trigonometric call is made inside
  the pair route's steps.
- **V2 the noise's law.** The pair route's turns, read back as angles in the check alone, are uniform on [−η/2, η/2]:
  Kolmogorov–Smirnov p > 0.01 on 10⁶ draws at η = 0.1, 1, 2.9 and 2π. Acceptance a/(2 sin a) for a ≤ π/2 and
  a/(2(1 − cos a)) beyond, within 0.5% (never below ½). Killed if any p ≤ 0.01 or an acceptance is off by more.
- **V3 one step.** Same positions and headings, η = 0, one step: the pair route's headings equal (cos θ′, sin θ′) of the
  angle route's to 10⁻¹⁵ and positions to 10⁻¹⁵ of r, for N = 400 at ρ = 0.4. Killed if any difference exceeds 10⁻¹⁴.
- **V4 the curve (Fig. 2a).** ρ = 0.4, v = 0.03, N = 400 (L = 10) and N = 4000 (L = 31.6), η from 0.5 to 5 in steps of
  0.25 or finer near 3, several seeds a point. On both routes v_a ≥ 0.9 at η = 0.5 and v_a ≤ 0.15 at η = 5 for N = 4000;
  the two routes' v_a agree at every η within three combined standard errors (over seeds), as the same law sampled two
  ways (DRV: a reformulation changes no number). Killed if either bound fails on either route, or more than one η in
  twenty parts by more than three standard errors.
- **V5 the exponent β.** On N = 4000, log v_a against log((η_c(L) − η)/η_c(L)), η_c(L) chosen where the fit is
  straightest, as the paper did: η_c(L) in [2.7, 3.4] and β in [0.38, 0.52] (the published band) on both routes, the two
  β within their fits' combined error. Killed if either falls outside.
- **V6 the density (Fig. 2b).** L = 20, η = 2.0, ρ from 0.1 up: v_a rising with ρ on both routes, the two agreeing as in
  V4; δ from the straightest ρ_c(L) in [0.29, 0.41]. Killed if δ falls outside on either route or the routes part as in V4.
- **V7 the 0/0.** No exact C = S = 0 in any run (a measure-zero event in floats); counted on both routes. Killed if one
  occurs and the routes then part.

Not tested, a reading: the pair route's steps use only arithmetic and square roots, correctly rounded under IEEE 754, so
a run with the same seed plays bit for bit alike on any conforming machine; the angle route's sin, cos and atan2 are not
required to be correctly rounded.

Method: `runs/vsk/` (numpy 2.5.3, scipy 1.18.1 for the periodic neighbour search, `cKDTree` with `boxsize`). Steps,
seeds and the averaging window are recorded with the outputs; v_a is the time average after the transient.

## Results, run 1 (9 December 2026, after the predictions above were committed)

`runs/vsk/`: `vicsek.py` (the two routes), `checks.py` (`checks.txt`; V2, V3), `sweep.py` (`sweep.jsonl`, 478 runs:
N = 400 at 19 η × 5 seeds, 3000 steps of transient and 5000 averaged; N = 4000 at 24 η × 4 seeds, 5000 + 3000; L = 20,
η = 2 at 16 densities × 3 seeds, 3000 + 3000; each on both routes), `analyse.py` (`analyse.txt`). The sweep was stopped by
a restart of the session's machine at 167 runs and resumed from its file (`sweep.log`); no run was repeated or dropped.

- **V1 not killed.** The pair route's steps made no trigonometric call in 239 runs (3.65 × 10⁹ particle-steps); each run
  made one cos and one sin, the writer's bound. The angle route made 3 per particle-step, not the 5 predicted: the move by
  the heading at t (eq. 1) reuses the sums' sin and cos, so only the atan2 is added. The prediction's count for the angle
  route was wrong; its kill condition, on the pair route, was not met.
- **V2 not killed.** KS p 0.531, 0.411, 0.044, 0.014 at η = 0.1, 1, 2.9, 2π (10⁶ draws each); acceptance within 0.03% of
  a/(2 sin a) and a/(2(1 − cos a)); 80 further tests (20 seeds a value, 10⁵ draws) gave 2 below p = 0.05 and none below
  0.01. The first version of the check printed 0.4545 = 1/2.2 as the acceptance at every η: it divided by every point drawn,
  the batches' overshoot included, so it measured the batching (`checks-first-run.txt`); the check now counts the share of
  10⁷ points in the box the same test keeps.
- **V3 not killed.** One noise-free step from the same state: headings within 3.3 × 10⁻¹⁶, positions equal.
- **V4 killed by its letter, at N = 4000.** Both bounds hold on both routes (v_a(0.5) = 0.981 and 0.983; v_a(5) = 0.0215
  and 0.0214). At N = 400 no η parts by more than three standard errors (0 of 19). At N = 4000, 2 of 24 do (η = 2.375,
  z = −3.21; η = 3.375, z = −3.39): more than one in twenty. With 4 seeds a point the standard error is itself poorly known
  (a t with 3 degrees of freedom exceeds 3 about 6% of the time), so the condition as written was loose; it stands as
  killed. Run 2 below asks of the two points with more seeds.
- **V5 killed, on both routes.** The straightness procedure (in `analyse.py`, fixed before the numbers were read: η_c(L)
  scanned over [2.5, 3.8], the points with (η_c − η)/η_c ≤ 0.5, least RMS residual) gives β = 0.157 ± 0.012 at
  η_c(L) = 2.500 (angle) and 0.195 ± 0.019 at 2.735 (pair) for N = 4000; 0.130 for both at N = 400. Far below 0.45 ± 0.07,
  and the angle route's η_c(L) sits on the scan's lower edge: the procedure found no interior straightest line. The curves
  are smooth through the published η_c (v_a ≈ 0.45 at η = 2.9, N = 4000), rounded by the finite size; the paper's choice
  of η_c(L) and fit window is not written in its text, and this procedure does not recover its exponent. The two routes
  fail alike; the failure is the fit's, not the route's.
- **V6 killed, on both routes.** The routes agree at every density (0 of 16 part by three standard errors), but δ comes
  out 0.086 ± 0.007 (angle, ρ_c(L) = 1.19) and 0.069 ± 0.005 (pair, ρ_c(L) = 1.35), far below 0.35 ± 0.06. At L = 20 the
  smallest densities hold 40 to 100 particles, and v_a stays near 0.3 there (clusters moving together in a small box), so
  no density gives v_a near zero to fit from.
- **V7 not killed.** No exact 0/0 on either route in any run.

What this run shows: the Vicsek model held as pairs, with the noise a turn composed by tangent addition, is the same model
(one step equal to 3 × 10⁻¹⁶; v_a against η and ρ the same within the seeds' scatter at 41 of 43 points), and it runs
with no trigonometric call. That is a reproduction of the model, not of the paper's exponents: neither route, through
this fit, gives β = 0.45 or δ = 0.35.

## Run 2: the two points that parted (prediction written after run 1, before run 2)

- **V4b.** N = 4000, ρ = 0.4, η = 2.375 and 3.375, 16 new seeds a route (500–515), 5000 + 3000 steps: the two routes' v_a
  agree within three combined standard errors at both. Killed if either parts by more.

## Results, run 2 (9 December 2026)

`runs/vsk/run2.py` (`run2.jsonl`, `run2.txt`, `run2.log`). **V4b not killed.** η = 2.375: angle 0.6278 (0.0085), pair
0.6393 (0.0121), z = −0.78; η = 3.375: angle 0.3048 (0.0214), pair 0.3259 (0.0136), z = −0.84. A seed's own spread there
is 0.03 to 0.09, so run 1's standard errors from 4 seeds (0.0059 for the angle route at 3.375) were luck of the draw.
The pair route's steps again made no trigonometric call. Run 1's V4 stays killed as written; with 16 seeds the two
points that parted do not.

## Run 3: the engine in JavaScript (predictions written 9 December 2026, before `swarm-engine.js` was run)

Tom: "Proceed", to moving the flock held as pairs into one file shared by wander and games (`swarm-engine.js`, as
`pool-engine.js` is). The file states the model in JavaScript; this run checks it is VSK's model, against `vicsek.py`.
`runs/vsk/engine-check.mjs` loads the file as the games page will (a classic script), `engine-ref.py` gives the Python side.
- **V8. Same model, no noise.** N = 400, L = 10 (ρ = 4), v = 0.03, the bound (1, 0) (η = 0), from one seeded state written
  by Python: after 200 steps of the engine and of `step_angle` with η = 0, every place (mod L) and heading agree within
  1e-9. Killed if any differs by more.
- **V9. The noise is uniform in its turn.** For a = 0.3, 1.0 (η = 2) and 2.5 (past π/2), 200,000 turns drawn by `noise`:
  the turn (measured by the check with one arctangent each, not the engine) passes a KS test against the uniform on
  [−a, a] with p > 0.001, and the share of box points kept is within 1% of a/(2 sin a) (a ≤ π/2) or a/(2(1 − cos a)).
  Killed if any fails.
- **V10. No trigonometric call.** With the bound from `boundOfSlope`, 100 `vicsekStep`s at N = 400 make no call to Math's
  sin, cos, tan, asin, acos, atan, atan2, exp or log (one cosine and one sine for `boundOfTurn`, once, outside the steps).
  Killed if any is called.
- **V11. The same order.** N = 400, L = 10, η = 2: v_a averaged over steps 1000–2000, 8 seeds each, the engine (its own
  seeded generator) against `vicsek.py`'s angle route; they agree within three combined standard errors. Killed if not.

## Results, run 3 (9 December 2026)

`runs/vsk/engine-check.mjs` with `engine-ref.py` (output `engine-check.txt`; 27 s). **V8–V11 not killed.**
- V8: after 200 steps at η = 0 the engine and `step_angle` agree within 1.33 × 10⁻¹⁴ in every place and heading.
- V9: KS p 0.226, 0.111, 0.205 at a = 0.3, 1, 2.5; the share kept 0.50799, 0.59438, 0.69342 against 0.50758, 0.59420,
  0.69400 (within 0.1%).
- V10: no call to Math's sin, cos, tan, asin, acos, atan, atan2, exp or log in 100 steps at N = 400.
- V11: v_a 0.7893 (0.0026) against the angle route's 0.7857 (0.0039), z = 0.78.

`swarm-engine.js` is VSK's model, held as pairs, in the language the games page uses.

*Note, 28 December 2026* (`plans/physics-cold-12.md`): the density of the runs against η is 4, and not 0.4 as V3 to V5
and V4b say: 400 points in a room 10 wide and 4,000 in one 31.6 wide. The 1995 caption prints 0.4, and its own five
sizes give 4 to 4.2. Both routes and the published figure have the same sizes, so no comparison is moved.
