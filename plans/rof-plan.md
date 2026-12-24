# ROF: point or band, in a turning ring of fluid

*24 December 2026 (Tom: "yes, try it on the ring of fluid"). R1812 taken to a count that is a K. An internal document
(R1203). Nothing here is a ruling.*

## Why this ring

SCR tried R1812 on superconducting rings, whose count is times round and not a K. In a ring of water, warm on one side
and cold on the other and turned, a whole number of waves closes round the ring: K places, the last joined to the
first, and found, not handed (R1811; `plans/own-k.md`). So this is point and band tried on a K.

## What R1812 says here

A found K moves when enough failures come together. Heat is the shaking that never stops, and in this ring it is
nothing: at a thousandth of one wave's motion the cost of losing a wave is some 10⁸ times the heat of a molecule in
the weakest ring worked and 10¹³ in the usual ones (`runs/rof/law.py`), where the age of the world wears off about 40.
So heat never wears this band. Two things are left that can end it: its own ends, or a shaking of another kind, large
enough to matter, from the flow itself or put in by hand. That is a claim with content, since in the superconducting
rings the wait did wear the band in.

The flow forgets a change of setting in about the time warmth takes to cross the gap, some minutes to an hour. A
change seen within that time is the flow still settling and not a band wearing in.

The ring's shape bounds the count between two limits, (π/4) and (3π/4) times (b + a)/(b − a), a and b here the inner
and outer radius (Hide and Mason 1970). The width is never under 1.57 counts, so shape alone never makes a point.

## Known beforehand

That up to five counts are steady in von Larcher and Egbers's narrow ring, and that it depends on the past; that a
turbulent ring stirred by jets goes back and forth between two flows by itself (Weeks and others 1997); that small
waves the flow makes have been said to set off changes of count (Williams and others). So P1 and P3 are near what I
expect to be true, and only their failing would tell much. Theory of the same shape is old: escape over a barrier
(Kramers 1940; Freidlin and Wentzell 1984). No new number can come of it (R1698).

## The predictions, written before anything seen was opened

An agent not told of R1812 or of this law finds the published runs. How each was run it writes to
`runs/rof/inputs.md`; what was seen, to a separate file, not opened until this page is committed.

| | Prediction | Killed if |
| --- | --- | --- |
| P1 | A steady flow, not disturbed and held at one setting, keeps its count for as long as it is watched, once five settling times have passed | any such run changes its count by itself |
| P2 | Swept slower than it settles, a ring changes its count at the same setting whatever the rate: a longer wait does not narrow the band | any ring's place moves, inward with the longer wait, by more than one step of the sweep |
| P3 | Where the flow is shaken, by itself or by hand, the count does move by itself, and stronger shaking gives shorter waits or a narrower band | more than a quarter of the ordered pairs fall the other way |
| P4 | Such moves come by chance and without memory: the waits spread as much as their mean, within 30%, and their mean's logarithm falls as the shaking's square rises, straight in one over it | either fails in most of the cases that give it |
| P5 | Of two rings, the one with the larger (b + a)/(b − a) has more counts steady at one setting | more than a quarter of the pairs fall the other way |

A prediction with fewer than two rings behind it (three pairs, for P3 and P5) is not told, not held. A case the paper
calls disturbed or irregular is not used for P1 or P2.

## What it could not show

Agreement would be known physics read in these terms and no evidence for the stage. The share of a wave's motion, a
thousandth, is put in; the cost would have to be some million times smaller still to matter. That failures come
together independently is R1812's premise and is not tried here.

## The rings, worked before what was seen was opened

Fourteen cases (`runs/rof/inputs.md`), ten of them given a cost and a shape (`runs/rof/rings.py`, `rings.txt`). In
every one a wave costs far more than heat's 40, the least being the film I, about a tenth of a micrometre thick, whose
speed is put in. So R1812 has heat move none of them. Which case may try which prediction is fixed here, from how each
was run:

