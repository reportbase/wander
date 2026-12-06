# OPV: an irregular shape from one pivot, and what a step adds

*Plan written 6 December 2026, before any code. SPN R1507. Tom: "I want spend sometime with irregular shapes and compare it
parallax and standing in place and sweeping the room with your eyes.", then "Yes", to the first of three directions:
what one pivot's trace can and cannot tell apart, and what one step reveals.*

## The question

From one pivot (standing in place, every focus a new trace and a new zero, R1413), an irregular shape is read as an
ordered string over the directions: which edge is met first along each direction, and the directions where that changes.
No lengths. A new pivot (a step, R1414) is parallax. The questions:

1. Which shapes read alike from one pivot? (What the trace cannot tell apart.)
2. How much of that does one step take away, and how much is left?
3. As the pivot moves, where does the string itself change?
4. How deep must a concavity facing the pivot be before a step of b reveals it?
5. Does sweeping from one pivot, with any number of focuses, add anything to one read?

## Known beforehand

- draw's `?lab=occ` (*what a reader cannot see*, labs.md §17): a point is seen if the ray from the standpoint meets the
  outline there first; pockets need guards inside them (Chvátal's art gallery, 1975); silhouettes cannot recover
  concavities (Laurentini 1994, the visual hull). `?lab=nsr`: generations of standpoints count how often the way in turns
  out of sight.
- PTB (R1342): one pivot's pairs are the same for every star-shaped perturbation; a second pivot places every point in
  the baseline; the U octagon at most 70% seen from one pivot, placed whole only from four. CHN (R1388): a misread link
  detected, not placed. COA (R1434): one pivot sees less of a finer coast.
- Classical: triangulation; stereo depth resolution δ ≈ εd²/b; the aspect graph (Koenderink and van Doorn 1979; for
  polygons Gigus and Malik 1990): a view's combinatorial structure changes only across the lines through pairs of
  features (visual events).

So most of what follows is classical. What the run adds is the sorting on irregular polygons in exact arithmetic: what a
trace reads, what it leaves, and what a step buys.

## Definitions (made for the run)

- P a simple polygon with n vertices in ℚ², edges labelled 0 … n − 1 (the paint: each edge its own colour). A pivot O in ℚ²
  outside P's convex hull, so P spans less than a half turn from O and one slope chart covers it.
- **The read from O**: the directions are slopes relative to a reference direction outside P's span. Between consecutive
  vertex directions, the first edge met along the middle direction; the read is the sequence of (event slope, edge met
  after it), where an event is a direction at which the first edge changes. The read keeps the slopes relative to the
  first event (a turn needs a zero, R327), so it is unmoved by turning P about O and by scaling P about O.
- A vertex is **read** if its direction is an event direction where it is the vertex met (not a T-junction's far side).
- **A step**: a second pivot O' = O + b·e. Two reads, the baseline the unit and the zero of direction at both.

## Predictions (fixed now)

- **O1 (what one pivot leaves, exact).** The read's event slopes are exactly the slopes of the read vertices; no event lies
  at a direction that is not a vertex's. Counting unknowns: 2n coordinates, less the 2 the read cannot see (turn and
  scale about O), less one number per read vertex but the first: the shapes reading alike form a family of dimension
  2n − v − 1, v the number of read vertices. Checked as the nullity of the read's Jacobian at seeded polygons (exact
  rational Jacobian). Kill: any event at a non-vertex direction, or a nullity off the formula at any generic polygon.
- **O2 (what a step adds, exact).** With a step in the baseline's unit, every vertex read from both pivots is placed; one
  read from one pivot only keeps its distance along its ray free; one read from neither is free in both coordinates. The
  nullity is n₁ + 2n₀ (n₁ read from one pivot, n₀ from neither), at generic polygons and steps. Kill: off the formula
  anywhere generic.
- **O3 (where the string changes).** As O moves, the read's string (the sequence of edges, with each event's kind:
  adjacent, near-to-far jump, far-to-near jump) changes only when O crosses a line through two vertices of P (edge lines
  included). On a rational grid of pivots about each of 8 seeded polygons, every pair of grid neighbours with different
  strings has a vertex-pair line between them: 100%. Not predicted: how many cells the lines cut the plane into, nor how
  many distinct strings occur; both reported. Kill: a single neighbour pair with different strings and no line between.
- **O4 (a notch facing the pivot).** A V-notch of half-width w and depth δ cut into the side of a square that faces O,
  O on the notch's axis at distance D from the side. From O the read is the same at every δ > 0 (the apex on the axis,
  the walls' ends fixed): a facing notch is unread at any depth. A step b square to the axis reads the apex at slope
  b/(D + δ) off the axis; with directions read to a grain ε in slope, two depths δ and δ + Δ are told apart once
  Δ ≥ Δ_min with Δ_min ≈ ε(D + δ)²/b. Found by exact bisection on Δ at ε = 10⁻³, 10⁻⁴; b/D = 0.01, 0.05, 0.1;
  δ/D = 0.1, 0.5: within 10% of the formula at every point. Kill: one read distinguishes two depths, or any point off by
  more than 10%.
- **O5 (sweeping adds nothing).** Reading from k focuses in turn (k = 2, 5, 17), each a new zero, and composing the turns
  by tangent addition (s ⊕ a = (s + a)/(1 − sa)) gives every event slope relative to the first focus exactly, the same
  read as one focus; the nullity of O1 unchanged. Kill: any difference.

## Polygons

Eight seeded: four star-shaped about their centroids (12 to 40 vertices, radii varying ±40%, angles irregular), and four
not star-shaped (a U, a comb of three teeth, an L with a pocket, a spiral of one and a half turns), all on rational
coordinates. Pivots outside the convex hull, at 2 to 5 of the polygon's diameter from its centre.

## What it can and cannot say

It says, exactly, what standing in one place and tracing an irregular shape leaves unknown (one distance per vertex read,
two per vertex unread, up to scale), what one step removes, and where the read of a shape changes as the standpoint moves.
It does not say anything about eyes or any reader in nature (R1426), and claims no new mathematics: the counts are
triangulation's, the partition the aspect graph's, the resolution stereo's. The point is the sorting: tracing from one
pivot is a read (directions, no lengths), a step is parallax (places, in the step's unit), and only a step turns the one
into the other.
