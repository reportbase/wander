# The Cauchy culls, the size paints: what the fractions taught

*The forty-fourth of a series of essays on what can be known from where one stands. Draft, 18 December 2026 (Tom:
"write an essay on what hts taught"; reworded the same day, Tom: "keep in mind that cauchy is a density map, the
purpose of which to cull n into k", then "yes, reword them.   it's a subtle but important point, cauchy is how
discreetness interfaces with the continuous", R1687). It tells what HTS found in its two runs (`plans/hts-plan.md`; the
runs file §71), with HTT's three-party sequel (`plans/htt-plan.md`; §72), on whole-number pairs read as relation
spaces. It can be read alone. The number theory is classical and is named where it comes from; the reading, the
Cauchy as the density map and the count as paint on it, is the series' own.*

## A box of fractions

Write down every fraction b/a with a and b whole numbers, nothing over a hundred, in lowest terms: 1/2, 3/7, 100/99,
and so on, about six thousand of them. Each is a way two counts stand: so many of one for so many of the other. They
are discrete, a finite number N of them. The ways two relations can stand are not: relation a and relation b, every
way they stand, from all a (b/a = 0) to all b (no a at all), with the corner at b = a, given whole (essay 43). The
fractions are points laid on that relation space.

Between the two sits the Cauchy. It is a density map over the relation space, the heat 1/(1 + s²) per unit of slope,
and its purpose is to cull N into K: laid in K slots of equal heat, home to the horizon, it holds any number of points
K at a time, whatever N is, the far field folded onto the near by the exchange (R1575, R1630, R1675). Its slots are
fixed from K alone. The fractions do not make it and do not move it; they land on it. That is how the discrete meets
the continuous (R1687): the continuous is the relation space and its map, the discrete is the count, and the cull is
where one is held in the other.

Ask two questions of the box. Which fraction sits in the middle? And where do the quarter marks fall?

The first has an answer before any counting is done. Swap a and b and every fraction b/a becomes a/b; the box goes
into itself, and the fractions below 1 are paired one for one with those above. One fraction is its own partner, 1/1.
So the middle is 1, exactly, for every box of every size. HTS checked it at every N it ran (H1) and it held without
exception, as it had to. This is the cull at K = 2: the map's one edge at the corner, half the points on each side,
whatever N. It is the bit, and it belongs to the map alone.

The second question has no answer yet. It depends on a choice that was slipped in with "nothing over a hundred".

## Four ways to say "small"

"Nothing over a hundred" said that a and b are each at most 100: the larger of the two is capped. That is one way to
size a pair. There are others, each as natural:

- by the sum, a + b at most N, the size of the whole the two make together (the chord, a + b);
- by the length, a² + b² at most N², the pair as the legs of one thing (the arc);
- by the larger, max(a, b) at most N, the pair capped side by side (the square);
- by the product, ab at most N, the pair as an area.

These are the four ways two parts stand against a whole that R1618 named (the chord, the arc, the square, and the
exchange's product), arrived at here from the other end: not as charts on a turn but as the rule that decides which
points are counted. The size is a declaration (R1607, R1613). It chooses the paint, never the map.

HTS's first run counted where the quarter marks fall on the map under each, up to N = 10⁴ (all pairs and lowest terms
alike). The map's own quarter marks, its K = 4 edges, are tan(π/8) = 0.4142 and tan(3π/8) = 2.4142.

| Size | Quarter marks of the paint | How the paint falls on the map |
| --- | --- | --- |
| sum, a + b ≤ N | 1/3 and 3 | leans to the ends: the sum share, a/(a + b) even |
| length, a² + b² ≤ N² | 0.4142 and 2.4142 | even: on the map's own edges |
| larger, max(a, b) ≤ N | 1/2 and 2 | leans to the corner: the line, the slope even up to it |
| product, ab ≤ N | no fixed marks | spreads to both ends without settling |

Under the three norms the paint settles fast: the quarter marks within 10⁻⁴ of their limits at N = 10⁴ (1.35·10⁻⁴
under the sum, a few millionths under the other two), the distance falling as 1/N. The rule is one line: under the norm
‖(1, s)‖ the points spread with weight c·ds/‖(1, s)‖². Only under the length does that weight coincide with the map;
the sum's and the larger's paint lean on the same map, one toward its ends, one toward its corner. These are FWD's three
laws, the three ways the series has found directions arriving on measured data (LIGO, KiDS; the physics paper §9):
here they are three paints laid by three sizes on one map.

*Erratum, 18 December 2026.* Of the two data sets named, only KiDS is directions. LIGO's two detectors are two instruments, each had alone: buckets, not h and v (R1692). Their ratio carries the turn's numbers because the ratio of two independent channels of equal spread is a Cauchy, as the ratio of two normals is; it shows the law, not a direction. The direction read as h and v itself is a galaxy's shape, e₁ against e₂ (ISO), and ground motion, north against east (SMN); see the physics paper §9 and `plans/ligo-audit.md`.

