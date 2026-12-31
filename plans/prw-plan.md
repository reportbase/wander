# PRW: a pool table whose contacts are read–write pairs

30 Dec 2026. Tom: "the pool table is a kind of mini universe.    seems like we could use it to explore advanced ideas";
"but a real universe has the interface  between the discrete and the continuous."; "yes, plan the pool table with
read-write contacts". **Run 31 Dec 2026; results at the end.** Everything under *What follows on paper* was worked out before any script of a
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

## Results (31 Dec 2026)

Scripts `runs/prw/one.c`, `back.py`, `many.c`; outputs `out1.txt`, `out2.txt`. In one line: **going on from the kept place takes
the stretch away, as worked out; the record then runs dry, where one kept beside the ordinary table never does.** Paths took
longer to close than foretold, so P4 is killed as worded.

| | Foretold | Found | |
| --- | --- | --- | --- |
| P1 | paths of 200 contacts come home, at 60 places | they do at K = 1, 4, 8, 16, 32, to 45 places or better; at K = 2 one of two did not, and at 400 places both did | an identity; 60 places were too few |
| P2 | the parting comes later by 0.63 contacts a doubling, to 30% | 0.58; to K = 1,024 it goes on so | held |
| P3 | the gap closes by D a contact at first, to 20% | 0.99, 0.87, 0.95 of D at K = 2, 4, 8; on the ordinary table it opens | held |
| P4 | nine in ten on a closed path within 100/D contacts | 62, 82 and 94 in 100 at K = 2, 4, 8; none on the ordinary table | **missed at 2 and 4** |
| P5 | the bits a contact fall toward none; beside the ordinary table they stay | under 0.002 by the end at K = 2 and 4; beside it 1.54, 1.59, 1.59 at K = 2, 4, 8 | held |
| P6 | speeds settle as the ordinary balls' | within the band set; but see below | held as worded, **not quite true at K = 1** |
| P7 | mean share ⅔ times the table's figure, to 1% | 0.967, 0.991, 0.999 against 0.970, 0.993, 0.998 | held |
| P8 | forty balls: closing expected to stop | it goes on, undiminished, for 10,000 contacts a ball at every K | **missed** |

**P4, looked at after the miss.** Followed for up to 640,000 contacts, all of 60 starts at K = 2 and all of 60 at K = 4 did end on
a closed path. So the paths close, and how soon was foretold wrong: D says how fast two starts come together, not how soon
an edge stops parting them. By the plan's own words P4's miss stands as a kill; what it leaves of points 5 and 6 is P3 and the
later look, which was not foretold. Most closed paths do not come back to where they began: they go off along the lattice,
repeating. At K = 2 the mean share on them is 0.81 of ⅔, not 0.97, so there the settled table shows itself plainly.

**P5, and the number it stays at.** The ordinary table's own stretch was measured apart, with no record: 1.104 a contact in
natural logarithms, which is 1.593 bits. The record kept beside it settles at 1.593 at K = 4 and 1.594 at K = 8. That the
two agree is classical (Pesin; Kolmogorov and Sinai). Read our way: past the first contact a larger K brings no more
bits, since the bits come from the stretch and not from the places; K = 2 already has 1.54 of them. Going on from the kept place, the
whole record of a start holds 5.2 bits at K = 2 and 9.2 at K = 4 by 100/D contacts, and hardly a hundredth of a bit more comes.

**P6 at K = 1.** The band was three times the spread between tables, which is wide. Followed longer, the speeds' fourth moment is
1.947 on the ordinary table and at K = 2, and 1.913 at K = 1, some twenty times its error apart. So at K = 1 the speeds do tell, by two
parts in a hundred, and what was said to Tom beforehand, that nobody looking at speeds alone could tell, holds here from K = 2 on only.
Why K = 1 differs is not worked out: it would need balls that do not meet as strangers.

**P8.** Every contact runs exactly backward, and yet over many the closing goes one way: 0.28 a contact at K = 2, 0.093 at K = 4,
0.027 at K = 8, the first contact's D still there at the ten-thousandth. Sent back, it would open by as much. So a table that
goes on from its writes has a before and an after with no loss put in. Whether forty balls ever come to a closed path was not tested. The
like is known of reversible thermostats (Hoover and others; from memory).

**What it says.** By this rule a table can have the stretch or go on from its writes, and not both. The stretch belongs to a
play that runs on in full with the record kept beside it. It says nothing about the world: the rule was ours. Another rule,
with the place laid over the whole after it is kept, was not tried.
