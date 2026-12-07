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

### Run 1 (7 December 2026; `python3 runs/tsh/tsh.py`, 4 min; output `runs/tsh/tsh-out.txt`)

Before any output, the family's S check was found wrong in my code (Alice's unnormalized direction dotted into b + b');
fixed to 2cos φ·|Tu| + 2sin φ·|Tu'| and the run started again. Then: **H1 and C not killed; H2 and H3 killed.**

- **H1, not killed.** With t₁ = t₂ every pair of every member of the family at ln s = 0 (to 4·10⁻¹⁶), S = 2√2 along it.
- **C, not killed.** Random settings: median ln s 0.547 against ln √3 = 0.549, off the corner, as known.
- **H2, killed.** The family's S equals Horodecki's at all 204 states, but the densest bin is off the corner at all 204,
  and the median is off by up to 1.1 in ln s. The median sits near the corner when the correlations are nearly equal
  (−0.0016 at t₂/t₁ = 0.92, −0.012 at 0.8) and drifts below it as they part (−0.063 at 0.6, −0.20 at 0.38).
- **H3, killed.** The optimizer's 2,000 landings give the same medians (−0.012, −0.063, −0.200, −0.002), so the two
  weights agree; quartiles ±0.223, ±0.511, ±0.956, ±0.080.

Post hoc (`runs/tsh/tsh-posthoc.py`, `tsh-posthoc.txt`; after the kills, not a prediction): the heat spreads between
about m and 1/m (m = t₂/t₁) and piles at its ends, the densest bin near the lower end (−0.298 at m = 0.8, against
ln m = −0.223), with little at the corner (10% within |ln s| < 0.05 at m = 0.8, 2.5% at 0.38). Its quartiles are ±ln m to
four digits for m = 0.92, 0.8, 0.6 and 0.38 (not at m = 0.1, where the upper quartile is +0.51), noticed here and not
explained.

What it shows: as a heat map, the best Bell settings are densest at the corner only when the state's two largest
correlations are equal (then all of the heat is there). When they differ, the heat lies across a band from about m to
1/m, densest at its ends, not at the corner; the corner is near its middle (the median) only while the two are close.
So Tom's statement holds for the maximally entangled state and its noisy versions, and fails as a peak for every other
state tried. The weight over the family (ψ uniform) is a choice; the optimizer's own landings gave the same answer.
