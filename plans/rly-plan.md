# RLY: the relay as a read–write cycle

*1 December 2026. After R1355 (the heart example removed because it was not a clean Cauchy-based example), Claude
proposed SUM's relay of standpoints as a clean one for *Reads and Writes* §9's "The read–write cycle among the ways"
(R1348). Tom: "Yes". Exact mathematics and a seeded simulation, predictions committed before any run. Nothing goes into
a paper until Tom rules on the result.*

## Known beforehand

These are classical or already in the corpus, and are not tested as new:
- A Cauchy of centre m and scale γ is where a uniform turn from the point (m, γ) lands on a line (the lighthouse; the
  Poisson kernel of the half-plane).
- Independent Cauchys add their points z = m + iγ (Lévy; McCullagh 1996). SUM (R358) read this as a relay of
  standpoints: a turn landed at height γ₂, and turned again, lands as one turn from height γ₁ + γ₂.
- Real Möbius maps carry Cauchy(z) to Cauchy(g(z)) (McCullagh 1996; ADR, R360).
- CRC (R1236) and R1238 ("fingers reading fingers"): stacked reads are one read, the heights added, the layers
  uncountable.

## The reading, before the run

Read the relay as the read–write cycle of R1348, round by round.
- **The read:** a uniform turn from a standpoint at height γ_k above the line, its foot offset m_k from where the
  previous round landed.
- **The write:** the landing, a point on the line. It keeps no direction (it is faceless) and is the foot of the next
  read.
- **The synthesis:** the complete cycle of n rounds, which is one read from the summed standpoint Σz_k.

What the cycle keeps is the sums (Σm, Σγ). What it loses is how many rounds there were and in what order, unless the
writes in between are kept: then each round's height comes back.

It never closes. The heights only add, so the composed standpoint rises with every round and no round returns it.

A round that is not a uniform turn (an amount added, here a Gaussian step) breaks the family.

## Predictions

Notation: Cauchy(z) with z = m + iγ; seeds fixed in the script; 10⁵ relays a sample unless stated.

- **Q1 (n rounds are one read), exact.**
  - Three rounds with (m, γ) = (0, 1), (0.5, 2), (−1, 3).
  - The three-fold convolution of their densities, by 40-digit quadrature, equals the Cauchy(−0.5 + 6i) density at
    x ∈ {−5, −1, 0, 0.7, 3, 10} to 10⁻²⁵.
  - *Killed* if any point misses.
- **Q2 (kept and lost), seeded.**
  - Final landings of relays with heights (1, 2, 3), (3, 2, 1), (2, 2, 2) and the single round (6), all feet 0, are
    one law: every pair's two-sample KS distance is under 0.008, and each sample's half interquartile range is within
    1% of 6.
  - Kept writes give each round back: for heights (1, 2, 3), the half interquartile range of each round's increment
    (landing minus the previous landing) is within 2% of its γ_k.
  - *Killed* if any of these fails.
- **Q3 (a turn between rounds keeps the family).**
  - Round 1 lands at Cauchy(i). The landing is then carried by g(x) = (2x + 1)/(x + 3), then read again with
    Cauchy(i). Predicted law: Cauchy(g(i) + i) = Cauchy(0.5 + 1.5i).
  - Exact: the density of g(X₁) + X₂, by 40-digit quadrature, equals it at the six points of Q1 to 10⁻²⁰.
  - Seeded: quartiles 0.5 ± 1.5 within 0.02.
  - *Killed* if either fails.
- **Q4 (a round that is not a turn breaks it).**
  - A Cauchy(i) round followed by a Gaussian step of standard deviation 1 (a Voigt).
  - The best Cauchy fit (centre 0, scale chosen to minimise the largest CDF gap, exact by quadrature) still misses the
    law by between 0.005 and 0.05 in the largest CDF gap.
  - *Killed* if outside that range.
- **Q5 (it never closes).**
  - The share of n-th landings within γ₁ of the start, all heights 1, all feet 0: exactly (2/π)·atan(1/n), which
    falls to 0.
  - Seeded at n = 1, 4, 16: each within 0.005 of 0.5, 0.1560, 0.0397.
  - For contrast, exact: the exchange s ↦ −1/s applied twice returns every s, so a cycle of turns closes in two rounds
    where the relay never does.
  - *Killed* if any seeded share misses.
- **Q6 (the scale test).**
  - The world scaled by k = 10³ (every m, γ and landing times k): every landing moves by k.
  - The share of final landings within one composed half-width of the composed foot is ½, exactly and seeded within
    0.005, at both scales.
  - *Killed* if not.
- **Q7 (the verdict, a judgment).** The relay is a read–write cycle in the sense of R1348: reads that turn, writes
  that land and keep no direction, and a complete cycle that is one read. It keeps the sums, loses the layers unless the
  writes are kept, and never closes. Only uniform turns keep it in the family.
  - *Killed* if Q1, Q2, Q3 or Q5 fails, since then the relay is not cleanly that cycle.

Q1, Q3 and Q6 are classical identities, so a kill there would be my set-up. Q2's recovery, Q4's band and the verdict
are what can fail.

