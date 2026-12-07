# QRC: the read's heat and the uniform measure on quantum states, real against complex

7 December 2026. Tom: "Take a look at quantum physics, what does our framing suggest", then "1 then 2" to Claude's two
proposed tests; this is the first. Exact, predictions committed before the run.

## What is asked

Under R1540 a read is the whole heat map over directions, the Cauchy law of the slope s. The quantum counterpart of a
distribution over all directions is the uniform (unitarily invariant) measure on pure states. Claude's claim, to be
checked: with real amplitudes the two coincide; with complex amplitudes they do not.

For a state with amplitudes (ψ₀, ψ₁), the reading is ζ = ψ₁/ψ₀ and Born's weight p = 1/(1 + |ζ|²) (R1290).

## Predictions (committed before the run)

R1. **Real qubit (a rebit), uniform over its circle of states:** ζ is exactly the standard Cauchy, density
    1/(π(1 + ζ²)); |ζ| has median 1 (the corner); p is arcsine distributed, density 1/(π√(p(1 − p))).
R2. **Complex qubit, uniform over the Bloch sphere (Haar on CP¹):** ζ has density (1/π)·1/(1 + |ζ|²)² in the plane, not
    the 2D Cauchy (1/(2π))·1/(1 + |ζ|²)^(3/2); P(|ζ| ≤ r) = r²/(1 + r²), median |ζ| = 1 (the corner kept); p is uniform
    on [0, 1]. The 2D Cauchy would give P(|ζ| ≤ r) = 1 − 1/√(1 + r²), median √3: so the two laws part.
R3. **d levels:** the ratio of two amplitudes of a uniform state is the standard Cauchy for real amplitudes at every
    d ≥ 2, and P(|ζ|² ≤ x) = x/(1 + x) for complex at every d ≥ 2; the corner the median in both, the Born weight of
    one level Beta(½, (d − 1)/2) real and Beta(1, d − 1) complex.
R4. Exact by symbolic integration (sympy) of the change of variables; a seeded sample of 10⁶ states (Gaussian vectors
    normalized) for each case and d = 2, 3, 5 within 4 standard errors of the exact quantiles at 0.1, 0.25, 0.5, 0.75,
    0.9.

Kill: any of R1–R4 failing as stated. What a pass shows: the read's heat is quantum mechanics' uniform state measure
exactly for real amplitudes; complex amplitudes add a second direction (the relative phase) and change the law, keeping
only the corner. Classical facts (Haar measure, Fubini–Study); the reading the framing's.

## Runs

(below, as they come out; nothing above this line edited after the run)
