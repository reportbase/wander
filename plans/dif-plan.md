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

## Results (9 December 2026; `runs/dif/units.md`, `runs/dif/class-1.md` (U1–U25), `runs/dif/class-2.md` (U26–U49))

The extraction found 49 units. Section headings carry tags too (about thirty of the paper's 80 tagged lines); by the
scope fixed above a unit is a paragraph or item, so a section tagged only in its heading contributes the paragraphs of
it that carry their own tag.

| class | count | units |
| --- | --- | --- |
| S, same by construction | 39 | U5–U17, U19, U20, U22–U39, U41, U42, U45–U48 |
| R, a reading | 7 | U1, U2, U4, U18, U40, U43, U44 |
| M, mathematics only | 2 | U3, U49 |
| D, could differ | 0 | |
| D-lost | 1 | U21 |

**My reading.** U21 (the take–write cycle): agreed, D-lost. Late takes (4π(μ/M)(v/c) an orbit) and takes aimed where
the partner is carried (π(4μ/M)(v/c)³ an orbit) gave numbers Newton and general relativity do not, and the binary
pulsars and Mercury killed both; what survives is a tick h with h → 0 Newton's, which no theory fixes and data only
bound (under 2.4 s, Mercury; under 0.051 s, the double pulsar): a free parameter, not a number. U28 (the fine read's
K = 4.807·N, "the first result here the framing predicted rather than recovered"): agreed, S; it is the midpoint rule's
aliasing of Newton's field by Poisson summation, a closed form for when a sampled row and a smear part, which cannot
differ from Newton; its closed-form threshold not being found in print is recorded in ACT and is a candidate result of
numerical analysis, not a place where the SHV and the textbook differ. The seeded sample of ten others (seed 9122026:
U4, U5, U13, U14, U15, U16, U27, U30, U33, U38): agreed on all ten, U14 near M as the agent noted.

- **I1 not killed.** No unit is a live D.
- **I2 not killed.** One unit is D-lost.
- **I3 not killed.** S and R are 46 of the 47 units that are not M.

**What it says.** On the physics paper as it stands, the SHV never gives a number for a measurable quantity that the
textbook does not, except once, the take–write cycle's late and aimed takes, and data killed that. Every other number
is the textbook's by construction or the data's under a reading. The first kind of test §12.3 names, data choosing
between the SHV and an obvious DHV alternative, therefore has no candidate in the corpus; with DRV, the framing is a
reformulation whose evidence is reproduction. What it may offer beyond that (one law in three roles, a sorting by
standpoint, closed forms found by working in its chart, as ACT's) is reading and organization, which neither test
measures. How to state the thesis in that light is Tom's ruling.
