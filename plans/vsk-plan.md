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
