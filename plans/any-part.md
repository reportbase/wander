# Has the part to be fixed?

*25 December 2026 (Claude; Tom, asked whether to work out whether the part has to be fixed at all: "Work it out").
Exact mathematics and streams made for it, so no predictions were written. `runs/any-part/check.py`, six seconds.*

**The answer.** No. The places of the next read can be any part of home's last step, another at every read, however it
comes about, so long as no part is ever over one line that is itself under 2. A thing that holds still is then closed
in on, and home cannot run away from a thing that moves, whatever its moves. What is lost is a number for the loss.

## The argument

Let d be home's last step, x how far off the thing is, and the next places at most F times d wide, F under 2. Take the
largest of three lengths: the step d, one and a half times x, and one and a half times d − x. Call it L.

- **After a read of a thing that holds still, L is never larger**, for any part up to 2. Home steps to the middle of a
  place. If that is the first place, the step is at most F/2 of the last one, and the thing is at most the rest of it
  off. If it is a later place, the step is at most 1½ x, and the thing is at most a third of the step off.
- **After two reads L is at most F/2 of what it was, or a half if that is more.** A read can leave L as it was only by
  a step near 1½ x or by one onto the thing. Then the next read is one that brings it down.
- **A move adds at most 1½ times itself to L**, since moving the thing changes only x.

So over two reads L is at most F/2 of itself and 1½ times the two moves. By the mean of the squares it is then never
over 3/(1 − F/2) times the moves, with F/2 taken as a half where it is less. For F under 1 the shorter argument of
"Half the last step" gives 1/(1 − F), and it holds of parts that change as it stands. Every step here is "no farther
than going by way of", so it holds right round the ring and for moves of any size.

A script drew 60,000 states and parts at each of six lines and never passed the claimed shrinking, and met it at every
line from 1 up. The worst that moves and parts together can do was then looked for on a grid:

| No part over | home's mean square step, at worst, over the move's | proved |
| --- | --- | --- |
| ½ | 3.7 | 4 |
| ¾ | 9.0 | 16 |
| 1 | 9.6 | 36 |
| 1¼ | 20 | 64 |
| 1½ | 51 | 144 |
| 1¾ | 230 | 576 |

## Two things it clears up

- **K a whole number needs no words of its own.** Making K the nearest whole number is itself a part that changes. The
  places come out at most 1¼ times as wide as asked, at K = 2 where 2½ was wanted. So the bound holds with K whole for
  a ratio under 2/1¼ = 1.6. That is why from 1.6 on K never leaves 2. If K is the least whole number that is large
  enough, the places are never wider than asked, and the loss by the half is never over M/12, with no "small moves" and
  no "K not made whole".
- **Under 2 at each read is not enough.** Parts that go up to 2, each a little under it, can add up to no closing in:
  2 − 1/4, 2 − 1/9, 2 − 1/16 and so on leave a still thing's step at 0.72 of what it was after 3,000 reads. There has
  to be one line under 2 that no part passes.

## What is lost

The loss is a forty-fifth of what the move takes by the half, and a tenth by the whole step. With the part left open
there is only the most it can be. On streams, with any part up to the whole step, drawn evenly by chance at each read,
it came to 0.019 to 0.031 M, and at the widest allowed to 0.046 to 0.101 M. Narrower places lose less and cost a larger
K, as before.

## What this offers the first page (ruled, R1862)

The plainest line is the step itself, and it needs no ratio, only a comparison:

> The next read's places are no wider than the step home has just taken.

Then a thing that holds still is closed in on by at least a half every two reads, and home cannot run away, whatever
the moves and with K a whole number. The half stays as the example the numbers are by. It puts in less than "a fixed
part", since a fixed part is one case of it, and it gives less. It is no premise saved: that the places are kept
within the step is put in.

## Not claimed

That anything in the world does it (R1855). That the bound is new: bounds of the kind are known
(`plans/known-bounds.md`). The streams are no evidence about the world, and there is no new number (R1698).

## Ruled, 25 December 2026

Tom, asked whether to change the first page's third clause to "no wider than the step home has just taken": "Change
the clause". It is R1862, and the clause is the one above.

## The half with K made the nearest whole number, 27 December 2026

`runs/any-part/nearest.py` (output beside it). The nearest whole number can give places up to 1¼ times as wide as was
asked, so by the half F is ⅝ and the bound on home's steps is 1/(1 − ⅝) = 2⅔ times the moves, not twice. Twice is
passed: moves of 5/12 and −1/3 of half the way round, turn about, take K 3, 2, 3, 2 and home's steps to 2.1 times the
moves (exact). With K the least whole number that is large enough twice holds, as the first page has it. A second reader
found this while comparing the joined "K from home's last step" with the four passages it took the place of; the old
"Half the last step" had the condition "K not made whole" and the joined passage had dropped it.
