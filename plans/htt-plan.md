# HTT: the height sets the law in three dimensions

*Plan, predictions and kills written 18 December 2026, before the run's script (Claude; Tom: "what does this mean for
geometry practically?", then "write a plan to test it in 3D"). The code was checked free first (no `plans/htt-plan.md`,
no `runs/htt/`, no HTT in SPN). Draw's labs were read for prior work (CLAUDE.md): none counts lattice directions under
a cutoff; the one lattice lab there recovers contour lengths. Every predicted number below was computed from the
continuum laws and classical constants alone, no lattice point counted (`runs/htt/predict.py`, `predict.txt`, sha256
`cd7c9ebcece15387…`), its quadrature checked against six closed forms to eight digits. Nothing above the "Runs" line is
edited after a run.*

*Declared beforehand:* HTS (`plans/hts-plan.md`) is the 2D case and its results are known: three norms gave three laws
to about 10⁻⁴ at N = 10⁴, the error falling as 1/N; the product's quartiles were ±(½ + c/ln N). Nothing in three
dimensions has been counted, peeked at or sampled. The product's first-order term below is a heuristic carried over
from the 2D formula, not derived; it is predicted separately from the leading term so either can fall alone.

## The question

HTS found, on pairs of whole numbers, that the median belongs to the relation space and the law to the size declared:
the sum, the length and the larger gave the sum share, the Cauchy and the line law; the product, with no total, gave
no law, and the whole rows near the axes decided. With three parties (a, b, c), the octant of directions (R240's
wedge): does the same hold, and what is new?

Three things could be new in three dimensions, and each is a prediction:

1. **A pair's law is unmoved by a third party, under every norm.** The ratio b/a carries the same law as in 2D.
2. **The norms part on joint statistics** the 2D case cannot ask (a share of three, a cone), each at a value fixed
   beforehand.
3. **Under the product the third party narrows the pair.** With no total, the three logarithms share one budget,
   ln N, and the pair's quartile moves from ½ to 1 − 1/√2.

## Worked out before the run

- **The law from a norm.** Points with ‖(a, b, c)‖ ≤ N, a, b, c ≥ 1. On the slope chart x = (1, s, t) the cone over
  [s, s + ds] × [t, t + dt] has volume N³ ds dt / (3‖(1, s, t)‖³) (the Jacobian of r(1, s, t) is r²), so directions
  spread with weight ∝ ‖(1, s, t)‖⁻³, the 2D rule's ‖(1, s)‖⁻² one power up. Equivalently, on the simplex
  w = x/(a + b + c), density ∝ ‖w‖⁻³.
  - Sum: uniform on the simplex, the shares (a, b, c)/(a + b + c) Dirichlet(1, 1, 1), the three-party sum share.
  - Length: (1 + s² + t²)^(−3/2), the 2D Cauchy, even on the sphere's octant.
  - Larger: uniform in the cube, so on each face where one coordinate is largest the other two slopes are uniform.
- **A pair's law (1).** Under the sum, b/a is a ratio of two independent exponentials: P(b/a ≤ x) = x/(1 + x), the
  2D sum share. Under the length, the azimuth about the c axis of an even direction is even: b/a is half-Cauchy. Under
  the larger, b/a is a ratio of two independent uniforms: the line law. Each pair's quartiles are HTS's 2D ones:
  1/3 and 3; tan(π/8) = 0.41421356 and tan(3π/8) = 2.41421356; 1/2 and 2. This holds for these three norms (each
  has a reason of its own), not for every norm, and is not claimed beyond them.
- **Joint statistics (2),** from `predict.txt`:

  | Statistic | Sum | Length | Larger |
  | --- | --- | --- | --- |
  | median of a/(a + b + c) | 0.29289322 (1 − 1/√2) | 0.31275722 | 0.33333333 |
  | share with a² ≥ b² + c² (a cone) | 0.30685282 (1 − ln 2) | 0.29289322 (1 − 1/√2) | 0.26179939 (π/12) |
  | share with a ≥ b + c | 0.25 | 0.21634690 | 0.16666667 (1/6) |

  The closed forms in brackets were checked against the quadrature, all to eight digits.