## Runs

### Run 1 (1 December; `runs/rly/rly.py`, output `runs/rly/rly-run1.txt`)

Q1, Q2 and Q3 killed; Q4, Q5 and Q6 not killed; Q7 killed (it rests on Q1–Q3).

- **Q1 killed by my set-up.** The nested 40-digit quadrature (a convolution inside a convolution, both over the whole
  line) agreed with Cauchy(−0.5 + 6i) only to 2.5–8.9·10⁻⁶, against my 10⁻²⁵. Post hoc (`runs/rly/rly1-posthoc.py`,
  output `rly1-posthoc.txt`): more quadrature degree at x = 0 takes it from 5.2·10⁻⁶ to 2.2·10⁻⁷. The gap is the
  quadrature's, not the relay's; I chose a method that could not reach my own bound.
- **Q2 killed by my tolerance.** The relays (1, 2, 3), (3, 2, 1) and (2, 2, 2) had half interquartile ranges within
  0.5% of 6, every pair's KS distance was 0.0036–0.0061 (under 0.008), and the kept writes gave each round back within
  0.5%. The kill was the single round (6): 1.20% off against my 1%. Post hoc, over 20 seeds that estimator's spread is
  0.36%, so my 1% was under three standard errors.
- **Q3 killed by my set-up and my tolerance.** The exact part held to 10⁻⁴¹ at five of the six points and 1.2·10⁻¹⁸ at
  x = −5 (the quadrature, against my 10⁻²⁰). The seeded quartiles were −0.970 and 2.028, against ±0.02. Post hoc, over
  20 seeds their spread is 0.013–0.017, so my 0.02 was little more than one standard error.
- **Q4 not killed.** The Cauchy round followed by a Gaussian step: the best Cauchy fit (scale 1.299) still misses the
  law by 0.0168 in the largest CDF gap. A round that is not a turn breaks the family.
- **Q5 not killed.** The share of n-th landings within γ₁ of the start was 0.4996, 0.1556 and 0.0400 at n = 1, 4, 16,
  against (2/π)·atan(1/n) = 0.5000, 0.1560 and 0.0397. Two exchanges s ↦ −1/s return every s.
- **Q6 not killed.** The share within one composed half-width was 0.4995 at k = 1 and 0.4961 at k = 10³.

## Run 2: predictions (committed before the run)

The same claims, each kill above repaired in its method or its bound. Q4–Q6 stand from run 1 and are not rerun.

- **Q1′ (n rounds are one read), exact, step by step.** Each step is one convolution by 40-digit quadrature, the
  integrand split at its poles' real parts: f₁ ∗ f₂ equals Cauchy(0.5 + 3i), and Cauchy(0.5 + 3i) ∗ f₃ equals
  Cauchy(−0.5 + 6i), at the six points of Q1 to 10⁻³⁰. *Killed* if any point misses.
- **Q2′ (kept and lost), seeded.** As Q2, with every bound set at four standard errors from run 1's post hoc spread.
  - Pairwise KS distances under 0.008.
  - Each sample's half interquartile range within 1.5% of 6.
  - Each kept round's increment within 1.5% of its γ_k.
  - Fresh seed. *Killed* if any fails.
- **Q3′ (a turn between rounds keeps the family).**
  - Exact as Q3, with the integrand split at the poles of both factors, to 10⁻³⁰.
  - Seeded with a fresh seed: quartiles within 0.07 of −1 and 2.
  - *Killed* if either fails.
- **Q7′ (the verdict).** As Q7, on Q1′, Q2′, Q3′ and run 1's Q5.

### Run 2 (1 December; `runs/rly/rly2.py`, output `runs/rly/rly-run2.txt`)

Nothing killed.

- **Q1′ not killed.** Both convolution steps agree with the summed standpoint to 1.4·10⁻⁴¹ at all six points:
  f₁ ∗ f₂ = Cauchy(0.5 + 3i), then Cauchy(0.5 + 3i) ∗ f₃ = Cauchy(−0.5 + 6i).
- **Q2′ not killed.**
  - Final landings of (1, 2, 3), (3, 2, 1), (2, 2, 2) and (6): half interquartile ranges within 0.67% of 6; pairwise
    KS distances 0.0021–0.0049.
  - Kept writes give each round's γ back within 0.64%.
- **Q3′ not killed.** The turned relay matches Cauchy(0.5 + 1.5i) to 1.7·10⁻⁴¹; the seeded quartiles are −1.0009 and
  1.9975.
- **Q7′ not killed.** With run 1's Q4–Q6, the relay is a read–write cycle in R1348's sense:
  - reads that turn, writes that land and keep no direction, and a complete cycle that is one read from the summed
    standpoint;
  - it keeps the sums and loses the layers and their order unless the writes are kept, which give each round back;
  - a turn between rounds keeps the family; a round that is not a turn (a Gaussian step) breaks it, 0.017 in the
    largest CDF gap;
  - it never closes: the share near the start falls as (2/π)·atan(1/n).

Classical throughout (Lévy; McCullagh 1996); the reading is Claude's and is not ruled. Since R1357 it is in *Reads and Writes* §9.
