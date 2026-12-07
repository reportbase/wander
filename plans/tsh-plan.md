# TSH: the heat of the best Bell settings

7 December 2026. Tom, after TSR (R1555): "I didn't understand. It's a heat map, with most density at the corner", then
"Yes" to Claude's offer to test that form. TSR tested a point (is the one best setting at the corner?), the conflation
R1540 rules out; this tests the heat map: over all of a state's best settings, is the density of the Alice–Bob slopes
greatest at the corner? Exact mathematics; predictions committed before the run.

## Set-up

A two-qubit state's correlations T have singular values t₁ ≥ t₂ ≥ t₃. TSR's post hoc (run 2) found the best CHSH
settings to be a family: Bob's u = (b + b')/|b + b'| and u' = (b − b')/|b − b'| any orthonormal pair in his top singular
plane, at a turn ψ there; then tan φ = |Tu'|/|Tu| sets b, b' = cos φ·u ± sin φ·u', and Alice's a ∥ Tu, a' ∥ Tu'.
A pair's slope s is read as in TSR run 2, a against O·b (O = UVᵀ), s = |a × O·b|/|a·O·b|; the four pairs (a, b), (a, b'),
(a', b), (a', b') are pooled. The heat is laid per unit of ln s (the ratio's own measure, R1539), the corner at ln s = 0.

The weight over the family is a choice (the open question of SPN §14): here ψ uniform on a half turn (the even turn of
Bob's plane), stated as such; H3 repeats with the optimizer's own landings as the weight.

## Predictions (committed before the run)

From the framing (Tom's statement), for every state:
H1. Φ⁺ and the Werner states: all the heat at s = 1 (known from TSR run 2; a check).
H2. Unequal correlations: the partly entangled states with sin 2α = 4/5, 3/5, 5/13, 12/13 and 200 seeded random states
    (TSR T4's kind): over the family, ψ uniform (10⁴ values a state, exact formulas, no optimizer), the median of the
    pooled slopes is at the corner, |median ln s| < 10⁻³, and the densest bin (width 0.05 in ln s) is the one holding
    ln s = 0.
H3. The same four partly entangled states, weighted instead by where 2,000 seeded optimizer starts land (only those
    within 10⁻⁹ of the maximum): |median ln s| < 0.05.
C. Control, classical and exact: four directions drawn uniformly on the sphere, no optimizing: a pair's |a·b| is uniform
   on [0, 1], so the median slope is √3 (ln s = 0.549), off the corner; 10⁵ seeded draws within 0.01 of it in ln s.

Kill: H2 or H3 failing at any state, or C off. What a pass would show: a state's best settings, taken together as a heat
map, are densest at the corner and have their median there, whatever its two correlations, while the one best point is
at the corner only when they are equal (TSR). What a failure would show: the heat of the best settings sits off the
corner when the correlations are unequal, and where.

## Runs

(below, as they come out; nothing above this line edited after the run)
