# What gives a read its orientation

22 December 2026. Tom: "work on what gives a read its orientation"; "yes" (to adding it to Part I, saving the check and
recording the ruling). R1769.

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
