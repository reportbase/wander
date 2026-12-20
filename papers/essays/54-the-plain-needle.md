# The plain needle: what KSC taught

*The fifty-fourth of a series of essays on what can be known from where one stands. Draft, 19 December 2026 (Tom: "Wrote
an easy on what kicks taught us"). Essays 50 and 52 told KSC's first three runs. This one tells all nine (`plans/ksc-plan.md`;
the runs file §78), with the weight on the last five: what the read needs, what the write carries, and the one thing a
slope cannot say, what a gear keeps when the step is drawn at random, what its floor costs when the play is zoomed, and what it keeps of where it started. It can be read alone; essay 48 tells where the step comes from. It is written in R1690 to R1697's terms.
Quantizing, bisection, the doubling map, the half-angle substitution and the sign rule's median are classical; the reading is the series' own.*

## A plain needle

Take a compass needle with both ends painted alike. It still settles along the north–south line, and it still tells you
when that line has moved, and by how much. What it cannot tell you is which end is north. Turn the case half round and
the needle looks exactly as before. For most of what a needle is for, that does not matter. It matters only when someone
asks how many times the case has gone round.

KSC ended on that needle. Most of what it taught was about where work is done in the read–write cycle. The last lesson
was about the one thing a line through a point does not carry.

## The play and the question

The play is THP's. A velocity at half the speed of light is turned a little each step, and each step leaves the moving
frame turned back by Thomas's small step. Held as a pair of fractions the step is exact, its half-turn slope −40/6001;
over a thousand steps the frame goes round twice and a little more. KSC asked how that run of steps is kept through the
cycle, where each act keeps one slot of K and the next act is laid on what was kept, and what each way of keeping it
costs. Every error below is a leftover slope: the whole frame's pair against the kept frame's, the slope of their
quotient, with whole turns counted (R1697). For a small error the slope is about half the writer's angle.

## Three keepers

The first three runs found that the work splits three ways, and that no one way does all of it.

**The count keeps the whole.** Laid round the whole turn, K slots kept nothing until a step could pass the middle of
home's slot, K = 256 here: below that every act rounded the step away and the whole was lost, two whole turns and a
leftover slope of −0.40. Above it the error grew in a straight line. Beside the slots, the step count N and the one step
pair, 29 bits, gave the whole exactly; the record of every step had grown to 15,288 bits. A constant step makes the count
cheap. A moving step takes that away (16 to 34 bits a step in run 3): the count becomes the record.

**The read keeps a place, and only where it is laid.** Laid about the kept frame with the thumb at the step's own size,
the slots kept a turn at every K, K = 2 included, and the error fell one to three orders at the same K (R1661: the thumb
places the read, K sets how fine). The read itself never changed across the runs: one bit, or one slot of K.

**The gear keeps the following.** A one-bit read whose thumb is halved toward the answer held the error at a slope of
−0.0026 for good, paid by a thumb that gained a bit every act: the precision had gone from the read into the write. When
the step moved, the halving gear was stranded, two whole turns and a slope of 1.15 off; a gear that can let out followed
a smooth change and was stranded by a jump; a floor on its move held each jump's lag to a slope of 0.21 by giving up
precision. Capacity is the read's; memory is the write's (R1628).

## The read needs nothing

The fourth run asked what the read had been paying. Runs 2 and 3 found the slot by an arctangent and the middle by a
tangent, two calls an act, and recorded that as the cycle's cost.

It was not. HOV and UNQ, from other sessions, had shown that the K equal-heat slots are had by the handover ½(s − 1/s)
alone: the signs of s, h(s), h(h(s)), … spell the slot's address in binary. On Thomas's play the handover's slot equalled
the arctangent's at every act and every K to 2²⁰, 20,000 of 20,000 a play, with no call and no root. Float64 kept the
signs for 42 to 63 bits, far more than twenty. The kept middle needs only square roots, by running the handover
backwards, y ↦ y ± √(y² + 1): R1657's price for an inner point, and nothing more.

The run then moved the gear into the same equal-heat terms, its thumb an address instead of a slope. It did no better and
mostly worse: settling a little further off on the constant step (a slope of −0.0036 against −0.0026), about level on
the smooth one, lagging more after a jump, and leaving a small residue behind each pair of jumps whose cause was not
worked out. The read is free in equal heat; the thumb's write is cheapest in the slope's binary fractions. Where to read
and where to write need not share a chart.

## The arctangent did no work

Then Tom asked why there was an arctangent at all: "why arctangent that make me uncomfortable". The answer was that runs
1 to 3 had put the double vantage's route into the single vantage's read, and every error had been written in radians
without saying whose they were. The records were restated (R1697): every error a leftover slope with whole turns counted,
radians only as the writer's translation, labelled; no arctangent in a read or a write.

