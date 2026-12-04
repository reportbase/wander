# MJA: the read/write sorting on MuJoCo, a stepped engine nobody wrote for pool

4 Dec 2026, SPN R1448. Tom: "Proceed", to Claude's recommendation after PTA: put the same audit to a general
rigid-body engine, built on a fixed time step and a constraint solver, not on exact event times.

## The question

ENG sorted our own pool engine into reads, writes and the blueprint's (the referee's) parts; PTA put the same sorting
blind to pooltool 0.6.0, an event engine written for pool. Both are event-like and pool-shaped. Does the sorting say
anything about an engine built a different way? MuJoCo steps every body together on one fixed tick, finds contacts as
signed distances, and resolves all of them at once as soft constraints in an optimization. If the sorting only described
engines like ours, it should have nothing to say here, or say it wrongly.

## The engine

MuJoCo 4.1.0 (Apache-2.0, Google DeepMind), the PyPI wheel `mujoco-4.1.0-py3-none-any.whl`,
sha256 eda027b90442bbd786862f7a2d6125162712ea2a5066228413678c3ed02b359b, in a venv (not committed). Its C source is
read from github.com/google-deepmind/mujoco at the tag matching 4.1.0, after these predictions are committed.

## Known beforehand (from memory of MuJoCo's documentation, not from reading the source for this run)

- Orientations are unit quaternions; the step integrates them by a turn of |ω|·h.
- Contacts come from collision detection as a signed distance `dist` between geoms, active when `dist < margin`
  (`margin`, `gap` in metres).
- Contacts are soft constraints: `solref` (a time constant in seconds and a damping ratio) and `solimp` (dimensionless
  impedances and a `width` in metres); the solver (Newton by default, CG, PGS) minimizes one convex cost over all
  constraints at once, to a tolerance and an iteration cap.
- `timestep` in seconds (0.002 by default), `gravity` in m/s², masses from `density` (kg/m³) and volume.
- Torsional and rolling friction coefficients (condim 4, 6) carry a length; sliding friction is a pure number.
- There is no event time and no stop: the caller steps as long as it likes.

PTA's result is known: pooltool's units entered in three named amounts (Alciatore's grip constant, the spin
proportionality, a 10⁻⁶ m spacer); with them scaled, twenty Froude-scaled shots were bitwise the same game.

## The scene

A pool-like table in MuJoCo: a plane, seven spheres of radius R = 0.028575 m and density giving 0.17 kg, condim 3,
sliding friction 0.2 between ball and table, 0.05 between balls; no cue: the cue ball is given a velocity (1–4 m/s,
seeded aim at an object ball ±4°) and a spin (±0.3 of rolling about two axes); 20 seeded shots, rng seed 20261204,
each run 2 s of simulated time. The table's cushions are four boxes. Positions compared as a fraction of the table
length L = 2.54 m.

## Predictions (committed before the source is read and before any run)

- **B1 (angles).** No angle is compared or computed in finding or resolving contacts between spheres, spheres and a
  plane, or spheres and boxes. The only trigonometric calls in a stepped game of spheres are in the quaternion's
  integration (sin and cos of |ω|h/2), a turn written as an angle, and in setting up the model (not per step).
- **B2 (contact).** Sphere–sphere contact is the signed distance |Δr| − (R₁ + R₂) against `margin`: with margin 0
  it is the share test multiplied out ((R₁ + R₂)/|Δr| ≥ 1), but kept as a distance in metres with a square root taken,
  not as a share. Killed in its letter if contact is decided otherwise (for example by a squared distance or a
  support-function search) for spheres.
- **B3 (clock and order).** One fixed tick for every body, no event times; the next state is the blueprint's whole
  step. Contacts are resolved together, so unlike pooltool no energy order is imposed. Measured: the same 20 shots with
  the bodies declared in reverse order end, after 1 s, within 10⁻⁶ L of the original under the Newton solver on at
  least 18 of 20; under PGS (sweeps contact by contact, so order-dependent) more of them part by more than 10⁻⁶ L than
  under Newton.
- **B4 (stop).** `mj_step` contains no test that ends a simulation; there is no "all balls at rest". The stop is
  wholly the caller's.
- **B5 (the writes).** The amounts in a unit the step reads are: `timestep`, `gravity`, `density` (or masses and
  inertias), `margin`, `gap`, `solref`'s time constant, `solimp`'s width, the rolling and torsional friction
  coefficients, and any hard-coded length or time in the source. The source is searched for the last.
