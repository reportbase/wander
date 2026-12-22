# Is linear recombination forced? Not by two members; by three, all but one number

22 Dec 2026 (Tom: "Work on the premise"). A working note on the one premise the read's geometry still puts in, that a
and b recombine linearly (R1686, R1719). No run on data: exact mathematics, checked by `runs/linear-premise/check.py`
(output beside it). Ruled since, R1740, corrected by R1741, and R1742.

## The question

The single vantage gives a relation space, and the capacity gives the ring and the need of a map. The map is the Cauchy
only when a′ = pa + qb, b′ = ra + ub is put in by hand. Do the things a read already has force it?

## Two members: no

Let F carry the share s = b/a to the slope of an even turn. Any increasing F with F(0) = 0 and F(1/s) = 1/F(s) gives a
composition that can be repeated and undone, reaches both ends, closes into a ring and keeps the exchange. There are
endlessly many. The lemniscate is one (`plans/calibrated-capacity.md` §7), and it is smooth at the ends too. "No size"
does not help: scaling a and b together leaves the share alone under every one of them. So with two members the premise
is free, and has to be named.

## Three members: all but one number

With three members the reads from three homes have to meet in the same places, and that is a condition two members
never meet. Take three things, none of which says "linear".

- **Any place can be home, and any place across.** Turns carry any place of the closed stage to any other, and a roll
  about home carries what lies across to anything else across (R1739: the stage prefers neither). Classically a closed
  surface with such turns is the sphere, or the sphere with opposite places joined, under the sphere's turns (Helmholtz
  and Lie's problem in two dimensions).
- **A read from a keeps b : c.** What lies across a is a place in the relation space of b and c (R1739), and it does
  not change along the read. The same holds for b and for c. The roll about a carries these reads into one another and
  the exchange of b and c keeps the stage, so the read b = c is unmoved by a mirror and is a great circle, and so are
  the rest.
- **The ends are ordinary places.** Recombining moves the shares smoothly, home and the horizon included.

**The step.** Let the bearing of a read from a be a function of b : c, and so for b and c. Three great circles from
three homes meet in one place exactly when the three bearings' ratios multiply to 1 (Ceva's theorem on the sphere). The
three shares (b/a)(c/b)(a/c) multiply to 1 as well. So F(x)F(y) = F(xy) for every pair of shares, and an increasing F
that does this is a power, F(s) = s^k (Cauchy's functional equation; with members not alike, each brings a constant, a
unit of its own). Of all the F's that two members allow, one number k is left.

**The last number.** On the pair the weight is k s^(k−1)/(1 + s^(2k)). At home it is 0 for k above 1, infinite for k
below 1, and finite only at k = 1; and s ⊕ t moves smoothly off home only at k = 1 (its rate there 0, 1 + t², infinite
for k = 2, 1, ½). So the third condition gives k = 1. The shares are then the components of a direction, each in its
member's unit, every turn is a linear recombination of a, b and c, and the pair, the edge c = 0, has 1/(1 + s²). **The
linear rule comes out; it is not put in.**

## What k means

At k = ½ the pair's weight is 1/(2√s (1 + s)), Jeffreys's, and a, b and c are the squares of a direction's components:
shares as probabilities, where k = 1 has them as amplitudes. So the one number three members leave open is whether the
members are the components or their squares, and it is the third condition that settles it. That condition is the weak
point: the second is R1739's and the first extends it, and the third is new here. It says that a very small share of b
gets weight in proportion, which is the near field in proportion (R1580); but R1580 took that from the thumb's own
laying, so it cannot be cited as proof.

## Checked

- F(b/a)F(c/b)F(a/c) = 1 over 40 places: the powers k = ½, 1, 1.3 and 2 hold it to 4·10⁻³¹. The lemniscate misses by up
  to 0.111 and Bayes–Laplace (the tent) by 0.139, though both keep the exchange to the arithmetic's own error (2·10⁻¹⁶
  and 4·10⁻³⁰).
- Whatever the three homes, the reads at a place aA + bB + cC are b : c, c : a and a : b exactly (200 triangles in
  whole numbers), so nothing rests on the homes standing square.
- At k = 1 a linear turn keeps 1/(a² + b² + c²)^(3/2) exactly (two turns with fractions for entries).
- If the homes are alike and their triangle tiles the closed stage, m triangles meet at a corner, m = 3, 4 or 5. A
  pair's read carried on past its end stays the pair's only for even m, so m = 4: the octant, homes a quarter turn
  apart. This is why R1737's triangle is the octant and not the other two.

## What it rests on, plainly

- **A trade, not a removal.** One rule put in by hand (linear) is traded for a statement about homes and reads, and one
  about the ends. The first is strong: it is the sphere's turns said without the word. What is gained is that no
  formula for recombining is assumed, that the second condition is R1739's own, and that the first extends what R1739
  says of the three members to every place.
