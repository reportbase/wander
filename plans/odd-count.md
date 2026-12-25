# What does an odd count of places right round each read leave?

25 December 2026 (Tom: "yes, work out what an odd count leaves"). The first page of *Reads and Writes* puts in that
from any home K steps come to *another* place and K *more* come home. So the count right round a read is 2K, which is
even. `plans/clauses.md` (9) left open whether an odd count on every read still leaves only the ordinary relation
space. An argument on paper with a script, `runs/odd-count/check.py`. A second Claude, briefed to break it, went
through every step, found none false and no counterexample, and supplied reasons in (4), (7) and (9). No mathematician
has read it. Nothing here is evidence about the world, and no number is new (R1698).

## In short

1. **Yes, it leaves only the ordinary relation space.** Let every read have a count n of places, 3 or more, odd or
   even, one move of the whole taking each to the next, and moves carrying a read's places along. Then the moves are
   the turns, the weight is the Cauchy, and no place is preferred.
2. **What lies across comes out as well,** though with an odd count no step lands on it: it is half way between two of
   the read's places.
3. So the even count is not needed for the stage. What it gives is that what lies across is *one of the read's own
   places*. That is what a bit takes, home or across, and what makes K, half the count, a whole number.
4. The argument is shorter than R1830's (`papers/k-note-long.pdf`), and takes in every count but 2. For a count of 2 the
   note's own argument is the one there is.
5. **Less still will do for the ordinary relation space** (R1842; "Shorter still", below): it is enough
   that reads close, and that every read has a move of the whole which keeps it and leaves none of its places where it
   was. Moves carrying a read's places along are for what comes after: the turns and the Cauchy.

## What is put in

Places are a surface in one piece. Any two have one read between them; reads are in one piece, and join and cross
without a jump. On each read M one move of the whole, σ, takes every place of M to its next, and n goes come home,
after n separate places, n being 3 or more. Moves carry a read's places along: a move that takes M to M′ takes the
steps of M to the steps of M′, forward or back or by some other number of them.

## The argument

**1. Every read closes, so any two cross.** On an open read a step that comes home after n goes keeps some place where
it is, and σ keeps none. (As in R1830, with Salzmann 1969, Lemma 1.9.) The places are then a closed projective plane.

**2. A read's step keeps that read and no other.** Another kept read would meet M in a kept place.

**3. The step comes to nothing after n goes or 2n.** Let h be n goes of σ. It leaves every place of M, so if it is not
nothing it has the axis M and some centre z, which σ keeps too, so z is not on M. Take a read N through z. h keeps N,
and on N only z and the place where N meets M. h carries N's places along, so some number of goes of h gets on with
N's step on N, and that step then takes the places it keeps there to one another. They are two, and the step keeps no
set of one or two places, n being 3 or more. So that number of goes of h is nothing. A move that comes to nothing and
keeps a place of a ring N is nothing after two goes on it, so h is nothing after two.

**4. There are few lots.** Take the moves with all they come near. They are a Lie group (Salzmann), and in one, two
moves near each other that both come to nothing after m goes are carried to one another by a small move. (Montgomery
and Zippin, on small groups near each other.) That small move carries the one read each keeps to the other's (2). So
the small moves sort all the reads into lots, and there are no more lots than can be counted off.

**5. No lot is a single read.** Say the small moves keep M. For any other read N, N's step takes M to another read,
and carries small moves to small moves, so that read is kept as well. The two cross in a kept place q. On every read
through q its step takes q to another kept place, so every read through q is kept. These are too many to be counted
off.

**6. No lot is a line of reads.** Say M's lot B is one. σ keeps M and takes B to itself. A move of a line or a ring
that comes to nothing and keeps one of its members is nothing on it after two goes. So two goes of σ keep every read
of B. But two goes of σ keep no place of M, n being 3 or more, and so, as in (2), no read but M.

**7. So there is one lot.** Each lot has room round it, and the reads are in one piece. Any read can be carried to any
other, so by Salzmann's theorem, said of reads in place of places, crossing names the ratios. The small moves then
hold all the turns, since the places are a closed surface and those moves that make a closed set already carry any to
any other (Montgomery); and nothing lies between the turns and every move there is that takes reads to reads
(classical).

**8. They are the turns.** If they were every move, some of the moves first given would stretch a read: near any move
that stretches there are only others, and the moves first given come near them all. A stretch of M keeps two places of
M and no more, however often it is made. As in (3), some number of goes of it gets on with M's step, which would then
keep those two as a pair, and cannot. So the moves are turns, and come near every turn. The weight that is even under
them is the Cauchy, and every place is like every other.

**9. What lies across.** Where the count is the same on every read, or the counts have a common part of 2 or more, the
moves are all the turns and not only near them, since the turns by one part of a round, about every centre, make every
turn (classical). Where they have none, that the moves are all the turns is not shown. With an odd count a half turn
is made so: (n − 1)/2 goes about one centre and as many about another. So there is a half turn about every place, and
what lies across from a home on a read is where it meets the axis. With an odd count this is never one of the read's
places from that home. It is half way between the two farthest.