- **The corner, exact (the 3D H1).** Every size here is symmetric in a, b, c, so the six orderings (a < b < c and its
  permutations) are permuted into each other: they hold exactly equal counts at every N, and each pair's median is
  exactly 1. Among primitive triples, (1, 1, 1) is the only one on the triple corner.
- **The product (3), leading term.** Count triples with abc ≤ N by summing over (a, b): each pair carries
  ⌊N/(ab)⌋ values of c, about N/(ab), which in u = ln a, v = ln b is N du dv, even on the triangle u + v ≤ L = ln N.
  With w = ln c ≈ L − u − v, the three logarithms are, to leading order, even on the simplex u + v + w = L. Then
  (v − u)/L has P(> x) = (1 − x)²/2, so the upper quartile of ln(b/a)/ln N tends to **1 − 1/√2 = 0.29289322**, and
  the median of ln a/ln N, a Beta(1, 2) marginal, to the same number. In 2D the same argument gives ½, which HTS
  confirmed. There is again no limit law for b/a itself; the scaled logarithms have one.
- **The product, first order (heuristic).** In 2D the exact quartile was ½(L + 2δ)/L for all pairs, δ = γ − ½: as if
  each logarithm started at −δ. Carried to three logarithms, the quartile is (1 − 1/√2)(L + 3δ)/L. For primitive
  triples, all triples are a sum over d of primitive ones at N/d³, which shifts the effective L by 3ζ′(3)/ζ(3), so
  primitive quartiles are (1 − 1/√2)(L + 3δ − 3ζ′(3)/ζ(3))/L. Numbers (`predict.txt`):

  | N | 10⁵ | 10⁶ | 10⁷ | 10⁸ |
  | --- | --- | --- | --- | --- |
  | all triples | 0.298786 | 0.297804 | 0.297103 | 0.296576 |
  | primitive | 0.311366 | 0.308287 | 0.306088 | 0.304439 |

  The direction of the primitive shift, outward of all triples at every N, follows from the Möbius sum alone (all
  triples mix in copies at N/d³, narrower in units of ln N); its size is the heuristic's.
- **The count.** Triples with abc ≤ N number D₃(N) = N P₂(ln N) + O(N^(1/2+ε)) (Piltz's divisor problem), P₂ the
  residue of ζ(s)³N^s/s at s = 1: P₂(L) = L²/2 + 0.73164699 L + 0.48633431 (γ₁ the first Stieltjes constant).
  Primitive: Σ_d μ(d) D₃(N/d³). At N = 10⁶ to 10⁸: 1.060286·10⁸, 1.421756·10⁹, 1.836245·10¹⁰ all;
  9.364671·10⁷, 1.246648·10⁹, 1.600937·10¹⁰ primitive.

## Known beforehand

- The law of rational points of bounded height on the projective plane is set by the height: Peyre (1995), as in HTS;
  three dimensions is the plane's case, the lattice in a star body. The 2D Cauchy as the even law on the gnomonic
  chart, the Dirichlet law of normalized exponentials, the ratio of uniforms: classical. Piltz (1881) for D₃; the
  Stieltjes constants. A reproduction whichever way it falls.
- The series': HTS (the 2D case); R240 (the reader's space the octant's wedge, seen from home the sum's triangle);
  R220–R225 (with two other parties the even measure is the 2D Cauchy, every pair keeping its corner); HPX and the
  sky's word (equal-area cells on the sphere); FWD (the three laws on data).
- R225's claim, every pair keeping its corner with n parties, is what H1 checks in integers; prediction (1) goes
  further, every pair keeping its whole law under the three norms.

## The route

- `runs/htt/htt.py`, numpy in chunks, every triple a, b, c ≥ 1, kept or not by gcd(a, b, c) = 1.
  - Norms: N = 100, 200, 400 under each (at 400 about 3·10⁷ triples by the length, 6·10⁷ by the larger). The
    length's test a² + b² + c² ≤ N² is in integers, no root.
  - Product: N = 10⁵, 10⁶, 10⁷, 10⁸, as a sum over pairs (a, b) with ab ≤ N weighted by ⌊N/(ab)⌋ (a loop over the
    smaller of a and b, about 2√N steps), ln(b/a)/ln N binned at 10⁻⁵; primitive by Σ_d μ(d) H(N/d³), H the
    all-triples histogram. The joint statistic (ln a/ln N) from the same sums.
