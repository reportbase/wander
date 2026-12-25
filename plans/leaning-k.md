# Answers that lean, at K above 2

*J here is the quantization loss (R1851).*

*25 December 2026. Tom: "yes, work out leaning answers for K above 2". Not ruled. Script: `runs/leaning-k/check.py`.*

## The question

R1848 says that home's one step, as large as the thing's own move, is the best step however the answer leans. That was
worked at K = 2, where an answer says only which side of home the thing is on. At a larger K an answer that leans says
also how far off. So is one size of step still the best?

**In short: no, but what takes its place is simpler and holds at every K.** The best steps are not all alike. Their
mean square is the mean square of the thing's own move, exactly.

## Home goes as far as the thing, and wastes nothing

Let home stand, after each read, at the mean of all that is known of the thing. The thing wanders by m between reads,
root mean square, no way preferred. Then, once settled,

> the mean square of home's step is m², whatever K is, however the answer leans, sharp or not.

The proof is two lines. Home at the mean of all that is known never steps back on its own account: no step can be told
from the ones before, or home would have been put elsewhere. So the squares of its steps add up, as those of the
thing's moves do. And home keeps within some distance of the thing for good, so over many reads the two go equally
far.

At K = 2 one of two is kept, and with home alone kept a step is one size to either side. Such a home is not at the
mean of all that is known, so its step does not follow from the above, and any fixed step settles. That m is its best
size, in the sense of making the mean of d·g(d) least, is R1848's own rule. The mean square did not need the lean, and
it did not need K.

Computed at one sharp and sixteen leaning reads, m a tenth of the lean's width: 1.000 m each time, to a thousandth.

**For any steps at all,** a size for each place, the best or not, d how far off the thing is before the read: the mean
of d times the step is half the sum of the mean square step and m². It is R1848's rule said for every K (exact).

## What a larger K brings to a thing that moves

Little, unless the lean has hard ends. How much farther off home stands by the side alone than by a read whose slots
are half the lean's width:

| How the answer leans | Here | The most, for a small move and any number of places |
| --- | --- | --- |
| falling off alike with distance (two-sided exponential) | 1.04 | 1 |
| as the Cauchy | 1.07 | 1.05 |
| as a bell | 1.12 | 1.12 |
| even, with hard ends | 1.37 | no most |

So where an answer leans widely, which side of home is nearly all that is worth keeping. With hard ends it is not so,
since a place kept far out says for certain that the thing is on that side.

Slots much narrower than the lean bring nothing more. At a bell, slots as wide as the lean give 1.10 of the 1.12.

**Home still holds enough.** With home alone kept, and a step for each place, the size being the mean of how far off
the thing is when that place is kept, home stands as near as by the whole record, within a hundredth at all sixteen.
The one size of m, by the side alone, still tells the thing at any K, and loses what the table says.

## Where J comes in

*Tom, 25 December 2026: "what about j". Script: `runs/leaning-k/j.py`.*

**What a read keeps is two shares multiplied.** Of what the whole tells of a small shift of the nexus, a read of K
places keeps 1 − J, J = 1 − sinc²(π/2K) (R1804). Say its answer leans by one law of error, the same at every place and
at every K. Then it keeps

> (1 − J) times the lean's own share,

exactly. The first has only K in it, and is the stage's. The second has only the lean in it, and is the paint's. A
larger K takes away J and nothing else. By one photon's law at K = 2 the half that is kept is 0.811 times 0.617, that
is 8/π² times π²/16.

**J does not set home's step.** The step's mean square is m² whatever J is. J can only tell how far off home then
stands, and weakly: of a thing that moves, how far off goes as one over the fourth root of what the answer keeps, for
moves small against the lean.

**In one case it is just J.** Say the answer leans as the Cauchy, and K places either side of home are laid evenly in
that lean's own weight. Then what they miss is J, exactly, at every K. So home stands farther off by 5.4% at K = 2,
1.3% at K = 4 and 0.3% at K = 8. That is where the 1.05 in the table comes from. The side alone misses as much as K =
2 does.

**In general it is not J.** J is of one read, with the thing as likely anywhere. In a cycle home is already near the
thing, so what counts is how the lean falls close by home. By the side alone a bell misses 0.36, where J at K = 2 is
0.19. A sharp read of a thing that moves half a slot or less keeps only the two slots next to home, so a home that
sets its steps for itself gets nothing from a K past 2. (A home that goes to the middle of the place kept does: there
the place's width is the step, `plans/j-write.md`.)

## What it does to R1848

Everything stands but one sentence, which is too wide. "Home's one step, as large as the thing's own move, is the best
step however the answer leans" is so of a read that tells only the side. For every K it is the mean square of the step
that is the thing's own.

R1847's rule is another case and is not touched. There the read is sharp and the thing moves by at most m, so only the
two slots next to home are ever kept, and what is asked for is the widest home can be out and not the mean.

## Limits

- The wander is put in: no way preferred, each move not told by the last. The proof needs both, and that things
settle. - "Alike at every place" is put in, as in R1848. Home always stands at an edge between two slots. - The table
is computed, on streams made for it, at one size of move. It is no evidence about the world, and how an answer leans
is paint (R1695). - Moves are taken small against the whole ring, so its closing was not worked. Nor were three
members, though nothing in the proof counts them. - Nothing in the world was looked for that steps by how far out the
kept place is. - Known beforehand: that a best estimate's steps cannot be told from the ones before is the
innovations' property (Kalman 1960; Kailath 1968), and what the side alone loses at a bell, 2/π, is a standard number
of one-bit estimation. Both from memory and not looked up. The rule itself was not searched for. No new number
(R1698).

## A wording offered, not ruled

> Home goes as far as the thing, and wastes nothing. With home at the mean of all that is known, of a thing that
> wanders with no way preferred, the mean square of home's step is the mean square of the thing's own move, at every
> K, sharp or leaning. At K = 2, with home alone kept, there is only one size of step, so it is the thing's own move.
> A larger K lets the step be longer where the kept place is farther out. For an answer that leans widely that brings
> little, unless the lean has hard ends. The quantization loss is K's part of what a read misses, and the lean's part
> is its own: what is kept is the two shares multiplied. It does not set home's step.
