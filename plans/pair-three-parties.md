# The pair in three parties

A working note, 20 Dec 2026 (Tom, to "Shall I work the pair in three parties, or look up the references first?": "do
both"). No run and no script kept (R1698): identities checked in whole numbers and by quadrature, in scratch. *Reads
and Writes* §2 says a relation composed with itself leaves a pair, its two ends. This asks what it leaves when there
are three parties. Every piece is classical; the reading is the series'.

## What was expected

Written before the checks: off home still a pair; at home the partner no longer one far end but one for each direction,
so that the which at home is a whole direction. That held. What was not expected is §4: the handover does not leave the
three-party weight unchanged.

## 1. Directions do not compose; turns do

With two parties a share is a pair (a, b), and a share composes with a share: the relation space acts on itself (§2 of
the paper). With three parties a way of standing is a direction, a triple (a, b, c) up to scale, and directions cannot
be composed with one another (classical: of the spheres only the pair's and the quadruple's compose). What composes is
a turn, a quadruple (a; v) up to scale with v a triple, by Hamilton's product; turns act on directions. In slope
vectors, w = v/a, the law is

    w ⊕ w′ = (w + w′ + w × w′)/(1 − w·w′)

(Rodrigues 1840): the pair's relating with one term more, the cross product, which is why order matters. Checked on
2,384 pairs of whole quadruples, exact; the order mattered in 2,369. So the two things a pair is at once, a way of
standing and a composing, are two things here (`plans/calibrated-capacity.md` §7 G).

## 2. A turn composed with itself

- **It keeps its direction and leaves a pair.** (a; v) composed with itself is (a² − |v|²; 2av): the same v. The turns
  about one direction v are a sweep of their own, from home (1; 0) to a far end (0; v), which a writer calls the
  half-turn about v; they compose as pairs with −m for −1, m = |v|²: (a, k)(a′, k′) = (aa′ − m kk′, ak′ + a′k) (exact,
  2,000 cases). On that sweep the handover is the pair's: (a; v) and (−|v|²; av) land together, the second being the
  first composed with its own far end, and no third lands with them (2,638 turns, exact; no third among every quadruple
  with parts to 6, for 40 of them). So the bit is still a bit, on every sweep.
- **Over home, a direction.** A turn with no direction has no sweep of its own. What lands on home is home and every
  far end (0; v), one for each direction: of 2,928 turns with parts to 4, home and all 289 with first part nothing. In
  whole numbers of size n they are the r₃(n) directions of that size (and home twice when n is a square; n to 59): none
  at 7, eight at 3. So a direction is a turn that composed with itself is home; the far end, one point for a pair, is
  here every direction; and the which at home is which sweep.
- **The root the pair pays is a direction's size.** A turn that comes home in whole numbers does so after 1, 2, 3, 4 or
  6 composings and no other count (in the box: 1, 289, 8, 30 and 8 of them; classical, the crystallographic
  restriction). Three and six are new: the pair has only 1, 2 and 4 (Niven). (1; 1, 1, 1) comes home in three and (3;
  1, 1, 1) in six, their shares about that direction √3 and 1/√3: the edges of three equal slots, which cost the pair a
  square root (`plans/calibrated-capacity.md` §5) and are whole numbers here, the root being the size of (1, 1, 1). Two
  equal slots are whole on a direction whose size is a whole number, three on one whose size is √3 times one, and no
  direction has both.

## 3. The same on directions

A direction has no turn of its own until a home is named. Name one, and take for a direction's turn the short one from
home to it: a choice, named here. Composed with itself it doubles the direction's share from home along its bearing: in
the two slopes u, u ↦ 2u/(1 − |u|²), the pair's handover on each bearing. So u and −u/|u|² land together, a pair. Over
home lands home and the whole horizon, every bearing: and the horizon of three parties is the relation space of the
other two. So here too the which at home is not a bit: it is a share.

## 4. The weight is not kept

- **The weights.** Composing leaves unchanged d³w/(1 + |w|²)² on turns, the Cauchy in three slopes (the Jacobian
  checked at 40 pairs, to 10⁻²⁴; classical, the even measure on turns), and turns leave unchanged d²u/(1 + |u|²)^(3/2)
  on directions, the Cauchy in two (§10 of the paper). About its direction a turn's share t then has weight t²/(1 +
  t²)², total π/4. Its corner is not its median: the weight inside t = 1 is 1/2 − 1/π = 0.18169, and half lies inside t
  = 2.26444. The exchange t ↔ 1/t does not keep it.
- **One handover takes turns to the pair's heat.** The two that land together, t and 1/t on one sweep, carry weights as
  t² to 1, not 1 to 1. Added, they give the image exactly 1/(1 + t²): after one handover a turn's share about its
  direction has the two-party heat, the direction even. The first which is not fair: it is the near one with chance 1/2
  − 1/π overall, and tells 2 − 1/ln 2 = 0.55730 bits (to 8 digits by quadrature). Every later handover leaves the
  weight as it is and its which is a whole bit.
