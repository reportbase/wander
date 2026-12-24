# EUC: Euclid's fold, the cycle that ends on a fraction

*Plan, predictions and kills written 18 December 2026, before the run's script (Claude; Tom: "read the paper and pick
an issue related to the information theory or number theory", then "yes, write the EUC plan and run it"). The code was
checked free first (no `plans/euc-plan.md`, no `runs/euc/`, no EUC in SPN). Nothing above the "Runs" line is edited
after a run.*

*Declared beforehand, so the predictions are read fairly.* A quick check in the session that proposed this plan (not
recorded as a run) saw:
- every fraction b/a in lowest terms with a, b < 60 (2,171 of them) reach the corner under the fold below, its kept
  bits written back to the fraction exactly, and the fold commute with the exchange on each. E1 is therefore not blind
  below 60;
- the mean length of the kept word over the fractions with a + b ≤ N: 15.451, 33.751, 44.771 at N = 100, 1,000, 3,000,
  and the mean number of division steps of Euclid's algorithm on (a, b): 3.924, 5.868, 6.793. E2's formula is fitted to
  these; its values at N = 10⁴ and 3·10⁴ are blind;
- BIT's limit 0.0310378 bits equal to (4G/π − ln π)/ln 2 to 30 digits (G Catalan's constant). E0 is not blind.

Everything else (E3 to E8) was worked out on paper, below, and not computed.

## The question

