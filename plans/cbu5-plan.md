# CBU run 5: bytes on the Cauchy, and the arithmetic it leaves unchanged

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "lets look at cauchy
math.   can we build bytes with cauchy?", then "that is remakrable.   think about what you just proved.", "the fact
that you can do math with cauchy is new to me.     and if true, does seem to prove our cauchy to bit connection.", and
"yes" to recording R1649 and planning this run). Runs 1 to 4 are in `plans/cbu-plan.md` to `plans/cbu4-plan.md`, and
their kills stay as recorded there. Nothing above the "Runs" line is edited after a run.*

## The question

R1649 says the bit, the number system and the Cauchy are one structure:
- **the arithmetic holds under every law:** reading a byte by eight cycles, adding by tangent addition and multiplying
  by a whole number k are exact operations on the slope, whatever spread it came from;
- **the Cauchy is the one law that arithmetic leaves unchanged,** and so the one law under which the bits are fair and
  independent and a byte carries its full 8 bits.

The scratch check that led to it (14 December, a million samples, nothing predicted first and nothing committed) is
known beforehand and counts for nothing here. This run checks the exact statements first, then the byte on data:
- Are the arithmetic's identities exact, symbolically and on exact rationals, under no law at all?
- Does adding a fixed slope, or doubling, keep the half-Cauchy exactly, and move every rival?
- What is each rival's exact byte capacity?
- Do LIGO and KiDS carry a full byte at K = 256, and how is any deficit split?
- Do mixed radices (2 and 3) read the data exactly?

## Known beforehand

