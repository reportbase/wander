# GMD: the geometric median, a take with no falloff

*Plan written 5 December 2026, before any code. SPN R1486. Tom: "Yes", to running the geometric median against the
centroid, from a pasted list of classical results (Claude's assessment: the geometric median is a take, not a read).*

## What is tested

The centroid of points xᵢ balances the displacements, Σ(x − xᵢ) = 0. The geometric median (Fermat–Torricelli–Weber)
balances their unit directions, Σ(x − xᵢ)/‖x − xᵢ‖ = 0. That is a sum over every direction round x, both hemispheres,
with no face: a take (D2, R1435) whose pull per point does not fall with distance.
- The centroid is the same balance with a pull that grows as the distance.
- Gravity's balance point is the one with a pull that falls as 1/r².

The read's own median is an order statistic of directions in one hemisphere. In one dimension the take with no falloff
counts the points on each side, so the two coincide; in the plane they need not.

What the run can show:
- the invariance that makes the geometric median "directions only";
- that this invariance is tied to the standpoint;
- where the take and the order statistic agree and part.

## Method

Seeded point sets in the plane (n = 3, 5, 7, 12; 200 sets each, coordinates uniform in [−1, 1]²). The geometric median
is found by Weiszfeld's iteration with mpmath at 50 digits, run until the step is under 10⁻⁴⁵. Sets where the median
lands on a data point are counted and set aside.

## Predictions (fixed now)

- **G1 (directions only, from the median).** Move one point xᵢ along its ray from the median m, to m + λ(xᵢ − m), with
  λ = 10⁻¹, 10, 10³ and 10⁹. The median does not move: ‖m′ − m‖ < 10⁻⁴⁰ in every set and every λ.
- **G2 (the centroid moves).** In the same moves the centroid moves by exactly (λ − 1)(xᵢ − m)/n, to 10⁻⁴⁰.
- **G3 (tied to the standpoint).** The same move made along the point's ray from the centroid instead of from m, with
  λ = 10, moves the median by more than 10⁻³ in at least 95% of sets.
- **G4 (one family of takes).** The balance Σ(x − xᵢ)·‖x − xᵢ‖^(k−1) = 0 is the centroid at k = 1 and the geometric
  median at k = 0. An identity, stated so the sorting is on the record.
- **G5 (scaling).** Scaling every point by c about the median leaves the median fixed. Scaling about the origin moves it
  to c·m. Both hold to 10⁻⁴⁰. The median is a place, an amount in the frame, not a read: it moves with the world.
- **G6 (one dimension: the take is the order statistic).** On the line, for odd n, the minimiser of Σ|x − xᵢ| is the
  ordinary median, exactly (seeded, n = 3 … 21, 200 sets each, rational points).
- **G7 (the plane: the take is not the read's order).** In the plane, take the halfspace depth of the geometric median:
  the fewest points in any closed half-plane whose edge passes through it. Its depth is below ⌈n/2⌉ in at least 20% of
  the n = 7 sets. A point of depth ⌈n/2⌉, which would split every line through it as an order median does, generally
  does not exist in the plane, and the geometric median does not seek one.

**Kill conditions:** each prediction is killed by its own number.

Known beforehand:
- G1, G2, G4 and G5 follow from the balance condition and convexity (classical: Weiszfeld 1937; Kuhn 1973). They are
  checks, not discoveries.
- The geometric median has no closed form in radicals for five or more points (Bajaj 1988); this is cited, not tested.
- G7's 20% is a guess.

## Runs