*Reads and Writes* holds two facts side by side without joining them. In §5 and §15 the handover, the doubling
D(s) = 2s/(1 − s²) below the corner and (s² − 1)/(2s) above it, writes one fair bit a pass, and the Cauchy is the one
law it keeps with a whole bit a pass (CBU, OBP; Parry 1964; Zdunik 1990). In §11 the same handover never closes on a
fraction: from a rational slope other than home and the corner it neither cycles nor reaches the corner, and the
denominator's digits double each pass (CHS; Niven). So the cycle that is fair on the continuum is endless on every
fraction, and the fractions (HTS's N points, a count laid on the relation space) have no cycle of their own in the
paper.

Number theory has one. Euclid's algorithm, in its oldest form, takes the smaller of two counts from the larger. On the
slope s = b/a that is a fold with the exchange:

  E(s) = s/(1 − s) below the corner (the counts (a, b) become (a − b, b)),
  E(s) = s − 1 above it (the counts become (a, b − a)),

and the corner, the pair (1, 1), is where it stops. Like the doubling it is rational, has no root and no π, takes each
side of the corner onto the whole of the relation space, and keeps one bit a pass: which side of the corner.

The question: set beside the doubling, what does Euclid's fold keep and what does it lack? Does it end on every
fraction, with the kept bits the fraction itself? What law does it keep, and has that law a total? Under what law are
its bits fair, and has that law a heat? And is each of HTS's four paints (the length's, the sum's, the larger's, the
product's) the kept law of a fold of this kind?

## Worked out before the run

- **The fold on the counts.** With gcd(a, b) = 1 the subtractions reach (1, 1) and no further, in as many passes as the
  partial quotients of b/a add up to, less one (the subtractive algorithm). The bits kept, 0 below the corner and 1
  above, are the fraction's path in the Stern–Brocot tree (Stern 1858; Brocot 1861): written back from the corner by
  the inverse branches s ↦ s/(1 + s) (bit 0) and s ↦ s + 1 (bit 1) they give b/a exactly. The exchange swaps the two
  branches, so the word of a/b is the word of b/a with every bit turned over.
- **The map that carries it to the doubling.** Both folds take each side of the corner onto the whole, the right way
  round, so they are one map in two charts, as CHS's three were. The doubling's chart is the turn's share,
  (2/π)·arctan s (the double vantage's writing). Euclid's is g(s) = ?(s/(1 + s)), Minkowski's question-mark function
  on the chord: ?(x/(1 + x)) = ?(x)/2 and ?(1/(2 − x)) = (1 + ?(x))/2 are the two inverse branches in the chord's
  coordinate x = s/(1 + s). So the kept word b₁…bₙ of a fraction, read as the binary number 0.b₁…bₙ1, is ?(b/(a + b)),
  a dyadic fraction; the turn's share of a rational slope is rational only at home and the corner (Niven).
- **The kept law, and its total.** A density ρ is kept when ρ(y) = ρ(x₁)/E′(x₁) + ρ(x₂)/E′(x₂) over the two preimages
  of y. For E they are x₁ = y/(1 + y) with E′ = (1 + y)², and x₂ = y + 1 with E′ = 1. With ρ = 1/s:
  (1 + y)/y · 1/(1 + y)² + 1/(1 + y) = 1/y. So Euclid's fold keeps ds/s: the ray's dx/x, flat in ln s, HTS's fourth
  paint (the product's), with no total at either end. It is the only kept law with a density (the Farey map's, classical;
  Parry 1962, Thaler 1983).
- **A family between the chord's fold and Euclid's.** Put a factor λ on the fold: E_λ(s) = λs/(1 − s) below the corner
  and (s − 1)/λ above. It still commutes with the exchange. With c = λ − 1 its kept density is
  1/((s + c)(1 + cs)): the preimages are y/(λ + y), with E′ = (λ + y)²/λ, and λy + 1, with E′ = 1/λ, and the two terms
  come to 1/(λ(y + c)(1 + y)) + 1/(λ(1 + y)(1 + cy)) = 1/((y + c)(1 + cy)). At λ = 2 that is ds/(1 + s)², the sum's
  paint, even on the chord, and E₂ is the chord's fold of §2 (the tent on the chord with its upper side kept the right
  way round: the same slots, the same kept law, a whole bit a pass). At λ = 1 it is ds/s and the fold is Euclid's. So
  Euclid's fold is the chord's fold with its factor 2 taken out. The total is 2 ln(1/c)/(1 − c²): 1 at c = 1, and
  without bound, as 2 ln(1/c), when the factor goes to 1.
- **The entropy a pass along the family** (Rokhlin's formula; the ln λ of the two sides cancels, each side holding half
  the kept law): h(c) = I(c)/total(c), I(c) = ∫₀¹ −2 ln(1 − s) ds/((s + c)(1 + cs)). At c = 1, by parts,
  I = ∫₀¹ ds/(1 + s) = ln 2: one bit. At c → 0, I → ∫₀¹ −2 ln(1 − s) ds/s = π²/3. So h(c) ≈ π²/(6 ln(1/c)): the bit a
  pass goes to nothing as the total goes to infinity, their product tending to π²/3.
- **The square's fold.** The larger's paint (the line: ds below the corner, ds/s² above) is kept by the doubling carried
  through its own share: Q(s) = 2s for s ≤ ½, 1/(2(1 − s)) for ½ ≤ s < 1, and above the corner 1/Q(1/s). Checked on
  paper at y < 1 (½ + ½) and y > 1 (1/(2y²) twice). Four pieces, a break inside each side: a fold, but not one map on
  each side.
- **Where the heat goes with no total** (Thaler's theorem for a map with neutral fixed points): a law with a total,
  passed through E, has density near (1/s)/(2 ln n) over the middle after n passes, the rest gone toward home and the
  horizon. So the heat in the middle half, ½ ≤ s ≤ 2, falls as about ln 2/(ln n + c). By hand from Bayes–Laplace
  (ds/(1 + s)²): 1/3 at n = 0; 0.3000 at n = 1 (density 1/(1 + 2t)² + 1/(2 + t)²); 0.2786 at n = 2. Under the doubling
  the same heat goes to the Cauchy's, (2/π)·arctan(3/4) = 0.409666, about fourfold nearer a pass (OBP's sixteenfold in
  relative entropy).
- **What n of Euclid's bits hold under a law with a heat.** The 2ⁿ slots cut by the corner's preimages have fraction
  ends, adjacent in the Stern–Brocot tree: b₂a₁ − b₁a₂ = 1. Under Bayes–Laplace a slot's heat is its length on the
  chord, 1/((a₁ + b₁)(a₂ + b₂)); under the Cauchy it is (2/π)·arctan(1/(a₁a₂ + b₁b₂)), by tangent subtraction. The
  first bit is fair under both (the exchange). By hand under Bayes–Laplace the second bit holds h₂(1/3) = 0.918296 and
  the third (2/3)·h₂(1/4) + (1/3)·h₂(2/5) = 0.864502; under the Cauchy 0.9763 and 0.9189. For large n a typical slope
  has used about n ln 2/ln n partial quotients (Khinchin), each worth π²/(6 ln 2) nats (Lévy), so the n-th bit holds
  about (π²/(6 ln 2))·(1 − 1/ln n)/ln n bits: 0.51 at n = 24, an asymptote known to be slow. The shortfall n − Hₙ then
  grows without bound, where the doubling's stops at the law's lean (0.0323 bits for Bayes–Laplace).
- **The slots' heat.** The widest slots are the end ones, (0, 1/n) and (n, ∞), a₁a₂ + b₁b₂ = n; the narrowest should
  be the two alternating words', between ratios of neighbouring Fibonacci numbers, a₁a₂ + b₁b₂ = F₂ₙ (3 at n = 2, 8 at
  n = 3, by hand). Under the doubling every slot holds the same heat, and under Bayes–Laplace its slots lie within a
  factor 2 of each other (the chord's density against the Cauchy's lies between π/4 and π/2).
