# PTA: someone else's pool engine sorted by read, write and blueprint

4 Dec 2026. SPN R1447. Tom: "The pool engine may be our best original evidence for the thesis.", then "Yes", to
Claude's proposal: sort an engine we did not write, with the predictions committed before reading it.

## The question

ENG (`plans/eng-plan.md`) audited our own trick-shot engine and found the physics needed no trigonometry, decided
contact on a sum of shares, and needed the blueprint (the dual hemispherical vantage held as a frame) only in the world
frame, the shared tick and the integrator; run 2 took the referee's two other jobs (the stop, the order of contacts)
off it. But that engine was built by us, with the thesis in mind, so the sorting was not blind. The test that can fail
is on someone else's design: does pooltool, written for pool and not for this thesis, sort the same way? Where it does
not, is the difference a choice of writing (an angle that is only a direction in an angle's dress, a test multiplied
out) or a real need of the blueprint the thesis did not place?

## The engine

pooltool (Evan Kiefl; Apache-2.0), version 0.6.0, the latest on PyPI on 4 Dec 2026:
`pooltool_billiards-0.6.0-py3-none-any.whl`, sha256
`c47a46aeeeac6eea645e5c1610211ce0f0ae350e4b77909b8dd55b66e77b3bd5`. Not committed. The physics audited: everything
under `pooltool/physics/` and `pooltool/evolution/` (the event-based simulation and its solvers); the layouts, the
interface, rendering and file formats are outside it.

**Known beforehand, stated so it is not mistaken for a prediction.**
- From CUE (`plans/cue-plan.md`, 11 Oct): I read `physics/resolve/ball_ball/friction.py` (the ball–ball grip fit) and
  pooltool's statement of Han's (2005) cushion model, and know its default cushion is Stronge's compliant contact.
- From general knowledge (not checked in this source): pooltool is event-based, after Leckie and Greenspan: it computes
  when the next event happens (a ball–ball or ball–cushion contact, a pocket, a change of motion state: sliding to
  rolling to spinning to stationary) by solving polynomials in time, advances every ball to that time in closed form, and
  resolves the event. Ball–ball contact times come from a quartic.
- Our engine is a fixed tick; pooltool is not. So ENG's E2 (trig calls constant per shot) and its run 2 (stop and order
  taken off) do not carry over as they stood; the predictions below are rewritten for an event engine.

## Predictions (committed before opening any file of the 0.6.0 source other than those named above)

