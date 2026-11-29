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
