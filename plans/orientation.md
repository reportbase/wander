# What gives a read its orientation

22 December 2026. Tom: "work on what gives a read its orientation"; "yes" (to adding it to Part I, saving the check and
recording the ruling). R1770 (merged as R1769, the number another session had just used, and
renumbered).

## The question

The orientation is the direction a read faces, and it gives home (R1744). Relation space prefers no facing (R1739,
R1761), so it is not relation space's. What is?

## What was checked (`runs/orientation/check.py`, under a second)

The orientation is one bit: which way the ring runs, home → nexus → horizon. Home and the horizon are the join's two
sides (R1736). The sense of three places on the ring, held as pairs, is the sign of d(p,q) d(q,r) d(r,p), with
d(x, y) = x₀y₁ − x₁y₀. It does not change when a pair is scaled, and a map M multiplies it by the sign of det M.

1. Relating by t, (a, b) ↦ (a − tb, ta + b), has det 1 + t² > 0 and keeps the sense (1,977 triples). The exchange
   a ↔ b has det −1 and turns it round (the same triples). Fifty relatings composed still have det > 0, so no chain of
   them is the exchange.
2. The handover keeps the sense on either half: s ↦ 2s/(1 − s²) on the focused half and s ↦ ½(s − 1/s) on the diffuse
   (1,996 triples each, in fractions).
3. One read cannot tell its orientation. The same paint read with home all b falls in slot K − 1 − j where it fell in j,
   and a mirrored paint read the other way round leaves the very same record (K = 8, 20,000 draws, in floats). Two reads
   of one paint tell same or opposite, and not which.
4. With three members, the three turns among the six ways of carrying a, b, c onto each other keep which way round they
   run, and the three mirrors turn it round (R1738, R1739).

## Reading

Nothing in a cycle gives the orientation or changes it. It is carried from read to read. The write moves where home
stands (the old nexus becomes home when the diffuse half is kept), never which way the ring runs. Classical: an
asymmetry in an effect is found in its causes (Curie 1894), and relation space, the composition and the cycle are each
the same in a mirror. Where it was given is not known, and lies outside relation space and the cycle, as R1671 does.

A pointer only, not searched and not in the paper: in physics, mirror symmetry is known to be broken by the weak
interaction (Lee and Yang 1956; Wu et al. 1957).

## Where it was given (R1771)

Tom: "work on where the orientation was given"; "yes". `runs/orientation/given.py`, about a second.

1. Over every turn and mirror of n members (the signed permutations), the sense the pair (a, b) is carried to, times
   the sense of the members outside it, is the whole's handedness: 48 of 48 for three, 384 of 384 for four, 3,840 of
   3,840 for five. Classical: an oriented whole and an oriented complement orient the plane. With three members that
   is R1738's axis.
2. Two reads of one paint tell same or opposite exactly. Two reads of paints with nothing in common cannot: the second
   read the other way round with its paint mirrored leaves the same pair of records. Paints known to follow one law are
   something in common, and their counts would tell; the check does not cover that case.

Reading: a read's orientation by itself is no fact (Leibniz's side; Kant 1768 the other). What is fixed is how
orientations stand to each other. The dual vantage declares a size (R1766) and no handedness, which it only names
(R1786).

Pointers only, not searched and kept out of the paper: the Ozma problem (Gardner 1964), how to tell a distant listener
which hand is left with nothing in common but physics; the weak interaction (Lee and Yang 1956; Wu et al. 1957), and
neutrino helicity (Goldhaber, Grodzins and Sunyar 1958), where what the world fixes is a spin against a momentum, a
relation between two directions.

## What the world gives two reads (R1773)

23 December 2026. Tom: "work on what of the world two reads share"; "yes". `runs/orientation/shared.py`, about 6 s, K = 8.

1. A law with s as likely as 1/s gives slot weights that read the same reversed: the half-Cauchy (exactly), a
   lognormal centred on the nexus and an uneven mix of a half-Cauchy and its mirror (to 1e-16). Such paint tells two
   reads nothing at any length of record.
2. D = KL(p ‖ p reversed) for a lognormal with median e^μ: 0.0048, 0.077, 0.478, 1.864 for μ = 0.05, 0.2, 0.5, 1;
   D/μ² 1.93 near the nexus.
