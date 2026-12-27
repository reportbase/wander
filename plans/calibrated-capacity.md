# Calibrated capacity: four ideas, a first working

19 Dec 2026 (Tom, of R1700's framing, the Cauchy as a density map a read's capacity is calibrated against: "that
framing is rich with possibilities for new ideas", then "add the four ideas to the paper, and let's start exploring
them."). A working note, no run. Under R1698 none of this is a run: every statement is an identity or a classical
theorem, and none commits to a number the classical account does not give. Each was worked once for this note, in exact
fractions where it says so and otherwise to 30 digits; no script is kept, and the formulas below are enough to do each
again. The four are in *Reads and Writes* §3, "Calibrated against the map". It continues `plans/cauchy-own-terms.md`
and `plans/far-end-twice.md`.

## The framing
A read holds the sweep in K slots, each 1/K of the heat, laid from the map and K alone. That is a calibration: it is
fixed before anything arrives, against the stage and never the paint (R1700, R1699). The four ideas ask what follows
from holding the map as a calibration and not as a law the paint obeys.

## 1. The capacity is spent two ways
Let μ be the stage and ν a paint, a law of where arrivals stand on the sweep, and p_j = ν(slot j). The kept slot
carries H_K = −Σ p_j log₂ p_j bits. Then

  log₂ K = H_K + D_K,  D_K = Σ p_j log₂(K p_j),

exactly, for every paint and every K. D_K is the paint's relative entropy against the stage as K slots hold it: its
lean. The calibrated capacity is all there is, and it goes to the write or to the lean.
- **The two ends.** An even paint has D_K = 0 at every K: the write carries the whole capacity and the record says
  nothing of the paint. A paint that always arrives in one slot has H_K = 0 and D_K = log₂ K: the write carries nothing
  and the whole capacity says where the paint is. Tom's two cases, the stage that says nothing of the paint and the
  paint that has not moved, are the two ends of one identity.
- **It rises to a limit.** D_K never falls when K doubles (a finer cut cannot lose relative entropy) and rises to
  D(ν‖μ), which is finite for a paint with a density that does not pile up. Worked for three paints, the edges at the
  stage's slots:

  | Paint (per unit of s) | K = 2 | 4 | 8 | 16 | 64 | 1024 | limit, bits |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | Bayes–Laplace, 1/(1 + s)² | 0 | 0.02134 | 0.02929 | 0.03152 | 0.03224 | 0.03229 | 0.032286 |
  | 2s/(1 + s²)², which the exchange keeps | 0 | 0.12757 | 0.18183 | 0.20043 | 0.20808 | 0.20880 | 0.208801 |
  | 2/(1 + s)³, which it does not | 0.18872 | 0.26805 | 0.29713 | 0.30671 | 0.31058 | 0.31094 | 0.310939 |
  | the Cauchy | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Bayes–Laplace's limit has a closed form, (ln(π/2) + π/2 − 2)/ln 2, since on the chord (1 + s²)/(1 + s)² = a² + b² and
  ∫₀¹ ln(a² + b²) da = π/2 − 2; it is OBP's 0.0323. Its K = 4 value is exact too, from slots 1 − 1/√2 and 1/√2 − ½. A
  paint the exchange keeps has D₂ = 0: the corner cuts it in half, and the lean begins at K = 4.
- **What a record learns.** One write says which slot. A record of n writes says more only through the lean: the chance
  that an even paint leaves a record with slot counts like ν's falls as 2^(−n·D_K) (Sanov 1957; the Chernoff–Stein
  lemma). So D_K is the rate, in bits a write, at which a record tells the paint from an even one, and at D_K = 0 no
  record of any length does. Cited, not worked here.
- **The classical piece.** Entropy on a continuum is defined only against a reference measure: Jaynes's limiting
  density of discrete points, H = −∫ p ln(p/m), with m the measure a group of changes leaves unmoved (Jaynes 1963,
  1968). The stage is that m, and the K slots are the discrete points whose limit it is. The series already takes its
  stage from Jaynes's transformation groups (§2); this is the other half of the same paper, read as a calibration.
- **What it re-reads.** BIT run 1's shortfalls from log₂ K (3·10⁻⁵ to 2.6·10⁻⁴ bits on LIGO and KiDS) are D_K for those
  paints, sampling bias included. The paint tests the stage audit set aside (FWD, ISO, SMN, KDT, BKT) each measured a
  lean: how much a play says of itself against the stage, never the stage. OBP's lean of a law and its bits a pass are
  the same quantity cut pass by pass (idea 3).

