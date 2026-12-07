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

### Run 1 (7 December 2026; `python3 runs/tsr/tsr.py`, 3.5 min; output `runs/tsr/tsr-run1.txt`)

T1, T2, T3 and T4 all killed, in their letter, by my measure of a pair. Every maximum found agreed with Horodecki's value
(T1 2√2 at all 2,000 starts; T2, T3, T4 to 10⁻¹⁵), a ⊥ a' and b ⊥ b' held, the exact Q(√2) slopes were ±1 and the
exact S² rational; but the four slopes read as |a × b|/|a·b| scattered (T1 worst |a·b| off 1/√2 by 0.71; T4 off at all
200 states). The cause: the correlation is a·T·b, not a·b. For Φ⁺, T = diag(1, −1, 1) mirrors one axis, so the optimum
is a whole family of settings, each with a·T·b at the corner and a·b anywhere; read in a plane the mirror leaves alone
(the polarizer case, QSL Q6) the two agree. A pair has to be read in the state's own frames.

### Run 2 (the pairing corrected; prediction committed before the run)

A pair is read as a against O·b, O = UVᵀ the orthogonal part of T = U·diag(t)·Vᵀ (unique where T is invertible); in the
singular frames this is Horodecki's: a ∥ c, a' ∥ c', O·b, O·b' = cos φ·c ± sin φ·c', tan φ = t₂/t₁. Predicted, with the
same starts (seed changed), states and tolerances as T1–T4:
- T1: every start within 10⁻⁶ of 2√2 has all four pairs at |a·O·b| = 1/√2 to 10⁻⁴, the corner.
- T2: slopes sin 2α (two pairs) and 1/sin 2α (two pairs) to 10⁻⁴.
- T3: slope 1 at every p to 10⁻⁴.
- T4: slopes t₂/t₁ and t₁/t₂ to 10⁻³ at every state; the corner only where t₂/t₁ is within 10⁻³ of 1.
Kill: any of these failing.

Run 2 (7 December 2026; `python3 runs/tsr/tsr2.py`, 3.5 min; output `runs/tsr/tsr2-out.txt`): **T1 and T3 not killed;
T2 and T4 killed.**
- **T1, not killed.** All 2,000 starts reached 2√2 (to 4·10⁻¹⁶), and at every one all four pairs sat at the corner,
  |a·O·b| = 1/√2, worst 5.6·10⁻⁸; a ⊥ a', b ⊥ b'. The optimum is a whole family of settings, and every member is at
  the corner.
- **T3, not killed.** Werner at p = 1, 3/4, 1/2, 0.717, 1/3: S = 2√2·p to 9·10⁻¹⁶ and all four slopes 1.0 at every p,
  below the violation threshold too. The corner does not move with the size of the correlations.
- **T2, killed.** S right at all four states, S² exact; the slopes came in m and 1/m (sin 2α = 4/5, 3/5, 12/13) but
  grouped by Bob's setting, not Alice's, and at sin 2α = 5/13 not m and 1/m at all (0.71, 12.1, 0.28, 0.95).
- **T4, killed.** S equal to Horodecki's at all 200 states (to 9·10⁻¹⁶); the slopes matched t₂/t₁ and t₁/t₂ at none.

Post hoc (`runs/tsr/tsr2-posthoc.py`, `tsr2-posthoc.txt`; after the kills, not a prediction): my predictions took
Horodecki's construction for the only optimum. It is one member of a family. The bound needs only that
u = (b + b')/|b + b'| and u' = (b − b')/|b − b'| span Bob's top singular plane, at any turn ψ within it; |Tu|² + |Tu'|²
is then t₁² + t₂² whatever ψ, and the slopes vary with ψ. On 40 fresh states: |Tu|² + |Tu'|² = t₁² + t₂² at 40/40, u
and u' in the top plane at 30/40 (the other 10 are the pure states, whose second and third correlations are equal, so
the top plane is not unique), ψ spread from 0.1° to 88° (the writer's chart). So for t₁ ≠ t₂ no Alice–Bob slope is
forced; for t₁ = t₂ every ψ gives the corner, which is why T1 and T3 held at every start.

What it shows: the remark is right for the maximally entangled state and its noisy (Werner) versions, more strongly than
stated: there the corner is forced, at every optimal setting and at every size of the correlations. For any state whose
two largest correlations differ, the best settings form a family with no fixed slope, and the corner is not singled out;
my "slope t₂/t₁" was one member of that family (Horodecki's), not the optimum. Read in the framing (a reading): the
corner belongs to a named pair, here the state's two largest correlations, and it is forced exactly when they are equal.
Classical throughout (Horodecki, Horodecki and Horodecki 1995).
