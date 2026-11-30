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
