# Can the K places stand in for the place across?

24 December 2026 (Tom: "yes, work out whether K can replace that clause"). The first page puts in, for the read, that
on each read every place has one other across from it (R1828), and that a read has K places of its own (R1702, R1829).
On every read looked at in `plans/twisted-band.md` the two came to the same. This asks whether the second gives the
first. An argument on paper; `runs/k-for-across/check.py` works what fails when a part of it is dropped. Nothing here
is evidence about the world.

## The answer

**Yes, if the K places are said of every read, and hold it whole.** What lies across is then where the K places end.
That there is one, that it is mutual, that it is never the place itself, that it changes without a jump and that moves
carry it along all come out.

**And more comes out: that no place is preferred, and no member either**, where a, b and c are named so that each lies
across from the others. Three such always exist, and any three such are alike. So the read would rest on two things
and not three.

**It is not for nothing.** The K places are now asked of every read and not only of those between a, b and c. And that
going on past the last place changes only the names, which had been a result, is put in.

## What would be put in

1. *A third is possible.* As now, less the clause: relation a and relation b and every way they stand, without a gap;
   with a third, the side of home each stands on counts; any two places have one read between them, and reads join and
   cross without a jump.
2. *K places.* Each read has K places of its own, 2 or more, that hold it whole. One move of the whole relation space,
   which takes reads to reads, takes every place of the read to its next. From any home, K goes come to another place,
   which is what lies *across*, and K more come home, after 2K separate places. The moves carry a read's places, and so
   what lies across, to those of the read it becomes.

In what follows the relation space of three members is a surface and a read is in one piece, as in
`plans/one-across.md`. Write ι for K steps along a read M. It pairs M's places and leaves none where it is, since a
place that K steps kept would have fewer than 2K. A *move* is one made of the steps of the reads, so it carries what
lies across.

## The argument

**1. Every read closes, so any two cross.** On an open read a pairing without a jump leaves some place where it is,
and ι leaves none. So every read is a ring, a closed read meets every read (Salzmann 1969, Lemma 1.9), and the places
are a projective plane, closed, in kind the ordinary one.

**2. Going once round a read M is a move with M as its axis.** Let τ be K steps of M, as a move of the whole, and h =
τ twice. h leaves every place of M where it is. It is not no move: if it were, τ would be its own undoing, so a
reflection (Salzmann 1975, p. 217), and the axis of a reflection meets M in a place that stays, or is M. So h has the
axis M and a centre z. τ goes in either order with h, so it keeps z. As τ keeps no place of M, z is not on M.

**3. It is a reflection.** Take a read N through z. h takes N to itself and keeps only two places of it, z and the
place q where N meets M. It carries across along, so what is across from z on N is kept too, and is q. Suppose h twice
were not nothing. It then draws the places of each arm out of z toward M, or each toward z, and the same way on every
arm, since the arms out of z are one ring of arms and the way cannot change without a jump. So on N both arms are
drawn to q, say. But ι on N changes z and q over, goes in either order with h, and so would have both drawn to z. So h
twice is nothing: h is a reflection.

**4. One centre to an axis, one axis to a centre.** Step 3 shows of any reflection among the moves, with centre z and
axis M, that on each read N through z what is across from z is where N meets M. So z fixes M. And two centres z, z′ of
one M would, on the read through both, have the same place across. So M fixes z.

**5. Every place is a centre.** Take any place p and two reads M₁, M₂ through it, with centres z₁, z₂, which differ by
4. Let N be the read through z₁ and z₂, and w its centre. The reflection at z₁ takes N to itself, so by 4 it keeps w.
It keeps only z₁ and the places of M₁, and w is not on N, so w is on M₁. Likewise w is on M₂. So w is p.

So what lies across from p, over every read out of p, is one read, the axis of p. Write it p*. Then x is on p* just
when p is on x*: both say that on the read through them each is across from the other. This is a polarity in which no
place is on its own read. Nothing so far used K beyond ι, nor that what is across changes without a jump from read to
read.

**6. It changes without a jump.** Take a read M with centre z, and p another place than z. Where p* meets M is ι of
the place where the read zp meets M. (Call that place y. The read zp holds z and y, so its centre is on z* = M and on
y*, which is where y* meets M, and that is ι(y). And p is on zp, so p* holds its centre.) Reads join and cross without
a jump, and ι is one move's doing on the one read M, so this place changes without a jump with p. Two such reads M fix
p*, the second chosen with its centre off the read zp, so that the two are not met in one place.

**7. No place is preferred, and crossing names the ratios.** Take the moves with all they come near, and among those
the small ones: the moves that can be built from moves as near as you like to no move at all. In a Lie group two moves
of order two near enough to each other are carried to one another by a small move, and that move carries centre to
centre. Every place is a centre (5). So the small moves sort the places into lots, a lot being all that one place is
carried to, and there are no more lots than can be counted off one by one.

*No lot is a single place.* Say the small moves keep q. Each reflection takes kept places to kept places, since it
carries small moves to small moves. On each read through q some reflection takes q to another place of that read. So
there would be a kept place on every read through q, too many to be counted off.

*No lot is a line of places.* Say q's lot is one, B. Take x and y on q*, each across from the other. The reflections
at q and at x keep q and so act on B, and a move of a line of places that is its own undoing, keeps a place and does
not turn the line round is nothing on it. The reflection at q is not nothing on B. So either the one at x is, or the
two taken together are, and together they are the reflection at y. A reflection keeps its centre and its axis and no
more, so B lies on the read qx or on the read qy. The same goes for another such pair x′, y′. So B is q alone, which
it is not.

