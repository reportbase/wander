# The place kept and the old width: Jayant's rule in our cycle

30 December 2026 (Tom: "yes, check his rule in our cycle"). Streams made for it: what follows from the premises, and no
evidence about the world. A reproduction of a known kind (Jayant 1973), put into the cycle; no number of ours is claimed.

## The question

Jayant 1973 finds that a width set by the last output alone (Stroh's, and the first page's: the next places as wide as
home's last step) does less well than one set from the place kept and the old width apart. His case is few places and
values that come fresh each time. Ours has every place there, and follows one thing. Does it carry over, and what does it cost?

## His rule, in our words

With a step s and the places' old width w, his is w'² = ½w² + ½(f·s)², where f is how wide the places are beside a steady
step (f = 1 the first page's, f = ½ the narrower case); the first page's is w' = f·s. So his is a mean of the squares of home's
steps in which each step back counts half as much. It is R1856's mean of many steps, with a short memory, T = 2 where §5
took ten. It keeps home and one number, the old width, as the first page's keeps home and one number, the last step.

## Predictions, written before the script is run

Cost is bits a read at the same loss: the bits a kept place leaves, with half the log₂ of the loss added. Less is better.

1. For a bell's moves his costs less than the last step's, by 0.3 to 0.6 of a bit a read, at f = 1 and at f = ½; the mean of ten less still.
2. For all twelve laws of `runs/one-rule/samebits.py` his costs less or is within 0.1, those moving by one size being the ones that are near.
3. For a thing that holds still his narrows the places by √(½ + f²/8) a read: 0.34 of a bit at f = 1 and 0.46 at f = ½, where
   the last step gives 1 and 2 bits of narrowing a read (exact).
4. For a strict to and fro his costs more than the last step's.
5. Where the size of the moves changes sixteenfold, up and down, every 20 reads, his costs less than the last step's and less than the mean of ten's.
6. His breaks the first page's third clause, places no wider than home's last step, in more than a quarter of the reads by a bell's moves.

*Killed if* his does not cost less than the last step's for a bell's moves at f = 1 by at least 0.1: then his finding does not carry over.

## What came of it

`runs/two-kept/check.py`, 23 seconds. **His finding carries over, at a price: home's last step stays the better for a
thing that holds still.** Not killed.

| | home's last step | Jayant's | mean of ten |
| --- | --- | --- | --- |
| a bell's moves, cost at f = 1, bits a read | 0.95 | 0.60 | 0.42 |
| the same at f = ½ | 1.04 | 0.50 | 0.32 |
| a thing that holds still, bits of narrowing a read, f = 1 | 1.00 | 0.34 | 0.06 |
| the same at f = ½ | 1.54 | 0.46 | 0.07 |
| a bell whose size goes sixteenfold every 20 reads, cost at f = 1 | 2.59 | 2.46 | 2.77 |

| Prediction | |
| --- | --- |
| 1. A bell: less by 0.3 to 0.6 | held: 0.35 at 1, 0.54 at ½; the mean of ten less still |
| 2. All twelve laws less, or within 0.1 | missed by one: moves of one size by chance cost him 0.12 more at 1 (0.04 at ½); the other eleven less, by up to 0.85 and 1.62, most where the thing often rests |
| 3. Still: 0.34 and 0.46 | held; but the last step at ½ gives 1.54 and not the 2 written, its step not being always half a place there |
| 4. To and fro: his costs more | missed as worded: by log₂ K he costs a little less. Home is left farther off after a read, about twice to three times at 1, by the mean square |
| 5. Size going sixteenfold every 20 reads: least of the three | held at 1 and at ½; every 5 reads the mean of ten is less, every 60 his is still the least |
| 6. Breaks the third clause in over a quarter of the reads | held: 63 in 100 at 1 |

**What sets the cost** is how long the width remembers. Between the last step (T = 1) and a long mean the cost for a bell
falls all the way, 0.95, 0.60, 0.46, 0.42 at T = 1, 2, 5, 10, and half of all there is to gain is had by T of 1.5. A still thing's narrowing
falls the other way. So his is a middle, and no one memory is best for both. This is R1856 and R1857 again (many steps for
a mover, the last step for both kinds), with the ground between filled in.

**Home cannot run away** by any such memory, at f = 1, from moves not told by the ones before: home's miss squared with T/2 times
the mean of its steps' squares falls at each read by at least an eighth of the places' width squared, less the move's. So the
width's mean square is at most 8 times the moves', and the loss at most two thirds of it (exact, by hand). By the runs the loss is
about a tenth. It is short, so likely known in kind (`plans/known-bounds.md`).

**What it says of the first page.** Its third clause, places no wider than home's last step, is a choice and not the cheapest
for a thing that moves. It is what lets a still thing be told a whole bit a read. Its places are laid by the step itself
(R1967); his width is no step of home's, so by his rule that laying is lost and something has to keep a width. Nothing ruled is changed.

**Limits.** On a line, by moves small beside the ring, but for the fourth line, which is on the ring with K whole. The bits
are counted knowing the moves' law. Laws made for it. Few places, Jayant's own case, was not run.

In *Reads and Writes* since the same day (Tom: "yes, add it to section 5"): §5 "The width by many steps", C5.97.
