# SCI: the sphere and the Cauchy, inversions of each other

6 December 2026. SPN R1509. Tom: "What I hope to show is that the sphere is the cauchy, and the the cauchy is the sphere,
something like they are the inversions of each other, but it is not so simple, but it's a start. Something like sphere =
1/cauchy". Before it: "The key point here is that the sphere and the cauchy can be mapped to any point in the universe. The
thumb is just what separates where v is in terms of h and h is in terms of v. But they do it differently." and "I think
this is worth a significant amount of time to get correct, because it might just be the most important idea to get clear
about". The construction is `thumb-sphere.html` (R1508).

## The construction

A point P, the thumb H, the look along +z. Work in thumbs (H = 1) unless scaling is tested.

- **The Cauchy (the line):** the plane square to the look one thumb out, at C. A ray at slope s off the look meets it at
  along 1, across s. In one sweep (one plane through the look) write it as the complex number ℓ = 1 + is.
- **The sphere:** diameter P to C. The same ray meets it at along 1/(1 + s²), across s/(1 + s²): σ = (1 + is)/(1 + s²).
- **In space:** the azimuth is a unit direction u square to the look. The line's point is the quaternion q = 1 + s·u, and
  the sphere's point is σ = q/|q|².

## Predictions, written before any run

Most of these are identities. They can fail only through my algebra, and are checked so that the wording rests on checked
algebra. P5 and P9 are the ones with content I am less sure of.

- **P1, sphere = 1/conj(Cauchy).** In one sweep, σ = 1/conj(ℓ) exactly, for every rational s. In space, σ = 1/q̄ in
  quaternions, which is Kelvin inversion in the thumb's ball (x ↦ x/|x|²). The distances from P multiply to 1, so
  d_sphere = 1/d_line. Kill: any rational s, or any rational u on the unit circle, where it fails.
- **P2, the sphere is Euler's circle halved.** 2σ − 1 = w(s) = (1 + is)/(1 − is) exactly. So the sphere's circle is the
  circle of Euler's landing point, shrunk by half about +1: C (s = 0) is w = +1, and the horizon (s → ±∞) is w = −1 at P.
  Kill: any rational s where it fails.
- **P3, the exchange: a mirror on the sphere, an inversion on the line.** For s ↦ 1/s:
  - on the sphere σ(1/s) = 1 − conj σ(s), the mirror through the equator Re σ = ½. It keeps the distance between any two
    points.
  - on the line, across r ↦ 1/r, inversion in the one-thumb circle. It keeps no distance but the circle's own.
  Kill: the sphere identity fails, or the sphere's exchange changes some distance between two of its points (exact, over a
  grid of rational pairs), or the line's keeps all of them.
- **P4, one sweep: the circle's even measure is the Cauchy.** The arc length on the sphere's circle per unit s is
  |dσ/ds| = 1/(1 + s²) exactly. So the read's even turn, ds/(π(1 + s²)) on the line, is the uniform measure on the circle
  (total π, the circumference of diameter 1), with nothing left over. The landing angle at the circle's centre is twice the
  read's (III.20). Kill: |dσ/ds|² ≠ 1/(1 + s²)² as rational functions.
- **P5, space: not so simple, and by exactly one root.** Over the front hemisphere the read's even directions land on the
  plane as the 2D Cauchy 1/(2π(1 + r²)^{3/2}) per unit of area (r = s). The sphere's own even area law, carried to the plane
  along the same rays, is 1/(π(1 + r²)²). Their ratio is exactly √(1 + r²)/2: the read's one irrational, the root of
  1 + s². So in space the read's measure is the sphere's even measure weighted by √(1 + s²), the same on every sweep.
  Kill: the ratio is not √(1 + r²)/2 (sympy, symbolic), or either law fails to total 1.
- **P6, the line plus one point is the sphere.** As s runs over all reals, σ traces the circle once, missing only P, and
  P is the limit at both ends, s → +∞ and s → −∞. In space the plane maps one to one onto the sphere minus P. Kill: σ hits
  some point twice, or the limits at ±∞ differ.
- **P7, any place, any size.** Move P, turn the look, scale the world with H: σ/H and ℓ/H are unchanged, and d_s·d_l = H².
  Kill: any change beyond rounding over 50 seeded placements.
- **P8, the two splits.**
  - The distance split (d = H) touches the construction only at C: the sphere lies inside, the line outside.
  - The slope split (s = 1) is a ring on each: on the sphere the equator (along ½), on the line the circle one thumb across.
  - Each sweep's even turn puts exactly half of its measure on each side of s = 1, on both. Over the hemisphere, the read's
    measure within s = 1 is 1 − 1/√2 on both (the same directions). Kill: any of these fails exactly.
