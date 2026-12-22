# The gear and the floor: what KSC taught

*The fifty-second of a series of essays on what can be known from where one stands. Draft, 19 December 2026 (Tom: "write
an essay on what ksc taught"). Essay 50 told KSC's first run. This one tells all three runs (`plans/ksc-plan.md`; the
runs file §78), with the weight on the second and third: where the read is laid, how a one-bit cycle can follow a step, and
what that following costs. It can be read alone; essay 48 tells where the step comes from. It is written in R1690 to
R1696's terms. Quantizing, bisection and gain-scheduled trackers are classical; the reading is the series' own.*

## A ratchet strap

A ratchet strap only tightens. Each pull takes up a little slack and the pawl holds it. For a load that never moves, that
is exactly right: a few pulls and the strap is as tight as it will ever need to be, and nothing is lost to the road. Let
the load shift, though, and the strap cannot follow. It can tighten past the load, but it cannot let out, and once it is
tight it is tight for good.

KSC ended on that strap, and on what has to be added to it before it can follow a load that moves.

## The play

The play is THP's. A velocity at half-slope ½, four fifths of the speed of light, is turned a little each step, and
each step leaves the moving frame turned back by Thomas's small angle. Held as a pair of fractions the step is exact:
its half-turn slope is −40/6001, and over a thousand steps the frame turns by two whole turns and a little more (13.33
rad in the writer's angle). KSC asks how that run of steps is kept through the read–write cycle, where each act keeps
one slot of K and the next act is laid on what was kept.

## The first run: slots laid on the whole turn

Essay 50 told this run. Laid round the whole turn, K equal slots kept nothing below K = 128: the step is smaller than half
a slot, and each act rounded it away. Above that, the error grew in a straight line with the number of steps. Beside it,
two exact ways: the record, every step multiplied in (15,288 bits after a thousand steps), and the count, N with the one
step pair, 29 bits, exact. The count is R1607's third way to the whole: the N side's, a total counted rather than read.

The first run had put the thumb at the whole turn. The read was laid at the wrong size.

## The second run: the thumb at the step's size

R1661 says the thumb places the read and K only sets how fine it is. The second run took that at its word: the read was
laid about the kept frame, in the one facing the step always falls in, with the thumb at 1/128, the power of two nearest
the step's slope.

Every K now kept a turn, K = 2 included, and the error at a thousand steps fell by one to three orders at the same K:
a leftover slope of 0.0096 at K = 128, where the first run had lost the whole turn; 4.0·10⁻⁶ at K = 2²⁰, against
7.7·10⁻⁴. Where the slots are
laid matters as much as how many there are. The error still grew with N, a fixed rounding of a fixed step; and it did not
fall steadily with K, since which slot the step lands in, and how near that slot's middle, decides it.

Then the gear. With K = 2 the read is one bit: is the step above or below the thumb? Halve the interval toward the answer
and keep the thumb as the step. No root, no π, no call: a comparison of two fractions and a halving. The error stopped
growing. From step 60 to step 10,000 the leftover stood at a slope of −0.0025899, varying by 10⁻²¹. A cycle that reads one bit a step had
kept Thomas's precession with an error that never grows.

The price had moved. The read stayed one bit a step, but the thumb gained a bit a step, 1,006 bits by step 1,000. A
thumb carried from pivot to pivot is a link, and a link carried is a write (R1639): the precision had left the read and
gone into the record of the thumb. And the frame kept exactly under that learning thumb, which no one had predicted, came
to 1,013,001 bits, sixty-six times the exact record. The halving gear is the ratchet strap. For a step that never
changes it is exactly right.

## The third run: a step that moves

The third run let the step's speed vary, two ways: smoothly, from half-slope ½ to ¾ (0.8 to 0.96 of the speed of
light), and in jumps, between half-slopes ½ and ¼ (0.8 and 0.47 of it) every hundred steps.

The count went first. With a constant step, N and one pair held everything in 29 bits; with a moving step there is no
one pair, and every exact way pays for every step, 16 to 34 bits a step here. The count's cheapness had been the step's
constancy, not the counting. A rule that makes the steps would be short (the smooth play is three numbers), but the rule
is the play's; the cycle is given steps.

The slots placed by a fixed thumb held both plays with nothing changed: leftover slopes of 2.5·10⁻⁷ and 3.9·10⁻⁶ at K = 2²⁰. Different steps
now rounded different ways and partly cancelled.

