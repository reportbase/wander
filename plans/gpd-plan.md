# GPD: the Gaussian primes on the dial

*Plan, predictions and kills written 17 December 2026, before the script and before any prime was put on the dial
(Claude; Tom: "let's move to pure number theory. seems to me we have dial that can be rotated to create bytes", then
"plan and run the primes on the dial"). The code was checked free first (no `plans/gpd-plan.md`, no `runs/gpd/`, no GPD
in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

The dial is exact arithmetic on slopes (CBU runs 5 and 6), and on a rational slope s = b/a it is integer arithmetic:
- **The read:** a sign test, s ≥ 1 or not (the corner). On integers that is b ≥ a.
- **The handover:** below the corner, s ↦ 2s/(1 − s²), which on the pair is (a, b) ↦ (a² − b², 2ab). At or above it,
  s ↦ ½(s − 1/s), which on the pair is (a, b) ↦ (2ab, b² − a²). Both are the Gaussian integer a + bi squared (times
  −i in the second case).
- Eight reads and handovers give a byte with no root, no π and no transcendental call. That byte is the slot of 256
  equal-heat slots (edges tan(jπ/512), set from K alone) in which s lies. In the DHV's chart it is the first eight
  binary digits of θ/(π/2), where θ = arctan s.

Every prime p ≡ 1 mod 4 is a² + b² in exactly one way up to order and signs (Fermat; Euler's proof). The Gaussian
primes in the open first quadrant are a + bi with a, b > 0 and a² + b² such a prime: each such p gives two, a + bi and
b + ai, whose slopes are s and 1/s, an exchange pair. (2 = 1 + 1 is left out: its slope is the corner itself.)

**Hecke (1918, 1920):** the angles of the Gaussian primes are equidistributed: as the bound X grows, the share whose
angle lies in any sector tends to the sector's share of the quadrant. In the slope chart, equal angles are the Cauchy's
equal-heat slots. So Hecke's theorem says the primes fill the dial's slots evenly. The test: put every Gaussian prime
of norm up to X on the dial, write its byte in integers, and count.

## Known beforehand

- Fermat's two-squares theorem, the Gaussian integers' unique factorization, and Hecke's equidistribution (Hecke
  1918, 1920; Hecke characters). These are classical.
- The size of the error in Hecke's theorem is set by the zeros of Hecke L-functions. Under their Riemann hypothesis
  a fixed sector's count is off by O(X^(1/2 + ε)). The races between sectors carry biases of the Chebyshev kind
  (Rubinstein and Sarnak 1994 for primes mod q; studied for Gaussian prime angles since). Rudnick and Waxman (2019)
  and others study the variance of counts in small sectors. Which fluctuation size holds at 256 slots and X = 10⁷
  was not worked out beforehand; the predictions say so.
- CBU run 6: the only rational slopes that land on an edge are home and the corner (Niven). So a Gaussian prime other
  than 1 + i never meets an edge on the dial, and no tie rule is needed. The run checks this as it goes.
- CBU run 3: the arctangent route agrees with the table-free reader except at edges, within float64's reach.

## Data

None. The Gaussian primes are generated: a sieve of Eratosthenes to X = 10⁷, then every pair a, b ≥ 1 with
a² + b² ≤ X prime, a ≠ b. The counts at X = 10⁵, 10⁶ and 10⁷ are reported.

## The route

- **The read's route (the dial):** for each (a, b), eight steps of the sign test b ≥ a and the squaring above, on
  Python integers, exact. No division, no root, no π. The integers grow as squaring makes them (a + bi to the 128th
  power before the last read), so the arithmetic is exact at every step.
- **The DHV's route (the angle):** floor(256 · atan2(b, a) / (π/2)), in float64. Each disagreement with the dial is
  settled with mpmath at 60 digits.
- **The count:** the 256 slots' counts N_j against N/256 each:
  - Pearson's χ² (255 degrees of freedom) and its p-value against Poisson chance;
  - the largest |N_j − N/256| / (N/256);
  - the entropy shortfall log₂ 256 − H against Miller's chance, (K − 1)/(2N ln 2).
- **Bit by bit:** bit 1 is the corner, which the exchange pair balances exactly by construction (s and 1/s fall on
  either side). Bits 2 to 8 are each reported as a share of ones.

## Predictions

- **G1 (exact).** Every byte from the dial equals the 60-digit angle route's byte. No prime meets an edge.
- **G2 (Hecke, at the size measured).** At X = 10⁷ no slot's count is more than 5% from N/256 (N/256 is near 2,600,
  so 5% is about 130, about 2.5 Poisson standard deviations).
- **G3 (Hecke, as X grows).** The largest relative deviation falls from X = 10⁵ to 10⁶ to 10⁷.
- **G4 (chance).** At X = 10⁷, χ²'s p-value against Poisson chance exceeds 0.001. This is held with low confidence:
  a kill would show the sectors' races carrying more than chance (the zeros' fluctuations), not Hecke failing.
- **G5 (float).** The float64 angle route disagrees with the dial for fewer than 10 primes of the roughly 660,000.

## Kills

- **KG1:** any prime whose dial byte differs from the 60-digit angle's byte, or any prime landing on an edge.
- **KG2:** a slot more than 5% from N/256 at X = 10⁷.
- **KG3:** the largest relative deviation does not fall at each step of X.
- **KG4:** χ²'s p ≤ 0.001 at X = 10⁷.
- **KG5:** 10 or more float64 disagreements.

**Reported, not predicted:** the counts at each X; the share of ones in bits 2 to 8; the integers' size at the last
read; the time the dial takes against the angle route.

A reproduction: Hecke's equidistribution of the Gaussian primes' angles, met on the dial's equal-heat slots, each byte
written in integers with no π. What is the series' own is the reading: the dial as the Gaussian integers' squaring,
its slots set from K alone, the primes as paint on the stage.

## Runs
