# What the next read is, once a place is kept

*Working note, 24 December 2026 (Tom: "yes, go back to the write"). Exact mathematics, no data. Ruled the
same day, R1831. Script and output: `runs/next-read/`. A second Claude, briefed to break the first draft, found it
wrong in two places; "Put right", at the end.*

**The question.** The paper's first page puts in one thing for the write, that something in the world keeps one place
of the K, and goes on: "The place kept has two ends, two ends are a relation space, and that is the next read." Is
that so, now that a read's K places are said to end at what lies *across* (R1830)?

## In short

1. **It is not so as written.** A kept place's two ends do not lie across from each other, so by themselves they are
   not a relation space. R1670 had it already: the stretch between two picked points is of a second kind.
2. **There are two ways on, and they are not alike.** *By a move:* the next home is at the kept place's middle, and the
   stage stays as it was. That leaves one bit a read, at any K. *By the handover:* the kept place is laid over the whole.
   That leaves log₂ K bits a read, and it is a stretch, which no move is. So it is one more thing put in.
3. **At K = 2 the two leave the same record**, a bit a read. K = 2 is the one K at which a pair's cycle needs no
   stretch to use all its places.
4. **What makes a cycle is that the kept place sets the next read.** Keeping alone adds little.

## 1. The two ends of a kept place

Take the kept place's two ends as if they were a and b, and read every mixture of them. The even weight falls on that as
1/(1 + αs + s²), with α = 2cos(π/2K): √2 at K = 2, √3 at K = 3, 1.848 at K = 4, and toward 2 as K grows (exact). It is
the paper's 2cos ℓ, for two members a reach ℓ apart, with ℓ one place. The Cauchy is α = 0, and 2 is two buckets. α is
twice how far a and b are the same stuff (`plans/between-laws.md`), so the ends of a small place are nearly one stuff
twice over. What is wanting, 2 − α, is 4sin²(π/4K), which for large K is three times J.

So a kept place taken by itself is the row of the first page's table "K places that do not end at what lies across".
The row asks what a thing between 0 and 2 would be. This is one.

## 2. The handover is no move

Moves keep how near two places are (R1826). A kept place's ends are one K-th as far apart as home and what lies across,
so no move carries the one pair to the other. The handover does, by relating a ratio with itself K times. It keeps the
even weight and does not keep mixture: at K = 2 the mixture of one of the first end with a half of the second goes to
0.561 and not to a half. A linear map would keep mixture and not the weight. Nothing keeps both, as α is not 0.

It is a gear. On a clock the hour hand's place among twelve is kept, and the minute hand lays that hour over the whole
dial. It can because it is geared to go twelve times as fast. That something in the world does this between one read and
the next is not said among the things put in. (In a kick one act of it is found, and a row of kicks does not repeat it;
`plans/kick-keeper.md`.)

## 3. The move

Leave the stage alone and take the next read, with the same K, from a home at the kept place's middle. One edge falls
in the kept place, at home, and the thing is on one side of it or the other: one bit, each side half the weight. Then
the same again, for ever (2,000 things, 30 reads each, in fractions, no exception). This is the paper's *pivot moved*
(§4; R1664, R1665). At K = 2 it leaves bit for bit what the handover does (BYS run 1).

It is never more than one bit. The next read's edges are as far apart as the first kept place is wide, so from any
home at most one falls inside. A larger K has its other edges outside, where the thing is known not to be.

So for a pair, moves alone go on for ever at a bit a read, and a K above 2 is of use only with the stretch.

**With a third** a larger K can be used without one. Put the read's axis, the member outside its pair, near the kept
place and off the pair's ring; its home is then far off. All 2K edges, right round, pass close by and cut the place as
a read with a small thumb would. At the best axis, for a thing on the pair's ring:

