# CUB: the turn and the scale in one word, the dial on Z[∛2]

*Plan, predictions and kills written 17 December 2026, before the run's script and before any prime's word, angle or
scale was computed (Claude; Tom: "proceed per your suggestions", after RQF; the suggestion was Q(∛2)). The code was
checked free first (no `plans/cub-plan.md`, no `runs/cub/`, no CUB in SPN). The integer tests below were checked and
timed beforehand on 1,531 random elements of the ring (not primes; all agreed with float64, 0.83 ms an element for
10 + 10 bits). The bands were simulated from the design alone (the count of prime ideals by residue, no generator, no
word; `runs/cub/bands.py`, `bands.txt`, R1668). Nothing above the "Runs" line is edited after a run.*

## The question

The dial read the imaginary quadratic fields (GPD, EIS, CLS) and found the turn's Cauchy, and the real one (RQF) and
found the scale law, dx/x. Q(∛2) is a cubic field with one real place and one complex pair: its numbers have both a
scale (the real image against the complex one) and a turn (the complex image's direction). Does one dial, in integers,
write a prime ideal's place as a word of two parts, an angle part and a scale part, exactly; does each part fill its
own law, the turn's and the scale's; and are the two parts independent, as Hecke's theorem says?

## Worked out before the run

- **The ring.** θ = ∛2, Z[θ] the ring of integers, class number 1, discriminant −108. An element γ = a + bθ + cθ² has
  the real image σ₁(γ) = a + bθ + cθ² and the complex one σ₂(γ) = a + bθω + cθ²ω̄, ω = e^{2πi/3}; its norm
  N(γ) = a³ + 2b³ + 4c³ − 6abc = σ₁|σ₂|². The units are ±εⁿ, ε = 1 + θ + θ² (norm 1, ε⁻¹ = θ − 1).
- **The place.** A degree-1 prime ideal 𝔭 of norm p is (α) with N(α) = p. Its place is on a torus: the scale
  U = log(σ₁²/|σ₂|²) / (3 log ε), which a unit ε moves by exactly 1, and the angle Φ = arg σ₂ / π (mod 1), which −1
  moves by 1. α is put in the strip U ∈ [0, 1) by units, its sign so that σ₁ > 0; then Φ is fixed. The strip is a
  fundamental domain of the torus (the unit moves Φ too, by a = arg σ₂(ε)/π = 0.18777, a shear), so Hecke's evenness on
  the torus is the even measure on the strip: U and Φ uniform and independent.
- **Every test a sign of integers.** The sign of σ₁(γ) is the sign of N(γ) (|σ₂|² > 0). U(γ) ≥ 0, that is
  σ₁(γ)² ≥ |σ₂(γ)|², is the sign of σ₁ of γ² − N(γ)/γ = 3(2bc + abθ + acθ²), so the sign of N(2bc, ab, ac). The sign of
  Im σ₂(γ) is the sign of b − cθ, so of b³ − 2c³; the sign of Re σ₂(γ) is the sign of σ₁(2a − bθ − cθ²), so of its norm.
- **The dial, two parts.** The scale part: square γ (U doubles), then if U ≥ 1, that is U(γ(θ − 1)) ≥ 0, the bit is 1
  and γ becomes γ(θ − 1), the unit turning it back. The angle part: with Im σ₂ ≥ 0 (γ negated if not), the bit is
  Re σ₂ < 0, then square and negate if Im σ₂ < 0, the half turn as on Z[√−5]. Ten bits each: a 20-bit word, 1,024 cells
  a coordinate. No ∛2, no √3, no π, no logarithm.
- **No edge, ever.** An angle edge needs σ₂(α^{2^m}) real, so α^{2^m} rational, so 𝔭^{2^m} the ideal of a rational number:
  impossible for a degree-1 unramified prime. A scale edge needs |σ₁| = |σ₂| for α^{2^m}ε^{−k}, so
  its cube is ± its norm times a root of unity, again a degree-1 prime's power equal to a rational one: impossible.
- **Three that sum to nothing.** Over a fully split p the three ideals multiply to (p): their generators' product is
  ±p εᵏ, k ∈ {0, 1, 2}, so their U sum to k and their Φ to k·a (mod 1). The control carries this (`bands.py`).
- **The two laws.** U even makes r = |σ₁/σ₂| fill dr/r on [1, ε^{3/2}), the scale law, its median ε^{3/4} = 2.747065
  (even in r itself would give 4.273183). Φ even makes the slope s = Im σ₂ / Re σ₂ fill the turn's Cauchy, 1/(1 + s²),
  its lower quartile at the corner, s = 1.

## Known beforehand

- Hecke (1918, 1920): the prime ideals of a number field are evenly spread on the torus of Grössencharaktere; for a
  field of signature (1, 1) that torus is two-dimensional, one scale and one angle. The splitting of p in Q(∛2) (2 a
  cube mod p) is classical (Euler, Gauss; p ≡ 1 mod 3 splits fully exactly when p = x² + 27y²). ε = 1 + ∛2 + ∛4 is the
  fundamental unit (Dirichlet's unit theorem; regulator log ε = 1.3475).
- The dial's runs: GPD, EIS, CLS (the turn's Cauchy, every word exact, Var/mean 0.35 to 0.55 at K = 256 and 10⁸) and
  RQF (the scale law, 0.410).

## The route

- The generators: every γ with σ₁ ∈ (0, ε X^{1/3}] and |σ₂| ≤ X^{1/3}, X = 10⁸ (a superset of every normalized
  generator), enumerated over (b, c) with a's range from the two bounds; kept when N(γ) = p is a prime ≥ 5 and, by the
  integer tests, U(γ) ∈ [0, 1). Each kept γ is one degree-1 prime ideal.
- Each kept γ's 20-bit word by the dial (gmpy2, four processes). The route through ∛2, √3, π and the logarithm:
  floor(1024 U), floor(1024 Φ) at 50 digits for every ideal with p ≤ 10⁷, and in float64 for all.
- The triples: over each fully split p ≤ 10⁸, the product of its three generators, in integers, against ±p εᵏ.
- Bytes: the top 8 bits of each part, 256 slots, at 10⁵, 10⁶, 10⁷; in two dimensions 16 × 16 cells.
- Variance: Var/mean over moving windows of 1024/K cells on each part's circle, K = 16 to 256; in two dimensions over
  fixed g × g cells on the strip, K = g² = 16 to 1,024; at 10⁷ and 10⁸.

## The bands (from `bands.txt`)

| | |
| --- | --- |
| degree-1 prime ideals to 10⁵, 10⁶, 10⁷, 10⁸ | 9,483; 78,361; 664,144; 5,760,342 |
| median of r, 99% band at 10⁸ | 2.743968 to 2.750206 (ε^{3/4} = 2.747065) |
| slope at Φ's lower quartile, 99% band | 0.996788 to 1.002898 (the corner, 1) |
| correlation of U and Φ, 99% band | −0.001140 to 0.001052 |
| Var/mean control 2.5% at 10⁷, U, K = 16 … 256 | 0.494, 0.622, 0.725, 0.804, 0.846 |
| … Φ | 0.480, 0.612, 0.745, 0.826, 0.862 |
| … 2D, K = 16, 64, 256, 1,024 | 0.415, 0.687, 0.807, 0.900 |
| Var/mean control 2.5% at 10⁸, U | 0.524, 0.642, 0.755, 0.822, 0.882 |
| … Φ | 0.532, 0.587, 0.730, 0.802, 0.870 |
| … 2D | 0.406, 0.684, 0.831, 0.914 |

## Predictions

- **Q1 (exact).** Every word, both parts, equals the 50-digit route's for every ideal with p ≤ 10⁷; no edge met to 10⁸.
- **Q2 (the counts).** The kept generators number exactly the residue count: one for each p ≡ 2 (mod 3), three for each
  fully split p, none for the rest, each p's count as its residue says.
- **Q3 (the triples).** Over every fully split p ≤ 10⁸ the three generators multiply to ±p εᵏ with k ∈ {0, 1, 2}, in
  integers.
- **Q4 (Hecke, each part and both).** The largest deviation of the 256 slots falls from 10⁵ to 10⁶ to 10⁷, in U, in Φ,
  and in the 16 × 16 cells.
- **Q5 (the two laws).** At 10⁸ the median of r and the slope at Φ's lower quartile lie in their 99% bands: the scale
  law in one part and the turn's Cauchy in the other, its quartile at the corner.
- **Q6 (independent).** At 10⁸ the correlation of U and Φ lies in its 99% band.
- **Q7 (more even than chance).** Var/mean below the control's 2.5% point at every K, in U, in Φ and in two dimensions,
  at 10⁷ and 10⁸.

**Reported, not predicted:** the largest-deviation slots and any hole (the rational primes, inert, would sit at Φ = 0
and U = 0; none is a degree-1 ideal); float64's disagreements; the 2D Var/mean beside the one-dimensional ones and the
earlier lattices'; the time.

## Kills

- **UK1:** a word differing from the 50-digit route's, or an edge met.
- **UK2:** a count not equal to the residue count, in total or for any p.
- **UK3:** a triple whose product is not ±p εᵏ, k ∈ {0, 1, 2}.
- **UK4:** a largest deviation not falling at each step, in any of the three.
- **UK5:** either statistic outside its band.
- **UK6:** the correlation outside its band.
- **UK7:** Var/mean at or above the control's 2.5% point at any K or X, in any of the three.

A reproduction whichever way it falls: Hecke's evenness on the two-dimensional torus, the splitting law and the unit
are classical. What would be the series': the turn's law and the scale's met in one word of one field, each read
exactly in integers by the same two steps, the bit and the handover.

## Runs

### Run 1 (17 December 2026): none killed

`runs/cub/cub.py`, `runs/cub/run1.txt`; `runs/cub/after1.py`, `after1.txt` (worked out after, R1599).

- **Q2 held.** 5,760,342 normalized generators to 10⁸ (664,144 to 10⁷), each prime's count as its residue says: one for
  p ≡ 2 (mod 3), three for each fully split p, none for the rest.
- **Q3 held.** Over all 959,802 fully split p the three generators multiply to ±p εᵏ in integers: k = 1 for 479,901,
  k = 2 for 479,901, k = 0 never (three scales in [0, 1) cannot sum to 0).
- **Q1 held.** Every 20-bit word written in integers with no edge met (1,090 s on four processes); all 664,144 to 10⁷
  equal the 50-digit route's, which needs ∛2, √3, π and the logarithm, and float64 agrees on all 5.76 million.
- **Q4 held.** The largest deviation of the 256 slots falls 0.755, 0.228, 0.070 (U), 0.377, 0.128, 0.043 (Φ) and
  0.406, 0.121, 0.031 (16 × 16 cells) at 10⁵, 10⁶, 10⁷.
- **Q5 held.** At 10⁸ the median of r = |σ₁/σ₂| is 2.747413 against ε^{3/4} = 2.747065 (even in r would give 4.273),
  and the slope at Φ's lower quartile 0.999968 against the corner, 1: the scale law in one part of the word and the
  turn's Cauchy in the other.
- **Q6 held.** The correlation of U and Φ is −0.000055.
- **Q7 held.** Var/mean below the control's 2.5% point at every K and both X, in U, Φ and two dimensions. At 10⁸, K = 256:
  0.654 (U), 0.390 (Φ), 0.349 (2D); at K = 1,024 in 2D 0.500.
- **Fell out (R1599; `after1.py`).** U's slot 87 is high at every X (z 4.59, 4.00, 3.55 at 10⁵, 10⁶, 10⁷; 1.92 at 10⁸).
  It is r = 2, U = 2 log 2 / (3 log ε) = 0.342961: the generators on the planes c = 0 and b = 0, the binary cubic forms
  a³ + 2b³ and a³ + 4c³, have r at most 2 (r² = (1 + x)²/(1 − x + x²), largest at x = 1) and crowd at that edge. They
  are 3.6% of the ideals at 10⁵ and 0.36% at 10⁸ (about X^{2/3} of X), and all of the slot's excess. Without them the
  slot is short, and more so as X grows (z −0.79, −2.71, −5.72, −10.24): the other primes leave a hole where the planes'
  crowd, and the total evens out. The same pattern as GPD run 3's J4, the inert primes filling the hole the split ones
  leave by the axis. Not searched in the literature.
- **What it shows.** One dial, in integers, writes a prime ideal of a cubic field as a word of two parts, every word
  exact; the scale part fills the scale law, dx/x, its median at ε^{3/4}, and the angle part the turn's Cauchy, its
  quartile at the corner, the two independent and each more even than chance. The series' two laws, which the quadratic
  fields gave one at a time (the imaginary the turn's, the real the scale's), are here the two halves of one word. A
  reproduction: Hecke's evenness on the two-dimensional torus (1918, 1920), the splitting law (2 a cube mod p), the unit
  (Dirichlet). The reading is the series'.
