# CHN: a shape as a chain of pivots

2 December 2026, SPN R1388. Tom: "Yes, write the plan and run the test", to Claude's offer of a test of R1387 that could
fail. The plan and its predictions are written and committed before any script is run. Nothing above the "Runs" line is
edited afterwards.

## The statement under test (R1387, Tom's)

A sweep is performed from a pivot and ends at the next pivot. The stretch between two pivots is the write (it has a size
that scaling the world moves) and is 1 in itself. Every link is told by s and 1/s, with Ω the limit. An irregular shape is
a chain of pivots, one at each perturbation, and the unit circle is at each pivot, not the whole shape.

## What Claude adds to make it testable (a reading, not ruled)

- **The read at a pivot.** Pivots P₀ … P_(n−1), links a_k = P_(k+1) − P_k. Standing at P_(k+1), with the link just
  walked as the thumb and as the zero, the next pivot is at the pair z_k = a_(k+1)/a_k = [x_k : y_k] taken with its own
  scale: x_k is the next link's reach along the thumb and y_k its reach across, both in thumbs. The slope is
  s_k = y_k/x_k. The next thumb against this one is √(x_k² + y_k²), the read's one root.
- **The chain's data** is the list z_0 … z_(n−1). Nothing else is kept: no place, no facing, no size.
- **The write** is the link itself. Its length squared, |a_k|², is the amount used here (no root).

## Known beforehand

- This is a polygon's intrinsic description: turning and side ratios, as in turtle geometry and a curve's Whewell or
  Cesàro equation. Similarity classes of n-gons have 2n − 4 numbers (classical). Niven's theorem limits rational turns.
  Menger's curvature from three points is exact on a circle.
- PTB (R1342): the U-shaped octagon is seen at most 70% from one pivot. TWR and the tower note: a loop detects a misread
  link and cannot place it. HLX: a loop's leftover composes with no π.
- So no new mathematics is expected. What could fail is the sorting: that the chain needs nothing but reads and the one
  root, that the size is in no z, and where roots or limits are forced.
- Several predictions below are identities once written out. Each is marked.

## Shapes

