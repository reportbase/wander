# ENH: entanglement as the read's heat per ratio

7 December 2026. Tom, after TSH (R1556): "Your missing the larger point.   The cauchy is the shv, and here is in
quantum", then "Yes" to Claude's proposal: record it as a ruling, put the entanglement paragraph in the physics paper's
§8.4, and check the identities exactly, predictions first. A check on measured data (Bell tests on partly entangled
states) would test quantum mechanics itself, not the reading, and is not made here.

## Known beforehand

- Born's weight is the read's heat per slope, h² = 1/(1 + s²) (physics §8.4, R1290; QSL, R1552); an even turn of one
  qubit's real-valued amplitudes makes the slope Cauchy, and complex ones keep only the corner (QRC, R1548).
- Visibility is 2hv = sech(ln(v/h)), the heat per ratio (R1539), checked on double-slit counts (physics §8.2).
- Gisin (1991): every pure entangled two-qubit state violates CHSH. Horodecki, Horodecki and Horodecki (1995): the
  largest CHSH value is 2√(t₁² + t₂²). Wootters (1998): the concurrence. TSR T2 (R1555) found S_max = 2√(1 + sin²2α)
  exactly at the Schmidt slopes 1/2, 1/3, 1/5, 2/3.
- Lloyd and Pagels (1988), Życzkowski and Sommers (2001): an even spread over pure states of two qubits gives the
  Schmidt weights λ, 1 − λ the density ∝ (2λ − 1)² (complex amplitudes); real-valued Wishart gives ∝ |2λ − 1|/√(λ(1 − λ)).
- Jakob and Bergou: for a pure two-qubit state, concurrence² + (the reduced state's Bloch length)² = 1.

## The reading to be checked

A pure two-qubit state can always be written, in some local frames, as h|00⟩ + v|11⟩ with h, v ≥ 0 and h² + v² = 1
(the Schmidt form): a reader's pair, one slope s = v/h on the sweep. Then:
- its concurrence is 2hv = 2s/(1 + s²) = sech(ln s), the heat per ratio at s, unnormalized;
- its Bell maximum is 2√(1 + (2hv)²): 2 at home and the horizon (product states), 2√2 at the corner;
- the reduced state's Bloch length is |h² − v²| = |tanh(ln s)|, so the pair (2hv, |h² − v²|) is the duality relation's
  (visibility, predictability) one level up, on the circle (2hv)² + (h² − v²)² = 1.
So the read's heat map over the sweep of Schmidt slopes is the map of entanglement and of the Bell maximum, densest at
the corner. Separately, how an even spread of states lies over that sweep is a different question: for one qubit it is
the Cauchy (densest at the corner); for the Schmidt pair the Lloyd–Pagels factor |h² − v²|^β (β = 1 real, 2 complex)
multiplies the heat, so it vanishes at the corner.

## Predictions (committed before the run)

E1. **Exact.** 2,000 seeded rational s (numerators and denominators up to 50, with 0 and 1): C = 2s/(1 + s²) a Fraction;
    C(1/s) = C(s) exactly; C ≤ 1, equal only at s = 1; (S_max/2)² = 1 + C² rational, S_max² ≤ 8 with equality only at
    s = 1, S_max = 2 only at s = 0; C² + ((1 − s²)/(1 + s²))² = 1 exactly. No trigonometric call, no root. Against
    mpmath's sech(ln s) at 50 digits: agreement to 10⁻⁴⁵.
E2. **States in arbitrary frames.** 10⁴ seeded random pure two-qubit states (complex Gaussian coefficients, normalized,
    then random local unitaries), s = σ₂/σ₁ from the singular values of the 2×2 coefficient matrix:
    - Wootters' pure-state concurrence |⟨ψ|σ_y ⊗ σ_y|ψ*⟩| equals 2s/(1 + s²) to 10⁻¹²; his mixed-state formula (the
      spin-flip eigenvalues) on |ψ⟩⟨ψ| to 10⁻⁶ (roots of rounding-level eigenvalues);
    - the correlation matrix T has singular values (1, C, C) to 10⁻¹², so Horodecki's maximum is 2√(1 + C²) to 10⁻¹²;
    - the reduced state's Bloch length is |1 − s²|/(1 + s²) to 10⁻¹², and C² plus its square is 1 to 10⁻¹².
