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

### Run 1 (17 December 2026): G1, G3, G4, G5 not killed; G2 killed

`runs/gpd/gpd.py`, output `runs/gpd/run1.txt`; 16 seconds. Worked out afterwards on the same counts (not predicted):
`runs/gpd/after1.py`, `after1.txt`.

There are 664,360 Gaussian primes of norm up to 10⁷ in the open quadrant: twice the 332,180 primes p ≡ 1 mod 4, as
Fermat says.

- **G1 held. The dial is exact.** Every byte from eight sign tests and squarings in integers equals the angle's byte at
  60 digits. No prime met an edge (Niven). The integers reach 2,977 bits at the last handover.
- **G5 held.** Float64's arctangent also agreed for every prime: no slope came near enough to an edge to matter.
- **G2 killed.** The largest deviation is 5.36% against the 5% predicted. It is slot 0, the slot next to home (and its
  mirror slot 255), at z = −2.73. The fault is in how I set G2: over 128 independent slots, pure Poisson chance passes
  5% three times in four. Slot 0's shortfall sits where the open quadrant leaves out the axis. The 225 inert primes
  (p ≡ 3 mod 4, norm p², angle 0) are Gaussian primes too, and with them slot 0 stands at z = +1.65.
- **G3 held.** The largest deviation falls 0.438, 0.167, 0.054 as X goes 10⁵, 10⁶, 10⁷: Hecke at the sizes measured.
- **G4 held, but the test was the wrong way round.**
  - The exchange pair mirrors the counts exactly (c_j = c_{255−j}), so there are 128 independent slots, not 256. For
    the same reason the share of ones is exactly ½ in every bit, not only the first: s and 1/s complement each other's
    whole byte. The plan said bits 2 to 8 would test something; that was wrong.
  - On the first octant's 128 slots, χ² is 53.3 on 127 degrees of freedom. That is not too uneven but far too even:
    the chance of counts this even under Poisson is 9·10⁻¹⁰.
  - The counts' variance is 0.42 of Poisson's at 10⁷, down from 0.62 at 10⁵ and 0.54 at 10⁶. The entropy shortfall is
    0.42 of Miller's chance.
  - The Gaussian primes fill the dial's slots more evenly than random points would. This is the sub-Poisson variance
    in sectors that Rudnick and Waxman (2019) study. Their formula was not checked here; it fell out of the run and is
    recorded where it fell.
- **Cost.** The dial took 3.9 s in a plain Python loop with no transcendental call; the 60-digit angle took 6.9 s. Float64
  in numpy took 0.013 s and was right everywhere here, because no prime's slope comes near an edge. The dial's gain is
  exactness that needs no check, not speed at this size.

A reproduction: Hecke's equidistribution of the Gaussian primes' angles, on the dial's equal-heat slots, every byte
written in integers with no π. G2's kill is my threshold's. What fell out (the primes more even than chance) is known
in kind and kept for later: a run could set Rudnick and Waxman's predicted variance against the dial's counts.

### Run 2: the variance against Rudnick and Waxman (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run the Rudnick Waxman test")

**The conjecture.** Rudnick and Waxman, "Angles of Gaussian primes" (arXiv:1705.07498v2, Israel J. Math. 2019; the
PDF read on the day, sha256 `9b656df6…dd16`), Conjecture 1.2:
- N is the number of prime ideals of Z[i] of norm ≤ x. N_K(θ) is the count whose angle lies in an arc of length
  (π/2)/K centred at θ. The variance is taken over θ uniform in [0, π/2).
- For 1 ≪ K ≪ N^(1−o(1)): Var(N_K) ∼ (N/K) · min(1, 2 log K / log N). Random angles would give N/K.
- So below K ≈ √N the angles are more even than chance by the factor 2 log K / log N (the saturation); above it they
  are as random.
- It comes from a random-matrix model of the zeros of Hecke L-functions (their §5), proved in a function-field analogue
  (§6). The model is written with log X (Conjecture 5.1), and at leading order log X and log N are the same.
- It is an asymptotic. The paper gives no lower-order term for the sharp count.

**What was already seen.** Run 1's fixed partition at K = 256 gave Var/mean 0.622, 0.540 and 0.416 at X = 10⁵, 10⁶
and 10⁷. The conjecture's leading form gives (2 ln K / ln N) 1.21 (so 1), 0.98 and 0.83, or (2 ln K / ln X) 0.96,
0.80 and 0.69. The seen values lie under both. Written as (2 ln K + B) / ln X, they give B −3.9, −3.6 and −4.4, so
B ≈ −4. The predictions below are for numbers not yet seen: other K, X = 10⁸ and the moving window.

**The route.**
- Every prime ideal of norm ≤ X, as RW count them:
  - the split ones, a + bi with a, b ≥ 1, a ≠ b, a² + b² prime;
  - the inert ones, p ≡ 3 mod 4 with p² ≤ X, at angle 0.
  - 1 + i is left out: it stands on the corner, on an edge for every K. It is one ideal.
- Each split ideal gets a 12-bit dial word in exact integers (gmpy2 2.3.2, GMP 6.3.0). Only the first octant (b < a)
  is read; the mirror's word is 4095 − w.
- The counts are made on the 4,096 cells. For K = 2^m, m = 3 to 10, the window is 4096/K cells long and is moved
  circularly over all 4,096 offsets, so θ is taken uniform as RW take it on a grid of (π/2)/4096. The fixed dial
  partition (offset 0) is reported beside it.
- X = 10⁶, 10⁷ and 10⁸.
- **The control:** random angles in the same layout (N/2 uniform pairs and their mirrors, plus the inert count at 0),
  seed 1, through the same windows.

**Predictions.**
- **H1 (saturation, its slope).** At X = 10⁸ the moving-window Var/mean rises with ln K over K = 8 to 256. A
  least-squares line in ln K over those six K has slope between 0.08 and 0.15. RW's leading form gives 2/ln X = 0.109,
  or 2/ln N ≈ 0.128.
- **H2 (more even than chance).** At X = 10⁸, Var/mean < 0.8 for every K from 8 to 1,024.
- **H3 (the offset, from what was seen).** At X = 10⁸ and K = 256, the moving-window Var/mean lies between 0.30 and
  0.50. (2 ln K − 4) / ln X gives 0.385, and RW's leading form gives 0.60 (log X) or 0.71 (log N). A value above 0.50
  would put the run with the leading form and against the offset read from run 1.
- **H4 (toward the conjecture as X grows).** At K = 256, the gap between the leading form (2 ln K / ln X) and the
  moving-window Var/mean is smaller at X = 10⁸ than at X = 10⁷.
- **H5 (the control).** The random angles give Var/mean between 0.85 and 1.15 at every K from 8 to 1,024 and every X.
  (The mirror pairs points, which doubles the variance of a window that holds a point and its mirror together; at
  these K that is only a window crossing π/4.)
- **H6 (exact).** Every split ideal's 12-bit word is checked against mpmath at 50 digits at X = 10⁷, and matches. No
  word meets an edge.