So each lot has room round it, and as the places are in one piece there is one lot: any place can be carried to any
other. By Salzmann's theorem the plane is the ordinary one and crossing names the ratios. The polarity is then a sum
of three squares, all of one sign as no place is on its own read, and the moves are turns. They are all the turns,
exactly: there is a half turn about every place (3 and 5), and any turn is two half turns. What the K steps make of
(a, b) is (−b, a), and the law is the Cauchy.

This ending uses nothing of `plans/crossing-source.md` (its limits of reflections, its lemma on four places, its
finite groups), nor step 6. It replaced one that did, when the note was written (24 December 2026).

**8. No member is preferred.** Name a, b and c so that each lies across from the others: a any home, b where the K
steps from it end on some read, c across from both, which is the centre of their read. This is a naming and has to be
said. K steps along the read of a and b change those two over and leave c. The turns take a, b, c to b, c, a, and
change a and b over with c turned round, which is the same place. So the members are alike, one of a counts as one of
b, and the thumb is 1. It need not be put in.

## In standard terms

Let P be a surface whose lines are closed, connected subsets, any two points on exactly one line, joining and
intersection continuous and intersection stable (a stable plane in Löwen's sense, of dimension two). Let G be a group
of its automorphisms. For every line M let there be K_M ≥ 2 and σ_M in G with σ_M(M) = M, acting on M so that every
orbit has exactly 2K_M points, and put ι_M for σ_M to the power K_M on M. Suppose g ι_M g⁻¹ = ι_{gM} for all g in G
and all M. *Then P is the real projective plane, and G is a conjugate of SO(3).* Only ι_M is used, so K_M may differ
from line to line.

**The note.** `papers/k-note-long.tex` and `papers/k-note-long.pdf` (`k-note` until 25 December), three pages, for a specialist to check (Tom: "yes, write
the note for a specialist"): theorem, facts used, proof and three questions. It asks only for the pairing on each
line, induced by a move. Another Claude, briefed to break it and not shown this plan, found no step wrong and no
counterexample. It put right the reason given for one classical fact and a remark that claimed more than its example
shows. No mathematician has read it. On 25 December a second theorem was added, for any count of 3 or more, odd or
even (`plans/odd-count.md`); the note is four pages now. The one to send
is `papers/k-note.pdf`, two pages (`plans/odd-count.md`, "Shorter still").

**A second proof.** The same day another session, not knowing of the note, proved the same theorem in standard terms
for the crossing note. Steps 1 to 4 came out alike; the ending went by limits of reflections, as R1829's does, and a
Claude briefed to break it found no step wrong. The note's own ending is shorter and asks for fewer facts, so it is the
one kept. That reader found that the pages of Salzmann 1975 cited for an involution being a reflection speak only of
planes of more than four dimensions (checked: "d = dim P > 4"). The fact holds, and both notes now prove it instead.

## What each part does

- *Of every read.* On the twisted band closed reads have their K places, of their own, and others have none that hold
  them. The reads do not all cross and steps stretch (`plans/twisted-band.md`).
- *Its own.* Let each read have K places that a move of the whole steps through, but let moves not carry them along. In
  the ordinary plane any choice at all will do, read by read. What lies across from a home is then not a read.
- *Hold it whole.* Three members 60 degrees apart on the ball have K like places between each two, which do not end at
  what lies across. The relation space is the same and so are its reads: home against across is still the Cauchy. It is
  only that those three are not each across from the others.
- *K of 2 or more.* The argument uses only the pairing, and so would do with one place on. K of 2 is what a bit takes.
- *A third.* A pair with the pairing alone has any rule that keeps it, the lemniscate's among them. The third brings
  mixture. So each premise has one job: joining gives mixture, and the K places give the change of names.

**Read for a break.** Another Claude, briefed to break the argument, went through every step. It found none false and
no counterexample. It showed that the moves are the turns exactly, where this had said only as near as you like. It
supplied the choice of the second read in step 6 and the uniqueness in step 7. And it found that step 8 needs a, b and
c to be each across from the others, which had not been said among the things put in: three members at other angles
keep both premises, and then no move carries one to another. The cited theorems were not opened again. That is not a
mathematician's review.

## What is known

Two web searches, 24 December 2026. The pieces are classical. A pairing of places and reads in which no place is on
its own read is an *elliptic polarity*. No finite plane has one (Baer, *Bull. AMS* 52, 1946, abstract read), so with a
third the places cannot be the remainders at a prime, though a pair's can (at p = 4k + 3). Some continuous planes that
are not the ordinary one do have one (Stroppel, "Unitals over composition algebras", abstract), so that what lies
across is a read for every home does not by itself make the plane ordinary. That a plane where every line is the axis
of a reflection made so must be the ordinary one was not found stated; a specialist may know it.

**Put right, 25 December 2026.** It was stated in 1962. Salzmann's Satz 5.5, with places and reads swapped, says that a
plane where every read is the axis of a move is the ordinary one. So step 2 above and that theorem give the ordinary
plane at once, and his 5.6 to 5.9 with step 4 give the turns. Steps 3 and 5 to 7 are a longer way to the same end. And
that a move which is its own undoing is a reflection is his Folgerung 2.4 (`plans/salzmann-1962.md`).

## Ruled, 24 December 2026 (R1830)

Tom, of the wording offered: "yes, record the ruling and change the first page".

> On each read, from any home, K places of its own hold it whole: K steps end at what lies across, and K more come
> home. With that, one place across need not be put in, nor that no member is preferred. Both come out, a, b and c
> being named so that each lies across from the others. So the read rests on two things, that a third is possible and
> the K places, and the K places are then asked of every read and not only of those between a, b and c.

The first page now puts in two things for the read and not three, with the naming of a, b and c. *One place across*
and *no member is preferred* moved to what follows, and the table's rows for them say which part of the K places is
dropped.
