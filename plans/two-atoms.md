# Two atoms on a crystal: do their hops lean toward each other?

25 December 2026 (Tom: "yes, look up the two atoms"). *Reads and Writes* §5 "What could fit the step" (R1852) takes two
atoms of one kind on the face of a crystal as the case to think of for a home that is of the same kind as the thing.
It says that their hops lean toward each other is expected and was not looked up. It is looked up here. Script:
`runs/two-atoms/check.py`.

**The answer: the step is there, and the lean is not what the passage needs.** The hops lean toward certain distances
from the other atom, and not toward the atom. Close in, they lean away.

## What is measured

Knorr and others (2002, *Physical Review B* 65, 115420, read; the open copy at EPFL, sha256 4f2868bf…) put single
copper atoms on a flat face of copper, Cu(111), at a few kelvin and took pictures of the same place over and over.

- **The step.** "We observe only jumps by entire lattice spacings." So both atoms have the crystal's step, 2.55 Å, and
  home's step is the thing's own because they are alike. This is seen and not expected.
- **The pull.** From how often two atoms are seen at each distance they work out the energy between them. It goes up and
  down with distance, about 15 Å from one well to the next, and fades as one over the square. The first well is about
  2 meV deep near 11 Å, some four or five hops apart. There is a crest near 20 Å, then a shallower well near 27 Å.
- **Close in they push each other off**, strongly, by 13 meV or more. In 20 minutes at 16.5 kelvin no two joined.
- Cobalt atoms on the same face give the same curve. Repp and others (2000, the abstract) found it first for copper.

Nobody was found who counted hops in against hops out. But one thing about them is not in doubt. At one steady heat, a
hop out and the hop back differ in how often they come by just what the energy says. How the hops *from one place*
divide between in and out takes one thing more, how the height to be got over shifts, and it is put in below that a
change of energy tells half on each. Bogicevic and others (2000, *Physical Review Letters* 85, 1910, read) worked out
those heights from theory and also find them to go with distance and direction: 41 to 69 meV near another atom, where
an atom by itself has 50, and higher for atoms coming together than for atoms parting.

## What it comes to

From the measured curve, for two atoms in line, the share of the hops toward or away that go *toward* the other:

| Apart, in hops | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| At 13.5 kelvin | 0.08 | 0.29 | 0.69 | 0.77 | 0.63 | 0.42 | 0.35 | 0.42 | 0.54 | 0.59 | 0.56 |

So home goes toward the thing from five to seven hops off, away from it when nearer, away again from eight to ten, and
so on. It is drawn to a *ring* round the thing.

- **It says how far off the thing is, and not which way.** On a face the ring is all round. In a groove, a line, there
  would be a well on each side.
- **It does not hold for long.** Two atoms begun in the first well are 25 Å apart after about 220 hops at 13.5 kelvin,
  where two with no pull take 75. Colder they stay longer: 5.6 times as long as with no pull at 10 kelvin, 114 times at
  5. But then they hardly hop at all.
- **Nor is it which side is kept.** The rule wants the lean to be to the side the thing is on. Here it changes sign with
  distance.

These figures are worked out from the paper's own fit, with two textbook numbers for copper put in. The curve they
give has its first well at 11 Å and 2.3 meV and its first crest at 19 Å and 1.1, against about 11, 2, 20 and 1 in the
paper's figure.

## What comes of it

- The half of R1852's second way that was asked for, *the same step because the two are alike*, is measured.
- The other half is not found. Two atoms on this face are not a home that goes toward a thing. A pair that attracts
  all the way in, with nothing pushing it off, would be; then they join and stay, and the cycle ends.
- Other faces and other atoms have other curves (rhenium on tungsten attracts at the longer range, Fink and Ehrlich
  1992, the abstract; palladium in the grooves of tungsten goes up and down too, the abstract of Fu, Hwang and Tsong).
  Four searches; not looked at further.
- It is paint, and no support for the stage (R1695). No new number (R1698).

## Ruled: the wording for §5 and R1852

25 December 2026 (Tom: "yes, correct both").

In place of "Two atoms of one kind on the face of a crystal are the case to think of: … That their hops lean by it is
expected, and was not looked up.":

> Two atoms of one kind on the face of a crystal have the step: single copper atoms on copper hop by whole spacings of
> the crystal and no other way (Knorr and others 2002). They do not have the lean. The pull between them goes up and
> down with distance, and close in they push each other off, so the hops lean toward a ring four or five hops round the
> other atom, and away from it when nearer (worked out from their curve, `runs/two-atoms/check.py`). So home is told how
> far off the thing is and not which way, and the two part after a few hundred hops.

And in R1852, "two atoms on a crystal are the nearest, and their answer comes by shares" is now "two atoms on a
crystal have the same step, and lean toward a distance and not toward each other".
