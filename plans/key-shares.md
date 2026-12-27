# With K held, do the two shares that stand in for m go in the key?

*Plan, 27 December 2026 (Tom: "Plan the two shares"). Made-up places and moves, never evidence about the world. Script:
`runs/key-shares/check.py`, seed 32. Written and merged before it is run.*

**The question.** R1909 put m, the most the thing can move, in the key for the move with K held. R1852 says m need not
be put in: the step can grow by a share u when the side kept is the same as the last and shrink by a share v when it
turns, and two shares, which have no size, are put in instead. Do the two shares go in the key in m's place: is the
record read without them, and do the records tell them?

**The set-up.** The rule as `runs/fit-step/check.py` has it: on a line, K = 2 at home, each read keeps the side of home
the thing is on, home goes a step toward it, the step starting at ¼. Twenty thousand things start within ½ of home and
move between reads by a bell of spread m = 1/256, for 500 reads. The record is the sides kept, written with u = 1.33 and
v = 0.7. This rule keeps no place of a width, only home and its step, so how well a reading follows the thing is home's
distance from it, the root mean square over reads 250 to 500, in moves.

**Part 1: are the shares needed?**

- **The side repeats a fixed share of the time.** Once the step has settled its log neither grows nor shrinks on the
  mean, so f ln u + (1 − f) ln v = 0, and the side kept is the same as the last for f = ln(1/v)/ln(u/v) = **0.5557 ±
  0.01** of reads.
- **The writer keeps 1.45 ± 0.05 moves off**, as `runs/fit-step/check.txt` found (1.44 to 1.45).
- **Read with the right shares, home is the writer's at every read, exactly.**
- **Read with a wrong share, home is lost.** A record read with u′ and v′ has a step that drifts from the writer's by f
  ln(u′/u) + (1 − f) ln(v′/v) a read on the log, exactly, since the record says which share each read took. With 1.5 or
  0.8 in place of 1.33 or 0.7 that is about +0.06 a read, e¹⁵ by read 250, and home is **over 1000 moves** off. With 1.2
  or 0.6 it is about −0.06 a read: the step dies within a hundred reads, home stops there, and the thing walks away,
  √(read) moves or so, so **over 10 moves** off over reads 250 to 500 (both a choice).

**Part 2: are they told?** With the paint and the moves free, every record of sides is the handover's at K = 2 of some
place that holds still: **1.0000**, on 10,000 records, their first 40 reads worked exactly in fractions. So no record
tells the shares.

**Part 3: the shares have no size.** The same shares follow things of m = 1/16, 1/256 and 1/4096 at **1.45 ± 0.05**
moves each (a reproduction of `runs/fit-step/check.txt`). Where m with K held has to be at least the thing's move
(R1909), one pair of shares does for things of every speed.

**Kills.** Any value outside its band; a reading with the right shares not the writer's exactly; a wrong share nearer
than its bound; a record the handover does not make.

**What it would come to.** With K held and the step fitted by shares, the key holds the two shares in m's place, with
the start step and home: the record is not read without them and none tells them. Being shares they have no size, so one
key reads a thing of any speed, where m has to be at least the move. Which is put in, m or the two shares, is a choice
of the write's; either way it is kept with the record. No R number is taken; a wording goes to Tom after the run.

**Not taken up.** Home a thing of the same kind as the one it follows, and the thing pushing on its piece's ends
(R1852's other two ways). Moves with no most under m's rule. Which acts of two records go together with K held.

## Results (27 December 2026, Tom: "yes")

Run as written, six seconds; output `runs/key-shares/check.txt`. Every prediction held.

*Part 1.* The side kept was the same as the last for 0.5557 of reads (foretold 0.5557). The writer kept 1.44 moves off.
Read with the right shares, home was the writer's at every read, exactly. Read with 1.5 or 0.8 in place of 1.33 or 0.7,
the step grew by 0.067 and 0.059 a read on the log and home went 7·10¹³ and 9·10¹² moves off; with 1.2 or 0.6 it shrank
by 0.057 and 0.069 a read, home stopped, and the thing walked 18.5 and 19.4 moves off.

*Part 2.* Every one of the 10,000 records of sides, over its first 40 reads, is the handover's of a place that holds
still: 1.0000.

*Part 3.* The same shares kept 1.44 moves off a thing moving by 1/16, 1/256 and 1/4096.

**What it comes to.** With K held and the step fitted by shares, the key holds the two shares in m's place, with the
start step and home: the record is not read without them and none tells them. They have no size, so one key reads a
thing of any speed, where m has to be at least the move. Which is put in is the write's choice; either way it is kept
with the record. No wording is made; that goes to Tom.
