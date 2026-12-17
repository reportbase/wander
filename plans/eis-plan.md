# EIS: the Eisenstein primes on the dial

*Plan, predictions and kills written 17 December 2026, before the run's script and before any of its numbers were
computed (Claude; Tom: "plan and run the Eisenstein dial", after "let's go back to number theory and prime" and "tell me
about what the prime route might mean"). The code was checked free first (no `plans/eis-plan.md`, no `runs/eis/`, no
EIS in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

GPD wrote every Gaussian prime's direction as exact bytes: the read is the sign test b ≥ a, the handover the ring's
own squaring, no division, root, π or trigonometric call. The Gaussian integers are the square lattice, whose slopes
b/a are the stage's slope chart itself. The Eisenstein integers Z[ω], ω = (−1 + i√3)/2, are the hexagonal lattice: in
the plane a + bω sits at (a − b/2, b√3/2), and every direction's tangent carries √3. The question: does the dial stay
exact where the lattice's own geometry is irrational, and does the stage appear there as it did on the square one?

## The dial on Z[ω], worked out before the run

- **The sector.** Z[ω] has six units, so one ideal is one point of the sector of a sixth of a turn, 0 ≤ arg < π/3,
  which is 0 ≤ b < a. A split prime p ≡ 1 (mod 3), p = a² − ab + b², gives two ideals there, (a, b) and its mirror.
- **The read.** The sector's middle (arg = π/6) is the line a = 2b. The read is the sign test b against a − b: no √3.
- **The handover.** Squaring doubles the direction: (a + bω)² = (a² − b²) + (2ab − b²)ω. From the lower half it stays in
  the sector; from the upper half it lands in the next sixth and is turned back by the unit −ω, a step of integers:
  −ω(c + dω) = d + (d − c)ω. So the dial is (read, then square, then turn back if the read said upper), the ring's own
  arithmetic throughout.
- **The exchange.** (a, b) ↦ (a, a − b) is the mirror in the middle line (conjugation turned by a unit). It swaps
  the halves, so the word of the mirror is (2^m − 1) − w, and the corner is the median by construction.
- **The lattice's own ratio.** s = b/(a − b) runs from 0 (arg 0) through 1 (the middle) to ∞ (arg π/3). The norm in it
  is a² − ab + b² = (a − b)²(1 + s + s²). An even direction gives s the heat **1/(1 + s + s²)**: the reciprocal of the
  norm form, rational, no √3 and no π. It is the Cauchy family's member at s = ω (location −½, scale √3/2; a real Möbius
  image of the even turn, Knight 1976, McCullagh 1996), as the square lattice's 1/(1 + s²) is its member at i. √3 and π
  enter only at the total, ∫₀^∞ ds/(1 + s + s²) = 2π/(3√3), and at the quartiles, which the heat puts at
  s = (√3 − 1)/2 = 0.36603 and √3 + 1 = 2.73205. The plain Cauchy in s would put them at √2 − 1 = 0.41421 and 2.41421.

## Known beforehand

- Hecke (1918, 1920): the angles of the prime ideals of an imaginary quadratic field are evenly spread, through his
  Grössencharaktere; for Z[ω] the characters are (z/|z|)^(6k).
- GPD runs 1 to 8 on Z[i]: every word exact; the largest slot deviation falling with X; the primes more even than
  chance; Var/mean at K = 256 and X = 10⁸ 0.361 (moving windows of 4,096 cells, split ideals, the inert ones at angle 0
  included), rising with ln K at slope 0.092; below the control at every K from 16 to 1,024.
- Rudnick and Waxman (2019) stated their conjecture for Z[i]; its heuristic (the zeros of Hecke L-functions) is the
  same in form for Z[ω]. Not searched for Z[ω]'s sectors before the run.
- That lattice directions are weighted by the reciprocal of the quadratic form is classical (the area of a sector of
  the ellipse Q ≤ X); the reading as the stage is the series'.

## The route

- Every split prime ideal of Z[ω] of norm ≤ X in the open sector (0 < b < a, a² − ab + b² prime, a ≠ 2b), X up to 10⁸,
  each given a 12-bit word by the dial in exact integers (gmpy2). The inert primes q ≡ 2 (mod 3), at arg 0 with norm q²,
  are counted beside them as GPD run 2 did; the ramified prime (norm 3, on the middle line) is left out.
- The DHV's route: floor(4096 · arg/(π/3)), arg = atan2(b√3/2, a − b/2), at 50 digits (mpmath) for every ideal of norm
  ≤ 10⁷, and in float64 for all.
- The bytes: the word's first 8 bits, 256 slots, at X = 10⁵, 10⁶, 10⁷.
- The variance: moving windows of 4096/K cells over all 4,096 offsets, Var/mean of the counts, K = 16 to 1,024, at
  X = 10⁷ and 10⁸, split and inert ideals as GPD run 2.
- The control (R1668): 200 whole samples of the data's size, the split ideals drawn evenly in angle (half of them, each
  with its mirror, as the data have), the inert ideals in cell 0 as in the data; each control's Var/mean computed as on
  the data; the band its 2.5% and 97.5% points. The quartile's band: 200 samples of the data's count of evenly drawn
  directions, the lower quartile of s in each.

## Predictions