- **Directions close on it by 4 a pass.** On directions the two carry weights as t to 1. The even weight is not kept
  either; it closes on the two-party heat along the bearing, missing by 0.137, 0.033, 0.0082, 0.0020, 0.00051 after 1
  to 5 passes, a factor of 4 a pass. The which tells 0.79825, 0.99335, 0.99963, 0.99998 bits; the near one has chance 1
  − 1/√2 = 0.29289 at the first.
- **The pattern.** The two that land together carry weights as 1 to 1 for a pair, t to 1 for directions, t² to 1 for
  turns: one power of the share for each party added. Only at 1 to 1 is the which fair and the stage unchanged.

## 5. Four parties

- **Three parties' turns are four parties' directions.** A direction of four parties is a quadruple taken up to its
  size and sign, and that is a turn of three. So four parties' directions compose with one another, as two parties' do
  and three parties' do not, and nothing new has to be checked: §2 and §4 are said of four parties as they stand.
- **The handover does not keep their weight.** A direction of four composed with itself keeps its sweep; two land
  together on it; over home lands a whole sphere of far ends; the two that land together carry weights as t² to 1. One
  handover takes the even weight to the pair's heat on the sweep, its which telling 0.55730 bits.
- **One rule for any number.** About a named home the even weight on the directions of n parties is t^(n − 2) dt/(1 +
  t²)^(n/2) in the share t from home: the pair's heat at 2, §4's t/(1 + t²)^(3/2) at 3 and t²/(1 + t²)² at 4. The
  handover from home lands t and 1/t together, so they carry weights as t^(n − 2) to 1: §4's pattern, one power of the
  share for each party added, counted by parties.
