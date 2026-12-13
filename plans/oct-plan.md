# OCT: the octant, the chord in three dimensions

*Plan, predictions and kills written 13 December 2026, before any script of the test and before any data (Claude; Tom:
"yes", to a plan for testing whether the chord machinery of Part 1, h + v = 1, SWD, BIT and BTL, survives the move into
three dimensions). The predictions' own arithmetic (singularity places, the deficits under the even weight) is in
`runs/oct/predict.py`, output `predict.txt`: theory, run before this plan was written, no quadrature race and no data.
Nothing above the "Runs" line is edited after a run.*

## The question

Part 1's cleanest operational results are on the line: the chord h = 1/(1 + s) with the turn's weight on it rational and
root-free (FRM, R1617), the total reached directly on it in twenty rational evaluations (SWD), the chord's rational
slots costing a bounded 0.031 bits (BIT), the loop with no transcendental call (BTL). Part 1 already names two cracks in
space: the hemisphere's median cap sits at slope √3, not 1 (SHS), and the screen's heat is (1 + s₁² + s₂²)^(−3/2), with a
root. The question here is the chord itself: does a rational, root-free chart of the sphere's directions exist, and does
the chord, h + v + v₂ = 1, remain it?

Expected, and to be tested: the chord pays a square root in odd dimensions, physical space included, and the read's
root-free chart in three dimensions is the half-slope (stereographic) chart, with Archimedes' axial share for payloads
even in the azimuth. And the line's SWD win against the round trip does not carry over in node count: the sphere's own
coordinates give an entire integrand. A reproduction under R1598 throughout; the pieces are classical (radial projection,
stereographic projection, Archimedes' hat-box theorem, Gauss–Legendre convergence by the Bernstein ellipse). The parity
statement for the simplex weight was not found in the corpus; it was not searched for outside it.

## Known beforehand

Draw's labs (R342) hold nothing on the octant, the simplex or the stereographic chart (searched for those words and
for solid angle); SHS is the corpus's own work on the sphere, and its S3 (the hat-box theorem, the median cap √3) is
taken as known.

- **The simplex weight.** A point x on the plane Σhᵢ = 1 in d dimensions, projected along its ray to the unit sphere: the
  plane's area element is √d·dh₁…dh_{d−1}, the ray meets it at cosine 1/(√d|x|), and the solid angle falls as |x|^{−(d−1)},
  so dΩ = dh₁…dh_{d−1}/(Σhᵢ²)^{d/2}. Rational and root-free in even d; a square root in odd d. In three dimensions
  dΩ = dh dv/(h² + v² + v₂²)^{3/2}, v₂ = 1 − h − v, total over the triangle π/2 (checked in `predict.txt` to 30 digits).
  The orthant totals are the sphere's area over 2^d: π/2, π/2, π²/8, π²/12, π³/64 for d = 2 … 6.
