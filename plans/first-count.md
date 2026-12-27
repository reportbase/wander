# The first page's example: K the first count, and not half the step

*27 December 2026 (Claude; Tom, asked whether to work out changing the first page's example to places as wide as the
step: "yes, work out the change"). Exact mathematics and streams made for it, so no predictions were written.
`runs/first-count/check.py`, six seconds. Ruled the same day, R1898: see the end.*

**The point.** The first page's numbers are by an example, places half as wide as home's last step, and it says that
nothing picks the half (R1860). But the paper has since said what K is: the first count at which the fisheye next to
home is small enough (R1876). In a cycle home's last step says how small, and a place's fisheye is no more than the
step's own just where the place is no wider than the step (R1871). So the first count is the least K that keeps the
third clause, and its places are as wide as the step. The half asks for about twice the first count. §5 already says
that the least K the clause allows is that first count ("The two ways to K are one"). It was not carried to the page.

**The answer.** The change can be made, with a gain and a price. I would make it.

## What it gains

- **A choice goes.** The numbers are then by the third clause and by what K is, with no ratio picked for them and no
  rounding to say ("K being the nearest whole number"). No premise is saved. That the places are kept within the step
  is put in as before, and so is that home's step is the threshold.
- **The loss and the cycle are one thing.** For a thing that holds still each step is half a place, so home's steps
  halve. What a read of K misses is 1 − cos²(π/4K) cos²(π/8K) …, and those are home's own next steps, one by one
  (exact, checked at K = 2, 4 and 64). By the half they are not, and the page has to say so ("Those halvings are not
  the steps home takes here").
- **One bit a read, and K doubles.** By the half it is about 1.5 bits, with K growing by turns fourfold and by a third.
- **It is what was found in the world.** A layer of rock that breaks at its middle has its next places just as wide as
  the step (§15a; R1895). Nothing was found with half.
- **Fewer places are used.** A bell's moves take 2.6 bits a read and not 3.8, and 999 reads in 1,000 fall within 30
  places of home and not 133 (`plans/one-rule.md`).

## What it costs

| | K the first count | Half as wide |
| --- | --- | --- |
| Loss, a thing that moves, twelve laws, no move told by the ones before | 0.086 to 0.121 of what the move takes | 0.021 to 0.024 |
| Missed just before a read | 1.09 to 1.33 | 1.02 to 1.07 |
| One jump J, then rest: home's misses after a read, all together | J²/3 (exact) | J²/15 (exact) |
| Home's steps over the moves, by the root of the mean square, any moves | never over 6 (exact); 3.1 the worst found | never over 2 (exact); 1.9 |
| The same, moves of mean zero, none told by the ones before, small beside the ring | never over √6, so the loss is never over a half (exact, below) | √2 in the paper, a loss of 1/24 at most |

So the loss is four to five times as large and hangs somewhat more on the law. That is what a K half as large costs,
and the paper says already that a smaller loss is wholly paid for in bits. One read near the start can also leave
nothing: begun at K = 2, where home's first step is a place and a half, the third read is empty. After that every read
leaves one bit.

## The ceiling at the step itself (exact)

The paper had no ceiling for places as wide as the step under such moves ("no ceiling is shown"), but for the 36 that
holds for any moves. Let s be home's last step and x how far off the thing is, and take

V = s²/6 + x² − ⅔ s|x|, which is never negative.

A read with places s wide takes home to t = (j + ½)s, and leaves the thing |x| − t off, one way or the other. Then V
falls by at least t²/6. At the near edge of place j, less the t²/6, it falls by ⅔ j(j − 1) s², and by no less farther
into the place. A move of mean zero, not told by the ones before, adds its own mean square to x² and makes |x| no
smaller on the mean, so it adds at most M to V. In the long run home's mean square step is therefore at most 6 M, and
the loss, s²/12, at most M/2. It is for moves small beside the ring. What was run came to 1.04 to 1.46 M. The way of
showing it is ordinary (a quantity that a read brings down and a move brings up); it was not searched for.

## Two cautions

- *"Small enough" has to mean "no more than", and not "below".* A place just as wide as the step has the step's own
  fisheye. If K's threshold is said strictly, the first count is one more, 2K + 1 and not 2K, and nothing halves
  exactly. R1871 says "no more than" and R1876 "below". The page would say "no more than".
- *A thing may keep a larger K* (R1883). So this is no claim that a cycle has the first count. A larger one keeps the
  clause as well, loses less and leaves more.

## Offered for the first page

The three clauses stay as they are. The text from "Say first that the place it is in is kept for certain" to "(§5)" of
the jump would read:

> Say first that the place it is in is kept for certain. Then a thing that holds still is closed in on, by at least a
> half every two reads (exact; §5, "K from home's last step"). How fast, and at what loss, hangs on how narrow the places
> are. The numbers here are for K at the first count that keeps the third clause. That is what K is, where home's last
> step sets the threshold (below, "Left to physics"). Its places are as wide as the step, or a little narrower, K being
> whole. A larger K keeps the clause too, loses less and leaves more bits.
>
> After the first read a thing that holds still is always in one of the two places beside home. So each step is half a
> place, K doubles, and each read leaves one bit, but for a few near the start (exact). A read's quantization loss is
> what halving the place again and again would still bring (§5, "The loss is the steps still to come"; R1853), and those
> halvings are the steps home goes on to take. What a read misses is what the reads after it bring, and it goes to 0.
>
> For a thing that moves, the move sets the step, the step sets K, and K sets the loss. *What the move takes* is its mean
> square, once right round being 2π, which for a small move is the share it takes from what is held. The loss settles, on
> the mean, at about a tenth of that, between 0.086 and 0.122 by the laws run, if no move is told by the ones before
> (computed). It is mostly the width of a place, whose mean square about its middle is a twelfth. By moves of mean zero,
> small beside the ring and not told by the ones before, it is never over a half (exact; §5, "As wide as the step").
>
> Nor can home run away, whatever the thing's moves are, large or small. Home's steps are never more than six times the
> moves, by the root of the mean of their squares (exact), and the worst found was about three times (computed). The line
> need not be the step itself. Any line under twice the step serves, a worse one the nearer it is to twice. At twice there
> is no bound, and even a thing that holds still need never be closed in on (§5, "K from home's last step"). Narrower
> places hold home closer. With places half as wide as the step, twice the first count, home's steps are never more than
> twice the moves, the loss is about a forty-fifth, and each read of a still thing leaves about a bit and a half (§5, "Half
> the last step").
>
> The loss is of a thing as likely anywhere in its place, and home can be off by more. After a jump the next places are
> wide and home is at the edge between two, so the next read takes home off the thing by half the jump. Where a few moves
> are much larger than the rest home is off, after a read, by as much as a third of what the move takes (§5).

And in the paragraph after it, "so the half is an example and not a premise (R1862)" becomes "the first count is only
the widest the clause allows".

The plain argument for "never more than twice" (a read leaves at most half a place, so at most a quarter of the step
before) would go to §5, "Half the last step", where it is wanted.

## What else would move, if it is ruled

- **The paper.** §5: "As wide as the step" would come first and be the first page's example, with the ceiling and its
  argument, and "Half the last step" after it as the narrower case. The passages that say "the first page's write by the
  half" would say "the first page's write with places half as wide" (four), and the jump's J²/3 and J²/9 stand by the
  half's. In the table under the page, the row "Places wider than home's last step, or a fixed part of it other than half".
- **Rulings.** R1857 and R1860 call the half "the first page's example". Their numbers stand as they are.
- **The rest.** The rows C5.46, C5.50 and C5.66 of the claims, two lines of the state page, essays 66 and 67 to look at,
  and `follow.html`, which opens with places half as wide and has the other widths on a button.

No number of the series' own (R1698). The streams are no evidence about the world. That anything has its K so is not
claimed, but for the layer of rock, for a thing that holds still.

## Ruled, 27 December 2026

Tom, of the wording above: "yes, record the ruling and put it on the first page". It is R1898. The first page's text
went in as offered but for small words, and §5, the table, the claims (C5.82), the state page, both rules files,
essays 66 and 67 and `follow.html` follow it. `swing.html` keeps its places half as wide.
