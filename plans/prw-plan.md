# PRW: a pool table whose contacts are read–write pairs

30 Dec 2026. Tom: "the pool table is a kind of mini universe.    seems like we could use it to explore advanced ideas";
"but a real universe has the interface  between the discrete and the continuous."; "yes, plan the pool table with
read-write contacts". **Planned, not run.** Everything under *What follows on paper* was worked out before any script of a
table was written; the one computation made is the table of sums there, and no ball has been moved.

**What kind of run it is.** A made table, its laws put in by us. It measures what a write of K places keeps and loses when
the play goes on from what was kept. It shows what follows from the rules below, and is never evidence about the world,
nor for the hypothesis that the world is made of cycles (R1745), on which nothing here rests.

## The rule

Equal balls that lose nothing, on a flat table without cloth. At a contact, a is the share of the closing motion's energy
along the line of centres and b the share across it, a + b = 1. How they stand is read, and the write lays K places on it
from home (struck full, b = 0) to the horizon (a miss by a hair, a = 0), and K to the other side. One is kept. The two
balls then part **as if they had been struck at the middle of the kept place**; where they are is not moved. Between
contacts nothing is written and everything runs on without a break.

Put in: that a contact is where the write is; places even on the ring; the middle standing for the place; the play going on
from the middle and not from what came in. In the code a place is told by composed slopes, as pairs, with no angle (R1604,
R1697). Below, θ is a writer's name for how far round from home the line of centres stands, and m for the kept middle.

## What follows on paper

1. **Momentum and energy balance exactly, at every K.** The push is equal and opposite whatever line it runs along, and
   it turns the closing motion without changing its size.
2. **The turning does not.** The push no longer runs through both centres, so each contact leaves the pair's turning
   motion off by an amount in proportion to sin(m − θ), at most sin(π/4K), to either side alike.
3. **The balls always part.** They leave at 2m − θ from the line of centres, which is never past the horizon, since θ and
   2m − θ lie in the same place.
4. **It runs backward exactly.** Sent back, they come in at 2m − θ, the same place is kept, and they leave at θ. So a
   write of one place in 2K at each contact undoes nothing in the play. (What is *kept* is one of 2K; what the balls carry
   is still all of it.)
5. **The stretch is gone.** On the ordinary table a hair's difference in where a ball is struck turns it by twice that, and
   each contact enlarges it. Here every strike within one place turns the ball by the same amount, so nothing is enlarged
   by the roundness. Two like starts part only when they fall to the two sides of an edge.
6. **Like starts are drawn together instead.** Two balls coming along side by side, a gap apart, leave side by side with
   the gap changed by cos(2m − θ)/cos θ. Over strikes spread evenly across the ball the mean of its logarithm is below
   nothing, by D in the table: the gap closes. As K grows D goes as (π²/24)·ln K/K², and never reaches nothing.
7. **One thing is never forgotten.** Off fixed balls every turn is a whole number of steps of a quarter turn over K. So
   the direction a ball set off in, told within one such step, is the same after any number of contacts, and the directions
   it can ever have are 4K.
8. **The mean share.** With strikes spread evenly the mean of a is ⅔ on the ordinary table; here it is the ordinary one
   times the figure in the table.

| K a side | mean of a, over ⅔ | D, the closing a contact | quantization loss |
| ---: | ---: | ---: | ---: |
| 1 | 0.7500 | 0.6931 | 0.5947 |
| 2 | 0.9697 | 0.2834 | 0.1894 |
| 4 | 0.9933 | 0.0916 | 0.0504 |
| 8 | 0.9984 | 0.0276 | 0.0128 |
| 16 | 0.9996 | 0.0080 | 0.0032 |
| 32 | 0.9999 | 0.0023 | 0.0008 |

So the table with the interface in it would have two lives. For a while it passes for the ordinary one. Then, after a number
of contacts that grows nearly as K², what was drawn together shows. This corrects what I said to Tom before planning it, that
each contact's small loss would grow at the next.

## Predictions

**Run 1, one ball among fixed balls** (balls on a three-cornered lattice, spaced so that no straight way through is open;
K = 2, 4, 8, 16, 32 and the ordinary table; 400 starts each).
- **P1.** A path of 200 contacts sent back comes home, at 60 decimal places, at every K. *(An identity; checks the code.)*
- **P2.** Beside the ordinary table from the same start, the ball's path parts from it, by a ball's radius, after a number
  of contacts that goes up by about the same amount at each doubling of K: ln 2 over the ordinary table's own growth a
  contact, measured first, to within 30%.
