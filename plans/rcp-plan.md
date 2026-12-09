# RCP: the reimagined Cauchy, proved π-free

9 December 2026. Tom: "The fact that some derivations can be  done without pi is well known.   Whats new here is the
complete picture as to why, which needs the reimagined cauchy", then "It might be the reverse, pi free math is needed to
prove the reimagined cauchy", then "Yes" to this run. The claim to test: the heat 1/(1 + s²), the Cauchy with no
constant (R1600), is what a proof with no π, no angle and no total gives; the textbook's Cauchy is that heat with a total
declared, and its usual proofs carry π from the start because they go through an angle. Exact mathematics. A
reproduction (R1598): the invariant measure on the projective line is known; what is tested is that its proof needs no
π and stops at a free constant.

## The steps (fixed before the script is written)

On the line: a turn acts on slopes by tangent addition, g_a(s) = (s + a)/(1 − a·s), a rational map in s and a.
- **Existence.** f(s) = 1/(1 + s²) satisfies f(g_a(s))·g_a′(s) = f(s) for every a, as an identity of rational functions.
- **Uniqueness up to a constant.** A small turn is s ↦ s + a(1 + s²) + O(a²); a smooth density unmoved by every turn
  satisfies d/ds[(1 + s²) f] = 0, so f = C/(1 + s²) with C free.
- **The constant.** C is fixed only by declaring a total: ∫ f ds = 1 gives C = 1/π.

On the plane (the screen at one thumb, directions (s₁, s₂, 1)): turns of space act on (s₁, s₂) projectively; with the
turns written rationally (Cayley's parametrization by a skew matrix, no angle), the same three steps for
f = (1 + s₁² + s₂²)^(−3/2): existence as a rational identity in the Cayley parameters; uniqueness up to a constant from the
three small turns (the divergence of f times each generator vanishing); the constant fixed only by the total, 2π.

## Predictions

- **Q1.** On the line, existence and uniqueness up to a constant are proved by `runs/rcp/check.py` with no π in any
  expression before the total. Killed if sympy finds π in any of them, or either fails.
- **Q2.** The same on the plane for (1 + s₁² + s₂²)^(−3/2). Killed likewise.
- **Q3.** In both, the constant is left free by every step before the total, and the total is the only step with π
  (π on the line, 2π on the plane). Killed if any earlier step fixes the constant or needs π.

## Known beforehand

The invariant measure of the rotations on the projective line is ds/(1 + s²) up to a constant (Haar measure in the
slope chart; textbook); Lie's infinitesimal generators; Jaynes's transformation groups (1968), named in R243 as the
method; Cayley's rational parametrization of rotations (1846). What is searched before calling anything new: a prior
statement that the invariant weight is π-free up to its constant and that the constant is the only place π enters.

## What it corrects if it holds

DRV counted the SHV's Möbius route for C at 7 steps, its uniqueness "going back through the circle". The small-turn
argument does not go through the circle; a dated note is added to DRV (its verdict on C, equal, does not change: its
shorter SHV route was already 4 steps).

## Results (9 December 2026; `python3 -I runs/rcp/check.py`, output `runs/rcp/check.txt`, every step ok)

- **Q1 not killed.** On the line, f(g_a(s))·g_a′(s) = f(s) for every a holds as an identity of rational functions; the
  small turn's generator is 1 + s², and the smooth densities it leaves unmoved are C/(1 + s²) with C free. No
  expression before the total holds π.
- **Q2 not killed.** On the plane, with turns written by Cayley's rational parametrization (no angle), the 2D Cauchy
  (1 + s₁² + s₂²)^(−3/2) is unmoved by each of the three one-parameter turns that generate every turn; the small turn
  about the look forces a function of ρ = s₁² + s₂², and a tilt then forces 2(1 + ρ)G′ + 3G = 0, so
  G = C(1 + ρ)^(−3/2), C free. No expression before the total holds π.
- **Q3 not killed.** Every step before the total leaves C free; the total fixes it, C = 1/π on the line and 1/(2π) on
  the plane, and it is the only step with π.

What it rests on: a smooth density (a measure without one needs the longer Haar argument). Searched (two web
searches, snippet depth): the invariant measure ds/(1 + s²), its uniqueness via Haar measure on the circle and the
normalization 1/π are textbook, and Knight (1976), McCullagh (1996) and Kato and McCullagh characterize the Cauchy by
Möbius invariance with the constant carried throughout; a statement that the invariant weight is proved with no π and
no angle, stopping at a free constant that is the one place π enters, was not found at that depth.

**What it says.** The Cauchy's shape, on the line and on the plane, is proved by rational algebra and one derivative,
with no angle, no π and no total, and the proof stops at a free constant. The textbook's Cauchy is that weight with a
total declared; its usual proofs (a uniform angle, then the tangent; Haar measure on the circle) carry π from their
first step because they go through the angle. So Tom's reversal holds: the π-free proof is what gives the Cauchy
reimagined, the heat with no constant, and π enters only when the total is taken. A reproduction of a textbook measure;
the reading (the free constant as π's one door) was searched for and not found.

**DRV corrected.** DRV counted the SHV's Möbius route for its target C at 7 steps, its uniqueness "going back through
the circle". The small-turn argument does not: (1) the pair unmoved by turns; (2) so the slope's law is unmoved by every
tangent addition; (3) the generator gives (1 + s²) f constant; (4) the total fixes the constant. 4 steps, equal to the
polar proof, and π-free until the last. DRV's verdict on C (equal) stands; its remark that the Möbius form is longer is
withdrawn (a dated note there).
