# The write can find K from home's last step

*Read "What the second check found", at the end, first: the band of M/12 to M/9 below is not exact for this rule, and
some other lines are too wide.*

*25 December 2026. Tom: "the write could use this information to figure out k"; then "yes, work out the ruling that
the write can find K". Ruled (R1854). Script: `runs/find-k/check.py` (five seconds). It takes the place of the rule in
`plans/j-write.md`, which ran away for a thing that mostly rests.*

**In short: it can, and with nothing of the thing's put in.** The rule is one line: *make the next read's places as
wide as home's last step.* A thing that holds still then doubles K at every read, and the quantization loss goes to 0.
A thing that moves sets the step by its move, and the loss settles at about a tenth of what the move takes, whatever
the law of its moves. Home and its last step are all that is kept.

## What was wrong with the first rule

It asked only whether the thing had stayed beside home or left, and took K up or down by a share. That is a count of
times and not of how far. So it never saw the loss, and a thing that rests nine reads in ten and then jumps sent K up
without end. But the place kept says more than *beside* or *not*. It says how far home has to go. The loss is of the
same kind: a read whose places are s wide misses s²/12, once right round being 2π and the read fine. So the step and
the loss can be set against each other.

## The rule

Home goes to the middle of the place kept, a step of d. The next read has places d wide, so K is π/d, made a whole
number, 2 at least. Then the loss of the next read is d²/12. That is what the write has in hand: *the loss to come is
a twelfth of the square of the step just taken.*

*A thing that holds still.* It is always in one of the two places beside home, whose middles are half a place off. So
each step is half a place, the next places are half as wide, and K goes 2, 4, 8, 16, … This is R1847's halving, one
bit a read. The loss falls to a quarter each time (R1853).

*A thing that moves.* The step now has the move in it. If the thing is as likely anywhere in its place, a move of x
places gives a step whose mean is x, exactly, and whose mean square is x² + p(1 − p), p being a part of a place, so
between x² and x² + ¼. Put that round the rule, and the mean square of the step is between M and M/(1 − ¼), M being
the move's mean square, which is what a small move takes. So

> the loss, on the mean, is between M/12 and M/9

and nothing in that asks how the moves are spread. Seven kinds were run, moves of 0.02 and 0.0002 (the same to a
hundredth or so):

| How the thing moves | Loss over M | Missed before the next read, over M | Loss by the first rule |
| --- | --- | --- | --- |
| by a bell | 0.101 | 1.10 | 0.041 |
| always one size | 0.086 | 1.09 | 0.087 |
| evenly up to a most | 0.098 | 1.10 | 0.064 |
| falling off alike with distance | 0.107 | 1.13 | 0.023 |
| always the same way | 0.094 | 1.07 to 1.09 | 0.085 |
| rests 9 reads in 10 | 0.112 | 1.29 | 0.000, K past 10¹⁰ |
| rests 99 in 100 | 0.110 | 1.30 to 1.32 | 0.000, K past 10¹¹ |

No rule can miss less than M, since the thing has moved. At K = 2, told the best step, home misses 1.59 M for a bell's
moves and 2.5 M for the thing that rests nine in ten (`runs/moving-record/jumps.py`). So a K that is found does better
there, with less told.

*It follows.* Let the move grow 16 times, and K is right again two reads after. *An answer that leans* stops K as a
move does: for a thing that holds still and a lean w wide, the loss settles at 0.19 of w², at three widths a hundred
times apart.

## What is still put in, and where it stops

- **That a place is as wide as the step.** It is a ratio, and has no size, but it is a choice. Let a place be f steps
  wide, and the loss is between f²M/12 and f²M/(12(1 − f²/4)). At f = ½ it is 0.022 of M, about a fifth as much. So
  how small the loss should be is not told by the loss, and geometry makes no test (R1810). What one can say is that f
  = 1 has no number to choose in it, the two being alike, and that much larger will not do: K is a whole number, and
  past f = 1.6 it never leaves 2.
- **K free to change** from one read to the next, and **all its places there** to be kept. With only four either side
  of home a bell's moves still miss 1.14 M, but the thing that rests nine in ten 5.4 M, since after a jump home has to
  climb back.
