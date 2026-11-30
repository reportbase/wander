# PTB: reading a perturbation, from one pivot, two, and more

30 Nov 2026. Tom: "R1331 and essay 36" (SPN R1342), testing R1331: "a pertibation requires a new pivot and a new thumb".

R1331, as recorded: the pivot a trace starts from cannot read its shortfall (the reach is an amount, and every direction
reads alike); a perturbation is read from a new pivot (parallax, a write kept, R1324), and its reach is a new thumb (H₂
against H₁); one pivot describes, in directions, what is star-shaped from it; irregular shapes sort as rough (modes up
to the level of detail), folded (more pivots, the visual hull, ranging a write) and rough at every scale (untested here).

## Known beforehand

- draw's RCC (`labs/recovered-circle.js`): one reader at a figure's centre, reading v/h and turning evenly, gives the
  Cauchy for every figure, and the census turns it back into the same unit circle. So one pivot reads nothing of the shape.
- draw's UDV (`labs/undoing-the-division.js`): three readers inside a figure, their lines crossing, give back the figure
  up to its size, and one agreed length gives the size. Two readers fail on the line joining them.
- draw's SMP (`labs/sampling-tests.js`): a walk along the outline at constant speed carries the arc element, √(r² + r′²).
- wander's SHG, run 2: in ln r = a₀ + f(θ) no ratio reads a₀; the modes n ≥ 1 come from ratios of radii. CFH: the visual
  hull from silhouettes contains the body, is tight where an edge grazed it, and leaves the rest open. RSH: the same in
  3D. The art gallery theorem (Chvátal 1975): ⌊n/3⌋ guards always suffice for an n-gon. Sampling and aliasing are classical.

What is new here is putting these side by side as R1331's sorting, with predictions before the run.

## Set-up

- **Star-shaped:** ln r(θ) = a₀ + τ·f(θ), f = 0.3 cos 2θ + 0.2 sin 3θ + 0.1 cos 5θ (+ 0.05 cos 10θ for Q3),
  a₀ = ln 3. P₁ at the centre; P₂ at b·(cos β, sin β), with b = 0.4 and β = 0.3. K = 64 equal directions from P₁
  (16 in Q3), 50 digits (mpmath). The readings are the directions of the points as pairs [h : v], with no reach. The line
  crossing uses cross products of the pairs and takes no angle.
- **Folded:** the U-shaped octagon (0,0), (4,0), (4,4), (2.5,4), (2.5,1), (1.5,1), (1.5,4), (0,4). Its area is 13 and
  its convex hull's 16. Its boundary is sampled at 4,000 points (exact rational segment tests). Interior pivots are taken
  from a grid of step ¼ strictly inside.

## Predictions (committed before any run)

- **Q1 (one pivot cannot read its shortfall).**
  - (a) From P₁ the readings of every outline point are the same for τ = 0 (the circle), τ = 1, τ = 2 and a₀ = ln 3 or
    ln 300: identical pairs, to 10⁻⁴⁵.
  - (b) The reaches (amounts) differ. Scaling the shape alone by k multiplies each reach by k (k = 7) and moves no reading.
  - (c) From an exterior pivot at distance 20, the two silhouette directions differ between τ = 0 and τ = 1. A pivot
    outside reads the support (the tangent lines) free and nothing inside them.
