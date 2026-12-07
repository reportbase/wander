# RGH: a Regge hinge from half-slopes

7 December 2026. A plan pasted by Tom, with no words of his own: "a concrete, testable plan for a π-free Regge hinge (call
it RGH), structured to run in Python with `fractions` and zero trigonometric calls". Written here with Claude's check of
it first (R863: what Claude agrees with is taken, what it does not is said). Predictions are committed before the run.

## What is proposed

In two-dimensional Regge calculus a vertex V surrounded by k flat triangles has the deficit ε = 2π − Σθᵢ, θᵢ the
triangles' corners at V, usually got by arccos from the edge lengths. The paste keeps each corner as its half-slope
tᵢ = tan(θᵢ/2) = Areaᵢ/(sᵢ(sᵢ − cᵢ)) (sᵢ the semiperimeter, cᵢ the side opposite V; tan(C/2) = r/(s − c), classical),
composes W = ∏(1 + i·tᵢ) = A + iB, and reads tan(ε/2) = −B/A, since arg W = ½Σθᵢ = π − ε/2.

## Claude's check

Agreed:
- The half-slope formula and t_ε = −B/A are right. The examples check: (1 + i)³ = −2 + 2i gives t_ε = 1 (ε = 90°);
  (1 + i)⁵ = −4 − 4i gives −1 (ε = −90°). A flat vertex puts W on the negative real axis, the −1 of GSH's half-space cap
  and CHN run 5's rounds, which already compose ∏(1 + i·t) round a loop (known beforehand, not new here).
- For a Heronian triangle (rational sides and area) each tᵢ is an exact fraction.

Corrected:
1. **t_ε = −B/A holds only while |ε| < π.** At ε = π (a vertex whose corners add to π) A = 0 and t_ε is infinite; past
   it the sign of A says which side. The vertex's turn is kept as the pair (A, B) with a count of half turns, as atan2
   keeps a direction (ALG); −B/A is a chart of it. The test below includes vertices at ε = π.
2. **The Schwarzschild slice cannot be root-free.** With rational edge lengths Heron's area is a square root, so tᵢ is
   one: tan²(θ/2) = (s − a)(s − b)/(s(s − c)) is the rational part. The deficit is then trig-free with one square root a
   corner, and placing the vertices round a ring uses cos and sin (the mesh is written, the DHV's). Test 3 counts both.
3. **What falls off as 1/r³ is the density, not t_ε.** Flamm's paraboloid has Gaussian curvature K = −r_s/(2r³). A
   vertex's deficit is about K times its area; with N vertices a ring the area grows as r², so the deficit per vertex
   falls about as 1/r and only the deficit over the area as 1/r³.
4. **The scale test cannot fail.** t is homogeneous of degree zero in the lengths, so it is unmoved by scaling as an
   identity; the deficit over the area moving as k⁻² is likewise. Kept as a check of the code, not as evidence.
5. **"A scale-invariant read of the writes" is not taken** (R1486: being unmoved by scaling does not make a quantity a
   read). The half-deficit slope is a ratio of lengths, unmoved by scaling.

Added, a test that can fail in the exact part: **Gauss–Bonnet with no π.** For each vertex −W̄ has argument ε/2, so the
product of −W̄ over every vertex of a closed surface has argument ½Σε = πχ: for a sphere (χ = 2) it is a positive real
number, and the count of half turns along the product is χ (2χ quarter turns). A disphenoid (four congruent acute faces) with 13–14–15
faces is Heronian: each vertex has the triangle's three corners, adding to π, so every vertex sits at ε = π exactly,
the case −B/A cannot hold.

## Predictions (committed before the run)

R1. Heronian hinges, exact (`fractions.Fraction`, no trig, no root): isosceles 5–5–6 (apex half-slope 3/4) and 5–5–8
   (4/3), all spokes 5, so any mix closes. Two of each: W = −625/144 exactly, flat. Other mixes give exact t_ε, and
   2·atan(t_ε) (taken with the half-turn count) equals 2π − Σ arccos(law of cosines) to 10⁻¹⁵ in floating point,
   for every mix of up to 8 triangles: positive deficit for fewer, negative for more. Zero trigonometric calls in the
   exact path (counted by wrapping `math`).
R2. Scale: every length × k (k = 7/3, 10⁶): every t_ε the same Fraction; deficit/area × k⁻². (An identity; see 4.)
R3. Branch: a vertex of the 13–14–15 corners has A = 0 exactly (ε = π); counting half turns gives ε = π, not a pole.
R4. Gauss–Bonnet: on the 13–14–15 disphenoid the product of −W̄ over the four vertices is a positive rational, with
   two half turns (χ = 2; four quarter turns). On a second closed surface, an octahedron-like double pyramid over a square whose faces
   are 5–5–6 (equator edges 6, slants 5: apex corners all 2·atan(3/4), each equator vertex two base corners of 5–5–6
   from each side), the same: a positive real, two half turns.
R5. Flamm's paraboloid (r_s = 1), rings at r = 1 + u², z = 2u, N vertices a ring, alternate rings rotated half a step,
   u from 1 to about 6, the step in u chosen so triangles are near-equilateral. Interior vertices: deficit negative at
   every one; deficit over the barycentric area (a third of the adjacent triangles' areas) within 5% of K(r) = −1/(2r³)
   at N = 64; the relative error falling at least 3× when N doubles (second order); on log axes the deficit per vertex
   falling with slope −1 ± 0.1 and the density −3 ± 0.1 over the outer half. Mesh built with cos/sin (counted, the
   write); deficit from squared lengths with one square root a corner (counted) and no trig; compared with
   2π − Σ arccos at 50 digits (mpmath) to 10⁻⁴⁰.

Kill: any of R1–R5 failing as stated. Where π enters (stated before the run): the deficit as an angle ε, Σε = 4π as a
number, the action Σ A_h ε_h and its variation (Regge's equations need ε, not tan(ε/2)), and the ring's cos and sin.
Three dimensions (dihedral half-slopes, a root each) not tried here.

## Runs

(below, as they come out; nothing above this line edited after the run)