- **P3.** Two starts side by side a 10⁻¹² of a radius apart: the logarithm of their gap falls at first by D a contact,
  to within 20%, at K = 2, 4 and 8. On the ordinary table it rises.
- **P4.** At K = 2, 4 and 8 at least nine starts in ten end going round one closed path for ever (the same places kept in
  the same order), within 100/D contacts. On the ordinary table none does.
- **P5.** The record, which of the 2K places at each contact, tells less and less: the number of different records of n
  contacts, over many starts, stops growing by a fixed factor a contact, so the bits a contact brings fall toward none.
  Keeping the same record *beside* the ordinary table, without the play going on from it, the bits a contact stay at a
  steady number above none.

**Run 2, forty balls on a table that joins round** (K = 1, 2, 4, 8 and ordinary).
- **P6.** The speeds settle to the spread the ordinary balls have, at every K, 1 included. *(On paper it follows if the
  balls meet as strangers: the rule is as likely one way as back.)*
- **P7.** The mean share is ⅔ times the table's figure to within 1%, for the first 100 contacts a ball.
- **P8.** Open, and weakly held: whether forty balls close up as one ball does. I expect not within 10,000 contacts a ball
  at K = 4, since each contact mixes two balls' motions.

**Settled before the run (31 Dec 2026), no table yet made.** Lattice spacing 2.2 of the contact radius (no way through is open
below 4/√3). "At first", in P3, is the first 1/D contacts. Samples of the plan's sizes were simulated without a table
(`runs/prw/bands.py`): 400 starts stray by 8 to 9% of D, too much for a band of 20%, so P3 has 4,000; P7 takes 200 tables, which
stray by 0.08%. P2 has 4,000 starts, and its figure is the slope over K = 2 to 32, with larger K shown beside it and not
counted. P3's gap is followed by its own exact factor and, as a check, by pairs at quadruple precision. In P4 "one closed path" is
the same places, turns and point on a ball coming round again; whether the ball also comes back to where it was or goes off
along the lattice, repeating, is told apart. P5 counts different records along lines of starts, by halving wherever two
neighbours differ, and the bits are of the records weighed by the length of line that leaves them; "toward none" is under
a tenth of the first contact's bits by 100/D contacts at K = 2 and 4. P6 is met if the fourth moment of the speeds is the
ordinary table's to within three times its spread between tables. P8 is told by whether the mean closing a contact goes on.

**What kills it.** P3 or P4 failing means the write in the play does not draw starts together, and the account in 5 and 6
is wrong or not enough. P5 failing at K = 2 to 8 kills the claim that going on from the kept place costs the record its
bits. P2 failing alone kills only the first life's length. A band here is one I have set, not one sized from samples: at run
time each is checked against the spread of simulated whole samples first, and the plan amended before the run if it is too
tight (R1668).

## What it would say for the paper

The handover's stretch is put in, in §5. An ordinary contact does stretch, unevenly, and a record kept beside it goes on
getting bits. If the play goes on from the kept place, the stretch is lost with it: the record repeats and tells no more.
So a table can have the stretch, or go on from its writes, and by this rule not both. If the run bears that out it is a
limit on where a write can stand, and would go to §5. What could give both is the next question: going on from the middle
*and* laying the place over the whole is the handover, and the roundness of the balls no longer does it.

## Known before, and searched for

Classical: that round things part like paths (Sinai 1970); that straight-sided ones do not, so that a flat place on a ball
stretches nothing (billiards in polygons; the Ehrenfests' wind-tree); rules that run backward exactly and still draw things
together (Hoover, Evans and Gallavotti's reversible thermostats). These three are from memory, to be checked before they
are cited in a paper. Two searches on 30 Dec 2026 for a contact rule with a finite number of leaving directions found
nothing of just this kind; nearest is a rule that brings the leaving angle nearer square, which also shrinks room (Del Magno
and others, *SRB measures for hyperbolic polygonal billiards*, arXiv 1302.1462, seen in the results and not read). A thin
search: nothing is called new from it.
