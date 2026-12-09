# DRV: three known results derived twice, counted

9 December 2026. Tom: "the derivation comparison", choosing it from two offered after the physics paper's §12.3
assessment (R1203) named two kinds of test the reproductions so far lack; this is the second kind, by R918: a known
result whose derivation the SHV's route makes measurably simpler, or not. Exact mathematics, no data. A reproduction
(R1598): each target is a known result; what is compared is the route.

## The targets (fixed before either route is written out)

Each is stated once, the same for both routes; a route may prove more, but is counted for this statement.
- **A. Widths add.** If X₁, X₂ are independent, Xᵢ Cauchy of location mᵢ and half width γᵢ (the profile of a line
  fading exponentially at the rate γᵢ), then X₁ + X₂ is Cauchy of location m₁ + m₂ and half width γ₁ + γ₂.
- **B. Carrying up composes.** For a field harmonic in the half-space above a plane and vanishing far off, the vertical
  pull at height a + b above the plane is the pull at height a carried up by b, and the carrying kernel at height c is
  P_c(r) = c/(2π(r² + c²)^(3/2)), so P_a ∗ P_b = P_(a+b).
- **C. A ratio of normals is Cauchy.** If X, Y are independent N(0, σ²), then Y/X is Cauchy of location 0, half width 1.

## The two routes

- **DHV:** the shortest textbook route I can find (not a straw one): A by characteristic functions; B by the Poisson
  integral and the uniqueness of the half-space's Dirichlet problem; C by polar coordinates.
- **SHV:** the physics paper's own routes and nothing else (§1.1 "The standpoint z = m + iγ", "Relays and the
  exchange", "Two rotations", "Why the Cauchy: two routes"; §6.4.1–§6.4.2 for the pull), in its own terms (slopes,
  turns by tangent addition, the standpoint's height; no angle for the reader, R1577). Where the SHV's route uses a
  step of the DHV's, it is counted as used, not renamed.

## What is counted (fixed before either route is written out)

- **Premises:** hypotheses about the objects used beyond the target's own (e.g. "the field is harmonic", "the pair's
  law is unmoved by turns"). Each named.
- **Background, not counted:** a first course's calculus and probability: change of variables, Fubini, polar
  coordinates in the plane, the residue theorem, uniqueness of characteristic functions, uniqueness of the bounded
  Dirichlet problem in a half-space, Newton's law, the definition of solid angle.
- **Lemmas, counted once with their own steps:** any result proved for the route and not background (e.g. "the
  Cauchy's characteristic function is e^(imt − γ|t|)"; "the only law on the line unmoved by every turn is the Cauchy").
- **Steps:** numbered lines in `runs/drv/derivations.md`, each applying one premise, background fact or lemma.
- **Verdict per target:** the SHV's route is *simpler* if it needs fewer premises, or the same premises and at least two
  fewer steps (lemmas' steps included); *equal* if the same premises and within one step; *longer* otherwise.

## Predictions (from sketches made in deciding the targets; the derivations not yet written out)

- **R1 (A): not simpler.** The SHV's relay ("two reads in sequence compose as one whose points add") is shown in the
  paper through the standpoint's characteristic function e^(izt), one residue at the pole: that is the DHV's
  transform route with the transform got by a residue. Its stacking route takes widths adding as a *premise* and
  derives the Cauchy, the converse of A, so it cannot be counted for A. Killed if the SHV's route comes out simpler.
- **R2 (B): not simpler.** The SHV's even count from one standpoint gives the kernel at one height (a sheet's vertical
  pull per solid angle, dΩ/2π), but rays from a standpoint at a + b crossing the plane at b and going on to the plane at 0
  scale, they do not compose; composition needs harmonicity, the DHV's premise. Killed if the SHV's route comes out
  simpler.
- **R3 (C): equal.** The polar proof is the even turn: what it uses of normality is only that the pair's law is unmoved
  by turns, which is the SHV's premise; both then read the slope's law off an even turn. Killed if either route comes
  out simpler by the count. (That isotropy suffices, normality not needed, is known: Arnold and Brockett 1992; it is not
  counted as the SHV's advantage on C, whose statement names normals.)

## Known beforehand

Feller (1971, vol. II): the Cauchy as a ratio of normals and its stability; McCullagh (1996): the Cauchy family carried
into itself by real Möbius maps, with the complex parameter z = m + iγ; the Poisson kernel's semigroup in a half-space
(Stein and Weiss 1971, ch. II; cited from memory, not checked); upward continuation (Blakely 1995); Arnold and Brockett
(1992). The physics paper's §1.1 already names the stacking route and states that it is the converse.

## Checks

`runs/drv/check.py` verifies each identity the derivations use, exactly where sympy can and otherwise numerically to
1e-12: the Cauchy's characteristic function, the convolution of two Cauchy laws, the 2D kernel's semigroup (by its
Hankel transform e^(−ck)), the 2D kernel as dΩ/2π, and the ratio of normals.

## Results (9 December 2026; `runs/drv/derivations.md`, checks `python3 -I runs/drv/check.py`, output `check.txt`, all ten ok)

| target | DHV premises, steps | SHV premises, steps (its shorter route) | verdict | prediction |
| --- | --- | --- | --- | --- |
| A widths add | 0, 4 (characteristic functions) | 0, 4 (the paper's relay); 5 by the reading | equal | R1 not killed |
| B carrying composes | 1, 4 (transform across the plane) | 1, 7 (the even count, then the equivalent layer at each height, Green's theorem 2 of them) | longer | R2 not killed |
| C ratio of normals | 0, 4 (polar coordinates) | 0, 4 (the even turn charted in slopes); 7 by the turns as Möbius maps | equal | R3 not killed |

- **R1 not killed.** The SHV's relay is the characteristic-function route with z = m + iγ written for m and γ: the same
  residues, product and uniqueness. Its reading route (the heat-weighted average of a holomorphic function is its value
  at the standpoint) is a step longer and uses the same residue.
- **R2 not killed.** The even count gives the kernel at one height in three steps with no transform, as many as the
  DHV's three; composing, which is target B, needs the field above each higher plane to be a sheet's on it, and from
  the physics that is Green's equivalent-layer theorem. Straight rays scale; they do not compose. The SHV's route is
  the geodesists' equivalent-layer derivation, in print.
- **R3 not killed.** The shorter SHV route is the polar proof with the arc charted by slope instead of by angle. The
  turns-as-Möbius-maps form names the answer at once (every turn fixes z = i) but proving it the only invariant law
  goes back through the circle, three steps more.

What the count rests on, said plainly: the step granularity is mine; with it fixed in the plan, the only verdict that
is not a tie is B, by three steps, all of them a lemma (Green's) the SHV's picture does not supply.

**What it says.** On three known results that the four reproductions leaned on, the SHV's routes are not simpler by
the plan's count: as short where they are the DHV's route in another chart, longer where the step the SHV's picture
names is not the step that carries the proof. R918's second kind of test, on these three, comes out against the
framing's being simpler to derive; it may still be simpler to read (one law in three roles, §12.3), which is a reading
and is not what was counted. Nothing new fell out.

**Note, 9 December 2026 (RCP).** The Möbius form of C's SHV route is 4 steps, not 7: the small turn's generator gives (1 + s²)·f constant directly, without going back through the circle, π-free until the total fixes the constant (`plans/rcp-plan.md`). C's verdict, equal, stands; the remark that the Möbius form is longer is withdrawn.