## 2. Recalibrating is a Möbius map
A calibration is a pivot m and a thumb c; the share against it is w = (x − m)/c and the heat's form is c dx/((x − m)² +
c²). Let g(x) = (αx + β)/(γx + δ), real, αδ − βγ > 0: the two parts recombined, order kept. Then, exactly:
- **The pivot and thumb move as one point.** They go to m′ + ic′ = g(m + ic) (McCullagh 1992).
- **The heat is unchanged.** c dx/((x − m)² + c²) = c′ dx′/((x′ − m′)² + c′²), with x′ = g(x).
- **The share gains one composed relation.** w′ = w ⊕ τ with τ the same for every x: τ = c′γ/(m′γ − α), nothing when γ
  = 0 and the horizon when m′γ = α.
Checked in exact fractions on 209 maps with rational entries, 30 values of x each: no failure of any of the three. So
between two calibrations there are three numbers and no more: where the pivot stands, how long the thumb is, and how
far the slots are slid. Each is one of §2's three ways of composing: adding moves the pivot (parallax, R1595), scaling
changes the thumb (the zoom), relating slides the slots and leaves the map where it is (the turn). Every recalibration
is one of each, in one way (classical: the Iwasawa decomposition of PSL(2, ℝ), Iwasawa 1949).
`plans/cauchy-own-terms.md` set the three against each other as rival compositions and kept relating; here the other
two come back with work of their own.
- **What classical has.** That the Cauchy family is closed under Möbius maps and its parameter moves by the same map
  (Knight 1976; Letac 1977; McCullagh 1992, 1996): a fact about a family of laws. Read as calibrations, the family is
  every calibration of one map, and the group is the set of ways to change one for another.
- **Slots.** K slots land on K slots only when τ composed K times is home, one of the K ways `plans/far-end-twice.md`
  counts. Otherwise the second calibration's slots are the first's, slid.
- **Not worked.** A map that turns the order round (the exchange s ↔ 1/s is one) mirrors the slots; the mirror was not
  checked. Three or more parties, where the calibrations are a larger group, were not looked at.

## 3. A still paint and a moved one
The idea as first put was: a paint that has not moved leaves the same slot, so change registers only at an edge, and
that might be what a tick is tied to. The first half is right and the second is not.
- **With nothing handed over.** Pivot, thumb and K left as they are, a still paint leaves the same slot at every read,
  and a moved one registers when it crosses an edge. The least change that registers is one edge: about π/(2K) thumbs
  near home, a factor of about 1 + π/K in the share at the corner, more farther out.
- **With the handover.** A still paint leaves another bit at every pass: the next digit of its address. The bits are
  the binary digits of its heat fraction, and they do not end. Worked in exact fractions on the 294 shares p/q with q ≤
  12, p < 40, the corner left out: none came to home, the corner or the horizon in 11 passes, and every one's 11 bits
  were its heat fraction's first 11 binary digits. The reason is classical: a rational share other than 0 and 1 has an
  irrational heat fraction (Niven), so its digits never end or repeat; in pairs, (q + ip) raised to a power of 2 is
  never on an axis. The exact remainder costs: from 1/2 the denominators run to 2, 5, 10, 18, 37, 72, 148, 297 bits
  over eight passes, doubling.
- **So the cycle's writes do not need the paint to move.** A finite capacity laid on a continuous paint leaves a
  remainder at every pass, and the remainder is again a whole sweep. Under the Cauchy it stands on the same calibrated
  stage (§5, "Only the Cauchy"), so one calibration serves every pass and nothing is laid again. This is the nearest
  the four come to "how the Cauchy forces writes": not that anything is forced to keep a record, but that a capacity
  calibrated against this map is never done with a continuous paint, moved or still, and is never out of calibration.
- **The lean is paid early.** Pass n carries 1 − (D at 2ⁿ less D at 2ⁿ⁻¹) bits. Bayes–Laplace: 1, 0.97866, 0.99205,
  0.99777, 0.99943, 0.99986, 0.99996, 0.99999. The paint 2/(1 + s)³: 0.81128, 0.92067, 0.97092, 0.99042, 0.99703, then
  within 10⁻³. A paint's whole lean is a fixed number of bits, paid in the first passes; after them it reads as even.
  This is OBP's "the cycle carries every law to the Cauchy", counted in the capacity.
- **Moved or not.** Two readings of a still paint give the same digits. A paint that moved by 2⁻ⁿ of the heat between
  them gives digits that part at about the n-th. So that a paint moved can be shown; that it has not moved is never
  shown, only bounded, the bound halving at each pass.
