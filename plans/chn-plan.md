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
