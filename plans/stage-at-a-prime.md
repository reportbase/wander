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

## 7. What is painted there

Tom, the same day: "it's interesting that primes are a kind of stage", then "so if primes are stage, what is the
paint". A first answer, with one count in scratch.
- **Numbers, by their remainders.** A slot at p is a class of shares by remainder. What can land there is anything made
  of whole numbers: counts, fractions, shares of pairs. A stream of them paints the weight at p by the class each falls
  in.
- **The primes are an even paint on every one.** The prime shares of the primes below two million, 74,416 of them, each
  with its mirror about the corner, were sorted by remainder at other primes. At 3 the four slots held 0.2496 to 0.2508
  of them; at 7 the eight held 0.1247 to 0.1255; at 11 the twelve held 0.0828 to 0.0837. At 5 and at 13 they filled the
  slots relating moves evenly (0.2505 at most of the four, 0.0837 of the twelve) and left the two fixed ones empty but
  for the prime's own share. The whole primes do the same by plain remainder: at 7, the six classes held 0.1665 to
  0.1669. That the primes fall evenly among the remainders is Dirichlet 1837 and its later forms; for the prime shares
  it is Hecke 1918, 1920. On the line it is the paper's GPD: the prime shares fall evenly on the Cauchy.
- **Where that puts the open question.** The stage says nothing of the paint (R1699), and it holds here: the slots, the
  totals and the product of 8 are counts, all known. What is open is the paint's: how fast the primes' lean from even
  falls away as more arrive. That rate is what the generalized Riemann hypothesis is about. In the capacity note's
  terms it is one paint's D_K. This restates a known open problem and gives no way into it.

## 8. K and the primes: a prime is a K browsed

Tom: "k is still a place holder. maybe k and prints have a connection"; then "the think about k is that you browse n, k
at a time. the reader has no concept of n." and "and k is presented as a circle, with the first item connecting to the
last item"; "the fact the first and last items connects the circle from the inside with out knowing N"; and "numbers
are not even needed, it would work with fruit. numbers and fruit are the paint." A first pass at this section called
the count of shares at a prime that relating moves, p + 1 or p − 1, the capacity there, and asked which K fit it. Read
as Tom has it, the prime is the K, and that count is the size of the ring relating makes of the first act's slots at p,
found from inside by composing until home returns. Counted in scratch on the 348,512 odd primes below five million.
- **The ring, and what is in it.** K places, the first joined to the last: that is all that is held K at a time, and it
  needs no numbers. It would work with fruit: a ring of K places, and a step on from the last is the first. Numbers and
  fruit are the paint. Below the whole numbers are the paint, because they can be counted and checked; what is the
  ring's own is said where it is.
- **The numbers, browsed K at a time, lie by their remainders.** A whole number n is qK + r, with r one of K
  remainders. The remainders are K slots, each holding one number in K of any run of them, fixed from K alone and the
  same however far the numbers go. r is the slot. q, how many times K went into n, is had only by counting n, and
  nothing of it is in the slot: what is held K at a time has no N in it (R1675).
- **The slots are a ring.** After the slot K − 1 comes the slot 0: the first joins the last. On that ring the slots are
  added and multiplied, and the result is the slot of the sum or of the product whatever the numbers were (Gauss 1801).
  So there is arithmetic on what is held, exact, with no N. The join is one step and is known from inside: nothing of
  how far the numbers go is in it. The step, and steps composed, are the ring's own; the remainders are how the numbers
  lie on it.
- **The carry is the next act.** q is how many times round. Browsed K at a time in its turn it gives a slot and a new
  q, and the slots in the order had are n's digits in base K, the last first (the whole numbers below 3,000 rebuilt
  from them at K = 2, 3, 5 and 10, no exception). N comes in only as the record of those slots, counted (R1607).