**Kills.**
- **KH1:** the slope is outside [0.08, 0.15], or Var/mean does not rise from K = 8 to K = 256.
- **KH2:** any K from 8 to 1,024 at 10⁸ with Var/mean ≥ 0.8.
- **KH3:** K = 256 at 10⁸ outside [0.30, 0.50].
- **KH4:** the gap at 10⁸ is not smaller than at 10⁷.
- **KH5:** any control value outside [0.85, 1.15].
- **KH6:** any word that differs from the 50-digit angle's, or an edge met.

**Reported, not predicted:** the whole table of Var/mean over K and X for both windows; B fitted as
(2 ln K + B)/ln X at each K and X; K = 512 and 1,024 against √N (the crossover).

A reproduction if it holds: RW's saturation, measured on the dial. Their conjecture is proved only in the function-field
model; for Z[i] it rests on their numerics (their Figure 1, x ≈ 10⁸), so a measurement here adds a check. It is not new
under R1598: the conjecture is theirs.

### Run 2 (17 December 2026): H1, H2, H3, H4, H6 not killed; H5 killed

`runs/gpd/gpd2.py`, output `runs/gpd/run2.txt`; 101 seconds on four cores. Up to norm 10⁸ there are 5,761,627 prime
ideals: 2,880,504 split ones in the first octant, their mirrors, and the inert ones; 1 + i is left out. Each split ideal
got a 12-bit dial word in integers, 95 s on four cores.

- **H6 held.** All 332,180 octant words up to 10⁷ match the 50-digit angle, and no word met an edge.
- **The table** (moving window; the fixed partition and the control are in `run2.txt`):

| Var/mean | K = 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| X = 10⁶ (N 78,437) | 0.028 | 0.093 | 0.160 | 0.255 | 0.352 | 0.453 | 0.546 | 0.648 |
| X = 10⁷ (N 664,585) | 0.066 | 0.101 | 0.183 | 0.208 | 0.242 | 0.359 | 0.477 | 0.564 |
| X = 10⁸ (N 5,761,627) | 0.048 | 0.082 | 0.102 | 0.174 | 0.277 | 0.361 | 0.455 | 0.543 |
| RW's leading form at 10⁸, 2 ln K / ln X | 0.226 | 0.301 | 0.376 | 0.452 | 0.527 | 0.602 | 0.677 | 0.753 |

- **H1 held. The saturation has RW's shape.** Var/mean rises with ln K, with slope 0.092 at 10⁸ against RW's 2/ln X
  = 0.109 (2/ln N = 0.128). That is about 85% of the log X form.
- **H2 held.** Every K up to 1,024 at 10⁸ is below 0.55: the Gaussian primes are far more even than chance at every
  scale measured. K = 1,024 is still under √N = 2,400, inside the saturation range, as RW say.
- **H3 held.** K = 256 at 10⁸ is 0.361, inside [0.30, 0.50] and well under the leading form's 0.602. Run 1's offset
  stands: written as (2 ln K + B)/ln X, B runs −3.3 to −5.1 over K at 10⁸ (−3.1 to −5.8 at 10⁷). That is not one
  constant. It is a lower-order term the conjecture does not give, of size about 4/ln X.
- **H4 held.** The gap to the leading form at K = 256 shrinks from 0.329 at 10⁷ to 0.241 at 10⁸, toward RW's
  asymptotic as X grows, at about the 1/ln X rate an offset predicts (0.329 × 16.1/18.4 = 0.288; measured 0.241).
- **H5 killed: the control ranges 0.43 to 1.21.** I set its band without the sampling noise of a single random draw.
  With the mirror, K windows give about K/2 independent values, so a variance estimate scatters by about √(4/K) (70% at
  K = 8, 12% at K = 256). The same noise is in the primes' own small-K values: K = 8 and 16 carry little weight, and
  the slope is fitted over them. A fix is a run of its own: many control draws, and an error bar on each of the primes'
  values from the same count.

A reproduction: Rudnick and Waxman's saturation, met on the dial. The Gaussian primes' angles are more even than chance
for sectors wider than about 1/√N, their variance rising as ln K. At X up to 10⁸ it sits below the conjecture's leading
form by a lower-order term that shrinks as X grows. The conjecture is theirs; this checks it on Z[i] at 10⁸, as their
Figure 1 does, now by exact integer words with no π.

### Run 3: the weighted count, the inert primes and error bars (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run GPD run 3")

**Why.** Run 2 measured the plain count below Rudnick and Waxman's leading form by an offset that shrinks as X grows.
Their random-matrix conjecture (5.1, §5) is stated for the weighted count, ψ_K,X(θ) = Σ Λ(𝔞) over powers of prime
ideals of norm ≤ X with angle in the window, where Λ(𝔞) = log Norm 𝔭 for 𝔞 = 𝔭^r. They reach the plain count's
Conjecture 1.2 heuristically, by replacing Λ by log X and dropping the powers. With sharp windows and a sharp norm
cutoff, c₂ = 1 and the mean is X/K:

  Var(ψ_K,X) ∼ (X/K) · min(log X, 2 log K), so R_ψ := Var(ψ)/((X/K) ln X) ∼ min(1, 2 ln K / ln X).

Three questions:
- Is the offset the plain count's, made in that conversion?
- Is it the inert primes'? They all sit at angle 0 (RW §3.1 notes their pile). In the plain count, n inert primes add
  about n²/N to Var/mean at every K: 225²/664,585 = 0.076 at 10⁷ and about 610²/5.76·10⁶ = 0.065 at 10⁸. That raises
  the ratio, so it cannot make the deficit, but it is in run 2's numbers.
- Or is it a lower-order term in the weighted count too?