The ratchet failed as a ratchet must: closed on the first steps, it could not let out, and lost two whole turns and a
slope of 1.15 on the smooth play, and a sixth of a turn at every drop in the rough one.

The series' usual gear, which halves its move on a flip and doubles it after three moves the same way, can let out. It
followed the smooth step with a lag that grew as the step sped up, to a leftover slope of 0.029 at step 1,000. But in the first still
stretch of the rough play it refined itself down to a thumb of 202 bits, and when the step dropped it could not climb back
out: doubling once every three moves, from 2⁻²⁰², does not reach the new step inside a hundred steps. It did no better
than the ratchet. Precision gained while nothing moved had become the trap.

A floor fixed it. The same gear, never allowed a move finer than 2⁻²⁴, lost a leftover slope of 0.21 to each drop and got it back on
each rise, the thumb never longer than 24 bits. Bounded, through every jump.

## What the floor is

The floor is a refusal of precision. Without it the gear tracks a still step ever more finely and is stranded by the
first jump; with it the gear is never finer than 2⁻²⁴ and always recovers. There is no setting that has both. Where the
floor goes is the play's question, set by how large its jumps are and how often they come: the stage prefers no end and
no size (R1669), and the gear's memory is the write's (R1628: recovery goes to memory in the write, capacity in the read).
The read itself did not change across all three runs. One bit a step, or one slot of K. Everything that made the
difference was in what the write carried.

One more thing fell out that no one asked for. Kept exactly, the frame under the re-opening gear on the smooth play cost
14,956 bits, under half the exact record's 33,971: a frame kept slightly wrong in short numbers can be cheaper than the
right frame kept in long ones. Under the floored gear on the jumps it cost more than the record, 22,867 bits against
16,288. Short thumbs keep the exact frame cheap; the floor is what keeps the thumbs short.

## Where it leaves the series

Three runs give one table. With a constant step the count wins, 29 bits and exact. With a moving step the count becomes
the record, and the cheapest way that still bounds the error is the one-bit cycle with a gear that can let out and a floor
under it: one bit a step read, a thumb of at most 24 bits carried, the leftover slope held near 0.2. Each way puts the
information somewhere: in K, in the thumb, in the record. None of them makes it go away.

That is a reading of a play, not a law of the stage. The step is a boost, so the play is not a relation space (R1692);
no measured stream was used; and the third run's floor and starting thumb were chosen before it ran, not found.

The third run had one kill, and it is owned. A value from the floored gear came out at −0.0041649 rad (the plan wrote its numbers in the writer's angle). The plan had
it as −0.00417, a figure rounded twice on its way from the scratch arithmetic to the page. Its band was half a unit of the
last digit, and it missed by five millionths. The gear did what was predicted; the writing did not, and the kill stands.
Later plans write their numbers from the full value.

The next questions are plain. A step that varies at random, with no blocks to adapt between. A floor set from the play's
own scale. A gear that moves in the logarithm of the thumb. And whether the floored gear's sawtooth lag is the lag a known
tracking filter gives on the same play, which would make it a reproduction rather than a curiosity.

*Dated note, 19 December 2026 (Tom: "why arctangent that make me uncomfortable", then "yes, correct the records and
restate the errors as slopes"; R1697): the errors here are leftover slopes, the half-turn slope of the whole frame's pair
against the kept frame's, with whole turns counted; for small errors the slope is about half the angle. The runs measured
them in radians, through the arctangent, which is the writer's translation, and the first three runs laid or read their
slots through it as well; `runs/ksc/slopes.txt` gives each in both.*

*Note, 20 December 2026 (R1698; Tom: "proceed with your recommendation", then "yes" to bringing the essays in line): a
stock-take sorted every run on the cycle by what could show the hypothesis false
(`../../plans/stock-take-3-dec-2026.md`). What KSC's first three runs found is identities of the gears and classical
tracking, reproductions. None of it could have failed because the hypothesis was wrong. The read–write cycle stands as
a complete π-free reformulation, adequate wherever it has been taken, that as stated predicts nothing of its own: its
tick and K are free numbers, and its weight is a premise. What the gear and the floor cost is a fact of the
construction, not evidence about the world. Runs on it wait for a claim that commits to a number the classical account
does not give: the tick tied to something the cycle names, or a thing's K named before its data.*