# A prime share is one relation

23 December 2026. Tom: "the prime shares might come from the one relation"; "is this known, we provide context where
primes are made"; "yes, search for it"; "yes". R1775, in *Reads and Writes* §6a.

## The check

`runs/prime-share/check.py`, exact, about 40 s (part 4 tries every divisor).

1. (a, b) related to its exchange (b, a) is (0, a² + b²): 39,601 of 39,601 pairs below 200.
2. Below 10⁵: 2 from (1, 1) only; each of the 4,783 primes 4k + 1 from exactly one relation in lowest terms with
   b < a; none of the 4,808 primes 4k + 3 from any.
3. The two prime shares of p are b/a and a/b, one relation read from either end.
4. A relation in lowest terms is two composed, neither an exact point, exactly when a² + b² with its 2s out is not a
   prime: 8,706 agree, none disagree (a, b below 120). A first version that searched compositions within a bound
   disagreed 36 times; the bound was the fault, and the direct test replaced it.

## Searches

Four web searches, 23 December 2026:

- Gaussian primes as rotation angles of rational slope, composition and irreducibility.
- The norm as a number times its reflection, and the primes.
- Gaussian primes, rational rotations and unique factorization of angles.
- Eckert's group of primitive Pythagorean triangles.

Found, all classical: the norm z·z̄ = a² + b²; a + bi prime exactly when a² + b² is prime; 4k + 1 split, 2 ramified,
4k + 3 inert (Fermat; Gauss 1832). Eckert 1984 (*Mathematics Magazine* 57, 22–27): the primitive Pythagorean
triangles, as points on the unit circle, are a free abelian group with one generator for each prime 4k + 1, the
operation adding angles mod π/2; known from consistent secondary descriptions (*Fibonacci Quarterly* 27.5, 1989;
Krylov and Kulzer, arXiv:1107.2860; a 2024 review, arXiv:2403.17966), the paper not opened. Eckert's angle is the
doubled one, the point on the circle; §6a's is the share. Tan 1996, already cited, gives the group of rational points.
Rudnick and Waxman attach to each p = a² + b² the angle with tangent b/a, the prime share. An *American Mathematical
Monthly* paper (2023), "Pythagorean Triples, Complex Numbers, Abelian Groups and Prime Numbers", treats the rational
circle group with the primes 1 mod 4; seen in search snippets only (arxiv.org not reachable from the session).

Not found: a prime as one relation that is not two composed, held against its own mirror; the primes 4k + 3 as lengths
with no share; any tie to reads or orientation. Four searches, so an absence of a match and not a proof.

## Reading

Tom's "where primes are made" was answered: the reading says what a split prime is in the series' terms; which primes
split is decided by whether −1 is a square at p, the arithmetic's and not the relation's. With the thumb at t the same
primes split, as a² + t²b² (R1761).

## Why 3, 7, 11 have no share (R1776)

23 December 2026. Tom: "work on why 3, 7, 11 have no share"; "yes". `runs/prime-share/no-share.py`, exact, about a
second.

