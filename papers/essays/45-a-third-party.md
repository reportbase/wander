# A third party: what the triples taught

*The forty-fifth of a series of essays on what can be known from where one stands. Draft, 18 December 2026 (Tom:
"write an essay on what htt taught"). It tells what HTT found in its two runs (`plans/htt-plan.md`; the runs file §72):
essay 44's box of fractions given a third party, whole-number triples (a, b, c) read as a relation space. It can be read
alone, though essay 44 is its first half. It is written in R1687's terms: the Cauchy is a density map whose purpose is
to cull N into K, how the discrete meets the continuous. The number theory is classical and named where it comes from;
the reading is the series' own.*

## Three counts

A recipe calls for flour, sugar and butter in whole cups: 3, 1 and 2, say. Any such triple is a way three counts stand
to one another, and scaling it (6, 2, 4) changes nothing about how they stand. Take every triple of whole numbers with
no common factor, up to some size, and the result is a discrete count, N points, laid on a continuous relation space:
every way three parties can stand, from all of one to all of another, with the triple corner where all three are equal.
The series met this space early (R220–R240): seen from home it is a triangle, the shares of the three, and its even map
is the two-dimensional Cauchy, every pair inside it keeping its corner.

The map is the continuous side. It lays the relation space out in K cells of equal heat, fixed from K alone, and holds
any number of points in them, whatever N. The triples are the discrete side, and they do not make the map or move it;
they land on it. HTS had asked how a count of pairs lands on the one-dimensional map. HTT asked what changes when a
third party joins: whether the map's own work survives, and whether a pair inside a triple lands where a pair alone
did.

Everything was predicted before a triple was counted. The predictions came from the continuous side alone, the
density each size of count lays on the map, computed in thirty-digit arithmetic, and checked against six closed forms
(`runs/htt/predict.py`).

## The cull did not notice

Swap any two parties and the set of triples goes into itself. So the six orderings, a < b < c and its permutations,
must hold exactly as many triples as each other, at every size and under every way of sizing; and among triples with no
common factor, only (1, 1, 1) sits on the triple corner. HTT counted it at every N it reached, up to a thousand million,
and it held without exception. Each pair's middle was exactly 1, half its triples on each side.

This is the cull at K = 2, the map's one edge at the corner, and it belongs to the map alone. It needs no count, no
total and no size. A third party gave it more edges to keep (three pairs, three corners, one triple corner) and it kept
them all exactly. Whatever else HTT found, it found against this fixed floor.

## How the paint falls

The rest of the map's cells are filled by the count, and how the count fills them depends on how the triples were
sized. A size is a declaration: which triples are small enough to count. HTT used the same four as HTS:

- by the sum, a + b + c at most N;
- by the length, a² + b² + c² at most N² (no square root needed to test it);
- by the larger, the biggest of the three at most N;
- by the product, abc at most N.

Under the first three the paint settles, and where it settles was predicted. On the map, a count sized by a norm spreads
with weight proportional to ‖(1, s, t)‖⁻³, one power up from the line's ‖(1, s)‖⁻². By the length that weight is the
map itself: the triples fall evenly on the Cauchy's cells. By the sum they lean toward the ends, the three shares even
on their triangle; by the larger they lean toward the corners, even in a cube.

Three statistics only three parties can have told the three apart, at values fixed beforehand:

| Statistic | By sum | By length | By larger |
| --- | --- | --- | --- |
| median of a's share, a/(a + b + c) | 0.2929 (1 − 1/√2) | 0.3128 | 1/3 |
| share with a² ≥ b² + c² | 0.3069 (1 − ln 2) | 0.2929 (1 − 1/√2) | 0.2618 (π/12) |
| share with a ≥ b + c | 1/4 | 0.2163 | 1/6 |

At N = 400 every one came within 2.7·10⁻⁴, about a fifth of the band, and the error fell from N = 100 by a factor of
four to five. The map stayed the same in all three columns. Only the paint differed.

This is also the practical lesson for anyone laying a grid in three dimensions. The cutoff chooses the paint. A sphere
cut lays whole-number directions evenly on the Cauchy's cells, with no root taken and no angle computed; a cube or a
diamond does not, and the lean is the table's.

## A pair inside a triple

The second question was about pairs. Take a triple and look only at b/a. Does that pair land on its own one-dimensional
map as a pair alone did in HTS, or does the third party move it?

Under the three norms the prediction was that it does not, each for a reason of its own. By the sum, b/a is a ratio of
two independent exponentials, the same as two parties' share. By the length, the bearing of an even direction about the
third axis is even, so b/a falls on the map's own edges. By the larger, b/a is a ratio of two independent uniforms, the
line's law again. The count agreed. By the length the quartiles of b/a were 0.415473 and 2.406895 at N = 400, against
the map's tan(π/8) and tan(3π/8), within the band and closing. By the larger they were exactly 1/2 and 2 at every size.
By the sum, 0.335766 and 2.978261, closing on 1/3 and 3 as 1/N.

Two of those were recorded as killed, by the letter of the plan rather than by the count. The sum's error, 2.9/N,
was larger than the 2/N band I had taken from HTS's two-party errors: three parties settle more slowly than two, though
just as surely. The larger's error was already zero, the histogram's floor, and the plan asked it to fall between
sizes, which it could not. Both kills stand in the plan. What the count said is plain enough: where a size declares a
total, a pair's paint is the same read alone or read inside the whole.

## Where the third party moved the pair