- For each size and N, primitive and all: the six orderings' counts; the quartiles of b/a, c/a and c/b; the three
  joint statistics (norms); the quartile of ln(b/a)/ln N and the median of ln a/ln N (product); the count.
- Exact comparisons: orderings, a ≥ b + c, and the cone a² ≥ b² + c² are integer tests. The pair quartiles are read
  from rationals compared exactly where an edge is rational (1/3, 3, 1/2, 2); the length's irrational edges as in HTS
  (float64, every ratio within 10⁻⁹ of an edge again at 50 digits).

## The bands

These are deterministic lattice counts, not draws, so R1668's simulated samples do not apply; the bands come from
HTS's measured 2D errors. There the quartile errors were about 1/N or below, and the Kolmogorov distance times N was
at most 1.0. Three dimensions is given twice that: an error of at most 2/N. At N = 400 that is 0.005.

## Predictions

- **H1 (the corner, exact).** For every size and N, primitive and all: the six orderings equal in count; each pair's
  median exactly 1; (1, 1, 1) the only primitive triple on the triple corner.
- **H2 (a pair's law unmoved).** For each norm, primitive triples, the quartiles of b/a, c/a and c/b within 2/N (relative)
  of the 2D law's at N = 400, and the largest of those errors at N = 400 below the largest at N = 100.
- **H3 (the norms part on joint statistics).** For each norm, primitive triples, the three joint statistics within
  2/N of the table's at N = 400, and the largest error at N = 400 below the largest at N = 100.
- **H4 (lowest terms changes nothing under the norms).** Each statistic of H2 and H3 differs between primitive and
  all triples by less than 2/N at N = 400.
- **H5 (the product, leading term).** For primitive and all triples, the upper quartile of ln(b/a)/ln N and the median
  of ln a/ln N within 0.03 of 1 − 1/√2 at N = 10⁶, 10⁷ and 10⁸, and closer at 10⁸ than at 10⁵. At every N the pair's
  quartile is at least 0.15 below HTS's 2D value at the same N.
- **H6 (the product, first order).** The upper quartile within 0.004 of the heuristic's number at N = 10⁷ and 10⁸,
  primitive and all; and the primitive quartile above the all-triples one at every N.
- **H7 (the count).** All and primitive counts within 10⁻³ (relative) of the Piltz form at N = 10⁶, 10⁷ and 10⁸.

**Reported, not predicted:** the rates at which the norms' errors fall; the pair ratio b/a in K = 256 equal slots of
its law, Var/mean, beside HTS's 2D values; the six orderings' share of ties; the product's joint law of (u, v, w)/L
against the even simplex (the distance in 2D histograms); the time.

## Kills

- **HK1:** any two orderings unequal in count, a pair median not exactly 1, or a second primitive triple on the
  triple corner.
- **HK2:** a pair quartile more than 2/N (relative) off its 2D law at N = 400, or the largest error not lower at 400 than at 100.
- **HK3:** a joint statistic more than 2/N off the table at N = 400, or the largest error not lower at 400 than at 100.
- **HK4:** a primitive and all-triples difference of 2/N or more at N = 400.
- **HK5:** a product quartile or median more than 0.03 from 1 − 1/√2 at N ≥ 10⁶, or not closer at 10⁸ than at 10⁵, or
  within 0.15 of the 2D value at any N.
- **HK6:** a product quartile more than 0.004 from the heuristic at N = 10⁷ or 10⁸, or a primitive quartile at or
  below the all-triples one at any N.
- **HK7:** a count more than 10⁻³ off the Piltz form at N ≥ 10⁶.

## What it would show

A reproduction whichever way it falls (Peyre; Piltz; the classical laws). If H1 to H4 hold: in three parties as in
two, the median belongs to the relation space and the law to the declared size, and under these three norms a pair's
law is the same whether or not a third party is counted, so a pair read alone (the single vantage's pair, R225) carries
the same law as the pair inside the whole. If H5 holds: under the product the third party changes the pair's law,
because with no total the parties share one logarithmic budget, the sum share again, laid in logarithms. If H6 fails
and H5 holds, the leading picture stands and the 2D first-order rule does not carry over; that would be recorded and
the term derived properly before any claim. In practice the run would show which cutoff to put on a 3D grid to get
even directions (the length, a² + b² + c² ≤ N², no root), and how far a square box's directions lean from even.

## Runs

### Run 1 (18 December 2026, Tom: "run htt")

`runs/htt/htt.py` (sha256 `f713b3d54fc85c13…`), output `run1.txt` (`ac4578210fcf2486…`), 247 s. Before it, the
product's code was checked against brute force at N = 2,000, a size outside the plan: the counts (69,924 all, 63,946
primitive), both quartiles and the median of ln a agreed exactly. One fix after that check, to a print line only (no
Piltz number for N = 2,000).

**H1, H3, H4, H5 and H7 held; H2 killed for the sum and the larger, held for the length; H6 killed on its size, its
sign held.**

- **H1 held.** Under all three norms at all three N, primitive and all, the six orderings equal in count to the
  triple, b < a and b > a equal, and (1, 1, 1) the only primitive triple on the triple corner.
- **H2: the pair's 2D law, unmoved by the third party, but two kills by the letter.**
  - Length, held: quartiles of b/a 0.415473 and 2.406895 at N = 400, largest relative error 3.04·10⁻³ against the
    band 5·10⁻³, falling from 1.24·10⁻² at 100.
  - Sum, killed by the band: 0.335766 and 2.978261, error 7.30·10⁻³ against 5·10⁻³. The error falls exactly as 1/N
    (2.86·10⁻², 1.47·10⁻², 7.30·10⁻³: 2.9/N each time) toward 1/3 and 3; the 2D errors HTS measured (at most 1/N)
    set the band too tight for three parties.
  - Larger, killed by the falling clause: primitive quartiles 0.500000 and 1.999999 at N = 100 and at 400, error
    7·10⁻⁷, the histogram's resolution: the quartile lands on the law's value exactly at both sizes, so it cannot
    fall. All triples at 400: 0.501252, within the band.
  - b/a, c/a and c/b equal at every N, as the permutations require.
- **H3 held.** The joint statistics at N = 400, primitive, against the table:

  | | median a/(a+b+c) | a² ≥ b² + c² | a ≥ b + c | largest error |
  | --- | --- | --- | --- | --- |
  | sum | 0.293051 (0.292893) | 0.306580 (0.306853) | 0.250004 (0.25) | 2.7·10⁻⁴ |
  | length | 0.312796 (0.312757) | 0.292696 (0.292893) | 0.216393 (0.216347) | 2.0·10⁻⁴ |
  | larger | 0.333333 (1/3) | 0.261575 (0.261799) | 0.166667 (1/6) | 2.3·10⁻⁴ |

  Each error about a fifth of the band's at 400 and falling from 100 by a factor 4 to 5.
- **H4 held.** Primitive against all at 400: at most 2.03·10⁻³ (sum), 1.10·10⁻³ (length), 2.50·10⁻³ (larger).
- **H5 held.** The pair's upper quartile of ln(b/a)/ln N, all triples: 0.31096, 0.30782, 0.30575, 0.30422 at
  N = 10⁵ to 10⁸; primitive 0.31969, 0.31572, 0.31285, 0.31056, toward 1 − 1/√2 = 0.29289 from above and within
  0.018 of it at 10⁸. The median of ln a/ln N: 0.26445 to 0.27414 (all), 0.26021 to 0.27309 (primitive), toward the
  same number from below. HTS's 2D values at the same N: 0.50671 to 0.50419 (all), 0.55621 to 0.53513 (primitive),
  0.20 to 0.24 higher at every N. The third party narrows the pair.
- **H6 killed on its size; its sign held.** Off the heuristic by +0.0086 and +0.0076 (all) and +0.0068 and +0.0061
  (primitive) at 10⁷ and 10⁸, against 0.004. Primitive above all at every N, as the Möbius sum requires.
- **H7 held.** Counts against Piltz's form: all +6.7·10⁻⁵, +1.9·10⁻⁵, +3.0·10⁻⁶, +1.3·10⁻⁶ at N = 10⁵ to 10⁸
  (1.836247·10¹⁰ triples at 10⁸); primitive +4.3·10⁻⁵ to +8.1·10⁻⁷ (1.600938·10¹⁰).

**Reported:**
- K = 256 slots of the pair's 2D law: Var/mean 38 to 563, far above chance, unlike 2D's far below. A pair's ratio
  among triples takes only the 2D lattice's values, each repeated once for every c, so the slots hold atoms (b/a = 1
  alone holds every triple on that plane). Evenness in slots is a property of the 2D lattice, not of the triples.