- U: (0,0), (4,0), (4,4), (5/2,4), (5/2,1), (3/2,1), (3/2,4), (0,4) (PTB's).
- Spiral: a rectilinear spiral corridor, 16 vertices with whole-number coordinates, fixed in the script before running.
- Rough: 12 vertices at seeded random rational radii on seeded random rational half-slope directions, ordered round.
- Motions: scale 7/3, the rational turn (3/5, 4/5), a shift (11/7, −5/3), and a mirror.

## Predictions

- **K1 (fractions only).** For every shape with rational vertices, every z_k is a pair of fractions, computed with no
  square root, angle or limit (tally zero). *Follows from the definition: a quotient of Gaussian rationals.*
- **K2 (the count).** The chain's 2n numbers satisfy exactly four real conditions, ∏ z_k = 1 and
  1 + z_0 + z_0z_1 + … + z_0⋯z_(n−2) = 0, leaving 2n − 4. The map from the 2n vertex coordinates to the chain data has
  rank 2n − 4 at each shape (numerical Jacobian), its null space the four motions of place, facing and size.
- **K3 (the scale test).** Under the scale, the turn and the shift every z_k is unchanged, exactly. Every |a_k|² is
  multiplied by 49/9. Under the mirror every z_k goes to its conjugate. So the chain is a read, each link a write.
- **K4 (the shape comes back).** From the z_k alone, starting with a_0 = 1 at the origin, the rebuilt outline equals the
  original after one similarity fixed by the first link, exactly, for all three shapes. One link's length given in a
  unit then gives every length squared exactly.
- **K5 (told from the other end).** The chain walked the other way round has data exactly 1/z, in reverse order. *An
  identity.* Claude's prediction about Tom's "s and 1/s": the thumb ratio from the other end is the reciprocal, but the
  slope from the other end is −s, not 1/s. 1/s appears only when the frame's two legs are exchanged (the other facing).
  If the script finds the backward slope equal to 1/s on these shapes, this is killed.
- **K6 (where a root is forced).** A regular n-gon's chain is one z repeated. It is a pair of fractions only for n = 4
  (n = 3 to 12 tried; exact test: both cos and sin of 2π/n rational). So an even round forces a root for every n but 4,
  and irregular rational shapes force none.
- **K7 (one pivot against a chain).** The U and the spiral are not star-shaped: the best single interior pivot (a
  20 × 20 grid of candidates, the boundary sampled at 2,000 points) sees under 75% of the U's boundary and under 40% of
  the spiral's. The chain reaches 100% of both, since each pivot needs only the next.
- **K8 (a misread link).** Change one z_j to z_j(1 + δ), δ = 1/50 + i/75. The chain then fails to close by exactly
  δ·(P₀ − P_(j+1)) in the rebuilt frame (a similarity of the tail about P_(j+1)). The gap alone does not place j: for
  each of the n pivots there is a δ′ giving the same gap, except where P_(j+1) = P₀.
- **K9 (the limit, where Ω and a curve's numbers enter).** Pivots on a circle at uneven rational points: Menger's
  curvature from the chain data and one thumb is exactly 1/R at every pivot and every spacing, and the turns compose
  to exactly one round (∏ z_k/|z_k| = 1) with no 2π used. On the ellipse a = 2, b = 1 with n = 16, 32, 64, 128 pivots
  even in its parameter, the same estimate's worst error falls by 4 ± 0.4 a doubling. The chain's perimeter in units
  of the first thumb never equals the curve's (it is short at every n). The curvature times the thumb is unmoved by
  scaling; the curvature is not.

A kill is reported with its cause, as mine (definition, code, bound) or the statement's.

## Runs

### Run 1 (2 December 2026; `runs/chn/chn.py`, output `runs/chn/chn-run1.txt`)

Nothing killed. Under a minute.

| | U (n = 8) | spiral (n = 16) | rough (n = 12) |
| --- | --- | --- | --- |
| K1 every z a pair of fractions, tally | yes, 0 | yes, 0 | yes, 0 |
| K2 ∏z = 1, closure sum 0, rank | yes, yes, 12 | yes, yes, 28 | yes, yes, 20 |
| K3 z unmoved; \|a\|² × 49/9; mirror gives the conjugate | yes | yes | yes |
| K4 rebuilt exactly; lengths² from one unit | yes | yes | yes |
| K5 the other way round is 1/z reversed | yes | yes | yes |
| K7 best single pivot sees | 72.0% | 38.1% | (star-shaped) |
| K8 gap δ·(P₀ − P_(j+1)); pivots that fit one gap | yes; 7 of 7 | yes; 15 of 15 | yes; 11 of 11 |

- **K1–K4 not killed.** The chain is fractions throughout, carries 2n − 4 numbers, is unmoved by place, facing and size,
  and gives the outline back exactly. The link lengths squared move by 49/9.
- **K5 not killed.** On the rough shape the slope told from the other end is −s on 12 of 12 links and 1/s on none. On the
  U and the spiral every turn is square, so every z has x = 0: in the slope chart every link sits at the horizon, and
  only the pair [x : y] states it. So "s and 1/s for every link" (R1387) holds for the pair, z and 1/z, and for the thumb
  ratio. As a single slope the other end reads −s; 1/s is the same link with the frame's legs exchanged.
- **K6 not killed.** Of the regular n-gons, n = 3 to 12, only the square has a z of fractions.
- **K7 not killed**, the spiral near its bound (38.1% against 40%). PTB had 70% for the U from its own sampling.
- **K8 not killed.** A misread link opens the chain by exactly δ·(P₀ − P_(j+1)), and every pivot could have made the
  same gap with a δ of its own.
- **K9 not killed.** On the circle Menger's κ² is exactly 1/R² at all ten uneven pivots, ∏z = 1 with every turn the same
  way, and nothing but fractions was used. Scaled by 7/3, κ²·|a|² is unchanged and κ² is multiplied by 9/49. The ellipse's
  worst curvature error fell by 3.66, 3.91 and 3.98 a doubling. The chain's perimeter is short at every n (the ellipse by
  6.2·10⁻², 1.6·10⁻², 3.9·10⁻³, 9.7·10⁻⁴).

**Cautions.** K1, K3, K4 and K5's first clause are identities once z is defined as a quotient, so they check the code and
the definition, not a claim that could have gone otherwise. The tally counts calls to this script's own root function,
and the exact parts are written without it. What could have failed and did not: the rank (K2), the single-pivot
bounds (K7), the gap's exact form and its failure to place the link (K8), the regular polygons (K6), the ellipse's rate
(K9). The definition of the read at a pivot (the next link in terms of this one) is Claude's, not ruled. All of it is
classical (a polygon's intrinsic description, Menger, Niven).

**What it says about R1387.** A shape with rational pivots is a chain of reads in fractions, with no size in it, and
one link given a size gives every other. A root is forced only by asking for evenness all round (a regular polygon
other than the square), and a curve's own numbers are approached and never reached by any finite chain. One pivot cannot
do this for a folded shape, and a chain can. The cost is that a misread link is detected by the chain failing to close
and cannot be placed from the gap.

## Run 2, planned: a star (2 December 2026; SPN R1398)

Tom: "Notice a shape does not have a restriction to one hemisphere, the next pivot can be like a star arm", then "Run
it". Written and committed before `runs/chn/chn2.py` is run; nothing in this section above "Run 2, as it came out" is
edited afterwards.

**The statement (Tom's).** A shape is not restricted to one hemisphere: the next pivot can lie back past square, as at a
star's arm.

**Claude's reading, to be tested.** The one-hemisphere limit is the read's, not the shape's. In the pair
z_k = [x_k : y_k] a turn back past square is x_k < 0. A single slope y/x cannot say it; the pair can.

**Shapes**, fixed in the script before running, all with rational vertices:

- Star: ten pivots, tips on radius 3 and notches on radius 1, alternating, at directions 36°·j given as half-slopes
  rounded to thousandths (so the points are exact fractions on the two circles).
- Pentagram: five pivots on radius 3 at directions 72°·j (same rounding), joined 0, 2, 4, 1, 3. It crosses itself.
- Needles: the pivots (−1, 0), (0, 0), (−1, w) for w = 1, 1/10, 1/100, 1/1000: a tip that narrows.
- Controls for S4 and S6 (floats, the writer's bookkeeping): a square, an equilateral triangle, a regular hexagon.

**Predictions.**

- **S1 (the turn back is in the pair).** On the star x < 0 at all five tips and x > 0 at all five notches, with y of
  opposite sign at tips and notches. On the pentagram x < 0 at all five pivots. Worked by hand for the exact star
  (turn 150° at a tip, 78° at a notch) before writing this; the rounding should not change a sign.
- **S2 (the chain still holds).** K1, K2 and K4 hold for the star and the pentagram: fractions only with tally zero,
  ∏z = 1 and the closure sum zero, rank 2n − 4, the outline rebuilt exactly. *K1 and K4 are identities; the rank could
  fail.*
- **S3 (rounds are not in the closure).** ∏z = 1 for both, yet the star turns once round and the pentagram twice. The
  number of rounds is recovered only by a count kept along the chain (the times the link's direction crosses the first
  link's, counted exactly from signs, no angle): 1 and 2. So the closure states that the chain comes home, not how many
  times it went round.
- **S4 (near and far, pivot by pivot).** Take the disc of one thumb about a pivot (radius the link to the next pivot).
  The share of it inside the shape: square about 25%; star tips under 15%; star notches between 25% and 54%. No
  pivot's disc lies inside the shape. The union of the star's ten discs covers the star's interior (99.9% by sampling)
  and more than twice the star's area outside it. If so, "interior near, exterior far" (R1390) does not hold pivot by
  pivot for any polygon, convex ones included, and the star is not special in this; it can only be a statement about
  the outline as a whole.
- **S5 (a star needs no chain to be seen).** The star is star-shaped: the best single interior pivot (the same grid and
  sampling as K7) sees 100% of its boundary. So turning back past square is not what makes a shape need more than one
  pivot (the U and the spiral needed it, with every turn square).
- **S6 (what a faced read at a pivot holds).** At pivot P_(k+1), aimed at P_(k+2), the previous pivot is in front
  exactly when x_k < 0 (*an identity*). Counting every other pivot: at each star tip all nine others are in front; at
  each star notch at least one is behind. Controls: triangle, none behind at any pivot; square, none strictly behind;
  regular hexagon, something behind at every pivot. So the faced read holds the whole shape at the star's tips and
  not at its notches, the reverse of what "turning back" suggests.
- **S7 (the needle).** As w → 0 the tip's pair tends to [−1 : 0] and its slope to 0 from the negative side: the same
  slope as walking straight on ([1 : 0]). At w = 1/1000 the slope is within 1/500 of 0 and x within 10⁻⁵ of −1. *An
  identity once written; it states the limit case.*

A kill is reported with its cause, as mine or the statement's.

### Run 2, as it came out (2 December 2026; `runs/chn/chn2.py`, output `runs/chn/chn-run2.txt`)

Nothing killed. Under a minute.

| | star (n = 10) | pentagram (n = 5) |
| --- | --- | --- |
| S1 the pair at a turn back | tips [−0.866 : +0.501], notches [+0.209 : −0.978] | every pivot [−0.809 : +0.588] |
| S2 fractions, tally; ∏z = 1; closure 0; rank; rebuilt | yes, 0; yes; yes; 16; exactly | yes, 0; yes; yes; 6; exactly |
| S3 rounds counted along the chain | 1 | 2 |

- **S1 not killed.** The turn back is the sign of x: negative at all five tips and all five pentagram pivots, positive at
  the notches. The tip's slope, −0.578, is also the slope of a gentle corner [+0.866 : −0.501] turning the other way, so
  the single slope does not say which; the pair does.
- **S2 not killed.** Rank 2n − 4 for both, the crossing pentagram included. The chain does not need the outline to be
  simple.
- **S3 not killed.** Both chains close with ∏z = 1. The count of rounds is 1 for the star and 2 for the pentagram, had
  only from signs kept in order along the chain.
- **S4 not killed.** One-thumb discs inside the shape: square 24.8–25.1%, star tips 8.3–8.5%, star notches
  43.9–44.1%. The union of the star's discs covers all of its interior (100.00% of 2 million samples' interior points)
  and 7.29 times the star's area outside it.
- **S5 not killed.** One pivot inside the star sees 100.0% of its boundary.
- **S6 not killed.** At every star tip all nine other pivots are in front of the read aimed at the next pivot; at every
  notch three are in front and six behind. Triangle: none behind. Square: none behind, one on the edge. Hexagon: one
  behind at every pivot. Pentagram: all four in front at every pivot.
- **S7 not killed**, and weaker than written: with the pivots as fixed, x is exactly −1 at every w (my set-up), so only
  the slope moves: −1, −1/10, −1/100, −1/1000.

**Cautions.** S2's fractions and rebuilding, S6's first clause and S7 are identities. S1's signs were worked by hand
first, so they check the rounding and the code. What could have failed: the ranks, the count of rounds, S4's shares and
cover, S5, and S6's counts at tips and notches. S4 and S5 use sampling in floats. "In front" in S6 is the half-plane
ahead of the pivot along the next link, Claude's reading of a faced read aimed at the next pivot.

**What it says about Tom's statement.** It stands. A chain's next link may lie anywhere round the pivot, and the chain
is the same kind of data when it does (fractions, 2n − 4 numbers, exact rebuilding), even when the outline crosses
itself. Three things come with it, all Claude's readings:

1. The turn back is carried by the pair, not by a slope: a star's tip and a gentle corner the other way share a slope.
2. Closing does not say how many times the chain went round; that is a count kept along it.
3. Turning back past square is not what makes one pivot insufficient (the star is seen whole from one pivot, the U and
   the spiral are not, with every turn square), and at a tip the faced read holds the whole star in front while at a
   notch it does not.

And one correction to R1390 as Claude had carried it: "interior near, exterior far" is not true pivot by pivot for any
polygon tried (a square's pivot has a quarter of its near field inside, a star's tip a twelfth); it can only be said of
the outline as a whole.

## Run 3, planned: draw's shape library (2 December 2026; SPN R1400)

Tom: "We have a shape library. Let's verify hypothesis with it." The library is draw's `PRIMITIVES` (`draw.html`, 100
shapes, 1 to 180 loops each), read by `runs/chn/library-dump.mjs` from draw's own block (draw at `03825a7`), every loop
taken as a chain of pivots, its points the pivots. Floats are taken as the exact fractions they are, so the exact
checks are exact. Written and committed before `runs/chn/chn3.py` is run.

**What is tested.** R1387–R1390 and R1398 on outlines nobody chose for the test: a shape is a chain of pivots, the read
at a pivot the pair z (Claude's definition), the chain needs no size, place or facing; the turn back is the pair's
sign; closing is not the count of rounds; one pivot is enough only for what is star-shaped from it; the near field is
the reach to the outline, not one link's circle (R1399).

**Predictions.**

- **L1 (the chain, everywhere).** On every loop of every shape: each pair two fractions with tally zero, ∏z = 1, the
  closure sum 0, the loop rebuilt exactly from its pairs and first link. *Identities; they check the reading of the
  library and the code.* Any zero link (two equal pivots in a row) is reported as a fault of the data, not a kill.
- **L2 (the count).** On every loop of 200 pivots or fewer the map from the pivots to the pairs has rank 2n − 4
  (numerical, as K2). Could fail where pivots are nearly coincident.
- **L3 (rounds).** Every loop that does not cross itself goes round once (±1, a count kept along the chain from signs).
  The infinity sign, which crosses itself once, goes round 0. Other crossing loops (rose, spiro, the hinges and
  grazes if they cross) are recorded, not predicted.
- **L4 (where the chain turns back).** A pivot has the pair's first number negative exactly where the outline turns by
  more than a square there. Predicted counts: triangle 3; square, rectangle, diamond 0; regular 5- to 12-gons 0; star5
  5, star6 6, star8 8 (every tip); burst every tip (12). On shapes marked round: cardioid 1, astroid 4, crescent 2;
  circle, ellipse, oval, egg, pill, roundsq, squircle, flower, blob, cloud 0. The rest recorded, not predicted.
- **L5 (one link's circle at a pivot, the near field's share).** At a pivot whose one-link disc (radius the link to the
  next pivot) meets no edge but its two own, the share of that disc inside the shape is exactly the interior angle
  over the whole turn. Checked by 40,000 seeded samples at up to 64 pivots of each shape's first loop: every qualifying
  pivot within 0.01. The interior angle is read from the pair and the link before (a writer's angle, marked). So the
  one-link circle is half inside at a straight pivot, under half at a convex corner, over half at a reflex one; it is
  never the interior (R1399).
- **L6 (one pivot or a chain).** For each shape's first loop the best of a 20 × 20 grid of interior pivots, 4,000
  boundary samples, as K7. Predicted 99.5% or more: circle, ellipse, oval, egg, square, rectangle, triangle, the
  regular polygons, star5, star6, star8, flower, blob, heart, reuleaux. Predicted under 99.5%: ell, stairs, crescent,
  fork, koch, hilbert, spiro. The rest recorded. The chain holds every outline (L1).

A kill is reported with its cause, as mine (definition, code, bound) or the statement's.

### Run 3, as it came out (2 December 2026; `runs/chn/chn3.py`, output `runs/chn/chn-run3.txt`, `chn-run3.json`)

All 100 shapes, 12 minutes. Tally zero. Three predictions killed, two of them by my set-up, one by my own guesses.

- **L1 not killed.** Every loop of every shape (the globes' 1,024-pivot loops included): the pairs fractions, ∏z = 1,
  the closure sum 0, the outline rebuilt exactly. One zero link in the data (shield; dropped, reported).
- **L2 killed in its letter by the data.** Rank 2n − 4 on every loop checked but four shapes: reuleaux, clover, tree and
  padlock. Post hoc each has pivots repeated to rounding (shortest link 10⁻¹⁵ to 10⁻¹⁷ of the longest; padlock one exact
  repeat), so the numerical rank cannot see the direction there. A fault of the outlines, not of the chain.
- **L3 killed by my code.** Every simple loop goes round ±1 but the mug's outer loop, read 0; the infinity sign 0 as
  predicted. Post hoc the mug's outline walks exactly back on itself at one pivot (z a negative real, its second number
  0), a case my count of rounds skips; by the summed turns it goes round −1. Crossing loops recorded: rose 3, spiro −2,
  rosette's loops −4 to −7.
- **L4 killed in two clauses.** Held: triangle 3, regular 5- to 12-gons 0, star5 5, star6 6, star8 8, burst 12;
  cardioid 1, astroid 4; circle, ellipse, oval, egg, pill, roundsq, squircle, flower, blob, cloud 0. Killed: square,
  rectangle and diamond read 2, not 0 (my set-up: a 90° turn in floats is a hair either side of zero, so a square
  pivot's first number is ±10⁻¹⁷); crescent read 0, not 2 (its tips are turned across two pivots, neither past a
  square: my guess about how the library samples them). Recorded: heart 2, leaf 1, flame 1, tulip 4, snowflake 30,
  koch 258, sunflower 20, bolt 6.
- **L5 void by my set-up.** One pivot of thousands qualified (clover's, off by 0.031). A disc of one link's radius
  reaches the neighbouring pivot whenever the links are near equal, and so meets the edge beyond it; the condition
  hardly ever holds. Untested.
- **L6 killed by my guesses.** Every shape predicted at 99.5% or more held (heart 99.9%, the rest 100%), and fork 77%,
  koch 17%, hilbert 1.8%, spiro 20% fell short as predicted; but ell, stairs and crescent are seen whole from one pivot
  (100%): each is star-shaped from its inner corner or inner side. Shapes with holes read low because the holes block
  the outer outline (window 17%, globefine 0%).

**What it says.** On 100 outlines nobody chose for the test, the chain held everywhere it could (L1), the pair's sign
marked every turn past square that the float data did not round away (L4), and closing never gave the rounds (L3's
crossing loops: 3, −2, −4 to −7, all with ∏z = 1). The data showed two things the chain must carry and a slope could
not: a pivot repeated to rounding (no direction to read) and an outline that walks back on itself (z a negative real,
the turn exactly a half). Being folded is not what my guesses took it to be: an L and stairs need only one pivot.

Before run 4, one correction to run 3's record, found while writing run 4's predictions: the diamond is a rhombus
(corners (0, ±1), (±0.72, 0)), its top and bottom corners acute, so its 2 turn-backs are real. That clause of L4 was
killed by my guess, not by float rounding; the square's and rectangle's 2 are the float's.

## Run 4, planned: the library again, the set-up fixed (2 December 2026; SPN R1401)

Tom: "Run it", to the second run proposed after run 3. The same 100 shapes and dump. Written and committed before
`runs/chn/chn4.py` is run. Each prediction says which of run 3's faults it removes.

- **M1 (the square held exactly).** A turn is called square when the pair's first number is within 10⁻¹² of its length
  (float pivots of an exact square). With that, square 0 and rectangle 0; diamond, parallel and trapezoid 2 each (their
  acute corners). Every other count as run 3. (Removes run 3's float fault.)
- **M2 (the walk back).** A pivot where the outline walks exactly back (the pair a negative real) is a half turn whose
  sense no read gives: counted as +½ round it gives one count of rounds, as −½ another, one apart. Predicted: the mug's
  outer loop is the only such loop among the 100 shapes' loops, and of its two counts one is ±1. Every other simple loop
  ±1 as before. (Removes run 3's code fault by stating the ambiguity rather than skipping it.)
- **M3 (the count, with repeated pivots dropped).** Pivots closer than 10⁻⁹ of the loop's longest link to the one before
  are dropped first. Then rank 2n − 4 on every loop of 200 pivots or fewer, the four run 3 failed included. (Removes run
  3's data fault.)
- **M4 (the near field at a pivot's own scale).** The disc at each pivot is a quarter of the smallest of: the link
  before, the link after, the distance to every other edge of the shape. Its share inside the shape, by 20,000 seeded
  samples, equals the inside angle over the whole turn within 0.01 at every pivot tried (up to 64 per first loop).
  (Removes run 3's L5 fault; this disc meets only its own two edges by construction, so the check is of the code and the
  reading, nearly an identity.)
- **M5 (the inside angle from the pair).** On every simple loop the inside angle over the whole turn is
  ½ − σ·φ/(2π), with φ the turn read from the pair (the writer's angle of z, marked) and σ the loop's sense (the sign of
  its area, a sum of cross products of pivots, no angle). Checked at every pivot of every simple first loop against M4's
  probe: within 10⁻⁹. Predicted to fail on hole loops (their inside is on the other side) and on crossing loops; those
  are recorded.

A kill is reported with its cause, as mine or the statement's.

### Run 4, as it came out (2 December 2026; `runs/chn/chn4.py`; run 4a's output `runs/chn/chn-run4a.txt`, run 4b's `chn-run4.txt`)

**Run 4a killed M4 and M5 by my code**: the inside angle's bisector was turned from the previous link to the next
instead of from the next to the previous, so the probe often landed on the wrong side (M4 worst 0.98; M5 off at 3,656
of 4,008 pivots). Fixed in run 4b, same predictions, same seed; nothing else changed. M1–M3 are the same in both.

- **M1 not killed.** With a square turn held as square: square 0, rectangle 0, diamond 2, parallel 2, trapezoid 2,
  triangle 3, star tips and the rest as run 3.
- **M2 not killed.** The mug's outer loop is the only loop of the 100 shapes that walks exactly back, once; taken as +½
  it goes round 0, as −½ it goes round −1. The read gives no sense to a half turn, so the count of rounds is ambiguous
  by one there.
- **M3 not killed.** With pivots repeated to rounding dropped, rank 2n − 4 on every loop of 200 pivots or fewer.
- **M4 killed by my bound (run 4b).** At 4,264 pivots the disc's share and the inside angle over the whole turn differ
  by more than 0.01 at 23; sampling alone (20,000 samples, sd 0.0035) puts about 20 there, so the bound was three
  standard deviations and too tight for that many pivots. Past 0.0175 (five sd) only two: the rose's pivot at its own
  crossing (the disc of radius 10⁻¹⁸, no room) and the mug's walk-back pivot (0.994: a half turn has no inside angle).
- **M5 not killed on the simple loops but one (run 4b).** On every simple first loop, at 4,008 pivots, the inside angle
  is ½ − σφ/(2π) to 10⁻⁹ except the window's 4: post hoc the library's window has its panes poking past its frame
  (panes to 0.80, frame to 0.71), so the outer corners lie in a pane and are outside the shape. A fault of the data.
  The crossing loops fail as predicted (infinity 32 of 64, spiro 13, rosette 18).

**What it says, with run 3.** Once the set-up is fixed the library agrees with the chain everywhere it can: every
corner sharper than square is marked by the pair's sign; the inside at a pivot, at the pivot's own scale, is fixed by
the pair and the loop's sense alone (no size, no place); closing never gives the rounds. The two places the read cannot
speak are the two the data threw up: a pivot repeated to rounding (no direction) and a walk back (a half turn, no sense
and no inside angle, so the count of rounds is ambiguous by one). Both need something kept along the chain, which is
the write's part (R1398). The library itself has one fault the chain found: the window's panes past its frame.

## Run 5, planned: the pivot's whole turn as a read's half (2 December 2026; SPN R1403)

Tom: "Notice that the shapes pivots have 360 degree of freedom, not 180", then "Run it", to Claude's reading: the next
pivot may lie anywhere round a pivot, so the pair z turns through the whole turn while a slope v/h repeats every half
turn; the half-slope t = y/(|z| + x) (the pair z = (x, y)) runs along the whole line as the turn goes once round, the
walk back its horizon; and t is the slope seen from Q, the point one next-link length behind the pivot on the line it
came in on (Euclid III.20, the inscribed angle), Q the previous pivot when the links are equal. Written and committed
before `runs/chn/chn5.py` is run. Its |z| is the one square root (R793's exception); no angle or trigonometric call
enters a prediction's own check (tallied), the writer's tan(φ/2) only where marked.

- **N1 (exact, the star and the pentagram).** 2t/(1 − t²) = y/x at every pivot, exactly in the field ℚ(|z|) (an
  identity, said so). |t| > 1 exactly where x < 0: every tip and every pentagram point, no notch; so the read's
  hemisphere edge (a square turn) is the half-slope's corner, |t| = 1. t is rational exactly where x² + y² is a square
  of a fraction; predicted at none of the 15 pivots (pivots from rounded half-slopes give generic links).
- **N2 (the library, floats).** At every pivot of every loop t = tan(φ/2) to 10⁻⁹ relative (the writer's check,
  marked), and the count of pivots with |t| > 1 on each shape's first loop equals run 4's M1 count (square turns held,
  |t| within 10⁻¹² of 1 counted as square).
- **N3 (the inscribed angle).** With u the unit incoming direction, Q = a_k − |a_(k+1) − a_k|·u, the direction from Q
  to a_(k+1), in the frame of u and its square, has slope t to 10⁻⁹ relative at every pivot but walk-backs.
- **N4 (Q the previous pivot).** Q = a_(k−1) to 10⁻⁹ of the link exactly at pivots whose two links are equal (an
  identity, said so). Predicted shapes with every link equal to 10⁻⁹: triangle, square, diamond, the regular 5- to
  12-gons, star5, star6, star8 and burst; recorded which others.
- **N5 (the walk back is the horizon).** |z| + x ≤ 10⁻¹² |z| (t infinite) at exactly one pivot of the library, the
  mug's walk back; nowhere else.
- **N6 (rounds from half-slopes, no angle).** H = ∏(1 + i·t), renormalised by a positive number each step; the signed
  count of H crossing Re H = 0 (sign of t for the direction) is the loop's rounds. Equal to run 4's rounds on every
  loop with no walk back; at the mug's walk back, the factor taken as +i gives one of run 4's two counts and −i the
  other. Trigonometric calls in the count: zero.

A kill is reported with its cause, as mine or the statement's.

### Run 5, as it came out (2 December 2026; `runs/chn/chn5.py`; run 5a's output `runs/chn/chn-run5a.txt`, run 5b's `chn-run5.txt`)

**Run 5a killed N6 by my code**: a half-direction landing exactly on Re H = 0 and turning back was counted as a
crossing, so ell and stairs (square turns, the half-turn reaching exactly 90°) read 2 and 3 rounds against 1. Run 5b
counts a crossing only when the side of Re H changes (zero taken as no side), its sense from Im H; nothing else
changed. N1–N5 are the same in both.

- **N1 killed in one clause by my guess.** The identity holds exactly at all 15 pivots, and |t| > 1 exactly where x < 0:
  every tip (t ≈ +3.727) and every pentagram point (≈ +3.077), no notch (≈ −0.809). But t is rational at 2 of the
  star's 10 pivots and 1 of the pentagram's 5, not none: rounded half-slopes do leave some link ratios Pythagorean.
- **N2 not killed.** t = tan(φ/2) to 1.2·10⁻¹³ relative over 64,054 pivots (the writer's check). The count with
  |t| > 1 equals run 4's M1 on all 100 shapes.
- **N3 not killed.** From Q, one next-link length behind the pivot on its incoming line, the slope to the next pivot is t
  to 2.2·10⁻¹² relative at every pivot but the walk back.
- **N4 not killed in the identity, killed in its list by my guess.** Q is the previous pivot on every shape with every
  link equal; but those are 34 shapes, not my 12: the circle, Reuleaux's triangle, the hinges, the Koch curve, the
  globes and every shape with a hole whose outer loop is a regular polygon (donut, frame, hexnut, bullseye, window …),
  since draw samples many curves at equal steps.
- **N5 not killed.** t is infinite (the horizon) at one pivot of the library, the mug's walk back.
- **N6 not killed (run 5b).** The rounds counted from half-slopes, ∏(1 + i·t) renormalised, signs only, equal run 4's
  on all 172 loops compared; at the mug's walk back +i gives 0 and −i gives −1, run 4's two counts. No trigonometric
  call in any prediction's own check.

**What it says.** A pivot's whole turn is one line of half-slopes, a fraction where the link ratio is Pythagorean and in
ℚ(|z|) always, with no angle. Its corner |t| = 1 is the square turn, the read's hemisphere edge, and its horizon is the
walk back, the one place run 4 found the read silent. Geometrically t is the slope read from the point one link behind
the pivot (III.20), the previous pivot itself when the links are equal: the pivot's 360° is a read's 180° taken from a
point on the pivot's own circle. Counting the times the half-direction crosses its square line gives the rounds with
no angle. What fixes where that point stands is the incoming link, kept.