The product gives the counts no total. abc at most N is no norm; the region it cuts out runs off along all three axes,
and the count grows as N times the square of ln N, without settling. The total has moved, not gone: in logarithms the
cutoff is ln a + ln b + ln c at most ln N, so the three logarithms share one budget, more of one less room for the
others. That is a relation space, the unused budget a fourth part, and ln N is its total. The map's K cells still hold
all of it, home to the horizon: that is the cull's whole point, and it never failed. What has no limit is the paint,
which spreads toward the ends as N grows.

So HTT scaled by ln N, as HTS had. In two parties the pair's quartile of ln(b/a)/ln N went to ½. In three, the
prediction was that the three logarithms share one budget, ln N, laid evenly on a simplex, and then the pair's quartile
goes to 1 − 1/√2, about 0.293. Read against that whole budget, the third party narrows the pair. The count agreed: 0.311
at N = 10⁵, 0.304 at 10⁸, 0.303 at 10⁹, from above, about 0.20 below the two-party quartile at the same size. Under a
norm the pair never noticed the third party. Under the product it did, but the statistic was the pair's share of the
whole budget, ln(b/a) over ln N: more of c is less room for a and b, so the third party moves it by construction. The
pair's own chord is ln b over ln a + ln b, and there, at leading order, the third party should not move it: a pair's
share of its own total on an even simplex is even, alone or among three. That is a prediction, written before any count
(HTT run 3, planned): the third party only doubles the weight of the rows a = 1 and b = 1.

## The count's own correction

The first-order correction was the one real failure, and the most instructive. I carried it over from HTS: in two
parties the exact quartile had been ½(L + 2γ − 1)/L, and I read that as each logarithm starting half a γ-step early,
giving three such steps in three parties. The count said otherwise. The excess over 1 − 1/√2 was three times what I
had predicted, and the prediction was killed (H6). Its sign, the lowest-terms quartile above the all-triples one, held.

Reading run 1 after the fact gave the reason. The −½ in two parties comes from the floor of a count, and a count has
one floor, not one per party. Put another way: the logarithms are even on a simplex whose total is the budget that
makes the count equal its leading term. Piltz's count of triples under abc ≤ N is N(½ L² + (3γ − 1) L + …), so the
budget is L + 3γ − 1. The same rule gives HTS's two-party formulas exactly, for all pairs and for pairs in lowest
terms. For triples in lowest terms the correction does not enter as a single shift: it comes through Möbius's sum over
common factors, each piece laid on its own smaller simplex.

That rule was found by reading data, so it had to be tested at sizes not yet read. HTT's second run counted N = 3·10⁸
and 10⁹, 2.3·10¹¹ triples at the larger size. The pair's quartile came out 0.302981 against 0.303234 predicted for all
triples, and 0.308771 against 0.309020 for lowest terms. Both were about 2.5·10⁻⁴ below, as predicted, and the gap was
shrinking. The single-shift form missed lowest terms by 1.5·10⁻³, as predicted. The counts were within 4·10⁻⁷ of Piltz.

Where the counts have no total, the discreteness decides how the paint falls. HTS learned that from the whole rows near
the axes; HTT learned it again from the floor of the count. In both, a smooth picture of the paint was wrong and the
count was right, and in both the map was never in question.

## What it taught

The map is continuous, fixed from K, indifferent to N, and it did the same work everywhere: the cull at the corner
exact in two parties and three, under every size, at every N counted. Everything that varied was on the discrete side,
in how N points landed among the K cells: by the size declared, by whether the size had a total, by whether the points
were counted in lowest terms, and by the floor of the count itself. That is R1687 in practice. The Cauchy is where the
discrete is held in the continuous, and holding it does not depend on what is held.

A third party changed nothing about the map and nothing about a pair, wherever a norm declared a total on the counts.
Under the product the total is in the logarithms, ln N, and the parties' logarithms are a relation space on it, more of
one less of the others. Read against that whole, a pair inside the triple fell differently from a pair alone; read on
its own chord it is predicted not to (HTT run 3, planned). The single vantage reads pairs; the double vantage sizes
wholes. HTT shows, in integers, how a pair moves when it is read as a share of a whole: by the whole's own budget, not
by the pair.

The mathematics is a reproduction: Peyre's equidistribution (1995) for the norms, Piltz's divisor problem (1881) and
Dirichlet's hyperbola (1849) for the product, Möbius for lowest terms, and the classical laws of the Dirichlet
distribution, the ratio of uniforms and the even sphere. The reading is the series'. Whether the pair's quartile under
the three-party product, with its count-made correction, is stated anywhere was not searched.

Four things are owed in honesty. The norms' bands were too tight, and two of their pair predictions were killed by
the letter. The rule that held in run 2 was read from run 1; only two sizes tested it blind. A second-order term, the
remaining −2.5·10⁻⁴, is not derived. And one quantity stays outside the rule: the middle of ln a, held down by the row
a = 1 (0.276 at 10⁹, against about 0.29 the rule would suggest), which was reported and not claimed.

---

*Sources.* `plans/htt-plan.md` (predictions, bands, both runs, the reading restated); `runs/htt/` (`predict.py`,
`predict2.py`, `htt.py`, `htt2.py` and their outputs); `papers/reads-and-writes-runs.md` §72; *Reads and Writes* §15,
"The cutoff paints, the Cauchy culls"; the rulings R220–R240, R1575, R1618, R1630, R1675, R1598 and R1687 in
`papers/serial-parallel-nowhere.md`; essay 44 for the two-party half. Classical: Dirichlet 1849; Möbius; Piltz 1881;
the Stieltjes constants; Peyre 1995. Demos: `flashlight.html` (the 2D Cauchy), `wedge.html` (the wedge),
`sphere-cube.html` (the sphere in the cube).