- **A1 (angles are directions in an angle's dress).** Trigonometric calls occur inside pooltool's physics (unlike ours),
  most in resolving contacts: turning into a frame along the line of centres or the cushion, and back. Prediction: every
  angle the physics computes is consumed only as the argument of cos, sin or a rotation built from them (a direction
  written as an angle), or is a fixed geometric constant of the table or cushion. *Killed* by an angle value that enters a
  decision (compared against a threshold) or an amount otherwise than through its cos or sin, outside the cushion's
  contact-height geometry and the cue's aim (which, as in ENG, is where a person gives an angle).
- **A2 (contact is the share test).** The condition that two balls touch, and that a ball meets a cushion or a pocket, is
  the share test or that test multiplied out: |d| = r_a + r_b (h + v = 1), a gap equal to r, a distance to a pocket's
  centre against its radius. *Killed* by a contact condition not equivalent to one of these (one that changes its outcome
  when the world is scaled with the balls).
- **A3 (the time of contact is the blueprint's).** The time of an event is found as a root in time of a polynomial
  whose coefficients are world coordinates and velocities, over every pair at once. So the event engine needs, beyond
  ENG's frame and integrator: a shared clock, and a choice of the next event as the least time over all candidate
  events (a decision over all balls, the referee's). *Killed* if the next event is chosen otherwise than as a global
  least time (for example per ball, on its own clock).
- **A4 (the stop and the order are still the referee's).** The simulation ends when every ball is stationary (a test over
  all balls), and events found at the same time are put in some order (a tie rule, or one at a time). *Killed* if either
  is absent (the end set otherwise, or simultaneous events resolved together by design).
- **A5 (writes).** The constants are amounts in SI units (metres, kilograms, seconds): radius, mass, the cloth's sliding,
  rolling and spinning friction, g, the cushion's restitution and friction, the ball–ball fit's constants. The changes of
  motion state are decided by times computed from them (a write deciding, as ENG's sliding/rolling switch). Measured, not
  a kill: which constants enter a decision and which only an update; and any absolute tolerance (a length or a time not
  scaled by the ball's radius), each listed.
- **A6 (Froude scale test, dynamic; the one that can fail in the numbers).** Twenty seeded shots on pooltool's default
  table, run as given and with every length scaled by k = 4 (radius, table, pockets, cushion height, positions), speeds
  by √k and spins by 1/√k, g, masses' ratios and the dimensionless friction coefficients unchanged. If every length in the
  physics is carried with the ball's radius, each scaled shot is the original drawn k times larger: the same sequence of
  events (which balls, which cushions, which pockets, in order) and positions at each event k times the original's to
  10⁻⁶ relative. *Killed* if the event sequence differs in more than 2 of the 20 shots. Where it differs, the source of
  the difference (a constant in metres not scaled, an absolute tolerance, a friction law with a dimension) is named: that
  is where the engine carries a unit into the physics that a read would not.

## What this does not test

Whether pooltool is right about pool (its authors' business, and CUE's for the grip and the cushion); whether nature
works this way (R261); whether either engine is better (R950: they agree where both apply). Classical in every part; the
sorting is ours (R1062).

## Runs

### Run 1 (4 Dec 2026; the static read of pooltool 0.6.0's `physics/`, `evolution/` and `ptmath/` after the predictions above were pushed; `runs/pta/pta.py`, outputs `runs/pta/pta-run1-asis.txt`, `-dimless.txt`, `-all.txt`)

Installed in a separate virtual environment, the wheel with `--no-deps` and its dependencies by hand: the wheel pins
`panda3d==1.11.0.dev3702`, which PyPI does not have, so Panda3D 1.10.16 (used for rendering only, outside the physics);
numpy 2.3.5, numba 0.62.1, scipy 1.18.1, Python 3.13. The default resolver: ball–ball `FrictionalInelastic` with
Alciatore's friction (a 0.009951, b 0.108, c 1.088), cushions Stronge's compliant model (ω ratio 1.8), the instantaneous
point cue strike with squirt, the canonical pocket and transitions; quartic roots by the numba solver.

A1 killed, A2–A4 not killed, A5 measured, A6 killed in its letter, its source named exactly.

- **A1 killed, in its letter.** Most angles are as predicted: a velocity's heading `phi = angle(v)` is used only through
  `cos phi`, `sin phi` to build the motion's coefficients (`solve.py`, every collision-time function); the frame turn in
  the ball–ball resolver, `theta = angle(r2 − r1)`, only through `coordinate_rotation`; fixed quarter turns; Han's cushion
  angle `arcsin(h/R − 1)` the cushion's contact height; the cue's φ, θ and the squirt angle the aim. But the ball–ball
  prefilter (`skip_ball_ball_collision`, `solve.py` lines 57–58 and 75–76) compares an angle against a threshold:
  `arccos(û_d·û_v) > π/2 − acos((R₁ + R₂)/d)` skips the pair. That is the decision my A1 said would kill it. In content it
  is the share test: the threshold is asin((R₁ + R₂)/d), so the skip is sin α > (R₁ + R₂)/d, the miss distance d·sin α
  against the sum of the radii, a contact test written in angles. Two more angle comparisons, outside the physics proper:
  the numba quartic solver's Viète branch (`theta < π/2` chooses a cosine formula for a cubic's root, numerics), and
  Stronge's cushion phases (ω·t compared against the half period, `tau <= 1`), which are clock times written as phases.
  Han's `get_ball_cushion_friction` computes an angle and does not use it.
- **A2 not killed.** Every contact condition is the share test multiplied out: ball–ball `|Δr(t)|² − 4R² = 0` (the
  quartic's constant term, one R for both balls), a linear cushion `n·r(t) + l₀ ± R|n| = 0`, a circular cushion
  `|r(t) − c| = r + R`, a pocket `|r(t) − c| = r`.
- **A3 not killed.** Each event's time is the least positive real root in time of a polynomial whose coefficients are
  world coordinates, velocities and the cloth's deceleration (`ball_ball_collision_coeffs` and its kin); the next event is
  the least time over every candidate (`get_next_event`: `min(event.time for event in candidates)`), a choice made over all
  balls on one shared clock.
- **A4 not killed.** The shot ends when the next event's time is infinite (no ball has a transition or a collision left,
  so every ball is stationary or pocketed, a test over all of them), or at `t_final` or `max_events` if given. Events at
  the same time are taken one at a time, ordered by a priority tier and then by energy, highest first
  (`get_event_priority`): the order is the referee's, and decided on an amount.
- **A5, measured.** The amounts carried in, in SI units: the ball's m (kg), R (m), u_s, u_r, u_b, e_b, e_c, f_c
  (dimensionless), g (m/s²), and `u_sp_proportionality` (per metre: u_sp = 10·(2/5)/9 · R, so the spin about the
  vertical decays at 5·u_sp·g/2R, a fixed angular deceleration whatever the ball's size); Alciatore's grip
  u_b = a + b·e^(−c·v) with c in seconds per metre; the cue's M, end mass and lengths; the pocket's depth; the cushion's
  ω ratio. Tolerances: `MIN_DIST` = 10⁻⁶ m, the gap left between two balls or a ball and a cushion after every contact
  (`make_kiss`), with a fallback when the correction exceeds 5·MIN_DIST (a decision on an absolute length); `EPS` =
  100 × machine epsilon on root times and speeds; the root solver's atol 10⁻⁹ and rtol 10⁻³; the transitions' 10⁻¹²
  (asserts). Entering decisions: the transition times (sliding to rolling and so on, computed from u_s, u_r, u_sp, g and
  R), MIN_DIST's fallback, EPS's cut on root times, and Alciatore's grip through the slip-or-stick choice in the
  resolver.
- **A6 killed.** As the engine has them, 19 of the 20 scaled shots part from the originals, most within the first ten
  events; the one that keeps its order is off by 4% of a table length. So the engine carries units into its physics.
  Where (post hoc, by scaling the suspects in turn, `pta.py dimless` and `pta.py all`):
  - Alciatore's c (s/m) scaled by 1/√k and `u_sp_proportionality` (1/m) by 1/k: 18 of 20 keep their order, the rest
    differing late; positions still off by 10⁻⁵ to 10⁻² of a table length, starting at the first ball–ball contact.
  - `MIN_DIST` scaled by k as well: **all 20 shots are the same game bitwise**, every event in the same order, every
    position exactly k times and every time exactly √k times the original's (0.0 difference; k = 4 is a power of two,
    so the scaling is exact in floating point).

  So pooltool's physics carries a unit in exactly three places: a grip that depends on a speed in metres per second, a
  spin friction set per metre of radius, and a contact spacer of a micrometre. Everything else in it is unmoved by the
  scale.

## What the run shows (post hoc, Claude's reading, not ruled)

- **Contact is the share test here too.** An engine written for pool, not for the thesis, decides every contact by
  distance against the sum of the radii (A2), as ENG found in ours; even its one angle comparison is that test in an
  angle's dress.
- **The god's-eye view is where the thesis put it, and more of it.** The event engine's next event is a least time over
  all balls on one clock, and simultaneous events are ordered by energy: the referee's jobs ENG found in our engine (the
  stop, the order) are built into this one's structure, and the time of contact is found in world coordinates on the
  shared clock (A3, A4). Our engine's run 2 took the stop and the order off; here they are the method.
- **Where a unit enters, it is in the amounts.** The three things that carry a unit are a measured friction law (the
  grip's speed dependence, from Alciatore's fit to real balls), a modelling choice for spin friction (proportional to the
  radius), and a numerical spacer. The first two are the world's amounts written in (real pool's grip does depend on how
  fast the surfaces slide, in metres per second); the third is the referee's bookkeeping. The geometry of the engine,
  everything that decides where and which way, scales exactly once they are scaled.
- **What this does and does not show.** It shows the sorting holds on a third party's design: contacts read as shares,
  the frame and clock and next-event choice the god's-eye view's, units only in a few named amounts. It does not show
  that pool, or nature, works this way; and pooltool's authors made none of these choices for this reason. Classical
  throughout (event-driven simulation after Leckie and Greenspan, Froude scaling).