- **Three members are needed.** With two, nothing changes: the premise stays. Whether a read has three is not settled
  (R1732: why a read has the members it has is not known). One reading, not ruled: a hemisphere faced has a whole ring
  of directions across it, not one, so a single vantage in space has three members of itself. Then the pair's Cauchy is
  the edge of the vantage's own three, and a vantage in a plane, with only two, would have to be given the linear rule.
- **K plays no part.** Neither the capacity nor the ring enters the step.

## Classical

Each piece is classical: Ceva on the sphere; Cauchy's functional equation; the sphere's turns from free mobility; the
pair's and the triangle's weights. The pattern is classical too, that a line leaves its coordinates free and a plane
does not. The fundamental theorem of projective geometry has it (maps that keep lines are linear from the plane up),
and Salzmann (1975, *Pacific J. Math.* 60, 217–234) shows that a compact projective plane whose places are all alike is
one of the classical ones. Gleason's theorem (1957) has the same shape in quantum mechanics, forcing its rule from
dimension three and failing at two; a likeness in shape, not a link shown. The step here is a short road to a known
kind of result. Of five web searches four were for the pieces, and only one asked for a derivation of the Cauchy's
weight without linear maps; it found none, which is too thin to call it new. No number the classical account lacks
(R1698). Salzmann's abstract was read, not the proof; Ceva, the projective theorem and the free-mobility classification
are cited from memory.

## If it is ruled