- Ties (two coordinates equal): 0.8% (sum), 0.6% (length), 0.5% (larger) of primitive triples at 400.
- The product's joint law of (ln a, ln b)/ln N against the even triangle, total variation 0.342, 0.265, 0.195, 0.135
  (all), falling faster than 1/ln N; the rows at a = 1 and b = 1 hold the excess, as in 2D.
- Rates: the norms' joint errors fall about as 1/N; the sum's pair error as 2.9/N.

**Read after the run, not predicted:** the scaled excess (q − q₀) ln N / q₀, q₀ = 1 − 1/√2, is 0.710, 0.704, 0.708,
0.713 for all triples at N = 10⁵ to 10⁸: a clean c/ln N with c ≈ 0.71, three times the heuristic's 0.2316 and close
to 3γ − 1 = 0.7316, the linear coefficient of Piltz's P₂. In 2D the exact c, 2γ − 1 over two logarithms, is likewise
D₂'s linear coefficient: the effective budget is the L that makes the count N L^(d−1)/(d−1)!, and the heuristic's
error was to give each coordinate the floor's −½, which belongs to the count once. Primitive: 1.053, 1.077, 1.098,
1.111, rising toward 3γ − 1 − 3ζ′(3)/ζ(3) = 1.226 perhaps. Unchecked: a second run would have to predict it at sizes
not yet read.

