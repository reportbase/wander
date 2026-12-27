# Is the key complete for a thing that moves?

*Plan, 27 December 2026 (Tom: "Plan the moving case"). Made-up places and moves, never evidence about the world. Script:
`runs/key-moving/check.py`, seed 30. Written and merged before it is run.*

**The question.** R1903 says a record's key is K, which way the next read is taken (with K free its first K and ratio),
the rule for the place across, and which thing is which, and that this is complete for a thing that holds still on a
pair's ring. It says never to call it complete for a thing that moves, nor for which acts of two records go together.
Two things could be missing for a thing that moves. One is how it moves. The other is which act of one record goes with
which act of another, since a record tells the order of its acts and nothing of their spacing (R1788). Is either needed,
and is either told?

**Part 1: one record.** The way is the first page's write (F), which follows a thing that moves (R1854, R1857): home
goes to the middle of the last kept place, and the next places are half as wide as the step it has just taken. The first
K is 2. A hundred thousand things start spread evenly on a pair's ring and move between acts by one of four laws, from
`runs/find-k/check.py`: a bell, one size either way, resting 9 acts in 10, and one way with no change. Each moves by
0.002 of the ring's 2π, for 200 acts. The record is written as in `runs/key-complete/check.py`.

- **The move is not needed.** Home's step, and so every next read's places, come from the kept place alone. So the
  record and its key give the place kept at every act, with nothing of the move. The place holds the thing at **1.0000**
  of acts, for all four laws (exact).
- **The key is still needed.** The same bell, ratio ½ against 1: the same record through act 2 at **0.7500 ± 0.008** (as
  for a still thing; the moves are a two-hundredth of the places then, and five standard deviations at a hundred
  thousand is 0.007). Through act 12: **under 0.01** (a choice).
- **The key is not told, the paint and the moves free.** Every record is the handover's record of a place that holds
  still, at a K large enough to hold its places: **1.0000**, on 10,000 records worked exactly in fractions.

So for one record a thing that moves asks nothing of the key beyond R1903's. How it moves is the paint, and the record
holds which place it was in at each act without it. The handover is left out of Part 1: it does not follow a thing that
moves, since its kept place is laid over the whole and a thing that leaves it is placed wrongly (R1845).

**Part 2: which acts go together.** One thing at about ten thumbs from the vantages, moving by a bell of 0.02 each way
an act. Each vantage keeps its own record by F, first K 2, ratio ½. In the plane a vantage reads the thing on one pair's
ring. In space it reads it on two, its first member with each of the other two, since a direction takes two reads
(R1772). There are 40 paths, 50 acts to settle and 100 kept. The vantages' places and how they face are given; that is
put in here (for things that hold still they are told by the things the vantages share, `runs/untold/check.py`). The
second vantage's record is set beside the others with its acts shifted by s = −2 to 2. A shift is caught at an act when
the places kept there share no point. Each kept place is a wedge from its vantage, and whether wedges share a point is a
small linear check.

- **Paired right (s = 0): never caught**, in all three set-ups (exact: the thing is in every kept place).
- **The plane, two vantages, s ≠ 0: never caught, 0.0000 of acts.** Two lines in the plane meet. Their meeting falls
  behind a vantage only if the thing's move over two acts, about 0.06 at most, is like its distance times the angle
  between the lines, 10 × 0.1 = 1. The wedges' width only adds room. So two records in the plane cannot tell which acts
  go together.
- **The plane, three vantages, and space, two vantages, s = ±1: caught at between 0.05 and 0.95 of acts** (a wide
  choice). Roughly, the shifted place is off by about one move, and the places are about half a move wide. **s = ±2 is
  caught more often than s = ±1, for both signs. Paths with an act caught, for every wrong shift: at least 0.95** (a
  choice).

So which acts go together would be told by more reads: by three vantages in the plane or two in space. These are the
counts at which `runs/untold/check.py` found the whole left with nothing but its seven numbers and a bit. It is told
only as finely as the places go, and only where the thing moves between acts by more than a place. Two in the plane
cannot tell it, and there it would have to be kept with the records. That use of more views is classical, in matching
cameras that were not run together; no source is opened here.

**Kills.** A share other than 1.0000 where 1.0000 is foretold; 0.7500 out of its band; the ratio pair over 0.01 at act
12; any act caught at s = 0, or in the plane with two vantages; a shift of ±1 caught outside 0.05 to 0.95 of acts in
either of the other set-ups; ±2 not caught more than ±1; fewer than 0.95 of paths caught.

**What it would come to.** If all hold, for a thing that moves read by the first page's write, R1903's key is enough for
one record, and the move is the paint, not the key. Across records, which acts go together is told by more reads (three
vantages in the plane, two in space) and kept with the records only where there are too few. No R number is taken; a
wording goes to Tom after the run.

**Not taken up.** The move with K held for a thing that moves, where the most it can move is put in (R1847): by R1903's
reason that number would be in the key too, since its records are strings the handover makes. Vantages whose places are
not given, for a thing that moves.

## Results (27 December 2026, Tom: "yes")

Run as written, two minutes; output `runs/key-moving/check.txt`. Every prediction held.

*Part 1.* Read from the record and its key alone, the place held the thing at 1.0000 of acts for all four laws. Ratio ½
against 1: the same record through act 2 for 0.7500 of things, through act 12 for none. Every record of the 10,000
worked exactly is the handover's of a place that holds still, at K = 192, the least that holds all their places: by act
12 a moving thing's record has places up to 192 from home.

*Part 2.* Paired right: never caught, in all three set-ups. The plane with two vantages: never caught at any shift, on
every path. The plane with three: ±1 caught at 0.443 and 0.441 of acts, ±2 at 0.573 and 0.569, every path caught at
every wrong shift. Space with two: ±1 at 0.603 and 0.603, ±2 at 0.722 and 0.724, every path caught.

**What it comes to.** For one record of a thing that moves, read by the first page's write, R1903's key is enough, and
the move is the paint: the record holds which place the thing was in at every act without it. Which acts of two records
go together is told by more reads: by three vantages in the plane or two in space, as finely as the places go. With two
in the plane nothing tells it, and it would have to be kept with the records. The vantages' places and facing were given
here. The move with K held, and vantages not given, are still open. No wording is made; that goes to Tom.