The wording offered: *with three members linear recombination is not a premise. Any place can be home and any across, a
read from one member keeps the ratio of the other two, and the ends are ordinary places; from these the shares
recombine linearly and the pair's weight is the Cauchy. With two members alone the linear rule is still put in.* It
would refine R1686 and R1719, and change §2 ("What each premise gives") and §5 ("What the vantage has", "From the
single vantage").

**Ruled** (22 Dec 2026; Tom: "Record the ruling"): R1740, in the wording offered.

## The ends (22 Dec 2026, later)

Tom: "Work on the ends". Is R1740's third condition, that the ends are ordinary places, already given by the first two?
Claude's guess beforehand was that it might be: if any place can be home, home is no different from the places round
it. Checked by `runs/linear-premise/ends.py`. A ruling is offered at the end; the paper is unchanged until one is made.

**No.** Take the stage as it is and name each place's shares by the k-th roots of what they were, so that the slope of
the even turn is s^k. Every turn, every place and the weight on the places are untouched. Any place can still be home,
and a read from a still keeps b : c, exactly. So the first two conditions hold for every k, and nothing that follows
from them can choose one.

**What k is.** It is no property of the stage. The ends are ordinary places for every k; what runs unevenly there is
the share, the name. The Cauchy in s and Jeffreys's weight in s² are one weight on the same places, and the K slots
have the same edges, called 0.4142 and 1 under one name and 0.1716 and 1 under the other. So R1740's words "the ends
are ordinary places" say it wrongly: the condition is on how shares are named, that they run smoothly at the ends. Its
bracket had it right.

**A better condition.** The second condition speaks of three homes only, a, b and c. A read from a is every mixture of
a with one place across it: b : c is kept and a's share runs from all to none. Say the same of any home: *a read is
every mixture, in shares, of its home and what lies across.* Any place can be home, so the rule should not know which
homes are members. That gives k = 1 with nothing said of the ends. Along a read p a^k + q b^k = r c^k the shares bend
by an amount in proportion to (k − 1) p r/q². So a read through a member, where one of p, q and r is 0, is straight for
every k, and any other is straight only at k = 1. One home off the three members is enough; the nexus will do.

**What that comes to.** Mixing two places means adding their shares, so the linear rule is back, in a small form: not
how a and b recombine, only that two places added lie on the read between them. This is the known theorem of projective
geometry, that maps keeping straight lines are linear, and the four homes are its frame of four points. So the premise
is moved and named once more, and not removed. What is gained is a condition of one kind with the second, where
smoothness at the ends was a condition of another.

**What k = ½ is.** There, adding shares pools lots: put a lot with shares a : b : c beside another and the shares of
the two together are the sum. That is a good rule, and the pooled lot does not lie on the read between the two (by up
to 0.075 in the check, as a volume of three unit directions). At k = 1 the sum lies on the read. So the choice of k is
the choice between lots pooled and places on a read. The series has already said which a and b are: never two lots of
the same stuff, never buckets (R1681, R1688). On that reading k = 1 is what R1681 says, in a formula. It is a reading:
R1681 was ruled on other grounds and does not mention mixtures.

**Checked.**

- Reads from six homes, 30 each, k = 2, 1, ½ and ⅓: from a, b and c straight in the shares for every k; from the nexus
  of three, the nexus of a and b, and (2, 1, 5) straight only at k = 1 (exactly for whole-number powers, to 40 digits
  for the root).
- The bend was worked out in symbols for every k.
- Two places' shares added, 40 pairs: on the read at k = 1, off it by up to 0.075 at ½ and 0.118 at ⅓.

**Two members.** Nothing changes. Every home's read is then the whole relation space, and any increasing name will do.

**The wording offered.** *With three members the linear rule comes out of two conditions: any place can be home and any
across, and a read is every mixture, in shares, of its home and what lies across, whatever the home. The first holds
for every power s^k of a share, and the second is what leaves k = 1. The powers are names for one stage and not rival
weights; at k = ½ shares add as lots pooled.* It would correct R1740's third condition, and the paper's §2 with it.
Classical: the fundamental theorem of projective geometry, from memory; nothing searched, no new number (R1698).

**Ruled** (22 Dec 2026; Tom: "Correct the ruling"): R1741, correcting R1740, in the wording offered.

## Three members (22 Dec 2026, later)

Tom: "Work on three members". R1741 needs three members, and the papers do not say a single vantage has three. Does it,
of itself? Claude's guess beforehand was that a faced hemisphere does, having a whole ring of directions across it,
with the risk that the word "hemisphere" already assumes it. Checked by `runs/linear-premise/members.py`. A wording is
offered at the end; nothing is ruled and the paper is unchanged.

**No, not of itself.** In space a faced hemisphere has a ring of directions across it, and that is three members at
once. But the ring is there because space was put in the word: half of a circle, faced, has one direction across it,
and the papers use "hemisphere" of the plane too (one hemisphere is two facings, four facings in the plane; R1106). So
the question is whether anything else said of the vantage rules two members out. Nothing does. Here is a vantage of two
members that has all of it, with a rule that is not linear, the lemniscate's: home and a horizon, anchored and
different; no size; the exchange kept and the nexus its fixed place and its median; K equal slots closed into a ring by
the join, neither end kept; any place as good a home as any other. Its K = 8 edges are 0.168, 0.365, 0.624, 1, … where
the Cauchy's are 0.199, 0.414, 0.668, 1, …. So one hemisphere, no size and a finite capacity do not give three members,
and with two they do not give the linear rule.

**A pair cannot say.** The read of a pair is the same with 2 to 8 members (MEM), so nothing found in one, its nexus,
its slots or its bit, tells how many there are. This agrees with R1732: why a read has the members it has is not known.

**What a third gives a pair.** With three members shares can be added and multiplied by reads crossing, with nothing
added by hand. To add t to s, both on the edge from a to b: go up from s toward c until the read from b to the nexus of
a and c; the read from home through that place meets the b–c edge at s; the read from t to there crosses the same read
from b at s + t; come down from c. Products are as short. In 500 pairs of fractions every sum and product was right and
none of the 6,501 crossings fell outside the relation space, so no negative share is needed. The nexus's share added to
itself gives 1, 2, 3, 4, 5. Two members have nothing to cross: a pair alone has no such sums, and its shares are named
from outside. So with three members a share need not be given a name; reads name it, the name is k = 1, and R1741's
second condition is then what a share is. That last step is a reading: shares had some other way, as lots, can still be
named otherwise.

**What a pair needs instead.** Not that a third member is there, only that one could be. Say that *a pair is the same
pair whether or not a third member stands beside it*: what composes b/a with c absent is what composes it with c there.
With c there the rule is linear, by R1741, and the turn about c moves b/a alike at every share of c (300 cases, exact).
So it is linear with c absent. The lemniscate's pair fails this: it can be a pair by itself and never one of three.
Then the linear rule comes out for two members as well, and the vantage need not be shown to have three.

**What that costs.** It is a premise too, and it leans on R1741's two conditions for the three. It is one the series is
already near: one relation space has been identified, and any two things anchored and turned are that one, whatever
they are made of (R1692, R1693), which leaves no room for a pair that keeps another rule because it stands alone. MEM
is not evidence for it: its places were drawn from the turn's even weight, where it holds as a classical fact. Its weak
point is a pair that has no third in nature, a swing's height and rate or a spin's two amplitudes: that one could be
there is said of the relation space, not of the thing.

**Checked.**

- The lemniscate's vantage by quadrature, 30 digits worked and the exchange kept to 10⁻¹⁷. That it is not linear: a
  step of its ring changes four shares' cross-ratio (1.514, 1.506, 1.501, …), where the Cauchy's keeps it.
- Sums and products by crossings, and the turn about c, in fractions.
- Not checked: that nothing else in the papers rules out two members. What was read is §1, §5 and the rulings on the
  vantage.

**Classical.** Sums and products by crossings are von Staudt's algebra of throws (1857). The pattern is Desargues's
theorem: a plane by itself need not have it, a plane that lies in a space does, and then its coordinates are numbers of
a kind; a line by itself has nothing of the sort, and a line in a plane does. One search each, from summaries and not
the works; one search for the Cauchy got from a pair's place among more, not found, which is thin. No new number
(R1698).

**The wording offered.** *A single vantage does not have three members of itself: a vantage of two meets everything
said of it and can keep a rule that is not linear. It need not have them. A pair is the same pair whether or not a
third member stands beside it, and with that the linear rule comes out for two members as it does for three (R1741).
The premise is moved to the pair's sameness and not removed.*

**Ruled** (22 Dec 2026; Tom: "Record the ruling"): R1742, in the wording offered.