- **The record's length.** The mean of the kept word's length over fractions of size up to N is (6/π²)·ln²N to leading
  order (Yao and Knuth 1975), and the mean number of its runs, the partial quotients, (12 ln 2/π²)·ln N (Heilbronn
  1969; Dixon 1970). Naming one of the fractions with a + b ≤ N takes log₂ of their number, about 2 log₂N − 1.72 bits.

## Known beforehand

- Euclid, *Elements* VII.1–2 (the subtractive algorithm); the Stern–Brocot tree (Stern 1858; Brocot 1861); the Farey
  map and its kept dx/x (Parry 1962; Thaler 1983: the heat of a map with neutral fixed points); Minkowski's
  question-mark function (1904), singular (Denjoy 1938; Salem 1943), the distribution function of the Farey map's law
  of maximal entropy, ln 2 a pass (Kinney 1960; Kesseböhmer and Stratmann 2008); the Gauss map's entropy π²/(6 ln 2)
  (Lévy 1929; Rokhlin 1961); Khinchin (1935) on the sum of partial quotients; Yao and Knuth (1975), Heilbronn (1969),
  Dixon (1970) on the algorithm's length.
- The family between the tent map and the Farey map: Giampieri and Isola (2005), (2 − r)x/(1 − rx) on the chord's
  lower half, with a kept density for r < 1 and none with a total at r = 1. Their upper branch is the tent's
  reflection; here it is the exchange's twin of the lower one, and the kept density was worked out above for that
  form. A reproduction of theirs in another dress.
- The series': CBU and OBP (the doubling's kept law, its bit a pass, the rivals' lean), CHS (no fraction cycles under
  the doubling; the digits double), BIT (the chord's slots), HTS (the four paints; the product's dx/x with no total),
  R1686 (adding gives the even law, scaling dx/x; the tent on the chord gives Bayes–Laplace a whole bit), R1607 (a
  total is declared or counted), the information note (`plans/information-theory.md`, Parts C and D).
- draw's labs: searched (`papers/labs.md` and `labs/`) for continued fractions, the Farey map, the Stern–Brocot tree
  and Euclid's algorithm; nothing on them.
- So every piece is classical and the run is a reproduction whichever way it falls (R1598). What is asked is whether
  the pieces assemble as the last section says.

## The route

`runs/euc/euc.py`: integers and Python fractions for every identity; numpy int64 for the slots' ends, float64 for
their heats and entropies; mpmath at 40 digits for E0 and E8.
- E1, E3: every coprime pair with a + b ≤ 1,000 (E1) and ≤ 300 (E3), in integers and fractions.
- E2: the Stern–Brocot tree walked level by level from (1, 1), every node with a + b ≤ N, N = 10⁴ and 3·10⁴: the
  node's depth is its word's length, and its runs are counted as it is made.