### Run 2 plan (written 18 December 2026, before run 2; Tom: "yes, plan htt run 2")

*Predictions written after run 1 was read and before any count at the sizes below. Computed by `runs/htt/predict2.py`
(`197103f26a9ed7e7…`), output `predict2.txt` (`a556d98682a92052…`), from Piltz's count and the principle below; no triple counted. The
principle was found by reading run 1, and its fit at run 1's sizes is a calibration, not evidence. Only N = 3·10⁸ and
10⁹, sizes never counted, test it.*

**The principle: the effective budget.** Under the product the logarithms of the parties are even on a simplex whose
total Λ is the budget that makes the count its leading term: in d parties D_d(N) = N Λ^(d−1)/(d−1)! to first order.
In 2D, D₂(N) = N(L + 2γ − 1) gives Λ = L + 2γ − 1 and the quartile ½Λ/L, HTS run 2's exact result; for coprime pairs
the count's extra −2ζ′(2)/ζ(2) gives run 2's c₁. In 3D, P₂(L) = L²/2 + (3γ − 1)L + … gives Λ = L + 3γ − 1, and the
pair's upper quartile of ln(b/a)/ln N is q₀Λ/L, q₀ = 1 − 1/√2. Run 1's heuristic gave each logarithm 2D's −½ and so
used 3γ − 3/2 in place of 3γ − 1; the −½ is the floor's, and the floor enters the count once.

For primitive triples two forms:
- (A) linear: Λ = L + 3γ − 1 − 3ζ′(3)/ζ(3) = L + 1.226115;
- (B) the Möbius mixture: primitive = Σ_e μ(e) [all triples at N/e³], each piece even on its own simplex
  (Λ_e = ln(N/e³) + 3γ − 1, weight N/e³ · P₂(ln(N/e³))), the quartile solved numerically. (A) is (B)'s first order.

Calibration on run 1 (read before this plan): the misfit of observed minus predicted at N = 10⁵ to 10⁸ was −5.5, −5.8,
−4.4, −3.1·10⁻⁴ for all triples against (A); −4.4, −3.2, −2.3, −1.8·10⁻³ for primitive against (A); and −6.9, −5.4,
−3.7, −3.2·10⁻⁴ for primitive against (B). So (B) brings the primitive into line with all triples, and what is left
is small, negative and shrinking for both.

