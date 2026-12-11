# KAL: where a read puts its K slots

*Plan and predictions written 11 December 2026, before any script was written (Claude; Tom: "k is important.   k is
the capacity to read.    physical objects only know there own extent or capacity to read.  the light house knows it's
own shadow.", "k in k of n", then "then there problem of where to allocate K, all in the near field or split between
near and far field or some other split", then "yes, write the plan"). The K is R1575's, K, not N: how many slots a read
holds. Tom's question: of K slots, how many go to the near field (home to the corner) and how many to the far field
(the corner to the horizon), and how are they spaced within each. Nothing above the "Runs" line is edited after the
run. Exact mathematics and numerical integration of it; no measured data.*

*Known beforehand, cited as such.* The series: the even turn puts half of the heat on each side of the corner, the median
at the corner (OFS Theorem 6), and the exchange s → 1/s carries the near field onto the far (R1617); H is a zoom, and the
best H puts the thing read at the corner (R226, OFS Proposition 13); past the corner the levels are doublings, so the far
field is reached in about ln V addresses (R188, R1608); the cull, K slots whatever N, checked as a bar of 23 tools
(R1575, `ring.html`). Outside: a quantizer whose cells hold equal probability gives the most information a K-cell read
can carry, log₂ K bits (maximum entropy of a K-valued output); for mean absolute error the best cells in the
high-resolution limit have point density proportional to the square root of the source's density (Bennett 1948;
Panter and Dite 1951; Gersho and Gray, *Vector Quantization and Signal Compression*, 1992). draw's labs were looked
through (11 December): none allocates a read's slots between the fields; the nearest counts dyadic bands (PSL).

## The set-up

The reader's own extent sets the unit: H = 1, the corner at s = 1. A read is K slots on the slopes, boundaries
0 = b₀ < b₁ < … < b_K = ∞; a target at slope r lands in one slot, and the read reports which. Work in levels,
u = ln s, so the corner is u = 0 and the exchange is u → −u.

**Targets** (what the reader does not know about where the thing read is):
- **T1, the even turn**: the target's direction uniform over the quarter turn, so r has the heat, density
  (2/π)/(1 + r²), the stage's; in levels g(u) = (1/π) sech u. T1c: the same at scale c (the target's extent c times
  the reader's), c ∈ {1, e, e²}.
- **T2, a band of levels**: u uniform on [−L, L], L ∈ {2, 5, 10}, a writer's band (every level in it alike).

**Allocations** (where the K slots go):
- **C, the Cauchy's**: boundaries tan(jπ/2K), even in the turn: K/2 slots each side of the corner.
- **Split n**: n slots even in the turn over home to the corner (boundaries tan(jπ/4n)), K − n even in the turn over the
  corner to the horizon; n = 1 … K − 1. n = K/2 is C; n = K − 1 is all in the near field but one slot for the whole far
  field; n = 1 the reverse.
- **Levels**: equal widths in u over [−L*, L*] with the two end slots open to home and the horizon, L* chosen best for
  each target.
- **Best-for-error**: the cells minimizing the mean error in levels for the target, found numerically (Lloyd's
  alternation for absolute error), the reference.

**Criteria** (what the read is for):
- **I, information**: the entropy of the slot reported, in bits; at most log₂ K.
- **E, error in levels**: the mean of |u − û|, û the best single value within the slot (the slot's conditional median
  of u).

Each is computed by numerical integration of the exact densities, to 10⁻⁹, for K ∈ {8, 32, 128, 512}.

## Predictions

- **P1, the split is half and half.** For T1 (c = 1) and for T2, under both I and E, the best n is K/2, and both
  criteria worsen as n moves either way: the exchange u → −u carries the target and either criterion onto themselves, so
  a split and its mirror score alike, and the best lies between. All in the near field (n = K − 1) under T1 holds exactly
  1 + ½ log₂(K − 1) bits against log₂ K, about half the bits; under E it pays a fixed amount from its one far slot,
  ½ E[|u − m| : u > 0] with m = ln(1 + √2), the far half's median, which does not fall with K, where C's E falls toward 0.
- **P2, another split is a moved corner.** For T1c at scale c with H = 1, the I-best allocation is the target's own
  equal-mass slots, which put n* = K·(2/π)·arctan(1/c) of them below the corner (to the nearest slot); those slots are C
  at H = c, carrying exactly log₂ K bits. So a split other than half is the even split with its corner moved, the zoom,
  and holds no more than the half split at H = c; at H = 1 the half split holds less than log₂ K by an amount set by c
  alone.
- **P3, the spacing depends on what the read is for.** Under T1: C gives exactly log₂ K bits, and no allocation gives
  more (I is C's, the cull). Under E, C is not best: the best cells have point density ∝ (sech u)^½ in levels, wider
  than C's ∝ sech u, and C's error falls as (ln K)/K (its far slots widen as ln(1 + 1/k) at the k-th from the end)
  where the best falls as 1/K; so E_C/E_best grows with K, roughly as ln K, over K = 8 … 512.
- **P4, a writer's band wants levels.** Under T2, the levels allocation gives log₂ K bits and beats C under I and E;
  C's information falls short of log₂ K by more as L grows (its slots crowd within a level or two of the corner while the
  band runs L levels each way).