- E4: 200 rational y between 1/50 and 50, the transfer identity in fractions for each fold and its law.
- E5 to E7: the 2ⁿ slots' ends by the mediant, level by level, n to 20 (E5) and 24 (E6, E7; the half below the corner,
  the other by the exchange).
- E8: mpmath quadrature.

## Predictions (committed before the script)

- **E0. BIT's limit in closed form** (not blind). ∫₀¹ p log₂ p da, p = (2/π)/(a² + b²), equals (4G/π − ln π)/ln 2 to
  30 digits. Kill: it differs.
- **E1. The fold ends on every fraction, and the kept bits are the fraction.** For every coprime pair with
  a + b ≤ 1,000: the corner is reached; the passes number the partial quotients' sum less one; the bits written back
  give b/a exactly; the word of a/b is the word of b/a turned over. Kill: one failure.
- **E2. The record is long.** Over the coprime pairs with a + b ≤ N, the mean word length is
  (6/π²)·ln²N + 0.953 ln N − 1.833 (the last two terms fitted to the three sizes seen): 58.51 at N = 10⁴ and 72.60 at
  3·10⁴, within 0.25 and 0.40. The mean number of runs is (12 ln 2/π²)·ln N − 0.454 (the division steps seen, less the
  half step a pair with b > a adds): 7.308 and 8.234, within 0.01. The word's mean length over log₂ of the number of
  fractions rises with N and passes 2.3 at N = 10⁴. Kill: a mean outside its tolerance, or the ratio not rising.
- **E3. Minkowski's map carries Euclid's fold to the doubling.** For every coprime pair with a + b ≤ 300 the kept word
  read as 0.b₁…bₙ1 in binary equals ?(b/(a + b)), computed apart from the fold by the series
  2·Σ(−1)^(k+1)·2^−(a₁+…+a_k) over the partial quotients of b/(a + b), in fractions. Kill: one mismatch.
- **E4. Each paint is a fold's kept law.** At 200 rational y, in fractions: the doubling keeps ds/(1 + s²); E_λ keeps
  ds/((s + c)(1 + cs)), c = λ − 1, at λ = 3, 2, 3/2, 5/4, 9/8, with λ = 2 the sum's ds/(1 + s)²; the square's fold Q
  keeps the line's law; Euclid's fold keeps ds/s, and of ds/s^p at p = 0, 1, 2 only p = 1 (the other two fail at every
  y). Kill: an identity fails, or p = 0 or 2 holds at some y.
- **E5. With no total the heat drains to the ends.** From Bayes–Laplace and from the Cauchy, the heat in ½ ≤ s ≤ 2
  after n passes of Euclid's fold falls at every pass, n = 0 to 20; from Bayes–Laplace it is 1/3, 0.3000, 0.2786 at
  n = 0, 1, 2; at n = 20 it lies in [0.11, 0.22] from both starts, the two within 0.02 of each other. Under the
  doubling from Bayes–Laplace it is within 10⁻⁵ of 0.409666 by n = 12. Kill: a rise, a value outside its band, or the
  doubling's outside 10⁻⁵.
- **E6. Euclid's bits are not fair under a law with a heat.** The n-th bit's share of the record, ΔHₙ = Hₙ − Hₙ₋₁,
  under Bayes–Laplace and under the Cauchy: 1 at n = 1 under both; 0.918296 and 0.864502 at n = 2, 3 under
  Bayes–Laplace, 0.9763 and 0.9189 under the Cauchy; falling at every n to 24; at n = 24 under Bayes–Laplace in
  [0.40, 0.75]; the Cauchy's above Bayes–Laplace's at every n ≥ 2 (less of its heat lies at the ends, where the runs
  are long) and within 0.1 of it for n ≥ 6. The shortfall 24 − H₂₄ under Bayes–Laplace lies in [4, 10] bits and is
  still rising, against the doubling's 0.0323 in all. Reported, not a kill: ΔHₙ·ln n against π²/(6 ln 2) = 2.373.
  Kill: a rise, a hand value off by 10⁻⁴, a band missed, or the Cauchy's below Bayes–Laplace's.
