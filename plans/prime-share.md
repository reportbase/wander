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
