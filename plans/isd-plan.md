# ISD: the inverse square as the stage's height in space

30 Nov 2026. Tom: "Maybe the inverse square law is the base line.", then "Ok proceed", to Claude's proposed reading.

The reading under test: the stage is the Cauchy, from one length turned, in any number of dimensions. In space its height
is the inverse square. As a share of directions, (Δ/d)², it is a read; with a source's amount it is a pull or a
brightness. The inverse square is the far field of the share, with no corner of its own. If the reading holds, the
inverse square is the D = 3 member of a family and the corner sits in the share, not in the falloff.

## Known beforehand

- The multivariate Cauchy as the landing law of uniform directions on a hyperplane (the Poisson kernel of the half-space)
  is classical. In this corpus: GRV (a point mass's pull through a plane 2πGM times the 2D Cauchy of scale d); ISR (a
  point source on a flat receiver is half the (D − 1)-dimensional Cauchy of scale d, the inverse square its height;
  Lambert's cosine singles out D = 3); ISX (a disc's light on its axis is its share 1/(1 + s²), s = d/a, the inverse
  square its far chart, E(s) + E(1/s) = πL); R977 (the receiver's form (Δ/d)², no π); `cauchy-map.html` (median d in the
  plane, √3·d in space); WDG (each pair's slope half-Cauchy, median at its corner). This run puts them in one family over
  D and asks which properties belong to D = 3 alone.

## Set-up

A point at height d above a flat (D − 1)-dimensional surface in D-dimensional space, D = 2, 3, 4, 5. Directions uniform
over the sphere S^(D−1) (only the hemisphere toward the surface lands). A direction at polar angle θ from the foot lands at
radius r = d·tan θ. Constants c_D = Γ(D/2)/π^(D/2). Exact arithmetic in mpmath at 50 digits; integrals by quadrature.
s = d/a for a disc (ball of the surface) of radius a centred on the foot.

## Predictions (committed before any run)

- **Q1 (the landing law is the D-dimensional Cauchy, any D).** The landing density on the surface is
  ½·c_D·d/(d² + r²)^(D/2) (half the sphere lands). Its mass within radius R equals the share of the sphere's directions
  with tan θ ≤ R/d, to 10⁻⁴⁰ at R/d = 0.1, 1, 10 and every D; its total is ½.
- **Q2 (the height is the inverse power; the inverse square only at D = 3).** The height at the foot is
  c_D/(2·d^(D−1)): doubling d divides it by 2^(D−1) exactly (2, 4, 8, 16 for D = 2 … 5). Scaling the world by k (d and R
  together, k = 7 and 10⁻³) leaves every landing share unmoved (to 10⁻⁴⁰), a read, and scales the height by k^(−(D−1)), an
  amount per area.
- **Q3 (the corner per thumb survives in every D).** One coordinate x_i of the landing point, read as the slope x_i/d,
  is a standard Cauchy at every D: half the landings have |x_i| ≤ d, to 10⁻⁴⁰. The reciprocal exchange's fixed point
  is a property of one thumb, whatever the dimension.
- **Q4 (the corner in radius is the plane's only).** The radius holding half the landings is d (D = 2), √3·d (D = 3,
  θ = 60°), and for D = 4 between 2.2·d and 2.3·d (the angle halving the hemisphere's sin²θ weight). Only D = 2 puts it
  at d.
- **Q5 (the share's corner and exchange are space's only).** A disc of radius a on the axis takes, of the
  cosine-weighted (Lambert) directions, the share E_D(s) = sin^(D−1)α = (1 + s²)^(−(D−1)/2), tan α = a/d = 1/s, checked
  by quadrature to 10⁻⁴⁰. Far off E_D ~ s^(−(D−1)), the inverse square only at D = 3. Near, E_D → 1 (in proportion: the
  disc fills the view). The exchange E(s) + E(1/s) = 1 for every s, and E(1) = ½, hold only at D = 3. At D = 2 the sum
  peaks at √2 at s = 1; at D = 4 it dips to 2^(−1/2) there.

Kill: any clause outside its bound. Q1–Q3 are identities and can fail only by a slip; Q4's D = 4 bound and Q5's
"only at D = 3" are the claims.

## Runs

(below this line, written after the run)

### Run 1 (`runs/isd/isd.py`, output `runs/isd/isd-run1.txt`), 30 November: nothing killed

- **Q1 not killed.** At D = 2, 3, 4, 5 the mass of ½·c_D·d/(d² + r²)^(D/2) within R equals the share of the sphere's
  directions with tan θ ≤ R/d, to 6.7·10⁻⁵², at R/d = 0.1, 1 and 10. Every total is ½ (to 1.3·10⁻⁵¹).
- **Q2 not killed.** The height is c_D/(2d^(D−1)) (to 2.6·10⁻⁵⁴). Doubling d divides it by exactly 2, 4, 8 and 16. Scaling
  the world by 7 and 10⁻³ moves no landing share (6.7·10⁻⁵²). It scales the height by k^(−(D−1)), with relative error
  about 10⁻⁵¹ (the absolute 1.5·10⁻³⁹ is on a ratio of 10¹² at D = 5, k = 10⁻³).
- **Q3 not killed.** At every D, half the landings have |x_i| ≤ d (to 0 printed digits off).
- **Q4 not killed.** The radial median is d at D = 2 (45°) and √3·d at D = 3 (60°). At D = 4 it is 2.2644·d (66.17°),
  inside the bound. Post hoc, at D = 5 it is 2.7002·d (69.68°).
- **Q5 not killed.** The Lambert share is (1 + s²)^(−(D−1)/2), to 4·10⁻⁵¹. Far off, s^(D−1)·E → 1 at every D, so the
  inverse square appears only at D = 3. Near, E → 1 at every D. E(1) is ½ only at D = 3; it is 0.7071, 0.3536 and ¼ at
  D = 2, 4 and 5. E(s) + E(1/s) is 1 at every s only at D = 3. At D = 2 the sum peaks at √2 at s = 1; at D = 4 it dips to
  2^(−1/2); at D = 5 it dips to ½.

## Reading the run

The proposed reading holds as tested.
- **The stage is one family over D.** Uniform directions from a point land on a flat surface as the D-dimensional Cauchy
  of scale d. Its shares are reads, unmoved by scaling. Its height c_D/(2d^(D−1)) is an amount per area.
- **The inverse square is that height at D = 3,** and the far chart of the disc's share there.
- **The corner belongs to the share, not to the falloff, and sorts by what is counted.**
  - Per thumb (one coordinate's slope) the corner is at 1 in every dimension.
  - In radius it is at d only in the plane.
  - As a share of the cosine-weighted view (Lambert's), with its exchange E(s) + E(1/s) = 1 and its half at s = 1, it
    belongs to space alone.
- So space is where the inverse square, the Lambert share's exchange and its corner come together. That is why the
  inverse square looks like a baseline in our world. As a law it is the D = 3 member of the stage's family, not prior
  to it. All of it is classical (the Poisson kernel of the half-space, projected solid angle); the sorting is ours.
