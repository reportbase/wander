# QFC: the quadratic face

*10 December 2026. SHF (run 1) left one thing underived (Y6): why the paint is a tensor; the coupling takes the
reader's direction twice, and no face tried was quadratic. Tom: "Proceed". Predictions below are written before any
script is written or run.*

## What is known beforehand

- The spin-½ face (1 + n·u)/2 = cos²(θ/2) = 1/(1 + t²) in the stereographic slope t (SML); balanced sets cancel it
  (SML P5, SHF Y2). The spin-j coherent-state overlap is |⟨n|u⟩|² = ((1 + n·u)/2)^{2j} (Radcliffe 1971; Arecchi,
  Courtens, Gilmore and Thomas 1972): spin 1 gives the quadratic face.
- A polynomial of degree t in the direction averages exactly over a finite set of directions when the set is a spherical
  t-design (Delsarte, Goethals and Seidel 1977). The antipodal pair is a 1-design, the tetrahedron a 2-design, the
  octahedron and cube 3-designs, the icosahedron and dodecahedron 5-designs.
- Linearized general relativity: a point mass moving at 4-velocity u_s has h̄_μν = 4M u_μ u_ν / r′, r′ its rest-frame
  distance. Light passing a moving mass is bent by (4M/b)·γ(1 − v_z), v_z the mass's velocity along the ray (Pyne and
  Birkinshaw 1993; Kopeikin and Schäfer 1999; Wucknitz and Sperhake 2004). Known.
- SHF Y3: for a null reader h_μν k k = h̄_μν k k; TNS and SHF: static bends 4M/b (tensor), 0 (Nordström).

## Predictions

- **Q1, the spin-j face in slopes.** ((1 + n·u)/2)^{2j} = 1/(1 + t²)^{2j} exactly, t = tan(θ/2); every power a rational
  function of t, no π. Exact (sympy) for j = ½, 1, 3/2, 2, 3.
- **Q2, how many faces a face needs to go faceless.** Σᵢ ((1 + nᵢ·u)/2)^{2j} is the same in every direction u exactly
  when the set is a 2j-design. Predicted table (✓ faceless, ✗ a residue):

  | face | pair | tetrahedron | octahedron | cube | icosahedron | dodecahedron |
  | --- | --- | --- | --- | --- | --- | --- |
  | j = ½ (degree 1) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
  | j = 1 (degree 2) | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |
  | j = 3/2 (degree 3) | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ |
  | j = 2 (degree 4) | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ |
  | j = 3 (degree 6) | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |

  Where faceless, the constant is N times the face's mean over all directions, 1/(2j + 1). Exact (sympy, the sum
  expanded as a polynomial in u on the sphere). Reading (marked): the higher the face, the more faces a composite needs
  before its take has no facing (R1621).
- **Q3, the tensor's coupling is a quadratic face.** For a null reader k = (1, u), the tensor paint of a point mass
  moving at u_s couples as h_μν k k = 4M (u_s·k)²/r′, the source's 4-velocity dotted with light's direction, twice:
  the trace part drops out. For a mass moving at speed v along m, (u_s·k)² = γ²(1 − v m·u)², the Doppler factor squared.
  Bends, exact (sympy, the ray (t, b, 0, t)):
  - mass at rest: 4M/b;
  - mass moving along the ray (m = z): (4M/b)·γ(1 − v) = (4M/b)·√((1 − v)/(1 + v));
  - mass moving across the ray, along y: (4M/b)·γ.
  Both equal (4M/b)·γ(1 − v_z), the known formula. Reading (marked): the longitudinal factor √((1 − v)/(1 + v)) is
  √(h/v) on the boost chord (HYP, h = (1 − v)/2), e^{−w} for the rapidity w = ½ ln(v/h) (RAP).
- **Q4, the scalar is blind to light whatever the source does.** Nordström's field is conformally flat, h_μν ∝ η_μν, so
  h_μν k k = 0 for every null k and every motion of the source: no bend at all. Exact.
- **Q5, stated, not tested.** What this finds is the quadratic face on the source's side: the stress of a mass is its
  4-velocity taken twice, and light reads it as (u_s·k)². It does not derive that the smallest things' faces are
  quadratic, nor connect Q2's spin-1 face to the graviton's spin 2; equal fall and the nonlinear part stay out of reach.
- Kill **KQ**: any entry of Q2's table, Q1, Q3 or Q4 fails in exact arithmetic.

## Runs

(Results below this line.)

**Run 1** (10 Dec 2026; `runs/qfc/qfc.py` → `qfc.txt`, sympy exact, about 10 min, nearly all of it Q2's icosahedron and
dodecahedron in Q(√3, √5)). Not killed. Two faults in the checks on the way, the prediction unchanged: first, sympy could not
decide zero in its general domain when reducing Q2's sums on the sphere (it threw; the reduction now substitutes
u_z² = 1 − u_x² − u_y² and works over Q(√3, √5), where zero is decidable); then Q3 printed false because the speed v was
declared only positive, so sympy left the moving cases' integrals unevaluated and could not simplify √((1 − v)/(1 + v))
(kept as `qfc_first.txt`). Q3 now holds the speed in a rational chart, v = (1 − q²)/(1 + q²), γ = (1 + q²)/(2q),
γ(1 − v) = q, and takes the coupling's coefficient apart from the rest-frame distance.
- **Q1 holds.** ((1 + cos θ)/2)^{2j} = 1/(1 + t²)^{2j} for j = ½, 1, 3/2, 2, 3; no π.
- **Q2 holds.** The table as predicted, every cell: j = ½ all six faceless; j = 1 all but the pair; j = 3/2 the octahedron,
  cube, icosahedron, dodecahedron; j = 2 the icosahedron and dodecahedron only; j = 3 none. Faceless at N/(2j + 1).
- **Q3 holds.** (u_s·k)² = 1, q², ((1 + q²)/(2q))² for the mass at rest, moving along the ray, across it; bends 4M/b,
  (4M/b)q, (4M/b)(1 + q²)/(2q), each (4M/b)γ(1 − v_z). The longitudinal factor q = γ(1 − v) = √((1 − v)/(1 + v)) =
  √(h/v) on the boost chord = e^{−w}.
- **Q4 holds.** Nordström: h_μν k k = 0 and no bend in all three cases.
- **Q5 stated.**
