# CST: physics' constants, sorted (28 December 2026)

Tom: "physics has many constants, perhaps some of them can be attributed to dhv vs shv framing."; "add it as a open question"; "sort the constants". The question is *Reads and Writes in Physics* §12.2, "Which of physics' constants belong to a vantage".

**What kind of run this is.** Exact arithmetic on a published list. It tries a sort, not the read–write cycle, and is no evidence for the stage. Nothing here is a new number.

**The list.** NIST's file of the CODATA recommended values, every entry, none left out. It has not been opened for this plan. Much of it is known to the writer from before, so the predictions are not blind, and where a trouble is expected it is said below.

## The rule, written before the list is opened

**Question 1. Does its number turn on the units?** Told by working the entry out again with each base unit changed by a factor of its own (R1902), not by reading the unit printed beside it.

- *A join*: it turns on the units and names no thing. It is made of c, h, e, k, N_A, G, μ₀ and agreed values alone.
- *A thing's*: it turns on the units and is some thing's own, a particle's or a crystal's.
- *Agreed*: it is so by a convention, as the standard atmosphere is.
- *A pure number*: it does not turn on the units.

**Question 2. Does it carry a π, and of what whole?** Each entry is written as a fraction, times a power of π, times measured or agreed inputs, with h and never ħ, since h goes with cycles counted. The formula has to give the published number to its uncertainty, or it does not count. An entry that is itself an input carries none. Then each π is put to one of these:

- *once round*: it goes when a turn is counted in rounds and not in radians;
- *all directions*, or the half of them on one side of a face: it goes when the constant is said for one unit of solid angle, or as a share of all;
- *a bell*: √π for each line, the whole weight of e^(−x²);
- *anything else*, which is named.

## What would break it

- **Strict.** The idea that a π in a constant comes of counting against a declared whole round, or all directions, falls if any entry has a π left when those two are taken out. A bell's counts as left.
- **Loose.** The weaker idea, §12.2's own, that some completed total can be named behind every π, falls if one has none. This can hardly fail, so its holding is worth little.
- **Question 1** falls as a clean sort if an entry fits two kinds or none.

## Predictions

1. Every entry with a unit turns on the units. Of those with none, at least one does as well: the Sackur–Tetrode constant, which has a temperature and a pressure inside it.
2. Strict is **broken**, by the Stefan–Boltzmann constant. Its π⁵ is one π of the half-sphere and a π⁴ that comes of the sum 1 + 1/2⁴ + 1/3⁴ + … over all frequencies. The Sackur–Tetrode constant's bell breaks it too.
3. Loose is not broken.
4. Where the list gives one constant twice, once by the round or the direction and once not, the two differ by the π alone: h and ħ, a Compton wavelength and the reduced one, a gyromagnetic ratio in radians and in cycles, the first radiation constant and the one for radiance.
5. e does not sort cleanly: it is a join of units and also the electron's own charge.
6. No pure number carries a π that both vantages do not have, apart from those with an amount inside.

Nothing above this line is edited after the run.

## Results (28 December 2026)

`runs/constants/sort.py`, output `sort.txt`. The list is the 2022 adjustment, 355 entries, from <https://physics.nist.gov/cuu/Constants/Table/allascii.txt>, a work of the US government, kept as `runs/constants/codata2022.txt`, sha256 `77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67`. Each entry's formula gives the published number, the farthest off by one printed uncertainty, and the units worked out match the units printed.

**By units.**

| kind | entries | such as |
| --- | --- | --- |
| a thing's | 170 | the electron's mass, the Bohr radius, the Rydberg constant |
| a join | 82 | c, h, k, G, the vacuum's permeability, the Stefan–Boltzmann constant |
| agreed | 6 | the standard atmosphere, the luminous efficacy |
| e alone | 4 | the elementary charge |
| a pure number | 93 | the fine-structure constant, the mass ratios |

**By π, written with h.** None in 288. Once round in 61, all directions in 2, both in 1, a bell in 2, and the directions with a sum over all frequencies in 1.

**The predictions.**

1. *Half held.* Every entry with a unit turns on the units. The Sackur–Tetrode constant does not, by the rule as written: its 1 K and its pressure are agreed amounts, which a change of units leaves as they are. Missed.
2. *Held: strict is broken*, by the Stefan–Boltzmann constant's π⁴ and by the Sackur–Tetrode constant's bell, as foretold.
3. *Held*, and worth little, as said beforehand.
4. *Held in number.* All twelve pairs differ by 2π, or by π for the radiation pair. Not foreseen: of the gyromagnetic ratios it is the one in cycles that has the π, and the one in radians that has none. So counting in rounds does not always take a π out.
5. *Held.* e has four entries that go in neither place. 34 joins more have e in them.
6. *Held.* The only pure numbers with a π are the two Sackur–Tetrode ones.

**What was not looked for.**

- *Most of the π's are the writing's.* With ħ in place of h, a mass, the Rydberg constant and the fine-structure constant being given, 53 entries lose their π and 55 others gain one. 14 have one both ways, and 233 neither. The rule's "with h and never ħ" was a choice, and the count of π's hangs on it.
- *Which whole a π is of can hang on the formula too.* The Bohr radius is ħ/(αmc), once round, or 4πε₀ħ²/(me²), the directions over two rounds. The power of π is the same and its story is not.
- *Seven numbers are printed twice*, as an amount in u and as a pure number.
- *A 4π with none in the formula.* The vacuum's permeability is 4π × 10⁻⁷ to within its uncertainty, 1.6 parts in 10¹⁰, because the ampere was once agreed so. Its π is an old agreement's.

**What it comes to.** The sort by units goes through, e aside, and it is dimensional analysis: classical, and nothing of ours. The part that might have been ours, that a constant's 2π or 4π marks what the dual vantage declares, is broken. What is left of it is small: where a constant is said for all directions it has their π, and said for one unit of solid angle it has none.

**What is put in.** The formulas, which are physics' own. Which entries are inputs: h, c, e, k, N_A, G, the fine-structure and Rydberg constants, the relative masses, the moments as ratios, and the sizes. That a thing's unit, u or eV, is taken as printed. Seven of the nine "conventional values" are sorted as joins, being ratios of joins to agreed amounts, though each is printed in a unit.

**Known beforehand, and missed when the plan was written.** PIT (`plans/pit-plan.md`; physics paper §12.4) traced every π in 39 results and had already put ħ and the rationalized 4π down as conventions, and found the bell's √π and the face's π to be no total of the stage's. CST finds the same on a published list.
