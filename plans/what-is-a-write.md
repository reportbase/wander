# What a write is: one candidate, and what it leaves out

22 Dec 2026 (Tom: "Work on the write"). A working note on the question R1706 and R1713 leave open. Exact mathematics
only, checked by `runs/what-is-a-write/check.py` (output beside it); no run on data (R1698). Ruled the same day,
R1746, with the second half of the wording changed by Tom's answer ("Ruled", at the end).

## The question

The working wording uses "write" two ways and does not say why one word covers both (R896, R1664): the slot a cycle
keeps, one of K, and a thing with a size or an amount in a unit. The first has no size. The second is no slot. The
paper adds what the mathematics says (§4): what is written is the quotient of a division, and what a read holds is its
remainder. That is right for the slot and says nothing of a size.

## The candidate

**A write is what the reads do not hold, kept in the world whether or not anyone knows it.**

It has two halves. What the reads do not hold is mathematics, and can be worked out for each case. That something in the world keeps it is not mathematics, and has to be found there. (First written "kept where a later read can meet it", which let in an idea put on paper: a later read can meet that. What it meets is the ink.)

## What the reads do not hold

Two things, and they are of different kinds.

**Which one of K.** The handover lands two shares on one. On the read's own ring they are s and s ⊕ 1: the near half of
s is laid where the far half of s ⊕ 1 is. So the next read holds the share handed on and not which of the two it came
from. Handing on K at a time drops which one of K. That is the slot, and the bit at K = 2.

**The size.** A share is b/a, and (a, b), (2a, 2b) and every other multiple have the same one. So a read holds the
share and not the size. That is the amount, the breadth, the thing's extent.

So both uses of "write" are one thing: what is dropped between the thing and the read. A read is what stays the same
when a thing is sized up or moved on by a slot, and the write says how far it was sized or which slot it was moved by.
This is R896's test (scaling moves a write and does not move a read) with the slot brought under it.

## Why the slot has to jump and a size does not

This is the part that is geometry alone.

**The slot.** Ask for a rule that names, for every share handed on, which of the K it came from. Go once round the ring
of shares handed on. The share before it goes only one K-th of the way round. So the rule comes back to its start one
slot off, and has to jump. At K = 2: once round here is half round there, and half round is not home. No choice of rule
gets out of it. Every rule was tried on seven small rings (up to 19,683 rules a ring), and none is unbroken. The jumps
can be moved and split, and their total is always the same: one slot.

**The join is what does it.** Open the ring at one place and there are unbroken rules, exactly K of them, one for each
slot it can start in. Join the ends again and there is none. So it is the join that makes the slot a jump, from inside,
with no total and no weight.

**The size.** A size can be kept with no jump anywhere from home to the horizon, and across the join: a + b will do, or
the greater of the two. These are the chord and the square, charts the series already uses. The thumb, a alone, does as
well short of the horizon, where a is nothing. Each is a rule for keeping the size, and any two differ by something the
share alone decides.

**A size counted in a unit jumps again.** Take a unit and double it until it reaches the thing. The size is the unit,
times so many doublings, times a share between 1 and 2 left over. The share left over lies on a ring, 2 joined to 1,
and the doublings are the times round. So counting brings the join back, and the count is written while the share left
over is read next. It hardly ever ends: of 3,000 sizes one came out with nothing left over.

So a slot is discrete by itself, and a size is continuous until it is counted.

## What this says of the two conjectures

R1704's conjecture is that the join is how reads and writes are connected. For a slot, and for anything counted, the
join is where the record must jump, and one join gives one slot's worth of jump whatever the rule. That is more than
was shown before, which was that the bit and the slot can be had by counting crossings. It is now also shown that they
cannot be had without one. For a size with no unit it is false: such a size is kept with no join and no crossing. A
bare size is a write (R1746), so "every write is a crossing" is false; what holds is that a slot or a count cannot be
recorded without one.

## The uses of the word, one at a time

| Use | What the reads do not hold | Does it fit? |
| --- | --- | --- |
| a thing with a size (R896) | its size | yes; the thing is what keeps it, measured or not |
| a link carried between pivots (R1639) | the distance a slope drops | yes, where the link is a thing |
| a bit, a slot of K, a byte (§4, §5) | which one of K | a write where something in the world keeps it |
| a crossing in the sieve; lots paired off; a balance's tips (§4, §5) | the times round | the same: a balance's tip is in the world; the sieve's crossings are worked out, and on paper only the ink is a write |
| "3 metres", an idea, an AI's output (R1175, R1176, R1746) | a count, or a meaning | rightly not writes; the ink or the chip that carries them is |
| the size of everything at once; the sign of a pair, turned by going round | both | nothing keeps them: rightly not writes |
| the way a third party can tell of a pair (DCH, QND, ERA) | which of two, in part | partly: this keeping has degrees, and the wording has none |
| a kick, an amount added (TCK, ZNO) | its size | partly: the amount fits, but adding it drops nothing |
| the browse page's mark, darkening the stream (§5) | where the read stood | partly: it also changes what comes next |

