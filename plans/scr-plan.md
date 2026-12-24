# SCR: point or band, in superconducting rings

*24 December 2026 (Tom: "yes, test it on superconducting rings"). R1812 taken to a count in the world. An internal
document (R1203). Nothing here is a ruling.*

## Why rings

A superconducting ring in a magnetic field holds a whole number of turns of phase, and the count is found and not
handed (R1811): it is the field's flux against one unit of flux. R1812 says a found K is a band to a short wait and a
point to a long one, and that how many must fail together is the thing's. In a ring both are known. A turn is lost only
where a stretch of wire about as long as the coherence length ξ fails all at once, all the way through. So a thicker or
better wire has more to fail together, and a warmer one has less, and that is had from the wire's resistance, ξ₀ and
the critical temperature T_c, with no look at whether the ring keeps its past.

## What is known beforehand

The physics is old: Little 1967; Langer and Ambegaokar 1967; McCumber and Halperin 1970; Tinkham and Lau 2002 for the
cost in measured quantities. That rings keep several counts when cold and one near T_c is known too, and I knew it when
writing this. So the direction is no test. What is tried is whether R1812, given a thing's own numbers, says beforehand
where that thing's band closes and how wide it stands. No new number can come of it (R1698).

## The law, fixed before any ring is opened

`runs/scr/law.py`. The cost of one failure over the warmth is b = 0.83 (R_q L/R_n ξ₀)(1 − t)^(3/2)/t, t = T/T_c,
lowered by (1 − j/j_c)^(5/4) where a current runs. The count moves within the wait where that is under
ln(attempts × wait), about 20 to 35. With d how far the count stands from the flux, in turns:

- **d_c = R/(√3 ξ)** is where the count fails with no shaking, the band's own end;
- **d\*** is where it fails within the wait, always nearer;
- the band is gone where d\* is under ½, since the flux then names the count.

So there are two ways to a point, and R1812 has only one of them. In a small ring warm enough the ends themselves meet
(d_c under ½) and no wait is needed. In a large ring of thin wire the wait closes the band first.

## How it is done blind

An agent that is not told of R1812 or of this law finds published rings. It gives me each ring's size, wire, ξ₀, T_c and
how long the measurement waits. What was seen, it writes to a separate file, `runs/scr/answers.md`. I work out the
numbers and commit them before I open that file.

| | Prediction | Killed if |
| --- | --- | --- |
| P1 | Where the band closes: 1 − t within a factor of 1.5 of what was seen | fewer than two thirds of the rings |
| P2 | How wide it stands well below T_c: d\* within 30% of the flux at which the count first moves | fewer than two thirds of the rings |
| P3 | Of any two rings measured alike, the one with more to fail together (larger b) keeps its past to a larger t | more than a quarter of the pairs fall the other way |
| P4 | Where one ring is given different waits, the longer wait leaves the narrower band | any ring falls the other way |

A prediction with fewer than three rings behind it is not told, not held. P2 is scored against d_c too: if d_c does as
well as d\*, the wait has not been shown to matter there.
