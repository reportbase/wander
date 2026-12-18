# The size sets the law: what the fractions taught

*The forty-fourth of a series of essays on what can be known from where one stands. Draft, 18 December 2026 (Tom:
"write an essay on what hts taught"). It tells what HTS found in its two runs (`plans/hts-plan.md`; the runs file
§71), on whole-number pairs read as relation spaces, and what the series takes from it. It can be read alone. The
number theory is classical and is named where it comes from; the reading of four heights as one fact, and the
lessons drawn for the stage, are the series' own.*

## A box of fractions

Write down every fraction b/a with a and b whole numbers, nothing over a hundred, in lowest terms: 1/2, 3/7, 100/99,
and so on, about six thousand of them. Each is a way two counts stand: so many of one for so many of the other. Taken
together they are a relation space in the series' sense (essay 43): relation a and relation b, every way they stand,
from all a (b/a = 0) to all b (no a at all), with the corner at b = a. Only the ways are now whole-number ways.

Ask two questions of the box. Which fraction sits in the middle? And where do the quarter marks fall?

The first has an answer before any counting is done. Swap a and b and every fraction b/a becomes a/b; the box goes
into itself, and the fractions below 1 are paired one for one with those above. One fraction is its own partner, 1/1.
So the middle is 1, exactly, for every box of every size. HTS checked it at every N it ran (H1) and it held without
exception, as it had to: the median is the exchange's, and the exchange is the relation space's.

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
pairs are in the box.

HTS's first run counted the quarter marks under each, up to N = 10⁴ (all pairs and lowest terms alike):

| Size | Quarter marks | Law |
| --- | --- | --- |
| sum, a + b ≤ N | 1/3 and 3 | the sum share: a/(a + b) even on [0, 1] |
| length, a² + b² ≤ N² | tan(π/8) and tan(3π/8), 0.4142 and 2.4142 | the Cauchy, the turn's law |
| larger, max(a, b) ≤ N | 1/2 and 2 | the line law: the slope even up to the corner |
| product, ab ≤ N | no fixed marks | none: no law the box tends to |

The three caps that are norms each give a law, and the box settles on it fast: the Kolmogorov distance from the law
falls as 1/N, the quarter marks within 10⁻⁴ of it at N = 10⁴ (1.35·10⁻⁴ under the sum, a few millionths under the
other two). The rule is one line: under the norm ‖(1, s)‖ the slopes s spread with weight c·ds/‖(1, s)‖². The sum
gives the sum share, the length the Cauchy, the cap the line. These are FWD's three laws, the three the series has
found directions arriving in when it read measured data (LIGO, KiDS; the physics paper §9): here they are not three
phenomena but three sizes put on the same box.

So the box taught the first lesson plainly. **The median belongs to the relation space; the law belongs to the size
declared.** Every box has its middle at 1, because swapping a and b is in the space itself. What lies between the
middle and the ends, how much of the box sits near the corner and how much near home or the horizon, is set by how
the pairs were sized, and nothing else. The single vantage sizes neither relation and has the corner; a law over the
whole needs a size, a total, a declaration. HTS found this in the integers, where nothing about it could be a habit
of a picture or a choice of chart.

## The size with no total

The product is the odd one. ab ≤ N is no norm: it does not scale like a length, and the region it cuts out, under a
hyperbola, has no edge where the axes are, running out along both. Its area as seen from the slopes is N ds/(2s),
the ray's own even measure dx/x (Haar's on the multiplicative line), which has no total. With no total there is no
law to tend to: the slopes' logarithm spreads wider as N grows, by ln N.

So HTS scaled by it and asked for the quarter marks of ln s / ln N. The plan predicted them from the area, as the
other three had been predicted, at about ±0.45 to ±0.47 over N = 10⁴ to 10⁷. The box gave ±0.569, ±0.556, ±0.547,
±0.540. The prediction was killed (H4), by a margin no band could cover, and stands so in the plan.

What went wrong is the second lesson. Under the norms the box has a total and the continuum picture is right to
within a few millionths; the corners of the region are a small share and get smaller. Under the product nearly
everything is in the corners. The pairs near the axes are whole rows, (1, 1) to (1, N), (2, 1) to (2, N/2), and they
are not small: the rows near a = 1 and b = 1 carry a share of the count that falls only as 1/ln N, and they lie far
out in the slopes. The area smooths them over; the box does not. **Where there is no total, the discreteness decides, not the
continuum.** The slopes' spread is set by how the whole rows fall, a fact of counting, and a picture that ignores
them is wrong by a fixed amount over ln N, which shrinks too slowly to hide.