Six sort as they should. Three fit in part. All three are acts that change something, and the wording describes what is
kept and not a change. That is its main fault. It says what a write is once it is there, and not what making one does.

## What follows

- *There is no write without a read* (R1128) becomes true by what the word means: with no read, nothing is dropped.
- *A strength is told only against another* (R1709), *a record is relative to a ring* (§4) and *number takes a mark*
  (R1704) become one statement: what is dropped can be named only by a rule, and the rule is a choice. What no rule
  changes is a difference: go away and come home, and every rule gives the same change in the record (4,000 walks, no
  exception). One step short of home the rules disagree.
- *A write is discrete* needs a word added. A slot is; a size is only when it is counted.
- The two limits of ZNO, an amount added going to a continuous law and a slot kept going to none, fall on the same line:
  a size can be had in as small parts as you like, and a slot cannot. A likeness, not worked further.

## What it does not say

- That anything has to be kept. A cycle can forget: the handover runs on with the bit dropped. The mathematics says what
  must be kept if the place is ever to be had back, and never that something keeps it.
- What does the keeping, how, or where (R1664, R1332).
- Which side is kept, the play's (R1669), and why a thing has the size it has.
- Anything of the weight. No step above uses the Cauchy. Its part is the amount: under it the K shares landing together
  weigh the same at every place, so the slot kept is worth log₂ K bits, whole, with none of it told by the share handed
  on (CBU, OBP). So the ring makes the slot, and the Cauchy makes it even.

## Checked

`runs/what-is-a-write/check.py`, under a second, in whole numbers, fractions and symbols.

1. The far half of s ⊕ 1 is laid where the near half of s is, identically in s.
2. Every keeping rule on seven rings: K = 2, 3, 4, 5 and 8, from 4 to 12 places. Unbroken on the ring, 0; with the join
   opened, K; the jumps' total, one slot, the same for every rule.
3. 4,000 walks that come home: the change in the record is the same under two rules every time; one step further it
   differs in 3,056.
4. The size by three rules, 3,000 pairs; a size rebuilt from its doublings and the share left over, 3,000 sizes.
5. Home carried on by the nexus: the pair is back at the share it began with after four steps, its sign turned, and
   after eight with the sign back.
6. A kick is undone by itself alone, at every speed: nothing dropped.
7. The distance a slope drops, had back from a second pivot a link away, 3,000 places.

## Classical, and ours

The mathematics is classical. That the ring laid twice round itself has no unbroken way back is the textbook first
case of a covering (the square root on the circle), and the same holds K times round. Naming a place by a share and a
size is a quotient with a choice of representative, and the pair of invariant and group element is Cartan's moving
frame, in Olver's form (Olver's lectures). That a choice of unit is a choice of this kind is standard too (nLab,
"physical unit", which traces the word gauge to Weyl). That a step losing which of two must keep a history to be
undone is Bennett's (1973). Four web searches, search pages only, none of the works read. "What the reads do not hold,
kept where a later read can meet it", as one meaning for the slot and the size, was not found there; the search is too
thin to call it new, and it gives no number (R1698).

`plans/far-end-twice.md` has the handover two to one, and gives "no continuous choice" as the double vantage's
statement, since it needs the relation space closed. R1704 and R1735 came after it: the read's own ring is closed, by
the join, so the statement is the single vantage's too. That is how it is used here.

## Ruled

Offered first with the question whether a bare size, with no unit, is a write. Tom asked for an example, and was given a
stone, its size, and "three thumbs", the count taken along it. His answer: "if humans only do it, and it's in our mind
only, its   probably not a write.   for example, is ai output a write,  not really.   ideas are not writes." So the stone
is the write and the count is not. That agrees with R1175 and R1176, which this note had listed and not brought to bear
on the question. It also showed the first wording too wide. The test since: would it still be there, and still make a
difference, if nobody knew what it meant?

Then "Record the ruling" (R1746): *a write is what the reads do not hold, kept in the world whether or not anyone knows
it. An idea, a count, a number or an AI's output is not a write; the thing that carries it is.*

What it costs. The slot a cycle keeps is a write only when something in the world keeps it. The bits got by running
the cycle on LIGO's data or KiDS's are bookkeeping about the data. The sieve worked in the head writes nothing, on
paper the writes are ink, and "write" there is a picture (R1712). R1704's first conjecture is left for slots and
counts.

**Out of scope** (R1747, the same day). Tom: "things that life do, like consciousness, ideas math, love, those are out
of scope. better to not complicate the already very complicated situation." So the examples above from the mind are
dropped, and the paper says nothing of them. The first sentence of the ruling stands.

**The kick** (the same day, `plans/kick.md`). The table says that adding a kick "drops nothing". That is so of the two
balls together. Each ball alone drops the motion it came with, and the other holds it.