- **The tick.** This ties the tick to nothing. A pass on a still paint writes as a pass on a moved one does, so a count
  of writes is not a count of changes in the paint. R1698's condition is not met here.
- **With a paint that moves, a third share** (classical: the chain rule for entropy; stated, not worked). For a steady
  stream of writes, log₂ K = h + I + D_K: h the new bits a write, I what the record already held of this write, D_K the
  lean. An even paint read afresh each time is all h. A still paint read with nothing handed over is all D_K. An even
  paint turning steadily, a clock, is all I: every write foretold. Ideas 1, 3 and 4 are one account of where a
  calibrated capacity goes.

## 4. The write's unit is the map's
- **The unit.** A write keeps one of K calibrated slots. Its unit, one of K, is fixed by the map before any paint, and
  is the same at every pass (idea 3) and in every calibration (idea 2).
- **Compounding.** On a still paint n passes are one write of 2ⁿ slots (HOV). Its last finite edge stands 2·2ⁿ/π thumbs
  out: 1, 2.41, 10.2 and 163.0 at n = 1, 2, 4, 8. A paint that moves between passes breaks the compounding: the passes
  then follow it, and the capacity goes to h, not to depth.
- **From K toward a counted N.** A slot N thumbs out is (π/2K)(1 + N²) thumbs wide, so to place a thing N thumbs out to
  within a thumb takes K = (π/2)(1 + N²): about 2 log₂ N + 0.65 bits, against N steps counted. This is R1659's step and
  reach (range ≈ 4/w²) and R1608's logarithm, reached from the unit. It adds where the unit comes from and nothing
  else; it is not a route to a total, since N here is a place in thumbs and no sum.

## 5. What is forced of K: the whole numbers
Tom, the same day: "I think all those are good, but I'm also thinking what this means for number theory, K may be
forced, as discrete things can't interface with continuous things, they must do something to throttle the continuous
flow, but it need not flow. this creates the interesting possibility for novel number theory ideas." A first working of
that. Two things are kept apart: which K a read has, which nothing here forces (R1661), and what kind of thing a K can
be, which the composition forces completely.
- **A throttle is a whole number.** A continuous map of the sweep to itself that respects the composition, f(s ⊕ t) =
  f(s) ⊕ f(t), is a relation composed with itself K times, [K], K whole (classical: the endomorphisms of the circle are
  the integers). Under adding f(s) = cs respects the composition for every real c, and under scaling s^c does: any
  factor, no count. So the composition that reaches its ends is the one that forces a count, by the two premises that
  give the heat and the pair and nothing more. Nothing has to flow for this: it is a statement about maps of the sweep,
  with no paint in it.
- **The whole numbers are the throttles, sum and product.** [K](s) ⊕ [L](s) = [K + L](s) and [K]([L](s)) = [KL](s), and
  [K](s ⊕ t) = [K](s) ⊕ [K](t). Checked in pairs, the horizon included, for K and L from −6 to 12: 33,744 cases, no
  failure. [0] sends everything home; [1] holds nothing back and leaves nothing; [−1] is the mirror; from 2 on a
  throttle leaves a K-way which. A write of KL slots is a pass at K and a pass at L in either order (the same slot, the
  digits differing), so a prime is a throttle that is no synthesis of smaller ones, and unique factoring says a write's
  passes are fixed up to order. This is R1649's "radices mix", with its reason.
- **The edges, and what laying them costs.** The K that [K] sends home are the slot edges, a copy of Z/K. Their
  rational members, among pairs to height 40: home alone for odd K; home and the horizon for K = 2, 6, 10; those and
  ±1, the corner, for K = 4, 8, 12 (Niven). In one facing the first edge is the DHV's tan(π/2K), an algebraic number of
  degree φ(K), Euler's count (Lehmer 1933; Niven 1956; found by its least polynomial for K = 2 to 13: 1,
  2, 2, 4, 2, 6, 4, 6, 4, 10, 4, 12), and every other edge is in its field by the composition. So φ(K) is what a
  calibration costs:

  | Cost φ(K) | 1 | 2 | 4 | 6 | 8 | 16 | 32 |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | K laid at that cost | 2 | 3, 4, 6 | 5, 8, 10, 12 | 7, 9, 14, 18 | 15, 16, 20, 24, 30 | 17, 32, 34, 40, 48, 60 | to 120 |

