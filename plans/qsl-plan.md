# QSL: quantum mechanics with arctan replaced by slopes

7 December 2026. Tom: "Does quantum use arctan", then, to Claude's answer (arctan enters where a ratio of amplitudes is
turned into an angle: the Bloch angle, a phase, a mixing angle, a resonance's phase shift), "Let's re place arctan".
Exact mathematics; predictions committed before the run.

Known beforehand: QBT (`plans/qbt-plan.md`, 16 Oct) checked that the qubit's amplitude ratio is the half-slope of its
Bloch point (the half angle) and QRC (R1548) the Born weight 1/(1 + |ζ|²). Every formula below is classical (Cayley,
Rodrigues, stereographic projection, the two-level system, Breit–Wigner); what is tested is that each place arctan
stands can be done in slopes exactly, with no trigonometric call, and where it cannot.

## What replaces arctan

The writer's trig form is given beside each for the comparison only (R793).

- **A state.** The ratio ζ = ψ₁/ψ₀, a Gaussian rational (∞ for |1⟩). Not the Bloch angle θ = 2·arctan|ζ|.
- **A measurement.** The probability of finding state ζ along the direction whose state is η:
  P(ζ, η) = |1 + η̄ζ|² / ((1 + |ζ|²)(1 + |η|²)) (the writer's cos²(Θ/2), Θ the angle between the Bloch points).
- **A phase.** The pair (A, B) of e^{iφ} ∝ A + iB with a count of quarter turns, as RGH; a phase step by its half-slope
  t, e^{iφ} = (1 + it)/(1 − it).
- **A gate.** A rotation by its Rodrigues vector, the half-slope along a rational unit axis, g = t·n:
  U ∝ I − i(g·σ). Two gates compose by Rodrigues' rule g₃ = (g₁ + g₂ + g₂ × g₁)/(1 − g₁·g₂) (the order: g₁ first),
  rational in, rational out.
- **A mixing.** H = [[E₁, V], [V, E₂]], Δ = E₁ − E₂: the Rabi amplitude sin²2θ = 4V²/(Δ² + 4V²), rational; the
  mixed state's ratio ζ = (√(Δ² + 4V²) − Δ)/(2V), one root (the same root the energies need). Not θ = ½·arctan(2V/Δ).
- **A resonance.** The phase shift kept as the pair (E₀ − E, Γ/2), its quarter turn counted where E passes E₀;
  sin²δ = (Γ/2)² / ((E − E₀)² + (Γ/2)²).
- **Polarizers.** An analyser's axis by its slope m (the direction (1, m)); for a pair in Φ⁺,
  E(mₐ, m_b) = 2(1 + mₐm_b)² / ((1 + mₐ²)(1 + m_b²)) − 1 (the writer's cos 2(a − b)).

## Predictions (committed before the run)

Q1. **Measurement.** 2,000 seeded pairs (ζ, η) of Gaussian rationals (and ∞): every P(ζ, η) an exact rational in [0, 1],
    P(ζ, η) + P(ζ, −1/η̄) = 1 exactly (the opposite outcome), and equal to cos²(Θ/2) from the Bloch angles (arctan,
    arccos; mpmath, 50 digits) to 10⁻⁴⁵. Zero trigonometric calls and zero roots on the slope path.
Q2. **Gates.** Seeded sequences of 30 gates, each a rational half-slope on one of the rational unit axes
    (1,0,0), (0,1,0), (0,0,1), (1,2,2)/3, (2,3,6)/7, (2,6,9)/11: the state after the sequence exact in Q(i) (as a ratio),
    its Born weights equal to the trig version (rotation matrices from cos and sin of 2·arctan t) to 10⁻⁴⁰; the
    Rodrigues composition of all 30 a rational vector whose single gate gives the same final state exactly. Where the
    composite turn is a half turn (1 − g₁·g₂ = 0) Rodrigues' g is infinite; kept as its projective pair, not a pole.
    Zero trigonometric calls and zero roots on the slope path.
Q3. **Interference.** A Mach–Zehnder with a phase step of half-slope t: the bright port's weight 1/(1 + t²), exact for
    rational t, equal to cos²(φ/2) to 10⁻⁴⁵; a phase built of k steps composed as ∏(1 + itⱼ)/(1 − itⱼ) carries its
    quarter-turn count, and the weight at t → ∞ (φ = π) is 0 exactly, not a pole.
Q4. **Mixing.** 500 seeded rational (Δ, V): sin²2θ exact rational, equal to sin²(arctan(2V/Δ)) to 10⁻⁴⁵; ζ with one
    square root, equal to tan(½·arctan(2V/Δ)) to 10⁻⁴⁵; the transition probability at the time steps where the
    precession's half-slope τ is rational (the step n·τ composed as (1 + iτ)ⁿ) exact rational, equal to
    sin²2θ·sin²(Ωt/2) to 10⁻⁴⁰.
Q5. **Resonance.** E across E₀ on a rational grid: sin²δ exact rational, equal to sin²(arctan((Γ/2)/(E₀ − E))) (taken
    on its branch) to 10⁻⁴⁵; the quarter-turn count steps by one exactly at E = E₀, where sin²δ = 1.
Q6. **Bell.** Settings by slope, Alice 0 and 1, Bob 2/5 and −2/5: CHSH S = 82/29 exactly (> 2, < 2√2; computed by hand
    beforehand, so a check of the code). Bob's slopes √2 − 1 and 1 − √2: S = 2√2 exactly in Q(√2). A seeded search of 10⁵
    rational slope quadruples (denominators up to 1,000): every S an exact rational, none at or above 2√2, the largest
    within 10⁻³ of it.
Q7. **Where the angle stays.** Time evolution e^{−iEt/ħ} at an arbitrary t: its half-slope is tan(Et/2ħ), so a time
    carried in as an amount needs the angle (one tan a time), as the Regge action needed the deficit as an angle (RGH,
    RG3). Counted in Q4's comparison: the slope path at rational τ has none; at a given t it has one.

Corrected before the run (7 Dec, found while writing the script; nothing had been run; the lines above are as first
committed):
- Q4: the comparison is with the two-argument arctan, atan2(2V, Δ), not arctan(2V/Δ): for Δ < 0 the principal value
  puts θ a quarter turn off, and tan(θ) becomes −1/ζ. This is the branch the slope form keeps by itself.
- Q6: a random search of 10⁵ quadruples lands within 10⁻³ of the optimum only by luck (about one hit expected), so the
  third clause is replaced: Bob's slopes ±b with b the convergents of √2 − 1 (2/5, 5/12, 12/29, 29/70) give
  S = (2 + 4b − 2b²)/(1 + b²), rising to 2√2 and below it at every one (2√2 − S under 10⁻³ from 5/12 on); the random
  search kept only for "none at or above 2√2".

Kill: any of Q1–Q6 failing as stated, or Q7's count other than stated. What a pass shows: the places quantum mechanics
uses arctan (the Bloch angle, a phase, a gate, a mixing angle, a phase shift, an analyser's angle) can each be held as a
slope or half-slope with a quarter-turn count, exactly, with no trigonometric call; the angle enters with a measured
amount carried in (a time, a path length), where R1525 puts it. What it does not show: anything about nature beyond the
textbook; this is a rewriting checked to the last digit.

## Runs

(below, as they come out; nothing above this line edited after the run)

### Run 1 (7 December 2026; `python3 runs/qsl/qsl.py`, 10 s; output `runs/qsl/qsl-run1.txt`)

Q3 killed by my code: the composed phase's weight was read from the remainder after the quarter turns, not from the
whole (an odd count swaps cos² and sin²), and a negative step was normalized as three quarter turns forward, so the
count was right only up to whole turns. Everything else as in run 1b, the same to the digit.

### Run 1b (the two Q3 faults fixed: a negative step is n = −1; the weight is A² or B² by the count's parity; output `runs/qsl/qsl-out.txt`)

Nothing killed.

- **Q1, not killed.** 2,000 pairs (with ζ = 0 and ∞ among them): every P(ζ, η) an exact rational in [0, 1], P and the
  opposite outcome's adding to 1 exactly, against cos²(Θ/2) from the Bloch angles worst 4·10⁻⁵¹. No trigonometric call,
  no root.
- **Q2, not killed.** 200 sequences of 30 gates on the six rational axes: the one composite gate (its quaternion, kept
  as a projective pair) gives the same ray exactly; the stepwise Rodrigues vector equals it wherever it is finite; 6
  sequences met a half turn on the way, where Rodrigues' g is infinite and the pair carried on. Born weights against the
  cos/sin matrices worst 7·10⁻⁵¹. No trigonometric call, no root.
- **Q3, not killed.** One phase step: the bright port's weight 1/(1 + t²) exactly, worst 3·10⁻⁵¹ against cos²(φ/2);
  t = ∞ gives 0 exactly. 300 composed phases of 1 to 12 steps: every quarter-turn count right, worst 2·10⁻⁵⁰.
- **Q4, not killed.** 500 mixings: sin²2θ = 4V²/(Δ² + 4V²) worst 4·10⁻⁵¹, no call; ζ with one root each and no trig,
  worst 4·10⁻⁵⁰ (relative). Rabi evolution in eight Pythagorean mixings (ζ rational), 160 runs of up to 15 steps of a
  rational half-slope: the transition probability exact, worst 2·10⁻⁵⁰ against sin²2θ·sin²(Ωt/2). No call.
- **Q5, not killed.** 41 energies across E₀: sin²δ exact, worst 1·10⁻⁵¹; the quarter-turn count steps once, by one,
  exactly at E = E₀, where sin²δ = 1. No call.
- **Q6, not killed.** S = 82/29 at slopes 0, 1 | 2/5, −2/5; S = 2√2 exactly in Q(√2) at √2 − 1, 1 − √2. The
  convergents 2/5, 5/12, 12/29, 29/70 give 2√2 − S = 8·10⁻⁴, 2·10⁻⁵, 7·10⁻⁷, 2·10⁻⁸, rising and always below. 10⁵ random
  rational quadruples: none at or above 2√2 (best 2.82670). No call.
- **Q7, as stated.** At a rational half-slope the slope path took no call; for a time carried in as an amount
  (t = 0.37) the half-slope took one tan.

What it shows: every place quantum mechanics uses arctan that was tried (the Bloch angle, a measurement's probability, a
phase and its winding, a gate and the composition of gates, a mixing angle, a resonance's phase shift, a polarizer's
setting and the CHSH value) holds exactly in slopes and half-slopes with a count of quarter turns: rational in,
rational out, no trigonometric call, a root only where the energies already need one (the mixed state's ratio). Born's
weight is the slope's, 1/(1 + s²), throughout. The angle enters with a measured amount carried in: a time (one tan a
time), as the Regge action needed the deficit as an angle (RGH, RG3), where R1525 puts it. Every formula is textbook
(Cayley, Rodrigues, stereographic projection, the two-level system, Breit–Wigner); this is a rewriting checked to the
last digit, not a claim about nature. Not tried: many qubits (entangled states beyond the Bell pair), continuous
variables, the phase of a path length.
