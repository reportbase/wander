# SHS: the single vantage on the sphere, without π

9 December 2026. Tom: "the sphere", choosing the next step after SHX (R1602) and R1603. SHX showed the line and the
plane's shares close without π; SHS takes the vantage to the sphere of directions (three unit relations): turns in three
dimensions, shares of regions, comparison of areas, rounding against angles, and the mean and the median. Exact
mathematics (sympy, Fractions) and floating point; no data. Predictions below are written before any script.

The vantage's terms: a direction is a held triple (x, y, z) never normalized, read as the slopes (s₁, s₂) = (x/z, y/z)
about the look; a turn is picked as its Gibbs (Rodrigues) vector g, a triple of slopes (|g| the tangent of half the
turn, never computed as an angle), held as the unnormalized quaternion (1, g), and acts on a triple by the matrix
M(w, g) = (w² − |g|²)I + 2gg^T + 2w[g]×, which is the turn scaled by w² + |g|², so no division until the slopes.
The heat is C(1 + s₁² + s₂²)^(−3/2), constant free (RCP).

## Part 1: existence

- **S1 composition.** Turns compose rationally: (1, g₁)(1, g₂) = (1 − g₁·g₂, g₁ + g₂ + g₁ × g₂) with g₁₂ = that vector
  over 1 − g₁·g₂ (up to the order and sign convention fixed in the script), and M of the product is the product of the
  M's up to the scale.
- **S2 the heat kept.** Every turn's action on slopes, (s₁, s₂) ↦ the slopes of M·(s₁, s₂, 1), is rational and keeps
  the weight with its Jacobian: f(T(s))·|det DT| = f(s), checked exactly at 200 random rational turns and points.
- **S3 caps.** The share of the hemisphere inside slope r of the look is 1 − 1/√(1 + r²), and by S2 the same for a cap
  of that size about any direction: algebraic, the azimuth's total common to both and cancelled (the hat-box theorem's
  reason, Archimedes: the area of a zone is proportional to its height). The median cap is r = √3.
- **S4 comparison of areas.** Two triangles of directions carry equal heat exactly when their Van Oosterom–Strackee
  half-tangents are equal, tan(E/2) = |det(a, b, c)| / (|a||b||c| + (a·b)|c| + (a·c)|b| + (b·c)|a|), algebraic in held
  triples (square roots of norms only): an algebraic test. Checked on 500 random rational triangles against their images
  under rational turns (must be equal) and perturbed copies (must differ), with mpmath's numerical solid angle as the
  check only.
- **S5 the one door.** The share of a triangle or a lune as a number of the hemisphere is E/(2π): an arctangent and π,
  the hemisphere's total in one facing (on the sphere, 2π; R1603's on the line, π/2).

**Y1.** S1–S4 hold with no π and no transcendental function in any expression; S5 is the only one that needs them.
Killed if any of S1–S4 fails or needs π or a transcendental.

## Part 2: rounding

A chain of N turns, each picked as a float64 Gibbs vector (components standard-Cauchy over √3, so turns of all sizes),
applied to a start triple d₀ chosen (from the reference, rounded to float64) so the chain ends in a given bin of
|s| = √(s₁² + s₂²): home under 0.01, corner 0.3 to 3, horizon over 100.
- the held route: the quaternions (1, gᵢ) multiplied in float64, rescaled by exact powers of two, M of the product
  applied to d₀ at the end, divided once;
