# Does "any two places have one read between them" have to be put in?

25 December 2026 (Tom: "yes, work out whether that clause has to be put in"). The first page of *Reads and Writes*
puts in that any two places have one read between them. `plans/clauses.md` found why there cannot be *more* than one,
and left open whether there must be *at least* one (its 3a). An argument on paper with a script,
`runs/near-places/check.py` (exact). A second Claude, briefed to break the first draft, broke none of the three
results below and found a gap in one step and five loose wordings; "Put right", at the end. No mathematician has read
it. Nothing here is evidence about the world, and no number is new (R1698).

## In short

1. **It cannot go.** There is a relation space with everything else on the first page's two things for the read, in
   which most pairs of places have no read.
2. **It can be cut down to places near each other.** If any two places *near enough* have a read between them, and no
   two places have more than one, then any two places at all have one. The K places do this, by closing every read.
3. Within the ordinary relation space it need not be said at all, where a limit of reads is a read: the steps of two
   reads, for one K of 2 or more, come as near as one likes to every read there is.

## Why it cannot go

Take a ring of rings (in standard words, a torus): a place is two numbers x and y, each of which comes home after 1.
Let the reads be the rings in three directions only: along x, along y, and along both at once.

- No two places have more than one read between them, and two reads of different directions cross in one place.
- Each read is a ring told by one number. For any K, one move of the whole, a shift along the read, takes every place
  of it to its next; K steps come to another place, K more come home; it takes reads to reads; and every move carries
  a read's places along. This holds of every read, at every K.
- Reads join and cross without a jump. There is no gap along any read, and a limit of reads is a read. (A home has
  three reads and none between them; the first page asks nothing of that.)
- A third is possible, joined to both a and b: a = (0, 0), b = (½, 0), c = (½, ½). Each lies across from the others.
- No place and no member is preferred. Shifts carry any place to any other, and moves carry a, b and c to one another
  in any order. Every move there is, is a shift with one of twelve ways of renaming the directions, and all carry
  steps to steps (argued by the second Claude; the script tries the shifts and one renaming).

What is lost: two places picked at random have no read between them. Across from a home are three places and not a
read. Two reads in one direction never cross. Crossing names no ratios, so there is no mixture, and nothing gives the
Cauchy. And four places can each lie across from the others, where the ordinary relation space has three at most.

## What is enough

Say it only of places near each other: *round every place there is some room in which any two places have a read
between them; and no two places anywhere have more than one.* Take the places to be a surface in one piece with no
edge, and reads to be rings. Let reads join without a jump, place by place, and cross without one, which says too that
where two reads cross, reads near them cross near by. Then every place is joined to any home h.

1. *Reads near a read stay near all of it.* Suppose reads drew near to a read L, and yet each had a place that drew
   near to some y off L. L being a ring, y can be had as near L as one likes, so in the room of a place z of L. The
   reads would then draw near to the read of y and z as well. Take a third read that crosses both of these near by, in
   two places. Reads far enough along cross it twice, so they are that third read. The same goes for a fourth, and
   they cannot be both.
2. *The places joined to h leave no edge out.* Put a small ring of places round h, inside its room. Each has one read
   with h, which changes without a jump as the place goes round, and all of it does (1). So those reads together hold
   all their limits. Every other place joined to h is inside the small ring.
3. *They have room round each of them.* Let x, not h, be joined to h by the read r. Tell the reads of h near r apart
   by one number: where each crosses some other read through a place of r near h. Near x take a place p off r, and
   tell the reads of p near x apart by where each crosses r. Each read of h near r still crosses each of these near x.
   So two numbers give a place, without a jump, and different pairs give different places, since no two places have
   two reads. Two numbers so told apart fill a room round x (classical: Brouwer).
4. A part of the places with no edge left out and room round each of its places is all of them, the places being in
   one piece.

*Where each thing is used.* That reads close, which the K steps give, is steps 1 and 2. On the flat stage with a bite
taken out of it, a read being one unbroken piece, every place has room, no two places have two reads, and two places
either side of the bite have none. Its reads are no rings, and whole lines that draw near one grazing the bite draw
near both its halves. (Were "without a jump" said of whole reads from the start, rings would not be needed, and the
bitten stage would fail that instead.) That no two places have more than one is step 3. On the ball with opposite
places told apart it is step 3 that fails, at the place opposite. Any two places there are still joined, so the ball
shows the step fails and not that the result would. The torus above fails the near places, having three directions out
of a home and not all.

So with the K places, "any two places" may be said of near places alone. It is a clause made smaller, not one saved.

## In the ordinary relation space

There, take the reads between a, b and c and whatever their own steps bring, and no others. With K = 1 that is three
reads and no more. With K = 2 it is 3, 9, 21, 45, 93, 189, 381 reads after 0 to 6 goes, a go being one step about a, b
or c, and there is no end to them: a turn by a step of K of 2 or more about each of two axes, with their limits, gives
every turn (classical). So the reads reached come as near as one likes to every read. If a limit of reads is a read,
they are all there; if it is not, most pairs of places have none, and every read there still has its K places.

## What is known

Two web searches did not find it stated that near places are enough. The nearest are of planes where any two places
are joined to begin with: there a read that closes meets every other, and joining is without a jump of itself on a
surface (Salzmann; Löwen and Polster 2005). Classical pieces: Brouwer's theorem on rooms, the reads of three
directions as a three-web.

## Put right

The first draft said that there is no gap among the torus's reads; there is, at every home. It took it that reads
which close hold their limits together, which wanted step 1. It did not say that near reads still cross, nor how the
reads of h are told apart by one number. It gave the ball as a case where the result fails. It did not say what a go
is.

## Ruled, 25 December 2026 (R1840)

Tom, of the wording offered: "yes, record the ruling and add it to section 2".

> That any two places have a read between them has to be put in. Without it there is a relation space with every
> read's K places, and a, b and c each across from the others, in which most pairs of places have no read, and which
> has no mixture and no Cauchy. It is enough to ask it of places near each other: the K places close every read, and
> with no two places having more than one read, any two places then have one. Argued, not proved.

The first page keeps its plain words, "any two places have one read between them", and its table has gained a row. §2
"One read between any two" says what is enough.
