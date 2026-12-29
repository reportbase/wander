# What no range costs

*29 December 2026 (Claude). The plan note the cut list asked for before §5's "What no range costs" was shortened.
Its script is `runs/no-range/check.py`; the passage was first seen on a calendar with no first or last year (essay 65).*

## As it stood in *Reads and Writes* §5 until 29 December 2026

*Kept here word for word when §5 was shortened (Tom: "Apply and go on"; `plans/section-5-cuts.md`, C). The paper now
gives the result and points here for the figures.*

**What no range costs.** A read is never given how far off a thing may be (R1730). That has a price, and the price is
in the density. Say b is told against a, s = b/a. Per ln s the density is ab, where a² + b² = 1 (§2 "Charts"): it is
s/(1 + s²), greatest at the nexus, where it is ½, and the same at s and 1/s. So to tell b to within a small part f of
itself takes log₂(π/(2ab·f)) bits, as many by a move as by the handover, which takes fewer reads when K is above 2.
The formula is known for any density: Lindstrom (2019, eq. 17) halves an endless line by a density f(x) to write
numbers as bits, and log₂ of |x|·f(x) is what is lost to not knowing the size. Here the density is the Cauchy.

Now give a and b their sizes, A and B. The bridge is that A is known, and it is put in. The fewest bits are needed when
the known thing is as large as the one told, A = B, the nexus, and then it is log₂(π/f). An even list from nothing to
B, whose range someone knew, takes log₂(1/f). So by this read the price of no range is log₂ π, 1.65 bits, at the least.
The π is the density's total, which we add up and no read does (R1639). An A out by a factor r adds log₂((r + 1/r)/2)
more, too large and too small alike: 0.3 of a bit for 2, 2.3 for 10, 9 for 1,000. So how far off a thing is need only
be guessed, and a bad guess costs little.

Far out, with A left as it is, a thing twice as far costs one bit more told to the same part of itself, and two told to
the same amount. `how-heavy.html` shows the price, with a thing weighed against a known weight, and on a scale that
ends.

Each law has a price of its own. Two buckets, 1/(1 + s)², pay 2 bits at the nexus. The law of one kind of posit, a way
computers write numbers (even up to the nexus and falling as 1/s² past it; Lindstrom 2019), pays 1. Far out the order
turns round: the posit's pays 0.35 of a bit more than the read, and the buckets' 0.65 less.

*What this does not show.* The Cauchy is not the cheapest law, at the nexus or far out, and cheapness is no reason for
it. The read is not the shortest way to say how large a thing is. To say which doubling it lies in, from 2⁴⁰ to 2⁴¹ for
one, the read takes about 42 bits, and a code that counts the doublings takes 11 (Elias 1975), being given the doubling
to count by. Nor does any of it pick an A or a K. That a weight fixes a length in bits is classical (Shannon 1948).
Checked by the move with K held and by the handover (`runs/no-range/check.py`), and seen first on a calendar with no
first or last year (essay 65). The Cauchy's own case, its 1.65 and what a bad guess costs, was not found stated in
fourteen web searches, nor by its name in four papers of Lindstrom's; it is his formula with the Cauchy put in.
