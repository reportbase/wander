# The write can find K by J

*J here is the quantization loss (R1851). The rule below never sees it, and is replaced by the one in
`plans/find-k.md`, by home's last step, which holds for any law of moving.*

*25 December 2026. Tom: "the k slots have fish eye distortion J but it's negligible at large K. the idea is that K
only needs to be as large as when J approaches 0. the write could use this information to figure out k." Not ruled.
Script: `runs/j-write/check.py`.*

**In short: it can.** J is made small against what the thing itself blurs between reads. The write can tell when that
is so from the places it keeps, two at a time, with no size told to it. It settles where J is about a twenty-fifth of
what the thing's own move takes, for a slow thing and a fast one alike, if their moves follow a bell. *(Checked from
scratch by a second Claude the same day, and corrected: see "What the check changed".)*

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

So K need be only so large, and how large is the thing's: about 1 over its move. **This is for a home that goes to the
middle of the last place kept.** At K = 2 a home that takes one step as large as the thing's own move misses 0.061 and
not 0.221 (`runs/halvings/check.py`, E). So what a found K gains over the best of K = 2 is about a third of what is
missed, and not the factor of 3.6 the table seems to show.

## How the write can tell

J is noticed only against a finer read (R1804), and geometry makes no test (R1810). But the write has two kept places
in a row, and they do test it.

*After a read, home goes to the middle of the place kept. If the next place kept is one of the two beside home, the
thing has stayed: take more places. If it is farther out, the thing has left: take fewer.*

Take up and down by the same share, so that neither is preferred. Then K settles where the thing has stayed as often
as it has left. There the two are level, and for small shares and a bell's move, small against the ring:

- a place is 0.69 of the thing's move wide, and K is 4.6 over its move;
- J is 0.039 of M, however large or small the move.

Run at moves of 0.2, 0.02 and 0.002, with a share of 1.5, K came out at 23, 259 and 1,971, and J at 0.060 of M each
time. So the write misses 6% more than if K had no end, and it was not told the move.

- **It follows.** When the move grew 16 times, K was within a half of its new size in five reads (run with down three
  times up).
- **A thing that holds still** never leaves, so K grows at every read from the second and J goes to 0, for a share up
  to 2 and sharp answers. With doubling, 12 reads bring J to 10⁻⁷. Only home and K are kept. (The last place alone, at
  one K, tells no more after the second read, R1836.)
- **An answer that leans** stops K too, where a place is about as wide as the lean. J is then a tenth or so of what
  the lean takes.

## What this closes

R1811 has a found K as what one amount is to another, with something against it on both sides. Here are both sides,
for one thing. J pushes toward more places. The thing's own move, or its lean, pushes toward fewer. And R1845's and
R1847's m, the size of the thing's move, need not be put in: K finds the move's usual size. (R1845 asks for the root
of its mean square and R1847 for the most, and how those stand to the usual size turns on the law of moving.)
`plans/fit-step.md` found the same for the step at K = 2, the same day in another session. This is that rule said of
K, and it says what the step was for: J.

It is also what Tom said on 24 December, that with K and J set by the physics "there is no free parameter, it's a
closed mechanism".

## What is still put in, and where it stops

- **The balance.** That up and down go by one share is a choice, the one that prefers neither. With down three times
  up, at a share of 1.5, J settles at 0.53 of M and not 0.06. So how small counts as negligible is not J's to say, as
  R1810 has it.
- **The share itself,** a pure number. Small ones settle a little nearer 0.039 and take longer. At 3 it fails: from K
  = 2 it may never climb to a small move, though it holds if it starts there.
- **A few places either side of home at each act.** Four do as well as the whole ring, and with one J comes out twice
  as large. So a larger K is only finer places near home. A write with 2 places has to take steps in place of a larger
  K.
- The move is a bell's, no way preferred, each not told by the last. Another law of moving changes 0.039: to 0.083 for
  a move of one size, 0.021 for one falling off alike with distance. And what counts as beside home is put in: with
  two places either side it is 0.0096.
- Streams made for it, and no evidence about the world. **Nothing in the world was found that does this,** nor looked
  for here.
- Making a scale finer or coarser by what was just kept is known in signal coding (Jayant 1973, from memory, not
  looked up). That it is J being weighed against the thing's own move was not searched for. No new number (R1698).

## What the check changed

A second Claude worked each claim out before it read this note. What it found was run again here.

- **The rule never sees J.** It sets a place's width against the thing's usual move, and J is only a reading of that
  width. The two go together for one law of moving, and can part.
- **Where they part, K runs away.** Let a thing rest nine reads in ten and jump by 0.2 on the tenth. What its moves
  take has a floor, but it stays more often than it leaves, so K grows without end (10²⁷ by read 200). So the rule
  finds K for a thing that keeps moving, and not for one that mostly rests.
- **The need for a large K is partly the home's.** Home at the middle of the last place kept throws the rest of the
  record away. A larger K makes that good, and at K = 2 a step does it in another way.

## A wording offered, not ruled

> K need be only as large as makes the quantization loss small against what the thing itself blurs between reads. What
> is held is the shares multiplied, and K has a hand in the loss alone. For a thing that keeps moving, the write can
> find such a K from two kept places in a row: more places when the thing has stayed beside home, fewer when it has
> left. It sets a place's width against the thing's usual move, and the loss follows: for one law of moving it settles
> at one part of what the move takes, for a slow thing and a fast one alike. A thing that holds still, told sharply,
> takes K up without end and the loss to 0. A thing that mostly rests does so too, though it moves. What is put in is
> the balance, a share and what counts as beside home, none with a size. That anything in the world does this is not
> shown.
