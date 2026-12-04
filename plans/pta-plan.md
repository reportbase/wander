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
