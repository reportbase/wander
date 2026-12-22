# A breath in and a breath out

22 December 2026 (Tom: "seems to me the cautchy could be used by both reads and writes. it's just math, cauchy has
very unique properties to concrete the density to a single point. maybe sometime like the read is a breath in and
write is a breath out, both inverse cauchies at the Nexus."). An old picture of Tom's come back: "the compete
breath/exhale cycle results in the true size of 1" (R804). Exact, in fractions, by `runs/breath/check.py` (output
beside it). A candidate, not ruled, and the paper is unchanged.

## In short

**The arithmetic is there.** Draw the Cauchy in by any amount and let it out by the same amount. The two are each
other's inverse, and they are equal at one place only, the nexus.

**That breath by itself writes nothing.** It can always be undone, so it is a zoom and leaves no record.

**The breath that writes is the handover.** Out, a Cauchy goes to a wider Cauchy, and one bit falls out of it. In, the
bit has to come back. The one that breathes out writes, and the one that breathes in holds what a read can hold.

**K serves both ends.** A ring of K pointers, breathed out, is one place; one place, breathed in, is a ring of K. The
K written has to be the K read.

## In and out are inverses, and meet at the nexus

Give the Cauchy a width k, so that half its weight lies nearer than k. On the stage k is 1. Breathe in and k gets
small: the density gathers to a single place, home. Breathe out by the same amount and the width is 1/k: the density
thins toward the horizon.

- The exchange, s to 1/s, turns the one into the other exactly.
- Their densities are equal at s = 1, both k/(1 + k²) before the common constant, and nowhere else (4,000 cases).
- Their halfway places are k and 1/k, and k × 1/k = 1.

The last line is Tom's "true size of 1" in shares: whatever the breath, in times out is the nexus, the thumb. It takes
no total and no π, so it does not bring back the old giving of 2/π to the read and π/2 to the write (R1042, R1603).

There is one more thing on the ring. Home and the horizon are one place there, the join. So the breath in and the
breath out set off from the nexus on its two sides and end at the same place.

## Which of this is the Cauchy's own

Less than it seems at first, and it should be said plainly.

- *Meeting at the nexus is any law's.* Turn any density over by s to 1/s and it is unchanged at 1.
- *In and out being the same law, narrow and wide,* is had by every law that the exchange leaves alone. 1/(1 + s)²
  does it too.
- *Gathering to a single place* is had by any law made narrow enough.

What the Cauchy adds is that it can do this **about any place**. Turn a breath in at home, and it is a breath in
somewhere else, of the same kind (4,000 cases); no place is special. The turns and the breaths together carry the
Cauchys into Cauchys, every place and every width, from one single point to the even stage. That is classical, and it
is what the Cauchy is known by (Knight 1976; McCullagh 1996).

## The breath that writes

Drawing in by k and letting out by 1/k is one to one. Nothing is lost, so nothing has to be kept. It is a change of
thumb.

The cycle's own breath out is the handover, and it is two to one. Checked, for a Cauchy at any place and of any width:

- **Out.** The handover takes a Cauchy to a Cauchy. The place and the width go together, as one number, by the
  handover's own rule. Which side of the nexus each share stood on falls out. That is the write.
- **In.** Halve each share, and give each its side back. With the right chances for the two sides the first Cauchy
  returns exactly. The chances are plain fractions, and on the stage they are even. Without the side there is no way
  back.

So the way in and the way out are inverses here too, but only with the record between them. This is `keeper.md`'s step
with a density on it: one share breathes out while the other breathes in, by the same two. The first drops a side, and
the second takes it as a place. **Write and read are then one breath seen from its two ends**, and exchanging the ends
turns the one into the other.

## How long a breath lasts

A breath in of width 1/16 takes 6 handovers to come within a hundredth of the stage. Width 1/256 takes 10, and
1/65,536 takes 18. So each handover spends one bit of narrowness, and about two more finish it. **How far in it was
drawn is how many writes it has in it.** A true single point never comes to the stage at all: it stays one point, and
has no end of bits. The stage, even, is where the breath has nothing left to give: there it stays, and each further
side is an even bit.

## K on both sides

Added the same day (Tom: "k could used in the write as well. reading and writing k, via the cautchy rings"). It can,
and it comes out cleaner than the breath by two. `runs/breath/rings.py`, output beside it; in fractions but for the
Cauchy's own lines, which are floats.

