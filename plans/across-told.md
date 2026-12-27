# Is the rule for the place across told by a second vantage?

*Plan, 27 December 2026 (Tom: "Look at the place across", then "Write the plan"). Made-up places, never evidence about
the world. Script: `runs/across-told/check.py`, seed 33. Written and merged before it is run.*

**The question.** In space a read is home and one place across, and a roll about home sets which place lies across at
the next act. One record does not tell the rule: under the handover every rule gives records alike (R1783), so it is
kept with the record (R1903). But a second vantage told which acts of two records go together, where one record could
not (R1905). Does a second vantage tell the rule for the place across in the same way?

**The set-up.** Two vantages in space, one at the origin and one at (0, 1, 0.4) thumbs, both facing along the first axis
with the place across along the second; their places and facings are given. 400 things that hold still, each about ten
thumbs off. Each vantage keeps its own record of a thing by the first page's write, as R1910 has it in space: home a
direction; each read along the line from home toward the place across, K places from home to it; home to the middle of
the place kept; the next K the first count whose places are no wider than that step (R1898); then the rule rolls the
place across about the new home. Twelve acts, the first K 2. Both records are written with a quarter roll every act. The
first is read with its rule; the second with its own rule and with four wrong ones. Each kept place is a wedge between
two planes through its vantage, so a record and a rule leave a cell of directions. A rule is caught where the two cells,
with the thing at least a thumb in front of each vantage, share no point (a linear check).

- **The right rule is never caught** (exact: the thing is in every kept place).
- **A wrong rule that still narrows both ways is caught for 0.75 to 1 of things** (an eighth roll every act, one radian
  every act, a roll from outside drawn afresh; a choice). The reasoning: by quarter rolls K doubles about 0.63 times a
  read (R1910), so after twelve acts each cell is about a hundredth of a turn across both ways, a thin cone. A wrong
  rule reads the second record along other lines from the second act on, so its cone points off the thing by about a
  step of the early acts, a few tenths of a radian. Two thin cones from vantages a thumb apart, at that angle, come
  nearest about five thumbs out, where they are a few tenths of a thumb wide; they meet only where the line between the
  vantages lies nearly along the plane of the two cones, about one thing in eight.
- **"Never rolled" is caught less often than any of those three, for 0.3 to 0.9 of things** (a wide choice). Read never
  rolled, the second record's lines all turn about one axis, so its cell narrows only one way, as §10 has it: a thin
  wedge about a plane through the second vantage, not a cone. The first vantage's thin cone crosses such a plane about
  half the time, in front of both, if the wedge is there at all. A wrong reading can also leave kept places that do not
  nest, which is caught by itself; that widens the band upward.
- **Caught by the second record by itself**, with no first vantage, is shown and not foretold. R1783 found that no
  record tells the rule under the handover, where every record fits every rule. The first page's write keeps a place and
  moves home, and a wrong reading of one record may leave places that share no point. If so, one record tells part of
  the rule by itself, and that would be said plainly.

**Kills.** Any right reading caught; a wrong rule that narrows both ways caught for under 0.75 of things; "never rolled"
caught as often as or more often than the least of those, or outside 0.3 to 0.9.

**What it would come to.** If these hold, the rule for the place across, which one record does not tell, is told by a
second vantage in space, as which acts go together was: a wrong rule turns the second cell away from the thing. A rule
that would read the record as never rolled is told less well, since its cell narrows only one way. So the rule is kept
with the record only where there are too few vantages; R1771's case for orientation, how two stand to each other told by
something in common, is here act by act. The vantages' places and facings are put in. No R number is taken; a wording
goes to Tom after the run.

**Not taken up.** Vantages whose places or facings are not given. A thing that moves. The handover in place of the first
page's write. Rules that look at the paint, which show in one record already (§10).

## Results (27 December 2026; Tom: "Run the check")

Output `runs/across-told/check.txt`, six seconds. `runs/across-told/why.py`, written after the run and marked so, finds
the first act at which one record read wrongly holds no point (`why.txt`). Kept places ran from −3 to 1, on both sides
of home.

| the second record read with | caught with both | foretold | caught by itself |
| --- | --- | --- | --- |
| a quarter roll every act (right) | 0.0000 | never | 0.0000 |
| an eighth roll every act | 1.0000 | 0.75 to 1 | 1.0000 |
| one radian every act | 1.0000 | 0.75 to 1 | 0.8025 |
| never rolled | 1.0000 | 0.3 to 0.9, and fewer than the least above | 1.0000 |
| rolled from outside, drawn afresh | 1.0000 | 0.75 to 1 | 0.9325 |

- **Held:** the right rule was never caught, and the three wrong rules that narrow both ways were caught for every
  thing.
- **Killed:** "never rolled" was caught for every thing, not less often. The reasoning in the plan was wrong. Read never
  rolled, every kept place is a range of one angle in one plane, so the record's places have to nest in that one angle;
  places written along other lines do not, and the cell had no point by act 3 for 366 things and by act 5 for the other
  34. It is the easiest wrong rule to catch, not the hardest.
- **Shown, not foretold:** one record by itself catches most wrong rules. An eighth roll left no point by act 7 for
  every thing, and never rolled by act 5; one radian left 79 of 400 things with a point after twelve acts, and a roll
  from outside about one in ten (27 in `check.py`; 36 in `why.py`, whose rolls were drawn afresh). The second vantage
  caught all of those.

**Why one record tells it here, when R1783 found none does.** R1783's records were made by the handover, which lays the
kept place over the whole again, so every record fits every rule. The first page's write does not: the next places are
no wider than home's last step and lie about the new home, so for a thing that holds still each kept place has to lie
inside the last, and read under the wrong rule they stop doing so. That rests on the thing holding still, which is put
in and which no record tells. A thing that moves can be anywhere at each act, so its kept places need not nest and one
record would leave every rule open, as R1903 has it with the paint free; this was argued, not run. Whether two vantages
tell the rule for a thing that moves, as they told which acts go together (R1905), was not run either.

**So.** For a thing that holds still, read by the first page's write in space, one record tells most of the rule for the
place across and two vantages with places and facings given told all of it here; the rule is kept with the record only
where the thing may move, or the write is the handover, or there are too few acts. R1783 stands as it was ruled, for the
handover. No R number is taken; a wording goes to Tom. Made-up places, never evidence about the world.