- the angle route (the DHV's): each turn as axis and angle, θᵢ = 2·atan|gᵢ|, axis gᵢ/|gᵢ|, its rotation matrix from
  cos θᵢ and sin θᵢ (Rodrigues' formula), the matrices multiplied, applied to d₀, divided once;
- the reference: the held route in 80-bit long double, checked against mpmath at 60 digits on chains of 10³.

SHX's X2 found the line's pair 2 to 4 times more accurate than the angle route, the gap growing with N.
- **Y2.** At N = 10³, 10⁴, 10⁵ (and 10⁶ if it runs in time), the angle route's median relative slope error is larger
  than the held route's in every bin, by a factor between 1 and 10. Both are larger at home and at the horizon than
  at the corner. Killed if the held route is the worse in any bin at any N, or the factor exceeds 10.
- **Y3.** Integer turns (gᵢ with components from −2..2, not all zero): the held route is exact while every product it
  forms stays below 2⁵³ (the bound X3 found; stated here from it, not from theory alone); the angle route lands exactly
  on the exact slopes on at most 5% of chains, measured at each chain's last turn before the bound. Killed if the held
  route errs inside the bound or the angle route exceeds 5%.
- **Y4.** The held route makes no transcendental call; the angle route makes 3N (one arctangent, one cosine and one sine
  a turn; square roots counted apart, N).

## Part 3: the mean and the median

The line's coincidence (SHX M3: the DHV's mean angle π/4 lands on slope 1, the SHV's median) was worked out on the line
only. On the sphere, worked out before writing this:
- **N1.** The median radial slope is √3 (S3's 1 − 1/√(1 + r²) = ½): π-free. Each pair keeps its corner: the median of
  |s₁| alone is 1 (the marginal is the line's heat).
- **N2.** No mean in slopes: ∫₀^R r · r(1 + r²)^(−3/2) dr grows as ln R for every C.
- **N3.** The DHV's mean polar angle over the hemisphere, ∫₀^(π/2) α sin α dα, is exactly 1 radian, and tan 1 = 1.5574…,
  not √3 = 1.7320…: **on the sphere the DHV's mean angle and the SHV's median part**, by about 10%. The DHV's mean of
  cos α is ½, which does land on the median (cos α is uniform: the hat-box). Killed if either value is otherwise.
- **N4.** Draws with no π (a point uniform in the cube [−1, 1]³, kept if inside the unit ball by a comparison of squares,
  z ≠ 0, slopes (x/z, y/z)): over n = 10² to 10⁶ in 200 batches the median radial slope's distance from √3 falls with
  fitted exponent −0.5 ± 0.1, the median of |s₁| goes to 1 the same way, and the spread (interquartile range) of the
  batch means of the radial slope does not fall (fitted exponent above −0.1). Killed if any fails.

## Known beforehand

Rodrigues (1840), Gibbs's vector and Cayley's rational parametrization of turns; Hamilton's quaternions, and their use
over Euler angles in graphics and attitude control for exactly the reasons Part 2 tests (no gimbal lock, fewer
transcendentals, cheap renormalization); Archimedes' hat-box theorem; Van Oosterom and Strackee (1983), used in wander
before (HOL, GSH, RGZ), and SCI run 3, where three rational points read in a loop came back turned by the excess,
tan(E/2) rational and equal to Van Oosterom–Strackee's. The weight on the plane and its uniqueness (RCP); the line's
closure (SHX). To search before calling anything new: N3's parting of mean angle and median on the sphere, and a
statement that the sphere's single vantage closes without its total.

## Results (9 December 2026, after the predictions above were committed)

Scripts and outputs in `runs/shs/`: `check.py` (Part 1, N1–N3; `check.txt`), `rounding.py` (Y2, Y4; `rounding.txt`),
`integers.py` (Y3; `integers.txt`), `sampler.py` (N4; `sampler.txt`). Nothing killed.

**Y1 not killed.** S1: M(q₁q₂) = M(q₁)M(q₂) as polynomials, M(w, g)ᵀM(w, g) = (w² + |g|²)²I, and the Gibbs vectors compose
as (g₁ + g₂ + g₁ × g₂)/(1 − g₁·g₂). S2: the heat with its Jacobian kept at 200 rational turns and points. S3: the cap's
share 1 − 1/√(1 + r²), its median r = √3. S4: on 500 rational triangles, the Van Oosterom–Strackee pair (N : D), held
and not divided, is the same for a triangle and its image under a rational turn, and differs from a perturbed copy
exactly when the excess differs; L'Huilier's formula (angles, the check only) agrees with 2·atan2(N, D). The equality is
decided by expanding N₁D₂ − N₂D₁ and evaluating at 60 digits, since sympy does not always reduce nested roots to zero:
a numerical decision on an algebraic quantity, not a symbolic proof. S5: a lune's share is φ/(2π), the one door. Every
expression of S1–S4 scanned, no π and no transcendental.

**Y2 not killed.** The angle route's median relative slope error is 1.45 to 2.12 times the held route's in every bin at
every N (10³ to 10⁶); on the sphere the gap does not grow with N as the line's did (SHX X2, 2.1 to 4.2). Both larger at
home and at the horizon (10⁻¹² to 10⁻¹⁰) than at the corner (10⁻¹⁵ to 10⁻¹³). The reference agreed with mpmath to the
float64 rounding of its report (4.3 × 10⁻¹⁷ in direction), below every error measured.

**Y3 not killed.** On 10 000 chains of integer turns, 239 189 turns measured inside the bound: the held route had no
error; the angle route was exact at the last measured turn of none of the chains (prediction: at most 5%). The bound
(every integer formed, products and partial sums, below 2⁵³) was taken from SHX's X3, as the plan says.

**Y4 not killed.** The held route makes no transcendental call; the angle route 3N (and N square roots).

**N1–N3 not killed.** The median radial slope √3; the median of |s₁| is 1 (the marginal is the line's heat); no mean,
the partial integral growing as ln R; the DHV's mean polar angle is exactly 1 radian, tan 1 = 1.5574 against √3 = 1.7321
(ratio 0.899): on the sphere the mean angle and the median part, while the mean of cos α, ½, lands on the median.

**N4 not killed.** With no π in the draws: the median radial slope's distance from √3 falls with exponent −0.485, the
median of |s₁|'s from 1 with −0.480; the spread of the batch means' exponent is +0.017, and their median grows from 6.3
to 15.0 over four decades.

**Fell out, not predicted.** The median radial slope's spread constant, sd × √n = 2.321 at 10⁶, against
1/(2g(√3)) = 4/√3 = 2.309, where g(r) = r(1 + r²)^(−3/2) is the cap share's density: algebraic. On the line the same
constant was π/2 (SHX M4), through the arctangent's share; on the sphere the cap's share has no π (the hat-box), so
neither has the median's spread. Recorded where it fell (R1599).

**Searched** (standard web search, snippet depth): N3's numbers, a mean polar angle of 1 radian (57.3°) against a median
of 60° for directions uniform on the hemisphere, are stated (a Physics Forums discussion; textbook arithmetic): a
reproduction. The other parts are named under "Known beforehand". Not found: a statement that the sphere's single
vantage closes under its operations without π, the hemisphere's total the one door.

**What SHS shows.** On the sphere the vantage closes as on the line: turns, their composition, the heat kept, caps and
their median, and the comparison of triangles' areas, all rational or algebraic in held triples and quaternions, π only
where a share becomes a number of the hemisphere (2π, its total). On the sphere the caps about any direction escape even
that door (Archimedes). Floating point: the held quaternion is about twice as accurate as angles and Rodrigues matrices,
with no transcendental call, and exact on integer turns while its integers fit. The mean and the median: the line's
coincidence (π/4 on slope 1) does not carry to the sphere, where the mean angle, 1 radian, misses the median slope √3 by
10%; the DHV's other mean, of the cosine, meets it.
