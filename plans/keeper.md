# The keeper, through our own reading

22 December 2026 (Tom, of `keeping.md`: "I don't think we have anything new to say about this. it might be interesting
to explore however through our reading"). So `keeping.md` is not ruled, and stays as a note on what is known. This one
asks the question again with nothing but shares: the ring, the join, the nexus, the handover and the capacity. No
motion, no warmth, no quantum mechanics. Exact, in fractions, by `runs/keeper/check.py` (output beside it). Not a
ruling; the paper has it as a passage in §5 (Tom: "add the passage to section 5").

## In short

**What one relation space drops by crossing its join, a second one holds as a side of its nexus.**

**Keeping is the same step as reading on, with the two exchanged.** The bit goes out of the one by the handover, and
into the other by the handover run backward.

**The capacity to keep is the capacity to read.** A keeper of K places holds log₂ K bits, and the next one pushes the
oldest out.

## What gets dropped

The handover (§5) adds a share to itself and lays it over the whole relation space again. Two shares always land
together, s and s ⊕ 1. They stand one on each side of the nexus (2,202 shares, exact). So after the handover the share
no longer says which side it came from. That is the bit.

There is a second way to say the same thing. A share added to itself crosses the join exactly when it stood past the
nexus. *Which side of the nexus* and *whether it crossed the join* are one bit. The first is where it stood. The
second is what happened to it.

After the step, the crossing is not in the share. A ring holds a place and not the times round.

## Something to hold it

Take a second share, t, and let it take the bit in this way. Halve t. Every share has two halves, one on each side of
the nexus. Take the half that lies on the side s stood on. So

- s is handed over: added to itself, spread out, its side dropped;
- t is handed back: halved, drawn in, its side now the one s had.

Nothing is dropped from the two together. And to undo it, exchange the two and take *the same step* (69,458 pairs,
exact). There is no second kind of step for keeping. The one that writes from s into t writes from t into s when they
trade places.

So the crossing in the one is a place in the other. To the first it is times round, which a ring cannot hold. To the
second it is a side, which is just what a read holds. **A write, for one relation space, is something a read could
hold in another.** The ring's half turn, which swaps the nexus and the join (R1735), is the same swap seen on one
ring.

It works for any K and not only two. Hand over K-fold, and the slot of K is the number of crossings in the one and the
place among K in the other (K = 2 to 32, exact).

The stage is the same for both. Slots of equal weight in the two go to slots of equal weight, one to one. The first is
stretched by two and the second drawn in by two.

## How much it holds

Give the keeper a capacity of K places. After many writes, the place it stands at is the last log₂ K bits, read off as
a slot (K = 2 to 256, exact). The next bit pushes the oldest out. So the same K that says how finely a read is held
says how far back a keeper goes. Reading them back gives the newest first.

What is pushed out is dropped again, unless a third holds it, and so on down a row. In whole numbers that is a
counter: rings side by side, each moved on one place when the one before it crosses its join. Five rings of 2 are one
ring of 32, three rings of 10 are one ring of 1,000. **Any finite row of keepers is only a bigger ring.** It has a
join of its own, and the crossings of that one nobody in the row holds.

So, in our terms, there is no last keeper. Every write is kept by some other ring's place, and the biggest ring there
is always has times round that it cannot tell. This is what `keeping.md` found with loops of others, come to from the
inside.

## What it says for the join

Tom's first conjecture is that the join is how reads and writes are connected (R1704). Here is a plain form of it in
arithmetic: one act is a crossing of the join on one ring and a place on another, a write to the first and a thing to
be read for the second. It is exact, and it uses only the handover.

It does not prove the conjecture. **Nothing in the first relation space makes a second one exist.** By itself the
cycle drops the bit, and all is well with it. The second share is put in, by asking that nothing be dropped. Once that
is asked, a second share taking the bit in like this is the least that will do, and it is the only way up to renaming
(Rokhlin's theorem, classical). So the law put in is the same one as in `keeping.md`. What our reading adds is the
form the keeper then has to take.

## What it does not say

- *That things in the world keep in this way.* The kick, the photon and the stone were not put in these terms.
  (Later the same day the kick was tried: one act of this form, and no repetition; `kick-keeper.md`.)
- *Anything of a part kept* (R1750). Here a bit is kept or not.
- *That the keeper reads the first*, or that anything does.
- *That this picks the Cauchy.* The weight is the premise it was (R1695). The same step can be written for other laws
  the cycle leaves unchanged on their own maps.

## Classical, and what is ours

The step on two shares is the baker's map, stretch one way and draw in the other, in shares and not in lengths. That
it is the doubling made lossless, with the past kept in the second number, is textbook (Hopf; Rokhlin's natural
extension). Essay 42 has the baker's fold and the paper's §5 names it, but neither had the second share. A row of
rings that carry is an odometer. One search did not find the step in shares, nor a crossing of the join in one read as
a side of the nexus in the other: thin, and it is a renaming of a known thing. No new number (R1698).

## In the paper

The wording offered, put in §5 the same day beside the conjectures about the join, saying:
*what one relation space drops by crossing its join, a second can hold as a side of its nexus. The step that does it
is the handover for the one and the handover run backward for the other, and it undoes itself when the two are
exchanged. A keeper of K places holds log₂ K bits. That there is a second is put in.*

## As it stood in *Reads and Writes* §5 until 29 December 2026

*Kept here word for word when §5 was shortened (Tom: "Apply and go on"; `plans/section-5-cuts.md`, C). The paper now
gives the result and points here for the figures.*

**A second ratio, to hold the crossing** (`plans/keeper.md`). The record of crossings has a plain form in ratios. What
one relation space drops by crossing its join, a second can hold as a side of its nexus. The handover adds a ratio s
to itself, and s and s ⊕ 1, one on each side of the nexus, land together; which side it was is dropped. Let a second
ratio t take it. Every ratio has two halves, one on each side of the nexus, and t is halved to the side s stood on.
Then nothing is dropped from the two together, and the step undoes itself: exchange the two ratios and take the same
step, and each is back (69,458 pairs in fractions, none wrong). So the bit goes out of the one by the handover and
into the other by the handover run backward, and one act is a crossing on one ring and a place on another: times
round, which the first cannot hold, and a side, which is how the two stand.

With K places in place of two, the crossings in K steps on the one ring are the place among K on the other (K = 2 to
32). A keeper of K places, K a power of two, holds the last log₂ K bits and the next pushes the oldest out, so the
capacity to keep is the capacity to read. A row of rings, each moved on by one when the one before it crosses, is one
bigger ring, whose own crossings none in the row holds; so there is no last keeper.

*The baker's fold* shows it with dough (`bakers-fold.html`, `runs/bakers-fold/fold.py`). Raisins are put in a slab, and
it is stretched to twice its length and its far half laid on the near one, again and again. Where a raisin is along the
slab is the first ratio, by the share of its weight, and how high it lies is the second. Taken back by both, every
raisin is where it was put. Tell only K heights apart, and after n folds a raisin could have come from 2ⁿ/K places once
that is more than one. Cut and laid on, the far half goes as the handover takes it. Folded over, as a baker does it, it
is turned round, and that is the handover with s and 1/s exchanged on the far half. As much is told either way. The
dough is an aid, and its two ends are lengths of one stuff.

This is a form for the record of crossings, and no proof that only a record can hold them. Nothing in the first
relation space makes a second exist: the second is put in, by asking that nothing be dropped. In the world one act of
this form is found, in a kick and in any meeting that keeps the speed (§14), given the laws of motion; a row of kicks
does not repeat the act on what it leaves, which is what the cycle does. The step is the baker's map, spreading one
number and drawing in the other, and that the two numbers together are the least that make the doubling lossless, and
the only such up to renaming, is classical (Rokhlin 1961, as Bruin and Kalle 2014 give it); the statement in the join
and the nexus was not found, on one search.