**Predicted values** (upper quartile of ln(b/a)/ln N):

| N | all triples, (A) | primitive, (A) | primitive, (B) |
| --- | --- | --- | --- |
| 3·10⁸ | 0.303872 | 0.311291 | 0.309941 |
| 10⁹ | 0.303234 | 0.310223 | 0.309020 |

**The route.** `runs/htt/htt.py` unchanged in its counting, called as `product((3*10**8, 10**9))`, with the run-2
predictions added to its verdict lines (`runs/htt/htt2.py`, a wrapper). Expected time about 45 minutes.

**Predictions:**
- **H8 (all triples, the budget).** At N = 3·10⁸ and 10⁹ the upper quartile within 4·10⁻⁴ of (A), below it, and the
  misfit at 10⁹ no larger in size than at 10⁸ (3.1·10⁻⁴).
- **H9 (primitive, the mixture).** At both sizes within 4·10⁻⁴ of (B), below it.
- **H10 (the linear form is not enough for primitive triples at these sizes).** At both sizes the primitive quartile
  more than 1·10⁻³ below (A).
- **H11 (the count).** All and primitive within 2·10⁻⁶ of Piltz's form at 3·10⁸ and 1·10⁻⁶ at 10⁹.

**Reported, not predicted:** the median of ln a/ln N (run 1 showed it below q₀ and rising; the effective-budget
picture, with an even shift, puts it near 0.291 at 10⁸ against 0.274 observed, so the axis rows hold ln a's median
down and the principle is not claimed for it); the misfits' rate; the joint total variation; the time.

**Kills:**
- **HK8:** an all-triples quartile more than 4·10⁻⁴ from (A), or above it, or its misfit at 10⁹ larger than 3.1·10⁻⁴.
- **HK9:** a primitive quartile more than 4·10⁻⁴ from (B), or above it.
- **HK10:** a primitive quartile within 1·10⁻³ of (A).
- **HK11:** a count off Piltz's form by more than the bound named.

**What it would show.** If H8 and H9 hold: the first-order term of the product's law in three parties is the count's,
c = 3γ − 1, and lowest terms enter through the Möbius mixture whole, not through a single shift; the same principle
gives the 2D results exactly. Still a reproduction in kind: Dirichlet and Piltz count these; what was not found stated
is the pair's quartile under the product in three parties, with its first-order term from the count.

### Run 2 (18 December 2026, Tom: "run htt run 2")

`runs/htt/htt2.py` (sha256 `e83b1075c1e61172…`), counting by `htt.py`'s product() unchanged (`ed98c45e0aa3d918…`;
a switch added to skip run 1's verdicts), output `run2.txt` (`0cc54fbd0fbe7012…`), 2,157 s. A first launch was
stopped before it printed anything (a syntax check that imported the script ran it); nothing was read from it.

**H8, H9, H10 and H11 held.**

| N | all, observed | (A) | misfit | primitive, observed | (B) | misfit | primitive against (A) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3·10⁸ | 0.303594 | 0.303872 | −2.78·10⁻⁴ | 0.309671 | 0.309941 | −2.70·10⁻⁴ | −1.62·10⁻³ |
| 10⁹ | 0.302981 | 0.303234 | −2.53·10⁻⁴ | 0.308771 | 0.309020 | −2.49·10⁻⁴ | −1.45·10⁻³ |

- **H8 held:** all triples within 4·10⁻⁴ of q₀(1 + (3γ − 1)/L), below it, the misfit at 10⁹ (2.53·10⁻⁴) below
  10⁸'s (3.1·10⁻⁴).
- **H9 held:** primitive within 4·10⁻⁴ of the Möbius mixture, below it; the two misfits agree to 10⁻⁵ at both sizes.
- **H10 held:** the linear form misses the primitive by 1.6·10⁻³ and 1.5·10⁻³.
- **H11 held:** counts against Piltz's form +4.1·10⁻⁷ and +2.9·10⁻⁷ at 3·10⁸ (6.158·10¹⁰ all, 5.357·10¹⁰ primitive),
  +2.3·10⁻⁷ and +1.5·10⁻⁷ at 10⁹ (2.304·10¹¹ all, 1.999·10¹¹ primitive).