- **A thing that mostly rests pays more,** up to 4/3 M. Before a jump it is told very finely, and it stands at home,
  and home is an edge. After the jump the places are wide again, and the place kept puts home half of one off. The
  halving is then done over. (1/4 + 1/16 + … = 1/3 of the jump's square.) A write that kept more could do better.
- **M/12 to M/9** takes the thing to be as likely anywhere in its place, and moves small against the ring. The resting
  thing is not quite so, and came out at 0.110 to 0.113, against 0.111.
- The streams were made for it and are no evidence about the world. **Nothing in the world was looked for that does
  this.** It is not said that anything finds its K so (R1810), nor that the K found is the thing's: it is the cycle's,
  on that thing.
- Setting the next places' width by the place just kept is known: *Adaptive quantization with a one-word memory*
  (Jayant 1973, Bell System Technical Journal, the abstract seen in a search's summary only), where the width is
  multiplied by a number that depends on the place kept. This is that, the number being how many places home went.
  That this choice holds the loss to one part of the move under any law was not found stated, on two searches, which
  is thin (R1806). That a value as likely anywhere in its slot is told right on the mean is the classical theory of
  dither. No new number (R1698).

## What it does to the first page

The first page puts in for the write *the most the thing can move*, and names R1852's two shares as what can stand in
its place at K = 2. By this rule neither is put in. What stands there is that a place is as wide as the step, and that
K may change. It is a swap and not a saving. But what is swapped out is the thing's, an amount, and what comes in is a
ratio of the write's own, equal to one. And there is one rule for a thing that holds still and one that moves, with
home and its last step kept, as in R1847.

It also gives Tom's words of 24 December a plain meaning, that with K and the loss set by the physics "there is no
free parameter, it's a closed mechanism": the thing's move sets the step, the step sets K, K sets the loss, and the
loss is held to one part of the move. The one part is the choice that is left.

## Ruled, 25 December 2026 (R1854)

> The write can find K from home's last step. Make each next read's places as wide as that step. For a thing that
> holds still K then doubles at every read, and the quantization loss goes to 0. For a thing that moves, the move sets
> the step, and the loss settles at about a tenth of what the move takes, a slow thing or a fast one, however its
> moves are spread, if no move is told by the ones before. Home and its last step are all that is kept, and nothing of
> the thing's is put in. What is put in is that a place is as wide as the step, which is a ratio, and that K may
> change from read to read with all its places there. A narrower place makes the loss smaller, and how small is enough
> is not the loss's to say. That anything in the world does this is not shown. The mathematics is known in signal
> coding.

The words "if no move is told by the ones before" were added the same day, after the second check (Tom: "Yes, add the
condition").

## What the second check found

*25 December 2026. Tom: "yes, have a second Claude check R1854 from scratch". It worked the rule out before it read
this note. What it found was run again here, `runs/find-k/second.py` (four seconds), and the paper is put right.*

**What holds.** K doubling for a still thing, the figures in the table, that the mean is soon reached and is steady,
the 5.4 M, the fifth of a lean, and that no other passage read contradicts the first page's new clause.

- **M/12 to M/9 is not exact here.** It asks a thing as likely anywhere in one of the *next* read's places. After a
  step of half a place those are half as wide, and the thing is spread over two. A move of half a place then gives a
  step whose mean square is 0.75 of a place's and not 0.25. With no move told by the ones before, the loss ran from
  0.086 to 0.128 of M; the largest found were 3 moves in 100 twenty times the rest, 0.122, and resting 99 in 100,
  0.128. The 0.110 in the table above for that last is with K capped at 10¹², which the script did not say. No ceiling
  is shown.
- **Moves in a pattern go outside.** To and fro 0.069, one way by 1 and then 3 0.078, and + + − and three rests 0.163.
- **"No rule can miss less than M"** is so only where no move can be foretold. For to and fro this rule misses 0.93 M.
- **K runs up here too** while a thing rests, past 10²² at the median for 99 in 100. The first rule's fault was that K
  did not come down again. By this one it does, at the next jump.
- **The comparison with K = 2** left out the bits: three at most a read here for a bell, one there. A K held large
  misses 1.00 M.
- **A bit a read** has a few exceptions near the start. From K = 2 the reads leave, the side of home among them, 2, 1,
  ½, 1, 1, … bits on the mean.
- **f = 1.6 and more** keeps K at 2 only once it is there. Begun near the thing at K = 1,000 it stayed in the
  hundreds.
- **Known before:** Goodman and Gersho 1974 as well as Jayant 1973.

What in the world does it was looked for next, in `plans/ripples.md`.

Later the same day four more laws were run there, and the loss went to 0.145 of M for moves all of one size after
rests of 99 reads in 100. That was the rounding of the widths: with nothing rounded but K it is 0.109
(`runs/one-rule/rests.py`), and the largest that stands is 0.122.

Where only four places are kept on each side, the 5.4 M above for a thing that rests nine reads in ten is about 5.7 M.
The script let no width go under 1e-9 (`runs/one-rule/second.py`).