## What each part does

- *Three or more.* Steps (3), (6) and (8) use only that no set of one or two places is kept by a step. That shuts out
  the saddle's edge, which a read meets in one or two places, and any stretch, which keeps two.
- *On every read.* Used in (5), as the twisted band shows it must be.
- *Moves carry a read's places along.* Used in (3) and (8). Without it the moves may be every move there is.
- *An even count.* Used nowhere.

## Three places, worked

With three places right round, a step takes a to b, b to b − a, and that home. Named by two neighbours the law is
1/(1 + s + s²), the first page's row for three members 60 degrees apart. That is the Cauchy, named by two places that
do not lie across from each other: with t = (2s + 1)/√3 it is 1/(1 + t²). Across from a is s = −2, half way between b
and b − a. The renaming a → b → c, and the renaming back with one sign turned, together are a half turn (exact).

## Shorter still, from what is known of planes

Added the same day (Tom: "yes", to rewriting the note for Rainer Löwen round the argument above). It is written in
standard terms in `papers/k-note.pdf`, two pages. The Claude asked to break the first draft found that Salzmann's list
of the planes with many moves answers a question the draft had left open. Another Claude read the result for a break
and found no error, only wording to close; no mathematician has read it.

**What comes out.** Say only that reads close into rings, and that every read has a move of the whole that keeps it and
leaves none of its places where it was. A finite count gives the closing, as in (1) above; on an open read a slide
would leave no place where it was, so without a count the closing has to be said. Nothing is said of how the moves on
different reads go together. Then the relation space is the ordinary one, and crossing names the ratios.

1. A read's move keeps that read and no other. So the moves are too many to be counted off, and there are small ones.
2. The small moves together keep no place and no read. Were a place kept, each read through it would have another kept
   place, by its own move, and so be kept. Then every read through either place is kept, and so every place.
3. So there are at least three free numbers in the small moves: fewer would leave a place or a read kept.
4. The planes with that many are all known (Salzmann). Beside the ordinary one, one family has no place and no read
   kept by all its moves. Its reads bend at a ring, and inside the ring they are as in the ordinary one. A move keeps
   the ring. So on a read that crosses the ring it takes the piece inside to itself, and leaves some place of that
   piece where it was. So that family is out.

**What the count and the carrying are for.** With them the moves are turns, by a short check of which lots of moves
are left in the ordinary relation space. Without the carrying the moves could be every move there is. So the ratios
do not rest on it, and the Cauchy does. Nor does any place being carried as near as you like to any other: the moves
come near all the turns or near every move there is, and either way that follows. (Put right the same day. This
paragraph had said that "no place is preferred" rests on the carrying.) A count of 2 is taken in as well.

**The cost.** This leans on Salzmann's list, which is long work by others and was read only as two later surveys give
it. The argument further up does not use the list, and stands beside this one as a check on it.
Both of the longer ones are in `papers/k-note-long.pdf`.

**Without the list**, 25 December 2026. Salzmann's paper of 1962, read whole, gives enough to do without it. The
argument is in `plans/salzmann-1962.md`, "Without the list"; a wording for R1842's last sentence is offered there.

**Ruled**, 25 December 2026 (R1842; Tom, "yes, record the ruling and add it to section 2"):

> Where a third is possible, that moves carry a read's places along is not needed for the relation space to be the
> ordinary one. It is enough that reads close and that every read has a move of the whole which keeps it and leaves
> none of its places where it was. The carrying is what makes the moves the turns and the weight the Cauchy. Argued,
> not proved, and it leans on Salzmann's list of planes.

The first page keeps its words, since it needs the Cauchy too.

## For a pair alone

Two members with no third have less. There an even count gives the change of names, and the third brings mixture
(R1830). With an odd count a pair alone has no place across at all, and any rule that its steps keep will do. So the
even count is needed where nothing is said of a third, and not where a third is possible and every read has its
places.

## What is known

One web search did not find it stated. The pieces are classical: Salzmann on planes of two dimensions, that one whose
moves carry any place to any other is the ordinary one, and Löwen's work on planes with reflections is near it (named
by the second Claude from memory, not opened).

**In standard terms.** Theorem 2 of `papers/k-note-long.pdf` (Tom: "yes, add the new argument to the note"). Another Claude
refereed it as written there: no false step, and a citation put right. Not settled: whether the moves are all the turns
where the counts on different reads have no common part, and, by that argument, a count of 2 on some reads with
odd counts on others ("Shorter still" takes it in).

## Ruled, 25 December 2026 (R1841)

Tom, "yes", asked "Shall I record this ruling and add the passage to section 2?".

> That the count of places right round a read is even need not be put in, where a third is possible. Any count of 3 or
> more on every read, odd or even, gives the ordinary relation space, the turns, the Cauchy, and one place across from
> every home. What the even count gives is that the place across is one of the read's own places, so that a read can
> leave a bit and K is a whole number. Argued, not proved.

The first page keeps its words, since K is counted from home to what lies across. §2 "What the even count is for" says
the rest.
