# What if home goes on between reads?

*25 December 2026 (Claude; Tom, asked whether to work out the write where home goes on as it last went: "Work it
out"). Exact mathematics and streams made for it, so no predictions were written. Ruled the same day (R1863).
`runs/home-goes-on/check.py`, eight seconds.*

**The answer.** It works, and then a thing that goes round steadily is told exactly as a thing that holds still is.
But it costs the plain comparison of R1862: places no wider than the change in home's step are too wide, and a ratio
under ⅔ has to be put in. It closes in more slowly, and for a thing that moves by chance it loses twice as much. So it
is no better write. It shows something that was put in on the first page and not said: home stays where it is between
reads.

## What came up

The write on `swing.html` told a swing that goes round steadily no better however often it was read again: home was
always one move behind. That is the write's own. Home stops at the middle of the kept place and waits there, so a thing
that moves is off by its move at the next read. In the read no place is preferred (R1824). In the write a thing that
holds still is.

## The rule

At each read home first takes its last step again, and then goes to the middle of the place kept. So its new step is
the old one and a correction. The next places are no wider than a part F of that correction, which is the change in
home's step. What has to be kept is home's last step and the change in it. The first page's write keeps the last step
already, for the width.

## The argument

Let e be how far off the thing is after a read. Before the next read it is off by twice the last e, less the one before
it, and by however much the thing's move differs from its move before.

- **A steady move drops out.** Only the change in the thing's move is left, so a thing that goes on evenly and a thing
  that holds still give the same K at every read, if home begins with the same going. Checked in fractions on the ring
  for three moves.
- **By the half, nothing runs away.** Let E be the largest of the last three misses, and let no move differ from the
  one before by more than A. Then the next miss is at most (5E + 3A)/6. *Why:* it is at most half a place, and a place
  is at most half the correction. For a miss over that the correction has to be over (10E + 6A)/3. Then
  the thing is far enough off to be in the second place and no other, and the middle of that place is no farther from
  it than (5E + 3A)/6. So with a steady thing the largest of three misses shrinks to ⅚ or less every three reads, and
  with any other the misses end at 3A at most. After a read a miss is at most an eighth of a round, K being 2 at least,
  so this holds on the ring too, while no move differs from the one before by as much as an eighth of a round.
- **At ⅔ it need not close in.** Misses of 1, −1, 1 are followed by −1, 1, −1 without end. At ¾ there is a run where
  each is 9/8 of the last. A search over parts that change found it closing in at 0.625, slowly. So the plain
  comparison, no wider than the change, is not enough here. Where home stays, the line is 2 (R1862).

## What was computed

K after 39 reads, in doublings, the middle of 1,500 runs, by the half. The steady move is an eighth of a round:

| | home stays | home goes on |
| --- | --- | --- |
| a thing that holds still | 60 | 34 |
| a thing that goes round steadily | 3 | 35 |

That is about 1½ bits a read where home stays and about 0.85 where it goes on. Streams, 16 reads to a round, the miss
before a read and the quantization loss both over M, the move's mean square:

| | home stays: miss, loss | home goes on: miss, loss |
| --- | --- | --- |
| steady, the pace 10% to and fro | 0.99, 0.021 | under 0.001, under 0.0001 |
| each move 0.9 told by the last | 1.02, 0.022 | 0.22, 0.005 |
| each move half told by the last | 1.02, 0.022 | 1.11, 0.024 |
| moves by chance, a bell | 1.02, 0.022 | 2.23, 0.048 |
| rests nine reads in ten | 1.02, 0.023 | 2.16, 0.048 |
| a strict to and fro | 1.05, 0.023 | 4.57, 0.096 |

With the pace 1% to and fro K was about 2¹⁴ where home goes on, and with 10% about 2¹⁰. It was 2⁴ where home stays.
Going on begins to pay when each move is told by the last to a little over a half (0.55): the miss is then about
2(1 − ρ) of M, and a tenth more for what the places leave.

## Where it stops

- **Nothing in the write says how far to go.** Home could also take the change in its step again, and the change of
  that. Each one makes one more kind of going the same as rest. Each costs a thing that moves by chance: its miss is 1,
  2, 6, 20 and 70 times M, before what the places leave. Staying is the first of these, and it is put in as much as any other.
- **Which one suits is the thing's.** It hangs on how far a move is told by the last, which is paint.
- **Both can be had, at a price.** Home does whichever would have brought it nearer at the read just gone, with places
  half as wide as the smaller of the two lengths. A still thing then does as well as where home stays, a steady one as
  well as where it goes on, and a thing that moves by chance is missed by 1.5 M. No bound was found by argument. A
  search found none running away at the half, and some not closing in at ⅔.
- **A push alone does not do it.** A heavy home goes on by itself, so that part is common in the world. But at each
  read both its place and its going have to change, by the same amount. A home that is only pushed toward the thing
  goes to and fro past it without end (exact). Nothing in the world was looked for.

## What this offers the paper (ruled, R1863)

I would keep the first page's write. It needs only a comparison, it is the faster for a thing that holds still, and it
loses half as much on moves by chance. What is missing there is a sentence in the second clause:

> Home stays there until the next read. That is put in too, and it favours a thing that holds still.

And a row in the table of what changes when a line is dropped:

> **Home does not stay between reads, but takes its last step again.** A thing that goes on evenly is told as one that
> holds still is, about 0.85 of a bit a read by the half. The places have to be under ⅔ of the change in home's step,
> so a ratio is put in. For a thing that moves by chance the loss is twice as large.

## Not claimed

That any of it is new. A guess that takes the last step again is double integration in delta modulation (de Jager 1952,
second hand) and an alpha–beta tracker with both gains 1 (Sklansky 1957); that it may swing to and fro is known there. Widths that
follow the last value are Goodman and Gersho's (1974), and Goldstein and Liu (1977) work on when such coders hunt. Nine
searches, summaries only and no paper read; the ⅔ and the ⅚ were not found stated, and were not looked for further.
Answers that lean (`plans/leaning-clause.md`) and three members were not worked. The streams are no evidence about the
world, and there is no new number (R1698).

## Ruled, 25 December 2026

Tom, asked whether to add the sentence and the row to the paper: "Add both to the paper". It is R1863. The sentence is
in the first page's second clause for the write, as above, and the row is in the table under it. The first page keeps
its write.
