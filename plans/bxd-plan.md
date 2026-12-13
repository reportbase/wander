# BXD: where Box2D holds angles, tolerances and amounts

*Plan, predictions and kills written 13 December 2026, before the source is fetched or read (Claude; Tom: "so physics
engineens use shv just not completely?", then "write the plan for counting Box2D's angles", to Claude's offer to count, in
one open-source engine, where angles, absolute tolerances and declared amounts enter). Nothing above the "Runs" line is
edited after the run.*

## The question

TTC (`plans/ttc-plan.md`) compared the pool engine's SHV contact with a DHV referee in vector form: a normal as a pair, no
angle, but one frame for both balls and masses declared. They agreed to rounding. Asked whether physics engines therefore use
the SHV "just not completely", Claude's answer was a reading: engines hold directions as pairs (vectors, rotations as
cosine–sine pairs or quaternions) and keep the DHV's standpoint (one world frame, declared amounts, absolute tolerances). This
plan turns that reading into a count on one engine's source, so it is a measurement and not an impression: where Box2D holds
a direction as a pair, where it holds or converts an angle, which of its tolerances are amounts and which are ratios of a
declared unit, and where its masses come from. It is a census of code, not a test of physics: it reproduces nothing and finds
no number (R1598). What it can show is how far the pair's hold on a direction (R1604, PSV) is already the working practice of
an engine written with no SHV in mind, and what that engine still declares.

## Known beforehand

- PSV (`plans/psv-plan.md`, 9 Dec 2026): the pool engine went from 13 trigonometric calls on its reference shots to none once
  a shot's direction was held as a pair; an angle enters only where a writer writes one (a challenge's degrees), turned to a
  pair once. The same rule is this plan's yardstick for an angle at the edge.
- SHX (`plans/shx-plan.md`): chains of turns by tangent addition, with no transcendental call, rounded better than the angle
  form on float chains and were exact on integer turns.
- From Claude's general knowledge of Box2D version 3 (Erin Catto, MIT licence), not read for this plan and to be checked:
  a body's rotation is a cosine–sine pair (`b2Rot`), integrated by adding the angular step and normalising; the library
  carries its own approximations `b2ComputeCosSin` and `b2Atan2`; joints (revolute, wheel, weld) take angles for their
  reference angle and limits; length tolerances such as the linear slop are written as multiples of a settable
  `b2_lengthUnitsPerMeter`; a shape's mass is its density times its area. Each of these is what a prediction below expects,
  and each can fail.
- Mainstream engines avoid transcendental calls in inner loops for speed; vector algebra (Gibbs, Heaviside) and quaternions
  (Hamilton) are the sources of the pair-like holds. Nothing here is the series' own; what is ours is the reading that sets
  them beside the SHV's needs (R1606, R1612), checked by count.

## Set-up

- **Source:** Box2D's repository (github.com/erincatto/box2d), tag **v3.1.0**, fetched as the tag's archive; its sha256 and
  the commit it names recorded in the run. Licence MIT, read before use; the source is not committed here. Only `src/` and
  `include/box2d/` are counted: samples, tests, benchmarks and the shared helpers outside the library are left out, named.
- **The script:** `runs/bxd/count.py SRC`, written before the source is read, its patterns fixed here; it lists every match
  with file, function and line, and the counts by class. Comment lines and string literals are stripped first.
- **Classes, each fixed before reading:**
  - **T, a transcendental call:** `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `atan2` and their `f` forms, and the
    library's own `b2ComputeCosSin`, `b2Atan2` (an angle turned to a pair or a pair to an angle, whatever the
    implementation). `exp`, `log`, `pow`, `sqrt` counted apart as **T0** (not trigonometric; `sqrt` is a pair's length and
    the SHV uses it too).
  - **A, an angle held:** a struct field or a public function parameter in radians (a name or a comment saying angle,
    radians, or a type documented as an angle), and every public function that returns one (`b2Rot_GetAngle`, a joint's
    angle). Counted as fields, parameters and returns.
  - **P, a pair held:** the rotation type (`b2Rot`, and the transform's rotation) as a field or a parameter, counted the
    same way, so A and P compare like with like.
  - **L, a length tolerance or constant:** every `#define` or `const` in a length, written either as a multiple of the
    declared length unit (**L-ratio**) or as a bare number (**L-amount**).
  - **S, a time or speed tolerance:** sleep times, speed thresholds, the step's sub-steps and the like, as **S-ratio** (of
    a declared unit) or **S-amount**.
  - **M, where a mass comes from:** each place a body's or shape's mass, centre or inertia is set: from a **density and
    the shape's size** (M-size), or **given directly** (M-given).