The count itself held all along (6/π² N ln N plus a known linear term, within 1.3·10⁻⁴ at N = 10⁴ and to
five digits after): what failed was the shape of the spread, not its size.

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

Two things in that formula are worth stopping on. First, the ½ is the area's: the continuum picture gets the
leading term, and the whole rows add a correction of order 1/ln N, which at any N a computer reaches is still a tenth
of the answer. Second, lowest terms matters here and nowhere else. Under the three norms, all pairs and lowest terms
carry the same law (H3: the distance between them about 10⁻⁴ at N = 10⁴, falling); the common factors thin the box
evenly and change nothing of its shape. Under the product they move the quarter marks by exactly −ζ′(2)/ζ(2) over
ln N. Where there is a total, which pairs are counted washes out; where there is none, it shows.

## Even slots

The last question HTS asked of the box was the series' own: lay K equal slots of the declared law over the slopes,
the way a read is laid (R1630, R1675), and count how evenly the box fills them. Under the norms the fill is far more
even than chance (a variance over mean of 0.0043 or less at N = 10⁴, where independent draws give about 1), as a
lattice's should be: the points are placed, not drawn. The arc box at K = 256 fills to 0.0014, about six hundred
times more even than chance; the Gaussian primes, read the same way in GPD, came to 0.84 of chance. Whatever evenness
the primes have is the primes' own, not the lattice's passed on.

One point broke the pattern and is recorded as a kill (H5): the sum, N = 10³, K = 1024, where the fill was 1.218
against a control's 0.915. Too many slots for too few fractions; the gaps between Farey fractions near small
denominators are about 1/(qN), wider than a slot there, so some slots are left empty by the arithmetic. That
explanation was worked out after the fact and has not been checked by a run of its own. Under the product the slots
are wildly uneven (29,640 and 286,345 against chance's 1.2, H6 held): with no total, a law's slots have nothing to be
equal shares of.

## What it taught

The question that started HTS was Tom's: "I wonder if the relation space reading makes the number theory snap into
place". In one sense it did. Four results usually stated apart, the Farey fractions' evenness (Franel and Landau,
1924), the angles of the Gaussian integers, the count of coprime pairs in a square (Mertens, 1874) and the divisor
problem's hyperbola, read as one box sized four ways: the median the box's, the law the size's. Peyre's
equidistribution of rational points (1995), with respect to a measure fixed by the height, is the general theorem
this is a case of, and the search found it; it did not find the four heights set side by side as the four ways two
parts stand against a whole. That reading is the series'. The mathematics is not, and HTS reproduced it, which is
what the series' runs are for (R1598).

In the other sense the box taught against the grain. The series has leaned on continuum pictures, the turn, the
heat, the area under the chord, and they were right wherever there was a total. The one size with no total was
exactly where the picture failed, and failed in the direction the stage's own account should have warned of: the
single vantage has no total and keeps a discrete capacity, and here the discrete was what the answer was made of.
A reading of the stage that calls the continuum primary and the discrete a sampling of it would have predicted the
area. The box says that without a declared whole there is nothing for the discrete to sample, and the count is the
law.

Three things are owed in honesty. Before the plan was written, a quick look at N ≈ 1,500, not recorded as a run, had
already shown the three norms' quarter marks near 1/3, 0.414 and 1/2; the predictions for them were not blind in the
way the product's were. The formula that run 2 confirmed was found after run 1 failed; it was then tested blind, at
sizes never read. And the step CLAUDE.md asks before new work on the Cauchy, checking draw's labs, was skipped.

---

*Sources.* `plans/hts-plan.md` (H1–H10, the bands, both runs' results); `runs/hts/` (`bands.py`, `hts.py`, `hts2.py`
and their outputs); `papers/reads-and-writes-runs.md` §71; *Reads and Writes* §15, "The size sets the law"; the
rulings R1618, R1630, R1675, R1598 in `papers/serial-parallel-nowhere.md`; FWD (`plans/fwd-plan.md`) and GPD for the
data this box is set beside. Classical: Dirichlet 1849 (the hyperbola method); Mertens 1874; Franel 1924 and Landau
1924; Niven 1956; Peyre 1995 and "Beyond heights" (arXiv:1806.11437); Athreya and Cheung (arXiv:1210.0816) and Marklof
on gaps. Essays 43 ("Relation spaces") and 26 ("Near and far") tell the parts of the story this one leans on. Demos:
`ring.html` (a ring of slopes), `flashlight.html` (the 2D Cauchy), `cauchy-map.html` (the Cauchy map).
