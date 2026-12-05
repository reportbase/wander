# BLS: Brewster, the thin lens and the Smith chart, read as the exchange

*Plan written 5 December 2026, before any code. SPN R1487. Tom: "Yes", to one exact plan for the three classical results
left from his pasted list (after GMD and RGC).*

## What is tested

Each of the three classical results has the exchange s ↔ 1/s that *Reads and Writes* uses throughout (§9, "Four
identities, one exchange"), with a corner at its fixed point. The question is whether each one, written in slopes and
ratios, is the exchange exactly: in fractions, with no angle, no π and no unit. A second question is where each one stops.

- **The thin lens.** With distances counted from the focal points, Newton's form x·x′ = f² holds. In s = x/f this is
  s′ = 1/s, and the corner s = 1 is u = v = 2f.
- **Brewster.** The p-reflection vanishes when the incident and refracted slopes multiply to 1.
- **The Smith chart.** Γ = (z − 1)/(z + 1) is the Cayley map of the papers' w(s). A lossless line adds its slope to a
  reactance by tangent addition, and a quarter-wave line is the exchange z ↦ 1/z.

## Method

Exact rational arithmetic (Python `fractions`), with sympy where a symbol is needed. Seeded rational inputs with numerators
and denominators ≤ 30, and 500 cases per check. Every claim is checked as an equality of fractions with no tolerance,
except where a root is named. Conventions: angles are measured from the normal; s and p are the Fresnel amplitude
coefficients in Born and Wolf's signs; the line is lossless with t = tan(βℓ).

## Predictions (fixed now)

### The thin lens
- **L1 (Newton is the exchange).** For rational u, f with u ≠ f, the Gaussian lens law 1/u + 1/v = 1/f gives
  (u − f)(v − f) = f². With s = (u − f)/f, the image's s′ = (v − f)/f = 1/s. Magnification m = −v/u = −1/s = −s′.
- **L2 (no unit).** Scaling u and f by any rational k leaves s, s′ and m unchanged. The image distance in metres moves
  by k.
- **L3 (the corner).** The fixed point s = 1 is u = v = 2f, with m = −1. There and only there the object–image
  separation u + v = f(2 + s + 1/s) is least, 4f. It is the same at s and at 1/s.
- **L4 (three kinds in a lens guide).** In ray-transfer matrices a lens [[1, 0], [−1/f, 1]] and a gap [[1, d], [0, 1]] are
  each parabolic (trace 2). One cell, gap then lens, has trace 2 − d/f. The guide is:
  - elliptic (a turn) for 0 < d < 4f;
  - parabolic at d = 4f;
  - hyperbolic (a boost) for d > 4f, its rays leaving.

  This is classical (Kogelnik and Li 1966).
- **L5 (Euler's −1 in a lens guide).** At d = 2f the cell squared is exactly −I, so two cells give back every ray
  inverted: i·i = −1, two corners. The turn per cell has rational cosine 1 − d/(2f) at every rational d/f.

### Brewster
- **B1 (the exchange).** Write t₁, t₂ for the slopes (tangents of the angles from the normal) of the incident and refracted
  directions, with t₁ ≠ t₂. Then r_p = (t₁ − t₂)(1 − t₁t₂)/((t₁ + t₂)(1 + t₁t₂)), checked against the angle form. Hence
  r_p = 0 exactly when t₁·t₂ = 1: the refracted slope is the reciprocal of the incident.
- **B2 (where it falls).** With Snell (n₁ sin θ₁ = n₂ sin θ₂, n = n₂/n₁), t₁·t₂ = 1 gives t₁ = n exactly: tan θ_B = n,
  rational when n is. The reflected and refracted directions are then square (dot product 0, in fractions).
- **B3 (the s-wave at Brewster is a share).** At t₁ = n, r_s = (1 − n²)/(1 + n²) = h² − v² of the direction [1 : n].
  R_s = ((n² − 1)/(n² + 1))². Both are rational, with no angle.
- **B4 (from the other side).** Light from the denser side (n ↦ 1/n) has Brewster slope 1/n, the exchange partner. The two
  Brewster directions are complementary. Normal-incidence reflectance ((n − 1)/(n + 1))² is unchanged by n ↦ 1/n and
  equals tanh²(½ ln n), so the transmittance is RWX's 4n/(1 + n)².
- **B5 (where it stops).** For a general rational t₁ the refracted slope t₂ = t₁/√(n²(1 + t₁²) − t₁²) is rational exactly
  when n²(1 + t₁²) − t₁² is a rational square. At Brewster it is (t₂ = 1/n). Of 500 random rational (n, t₁), fewer than
  5% give a rational t₂.

### The Smith chart
- **S1 (the chart is the Cayley map).** Γ = (z − 1)/(z + 1) sends the matched load z = 1 to 0, the short z = 0 to −1 and
  the open z = ∞ to +1. A pure reactance z = ix lands on |Γ| = 1, with Γ(ix) = −1/w(x), where w(s) = (1 + is)/(1 − is) is
  the papers' landing point.
- **S2 (a line adds its slope).** A lossless line of slope t = tan(βℓ) carries z to z′ = (z + it)/(1 + izt). For a
  reactance this is x′ = (x + t)/(1 − xt), tangent addition exactly, and Γ′ = Γ·w(t)⁻¹ in the chart. Lines compose by
  tangent addition of their slopes.
- **S3 (quarter-wave is the exchange).** At t = ∞ (the limit, taken as the projective pair [1 : 0]) z′ = 1/z and Γ′ = −Γ:
  Euler's −1 at the corner. Two quarter-waves give back z exactly. The matched load z = 1 is the exchange's fixed point.
- **S4 (a ratio, unmoved by scaling).** Scaling Z and Z₀ together by k leaves z and Γ unchanged. Scaling Z alone moves
  them: Z₀ is the unit carried in, the write the read is told against.
- **S5 (power, and the exchange's symmetry).** For a real load z = r, 1 − |Γ|² = 4r/(1 + r)² = sech²(½ ln r), unchanged by
  r ↦ 1/r. The standing-wave ratio is max(r, 1/r). With reactance, 1 − |Γ|² = 4r/((1 + r)² + x²), rational.

**Kill conditions:** each prediction is killed by its own number (a fraction that is not equal, a count outside its bound,
a sign).

Known beforehand, and classical:
- Newton's lens form and the lens guide's stability (Kogelnik and Li 1966).
- Fresnel 1823, and Brewster 1815: tan θ_B = n, with the reflected and refracted rays square.
- Smith 1939: the chart is the Cayley transform, and the line rotates Γ.
- The quarter-wave transformer Z_in = Z₀²/Z_L.

L1, L3, B1–B4, S1–S5 are identities, and their checks are checks of my algebra and code, not discoveries. The parts that
could fail as stated are the forms in slopes (B1, S2), L5's exact −I, and B5's count. What is ours is only the sorting:
each is the exchange, its corner a fixed point, its stop where a root enters.

## Runs
