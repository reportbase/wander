# TRC: two scales in one word, the dial on a totally real cubic field

*Plan, predictions and kills written 17 December 2026, before the run's script and before any prime's word was
computed (Claude; Tom: "plan and run the totally real cubic dial", then "both", to running the obstacle and the dial's
cost). The code was checked free first (no `plans/trc-plan.md`, no `runs/trc/`, no TRC in SPN). The ring's arithmetic
and the integer tests were checked beforehand on random elements of the ring (not primes): 3,000 products, Galois
images and norms against float64, the size test against float64 (all agreed), and the dial's 8 digits on 300 random
elements against a 60-digit route through the logarithm (all agreed; 74 tests an element, 2.0 ms). The bands were
simulated from the design alone (the count of split primes, no generator, no word; `runs/trc/bands.py`, `bands.txt`,
R1668). Nothing above the "Runs" line is edited after a run.*

## The question

The dial read the turn alone (Z[i], Z[ω], Z[√−5]), the scale alone (Z[√2]) and one of each (Z[∛2]). A totally real
cubic field has three real places and two independent units, so a prime ideal's place is two scales at once, a point
on a two-dimensional torus with no angle. Before planning, Claude told Tom that the dial's integer tests could not
read it: a test compares products of the embeddings' sizes, which draws only lines of rational slope in the logarithm
plane, while the units' logarithms point in directions no such line follows, so (it was said) no cell drawn from
those lines could tile the torus. Tom asked for both: the obstacle tested, and the dial run with whatever it costs.

## Worked out before the run

- **The ring.** θ = 2cos(2π/7), the largest root of x³ + x² − 2x − 1; Z[θ] the ring of integers of the real subfield of
  the seventh roots of unity, discriminant 49, class number 1, cyclic: the Galois map g sends θ to θ² − 2 and permutes
  the embeddings, σ₁(gγ) = σ₂(γ), σ₂(gγ) = σ₃(γ). The units are ±θᵐ(gθ)ⁿ: θ has norm 1, and θ, gθ have regulator
  0.525455, the field's. The units take every sign pattern, so a sign carries nothing.
- **The place.** A degree-1 prime ideal 𝔭 of norm p (p ≡ ±1 mod 7) is (α). Its place is x = (x₁, x₂), xᵢ = log|σᵢ(α)|
  − (log p)/3, on the plane modulo the lattice Λ of the units' logarithms, spanned by x(u) = (a, b) = (0.588863,
  0.220724), u = g²θ, and x(v) = (−c, d) = (−0.809587, 0.588863), v = gθ. Hecke's evenness is the even measure on that
  torus.
- **The obstacle refuted before the run, by construction.** The claim was false. A fundamental domain need not be the
  parallelogram of u and v. Following a vertical line up from the segment [−c, a) until it meets the segment again
  modulo Λ (the first return, as for a circle rotation) gives F = [−c, a − c) × [0, d) ∪ [a − c, a) × [0, b): two
  rectangles, area ad + bc = 0.525455 = the regulator, every edge at a unit's coordinate: x₁ = −c = x₁(v),
  a − c = x₁(uv), a = x₁(u); x₂ = 0, d = x₂(v), b = x₂(u). Checked in float on 200,000 points: each lies in exactly one
  translate. Every edge is a test of integers: x₁(γ) ≥ x₁(w) for a unit w is |σ₁(γw⁻¹)|² ≥ |σ₂σ₃(γw⁻¹)|, a comparison
  of σ₁ of γw⁻¹ and of its adjugate g(γw⁻¹)g²(γw⁻¹), both in Z[θ]; x₂ the same through g. What was wrong in the claim:
  a tile's edges need not lie along lattice vectors; only its translates must fit.
- **Every test a sign of integers.** σ₁ of an element e₀ + e₁θ + e₂θ² is decided by bounding θ between two dyadic
  rationals, certified by the sign of x³ + x² − 2x − 1 at each (integers), and evaluating with integers, the bounds
  narrowed until the two sizes compared part. No logarithm, no cosine, no π. (The bounds on θ are found with a
  high-precision cosine and then certified; the certification alone is the proof.)
- **The dial.** Square γ (x doubles); find the one unit w = uᵐvⁿ among the nine the geometry allows that puts γw⁻¹ back
  in F; the digit is (m mod 2, n mod 2), two bits; continue with γw⁻¹. Eight digits, a 16-bit word. The four digits
  are the four preimages of the doubling, so for an even x each is a quarter and a word of j digits is one of 4ʲ cells
  of equal area.
