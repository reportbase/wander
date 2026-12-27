# GSH: gravity's sum in shares of directions, without π

29 Nov 2026. SPN R1301. Tom: "Gravity has a way of adding the mass from all directions, from your perspective"; "it
knows this in real time, it does not use pi to calculate it. That is our dhv explanation."; "unlike observation, you
don't have a vantage to gravity. It's surrounds you continuously"; "It feels like there must be a simplification like we
did with ehulers identity, without pi and e."; "Yes, write the plan and run the test".

## The question

Euler's identity e^(iπ) = −1 has a form with no π and no e: w(s)·w(1/s) = −1 with w(s) = (1 + is)/(1 − is), slopes
joined by (s + a)/(1 − sa), the half turn the join that reaches the horizon (R848, R1031). Does Gauss's law for gravity,
∮ g·dA = −4πG·M, have the same kind of form?

Newton's law, G·m/r² along the direction, has no π. The flux of one point mass's field through a surface is G·m·Ω, Ω
the solid angle the surface fills seen from the mass, so π enters only when Ω is counted against the whole sphere (4π).
The claim to test: Ω never needs to be a number at all. Its half-slope t = tan(Ω/2) is given by the corners of a
triangle of directions (Van Oosterom and Strackee 1983):

  t = a·(b × c) / ( |a||b||c| + (a·b)|c| + (a·c)|b| + (b·c)|a| ),

