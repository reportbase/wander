# DRV: the derivations, counted

The plan (`plans/drv-plan.md`) fixed the targets, the counting rule and the predictions before this file was written.
Each step applies one premise, background fact or lemma; a lemma's own steps are counted where it is first used. Every
identity used is checked in `runs/drv/check.py` (output `check.txt`, all ten ok). Where a route has two forms, the
shorter is counted; the other is shown.

## A. Widths add

**DHV, by characteristic functions.** Premises: none beyond A.
1. Lemma: X ~ C(m, γ) has E e^(itX) = e^(imt − γ|t|). The density is (1/2πi)[1/(x − z) − 1/(x − z̄)], z = m + iγ;
   for t > 0 close the contour above, where only the pole at z is met (residue theorem). (check A1)
2. For t < 0 close below, the pole at z̄: e^(imt + γt). So φ(t) = e^(imt − γ|t|).
3. Independence: φ_(X₁+X₂) = φ₁φ₂ = e^(i(m₁+m₂)t − (γ₁+γ₂)|t|).
4. Uniqueness of characteristic functions: X₁ + X₂ ~ C(m₁ + m₂, γ₁ + γ₂). (check A2)
Count: 0 premises, 4 steps (2 of them the lemma).

**SHV, the paper's relay** (§1.1, "The standpoint z = m + iγ" and "Relays"): the standpoint's characteristic function
e^(izt) by one residue at the pole, the conjugate pole for t < 0; two reads in sequence multiply, points add. This is
steps 1–4 above, the same residues, the same product, the same uniqueness, written with z = m + iγ. 4 steps.

**SHV, by the reading** (§6.4.2, "A Cauchy reading a Cauchy": the heat-weighted reading of the paint is the value at
the reader's place). Premises: none beyond A.
1. The density of C(z) at y is (1/π) Im 1/(y − z). (check A3b)
2. Given X₂ = x, X₁ + x ~ C(z₁ + x): a shift is a real Möbius map, carrying the standpoint with it.
3. So the density of the sum at y is E over X₂ ~ C(z₂) of (1/π) Im 1/(y − z₁ − X₂).
4. Lemma: C(z₂)'s average of a function holomorphic and bounded in the upper half plane is its value at z₂ (write
   the density as in DHV 1 and close above: only z₂ is met). w ↦ 1/(y − z₁ − w) has its pole at y − z₁, below. (check A3)
5. So the density is (1/π) Im 1/(y − z₁ − z₂): C(z₁ + z₂).
Count: 0 premises, 5 steps (1 of them the lemma).

**Verdict: equal** (same premises; the shorter SHV route, the relay, is the DHV's route with z written for m and γ,
4 steps against 4). The reading route is one step longer and uses the same residue.

## B. Carrying up composes

**DHV, by the transform across the plane.** Premise: the field is harmonic above the plane and vanishes far off.
1. Fourier transform in the plane's two coordinates: Laplace's equation becomes û'' = k²û in the height c, k = |k|.
2. The solution bounded as c grows: û(k, c) = e^(−ck) û(k, 0).
3. Lemma: e^(−ck) is the transform of P_c(r) = c/(2π(r² + c²)^(3/2)) (a Hankel transform; check B1); so
   u(·, c) = P_c ∗ u(·, 0).
4. e^(−ak)·e^(−bk) = e^(−(a+b)k): P_a ∗ P_b = P_(a+b), and the field at a + b is the field at a carried up by b.
   (check B2)
Count: 1 premise, 4 steps (1 the lemma).

**SHV, by the even count from one standpoint** (§6.4.1, "One stage, even from a point"; §6.4.2). The count of
directions gives the kernel at one height without a transform; composing needs more.
1. A sheet element σ dA at horizontal distance r, depth c below a point, pulls it vertically by Gσ·c dA/R³ = Gσ dΩ
   (Newton; the definition of solid angle). (check B3)
2. The whole plane, from just above it, subtends 2π, so the pull just above a sheet is 2πGσ: σ = u(·, 0)/(2πG).
   (check B3b)
3. So, for a field that is a sheet's on the plane, u(·, c) = P_c ∗ u(·, 0), P_c = dΩ/(2π dA) = c/(2π(r² + c²)^(3/2)).
4. Straight rays do not compose: the ray from a point at height a + b through a point of the plane at b meets the
   plane at 0 at that point's offset scaled by (a + b)/a, a scaling, not a second spread. To compose, the field above
   the plane at b must itself be a sheet's on that plane (the premise, again, at the new height):
   u(·, a + b) = P_a ∗ u(·, b) = P_a ∗ P_b ∗ u(·, 0).
5. Step 3 at height a + b gives u(·, a + b) = P_(a+b) ∗ u(·, 0); a single point mass's sheet on the plane makes u(·, 0)
   as narrow as one likes, so P_a ∗ P_b = P_(a+b).