- **The half-slope chart.** t = (x, y)/(1 + z): dΩ = 4 dt₁ dt₂/(1 + t²)², rational; the front hemisphere is the unit disk,
  the octant the quarter disk; r ↔ 1/r swaps the hemispheres, the equator r = 1 the median (R1626's half-angle sweep).
  Laid in (r, q), r the radius and q the half-slope of the azimuth, ((1 − q²), 2q)/(1 + q²), the Jacobian is
  2r/(1 + q²) and the octant's total separates: ∫₀¹ 4r dr/(1 + r²)² · ∫₀¹ 2 dq/(1 + q²) = 1 · π/2. The radial factor is
  exactly 1, a rational antiderivative; the octant's total is the line's total, the plane's sweep in half-slopes.
- **Archimedes' chart.** z, the axial share, is uniform on the sphere (SHS S3): dΩ = dz · (azimuth). The total
  separates the same way, 1 · π/2, z exact with one node. A payload carrying x or y alone brings √(1 − z²); one even in
  them (z², xyz = (1 − z²)·z·(its azimuth part)) does not.
- **The cosine-weighted screen** (Lambert), ds₁ ds₂/(1 + s²)², rational, total π over the plane, median at s = 1, is the
  face's law (R1564), not the even weight on directions; it is reported, marked so, and not raced.
- **Convergence by the Bernstein ellipse.** Gauss–Legendre on an interval mapped to [−1, 1] converges as ρ^(−2n) for a
  pole or branch point on the ellipse of parameter ρ. Places (`predict.txt`):
  - spherical coordinates (θ, φ): sin θ and the payloads' cosines are entire, so faster than any geometric rate;
  - the half-slope chart in (r, q) on [0, 1]²: poles at ±i, ρ = 4.612, ρ⁻² = 0.047 a node (SWD's D½ rate);
  - the simplex chord, Duffy's collapse h = u, v = (1 − u)w: branch points of |x|⁻³ at ρ = 2.365 (u slices, the worst at
    w = ½) and 2.414 (w slices as u → 0, the line's chord poles, 1 + √2), so about 2.365⁻² = 0.179 a node, the line's
    chord rate, with a root a node;
  - Archimedes with a payload carrying √(1 − z²): an endpoint branch (1 − z)^½, so algebraic, error about n⁻³.
- **Slots under the even weight** (BIT in space). Equal shares of solid angle give log₂ K exactly. Archimedes' z-bands of
  equal height crossed with BIT's Cauchy azimuth slots, tan(jπ/2K), laid from the corner by half-angle steps (BIT B5),
  are equal solid angle with no transcendental call: deficit 0. (The half-slope chart's equal rings are the same cells:
  r² = (1 − z)/(1 + z), rational.) Archimedes' bands crossed with the chord's azimuth slots j/(K − j) cost the line's
  chord deficit: 0 at two, 0.0183 at three, 0.0237 at four azimuth slots. The simplex cut into m² equal triangles,
  exact deficits (`predict.txt`): 0.0364 bits at K = 4 (m = 2), 0.0511 at 9, 0.0640 at 16, their shares ranging 1.6 to
  2.9 to one; the limit for equal-area cells is 0.0798 bits, against the line's chord 0.0310. The weight on the simplex
  runs from 3√3 = 5.20 at its centre to 1 at its corners.

## Design

**Part A, exact mathematics, no data** (sympy, mpmath, float64).
- A1, the parity: the radial-projection Jacobian derived symbolically for d = 2 … 6; the orthant totals by quasi-Monte
  Carlo (2²⁰ Sobol points on the simplex, d ≥ 4) and by nested quadrature (d = 2, 3).
- A2, the octant's total by four routes, tensor Gauss–Legendre with n nodes a dimension, n = 1 … 40, in float64:
  spherical (θ, φ) on [0, π/2]²; the half-slope chart in (r, q) on [0, 1]²; Archimedes (z, q) on [0, 1]²; the simplex
  chord through Duffy's collapse. Scored: the first n at which the result is within 4 ulps of the float64 nearest π/2,
  and the fitted rate per node over the geometric stretch.
- A3, three payloads on the octant by the same routes: z² (exact π/6), x (π/4) and xyz (1/8, rational). Directions in
  each chart: spherical by sines and cosines; the half-slope chart by ((2t₁, 2t₂, 1 − t²)/(1 + t²)), rational; Archimedes
  by (√(1 − z²)·(azimuth pair), z); the simplex by x/|x|.
- A4, calls a node: transcendental calls and square roots counted inside the integrand, as BIT's instrument.
- A5, the separation, symbolic: ∫₀¹ 4r dr/(1 + r²)² = 1 and ∫₀¹ dz = 1 exactly (sympy), so the octant's total equals the
  line's ∫₀¹ 2 dq/(1 + q²) on both root-free charts.
- The Lambert screen's quarter-plane total, π/4, by (r, q) with r = u/(1 − u): reported, no prediction.

**Part B, measured directions.** The Fermi GBM burst catalogue (HEASARC table `fermigbrst`, every burst to the date of
the run, right ascension and declination; public NASA data; the table's sha256 recorded in the run; gamma-ray bursts are
isotropic on the sky, Briggs et al. 1996), as unit vectors in equatorial axes, fixed before the run. Each of the eight
octants is cut by the same tiling, mirrored by signs, so K_total = 8·K_oct. Tilings: E, Archimedes' bands × BIT's laid
Cauchy azimuth (K_oct = 4 as 2 × 2, 16 as 4 × 4); C, Archimedes' bands × the chord's azimuth (4 as 2 × 2, 16 as 4 × 4);
S, the simplex's m² triangles (K_oct = 4, 9, 16). Scored: log₂ K_total minus the entropy of the counts, Miller-corrected
((K − 1)/(2N ln 2)), against the exact deficit. Reported, no prediction: the catalogue's dipole |Σn|/N.

## Predictions

- **O1 (the parity).** The Jacobian is (Σhᵢ²)^(−d/2) for d = 2 … 6, and the orthant totals are π/2, π/2, π²/8, π²/12,
  π³/64 within 10⁻⁵ (nested quadrature for d = 2, 3 within 10⁻¹²).
- **O2 (the total by four routes).** Within 4 ulps of π/2: spherical by n ≤ 8; the half-slope chart and Archimedes by
  n ≤ 14, at a fitted rate 0.035 to 0.06 a node; the simplex chord by n between 18 and 28, at a fitted rate 0.15 to 0.21.
  So the order in nodes is spherical, then the root-free charts, then the chord: the line's SWD win over the round trip
  does not carry to the sphere's own coordinates.
- **O3 (the payloads).** z² and xyz: spherical by n ≤ 10, the half-slope chart and Archimedes by n ≤ 16, the simplex by
  n ≤ 30. x: spherical by n ≤ 10, the half-slope chart by n ≤ 16, the simplex by n ≤ 30; Archimedes algebraic, its
  error at n = 40 between 10⁻¹⁰ and 10⁻⁴ and its log-log slope over n = 10 … 40 within −3 ± 0.5.
- **O4 (the calls).** Per node: the half-slope chart no transcendental call and no square root, for the total and every
  payload; Archimedes none for the total, z² and xyz, one square root for x; the simplex one square root for every
  integrand, no transcendental call; spherical at least one transcendental call.
- **O5 (the separation).** Both integrals exactly 1 in sympy, no π: the octant's total is the line's.
- **O6 (the slots, on data).** Each tiling's Miller-corrected deficit within 0.01 bits of its exact value: E 0 and 0; C 0
  (K_oct = 4) and 0.0237 (16); S 0.0364, 0.0511, 0.0640. And at K_oct = 16 the order S above C above E.

**Kill KOA (Part A)** if O1 or O5 fails, or if O2's order (spherical, then the root-free charts, then the chord) fails.
**Kill KOB (Part B)** if O6 fails. O3 and O4 are each killed alone if outside their bands, and recorded so.

## What it would show

If KOA stands: the chord h + v = 1 is the read's root-free frame on the line and in every even dimension, and pays a
square root in odd ones; in space the root-free chart is the half-slope chart (and Archimedes' share for payloads even
in the azimuth), and on both the octant's total is exactly the line's, so π is paid once, at the line's total, and space
adds a rational factor. The sphere's own coordinates stay faster in nodes, with a transcendental call a node: in space
the SHV wins on calls, not on nodes. If KOB stands: on measured sky directions, equal solid-angle slots carry log₂ K, laid
with no transcendental call (Archimedes' bands and BIT's lay), and the chord's simplex costs 0.04 to 0.08 bits a read
against the line's 0.031. A reproduction and a reading; the parity statement is to be searched before anything is said
of it beyond the corpus.

## Runs

*(none yet)*