rational in the corners and their three distances (the one root, R793's √(1 + s²), the distance itself). Triangles join
by adding their solid angles, so their half-slopes join by tangent addition, kept as the pair w = D + iN (a Gaussian
integer when the corners have whole coordinates and whole distances) and multiplied. Then:

- a closed surface around the mass is the join that comes home after passing the horizon twice (Ω = 4π, half-angle
  2π): the product of the w's is a positive real number, with one wrap;
- a closed surface not around it comes home with no wrap (Ω = 0);
- a cap whose rim lies in a plane through the mass is the join that reaches the horizon (Ω = 2π, half-angle π): the
  product is a negative real number, Euler's −1. "A plane takes half."

No π, no e, no angle and no trigonometric call in any of it: only sums, products and the corners' distances.

## Known beforehand

- Van Oosterom and Strackee 1983, the triangle formula; used before in HOL (`runs/hol/`), so the formula is not new to the
  corpus. Gauss's law; Heaviside's rationalized units (the 4π moved between the field law and the point law). Girard
  (a spherical triangle's area its excess).
- Euler's family in slopes (R848), BLD (reads composed in Gaussian integers pass the horizon at the angle's count).
- What the run can and cannot show: P1–P3 and P5 follow from the formula being exact and from solid angles adding, so a
  pass checks my code and the claim of rationality, not new mathematics. P4 can fail as a measurement (quadrature of the
  field with no π). P6 can fail as a claim (that the distances are the only root).

## Set-up

Points with whole coordinates and whole distances from the origin (Pythagorean quadruples, |x|, |y|, |z| ≤ 30),
seeded draws (seed 1301). The mass at the origin. Everything in Python integers and `fractions.Fraction`, except P4.

## Predictions (committed before any run)

- **P1.** 200 seeded tetrahedra with such corners containing the origin, faces oriented outward: the product of the four
  w's is a positive real number (imaginary part exactly 0, real part > 0) with exactly one wrap past the horizon. Also an
  irregular octahedron with vertices on the axes at distances 3, 5, 7, 9, 11, 13.
- **P2.** 200 seeded tetrahedra not containing the origin: product a positive real number, no wrap.
- **P3.** Fans from an apex with whole distance over a polygon of whole-distance points in the plane z = 0 encircling the
  origin (20 seeded, apex above and below): product a negative real number (imaginary part exactly 0, real part < 0).
  The octahedron's four upper faces likewise.
- **P4.** For 50 seeded triangles, the flux of the field m·r̂/r² (G = m = 1, written with no π) through the triangle,
  by Gauss–Legendre quadrature over the flat triangle (order 40, subdivided four times), gives tan(flux/2) equal to the
  formula's N/D within 10⁻¹⁰ relative. Kill: any triangle off by more.
- **P5.** Two triangulations of the same closed surface (each tetrahedron's faces, then each face split at a whole-distance
  point inside it where one exists, else the octahedron split by its two diagonals of a face pair): the two products
  have the same direction (N₁·D₂ = N₂·D₁ exactly, same signs).
- **P6.** With one corner at a point whose distance is not whole ((1, 1, 1), distance √3) the half-slope is not rational
  (sympy: not a rational number). With all three distances whole it is always rational. So the root the share needs is
  each corner's distance and nothing else.

Kill conditions: any one tetrahedron, fan or triangle that fails its prediction kills it.

## Runs

(below this line, written after the run)

### Run 1 (`runs/gsh/gsh.py`, output `runs/gsh/gsh-run1.txt`; 3 s)

3,900 points with whole coordinates and whole distance (224 in the plane z = 0).

- **P1 not killed.** 200 tetrahedra around the mass and the irregular octahedron (3, 5, 7, 9, 11, 13): every product a
  positive real number, imaginary part exactly 0, one wrap. Gauss's law, "all", as a join of whole-number pairs.
- **P2 not killed.** 200 tetrahedra not around it: positive real, no wrap.
- **P3 killed by my code.** The run printed KILLED, 20 of 20 caps failing. Read afterwards: every cap's product is a
  negative real number with imaginary part exactly 0, which is P3 as written; the code also required no wrap, a clause
  not in the prediction, and it oriented the caps' faces toward the mass, so each came out at half-angle −π, one wrap
  backward (all 20, checked). The octahedron's four upper faces gave exactly −1, no wrap. By the plan's letter P3 holds;
  the run's verdict stands as recorded.
- **P4 killed by my quadrature.** Worst 1.95·10⁻⁸ against my 10⁻¹⁰. Suspected: triangles nearly edge-on to the mass, where
  r̂·n/r² varies sharply and a fixed subdivision is too coarse. Not checked before run 2.
- **P5 not killed.** 200 spatial quads split by either diagonal: the two products point the same way, exactly.
- **P6 not killed.** A corner at distance √3 gives the half-slope (1610 − 1403√3)/6263, not rational.

### Run 2 predictions (committed before run 2)

- **P3′.** The same 20 caps with faces oriented away from the mass (normals pointing out of the cap's side), and the
  octahedron's upper half: product a negative real number, imaginary part exactly 0, no wrap (half-angle +π). The lower
  caps with faces oriented away from the mass likewise.
- **P4′.** The same 50 triangles, quadrature refined adaptively: each triangle subdivided until two successive levels
  agree to 10⁻¹³ (40-point Gauss–Legendre on the Duffy square, at most depth 9). Worst deviation from the half-slope
  below 10⁻¹⁰. Also reported: the worst triangle's distance of its plane from the mass over its size.

### Run 2 (`runs/gsh/gsh2.py`, output `runs/gsh/gsh-run2.txt`; under a second)

Run 1's script with the two changes named, the same seeded draws.

- **P3′ not killed.** All 20 caps (10 above, 10 below) oriented away from the mass and the octahedron's upper half: the
  product exactly a negative real number, imaginary part 0, no wrap.
- **P4′ not killed.** Worst 5.6·10⁻¹⁵ over the 50 triangles, deepest refinement 5 levels; the worst triangle's plane is
  0.035 of its size from the mass (nearly edge-on, as suspected). The flux of m·r̂/r², written and integrated with no π,
  is the angle whose half-slope is the formula's N/D.

### What the two runs show

1. **Gauss's law with no π.** A point mass's pull through any surface is fixed by a joining of whole-number pairs
   w = D + iN, one per triangle of the surface, multiplied (tangent addition of half-slopes kept as a pair). A closed
   surface around the mass gives a positive real number after one wrap; one not around it gives a positive real number
   with none; a cap on a plane through the mass gives a negative real number. "All", "none" and "half" are the three
   endings of one join, as +1, i and −1 are the endings of Euler's family: the 4πG of Gauss's law is the DHV's name for
   the first ending, the "half" of R1300's plane the third.
2. **The one root is the distance.** With whole coordinates and whole distances every number is a whole number; one
   corner at an irrational distance makes the half-slope irrational. So the share of a mass's pull a patch takes needs
   the corners and their distances, and nothing else: no angle, no π, no trigonometric call (R793's one square root).
3. **The flux is that angle.** Quadrature of Newton's field, which has no π, gives the angle whose half-slope the
   formula names (P4′), so the π in "4πG" enters only when the angle is counted against the whole sphere.
4. **What is classical.** Van Oosterom and Strackee's formula, Gauss's law, solid angles adding, and Heaviside's
   rationalized units are known; given the formula, P1–P3 and P5 follow, and the runs check my code and the claim of
   rationality. What we did not find stated is the reading: Gauss's law as a join of rational half-slopes that comes
   home, set beside Euler's identity as a join of slopes that reaches the horizon.
5. **What it does not show.** Nothing about how gravity does the sum; the joins are our account of it, and only a point
   mass (or a sum of them) is checked. A continuous body adds the same way mass by mass.

### Run 3 predictions (committed before run 3; Tom: "1 2 3", the third step: a body, not one point)

A body made of point masses: the 27 points of a 3 × 3 × 3 cube lattice centred at (½, ⅓, ¼) with spacing 1 (each mass
1), and a closed surface, the irregular octahedron of run 1 scaled by 0.5 (vertices at ±1.5, ±2.5, ±3.5, ±4.5, ±5.5,
±6.5 on the axes), so some masses are inside and some outside. The corners' distances from a mass are no longer whole,
so each join is done in mpmath at 60 digits, the pair's real and imaginary parts compared with 10⁻⁴⁰.

- **Q1.** For every mass, the join of the eight faces' pairs ends a positive real number, with one wrap where the mass
  is inside the octahedron and none where it is outside (inside decided by exact rational tests, not by the join).
- **Q2.** The count of "all" endings equals the number of masses inside, and the flux of the summed field through the
  octahedron by quadrature (each face as in run 2's P4′, the 27 fields summed, no π in the code) equals 4π times
  that count to 10⁻⁹. (4π here only in the check's last line, the count converted to steradians to compare.)
- **Q3.** A mass placed on a face (the centroid of a face, by exact rationals) ends the join at half: a negative real
  number (half-angle π), to 10⁻⁴⁰.

My expectation, stated before: all pass; the joins add mass by mass, so a body adds nothing new (said in R1301's reply).

### Run 3 (`runs/gsh/gsh3.py`, output `runs/gsh/gsh-run3.txt`; 9 s)

- **Q1 not killed.** 27 masses, 18 inside by the exact test; every join ends a positive real number, with one wrap for
  the 18 inside and none for the 9 outside.
- **Q2 not killed.** 18 "all" endings; the summed field's flux through the octahedron by quadrature, 226.194671058465,
  equals 4π × 18 to the double's last place.
- **Q3 not killed.** At a face's centroid the face it sits on subtends nothing (its pair N = 0 and drops out), and the
  other seven faces join to −1 (imaginary part 10⁻⁶¹): half.

As expected, a body adds nothing new: the joins add mass by mass, each mass's ending "all", "none" or "half" by where it
sits, and the flux counts the masses inside.

*27 December 2026, from the physics paper's cold reading (`plans/physics-cold-6.md`, `runs/physics-cold/sixth.py`): what
the runs join with no π is Gauss's total through a closed surface, all or none for each mass, and not the pull at a
place, which is a sum over the directions there (R1917). So "4πG is the DHV's name for the first ending", in "What the
two runs show", is of that total alone. A cap ends at half where its rim goes round the mass in the plane through it, as
the runs' caps do; beside the mass it ends at none. The runs and their verdicts stand.*