So the box taught the first lesson plainly. **The cull is the map's; how N falls among the slots is the count's.**
Every box has half its points each side of the corner, because swapping a and b is in the relation space itself and
the corner is the map's first edge. What lies in the other slots, how much of the box sits near the corner and how much
near home or the horizon, is set by how the points were sized, and nothing else. The single vantage holds the cull,
fixed from K; how the count falls needs a size, a declaration, the N side. HTS found this in the integers, where
nothing about it could be a habit of a picture or a choice of chart.

## The size with no total

The product is the odd one. ab ≤ N is no norm: it does not scale like a length, and the region it cuts out, under a
hyperbola, has no edge where the axes are, running out along both. Its area as seen from the slopes is N ds/(2s), the
ray's own even measure dx/x (Haar's on the multiplicative line), which has no total. In logarithms the cutoff is ln a +
ln b at most ln N: a cap declared on two independent amounts, which can crowd each other under it but are not anchored
to each other, so not a relation space (buckets with a lid). With no total, the paint never settles: the slopes'
logarithm spreads wider as N grows, by ln N, and more and more of the count lands in the map's end slots. The map still
holds all of it, home to the horizon, K slots whatever N; that is the cull's whole point. What has no limit is the
paint.

So HTS scaled by ln N and asked for the quarter marks of ln s / ln N. The plan predicted them from the area, as the
other three had been predicted, at about ±0.45 to ±0.47 over N = 10⁴ to 10⁷. The box gave ±0.569, ±0.556, ±0.547,
±0.540. The prediction was killed (H4), by a margin no band could cover, and stands so in the plan.

What went wrong is the second lesson. Under the norms the count has a total and a smooth picture of the paint is right
to within a few millionths; the corners of the region are a small share and get smaller. Under the product nearly
everything is in the corners. The points near the axes are whole rows, (1, 1) to (1, N), (2, 1) to (2, N/2), and they
are not few: the rows near a = 1 and b = 1 carry a share of the count that falls only as 1/ln N, and they land far out
on the map. The area smooths them over; the box does not. **Where the counts have no total, the discreteness decides how
the paint falls, not a continuum picture of it.** The area was a guess at the paint, a smooth stand-in for the count,
and it was wrong by a fixed amount over ln N, which shrinks too slowly to hide. The map was never in question.

The count itself held all along (6/π² N ln N plus a known linear term, within 1.3·10⁻⁴ at N = 10⁴ and to five digits
after): what failed was the guess at where it falls, not its size.

## The second run, written first

The count of whole rows is old work: Dirichlet's hyperbola method (1849) counts the pairs under ab ≤ N by summing
the rows from both axes and taking off the square counted twice, and Möbius inversion takes the box to lowest terms.
Worked through for the quarter marks, it gives them as ±(½ + c / ln N), with

