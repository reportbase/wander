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
orientations stand to each other. The dual vantage declaring a handedness, as it declares a size (R1766), is not ruled.

Pointers only, not searched and kept out of the paper: the Ozma problem (Gardner 1964), how to tell a distant listener
which hand is left with nothing in common but physics; the weak interaction (Lee and Yang 1956; Wu et al. 1957), and
neutrino helicity (Goldhaber, Grodzins and Sunyar 1958), where what the world fixes is a spin against a momentum, a
relation between two directions.

