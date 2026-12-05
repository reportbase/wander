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

### Run 1 (5 Dec 2026; `runs/gmd/gmd.py`, output `runs/gmd/run1.txt`, 60 digits, 5½ min): G3 killed at n = 12 by my threshold, the rest not killed

Sets whose median fell on a data point were set aside: 79, 46, 25 and 25 of 200 at n = 3, 5, 7 and 12 (at n = 3, a
triangle with an angle of 120° or more).
- **G1 not killed.** After each move along the ray from the median (λ = 10⁻¹ … 10⁹), the old median still balances,
  with residual at most 1.9·10⁻⁴⁵. A fresh solve at λ = 10 returns to it.
- **G2 not killed.** The centroid moves by exactly (λ − 1)(xᵢ − m)/n, to 10⁻⁵².
- **G3 killed at n = 12 by my threshold.** The same move along the ray from the centroid moves the median by more than
  10⁻³ in 121/121, 152/154, 167/175 and 163/175 sets (100, 98.7, 95.4 and 93.1%), against my 95%.
  - Post hoc: where the centroid's ray to a point nearly lines up with the median's, the move is small.
  - The invariance is tied to the median's own rays; it holds from no other point.
- **G4:** an identity, as stated.
- **G5 not killed.** Scaling by 7 about the median leaves it, and about the origin carries it to 7m (residual
  1.9·10⁻⁴⁵).
- **G6 not killed.** On the line the minimiser of Σ|x − xᵢ| is the order median exactly, in 2,000 rational sets,
  n = 3 … 21.
- **G7 not killed.** At n = 7 the geometric median's halfspace depth is below 4 in 170 of 170 sets, against my 20%.
  - Post hoc: a point of depth ⌈n/2⌉ is rare in the plane; none of these sets had one.

**What stands.**
- The geometric median is "directions only" in the exact sense: every distance from the median cancels, so pushing a
  point any distance along its ray from the median moves nothing.
- That makes it a take with no falloff: a faceless sum of unit directions over both hemispheres, balanced at a place.
  It is not a read's order statistic. It is a place in the frame, carried by scaling (G5), an amount, as the centroid
  is.
- The centroid (pull ∝ r), the geometric median (pull ∝ 1) and gravity's balance point (pull ∝ 1/r²) are one family of
  takes.
- Only on the line does the take with no falloff become the order median, because there a unit direction is a sign and
  the sum of signs is a count (G6). In the plane the two part (G7).
- Classical (Weiszfeld 1937; Kuhn 1973; Bajaj 1988: no closed form in radicals for five or more points); the sorting is
  ours.
