# One rule for a thing that holds still and one that moves

25 December 2026 (Tom, asked whether to work out if one rule can suit both: "Work out one rule"). R1854 makes the next
read's places as wide as home's last step, which suits a thing that holds still. R1856 makes them as wide as home's
steps on the mean over many reads, which suits one that moves, and tells a still thing slowly. Scripts:
`runs/one-rule/check.py` (twenty seconds) and `runs/one-rule/rests.py` (three). Ruled the same day (R1857). *Reads and
Writes* has it on the first page and in §5, "Half the last step".

## The rule

*Make the next read's places half as wide as home's last step.* It is R1854 with its one ratio changed from 1 to ½.
Home and its last step are still all that is kept, and no mean and no T is needed. K is then twice as large.

## What it does

The loss is over M, the mean square of the moves. Twelve laws were run in which no move is told by the ones before,
some with long rests or a few very large moves. Then 400 patterns drawn at random, of one to seven moves each, were
gone through over and over.

| | as wide as the step (R1854) | half as wide | the mean of 10 steps (R1856) |
| --- | --- | --- | --- |
| Loss, twelve laws | 0.086 to 0.122 | 0.0213 to 0.0234 | 0.100 to 0.112 |
| Most over least | 1.41 | 1.10 | 1.12 |
| Missed just before the next read, twelve laws | 1.09 to 1.33 | 1.02 to 1.07 | 1.10 to 1.16 |
| Loss, 400 patterns | 0.060 to 0.168 | 0.015 to 0.033 | 0.072 to 0.269 |
| Missed at most, 400 patterns | 1.73 | 1.51 | 2.29 |
| Bits a read, a thing that holds still | 1 | about 1.5 | 0.056 |

- **It suits both.** It tells a still thing faster than the last step does. For a moving thing the loss hardly depends
  on how the moves are spread, as little as with the mean of ten.
- **It follows a change as fast.** When the move grew sixteen times, the width was within 2 in 100 of right after one
  read. At the ratio 1 it was within 10 in 100.
- **Size does not matter.** With moves a hundred times larger or smaller the loss over M is the same.
- **An answer that leans** is no trouble. For a thing that holds still the places stop at some width beside the lean,
  and the loss is then 0.044 of the lean's square, where the ratio 1 gives 0.19.
- **Long rests were checked with nothing rounded but K,** since the places narrow past what a machine's figures hold.
  The loss came out 0.0228 to 0.0235.

## Why

Write f for the ratio. Say the thing is spread evenly over the place it is kept in, with home at the middle, and no
move is told by the ones before. Then what home misses just before a read is the square of the step it takes and the
loss together, on the mean. It is also the loss and M together, since the move has been added to what the last read
left. So in the long run the step's square is M on the mean, and the loss is f²M/12. That is exact where the spread is
even, whatever the law: M/12 at the ratio 1, and M/48, or 0.0208, at ½.

The spread is not quite even. The narrower the places are beside the moves the nearer it comes. So at the ratio 1 the
loss runs up to 46 in 100 over M/12, and at ½ up to 12 in 100 over M/48. At ¼ it is 4 in 100. That it goes so is
computed and not proved.

## What it costs

- **Twice the places.** Each place is half as wide, so K is twice as large, and a read leaves more bits. The rule does
  not get a smaller loss for nothing.
- **All of them have to be there.** By the three laws without rests the place kept was within 133 of home 999 reads in
  1,000. At the ratio 1 it was 30, and by the mean of ten 6. R1854 has all the places there to be kept, so this is
  nothing new put in. Where they are few the mean does better, run before it was ruled: with 4 on each side a bell's
  moves are missed by 1.57 M and by the mean of ten by 1.10 M, and a thing that rests nine reads in ten by about 18 M
  and 1.5 M. With only two places kept on each side home's longest step is a place and a half, so the next places are
  always narrower, and a thing that moves is lost.
- **The ½ is a choice,** as the 1 was. At ¾ and at ¼ the rule works too, and the smaller the ratio the smaller the
  loss, with no best one. How small a loss is enough is not the read's to say (R1810).
- **Some patterns are still told badly.** One was missed by 1.51 M.

## What was tried and is not needed

The last step can be mixed with half the last width, since for a still thing the two are the same. That leaves one bit
a read for a still thing whatever the mixture, and with a quarter of the step the loss is 0.026 to 0.028. It does
well, but it keeps the width as well as the step and gives less than the plain ½.