- **No edge, ever.** An edge needs |σ₁(δ)|³ = |N(δ)| for some δ = α^{2^k}w, so σ₁(δ)⁶ rational, so δ⁶ rational: a power of
  a split prime ideal equal to a rational one, impossible.
- **Three by Galois.** The three ideals over a split p are 𝔭, g𝔭, g²𝔭; the place of g𝔭 is R x = (x₂, −x₁ − x₂) modulo
  Λ. The control carries this (`bands.py`).
- **The cost (the second half of Tom's "both").** The bit is no longer one comparison: a digit needs up to six tests of
  size, and a test may need its bounds on θ narrowed. Measured on random elements: 74 tests for 8 digits, 2.0 ms;
  Z[∛2]'s scale bit was one test.

## Known beforehand

- Hecke (1918, 1920): prime ideals even on the torus of Grössencharaktere, here the two-dimensional unit torus of a
  totally real cubic field. The field (Gauss's period of the seventh roots of unity), its units θ and gθ (cyclotomic
  units; Kummer), the splitting law (p ≡ ±1 mod 7 splits fully) and the regulator are classical.
- The first-return construction of a two-rectangle fundamental domain is classical (the suspension of a circle
  rotation; the three-gap theorem's geometry; Rauzy's induction).
- The dial's runs: GPD, EIS, CLS (the turn), RQF (the scale), CUB (one of each; Var/mean 0.35 to 0.65 at K = 256 and
  10⁸, below chance at every K).

## The route

- The generators: every γ with |σᵢ(γ)| ≤ e^{max xᵢ over F} X^{1/3} (i = 1, 2, 3), X = 10⁸, enumerated; kept when
  |N(γ)| = p is a prime ≡ ±1 (mod 7), σ₁(γ) > 0, and γ in F by the integer tests. Each kept γ is one degree-1 prime
  ideal.
- Each kept γ's 8 digits by the dial in integers (gmpy2, four processes). The writer's route: x at 50 digits through
  the logarithm, the same doubling in 50-digit arithmetic, for every ideal with p ≤ 10⁷; and in float64 for all.
- The triples: over each split p, the three generators' product, in integers, against ±p times a unit; and each g(αᵢ)
  equal to some αⱼ times a unit.
- Cells: the first j digits, K = 4ʲ = 16, 64, 256, 1,024; Var/mean of the counts; the largest deviation over 256 cells
  at 10⁵, 10⁶, 10⁷, 10⁸.
- The writer's coordinates U = (U₁, U₂), x in the basis x(u), x(v), modulo 1: their medians and correlation.
- The cost: tests of size per digit, and the narrowing of the bounds on θ, counted.

## The bands (from `bands.txt`)

Computed 17 Dec 2026 from the count of split primes alone (400 whole samples at 10⁷, 200 at 10⁸, each split p three
points x, Rx, R²x, x even on the torus):

| | |
| --- | --- |
| split primes to 10⁵, 10⁶, 10⁷, 10⁸ | 3,189; 26,153; 221,429; 1,920,663 (ideals 9,567; 78,459; 664,287; 5,761,989) |
| Var/mean control 2.5% at 10⁷, K = 16, 64, 256, 1,024 | 0.303, 0.624, 0.831, 0.905 |
| Var/mean control 2.5% at 10⁸ | 0.381, 0.663, 0.810, 0.896 |
| median of U₁, 99% band at 10⁸ | 0.499510 to 0.500435 |
| median of U₂, 99% band | 0.499565 to 0.500490 |
| correlation of U₁ and U₂, 99% band | −0.000426 to 0.000365 |

The control at K = 16 is already well below 1: the Galois triples place two of every three points by the first.

## Predictions

- **T0 (the obstacle refuted).** The two-rectangle domain tiles: in the run every generator is put in F by the integer
  tests, and 10⁶ points in float each lie in exactly one translate.
- **T1 (exact).** Every word equals the 50-digit route's for every ideal with p ≤ 10⁷; no edge met to 10⁸ (no test left
  undecided).
- **T2 (the counts).** Exactly three generators for each p ≡ ±1 (mod 7), none for any other prime.
- **T3 (Galois).** For every split p the three generators multiply to ±p times a unit, and g of each is another times a
  unit, in integers.
