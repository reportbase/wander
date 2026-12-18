# HTS: the height sets the law on slopes

*Plan, predictions and kills written 18 December 2026, before the run's script (Claude; Tom: "I wonder if the relation
space reading makes the number theory snap into place", then "yes, write the plan"). The code was checked free first
(no `plans/hts-plan.md`, no `runs/hts/`, no HTS in SPN or the physics paper). The bands and the exchange height's
predicted quartiles were computed from the laws and the area alone, no lattice point counted (`runs/hts/bands.py`,
`bands.txt`, sha256 `b6c008cbbdd45aa5…`, R1668). Nothing above the "Runs" line is edited after a run.*

*Declared beforehand, so the predictions are read fairly:* a quick check in the session that proposed this plan (not
recorded as a run) counted the coprime pairs up to about 1,500 under three heights and saw their quartiles of b/a:
0.3336, 1, 2.9973 (by the sum), 0.4142, 1, 2.4142 (by the Euclidean norm), 0.5002, 1, 1.9993 (by the larger). H2's
quartiles are therefore not blind. The exchange height (H4), the rates, the comparison of all pairs with coprime ones
(H3) and the evenness against chance (H5) were not looked at.

## The question

A relation space has no size (R1673, R1681), and in number theory removing the size is reducing a pair of integers to
lowest terms: (a, b) with gcd 1, read as the slope s = b/a, a point of the rational projective line. That line is the
relation space of counts. Counting its points needs a size for each pair, a height, and the height is a declaration
(R1607, R1613). The question: does the height alone set the law the slopes carry, and are the laws the series met on
data (FWD: the turn's, the sum share's, the line's) the same relation space under three declarations, with R1618's
four ways two parts stand against a whole (the chord a + b, the arc a² + b², the square max(a, b), the exchange a · b)
as the four heights?

## Worked out before the run

- **The law from a norm.** Count pairs with ‖(a, b)‖ ≤ N for a norm ‖·‖. The pairs in a thin wedge of slopes
  [s, s + ds] fill the part of the unit ball's dilate in it, so their share tends to the wedge's area,
  ½ N² ds/‖(1, s)‖², for all pairs and for coprime pairs alike (the coprime share 6/π² is the same in every wedge of
  positive width). So on s > 0 the law is c · ds/‖(1, s)‖²:
  - the chord, |a| + |b|: ds/(1 + s)², h = 1/(1 + s) uniform: **the sum share**, quartiles 1/3, 1, 3;
  - the arc, √(a² + b²): ds/(1 + s²) · (2/π): **the turn, the half-Cauchy**, quartiles tan(π/8) = 0.414214, 1,
    tan(3π/8) = 2.414214;
  - the square, max(|a|, |b|): ds on [0, 1] and ds/s² beyond, each half: **the line**, quartiles 1/2, 1, 2.
- **The exchange is not a norm.** {a, b ≥ 1, ab ≤ N} is no dilate of a bounded ball: the wedge's area is
  N ds/(2s), the ray's Haar measure dx/x, with no total. Slopes run from 1/N to N, ln s even on (−ln N, ln N), and
  there is no limit law: the quartiles of ln s / ln N tend to ±½ only slowly, from the area at each N (`bands.txt`):
  ±0.4464, ±0.4567, ±0.4639, ±0.4690 at N = 10⁴, 10⁵, 10⁶, 10⁷. The coprime pairs with ab ≤ N number Σ_{n≤N} 2^{ω(n)}
  = (6/π²) N ln N + c N + O(√N log N), c = (6/π²)(2γ − 1 − 2ζ′(2)/ζ(2)) ≈ 0.787 (classical): N ln N, not N².
- **The corner is exact at every N.** Every height here is symmetric in a and b, so swapping them (the exchange
  s ↔ 1/s) pairs the slopes below 1 with those above, the only fixed point the corner (1, 1): the median is exactly 1 in
  every finite count, for every height, before any law is reached. The median needs no height; the quartiles do. This
  is the series' "median at the corner whatever the weight" (R1675) in integers.
- **Edges.** The chord's and the square's K equal slots have rational edges (h = j/K; s = 2j/K and K/(2K − 2j)), so a
  slope is placed in its slot by integer comparisons, exactly. The arc's edges tan(jπ/2K) are irrational (Niven: no
  rational slope but 0 and 1 on an edge), so placed in float64 and every slope within 10⁻⁹ of an edge placed again at
  50 digits. The exchange's slots are the area law's at that N, edges by bisection in float64.

