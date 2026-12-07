# RG3: a three-dimensional Regge hinge without angles

7 December 2026. Tom: "1 2", to Claude's two next steps after RGH (`plans/rgh-plan.md`, SPN R1533): 3D hinges, and a
prior-work search. This is the first. Predictions are committed before the run.

## The construction

In three-dimensional Regge calculus curvature sits on an edge e: tetrahedra share it, and its deficit is 2π less the sum
of their dihedral angles at e. The usual route takes each dihedral by arccos from the lengths (Cayley–Menger).

Kept without angles. In a tetrahedron with e and the two other edges a, b leaving one end of e, the dihedral angle φ at e
is the angle between the parts of a and b square to e, and

  z = (e·e)(a·b) − (e·a)(e·b) + i·|e|·det(e, a, b)

has argument φ (classical: the real part is (e×a)·(e×b), the imaginary part (e×a)×(e×b) projected on ê; det = 6V).
The product ∏ z_k round the edge has argument Σφ, so the deficit is read from the pair and a count of quarter turns, as in
RGH. Flat (Σφ = 2π): the product is a positive real after four quarter turns.

What this needs:
- With rational vertex coordinates in each tetrahedron's own frame, the dot products and det are rational, and the one
  irrational is |e| = √D, D = e·e, **the same for every tetrahedron round the edge** (they share it). So every factor and
  the product lie in Q(√D): exact pairs of fractions, no numeric root, no trig.
- From the lengths alone, the dot products are rational (polarization) and |e|·det = √(36V²D): one radicand per
  tetrahedron. When a tetrahedron cannot be given rational coordinates (36V² not a rational square, e.g. the regular one),
  that radicand is a new square class, and the product lives in a field with one more root per such class.

## Predictions (committed before the run)

Q1. Coordinates, flat edge. Edge from (0,0,0) to (0,0,1); eight tetrahedra (0, H, P_k, P_{k+1}), P_k on a circle at
    azimuths stepped by α (tan(α/2) = 1/2, cos 3/5) four times and β (tan(β/2) = 1/3, cos 4/5) four times, α + β = 90°.
    The product is a positive rational after exactly four quarter turns; zero trig, zero roots (D = 1 here).
Q2. Coordinates, curved edges: three of each step (Σφ = 270°): the product is a negative multiple of i (X = 0) after
    three quarter turns, deficit exactly 90°. Five α and four β (Σφ = 360° + α, an excess, negative deficit) and other
    mixes: sign of the deficit from the count, 2·(quarter turns) and the pair against 2π − Σ arccos to 10⁻¹⁴.
Q3. Frames. (a) Each tetrahedron of Q1 and Q2 given its own random rational rotation (Cayley's rational rotation
    matrices) and rational translation: D stays 1; the product's argument (the pair up to a positive rational factor, and
    the quarter-turn count) exactly as in Q1 and Q2. (b) A tilted edge, e = (1, 1, 2), D = 6, not a square: eight points
    P_k = x_k·u + y_k·w with rational (x_k, y_k) going once round e (u = (1, −1, 0), w = e × u, square to e), the
    tetrahedra (0, e, P_k, P_{k+1}) a flat star round e. Every factor in Q(√6) as an exact pair of fractions; the product a
    positive rational after four quarter turns; zero trig, zero numeric roots.
Q4. Lengths only. The same hinges from squared lengths alone (Cayley–Menger for 36V²): every radicand 36V²D is D times a
    rational square (rational-coordinate tetrahedra have rational V), so one square class, and the product equals Q3's
    to 10⁻⁴⁰ (50 digits).
Q5. Five regular tetrahedra of edge 1 round an edge (the classical near-flat case, Σφ = 5·arccos(1/3) ≈ 352.6°): each
    factor 1/2·… with radicand class 2 (36V² = 1/2), all five the same class; the product has X > 0, Y < 0 after three
    quarter turns (an arg just under a full turn), deficit 2π − 5·arccos(1/3) ≈ 0.1284 rad to 10⁻⁴⁰. Replacing one
    regular tetrahedron by a rational-coordinate one sharing the edge (if one fits) gives two square classes; otherwise
    noted as not built.
Q6. Scale: every length × k: each factor × k⁴ (a positive real), every argument unchanged. (An identity.)

Kill: any of Q1–Q5 failing as stated. Where π enters: the deficit as an angle, Regge's action Σ|e|·ε_e and its variation,
and the comparisons. A curved 3D geometry (a Schwarzschild spatial slice in tetrahedra) not tried here.

## Runs

(below, as they come out; nothing above this line edited after the run)

### Run 1 (7 December 2026; `python3 runs/rg3/rg3.py`, 0.1 s)

Q4 printed False and Q2 reported 11 trigonometric calls, both by my code, not the geometry: with D = 1 my number type
folds √1 into the rational part, so Q4's check read the wrong component; and Q2's count included the comparison's own
mpmath calls (arccos and the angle for the check). Neither prediction is decided by run 1 in its letter: Q4 killed by my
code, Q2's count void. Everything else as in run 1b.

### Run 1b (the checks fixed: Q4 compares (|e|·det)² with e·e·36V²; Q2 counts calls inside the hinge only)

Nothing killed.

- **Q1, not killed.** Eight tetrahedra round the edge (four α, four β): the product is the positive rational 1 after
  exactly four quarter turns. Zero trigonometric calls, zero roots.
- **Q2, not killed.** Three of each: the product after three quarter turns with B = 0, the −i direction, deficit exactly
  90°. 42 mixes against 2π − Σ arccos (50 digits): worst 2.1·10⁻⁵⁰; zero trigonometric calls in the hinges. Five α and
  four β: four quarter turns past a full one, deficit −0.927 (an excess, as predicted).
- **Q3, not killed.** (a) Each tetrahedron in its own random rational frame (Cayley rotations, rational translations):
  every argument identical to the axis frame, quarter turns and B/A exactly. (b) The tilted edge (1, 1, 2), D = 6: every
  factor an exact pair in Q(√6), the product the positive rational 7900913664000000 after four quarter turns; zero
  trigonometric calls, zero numeric roots.
- **Q4, not killed.** From squared lengths alone (Gram determinant = 36V²): every 36V² a rational square, so one square
  class (D), and the lengths route equals the coordinate route exactly, factor by factor.
- **Q5, not killed.** Five regular tetrahedra: each factor 1/4 + i·(1/2)√2, the product (11/512)√2 + i·241/1024 after
  three quarter turns (in the plain chart X > 0, Y < 0, an argument just short of a full turn), deficit 0.128388220476 =
  2π − 5·arccos(1/3) to 50 digits. The mixed case (one regular tetrahedron with rational-coordinate ones) not built.
- **Q6, not killed** (an identity): every factor × k⁴ under lengths × k.

What it shows: a 3D Regge edge's deficit, its sign and its branch are held exactly by one complex factor a tetrahedron,
(e·e)(a·b) − (e·a)(e·b) + i·|e|·det(e, a, b), and a count of quarter turns. With rational coordinates the only irrational
is the hinge edge's own length, √(e·e), shared by every tetrahedron round it, so the hinge is exact in Q(√(e·e)); from
lengths alone each tetrahedron brings √(36V²), rational exactly when the tetrahedron has rational coordinates, a new
square class otherwise (the regular tetrahedron's √2). π enters with the deficit as an angle and Regge's action
Σ|e|·ε_e. Not tried: a curved 3D geometry (a Schwarzschild slice in tetrahedra), the mixed square-class case.
