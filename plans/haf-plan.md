# HAF: Haff's law on the pool engine's own tick

*Plan, predictions and kills written 11 December 2026, before any script (Claude; Tom: "yes, do the Haff run", to Claude's
offer after "the pool engine does seem general purpose": test the engine on a known result of physics, a gas of inelastic
discs cooling as Haff 1983 says). Nothing above the "Runs" line is edited after the run.*

## The question

The pool engine has carried every table game, the Gas, Gravity and Charge labs, and Demolition. That shows it runs; it does
not show its contact keeps physics honest over many contacts. A cooling granular gas is the textbook test: smooth discs,
restitution e, no cloth, no friction, no gravity. Every number lost is lost in contacts, so the gas's temperature tells
whether the engine's contact (`meet`, `respond`: contact read at h + v = 1, the line of centres held as a pair, the moment
of contact found back inside the tick) and its fixed-step tick (`own`, `pairs`, the grid above 40 balls) lose what a
collision law says, no more and no less, over some hundred thousand contacts.

## Known beforehand

- Haff 1983 (J. Fluid Mech. 134, 401): a homogeneous gas of inelastic grains cools as T(t) = T₀/(1 + t/τ)².
- In d dimensions, with molecular chaos, a contact of normal closing speed g_n loses (m/4)(1 − e²)g_n², and the
  per-particle contact rate is Enskog's ω. Worked here for d = 2 (discs of diameter σ = 2R, centres' number density n,
  T = m⟨v²⟩/2 per disc): ω₀ = 2√π σ n g(σ) √(T/m), and dT/dt = −(1 − e²)(ω/2)T, so 1/τ = (1 − e²)ω₀/4, the general
  (1 − e²)ω₀/(2d). Per contact per disc, c: d ln T / dc = −(1 − e²)/2, the general (1 − e²)/d, with no σ, n or g(σ).
- g(σ) for hard discs: Henderson 1975 (Mol. Phys. 30, 971), g = (1 − 7φ/16)/(1 − φ)².
- The velocity distribution's departure from Gaussian, a₂ (van Noije and Ernst 1998, Granular Matter 1, 57): in d = 2 about
  −0.027 at e = 0.9 and −0.019 at e = 0.95; it moves the rate by (1 + 3a₂/16) and the per-contact loss by well under 1%.
- The homogeneous state is unstable to shear and clusters past a box of some tens of mean free paths at e near 0.9
  (Goldhirsch and Zanetti 1993); walls damp it.
- MRB (`plans/mrb-plan.md`, runs 1–2, physics paper §10): 500 smooth spheres in 3D, event-driven, contact at h + v = 1:
  −d ln T per contact per marble (1 − e²)/3 to 0.8% wherever the gas stayed even, the clock drifting near the instability.
  That was MRB's own integrator, not the pool engine's fixed tick; this run asks the same of the engine every game uses.

## Set-up

A copy of `pool-engine.js`'s text, run in a separate context; nothing in `pool-engine.js` is changed. On the copy: a square
table 120 R a side with no pockets (`withTable`-style `setTable({ pockets: 'none' })`); the cloth's drag, grip and spin wear
0; the grip between balls 0 (`muB = 0`, smooth discs); the cushion met at the equator (`RATIO.cushH = 1`, so Han's contact is
square) with restitution 1 and no friction, so the walls take nothing; ball restitution `E_BALL = e`. The page's top
(R = 0.45, a tick 1/240 of the time unit the page counts in seconds, `FRAME/SUB`). N = 443 discs placed at random without
overlap: area fraction φ = 0.0999 of the centres' room (118 R a side), n = 0.15711, g(σ) = 1.18045. Velocities drawn
Gaussian (Marsaglia's polar pairs), 4 units a second each way, the mean taken off. Then ω₀ = 2.3669 a second and the mean
free path 2.12 units (4.7 R; the box about 25 of them); a disc moves about 0.05 R a tick. Four seeds for each e. The engine's
own tick runs: `own(B, h)` then `pairs(B, log)` each tick, contacts counted where `meet` logs one.

τ predicted: e = 0.9, 8.895 s; e = 0.95, 17.33 s. Each run lasts 4τ of its own e.

## Predictions

- **H1 (control, nothing lost).** e = 1, four seeds, 8.895 s each: |T(end)/T₀ − 1| < 1e-9.
- **H2 (Enskog's rate).** In the e = 1 runs, contacts per disc per second (two per logged contact, over N and the time)
  within 5% of ω₀ = 2.3669.
- **H3 (Haff's law per contact, a reproduction).** For e = 0.9 and 0.95, pooled over the seeds, the least-squares slope of
  ln T against contacts per disc c, over the whole run, is −(1 − e²)/2 within 1% (−0.095 and −0.04875).
- **H4 (Haff's law by the clock, a reproduction).** For e = 0.9 and 0.95, pooled, √(T₀/T) at t = τ, 2τ and 4τ is 2, 3 and 5,
  each within 5%.
- **H5 (the exponent).** The slope of ln T against ln(1 + t/τ) over [τ, 4τ], pooled, is −2 within 0.1.

Kill: any of H1–H5 outside its bound. A fault in a check (not in the engine) is corrected with the first output kept as
`run1_first.txt`; the predictions stay as written.

## Runs