- **Runs 1 to 4** (the plans' Runs; runs §17–20): the bit cycle s ↦ 2s/((1 − s)(1 + s)) below the corner,
  ½(s − 1/s) at or above it, is w ↦ ±w² in w = (1 + is)/(1 − is); the triple-angle map is w ↦ ±w³; the corner's
  turn is w ↦ iw and carries Bayes–Laplace onto Pareto exactly; under each rival the bits are fair one by one and lean on
  each other, the lean halving a depth (run 4, R2); on the data the next read does not lean on the last write.
- **The scratch check (14 Dec, `bytes.py` in the session's scratch, not committed):** the 8-cycle byte matched the
  float64 arctangent's slot on 10⁶ half-Cauchy samples; χ² 215 on 255 df; 7.99984 bits; Bayes–Laplace through the same
  reader 7.968 bits; tangent addition with the wrap −1/t matched ⌊256(φa + φb mod 1)⌋ on 5·10⁵ pairs. Here
  φ = (2/π)arctan s, the share, is the writer's referee, named.
- **Classical pieces, named:** tangent addition is angle addition (the group law of the circle, through the Cayley map);
  the even measure on the circle is its Haar measure, unique up to scale (Haar, Weil); the Cayley map carries it to the
  Cauchy; w ↦ wᵏ keeps Haar measure (the circle's endomorphisms preserve it); a number's digits in base k are the
  orbit of x ↦ kx mod 1 (Rényi 1957, symbolic dynamics). The assembly, the byte as read–write cycles each reading the
  last write and lossless only on the Cauchy, was not found stated; searched only in what the series cites.
- **The rivals' capacity by symmetry:** the corner's turn adds ½ to the share mod 1, which moves every slot of K = 256 by
  128, a permutation; so Bayes–Laplace and Pareto have equal byte entropy exactly.
- **Draw's labs (R342):** nothing on tangent addition as arithmetic, bytes or mixed radices; searched "byte", "radix",
  "tangent addition" in `reportbase/draw/labs/*.js`.

## Part A: the arithmetic, under no law

On s ≥ 0, a ⊕ b = (a + b)/(1 − ab), replaced by −1/((a + b)/(1 − ab)) when ab > 1 or the quotient is negative (the
wrap within the facing); k ⊗ s by the multiple-angle maps (k = 2, 3), each branch named.
- **A1 (symbolic).** w(a ⊕ b) = ±w(a)w(b), the sign − exactly on the wrap; w of the bit and triple maps ±w², ±w³
  (SymPy).
- **A2 (exact rationals).** For 10⁴ pairs of random rationals (numerators and denominators up to 10⁶, seed 20261214),
  computed in `fractions.Fraction`: the 8-cycle byte of a ⊕ b equals ⌊256·((φa + φb) mod 1)⌋, and the byte of 2 ⊗ a
  and 3 ⊗ a equals ⌊256·(kφa mod 1)⌋, with φ from mpmath at 60 digits on the exact rational. Any case within 10⁻⁴⁰ of
  an edge is reported (predicted none).
- **A3 (no law).** A2 repeated with the pairs drawn from Bayes–Laplace, Pareto and Jeffreys: the same exact agreement.
  The arithmetic does not ask what law the slopes came from.

## Part I: the law the arithmetic leaves unchanged

- **I1.** The half-Cauchy 2/(π(1 + s²)) is carried to itself by s ↦ s ⊕ c for every c ≥ 0 (symbolic, both branches
  added), and by the bit and triple maps (runs 1 and 4, again).
- **I2.** Each rival is moved: the total variation distance between f and its push by s ↦ s ⊕ c, at c = tan(π/8),
  tan(π/4) = 1 and tan(3π/8), is above 10⁻² for Bayes–Laplace, Pareto and Jeffreys (mpmath, 30 digits). At c = 1 it
  carries Bayes–Laplace onto Pareto exactly (the corner's turn, to 10⁻²⁰).
- I does not prove uniqueness over all densities; that is Haar's theorem, quoted, with the Cauchy its image.

## Part C: a rival's exact byte capacity

H(b₁…b₈) under each rival, from its distribution function at the edges tan(jπ/512) (mpmath, 50 digits):
- **C1.** Bayes–Laplace 7.968 ± 0.002 bits (the scratch check's sample value); Pareto equal to it to 10⁻⁴⁰.
- **C2.** Jeffreys below Bayes–Laplace, between 7.0 and 7.9 bits. Scored.
- **C3.** The chain rule: each rival's deficit = unfairness + total correlation, the unfairness 0 to 10⁻⁴⁰ (fair bits
  one by one under the exchange), so the whole deficit is the bits leaning on each other.

## Part D: a byte on data

BIT run 1's slopes (LIGO 2,080,768; KiDS 597,661), read by the 8-cycle reader with the tie named:
- **D1.** Every byte equals the 50-digit reference ⌊256·φ(s)⌋, apart from slopes within 10⁻¹⁴ (relative) of an edge,
  each reported. KiDS's 553 slopes at 1.0 go to slot 128 (φ = ½ exactly). 0 transcendental calls, 0 square roots.
- **D2.** The deficit 8 − H at K = 256: LIGO at most 1.5·10⁻⁴ bits, KiDS at most 7·10⁻⁴ (the sampling bias
  (K − 1)/(2N ln 2) is 8.8·10⁻⁵ and 3.1·10⁻⁴; BIT's K = 64 deficits 3.1·10⁻⁵ and 2.6·10⁻⁴). Scored.
- **D3.** The split: total correlation larger than unfairness on both data sets, as at K = 64 (run 4, J4). Scored.

## Part M: mixed radices

The binary step (×2) and the ternary step (×3) composed, the index in mixed radix, K = 6 (2·3), 12 (2·2·3),
24 (2·2·2·3), 72 (2·2·2·3·3), the binary steps first:
- **M1.** On LIGO and KiDS every index equals ⌊K·φ(s)⌋ at 50 digits, apart from reported near-edge slopes. 0 calls,
  0 roots.
- **M2.** Order does not matter: the ternary step first gives the same ⌊Kφ⌋ (the digits differ, the slot not).
- **M3.** Deficits within BIT's band for K of that size (at most 4·10⁻⁴ on KiDS, 10⁻⁴ on LIGO, plus the sampling
  bias at that K). Scored.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KC5A** | A1 fails, or any A2 or A3 case off the reference other than a reported near-edge one | the arithmetic on slopes is not exact as stated; R1649's first half falls |
| **KC5I** | I1 fails, or any I2 rival moved by less than 10⁻² | the Cauchy is not the arithmetic's invariant law as stated; R1649's second half falls |
| **KC5D** | any D1 or M1 index off the reference other than a reported near-edge slope, or any call or root | the byte reader is wrong on data |

C, D2, D3, M2 and M3 are scored and reported. A failure among them kills its own prediction, not the plan.

## What it would and would not show

If KC5A and KC5I hold:
- the arithmetic of slopes (read, add, scale) is exact under every law, and the Cauchy is the one law of those tested
  that it leaves unchanged; with Haar's theorem, the one law of all.
- the Cauchy–bit connection as a theorem in its scope: bits read as cycles on slopes are fair and independent exactly
  when the slopes are Cauchy, the same fact as the arithmetic leaving the law unchanged.

If KC5D holds, with D2:
- measured slopes carry a byte read by eight rational cycles, the shortfall within sampling.

It would not show:
- that the weight is derived: it is restated, the law that adding and doubling leave unchanged (Jaynes's turns, R243,
  said in arithmetic), and whether the world's slopes have it stays the data's (FWD, BIT);
- anything new as mathematics: the circle group through the Cayley map, Haar measure, digit expansions;
- anything about nature (TCK).

Left for a later run: words of several independent pairs (a play on the plane, the 2D Cauchy, R1564), and how many
bytes a float64 slope carries under the arithmetic (run 3's 38 to 41 bits for the reader).

## Runs

### Run 1 (14 December 2026; Tom: "run cbu5"; `python3 runs/cbu5/cbu5.py`, output `runs/cbu5/run1.txt`): KC5A and KC5D not killed; KC5I killed in the script's letter, by I1's wrap branch, which SymPy left unsimplified and which holds

- **A1: held.** Symbolically: w(a ⊕ b) = w(a)w(b) without the wrap, w(−1/t) = −w(t), the bit maps ±w², the triple
  maps ±w³.
- **A2: held.** 10,000 pairs of random rationals, three checks each (the byte of a ⊕ b, of 2 ⊗ a, of 3 ⊗ a), exact in
  `Fraction` against the 60-digit share: 0 off, 0 within 10⁻⁴⁰ of an edge.
- **A3: held.** The same with the pairs drawn from Bayes–Laplace, Pareto and Jeffreys: 0 off each (1, 0 and 4 cases
  within 10⁻⁴⁰ of an edge, reported and set aside as the plan said). The arithmetic does not ask the law.
- **KC5A: not killed.**
- **I1: killed in the script's letter.** The branch y ≥ c came back True; the wrap branch y < c came back False.
  - A diagnostic after the verdict (`runs/cbu5/diag1.py`, `diag1.txt`, changing nothing): SymPy left
    2(q − |q|)·|1/q|/(π(1 + y²)) with q = c² − 2cy + y², which is (c − y)², so q − |q| = 0; it had expanded the square
    and lost its sign. With ds/dy written as its factored form (1 + c²)/(c − y)², positive, the difference simplifies
    to 0, and at 50 digits on 20 points with y < c the push is the half-Cauchy to 1.3·10⁻⁵¹. By hand:
    1 + s² = (1 + c²)(1 + y²)/(c − y)², and the factor (1 + c²)/(c − y)² cancels.
  - The identity holds; the script's form did not show it. Recorded as killed, as run 3's F3 was.
- **I2: held.** Total variation between each rival and its push by s ↦ s ⊕ c, at c = tan(π/8), 1, tan(3π/8):
  Bayes–Laplace and Pareto 0.1329, 0.1716, 0.1329; Jeffreys 0.4067, 0.4562, 0.4067; the Cauchy 5·10⁻³⁸ to 7·10⁻³⁸ (the
  30-digit floor, both branches integrated). At c = 1 Bayes–Laplace is carried onto Pareto to 10⁻³¹.
- **KC5I: killed (I1's letter).** I2, its numerical half, and the diagnostic both show what I1 was to show.
- **C1: held.** Bayes–Laplace 7.967716899 bits; Pareto equal to 10⁻⁵⁰.
- **C2: held.** Jeffreys 7.50163922 bits.
- **C3: held.** Every rival's unfairness 0 (to 10⁻⁵¹): the whole deficit is the bits leaning on each other
  (0.0323 bits for Bayes–Laplace and Pareto, 0.498 for Jeffreys).
- **D1: held.** Every byte of LIGO's 2,080,768 slopes and KiDS's 597,661 equals the 50-digit reference; no slope within
  10⁻¹⁴ of a K = 256 edge; KiDS's 553 slopes at 1.0 in slot 128. 0 transcendental calls, 0 square roots.
- **D2: held.** Deficits at K = 256: LIGO 1.02·10⁻⁴ (limit 1.5·10⁻⁴, sampling bias 8.8·10⁻⁵), KiDS 6.74·10⁻⁴
  (limit 7·10⁻⁴, bias 3.1·10⁻⁴). KiDS's is near its limit.
- **D3: held.** Total correlation the larger part: LIGO 9.7·10⁻⁵ against unfairness 4.9·10⁻⁶; KiDS 6.6·10⁻⁴ against
  1.2·10⁻⁵.
- **M1, M2, M3: held.** At K = 6, 12, 24, 72 every index on both data sets equals the reference, in either order of
  the radices, with no call or root; deficits 1.2·10⁻⁵ to 2.7·10⁻⁴, all within band.
- **KC5D: not killed.**

What it shows, with I1 read through its diagnostic: the arithmetic of slopes (read, add, scale) is exact under every
law tested, and exactly, with no law; the half-Cauchy is carried to itself by adding any fixed slope (shown numerically
and by the diagnostic and by hand, not by the script's symbolic step), and every rival is moved, by 0.13 to 0.46 in
total variation; under every rival the bits are fair one by one and the whole byte deficit is their leaning; measured
slopes carry a byte by eight rational cycles, every index exact, short of 8 bits by about the sampling bias on LIGO and
twice it on KiDS.