## What it changes

The first page's table asks whether one rule can suit both with nothing more put in. It can, where all the places are
there to be kept. R1856 stays true of the ratio 1, and its mean is still the better where the places are few. R1854
stays true as it stands, and its *tenth* would be about a forty-fifth.

A step size made from the last one is classical in signal coding (Jayant 1973, not opened). A ratio of its own to set
is what every such coder has, and no claim is made that this one is new. There is no new number (R1698). The streams
were made for this and are no evidence about the world, and nothing in the world was looked for that does it (R1855).

## What the second check found

The same day a second Claude checked this from scratch, without reading the scripts or this note until it had its own
answers (Tom: "Check R1857"). The rule and the ruling stand. What was wrong is put right above and in the paper, and
what it found was run here again in `runs/one-rule/second.py` (half a minute).

- **The exact part needs a condition the paper had left out:** no move told by the ones before, as well as an even
  spread at every read.
- **13.8 M was wrong.** `check.py` let no width go under 1e-9, and with few places kept a resting thing's places have
  to narrow further and then come back. In whole numbers it is about 18 M, and at 99 rests in 100 about 190 M. The
  same cause made R1854's 5.4 M, which is about 5.7 M.
- **`rests.py` counted its jumps from the first read and the loss only from the 500th,** so its figures were 0.8 in
  100 low.
- **Worse moves than the 400 patterns.** A to and fro whose moves are fitted to the places has a loss of 0.0775 M and
  is missed by 2.15 M. It has to know the places, so it is a thing that works against the rule.
- **It cannot run away.** What a read leaves is at most fD/2, by root mean squares, where D is the step's. The step is
  the move, with what was left before added and what is left after taken off. So D is at most √M + fD, which is √M/(1
  − f). At ½ the loss is then M/12 at most and M/108 at least, and the miss 9/4 M at most, for any moves. If the moves
  have a mean of zero and none is told by the ones before, D² is at most M/(1 − f), and the loss is between M/72 and
  M/24. This is for small moves, with K not made whole.
- **The smaller loss is wholly paid for.** By a bell the ratio ½ leaves 3.80 bits a read and loses 0.0218 M. One width
  kept all along loses 0.0075 M at 3.79 bits. At the ratio 1 it is 2.61 bits and 0.101 M, against 0.041 M. So the rule
  is for not having to be told the size of the moves, and not for the fewest bits.

*Added after (Tom: "Add the bound").* The argument above needs a ratio under 1, and I took that for a reason to have
one. It is not. For any ratio under 2 the places narrow whenever the thing has moved little beside them, so there is a
bound; at 2 they need not narrow even for a thing that holds still. `runs/one-rule/bound.py` (two seconds) looks for
the worst any moves can do: a mean square step of 3.7 M at ½, which is the to and fro's 0.078 M of loss, 8.4 M at 1,
33 M at 1½ and over 90 M at 1.9.

*Added after that (Tom: "Add it to the paper").* "Where they are few the mean does better" holds with every place there
too, counted in bits. `runs/one-rule/samebits.py` (twenty seconds) counts bits as `second.py` does, for all twelve
laws. Three tenths of the mean of ten steps loses about a third of what half the last step loses, for at most 0.2 of a
bit a read more. Moves told in part by the ones before go the same way, and a strict to and fro the other. A thing
that holds still is told far faster by half the last step, so it stays the one rule for both kinds.

## Ruled, 25 December 2026 (R1857; Tom: "Record the ruling")

> One rule suits a thing that holds still and one that moves: the next read's places are half as wide as home's last
> step. Nothing more is kept or put in than when they are as wide as the step, only the ratio is ½ and not 1, and K is
> twice as large. A thing that holds still is told by about one and a half bits a read. For one that moves the loss
> settles, on the mean, at about a forty-fifth of what the move takes, if no move is told by the ones before. That is
> computed. The ½ is a choice, and a smaller ratio gives a smaller loss at a larger K. All the places have to be there
> to be kept: where they are few, the mean of many steps does better for a thing that moves.

*Reworded the same day (R1860; Tom: "Reword the clause").* The first page asks only for a fixed part of the step and
has the half as its example, since any ratio under 2 is safe from running away and nothing picks one.