- **The seam.** The join of last to first is the one place where going round is registered. A step across it is one
  whole turn, handed on as the carry, and N is those crossings, counted, and nothing else. A circle is closed from
  outside and takes a total, π or N; a ring is closed from inside and takes one join (R1711). On the line the seam is
  the horizon, with home opposite: relating past the horizon comes back on the other side, and in pairs, (a, b) with
  (c, d) giving (ac − bd, ad + bc), it is the first part changing sign. Four steps of the corner are home: (1, 1), (0,
  2), (−2, 2), (−4, 0). The handover of a share crosses the horizon exactly when the share is past the corner (19,997
  pairs, exact), so the bit a cycle keeps is whether its handover crossed the seam. For any K, a share composed with
  itself K times passes the horizon or home as many times as the number of its slot, counted from 0 (K = 2 to 16,
  44,876 shares in whole numbers against the arctangent's slot, no exception; 124 landing on an edge left out). So the
  slot is had from inside, by crossings, with no total and no π. The paper's slot by the handover's signs (R1697,
  R1700) is this seam.
- **No whole number is far at a prime.** On the line a large number is far, and that is how N is known there. At p
  every whole number's size is 1 or less: taken as a share it falls in one of the p slots short of the horizon's, and
  only a fraction with p beneath falls in the horizon's. How large a number is does not register.
- **A prime is a K that does not split.** Browsing ab at a time, a and b sharing no factor, is browsing a at a time and
  b at a time side by side: the pair of slots names the one slot and the reverse (the remainder theorem, Sunzi's; five
  pairs checked). Browsing p² at a time is two acts of p. So every browse is made of prime browses, side by side and
  one after another, in one way, which is unique factoring. This is the rings' own and needs no numbers: a ring of six
  places turned a step at a time is a ring of two and a ring of three turned together. So which K split is the stage's,
  and the primes are there twice: as the rings that do not split, and as numbers painted on other rings (§7). The stage
  at p of §1 to §3 is the browse p at a time carried on without end: p + 1 slots for the shares, the horizon's among
  them, then p in each.
- **The primes, browsed K at a time.** They fall in φ(K) of the K slots, the ones sharing no factor with K, evenly: at
  K = 3, 4, 5, 6, 7, 8, 10, 12, 16 and 30 each such slot held within 0.0003 of 1/φ(K) of the odd primes below five
  million, and the other slots held only the primes dividing K (Dirichlet 1837).
- **The count at a prime, read this way.** The shares at p that relating moves are a ring too (§3), of p + 1 or p − 1:
  4 at 3 and at 5, 8 at 7, 12 at 11 and at 13, 16 at 17, 20 at 19, 32 at 31, each a multiple of 4, the four exact
  points being among them at every prime. Its size is the ring's own, found from inside: the most steps any share takes
  to come home (the odd primes below 200, exact). The edges of K slots between home and the horizon, which cost φ(K) on
  the line, are remainders at p exactly when 2K divides that count (K = 2 to 16 at the first sixty odd primes, no
  exception). That is exactly when the prime, browsed 2K at a time for an even K and 4K at a time for an odd one, falls
  in the slot of 1 or in the last slot (K = 2 to 16 at the first 20,000 odd primes, no exception): two of the 2φ(K)
  slots the primes fall in. So the share of such primes is 1/φ(K): 1 at K = 2; 0.4997 at K = 3, 4 and 6 (cost 2);
  0.2497 to 0.2498 at 5, 8, 10 and 12 (cost 4); 0.1664 to 0.1667 at 7, 9 and 14 (cost 6); 0.1249 at 15 and 16 (cost 8);
  0.1000 at 11; 0.0834 at 13. The price list of the capacity note's §5 and the primes are one fact from two sides: a
  capacity dear on the line has its edges as remainders at few primes, a cheap one at many. Classical: the primes
  falling evenly among remainders (Dirichlet 1837), and for edges in general Chebotarev's theorem; the reading as a
  cost is the series'.
- **The bit is free everywhere.** K = 2 is the one capacity laid in fractions on the line, and its edge, the corner, is
  a remainder at every odd prime.
- **The handover's rings have their own primes.** A prime whose count of shares is a power of 2 has a ring of exactly a
  size the handover lays: 4 at 3 and 5, 8 at 7, 16 at 17, 32 at 31, 128 at 127, and 256, a byte, at 257; then 8,191,
  65,537, 131,071, 524,287. These are the primes one less or one more than a power of 2 (Mersenne's and Fermat's).
  Fermat's are also the primes that decide which K square roots lay on the line (Gauss 1801; Wantzel 1837).
- **The same ring on the line.** The shares of both signs, closed at the horizon, are a ring, home and the horizon
  opposite, and relating adds on it. The shares the K-fold takes home are K, equal steps of the heat apart, and they
  relate as remainders add (K = 3, 5, 7, 9 and 11 in floating point, no exception): a copy of the K ring. The line's
  ring holds one for every K at once, which is why any whole K serves there (R1661). At a prime the shares the K-fold
  takes home are as many as the largest number dividing both K and the count there, and a ring (eleven primes, eight K,
  exact, no exception). K slots between home and the horizon are half of the ring of 2K, which is why 2K is what must
  divide the count at a prime.
- **One ring, digits from both ends.** Browsing a whole number K at a time gives its last digit first. The K-fold on
  the line gives the first digit first: on the shares some power of the K-fold takes home it multiplies the place round
  the ring by K, which drops the leading digit of the place written in base K (K = 3 on the 27 such shares, in floating
  point; places rebuilt from their digits at K = 2, 3, 5 and 10). Classically the two are duals: for a prime p, the
  whole numbers as p's size completes them, and the fractions with a power of p beneath taken up to whole numbers
  (Prüfer's group), are each the other's dual in Pontryagin's sense (from a record). Whether that is what would make
  the line's stage and a prime's kinds of one thing (§9) is not worked.
- **All the stage (R1704).** Tom: "the fact that the first and last connect for any. size N is the most beautiful truth
  in math, I would not be surprised if this how readsb and writes are connected. furthermore, this has nothing to do
  with the paint, it's all the stage. the paint, the numbers or apples, is irrelevant to this property, is all the
  stage." The join closes a ring of any size by one step: two places, the p + 1 of a prime, the line's continuum. The
  ring, its join and the wrapping of any N onto K places say nothing of what is wrapped; the paint decides only where a
  thing lies, and so whether its next step crosses. The whole numbers that count times round are the ring's own, not
  anything painted on it: classically the winding number (the circle's loops are counted by the whole numbers; Poincaré
  1895, from a record). Put as one line: n = qK + r, r the place, which is what a read holds, and q the crossings,
  which is what writes count; N is the two together and neither alone. That the join is how reads and writes are
  connected is Tom's conjecture, recorded as one. Shown: the bit a cycle keeps is whether its handover crossed the
  join, and a slot among K is its crossings (above). Not shown: that every write is a crossing.
- **Before the paint, and before number.** Tom: "but this is all created before the paint even appears, or numbe or
  fruit." A finite set of places with no last place must close: step from any place to its next and go on, and the
  steps come back to a place already had; where no two places share a next, to the one begun from (20,000 sets of up to
  sixty places, no exception; the pigeonhole argument). Finite takes no number here: a collection is finite when it
  cannot be matched one to one with a part of itself (Dedekind 1888, from a record). The paper has both halves: the
  capacity is finite (R1702), and the horizon is a place and no edge, relating always giving a share (R1630). So the
  join is there before any paint. Number comes after and takes a mark: the counting numbers begin at a first that
  nothing leads to (Peano 1889, from a record), a ring cut at a marked place. The ring needs no mark.
- **The paint's two ends.** Tom: "think about what this means, despite not knowing the size of the paint, it still
  connexts the pants first and last items." The line has one far place, the horizon, the same to either side
  (classically the line closed by one point is a circle). A paint laid in order along it, its middle at the focus, has
  its first and last items in the two slots adjoining the horizon exactly when it runs past the last inner edge (K = 2
  to 64, N from 11 to a million and one, three pitches, no exception), and an endless paint has both its ends there.
  The far place is there before any paint: a paint laid on it finds its ends already neighbours, with no count of what
  lies between. From inside, then, a paint has no end: its end is one more pair of neighbours, and a ring of N seen K
  at a time shows the same windows as an endless row repeating every N (N = 5, 12 and 37 at K = 2, 3 and 5; classically
  the line laid round the circle). N is had from inside in one way only, by marking an item and counting until it comes
  round again, which takes a record: the size of the paint is never read, it is counted, and what is counted is
  crossings of the join (R1607, R1704).
- **The toolbar.** Tom: "the toolbar in games does this, k is the number of buttons that are visible." In `games.html`
  the ring (`RING_CAUCHY`, `makeRing`) shows only the chips whose place falls within the strip, K of them, and wraps by
  index, after the last the first. Its code uses the count of buttons twice, to wrap and to space them (one tan(π/n) a
  layout), so with many buttons it flattens toward an even row. Neither use is needed: each button knowing its
  neighbour, the last one's being the first, and a step fixed from K, would do. Read in the code; not changed.
- **Primes, with fruit.** Tom: "I think this is why primes are misunderstood. they are confusing the read and the
  write. numbers aee irrelevant, they are just paint. primes could be fruit."; then "you could do this yourself,
  replace numbers with fruit, it still works." Done in the bullets that follow: each names places, kinds of fruit and
  turnings, and no count. A ring of places is prime when every turning other than none, carried on, takes one place
  through every place. Said of the rings inside it: the places a turning reaches are a ring within the ring, and a
  prime ring has none but itself and the single place. Rings of 2 to 1,199 places: prime by this exactly when the count
  is prime, no exception.
- **Fermat's theorem, with fruit.** Put fruit of several kinds round a ring. On a prime ring every arrangement that is
  not all one kind looks different under every turning other than none; on any other ring some arrangement does not, a
  pattern the length of a ring within, laid round. Thirty-one rings (two kinds to 16 places, three to 10, four to 8):
  so exactly on the prime ones. Counted, it is Fermat's little theorem, the arrangements not all alike, aᵖ − a of them
  with a kinds, falling in sets of p; that proof, with strings of beads, is Golomb's (1956). The ring says more than
  the count taken from it. aⁿ − a is a multiple of n for some rings that are not prime (341 = 11 × 31 with two kinds;
  561 with any number of kinds, checked), and on those rings a pattern of 11 places laid 31 times still repeats under a
  turning: the statement about the ring has no exceptions, the number has.
- **Wilson's theorem, with fruit.** Thread one string through every place and back to the first. A regular star takes
  the same turning at every step. On a prime ring every other threading looks different under every turning. Rings of 3
  to 9 places, every threading: so at 3, 5 and 7, not at 6, 8 and 9, and so at 4 too, the one exception, the same 4 the
  classical statement excepts ((n − 1)! is a multiple of n for every composite n but 4). Counted, it is Wilson's
  theorem, (p − 1)! − (p − 1) a multiple of p. From memory this proof is Petersen's (1872); the page read gives other
  proofs and not this one.
- **Unique factoring, with fruit.** A ring wraps onto a smaller one when, laid round it place for place, it closes
  where it began; the places lying over one place are then a ring too. A prime ring wraps onto none but the single
  place. Take any ring apart this way, one prime ring at a time, in whatever order: the same prime rings come out
  (rings of 2 to 2,000 places, one answer each). "The same" asks no count, only two rings matched place for place with
  the join kept. Classically the Jordan–Hölder theorem, of which unique factoring is the case of a ring of places
  (looked up; its dates, Jordan 1869 and Hölder 1889, from memory).
- **Euclid, with fruit, and where the join is opened.** Given any prime rings, turn them together into one ring (side
  by side, above) and put one more place in. The new ring wraps onto none of the given ones, so the prime rings it
  comes apart into are not among them: no collection of prime rings is all of them. The first seventeen collections,
  none wrong. What is said is about rings alone. What proves it puts a place in, and to put a place in a ring the join
  is opened and made again: the one step in these bullets that is neither a turning nor a wrapping.
- **The ring and the row.** Fruit can stand for everything, a count being a pile of fruit, so the line that matters is
  not numbers against fruit: it is the ring against the row. What a prime is, what a ring comes apart into, how fruit
  lies on it: turnings and wrappings, the join kept, and so the stage's, before number (R1704). Which of two rings is
  the larger is another kind of question: both are opened and laid side by side as rows from a marked first place, to
  see which runs out. The primes in order of size, how many lie below a size, the gaps between them, twin primes (two
  prime rings, one made from the other by two places put in), the Riemann hypothesis: all are the row's. A row has a
  first place, a mark, and what is counted from a mark is a record (R1607). The even paint of §7 is the row's as well,
  evenness there being a limit taken in order of size. Every open question about primes known to this note is the
  row's; what is settled above is the ring's. Classically the difference is that of multiplying and adding.
- **The conjecture.** Tom's, in his words above: primes are misunderstood because the read and the write are taken for
  one. Stated as a conjecture, not shown. What stands with it: a prime is defined, and Fermat's, Wilson's and Euclid's
  theorems and unique factoring are stated and hold, on a ring of fruit with no count; the count taken from the ring is
  the weaker statement where the two differ (341, 561); and the open questions are all about size. What stands against
  making more of it: the ring's side is known classically, a prime as a place beside the line (primes and places named
  together in algebraic number theory; Hensel's part from memory) and prime ideals as knots (Mumford and,
  independently, Manin, taken further by Mazur; arithmetic topology), so "misunderstood" is too strong for the
  mathematics as it stands; the split named as read and write was not searched for; and it gives no way into any open
  question and no new number (R1698).
- **A ring of pointers.** Tom: "think of it as a ring of pointers, the pointer could point to anything." A place holds
  two pointers, one to the next place and one to anything. The ring is the first kind alone; the paint is whatever the
  second kind point at. Written so, the test of a prime follows pointers to places and compares them, and does nothing
  else: it never looks through a pointer to what is pointed at, counts nothing and indexes nothing. 2,093 rings (2 to
  300 places under seven paints: nothing, numbers, fruit, all one fruit, the ring itself, a place of the ring, another
  ring), right every time. That is what "the paint is irrelevant" comes to, and classically it is parametricity: a rule
  written with no regard to the type it holds acts the same way at every type (Reynolds 1983; Wadler 1989, "Theorems
  for free!"). The picture makes three things plain. First, a ring of pointers has no length in it. That it closes is
  found from inside by two held pointers, one stepping once and one twice, which meet where they began, the slow one
  once round (rings of 2 to 599); this is the pointer algorithm called Floyd's, whose only test is whether two pointers
  are the same (first printed in Knuth 1969, crediting Floyd; perhaps no one person's), and the pointer stepping twice
  is the handover. The ring's size is had only by holding a pointer and counting the steps back to it: the mark of
  R1704 is a held pointer. The toolbar's "each button knowing its neighbour", above, is this ring. Second, what a prime
  is asks only that pointers be followed. A place put in, Euclid's step, writes pointers: the new place's is set and
  one old one is redirected. So the ring and the row part as following and writing do: a turning or a wrapping follows,
  a mark holds a pointer, a place put in writes one. Third, a pointer can point to a ring. Rings of K places, each
  one's join pointing at the next ring, stepped n times, hold n as one held pointer a ring, the last digit first (K =
  2, 3, 5, 10; n to 1,999, or to K⁶ − 1 where that is less): "the carry is the next act", as pointers. A picture
  (R1672) and no ruling; that following is the read's part and a pointer written the write's is this note's reading of
  it, not shown; no new number (R1698).
- **What the pointer points at.** Tom: "looking for meaning in the dereferenced pointer is meaningless." Of the ring
  this is exact. Nothing said of the ring (a prime, a turning, a wrapping, the join) can turn on what a place points
  at, the test above never looking; so no meaning found by looking there is the ring's. It is R1699 turned round, and
  since Tom's "yes" a ruling (R1705): the stage says nothing of the paint, and the paint says nothing of the stage.
  Classically structuralism: a mathematical object has no properties of its own, only its place in a structure, 1 being
  wholly what follows 0 (Benacerraf 1965, as a page on structuralism has it). Two cautions. What is pointed at keeps
  its meaning in its own play (R1636); it is meaningless only as a statement about the ring. And a paint laid by a rule
  does tell of the ring, through the rule: two numbers in one slot of a browse differ by a multiple of K. That is the
  rule's, the play's, and takes the numbers as numbers. The number of a ring is not in the ring either: a ring of
  pointers holds no length, and "seven" is what a count from a held pointer writes down about one. So the primes as
  numbers in order of size are records about rings. Larger and smaller are had with the join forgotten, one collection
  of places laid along another; a prime is had only with the join kept. The open questions ask of a thing defined with
  the join kept where it falls in an order had with the join forgotten. This note's reading; classically, multiplying
  against adding; no new number (R1698).
- **Fruit, vegetables and numbers together.** Tom: "the pointers could point to fruit vegetables and numbers together."
  They can: the places of one ring pointing at fruit, vegetables, numbers, nothing and other rings, mixed, the test of
  a prime is right as before (897 rings of 2 to 300 places). So what is pointed at need not be of one kind, and what a
  statement asks of it sorts the statements three ways. Nothing at all: a prime, turnings, wrappings, the join, unique
  factoring, Euclid. Only whether two things pointed at are the same thing: Fermat's arrangements, right on rings of 2
  to 10 places with an apple, a carrot and the number 7 as the three kinds, never asking more of them. An order or an
  arithmetic among the things pointed at: the numbers by their remainders, the even paint of §7. The third kind cannot
  be asked of a mixed ring at all, an apple, a carrot and 7 having no order among them; it is asked only where every
  place points at a number, and then it is asked of the numbers. The first two kinds are all the ring has. No new
  number (R1698).
- **The pointer is the discrete thing.** Tom: "the discrete thing is the pointer, and the fact that first and last
  pointer are connected is how discreet connects to continuous." The capacity is the ring of K pointers; what a pointer
  points at may be a stretch of something continuous, a slot of the sweep. What the join does there, shown. K pieces
  with ends on the line leave some of the heat unheld however far out the ends are put (10³ to 10¹², never none);
  joined, the last piece's far end and the first's are one place, the horizon, and nothing is left out (R1630). Turn K
  equal slots by any share and one slot lies across the horizon, in two pieces without end: taken as one place it holds
  1/K as every other does (1,800 turnings, K = 2 to 64), and its two pieces apart are not alike, differing by up to
  0.495 of the whole. And a ring of K pointers lies in the line's ring as its K-fold points, join on join (K = 2 to
  40). Classically, the line with one point added is a circle, which finitely many pieces cover, and the open line is
  covered by no finitely many pieces with ends. What the join does not do is say how much each place holds: that is the
  map's (R1700, R1702). So the join is why K places can hold the whole, and the map is how the whole is shared among
  them. Tom's sentence is recorded as his conjecture, the second beside R1704's (R1714); what is shown is that half. No
  new number (R1698).
- **K has the pointers; the Cauchy is what they are laid on.** Tom: "continuous catchy creates the discrete k pointers.
  the write assigns a value to each k pointer."; then, of the first half, "k is created by the single vantage and the
  capacity of the reader. k has the pointers, not cauchy." The correction stands, is how this bullet now reads, and
  since Tom's "yes" is a ruling (R1706). What is exact on the line is how the two fit. The K equal slots of the heat,
  both signs, the horizon the K-th edge, are one slot turned K times: one share, related with each edge, gives the next
  edge, and related with the last gives the first, through the horizon. That share is the ring's pointer to the next
  place, and the join is the composition's own. K = 3 to 16: so for the Cauchy, to rounding; never for the Gaussian,
  the logistic or Laplace's law; for the weight even on the chord only at K = 4, whose edges −1, 0, 1 and the horizon
  the exchange fixes whatever weight keeps it. Classically the heat is the weight the composition leaves unchanged
  (R1649, R1686), and equal shares of an unchanged weight are each other's turnings. So the Cauchy is the one map on
  which a ring of K pointers lies evenly, each slot the last one turned, and that is all it does here: it has no
  pointers. The pointers are K's, and K is the single vantage's and the capacity's (R1703, R1702); a ring of pointers
  stands with no map at all, as a ring of fruit and as the shares at a prime, where the slots are equal with no map.
  Laid on the line, the ring's join falls on the horizon and its step is a share, so there the join and the map fit as
  one, which betters the bullet above. This is R1700 said with pointers: the capacity is calibrated against the map,
  the map creating nothing. The second half, a write assigning what each pointer points at, Tom then set aside: "the
  single vantage creates the k pointers and they just point to what ever shows up at that pointer." So a pointer points
  at whatever arrives there, in every place at once (R1541). Asked whether a write is then still one slot kept of K
  (R1664), Tom: "no, the write is still not understood." What a write is on the ring of pointers is left open here. No
  new number (R1698).
- **The read is the ring.** Tom, after "no, the write is still not understood.": "but the read is a discreet ring of k
  pointers that connect the first and last items to give the illusion of continuity." What stands behind it, from the
  checks above. A ring of pointers followed from inside has no first place, no last and no gap: every place has a next,
  and with no pointer held as a mark nothing found by following tells a ring of N from a row without end that repeats
  every N (N = 5, 12, 37, K at a time). Laid on the line, the K places leave none of the weight unheld, the far end
  being one place. And a ring of K lies inside every ring of mK, and inside the line's ring on its K-fold points, so
  what it holds is the same whether a finer ring or a continuum lies under it: it cannot tell which. In that sense the
  continuity is the join's doing and nothing held: what is held is K places. The appearance is of no end and no break,
  and it lasts while no pointer is held as a mark; with one, the ring is found to have K places. Where it sits among
  the rulings: with R1706 and R1620 (the read a discrete act, its map continuous) it agrees. R1647 ("read as a
  continuum"), R1651 ("continuous reads") and R1634 (observation continuous) call the read continuous; by Tom's
  sentence that continuity is the appearance the join gives. Since Tom's "you can improve the wording" this is a ruling
  (R1707), and the standing lines of those three and of R1645 are reworded to it. No new check; no new number (R1698).
- **Parallax and what the pointers point at.** Tom: "we know the write has something to do with parallax. some how
  parallax dereferences the k ring pointers to their actual values." What a moved pivot does to a ring of pointers,
  checked in scratch (not committed; classical triangulation). Take two pivots a link b apart and a thing at (x, y)
  ahead, its slope from a pivot at p being (x − p)/y. (1) The two slopes differ by b/y, so the thing's place is y =
  b/(s₁ − s₂), x = b s₁/(s₁ − s₂): rational, in thumbs; 5,000 things in exact fractions, bad 0. The place is made from
  two places on two rings and the link carried between the pivots; nothing is asked of the thing pointed at but that it
  is the same thing in both rings. So this dereference never looks inside what is pointed at, and R1705 stands: the
  meaning is not found in the thing, the place is made from the pointers. (2) A turn does not do it. Turning the ring
  by one slot's share moves every thing one slot whatever its distance (K = 4 to 256, 20,000 things each, bad 0); the
  moved pivot moves a thing's slope by b/y, by its depth (R1595's split, a turn against parallax). (3) It reaches the
  near things only. With K slots, a thing whose slots in the two rings are the same or next to each other has no upper
  bound on its depth (met to the sample's end, 10⁶ thumbs); two slots or more apart, its depth lies between two bounds
  the edges give (K = 8, 16, 64; 200,000 things each, bad 0). At ten thumbs' distance the slot changes for 4% of things
  at K = 4, 48% at K = 64 and 87% at K = 256; at a thousand thumbs for none, 0.6% and 2%. The far pointers stay
  pointers. (4) Bit by bit: on the ring of four, its edges home, the two corners and the horizon (the rational edges),
  the pivot moved by halving gives x − y, x and x + y a bit a move, fourteen moves a crossing; 4,000 things on a grid
  of 1/256 placed exactly, bad 0 (BYS's first route, the pivot moved). What the check does not give: the value is a
  place in thumbs (R1635, R1640), off from amounts by V*/H until a bridge (R1613), never what the thing is. And it
  needs what one read does not hold: a first ring kept while a second is laid, the link between them, and the same
  thing known in both. R1665 and R1670 already put the write with the moved pivot, and that keeping is where a write
  would have to be: the note's reading, not shown. What a write is stays not understood (R1706), and that parallax is
  how the pointers come to values is recorded as Tom's. From memory, not looked up: triangulation by intersection in
  surveying; a star's distance as the reciprocal of its parallax. No new number (R1698).
- **Parallax on the pointers themselves.** Tom: "but maybe parallax can work with pointers directly and not need to
  dereference." It can; checked in scratch (not committed). A routine is given two rings laid from pivots a link apart
  and nothing else. It compares pointers, this one with that one, and follows none: 900 scenes of five things (K = 16,
  64, 256), 4,500 pairs of places, none wrong, and the same pairs whether the things are apples, carrots, numbers,
  nothing at all, or sealed things that raise if anything is asked of them. A pointer compared is not a pointer
  followed: comparing asks which place, never what. So the bullet above should not have said "dereference": no pointer
  is followed to a value at any step. What comes out is a pair of places, one on each ring. With the pivot moved by
  halving on the ring of four, each move asks only which place holds this pointer now, the answer is a bit, and the
  record of the bits read back is the place in thumbs: 3,000 sealed things, 42 bits each, none wrong. The value is not
  fetched from the thing; it is the record the moves leave beside it. Two things the check found needed. The comparing:
  where a place says only that something is there, two things give two readings of the same two rings, and of 1,939
  such pairs of rings at K = 16, 338 put a thing at a depth it has in neither cell of the other reading
  (triangulation's false intersections; from memory, not looked up). And a pointer a thing: five pointers at one and
  the same apple are one pointer, so five apples are five things. The note's reading, not shown: a bit is the record
  (R1644), so on this account reading and the moved pivot work on pointers throughout, and a value first appears as a
  record of moves. What a write is stays not understood (R1706). No new number (R1698). Since Tom's "yes" the first
  part is a ruling (R1708): parallax compares pointers and follows none, and a value first appears as the record of
  moves.
- **Telling strengths apart.** Tom, with his yes to R1708: "but how do we distinguish between strengths of the values."
  Checked in scratch (not committed). (1) Pointers compared cannot. With the strengths of five things redrawn over
  twelve decades, the pairs of places are the same every time (500 scenes, bad 0). Same or different gives places and
  nothing of strength; strength is the paint's (R1705). (2) One more question does it, and its answer is a bit, not a
  number: which way two tip. Two things on a link, the pivot between them moved by halving, each move asked only which
  side is down: the record of sixteen tips read back is the share B/(A + B), exact (4,000 pairs, bad 0), and the record
  is the same when both strengths are scaled alike (bad 0). So a strength comes out as a place, the level point between
  two, and only against another: a strength alone has no value, as a place has none without the link. One taken as the
  thumb, the rest are in thumbs. This is the balance of R1654 (a picture, never shown; the lever's law, classical). (3)
  Where a strength is how many, pairing off does it with same or different alone: two lots of sealed things, the
  smaller taken from the larger and the remainder from the smaller in turn, and the tallies read back as the ratio
  (2,000 pairs of lots up to 200, bad 0; Euclid's taking away in turn, from memory, not looked up). So three questions,
  by what they ask of what is pointed at. Same or different, of two: places. Which is more, of two: shares of strength.
  How much, of one: an amount, which is not read (R1675, R1613). The second is asked of the paint, of two things
  together; it follows no pointer to a value of its own. What this does not give: a strength in a unit, or why a thing
  has the strength it has. No new number (R1698). Since Tom's "yes" this is a ruling (R1709): a strength is told only
  against another, by which way two tip.
- **Letters for numbers.** Tom: "what if we replaced numbers with letters, would primes still show up in the same
  places" They do; checked in scratch (not committed). Take a row of 3,000 places, each pointing to the next, the first
  one marked. The sieve is done with rings and no number: for each place not yet struck, a ring is made with a place
  for each place from the mark to it and rolled along the row from the mark; each time the ring comes round to its join
  the row's place under it is struck, the first time excepted. The places never struck are the primes (Eratosthenes'
  sieve, as wheels). Nothing in it looks at a label. Seven labellings: numerals; letters in order (a to z, aa, ab and
  on); the same letters shuffled; a to z round and round; five fruit round; one letter everywhere; nothing at all. 430
  primes each time, in the same places, none wrong. With the letters in order they stand at b, c, e, g, k, m, q, s, w,
  ac, ae, ak; shuffled, at whatever letters lie there. So the labels are paint and the places are the row's (R1705).
  What the row does need is the mark and the pointers to the next: a first place and an order, the join opened (the
  ring and the row, above). A bag of letters with no next has no places and no primes. What does turn on the labelling
  is which labels stand at the primes when the labels go round a ring, and that is a ring of K again, geared to the
  row. Round 26 letters, the primes past the first turn stand at 12 of them (a c e g i k o q s u w y), 31 to 38 each to
  3,000; round ten numerals at 4 (1 3 7 9); round seven letters at 6. The labels left out are the ones a ring inside
  the K ring strikes, or the join itself where K is prime. Classical: the sieve; the equal shares among the labels left
  in are Dirichlet's (from memory, not looked up). No new number (R1698).
- **The sieve as reads and writes.** Tom, of the letters: "this is important clue and it connects to read write
  somehow" What the sieve did, set out as acts, with one thing added and checked in scratch (not committed). There are
  three acts and no other. A ring is made, with a place for each place from the mark to a place nothing has been
  written on. The ring is rolled along the row, K places at a time, the row never held whole. And each time the ring is
  at its join, something is written on the row's place under it: which ring, and a pointer back along the row that
  steps one place for each crossing (the crossings kept as a place; R1704's n = qK + r with r at the join). Nothing
  else is written and no label is looked at. Over 3,000 places: 430 rings begun and 6,416 crossings written, the same
  under numerals, shuffled letters and nothing. What the record holds, read back by following what was written from a
  place down to places with nothing written: the place's factoring with its repeats, right at every place (wrong 0);
  one reading only, whichever way the pointers are followed (places with more than one reading 0; unique factoring, as
  the record agreeing with itself); as many rings written at a place as it has different prime factors (wrong 0); and
  every pointer back points at the place that, turned by that ring, gives this one (wrong 0). The places with nothing
  written are the primes. So the letters work because the number was never in the place. What a place is,
  arithmetically, is what the rings wrote there; a prime is a place no ring wrote on, and so the place where a new ring
  begins (R1712). The split falls where Tom's conjecture above puts it: the rings are the capacity, K places rolled
  along N and N never held; the record is the writes; and each write here is a join crossed and nothing more, an
  instance of R1704's conjecture (the bit a cycle keeps is whether its handover crossed the join). The note's reading,
  not shown beyond the sieve: that a write in general is a join's crossing recorded. What a write is stays not
  understood (R1706). Asked "is this classical", looked up (three encyclopedia pages, a thin search): yes, the
  mathematics. Marking the multiples of each prime and taking the unmarked for the primes is Eratosthenes' sieve.
  Striking each composite once is in Euler's proof of the product formula, found again as a linear sieve by Gries and
  Misra (1978). The wheel rolled along the number line, marking where it touches, is Pritchard's (1979 to 1987). Not on
  those pages, and from memory: keeping the smallest factor at each place so that factorings are read back. Not found
  stated there: that the sieve asks nothing of the labels, and the sieve said as rings rolled, joins crossed and a
  record written. The first is the structuralist's commonplace; the second is this note's wording, and a wording, not a
  result. No new number (R1698).
- **Circles are the double vantage's.** Tom, told that classical pays π only over all the primes together: "if it's
  using circles, that is the dhv" It sorts the two tellings of the sieve. The classical one uses circles that have a
  size. Pritchard's wheel is "a circle of circumference" the product of the primes so far, rolled along the number
  line; the wheel method begins "write the numbers 1 to n in a circle"; and π comes in where every prime's count is
  multiplied into one total (§6). A circumference, a count round and a total over all the primes are each the whole
  taken: closed from outside, the double vantage's (R1704's "closed from outside by a total, π or N"; R1032 gives it
  the word circle). The telling above uses rings: places joined last to first, made by pairing off against the row with
  no count taken, rolled K at a time with N never held, and no π. Closed from inside by the join, the single vantage's
  side. The two give the same primes and the same factorings at every place (the checks above), so here the sieve by
  rings is a reproduction, in the single vantage's terms, of what classical tells with the double vantage's circles
  (R1598). That they agree here is found, not owed: the two are different things and need not agree (the next bullet).
  Two cautions. A classical author may mean the circle only as a picture of counting round; what the telling needs is
  still a circumference, a number, where the ring needs a join. And this note, R1704 and the paper had themselves said
  "circle" for the joined ring ("K places are a circle by one join", "the line's circle"): by Tom's sentence that word
  is the double vantage's, and "ring" is the one for places joined. They are reworded since (R1711), "circle" kept
  where classical or the double vantage speaks and in quoted words. No new check; no new number (R1698).
- **The two vantages are not the same, and need not agree.** Tom, of the bullet above: "shv and dhv are not the same.
  they are fundamentally different, that typically give identical resukts but need not." Where they part among the
  primes, checked in scratch (not committed; both numbers classical). The ring's side says a share, fixed from the
  rings alone: on the rings of 2, 3, 5, 7, 11 and 13 the share of places on no ring's join is 192/1001. The row's side
  says a count, the row held to its end. Over whole turns of the six rings geared, 30,030 places a turn, the two are
  equal to the unit: 5,760, 40,320 and 172,800 at 1, 7 and 30 turns. Over a row that is no whole number of turns they
  differ, here by under two places (1,000 places: 190 counted, 191.81 by the share). That is the typical case, and why
  the two are taken for one. They part in earnest when the rings in play grow with the row. A sieve of a row of x
  places uses every ring up to the root of x, and one turn of all of those geared is far longer than the row (about
  10⁴¹⁵ places for x = 10⁶): the row is never a whole turn, nor any large part of one. The share on no join times the
  row, against the primes counted between the root and x, stands at 0.974, 0.999, 1.013, 1.034, 1.048 and 1.057 for x =
  10³ to 10⁸, and tends to 2e^(−γ) = 1.1229 (Mertens' theorem; the sieve's known overcount; from memory, not looked
  up). So the share from the rings alone and the count along the row are two numbers, and need not be one: the same
  over whole turns, where the row closes as the rings do, and apart where the row is cut at a mark and an end the rings
  do not have. It is one of the seams (R1606), of the kind where the questions differ (R1612): a share asked of rings,
  a count asked of a row. Neither number is wrong and neither is new (R1698). Since Tom's "Record the ruling" his
  sentence is a ruling (R1710).
- **The first conjecture, tried on three more records.** Tom: "Test the conjecture" R1704's first conjecture is that
  the join is how reads and writes are connected, and a write has been a join's crossing in three places: the bit a
  cycle keeps, a slot among K, the sieve's marks. Three records in this note had not been asked: pairing off (R1709),
  the balance (R1709) and parallax by a moved pivot (R1708). Each procedure was run as it stands, and beside it a ring
  of pointers made of that procedure's own things, stepped round, its join's crossings counted (scratch, not
  committed). Pairing off: the smaller lot is the ring, rolled along the larger; the tally is the crossings, what is
  left over is the place the roll stopped at, and that many places are the next ring (2,000 pairs of lots up to 200,
  8,993 acts, wrong 0). It ends when a ring lands on its own join, and that ring is the two lots' common measure (2,000
  of 2,000; Euclid's). The balance: the two lots together are the ring, the walker B places from the mark, and each
  move carries the arc from the mark on again; the tip is whether the carried arc crossed (1,500 pairs, 12 tips each,
  wrong 0). Parallax: the link is the ring, halved each move and rolled along what the last move left over; the move is
  the crossing (450 records of 14 moves from the ring of four, wrong 0). So in all six what is written is how many
  times round, and what is not written is the place, which is what the next act starts from: n = qK + r again, q
  written and r held (R1704).
- **What that test can and cannot say.** It could hardly have failed: any record that is a division with a remainder is
  a count of crossings, by what division is. What was open was whether the ring is the procedure's own, and it is in
  each (the smaller lot, the two lots, the link), though for the balance the ring is built from the lots and is nothing
  a beam shows. Three things came out that were not put in. A place on the join has two records: 501 of the 1,500 pairs
  gave two records of tips, one with the crossing counted on arriving at the mark (level falls to B) and one on leaving
  it (level falls to A), and they are all and only the pairs whose carried arc lands on the join. The ring does not say
  which; a rule does (classically 0.1000… and 0.0111…; the tie named in R1646). Which ring is not settled by the share:
  for the same B/A the balance's tips and the cycle's bits (the handover in slopes, the horizon crossed) agree in the
  first bit always (2,978 of 2,978, the corner) and then part (0.92 and 0.78 of pairs at the second and third, then
  about a half), the balance stepping by doubling a place along the link and the cycle by the turn; only the corner's
  bit is the same on both. And a crossing is not all of a record: the sieve also leaves a pointer where it crosses, and
  every record keeps its crossings in order, which no crossing says. So the conjecture has six instances and no
  exception, on a test that could not easily have made one. What a write is beyond a crossing counted (the rule at a
  tie, which ring, the pointer left, the order kept) is where it stays not understood (R1706, R1713). Classical
  throughout: division with remainder, Euclid's taking away in turn, a number's binary digits as the crossings of a
  place doubled round (from memory, not looked up). No ruling; no new number (R1698).
- **The tie.** Tom: "Follow the tie" A tie is a place that lands exactly on the join, the one thing the test above
  found that the ring does not decide. Checked in scratch (not committed). First, what lands is the stage's own. The
  edges of K equal-heat slots are the places the K-fold step takes to the horizon or home: all 780 edges for K = 2 to
  40 land (to 60 figures), and a slot's middle goes to the corner, as far from both as a place can be. So an edge is a
  landing, and a tie is a paint's place being one of the stage's edges. Second, an edge belongs to both slots it parts,
  and that is all the two records are. Of the 11,175 shares B/T with T up to 150, 485 land under the balance's halving;
  each has two records, and the two are neighbouring slots every time (485 of 485); the rest have one. They land
  exactly when the share in lowest terms has a power of two beneath. Third, what does not land comes back: all 10,690
  others return to a place had before (the pigeonhole; the longest round 148). So a record of whole lots either ends at
  a landing or repeats; a share of two lengths with no common measure does neither under halving (classical, not
  checked here).
- **Divisibility is a tie.** Rings of every size from 2, rolled along 3,000 places, are at their joins at 18,497 places
  past their first turn, and the places no shorter ring lands on are 430, the primes. Where a ring of k lands is where
  k divides, so a place's arithmetic is its list of ties and a prime is a place with none (R1712, said as ties; R1715).
  In a read of a continuous paint a tie almost never happens, the edges being K places among a continuum; on a row of
  counted places ties are all that is written. Counted lots always land on rings of their own: pairing off ended on a
  landing, the common measure, for every pair of lots up to 150 (22,500 of 22,500). Lengths with no common measure
  never do: the diagonal against the side gives 1, 2, 2, 2 and so on, and the golden cut 1, 1, 1, for 40 acts with no
  landing, in whole numbers (Euclid X.2, from memory), though the share comes round again each act. And whether counted
  lots land turns on the ring: the same 22,500 pairs land under halving the link in 734 (3.3%). So a record of counted
  lots that ends needs rings made of the lots themselves. Last, the ties two rings share: of the 2,046 edges of halving
  the link ten times, the only one that is also an edge of halving by the handover is the corner (classically Niven's
  theorem: a rational slope is a rational part of the turn only at home, the corner and the horizon; from memory). That
  is why the balance's tips and the cycle's bits agree in the first bit and no further.
- **What the tie says of a write, as a reading.** A record ends only at a landing. At a landing the ring leaves two
  neighbouring slots and a rule picks one. Counted things always land on rings of their own lots, and a continuous
  paint almost never lands on any. Passing the join and landing on it are one event on a row of counted places and two
  with a continuous paint, where the passings go on without end. Not shown: that the choice at a tie is what "written
  as a choice" means (R1647), or that a write is a landing. What a write is stays not understood (R1706, R1713).
  Classical throughout: two expansions of a fraction with a power of two beneath, the pigeonhole, Euclid's taking away
  in turn and its not ending for the diagonal, Niven. No ruling; no new number (R1698).
- **Is this classical.** Tom, of the paragraph in the paper on what the mathematics says of a write: "Is this
  classical" Looked up (seven encyclopedia pages, a thin search): yes, the mathematics, and its shape too. Division
  with a remainder, a = bq + r with q and r unique, the quotient had by taking b away again and again, is Euclidean
  division. A number's binary digits as a place doubled round, "shifting the binary point one bit to the right", is the
  doubling map, called there the angle doubling map; whole shares come back ("eventually periodic"), those with a
  finite expansion "reach the fixed point 0", and such a share "has not one, but two distinct representations",
  "0.1000… = 0.0111…": the tie and its two records. Euclid's algorithm is given as multiples taken away until what is
  left is less, the last one left that is not nothing the common measure, "for natural numbers and geometric lengths",
  pictured as a rectangle covered with square tiles. That a rational slope is a rational part of the turn only at 0 and
  ±1 is Niven's theorem for the tangent (Lehmer 1933 for the sine and cosine; Niven 1956). And a record as the pieces
  an orbit visits in turn is a field of its own, symbolic dynamics ("itinerary of point with respect to the partition";
  Hadamard 1898, Morse and Hedlund 1938), in which a ring rolled along a row is the coding of a rotation, a cutting
  sequence (Sturmian words; Johann III Bernoulli 1772, Morse and Hedlund 1940), tied there to the slope's continued
  fraction. So the marks "from memory" above are lifted for those. Not found in the parts of the pages read: that
  taking away in turn never ends for lengths with no common measure (*Elements* X.2), and that the tallies are the
  ratio's continued fraction; both stay from memory. Not on any page: the quotient as what is written and the remainder
  as what is held (the nearest is a routine's comment, "record quotient bit"), divisibility said as a tie, or a record
  said to be relative to a ring. Those are this note's wording, and a wording is not a result. No new number (R1698).
- **That it all falls out of the single vantage.** Tom, told that nothing in the mathematics is new: "That it all falls
  out of shv feels new" The chain, step by step, with what each step stands on. One: a single vantage holds one
  hemisphere, no size and a finite capacity, K places (R1703, R1702; the premise). Two: a finite capacity with no last
  place must close, so the K places are a ring, joined last to first (R1704; shown, the pigeonhole). Three: the ring
  has no N in it (R1675, R1706). Four: anything longer than K laid on it wraps, n = qK + r, and the ring holds r and
  cannot hold q (R1704; shown). Five: so q, if it is had at all, is had somewhere else, as a record; this is the one
  place the chain says that something must be written, and it is R1704's first conjecture, not shown. Six: a ring
  rolled along a row of things lands where it divides, so divisibility, the primes, the common measure and a number's
  digits are what rings do on a row (R1712, R1715; shown, in whole numbers). Seven: K equal shares need a map, and the
  cycle repeating makes it the Cauchy (R1702, R1686), whose edges are the places that land and whose corner is the one
  edge every halving shares (shown). So two classical bodies, the Cauchy and the arithmetic of whole numbers, come out
  of one premise about a vantage.
- **What that chain puts in, and where it runs the other way from classical.** Put in, and not from the vantage: that
  what is read is a relation space (R1684); linear recombination, for the Cauchy (R1686); a row of discrete things for
  a ring to be rolled along, without which there are no ties; same or different, asked of two pointers; and a mark, for
  anything to be counted. Not had from the chain: N, what does the writing, an amount in a unit, mass. The order is the
  reverse of the classical one. Classical begins with the whole numbers, all of them, and gets the ring of K as what is
  left when multiples of K are ignored; here the ring comes first, from the capacity, and the whole numbers come after,
  as the record of times round. That reverse order has its own classical form (the whole numbers as the windings of a
  circle; Poincaré 1895, from a record), and a finite machine that can hold only a remainder is the automaton's
  commonplace (from memory, not looked up). Whether the Cauchy and arithmetic are derived together from one premise
  about a single vantage was searched next (the bullet below) and not found. By the series' own test (R1598, R1619)
  that leaves it a candidate for new as an assembly and a derivation, on a thin search; it names no number the
  classical account lacks (R1698). Ruled since, as a candidate (R1716).
- **Searched: the two derived together.** Tom, asked whether to search before recording it: "Yes" Fifteen web searches
  and four pages opened (20 Dec 2026). Not found: the Cauchy and the arithmetic of whole numbers derived together from
  one premise, and nothing that joins them through an observer, a vantage, a finite capacity or a ring of K places. The
  nearest, each classical and each short of it. The Cauchy from a point: a Brownian particle begun at a point of the
  upper half-plane first leaves it with the Cauchy's law whose parameter is that point, and real linear fractional maps
  carry the family into itself (McCullagh 1996, as an encyclopedia page quotes him; the Poisson kernel); the point
  there stands in a plane held whole, with no capacity. Arithmetic in the same plane: the modular group's Farey
  tessellation, where the edges a geodesic cuts spell a continued fraction (Series 1985, *Journal of the London
  Mathematical Society*, from two later accounts); so the Cauchy and Euclid's pairing off have one classical home, and
  no source was found saying the two in one statement. The Cauchy as the limit law of an arithmetic record: Dedekind
  sums over ln k (Vardi 1993, as later papers cite it), the sums of {kα} − ½ over ln n (Kesten 1960, the same),
  cotangent sums, and the logarithmic derivative of zeta (Najnudel and Nikeghbali 2026, arXiv:2609.15862, the abstract
  read); each is a statement about a paint (R1699), not a common derivation. At a prime: the tree with p + 1 edges at
  every vertex whose far end is the line of shares at p (Bruhat and Tits; from summaries), and the tangent's
  multiplication there under its classical name, Rédei's functions, which permute the p + 1 places exactly when the
  multiplier shares no factor with the ring's count, and compose as multipliers do (Ding and Zieve, arXiv:2103.08128;
  from summaries); §5's handover is the multiplier 2, into and not onto, as that rule gives. The whole numbers from the
  ring: the circle's loops are the whole numbers (the fundamental group; Licata and Shulman 2013, arXiv:1301.3443,
  prove it with the circle given as one point and one loop, and the whole numbers defined beforehand as a datatype of
  their own, then shown to match; read in the paper since); and the carry is the classical name for the crossing
  written, a 2-cocycle that builds the remainders at 100 from two copies of the remainders at 10 (Isaksen 2002,
  *American Mathematical Monthly* 109(9), 796–805, crediting Dolan; from an encyclopedia page). The automaton's
  commonplace found no source in one search and stays from memory. What classical has and the chain has not: a home
  where both live (the half-plane with the modular group; the line at every prime and at the line together). What the
  chain has and was not found there: the premise, a finite capacity with no N, and the two got from it in one order.
  Not searched: books, the full papers, the constructive and finitist literature beyond one search. So the candidate
  stands as an assembly and a derivation on a thin search (R1619), with no number the classical account lacks (R1698).
  Recorded so after the search (R1716).
- **The circle given, the ring built.** Tom, as R1716 was recorded: "Classical takes the circle as a given, we build it
  up." It is what the search's nearest pieces share. McCullagh's point stands in a half-plane held whole; Series's
  geodesics cross a plane already tiled; Poincaré's loops go round a circle that is there; Licata and Shulman's circle
  is given, as one point and one loop. In each the closed thing comes first and from outside. The chain begins a step
  earlier, from a capacity of K places with no last place, and the ring is what that must be (the pigeonhole), closed
  from inside by the join (R1711). What the build still puts in is the capacity itself and what the bullet above lists;
  it is not from nothing. Folded into R1716.
- **Searched deeper: where classical builds a circle.** Tom: "Search deeper" Twelve more web searches; one paper read
  in part (Licata and Shulman 2013, its first four pages), one read whole as a page (Chin, Jung and Markowsky 2019),
  two encyclopedia pages; still no book. The two derived together, or a circle built from a finite capacity with the
  whole numbers and the Cauchy after it: still not found. What was found narrows the candidate. Step two has classical
  names: a cyclic order on a finite set is the same as a permutation with a single cycle (axioms from Huntington 1916,
  1924; an encyclopedia page), and one thing applied over and over in a finite set gives a tail and then a cycle, the
  cycle alone when nothing is left behind (a semigroup with one generator, its index and period; the *Encyclopedia of
  Mathematics*). Steps three and four have one too: a cyclic order K unrolled along a line is Z × K, its universal
  cover, with coverings of n turns for finite n (the same page); that is n = qK + r as the pair (q, r), and the whole
  numbers are given there to unroll with. Where classical builds a circle, it builds it from the whole numbers already
  had: as the Z-torsors, from the whole numbers and their successor (Bezem, Buchholtz, Grayson and Shulman 2021,
  *Journal of Pure and Applied Algebra* 225, 106687; from a summary), or as the completion of the finite rings at a
  prime joined one inside the next (Prüfer's group; an encyclopedia page). Licata and Shulman give the circle as a type
  with one point and one loop and define the whole numbers beforehand; their proof turns a path on the circle into its
  winding number. Numbers got after a geometry have a classical precedent of another kind: von Staudt's throws (1857),
  a field from constructions on a line already given (an encyclopedia page). What every finite machine together can
  tell of a number is classical too: the profinite numbers (Pin 2009, from a summary), which is the note's "all stages
  at once". The Cauchy and windings meet in Spitzer's law (1958, as later papers give it): the turns of a Brownian path
  about a point, over the logarithm of the time, tend to the Cauchy; the law of a record again (R1699). Chin, Jung and
  Markowsky get the Cauchy from the Brownian exit of the half-plane and carry the handover, ½(x − 1/x), to z ↦ −z² on
  the unit circle, the circle given. Not found: a finitist arithmetic that wraps (Van Bendegem's has a largest number);
  the Cauchy from a finite thing with no angle, sphere or circle; whole numbers got from a bounded observer. So the
  ring from a finite capacity and its unrolling are classical lemmas, each with the whole numbers or the circle given
  first. What is still not found is the order (the capacity first, the whole numbers as what the unrolling records) and
  the Cauchy in the same chain. Tom's sentence takes one refinement from this: classical takes the circle as given or
  builds it from the whole numbers; it was not found building it before them. Recorded since (R1717).
- **Classical treats the Cauchy as a write, and the searches show it.** Tom, after the searches: "classical trears
  cauchy as a write" It is R1699's line, and the two passes are a tally of it. Every Cauchy they turned up, sorted by
  its use: as the law of a record or of a draw, nine (the ray at an even angle; the ratio of two normal draws; the
  Brownian particle's exit, McCullagh 1996, whose paper fits the parameter to draws; the law kept under maps, Chin,
  Jung and Markowsky 2019; Dedekind sums, Vardi 1993; the sums of fractional parts, Kesten 1960; cotangent sums; zeta's
  logarithmic derivative, Najnudel and Nikeghbali 2026; windings, Spitzer 1958); as a kernel made to total 1 with π so
  that a mean can be taken, one (the Poisson kernel); as the map a capacity of K places is laid on with no total, none.
  So where classical has the Cauchy and arithmetic together, the arithmetic comes first and the Cauchy is how its
  records fall: the turns counted, then their law. The chain has it the other way round, the map on the ring before
  anything is recorded (R1700, R1716). With R1717 that makes two reversals, one for each body: classical has the circle
  given and the whole numbers first, the chain the ring first and the whole numbers as the record; classical has the
  Cauchy as the law of a record, the chain as the map before the record. That this is why no joint derivation was found
  is a reading, not shown, and "write" here is the working wording, the law of a record (R1713). A tally of what two
  thin searches returned, not a survey of the Cauchy's literature. No ruling beyond R1699.
- **Has the Cauchy been connected to the primes.** Tom: "Has cauchy been connected to primes" Yes, classically, in four
  ways, and none of them the chain's. One, as a paint: the primes that leave 1 when divided by 4 are sums of two
  squares, a² + b², and their angles fall evenly round the circle (Hecke 1918, 1920; narrow sectors Kubilius, Ricci,
  and lately Rudnick and Waxman, arXiv:1705.07498), so their slopes b/a fall as the Cauchy; it is §7's even paint and
  the paper's GPD. Two, as a total: the Cauchy's total, π, is a product over the primes by their kind (Euler; Dirichlet
  1839), §6's product of 8. Three, as a kernel: the real part of zeta's logarithmic derivative is a sum of the Cauchy's
  own shape, one at each zero, of width the distance from the middle line, and the explicit formula sets that sum
  against a sum over the powers of the primes (Guinand and Weil, from summaries); Najnudel and Nikeghbali 2026 give its
  limit law, the Cauchy. Four, by analogy: the closed geodesics of the modular surface stand to its group as the primes
  to the whole numbers, and their linking with the trefoil, over their length, falls as the Cauchy (Sarnak's note and
  his 2008 letter, by the trace formula; Mozzochi 2013; windings, Burrin and von Essen, arXiv:2209.06233; from
  summaries). Not found in one search: a theorem that the primes' own places on the row, or their gaps, follow a Cauchy
  law. By use (the tally above) these are a paint's law twice, a total and a kernel: the Cauchy as a write (R1699),
  with the primes had first. What was not found is the connection the chain makes: the same ring whose landings leave
  the primes as the places no shorter ring lands on (R1715) being the ring the Cauchy is the map for (R1716), nor the
  heat at a prime under that name (§1; searched before). Six searches in all for this, no paper opened.
- **The crux, in Tom's words.** "K discrete pointers come from cauchy density, which can point to anything, and are
  connected continuously is the crux of it" Three things in one sentence, each already ruled apart. The pointers point
  at anything (R1705). They are connected last to first, the join, which is all the continuity a read has (R1707); that
  the join is how the discrete connects to the continuous is his second conjecture, half shown (R1714). And they stand
  on the Cauchy density: the edges of the K slots are laid from the map and K alone (R1700), and it is the one map on
  which a ring of K lies evenly, each slot the last one turned (R1706). Together they are R1702's package said from the
  pointers' side, and steps two, three and seven of the chain (R1716). One word needs his answer before any ruling:
  "come from". R1706, in his words, has it that "k has the pointers, not cauchy", K being the single vantage's and the
  capacity's, and the Cauchy creating nothing. Both hold if the count, K, comes from the capacity and where the K
  pointers stand comes from the Cauchy density; then "come from" is "are laid on". If he means the density makes the
  pointers, that reverses R1706. Not ruled until he says which.
- **An assembly, in Tom's words.** "It's a large assembly of interconnected ideas", said when asked whether the K
  pointers come from the Cauchy density or are laid on it. Read here (ours, not ruled) as declining an order: R1702 had
  already withdrawn one, the capacity, the thumb and the map coming as one package, each implying the others and none
  first, so "come from" need not name a source, and R1706's wording stands as it is (the Cauchy creates nothing; K has
  the pointers). What the assembly holds, and what joins each idea to the next: a ring of K pointers, closed by the
  join (R1704, R1707); what a pointer points at, anything (R1705); the one map a ring of K lies evenly on, the Cauchy
  (R1700, R1706); the ring rolled along a row, giving divisibility, the primes and the tie (R1712, R1715); pointers
  compared, parallax (R1708); two things tipped, a share of strength (R1709); the two vantages, different and typically
  agreeing (R1710); and the chain that runs through them from the single vantage (R1716, R1717). Its claim is the
  assembly's, each piece classical and cited. What is missing from it is the same as before: what a write is (R1706,
  R1713), and R1704's two conjectures, which would join reads to writes and the discrete to the continuous if shown.
  The question of "come from" is left as it was, not ruled.
- **All you need, in Tom's words.** "The Capacity of the read and the single vantage is all you need to create the full
  geometry. That is important because the forcing a vantage has everything needed for a relation space." Set against
  the rulings (a reading, ours, not ruled). The vantage's share: one hemisphere faced has a home and a horizon, two
  ends anchored and different (the direction faced and the one across it, R1689), with no size, so only how they stand,
  from all a to all b; that is a relation space, and the one identified (h and v, R1692). With no size the exchange has
  one place it leaves unmoved, the corner (R1677, R1718). The capacity's share: K places with no last place close into
  a ring by the join (R1704), and K equal shares need a map (R1702). Together: the ring is joined through the horizon,
  so neither end is kept fixed, and of the ways a and b recombine linearly only the turn fixes no end (adding fixes
  one, scaling two; classical, R1686), so the map a ring of K lies evenly on is the Cauchy (R1706). What the remark
  would change: R1716 lists "that what is read is a relation space" (R1684) among what the chain puts in; on this
  reading the forced vantage has it, and it is no separate premise. What stays put in for the geometry: linear
  recombination (R1686), still named. Two cautions for the wording. A vantage is never the thing it holds (R1642,
  R1694), so "has", as Tom says, never "is". And "the full geometry" needs its owner said: the read's (the corner, the
  exchange, the heat, the K slots, the bit) follows as above; geometry held whole, with sizes, the circle and π, still
  takes a declaration, V = H (R1694), which R1631 has as the same declaration as the thumb, carried and then declared
  for the whole. Recorded since (R1719).
- **What about depth.** Tom: "We talk about v and h but what about depth" Answered from the paper (§10, "Three
  parties", "Two thumbs crossed"), nothing new. Depth as a direction is already there: it is the direction faced, home,
  the relation every slope is taken against (s = v/h, h along the read's direction). What "h and v" leaves out is the
  second direction across, v₂: in space the relation space is [h : v : v₂], two slopes a direction, two thumbs crossed
  square to the read's direction, the stage the 2D Cauchy, every pair keeping its corner, the near field in both a
  third (R220, R221, R1564). Depth as how far is not read: [h : v : v₂] is the same when all three are scaled, so
  everything along one direction lies at one pointer (R1635); how far comes from pointers compared across a link, in
  thumbs (R1708), or along a surface as a slope against one's own height (`ground.html`, `depth.html`). What this
  leaves open for the chain (R1716 to R1719), which is stated with one thumb: with two, the horizon is a ring of
  directions across and not one direction; the pointers lie on a plane of slopes, addressed as face, ring and bearing
  (CBU run 7); the bearing closes on itself with no horizon, the reach from home closes through the horizon; and what
  the join is there, one join or two, is not worked. Not ruled.
- **Two points, three points.** Tom: "two points create a relation space between h and v. Three points to create a
  relation space between h v and z" Read here (ours, not ruled) with the points as poles. Two points are the two poles
  of the chord, h + v = 1, every way the two stand, its weight dh/(h² + v²) and its corner the midpoint (R1646, R1670).
  Three points are the three poles of a triangle, h + v + z = 1, every way the three stand; the paper has this as the
  third party, written v₂ (§10, "Three parties"; R220, R236 to R240), without the one line that a point more is a
  relation more. The weight on the triangle is dv dz/(h² + v² + z²)^(3/2), the 2D Cauchy carried there, with a root
  where the chord's has none. Checked in scratch (25 digits): its total over the triangle is 1.5707963…, the same
  number as the chord's total (classically a quarter of a circle of unit radius and an eighth of a unit sphere are both
  π/2; a total, so a completion, R1639); the part where h is the greatest holds a third, and each pair's corner, the
  line where two of the three are equal, halves it; the three lines meet at the triple corner, h = v = z. So each pair
  of the three points is a two-point relation space with its own corner, and no one of the three is depth before a pole
  is faced: depth is whichever is faced. n points give n relations and the same once more (R225). One caution on the
  letter: z already stands for a complex reading in the papers ("reads add as z₁ + z₂"; "find the z"), and the third
  relation is v₂ there. Recorded since (R1721), with a, b and c for the letters.
- **a, b and c.** Tom: "H and v imply geometry, how about a b and c" Read here (ours, not ruled): this is the paper's
  own order (R1682). A relation space is stated in a and b before any geometry (*Reads and Writes* §1, "Relation a and
  relation b"), and h and v are its example in geometry (Part II). So the third is c where the relation space is stated
  and v₂ where it is drawn as directions (§10), as a and b are h and v there. Two points: a + b = 1, the chord. Three
  points: a + b + c = 1, the triangle, weight db dc/(a² + b² + c²)^(3/2), the corners of its pairs the lines a = b, b =
  c and a = c, meeting at a = b = c; the numbers of the bullet above are unchanged by the letters. z is left to complex
  readings; c is elsewhere only the ratio a drawing is off by (c ≠ 1, R1614), in Part II. One thing the letters do not
  settle. The paper says "a relation space is a pair. Three parties are three pairs" (§1, "More than two"), and that
  with three parties the cycle is still a pair's: a direction of three does not compose with a direction, and of two,
  three and four parties two alone have both a composition and a handover that leaves the stage as it was (§5;
  `plans/pair-three-parties.md`). So "a relation space between a, b and c" is either the paper's three pairs drawn
  together or one relation space of three, a step past the paper's line. The triangle's numbers are the same either
  way. Recorded since (R1721): one relation space of three.
- **Adding to a.** Tom: "Adding to A subtracts from B and C." Read here (ours, not ruled) as the paper's own test,
  asked of three: "does more of a mean less of b because of what a and b are?" (§1). With a + b + c = 1 more of a is
  less of b and c, and nothing is added to make it so; by that test the three are one relation space, where the paper's
  line is "a relation space is a pair". What the trade fixes and what it leaves: it fixes how much b and c lose
  together and not how the loss falls between them. With two the trade is the whole of it; with three there is one
  freedom more, and that freedom is b against c, a pair. So three points hold two freedoms, not three: of the three
  pairs' shares the third is the product of the other two, (b/a)(c/b) = c/a. On the triangle's weight the two are not
  alike (scratch, 20 digits). b against c, whatever a is, is halved at its corner b = c (0.5 at a = 0.3; the 2D Cauchy
  is even in the bearing, classical), so the pair inside keeps the stage. a against the other two does not: a greater
  than b + c holds 0.21635 of the weight, a² greater than b² + c² holds 1 − 1/√2 = 0.29289, a the greatest of the three
  holds a third, and along b = c half the weight is passed at a = 0.39011, not at a = b = c. So with three there is no
  one place that is both a's corner against the rest and its median; that agrees with §5's "its corner not its median"
  for three parties. No new number (R1698). Recorded since (R1721).
- **No adding, a sweep.** Tom: "But you don't actually add and subtract. It's a sweep over all possible values." Read
  here (ours, not ruled): this is the standing rule for two, said of three. The sweep is every way the parts stand,
  given whole and at once, and nothing on it moves (R1643, R1584, R1673). So a + b + c = 1 is not something done to a,
  b and c. It says which ways of standing there are, and the triangle is all of them at once: the sweep of three. "More
  of a is less of b and c" compares two places in that sweep; no place becomes another. The bullet above is to be read
  so: its "lose", "falls" and "the trade fixes" are comparisons between places, and its "two freedoms" says that a
  place in the sweep of three takes two shares to say, where a place on the chord takes one. The numbers there are
  shares of the whole sweep's weight and stand as they are. The paper's §1 has the same slip in its own words: "a gain
  on one side is a loss on the other", "the trade is the relation", "if the trade has to be added". They mean the
  comparison, and could be reworded to say so. One sweep over every value of a, b and c also reads as one relation
  space of three, not three sweeps. Recorded since (R1721); the word "sweep" itself is dropped (R1720).
- **Sweep and relation space.** Tom: "You can't index into a relation space for example. So a sweep and a relation
  space are the same. Should we drop sweep.?" What the paper has now: §1 defines the sweep as every way the two can
  stand, all at once, and §3 says a read "holds a relation space whole: the sweep, every way a and b stand"; that is
  one thing named twice. "Sweep" also has to be fenced off from what the word suggests (not walked, run or covered,
  R1584; not iterated or indexed, R1643, R1596), which "relation space" does not need. Counted: 54 uses in *Reads and
  Writes* (34 in Part I) against 85 of "relation space"; 68 in CLAUDE.md; 54 pages. What each use would become, read
  from Part I: "the sweep", "the whole sweep" are the relation space; "one sweep, one bit" and "log₂ K sweeps" are
  reads, R1664's own words; "the next sweep" is the next read; "a sweep about a direction" (three parties, §5) is the
  pair about it. One use has no word ready: the open sweep against the sweep between two picked points (R1670), which
  would be a relation space with a horizon and one without. And "relation space" already serves both for the kind (h
  and v, R1692) and for each case of it (two points and every way they relate, R1679); "sweep" was carrying some of the
  second. Ours: drop it from new writing and from the paper's body, keep it in quoted rulings, in SPN, in the pages'
  names and in draw's papers, with one line saying it is the older word. Recorded since (R1720).
- **Corner and balance point.** Tom: "How about renaming corner to balance point, relation space balance point" What
  the word is doing now. "Corner" is geometry's: it is the corner of the square chart, where v has filled against a
  full h and h begins to empty, at 45° once drawn; that is the same objection as h and v had (R1682). The paper already
  leans the other way in two places: §1's table gives an interferometer's corner as "balanced", and the beam is "level
  at the corner" (§5; R1654). a = b is the two relations in balance, and with three a = b = c (R1721). Three cautions.
  First, in statistics the balance point of a weight is its mean, the centre of gravity, and the place meant here is
  the stage's median with no mean to be had (R1718, R1605): the name invites the one reading the series guards against,
  so it would have to be defined as the balance of a and b, the place the exchange leaves unmoved, never the balance of
  a weight. Second, §1 lists the loads on a balance beam among buckets, "not relation spaces" (R1681), and the beam is
  the candidate picture for a write's tip, the paint's (R1654, R1709); the beam's tilt is the relation, its loads are
  not, and the name sits close to the loads. Third, the size: 178 uses in *Reads and Writes* (87 in Part I), 90 in
  CLAUDE.md, 81 pages, three pages named for it, draw's papers ("the corner (π/4)"), and R1718's wording "the corner,
  the stage's median" recorded today. Compounds would follow: the corner step, a pair's corner, the triple corner (a
  balance line and a balance point in the triangle). Ours: use "balance point" where the relation space is stated, Part
  I, as a, b and c are used there, with the one guarding sentence; keep "corner" where it is drawn, Part II and the
  pages, as h and v are kept. Recorded since (R1722), with the word nexus.
- **Nexus or apex.** Tom: "How about nexus or apex" Looked up. "Apex" is already in 34 files here, and for the other
  end: the wedge's apex is home, where one stands ("Stand at the apex and look down the triple corner", `wedge.html`),
  visual solid angles have "a common apex at the point of observation", and the solar apex is a direction of motion. In
  the triangle of three an apex is a vertex, all a. As "the top" it is true only of the weight in one chart: on the
  chord the weight is 2 at a = b and 1 at the ends, on the triangle 3√3 at a = b = c and 1 at the poles, but in shares
  the heat is greatest at home; and a top needs a weight, where the place meant needs none (R1718). "Nexus" is in no
  file. It carries no geometry, no weight and no statistic, so neither the mean nor the beam's loads come with it; it
  says a meeting place, and this place is where near and far meet, the one edge of a read at K = 2, where the
  exchange's two sides meet, and with three where the pairs' lines meet. It does not say a = b, so it would be defined,
  as "corner" was. One thing sits near it: the join is also a place of connecting (the last pointer to the first,
  R1704), at the other side of the ring from this place, and the two must not be run together. Ours: of the three
  offered, nexus; then balance point; not apex. Recorded since (R1722).
- **Focus.** Tom: "How about the relation space focus" Looked up. The series has said it: a page is named "the focus is
  the corner" (`focus.html`), and *Reads and Writes* §8 has "the point picked is where the read is finest, the focus at
  the corner" (R500, R701). But the word does three other jobs in the standing rules. The thesis sentence has the stage
  "focused to the corner and diffuse past it" (R1653), and the handover acts "on the focused slot": there focused is
  the whole near half, home to the corner, and the corner is where it ends. K sets "how focused or diffuse" a read is,
  "small K a focus" (R1661): there it is a read's spread, no place. And a focus is a pivot: GSC's "4,000 foci" (§12),
  and in the three apps' rings the focus f is the chip at slope 0, home (R1574). It also says something of the weight,
  that the read is finest there, which holds on the chord (2 at a = b against 1 at the ends) and in logarithms, not in
  shares (finest at home) and not in the angle's chart (flat); the place meant needs no weight (R1718). In its favour:
  5 uses in the paper and 7 in CLAUDE.md, so the other jobs could be reworded (the near slot; sharp or spread; pivots).
  Ours, of the four offered: nexus, balance point, focus, not apex. Recorded since (R1722).
- **The relation space and the cycle.** Tom: "Seems like the relation space is all you need to assemble the read write
  cycle." Set against what is recorded (a reading, ours, not ruled). What the relation space has with nothing added:
  two ends, which are a bit's two values (R1647); the nexus, the one place the exchange leaves unmoved, which is the
  single edge of a read at K = 2, so that read is which side of the nexus, the sign of a − b, and half the weight lies
  each side for every weight the exchange keeps (R1718); and no size, so no N. A bit kept has two ends and every way
  they stand, which is a relation space again, the next read (R1645). So one turn of the cycle at K = 2 (a read, a bit,
  the next read) is stated in the relation space's own terms. What is added for the cycle to repeat on the same stage:
  how relations compose. The handover lays the kept half over the whole by a share composed with itself, s ⊕ s, and
  only under the Cauchy are the later bits fair and independent (CBU; R1702, R1686); R1692 counts "composed by the
  turn" in what a relation space is, R1719 keeps linear recombination as the one thing put in, and which of the two is
  meant decides whether this is "all you need". K past 2 asks nothing more: a write of K slots is a synthesis of log₂ K
  reads at K = 2 (R1664; BYS). What the relation space does not give: which side is kept, the play's (R1669, R1705);
  who carries a bit from one cycle to the next (open, R1664); and what a write is, not understood (R1706, R1713), so
  "assemble" holds of the cycle's frame and not of the write itself. Against R1719: there the forced vantage has a
  relation space; here the relation space is enough for the frame, and the vantage's other share, a finite capacity, is
  met at K = 2 by the nexus. No new number (R1698).
- **The write needs scale.** Tom, asked whether how relations compose is the relation space's own or put in beside it:
  "Leave it. The write needs scale." The question is left as it stands. The remark set against what is recorded (a
  reading, ours, not ruled). A relation space has no size and one read has no scale (R1635), which is why the last
  bullet could state a read, a bit and the next read in the relation space's own terms and could not state the write.
  Scale is recorded as coming three ways, none of them one read's: two reads from pivots a link apart, the pointers
  compared, give a place in thumbs (parallax; R1635, R1708); a count gives a size (R1607); and the double vantage has
  scale by declaring V = H (R1635). The first is the least, two pivots and the gap between them, and a link carried
  between pivots is already counted a write where the thumb is not (R1639). What the remark stands beside: R896 allows
  "write" two ways, a thing with a size or an amount in a unit, or the slot a cycle keeps. The remark is the first; the
  second has no scale, a slot among K being a place among K slots and not a scale in thumbs (R1665, R1640). Both are
  working wording (R1713), so nothing recorded is contradicted, but the two do not say the same thing, and which stands
  is Tom's. Where the scale is in the cycle: the handover lays the kept half over the whole again and so drops how far
  the nexus moved. In the old read's shares the kept half's own nexus stands at √2 − 1 (the near half kept, 2s/(1 − s²)
  = 1) or at √2 + 1 (the far half, ½(s − 1/s) = 1), each the other's inverse, so the new thumb is that many of the old:
  a scale in thumbs, had only by holding two reads together, and it takes a root where everything a read does is
  rational (R1649, halving needs a root and a choice; R1657, the write's price). So the place where the cycle leaves
  the relation space's own arithmetic is the place where the scale is. Classical (the half-angle slopes); worked by
  hand, nothing run; no new number (R1698). Not ruled: that the slot kept is no write until a link is carried, and that
  the record of moves is the write.
- **Where relation space becomes geometry.** Tom: "Maybe the relation space becomes geometry when a b becomes h v with
  length". Set against what is recorded (a reading, ours, not ruled). It agrees with where the line already falls:
  geometry is the relation space's completion, h and v as directions from a point plus sizes (R1694, R1682), and the
  two relations get sizes only in the double vantage, which gives a and b the breadths H and V and declares them equal
  (R1681, R1674). It joins the last bullet: a length is a scale, so if the write needs scale and geometry is the
  relation space with length, the write stands on geometry's side of the line, which is what "write geometry" already
  says of writes put together (R1679, R1651); that the single write does is not ruled. Two things the remark leaves to
  settle. First, the letters. As recorded there are three steps, not two: a and b where the relation space is stated; h
  and v where it is drawn as directions, still unit relations with no length (R1721, the case rule); and H and V, the
  breadths, with length. In those letters the remark reads "when a and b become H and V", and h and v with no length
  are still relation space ("relation space is h and v", R1694). Read the other way, with h and v themselves carrying
  length, the middle step goes and the case rule changes: a and b the relations, h and v the lengths. Second, how much
  length. One length changes nothing a read holds: the thumb named as a length is only a zoom (R226, R1633), the shares
  the same at every size. A scale takes two lengths, one told against the other (R1709), or the two declared equal, V =
  H, which is where the circle, angles and π come in (R1694, R1613). So "with length" is exact as "with a length for
  each, and the two set against each other". What length first makes askable is how far apart two places of the
  relation space are, and that takes a root (from all a to all b is √(H² + V²), √2 thumbs at V = H) where its square
  does not (Wildberger's quadrance, R1600): the same border as the last bullet's √2 − 1 and √2 + 1. Classical; nothing
  run; no new number (R1698).
- **a and b are h and v.** Tom: "Seems like they are the same thing a b is h v. So H becomes A and V becomes B". Set
  against what is recorded (not ruled until Tom says). That they are the same thing is already recorded from the other
  side: one relation space is identified, h and v, and whatever is anchored and turned is h and v itself (R1692,
  R1693). The letters a and b were brought in as the neutral ones, with h and v the canonical example and not the
  definition (R1682), and R1721 kept both, a and b where the relation space is stated and h and v where it is drawn as
  directions. Taken as one thing, the middle step of the last bullet goes: two letters in two cases, a and b the
  relations with no length, A and B the same two given lengths, and "the relation space becomes geometry when a and b
  become A and B" says the change in the letters themselves. V = H is then B = A, V* is B*, the third party is c and C
  where it was v₂ and V₂, and the case rule (never read v as V) is the same rule in the new letters. What it would
  touch, counted: in *Reads and Writes* h 127 times, v 86, H 106 and V 78 (V = H 25, V* 7), nearly all in Parts II and
  III, whose titles name h and v; in CLAUDE.md H 107 and V 89, with its section on the case of h, v, H and V; most of
  the 103 pages, and draw's papers and labs, use H and V. What it would meet: A and B are already in the paper as two
  strengths on a beam, read (A − B)/(A + B) = a − b (R1654, R1709), which fits, being amounts of the two relations; as
  a baseline B and as two balls A and B, which would take other letters; and A is also the article, so the length is
  best never left to begin a sentence. Not decided: how far the rename goes (the paper's three parts and the rules
  file, with the pages and draw keeping theirs as they kept the sweep and the corner, R1720 and R1722, or new writing
  only). Recorded since (R1724): the paper's three parts and the rule in the rules file; the pages, the plans and draw
  keep their letters.
- **No length in the assembly.** Tom: "it interesting to me that the assembly does not require lengths, it could
  represent anything if they meet the rules of relation space." Set against what is recorded (a reading, ours, not
  ruled). What the assembly puts in is listed (R1716, R1719): a single vantage's finite capacity of K places with no
  size and no N; that a and b recombine linearly; and, for the arithmetic arm, a row of discrete things, same or
  different and a mark. No length is on the list, and "no size" is. It is used twice: with no size there is nothing of
  the two ends but how they stand, which is what makes them a relation space (R1719), and with no size the exchange
  leaves one place unmoved, the nexus (R1722). So the remark is exact, and a little stronger than "not required": the
  read's side of the assembly is stated on the absence of size. A length first comes in at the completion, where a and
  b are given the lengths A and B and B = A is declared (R1694, R1724), Part II of the paper. "It could represent
  anything" is recorded from two sides already. What a and b are made of is not asked: whatever two things are anchored
  and turned are a and b itself, not an analogy to them (R1693). What the K places hold is not asked either: the
  pointers of the ring may point at anything (R1705). The rules a pair has to meet are three: anchored (neither had
  without the other), different (not two lots of one stuff), and composed by the turn (R1689, R1692), the turn being
  the one way of composing on which a ring of K lies evenly, since only it fixes neither end (R1719). The rules are
  also what keep "anything" narrow. Buckets fail the first: a conserved total does not anchor two pools (R1681, R1688).
  Pairs under a boost or a shear fail the third: an event's time and place, energy and momentum (R1692). So far what
  meets all three is one relation space met in several stuffs: a vector's components, an oscillation's height and rate,
  amplitudes, polarization, an interferometer's outputs (Part III). What the remark adds to that is the test of a
  candidate: the three rules, not a likeness to directions or to space, so a candidate need not be spatial at all
  (`plans/relation-spaces.md`). What it does not give is a number: that the assembly fits more stuff predicts nothing
  by itself (R1698); a K named in some stuff before its data would. Classical piece by piece; nothing run.
- **The key idea, in a line.** Tom: "the key idea about a relation space is that it's just a density heat map. hottest
  at the apex where the relations are in balance. from that balance point a read can snoothky allocate its read
  capacity across it. but the capacity is just pointers to the paint, not the paint itself ." Set against what is
  recorded, clause by clause (a reading, ours, not ruled). *A density heat map.* Recorded: the relation space is given
  whole as a density map, never a value or a place on it (R1540, R1643), and the Cauchy is the map a capacity is
  calibrated against (R1700). One thing rides with it: the relation space alone gives the nexus and no weight; the map
  comes with how relations compose, the turn (R1686, R1719), so "just a heat map" is the relation space with its
  composition. *Hottest where the relations are in balance.* True in the relation space's own frame, the chord (R1618),
  and checked in fractions: the weight da/(a² + b²) is 1 at each end, 8/5 at a quarter of the way and 2 at a = b,
  greatest there and mirrored about it. It is the chart's, though: in the slope chart the heat 1/(1 + s²) is greatest
  at home (1, against 1/2 at the nexus), and the angle's chart is flat (R1648). What holds in every chart is that the
  place of balance halves the heat, the two sides equal by the exchange with nothing totalled (R1718). The recorded
  word for the place is the nexus (R1722); apex was left as home's word and balance point as a mean's, and the remark
  is kept in Tom's words. *Allocated smoothly from there.* Recorded as the capacity calibrated against the map, K
  equal-heat slots laid from the map and K alone, the nexus the first edge (R1700, R1702), naming no one who allocates
  (R1332). On the chord "smoothly" has a size: the weight varies by a factor of two and no more, so K equal-heat slots
  are narrowest at the nexus and widest at the two ends, mirrored, the widest over the narrowest √2 at K = 4, 1.668 at
  K = 8, 1.952 at K = 64 and tending to 2 (scratch); no slot is starved and none is past reach, where in the slope
  chart the last slot runs to the horizon without end (R1630). The capacity is finest where the two relations balance
  and half as fine at all a and at all b. The slots themselves are discrete; what is smooth is the map they lie on
  (R1707). *Pointers to the paint, not the paint.* Recorded word for word: the capacity is a ring of K pointers, each
  pointing at whatever shows up there (R1706), and nothing said of the stage turns on what is pointed at (R1705). The
  four clauses are four rulings in one sentence; what the sentence adds is their order, the map first, the place of
  balance on it, the capacity laid from that place, the paint last and not held. Classical piece by piece (the
  half-Cauchy on the chord; the quantile quantizer for equal slots); no new number (R1698); nothing run.
- **Closed and open, by the lengths.** Tom, as a table (his lines joined by strokes): "closed / relation A = 10.
  relation B = 20. ellipse / relation A = 10. relation B = 10. circle / open / relation A = 10. relation B = A. DHV /
  relation A = Pivot. relation B = thumb SHV". His first version had the double vantage under closed and moved it. Set
  against what is recorded (a reading, ours, not ruled). The grouping is by what is known of the two lengths, and it is
  the recorded line between a shape that declares nothing and a vantage that rests on a declaration: "only a completed
  shape held whole, V and H known, declares nothing" (R1580). Closed: A and B both known, an ellipse where they differ
  and a circle where they are equal. Open: a length is missing. In the double vantage A is had and B is declared equal
  to it, never measured (R1613), so its amounts are off by B*/A until a bridge. In the single vantage neither is sized
  (R1681). The relations are the same in all four lines: a and b are each length in its own unit, and on the ellipse x
  = A cos t, y = B sin t the share b/a is tan t whatever A and B are, so the ellipse, the circle and the double
  vantage's circle are one relation space with one nexus (R1614: an ellipse is the circle in other units); the 10 and
  the 20 enter only where amounts are wanted. Two things to keep straight. First, "open" has a second sense in the
  record: the double vantage's figure is closed, a circle with a total and π, closed from outside (R1711); what is open
  in it is what is known of B. The single vantage is open in both senses, no figure and no total, its K places a ring
  closed from inside by the join (R1704). Second, the single vantage's line. As recorded the pivot is a point and
  belongs to neither relation; the thumb is the gap from the pivot to the picked point, named A as a length (R1633,
  R1724), and no B is given. So in the table's terms the two open lines differ in one thing only: A is the thumb in
  both, and the double vantage declares B = A where the single vantage declares no B and takes its thumb for the median
  (R1580, R1631: the thumb and B = A are one declaration, carried and then made for the whole). The ladder is then both
  lengths known, one had and the other declared, one had and the other not given. Tom: "not given = NA". So the last
  line reads A = the thumb, B = NA, and NA is read as "not applicable", not as a value that is missing: a read is given
  no B at all (R1633), where a missing B would be the true breadth B*, a writer's. Classical; nothing run; no new
  number (R1698).
- **K slots over the map, the classical optimum.** Tom: "this is I think is where we can lean on classical, what is the
  optimal way to lay k over a density map"; "let's create a relation space. how about blue to red. the mean would be
  green. this is the paint." Classical quantization theory answers by what is asked of the layout, and gives two
  answers. Asked to carry the most bits, the best layout is the one with equal weight in every slot (the quantile
  quantizer, the quantizer of greatest output entropy; Messerschmitt 1971): exactly log₂ K bits, which is the layout
  this note and R1644 already use. Asked for the least mean-square error in a chosen coordinate, the best is Lloyd's
  and Max's (Lloyd 1957, printed 1982; Max 1960), whose slots at large K crowd as the cube root of the density (Panter
  and Dite 1951; Bennett 1948; Zador's 1/(1 + r) power for an r-th power error). The citations are from memory and were
  not looked up. Worked in scratch on the chord, the density 1/(a² + b²) made to total 1: at K = 8 equal weight carries
  3.0000 bits at an rms error of 0.03675 of the chord, its widest slot 1.668 times its narrowest; Lloyd–Max carries
  2.9872 bits at 0.03577 (the cube-root rule 2.9873 and 0.03577; widest over narrowest 1.195); even widths carry 2.9708
  bits at 0.03601. At K = 64: 6.0000 bits and 0.00462, against 5.9864 and 0.00448, against 5.9690 and 0.00451. So on
  the chord the two optima stand close: the mean-square layout gains about 3% in error and gives up about 0.013 bits,
  and its slots are nearer even. In the slope chart they part altogether: the cube root of 1/(1 + s²) has no finite
  total (it grows as 3·S^(1/3): about 13.9, 64.6 and 300 out to s = 10², 10⁴ and 10⁶), so no mean-square layout exists
  there, the Cauchy having no variance, the missing mean said again. The mean-square answer needs a ruler in a chosen
  coordinate and changes with the chart; equal weight is the one layout that is the same in every chart, and a read has
  no ruler (no size, R1681), so the classical answer that fits the read is the equal-weight one. Blue to red as the
  paint: wavelength laid evenly along the chord from all a at 450 nm to all b at 650 nm, green (550 nm) at the nexus.
  The eight equal-weight slots have their edges at 483, 509, 530, 550, 570, 591 and 617 nm and point at about 467, 496,
  520, 540, 560, 580, 604 and 633 nm: five of the eight between 520 and 604, the greens and yellows held finest, the
  blue and the red ends coarsest. The slots are laid before the colours and are the same whatever is laid on them
  (R1705, R1700); the colours are the paint, as Tom says. Two cautions for the wording. Blue and red light mixed in
  equal parts is magenta, not green, so the example is a spectrum laid along the relation space, never blue and red as
  the two relations (two bands of light are two pools, R1688). And green at "the mean" holds on the chord, where the
  weight is mirrored about a = b, so mean, median and nexus are one place; in the slope chart there is no mean, and the
  word that holds in every chart is the stage's median (R1718). Classical throughout; nothing run; no new number
  (R1698).
- **The relation space is N, K a subset.** Tom: "k would only show a portion of the relation space at once."; asked
  whether the portion is of the paint or of the relation space: "the relation space is N. k would just be a a subset of
  n." Where this stands against the record. It agrees with R1685, which names the whole the N relation space and what
  is held in K slots the K relation space; with R1707, where a ring of K lies inside every finer ring and inside the
  line's ring; and with "browse n, k at a time". It differs in wording from R1675 and R1678, which give N to the paint
  (the river) and say the whole relation space is held at every K. K places can be a subset of a finer ring of N places
  in two ways, both exact. Spread: where K divides N the K-layout's edges are every (N/K)th edge of the N-layout, so
  the K places reach from all a to all b and hold the whole coarsely, which is R1675's reading. A stretch: K
  neighbouring slots of the N-layout, a window. The stretch is what a read is after a write (the working wording,
  R1713): K slots laid over the kept slot j are slots jK to jK + K − 1 of the K² layout, and after m writes the read is
  a stretch of K among K^(m + 1), its place the record of the writes, m digits in base K. Checked in scratch at K = 8
  for slots 0, 3 and 7: the 64-layout's nine edges about the slot, turned back by the slot's near edge and stepped
  eightfold (slopes held as pairs, three doublings), land on the 8-layout's nine edges to 1.2·10⁻¹⁵. So the first read
  is the spread and every later read a stretch, and a stretch is itself a whole relation space (home at its near edge,
  the horizon at its far edge), which is why a read cannot tell which it is (R1707). The toolbar is the stretch: K
  buttons showing of N, turned to the rest. "A portion at once" reads as the stretch. Not ruled: which of the two Tom
  means, and that N is the relation space's and not the paint's, which would be a new ruling refining R1675 and R1678;
  no ruling is changed here. The page "Blue to red" draws the spread. Tom, next: "the relation space should be pi/2".
  That is R1603, his own ruling: the whole relation space, from all a to all b, totals π/2, the same in every chart (on
  the chord the area under 1/(a² + b²), 1.5708 by the page's sum). Read with the lines above, the whole that K is a
  subset of is that total, a weight and not a count: an equal-weight slot holds π/2K of it (π/16 at K = 8), a read
  after m writes spans π/2K^m, and each of its slots π/2K^(m + 1). The total is a completion (R1639): the slots are
  laid without it, by halving from the nexus and tangent addition, as the page's script does. That N is this total and
  not a count is read from his three lines together and is not ruled. Since ruled, on his yes and in his words (R1727):
  the relation space is N, whole it always totals π/2, and K, the capacity to read, is a subset of it. Still not ruled:
  the stretch or the spread, and that the whole is a weight and not a count. Corrected the next day (R1728; Tom: "no,
  the relation space is always the same. it points to n, but it is not N. it is the slope if we used h and v."): the
  relation space is not N. It is always the same, the slope through every value, and N is what it points to; what
  stands is the total π/2 and K as the capacity to read. The bullet's title and its reading of N as the total are
  superseded. Classical (nested partitions, digits in base K); nothing run; no new number (R1698).
- **No N needed: a proportion points.** Tom: "think about it, with a relation space, we dont need N. each relation is
  of unknown size, but with proportion we can point to N". Thought through. A relation's size is not given and is not
  needed (R1681: neither is sized): scale both relations by any one factor and the proportion b/a is unchanged, so a
  place in the relation space is a proportion and nothing else. Classically this is the projective line: a point is a
  ratio a : b, the pairs (a, b) and (λa, λb) the same point for every λ (homogeneous coordinates). A proportion is then
  a pointer that needs no N. The same proportion points into a paint of any size: half way is half way along ten things
  or a million, as a quantile does (the median is the proportion ½, R1718), and what it points at is whatever shows up
  there (R1706). N would be needed only to turn the proportion into a count, the n-th thing being the proportion times
  N, and that step is never the read's: it is a count, the record's or the double vantage's (R1607, R1675). So the K
  proportions that are the slots' edges, laid from the map and K alone (R1700), point into N whatever N is, an endless
  one included, whose far end is the last slot's (R1630). This is why the slots on the page "Blue to red" do not move
  when the paint is changed. Read this way it also answers the point R1728 left open, how "it points to n" stands with
  the pointers being K's: the relation space gives the proportions, every place there is to point from, and K is how
  many of them are held (R1706). What a proportion does not give: how many things there are, and one thing among N when
  N is more than K, which takes more reads, about the logarithm of N to the base K, and their record. Ruled on his yes
  (R1729): no N is needed, and a proportion points to it; the reading of K as how many proportions are held is still
  not ruled. Classical (the projective line, quantiles); nothing run; no new number (R1698).
- **N is unknowable, so K is not based on it.** Tom: "n is unknowable, so k is actually not based on n". What the
  record already has: the K slots are laid from the map and K alone (R1700), K is the single vantage's and the
  capacity's (R1703, R1706), and the cost is fixed from K whatever N (R1658). So nothing that lays K asks for N, and
  the remark says why it could not: a read never has N (R1675, R1729), so nothing a read is held in can be taken from
  it. What it adds to the last two bullets. K is not a part taken out of N, not a fraction of it and not sized by it:
  there is no K/N a read has, and the same K stands over a paint of ten things, of a million and of an endless one.
  This sets aside the reading "k would just be a a subset of n", said with the line R1728 withdrew: K is K places to
  point from, each a proportion (R1729), and what they point into is N, of whatever size. It also bears on the point
  R1728 and R1729 left open, how K stands to N: K does not stand on N at all; the K proportions point into it. What
  does grow with N is not the read's: the reads it takes to single out one thing among N, about the logarithm of N to
  the base K, and their record (R1607). Classically the same: the K quantile levels j/K are named before any data and
  whatever the sample's size. One word to watch, not ruled: N is unknowable to a read; a record of writes counts a
  total and the double vantage declares one (R1607), so "unknowable" is read here as the read's, and whether he means
  it of N altogether is his to say. Ruled on his yes (R1730), with his next words, "k is simply the capacity to read":
  N is unknowable to a read, K is not based on N; whether N is unknowable altogether is still not ruled. Nothing run;
  no new number (R1698).
- **K small relative to N.** Tom, of the page "Blue to red", which had offered ten things under 64 slots: "k should
  small relative to n." The page now offers no fewer than a thousand things to its 64 slots at most. Read beside R1730
  the two do not collide. K is not based on N: nothing that lays the slots asks for N. That K is small relative to N is
  said from outside, by whoever holds both numbers (a writer, the page's maker); a read has no K/N to compare (R1730).
  It names the case the slots are for: a few places holding however many things there are, N held K at a time (R1675,
  R1658), an endless N included, where K is small relative to it whatever K is (R1630). With K at or above N every
  thing could have a place of its own and nothing would be culled; on the page that showed as slots with no thing in
  them. Not ruled. Nothing run; no new number (R1698).
- **K as the games toolbar has it.** Tom, of the page "Blue to red": "k is all wrong. see the games toolbar". The page
  had cut the whole strip into K slots, each holding N/K of the things, a quantizer's bins. The games toolbar
  (`RING_CAUCHY` and `makeRing` in games.html) does another thing, and the page is rebuilt on it: the N buttons share
  one turn evenly, button k at the turn (k − f)·π/N from the focus f, each laid along the bar by its slope at P times
  it, with P set so the focus's neighbours stand a pitch apart; a button past the bar's ends is off until the bar is
  turned to it. K is then the number of buttons the bar shows at once, the bar's width over the pitch, and N is browsed
  K at a time (his earlier "the toolbar in games does this, k is the number of buttons that are visible", "you browse
  n, k at a time", "k would only show a portion of the relation space at once"). What the page shows, checked in a
  browser. With N at 30, 1,000, a million or not given, and room for 3, 7 or 9, the bar shows exactly its room: K is
  not taken from N (R1730). With N at 12 the things spread toward the ends and fewer show (5 with room for 7, 7 with
  room for 9). The density of the turn at the bar's ends is 0.41 at N = 12 with room for 9, 0.88 at N = 30 with room
  for 7 and 0.999879 at N = 1,000: where K is small relative to N the bar holds a short stretch next to the focus,
  where the density is flat, and the places stand evenly. The first thing stands next to the last (the join, R1704),
  and with N not given the only way to N is to turn the bar and count until the join comes round (R1607). How it sits
  with the record: of the two readings left open by R1728 and R1730 this is the stretch of neighbours, not K places
  spread across the whole. It does not sit with R1675 and R1630 as they stand ("throttled, not truncated", the whole
  held in K slots at every K, the last slot's far edge the horizon): on the toolbar what is past the bar's ends is not
  held, it is turned to. Which of the two the series means, or whether both stand as two uses, is his to say. Not
  ruled. Nothing run in the repo; no new number (R1698).
- **A true relation space, and why the toolbar is not one.** (21 Dec 2026; Tom, of the page rebuilt on the games
  toolbar: "is this a true relation space?"; "let's create a true relation space, the toolbar is not.") His ruling on
  the toolbar is his; the reasons here are the note's reading. The toolbar's stage is a and b (the direction to the
  focus and the one across it, composed by tangent addition), but as shown it is not the relation space: (i) the bar
  shows only a stretch near all a, its end at the slope (K/2)·tan(π/N), 0.011 at N = 1,000 and K = 7, 0.37 at N = 30,
  1.21 at N = 12 and K = 9, and no part of a relation space is a relation space (R1643); (ii) its layout gives each
  thing one N-th of the turn, tan(π/N), so it asks N and the total, closed from outside (R1711), where a place asks
  neither (R1729, R1730); (iii) its slopes run both ways from the focus, two relation spaces back to back, joined at
  the horizon. The page "A relation space" (the same artifact, rebuilt) shows one whole: the chord from all a to all b,
  the density 1/(a² + b²) over it (1 at each end, 2 at the nexus), K places of equal weight laid from K alone (the
  nexus halved log₂ K − 1 times, then tangent addition; no N, no total, no arctangent), each place pointing from the
  edge the 2K layout puts inside it; a marker reads any place (the shares a : b, the slope b/a, the density), and the
  exchange carries it to its mirror. What is played is switched and the stage does not move: polarized light, a and b
  in light itself (R1693; the share passing a polarizer along a is a²/(a² + b²), 99, 92, 78, 60, 40, 22, 8 and 1% at
  the eight places), or a row of things, paint only, where a place points at thing ⌊xN⌋ + 1 and that one step takes N
  (349 of 1,000, 348,327 of a million at the third place of eight; with N not given the place still points and no count
  is had). Checked in a browser: each place's weight, by a plain sum under the curve, π/2K to six places at K = 2, 4,
  8, 16 and 32. What stands open is how such places are browsed when more than K things are wanted singly (R1607's more
  reads and their record), which the toolbar did by turning. Not ruled beyond his words. Nothing run in the repo; no
  new number (R1698).
- **A page that feels like a relation space.** (21 Dec 2026; Tom, of four versions of the page in turn: "k is wrong
  again"; "in don't follow. the entire point of this demo is relation space."; "it does not seem like a relation space.
  iits the full color spectrum not blue and red and it does not wrap around"; "this feels like a relation space") What
  he turned down, in order: K places spread over the whole with a row of N laid on by proportion (a place at thing ⌊xN⌋
  + 1, the cut of N he had turned down before); a row of things slid through a fixed stage (the relation space did no
  work, eight equal boxes would have shown the same); the whole from all a to all b with K showing a portion, painted
  as a spectrum and stopping at its two ends. What he says feels like one: only a and b, a blue and b red, a place's
  colour its own mix of the two; every way they stand from all a to all b and round again to all a, a ring with no
  first place and no last, turned without end; K places showing a portion of it at once, each a proportion a : b that
  stays its own wherever the view goes (95 : 5 to 52 : 48 at the start, 8 places showing a quarter of the way round);
  closer halving the portion and wider doubling it, a tap going into a place, so the count of places all the way round
  (K, 2K, 4K, …) is only how close the view is and K is the same at each. The places are laid by halving from the nexus
  and tangent addition, one step carrying each place to the next and the last to the first (R1706); the page stops at
  twelve steps closer, its own limit. This withdraws two of the reasons the note above gave, as its own reading, for
  the toolbar not being one: that a bar shows only a stretch, and that its slopes run both ways from the focus; the
  page he accepts does both. What still parts the page from the toolbar is that it asks no N (the step is the nexus
  halved, not tan(π/N)) and that a place's paint is its proportion's own. Not ruled, and his to say: that a relation
  space wraps (R1704's ring through all b, where R1648 has two unlike ends), that K shows a portion where R1675 and
  R1630 have the whole held in K slots and R1643 has no part of a relation space a relation space, and whether the wrap
  is the continuous one drawn (all b back down to all a, the relation space met twice a trip round) or a join of all b
  to all a. Checked in a browser: four turns of K from all a pass the nexus, all b and the nexus and return to all a;
  each place's weight equal by a plain sum. Nothing run in the repo; no new number (R1698).
- **π is the full cycle.** (21 Dec 2026; Tom, of the page: "why relation space over pi not pi/2"; then, told that the
  ring is the relation space out and back and offered a ring of π/2 with all b joined straight to all a: "no I think
  you just discovered why pi. it's the full cycle") The page's ring runs all a, all b, all a. One pass, all a to all b,
  is the relation space, π/2 by weight (R1728, R1603); the ring is that pass out and back, π. His reading is that this
  is why π: it is the full cycle. Checked in whole numbers, the step the nexus, (a, b) to (a − b, a + b): two steps,
  one pass, carry (a, b) to (−2b, 2a), all a to all b, the exchange with one sign turned; four steps, the full cycle,
  carry it to (−4a, −4b), so every proportion b/a is itself again, both signs turned and gone from the ratio; eight
  steps bring the pair itself back, (16a, 16b). So a proportion returns after the full cycle and the pair with its
  signs after two. By weight, a plain sum on the chord: one pass 1.570796327, out and back 3.141592654. Classical,
  piece by piece: the Cauchy's total over the whole line of slopes is π (its constant 1/π); a line's direction returns
  after a half turn and an arrow's after a whole one (the projective line, covered twice by the circle); the tangent's
  period. The reading, that π is the relation space out and back, the full cycle, is his; not searched (R1619). How it
  sits with the record: the closing takes no π (the proportion returns in whole numbers, the ring closed from inside,
  R1711), and the number π is still that cycle's weight totalled, a completion (R1639); R1603's π/2 stands as one pass.
  The page says it in a line. Not ruled, and his to say: whether the full cycle is the read–write cycle, and whether
  the pass back is anything but the pass out met in reverse. Nothing run in the repo; no new number (R1698).
- **The page captures what a read is.** (21 Dec 2026; Tom, of the page: "how is the math, it should be simple and
  clean"; "so if you can make it clean as possible"; then, of the page so cleaned: "there is alot going on in this
  demo, it captures what a read is very well") The math as the page now states it, four lines in whole numbers: a place
  is a pair (a, b), the same place when both are scaled alike; one step is (a, b) to (a − b, a + b); two steps are one
  pass, (−2b, 2a); four are the full cycle, (−4a, −4b). A step leaves the weight between two places, (a db − b da)/(a²
  + b²), unchanged (it doubles the top and the bottom), so the four steps weigh the same, one step 1 − 1/3 + 1/5 − …,
  the cycle π. The strip is labelled with the pairs the step gives, (1, 0), (1, 1), (0, 2), (−2, 2), (−4, 0), and the
  page's own arithmetic has no angle and no π: positions between places are read off a finer layout by a straight line
  between neighbours. What stays unclean, said on the page: places finer than the four cost a square root a halving
  (the only steps that close the ring in fractions are the nexus and the exchange; Niven), π is a sum, and one pass
  turns one sign. Laying finer places by adding neighbouring pairs (the mediant, whole numbers only) was not taken: the
  places would not hold equal weight. That the page captures a read is his. Which standing line each part of it answers
  to is this note's reading: K places and no more (R1730); each a proportion, with no size, pointing at what stands
  there (R1706, R1729); equal weight a place, laid against the map (R1700); discrete places on a continuous map
  (R1707); the ring closed from inside (R1704, R1711). Where the page goes past the record stays as the note above has
  it (the wrap; K showing a portion where R1675 and R1630 have the whole held). The page has no write: the tap that
  goes into one place and lays it over the K places again is the nearest thing on it to R1653's kept slot, and is not
  claimed as one (R1706, R1713). Nothing run in the repo; no new number (R1698).
- **One look, one apex, and no circle.** (21 Dec 2026; Tom, of the page: "two apex in the relation space is probably
  wrong, leave the circle to show why it's problematic. the relation side is better visualized as a quarter turn and
  you can approach the horizon but never reach it ."; then "shv is one look from a pivot. it is not panned. the pan
  comes from rotating at the pivot, and that can be a full circle."; then "the problem that I see is that we can't put
  the relation space on a circle it requires two apex") The page was rebuilt to it. The relation space is one quarter
  turn from home, all a, toward the horizon, all b, with one apex, a = b; the horizon's end is open, and going into the
  last place again and again moves it on toward the horizon (its slope 20, 163, 1,304, 10,430, 41,722 in the check)
  with some a always left. The look is not panned along: the pan is the whole look turned at the pivot, held as the
  pair home faces and multiplied, no angle, round a full circle and on, and turning it leaves the relation space and
  its places as they were. The circle of the double vantage stays on the page as the problem: on the relation space as
  a diameter it reaches all b and passes it, comes back through a = b a second time, and its round, π, counts the
  relation space twice. Why a circle needs the second apex, classical and checked in fractions: the exchange, s to 1/s
  (a and b changing places), leaves unmoved exactly the slopes with s² = 1, that is a = b and a = −b; on the quarter
  turn, a and b never negative, only a = b is there, but a closed loop of slopes runs past the horizon into a = −b (one
  relation negative), so any circle the relation space is laid on has two places the exchange fixes (an involution of
  the projective line has two fixed points). That the relation space cannot go on a circle is his, ruled on his yes
  (R1731). That this sits against standing lines is the note's reading, not ruled: the horizon reached (R1630, R1633,
  R1648) against approached and never reached; the ring closed from inside (R1704, R1707, R1711) against no circle,
  where the note's reading is that the pointers can be joined last to first while the relation space they are laid on
  is not, the join a jump from the horizon to home and no continuation through a second apex. The earlier notes' ring
  and "π is the full cycle" describe the page before this; the page now keeps the ring and π only on the circle, as the
  problem. Nothing run in the repo; no new number (R1698).
- **The circle is the turn's.** (21 Dec 2026; Tom, after R1731: "but you can rotate all the way around at the pivot")
  The look can be turned all the way round at its pivot, and that is no circle for the relation space: the circle is
  the turn's. Turning the look by a pair (c, s), home's direction carried to it, moves every direction unless the pair
  is (1, 0): the turn by any other pair leaves no direction where it was (checked in fractions on 80 rational
  directions for turns by (3/5, 4/5), (0, 1) and (5/13, −12/13); the half turn (−1, 0) sends each to its opposite, on
  its own line). So the turn has no apex: it prefers no facing, as R1719 has it ("of the ways a and b recombine
  linearly only the turn fixes no end"). The exchange, inside the look, fixes a = b, the one apex, wherever the look
  faces. The two are kept apart: a full circle of facings, turned through, and the relation space each facing carries,
  a quarter turn from home toward the horizon with one apex, never laid on a circle (R1731). The page "A relation
  space" labels its faint circle "the turn at the pivot: all the way round" and says so in its panel. That the full
  turn is the pan is his (said of the page before R1731); that the turn's circle has no apex because it fixes nothing
  is the note's reading, not ruled. Nothing run in the repo; no new number (R1698).
- **The look sees one hemisphere.** (21 Dec 2026; Tom, of the page: "your showing the full relation space in a quarter
  turn. the look can see 1 hemisphere") The page was redrawn to the note's reading of it: the look from the pivot is
  one hemisphere, it faces the apex, a = b, and the relation space runs right across it, all a at one edge and all b at
  the other, neither edge reached. A place with b's share x stands in the look at (b² − a², 2ab)/(a² + b²) of the
  radius, whole numbers and a division: twice the turn of the quarter turn it replaces, so places of equal weight are
  still equal arcs, now across the half turn. A place's line from the pivot meets the line ahead, touching the look at
  the apex, at (b² − a²)/2ab of the radius, which grows without end toward either edge; the edges' own lines run beside
  it and never meet it, so both ends are approached and never reached (on the page the first place goes in toward all
  a, 83.4 : 16.6 to 99.962 : 0.038, as the last goes toward all b). The hemisphere is the top half of the double
  vantage's circle on the relation space as a diameter, and only that half: the half that would close it is what brings
  the second apex (R1731). The turn at the pivot, all the way round, is unchanged. The quarter turn put the whole
  relation space in a quarter of what the look sees; the hemisphere fills it. Not ruled, and the note's reading: that
  the look faces the apex. It sits against R1719's words, "one hemisphere faced has a home and a horizon: the direction
  faced and the one across it", which put home ahead and the horizon at the edge, so a quarter turn each side; read so,
  the hemisphere would hold two relation spaces back to back and two apexes. Which he means is his to say. Nothing run
  in the repo; no new number (R1698).
- **The turn traces the whole in half a turn.** (21 Dec 2026; Tom, of the page: "rotating the pivot should change what
  part of the relation space your seeing. me guess is that this will trace out the complete relation space") The page
  was changed so the relation space stays fixed on the stage, all a at one end of the ground, all b at the other and
  the apex a = b above the pivot, and only the look, one hemisphere, turns at the pivot; the part of the relation space
  inside the look is the part seen. Turned to the pair (c, s), the look faces straight ahead (−s, c), and the place
  there has b/a = c/(1 + s): rational, no angle, the double turn of the hemisphere read back by the half-turn slope.
  The guess holds, with a split: half a turn, from facing all a over the apex to facing all b, carries the look over
  every place, and the other half of the turn faces below the ground, where the relation space is not (c < 0), and sees
  none of it (on the page, eight eighth-turns: b/a 1, 2.41, all b, then three with none of it, all a, 0.41 and 1
  again). So the turn's circle holds the relation space in one half and nothing in the other, the half a circle would
  need for its second apex (R1731); facing all a or all b the look holds half of it, the edge leaned on and never
  reached. At a closer view the K places follow to the place faced (the portion's middle there, as near as the ends
  allow), and a place tapped turns the look to it. With it the page marks b/a doubling inside the arc (Tom, the same
  day: "the relation space is aggressively compressed at the horizons with cauchy"): each doubling takes about half the
  arc of the one before, and everything from b/a = 8 on, without end, is under a twelfth of the look. The note's
  reading, not ruled: that the half of the turn which sees nothing is the second apex's half. Nothing run in the repo;
  no new number (R1698).
- **Once round the turn is the whole relation space.** (21 Dec 2026; Tom, of the page: "the hemisphere does not follow
  the pivot around. the hemisphere shows the complete relation space, but the center point traces the relation space
  over the full circle.") This corrects the bullet before it, whose page turned the hemisphere. Now the hemisphere
  stays as it is and shows the whole relation space, all a to all b with the apex a = b ahead; the turn at the pivot
  moves only its centre, and once round the circle carries the centre from all a to all b. Equal turn is equal weight,
  so the whole turn holds the whole weight: a quarter turn from the apex puts the centre at b/a = 0.41 or 2.41 (√2 ∓
  1), half a turn at all a or all b, and each eighth moves the K places an eighth of the weight (on the page, 28, 36,
  44, 52 of 64 places). From a place to the turn is rational: u = 1 − 2x for b's share x, doubled twice by tangent
  addition, h = 2u/(1 − u²), the pair ((1 − h²), 2h)/(1 + h²), the handover s ⊕ s twice (R1686). From the turn to the
  place is the same undone, halving with a root twice: h = s/(1 + c), u = h/(1 + √(1 + h²)), x = (1 − u)/2. Turned
  right behind, (−1, 0), there is no centre: all a and all b meet there, and the centre jumps from one edge to the
  other, neither reached. Classically the turn is four times the slope's angle, so the circle is the relation space's
  weight four times over, π/2 to the full turn's 2π. The note's reading, not ruled: that the point behind is the join
  of R1704, met as a jump (R1731's reading of the ring of pointers), and that the relation space is still not on the
  circle, only the centre's run along the hemisphere is laid against it. Nothing run in the repo; no new number
  (R1698).
- **The current look, a second semicircle.** (21 Dec 2026; Tom, of the page: "seems like we need snother semi circle to
  show the current look") The page now has, outside the fixed hemisphere of the whole relation space, a second
  semicircle turned with the pivot, its apex the centre: the look as it stands. A hemisphere is half the turn and the
  whole turn is the whole weight, so the current look holds half the relation space, a quarter of the weight either
  side of the centre, laid as equal arcs. Facing the apex it holds b/a from √2 − 1 to √2 + 1 (0.41 to 2.41); turned so
  the centre is within a quarter of the weight of an edge, it runs on through the point behind, where all a meets all
  b, and holds a part of the far side too, so the look is joined through that point as the ring of K pointers is
  (R1704, R1707), while the relation space under it is not (R1731). The note's reading, not ruled: that this is the
  join. Nothing run in the repo; no new number (R1698).
- **K as the look's capacity, on a page of its own.** (21 Dec 2026; Tom: "explore k using this demo as the template on
  a new debit", after "how do you handle k") A second page, "K, the capacity to read", built from the first, takes K as
  the current look's: K pointers, equal arcs across the one hemisphere the look is, each pointing at whatever place of
  the fixed relation space lies under it (R1706). The look holds half the relation space, so a slot holds 1/K of the
  look and 1/2K of the whole, the same weight wherever the look is turned; once round the turn is 2K slots; one slot
  among K is log₂ K bits. A turn of one slot is a Kth of the half turn, the quarter turn (0, 1) halved as (1 + c, s)
  made a unit for each doubling of K, a root a halving. Turned so the centre is within a quarter of the weight of an
  edge, the look's slots run on through the point behind, all a meeting all b, which falls inside a slot (split) or on
  an edge between two. Laid flat, each slot's line meets the look's line ahead at the slope of its turn from straight
  ahead, the middle slots close and the edge ones without end, which is the games toolbar's layout (button k at the
  turn (k − f)·π/n, set down by its slope): on a strip 2.4 radii either way 2 of 2, 2 of 4, 6 of 8, 12 of 16, 24 of 32
  and 48 of 64 slots fall. Doubling K halves the slot and adds a bit and leaves the look's half unchanged. Not ruled,
  and set against R1630 and R1675, which put the whole relation space, home to the horizon, in K slots: here the whole
  takes two looks, once round the turn. Nothing run in the repo; no new number (R1698). *Ruled 24 December 2026
  (R1813; Tom: "yes, record the ruling that one read holds all"): one read of K slots holds the whole, and the two
  looks are the drawing's; a look drawn at K is half of a read of 2K.*
- **The relation space laid straight, the Cauchy in the look.** (21 Dec 2026; Tom: "I'm wondering if the inner
  hemisphere should be uniform and cauchy used only in the outer circle."; then "yes, try in a new demo.") A third
  page, "K on a straight relation space", built from the second, lays the relation space as the chord a + b = 1, even
  in shares, and keeps the Cauchy only in the look: K equal arcs around it, each pointing at the share under it. On the
  chord a slot's width in shares goes as a² + b², the inverse of the density, so it is widest at the nexus and
  narrowest at the ends, and never more than 2 : 1 (the density 2 at the nexus against 1 at either end). Measured on
  the page: the widest slot of the look to the narrowest 1.13 : 1 facing the nexus at K = 8, 1.55 : 1 three slots off
  it, 1.29, 1.45, 1.61, 1.64 and 1.66 : 1 at K = 2, 4, 16, 32 and 64 with the centre at 65 : 35, and 1.88 : 1 at K = 16
  with the look through the join. So what crowds the edges is the slope, not the share: the doublings of b/a (1/8, 1/4,
  1/2, 2, 4, 8) still bunch toward the ends of the straight chord, because b/a = 2ⁿ stands at the share 2ⁿ/(1 + 2ⁿ),
  and the Cauchy laid on shares is mild. Not ruled: whether the relation space is better drawn straight in shares with
  the Cauchy only in the look. Nothing run in the repo; no new number (R1698). *Ruled 24 December 2026 (R1815; Tom, of
  the ruling Claude proposed: "yes"), of the paper's §1, which had called the chord through the pivot the place the
  read is taken from: a read is taken from home, one end of the chord, and the chord is what is read.*
- **The relation space is a + b = 1, for an anchored pair.** (21 Dec 2026; Tom: "yes. so a relation space is just
  a+b=1"; then "because we use that equation in the pool game engine nice how it all comes together.") As places, yes:
  every way relation a and relation b stand is one point of a + b = 1, neither negative, more of a less of b with
  nothing added or taken (R1681); with three, the triangle a + b + c = 1 (R1721); classically a simplex, in ratios the
  projective line. The equation favours no point, which is why the chord can be drawn even in shares. Two things are
  not in it. The weight: the Cauchy, 1/(a² + b²), is where equal turns land when relations are composed by tangent
  addition, and adding instead gives the even weight on the same line (R1686), so the equation is the stage's places
  and the turn its premise. The anchoring: two pools with a fixed total satisfy a + b = 1 too and are buckets (R1689),
  so the equation does not say that a and b are anchored and different. The nexus does follow, once a and b are named
  alike: the exchange mirrors the chord and leaves only a = b unmoved. The pool engine (`pool-engine.js`) uses the
  equation both ways. A direction is held as a pair (c, s), along and across, c² + s² = 1 (R1604); squared, a = c² and
  b = s², it lies on the chord, and along and across are anchored, so this is a relation space. A cut shot reads it
  off: the object ball leaves along the line of centres and the cue ball across it, sharing the energy as c² and s², a
  full hit all a, a graze all b, the nexus the energy shared equally, along = across, a cut slope of 1 (45°; a
  half-ball hit is a 30° cut, 3/4 : 1/4) (classically the 90° rule, equal masses and no spin; in the engine near it,
  since E_BALL < 1). The page "A relation space" draws the cut from the centre the turn puts on the relation space. The
  split of speed on a full hit, (1 + e)/2 to the object ball and (1 − e)/2 kept by the cue ball (`followPred`), also
  sums to 1, but that 1 is a total kept between two balls, buckets by R1689. In one line: a relation space is a + b = 1
  for an anchored pair, and the Cauchy is what a turn lays on it. The note's reading, not ruled. Nothing run; no new
  number (R1698).
- **One demo, both vantages.** (21 Dec 2026; Tom: "so this is a demo of both shv and dhv. the dhv would be the full
  rotation and storing what we found at each point.") The pages show the single vantage as one look from the pivot: one
  hemisphere, K pointers each pointing at whatever is there, nothing kept from one look to the next. Turned once round,
  the pivot passes every place of the relation space in 2K slots, through the join behind where all a meets all b;
  storing what each slot found as the turn goes leaves a record of the whole at the slots' resolution, a count of
  writes and no declaration (R1607). The note's reading of how this stands to the rulings: R1667 names the record of
  many writes, counted, as a third way to the whole, beside the double vantage, which joins every read into one sphere
  by declaring the whole at once (V = H, π at the total) rather than visiting it; the turn's dotted circle is that
  circle, and it closes behind by a total where the turn crosses the join (R1711, R1731). So the full rotation with a
  record is the counted route to the double vantage's whole, and the two typically agree and need not (R1710): the
  record has 2K finds and no π, the declared circle every point and π. Not ruled: whether the double vantage is the
  full rotation and its record, or the declared circle the record approaches. Nothing run; no new number (R1698).
  *Ruled 24 December 2026 (R1814; Tom, of the ruling Claude proposed: "yes"): it holds the whole as the declared
  circle, and the full rotation and its record are a separate way to the whole, the counted one.*
- **Empty to full is a description, not a relation.** (21 Dec 2026; Tom: "this is a good question. a single relation
  can be empty to full. the more full it is, the less empty it is. but that is not a relation, it just a description of
  the situation,", of whether the whole relation space takes a quarter turn or a full one) One relation, filled from
  empty to full, is x and 1 − x: the more full, the less empty, and the two add to one. That satisfies a + b = 1, and
  it passes §1's test of *Reads and Writes* as written ("does more of a mean less of b because of what a and b are?"):
  full and empty are each other's by what they are. Yet it is one relation said twice, a description of where it
  stands, not two relations standing to each other. What excludes it is R1689's second word: a and b are anchored *and
  different*, not two lots of the same stuff, and full and empty are one stuff and its complement. Along and across are
  two directions; the full and the empty of a glass are one amount. So §1's test is necessary and not sufficient, and
  the chord a + b = 1 read as a fill (b's share from empty to full) is a description laid on the relation space, not
  the relation. The note's reading, not ruled; it bears on R1732, drafted and not recorded (the whole relation space a
  full turn at the pivot). R204's "I don't like the term fill levels" said something near it. Nothing run; no new
  number (R1698).
- **Full or empty by itself is the quarter turn** (21 Dec 2026; Tom: "something can be full or empty all by itself.
  that equals pi/2 or the quarter turn.", answering whether the demos' full turn is a drawing of the facing) The last
  note's description, one thing from full to empty with nothing else, has a measure: a quarter turn, π/2 in the slope's
  angle, R1603's facing. Drawn at V = H (the double vantage's, R1577) a = cos φ runs from 1 to 0 as φ runs from 0 to
  π/2; on the chord a = 1/(1 + s) runs from 1 to 0 over the same slopes, with no angle. Two anchored relations add no
  turn to it: a empties as b fills over the one quarter (classically cos and sin, complementary angles), so the whole
  relation space and one thing's full to empty are the same quarter turn, the relation being the two descriptions run
  opposite. So a relation is a new word for facing, as Tom said, and the facing is a quarter. Read so, the demos' full
  turn at the pivot is the slope's angle taken four times (the turn's pair halved twice), a drawing of the quarter, and
  the head's own turn from home to the horizon is a quarter; R1732 as drafted (the whole relation space a full turn) is
  not recorded and is to be redrafted. The note's reading, not ruled. Nothing run; no new number (R1698).
- **The members, full or empty relative to each other** (21 Dec 2026; Tom: "add a second thing which can also be full
  or empty, but now it is full or empty relative to the first thing. add a third thing, now three things are full our
  empty relative to each other. the relation space is the set of all possible ways the members can be full or entity
  relative to each other.") Built one member at a time. One thing full or empty by itself is one freedom, a share from
  0 to 1, the quarter turn (the last note). A second, full or empty relative to the first, adds a partner and no
  freedom: the chord a + b = 1, still one share, still the quarter, which is why one thing's fill and the relation of
  two measured the same. A third adds one freedom: a + b + c = 1, the triangle of R1721, each member full only as the
  others are empty, a place given by two shares. With n members the relation space is every way n shares stand that
  total 1, n − 1 freedoms (classically the simplex), and the weight on it is 1/|x|ⁿ per unit, |x| the length of the
  shares taken as a vector: 1 where one member is full and the rest empty, greatest at the nexus where all are equal (2
  for two, 3√3 ≈ 5.20 for three). Its total is the share of the whole sphere of n directions that has every direction
  positive, 2π^(n/2)/Γ(n/2)/2ⁿ (classical), a completion (R1639): π/2 for two, π/2 again for three (the octant, 4π/8),
  π²/8 ≈ 1.2337 for four, π²/12 ≈ 0.8225 for five (checked by drawing two million places on each, scratch). So "it
  always sums to pi/2" (R1728) holds for two members and three and not past them; the total depends on how many members
  there are and is never the read's. Tom's sentence is R1684 said in fills and for any number of members; the note's
  reading, not ruled. Nothing run in the repo; no new number (R1698).
- **A new member changes the stage, not the paint** (21 Dec 2026; Tom: "add new relations does not change the paint,
  just the stage") What the last note found changing with the number of members is all the stage's: the freedoms (n −
  1), the weight (1/|x|ⁿ), how dense the nexus is (2 for two, 3√3 for three), the total (π/2, π/2, π²/8, π²/12), and so
  where K pointers lie when laid on it. What a pointer points at is the paint (R1705), and a member added asks nothing
  of it: the same fruit, colours or numbers show up wherever the pointers now point. The old stage is kept whole inside
  the new one: the places where the new member is empty (c = 0) are the chord a + b = 1, an edge of the triangle, so a
  member added loses no way the others stood and adds the ways they stand with it. It is R1705 again from the stage's
  side: the paint says nothing of the stage, and the stage changed says nothing of the paint. The note's reading, not
  ruled. Nothing run; no new number (R1698).
- **A facing a member, π/2 each, up to eight** (21 Dec 2026; Tom: "think about it, a 1 member relation maps the paint
  to pi/2. a 2 member relation maps the paint to Pi. etc to 8 members") Read with a member as a facing (Tom: "a
  relation is just a new word for facing"), each member is one relation space laid side by side with the others, π/2
  apiece, so n members map the paint to n·π/2: one π/2, two π, four 2π, eight 4π. Classically these are the orthants,
  one for each way of choosing the signs: the plane has four quadrants of π/2, the full turn 2π; the sphere has eight
  octants of π/2 each in solid angle, the whole sphere 4π. Two members, π, are a look's half turn, R1624's hemisphere
  as two facings and R1731's "round π counts the relation space twice"; four are the turn at the pivot in the plane
  and, in the same number, a hemisphere of the sphere (2π); eight are the double vantage's sphere held whole. R240
  already reads the other octants as only facings, since a relation is never negative. Why it stops at eight: a
  quadrant and an octant are both π/2 (the coincidence the members note found, the total the same for two shares and
  three), but the next, the sixteen orthants of the sphere in four directions, are π²/8 each, 2π² in all, so the count
  by π/2 ends with the ordinary sphere (classical, sphere areas). This counts members otherwise than the members note,
  where a member was a share (a, b, c) and two shares together were one facing; here a member is a facing. It also sits
  against the demos: they stretch one facing round the whole turn (the turn four times the slope's angle), where the
  orthants put four facings side by side round it, the same 2π carrying one relation space or four. Not ruled; which
  the demos should draw is not settled. Nothing run; no new number (R1698).
- **The stage is configured by the read** (21 Dec 2026; Tom: "this is paint vs stage distinction. why would the paint
  care if the relation space has 1 or 8 members. it doesn't. the stage is configured by the read.") The last three
  notes counted members two ways (a share, a facing) and found totals that change with the count; Tom's answer puts the
  whole question on the stage's side. How many members, how they are counted, the freedoms, the weight, the total and
  where K pointers lie are the stage's configuration, set by the read; the paint is whatever shows up where the
  pointers point and is the same under every configuration (R1705, the stage note above). So which count is right is
  not asked of the paint and need not be settled for it: each is a configuration a read may have. This sits beside "the
  stage is fixed, only thing that changes is play" (R1653): fixed there means the same whatever is played, never moved
  by the paint, and configured here means set by the read, as K is (R1663, K has options; R1702, capacity, thumb and
  map one package). Say the stage is configured by the read, naming no one who configures it (R1332, R1679). Not ruled:
  whether the number of members is a setting like K or fixed by the vantage, as the corner is (R1703). The note's
  reading. Nothing run; no new number (R1698).
- **Why one member or eight is unknown** (21 Dec 2026; Tom: "unknown why a read would be configured with 1 member or 8
  members.") The open point of the note above is answered as open: why a read has the members it has is not known. What
  can be said is where the reason is not: not in the paint, which is the same under every configuration (R1705), so
  nothing measured of what shows up will tell a one-member read from an eight; and not in the total, which follows from
  the count (π/2 to 4π) and does not choose it. It stands beside what sets K, open until routes that share no premise
  agree (R1659), and beside what a write is (R1706, R1713). State the count as a configuration and give no reason for
  it; never say the paint or the play sets it, or that a count is preferred. Not ruled. Nothing run; no new number
  (R1698).
- **Ruled: R1732** (21 Dec 2026; Tom: "record and update the papers and essays. to me this provides a clean reason for
  the stage and the paint.") The six notes above, from "Full or empty by itself is the quarter turn" to "Why one member
  or eight is unknown", are ruled as R1732 where they say the stage is configured by the read and the paint is the same
  under every configuration. What they read beyond that stays not ruled where it is said: whether a member is a share
  or a facing, the quarter turn against the pages' full turn (the full-turn draft once numbered R1732 is withdrawn),
  and why a read has the members it has.
- **A member is a facing, expanded** (21 Dec 2026; Tom: "a member is just an expanded definition of a facing") This
  answers R1732's first open point: a member is counted as a facing, not as a share. One member is one facing, the
  quarter turn, π/2, and n members map the paint to n·π/2, four the turn and eight the sphere held whole (the note "A
  facing a member"). "Expanded" reads as the word carried past two relations: R1106's facing is every way the vertical
  and the horizontal relate, a pair; a member is the same unit whatever stands in it. What the shares counted (a, b, c
  on the chord and the triangle, the simplex's totals π/2, π/2, π²/8) is then how many relations share one whole, not
  how many members there are. One tension is left: three relations make three pairs, each with its own nexus (R1721),
  yet the triangle's total is π/2, one facing's, not three. Whether three relations are one member or three is not
  ruled. The note's reading; nothing run; no new number (R1698).
- **The relation space is every way the facings stand** (21 Dec 2026; Tom: "the relation space is just the set of all
  possible ways the facing stand relative to each other") Put beside his earlier sentence ("the relation space is the
  set of all possible ways the members can be full or entity relative to each other") and "a member is just an expanded
  definition of a facing", the three say one thing: the members are facings, each full or empty, and the relation space
  is every way they stand relative to each other. That answers the tension of the last note. a, b and c are three
  facings, three members, and the triangle a + b + c = 1 is every way the three stand relative to each other; its
  total, π/2, is what that configuration gives, not the sum of three facings' quarter turns. The count n·π/2 (four the
  turn, eight the sphere) is another configuration, facings laid side by side, each its own quarter, not standing
  relative to one another. Both are the stage's (R1732), and the paint is the same under either. It is R1684 ("the set
  of all possible ways two relations stand relative to each other") said of facings and for any number. The note's
  reading, not ruled. Nothing run; no new number (R1698).
- **Ruled: R1733** (21 Dec 2026; Tom: "yes") The notes "A member is a facing, expanded" and "The relation space is
  every way the facings stand" are ruled as R1733: a member is a facing, and the relation space is every way the
  facings stand relative to each other; a, b and c are three members. Still not ruled: the quarter turn against the
  pages' full turn, and why a read has the members it has.
- **Corrected by MEM** (21 Dec 2026; `plans/mem-plan.md`) The note "A new member changes the stage, not the paint" said
  the old stage is kept whole as a face of the new (c = 0 the chord). The places are kept; the weight is not: on the
  face the three-member weight is 1/(a² + b²)^(3/2), not the chord's 1/(a² + b²) (MEM run 1). What a member added keeps
  is the pair's read with the others left free or held in direction (MEM runs 1 and 2).
- **Seen building the pages: the one apex is the positivity's, not the turn's** (22 Dec 2026, Tom: "what did you learn
  from these demos"; "yes"). On `apex.html` a place is a pair turned by small steps; left to itself the turn does not
  stop at all b but runs on into a = −b, and the open page needs a rule to turn it back at the ends. So the one apex of
  R1731 comes from a and b never being negative (R240), put in from outside the turn; drop it and the loop is the
  circle and the second apex comes with it. Each small step costs a square root to stay on the circle: no angle and no
  trigonometric call, roots only (R1697). An observation from building a page, no ruling and no run.
- **Seen building the pages: the beam's ties are R1715's** (22 Dec 2026, Tom: "what did you learn from these demos";
  "yes"). On `tipping.html` the pivot starts at the middle and moves by halves, so it stands only on fractions with a
  power of two beneath; the beam comes out exactly level, a gold bit, just when the share b/(a + b) is such a fraction
  (½ for equal strengths, ¾ for 1 against 3), and otherwise never levels and the halving goes on. That is the tie of
  R1715 (a place landing on an edge, the two expansions of a fraction with a power of two beneath) met on a beam with
  no ring drawn. Two corrections to the page's own account: the record's being the same for the pair scaled alike is
  trivial (a sign is unchanged by a factor k > 0), and the beam forms no quotient but does form products, a·x against
  b·(1 − x); only the question asked of it is a sign. Classical, no new number (R1698).
- **Seen building the pages: the sieve needs the record** (22 Dec 2026, Tom: "what did you learn from these demos";
  "yes"). On `sieve.html` a ring may begin only at a place nothing has landed on, and to know that the page keeps a
  list of every place landed on so far: the record of writes (R1607), without which the rings cannot tell a prime from
  a place a ring has crossed. The row is also laid from a first place, the mark R1716 names among what the arithmetic
  puts in. Both agree with R1712 (the number is the record read back); the page makes them hard to miss. What a write
  is stays not understood (R1706, R1713).
- **Ruled: R1734, the two closures** (22 Dec 2026, Tom: "Record the ruling"). Proposed after the apex page: the ring
  closed by the join "keeps one apex". Wrong as said: the exchange is a reflection on any ring and leaves two places,
  so the join moves the second fixed place from a = −b onto the join rather than removing it. Ruled instead: the circle
  has two apexes alike, the ring one apex (densest, 2 on the chord) and the join (least dense, 1). Open: what the
  join's being least dense means for a read.
- **Corrected: R1735** (22 Dec 2026, Tom: "Record the ruling"). The note above has the ring's two places unlike (2 and
  1); that was the chord's. The half turn s ↦ (s + 1)/(1 − s) swaps the nexus and the join, commutes with the exchange
  and keeps the K slots for even K (fractions), so under the stage's weight they are alike, as the circle's are. The
  ring is the circle folded by the quarter turn: two apexes into one nexus, two ends into one join. The nexus is told
  from the join only by the facing (R1703), or by odd K. The open point on the join's low density goes with it.
- **Ruled: R1736, the join is the horizon** (22 Dec 2026, Tom: "Yes"). Home and the horizon are the join's two sides,
  so a ring of K slots has K edges. In pairs the horizon is (0, b), reached exactly in K steps (a = 0 for K = 2, 3, 4,
  6, sympy); "approached, never reached" is the slope chart's, s = ∞. On the ring the facing meets itself; "meets the
  next" is the circle's.
- **Ruled: R1737, three members closed** (22 Dec 2026, Tom: "Record the ruling"). Turns close the octant only about one
  member (three groups of eight of the cube's turns, each about an axis). About c: the pair a, b joined as a ring, the
  a–b edge folded at its nexus; unmoved all c (4), the pair's join and nexus (2, 2); the triple nexus ordinary. Unlike
  the ring, no closure is free (Euler). Open: whether the axis is what is faced, and whether a read closes three
  members at all.
- **Ruled: R1738, the axis** (22 Dec 2026, Tom: "Record the ruling"). The axis is the member outside the read's pair.
  Closed about c: the a–b ring at every share of c, c's share open and even in its component (edges j/K); reversing the
  pair turns c over, so the axis carries the ring's way round. One pair closes; what is faced is its home. Open: why
  that pair, why that axis.
- **Read: the sky word** (22 Dec 2026, Tom: "Tie the sky word"; "Correct the paragraph"). CBU run 7's word reads by the
  closure about one axis: ring the axis's share, bearing the pair's, quadrants its quarter turns; the face is a mirror,
  not one of its turns. An example in *Reads and Writes* §5, not evidence; no run, no new number.
- **Ruled: R1739, the pair** (22 Dec 2026, Tom: "Take up the pair"; "Record the ruling"). A read's pair is a home, the
  facing's, and what lies across it, a place in the other members' relation space: one with two members, open with
  three. The stage prefers neither: six orders, one renaming between any two, the weight unchanged. Open: what gives a
  read its facing or its across.
- **What it does not do.** It does not say which K anything has on the line: K there is as free as it was (R1661). It
  names no corner and no thumb on a ring of remainders, where no slot is nearer than another and the slots are equal
  with no map: what the package of R1702 is there is not worked. It is classical throughout and gives no new number
  (R1698).

## 9. A stage before size: a possibility, no ruling

- **Tom's words.** "maybe the stage is prior to primes and cauchy. primes and catchy are types of stages"; then, asked
  whether to record it as a ruling: "seems like we are missing something, it's just interesting possible connection,
  particularly because primes are such a mystery". So it is recorded here as a possibility and is no ruling: R1695
  stands as it is.
- **What would support it.** The composition and the expression ds/(1 + s²) are written in fractions alone and need no
  size; a weight appears once size is taken. The sizes are the line's and one for each prime and no others (Ostrowski
  1916), so the kinds would be the Cauchy and the primes, a complete list. For every fraction its sizes multiply to 1,
  which is why the total on the line is fixed by the counts at the primes.
- **What the line and every prime have alike (after R1704).** The composition closes into a ring at each: the continuum
  of shares on the line, and by remainders a ring of p + 1 or p − 1 at every odd prime below 200 (§3). The join is one
  step at every size, and no size is taken in saying so. If there is a stage before size, the closed ring is the
  candidate for it; this is still the possibility of this section and no more.
- **What may be missing** (from memory, not worked, not looked up). On the line alone the fractions are dense, and at
  one prime alone; taken on the line and at every prime together they are discrete, each pinned down, with a finite
  amount left over. A fraction's shells (§4) are a finite address that fixes its endless address on the line. And all
  of this uses the heat itself and the primes one at a time: the heat raised to a power and summed over the fractions
  is a zeta function, where the primes' spacing lives; on the line the heat to a power is Student's t, which the paper
  has. How fast the count of fractions to a height closes on its limit (0.477461 against 0.477465 at 3,000, capacity
  note §7 I) is tied to that function's zeros.

## What it comes to

- **What is the same everywhere.** The composition; the heat's formula; the far end composed with itself being home;
  the prime shares and the one-way factoring, which belong to the fractions and are read off at every prime at once.
- **What is the line's.** A proper total with every share landed on by the handover, pass after pass, with a fair
  which; whole numbers as the only throttles that throttle; edges that cost φ(K). These went together in the earlier
  notes and here they come apart: a prime where −1 is no square has the proper total and free slots, and no endless
  cycle.
- **What is a prime's.** Slots named by fractions at no cost; every share an edge; at the primes with a prime share,
  relating turned to scaling and a fraction's factoring read as shells.
- **On K.** A prime is a K browsed, and every K is its primes' browses. The slots of a browse are a ring, the first
  joined to the last, with arithmetic on it and no N. The line's ring of shares holds every K's ring; a prime's ring of
  shares has p + 1 or p − 1, its own size, found from inside. The ring is closed by one join, last to first, with no
  total; the join is where a turn is registered, and the bit a cycle keeps is whether its handover crossed it. None of
  it needs numbers: numbers, like fruit, are the paint, and the join is all the stage (R1704). That the join is how
  reads and writes are connected is Tom's conjecture, not shown. A prime itself needs no number: a ring of places that
  every turning takes one place through every place. Fermat's, Wilson's and Euclid's theorems and unique factoring are
  statements about such rings, whatever lies in the places; the order of the primes by size is the row's, counted. That
  primes are misunderstood for want of that split is Tom's conjecture too.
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
  (arXiv:1910.01469) and by Liang, Oki, Yang and Yu (arXiv:2109.04121). For §7 and §8, Dirichlet 1837 from a record;
  Hecke and Chebotarev's theorem from memory. For §8 as rewritten: arithmetic by remainders (Gauss 1801) and the
  remainder theorem from memory; that the whole numbers at p and Prüfer's group are each the other's dual, from two
  encyclopedia pages. For the paint's two ends: that the line closed by one point is a circle, and that the line laid
  round the circle covers it, from three more. Dedekind's finite and Peano's first that nothing leads to, from two
  more. For the primes with fruit: Golomb 1956 (*American Mathematical Monthly* 63(10), 718) as the page on proofs of
  Fermat's theorem cites it; that (n − 1)! is a multiple of every composite n but 4, the Jordan–Hölder theorem and its
  yielding unique factoring for a cyclic group, and prime ideals as knots (Mumford, Manin, Mazur), each from an
  encyclopedia page; primes and places, from a summary of one; Petersen 1872 and the dates of Jordan and Hölder from
  memory. For the ring of pointers: parametricity (Reynolds 1983, "Types, abstraction, and parametric polymorphism",
  *Information Processing*, 513–523; Wadler 1989, "Theorems for free!") and the two-pointer algorithm with its doubtful
  attribution to Floyd, each from an encyclopedia page. Benacerraf 1965 ("What numbers could not be", *Philosophical
  Review* 74(1), 47–73) as a page on structuralism cites and describes it; the paper not opened.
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
