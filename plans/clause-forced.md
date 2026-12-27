# Does the read force the write's third clause?

*27 December 2026 (Claude; Tom, asked whether to work out whether the read itself forces the next places to be no
wider than home's last step: "yes"). Exact mathematics, and still things made for it, so no predictions were written.
`runs/clause-forced/check.py`, two seconds. Ruled the same day, R1900, and on the first page and in §5, "K from home's
last step".*

**The answer.** No. The read says nothing of a next read. But the clause is less of a choice than it looked. It says
the same as this: *the next read has at least two places within reach of home's last step*. Two is the fewest places
any read has. So the line stands at one step, and not at some other part of it, because of the read.

## 1. The read does not force it

Everything the first page puts in for the read is said of one read, at any K. Hold K the same from read to read, and
all of it stands, and so do the write's first two clauses: a place is kept, and home goes to its middle. The third is
broken, since beside home a step is half a place. So the third does not follow from the rest (exact; check E, at K =
2, 3 and 8). A still thing is then told to half a place and never closer, as R1836 has it. If anything the read alone
points that way: its moves take a read to one of the same K.

## 2. The same clause, said by the read

Home's last step s is the most a still thing can be off, as far as home and that step can tell. It is off by just that
where the thing was at the end of a place beside home. So what is kept says one thing of where the thing is: within s
of home, to either side.

Now ask that the next read be a read *of that stretch*, and not only one laid over the whole. A read has two places at
least. Home is an edge between places, so two of them lie within s of home just where one lies on each side, and that
is where a place is no wider than s. **So the two are one condition** (exact; check A, 97,461 cases). The "one step"
is the two places of the least read, one to each side.

It is a premise said otherwise, and none is saved. What is put in is that the next read is a read of what was kept.
What is gained is that the line has a reason. Under it, any line up to twice the step also closes in on a still thing
(R1862), and nothing said why one step should be the line.

## 3. The two lines

Of a still thing in a place beside home, with places f steps wide:

| f | The next K | What a read brings, on the mean |
| --- | --- | --- |
| 1 or less | twice the last, or more | one bit or more (computed) |
| over 1, under 2 | larger, but not always twice | log₂(2/f), less than one bit (exact) |
| 2 | the same | nothing |

A read always leaves a side, which is one bit, the bit of the least read. Over the line at one step, part of that is
told twice. The line at two is where a read stops bringing anything. So the clause is the line up to which every read
brings a least read's worth. At the first count (R1898) it brings just that, and all the kept places together are one
read of K, 2K, 4K, … from the first home, each place whole and inside the last (exact; check C). That is "a read
inside a kept place multiplies" (R1795), with the smallest multiplier there is.

## 4. For a thing that moves

The wording is of a thing that holds still, as the second clause is, where home stays. A thing that moves may be out
of reach of the last step. All the places are there, so the read still finds it, and the step is then long and the
next places wide. That is how K comes down again. If the next read were asked to lie inside the *kept place*, and not
within the *step*, K would double at every read and never come down. It would lose less and leave more bits without
end. So the step, and not the kept place, is what lets K follow a thing. That it is the step is still put in.

## 5. Are the second and third clauses one?

*Added 27 December 2026 (Tom, asked whether to add this to the note as a short check: "yes, add it to the note").
`runs/clause-forced/two.py`, one second. No ruling, and the paper is unchanged.*

**For a thing that holds still, yes.** Ask for the least read of the kept place: two places inside it, one to each
side of home, and K as small as it can be. In a place 1/K wide that K is 2K, with home at the middle, and every other
home asks for a larger one (exact; check F, 99,238 other homes). So home at the middle, places as wide as the step,
and the K doubling all come out of the one sentence. That K is the least is put in, in place of the middle.

**For a thing that moves, no.** It may be found in a place far from home, where the step is long and the kept place no
wider than before. By the step the next K comes down: from 8 it goes to 16, 6, 4, 3, 2, 2, 2, 2 as the place kept is
the first, the second and on to the eighth (check G). By the kept place it is 16 for all of them, and K at least
doubles at every read (exact). In 300 made things that move by chance, over 24 reads from K = 4, the step brought K
down at 2,947 reads of 7,200 and ended it between 18 and 608; the kept place never brought it down (check H). So the
third clause has to be held to the step. And the step is not there until home has gone to the middle, which is the
second clause. The third needs the second, and does not replace it.

**A plainer way to say the third.** *The next read's two nearest places reach no farther than the last home was out*,
out by the gap from it to the middle of the place kept. Out by a little, the next read looks closely; out by a lot, it
looks wide. It is the same clause, for a thing that holds still and for one that moves. "A read of what was kept" has
to be taken as home and its last step, as §5 of the paper has it, and not as the kept place.

So the write keeps its three clauses.

## Limits

- "The next read is a read of what was kept" is put in. It joins two reads, and nothing said of one read can give it.
- That home and its last step are all that is kept is put in too. With the kept place's width as well, the reach would
  be half that place.
- For f under 1 the last column is computed, at eleven values of f from 0.1 to 1, with K not made whole.
- For a place kept only more often than another it was not worked ("A lean and the next places" has that case).
- That each new cell of a coarser reading lies inside the last is well known in passing signals on. No source was
  looked up, and the reading was not searched for. No new number (R1698).

## Ruled, 27 December 2026 (R1900; Tom: "yes, record the ruling and put it on the first page")

*That the next read's places are no wider than home's last step does not follow from the read. It says that the next
read is a read of what was kept: home's last step tells that a still thing is within that step of home, to either
side, and the next read has at least two places there, the fewest any read has. So the line at one step is no ratio
picked. Just up to it does a read of a still thing bring a whole bit or more, on the mean. That the next read is of
what was kept is put in, and no premise is saved.*