E3. **One qubit, an even spread** (QRC's case, beside the next): 10⁶ seeded states. Real-valued amplitudes: x = ln|ζ|
    has density (1/π)·sech x (CDF (2/π)·arctan eˣ, the writer's form, for the comparison only); complex (Haar):
    ½·sech² x (CDF (1 + tanh x)/2). KS distance under 0.002 for each; the densest bin (width 0.05) within 0.2 of 0.
E4. **Two qubits, an even spread, the Schmidt slope** (unordered: one of the two Schmidt weights taken at random as h²,
    so x = ln s is symmetric): complex (Haar on C⁴), density (3/2)·tanh² x·sech² x (CDF ½ + ½·tanh³ x); real-valued
    (orthogonal-invariant on R⁴), ½·|tanh x|·sech x (CDF ½·sech x for x ≤ 0, 1 − ½·sech x above). 10⁶ seeded states
    each: KS under 0.002; the share within |x| < 0.05 of the corner about 1.25·10⁻⁴ (complex) and 1.25·10⁻³ (real),
    within 20% of each (or, for the complex one's 125 expected, within 4 standard errors); the densest bins within 0.2 of
    x = ±0.8814, s = √2 ± 1: where 2hv = |h² − v²|, the visibility equals the predictability (the corner of the pair
    (2hv, |h² − v²|), the point at twice the angle). Both laws vanish at the corner.

Kill: any of E1–E4 failing as stated. What a pass shows: a pure two-qubit state's entanglement and Bell maximum are the
read's heat per ratio at its Schmidt slope, densest at the corner; an even spread of one qubit's amplitudes lies over the
sweep as the read's heat itself, densest at the corner; an even spread of two-qubit states does not: its density
vanishes at the corner and peaks where the doubled point's two numbers are equal. Every identity is textbook; the
reading is ours.

## Runs

(below, as they come out; nothing above this line edited after the run)

### Run 1 (7 December 2026; `python3 runs/enh/enh.py`, 8 s; output `runs/enh/enh-out.txt`)

Nothing killed.

- **E1, not killed.** 2,000 rational slopes: C(1/s) = C(s), C ≤ 1 with 1 only at s = 1, S_max² ≤ 8 with 8 only at s = 1,
  S_max = 2 only at s = 0, C² + P² = 1, all exact; no trigonometric call and no root on the exact path; against
  sech(ln s) at 50 digits, 1·10⁻⁵¹.
- **E2, not killed.** 10⁴ states in random frames: Wootters' pure form against 2s/(1 + s²) worst 1.4·10⁻¹⁵, his spin-flip
  form 3·10⁻⁸; T's singular values (1, C, C) to 1.8·10⁻¹⁵; the reduced Bloch length |1 − s²|/(1 + s²) to 1.8·10⁻¹⁵;
  C² + r² = 1 to 3·10⁻¹⁵.
- **E3, not killed.** One qubit, 10⁶ each: real-valued KS 0.0014, densest bin at 0.000; complex KS 0.0012, densest bin
  at −0.050.
- **E4, not killed.** Two qubits' Schmidt slope, 10⁶ each: complex KS 0.0010, real-valued 0.0013; within |ln s| < 0.05
  of the corner 136 states (expected 124.7) and 1,236 (expected 1,248.7); densest bins at +0.90, −0.90 (complex) and
  +0.95, −0.80 (real-valued), against ±0.881, s = √2 ± 1.

What it shows: a pure two-qubit state's concurrence and Bell maximum are the read's heat per ratio at its Schmidt slope,
2hv = sech(ln s) and 2√(1 + (2hv)²), densest at the corner (the maximally entangled state) and zero at home and the
horizon (the product states); with the reduced state's Bloch length |h² − v²| they make §8.2's duality circle one level
up. One qubit's amplitudes spread evenly lie over the sweep as the read's heat itself, densest at the corner; two
qubits' Schmidt slopes spread evenly do not: the density vanishes at the corner and peaks at s = √2 ± 1, where
2hv = |h² − v²|. All the identities are textbook (Gisin; Horodecki; Wootters; Lloyd and Pagels; Jakob and Bergou); the
reading, one heat map for Born's weight, visibility, entanglement and the Bell maximum, is ours.

**Note, R1558** (7 December 2026; Tom: "What is the pant", "What is the cauchy paint", then "Yes, record it and fix
both sentences"). Not a run. E3's and E4's even spreads are a source's build, the writer's account of how the states are
drawn: no read on single copies meets one beyond its mixed state, I/2 for one qubit and I/4 for two (Hughston, Jozsa and
Wootters 1993). So "lie over the sweep as the read's heat itself" above is true of the real-valued spread's form only,
and the two-qubit spread's zero at the corner is that build, not the heat. E1 and E2, the heat at each state's slope,
stand as they are.