## Known beforehand

- That the law of rational points of bounded height on the projective line is set by the height: Peyre (1995),
  equidistribution with respect to the measure the adelic metric defines (here the archimedean norm), in the setting of
  Manin's conjecture (Franke, Manin and Tschinkel 1989; Batyrev and Manin 1990); on the line it is elementary lattice
  counting in a star body. The general fact this plan tests is therefore classical, and the run is a reproduction.
- The Farey sequence's evenness (Franel 1924, Landau 1924; the chord's case), the circle problem's error (Gauss), the
  divisor-type sum Σ 2^{ω(n)} (Mertens 1874), Niven (1956).
- The series': FWD and ISO (the three laws on LIGO and KiDS), R1618 (the four forms), CBU run 6 (rational edges only at
  home and the corner), GPD to TRC (the dial on Gaussian and other primes, more even than chance, the sieve's floor).

## The route

- `runs/hts/hts.py`, numpy in chunks: every pair a, b ≥ 1 under each height, kept or not by gcd = 1.
  - Norms (chord, arc, square): N = 10², 10³, 10⁴ (at 10⁴ about 6·10⁷ coprime pairs by the square).
  - Exchange: N = 10⁴, 10⁵, 10⁶, 10⁷ (at 10⁷ about 1.1·10⁸ coprime pairs).
- For each height and N, coprime and all pairs: the count; the quartiles of s; the median's two sides counted; the
  Kolmogorov distance to the law (the norms) or to the area law at that N (the exchange); the counts in K = 16, 64,
  256, 1,024 equal slots of the law, Var/mean.

## The bands (from `bands.txt`)

The control: whole samples of independent draws from the law, counted in its own equal slots (2,000 samples; the law's
shape drops out). 2.5% points of Var/mean, the same at n = 10⁶ and 10⁷ to within the samples' spread:

| K | 16 | 64 | 256 | 1,024 |
| --- | --- | --- | --- | --- |
| 2.5% point (n = 10⁶ / 10⁷) | 0.405 / 0.413 | 0.692 / 0.685 | 0.838 / 0.831 | 0.915 / 0.914 |
| 97.5% point (n = 10⁶ / 10⁷) | 1.774 / 1.786 | 1.364 / 1.364 | 1.185 / 1.181 | 1.086 / 1.087 |

## Predictions

- **H1 (the corner, exact).** For every height, every N, coprime and all: the slopes below 1 and above 1 equal in
  number, the corner (1, 1) the only pair at s = 1 among the coprime.
- **H2 (three norms, three laws).** At N = 10⁴ the coprime quartiles of s lie within 10⁻³ (relative) of the law's: the
  chord 1/3 and 3, the arc 0.414214 and 2.414214, the square 1/2 and 2; and each Kolmogorov distance falls at each
  tenfold step of N.
- **H3 (lowest terms changes nothing).** For each norm and N, all pairs and coprime pairs carry the same law: the
  Kolmogorov distance between them falls at each tenfold step and is below 10⁻³ at N = 10⁴.
- **H4 (the exchange, no total).** The median exactly 1 (H1); the coprime quartiles of ln s / ln N within 0.02 of the
  area's (±0.4464 to ±0.4690) at every N, and moving toward ±½ at each step; the coprime count within 1% of
  (6/π²) N ln N + 0.787 N at N = 10⁶ and 10⁷.
- **H5 (more even than chance, the norms).** For the three norms, coprime pairs, Var/mean below the control's 2.5% point
  at every K and at N = 10³ and 10⁴.
- **H6 (the exchange, uneven against its area).** For the exchange, coprime pairs, Var/mean above the control's 97.5%
  point at K = 256 at N = 10⁶ and 10⁷: near the axes every pair (1, b) is coprime, against 6/π² in the bulk, so the
  area law under-counts the extreme slots. Reasoned, not computed.

**Reported, not predicted:** the rate each Kolmogorov distance falls (against 1/N and (log N)/N); the arc's Var/mean
beside GPD's floor (0.84 of chance for Gaussian primes), to see how much of that floor is the primes' and how much the
lattice's; the slots farthest from even; the time.

## Kills

- **HK1:** a count below 1 differing from the count above, or a second coprime pair at s = 1.
- **HK2:** a quartile outside 10⁻³ at N = 10⁴, or a Kolmogorov distance not falling at a step.
- **HK3:** the coprime and all-pairs distance not falling, or at or above 10⁻³ at N = 10⁴.
- **HK4:** an exchange quartile more than 0.02 from the area's, or not moving toward ±½, or the count more than 1% off
  the two-term form.
- **HK5:** Var/mean at or above the control's 2.5% point for a norm at any K and N named.
- **HK6:** the exchange's Var/mean at or below the 97.5% point at K = 256 at N = 10⁶ or 10⁷.

## The search

Beside the run, a search (stated as searched, not as a survey, R1530): whether the reading this plan tests is stated
anywhere as one fact, that the norms ℓ1, ℓ2 and ℓ∞ on pairs of integers give the uniform share, the Cauchy and the
line law on their ratio, and that the product, being no norm, gives the ray's Haar measure with no total. Peyre's
theorem gives each case; what would be the series' is the reading: the four heights are R1618's four ways two parts
stand against a whole, the three laws FWD's, and the median at the corner exact before any height is declared.

## What it would show

A reproduction whichever way it falls (Peyre; Franel and Landau; Mertens). If H1 to H4 hold: one relation space of
counts, the rational slopes, carries the series' three laws under three declared sizes and the ray's Haar under the
fourth, the median exact at the corner under all four. The law on a relation space is then the declaration's, never
the relation space's, here in integers, as FWD found on data. It would not say anything about where the primes are.

## Runs

### Run 1 (18 December 2026): H1, H2, H3 and H6 held; H4 killed on its quartiles, H5 at one point

`runs/hts/hts.py`, `run1.txt` (sha256 `d7661a2464e1fccf…`), 24 s. The first attempt stopped at the exchange on a
script error (`np.isqrt`, which numpy does not have), before any exchange pair was counted; fixed to `math.isqrt` and
the whole run repeated (the norms' numbers deterministic and unchanged). Four arc values fell within 10⁻⁹ of a slot edge
and were placed at 50 digits.

- **H1 held.** Under every height, every N, coprime and all: slopes below 1 and above 1 equal in number (at N = 10⁴ by
  the square 30,397,485 each side, coprime); the corner (1, 1) the only coprime pair at s = 1 (the all-pairs count at 1
  is the diagonal (k, k)).
- **H2 held.** At N = 10⁴ the coprime quartiles: the chord 0.333378 and 2.999596 (1.35·10⁻⁴), the arc 0.414213 and
  2.414219 (2.1·10⁻⁶), the square 0.500001 and 2.000004 (1.9·10⁻⁶, the fine bins' resolution). Each Kolmogorov distance
  fell at each step, as 1/N: KS·N = 1.000, 0.999, 0.997 (chord), 0.643, 0.637, 0.631 (arc), 0.500, 0.500, 0.496 (square).
- **H3 held.** Coprime against all pairs, KS at N = 10², 10³, 10⁴: chord 8.7·10⁻³, 9.6·10⁻⁴, 9.9·10⁻⁵; arc 6.2·10⁻³,
  6.4·10⁻⁴, 6.4·10⁻⁵; square 5.0·10⁻³, 5.0·10⁻⁴, 5.0·10⁻⁵.
- **H4 killed on its quartiles; the count and the direction held.** The coprime quartiles of ln s / ln N were ±0.5685,
  ±0.5556, ±0.5467, ±0.5401 at N = 10⁴ to 10⁷, against the area's ±0.4464 to ±0.4690: 0.07 to 0.12 off, and on the
  other side of ½. They did move toward ±½ at each step, from above. All pairs gave ±0.5087 to ±0.5048, also outside
  the area's, so the area law itself misplaces the lattice near the axes, not only the coprime excess. The count of
  coprime pairs held: 1.00013, 0.99999, 1.00000, 1.00000 of (6/π²) N ln N + 0.78687 N.
- **H5 killed at one point:** the chord at N = 10³ and K = 1,024, Var/mean 1.218 against the control's 0.915 (and above
  its 97.5% point). Everywhere else far below chance: at 10⁴ the chord 0.0001 to 0.0036, the arc 0.0001 to 0.0043, the
  square 0.0000 to 0.0014; at 10³ every other value at most 0.35. Worked out after, not checked: 1,024 slots of width
  1/1,024 against Farey fractions of denominator at most 1,000, whose gaps beside each fraction of small denominator q
  are about 1/(qN), as wide as a slot.
- **H6 held.** The exchange's Var/mean at K = 256: 29,640 at 10⁶, 286,345 at 10⁷, against 1.185.
- **Reported.** The rate is 1/N for all three norms (KS·N steady), not (log N)/N. The arc's Var/mean at K = 256 is
  0.0014 at N = 10⁴ against GPD's floor of 0.84 of chance for Gaussian primes: the lattice alone is some 600 times more
  even than chance, so the primes' near-chance evenness is the primes', not the lattice's.
- **The search** (two searches, 18 Dec). Found: Peyre's equidistribution with respect to the Tamagawa measure, local
  measures at each place including the archimedean (Peyre 1995; "Beyond heights", arXiv:1806.11437); the gap
  statistics of lattice directions and Farey fractions (Marklof and Strömbergsson; Athreya and Cheung,
  arXiv:1210.0816). Not found: the four heights read as one fact, ℓ1, ℓ2 and ℓ∞ giving the sum share, the Cauchy and
  the line law on the slope, and the product the ray's dx/x with no total. Two searches are not a survey.
- **Read together.** A reproduction (Peyre; Franel and Landau; Mertens). One relation space of counts, the slopes in
  lowest terms, carries FWD's three laws exactly under three declared sizes, at the rate 1/N, lowest terms changing
  nothing; under the fourth, the product, no law settles and ln s spreads as ln N. The median sat exactly at the corner
  under all four at every N. The law is the declared size's; the median is the relation space's. The finite-N
  prediction for the product, taken from area alone, was wrong.

### Run 2, planned (18 December 2026; Tom: "yes", to planning the product's correction near the axes)

*Written before run 2's script and before any pair at its N was counted. H4's area prediction stays killed; this is a
new prediction for a new run, not an edit of H4.*

**Worked out after run 1, and so not blind at run 1's N.** The area misses the lattice's rows near the axes: the pairs
with ab ≤ N and b > ta are the rows a < √(N/t), each holding ⌊N/a⌋ − ⌊ta⌋ pairs, and Σ_{a≤A} N/a is N(ln A + γ), not
the area's N ln A − N (Dirichlet's hyperbola method, 1849). So for t ≥ 1, all pairs:
U(N, t) = N(½ ln(N/t) + γ − ½) + O(√(Nt)), of a total N(ln N + 2γ − 1) + O(√N). For coprime pairs, Möbius over the
common factor d (Σ μ(d) ln d/d² = ζ′(2)/ζ(2)²): U_c(N, t) = (N/ζ(2))(½ ln(N/t) + c₁) + O(√(Nt) log N), of a total
(N/ζ(2))(ln N + 2c₁), c₁ = γ − ½ − ζ′(2)/ζ(2) = 0.647177. Setting the upper share to ¼ puts the quartiles of
ln s / ln N at ±(½ + c₁/ln N) for coprime pairs and ±(½ + (γ − ½)/ln N) for all pairs. Laid against run 1 (seen):
coprime 0.5703, 0.5562, 0.5468, 0.5402 against 0.5685, 0.5556, 0.5467, 0.5401; all pairs 0.5084, 0.5067, 0.5056,
0.5048 against 0.5087, 0.5067, 0.5056, 0.5048. A formula with no fitted number, but found after the numbers were seen,
so run 1 does not test it. Run 2 does, at N never counted.

**Route.** `runs/hts/hts2.py`: run 1's exchange route at N = 3·10⁷ and 10⁸ (about 1.9·10⁹ pairs at 10⁸), each row
split into blocks of 10⁷ so no array outgrows memory; quartiles read from the counts directly in ln s (fine bins in
ln s / ln N on (−1, 1), 2²⁰ of them), coprime and all.

**Predictions.**
- **H7 (the corner, again exact).** Below 1 and above 1 equal in number, the corner the one coprime pair on it.
- **H8 (coprime quartiles).** ±(½ + c₁/ln N) = ±0.53759 at 3·10⁷ and ±0.53513 at 10⁸, each within 5·10⁻⁴.
- **H9 (all-pair quartiles).** ±(½ + (γ − ½)/ln N) = ±0.50448 and ±0.50419, each within 5·10⁻⁴.
- **H10 (the count).** Coprime pairs within 10⁻⁴ of (N/ζ(2))(ln N + 2c₁); all pairs within 10⁻⁴ of N(ln N + 2γ − 1).

**Kills.** HK7: a count below 1 differing from above, or a second coprime pair at 1. HK8, HK9: a quartile more than
5·10⁻⁴ off. HK10: a count more than 10⁻⁴ off. The tolerance is set from the error term, O(1/√N) against the quartile's
O(1/ln N) correction, and from run 1's shrinking residuals (seen): 0.0018, 0.0006, 0.0001, 0.00005 at 10⁴ to 10⁷.

**Reported, not predicted:** the deciles against the same formula, ln t = (1 − 2p) ln N + (2 − 4p) c₁ for an upper share
p, where the rows near the axes are fewest and the error term largest; the time.

A reproduction whichever way it falls (Dirichlet; Mertens; Möbius). What it would show: the product's slopes have no
limit law, and their finite-N law is the lattice's rows plus one constant, c₁, from the common factors removed. Lowest
terms, which changed nothing under the three norms, moves the product's quartiles by (c₁ − γ + ½)/ln N =
0.5699/ln N, exactly −ζ′(2)/ζ(2) over ln N.

### Run 2 (18 December 2026; Tom: "run hts run 2"): H7 to H10 held

`runs/hts/hts2.py`, `run2.txt` (sha256 `dc17c2c8e3a29c12…`), 187 s; 1,198,530,315 coprime pairs and 1,857,511,568 in all at
N = 10⁸. Quartiles read in fine bins 2/2²⁰ = 1.9·10⁻⁶ wide in ln s / ln N.

- **H7 held.** Below and above 1 equal at both N (at 10⁸ 599,265,157 each side, coprime); the corner the one coprime pair
  on it.
- **H8 held.** Coprime quartiles ±0.53759 at 3·10⁷ (off 4.8·10⁻⁶) and ±0.53512 at 10⁸ (off 1.8·10⁻⁵), against
  ±0.53759 and ±0.53513.
- **H9 held.** All-pair quartiles ±0.50449 (off 2.1·10⁻⁶) and ±0.50419 (off 1.5·10⁻⁶), at the bins' resolution.
- **H10 held.** Counts against the two-term forms: coprime 0.9999997 and 1.0000000, all 1.0000000 and 1.0000002.
- **Reported.** The deciles, where the rows near the axes are fewest: coprime ±0.85798 and ±0.85440 against the formula's
  ±0.86014 and ±0.85621 (off 2.2·10⁻³ and 1.8·10⁻³); all pairs ±0.80758 and ±0.80664 against ±0.80718 and ±0.80671
  (4·10⁻⁴, 7·10⁻⁵). The formula holds less well out there, as its error term O(√(Nt)) said it would.
- **Read together.** The product's quartiles are the lattice's rows plus one constant: γ − ½ for all pairs, and
  c₁ = γ − ½ − ζ′(2)/ζ(2) once common factors are removed, the shift −ζ′(2)/ζ(2) over ln N exactly. Run 1's kill of
  the area prediction stands; the corrected form, found after run 1, held blind at two N never counted. A reproduction
  (Dirichlet 1849; Mertens 1874; Möbius).

*Reading restated, 18 December 2026 (R1687; Tom: "keep in mind that cauchy is a density map, the purpose of which to
cull n into k"):* where the runs above call the Cauchy the law the length's count tends to, read it as the density map
every count is laid on, fixed from K; the size declared sets the paint (how the count falls on the map), and the cull at
K = 2, half each side of the corner, is the map's. No number changes.
