# Can the first thing lose a clause?

24 December 2026 (Tom: "yes, work out whether it can lose that clause"). The first page's first thing had three
clauses. One was that what lies across from a home is itself a relation space, read as any other is (R1819). R1826
added that any two places have one read between them, and that any two reads cross in one place. This asks whether the
first clause then follows from the others. `runs/one-across/check.py`, its output beside it. Nothing here is evidence
about the world, and the wording at the end is ruled since (R1828).

## The answer

**It cannot simply go.** Set three members 60 degrees apart on the ball, places opposite each other being one place.
Any two places have one read, any two reads cross in one place, a, b and c are alike under every renaming, and a turn
that takes reads to reads takes each of the K places to the next (exact). Yet the pair's law is 1/(1 + s + s²), with
edges for K = 4 at 0.366, 1 and 2.732, where the Cauchy has 0.414, 1 and 2.414.

**It can be cut to one place.** Put in its stead: *on each read, every place has one other across from it, and each
is across from the other.* That is said of one read, not of everything round a home. The whole clause then comes out.

**And the crossing comes out with it.** So the first thing would have two clauses after "without a gap" and not
three: any two places have one read between them, and on each read every place has one other across from it.

## Why one place across is enough, for a pair

The K steps take a to b. As b is across from a, a is across from b. A move carries what is across along with the home,
so where the K steps take b must also be across from b, and with one place across it is a. In the family
1/(1 + αs + s²) the K steps take b to αb − a. That is a only at α = 0, the Cauchy (exact). At 60 degrees apart b has
two places across, one each way round. So has every place on the flat stage (two buckets) and on the saddle's.

So for a pair this is *the change of names* over again. The two clauses do one job each: joining gives mixture, and
one place across gives the change of names.

## Why it is enough for the whole

*Reads close on themselves.* Were a read open, running on without end each way, a pairing of its places that changes
without a jump would have to leave some place paired with itself. One place across from another allows none. So every
read is a ring, and not only the reads between members.

*So reads cross.* The reads through one place are then rings that meet nowhere else. They fill the relation space, and
that makes it the ball with opposite places as one, in kind if not yet in measure. On that, any two rings like these
have to cross, and by the joining they cross once.

*And what lies across is a read.* Take the plane where crossing reads names the ratios.

1. No chain of steps can stretch a read. A stretch draws the read's places to one end and away from the other. The
   place across from the drawing end would have to be a drawing end too, and there is only one.
2. Moves that leave no place and no read alone, and stretch nothing, all keep one sum of squares (classical, from
   memory). So they are turns, and nearness comes out as R1826 has it.
3. The turn by K steps changes a and b over, so a and b are a quarter turn apart, and so are b and c, and c and a.
   Then c is left where it is by the steps about it, one of a counts as one of b, and what lies across from a is the
   whole read of b and c.

Checked for K = 2 and 3: of 104 ways of setting the three steps off this (turning about another place than c,
stretching c's part, or counting one of a as more or less than one of b, by as little as 0.05, 0.02 and 0.1), a chain
that stretches some read was found for every one. With none of the three, 1,560 chains stretched nothing.

## What is put in, and what is not shown

- That what is across changes without a jump from one place, and one read, to the next. It is "without a gap" said of
  the pairing, and has to be named.
- That it is mutual. Of the members the page says so already: any can be home and any of the others across.
- A relation space of three members, and no more, is what the crossing was argued for.
- That a plane of reads with these steps is one where crossing names the ratios is argued since (R1829, `plans/crossing-source.md`).
- The crossing's argument was put together here from memory. It has been looked up since: see the end.

**Not searched for**: this use of it. The pieces are classical (the middle-value theorem; the projective plane, on
which any two such rings meet; Burnside's theorem on groups of matrices). No new number (R1698).

## Ruled, 24 December 2026 (R1828)

Tom, asked whether to record the wording offered and shorten the first page to match: "yes".

> What lies across from a home need not be said to be a relation space. It is enough that on each read every place has
> one other across from it, each across from the other, and that this changes without a jump. That what lies across is
> itself a relation space then comes out, and so does the crossing of any two reads in one place.

The first page's first thing now says that any two places have one read between them, that on each read every place
has one other across from it, each across from the other, and that this changes without a jump. What lies across, and
the crossing of reads, are in what follows. It is said with the side of home each member stands on counted (R1827,
`plans/three-sides.md`): in the triangle alone a place where a, b and c are all present has none across from it.

## The theorems looked up, 24 December 2026

Tom: "yes", to looking them up and checking the argument against them. Three papers were opened. No step was found
wrong. One thing was used and not said, and one thing is new to the plan.

**Closed reads cross.** H. Salzmann, "Geometries on surfaces", *Pacific J. Math.* 29(2), 1969, 397–402, read whole.
Lemma 1.9: a closed line meets every line. Corollary 1.10: a closed surface of this kind is a projective plane, and in
kind the ordinary one. This is the step "so reads cross" above, with a shorter proof: the reads through a place off
the closed read make a ring, each place of the closed read gives a different one of them, and one ring cannot lie in
another without filling it.

**What it asks.** That the places are a surface; that each read is in one piece; that the read between two places
changes without a jump as they do; and that two reads that cross still cross when either is moved a little. The last
was used here and not said. It is weaker than any two reads crossing, which is what comes out. The first page now has
it, in the words R1829 was ruled in: reads join and cross without a jump. A textbook treatment (Polster and Steinke
2001) may show that it holds by itself; that was not opened.

**Why the pairing has to be mutual.** On an open read a pairing that is only without a jump can always go one way
along it and miss itself. Going back again is what cannot be done. So "each across from the other" is needed.

**Three kinds, and the clause picks one.** His theorem: such a surface is an open disc with every read open, or a
closed surface with every read closed, or a band with a half twist with closed reads through every place and an open
one too. R1819's three stages are the second (the ball) and two of the first (the flat, the saddle). The third was not
in these papers. An example is what lies outside the edge of the saddle's plane: from a, the reads toward b and near
it are closed and have a place across, and the reads toward c and near it are open and have none, since it would lie
inside the edge (exact, `runs/one-across/kinds.py`). All 3,240 pairs of closed reads tried cross there, and an open
one crosses all 81 closed ones, as the lemma says; the open reads a = 0 and b = 0 do not cross. So one place across on
*some* reads is not enough. In standard words it is the directions of space where there are two distances and a time.

**Moves that stretch nothing are turns.** H. Bass, "Groups of integral representation type", *Pacific J. Math.* 86(1),
1980, §1 read. Corollary 1.8: a group of matrices whose stretches are bounded, and that comes apart into pieces that
do not (one piece is the case here), keeps one sum of squares. The argument is Burnside's. Without the second
condition it fails: the moves of the flat stage stretch nothing and keep none. R1829 now gives the same end by another
way, so nothing rests on this alone.

**Order.** Nothing goes round. This gives crossing with no use of the ratios; R1829 uses the crossing to get the
ratios and the turns; what lies across is then a read.

**Still not shown.** R1829's own argument, that the steps reach every place, has been read by no mathematician. This
use of the theorems was not found, in seven web searches that were for the theorems and not for the use.

The band is worked out since: `plans/twisted-band.md`.
