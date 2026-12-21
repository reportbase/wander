# MEM: the members do not matter to the read

21 December 2026. Tom: "to test this, the number of members to the relation space should not matter, the should give
the same result", then "Write and run MEM". After R1732 (the stage is configured by the read, and the paint does not
care) and R1733 (a member is a facing; the relation space is every way the facings stand relative to each other). Code
checked free first: no `plans/mem-plan.md`, no `runs/mem/`, no MEM in SPN.

## The question

A relation space of n members, n = 2 to 8. Does the read of a pair inside it give the same result whatever n: the same
weight on the pair's share, the same nexus, the same K slots of equal weight, the same bit? And do the numbers R1732
calls the configuration's change with n, as they should?

## What it is, under R1698

A reproduction. That every pair's share is Cauchy whatever n is classical: the even weight on directions is unchanged
by turns, so the two members of a pair, seen in their own plane, have every turn there equally likely, and their ratio
is the Cauchy, independently of the other members (the uniform law on the sphere and its projections; the ratio of two
independent normals, Cauchy 1853 in the form of Bienaymé). It commits to no number the classical account lacks (R1698).
What it tests is the series' reading: that the read's result is the same under every configuration of members, the
configuration's own numbers changing. A scratch check before the plan (2 million places a count, K = 8) passed; it is
not counted.

## Set-up

- The stage of n members: the even weight on the all-positive part of the sphere of n directions, which is the weight
  1/|x|ⁿ per unit on the shares (the members note; R1721 for n = 3). Drawn as x = |g|, g n independent standard
  normals; a place is x up to scale.

- A pair: the first two members, a = x₁, b = x₂, share s = b/a. Any pair is the same by symmetry.

- The read: K slots of equal weight laid from the map and K alone (halve the slope from the nexus, step out by tangent
  addition; no angle, no π), K = 2, 4, 8, 16, 64. The statistic for K is the largest |K·c_j − 1| over the slots, c_j a
  slot's share of the places. The nexus: the median of s.

- N = 1,000,000 places for each n. The other members' doing: for n ≥ 3, the places split into thirds by the third
  member's share x₃/Σx, each third read the same way.

## Bands (R1668), sized before any stage of three or more members was drawn

`runs/mem/bands.py`, output `runs/mem/bands.json`: 200 whole samples of the half-Cauchy drawn the writer's way, s =
tan(u·π/2), a route sharing no code with the members' draws; each band is the largest value over the 200. At N =
1,000,000: K = 2, 0.00345; K = 4, 0.00622; K = 8, 0.01150; K = 16, 0.01314; K = 64, 0.03699; |median − 1|, 0.00565. At
N/3: 0.00507, 0.00975, 0.01682, 0.02397, 0.05274; median 0.00783.

## Predictions (Claude's, before the run)

- S1, the same result. For every n from 2 to 8 and every K, the pair's statistic is within its band, and |median − 1|
  within its band.

- S2, whatever the others do. For every n from 3 to 8, in each third by the third member's share, the same, within the
  N/3 bands.

- C1, the configuration's own: one member the greatest (x₁ above every other) holds 1/n of the places, within five
  binomial standard errors, so it changes with n.

- C2, the configuration's own: the total, the all-positive share of the sphere of n directions, 2π^(n/2)/Γ(n/2)/2ⁿ,
  estimated by drawing a million places evenly on the shares and averaging 1/|x|ⁿ over the simplex, within 0.5%: π/2,
  π/2, π²/8, π²/12, π³/64, π³/120, π⁴/768 for n = 2 to 8.

- C3, the configuration's own: the median of one member's share x₁/Σx falls as n grows (strictly, n = 2 to 8).

## Kill conditions

- Killed if any S1 or S2 statistic exceeds 1.25 times its band: the number of members would then change the read's
  result.

- Killed if C1 holds the same share for every n, or C2 misses for any n, or C3 does not fall: the configuration would
  then not be doing what R1732 says is its own.

- Not a kill, said beforehand: with 150 comparisons, one statistic between 1 and 1.25 times its band is expected by
  chance about once in two hundred a comparison and is reported, not counted.

## What it does not test

A measured paint read through the pair: the slot edges are the same numbers whatever n, laid from the map and K alone,
so any paint lands in the same slots and leaves the same record by construction. That arm adds nothing and is not run.
Nor does the run say why a read has the members it has (R1732), or which configuration a measured thing has.

## Runs

None yet.