- **Q2 (a new pivot reads it; its reach is a new thumb).**
  - (a) Crossing P₁'s and P₂'s lines places every sampled point at r/b, to 10⁻⁴⁵, in units of the baseline.
  - (b) The Fourier coefficients of ln(r/b) over the K directions give f's coefficients for n ≥ 1, to 10⁻⁴⁰.
  - (c) The mean is a₀ − ln b: the new thumb is b, and a₀ is had only in it.
  - (d) H₁ (P₁'s thumb, 1, 10 or 10⁻³) enters nothing that is recovered. Stating the shape in H₁ needs b/H₁, an amount
    carried in.
  - (e) Scaling the world (the shape and b together, k = 7 and 10⁻³) moves no recovered value. Scaling the shape alone
    moves the mean by ln k and no mode.
- **Q3 (rough: modes up to the level of detail).** With K = 16 and the mode at n = 10 added, the recovered coefficients
  of n = 1 … 7 equal the true ones except n = 6 (= 16 − 10), which gains cos 10θ's 0.05. That is aliasing, to 10⁻⁴⁰.
  Classical; this states where the level of detail stops a read.
- **Q4 (folded: more pivots, and a write or the convex hull).**
  - (a) No interior pivot of the grid sees the whole U boundary: the largest fraction seen is under 1. The U has no
    kernel, since its two inner slot walls face each other across the outside.
  - (b) Some pair of grid pivots sees all of it (Chvátal: ⌊8/3⌋ = 2), to the sampling's 10⁻³.
  - (c) Parallax places a point only where two pivots see it. The best pair leaves part of the boundary seen by only one
    of them, so the share seen by both is under 1. The least number of grid pivots for which every sample is seen by at
    least two is at least 3 and at most 4.
  - (d) From N pivots evenly on a circle of radius 20 about (2, 2), the silhouettes' intersection (the visual hull) has
    area falling toward 16, the convex hull's. At N = 360 it is within 1% of 16 and more than 15. It never reaches 13: the
    slot, 3, is open to silhouettes from every pivot outside.
  - (e) Every fraction is unchanged when the U and its pivots are scaled together (k = 7).

Kill: any clause outside its bound. Q1, Q2 and Q3 are identities of the construction and can fail only by a slip. Q4 is
a count.

## Runs

(below this line, written after the run)

### Run 1 (`runs/ptb/ptb.py`, output `runs/ptb/ptb-run1.txt`), 30 November: Q1 (a), (b), Q2, Q3, Q4 not killed; Q1 (c) killed by my code

- **Q1 (a), (b) not killed.** From the centre the readings of every outline point are the same pairs for τ = 0, 1, 2
  and a₀ = ln 3, ln 300, to 2.7·10⁻⁵¹. The reaches differ by up to 1.68 between τ = 0 and τ = 1, and the shape × 7
  multiplies every reach by 7 (to 4·10⁻⁵⁰) and moves no reading.
- **Q1 (c) killed, by my code.** The pivot stood at (20, 0), so its silhouette directions point along −x. I measured
  them with atan2, whose cut lies at ±π: both shapes gave −π and +π, "differing" by 2·10⁻⁴⁶. The measure was wrong,
  not the shape. TWS run 1 made the same mistake with atan2's cut.
- **Q2 not killed.** Crossing P₁'s and P₂'s pairs places every point at r/b to 1.2·10⁻⁴⁷. The modes n ≥ 1 give
  f's 0.3, 0.2 and 0.1 to 10⁻⁴⁹. The mean is a₀ − ln b to 3·10⁻⁵⁰. H₁ is no argument of the recovery. Scaling the world
  (k = 7, 10⁻³) moves nothing (2.9·10⁻⁴⁷); scaling the shape alone moves the mean by ln k and no mode (4·10⁻⁴⁹).
- **Q3 not killed.** At K = 16 the recovered c₆ is 0.05, the cos 10θ moved to 16 − 10. Every other coefficient up to
  n = 7 is f's, to 3.4·10⁻⁵⁰.
- **Q4 not killed.**
  - (a) The most any one grid pivot sees is 0.700 of the boundary, from (5/4, 1/4).
  - (b) 2,025 pairs of the 165 grid pivots see all of it, e.g. (¼, ¼) with (11/4, ¼), one at the foot of each arm.
  - (c) The largest share any pair sees together is 0.693; among the pairs that see everything, at most 0.400. No
    triple leaves every sample seen by two. A quadruple does: (¼, ¼), (¼, ½), (11/4, ¼), (11/4, ½), two pivots a step
    apart at the foot of each arm. So the least number is 4, at the top of the predicted bound.
  - (d) The visual hull's area is 22.20 from 3 pivots, 16.006 from 8, 16.006 from 36 and 16.0058 from 360: within
    0.04% of the convex hull's 16, and never near the U's 13.
  - (e) Scaled by 7 with its pivots, the visibility is exactly the same at every pivot checked.

Post hoc: a pivot does not need to be in what it sees. The best single pivot sits under the slot and sees 0.7 of the
boundary. Placing every point takes two pivots in each arm: in the U, parallax needs a baseline inside each fold.

### Run 2, predictions (committed before the run)

- **Q1 (c′).** The silhouette directions from the pivot at (20, 0) are measured as turns from that pivot's direction to
  the centre, which keeps the cut behind the pivot. They differ between τ = 0 and τ = 1 by more than 10⁻³ rad on at
  least one side. For τ = 0 the two half-angles are equal, ± arcsin(3/20), to 10⁻²⁰.

### Run 2 (`runs/ptb/ptb.py --q1c`, output `runs/ptb/ptb-run2.txt`), 30 November: Q1 (c′) not killed

Measured as turns from the pivot's line to the centre, the circle's silhouette sits at ± 0.15057, which is
± arcsin(3/20) to 5·10⁻⁵¹. The perturbed shape's sits at −0.12840 and +0.14656. The two differ by up to 0.0222 rad,
and the perturbed one is lopsided. A pivot outside reads the tangent lines free, and they move with the perturbation,
but they give nothing of what lies between them.

## Reading the runs

R1331 holds as tested:
- From the pivot a trace starts from, every star-shaped perturbation reads the same pairs; only the reaches, amounts,
  carry it.
- A second pivot crossing its pairs with the first's places every point, the perturbation's modes exact, in the
  baseline b, the new thumb. The first thumb H₁ enters nothing, so stating the shape in H₁ needs b/H₁ carried in.
- Rough: K directions hold the modes below K/2, and above that they fold in.
- Folded: no pivot sees a fold whole. Two pivots can see everything, but placing it took four here, two in each arm.
  Silhouettes from outside give the convex hull and leave the fold open.

All of it is classical (triangulation, sampling, art galleries, visual hulls); the sorting by pivot, thumb and write is R1331's.
"Rough at every scale" stays untested.
