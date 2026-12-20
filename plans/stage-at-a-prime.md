# The stage at a prime

A working note, 20 Dec 2026. Tom passed on a review of *Reads and Writes* by ChatGPT, which says of his suggestion that
primes might be another kind of stage: "the current paper does not yet establish that primes and the Cauchy map are
mathematically the same kind of object." Then, to "Shall I work 'the stage at a prime' as a note?": "yes". No run and
no script kept (R1698): identities in fractions and counts of remainders, in scratch. Every piece is classical. The
name is kept from the question, with one caution: nothing here shows a relation space at a prime or a read there
(R1692, R1695). What is shown is the form the heat takes when size is taken at a prime.

## What was expected

Said to Tom from memory before any check: (a) at a prime p the even weight has p + 1 equal slots, then p inside each,
every edge a fraction; (b) relating at p is scaling in disguise exactly when −1 is a square there, the primes that give
a prime share; (c) the factors p/(p − 1) and p/(p + 1) in the product for half the total are p over the number of
shares relating has at that prime. (b) and (c) held. (a) holds only at the primes that give no prime share: at the
others the weight is not even over the classes and has no total (§2). Not expected: the handover at a prime is into,
not onto (§5). One check failed as first written and was the check's fault: the map that turns relating into scaling
was written (s − i)/(s + i), which is multiplicative only up to a sign; it is the paper's own w = (1 + is)/(1 − is).

## 1. Size at a prime, and the same heat

- **Size at a prime.** The fractions have one size on the number line and one more for each prime p: a fraction is
  small at p as p divides it more often, and large as p divides its denominator (Hensel 1897; these are all the sizes
  there are, Ostrowski 1916). Completing the fractions under the size at p gives the numbers at p, as completing them
  on the line gives the slopes.
- **The heat is the same formula.** Relating is s ⊕ t = (s + t)/(1 − st), and with u = s ⊕ t two identities hold in
  fractions: 1 + u² = (1 + s²)(1 + t²)/(1 − st)², and u changes with s at the rate (1 + t²)/(1 − st)² (3,996 pairs,
  exact). They are algebra, so they hold under any size that respects multiplying, and they say that ds/|1 + s²| is
  left unchanged by relating, the bars the size. On the line that is the Cauchy heat. At p it is the same expression
  with the size at p. So the composition and its unchanged weight are one thing given once, and the line and each prime
  are ways of taking size in it.

## 2. Two kinds of prime

- **Where −1 is no square.** At p = 3, 7, 11, 19, … (and at 2) no share has s² = −1, so 1 + s² is never small, and the
  weight is plain: 1 on the shares that are whole at p and 1/|s|² on the rest. Relating leaves no share where it was.
  The total is proper: (p + 1)/p (counted exactly for 3, 7, 11, 19), and 2 at the prime 2.
- **Where −1 is a square.** At p = 5, 13, 17, 29, … there are two shares ±i with i² = −1 (so for the odd primes below
  200, exactly those that leave 1 when divided by 4). Relating leaves each where it was: i ⊕ t = i for every t. The
  paper's w = (1 + is)/(1 − is) (§5) is a number there, and w(s ⊕ t) = w(s)·w(t): relating is scaling. The weight is
  dw/|w|, the same on every shell about a fixed share: (p − 1)/p on the middle shell and on each shell toward either
  fixed share (counted for 5, 13, 17). So there is no total, as scaling's dx/x has none on the line.
- **The sorting is §2's.** A law that is a ratio of polynomials is adding, scaling or relating as α² + 4β is zero,
  above zero or below it; said for any numbers, relating is scaling once √−1 is among them (Coleman and McGuinness
  1991). On the line it is not, so relating is a kind of its own and reaches its ends. At a prime where −1 is a square
  it is scaling; at the others it is a kind of its own, as on the line. So R1686's second premise, reaching every way
  of standing, holds on the line, at 2 and at the primes 3, 7, 11, …, and fails at 5, 13, 17, …
- **Those are the primes with a prime share.** A prime is a sum of two squares exactly when −1 is a square at it
  (Fermat; Euler). So the primes that give a prime share (`plans/calibrated-capacity.md` §6 A) are the primes at which
  relating is scaling.