Only K = 2 is laid in fractions. One square root lays 3, 4 or 6 slots: √2 lays four, √3 six. Square roots alone, which
  is what the handover's halving uses, lay K exactly when φ(K) is a power of 2 (Gauss 1801; Wantzel 1837): not 7, 9,
  11, 13 or 14. The most slots for a cost of 1, 2, 4, 8, 16, 32, 64 are 2, 6, 12, 30, 60, 120, 240. Bits a unit of
  cost, log₂ K/φ(K): 1 at K = 2 and 4, 1.29 at K = 6, the most of any K, 0.90 at 12, 0.61 at 30.
- **It need not flow: a still fraction.** No whole K finishes a fraction. A rational share other than home and the
  corner lies on no edge of any K at any pass (Niven), so its address is endless at every K. What a count names exactly
  (fractions, where Euclid's fold ends, EUC) and what a capacity lays exactly (the edges, where the handover ends) meet
  only at home, the corner and the horizon. The address of 1/2: its first 18 bits by exact squaring of 2 + i,
  010010111001000000, agree with its heat fraction's digits; taken to 100,000 digits by the DHV's route, 49,957 are
  ones, the longest run is 15 (log₂ of the length is 16.6), and its lean as a record is 1·10⁻⁶, 2·10⁻⁵, 3.2·10⁻⁴ and
  0.0134 bits at K = 2, 4, 16, 256, each below an even paint's own sampling bias, (K − 1)/(2n ln 2). So as far as
  looked a still fraction is not told from an even paint. Whether it is even without end is open and classical: the
  normality of an arctangent's digits.
- **Stalls are bounded** (cited, not worked). The remainder of a fraction after n passes cannot come nearer an edge
  than about 2^(−Cn), C depending on the fraction: 2ⁿ times its angle less a multiple of π is a linear form in two
  logarithms of algebraic numbers (Baker 1966). So a run of equal bits beginning at pass n is at most about Cn long.
  The six zeros that end the 18 bits above are a small one.
- **Where a new idea might lie.** All of the above is classical number theory said in the series' terms: the integers
  as the circle's endomorphisms, cyclotomy in the tangent, Niven, Gauss and Wantzel, Baker. What the reading adds is a
  set of questions with the roles filled in: φ(K) as a cost, with a best buy at K = 6; primes as throttles that are no
  synthesis; a fraction's digits as a paint with a lean. Three that seem worth a second working, none searched for: (a)
  the lean of a fraction's record as a function of its height and of K, which is where normality would show first if it
  failed; (b) the cost of a calibration when K is laid by a synthesis of passes and not at once (a pass at 2 and a pass
  at 3 against K = 6 laid whole), where the costs may add or multiply; (c) which K lay their edges inside a field
  already paid for, the series' form of asking which regular polygons share a ruler. No result is claimed.

## 6. More classical results in the same reading
Tom, 20 Dec 2026, of §5: "that is wonderful. I suspect that is not the only classical result that can be framed through
or framing." Five more, each worked once. Each is a known theorem; the reading gives its parts the roles the series
already has (a share, a pass, a throttle, an edge, the total), and none is a result of the series. The second answers
§5's question (b).
- **A. Fractions factor one way under relating** (Fermat's two squares; Gauss 1832, the whole numbers of a + ib; Tan
  1996, the rational points of the circle as a group). Hold a share as the pair (q, p). Composing is multiplying q +
  ip, so factoring q + ip factors the share. Every rational share is, in one way only, one of four exact points (home,
  the corner, the horizon, the corner mirrored: the rational members of every K's edges, §5) composed with whole
  multiples of **prime shares**, one for each prime that is a sum of two squares: 1/2 for 5, 2/3 for 13, 1/4 for 17,
  2/5 for 29, 1/6 for 37, 4/5 for 41, 2/7 for 53, 5/6 for 61. A prime that is no sum of two squares (3, 7, 11) gives
  none. Checked on the 1,960 shares to height 40: each factored, 154 prime shares used, nothing left over but one of
  the four, no two shares with one factoring. Examples: 1/3 is the corner less 1/2; 1/5 the corner less 2/3; 1/7 the
  mirrored corner and twice 1/2; 1/18 the horizon less twice 1/2 less 2/3. Machin's identity is one prime share
  cancelling: four of 1/5 are four of 2/3 taken away, 120/119, and 1/239 is the mirrored corner less four of 2/3 (239²
  + 1 = 2·13⁴), so the two differ by the corner (Størmer 1897 found all such). The reading: the fractions, what counts
  can name, are a free composition on the primes that are sums of two squares, and what is not free in them is exactly
  the four points where count and capacity meet. No fraction off those four comes home under any K, which is §5's
  endless address, now with its reason in the factoring.
- **B. Euler's product for φ is the price list of passes.** φ(K) = Π p^(a−1)(p − 1) over the primes of K. As a cost
  (§5): the first pass at a prime p costs p − 1; each later pass at the same p costs p, a root of degree p (CBU run 6's
  root, priced); passes at different primes multiply, their edges composing one with another (the Chinese remainder
  theorem: every edge of KL slots is one of K's composed with one of L's, in one way, when K and L share no factor). At
  p = 2 the first pass is free, the corner being a fraction, and each later pass is one square root: the handover.
  Found by least polynomial for K = 2, 4, 8, 16 (1, 2, 4, 8), 3, 9, 27 (2, 6, 18), 5, 25 (4, 20), and 6, 10, 12, 15,
  18, 20, 30 (2, 4, 4, 8, 6, 8, 8). So a synthesis costs the product of its passes' costs, not the sum, and K = 6 at
  cost 2 is a free pass at 2 with one pass at 3.
- **C. Fermat's little theorem is how soon an edge comes back** (Fermat; Euler). The K-fold sends the edges of M slots
  among themselves when K and M share no factor, as multiplying by K among the remainders of M. An edge returns after
  as many passes as K's order there, which divides φ(M), and M − 1 when M is prime. At K = 2, to 40 digits and not
  before: M = 3, 5, 7, 9, 11, 13, 15, 17, 31, 127 return in 2, 4, 3, 6, 10, 12, 4, 8, 5, 7 passes; the same at K = 3.
  So the shares with repeating addresses are the edges of odd M, M = 2ⁿ − 1 returning in n. Whether the handover visits
  every edge of a prime M before returning is whether 2 is a primitive root, and for what share of primes that happens
  is Artin's conjecture, open (proved on the generalized Riemann hypothesis, Hooley 1967): of the 9,591 odd primes
  below 100,000 it happens for 3,603, a share 0.3757 against Artin's constant 0.3740.
- **D. Archimedes' polygons are the calibration** (Archimedes, *Measurement of a Circle*; Viète 1593). The first edge
  of K slots is e_K, and K·e_K is a quarter of the perimeter of the regular 2K-sided polygon drawn round the unit
  circle: at K = 48, his 96 sides, twice K·e_K is 3.14271, under his 22/7. The handover run backwards, e ↦ (√(1 + e²) −
  1)/e, one square root a pass, takes K to 2K. K·e_K less the total is 0.43, 1.3·10⁻³, 1.2·10⁻⁶, 1.2·10⁻¹², 1.1·10⁻¹⁸
  at K = 2, 2⁵, 2¹⁰, 2²⁰, 2³⁰, falling by 4.000003 a pass at the tenth. So R1639's "the total is a completion" has its
  oldest case here: the total is what K times the first slot closes on, and no K reaches it.
- **E. The total knows the primes** (Leibniz; Euler; Dirichlet 1839). Half the total, π/4, is the product over the odd
  primes of p/(p − 1) for each prime that gives a prime share (a sum of two squares) and p/(p + 1) for each that gives
  none: (3/4)(5/4)(7/8)(11/12)(13/12)… Multiplied out to 2,000,000 it stands at 0.785440 against 0.785398; it closes
  slowly. By Dirichlet's class number formula, that the product's value is π/4 is the same fact as A's factoring being
  of one kind (class number 1). So the one number a read lacks, the total, is fixed by the arithmetic of the fractions,
  the shares a count can name. Cited; only the product's value was worked.
- **What the five share.** In each, a theorem about whole numbers is a statement about shares composed: the primes that
  are sums of two squares are the prime shares; Euler's φ is a cost; an order is a return time; polygons are
  calibrations; the total is a product over the prime shares' primes. The dictionary is not new mathematics (it is the
  arithmetic of a + ib and of the circle's divisions), and whether it is set out anywhere as a dictionary of reads and
  writes was not searched for. Others that looked as if they would go the same way are worked in §7: quadratic
  reciprocity, the sum of four squares and three parties, Farey fractions, the count of fractions to a given height
  against the total (Gauss's circle problem), and Gauss's lemniscate.

## 7. A second batch
Tom, 20 Dec 2026, to "Shall I work the next batch of classical results the same way?": "yes." The five §6 named, each
worked once. Again each is a known theorem, the reading gives its parts roles, and none is a result of the series. One
check was first written wrong and is recorded (H).
- **F. Quadratic reciprocity is two throttles on each other's edges** (Gauss 1801; Eisenstein 1845, whose proof this
  is, in tangents where he has sines; he remarks that tangents spare a constant). For an odd q the shares the q-fold
  sends home are home and ±f_k, f_k = tan(kπ/q), k up to (q − 1)/2: call them q's edges. First, the q-fold is the share
  composed with every edge and multiplied out: [q](s) = s · Π (f_k ⊕ s)(f_k ⊖ s) (seven q, four s each, worst miss
  7·10⁻⁴⁷). Second, q's positive edges multiply to √q (odd q to 61, to 48 digits), and all its edges but home to ±q,
  the q-fold's stretch at home (exact for odd q to 39): the square root a calibration at q pays is the product of its
  own edges. Third, for a prime p with positive edges e_j, the q-fold sends each e_j to an edge of p or to its mirror,
  and the mirrored ones are even or odd in number as q is or is not a square among p's remainders (Gauss's lemma): the
  symbol (q/p) is Π [q](e_j)/e_j. Put the first into the third: (q/p) is the product, over every pair of a positive
  edge e of p and a positive edge f of q, of (f ⊕ e)(f ⊖ e), and (p/q) is the same with e and f changed about. Relating
  keeps its value when the two are changed about and taking back changes its sign, so the two symbols differ by one
  sign a pair, (p − 1)(q − 1)/4 pairs. Checked against the symbol for the 240 ordered pairs of odd primes below 60,
  both forms, no failure. The reading: whether one prime is a square to another is asked by letting each prime's
  throttle act on the other's edges, and reciprocity is that relating is symmetric and taking back is not.
- **G. In three parties a direction and a turn part** (Euler 1748, the four-square identity; Lagrange 1770; Legendre
  1798; Jacobi; Rodrigues 1840). With two parties a share held as a pair (q, p) is a direction and a turn at once:
  composing is multiplying pairs (§6 A), and q² + p² is its size. With three parties the two are different things. A
  direction of whole parts is a triple, and a whole number n is the size a² + b² + c² of one unless n is 4^a(8b + 7)
  (Legendre; so, exactly, for n to 1000). A turn is a quadruple, composed by Euler's identity, under which sizes
  multiply (exact on 2,000 pairs; each quadruple gives a turn of the three parts whose entries are fractions, each row
  of size 1 and square to the others, exactly), and every whole number is the size of one (Lagrange; so for n to 1000;
  a prime p of 8(p + 1), Jacobi 1828, so for the odd primes below 200). Turns do not commute (1,999 of the 2,000
  pairs), which the Tangent Bridge §15.2 has for space. The reading: the arithmetic of shares in A and E is special to
  two parties, where a direction and a turn are one pair; with three, 7 is the size of no direction and of 64 turns.
  What of §5 carries over to three parties (which throttles, what cost) was not worked.
- **H. Farey neighbours are a unit share apart, and a count's calibration is short by 0.42 bits** (Farey 1816; Hall
  1970; Kargaev and Zhigljavsky 1997). Take one fraction back from another: p′/q′ ⊖ p/q = (p′q − pq′)/(qq′ + pp′), the
  two pairs' cross product over their dot product (exact on all 1,081 pairs to height 12). Neighbours among the
  fractions to height N have cross product 1, so they are a unit share apart, 1/(qq′ + pp′), and that share's heat is
  the slot between them (exact on the 12,232 neighbours at N = 200). The converse was first written as true and is
  false: 56 pairs to height 12 are a unit share apart and are no neighbours, their two products sharing a factor (1/12
  and 1/7 give 5/85). So the fractions to height N lay the near field in slots, about 3N²/π² of them (778,232 at N =
  1600 against 778,147): a calibration made by counting, with no root and not from the map. Its slots are not equal in
  heat. By §1's split, with the stage in the paint's place, it holds log₂ of its slots less a lean, and the lean tends
  to a constant, in bits (ln(3/π²) + 12ζ(3)/π²)/ln 2 + (4G/π − ln π)/ln 2 = 0.39051 + 0.03104 = 0.42154 (found 0.4051,
  0.4174, 0.4205, 0.4210 at N = 100, 400, 1600, 3200). The first part is the count's own: neighbours' two denominators
  over N fall evenly over a triangle (Kargaev and Zhigljavsky 1997; Hall 1970 has the law of the gaps), and the
  integral is ∫ ln x ln(1 − x)/x dx = ζ(3) (to 12 digits); under the even law the fractions fall short by it alone
  (0.3900 at N = 3200). The second is the stage against even steps in the slope over the near field, and it is the
  chord's 0.0310378 the paper has from EUC: the chord is the slope taken from the corner, 2h − 1 = 1 ⊖ s, so even steps
  on the chord and even steps in the near field's slope are one lean. The reading: counting calibrates too, and pays a
  fixed 0.42 bits for it at every height, where equal heat pays roots (§5) and loses nothing. The constant follows in
  one line from that even spread; it was searched for and not found stated (§8). Ford's circles and Euclid's fold (EUC)
  were not worked.
