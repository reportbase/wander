# Which side each stands on, with three members

24 December 2026 (Tom: "yes, work out the gap"). Reading the paper again, Claude found that its first page and its §1
do not fit. §1 says a relation is never negative (R240), so three members make a triangle, every (a, b, c) with no
part negative. The first page says that any place can be home, that any two reads cross in one place, and that a step
moves the whole relation space, taking reads to reads. This asks whether both can stand.
`runs/three-sides/check.py`, its output beside it. Nothing here is evidence about the world, and the wording at the
end is ruled since (R1827).

## The answer

**Not of the triangle alone. With three members a place also says which side of home each stands on, against the
others.** The first page is right of all those places. They are four triangles like the first, and together they are
the hemisphere one vantage faces. Nothing has to be put in for this: the K places force it. No number changes.

For a pair, every way a and b stand with neither negative is enough. Its steps run past the end too, but its ring takes
them back.

## Inside the triangle the first page fails

- *Two reads need not cross.* On one read a is twice b and c together; on another b is twice a and c together. No
  amounts do both. They cross at (−2, −2, 1). Of a million pairs of reads drawn through places of the triangle, 0.745
  cross in it.
- *Most places have nothing across from them.* Across from a = b = c is a + b + c = 0. The same goes for any place
  where all three are present.
- *A step leaves it.* One step about c carries 1/K of the triangle's places out: half of them at K = 2.

## Why the triangle cannot be mended from inside

A move that takes the triangle onto itself, and reads to reads, takes each member to a member. All it can do is rename
the members and scale them (classical, and checked over every table of whole numbers 0 to 2). A step with K of 2 or
more has to take a to a place between a and b. So no such move is a step. **The triangle by itself has no K places
alike on any read.** The first page's third thing needs more places than §1 allows.

## Which places, and why exactly those

Turn the triangle by the steps and see where it goes.

- The quarter turns about a, b and c take it onto four triangles, by sign: none negative, or one of a, b and c with
  its sign against the other two.
- The four hold every place, each a quarter of the weight. No fewer will do, since each is the first one turned.
- To have a part negative is to stand on the other side of home from the others. Only that is said. All three signs
  turned round is the same place, which is the sign no read sees (R1798).

R240 said as much when it was ruled: a sphere's other octants are "the same wedge faced another way".

## Why they cannot be read back, as a pair's can

For a pair the paper reads a negative ratio back by t to −1/t (§2, "What a negative ratio is"). That is a quarter
turn, and a quarter turn and a step about the same member can be done in either order. So a pair read back at every
step, or once at the end, comes to the same.

With three it does not.

- Read back about c, (3, 1, 2) and (−1, 3, 2) are one place. One step about a takes them to (1, 3√2, 3) and
  (1, √2, 5), which are two.
- Drop the sign instead, and (3, 1, 2) and (3, 1, −2) are one place. The same step takes them to two again.

*No other way of reading back will do.* Suppose two places that are not opposite each other were counted as one, and
the steps agreed. Every turn that leaves the first where it is would then make a whole ring of places one with it, and
from there every place would be one place. The steps come as near as you like to every turn (R1824). At K = 2 and 3,
starting from a and its quarter turns, no place tried is farther than about 3 degrees from one that would have to be a (computed).

Opposite places can be counted as one, and have to be, or two reads would cross twice. So the four triangles are
neither too many nor too few.

## What the four are

**The hemisphere one vantage faces.** From home a, what lies across is a whole ring of places, b and c on either side,
and the reads toward all of them cover one hemisphere. §10 already says so (R1772): its ring counts the sides. The
weight over the four is 2π, and over the first alone π/2, in the declared total's terms.

**"A read" has been two things.** From home to one place across is a quarter turn, and that is what a vantage has.
"Any two reads cross" is said of the read carried on past the place across. After K steps it is across, and after 2K
it is home again. It is home's two sides together.

## What stays as it was

- Every number. In each of the four triangles b against a has the Cauchy's edges, 0.414, 1 and 2.414 at K = 4, and
  each member is the greatest a third of the time. J, the bit and the mechanism are a pair's.
- How much there is of a member is never negative. The sign is no amount.
- A pair alone, with its ring of K closed by the join.
- That a = b = c is where none is preferred. There are four such places now, one in each triangle, and a step can take
  any place to any other as near as you like, so the middle of the first triangle is not a special place.

## What could be done instead

Keep the triangle, and say the first page of pairs only: each pair has its K places, and no step moves the third
member's part along with it. Then the pairs keep their Cauchy, by mixture and the change of names. But no place is
preferred, nearness, and mixture itself no longer come out, since all three come from steps about different members
done one after another. That gives up what R1819, R1824 and R1826 gained. It is not recommended.

## What it touches

- The wording offered in `plans/one-across.md`, that on each read every place has one other across from it, fails in
  the triangle in the same way. With the sides counted it stands.
- R1721's triangle is every way the three stand as amounts. It is one of the four.
- R1737 closes the triangle by turns about one member. That keeps the quarter turns about c, and loses the steps about
  a and b, so it is a way to close what one pair reads. It is not the relation space the first page speaks of.

**Not shown.** That a move taking reads to reads is of the kind checked here rests on crossing naming the ratios, and
that is still the sketch it was for any continuous plane (R1826). **Not searched for**: this use of it. The pieces are
classical: the projective plane is four triangles, and the turns of space have no way of grouping places but one place,
two opposite ones, or all. No new number (R1698).

## Ruled, 24 December 2026 (R1827)

Tom, of the wording offered: "yes".

> How much there is of a, b or c is never negative, and for two members the ways they stand with neither negative are
> enough. With three, a place also says which side of home each stands on, against the others. A negative part says
> that and nothing more. This is not put in: the steps between a read's K places give it. The first page is said of
> all these places, which are four triangles like the one with none negative, and are together the hemisphere one
> vantage faces.

The first page's first thing now says "with a third, the side of home each stands on counts too", and that any two reads,
"each carried on until it comes home, cross in one place". §1 says "never negative" of how much there is, and §2 has the
argument, "Which side each stands on".