1. Share ⇔ quarter turn (x·x = −1 at p) ⇔ 4 | p − 1: 9,591 of 9,591 odd primes below 10⁵ (brute force below 3,000,
   Euler's criterion above). For 3, 7, 11, 19, 23, p − 1 = 2, 6, 10, 18, 22.
2. The prime share b/a taken at p squares to −1, and a/b is the other quarter turn, −x: 4,783 of 4,783.
3. Euclid on (p, x), stopped at the first remainder below √p, gives a, and b follows: 4,783 of 4,783.
4. Relating at p, s ↦ (s + u)/(1 − us) over every u: two shares in place at each of the 29 primes 4k + 1 below 300,
   none at each of the 32 primes 4k + 3.
5. Thumbs t = 2, 3, 5: some a² + t² is a multiple of p exactly when 4 | p − 1, every prime below 2,000 not dividing t.
   This is splitting at p; p = a² + t²b² exactly is another question (17 is not a² + 9b²).

Classical throughout (Euler's criterion; Gauss 1801, primitive roots; Serret 1848, Hermite 1848, Brillhart 1972), so
not searched. The reading: a share is a quarter turn, the horizon is the line's, and a share's two ends are the turn's
two senses (R1770).

## Why the quarter turn is the horizon (R1777)

23 December 2026. Tom: "work on why the quarter turn is the horizon"; "yes". `runs/prime-share/horizon.py`, exact,
under a second.

1. Home related to the horizon again and again: (1, 0), (0, 1), (−1, 0), (0, −1), (1, 0). The nexus with itself is
   (0, 2). Relating multiplies a² + b² (20,000 random pairs). Of the four relations with a² + b² = 1, only (0, ±1)
   square to (−1, 0).
2. On shares the horizon is s ↦ −1/s, its own inverse (1,000 shares): a half turn, the sense forgotten.
3. For each prime 4k + 1 below 10⁴ (609), c + di ↦ c + d·x at p with x = b/a keeps products and sums (30 random pairs
   each), sends (a, b) to 0 and the horizon to x; with −x it sends (a, −b) to 0 and the horizon to −x.
4. The ring of p² places (c + di, c and d taken at p): every nonzero relation invertible at each of the 24 primes
   4k + 3 below 200; exactly 2(p − 1) non-invertible at each of the 21 primes 4k + 1.

Classical (Gauss 1832; Dedekind 1871: the residue rings of Gaussian primes), not searched. The reading: the prime share
is the horizon seen from its prime, its two ends the horizon's two senses (R1770), and the quarter turn a relation's.

## Why the nexus is the eighth turn (R1778)

23 December 2026. Tom: "work on why the nexus is the eighth turn"; "yes". `runs/prime-share/nexus.py`, under a second;
exact but for part 3.

1. Home related to the nexus: (1, 0), (1, 1), (0, 2), (−2, 2), (−4, 0), (−4, −4), (0, −8), (8, −8), (16, 0). No whole
   relation squares to (0, 1). (1, 1)² related with (0, −1) is (2, 0); (1, 1) with (0, −1) is (1, −1).
2. On shares s ↦ (s + 1)/(1 − s) runs 0, 1, ∞, −1, 0: the exact points are the nexus's round.
3. The stage's weight below the nexus is 0.5; relating a share below the nexus by the nexus moves it on by 0.5 of the
   weight, largest miss 2.2e-16 over 10,000 shares (floats).
4. (1 + x)² = 2x at every prime 4k + 1 below 10⁵. 2 a square ⇔ p = 8k ± 1: 9,591 of 9,591 odd primes below 10⁵. A
   turning of order 8 ⇔ 8 | p − 1: 2,261 of 2,261 below 20,000.

Classical (the second supplement, Euler and Gauss 1801; 2 = −i(1 + i)²), not searched. The reading: the nexus as the
stage's middle and as the eighth turn are one fact, and its length is the prime 2; the horizon answers to 4, the nexus
to 8.

## Why 2 is a square at 8k ± 1 (R1779)

23 December 2026. Tom: "work on why 2 is a square at 8k ± 1"; "yes". `runs/prime-share/two.py`, exact, about 3 s.

1. (1, 1)^p + (1, −1)^p, in whole numbers: +2^((p+1)/2) at p = 8k ± 1, −2^((p+1)/2) at 8k ± 3; 999 of 999 odd p
   below 2,000.
2. On the ring of p² places (u + v√n, n a non-square at p), an eighth turn z: (z + 1/z)² = 2; the p-fold keeps z + 1/z
   and carries z to z or 1/z exactly at 8k ± 1, exactly when 2 is a square at p (Euler's criterion): 1,228 of 1,228
   odd primes below 10⁴.
3. At p = 4k + 1, (1 + x)²/x = 2, and x is a square exactly when 2 is, exactly at 8k + 1: 4,783 of 4,783 below 10⁵.
4. Gauss's lemma: of 1 … (p − 1)/2 doubled at p, the number past the middle is even exactly when 2 is a square:
   counted, 2,261 of 2,261 below 20,000; by the closed form (p − 1)/2 − ⌊(p − 1)/4⌋, 9,591 of 9,591 below 10⁵.

Classical (the second supplement, Gauss 1801 art. 112–116; Gauss's lemma, 1808; √2 = ζ₈ + ζ₈⁻¹ and the Frobenius), not
searched. The reading: the line's count of eight turns decides where 2 is a square. A first draft named the lemma's
doubling "the handover"; it is plain doubling at p, and the series' handover was not checked against it.

## Why 2 comes from the nexus (R1781)

23 December 2026. Tom: "work on why 2 comes from the nexus"; "yes". `runs/prime-share/two-nexus.py`, exact, under a
second.

1. (a, b) and (a, −b) agree at 2 for every b from −500 to 500. On the line only the nexus is its own mirror up to a
   turn; none of the relations of length 5, 10, 13, 25 is.
2. Zeros of 1 + s² at p: 2, s = 1 twice; 5, 13, 17, two; 3, 7, 11, none. 1 + s² − (1 + s)² is even for every s from
   −1,000 to 1,000.
3. c + di ↦ c + d at 2 keeps products and sums (20,000 random pairs); nexus and mirror go to 0, horizon and home to 1.
4. Relations in lowest terms with a, b below 300 (54,635): the nexus divides (a, b) exactly when a, b are both odd,
   exactly when a² + b² is even; a² + b² never a multiple of 4.
5. Of the 610 primes below 10⁴ with a relation, the mirror is a turn of the relation only at 2.
6. At 2 the shares are 0, 1, ∞.

Classical (2 ramifies in the Gaussian integers, 2 = −i(1 + i)²), not searched. The reading: 2 is where turning round is
nothing, and the horizon's two senses meet on the nexus. A remark at the time, ruled since as R1782: at 2 the orientation bit of R1770 has nothing to hold.

## Why the orientation has nothing to hold at 2 (R1782)

23 December 2026. Tom: "work on why the orientation has nothing to hold at 2"; "yes".
`runs/prime-share/orientation-two.py`, about 2 s; exact but for part 5.

1. −1 = +1 at 2 only, among primes below 200.
2. The exchange's table [[0, 1], [1, 0]] equals a relating table [[c, −d], [d, c]] at 2 only, with (c, d) = (0, 1).
3. The six invertible 2 × 2 tables at 2 all have det 1. A ring of n places has a reversal j ↦ −j equal to a turn
   j ↦ j + c only for n = 1, 2 (n up to 200).
4. On the shares at p, s ↦ 1/s and s ↦ −1/s agree at 2 and not at 3, 5, 7.
5. A read with two slots (below or above the nexus): the reverse read moves the share to the other slot for 100,000
   of 100,000 random shares (floats).

Classical (characteristic 2), not searched. At an odd prime the orientation is turn against mirror, positivity meaning
nothing there. The prime 2 and K = 2 are kept apart: the two-slot read keeps its orientation, home being marked.

## Why there are four exact points (R1785)

23 December 2026. Tom: "What's next"; "1"; "Add and record". `runs/prime-share/exact-points.py`, exact, about a
second.

1. 4,408 shares b/a in lowest terms, a and |b| up to 60, the horizon included, each related by itself up to 60 times:
   only 0 (at once), ∞ (2 steps), 1 and −1 (4 steps) come home.
2. Comes home ⇔ a² + b² ∈ {1, 2}, every share; every other share has a prime 4k + 1 in its length.
3. 1/2, 2/3, 1/3, 3/4, 5/12: none of the first 60 powers equals the mirror's up to a turn.
4. With relating (a, b)(c, d) = (ac − t²bd, ad + bc), shares up to 30: t² = 1, four exact points; t² = 2, two (0, ∞);
   t² = 3, six (0, ∞, ±1 in 3 steps, ±1/3 in 6).

Classical (Niven 1956, the rational tangents of rational parts of a turn; proved here through Gaussian factoring),
not searched. Steps on shares are half the turns of a relation: 4 steps the eighth turn, 3 the sixth.

## Which thumbs give exact points (R1787)

23 December 2026. Tom: "What's next"; "Thumbs and exact points"; "Add and record". `runs/prime-share/thumbs.py`, exact,
about 40 s.

1. Shares b/a with a, |b| ≤ 40 (1,960 with the horizon), related by themselves under (s + u)/(1 − t²su) up to 30
   times: t² = 1, 4, 1/4, 9/4 four exact points (0, ∞, ±1/t); t² = 3, 12, 27, 1/3, 4/3, 3/4, 1/12 six; t² = 2, 5,
   6, 7, 2/3 two.
2. 225 thumbs t² = p/q (p ≤ 30, q ≤ 12), shares to 24: count 4, 6 or 2 by square class 1, 3 or other, no exception;
   steps home only 1, 2, 3, 4, 6. A first draft mislabelled the turn sizes; k steps on shares is 1/(2k) of a turn of
   a relation.
3. t² and 1/t² share a square class, so the naming a ↔ b keeps the count; t = 1/t only at 1.

Classical (roots of unity in quadratic fields: only Q(i) and Q(√−3) beyond ±1; the crystallographic restriction; Niven
1956), not searched. The reading: four exact points because the thumb is the one the naming leaves alone; six would
need a and b that cannot be named the other way round.

## Why 3 is not counted the way 2 is (R1789)

23 December 2026. Tom: "What next"; "Three and twelfth turn"; "Add and record". `runs/prime-share/three.py`, exact,
under a second.

1. 3 a square at p ⇔ (4 | p − 1) = (3 | p − 1) ⇔ p = 12k ± 1, all 9,590 primes 5 … 99,991: 12k + 1 (2,374) both
   turns, 12k + 5 (2,409) quarter only, 12k + 7 (2,410) sixth only, 12k + 11 (2,397) neither.
2. Relations (a, b), |a|, |b| ≤ 60: 480 have a real 12-fold, and all 480 a real 4-fold (axes and diagonals).
3. In the ring of p² places a twelfth turn z, (z + 1/z)² = 3, kept by the p-fold ⇔ z^p ∈ {z, 1/z} ⇔ p = 12k ± 1,
   all 1,227 primes 5 … 9,973. Reciprocity form (3/p) = (p/3)(−1)^((p−1)/2), no exception.
4. The eighth turns count −1, 2 (8k ± 1) and −2 (8k + 1, 8k + 3), no exception; 3 and −3 need 12.

Classical (Gauss 1801; Q(ζ₁₂) = Q(i, √−3) ∋ √3, not inside any Q(ζ_{2^k})), not searched. The reading: a limit of the
line, which counts the horizon's half of 3 and not the sixth turn's.

## What a relation space needs to count each prime (R1790)

23 December 2026. Tom: "could be the reverse, what relation space is needed to create the primes"; "relation space is
a bit hand wavey, prime are well understood but lack and origin. maybe this is it."; "Add and record".
`runs/prime-share/turns.py`, exact, about a second.

1. g = Σ (a | q) z^a in Z[z]/(1 + z + … + z^(q−1)): g² = ±q (q* = (−1)^((q−1)/2) q) for q = 3, 5, 7, 11, 13.
2. In F_p[z]/(z^q − 1), modulo the all-ones element: g^p = g ⇔ (q* | p) = 1 ⇔ (p | q) = 1, all 1,227 odd primes
   p ≠ q below 10,000, for each q.
3. Relations |a|, |b| ≤ 40: 320 with a real 4q-fold for q = 2, 3, 5, 7, 11, 13, the same 320 each time, all real at
   the 4-fold (axes and diagonals).
4. Least ring of p places holding a q-th turn (7, 11, 29, 23, 53); the edges' polynomial Im((1 + it)^q)/t has constant
   term q and leading term ±1, so Π tan²(kπ/q) = q over k = 1 … (q − 1)/2.

Classical (Gauss sums, Gauss 1811; Eisenstein 1845; Kronecker–Weber), not searched. The reading: the primes' quadratic
laws come from the turns and the turns from relating; counted, not made. Only quadratic laws checked. "Origin" is
Tom's word; the paper says "come from".

## Packaging adds and the cycle multiplies (R1795)

23 December 2026. Tom: "Packaging and the CRT", the first open question of `plans/prime-guidepost.md`; "Add and
record". `runs/prime-share/packaging.py`, exact, about 13 s.

1. The slot of K a share (a, b) is in, counted as the quarter turns passed while (a, b) is related with itself K times
   (each step turns less than a quarter): no disagreement with the angle's slot, 400 relations, K = 2 … 60.
2. In order: read K₁, lay the kept slot out (the K₁-fold, the quarter turns passed turned back), read K₂. Every
   factoring of K = 4 … 60 in both orders, 56,800 reads, none wrong. (7, 5) at 6 is slot 2, recorded (0, 2) read 2 then
   3 and (1, 0) read 3 then 2.
3. In no order: K₁ slots of the K₂-fold and K₂ slots of the K₁-fold give the slot's remainders always (74 factorings),
   and the slot itself exactly when gcd(K₁, K₂) = 1 (4 = 2 × 2, 8 = 2 × 4, 12 = 2 × 6 not; 6, 12 = 3 × 4, 30 yes).
4. Each prime-power part of K = 2 … 60, read of the rest's fold, gives the slot back one way; 4, 8, 9, 16, 25, 27, 32,
   49 have no split in no order; (11, 3) at 256, eight reads of 2 each of the next fold, 00101011 = 43. φ(K) is the
   product over prime powers, K ≤ 1,000.
5. Every packaging of n ≤ 7 members (1, 2, 5, 14, 42, 132 ways) has n − 1 relations of two; a package of m as one of n
   members makes m + n − 1.

Classical (the Chinese remainder theorem, Gauss 1801; φ multiplicative), not searched. The reading: members packaged
add, so the primes say nothing of them; reads one inside another multiply, and the primes split them, in no order only
over parts that share no factor. "In no order" is across acts (R1780). The in-order route is the cycle's own (§5).
Not checked: whether a read's prime-power parts mean anything a record could use, beyond telling the slot.

## Past the quadratic (R1799)

23 December 2026. Tom: "Laws past quadratic" (open question 3 on `plans/prime-guidepost.md`); "Add and record".
`runs/prime-share/beyond.py`, exact, about 4 seconds.

1. Gauss's periods, the q-th turns summed over the k cosets of the k-th powers, multiplied out exactly in Z[z]: the
   polynomial splits at p exactly when p is a k-th power at q, k = 3 (q = 7 … 43), 4 (5 … 41), 5 (11 … 41), every
   prime below 20,000 except the one or two where the polynomial repeats a root (set aside and named).
2. The least ring on which p's place decides a cubic's split: 7, 9, 13, 19 for the four with square discriminant;
   none up to 400 for x³ − 2, x³ − x − 1, x³ − 3, x³ + x + 1.
3. p = a² + nb² told on the ring of 4n places exactly for Euler's idoneal n (to 100); 11 the first not. The square
   classes of 1 and 3 hold both kinds. p | a² + n is a ring's law for every n.
4. x³ − 2 splits at p ⇔ p = a² + 27b², all 4,784 primes 3k + 1 below 100,000; never at 3k + 2.

Classical (Gauss; Kronecker–Weber; Chebotarev 1926; Euler's idoneal numbers and Gauss's law for x³ − 2, both through
Cox 1989), not searched. The reading: the turns count the laws that commute, each a prime's place on one ring; the
rest ask how a prime is a length, the Langlands program, open classically. Kept out: the three-party relations' not
commuting (R1792), another sense; 27's square class (R1787), which decides nothing here. Not checked: any law past
the cubic that does not commute, or the counted lengths' generating series.