- **E7. The slots' heat is spread as far as fractions allow.** For n = 2 to 24, among the 2ⁿ slots of Euclid's fold
  the least a₁a₂ + b₁b₂ is n (the two end slots, heat (2/π)·arctan(1/n)) and the greatest is F₂ₙ (the two alternating
  words, heat (2/π)·arctan(1/F₂ₙ)), in integers. Under Bayes–Laplace the doubling's 2¹² slots lie within a factor 2
  of each other, the factor above 1.9. Kill: a slot beyond either end, or the doubling's factor outside (1.9, 2].
- **E8. Along the family the bit a pass goes as the total comes.** total(c) = 2 ln(1/c)/(1 − c²) against quadrature at
  c = ½, ¼, 1/16, to 10⁻²⁰; h(1) = ln 2 to 10⁻²⁰; h(c) falls as c falls through 1, ½, ¼, 1/8, 1/16;
  h(c)·ln(1/c)/(π²/6) is within 2%, 10⁻⁴ and 10⁻⁸ of 1 at c = 2⁻¹⁰, 2⁻²⁰, 2⁻⁴⁰. Kill: any outside.
- **E9. (The reading; no number of its own.)** If E1 to E8 hold, the two π-free folds part as follows.

  | | the doubling, s ⊕ s | Euclid's fold |
  | --- | --- | --- |
  | what a pass does | composes the slope with itself (a turn) | takes the smaller count from the larger (adding, and its exchange twin) |
  | kept law with a density | the Cauchy, ds/(1 + s²) | ds/s |
  | its total | π/2, declared | none |
  | a whole bit a pass | under the kept law itself | only under Minkowski's law, which has no density |
  | on a fraction | never ends; the digits double (CHS) | ends at the corner; the bits are the fraction |
  | its chart to binary | the turn's share; rational only at home and the corner | ?(b/(a + b)); every fraction a dyadic one |

  Read in the series' terms: Euclid's fold works on the counts, and what it finds at its end is their common unit
  (the gcd, 1 for a slope): it is counting, a writer's act, and a counted total is reached in finitely many steps
  (R1607). The doubling works on the relation and needs no count; its total is the declared one. A heat, a total and a
  whole bit a pass come together only for the doubling of the two; an end on every fraction is Euclid's alone. And the
  four paints of HTS are the kept laws of four folds with the exchange: the length's of the composition, the sum's of
  the chord's fold, the larger's of the square's (four pieces), the product's of Euclid's, the chord's fold with its
  factor 2 taken out. The reading fails if E1, E4, E6 or E8 is killed.

## What is not claimed

- No new mathematics. Each piece is in "Known beforehand"; the family's exchange-twin form and its density are a
  short computation on Giampieri and Isola's.
- Nothing about observation or physics: this is arithmetic on the relation space and on counts.
- That the Cauchy is forced. The doubling carries the premise (R1686), and E_λ at λ = 2 has a whole bit a pass too; the
  run only places Euclid's fold beside them.

## Runs

### Run 1 (18 Dec 2026; `python3 runs/euc/euc.py`, output `runs/euc/run1.txt`, 19 s; the first and only attempt)

Nothing killed.

- **E0 held** (not blind): the integral and (4G/π − ln π)/ln 2 agree to 10⁻⁴⁰: 0.031037751977142145735418425401.
- **E1 held**: 304,191 coprime pairs with a + b ≤ 1,000; every one reaches the corner, in the partial quotients' sum
  less one passes; every word written back gives the fraction; the exchange's word is the word turned over. The
  longest word, 998 bits, is 1/999's.
- **E2 held**: mean word 58.535 at N = 10⁴ (predicted 58.51 ± 0.25) and 72.632 at 3·10⁴ (72.60 ± 0.40), over
  30,397,485 and 273,571,773 fractions; mean runs 7.3079 and 8.2337 (7.308 and 8.234, ± 0.01). The word's length over
  log₂ of the number of fractions: 1.335, 1.853, 2.094, 2.355, 2.591 at N = 100 to 3·10⁴. The three sizes seen
  beforehand came out as seen (15.451, 33.751, 44.771), by a different method (the tree walked from the corner).
