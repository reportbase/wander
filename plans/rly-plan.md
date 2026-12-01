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