## 3. Slots at no cost, and every share an edge

- **Equal slots named by fractions.** At a prime where −1 is no square, the p + 1 classes of shares by their remainders
  (p for the shares whole at p, one for the rest) each hold 1/p of the heat, 1/(p + 1) of the total; each holds p more
  at the next pass, and so on. A slot is named by a fraction and a count of passes. On the line only K = 2 is laid in
  fractions and K slots cost φ(K) (§5 of the capacity note); here every pass is free. Composing with any share permutes
  the slots.
- **Every share is an edge.** By their remainders at p the shares that relating moves are p + 1 (−1 no square) or p − 1
  (−1 a square, the two fixed shares left out), and all of them are the multiples of one share (so for the odd primes
  below 200). So the (p + 1)-fold, or the (p − 1)-fold, sends every share home at p: Fermat's little theorem for
  relating. On the line the edges of K slots are K shares among all; at p every share is an edge of one capacity.
- **A mirror.** On the line an edge of 7 slots comes back after three handovers, of 31 after five, of 127 after seven
  (§6 C). At the primes 7, 31 and 127 the shares are 8, 32 and 128, and three, five and seven handovers send every one
  of them home.

## 4. A prime share is a step at its own prime

- **One step of scaling.** The prime share of p (1/2 for 5, 2/3 for 13, 1/4 for 17, 2/5 for 29) has 1 + s² divisible by
  p once and by no other such prime (228 prime shares, for the primes to 3,300). So composing with it moves every share
  one shell at p, toward one fixed share or the other, and at every other prime only permutes the slots.
- **A fraction's factoring is its shells.** How many times the prime share of p goes into a fraction (§6 A) is how many
  shells from the middle the fraction stands at p, the sign saying toward which fixed share (980 fractions with parts
  to 40, exact; what is left is one of the four exact points every time). So the one-way factoring of fractions under
  relating is an address: a shell at each prime that has a prime share, and an exact point.

## 5. The handover at a prime is into, not onto

- **Two to one, onto half.** By remainders at an odd p, a share composed with itself is two-to-one, as on the line, but
  it lands on half the shares only. A second pass lands on half of those, and so on for as many passes as 2 divides p +
  1 or p − 1; after that nothing more is lost and the handover only moves shares about (so for the odd primes below
  200: two passes at 3, 5 and 13, three at 7, four at 17, five at 31 and 97, seven at 127).
- **Other folds.** A K-fold with K odd and sharing no factor with the count of shares there, p + 1 or p − 1, loses
  nothing by remainders at p (3, 5, 7 and 11 at the first twenty odd primes). So at a prime a throttle throttles only
  through what it shares with p ± 1.
- **What that says of the cycle.** The paper's cycle is a handover that lands on every share, with a fair which, on a
  weight left as it was, pass after pass (§5, "Only the Cauchy"). At a prime the handover gives finitely many bits and
  then none, and does not land on every share. With three parties and four the weight was not kept
  (`plans/pair-three-parties.md`); at a prime the landing is not onto. So the cycle is the pair's, with size taken on
  the line.

## 6. The total is the heats multiplied

- **E again, with a role for each factor.** Count the heat at each prime once: the total (p + 1)/p where −1 is no
  square, one shell (p − 1)/p where it is (shares that differ by the prime share counted as one), and 2 at the prime 2.
  The product over the odd primes, taken in their order, is 4/π (§6 E; Dirichlet 1839). So the total on the line, π
  over all slopes of both signs, times the heats at all the primes is 8: 7.9973, 7.99998, 7.99986 with the primes to
  10⁵, 10⁶, 10⁷.
- **Why a whole number.** Dirichlet's formula for the numbers a + ib has in it the count of their units, 4, which are
  the four exact points, and the count of ways of factoring, 1 (§6 A). The 2 that is left is classical too: the heats
  with the four exact points counted once come to 2, the Tamagawa number of the turns' group, which is 2 for a pair of
  this kind (Ono 1963, as later papers quote it); reading the 8 this way was worked here and was not found stated in so
  plain a form. So the one number a read lacks, the total, is fixed by the heats at the primes, each of which is a
  count: π is paid once, where size is taken on the line, because at every prime the heat is counted.

