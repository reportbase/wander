# DIF: where could the SHV and the textbook differ?

9 December 2026. Tom: "the inventory", chosen after DRV (the SHV's derivations of three known results were the
textbook's in another chart, or longer). The physics paper's §12.3 names two kinds of test that would persuade a reader
not already inclined: one where the SHV and an obvious DHV alternative give different numbers and data choose, and one
of simpler derivation (DRV: not simpler on three). If the SHV never gives a number the textbook does not, the first kind
cannot exist and the thesis is reformulation: reproduction is the most it claims. This inventory decides which, on the
corpus as it stands. Desk work, no data.

## Scope (fixed before anything is read for the inventory)

The physics paper (`papers/reads-and-writes-physics.md`), which by R1531 holds the corpus's physics; *Reads and
Writes* keeps only the pool engine (a classical simulation, Newton's laws with measured constants) and the Tangent
Bridge (mathematics) and points here for the rest. A **unit** is each paragraph or list item of the physics paper that
ends in a result tag (`[exact…]`, `[data…]`), extracted by `runs/dif/extract.py` into `runs/dif/units.md`, numbered.

## Classes (fixed before any unit is classified)

For each unit, the number or numbers it claims, and one class:
- **S, same by construction.** The SHV's number is got by a formula identical or algebraically equivalent to a
  textbook formula for the same quantity, renamed or charted differently (a slope for the tangent of an angle, z for
  m + iγ, a share for a normalized count). It cannot differ from the textbook's.
- **R, a reading.** The unit's numbers are the textbook's or the data's; what is the SHV's is a sorting, a naming or an
  interpretation, with no number of its own.
- **D, could differ.** The SHV gives a number for a measurable quantity where the textbook gives a different number,
  or where the textbook fixes none and the SHV's could be refuted by a measurement. The unit's entry must name both
  numbers (or the textbook's silence) and the measurement that would choose.
- **D-lost.** A D whose SHV number has already been killed on data, the textbook's standing.
- **M, mathematics only.** An exact identity or theorem with no measurable quantity in it.

## Method

Two fresh agents, each given only `runs/dif/units.md` (one half each, by number) and this section's class definitions
verbatim, write `runs/dif/class-1.md` and `runs/dif/class-2.md`: for each unit, its numbers, its class and one line of
reason, and for D the two numbers and the measurement. I then read every unit classed D or D-lost against the paper and
its plan, and a seeded sample of ten of the rest (seed 9122026), and record before counting any I judge misclassed; the
agents' classes are the ones counted, mine reported beside them.

## Predictions

- **I1.** No unit is a live D (D not lost). From DRV and the paper's own R950 ("where both apply, the stage's account
  and the textbook's agree"). Killed if any unit is classed D by the agents and survives my reading.
- **I2.** At most two units are D-lost. Killed if three or more.
- **I3.** S and R together are at least two thirds of the units that are not M. Killed if fewer.

## What would follow

I1 not killed: the first kind of test does not exist on the corpus as it stands, and the thesis is to be stated as a
reformulation whose evidence is reproduction (for Tom to rule on). I1 killed: each live D is a candidate for a
discriminating run on data, planned separately.