- **E3 held**: 27,397 fractions with a + b ≤ 300; the word read as 0.b₁…bₙ1 is ?(b/(a + b)) for every one, and
  g(E(s)) = 2g(s) mod 1.
- **E4 held**: every transfer identity exact at 200 rational points: the doubling and ds/(1 + s²) (at y = D(t), t
  rational, so that both preimages are fractions); E_λ and ds/((s + c)(1 + cs)) at λ = 3, 2, 3/2, 5/4, 9/8 and 1; the
  square's fold and the line's law; Euclid's fold keeps ds/s at all 200 and ds, ds/s² at none.
- **E5 held**: the heat in ½ ≤ s ≤ 2 falls at every pass from both starts; from Bayes–Laplace 0.333333, 0.300000,
  0.278571 at n = 0, 1, 2 and 0.1851 at n = 20; from the Cauchy 0.409666 to 0.1874; the two 0.0022 apart at n = 20.
  Under the doubling Bayes–Laplace's is within 8·10⁻⁹ of 0.409666 at n = 12.
- **E6 held**: the n-th bit holds 1, 0.918296, 0.864502, … 0.595957 at n = 24 under Bayes–Laplace and 1, 0.976325,
  0.918848, … 0.601515 under the Cauchy, falling at every n, the Cauchy's above at every n ≥ 2 and within 0.029 from
  n = 6. The shortfall at n = 24: 7.032 bits (Bayes–Laplace), 6.607 (the Cauchy), rising about 0.4 a pass. The
  doubling's slots under Bayes–Laplace: 0.03229. Reported: ΔHₙ·ln n = 1.894 at n = 24 against the asymptote 2.373,
  still climbing (1.61 at n = 10, 1.85 at n = 20).
- **E7 held**: for n = 2 to 24 the least a₁a₂ + b₁b₂ is n, in one slot of the half below the corner (the end slot),
  and the greatest F₂ₙ, in one slot, the alternating word's. At n = 24 the end slot holds 0.0265 of the heat and the
  alternating one 1.3·10⁻¹⁰: 2.0·10⁸ to 1. The doubling's 2¹² slots under Bayes–Laplace lie within a factor 1.99923.
- **E8 held**: the total's closed form against quadrature below 10⁻⁴⁰ at c = ½, ¼, 1/16; h(1) = ln 2 to 10⁻⁴⁰; h(c)
  in bits 1, 0.9721, 0.8989, 0.8030, 0.7044 at c = 1, ½, ¼, 1/8, 1/16; h·ln(1/c)/(π²/6) = 1 − 5.3·10⁻³, 1 − 9.2·10⁻⁶,
  1 − 1.6·10⁻¹¹ at c = 2⁻¹⁰, 2⁻²⁰, 2⁻⁴⁰.
- **E9**, the reading, stands as written: none of E1, E4, E6, E8 was killed.

Post hoc, read off the output and not predicted: ln 2 over the middle heat, less ln n, is still falling at n = 20
(2.31, 1.00, 0.75 at n = 1, 9, 20), so Thaler's constant is not reached there; the fitted lower terms of E2's word
length held to 0.02 and 0.03 at the two blind sizes.

What the run does not show: that no other law with a density is kept by Euclid's fold (cited, Parry and Thaler; the
run checked three powers), and that Minkowski's law has no density (cited, Salem; the run shows the slots' heats
2·10⁸ to 1 apart at n = 24 and the bits' holding falling, which is what a singular law looks like at finite depth).

Account: *Reads and Writes* §15 ("The fold that ends on a fraction"), a clause in §11 and E0's closed form in §3; the
runs file §75; SPN "EUC run 1".

*24 December 2026, the references checked (`plans/references-check.md`).* That Minkowski's law has no density is
Denjoy's (1932, 1938) before it is Salem's; the map is Daniels's as well as Parry's, both of 1962. Giampieri and Isola's
family is this one exactly, their r being 2 − λ (`runs/euc/family.py`, 4,000 cases in fractions, none unlike).