- **B6 (the scale test).** Froude scaling by k = 4 (lengths ×4, times and the tick ×2, speeds ×2, spins ÷2, gravity
  and density unchanged, so masses ×64). (a) Scaling only the geometry, positions and velocities (tick, solref and
  solimp at defaults): at least 18 of 20 shots part by more than 10⁻⁶ L after 2 s. (b) Also scaling every amount listed
  in B5 by its dimension: all 20 the same game to 10⁻⁹ L. Bitwise equality is not predicted (the solver's tolerance
  and its fixed constants such as mjMINVAL may not scale). Killed if (b) leaves a shot apart by more than 10⁻⁹ L.

## What the run will be

`runs/mja/mja.py asis|scaled|order` (the venv's Python, `-I`), and a reading of the C source for B1, B2, B4, B5
(the files and lines quoted in the record). Outputs to `runs/mja/`.

## Runs

### Run 1 (4 Dec 2026; `runs/mja/mja.py`, outputs `runs/mja/mja-run1-{asis,scaled,order}.txt`; the C source read at tag
4.1.0 after the plan was committed)

18 of the 20 shots move two balls or more (a contact made); two move only the cue ball.

- **B1 not killed.** In a stepped game of spheres, a plane and boxes, the only trigonometric call per step is in
  `mju_quatIntegrate` (`engine_util_spatial.c:272`, called from `mj_integratePos`, `engine_support.c:710`), through
  `mji_axisAngle2Quat` (`engine_inline.h`): sin and cos of |ω|h/2, a turn written as an angle. `mjraw_SphereSphere`,
  `mjraw_PlaneSphere` and `mjraw_SphereBox` call none; the solver none. The engine's other trig calls are actuators,
  flex and cable elasticity, sensors, camera set-up and model compilation, none in this scene's step.
- **B2 killed in its letter.** Sphere–sphere contact is decided by the squared distance, `cdist_sqr > min_dist²` with
  `min_dist = margin + R₁ + R₂` (`engine_collision_primitive.c:268–276`): the share test multiplied out with no root,
  as in pooltool; the square root is taken only afterwards, for the depth `dist`. Sphere–plane is a dot product against
  `margin + R` (linear: the share test with a plane, multiplied out); sphere–box takes a root (the distance to the
  box's clamped point) and compares it less the radius with `margin`. In content every contact is the share test
  against an amount (`margin`), zero here.
- **B3 not killed.** Bodies declared in reverse order, 1 s: Newton 0 of 20 apart past 10⁻⁶ L, worst 2.1·10⁻¹⁴ L; PGS
  6 of 20 apart, worst 9.0·10⁻⁴ L. One tick for every body, no event time, no order imposed on simultaneous contacts
  by the Newton solver; PGS's sweep is an order and shows it.
- **B4 not killed in its letter.** `mj_step` holds no test that ends a simulation. Post hoc, two referee's acts not
  predicted: `mj_checkPos`/`mj_checkVel` reset the whole state when a number goes bad (`engine_forward.c:58–90`), and
  an opt-in sleep (an enable flag, off by default) puts a tree at rest to sleep once its speed is under
  `sleep_tolerance` = 10⁻³ (an amount, m/s) for `mjMINAWAKE` = 10 steps: an "at rest" test exists, per island, off.
- **B5 listed.** The step reads: `timestep` 0.002 s, `gravity` m/s², masses from `density`, `margin` and `gap` m,
  `solref`'s time constant s, `solimp`'s width m, and here unused `ccd_tolerance` 10⁻⁶ m (convex pairs),
  `sleep_tolerance` 10⁻³ m/s (sleep off), wind, magnetic field, medium density and viscosity (zero). Hard-coded:
  `mjMINVAL` 10⁻¹⁵ (where it guards a normal, a length: coincident centres only) and `mjMAXVAL` 10¹⁰ (the bad-value
  bound). `tolerance` 10⁻⁸ is on the solver's relative improvement.
- **B6 not killed.** (a) geometry and motion scaled, the tick and soft contacts left: 20 of 20 part, worst 0.40 L.
  (b) the tick ×2, `solref`'s time constant ×2, `solimp`'s width ×4 as well: all 20 the same game, worst 8.5·10⁻¹⁴ L;
  0 of 20 bitwise (as predicted, not bitwise).

### What the run shows (post hoc, Claude's reading, not ruled)

The sorting holds on an engine built the other way. Contact is the share test multiplied out, as in ours and in
pooltool; the only angle in the step is a turn written as one; the clock and the order are the blueprint's (one tick,
solved together), and where a solver sweeps contacts one at a time the order shows in the game. Units enter only in
named amounts: here the tick and the soft contact's stiffness and width, the engine's own choices for how hard a
contact is; with those carried by their dimensions the scaled game is the same to rounding. In pooltool the units were
in the world's measured amounts (grip, spin) and one spacer; in MuJoCo they are in the soft contact, which is the
blueprint's way of writing contact, not the world's. Classical: Froude scaling and dimensional analysis; nothing
here is new physics.