- **Where each T call sits**, by a rule fixed here: **inner** if it runs for every contact, every body or every joint on
  every step of the solver (the contact solver, the manifolds, the narrow phase, integration, the joint solvers' step);
  **edge** if it runs once per call from the user or at set-up (making a rotation from an angle, reading an angle back, a
  joint's set-up, the debug draw). A joint solver's per-step use of an angle (a limit compared as an angle) is **inner**.
- **A blind second reading:** a fresh agent, given only this rule and the list of T call sites (file, function, the line
  and ten lines round it), classes each inner or edge; agreement is reported, and where the two differ both are kept.

## Predictions

- **B1, the rotation is a pair.** A body's rotation is held as a cosine–sine pair and integrated with no T call (a step
  added and the pair normalised, or tangent-like). Killed if body integration calls a T function on any step.
- **B2, the contacts hold no angle.** The contact solver, the manifold functions and the narrow phase have no T call and no
  A field or parameter. Killed by one.
- **B3, the angles are at the edges and in the joints.** Of all T call sites, at least 80% are edge; the inner ones, if
  any, are all in joint solvers (an angle limit or a motor's angle). Killed below 80%, or by an inner T call outside the
  joints.
- **B4, pairs outnumber angles where a direction is stored.** P (fields and parameters) is at least three times A. Killed
  below three.
- **B5, the length tolerances are ratios of a declared unit.** At least 80% of L constants are L-ratio. Killed below 80%.
- **B6, the time tolerances are amounts.** At least half the S constants are S-amount (in seconds or in units of a declared
  length a second, no declared time unit). Killed if fewer than half are amounts.
- **B7, mass comes from size.** Every shape's mass is its density times its area (M-size); M-given appears only as an
  override on a body. Killed by a shape whose mass is set otherwise.

**Kill KB:** any of B1–B7 killed. Each prediction is reported on its own; KB killed by one stands as killed, and a fix is a
new run with its own predictions.

## What it would and would not show

- With KB not killed: one engine, written for speed with no SHV in mind, holds every direction it solves with as a pair and
  turns an angle into a pair only where a writer writes one, as R1604 has the pool engine do; it scales lengths by one
  declared unit, as the pool engine's `RATIO` is a ratio of its top, but leaves time in seconds; and it makes mass from size,
  the SHV's (h/v)³ with the material declared as a density. That would put the seam where TTC found it: the pair is common
  practice, and what the engine still declares is the frame, the time unit and the density.
- With B3 or B4 killed: the pair is not the whole of the engine's practice, and the reading "engines use the SHV's
  directions" is too strong as stated; say so in the reply to Tom and wherever the reading is written.
- It would not show anything about physics, nor that Box2D is SHV or DHV: an engine is code, and the count says which
  holds it uses, not which vantage it takes. One engine is not engines; another would be a new run.
- Not counted: the samples, the tests, the debug draw's internals beyond its T calls, and performance.

## Runs

### Run 1 (13 December 2026, Tom: "yes, run BXD")

`runs/bxd/count.py`, `run1-raw.txt` (the script's listing), `run1.txt` (the tallies and verdicts). Box2D v3.1.0, commit
d5935a7a, by a shallow clone of the tag rather than the archive (the archive was refused by the session's proxy); sha256 of
the counted `src` and `include` in `run1.txt`. Kill **KB killed**, by B3 and B4. B1, B2, B5, B6, B7 not killed.

| | Prediction | Found | Verdict |
| --- | --- | --- | --- |
| B1 | rotation a pair, stepped with no T | `b2Rot`, stepped by adding h·ω·q⊥ and normalising | not killed |
| B2 | contacts hold no angle | no T, no angle in the contact solver, manifolds, narrow phase; the TOI sweep interpolates the pair | not killed |
| B3 | ≥ 80% of T sites edge, inner only in joints | 7 of 16 edge (44%); all 9 inner in joints | **killed** (first clause) |
| B4 | pairs ≥ 3 × angles | 46 against 34 (1.35); 2.1 by the script's pattern | **killed** |
| B5 | ≥ 80% of length constants ratios | 4 of 4 multiples of `b2_lengthUnitsPerMeter` | not killed |
| B6 | ≥ half of time constants amounts | 1 of 1 (sleep time 0.5 s); no time unit declared anywhere | not killed |
| B7 | mass from size | density × area for every shape (a circle's with π); given only on a body | not killed |

The blind second reading of the 16 sites agreed on all 16.

What it shows, as the plan's third case has it: the pair is not the whole of the engine's practice. It is the whole of it
where bodies move and contacts are solved (B1, B2): no angle there, and no trigonometric call anywhere in the library, the
two conversions being Box2D's own rational and polynomial approximations. But angles are held, and compared every step,
in the joints: a revolute joint's limits, springs and reference angle, a weld's and a prismatic's angular error, each
taken from the pair by `b2RelativeAngle` on every solve. That is where a writer states an angle (a hinge's range in
radians), and Box2D keeps it as an angle rather than turning it into a pair once, as the pool engine does (R1604). So
Claude's reading, "engines hold directions as pairs and keep the DHV's standpoint", is too strong as stated: true of the
contacts and the bodies, not of the joints. The rest held: lengths scale by one declared unit and time does not; mass is
made from size with the material declared as a density, the SHV's (h/v)³ with the density carried in, and a circle's
mass carries π, the DHV's total of the disc. A census of one engine's code; nothing about physics.
