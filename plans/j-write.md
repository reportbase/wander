# The write can find K by J

*25 December 2026. Tom: "the k slots have fish eye distortion J but it's negligible at large K. the idea is that K
only needs to be as large as when J approaches 0. the write could use this information to figure out k." Not ruled.
Script: `runs/j-write/check.py`.*

**In short: it can.** J is made small against what the thing itself blurs between reads. The write can tell when that
is so from the places it keeps, two at a time, with no size told to it. It settles where J is about a twenty-fifth of
what the thing's own move takes, for a slow thing and a fast one alike.

## The fish eye, exactly

One place of a read is a bent piece of the relation space, and the read takes it as straight. Then 1 − J is the square
of its straight width over its curved width, at every K. (The bend is the drawing's: a place's part of the turn.) As K
grows each place goes straight, and J goes to 0 as 1/K². It is never 0. So "approaches 0" asks: small against what?

## What J has to be small against

A thing that moves between reads takes something away too. Call its share M. For a small move it is the move's mean
square, the ring being 2π round. A move is an error like any other, so the rule for answers that lean holds
(`plans/leaning-k.md`): what is still held just before the next read is

> (1 − J) times (1 − M), and times the lean's own share if the answer leans.

K has a hand in J alone. So M is a floor, and once J is small against M a larger K brings next to nothing. With a move
of 0.2:

| K | J | Missed before the next read (M = 0.039) |
| --- | --- | --- |
| 2 | 0.189 | 0.221 |
| 4 | 0.050 | 0.088 |
| 8 | 0.013 | 0.052 |
| 16 | 0.003 | 0.042 |
| 32 | 0.001 | 0.040 |

So K need be only so large, and how large is the thing's: about 1 over its move.

## How the write can tell

J is noticed only against a finer read (R1804), and geometry makes no test (R1810). But the write has two kept places
in a row, and they do test it.

*After a read, home goes to the middle of the place kept. If the next place kept is one of the two beside home, the
thing has stayed: take more places. If it is farther out, the thing has left: take fewer.*

Take up and down by the same share, so that neither is preferred. Then K settles where the thing has stayed as often
as it has left. There the two are level, and for small shares, exactly:

- a place is 0.69 of the thing's move wide, and K is 4.6 over its move;
- J is 0.039 of M, whatever the move is.

Run at moves of 0.2, 0.02 and 0.002, with a share of 1.5, K came out at 23, 259 and 1,971, and J at 0.060 of M each
time. So the write misses 6% more than if K had no end, and it was told nothing.

- **It follows.** When the move grew 16 times, K was within a half of its new size in five reads (run with down three
  times up).
- **A thing that holds still** never leaves, so K grows at every read and J goes to 0. With doubling, 12 reads bring J
  to 10⁻⁷. Only home and K are kept. (The last place alone, at one K, tells no more after the second read, R1836.)
- **An answer that leans** stops K too, where a place is about as wide as the lean. J is then a tenth or so of what
  the lean takes.

## What this closes

R1811 has a found K as what one amount is to another, with something against it on both sides. Here are both sides,
for one thing. J pushes toward more places. The thing's own move, or its lean, pushes toward fewer. And R1845's and
R1847's m, the size of the thing's move, need not be put in: K finds it. `plans/fit-step.md` found the same for the
step at K = 2, the same day in another session. This is that rule said of K, and it says what the step was for: J.

It is also what Tom said on 24 December, that with K and J set by the physics "there is no free parameter, it's a
closed mechanism".

## What is still put in, and where it stops

- **The balance.** That up and down go by one share is a choice, the one that prefers neither. With down three times
  up, J settles at 0.53 of M and not 0.06. So how small counts as negligible is not J's to say, as R1810 has it.
- **The share itself,** a pure number. Small ones settle a little nearer 0.039 and take longer. At 3 it fails: K falls
  away and does not hold.
- **A read of K places all round at each act.** A write with 2 places only has to take steps in place of a larger K.
- The move is a bell's, no way preferred, each not told by the last. Another law of moving changes 0.039.
- Streams made for it, and no evidence about the world. **Nothing in the world was found that does this,** nor looked
  for here.
- Making a scale finer or coarser by what was just kept is known in signal coding (Jayant 1973, from memory, not
  looked up). That it is J being weighed against the thing's own move was not searched for. No new number (R1698).

## A wording offered, not ruled

> K need be only as large as makes J small against what the thing itself blurs between reads, by its move or by its
> lean. What is held is the shares multiplied, and K has a hand in J alone. The write can find that K from two kept
> places in a row: more places when the thing has stayed beside home, fewer when it has left. With neither preferred, J
> settles at the same small part of what the move takes, a twenty-fifth for small shares, for a slow thing and a fast
> one alike. A thing that holds still takes K up without end and J to 0. What is put in is the balance and a share,
> which have no size. That anything in the world does this is not shown.
