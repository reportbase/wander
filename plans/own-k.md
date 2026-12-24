# Which physical systems find their own K?

*Working note, 24 December 2026. Tom, on R1810: "it probably very different for different physical systems. each one
finds that point itself, probably."; of the search offered, "yes, look for physical systems". An internal document
(R1203). A survey and a reading; nothing here is a ruling and no run is planned (R1698).*

## What was asked of each

A system finds its own K when four things are so:

1. something in it is continuous, a direction or a place round a ring;
2. it holds that in a whole number K of places;
3. whether they hold is tested in the system itself, against a disturbance that can be named;
4. K is not handed to it, by a crystal's symmetry, a maker or a setting.

Living systems were left out (R1747).

## What was found

| System | What is continuous | What tests it | Does it find K? |
| --- | --- | --- | --- |
| Waves in a turning ring of fluid | the place round the ring | the flow itself; a count that is not steady gives way | **Yes**, within a band, and which one depends on how it got there |
| The faces of a crystal | the direction of its surface | heat, which roughens a face | **Yes**: heat says which hold; places uneven |
| A direction on a sheet of small magnets | the direction | heat | Half: heat says how fine a K can be held, the crystal says which K |
| A magnetic grain | the direction | heat | No: the crystal gives K; the grain's size says how long it holds |
| Flow trapped round a ring | the turn from place to place | cooling, faster or slower | Not K: what it keeps is the times round |

**1. A turning ring of fluid.** Water between two cylinders, one warm and one cold, on a turntable, settles into waves,
and a whole number of them must close round the ring: K places, the last joined to the first. Von Larcher and Egbers
(2005) drove it harder step by step. In a narrow ring the count went from none to 5 and on up to 13. Eased off again
it came down another way: 8 and 6 were not seen, and the last count before the waves went was 7 and not 5. Up to five
counts could be steady at one setting. The ring's own shape bounds the count between two limits a factor of three apart
(Hide and Mason 1970, as they quote it). So the system finds a K, and not one K: a band of them hold, and which it has
is a record of how it came there.

**2. The faces of a crystal.** A crystal's surface can point any way, and it is flat only at certain directions. Heat
tests each: above its own temperature a face roughens and is gone. The closer together the layers it is made of, the
lower that temperature, as the square of their spacing times a stiffness (Fisher and Weeks 1983). So a crystal cooled
gains faces, and its count is set by its own heat. Helium shows it. On helium-4 one kind of face was seen at slightly
above 1 K, then another at 0.9 K and another at 0.36 K. On helium-3 the first kind was seen at about 80 mK, two more
later, and 11 kinds at 0.55 mK (Alles and others 2002). The first three kinds named, (110), (100) and (211), are the
three of widest spacing, in that order.

*In the paper's terms.* On a square lattice a face is a direction with whole parts a and b, and its spacing is one over
the root of a² + b²: the length of the relation (§6a). So faces come in by length as the crystal cools, home and the
nexus among the first, and the count round is (6/π)·C/T, with T the heat and C the stiffness's (1.912 against 1.910 at
C/T = 1,000; `runs/own-k/count.py`). That is one over the *square* of the jitter, where SCM has one over the jitter.
The places are uneven, so this is not a read of K even slots.

*The data do not reach.* By spacing alone some 305 kinds of face would hold on helium-3 at 0.55 mK, taking (110) to go
at 100 mK and one stiffness for all, which is rough. 11 were seen. The paper gives the reasons: the finer faces are
small and grow fast, the crystals were growing and not at rest, and the camera told about 15 μm. So the count seen is
the camera's and the growing's, and not yet the crystal's.

**3. A direction on a sheet of small magnets.** Give each a direction, let neighbours pull into line with stiffness J,
and let the crystal favour q even directions. Heat jostles them. The q places hold only while q is below √(8πJ/T): the
finest K held is 5.01 over the spread, the spread being √(T/J). This is SCM's law, one over the jitter, met in a system
physics already has (José, Kadanoff, Kirkpatrick and Nelson 1977). At the heat where the order itself goes, J/T = 2/π,
it gives q = 4 exactly, the known border: with five places or more there is a stretch of heat in which the direction
is ordered and the places are washed out. J there is the stiffness as heat has already softened it. But the crystal
hands the system its q. Heat says which q hold and does not choose one.

**4. A magnetic grain.** The candidate offered first, and it fails the fourth test. Its crystal gives it two directions,
or a few. How long it holds one goes as the exponential of its size over the heat: a barrier of about 25 times the heat
for a laboratory's measurement, about 60 for a disk that must keep its record. So it shows a write being held, and
says nothing of K.

**5. Flow trapped round a ring.** Cooled quickly, a ring of cold atoms is left with a flow that goes round a whole number
of times; for the fastest coolings the mean square of that number went as the rate to the 0.24 ± 0.02 (arXiv
2310.15348). The number is the times round, the paper's q and not its K (§5, "What crosses the join"), so it is a
record of crossings. It is set by how fast the cooling was, and that is given from outside.

## What it says of R1810's expectation

- **"Very different for different physical systems": yes, in these.** One over the jitter for the sheet of magnets, one
  over its square for a crystal's faces, a band for the ring of fluid.
- **"Each one finds that point itself": two do, one half does, two do not.** So "each" is too strong. Where a crystal
  hands a system its places, heat only says whether they hold.
- **"That point" may be a band.** The ring of fluid has several counts that hold at one setting, and its past says which.
  SCM's rule comes to one K from any start; this system does not. That is the clearest difference found between the
  model and the world.

These are readings of known physics in the series' terms. Physics gives each of them already, so none is evidence for
the stage and there is no new number (R1698).
R1810 was reworded to say so the same day (Tom: "yes, reword the ruling"): some systems find their own K, others are
handed it, and the point may be a band that depends on the past. Still expected, not shown.
What sorts them was worked on next (`plans/tek-plan.md`): a K is found where it moves with the amounts and something
works against it on both sides.

## Not looked at

Rhythms that lock in whole-number ratios (a planet's turning to its orbit; a superconducting junction driven by
microwaves), the fractions of the quantum Hall effect, and rolls in a ring of heated fluid at rest. The first two may be
of the crystal's kind, ratios of small whole numbers holding against noise by size. That is a guess.

## Sources

Opened: Alles and others 2002 (PNAS 99, 1796; its formula for the roughening temperature is a picture and was not
read); von Larcher and Egbers 2005 (*Nonlinear Processes in Geophysics* 12, 1033; the parts on the narrow ring). From
search results only: Fisher and Weeks's formula, arXiv 2310.15348, the grain's 25 and 60. From memory: José and others
1977; its condition was worked out again here, from how fast cos qθ falls with distance (`count.py` checks that fall to
0.3%), and the border at four agrees with what the search gave.