- **I. The total can be counted, slowly** (Gauss; Hardy 1915, 1916; Huxley 2003). The pairs of whole parts (q ≥ 1, p ≥
  0) with q² + p² ≤ R² are exactly a quarter of the whole-number points in the circle of radius R, the centre left out,
  and over R² they close on π/4, half the total: 0.79, 0.7854, 0.785387, 0.78539763, 0.78539814 at R = 10, 10², 10³,
  10⁴, 10⁵. The shares named once (no common factor) over R² close on 3/(2π), which is π/4 over ζ(2): 0.477461 at R =
  3000 against 0.477465. So the total has three routes: declared (R1639), laid (§6 D: K slots by square roots, short by
  about 1/K²) and counted (pairs to a height, no root). How fast the count closes is Gauss's circle problem, open: the
  miss in the count grows as a power of R that is at least 1/2 (Hardy: the miss is not within a constant times
  R^(1/2)), at most 131/208 with a power of log R (Huxley; later improvements are claimed and were not checked) and
  conjectured 1/2; single values at R = 10³, 10⁴, 10⁵ give 0.35, 0.43, 0.49 and settle nothing. In items used, laying K
  slots misses by about K⁻² and counting M pairs by about M^(−3/4) if the conjecture holds. And E's product is this
  count's leading term: the average number of ways a whole number is a sum of two squares.