- **Two alone have both.** Of two, three and four parties: two compose and the handover leaves the stage as it was;
  three do not compose; four compose and the handover does not leave the stage as it was. With two parties home has one
  far end, so two land together everywhere, home included, at equal weights. With more the far end is a sphere of
  directions, and the weight leans to it. That directions compose, each one undone by another, only for two and four
  parties is classical (Frobenius 1878, from memory); eight (Hurwitz's composition, where the order of three matters)
  was not worked.

## What it comes to

- **The cycle is a pair's.** A handover with a fair which on an unchanged stage (§5 of the paper, "Only the Cauchy") is
  had with two parties and not with three taken whole. Three parties are held as a direction and a sweep about it: the
  sweep carries the cycle, bit after bit; the direction is not had by a handover, and the first handover is what takes
  the three-party weight down to the sweep's. That is the paper's §1, "A relation space is a pair. Three parties are
  three pairs", and R1564's "the stage is one law only on a line", with a reason in the composition; and it agrees with
  CBU run 7, whose word on a plane takes the bearing by the bit cycle and the ring by edges.
- **What a direction is.** With three parties the far end is every direction, and a direction is what composed with
  itself is home. So the two-valued thing a pair leaves becomes, at home, a direction-valued thing: the which sweep.
  Which sweep is the play's (R1669), as which slot is.
- **What it does not give.** A number the classical account lacks (R1698). How a direction is held in slots (the
  paper's §10 and HPX have equal-area words for it). Four parties are §5; eight and more were not worked.
- **Classical, and the series'.** Hamilton's quadruples and Rodrigues's law; the even measure on turns and its share
  t²/(1 + t²)²; the crystallographic restriction; Legendre's three squares; that squaring does not keep the even
  measure on turns. The series' part is the reading: the pair, the far end as a direction, the cycle as the pair's.
  That an evenly drawn turn composed with itself has an even share about its direction is stated: Rains 2003 (Corollary
  1.6, for turns of space from the second power on) and Eckmann and Tlusty 2025 (arXiv:2502.14367), whose sum of the
  two branches' densities gives the weights of the two that land together without naming them. It is so with a
  quadruple and its negative counted once, as slopes count them; counted apart, the angle is even only from the third
  power. The 2 − 1/ln 2 bits were searched for and not found stated; they are the mean of the two-way entropy of sin²u
  over an even u. The reading was not searched for.

## Three parties have a nexus of their own (R1791)

23 December 2026. Tom: "maybe primrs can be used to help model the relation space for every thing to click into
place."; "Three parties first"; "Add and record". `runs/pair-three-parties/half-point.py`, exact, about 12 s.

1. R = (½; ½, ½, ½): v ↦ R v R̄ carries (1, 0, 0) → (0, 1, 0) → (0, 0, 1) → (1, 0, 0); N(R) = 1; R³ = −1, R⁶ = 1.
   (1; 1, 1, 1) does the same at N = 4.
2. Euclid: deep hole of Z² at N = ½, of Z⁴ at N = 1. (1; 1, 1, 1)/2 fails in Lipschitz. 20,000 random divisions
   (seed 1): Gaussian 0 fail, Lipschitz 2, Hurwitz 0.
3. u = (0; 1, 1, 1), u² = −3: in Z[u], 4 = 2·2 = (1 + u)(1 − u), no element of norm 2, units ±1; with the half point
   1 + u = 2R.
4. Units 8 → 24; r₄-type counts 8(p + 1) Lipschitz and 24(p + 1) Hurwitz for the 45 odd primes below 200.
5. x² + xy + y² = p ⇔ 3 | p − 1, primes 5 … 1,999; (3 | p) = 1 ⇔ (4 | p − 1) = (3 | p − 1), 9,590 primes.

Classical (Lipschitz 1886; Hurwitz 1896, 1919; Jacobi 1828), not searched. The reading: renaming the parties is a turn
from three parties on, and "no party preferred" gives it length 1, so the half point is the premises'. Whether more parties have a nexus the same way: checked in R1792, below; they do not.

## Composition stops at eight (R1792)

23 December 2026. Tom: "What's next"; "Where composition stops"; "Add and record". `runs/pair-three-parties/eight.py`,
exact, about 10 s.

1. Cayley–Dickson, 2,000 random relations per size, parts −3 … 3: N(xy) = N(x)N(y), xy = yx, (xy)z = x(yz),
   x(xy) = (xx)y hold at 1, 2; commuting fails at 4; associativity at 8 (alternativity holds); all four at 16, with
   the zero divisor (e1 + e10)(e4 − e15) = 0.
2. Octonions by the Fano triads e_i e_(i+1) = e_(i+3). Z⁸ closed under multiplication with ½(1 + e1 + e2 + e3):
   an order with 240 units (16 whole, 224 half on 14 quadruples), 16 classes mod Z⁸. Euclid with nearest-point
   quotients: Z⁸ fails 184 of 5,000, the order 0 of 5,000; deep hole of Z⁸ at N = 2.
3. Odd p < 50: 16(1 + p³) whole, 240(1 + p³) in the order, no exception.
4. Unit orders {1, 2, 3, 4, 6}. σ: e_i → e_(i+1) keeps the product (300 random pairs), order 7; none of the 240 units
   gives σ by u·e·ū in either bracketing.

Classical (Hurwitz 1898; Dickson 1923; Coxeter 1946), not searched. The reading: renaming is a mirror at two, a turn of
length 1 at three (R1791), no relation at seven; so the premises give the half point at three alone. At eight the half
points are a gap: asked for by the primes, not given by renaming. Whether any premise gives them: answered in R1793, below; renaming forbids them.

## At eight the half points prefer a party (R1793)

23 December 2026. Tom: "What's next"; "Test the gap at eight"; "Add and record". `runs/pair-three-parties/gap-eight.py`,
exact, about 4 s.

1. Z⁸ closed with ½(sum of four of e0 … e7), all 70 choices, keeping only closures in ½Z⁸ with whole norms: 14
   distinct orders, 7 with 240 units, 7 with 48.
2. σ: e_i → e_(i+1) permutes the 240-orders in one 7-cycle.
3. The closure of two of them is not an order; all 7 share only Z⁸ and the class ½(1, …, 1). None of the 14 is σ-fixed.
4. Z⁸ + Z·½(1, …, 1) is σ-fixed, 16 units, 2 classes; (1, 1, 1, 1, 0, 0, 0, 0) by 2 leaves N = 4 = N(2) (0 in a
   240-order); random divisions miss it (0 of 3,000), as failures need the quotient exactly at a deep hole.

Classical (Coxeter 1946; Conway and Smith 2003, from memory: seven octavian orders contain the Gravesian integers), not
searched. The reading: "no party preferred" forbids choosing one of the seven, so at eight the premises forbid the
half points the primes' clean order needs; at three they give it (R1791).

## Why three (R1794)

23 December 2026. Tom: "What's next"; "Why three"; "Add and record". `runs/pair-three-parties/why-three.py`, exact,
under a second.

1. Cyclic renaming of n legs: det = (−1)^(n−1), a turn at 3, 5, 7, 9, a mirror at 2, 4, 6, 8.
2. dim SO(n) = n(n − 1)/2 against the unit spheres of the composition algebras, 0, 1, 3, 7; 7 excluded as
   non-associative (R1792). Match at n = 2, 3 only. A dimension count; the theorem behind it (the spheres that are
   groups are S⁰, S¹, S³) is classical and not checked here. At n = 3: 500 random whole quadruples, rot(pq) =
   rot(p)rot(q), det 1, orthogonal.
3. Both only at n = 3.
4. R³ = −1 for R = (½; ½, ½, ½), R⁶ = 1; (0; 1, 0, 0)² = −1.

Classical (Rodrigues 1840; Hamilton 1843; Hurwitz 1898), not searched. The reading: three is where the premises' symmetry
is a relation. Not a claim about why space has three dimensions; the spin sign is classical physics, mentioned in
conversation and not in the paper.

## How a prime splits at three parties (R1797)

23 December 2026. Tom: "Three-party primes", the fourth open question of `plans/prime-guidepost.md`; "Add and record".
`runs/pair-three-parties/primes.py`, exact, about 2 minutes.

1. Relations of length p, odd p below 50: 24(p + 1), in p + 1 classes under a turn of length 1 taken after. At 2: 24,
   one class, holding (1; 1, 0, 0), (1; 0, 1, 0), (1; 0, 0, 1). The line, up to its four turns: 2 one, 4k + 1 two,
   4k + 3 none.
2. Over the remainders at p, i ↦ [[0, −1], [1, 0]], j ↦ [[x, y], [y, −x]] with x² + y² = −1: a relation of length p
   is a table of rank 1, its image a share at p. Each class names one share, the p + 1 classes all p + 1 (odd p < 50).
3. q ↦ (v ↦ q v q̄ / p): rational, orthogonal, det 1, denominator exactly p; 12(p + 1) distinct (odd p < 50). At 3,
   (1; 1, 1, 0) gives rows (1/3, 2/3, 2/3), (2/3, 1/3, −2/3), (−2/3, 2/3, −1/3). Pythagorean turns over p only at
   4k + 1.
4. For 3·5, 5·3, 3·7, 7·3, 5·7, 3·11, 13·5: every relation of that length (576 to 2,016) has exactly one class of left
   factor of the first prime's length. (1; 1, 1, 0)(1; 2, 0, 0) = (−1; 3, 1, −2), factored both ways. 3 itself has
   four.

Classical (Hurwitz 1919: the Hurwitz order, H/pH ≅ M₂(F_p) for odd p, right ideals of norm p as P¹(F_p); Conway and
Smith 2003: factoring unique up to unit migration once the order of the norms is fixed), cited from memory, not
searched. The reading: the shares at p are how p splits at three parties; factoring in order is R1795's in order.
Not shown: that a read tells a turn over p apart from others.

## As it stood in *Reads and Writes* §5 until 29 December 2026

*Kept here word for word when §5 was shortened (Tom: "Apply and go on"; `plans/section-5-cuts.md`, C). The paper now
gives the result and points here for the figures.*

**With three members the cycle is still a pair's.** A ratio composes with a ratio; a direction of three members does not
compose with a direction. What composes there is a turn, a quadruple (a; v), and in slope vectors the law is the pair's
with one term more, w ⊕ w′ = (w + w′ + w × w′)/(1 − w·w′) (Rodrigues 1840). A turn composed with itself keeps its
direction v, and the turns about one direction are a relation space of their own, home to a far end, composing as pairs:
in it two land together and no third, so the bit is a bit in every one. Over home lands every far end, one for each
direction: a direction is a turn that composed with itself is home, and the which at home is which relation space.

The weight is not kept. Composing leaves unchanged d³w/(1 + |w|²)², under which a turn's ratio t about its direction has
weight t²/(1 + t²)², its nexus not its median (0.18169 inside it); the two that land together carry weights as t² to 1,
and added they give exactly 1/(1 + t²). So one handover takes the three-member weight to the pair's density, its which
telling 2 − 1/ln 2 = 0.55730 bits, and every later one is a whole bit on an unchanged stage. On directions, with a home
named, the two carry weights as t to 1, and the even weight closes on the pair's density by a factor of 4 a pass (the
which 0.79825, 0.99335, 0.99963 bits).

So three members are held as a direction and a relation space about it; that relation space carries the cycle, and the
direction is not had by a handover (§1, "More than two"; R1564). The edges of three equal slots, which cost a pair a
square root (§6a), are whole numbers in the relation space about (1, 1, 1), whose norm, the sum of its squares, is 3,
with that root. The turns of three members are the directions of four: quadruples compose, so four members compose with
one another as two do, and still the handover does not keep their weight.

For directions of n members the two that land together carry weights as t^(n − 2) to 1: t for three, as above, and t²
for four, whose directions are the turns of three. Only at two is that 1 to 1. Of two, three and four members, two alone
have both a composition and a handover that leaves the stage as it was. Checked in whole numbers and by quadrature
(`plans/pair-three-parties.md`); each piece is classical (that an evenly drawn turn composed with itself falls evenly
about its direction: Rains 2003), the reading the series'; the 0.55730 bits were searched for and not found stated.

What the primes ask of three members and more is in §15b ("With three members and more"): the renaming of the members
as a turn, where composition stops, and how a prime splits (R1791 to R1794, R1797). The sign of a relation, which no
read sees, is in §6a (R1798).
