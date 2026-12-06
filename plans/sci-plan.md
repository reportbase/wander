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

(none yet)
