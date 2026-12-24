# What makes acts even

*Working note, 23 December 2026 (Tom: "Work on even acts"). Exact mathematics and scenes made by hand, no data. The
wording at the end is theory and is not ruled (Tom, 24 December: "no need. this is still theoretical."). Script and
output: `runs/even-acts/` (about 40 s; needs scipy).*

**The question.** R1788 leaves a tick as two declarations: that the acts are even, and how long each one is. What
makes acts even, and against what?

**1. Nothing in a cycle does.** Every act of a cycle is alike in what it keeps, log₂ K bits on the same stage (§5).
That says nothing of how far apart the acts come, and no composition of shares mentions it.

**2. A thing that comes back.** If a thing is again in the state it was in, and the laws are the same at all times,
what follows is what followed before, and takes as long. That is Weyl's clock (1918): "If an absolutely isolated
physical system … reverts once again to exactly the same state as that in which it was at some earlier instant, then
the same succession of states will be repeated in time … In general such a system is called a clock. Each period of
the cycle lasts equally long." No number is needed, only the premise that the laws are the same at all times.

**3. A write kept is a way the world has not come back.** A write is what the reads do not hold, kept in the world
(R1746). While it is kept, the whole is not in the state it was in. So a whole that keeps a record never comes back,
and what comes back is a part, its writes kept elsewhere and not acting back on it. Weyl's clock, wholly isolated,
leaves no record of its rounds.

**4. Coming back smaller.** Making a write passes something on (R1748), so the part that makes them loses a little
each round unless it is fed: its shares come back and its size does not. Under a pull that grows as the n-th power of
the distance the round goes as the size to the power (1 − n)/2 (script, part 5: a round at half the size is 0.707,
0.841, 1, 1.414 and 2 times as long for n = 0, ½, 1, 2 and 3). Only n = 1, the weight on a spring, has the round the
same at every size. With a drag that takes the same share each round its crossings of home stay evenly spaced while
the size falls: gaps of 3.157419416998 to the last digit held, the size down to 0.080 after eight. Under the other
pulls two things each losing one part in 200 a round come out of even by order alone (11 to 37 in a hundred acts,
against 1).

This is the linear rule said of time. If states recombine linearly as they run (R1686 has it of shares), a state twice
as large runs the same course twice as large, and in the same time. The converse holds among pulls that grow as a
power; other pulls with one round for every size exist (classical), so it is not claimed further.

**5. Many meetings.** DCH has writes landing at meetings, each as it comes. One gap is not like the next. The time
that n of them take is even to a share that falls as 1/√n, whatever the law of the gaps, so long as they have a mean
and a spread: 0.072, 0.021, 0.0062, 0.0023 at n = 100 to 100,000 for memoryless gaps, against 0.6745/√n (part 4). Gaps
that fall by the stage's own law have no mean (§2). Their time grows as n ln n, 2/π of it in the end, and its spread
closes only as about 2/ln n: 0.40, 0.28, 0.25, 0.18. So such meetings never come to a rate.

**6. Order alone tells which.** Put the acts of two things in one record. Can some spacing make both even, both having
gone on before the record began and going on after it ends? Exactly when, in any two stretches with the same number of
acts, the number that are the one's differs by at most one (part 1: every order of 2 to 13 acts, 16,380 of them, by
polygons in fractions; none wrong). Such orders are the balanced words, and that they are the ones a turn by a fixed
share writes is classical (Morse and Hedlund 1940; the count, Lipatov 1982).

| two things | L = 10 | 100 | 1,000 | 10,000 |
| --- | --- | --- | --- | --- |
| both come back | 1 | 1 | 1 | 1 |
| each act off a little, not carried on | 2 | 2 | 2 | 2 |
| each round off a little, carried on | 2 | 7 | 18 | 27 |
| one comes back, one lands by meetings | 8 | 34 | 82 | 148 |
| both land by meetings | 10 | 39 | 93 | 190 |

The table has the most that two stretches of L acts differ, in 100,000 acts. What parts the rows is whether an act
that comes late makes the next one late.

**7. A third thing says more.** Up to nine acts, three things of which each two can be even can all be even at once.
From ten acts on not always: 4 orders of 557, then 8 of 1,088 and 22 of 1,965. One of the first is a a b a b c a a b c. By
hand: let a's acts come at 0, 1, 2, 3, 4, and b's at b, b + r, b + 2r. The act of b before the record falls before 0,
so r > b, and b > 1. The act of c before the record falls before 0 and its second act before 5, so its first comes
before 2½; b + r comes before that. Then b + 2r > 4 gives r > 1½ and b < 1, which it is not. This was not looked for
in print.

**8. What is not told.** Evenness is told of things against each other. If all of them quicken and slow together the
order is the same (R1788). So "even" is a word for two things or more, and for one alone it is a declaration.

**What was wrong on the way.** The first run let a thing begin or stop inside the record, and passed up to 1,710
orders too many. Both must have been going on all along.

**What is put in.** That the laws are the same at all times. The pulls of part 4, and the drag. That a record keeps
its order.

**Neighbours.** That a clock which ticks more evenly must pass more on is known of small heat-driven clocks (Erker and
others 2017): their evenness grows with the entropy made at each tick. It is near to point 4 and is not used.

**Classical.** All of it, piece by piece: Weyl's clock; the swing's one round for every size (Galileo, Huygens); the
root of n; the Cauchy's sums; balanced words. Four quick searches. The reading, that a clock is a part whose writes
are kept elsewhere, and that keeping even while paying for them is the linear rule said of time, was not searched for.
No new number (R1698).

**The wording offered.** "Nothing in a cycle makes its acts even. In the world two things do. A thing comes back to
the state it was in, the laws being the same at all times; and since a write kept is a way the world has not come
back, that thing is a part, with its writes kept elsewhere. Or a great many meetings are counted, if the gaps between
them have a mean. Order alone tells whether two things are even against each other, and never whether both are uneven
alike."