Runs 5 and 6 carried runs 1 to 3 again with every transcendental function barred: any call would have stopped the run.
None was made. The whole turn, which run 1 had laid as equal arcs, needed one more piece. A frame is a pair (x, y); its
half-turn slope y/x runs over the whole line, the vertical (0, 1) included; and the handover acts on the pair itself,
(x, y) ↦ (2xy, y² − x²), with no division and no root. The signs of xy along that chain are the whole turn's slot.
Every slot came out as the angle route's, every slope as predicted, every translation on the radians the first runs
recorded, and float64 read every slot. 778,777 square roots in all, none of them in a read.

## The needle

Run 5 had one kill, and it is the plain needle. Every leftover slope was right to six figures, and for K from 2⁹ up the
whole turns were off by two. The script held each kept middle as a slope, (1, σ), and a slope is a line through home,
not a direction along it: it says nothing of which end is which. When the kept frame passed the vertical, the step
between two middles came out turned a half turn, and the count took that for a passing. Over a thousand acts the kept
frame goes round about twice, hence the two.

The fix was to take each kept step as the short one, which a step of a few slots always is. Run 6 did that and nothing
else, with every prediction as written, and nothing was killed. The kill stands for run 5.

It is a small bug, and a lesson all the same. The read needs only the slope: which slot, a ratio, no sign beyond the one the
handover's first bit gives. A count of whole turns needs more: the pair carried with its sign, or each step known to be
short. The read and the record differ by exactly the half turn a slope forgets.

## A step drawn at random

The seventh run took away the rule. The speed was drawn each act, two ways: independently, from seventeen speeds between
three eighths and five eighths of the speed of light, and as a walk, a 256th up or down each act. Forty seeds of each were
carried exactly, with no call, and the median of each keeper's error was set against a band drawn beforehand from 8,000
simulated seeds (R1668).

The theory said what a one-bit gear keeps. A gear that can let out moves up when the step is above its thumb and down
when it is below, and it comes to rest where the step is above as often as below: at the median. The whole is a sum, and
a sum needs the mean. For these speeds the mean step exceeds the median by 0.000507 an act, so the gears should drift, a
thousand gaps composed into a leftover slope of about −0.55. They came in at −0.60, −0.59 and −0.56. The median is the
read's and the mean is the whole's (R1605), and here the difference between them is a measured drift.

On the walk the same gears came in seventy to a hundred times closer, at slopes of −0.006 to −0.009: the play had memory
of its own, so the gear's memory had something to follow. Fixed slots at K = 2²⁰ kept both plays to about 10⁻⁶, five
orders better than the gears on the independent draws, because they hold twenty bits of every step's size and the gear
holds one. Halving followed neither. Nothing was killed.

So the split from the first runs holds and now follows the play: memory in the write pays where the play has memory, and
a play with none is kept only by capacity in the read (R1628).

## A floor with no size

The floor that made the gear follow a jump was a number in the slope's units, 2⁻²⁴ or 2⁻¹⁸: an amount. A read has no
size; its thumb only sets the zoom (R1635). The eighth run asked what an amount costs a gear that has one. It took the
jumping play of run 3 and zoomed it, every step's slope multiplied by 2⁻¹², 2⁻⁸, 2⁻⁴ or 1, and measured each gear's leftover
after its first hundred acts in the zoomed play's own units, so that a gear with no size would come out the same at every
zoom. The values were worked out and committed before the exact run, which matched every one to two parts in a billion.

A floor set as a ratio of the thumb, the step never smaller than the thumb times 2⁻¹⁷ or 2⁻¹¹, gave the same leftover at
every one of these zooms, 0.0487 and −0.0290, to a part in a thousand. Floors set as amounts did not: 2⁻²⁴'s leftover grew fourfold
across the zooms, and at 2⁻¹² the floor of 2⁻¹⁸ stood above the step itself, so the gear could not settle and the
leftover was 3.70, seventy-eight times its value at 2⁻⁴. The engine's old rule says the same: a constant is a ratio of
its unit, never an amount (R1449).

Having no size has a price, and it is held in the record. A ratio floor nudges the thumb by one part in 2¹⁷ or 2¹¹, and
those factors never cancel, so the thumb's fraction grows about six bits an act, past 6,000 by the thousandth. An amount
floor holds it near twenty. A third gear moved the thumb by multiplying and dividing it, the gear in the log of the thumb;
its moves up and down undo each other exactly, so its thumb stayed at 80 to 191 bits, and it left the least of all. But it
did not zoom with the play: its values at 2⁻⁸ and 2⁻⁴ agreed and those at 2⁻¹² and 1 did not. Nothing was killed.