3. Two reads, n draws each of their own, the law unknown to both, guessing same when the second's counts lie nearer
   the first's than their reverse: wrong 0.52, 0.48, 0.47 at the nexus for n = 10, 100, 1,000 (the last from 400
   trials, within noise of 0.5); elsewhere by n·D alone, 0.198 and 0.199 at n·D = 4.8 from μ = 0.05, n = 1,000 and
   μ = 0.5, n = 10; 0.001 or fewer wrong from n·D of about 50.

Reading: what tells two reads how they face is how the paint leans, the world's and the play's, never the stage's.
Classical: Chernoff 1952 (error falling with n times a divergence). Not searched.

Pointer only, not in the paper: the weak interaction (Lee and Yang 1956; Wu et al. 1957) is a law of the world not the
same in a mirror, which is how the Ozma problem (Gardner 1964) is answered; even then up to matter and antimatter.

## As it stood in *Reads and Writes* §5 until 29 December 2026

*Kept here word for word when §5 was shortened (Tom: "Apply and go on"; `plans/section-5-cuts.md`, C). The paper now
gives the result and points here for the figures.*

**Where it was given** (R1771). By itself, nowhere. Since nothing a read or a record holds can tell it, a read's
orientation by itself is no fact, and it was never given, as the thumb's length never was (§2). What is fixed is how
orientations stand to each other, same or opposite, and that is given in two places. *A pair's, by the members outside
it.* Carry n members onto each other by any turn or mirror; the sense the pair is carried to, times the sense of the
members outside it, is the whole's handedness (all 48 ways for three members, 384 for four, 3,840 for five). With three,
that is the axis carrying which way the pair runs (R1738). The whole's handedness is then kept by every turn and turned
round by every mirror, as the pair's was, so this moves the question outward and does not end it: at every level the
orientation is relative to what lies outside. *Two reads', by something of the world they have in common.* Two reads of
one paint tell same or opposite exactly, if the paint is not the same in a mirror. Two reads of paints with nothing in
common cannot: read the second the other way round with its paint mirrored and the pair of records is the same. A law in
common is something in common too (below). With nothing in common, there is no fact of it, as two finished systems with
nothing tying them are still two amounts (§1).

This is an old question. Leibniz held that a world with east and west exchanged would be no different, and so no fact
(Leibniz and Clarke 1717); Kant argued the other way from a left hand and a right (1768). The series takes Leibniz's
side, as it does for size. The identity for a pair is classical (an oriented whole and an oriented complement orient the
plane). Checked exactly over the signed permutations, the reads in floats (`plans/orientation.md`,
`runs/orientation/given.py`); the reading was not searched for.

**What the world gives two reads** (R1773). A paint that is not the same in a mirror. One paint read by both tells same
or opposite at once (above). Paints known only to follow one law tell it after enough draws, and neither read need know
the law. A law the same as its mirror, the ratio s as likely as 1/s, gives slot weights that read the same reversed, and
tells nothing however long the record: the stage's own weight is one (§2), and so is any paint balanced about the nexus,
as a beam is at rest (§5a). A law that is not tells at a pace set by how far it stands from its mirror, D, the
divergence of its slot weights from their reverse. For a lognormal paint of spread 1 with its median at e^μ, D is about
1.9μ² near the nexus (7.5μ² for a spread of ½ and 0.45μ² for one of 2), so a paint leaning a little tells slowly. Two
reads with n draws each of their own, guessing same when the other's counts lie nearer their own than reversed, are
wrong half the time at the nexus for every n, and elsewhere nearly by n·D alone. At n·D = 4.8 they were wrong 0.19, 0.20
and 0.20 of the time, by paints of spread ½, 1 and 2, and one time in a thousand or fewer from about 50. That is with
nearer told by the square of each two counts' difference over the two together. By the plain squares it was 0.23, 0.23
and 0.16. So what tells two reads how they face is how the paint leans, its median off the nexus or its shape uneven,
and that is the world's, the play's, and never the stage's. Hypothesis testing's rate is classical (Chernoff 1952).
Checked with K = 8, the reads by simulation (`plans/orientation.md`, `runs/orientation/shared.py`,
`runs/section-5-cold/fourth.py`); the reading was not searched for. `which-way-round.html` shows this passage and the
two before it by a sign on a glass door, read from either face.
