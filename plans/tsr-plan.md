# TSR: is Tsirelson's setting the corner?

7 December 2026. Tom: "Test the corner and Tsirelson remark". The remark (Claude, after QSL, R1552, kept out of the
papers as untested): the CHSH bound 2√2 is reached at the polarizer slope √2 − 1, the corner's half-slope, so the best
Bell setting puts each of Bob's directions at the corner from Alice's on the Bloch (Poincaré) circle. Exact mathematics;
predictions committed before the run.

## What is known beforehand

Horodecki, Horodecki and Horodecki (1995): for a two-qubit state with correlation matrix T (T_ij = ⟨σ_i ⊗ σ_j⟩), the
largest CHSH value over all settings is 2√(t₁² + t₂²), t₁ ≥ t₂ the two largest singular values of T. From their proof:
Bob's two directions are b, b' = cos φ·c ± sin φ·c' (c, c' the singular directions), Alice's along T(b + b') and
T(b − b'), and the best φ has tan φ = t₂/t₁. So the angle between Alice's and Bob's directions is set by a slope, the
ratio of the state's two largest correlations, and it is the corner (slope 1) exactly when t₁ = t₂. The remark is then
true for the maximally entangled state and should fail for the others; the test checks this, and checks that the
corner, where it holds, does not move with the size of the correlations.

In the framing's words (a reading, not tested by the run): the corner is h = v between a named pair; here the pair is
the state's two correlations, and the setting sits at their ratio.

## Predictions (committed before the run)

Throughout, "the relative slope" of a pair is |a × b|/|a·b| on the Bloch sphere; the four pairs (a, b), (a, b'),
(a', b), (a', b') are read together, and the corner is slope 1.

T1. **Φ⁺, all settings.** S over four unit directions on the sphere (Alice a, a'; Bob b, b'), maximized from 2,000
    seeded random starts (scipy, BFGS on the angles; the writer's chart, comparison only): the largest S found equals
    2√2 to 10⁻⁹; at every start that reaches within 10⁻⁶ of it, all four Alice–Bob pairs have |a·b| = 1/√2 to 10⁻⁴
    (the corner: |cos| = |sin|), and a ⊥ a', b ⊥ b'. In slopes: the polarizer settings 0, 1 | √2 − 1, 1 − √2 give 2√2
    exactly in Q(√2) (QSL Q6), each pair's relative Bloch slope ±1.
T2. **Partly entangled, cos α|00⟩ + sin α|11⟩.** T = diag(sin 2α, −sin 2α, 1). For tan α = 1/2, 1/3, 1/5, 2/3 (so
    sin 2α = 4/5, 3/5, 5/13, 12/13): the maximum found equals 2√(1 + sin²2α) to 10⁻⁹; at the maximum the Alice–Bob
    relative slopes |tan| (from |a·b| and |a × b|) are sin 2α for both of Bob's directions against one of Alice's and
    1/sin 2α against her other (the slope and its reciprocal, from Horodecki's a ∥ c, a' ∥ c'), not 1, to 10⁻⁴; in exact Fractions, with the slope
    m = t₂/t₁, S² = 4(t₁ + m·t₂)²/(1 + m²) = 4(t₁² + t₂²), rational, no root and no trig.
T3. **The corner has no scale.** The Werner state p·|Φ⁺⟩⟨Φ⁺| + (1 − p)·I/4, p = 1, 3/4, 1/2, 1/√2 + 0.01, 1/3: the
    maximum 2√2·p to 10⁻⁹ and the relative slope 1 (the corner) at every p, to 10⁻⁴, including those below the
    violation threshold (p ≤ 1/√2, where S ≤ 2).
T4. **Any state.** 200 seeded random two-qubit density matrices (Ginibre, rank 1 to 4): the maximum found equals
    Horodecki's 2√(t₁² + t₂²) to 10⁻⁸ and the optimum's relative slopes are t₂/t₁ (two pairs) and t₁/t₂ (the other two) to 10⁻³; the corner (slope 1 within
    10⁻³) only where t₂/t₁ is within 10⁻³ of 1.

Kill: any of T1–T4 failing as stated. What a pass shows: the remark holds for the maximally entangled state (and any
state with t₁ = t₂, at any size), and in general the best setting sits at the slope t₂/t₁, the corner being the case of
two equal correlations. What a T1 or T3 failure would show: the remark wrong as stated. Classical throughout (Horodecki
1995); the reading is ours.

## Runs

(below, as they come out; nothing above this line edited after the run)