- **E1 (exact without √3).** Every word from the dial equals the 50-digit angle's word for every ideal of norm ≤ 10⁷;
  no ideal meets an edge to 10⁸.
- **E2 (Hecke).** The largest relative deviation of the 256 byte slots falls from X = 10⁵ to 10⁶ to 10⁷.
- **E3 (the stage is the reciprocal norm form).** At X = 10⁸ the split ideals' lower quartile of s = b/(a − b) lies
  within 0.003 of 0.36603 (the heat 1/(1 + s + s²)), and outside 0.003 of 0.41421 (the plain Cauchy in s). The median
  is the corner, s = 1, by the exchange.
- **E4 (more even than chance).** Var/mean lies below the control's 2.5% point at every K from 16 to 1,024 at both X.
- **E5 (the same rigidity as the square lattice).** At K = 256 and X = 10⁸, Var/mean (moving windows) is within 0.10 of
  the Gaussian primes' 0.361.

**Reported, not predicted:** the counts; the share of ones in bits 2 to 8; the float64 disagreements; Var/mean at every
K beside Rudnick and Waxman's leading form min(1, 2 ln K/ln X) and the Gaussian values of GPD run 2; the integers' size
at the last read; the time of the dial against the angle.

## Kills

- **EK1:** any word differing from the 50-digit angle's, or any edge met.
- **EK2:** the largest deviation does not fall at each step of X.
- **EK3:** the lower quartile more than 0.003 from 0.36603, or within 0.003 of 0.41421.
- **EK4:** Var/mean at or above the control's 2.5% point at any K from 16 to 1,024 at either X.
- **EK5:** Var/mean at K = 256, X = 10⁸ more than 0.10 from 0.361.

A reproduction whichever way it falls: Hecke's evenness on Z[ω] and the reciprocal-form weighting of lattice
directions are classical. What would be the series' is the reading: the dial exact on a lattice whose geometry needs
√3, and the stage met there as the Cauchy at ω, rational in the lattice's own ratio, with √3 and π only at the total.

## Runs

### Run 1 (17 December 2026): none killed

`runs/eis/eis.py`, `runs/eis/run1.txt`.

- **The set.** 2,880,517 split ideals in the lower half-sector to norm 10⁸, one for each prime p ≡ 1 (mod 3) up to 10⁸
  (the count matches the sieve's exactly), so 5,761,034 in the sector with their mirrors; 617 inert ideals at arg 0.
- **E1 held.** The dial wrote every word in integers (120 s on four processes; the largest integer at the last read
  54,427 bits) and met no edge. All 664,388 words to 10⁷ equal the 50-digit angle's, which needed √3 and π; the float64
  angle also agrees on all 5,761,034. The exchange is exact: 39,231 mirrors dialled directly to 10⁶ all give 4095 − w.
- **E2 held.** The largest byte-slot deviation falls 0.572, 0.152, 0.039 at 10⁵, 10⁶, 10⁷ (Poisson's sd 0.164, 0.057,
  0.020). χ² on 255 is 157, 130 and 107: the mirror makes the 256 slots 128 independent ones, and the primes sit below
  even that, as on Z[i].
- **E3 held.** The lower quartile of s = b/(a − b) is 0.36606 against the heat's (√3 − 1)/2 = 0.36603, inside the
  control's band (0.36542 to 0.36665), and 0.048 from the plain Cauchy's 0.41421. The upper quartile is 2.73176 against
  √3 + 1 = 2.73205; the median is 1 by the exchange. Below the heat's eight equal-heat edges the shares are 0.1249,
  0.2500, …, 0.8751. The stage on the hexagonal lattice is 1/(1 + s + s²), the reciprocal of its norm form in its own
  ratio, the Cauchy at ω.
- **E4 held.** Var/mean is below the control's 2.5% point at every K from 16 to 1,024 at both X, by large margins
  (0.374 at K = 256 and 10⁸ against the control's 0.878).
- **E5 held.** At K = 256 and X = 10⁸, 0.374 against the Gaussian primes' 0.361. Across K at 10⁸ the two lattices run
  together: 0.143, 0.194, 0.263, 0.320, 0.374, 0.412, 0.498 here against 0.082, 0.102, 0.174, 0.277, 0.361, 0.455,
  0.543 on Z[i], both under Rudnick and Waxman's leading form (0.301 to 0.753) by a lower-order term.
- **Reported.** Every bit's share of ones is exactly ½: the mirror flips all twelve bits, so this is the exchange, not
  evidence.
- **What it shows.** On a lattice whose geometry needs √3, the dial still writes every prime's direction exactly with
  integer signs and squarings: the exactness is the ring's (squaring doubles a direction, a unit turns it back), not
  the square lattice's. The stage is met there in the lattice's own ratio as 1/(1 + s + s²), rational, √3 and π only
  at the total and the quartiles' places; the square lattice's 1/(1 + s²) is the same thing for a² + b². And the primes'
  rigidity is the same in size on both lattices. A reproduction: Hecke (1920) for the evenness, the reciprocal-form
  weight classical, the variance as Rudnick and Waxman's heuristic says for any such field (not searched for Z[ω]'s
  sectors). The reading, the stage as the reciprocal of the lattice's norm form, the dial as its ring's arithmetic, is
  the series'.
