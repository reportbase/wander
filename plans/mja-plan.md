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

(none yet)