**Reported:** the median of ln a/ln N 0.27515 and 0.27604 (all), 0.27418 and 0.27523 (primitive), still well below
q₀ and rising slowly, so the axis rows hold it down as in run 1; the joint total variation 0.133 and 0.116 (all);
the misfit, about −2.5·10⁻⁴ at 10⁹, common to both and shrinking, is the second order the budget principle leaves out.

**Read:** the product's first-order term in three parties is the count's: the logarithms are even on a simplex of
total ln N + 3γ − 1, and lowest terms enter through the Möbius sum whole. The same principle gives HTS's 2D formulas
exactly. The principle was found by reading run 1 and held blind at sizes never counted.

*Reading restated, 18 December 2026 (R1687; Tom: "keep in mind that cauchy is a density map, the purpose of which to
cull n into k"):* where the runs above call the Cauchy the law the length's count tends to, read it as the density map
every count is laid on, fixed from K; the size declared sets the paint (how the count falls on the map), and the cull at
K = 2, half each side of the corner, is the map's. No number changes.

### Run 3 plan (written 18 December 2026, before run 3; Tom: "but do you notice that more h means less v.   it must be a relation space.", then "yes, plan htt run 3 and fix the wording")

*Predictions written before any count of the statistic below, at any size; runs 1 and 2 never computed it. Computed by
`runs/htt/predict3.py` (`71886230e3edbd2f…`), output `predict3.txt` (`b56a15343e8dafa2…`), from the harmonic sum, Piltz's
first two terms and the Möbius sum alone; no triple or pair counted. Its numerical piece is checked against the closed
form to ten digits.*

**Why.** Under the product the logarithms share one budget: ln a + ln b + ln c ≤ ln N, the unused part a fourth share.
More of one is less of the others, so the logarithms in shares of ln N are a relation space, and ln N is its total in
the log chart. Runs 1 and 2 read the pair against that whole budget, (ln b − ln a)/ln N, and the third party moved it
(½ to 1 − 1/√2): a share of the whole, not the pair's own relation. The pair's own chord is
r = ln b/(ln a + ln b), with r and 1 − r summing to 1 whatever the third party does.

**Leading order.** The logarithms are even on a simplex (the unused budget a part), and there a pair's share of its own
total is even on [0, 1] and independent of the other parts (the Dirichlet law's aggregation property, classical). So r
is even in two parties (ab ≤ N) and in three (abc ≤ N): quartiles ¼ and ¾. The third party does not move the pair read
on its own chord.

**First order, a mass model.** (1) Weighted 1/a, the logarithm of a whole number carries du + γδ₀ (the harmonic sum
ln x + γ): the rows a = 1 and b = 1 put a lump γ at r = 1 and r = 0 (at scale ln N the rows a = 2, 3, … sit there too).
(2) The floors of the count, Σ{N/(ab)}, take (1 − γ) per unit of the hypotenuse in three parties and 1 in two (fixed by
Piltz's and Dirichlet's second terms); they sit where ab is near N, where r runs evenly, so they are spread evenly in r.
In three parties: interior L²/2 − (1 − γ)L, lumps γL at each end, total L²/2 + (3γ − 1)L (Piltz). In two: interior
L − 1, lumps γ at each end, total L + 2γ − 1 (Dirichlet). L = ln N. Then
- 3D, all triples: q₁ = (L − 2γ − 2)/(4(L − 2 + 2γ)) = ¼ − γ/L + O(1/L²);
- 2D, all pairs: q₁ = ¼ − γ/(2(L − 1)) = ¼ − γ/(2L) + O(1/L²) (the same as an exact count of Σ_a min(⌊a^k⌋, ⌊N/a⌋) gives);
- 3D, lowest terms: the Möbius mixture Σ_e μ(e)[the model at N/e³, ln a and ln b shifted by ln e], solved numerically.

So the third party leaves the pair's chord even and only doubles the lumps of the end rows: γ/L against γ/(2L).
The pair (a, b) = (1, 1) has no r and is left out (2/L² of the triples, below the order modelled).

**Predicted lower quartiles** (upper = 1 − lower):

| N | 3D all, model | 2D all, model | 3D lowest terms, mixture | band 2/L² |
| --- | --- | --- | --- | --- |
| 10⁶ | 0.205496 | 0.227480 | 0.193749 | 0.0105 |
| 10⁷ | 0.212206 | 0.230910 | 0.202154 | 0.0077 |
| 10⁸ | 0.217157 | 0.233433 | 0.208363 | 0.0059 |
| 10⁹ | 0.220962 | 0.235367 | 0.213141 | 0.0047 |

**The band.** The count is exact, not a draw (R1668 does not apply): the misfit is the model's dropped terms, of order
1 in mass against L² (3D) or L (2D), so O(1/L²) in q₁. The two first-order forms of the 2D quartile differ by about
0.29/L²; the band 2/L² is about seven times that. At 10⁹ it is smaller than the gap the model puts between three
parties and two (0.0144) and than the first-order term itself (0.029 in 3D).

**The route.** `runs/htt/htt3.py`: `htt.py`'s product enumeration (pairs (a, b), each weighted ⌊M/(ab)⌋ for c, the
Möbius sum over e for lowest terms, ln a and ln b shifted by ln e), histogramming r in 2²⁰ bins; the 2D pairs are the
e = 1 loop's pairs with weight 1. N = 10⁶, 10⁷, 10⁸, 10⁹. Expected time about 35 minutes.

**Predictions:**
- **H12 (the cull).** For all three series at every N, q₁ + q₃ = 1 to one bin, and the median is ½ to one bin (the
  swap a ↔ b sends r to 1 − r).
- **H13 (the third party does not move the pair on its own chord).** The 3D and 2D lower quartiles each below ¼ and
  rising with N at all four sizes; at 10⁹ they differ by less than 0.02 (runs 1 and 2's statistic: 0.20 at 10⁸).
- **H14 (first order, all).** 3D all and 2D within 2/L² of their models at all four sizes; at 10⁹ the 3D quartile
  below the 2D by at least 0.0094 (the model's gap less the band).
- **H15 (lowest terms).** Within 2/L² of the mixture at all four sizes, and below the all-triples quartile at every N.

**Reported, not predicted:** the misfits' sign and rate; the median of ln a/ln N, for comparison with run 2; the time.

**Kills:**
- **HK12:** a quartile pair off 1 by more than one bin, or a median off ½ by more than one bin.
- **HK13:** a quartile at or above ¼, or not rising with N, or a 3D–2D gap at 10⁹ of 0.02 or more.
- **HK14:** a 3D all or 2D quartile more than 2/L² from its model, or a 3D–2D gap at 10⁹ under 0.0094.
- **HK15:** a lowest-terms quartile more than 2/L² from the mixture, or at or above the all-triples quartile.

**What it would show.** If H13 and H14 hold: under the product the parties' logarithms are a relation space whose total
is ln N; a pair read on its own chord is the same alone or inside the triple, and what the third party moved in runs 1
and 2 was the pair's share of the whole budget, a reading the double vantage makes by scaling to the whole. What the
third party changes at first order is the discrete side only: the rows a = 1 and b = 1, twice as heavy among three as
among two. A reproduction in kind (Dirichlet's aggregation, the harmonic sum, Piltz, Möbius); whether r's quartile
under the product is stated anywhere was not searched.

### Run 3 withdrawn (18 Dec 2026)

Run 3 is not to be run (R1690, R1692; Tom: "relation spaces are very rare, only one has been identified so far", "yes,
h and v"). Its plan read the product's cutoff on the logarithms, ln a + ln b + ln c at most ln N, as a relation space
with total ln N. It is not one: a, b and c are independent amounts, each had without the others, and the cap is declared
on them, buckets with a lid (R1681). The statistic r = ln b/(ln a + ln b) is a bucket share. The plan and its
predictions stay above as written; the papers' and essays' "predicted not to move (HTT run 3, planned)" are taken out.