- **T4 (Hecke).** The largest deviation over the 256 cells falls at each step from 10⁵ to 10⁶ to 10⁷ to 10⁸.
- **T5 (two scales, even and apart).** At 10⁸ the medians of U₁ and U₂ and their correlation lie in their 99% bands.
- **T6 (more even than chance).** Var/mean below the control's 2.5% point at every K, at 10⁷ and 10⁸.

**Reported, not predicted:** the tests per digit and the bits of θ used, against Z[∛2]'s; float64's disagreements;
the cells farthest from even; the time.

## Kills

- **TK0:** a generator not put in F, or a point in no translate or two.
- **TK1:** a word differing from the 50-digit route's, or a test left undecided.
- **TK2:** a count not three for a split p, or a generator for another prime.
- **TK3:** a triple failing either check.
- **TK4:** a largest deviation not falling at each step.
- **TK5:** a median or the correlation outside its band.
- **TK6:** Var/mean at or above the control's 2.5% point at any K or X.

A reproduction whichever way it falls (Hecke; the units; the first return). What would be the series': two scales
read in one word, exactly in integers, by the same two moves as before, the squaring and the turn back by a unit;
and the obstacle that was not one, recorded as claimed and refuted.

## Runs

### Run 1 (17 December 2026): T6 killed at one point, the rest held

`runs/trc/trc.py`, `run1.txt` (3,361 s on four processes), `stats.py`, `stats1.txt`; `after1.py`, `after1.txt` (worked
out after, R1599). The ideals' table (5,761,989 rows) is kept outside the repository, sha256 `b5f1a1cf…92b1fba6`.

- **T0 held: the obstacle is refuted.** 10⁶ points in float each lie in exactly one translate of F; the box held
  833,816,805 elements and 5,761,998 candidates by float, and the integer tests put exactly the 5,761,989 ideals in F,
  the 9 others falling just outside an edge.
- **T2 held.** Three generators for each of the 1,920,663 split primes to 10⁸, none for any other.
- **T1 held.** Every 16-bit word written in integers; all 664,287 to 10⁷ equal the 50-digit route's through the
  logarithm, and float64 agrees on all 5,761,989. No test was left undecided.
- **T3 held.** For all 1,920,663 split p the three generators multiply to ±p times a unit, and g of each is another
  times a unit, in integers.
- **T4 held.** The largest deviation over 256 cells falls 0.418, 0.126, 0.042, 0.012 at 10⁵, 10⁶, 10⁷, 10⁸.
- **T5 held.** At 10⁸ the medians of U₁ and U₂ are 0.499925 and 0.500075, their correlation −0.000003: the two scales
  even and apart.
- **T6 killed, at 10⁷ and K = 16 alone:** Var/mean 0.398 against the control's 2.5% point 0.303. Below it at every
  other K and X: at 10⁷ 0.514, 0.573, 0.726 (K = 64, 256, 1,024); at 10⁸ 0.134, 0.338, 0.460, 0.597. Worked out after
  (`after1.py`): at K = 16 the value wanders 0.303, 0.163, 0.288, 0.398, 0.109, 0.134 at 10⁵, 10⁶, 3·10⁶, 10⁷, 3·10⁷,
  10⁸, so 10⁷ is a high point of a quantity that moves a great deal at 16 cells; the kill stands.
- **The cost (reported).** 9.27 tests of size a digit (4.6 a bit; 74 for 8 digits at the median, 124 at most), 4.34 to
  put a generator in F; and of 427,193,902 tests none needed the bounds on θ narrowed past the first. Z[∛2]'s scale bit
  was one test. The second scale costs a fixed factor in comparisons and nothing else: no logarithm, no growing
  precision.
- **What it shows.** The obstacle claimed before planning was not one: two rectangles whose edges sit at the units'
  own coordinates tile the torus, and the dial, squaring and turning back by a unit, writes a prime ideal of a totally
  real cubic field as two scales in one word, exactly in integers, every word to 10⁸ agreeing with the logarithm's
  route. The two scales are even and independent, as Hecke's theorem says, and the primes more even than chance at
  every K but one. A reproduction (Hecke 1918, 1920; the cyclotomic units; the first return of a circle rotation). The
  reading is the series': the dial's two moves carry over to two scales at a constant price in comparisons.