## What a gear keeps of its start

The ninth run asked why, and found that the eighth had read too much into its zooms. For a gear with no amount in it every
move scales with the thumb, so zooming the play is exactly moving the gear's start the other way; the run checked it act
by act at zooms of 3/4 and 5/7. The eighth run's zooms were all powers of two, and a gear that adds moves by halvings and
doublings, so starts a power of two apart came out the same. Started from 64 points across an octave, the ratio floors'
leftover varied by a tenth of itself (2⁻¹⁷) and by two thirds (2⁻¹¹). They have no size, but they do not forget where they
started.

What decides how a gear holds its start is whether its moves undo each other. A floor as an amount moves the thumb up and
down by the same number; the log gear multiplies and divides by the same factor. On the jumping play, which repeats every
200 acts, every such gear fell into a cycle of exactly 200 acts, the thumb's fractions repeating to the last digit, from
every start, by act 124 at the latest. Which cycle it falls into is set by where it started, so it carries the start for
ever, and its leftover ranged by 0.024 to 0.051 over the starts; its record stayed at 19 to 209 bits. The ratio floors'
moves do not undo each other, so they never repeat, and their record grows about six bits an act. Only the gear with no
floor forgot its start, by sinking, the same leftover from every start, a whole turn off. Nothing was killed.

The thumb is any value: nothing selects the pair (R1631). A write that follows the play carries that first pick forward,
as which cycle it settles into. The periodic orbit and its phase are classical, the limit cycles of quantized loops; the
reading is the series'.

## Where it leaves the series

Nine runs give one division of labour. The read is fixed and free: one slot of K, read by signs, set after the thumb,
paying nothing but K. Following a play that changes is the write's: a gear, with its memory and a floor that refuses
precision so it can follow. Holding the whole exactly is the count's while the step is constant and the record's once it
is not. A gear's memory is worth its cost only on a play with memory; on a play without, the read must hold more of
each step. A floor with no size makes a zoom only a move of the gear's start, and a gear whose moves undo each other carries that start for ever as the cycle it settles into. And counting whole turns needs a sign that the read never needed.

None of this is a new number. KSC reproduces Thomas's step by the single vantage's route and maps what each part of the
cycle pays for it (R1598). The play is a boost, so it is not a relation space (R1692), and no measured stream was used.
Two things were not worked out: the residue the gear in equal heat leaves after each pair of jumps, and why K = 2⁸ counted
its whole turns right in run 5 despite the dropped sign.

The open questions are the ones essay 52 left, less the random step, which run 7 took, and the floor from the play's
own scale, which run 8 took, and the log gear's zoom, which run 9 answered (it is its start): whether the floored gear's
lag is a known tracking filter's, and the heat gear's residue. KSC's gear thread closes here.

*Note, 19 December 2026: an earlier version of "A floor with no size" said the ratio floors gave the same leftover "at
every zoom"; run 9 showed that held for the zooms by powers of two that run 8 used, and the text now says so.*

*Note, 20 December 2026 (R1698; Tom: "proceed with your recommendation", then "yes" to bringing the essays in line): a stock-take sorted every run on the cycle by what could show the hypothesis false (`../../plans/stock-take-3-dec-2026.md`). What KSC's nine runs found is identities of the gears and classical filter design; most verdicts could fail only by a script. None of it could have failed because the hypothesis was wrong. The read–write cycle stands as a complete π-free reformulation, adequate wherever it has been taken, that as stated predicts nothing of its own: its tick and K are free numbers, and its weight is a premise. The division of labour it ends on is a fact of the construction, not evidence about the world. Runs on it wait for a claim that commits to a number the classical account does not give: the tick tied to something the cycle names, or a thing's K named before its data.*

*Note, 20 December 2026 (R1701, R1702; Tom: "nothing  picks a point, they are just facing and  their capacity forces a selected point.", then "it's still unclear the order, it all seems to come to together as a package", then "update the papers and essays"): where this essay takes a point and picks another, read it as the outcome, never an act. Nothing picks: a thing faces, which gives the relation space its orientation, and the read's finite capacity forces a selected point, since K slots need edges and the first is the corner; which slot is kept is the play's. "The thumb" stays, as a metaphor for what the capacity forces. The capacity, the thumb and the density map come as one package, each implying the others, none first; the cycle repeating makes the map the Cauchy, still a premise (R1686). Where it says K is set after the thumb, or comes second, that order is withdrawn, not reversed (R1661's); what K sets, a focus or a spread, stands. No number changes (R1698); *Reads and Writes* §3 has the account. Body unchanged.*