- c = γ − ½ for all pairs (γ Euler's constant), and
- c = γ − ½ − ζ′(2)/ζ(2) = 0.647177 for lowest terms.

This formula was found after run 1 had read its data, and the essay says so: the second run was planned to test it
blind, at N = 3·10⁷ and 10⁸, sizes run 1 never touched, with the predictions and their bands written into the plan
first. Every prediction held. In lowest terms the quarter marks came out ±0.53759 and ±0.53512 against ±0.53759 and
±0.53513 predicted, off by 5·10⁻⁶ and 2·10⁻⁵; over all pairs off by 2·10⁻⁶, which is the binning's own resolution.
The counts were within 3·10⁻⁷.

Two things in that formula are worth stopping on. First, the ½ is the area's: the smooth picture gets the leading
term, and the whole rows add a correction of order 1/ln N, which at any N a computer reaches is still a tenth of the
answer. Second, lowest terms matters here and nowhere else. Under the three norms, all pairs and lowest terms fall the
same way on the map (H3: the distance between them about 10⁻⁴ at N = 10⁴, falling); the common factors thin the box
evenly and change nothing of where it lands. Under the product they move the quarter marks by exactly −ζ′(2)/ζ(2) over
ln N. Where there is a total, which points are counted washes out; where there is none, it shows.

## Even slots

The last question HTS asked of the box was the series' own: lay K equal slots over the slopes, the way a read is laid,
and count how evenly the box fills them. HTS laid each paint's own slots, its quantiles; only for the length are those
the Cauchy's. There, on the map's own K slots, the fill is far more even than chance: a variance over mean of 0.0014
at K = 256, where independent draws give about 1, some six hundred times more even, as a lattice's should be: the
points are placed, not drawn. That is the cull at its cleanest, N points held in K slots with each slot's share almost
exactly N/K. The Gaussian primes, read the same way in GPD, came to 0.84 of chance: whatever evenness the primes have is
the primes' own, not the lattice's passed on. The sum's and the larger's paint, slotted in their own quantiles, were as
even (0.0043 or less at N = 10⁴); laid on the Cauchy's slots they would lean by the gaps in the table above, which HTS
did not count that way.

One point broke the pattern and is recorded as a kill (H5): the sum, N = 10³, K = 1024, where the fill was 1.218 against
a control's 0.915. Too many slots for too few fractions; the gaps between Farey fractions near small denominators are
about 1/(qN), wider than a slot there, so some slots are left empty by the arithmetic. That explanation was worked out
after the fact and has not been checked by a run of its own. Under the product the paint's area-slots are wildly uneven
(29,640 and 286,345 against chance's 1.2, H6 held): with no total on the counts, a guessed paint has nothing to be equal
shares of.

## In three parties

HTT asked the same of triples (a, b, c). The map there is the 2D Cauchy on the octant, K cells of equal heat. The cull
at K = 2 held exactly again: the six orderings of a, b and c equal in count at every N, (1, 1, 1) alone on the triple
corner. Under the sum, the length and the larger, each pair's paint falls on its two-party map as it did in two parties,
and statistics of all three tell the paints apart at values fixed beforehand (the share with a² ≥ b² + c²: 1 − ln 2, 1 −
1/√2, π/12, each within 2.7·10⁻⁴ at N = 400). Under the product the counts have no total; the cutoff caps the three
logarithms' sum at ln N, and read against that cap the pair's paint narrows: its scaled quartile goes from ½ to 1 −
1/√2, reached as 0.303 at N = 10⁹, its first-order term the count's (an even simplex of total ln N + 3γ − 1, found from
run 1 and held blind in run 2). Where a norm declares a total, a pair's paint is the same read alone or in the whole;
under the product the third party moves the pair's share of the cap, since more of c leaves less room for a and b. In
every case the map stayed where it was.

## What it taught

The question that started HTS was Tom's: "I wonder if the relation space reading makes the number theory snap into
place". In one sense it did. Four results usually stated apart, the Farey fractions' evenness (Franel and Landau,
1924), the angles of the Gaussian integers, the count of coprime pairs in a square (Mertens, 1874) and the divisor
problem's hyperbola, read as one box sized four ways and laid on one map: the cull the map's, the paint the size's.
Peyre's equidistribution of rational points (1995), with respect to a measure fixed by the height, is the general
theorem this is a case of, and the search found it; it did not find the four heights set side by side as the four ways
two parts stand against a whole. That reading is the series'. The mathematics is not, and HTS reproduced it, which is
what the series' runs are for (R1598).

In the other sense the box made the interface plain. The Cauchy is not one more law a count might tend to; it is the map
the count is held on, continuous, fixed from K, and indifferent to N. The count is discrete and brings its own paint,
set by the size declared. The series' errors came where the two were run together: the area under the hyperbola was a
smooth picture taken for the count, and it failed exactly where the counts had no total to make them look smooth. The
map never failed. Half the points sat each side of the corner every time, in two parties and three, whatever the size
and whatever N, because that is the cull, and the cull is how the discrete is held in the continuous.

Three things are owed in honesty. Before the plan was written, a quick look at N ≈ 1,500, not recorded as a run, had
already shown the three norms' quarter marks near 1/3, 0.414 and 1/2; the predictions for them were not blind in the
way the product's were. The formula that run 2 confirmed was found after run 1 failed; it was then tested blind, at
sizes never read. And the step CLAUDE.md asks before new work on the Cauchy, checking draw's labs, was skipped in HTS
(HTT did it, and found nothing that counts lattice directions).

---

*Sources.* `plans/hts-plan.md` and `plans/htt-plan.md` (the predictions, bands and both codes' runs); `runs/hts/`,
`runs/htt/`; `papers/reads-and-writes-runs.md` §71 and §72; *Reads and Writes* §15, "The cutoff paints, the Cauchy
culls"; the rulings R1575, R1618, R1630, R1675, R1598 and R1687 in `papers/serial-parallel-nowhere.md`; FWD
(`plans/fwd-plan.md`) and GPD for the data this box is set beside. Classical: Dirichlet 1849 (the hyperbola method);
Mertens 1874; Piltz 1881; Franel 1924 and Landau 1924; Niven 1956; Peyre 1995 and "Beyond heights" (arXiv:1806.11437);
Athreya and Cheung (arXiv:1210.0816) and Marklof on gaps. Essays 43 ("Relation spaces") and 26 ("Near and far") tell
the parts of the story this one leans on. Demos: `ring.html` (a ring of slopes), `flashlight.html` (the 2D Cauchy),
`cauchy-map.html` (the Cauchy map).