- **J. The lemniscate reaches its end and has no fractions** (Fagnano 1718; Euler; Gauss; Abel 1827; Fermat). Take the
  weight dr/√(1 − r⁴) on r from 0 to 1. Its total is proper, 1.311029, both ends reached. It composes: r ⊕ t = (r√(1 −
  t⁴) + t√(1 − r⁴))/(1 + r²t²) (Euler; to 10⁻⁵¹ against the lemniscate's sine). Its far end taken twice is home (to
  10⁻³¹), so it leaves the same pair relating does, and whole numbers throttle it. That agrees with
  `plans/far-end-twice.md`, whose "a line or a circle" it is: a circle in its own arc. What it lacks is a law that is a
  ratio of its parts. Its corner, the edge of two equal slots, is √(√2 − 1), a root of degree 4 (of x⁴ + 2x² − 1) where
  relating's is the fraction 1 (put right 27 December 2026: that is a height, and as a height relating's is 1/√2; as a ratio
  both are 1, `plans/section-2-cold.md`); an edge of its three slots has degree 8 (of x⁸ + 6x⁴ − 3) where relating's has 2;
  neither polynomial factors. And no fraction between its ends stays a fraction when composed with itself: that needs
  q⁴ − p⁴ a square, which happens only at the ends (none for q to 2000; Fermat's descent, in general). So it has no
  addresses in fractions, no prime shares, no free K = 2. The roles of A are changed about: on the circle the a + ib
  are the shares and the whole numbers the throttles; on the lemniscate the a + ib are the throttles (Gauss; Abel) and
  there are no shares for a count to name. Abel's theorem, that the lemniscate divides by square roots for the same
  numbers of parts as the circle, is cited and was not worked. The reading: of what §2 and §5 found, the pair and the
  whole-number throttle belong to any composition that reaches its end; the fractions belong to a composition whose law
  is a ratio of polynomials. Such a law is (s + t + αst)/(1 + βst) (Coleman and McGuinness 1991, read; §8), a
  recombination of the two parts; it is associative, and it is adding, scaling or relating as α² + 4β is zero, above
  zero or below it, the sign that says whether some share is left where it was by every composing (checked exactly).
  Relating alone reaches its ends. The other one-parameter laws that are algebraic are the cubic curves', of which the
  lemniscate is one (classical; cited, not worked). So R1686's two premises do separate work: reaching the ends leaves
  the pair, and recombining the parts linearly keeps the fractions.
- **What the second five share.** Each sets a limit on the first five. Reciprocity ties two calibrations together,
  where B priced one. Three parties show that the arithmetic of shares is the plane's. Farey's slots put a price in
  bits on calibrating by count. The circle problem prices the total by count. The lemniscate says which findings are
  the Cauchy's own. All ten are classical; none commits to a number the classical account lacks (R1698).

## 8. The references, looked up

Tom, 20 Dec 2026: "do both" (to working the pair in three parties, or looking up the references first). The references
this note and the paper's §2, §3 and §5 gave from memory were looked up on the web, and three readings were searched
for. What was opened and what was not is said.
- **Stand as written.** Abel 1827–1828; Coleman and McGuinness 1991 (read); Cover and Thomas 2006; Dirichlet 1839 (the
  memoir goes on in volume 21, 1840); Gauss 1801; Hooley 1967; Iwasawa 1949; Lagrange (the volume for 1770, printed
  1772); Lehmer 1933 (for the cosine; his statement for the sine is reported to fail at 12 parts and is not used);
  Sanov 1957; Tan 1996; Wantzel 1837 (it stood twice in the paper's list, once now).
- **Corrected.** Eisenstein 1845: the title is in the plural, and the proof is written in sines, with one remark that
  tangents spare a constant; F's tangents are this note's. Gauss 1832: pages 89–148 (one source dates the volume 1831).
  Størmer 1897: pages 1–95. Legendre: an VI, 1797–98. Jaynes 1963 calls m(x) the measure; "the limiting density of
  discrete points" is the later name (with Jaynes 1968). Hall 1970 has the law of the gaps; that neighbours' heights
  fall evenly over the triangle is credited to Kargaev and Zhigljavsky 1997 (by Anderson, Boca, Cobeli and Zaharescu).
  Huxley 2003: the bound carries a power of log R, and later improvements are claimed (not checked). Hardy 1915, 1916:
  the miss is not within a constant times R^(1/2).
- **Jacobi.** The ways a number is four squares are 8 times the sum of its divisors not divisible by 4 (Jacobi 1828,
  1834), so 8(p + 1) at an odd prime, as G has it.
- **The ratio law** (J). Coleman and McGuinness's corollary, read: over a field of characteristic zero the laws that
  are ratios of polynomials are (x + y + cxy)/(1 − dxy); such a law is like adding when c² − 4d = 0, and otherwise like
  x + y + xy once √(c² − 4d) is joined. With α = c and β = −d that is this note's α² + 4β. Relating is c = 0, d = 1:
  like scaling only once √−1 is joined, which is why among shares it is a kind of its own.
- **Searched for and not found stated.** (1) H's 0.39051 bits. The nearest: a leading term for almost every point, 2
  log N (Berthé, Cesaratto, Rotondo and Safe 2022); sums of (qq′)^(−m) for whole m ≥ 2 (Hall 1970; Kanemitsu and others
  1982, 2000); Rényi entropies of the Farey tree, not the sequence (Moshchevitin and Zhigljavsky 2004). It follows in
  one line from the even spread, so it is a consequence and no result. (2) The derivation of the weight from the two
  premises. Found: the weight as the circle's even measure carried through the tangent chart, begun from an angle (in
  search summaries, the papers not read), beside Knight 1976, Letac 1977, McCullagh 1996 and Chin, Jung and Markowsky
  2019. Not found: linear recombination giving three kinds, reaching both ends choosing the third, and 1/(1 + s²) as
  its unchanged weight with no angle and no total. (3) The lemniscate set beside the Cauchy's weight or the pair.
  Expositions set the circle and the lemniscate side by side, and Eisenstein 1845 does for reciprocity; none in this
  setting.
- **Not opened.** Hall 1970, Hardy 1915 and 1916, Gauss's 1832 volume and Legendre's pages; what is said of them is
  from papers that cite them. A search that finds nothing shows only that it was not found.

## How it stands
- **What is exact.** The split log₂ K = H_K + D_K; the three statements of idea 2; the digits of a still paint.
- **What is classical.** All of it: relative entropy and its monotone rise, Sanov and Stein, Jaynes's reference
  measure, McCullagh's parameter, Iwasawa, Niven, the doubling map. The series' part is holding the map as a
  calibration, which gives each fact a role: the lean, the recalibration, the address, the unit. Whether that reading
  is stated elsewhere was not searched for (R1619).
- **What it does not give.** A number the classical account lacks; a tick; a K for any thing; a record shown kept.
- **Where to go next.** (a) Idea 1 on the paint tests already run: each one's lean in bits, from numbers already
  recorded, with no new data. (b) Idea 2's mirror and the K-fold slide, in fractions. (c) Idea 3's third share worked
  on one exact moving paint, a turn by a fixed rational slope a pass, where h, I and D_K can all be had in closed form.
  (d) Whether the lean D(ν‖μ) of a play has a meaning in the play's own terms, the one place a number might come that
  the classical account does not already name; none is claimed.
