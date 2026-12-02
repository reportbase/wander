# RLL: a shape rolling, its pivots as a chain (2 December 2026; SPN R1410)

Tom: "Merge, then yes", to Claude's proposal after a ChatGPT note (rolling contact as the first place where the chain of
pivots, R1387–R1405, is a physical thing): a polygon rolling without slipping on a line turns about the corner touching
the ground until the next corner lands, so the contacts are pivots and the roll is a chain. Two stages. Stage 1 is
exact and classical (rolling without slipping); it can only agree, so it is an illustration of the sorting, not
evidence (R1229). Stage 2 is measured rolling, the part that could fail; it is not planned until data are found.

## What the chain reading says, before anything is run

The read at a contact is the pair z (the next link in terms of the last, CHN); the stretch to the next contact is the
link, a length, the write. On the ground the roll sorts the same way: which way the body turns and by how much at each
contact is the pairs'; how far along the ground it goes is the links' lengths.

## Stage 1, predictions (exact; `runs/rll/rll.py`, on CHN run 2's star and pentagram, regular polygons and draw's library)

- **R1 (the roll reads the hull).** The pivots are exactly the corners of the outline's convex hull, in order; a corner
  not on the hull (a star's notch, an L's inner corner) is never a pivot, and a hull corner with no turn (three in a
  line) is passed over. So a star rolls on its tips alone, and its roll is the regular-looking chain of its hull.
- **R2 (the turns are the hull's pairs).** At each pivot the body turns by the hull pair's turn, 0 < φ < π, every
  half-slope t finite and positive: a turn past square only at a hull corner that sharp (a triangle's, a star's tip),
  and never a walk back or a repeated pivot, so the read's two silent cases never arise in a roll on a line. One lap
  turns the body once (Hopf, a convex loop).
- **R3 (the travel is the write).** The ground contacts lie at the running sums of the hull's link lengths. With
  rational pivots the turns' half-slopes lie in ℚ(|z|) as in CHN run 5, but the contacts' places need the lengths
  themselves, square roots of fractions, one per link: what the roll covers is never a read's.
- **R4 (a marked point).** Any point of the body traces circular arcs, one per pivot, centred on the contact, radius its
  distance to that corner, sweeping the pivot's turn; one lap advances it by the hull's perimeter.
- **R5 (scale).** Scaling the body by k moves no turn and no order of contacts, and multiplies every travel by k.

Checks in exact fractions where they can be (turns, hull order) and with the square roots tallied; the arcs by sampling
in floats against their centres to 10⁻⁹.

## Stage 2, measured rolling (not planned yet)

What would test the chain is a measured roll: contacts read from frames, predictions committed first, and kills where
slipping, bouncing or a contact the read cannot place break it. Candidates, none checked yet:
- Sobolev et al. 2023, *Solid-body trajectoids shaped to roll along desired pathways*, *Nature* 620, 310–315,
  doi:10.1038/s41586-023-06306-y. Their bodies are smooth and roll in continuous contact, so the chain applies only as a
  limit; shapes and code at Zenodo 10.5281/zenodo.8116412 (refused from this environment on 2 December: 403); the raw
  experimental frames, by the code's README, only on request from the author.
- Rolling polygons or irregular dice filmed in teaching or granular-physics work: to search.

A kill is reported with its cause, as mine or the statement's.

## Runs

### Stage 1, run 1, as it came out (2 December 2026; `runs/rll/rll.py`; run 1a's output `runs/rll/rll-run1a.txt`, run 1b's `rll-run1.txt`)

**Run 1a killed R1 on every shape by my code**: I expected the contacts to go backwards round the counter-clockwise
hull, but a body rolling right and turning clockwise goes forwards round it. It also counted a float square's corner
(first number −10⁻¹⁷) as past square, run 3's old fault. Run 1b fixed both, nothing else changed.

- **R1 not killed but on one shape, by my code.** On the star, the pentagram, the star scaled by 7/3 and 99 of the 100
  library outlines, the referee's contacts are exactly the hull's corners in order. 61 outlines have corners off the
  hull, and none of them is ever a contact: the star rolls on its five tips, its notches never touch. The one miss, the
  Koch curve: the referee pivoted on a corner, (0.866, 0.5), that my hull code had dropped (a float tie in x in the
  monotone chain), so it was my hull, not the roll. Post hoc the referee's contacts are the hexagon's corners.
- **R2 not killed but in one clause, by my guess.** At every contact the referee's turn is the hull pair's turn to
  5·10⁻¹² (the writer's atan2 only for comparing); every hull half-slope finite and positive; no walk back, no repeated
  pivot, the read's silent cases absent from every roll; every lap one turn (to 2·10⁻¹³, Koch apart). Killed: I named a
  star's tip as a hull corner past square. A star's hull is a pentagon (turn 72°). Past square in a roll only at:
  triangle 3, diamond, parallelogram, trapezoid, wedge, bolt, sprout 2 each, chevron, check, heart, leaf, flame 1 each,
  Sierpiński 3.
- **R3 not killed.** The contacts lie at the running sums of the hull's link lengths to 10⁻¹⁴ of the perimeter, one
  square root a link (9,488 in all); the turns needed none.
- **R4 not killed.** The marked point stays at one distance from each contact through its turn to 2·10⁻¹⁵: one arc a
  contact.
- **R5 not killed.** The star scaled by 7/3 has the same pairs exactly and 7/3 the perimeter.

**What it says.** A roll on a line is a chain of pivots read on the hull alone: which way and how far the body turns at
each contact is the pairs', how far it goes is the links' lengths, and the two places the read is silent never arise.
All classical (rolling without slipping); an illustration of the sorting, not evidence (R1229). Stage 2, measured
rolling, is still the part that could fail.