## What it comes to

- **What is the same everywhere.** The composition; the heat's formula; the far end composed with itself being home;
  the prime shares and the one-way factoring, which belong to the fractions and are read off at every prime at once.
- **What is the line's.** A proper total with every share landed on by the handover, pass after pass, with a fair
  which; whole numbers as the only throttles that throttle; edges that cost φ(K). These went together in the earlier
  notes and here they come apart: a prime where −1 is no square has the proper total and free slots, and no endless
  cycle.
- **What is a prime's.** Slots named by fractions at no cost; every share an edge; at the primes with a prime share,
  relating turned to scaling and a fraction's factoring read as shells.
- **On the question asked.** Primes and the Cauchy map are the same kind of object in this sense and no further: one
  composition, one formula for its unchanged weight, size taken on the line or at a prime, and the total on the line
  fixed by the counts at the primes. It is not shown that there is a relation space at a prime, or anything read there
  (R1692). The line's stage holds a continuous paint; at a prime nearness is by divisibility, and what paint that would
  be is not said here.
- **What it does not give.** A number the classical account lacks (R1698). The prime 2 beyond its total, its having no
  fixed share and its prime share being the corner, which is home after four: at 2 composing by remainders loses
  precision and was not worked. Whether the address by shells and the address by handovers on the line (§5 of the
  capacity note, endless for every fraction) say anything of each other.

## Sources and searches

- **Looked up before writing.** Read: Coleman and McGuinness 1991 (the corollary; it names neither the tangent's law
  nor any prime, so that relating stays a kind of its own where −1 is no square is this note's, by the fixed shares);
  Lemmermeyer 2003 (arXiv:math/0311306, §2.1: the points of such a conic by remainders at p are the multiples of one of
  them, p + 1 or p − 1 in all, the circle among them; it ties this to the Lucas–Lehmer tests and the p ± 1 ways of
  factoring); Kulkarni and Lerario 2021 (arXiv:1908.04775, §2.4: the even measure on the line of shares at p has total
  (p + 1)/p, in p + 1 discs of 1/p). From records and summaries: Hensel 1897 (the volume's year; some date it 1899);
  Ostrowski 1916; Tate 1950 (printed in Cassels and Fröhlich 1967); Dirichlet's formula as Davenport's *Multiplicative
  Number Theory* has it, h = w√|d|·L(1, χ)/2π with w = 4 at d = −4; Lucas 1878, Lehmer 1930 and Williams 1982. Not
  opened: Ono 1961 and 1963, whose theorem and whose 2 for a pair are as quoted by Hoshi, Kanai and Yamasaki
  (arXiv:1910.01469) and by Liang, Oki, Yang and Yu (arXiv:2109.04121).
- **A caution from the lookups.** The shares are the whole of the circle's group through w = (1 + is)/(1 − is), a pair
  taken up to its scale. Through a point's own slope they would be the circle with a point and its opposite counted
  once. Every count above is of pairs up to scale.
- **Searched for and not found**, which shows only that it was not found. A Cauchy law at a prime under that name, or
  ds/|1 + s²| with a prime's size: the nearest are Gaussian measures on such numbers (Evans, arXiv:math/9803046),
  stable laws there and the harmonic measure of a tree (from summaries). Half the total as a product of the circle's
  volumes at the primes, in a plain form: the nearest are class number formulas for such groups (Shyr 1977; Bitan 2011,
  from summaries) and Leibniz's series from the sums of two squares. Relating as scaling exactly at the primes that
  leave 1 when divided by 4, said of composition laws: not found beyond Coleman and McGuinness's corollary. Fermat's
  little theorem for the tangent under that name: not found; the fact is Lemmermeyer's §2.1. The Cauchy and all the
  sizes of the fractions together: not found. No source was found for the total 2 at the prime 2 or for the shells' (p
  − 1)/p; both were counted here and worked again by hand in the lookup.