Premise, counted: the field above *every* plane at or above the first is that of a sheet on it. Stated so it is one
premise but not one a physicist starts from; from "the field is the pull of matter below the plane" (the physics) it
is Green's equivalent-layer theorem (a field harmonic above a plane and vanishing far off is a sheet's on it), a lemma:
1′. Green's third identity on the half-space above the plane writes u as a single and a double layer on it.
2′. The double layer is removed by the image of the point in the plane (the half-space's Green's function), leaving a
    single layer.
Count: 1 premise (the physics' own: matter below, so harmonic and vanishing above), 7 steps (5 + the lemma's 2).

**Verdict: longer** (same premise; 7 steps against 4). The count of directions from one standpoint is a short way to
the kernel at one height (steps 1–3, no transform), but the composition, which is target B, comes from harmonicity
re-applied at each height, and getting that from the physics is Green's theorem. This is the classical geodesy
derivation (the equivalent layer, Dampney 1969; Blakely 1995): the SHV's route here is a DHV route already in print.

## C. A ratio of normals is Cauchy

**DHV, by polar coordinates.** Premises: none beyond C.
1. The joint density (1/2πσ²) e^(−(x² + y²)/2σ²) depends on x² + y² only.
2. Polar coordinates: the angle is uniform on the circle and independent of the radius.
3. Y/X is the tangent of the angle; P(Y/X ≤ s) = ½ + (1/π) arctan s on each half turn.
4. Differentiate: density 1/(π(1 + s²)). (check C1)
Count: 0 premises, 4 steps.

**SHV, by the even turn, charted in slopes** (§1.1, "The heat"; §6.4.1, "the circle's equation divided by its length";
no angle for the reader). Premises: none beyond C.
1. The pair's law depends on x² + y² only: it is unmoved by every turn about the standpoint.
2. Its direction is spread evenly over the turn (polar coordinates, background), whatever the radius.
3. Charted by the slope s, the direction (1, s)/√(1 + s²) moves by ds/(1 + s²) (arc length, background; check C2).
4. Each slope names two opposite directions, (x, sx) and (−x, −sx), so half the turn covers the line once: the
   weight per unit s is 1/(π(1 + s²)), the π being the half turn's total, the DHV's (R1524).
Count: 0 premises, 4 steps.

**SHV, by the turns as Möbius maps** (§1.1, "Two rotations"), the other form: (1) as SHV 1; (2) a turn by tangent a
sends the slope s to (s + a)/(1 − as), so the slope's law is unmoved by every such map; (3) lemma, existence: a real
Möbius map carries C(z) to C(g(z)) (McCullagh 1996), and every turn fixes z = i, so C(i) is unmoved; (4) lemma,
uniqueness: a law unmoved by every turn, carried to the circle, is unmoved by every rotation, so uniform (Haar),
which is DHV 2–3 again; (5) so S ~ C(i). Count: 0 premises, 7 steps (the two lemmas at 2 and 2).

**Verdict: equal** (same premises; the shorter SHV route 4 steps against 4, and it is the polar proof with the arc
charted by slope where the DHV charts it by angle). The Möbius form is 3 steps longer: the turns' invariance names the
answer but proving it the only one goes back through the circle.

## What the count says

| target | DHV premises, steps | SHV premises, steps (shorter route) | verdict | prediction |
| --- | --- | --- | --- | --- |
| A widths add | 0, 4 | 0, 4 (the relay) | equal | R1 "not simpler": not killed |
| B carrying composes | 1, 4 | 1, 7 | longer | R2 "not simpler": not killed |
| C ratio of normals | 0, 4 | 0, 4 (the slope chart) | equal | R3 "equal": not killed |

On these three known results the SHV's routes are not simpler by the plan's count. Where they are as short, they are the
DHV's route with a different chart (z for m and γ; s for the angle); where they differ (B, C's Möbius form) they are
longer, because the step the SHV's picture names (the even count, the turns' invariance) is not the step that carries
the proof (harmonicity at each height; uniqueness through the circle).

The nearest the SHV's picture comes to a shorter step is B's kernel at one height: dΩ/2π from a sheet's pull, no
transform, 3 steps against the DHV's 3 (equal), and already in print as the solid-angle form of a sheet's pull.

**Note, 9 December 2026 (RCP).** The Möbius form above is not 7 steps: uniqueness by the small turn's generator, d/ds[(1 + s²) f] = 0, needs no circle, so the form is (1) as SHV 1, (2) the slope's law unmoved by every tangent addition, (3) f = C/(1 + s²), (4) the total fixes C = 1/π: 4 steps, π-free until the last (`runs/rcp/check.py`).
