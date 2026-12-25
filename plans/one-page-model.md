# The model on one page

24 December 2026 (Tom: "new numbers will come from increased clarity. the opportunity for new insights is from better
modeling and decreased complexity of the conceptualization"; "yes, write the one page model"). Now the
paper's first page (Tom: "yes, put it at the front of the paper"), where it carries its section numbers; the paper's
copy is the one to change. No ruling has its number. Checked by `runs/one-page/check.py`.

**Corrected the same day**, while the table of what is left when a thing is dropped was worked out
(`runs/one-page/drop.py`). The page said that the join alone sets α to 0. It does not: every α above −2 closes into a
ring of K like places, two buckets at α = 2 among them. What sets α to 0, and γ to 1, is that going on past the last
place changes nothing but the names. So the peak is exchanged for that and not saved. Lines 3, *The turn* and "What is
gained" are put right below.

**Changed the same day by R1819**: the paper's first page now puts in, for the read, that a third is possible, that no
place is preferred and a finite K (`plans/possible-third.md`). For a pair alone the three below come to the same
(`plans/swing-third.md`).

**And by R1824**: the second of those is now that no member is preferred, a, b or c; that no place is comes out
(`plans/preferred-place.md`).

**And by R1830**: two things for the read and not three, a third possible and K places on every read, a, b and c being
named so that each lies across from the others (`plans/k-for-across.md`).

**And by R1831 and R1836**: the next read is not the kept place's two ends. It is taken from what all the kept places
leave together, by a move, or from the last place, stretched, by the handover (`plans/clauses.md`).

**And by R1845**: for the write, home goes a step toward the kept place, always the same for a thing that moves and
halving for one that holds still; the stretch stands in the step's place (`plans/moving-record.md`).

**And by R1837**: that one number, b/a, tells how a and b stand is said, inside the first (`plans/clauses.md`).

---

**Put in for the read: three things.**

1. **Mixture.** There is relation a and relation b, and a read is every mixture of the two, all a to all b.
2. **None preferred.** Neither has a size, and naming a as b changes nothing.
3. **K places, joined.** A read has a finite number K of places, all alike. One step, itself a mixture, carries each
   place to the next. After the last comes the first again, with nothing changed but which of the two is called a.

**What follows.**

- *The share.* With no size, all that is left is how b stands to a, s = b/a. Swapping the names turns s into 1/s and
  leaves one place where it was, a = b, the **nexus**. One of a counts as one of b.
- *The turn.* K steps go from all a to all b and change nothing but the names. The only mixtures that do so are turns:
  the K places are the K equal parts of a quarter turn.
- *The density.* Let K be any number, and one density gives every K its equal places: 1/(1 + s²), the Cauchy. Half of
  it lies each side of the nexus, and it has no mean.
- *The bit.* At K = 2 the one edge is the nexus. One read leaves one bit.
- *The distortion.* A read of K places misses J of the whole, 0.189 at K = 2 and falling as 1/K².
- *The rest is paint.* Whatever shows up in the K places says nothing of any line above.

**Put in for the write: one thing.** 4. **Something in the world keeps one place of the K.** The place kept has two
ends, two ends are a relation space, and that is the next read. So there is a cycle, log₂ K bits a write, and a record
that has an order. (Changed by R1831: the two ends of a kept place do not lie across from each other, and the next read
is taken from the place kept; `plans/next-read.md`.)

**Put in for size: one thing.** 5. **The 1 is a length.** Then there are amounts, a total, the circle, π: geometry.

**Left to physics.** What a and b are, which K holds, which place is kept, and what keeps it.

---

## Where the paper's eight premises went

| The state page's premise | Here |
| --- | --- |
| A finite capacity, K a whole number of 2 or more | 3 |
| The linear rule | 1 (R1741, R1742 say what it comes from) |
| No facing preferred | 2 |
| The weight | follows from 1 to 3; no data settle it, as before (R1695) |
| A record keeps its order | goes with 4; not shown that it needs nothing more |
| The laws are the same everywhere and always | physics', used only with 5 |
| B = A, the 1 a length | 5 |
| Parts composed with independent errors | physics', used only for things made of parts |
| A row of discrete things and a mark, for the arithmetic | (placed since, R1834: nothing more is put in; *again* is used in saying the four) |

So the model is five things, three of them the read's. Two of the old ones are physics', and the row of discrete things
is not yet placed. (Placed since, R1834, `plans/row-and-mark.md`.)

## What is gained

**The peak can be had from the ring.** §3 of the paper has the densities alike from every centre as 1/(1 + αs + γs²),
and sets α to 0 by asking for a peak at home (R1751). K like steps from home to the horizon take (a, b) to (−γb, a +
αb). That is a change of names and nothing else only at α = 0 and γ = 1. Closing into a ring is not enough by itself,
since every α closes if what lies past the horizon is put back by undoing the K steps. So one condition is exchanged
for another, and the new one is part of what a ring with none preferred is. The laws are classical, and this use of
the renaming was not searched for. It is in §3 now, "A renaming in place of the peak".

## Does the levels law follow from the page?

No. The page gives two of its pieces: J falls as 1/K², and a write of lumped parts misses in proportion to its K over
its parts' K. Three more things are put in: that a thing is written in levels, each composed from the one below; that each level's writes may
miss as often as the level above has J; and that the parts' errors are independent. So is the cycle's rule of resting
at the coarsest K that holds (R1809).

With those, the law is simpler than it was written. Let the whole's K be k. The level below grows as k³, and each level
after that has the exponent of the level above it plus twice the one above that:

  1, 3, 5, 11, 21, 43, 85, …

The fifth and eleventh roots are two of these (runs 6 and 7 of `plans/cfk-plan.md`, matched here from the other end).
The ratio of neighbours tends to 2: **deep in a nest, each level down holds twice the bits of the level above**. The
numbers are known, the Jacobsthal numbers (from memory). Neither how many parts a level has nor whether J is taken as
1 − R² or 1 − R changes the exponents, R being how nearly a slot's places agree; they change the constants.

**Its limits.**

- It is not the Cauchy's own. Any smooth density cut fine has a distortion falling as 1/K², so the exponents would be
  the same. A thing found to follow them would speak for the levels and the J handed down, not for the stage.
- "No number chosen" is true of the exponents alone. J as 1 − R² and not 1 − R is a choice of form, and it moves K.
- The doubling is for large K. With four parts a level, a whole of K = 8 has levels of 3.0, 8.2, 13.3, 28.9 and 54.7
  bits. So the parts' K soon passes anything likely: that is also how the premise could fail.
- It is about parts made by us. That a thing is so written is held, not shown (R1809).

**What would test it.** One thing with K known at three levels, each found by some other way than this law. Three K's
fix the exponent and leave one check. None is known here, and none was looked for. No new number (R1698).