| | Used | Why, and what is left out |
| --- | --- | --- |
| P1 | C2 (6 to 12 h), L's regular runs (2 h, then 7 h) | Only these are held past five settling times, 5.7 h in the wide ring. A's 3 h, C1's 4 h 40 min and E's hour are too short to count for it and will be told beside it; J gives no time |
| P2 | none that can be leaned on | Only N had one ring swept at several rates, and its paper could not be opened. So P2 is not told unless some other case turns out to give two rates |
| P3 | Rings: G1 against G2 (small waves of the flow's own), C1 stirred against not, F by its setting. Model: H1, H2 | H is a model with noise put in, so it is counted apart. E2's and M's uneven bottoms are the same at all times and shake nothing |
| P4 | F (laboratory), H1 (model) | the only two that could give waits |
| P5 | Heated rings by (b + a)/(b − a): B 8.6, then A, C, E and L 2.2, then M 1.9. All rings: J 14.9, B 8.6, I 3.5 and 2.8, G 3.0 | the heated ones first; rings of other kinds are counted apart, since other things differ too |

K's ring has no walls, so it has no shape number. D is a computation of C's ring and is told beside C.

## Scored, 24 December 2026

`runs/rof/answers.md`, `score.py`, `score.txt`. The predictions were committed first (d79286f), then the rings and
which case tries what (f64dfb6).

| | Outcome | |
| --- | --- | --- |
| P1 | Held, thinly | C's patterns stayed 6 to 12 h (Vincze and others 2014); the shallow ring's one regular run kept 5 waves over 7 h by its text (Rodda and others 2021), though its table lists 5 and 4. Both in one tank |
| P2 | Not told | no paper opened sweeps one ring at two rates; the one that did (N) could not be had |
| P3 | Not told | two pairs, one each way: with small waves of its own the count went at 2.7 rad/s and not 3.4 (G, one pair, the liquids aged between); stirred by hand, the same count came back in about 10 minutes (C). In the model with noise it holds (below) |
| P4 | Not told | no paper gives the spread of the waits |
| P5 | Not told for heated rings; held over all kinds | the heated rings give two pairs, both as said, and three were asked. Over all kinds six pairs as said, three ties, one the other way |

None killed, and that says little: three of the five could not be told, and what held I expected.

### What was seen

- **The wait does nothing in a quiet ring.** This is the one clear difference from the superconducting rings, and the
law gives it before the look: there a count is lost at a cost heat can pay, and here not by a factor of ten billion or
more in the heated rings. The band stands open for hours, two counts wide in the wide ring and five in the narrow one.

- **Stirring by hand did not move it either.** Only the top centimetre of thirteen was stirred. In R1812's terms not
enough failed together, but no one measured how much would be enough.

- **In the model with noise put in** (H, no laboratory), a count near its band's end went at a noise of 1.1 and never
without noise, and did not come back. Well inside, noise of 2.0 moved nothing. So shaking tells near the ends first,
as R1812 has it.

- **Counts do go back and forth by themselves in quiet tanks**, and the plan did not see this coming. In E two counts,
2 and 3, take turns about every ten revolutions. In A 3 breaks down into 2 and 3 and comes back. In the shallow ring's
irregular runs 3 and 4 come and go for hours. Nothing outside shakes them: the flow is unsteady of itself. P1 was
written for steady flows, and E's and A's holds were ruled out beforehand as too short, so it is not killed by them. A
reader who counts E's two waves as steady would say it is.

- **F's spans are more even than chance would have them.** Three whole spans of 1,070 to 1,380 rotations; without
memory so even a set comes about once in sixty. That leans against P4, but it is three spans in one published picture,
and what goes back and forth there is a pattern over two ridges and not cleanly a count.

### A reading, not scored

Where the two counts take turns there is no band. A's authors say so of 2 and 3: no dependence on the past, and that
the taking of turns "appears to preclude the possibility of hysteresis"; between 3 and 4, where the past does tell, no
turns are taken. That fits a point that stands between two whole counts. K must be whole, so a ring whose point is at
two and a half has nowhere to rest and goes from one to the other. R1812 says a point and does not say what happens
when no whole count is at it. This was seen after the look, in one paper, and would need its own test.

### What it does not show

- The physics is known, and nothing here is evidence for the stage. No new number (R1698).

- Every account comes through one agent's reading, which chose the papers. It was told of neither R1812 nor the law.
Two of its quotations that bear on P1 were checked against the papers' text, and the rest by it.

- Some counts and settings are read off figures.

*Since, 24 December 2026:* the reading not scored above was tried on parts made by us (`plans/pbc-plan.md`), and
published timings that could say it of the fluid were looked for and not found (`plans/baf-plan.md`).