| K | bits a read, the axis near | the handover, by K | by 2K, right round | by a move of home |
| --- | --- | --- | --- | --- |
| 2 | 2 | 1 | 2 | 1 |
| 3 | 2.53 | 1.58 | 2.58 | 1 |
| 4 | 2.85 | 2 | 3 | 1 |
| 8 | 3.60 | 3 | 4 | 1 |
| 128 | 7.34 | 7 | 8 | 1 |

(Found by search, for a small place, but for K = 2.) At K = 2 it is exact at every width: an axis standing off the
ring by d over the middle of a place w wide, sin d = tan(w/4), cuts it in four parts all alike. For large K it is short
of the 2K-fold step by 0.67 bits. It asks for more than the others do. The axis has to stand about a quarter of the
place's width away, no more and no less; and the thing has to lie on the pair's ring, or the place kept is a region
and the best axis goes by its shape. That is not worked.

## 4. What the write is for

Three cases, for n reads at one K, of one thing on the pair's ring that holds still:

- *Nothing is kept.* The last read is all there is.
- *Places are kept, and the homes were set beforehand.* n reads have at most 2nK edges on the ring, so at most
  log₂(2nK) bits. Sixteen reads at K = 2 give 6.
- *Places are kept, and each sets the next read.* A bit a read or more, for ever.

So keeping by itself adds little, less with each read. It is a kept place *setting where the next read is taken from*
that makes a cycle go deep.

With the handover the depth comes from the stretch. Laid on both sides of home, one rule serves whatever was kept, and
it runs on the same with the record dropped (`plans/what-is-a-write.md`). There the write can be a by-product. By the
move it cannot: with nothing kept there is no next home.

## What is put in

A third possible and the K places (R1830); that the thing read holds still from act to act and is the same thing
(R1784, R1788); and that a kept place sets the next read. The last has keeping in it. How it sets it, where home goes
or that the place is stretched, is a rule. No record tells its rule, so it goes with the record's key (R1783, R1784).

## What it does not say

- *That anything in the world takes its next read from what it kept.* Or what does the keeping (R1713). The question
  is now of both: what keeps a place, and what makes the next read start there.
- *That the handover is wrong.* All that is shown of it stands. Only, where it is used as the cycle, it is put in.
- *That a cycle by moves picks the Cauchy.* The stage is the first page's, the same at every act.
- *That K is 2 for anything* (R1796, R1801).
- *Anything of a part kept* (R1750).

## Classical, and what is ours

That questions set by the last answer go deeper than questions set beforehand is a commonplace of searching, as in
halving a list. Reading digits by a K-fold step is classical, and so is the right triangle on a sphere used above. The
two ways on are the paper's own already. Set against R1830, one is a move and the other is not: that is what is added,
and it was not searched for. No new number (R1698).

## Found since

24 December 2026: "the kept place's middle", in point 2 and in §3 and in the ruled words, is not what the script does.
A read's kept place is always one step wide, so taken from the last one alone the reads stop telling anything new
after the second. The script puts home at the middle of what *all* the kept places leave together, and it is that
which leaves a bit a read for ever. So by a move the record has to be kept, and not the last place only
(`plans/clauses.md`, "The write"; a correction to the ruling is offered there).

## Put right

The first draft said a *home* near the kept place, with a third, does what the handover does. It is the axis that has
to be near; a home near gives a bit. It also said a pair alone cannot go on without the handover. It can, a bit a read,
by the pivot moved, which the paper had. And its table set the near axis against a 2K-fold step alone, and not the
paper's K-fold one.

## Ruled, 24 December 2026 (R1831)

Tom, of the wording offered: "yes, record the ruling and change the first page".

> The two ends of a kept place do not lie across from each other, so they are not by themselves the next relation
> space. What makes a cycle is that a kept place sets the next read. It can do so by a move, the next home at the
> kept place's middle, which leaves one bit a read. Or the kept place is laid over the whole by the handover, which
> leaves log₂ K bits and is a stretch, no move, and is put in. At K = 2 the two leave the same record.

It refines R1645. The paper's first page now says: *something in the world keeps one place of the K, and the next read
is taken from it.*