- Kill **KK**: under T1 (c = 1) or T2 the best n is not K/2 (for K even) under I or E; or P2's n* is off
  K·(2/π)·arctan(1/c) by more than one slot; or C's information under T1 departs from log₂ K by more than 10⁻⁶ bits, or
  some allocation exceeds it; or E_C/E_best under T1 does not grow over K = 8, 32, 128, 512; or under T2 at L = 10 C's
  information is not below the levels allocation's.

## What a hold would mean

Tom's question has a two-part answer. The split is half and half whenever nothing favours near over far (P1), and any
other split is the same split with the corner moved, a choice of H, the reader's zoom or, for a physical object, its own
extent (P2): a lighthouse's shadow is half within y of its foot and half beyond. Within each half, the spacing is the
read's purpose: equal heat per slot, the Cauchy's cull, holds the most a read can about an evenly turned target (I),
while for the smallest error in levels the slots spread farther out, and over a writer's band of levels they go by
doublings (P3, P4). Every piece is known (maximum entropy, Bennett and Panter–Dite, the series' corner and zoom); the
assembly answers the series' question and would claim nothing new (R1598).

## Runs

(Results below this line.)

### Run 1 (11 December 2026): killed on P1 (the band); P1 under the even turn, P2, P3, P4 hold

`runs/kal/kal.py`, output `runs/kal/kal.txt`; numpy, scipy, mpmath (30 digits). Each cell's information and error in
closed form: under T1 the antiderivative of F is (2/π) Im Li₂(i e^{u − ln c}), checked against direct quadrature on
four cells to 16 digits before the run; under T2 piecewise polynomials. For K = 512 the split scan took every 8th n and
K/2 ± 8; a check after it (below) scanned K/2 ± 48 one by one.

- **P1: holds under T1, killed under T2.** Under the even turn the best n is K/2 by both criteria at every K, both
  criteria monotone away from it; all in the near field holds 2.403677, 3.477098, 4.494342, 5.498590 bits at K = 8, 32,
  128, 512, equal to 1 + ½ log₂(K − 1) to six places, and its error 0.4637, 0.4014, 0.3832, 0.3777 falls to the
  predicted floor ½ E[|u − ln(1 + √2)| : u > 0] = 0.375476 and not below. Under the band T2 the best n is K/2 at K = 8
  and 32 but not always beyond: at L = 2, K = 128 n = 61 (and its mirror 67) holds 6.635958 bits against K/2's 6.624183
  and errs 0.010895 against 0.011085; at L = 5, K = 512 n = 219 (and 293) holds 7.968338 against 7.965721; at L = 2,
  K = 512 E is least at n = 253 (0.002767 against 0.002773). The curves are symmetric (n and K − n agree to all digits)
  but bumpy: the band's hard edges at ±L fall between the slots, so as n moves a slot crosses an edge and a cell empties
  or fills, and a mirror pair off the centre wins. The symmetry argument gave mirror pairs, not a centred best; it holds
  only where the score is smooth in n, as under the heat. The losses are small (at most 0.012 bits, 1.7% in error), but
  KK fires as written.
- **P2: holds.** The target's equal-mass slots hold exactly log₂ K bits and put below the corner 1, 7, 28, 114 (c = e;
  predicted 1.795, 7.181, 28.725, 114.902) and 0, 2, 10, 43 (c = e²; predicted 0.685, 2.740, 10.962, 43.846): the
  floor of the prediction, within one slot. The best split by I has n = 2, 7, 29, 115 and 1, 3, 11, 44. The half split at
  H = 1 falls short of log₂ K by 0.340, 0.346, 0.3466, 0.3466 (c = e) and 1.187, 1.248, 1.2514, 1.2516 (c = e²), settling
  to an amount set by c.
- **P3: holds.** C holds log₂ K bits exactly (off 0.0). Its error in levels 0.2739, 0.0901, 0.0279, 0.00834; the best
  (Lloyd for absolute error, from the √-density compander) 0.2439, 0.0663, 0.01697, 0.00427, K·E_best settling at 2.18
  (a 1/K law); the compander within 0.05% of the best; E_C/E_best 1.12, 1.36, 1.65, 1.96, rising about 0.27 for each
  factor 4 in K (as ln K). The best-for-error slots hold 2.88, 4.80, 6.77, 8.76 bits, less than C's.
- **P4: holds.** Under the band, levels at L* = L hold exactly log₂ K and err L/(2K); C falls short of log₂ K by
  0.05–0.38 bits at L = 2, 0.60–1.03 at L = 5, 1.11–3.19 at L = 10, and errs more in every case (at L = 10, K = 512,
  0.468 against 0.0098).

What it means. For the stage's own target the answer to Tom's question is as predicted: half near and half far; any
other split is the half split at a moved corner (the zoom, or an object's own extent); the Cauchy's spacing holds the
most information, and the least error in levels wants slots spread farther out. The kill is the band's: with hard edges
nothing makes the centre best, and a slightly lopsided split wins by little. All pieces are known (maximum entropy,
Bennett and Panter–Dite, the series' corner and zoom); a reproduction of them on Tom's question, nothing new claimed.

