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


## Run 2, planned (12 December 2026): K on a face, and K across cycles

*Plan and predictions written 12 December 2026, before any run 2 script was written (Claude; Tom: "yes", to writing it,
after a review proposed both parts and Claude checked its numbers by hand, PR 1011). Exact mathematics, numerical
integration and simulation; no measured data. Run 1's predictions and kill stand. The closed forms below were worked
by hand and their values evaluated once from the formulas; the run checks them by independent routes (quadrature of the
densities, Lloyd's alternation, Monte Carlo), and a closed form that the independent route misses is killed.*

*Known beforehand, cited as such.* Run 1 above (the Cauchy slots tan(jπ/2K) carry log₂ K bits of an even turn; under
error in levels the best cells have density ∝ √(density), K·E_best ≈ 2.18). Bennett 1948 and Panter–Dite 1951 for the
high-resolution error of a quantizer; Fisher information and the Cramér–Rao bound; Robbins and Monro 1951 for
stochastic approximation, whose asymptotic variance with the gain at its best is Var ψ / (slope)²; Kulldorff 1961
(*Estimation from Grouped and Partially Grouped Samples*) for estimation from grouped data. The 2D Cauchy as the law of
an even sky's slopes on a plane (GSC, R1564); the face w and Lambert's max(0, n·u) (R1624). The closed forms
(2K²/π²)·sin²(π/2K), (π²/12)(K² − 1)·tan²(π/2K) and the deficit log₂(π/e) were not found stated in a first look; they
are not claimed new, and a search is part of the run's write-up (R1598).

**Keep the case.** H is the thumb named as a length, the writer's (R1633); s = r/H a slope, u = ln s a level, K a
count. In part B what is carried from cycle to cycle is an instrument's estimate ĉ of a target's extent in thumbs: a
link carried, a write (R1639), the instrument's adaptation (R1620), never the read's.

### Part A: K slots on a plane, read through a face

A flat face at distance H from a plane receiving an even sky. Counted plainly, the slope radius r has the 2D Cauchy's
radial law r/(1 + r²)^{3/2} (median √3, R1564); through Lambert's face (a flat receiver, flux ∝ the cosine), it has
2r/(1 + r²)², in levels ½ sech² u.

- **A1 (Lambert's rings).** Under Lambert's face the median is at the corner, r = 1, and the equal-flux ring edges are
  r_j = √(j/(K − j)): one square root, no π and no other transcendental, both ends reached (r₀ = 0, r_K = ∞), mirrored
  (r_j·r_{K−j} = 1 exactly), carrying log₂ K bits. The plain count's equal-solid-angle edges √(j(2K − j))/(K − j) are
  not mirrored (r_j·r_{K−j} ≠ 1 for 0 < j < K/2) and put the median at √3. Checked to 10⁻¹² at K = 8, 32, 128, 512.
- **A2 (the stage's slots through the face).** The Cauchy slots tan(jπ/2K) under Lambert's face hold the shares
  p_j = sin(π/2K)·sin((2j + 1)π/2K), so their information falls short of log₂ K by 0.18183, 0.20631, 0.20859, 0.20879
  bits at K = 8, 32, 128, 512, tending to log₂(π/e) = 0.20880 (the limit: ∫₀^π ½ sin φ ln(π/2 · sin φ) dφ = ln π − 1
  nats). Checked by quadrature to 10⁻⁶.
- **A3 (the stage's slots are the face's best read in levels).** Under error in levels (as run 1: the mean of |u − û|,
  û the cell's conditional median), Bennett's density for Lambert's face is ∝ (½ sech² u)^½ ∝ sech u, the Cauchy's own:
  so the Cauchy slots are its best cells at high resolution, K·E → π²/8 = 1.23370. Predicted: K·E for the Cauchy slots
  under Lambert's face within 2% of π²/8 at K = 512; Lloyd's best within 2% of it too, and the Cauchy slots within 2% of
  Lloyd's at K = 512, the gap falling over K = 32, 128, 512; Lambert's own equal-flux rings err more than the Cauchy
  slots at K = 32, 128 and 512, the ratio rising with K. For the plain count (the 2D Cauchy), Lloyd's best K·E within 2%
  of B(½, ¼)²/16 = 1.71880 at K = 512.

What A would show: the slots that hold the most about an even turn on the line (run 1) are the slots of least error for
a flat face over a plane. The stage's spacing is the face's best read, though not its most informative one.

### Part B: K slots across cycles

A target of extent c (unknown) gives, each cycle, a reading y = c·s with s half-Cauchy (the heat). An instrument holds K
Cauchy slots about its carried estimate ĉ, edges ĉ·tan(jπ/2K), and each cycle learns only the slot y fell in. Between
cycles it updates δ̂ = ln ĉ by ln ĉ ← ln ĉ + (a/(t + 10))·ψ(slot), a Robbins–Monro step with the gain at its best,
a = 1/slope. With δ = ln(c/ĉ):

- **B1 (the unsliced read's bound).** The score of one reading is (s² − 1)/(s² + 1) = −cos 2θ, rational in s, its
  Fisher information ½: no estimator of δ has asymptotic variance below 2 per reading, and the rational score reaches 2.
- **B2 (what K slots can hold).** With the slots at the equal-heat edges, each slot has share 1/K and moves by
  (1/π)(sin(jπ/K) − sin((j + 1)π/K)) per unit of δ, so the K-slot read's Fisher information is
  I_K = (2K²/π²)·sin²(π/2K), a share sinc²(π/2K) of the unsliced ½: 81.057%, 94.964%, 98.722%, 99.679%, 99.920% at
  K = 2, 4, 8, 16, 32. The score that reaches it is ψ_j = −cos((2j + 1)π/2K), the unsliced score at the slot's middle
  turn: asymptotic variance 1/I_K = 2.46740, 2.10606, 2.02590, 2.00644, 2.00161.
- **B3 (the linear rank score).** ψ_j = (2j + 1)/K − 1 (equal steps over the slots) has asymptotic variance
  V_K = (π²/12)(K² − 1)·tan²(π/2K): 2.46740, 2.11670, 2.05014, 2.03449, 2.03064 at K = 2, 4, 8, 16, 32, tending to
  π⁴/48 = 2.02936. At K = 2 it is the one-bit sign rule (near or far of the corner), π²/4, and there it equals B2's
  (two slots have one score up to scale).
- **B4 (simulation).** 2,000 independent streams of T = 10⁵ cycles each, c = 1, ĉ started at e (one level off), numpy
  seed 2: T·Var(ln ĉ_T) within 10% of 2 for the rational score, of 1/I_K for B2's score and of V_K for B3's, at each K
  in {2, 4, 8, 16, 32} (the sampling scale of a variance from 2,000 streams is about 3%). The ordering B1 ≤ B2 ≤ B3 is
  not predicted to show beyond the noise at K ≥ 16, where the three differ by under 2%.
- **B5 (the carried mean).** The running mean of y over the same streams does not settle: the median over streams of
  the mean of the first n readings rises by (2/π) ln 10 = 1.4662 per factor 10 in n (within 20%) from n = 10³ to 10⁵
  (the sum of n half-Cauchy readings is n·(2/π)·ln n plus a term of order n; a stable law of index 1).

What B would show: a read of capacity K, carried across cycles, loses only the share 1 − sinc²(π/2K) of what the
unsliced read holds: under 1.3% from K = 8, under 0.1% from K = 32, nothing it reads needing more; the best score per
slot is the unsliced rational score at the slot's middle; one bit (near or far of the corner) keeps 81%. The carried
mean of the same readings never settles (R1609, R1461). Every piece is classical in kind (Fisher, Robbins–Monro,
grouped estimation, Bennett); the run is a reproduction on R1628's question: where a read's K goes and what it costs.

- Kill **KK2**: any closed form of A1, A2, B2 or B3 missed by its independent check beyond the stated tolerance; A3's
  Cauchy slots more than 2% above π²/8 or above Lloyd's best by more than 2% at K = 512, or Lambert's rings not erring
  more at K = 32, 128, 512; any B4 variance outside its 10% band; B5's rise per decade outside [1.17, 1.76].

### Run 2

(Results below this line.)

### Run 2 (12 December 2026; Tom: "yes"): nothing killed

`runs/kal/kal2.py`, output `runs/kal/kal2.txt`; numpy (seed 2), scipy.

- **A1: holds.** Lambert's rings √(j/(K − j)) hold shares 1/K to 1.2·10⁻¹⁶ by quadrature, mirrored to 2.2·10⁻¹⁶; the
  plain count's edges are off the mirror by at least 2.0 (|r_j r_{K−j} − 1|, 0 < j < K/2) and its median edge is √3 to
  12 digits.
- **A2: holds.** The Cauchy slots' shares under Lambert's face match sin(π/2K)·sin((2j + 1)π/2K) to 1.5·10⁻¹⁶; the
  deficit is 0.181830, 0.206307, 0.208595, 0.208785 bits at K = 8, 32, 128, 512, toward log₂(π/e) = 0.208801.
- **A3: holds.** Under Lambert's face, K·E for the Cauchy slots 1.12270, 1.20459, 1.22633, 1.23185 and for Lloyd's best
  1.10224, 1.19677, 1.22417, 1.23130, both rising to π²/8 = 1.23370 (within 0.2% at K = 512); the Cauchy slots above
  the best by 1.86%, 0.65%, 0.18%, 0.045%, the gap falling about fourfold for each factor 4 in K; Lambert's own rings
  err 1.08, 1.29, 1.55, 1.83 times the Cauchy slots'. The plain count's Lloyd best at K = 512: K·E 1.71545 against
  B(½, ¼)²/16 = 1.71880 (0.2%).
- **B2, B3: hold.** I_K and the rank score's V_K by quadrature match the closed forms to 10⁻⁹ at every K (shares
  81.05695%, 94.96412%, 98.72148%, 99.67914%, 99.91971%).
- **B4: holds.** T·Var(ln ĉ) against prediction: rational 1.879 (2), grouped 2.365, 2.001, 1.915, 1.889, 1.883 (2.467,
  2.106, 2.026, 2.006, 2.002), rank 2.365, 2.013, 1.944, 1.922, 1.919 (2.467, 2.117, 2.050, 2.034, 2.031): all
  within the 10% band, every one 4–6% low together. The streams share their readings across rules, so one sampling
  fluctuation (about 3% a variance, here about two of them) moves all eleven alike; the ordering rational < grouped <
  rank at each K shows, as the closed forms put it. Mean ln ĉ +0.0004 (no bias).
- **B5: holds.** The median running mean 5.206, 6.657, 8.164 at n = 10³, 10⁴, 10⁵: rises 1.451 and 1.507 per decade
  against (2/π) ln 10 = 1.466; it does not settle.

*The search R1598 asks for* (one extended search, 12 December): no statement of the K-slot Fisher share
sinc²(π/2K) for equal-heat cells, of the rank score's (π²/12)(K² − 1)tan²(π/2K), or of the deficit log₂(π/e) was found;
the nearest is Farias et al., quantized estimation of a Cauchy scale (arXiv:1310.6945), with analytic expressions for
the scale problem and a point-density approximation for its cells, and Zheng and Gastwirth (Statistica Sinica 10, 2000)
on where the Fisher information lies in an ordered sample. The closed forms are elementary sums; they are not claimed
new.

What it means. A read's K is cheap: K equal-heat Cauchy slots, carried across cycles by an instrument, keep sinc²(π/2K)
of what the unsliced read holds, under 1.3% lost from K = 8, and the best score per slot is the unsliced rational score
−cos 2θ at the slot's middle turn; one bit, near or far of the corner, keeps 81%. The carried mean of the same
readings rises by (2/π) ln 10 a decade and never settles. On a plane, the stage's slots are the least-error read of a
flat face (Lambert's), within 0.05% of the best at K = 512, while that face's own equal-flux rings, π-free and
mirrored, carry the most bits; the two roles run 1 found on the line (information to the Cauchy's slots, error to
wider ones) are taken on the plane by the face's rings and the Cauchy's slots. A reproduction on R1628's question,
classical in its pieces.
