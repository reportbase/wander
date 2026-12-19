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