**A ring of K pointers and a single place are the two ends of one breath.** Take a ring of K pointers, evenly laid on
the Cauchy. Breathe out by K, the K-fold step: all K land on one place, and what tells them apart is how many times
each crossed the join, 0, 1, up to K − 1, each once. Breathe in by K: the one place opens into the ring of K, a
pointer in each slot (K = 2 to 64, none wrong). So the K to be read are the K slots of a ring, and the K that is
written is the count of crossings. The count dropped by the one ring is the slot of K the other ring holds, and
exchanging the two undoes the step. This is Tom's "single point", met on the ring: K pointers gather to one, and the
one gives back K.

**The K written has to be the K read.** Let the one ring be read by K and the other take it in by M. If M is smaller,
two different starts end in the same place and something is lost. If M is larger, nothing is lost but part of the
second ring can never be reached. Only at M = K is nothing doubled and nothing left empty (K and M from 2 to 12, all
pairs). So K is not two numbers, one to read with and one to write with. It is one, shared by the two ends of the
step.

**When the keeper can tell.** Let the second ring be seen only in L places. It always tells the last write exactly
when K divides L, and the last d writes exactly when K, taken d times over, divides L. Otherwise some of its places
lie across an edge, and there it cannot say: with K = 3 and L = 4, half of them. That is the tie of R1715 again, one
ring landing on another's edges, and here it decides whether a record can be read back whole.

**A Cauchy of any width goes the same way.** Out by K, a Cauchy goes to a Cauchy (K = 2 to 16). One K-fold step spends
log₂ K bits of its narrowness at once: begun 2⁻¹⁶ wide, it comes within a hundredth of the stage in 18 steps of two, 9
of four, 5 of sixteen and 3 of 256. And K then M is KM in one, with the crossings running together as digits do.

**What this does not say.** K is still put in, on both sides at once; that a thing has a K, and which, is open as
before (R1659). That the two are equal is so *if* nothing is to be lost and no room is to be wasted. A record in the
world may well waste room. The K-fold step is classical, the baker's step by K and the digits of a number; this
section was not searched for.

## The Cauchy for both

The paper has the Cauchy as one function with two uses (§2, "One function, two uses"; R1699): the read's stage, and,
classically, the law of a record, which is a write. Tom's remark fits that. What the breath adds is how the two uses
join: the wide end is the stage, the narrow end is a record of one place, and the handover goes from the one to the
other a bit at a time.

It does not change the rule that the stage is a premise and no law the data must follow (R1695). A record laid down by
some play may have any law at all. That a write *can* be a Cauchy is shown; that writes in the world *are* is not.

## What it does not say

- *That a read or a write breathes.* It is a picture (R1332).
- *That anything draws the density in.* In the cycle that is the slot kept, and keeping a slot exactly leaves a slot
  with edges and not a narrow Cauchy. The way in above is by sides given back, one at a time.
- *That the handover picks the Cauchy.* It takes other families to themselves as well; the wrapped normal is one. It
  is the turns and the breaths together that pick it.

## Classical, and what was not found

Every piece is classical: the inverse of a Cauchy of width k is one of width 1/k; the Poisson kernel gathers to a
point; the doubling squares the circular Cauchy's one number. Kent has the last kind of step, doubling and halving on
the circle, as a tie between two families. One search, read as a summary, did not find in and out put as a write and a
read, or the bits in a breath counted this way: thin. The wording is ours. No new number (R1698).

## A wording, if it is to be ruled

*The Cauchy serves both the read and the write, and K is one number on both sides. A ring of K pointers let out by K
is written as one place, and what is dropped is the count of crossings of the join; one place drawn in by K is read as
a ring of K, and the count is its slot. The two are one step seen from its two ends, and exchanging the ends undoes
it. The K written is the K read, if nothing is to be lost and nothing left empty. Under it a Cauchy goes to a wider
Cauchy, and how far in it was drawn is how many bits it has to write. Drawing in and letting out by a change of width
alone, k and 1/k, inverses equal only at the nexus, is a change of thumb and writes nothing.*

*Later the same day (R1751; Tom: "the paint does not change when it is read."): the breath in is not a read, since a
read leaves everything where it was. What this note works is a step out and its reverse on the stage. The checks stand;
the words "read" and "write" for the two steps do not. The read by itself is in `plans/read-alone.md`.*