- **P9, which sphere carries the read evenly.** The only surface on which the read's even directions land evenly by area
  is the sphere about P (the thumb's ball). The sphere through P carries them evenly per sweep (P4), not by area (P5).
  Inversion in the thumb's ball fixes that sphere and swaps the other two. Kill: a surface z = f(ρ) other than |x| = const
  passes the area test in the symbolic check (only the radial-symmetric family is checked; a partial check, said so).

## Runs

### Run 1 (`runs/sci/sci.py`, output `runs/sci/run1-as-run.txt`), 6 Dec

P1's space check was killed by my code: 24 of 1,209 points failed, but the exact difference was 0 at every one. I had
compared through `nsimplify`, which turned exact fractions such as 660/10309 into products of fractional powers. P7 showed a
worst error of 7.1·10⁻⁴: offsets up to 10⁶ with a thumb down to 10⁻⁶ put |T|/H near 10¹², and rounding is that times 2⁻⁵².
The rest is as in run 1b.

### Run 1b (the same script, exact difference; P7 also within 10³ thumbs and in rationals; output `runs/sci/run1b.txt`)

| | Verdict | What came out |
| --- | --- | --- |
| P1 | not killed | σ = 1/conj(ℓ) at all 97 rational s; in space 1/q̄ equals Kelvin's x/|x|² and lies on the sphere at all 1,209 points (13 rational azimuths), d_s·d_l = 1 |
| P2 | not killed | 2σ − 1 − (1 + is)/(1 − is) = 0; C is w = +1, both ends of the line w = −1 at P |
| P3 | not killed | σ(1/s) = 1 − conj σ(s); the sphere's exchange changed no distance in 1,035 pairs; the line's kept a distance in only 11 (pairs on either side of the one-thumb circle that happen to match), r ↔ 1/r fixing only r = 1 |
| P4 | not killed | |dσ/ds|² = 1/(1 + s²)² exactly; the whole line maps to arc π, the circumference of diameter 1 |
| P5 | not killed | on the plane the sphere's even area law is 1/(π(1 + r²)²) (sympy left it as √(4r² + (r² − 1)²)/(π(1 + r²)³), and 4r² + (r² − 1)² = (1 + r²)²); both laws total 1; Cauchy over sphere-even = √(1 + r²)/2 |
| P6 | not killed | s = Im σ/Re σ, so one to one; σ → 0 (P) at both s → +∞ and s → −∞ |
| P7 | not killed | as run, 7.1·10⁻⁴, all rounding (see run 1); within 10³ thumbs 2.7·10⁻¹²; in rationals, moved by 10⁹ with H = 7/3, exactly 0 |
| P8 | not killed | max d_sphere = 1 and min d_line = 1, both at C; the slope split at along ½ (the equator) and one thumb across; per sweep ½ within |s| ≤ 1; over the hemisphere 1 − √2/2 |
| P9 | **killed** | besides the ball about P (f constant), f² = c·sin 2α also gives area per solid angle f·√(f² + f′²) = c: Bernoulli's lemniscate spun about the look. The ODE u′ = 2√(c² − u²) for u = f² has u = c·sin(2α + φ) and the constant u = c; only φ = 0 covers the whole front hemisphere, touching P along the look and at the horizon. My claim "only the sphere about P" was wrong. |

What run 1b says, in Tom's words "sphere = 1/cauchy":

- **Points, exactly.** In one sweep the sphere is 1/conj of the Cauchy line: σ = 1/conj(1 + is). In space it is 1/q̄ for the
  quaternion q = 1 + s·u, which is inversion in the thumb's ball. The conjugate is the "not so simple" for points: 1/ℓ
  alone would put the sphere's point at slope −s, the mirror across the look.
- **The exchange, differently.** The thumb's corner s = 1 is the sphere's equator and the line's one-thumb circle. The
  sphere swaps s and 1/s by a mirror (rigid); the line by r ↔ 1/r (a squeeze of the whole outside onto the inside).
- **The measure, one sweep: equal.** The read's even turn is the sphere-circle's own even arc measure, nothing left over.
  The Cauchy on the line is the circle's uniform measure seen through the inversion (stereographic projection from P).
- **The measure, in space: off by exactly the one root.** The read's law is the sphere's even law times √(1 + s²)/2. This
  is the measure's "not so simple".
- **Closure.** The line plus one point (the horizon, both ends) is the sphere; the horizon is P.
- **Which surface the read lands on evenly by area** (P9, killed): the thumb's ball, and also a spun lemniscate, not the sphere through P.

Since (SPN R1510; Tom: "once you pick a point from a pivot, your defininig both the sphere and the cauchy from that
point."): nothing is chosen but C. The sphere through P and C round about the look has its centre on the look, so halfway,
diameter PC; the plane through C round about the look is square to it at C; the inversion in the ball of radius |PC| about
P fixes C and swaps P with the horizon. One pick, both surfaces and the map between them. No run needed: uniqueness by the
symmetry about the look.

Run 2 (`runs/sci/sci2.py`, output `runs/sci/run2.txt`; SPN R1512): the thumb's sphere x² + y² + z² = H² about P, divided by
x², is 1 + a² + b² = (H/x)²; its area H²·da·db/(1 + a² + b²)^(3/2) (squares compared, exact); the front half 2πH²; the
share 1/(2π(1 + r²)^(3/2)), H gone; projection from P lands each point at (H, Ha, Hb). In the plane H·ds/(1 + s²), share
1/(π(1 + s²)), total 1. All true. Run 1b's √(1 + s²)/2 belongs to the near sphere through P, not the thumb's sphere.
(A first pass compared dA unsquared and sympy left the root unsimplified, reading False; squares compared, True.)

Run 3 (`runs/sci/sci3.py`, output `runs/sci/run3.txt`; SPN R1514): two reads give parallax (an identity as built); three
rational points on a circle of radius 7/2 give curvature² = 4/49 exactly (three triples), collinear 0; three rational
points of the unit sphere read in a loop (each carried to the next by the rational turn about their cross product) come
back turned about the first by the triangle's excess, tan(E/2) = 1/6 and 1770794/1929881, equal to Van Oosterom–Strackee's
exactly. All true. A first draft printed two "ok" lines that tested nothing (radius scaling, a plane loop); taken out
before the record.
