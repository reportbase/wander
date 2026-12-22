# The far end twice is home: why relations composed leave a pair

19 Dec 2026 (Tom: "we're looking for how cauchy forces writes, something pure geometry, there is some connection to
writes, something undeniable and should be clean.", then "yes" to writing it with exact checks). A working note, no
run. Under R1698 it is not a run: its statements are identities and classical theorems, which only a script could fail.
Each identity below was checked in exact fractions for this note, on the 1,960 slopes p/q with |p|, |q| ≤ 40 held as
pairs, the horizon among them. It continues `plans/cauchy-own-terms.md` (R1686) and uses that note's two premises and
no other.

## The question
Part I has the bit in three places. §5 says a bit picked implies its relation space, and that the read leaves a bit in
turn (R1645). OBP says the handover is two to one, and that what a pass forgets is one bit under the Cauchy. CBU run 6
says that dividing needs a root and a k-way choice. None says where the two comes from before any weight is laid, or
whether adding and scaling would leave a two as well. This note asks that: from relations composed, with no weight yet,
why a pair?

## The answer in one line

> **The horizon composed with itself is home: ∞ ⊕ ∞ = 0.** So a relation composed with itself cannot tell s from s ⊕ ∞.
> What it cannot tell is a pair, and the pair is the sweep's own two ends.

## The steps
Hold a share as a pair (a, b), s = b/a, up to a common factor: home is (1, 0), the horizon (0, 1). Composing is (a,
b)(c, d) = (ac − bd, ad + bc), which is s ⊕ t = (s + t)/(1 − st) with no division, so the ends compose like any other
way of standing. That the ends compose is premise (2) of the earlier note: the composition reaches every way of
standing, the ends included.

1. **The far end twice is home.** (0, 1)(0, 1) = (−1, 0), which is home. In shares: ∞ ⊕ ∞ = 0.
2. **Two land on one.** (s ⊕ ∞) ⊕ (s ⊕ ∞) = (s ⊕ s) ⊕ (∞ ⊕ ∞) = s ⊕ s. And s ⊕ ∞ = −1/s: the exchange, as the
   composition contains it (the earlier note). So a relation composed with itself, the handover s ↦ 2s/(1 − s²), lands
   s and its exchange on one share. Checked on all 1,960.
3. **Only two.** If s ⊕ s = t ⊕ t then u = s ⊖ t has u ⊕ u = 0, that is 2u/(1 − u²) = 0, so u is home or the horizon.
   The handover is exactly two to one. What it forgets is the set {home, the horizon}: the pair whose ends bound the
   sweep (R1647). Checked: no three of the 1,960 land together, and the only two that land on home are home and the
   horizon.
4. **In one facing.** For a share s > 0 the two are s and 1/s, landing on shares of equal size, the far one with its
   sign turned. The edge between them is the corner, which lands on the horizon. Which of the two it was is the sign of
   a − b: the K = 2 read's slot, the beam's tilt (R1654). Checked on 978 shares.
5. **With the which kept, nothing is lost.** s ↦ (which of two, s ⊕ s) is one to one. That is OBP's "the write with its
   record is one to one", undone in fractions in CNS run 2.

Nothing in the five steps uses a weight, an angle, a total or π.

## Adding and scaling leave nothing
The earlier note's table, with what each composition does to a relation composed with itself:

| Composition | Composed with itself | What lands together | A far end that composes to home | Its weight's integral |
| --- | --- | --- | --- | --- |
| adding | 2s | nothing (x + x = 0 only at 0) | none (∞ + ∞ = ∞) | no total |
| scaling | s² | nothing on shares (x·x = 1 only at 1) | none (0 and ∞ are never reached) | no total at either end |
| relating | 2s/(1 − s²) | s and −1/s | the horizon, ∞ ⊕ ∞ = 0 | proper, both ends reached (R1633) |

Checked: on 1,959 fractions 2x takes no two to one, and on 979 positive fractions x² takes no two to one. (With signs
let in, −1 squares to 1; but the signed line is two pieces, and the sign was a discrete thing before any composing.)

So the premise that picks the Cauchy, that the composition reaches its ends, is the premise that leaves the pair. For a
composition that can be repeated and run backwards these are one fact said four ways (classical: such a composition is
a line or a circle; only the circle has a finite invariant total, and only it has a member other than home that
composes with itself to home):

- the composition reaches both ends;
- its weight's integral is proper;
- some way of standing other than home, composed with itself, is home;
- a relation composed with itself is two to one.

> **A pair is left exactly where the weight's integral is proper.** Amounts added and sizes scaled have no total and
> leave nothing; relations composed have one and leave a pair. The value of the total stays a completion (R1639); that
> it is proper is the relation space's.

## Why the which-of-two is not on the stage
The pair comes from the composition alone. The weight says what becomes of it.

- **The stage is the same after.** With f = 1/(1 + s²) and T the handover, each of the two shares that land on T(s)
  carries exactly half: f(s)/|T′(s)| = f(T(s))/2, a rational identity, checked on 1,957 slopes. So after the handover
  the weight is the weight again, and which-of-two is fair and independent of what remains. That is OBP's whole bit and
  CBU's fair, independent bits. The stage carries no mark of which.
- **Under another weight.** One the exchange keeps (Bayes–Laplace 1/(1 + s)²; 2s/(1 + s²)²) gives a fair first which
  and a changed stage: Bayes–Laplace pushed through stands at 1.235, 1.089 and 0.785 of itself at T(s) for s = 1/5,
  1/2, 3/4. One the exchange does not keep leans: 2/(1 + s)³ puts 5/6, 2/3, 4/7 on the near share at those three, 1/(1
  + s²)² puts 25/26, 4/5, 16/25. This is §5's "keeping home, the corner and the exchange is not enough".
- **No continuous choice** (the double vantage's statement: it takes both facings, the sweep closed through the
  horizon). The two shares that land together never meet, since s = −1/s has no share. So a choice of one that varies
  continuously is fixed by where it starts. Started at home and followed while the target takes every slope once and is
  home again, it ends at the horizon, not at home (checked exactly over 400 steps, the nearer of the two taken at each,
  no jump). So the handover has no continuous inverse on the closed sweep (classical: the squaring map of the circle
  has degree 2). In one facing alone there is a continuous inverse, the near-field one, and it reaches only the near
  field; the far field is what the which supplies.

So which-of-two has two values because the pair has two ends; it is fair; it is independent of the stage; and the stage
cannot give it back. It is kept apart from the stage or it is gone. Kept, it is the slot the cycle keeps (R1664).
Whether anything keeps it, and which of the two it is, are not the composition's: the tip is the play's (R1669), and
who holds the record is open (R1664).

## The whole numbers are the composition's
- **K at a time.** A relation composed with itself K times lands K shares on one. The K that land on home are the edges
  of K even slots, a copy of Z/K (CBU run 6). Checked for their rational members: at K = 2 home and the horizon; at K =
  4 and 8 those and the corner, ±1; at K = 3 home alone and at K = 6 home and the horizon, the rest irrational (Niven).
- **Only whole numbers.** A continuous map of the sweep to itself that respects the composition is a K-fold composing,
  K whole (classical: the endomorphisms of the circle). Under adding s ↦ cs respects the composition for every c, and
  under scaling s ↦ s^c does: any part can be taken, one-valued, and no count is singled out. The series' "K is slots"
  (R1648) has its count from the composition; amounts and sizes have none of their own. The least count is 2: the bit.
- **Dividing.** The K-th part of a relation is one of K shares, with no continuous way to say which. This is CBU run
  6's root and k-way choice, with its reason: the K that land on home.

## How it stands
- **Premises.** The two of `plans/cauchy-own-terms.md`: relations compose by recombining their two parts, and the
  composition reaches every way of standing, the ends included. Nothing is added. The pair needs only these; the weight
  is needed only for what becomes of the pair.
- **What "forces" comes to.** Not that the Cauchy forces a write. The weight forces nothing. The composition whose
  weight the Cauchy is leaves a pair wherever a relation is composed with itself, and the Cauchy is the weight under
  which that pair is fair, independent of the stage, and left again at every pass without end. One premise, two
  consequences: the heat and the pair. One read composes nothing and leaves nothing by this argument; the pair is left
  by the handover (R1653), a relation composed with itself.
- **What it does not give.** Which of the two is kept; that anything keeps it; a tick; a K for any thing. It commits to
  no number the classical account does not give (R1698). It supplies a reason, in the direction from the relation space
  to the pair, for Part I §5's "a bit and its relation space imply each other": there the bit implies the space and
  never its weight; here the space's composition implies the pair and never which.
- **Classical facts.** The circle as a group and its members of finite order; the one-dimensional connected groups, the
  line and the circle; the squaring map's degree and the double cover; the doubling map's fair independent digits under
  its even law (Parry 1964 and Zdunik 1990, as the paper cites them for the whole bit; Chin, Jung and Markowsky 2019
  for the weight); Haar measure, finite only on the compact group; Niven's theorem. Each fact is known (R1650).
- **What is the series': the derivation** (Tom, 19 Dec 2026, of this note's first wording, which called every piece
  classical and only the reading the series': "classical does not derive cauchy like we do from the shv"). The
  classical routes to the Cauchy begin from a whole: the tangent of an angle laid evenly on a circle, the ratio of two
  normal amounts, the stable law, the place where Brownian motion first meets a line. Each starts with a total, and π
  is in its first line: the double vantage's routes. The nearest to the series' is the Möbius characterization (Knight
  1976; Letac 1977; McCullagh 1996), which needs no angle but characterizes the normalized family, and names no read
  and no pair. The series derives the weight from the single vantage, on two named premises: relations composed, in one
  facing, the heat with no constant, π only where a total is declared (R1600, R1601, R1686). This note adds that the
  pair comes from the same premises: the bit's two values are the sweep's two ends, exactly what a relation composed
  with itself cannot tell apart, where adding and scaling leave nothing. Begun from the whole, the pair is out of
  sight, inside the angle's "mod π"; begun from the single vantage, the weight and the pair come together. The
  classical routes were looked up on 20 Dec 2026 and stand as cited. A search found the weight as the circle's even
  measure carried through the tangent chart, begun from an angle; the derivation from the two premises, with no angle
  and no total, was not found stated (R1619; `plans/calibrated-capacity.md` §8).
- **Read and write** (Tom, 19 Dec 2026: "the thumb derivation of the cauchy defines many things ignored by classical.
  the density map, the near field, the far field, the corner.  but those are all part of he read, not the write.
  classical interprets the cauchy as a write." R1699). What the thumb derivation defines is the read's: the density
  map, the near field, the far field, the corner. Classical takes the Cauchy as the law of a record: where draws land,
  counted against a declared total, its scale a fitted amount. It has the same numbers (half the mass inside the scale
  parameter, 1/X Cauchy again) and gives them no role. So the two are one function used two ways: read, the heat by
  which one act holds the sweep whole; written, how often a record's slot is kept under an even paint. Of everything
  the derivation gives, the pair of this note is the one thing that is the write's: it is where the read's own
  composition stops being able to hold something, and what it cannot hold is two-valued. That is as far as the
  connection is shown here. It does not show that a record is kept, or why a draw lands where it does.
- **The pair is not the Cauchy's alone** (20 Dec 2026; `plans/calibrated-capacity.md` §7 J; *Reads and Writes* §2,
  "What each premise gives"). The lemniscate's weight dr/√(1 − r⁴) composes, has a proper total and a far end that
  composed with itself is home: it is this note's circle, in its own arc, and it leaves the same pair. What it lacks is
  the first premise: its law is no recombination of two parts, and no fraction between its ends stays a fraction when
  composed with itself (Fermat). A law that is a ratio of polynomials is (s + t + αst)/(1 + βst): associative, and
  adding, scaling or relating as α² + 4β is zero, above zero or below it (checked exactly; the form and its three kinds
  are Coleman and McGuinness 1991, read). So reaching the ends leaves the pair, and recombining the parts keeps the
  fractions; the Cauchy is where both hold.
- **In the paper** (Tom, 19 Dec 2026: "yes", to writing the read-and-write account of the Cauchy into Part I §2).
  *Reads and Writes* §2 has it since that day: "Where the weight comes from", "What the composition leaves: a pair" and
  "One function, two uses". This note keeps the steps, the checks and the K-fold part, which the paper does not carry.

*22 December 2026: "No continuous choice" is given above as the double vantage's statement. Since R1704 and R1735 the
read's own ring is closed too, by the join, so it is the single vantage's as well (`plans/what-is-a-write.md`).*