**What I expect, and why.** Over primes up to X the mean of log p is about ln X − 1. So the weighted ratio should be
about the plain one times (ln X − 1)/ln X (0.946 at 10⁸): a little lower, not nearer the leading form. On that reckoning
the offset is a lower-order term of the conjecture itself, as for primes in short intervals (Montgomery and
Soundararajan's constant), and not the plain count's.

**The route.**
- Run 2's words, computed again the same way, for every split ideal of norm ≤ 10⁸.
- The powers:
  - 𝔭^r for a split 𝔭 with Norm 𝔭^r ≤ X. The word is that of (a + bi)^r, computed in integers by the same dial; for
    r = 2^j it is the word shifted j places, the handover.
  - The inert pᵉ with p^(2e) ≤ X, at angle 0.
  - 1 + i and its powers stand on the corner and are left out.
- On the same windows (4096/K cells moved over all 4,096 offsets), five counts:
  - (a) plain, all prime ideals (run 2's);
  - (b) plain without the inert primes;
  - (c) ψ^prime, weighted log Norm 𝔭, primes only;
  - (d) ψ, weighted, with the powers;
  - (e) plain, on the shell X/2 < Norm ≤ X.
- The ratios: R for (a), (b) and (e) is Var/(N/K). R_ψ for (c) and (d) is Var/((X/K) ln X). ψ(X)/X is reported.
- **The control:** 200 draws of random angles in the layout of (b) (pairs and mirrors, seed 1 onward), through the same
  windows. Each K gets the draws' mean and 2.5% and 97.5% points. The primes' own value at K gets an error bar from the
  control's spread scaled to it (relative sd times value).
- X = 10⁷ and 10⁸.

**Predictions (at X = 10⁸ unless said).**
- **J1 (the weights change only the scale).** For K = 64 to 1,024, R_ψ^prime of (c) lies within 10% of R of (a) times
  (ln X − 1)/ln X.
- **J2 (the offset is the conjecture's own).** R_ψ of (d) at K = 256 lies below 0.50; the leading form gives 0.602.
- **J3 (the powers are small).** |R_ψ(d) − R_ψ(c)| < 0.05 at every K from 8 to 1,024.
- **J4 (the inert pile).** R of (a) minus R of (b) lies between 0.03 and 0.10 at every K from 16 to 1,024, at both X.
- **J5 (the control, with its spread).** The 200 draws' mean R lies within [0.9, 1.1] at every K from 16 to 1,024, at
  both X.
- **J6 (beyond chance).** R of (b) lies below the control's 2.5% point at every K from 16 to 1,024, at both X.

**Kills.**
- **KJ1:** any K from 64 to 1,024 outside the 10%.
- **KJ2:** R_ψ(d) at K = 256 at or above 0.50.
- **KJ3:** a difference of 0.05 or more.
- **KJ4:** any value outside [0.03, 0.10].
- **KJ5:** a control mean outside [0.9, 1.1].
- **KJ6:** any (b) at or above the control's 2.5% point.

**Reported, not predicted:**
- all five counts' ratios at every K and both X, with the control's 95% band;
- ψ(X)/X;
- the offset B in (2 ln K + B)/ln X for (b) and (d);
- the shell (e) against min(1, 2 ln K / ln N_shell).

A reproduction where it holds; where the offset is located is a measurement the paper does not make, to be recorded
where it falls (R1599), not a new result.

### Run 3 (17 December 2026): J1, J2, J3, J5, J6 not killed; J4 killed

`runs/gpd/gpd3.py`, output `runs/gpd/run3.txt`; 102 seconds. The words were computed again, as in run 2, and cached
outside the repository (GPD_CACHE). There are 678 powers of split octant ideals and 23 inert powers up to 10⁸.

**At X = 10⁸** (the full table for both X is in `run3.txt`). The ± is the control's relative spread applied to (b).
| K | (a) plain | (b) no inert ± | (c) ψ^prime | (d) ψ | RW 2 ln K/ln X | control mean [95%] |
| --- | --- | --- | --- | --- | --- | --- |
| 16 | 0.082 | 0.131 ± 0.053 | 0.083 | 0.082 | 0.301 | 0.912 [0.346, 1.770] |
| 64 | 0.174 | 0.205 ± 0.041 | 0.173 | 0.172 | 0.452 | 0.964 [0.628, 1.352] |
| 256 | 0.361 | 0.400 ± 0.045 | 0.357 | 0.357 | 0.602 | 0.992 [0.785, 1.217] |
| 1024 | 0.543 | 0.604 ± 0.031 | 0.528 | 0.528 | 0.753 | 0.998 [0.905, 1.098] |

- **ψ(X)/X = 1.0000** (the prime ideal theorem), and ψ^prime(X)/X = 0.9999.
- **J1 held. The weights change only the scale.** (c) over (a) times (ln X − 1)/ln X lies at 1.028 to 1.052 for K = 64
  to 1,024. The weighted ratio is within a few percent of the plain one. It is a little nearer (a) than the mean of
  log p predicted, but the weights do not close the gap.
- **J2 held. The offset is the conjecture's own.** The weighted count with powers, the form Conjecture 5.1 is stated
  for, gives 0.357 at K = 256 against the leading 0.602. Written as (2 ln K + B)/ln X, B for (d) is −4.1 to −5.1 over
  K = 32 to 1,024 at 10⁸, and −4.0 to −5.9 at 10⁷. That is a lower-order term of about −4.5/ln X, still a quarter of
  the leading form at 10⁸. Of what it is made (the zeros' lower-order terms, as Montgomery and Soundararajan's constant
  for primes in short intervals), this run says nothing; it fell out and is recorded where it fell.
- **J3 held.** The powers change the weighted ratio by at most 0.0012.
- **J4 killed, the sign reversed.** Taking out the inert primes raises Var/mean (by 0.03 to 0.13), it does not lower
  it. My reasoning left out RW's Lemma 2.1: no split prime's angle lies below about 1/√Norm, so the split primes leave
  a hole at the axis, and the inert primes, all at angle 0, fill it. With them the count near the axis is more even,
  not less: the same as run 1's slot beside home (z −2.73 without them, +1.65 with them).
- **J5 held.** The 200 control draws' mean lies at 0.91 to 1.00 for K = 16 to 1,024. The mirror and the fixed total
  pull small K a little under 1.
- **J6 held. The evenness is far beyond chance.** Even without the inert primes, every K from 16 to 1,024 at both X
  lies below the control's 2.5% point, the largest at 0.69 of it. Run 2's one-draw control is replaced by this band.
- **The shell** (X/2 < Norm ≤ X): Var/mean 0.447 at K = 256 against RW's 0.748 by its own N. That is the same deficit
  on primes of one size.

A reproduction (Rudnick and Waxman's saturation, with error bars at 10⁸). Measured beside it, and not in the paper:
the sharp count sits under the leading form by a lower-order term that is the conjecture's own, not the conversion's
and not the inert primes', of about −4.5/ln X. That is kept for a paper of its own (R1599); this run does not show
where it comes from.

### Run 4: the lattice or the primes (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run the three-set comparison")

**Why.** Runs 2 and 3 found the Gaussian primes' directions far more even than chance. Whole-number directions repel
in angle whether prime or not (RW Lemma 2.1: two lattice points' angles differ by at least 1/√(Norm·Norm′), and the
hole by the axis is a lattice fact), and the primitive points' directions are known to be rigid (Boca and Zaharescu on
Farey-like statistics). So: how much of the evenness is the lattice's, and how much the primes' own?

**The sets** (all in the open first quadrant, built as an octant (b < a) and its mirror, the same layout as the primes;
axis points and the corner left out):
- **P, the primes:** the split prime ideals, without the inert ones (run 3's count (b)). They come from the cache of
  run 2's words.
- **L, the primitive lattice:** every (a, b) with gcd(a, b) = 1 and a² + b² ≤ X. It is about 8 times denser than P.
- **T, the lattice thinned to the primes:** each primitive octant point is kept at random with probability c / ln(a² + b²),
  c set so the expected count equals P's. That is the primes' density profile (split prime ideals per unit of norm
  about 1/ln n, against the primitive points' 3/(2π)), and the lattice's geometry, chosen by chance.
- **U, uniform:** random angles, run 3's control.

**The route.**
- 12-bit dial words in exact integers for every set (the same `word`).
- At X = 10⁷: L whole (about 2.4 million octant points). T gets 200 draws from L's words, U 200 draws.
- At X = 10⁸: P from the cache; one draw of T (its words computed for the points kept); U as in run 3. L is not done
  at 10⁸: 24 million words is more than this run needs.
- Var/mean on windows of 4096/K cells moved over all 4,096 offsets, K = 8 to 1,024.
- **Expected for T** if a thinning at rate q of a set with ratio R_L: about (1 − q) + q·R_L. With q ≈ 0.14 at 10⁷, T
  should sit near 0.86 whatever L does.

**Predictions.**
- **M1 (the thinned lattice is near chance).** At X = 10⁷, T's 200-draw mean lies in [0.75, 1.05] at every K from 16
  to 1,024. At 10⁸ its one draw lies inside U's 95% band, scaled by T's mean over U's, at every K from 16 to 1,024.
- **M2 (the evenness is the primes' own).** P lies below T's 2.5% point at every K from 16 to 1,024 at 10⁷, and below
  0.75 of T's one draw at 10⁸ for every K from 64 to 1,024.
- **M3 (the lattice is rigid).** L's Var/mean at 10⁷ lies below P's at every K from 16 to 256.
- **M4 (a different law).** L's ratio grows faster in K than the primes' ln K: L(256)/L(16) > 4, where P's is about 2
  at 10⁷.
- **M5 (exact).** Every L word at 10⁷ equals the 50-digit angle's word, and none meets an edge.

**Kills.**
- **KM1:** any T value outside its band.
- **KM2:** any P at or above T's 2.5% point (10⁷), or at or above 0.75 of T (10⁸, K ≥ 64).
- **KM3:** any K from 16 to 256 with L ≥ P.
- **KM4:** L(256)/L(16) ≤ 4.
- **KM5:** any word that differs, or an edge met.

**Reported, not predicted:** every set's Var/mean at every K and X; c and the counts; T's predicted
(1 − q) + q·R_L against its measured value; L at small K.

If M1 and M2 hold, the rigidity Rudnick and Waxman model with the zeros of Hecke L-functions is the primes' own, not
the lattice's: a reproduction of what their model says, now separated from the geometry by a control. If P sits with
T, the evenness is the lattice's, and the primes add nothing beyond density.

### Run 4 (17 December 2026): none killed

`runs/gpd/gpd4.py` (it imports `gpd3.py`), output `runs/gpd/run4.txt`; 3 minutes 14 seconds.
- **Counts.** 2,387,342 primitive octant points to 10⁷; 23,873,247 to 10⁸, of which 2,881,198 were kept for T's draw
  there (P has 2,880,504).
- **Thinning.** c = 2.093 at 10⁷ and 2.094 at 10⁸, against 2π/3 = 2.094 from the densities. The mean keep rate at
  10⁷ is q = 0.139.

| Var/mean, X = 10⁷ | K = 16 | 64 | 256 | 1024 |
| --- | --- | --- | --- | --- |
| P, the primes | 0.228 | 0.322 | 0.445 | 0.619 |
| L, the primitive lattice | 0.0029 | 0.0107 | 0.0422 | 0.163 |
| T, the lattice thinned to the primes (200 draws) | 0.856 [0.31, 1.75] | 0.872 [0.57, 1.34] | 0.872 [0.72, 1.07] | 0.893 [0.81, 0.98] |
| (1 − q) + q·L, predicted for T | 0.861 | 0.862 | 0.867 | 0.883 |
| U, uniform (200 draws) | 0.947 | 0.973 | 0.987 | 0.996 |

At 10⁸, P is 0.131, 0.205, 0.400 and 0.604; T's one draw is 0.485, 0.858, 0.868 and 0.890.

- **M5 held.** All 2,387,342 lattice words match the 50-digit angle, and none meets an edge.
- **M3 and M4 held. The lattice is far more rigid than the primes, by another law.** L is 0.003 at K = 16 and grows in
  proportion to K (×14.8 from 16 to 256), not as ln K. Var/mean ∝ K means each window's count is off by about the same
  number of points whatever its size, about 28 at 10⁷: a boundary error (the window's two edges), the lattice's own.
- **M1 held. Thinned, the lattice's rigidity is gone.** T sits at 0.86 to 0.89, exactly the (1 − q) + q·L a random
  thinning gives (within 0.01). Choosing 14% of the lattice at random throws away nearly all of its order: what is left
  is chance, less the small share the kept points carry. At 10⁸, T's draw lies inside chance's band at every K.
- **M2 held. The primes are not a thinned lattice.** At the same density profile and on the same lattice, the primes
  lie below T's 2.5% point at every K from 16 to 1,024 at 10⁷, and at 0.68 of T or below at 10⁸ for K ≥ 64.

So the rigidity Runs 2 and 3 measured is the primes' own. It is not the lattice's: the lattice's repulsion and its hole
by the axis, diluted to the primes' density by chance, give almost Poisson counts. Which of the lattice's points are
prime keeps the directions even, at the level Rudnick and Waxman's model draws from the zeros of Hecke L-functions.
That is what their conjecture says, now separated from the geometry by a control. A reproduction; the separation by a
thinned lattice is a control, not a result of its own.

### Run 5: the crossover (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run the crossover")

**Why.** Below some K the Gaussian primes fill the slots far more evenly than chance; above it, as chance. Rudnick and
Waxman put the switch at K ≈ √N (Conjecture 1.2, written with log N) or at K ≈ √X (Conjecture 5.1, written with
log X). These are the same at leading order and differ by √(ln X) at any size measured. Two rival accounts are written
here before any K past 1,024 has been seen:
- **The edge picture (the series').** A slot of the sweep is (π/2)/K wide in angle. The lattice leaves a hole beside
  the axis about 1/√X wide (RW Lemma 2.1: no angle below 1/√Norm). The switch sits where the two meet, at
  K_edge = (π/2)√X: 497, 1,571, 4,967 and 15,708 at X = 10⁵ to 10⁸.
- **The offset model (runs 2 and 3).** Var/mean = (2 ln K + B)/ln X with B ≈ −4.5, read off K ≤ 1,024. It reaches 0.9
  at K_off = exp((0.9 ln X + 4.5)/2): 1,687, 4,755, 13,402 and 37,771, that is 5.3, 4.8, 4.2 and 3.8 times √X.

**The route.**
- All prime ideals of norm ≤ X (split, and inert at angle 0; 1 + i left out), as RW count them, at X = 10⁵, 10⁶, 10⁷
  and 10⁸.
- 14-bit dial words in exact integers: 16,384 cells.
- Windows of L whole cells, for every L in a log-spaced set from 1 to 2,048 (K = 16384/L, from 8 to 16,384), moved over
  all 16,384 offsets.
- K* is where Var/mean first reaches 0.9, found by linear interpolation in ln K between the two windows that straddle it.
- The control: uniform angles, 50 draws in the same layout at each X.
- Every word at 10⁶ is checked against the 50-digit angle.

**Predictions.**
- **S1 (the switch is reached).** At X = 10⁵, 10⁶ and 10⁷ Var/mean reaches 0.9 at some K ≤ 16,384.
- **S2 (the edge picture).** At every X where K* is reached, K*/√X lies in [0.79, 3.1], within a factor of 2 of π/2.
  (I expect this to be killed: the offset model puts K*/√X at 4 to 5.)
- **S3 (the offset model).** At X = 10⁵, 10⁶ and 10⁷, K* lies within a factor of 1.5 of K_off. At 10⁸, Var/mean at
  K = 16,384 lies between 0.70 and 0.90 (the model's 0.81).
- **S4 (no overshoot).** Var/mean stays ≤ 1.1 at every K and X: past the switch the counts are as chance, not wilder.
- **S5 (the control).** The control's mean lies in [0.9, 1.1] at every K ≥ 64 and every X.
- **S6 (exact).** Every 14-bit word at 10⁶ matches the 50-digit angle, and no word meets an edge.

**Kills.**
- **KS1:** the switch is not reached at one of the three X.
- **KS2:** any K*/√X outside [0.79, 3.1].
- **KS3:** any K* more than a factor of 1.5 from K_off, or 10⁸'s value at K = 16,384 outside [0.70, 0.90].
- **KS4:** any value above 1.1.
- **KS5:** a control mean outside [0.9, 1.1].
- **KS6:** any word that differs, or an edge met.

**Reported, not predicted:**
- the curves at every K and X;
- K*/√X and K*/√N;
- where the ratio reaches 0.5 and 0.75;
- the exponent α in K* ∝ X^α across the X reached (√X gives 0.5, √N about 0.47, the offset model 0.45).

S2 and S3 are rivals: at most one can hold. If the edge picture holds, the sweep's geometry places a number in number
theory, recorded where it falls (R1599). If the offset model holds, the switch is RW's with their lower-order term, and
the edge is not where it sits.

### Run 5 (17 December 2026): S4 and S6 not killed; S1, S2, S3 and S5 killed

`runs/gpd/gpd5.py`, output `runs/gpd/run5.txt`; 9 minutes 35 seconds (the 14-bit words to 10⁸ in four processes, 570 s;
cached as `words14.npy` beside run 2's). Worked out afterwards on the same words, not predicted: `runs/gpd/after5.py`,
output `after5.txt`.

- **S6 held.** All 39,175 words to 10⁶ match the 50-digit angle, and no word to 10⁸ meets an edge. The 2,880,504
  14-bit words, cut to 12 bits, equal run 2's words to the last one.
- **S4 held.** The largest Var/mean anywhere is 0.911. There is no overshoot.
- **S1 killed. The switch is not reached.** Var/mean reaches 0.9 only at 10⁵, at K = 12,398. At 10⁶, 10⁷ and 10⁸ it
  is still 0.885, 0.891 and 0.774 at K = 16,384, the finest the 14 bits give.
- **S2 killed. The edge picture does not place it.** The one K* reached is 39 √X, not about (π/2)√X. Its levels below
  0.9 do not scale as √X either: the ratio reaches 0.75 at K = 732, 1,986, 4,419 and 10,532 (2.3, 2.0, 1.4 and 1.05 √X),
  an exponent 0.38 in X, and 0.5 at an exponent 0.18.
- **S3 killed. The offset model overshoots.** At 10⁵, K* is 7.3 times K_off. The model's 0.81 at 10⁸ and K = 16,384
  is matched (0.774, inside [0.70, 0.90]), but at 10⁵ the model saturates by K ≈ 1,700 and the count does not.
- **S5 killed, by the layout.** The control's mean runs to 1.13, not about 1, because the inert primes all land in
  cell 0 and both the primes and the control carry them there: 34 in one cell at 10⁵, where a cell's mean is 0.6. With
  the lump taken out of both (after5), the control reads 0.94 to 1.01 and the band would have held. The band was written
  for chance alone, without the lump. A fault of the plan, not of the count.

| Var/mean at K = 16,384 | 10⁵ | 10⁶ | 10⁷ | 10⁸ |
| --- | --- | --- | --- | --- |
| the primes | 0.911 | 0.885 | 0.891 | 0.774 |
| the control (50 draws) | 1.114 | 1.093 | 1.076 | 1.068 |
| the primes, inert taken out (after5) | 0.798 | 0.800 | 0.842 | 0.783 |
| the control, inert taken out (after5) | 0.998 | 0.998 | 1.001 | 1.001 |
| K = 16,384 over √X | 52 | 16 | 5.2 | 1.6 |

**What fell out (after5; recorded where it fell, R1599).** Read against the control without the inert lump, the
primes sit at 0.78 to 0.84 of chance at the finest cells at every X, and at 10⁵ and 10⁶ they flatten there: from
K = 4,096 to 16,384 the ratio moves 0.76 to 0.80 at 10⁵ and 0.78 to 0.80 at 10⁶, when K is already 13 to 52 times
√X. Rudnick and Waxman's leading form (min(1, 2 log K/log X)) is 1 there, and so is the offset model with B = −4.5.
Within 14 bits the switch to chance is not seen at any X: the primes stay about a fifth below chance in cells far
smaller than √X. Whether that is a slow climb or a floor is not settled by these windows; it needs more bits at the
small X (16 to 20, 10⁵ and 10⁶), where it costs little.

So neither account written before the run places the switch: the sweep's edge meeting the lattice's hole is not where
the primes become chance, and RW's lower-order term, read off K ≤ 1,024, does not carry past K ≈ √X. What stands is
the run's exactness (S6) and the absence of any overshoot (S4). Not a new result: a crossover not reached, measured.

### Run 6: deeper bits, a climb or a floor (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run the deeper bits test")

**Why.** Run 5 left the primes at about 0.8 of chance in the finest 14-bit cells at every X, and flat there at 10⁵ and
10⁶, where Rudnick and Waxman's leading form already gives 1. Either the ratio climbs slowly to 1 (their conjecture,
with lower-order terms), or something holds it near 0.8 (a floor). More bits settle it. One limit is certain and is
written here so it is not mistaken for a climb: once a window is narrower than the closest two primes' angles, it
holds at most one prime, and then Var/mean is exactly 1 − m, where m is the window's mean count. RW's Lemma 2.1 puts
the closest pair at least about 1/X apart. So the ratio must reach 1 at the finest cells whatever the primes do. The
test is what it does while windows still hold one prime or more on average (m ≥ 1).

**The route.**
- All split prime ideals of norm ≤ X with their mirrors; the inert primes are left out of the main count (run 5: their
  lump at angle 0 set the control's level, not the primes') and reported beside it. 1 + i left out.
- X = 10⁵, 10⁶ and 10⁷; 20-bit words, 1,048,576 cells.
- At 10⁵ and 10⁶ the 20-bit words come from the integer dial itself (b ≥ a, then a + bi squared, gmpy2).
- At 10⁷ (9 hours for the integer dial at 20 bits) they come from the angle at 60 digits; each is checked against the
  integer dial's 16-bit word, and no angle may lie within 10⁻⁴⁰ of a cell's edge.
- Windows of L whole cells, L log-spaced from 1 to 16,384 (K from 64 to 1,048,576), moved over every offset.
- The control: uniform angles in the same mirrored layout, 20 draws. Its band is its own (the lesson of runs 1, 2 and 5):
  its mean must lie within 3 standard errors of 1, the standard error the draws' own spread over √20.
- The measure is P/ctl, the primes' Var/mean over the control's mean, with m, the window's mean count, beside it.

**Predictions.**
- **T1 (exact).** At 10⁵ and 10⁶ the integer words cut to 14 bits equal run 5's cached words; at 10⁷ every angle word's
  top 16 bits equal the integer dial's, and no edge is met.
- **T2 (the control).** At every K and X the control's mean lies within 3 of its own standard errors of 1.
- **T3 (the certain limit).** At 10⁵ and K = 1,048,576 (m ≈ 0.009, cells 15 times narrower than RW's least gap), P's
  Var/mean equals 1 − m within 0.002.
- **T4 (a climb, RW's).** At 10⁷ and K = 262,144 (m ≈ 2.5, windows still holding more than one prime), P/ctl lies in
  [0.88, 1.05].
- **T5 (a floor, the rival).** At the same place, P/ctl lies in [0.72, 0.86].
  T4 and T5 are rivals: at most one holds. I do not know which; run 5's flat stretch at 10⁵ and 10⁶ leans to T5, RW's
  form to T4.
- **T6 (run 5 again).** Without the inert primes, P/ctl at K = 16,384 is within 0.03 of run 5's after5 values (0.800,
  0.802, 0.842 at 10⁵, 10⁶, 10⁷): the finer offsets of the 20-bit cells change the windows only slightly.

**Kills.**
- **KT1:** any word that differs, or an edge met.
- **KT2:** a control mean more than 3 of its standard errors from 1.
- **KT3:** P's Var/mean at 10⁵, K = 1,048,576 more than 0.002 from 1 − m.
- **KT4:** P/ctl at 10⁷, K = 262,144 outside [0.88, 1.05].
- **KT5:** the same outside [0.72, 0.86].
- **KT6:** any of the three more than 0.03 from run 5's.

**Reported, not predicted:**
- P/ctl against K at each X, with m;
- where P/ctl reaches 0.9 and 0.95, as K, K/√X and m;
- the same with the inert primes kept.

### Run 6 (17 December 2026): T3, T5, T6 not killed; T1, T2, T4 killed

`runs/gpd/gpd6.py`, output `runs/gpd/run6.txt`; 19 minutes 56 seconds (the integer dial's 20-bit words to 10⁶, 819 s
in four processes; the integer dial's 16-bit words to 10⁷, 334 s; cached as `words20.npz`). Worked out afterwards:
`runs/gpd/after6.py`, output `after6.txt`.

- **T1 killed, by the check, not the words.** Two of its three comparisons held: the integer words to 10⁶, cut to 14
  bits, equal run 5's (0 differ), and the angle words to 10⁷, cut to 16 bits, equal the integer dial's (0 differ, no
  angle within 10⁻⁴⁰ of an edge). The third printed 13,074 differences because the script compared `W7[:len(W6)]` with
  `W6`, and the ideals of norm ≤ 10⁶ are not the first ones in the 10⁷ list. Matched ideal to ideal (after6), all
  39,175 angle words equal the integer dial's 20-bit words. The kill stands as recorded; every word is exact.
- **T2 killed, narrowly, by its own band.** The control's farthest mean from 1 is 3.14 of its own standard errors (the
  band was 3), among 171 (X, K) pairs; the rest are within it. With that many pairs, one past 3 is about what chance gives.
- **T3 held.** At 10⁵ and K = 1,048,576 the primes' Var/mean is 0.99088, and 1 − m is 0.99088: every window holds at most
  one prime, as written.
- **T6 held.** At K = 16,384, 0.799, 0.787 and 0.839 against run 5's 0.800, 0.802 and 0.842.
- **T5 held, T4 killed: a floor, not a climb.** At 10⁷ and K = 262,144, where a window still holds 2.5 primes on average,
  P/ctl is 0.845.

| P/ctl, no inert | K = 4,096 | 16,384 | 65,536 | 262,144 | 1,048,576 |
| --- | --- | --- | --- | --- | --- |
| 10⁵ (m at K) | 0.759 (2.3) | 0.799 (0.58) | 0.880 (0.15) | 0.964 (0.037) | 0.991 (0.009) |
| 10⁶ | 0.764 (19) | 0.787 (4.8) | 0.818 (1.2) | 0.862 (0.30) | 0.929 (0.075) |
| 10⁷ | 0.768 (162) | 0.839 (41) | 0.840 (10) | 0.845 (2.5) | 0.862 (0.63) |

**What it shows.** At each X the ratio climbs with K (the long-range rigidity, RW's ln K) and then stops on a shelf: at
10⁷ it sits at 0.840 to 0.846 from K = 20,000 to 350,000, a factor of 17 in K, with windows holding from 30 primes down to
2. At 10⁵ the shelf is at 0.759 to 0.763 from K = 1,200 to 4,900 (m 8 to 2); at 10⁶ it is less flat, 0.76 to 0.80 at
m from 25 down to 2.4. The ratio leaves the shelf only once a window holds fewer than about one prime, and then it goes
toward 1 − m, the certain limit. So the climb to chance seen at 10⁵ and 10⁶ in the finest cells is the limit written
before the run, not the primes becoming chance. Where windows hold primes to compare, they stay below chance by a fixed
amount at each X: about 0.24, 0.21 and 0.16 at 10⁵, 10⁶ and 10⁷.

**A reading, not tested (R1599).** A fixed deficit across a wide range of window sizes is what a short-range shortage
of close pairs gives: past its range, each prime is missing the same number of near neighbours, whatever the window.
The deficits times ln X are 2.8, 2.9 and 2.5, the order of the primes' share of the lattice's primitive points
(c/ln norm, c ≈ 2π/3, run 4), so the lattice's local order, kept at the primes' density, is a candidate: run 4's
thinned lattice gave (1 − q) + q·L. If so, the shelf rises to 1 as 1/ln X, a lower-order term that does not contradict
RW's conjecture, which is asymptotic. A thinned lattice at the same depth, with its prediction written first, would
test it.

### Run 7: the thinned lattice at depth (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run the thinned lattice test")

**Why.** Run 6 found a floor: while windows hold primes to compare, the primes stay a fixed amount below chance (about
0.76, 0.78, 0.84 at 10⁵, 10⁶, 10⁷), and the shortfall times ln X is 2.5 to 2.9, the order of the primes' share of the
lattice's primitive points. The candidate: the primes keep the lattice's local order at their own density, so a
lattice thinned at random to the primes' density has the same floor. The rival: the primes are more even than any
random thinning of the lattice at depth too, as run 4 found at K ≤ 1,024.

What is known before the run: a random thinning keeping point i with chance qᵢ has, in a window, the variance
Σ qᵢ(1 − qᵢ) (the draws) plus the variance across windows of Σ qᵢ (the lattice's own arrangement, weighted). With one q
for every point that is (1 − q) + q·L. At run 6's floors the mean q is about 0.20, 0.16 and 0.14, so even a lattice with
no variance of its own (L = 0) gives 0.80, 0.84 and 0.86, above the primes' 0.76, 0.78 and 0.84. But q falls with the
norm, and a falling q weights the small norms, where q is larger: the effective q is Σq²/Σq, larger than the mean.
Which way it comes out is not known.

**The route.**
- Every primitive lattice point (a > b ≥ 1, gcd 1, a² + b² ≤ X) with its mirror, at X = 10⁵, 10⁶ and 10⁷ (about
  24,000, 239,000 and 2.39 million in the octant); 20-bit words (1,048,576 cells) from the 60-digit angle, none
  within 10⁻⁴⁰ of an edge.
- The keep rate: 200 shells equal in ln(norm); in each, q is the split primes' count over the lattice's. So the thinned
  lattice has the primes' count and their density profile in the norm.
- T: 20 thinned draws at each X. T_pred: the same worked out without draws, from the lattice and q (the formula
  above). L: the whole lattice. P: the split primes as run 6 counted them (no inert). The control as run 6's, 20 draws.
- The floor points: K = 2,048 at 10⁵ (m ≈ 4.7), K = 16,384 at 10⁶ (m ≈ 4.8), K = 262,144 at 10⁷ (m ≈ 2.5), where run 6's
  P/ctl sat on its floor.

**Predictions.**
- **V1 (exact).** The lattice's words at the prime points equal run 6's words (the integer dial's to 10⁶, the
  angle's to 10⁷); 50,000 lattice points drawn at random to 10⁷ give the integer dial's 16-bit word; no edge is met.
- **V2 (the arithmetic).** At every K and X the mean of T's draws lies within 0.005 of T_pred.
- **V3 (the candidate).** At the three floor points, T/ctl lies within 0.02 of P/ctl.
- **V4 (the rival).** At two or more of the three floor points, P/ctl lies more than 0.04 below T/ctl.
  V3 and V4 cannot both hold. I lean to V4, because of the arithmetic above, but not by much.
- **V5 (the scaling).** (1 − T/ctl)·ln X lies in [2.0, 3.5] at the three floor points.
- **V6 (the control).** Every control mean lies within 4 of its own standard errors of 1 (run 6's 3 was passed once
  in 171 by chance alone).

**Kills.**
- **KV1:** any word that differs, or an edge met.
- **KV2:** any |mean T − T_pred| above 0.005.
- **KV3:** any |T/ctl − P/ctl| above 0.02 at a floor point.
- **KV4:** fewer than two floor points with P/ctl more than 0.04 below T/ctl.
- **KV5:** any (1 − T/ctl)·ln X outside [2.0, 3.5].
- **KV6:** a control mean more than 4 standard errors from 1.

**Reported, not predicted:**
- L, T and P over ctl against K at each X;
- the effective q, Σq²/Σq, and the mean q at each X;
- T_pred's two parts at the floor points (the draws' share and the lattice's own).

### Run 7 (17 December 2026): V1, V4, V6 not killed; V2, V3, V5 killed

`runs/gpd/gpd7.py` (imports `gpd6.py`, reads run 6's cached words), output `runs/gpd/run7.txt`; 2 minutes 8 seconds
(the lattice's 2,387,342 words, 8 s; cached as `lattice20.npy`).

- **V1 held.** The lattice's words at the 332,180 prime points equal run 6's (the integer dial's to 10⁶), and 50,000
  lattice points drawn at random equal the integer dial's 16-bit words. No edge was met.
- **V6 held.** The control's farthest mean is 3.14 standard errors from 1 (the band was 4).
- **V2 killed, by its band again.** T's 20 draws and T_pred differ by at most 0.037. The largest gaps are at K = 64 to
  128, where 20 draws of a window's variance scatter by several hundredths. At the floor points they agree to 0.006.
  The band of 0.005 was written without T's own sampling noise, the fault runs 1, 2 and 5 made; the arithmetic holds
  where the draws are many.
- **V3 killed, V4 held: the primes are not a thinned lattice at depth either.**

| at the floor point | 10⁵, K = 2,048 | 10⁶, K = 16,384 | 10⁷, K = 262,144 |
| --- | --- | --- | --- |
| P/ctl, the primes | 0.760 | 0.787 | 0.845 |
| T/ctl, the thinned lattice (20 draws; 2.5%) | 0.954 (0.902) | 0.961 (0.938) | 0.969 (0.963) |
| T_pred/ctl | 0.948 | 0.961 | 0.969 |
| the draws' share, 1 − q_eff | 0.793 | 0.834 | 0.860 |
| the lattice's own share | 0.156 | 0.134 | 0.109 |
| L/ctl, the whole lattice | 0.851 | 0.878 | 0.850 |
| T − P | +0.194 | +0.175 | +0.124 |

- **V5 killed.** (1 − T/ctl)·ln X is 0.53, 0.53 and 0.50, not 2 to 3.5: the thinned lattice's shortfall is a fifth of
  the primes'.

**What it shows.** The candidate from run 6, the lattice's local order kept at the primes' density, is wrong. Thinned
at random to the primes' count and profile, the lattice is within a few hundredths of chance at every depth where the
primes sit on their floor. Run 4's finding at K ≤ 1,024 holds at depth: the primes are far more even than a random
choice of the same number of lattice points.

**Worked out from the printed numbers after the run (R1599).** For any independent thinning, each point kept with its
own chance qᵢ, the variance in a window is Σqᵢ(1 − qᵢ) plus a variance across windows that cannot be negative. So
its Var/mean is at least 1 − q_eff, with q_eff = Σqᵢ²/Σqᵢ, whatever the points' arrangement: even a perfectly rigid
lattice thinned at random cannot go lower. At these keep rates the bound is 0.793, 0.834 and 0.860. The primes sit
below it at all three X, at 0.760, 0.787 and 0.845. So no choice of points made independently, at the primes' density,
from any set of directions at all, is as even as the primes. Which numbers are prime must correlate with where their
angles fall: the primes avoid one another in angle at short range. This is what Rudnick and Waxman's model says through
the zeros of Hecke L-functions, measured here at short range. Whether this short-range shortfall is stated in the
literature was not searched; it is recorded where it fell.

### After run 7: the literature on the floor (searched 17 December 2026; Tom: "yes proceed", to searching for the short-range shortfall)

What was found, read against runs 5 to 7:
- **Rudnick and Waxman, §2.2** (arXiv:1705.07498): the smallest gap between the prime angles to norm x is about 1/x,
  against about 1/N² for N random angles. The repulsion at the finest scale is stated there.
- **Chen, Kim, Lichtman, Miller, Shubina, Sweitzer, Waxman, Winsor and Yang**, "A Refined Conjecture for the Variance of
  Gaussian Primes Across Sectors" (arXiv:1901.07386; Experimental Mathematics, DOI 10.1080/10586458.2020.1753598). From
  the ratios conjecture for Hecke L-functions, for smooth sectors and counts weighted by Λ, with K = X^λ: for
  1/2 < λ < 1, Var(ψ)/(C_f X^{1−λ}) = C_Φ log X + Δ_Φ + O(X^{−ε}) (their Conjecture 1.2), with no K in it; a second
  bifurcation at λ = 1, where the constant changes (their Theorem 1.1, unconditional for λ > 1). Divided by the mean,
  that is a ratio flat in K with a lower-order constant over log X. Run 6's floor has that form: flat in K across a
  factor of 17 at 10⁷ (λ from 0.61 to 0.79), its shortfall times ln X about constant (2.5 to 2.9). The constant for
  our statistic (sharp windows, unweighted, the inert primes left out) was not worked out, so this is a match of
  form, not of number.
- **joe-meyer/primes-research** (GitHub, unrefereed, December 2026; MIT code, CC BY 4.0 text): the same small-arc
  plateau, Var/mean 0.87 to 0.90, at X = 10⁸ to 10¹⁰ (0.883 for Z[i] at 10⁹), inert primes left out, every window
  position. Run 6's shortfall times ln X (about 2.5) gives 0.88 at 10⁹: the two agree. It states the same floor for
  independent selection that run 7 worked out, and notes that it says nothing of correlated selection. Its 2D Granville
  sieve models (numbers with a small prime factor, up to z, removed) reproduce the plateau, z = 1,000 most closely.
  It calls the plateau "a lattice effect".

**What this changes.** Run 7's record said the short-range shortfall is "what Rudnick and Waxman's model says through
the zeros of Hecke L-functions, measured at short range". That went too far. The form is Chen et al.'s lower-order
term. The mechanism others reproduce is the sieve: being prime means having no small factor, and that is set by
congruences on the lattice, which tie selection to position. A random thinning has no such tie. Run 7's bound is
stated in joe-meyer's report, so it is not new. The floor's existence and its 1/ln X form are known in the literature
(Chen et al. in form, joe-meyer in number); runs 5 to 7 reproduce them with exact words and add a control. Nothing
here is new.

### Run 8: the sieve (predictions and kills written 17 December 2026, before its script and before any of its numbers were computed; Tom: "plan and run the sieve test")

**Why.** Run 7 showed that no independent random choice of lattice directions at the primes' density reaches the
primes' floor. The literature (after run 7) names the mechanism: the sieve. A prime has no small factor, and whether a
norm a² + b² is divisible by a small prime is a congruence on (a, b), so which points survive is tied to where they
sit. Sieve models are reported (unrefereed) to reproduce the plateau. This run measures that ourselves, with the same
words and controls as runs 6 and 7.

**The route.**
- The primitive lattice points of run 7 (a > b ≥ 1, gcd 1, norm ≤ X) and their cached 20-bit words, X = 10⁵, 10⁶, 10⁷.
- The sieve S_z keeps a point when its norm has no prime factor ≤ z, for z = 2, 10, 100, 1,000, and z = √X (rounded
  down). At z = √X the survivors are exactly the split primes (a norm ≤ X with no factor ≤ √X is prime).
- The survivors are then thinned at random to the split primes' count and density profile in the norm (200 shells
  equal in ln norm, as run 7), 20 draws. So each S_z has the primes' count and profile; only the sieve differs.
- The floor points as run 7: K = 2,048 at 10⁵, 16,384 at 10⁶, 262,144 at 10⁷. Run 7's thinned lattice T (no sieve)
  there: 0.954, 0.961, 0.969; the primes P: 0.760, 0.787, 0.845. The gap T − P: 0.194, 0.175, 0.124.
- The control as runs 6 and 7. The fraction of the gap a sieve closes: G_z = (T − S_z)/(T − P).

**Predictions.**
- **W1 (exact).** At z = √X the sieve keeps exactly the split primes, its keep rate is 1 in every shell, and its
  Var/mean equals P's at every K.
- **W2 (order).** At each of the three floor points S_z/ctl falls as z grows through 2, 10, 100, 1,000.
- **W3 (the sieve reaches the floor).** At z = 1,000, S_z/ctl lies within 0.03 of P/ctl at all three floor points.
- **W4 (the small primes do most of it).** At z = 10 (the sieve by 2 and 5; 3 and 7 never divide a primitive norm),
  G_z is at least 0.5 at all three floor points. I am unsure of this one: it says the coarsest congruences, mod 2 and
  mod 5, carry most of the floor.
- **W5 (the control).** Every control mean lies within 4 of its own standard errors of 1.

**Kills.**
- **KW1:** a z = √X survivor that is not a split prime, a missing prime, or any |S_√X − P| above 10⁻⁹.
- **KW2:** at any floor point, S_z/ctl rising from one z to the next by more than 0.01 (the draws' noise there is a few
  thousandths).
- **KW3:** any |S_1000/ctl − P/ctl| above 0.03.
- **KW4:** any G_10 below 0.5.
- **KW5:** a control mean more than 4 standard errors from 1.

**Reported, not predicted:**
- the curves S_z/ctl against K at each X;
- the survivors' share of the lattice and the keep rate at each z;
- G_z at every z and floor point.

### Run 8 (17 December 2026): none killed

`runs/gpd/gpd8.py` (imports `gpd6.py`, reads run 7's cached lattice words), output `runs/gpd/run8.txt`; 2 minutes 49
seconds. "No prime factor ≤ z" was read as no factor ≤ z other than the norm itself, so a prime norm is never removed
by its own factor; that is what makes z = √X leave exactly the primes, as the plan says.

- **W1 held.** At z = √X (316, 1,000, 3,162) the survivors are exactly the split primes, and their Var/mean equals P's
  at every K (difference 0).
- **W5 held.** The control's farthest mean is 3.14 standard errors from 1 (band 4).
- **W2, W3 and W4 held. The sieve makes the floor.**

| at the floor point, over ctl | P | T (run 7) | S₂ | S₁₀ | S₁₀₀ | S₁₀₀₀ |
| --- | --- | --- | --- | --- | --- | --- |
| 10⁵, K = 2,048 | 0.760 | 0.954 | 0.904 (G 0.26) | 0.825 (0.66) | 0.767 (0.96) | 0.760 (1.00) |
| 10⁶, K = 16,384 | 0.787 | 0.961 | 0.927 (0.19) | 0.874 (0.50) | 0.804 (0.90) | 0.787 (1.00) |
| 10⁷, K = 262,144 | 0.845 | 0.969 | 0.938 (0.25) | 0.891 (0.63) | 0.849 (0.97) | 0.846 (0.99) |

Two cautions on these verdicts:
- W3 was a real test only at 10⁷. At 10⁵ and 10⁶, z = 1,000 is at or above √X, so S₁₀₀₀ is the primes exactly there.
  The plan did not see this. At 10⁷ it is a test, and S₁₀₀₀ is within 0.001 of P.
- W4 held at 10⁶ on the line: G₁₀ = 0.087/0.174 = 0.50.

**What it shows.**
- The floor is the sieve's. Thin the lattice to the primes' count and profile after removing the points whose norm
  has a small factor, and the floor appears. Removing the even norms (z = 2) closes a fifth to a quarter of the gap.
  Adding 5 (z = 10) closes half to two thirds. The primes to 100 close 90 to 97 per cent. At 10⁷ the sieve to 100,
  25 primes of the 446 below √X, leaves a set whose Var/mean is 0.849 against the primes' 0.845.
- Past z = 100 the rest is chance: once the small congruences are imposed, which survivors are prime acts like a
  random draw at these depths.
- So the short-range evenness is local arithmetic. Being prime means passing every small congruence, and each
  congruence on a² + b² is a pattern on the lattice, so it shapes which directions are allowed. This is the mechanism
  named after run 7 (joe-meyer's sieve models, unrefereed), measured here with exact words and the same controls. A
  reproduction.

**Where the GPD runs stand.** The stage gives the fairness (Hecke). At long range Rudnick and Waxman's rigidity holds,
with its lower-order term (runs 2 and 3). At short range there is a floor of the form Chen et al. give (runs 5 and 6).
It is not the lattice's own order (run 7), but the small primes' sieve (run 8). Every piece is known; the series' route
reproduces each with exact integer words, no π, and controls that separate them.
