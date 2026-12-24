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

## The rings, worked before the answers were opened

Eleven rings from seven papers (`runs/scr/inputs.md`). Nine are worked (`runs/scr/rings.py`, `rings.txt`). Left out: E, a
single jump in a field strong enough to matter inside the wire, and K, a wide ring of another kind. No ring's resistance
was measured, so the cost of a failure is taken from the penetration depth and the coherence length, which is the same
law before it is put in resistances. The two forms are not equal: near T_c the resistance form comes out about three
times smaller for ring A, since it runs its cost down from the cold and not from T_c. Waits not given are put in, 1,000 s
for a slow sweep and 0.1 s for one of a few turns a second; ten thousand times longer moves the closing by about 0.01 K.

Rings A to D are small, and there the ends meet at nearly the warmth where the wait closes the band. They try the wait
least. F, G, H and I are large, and try it most.

## Scored, 24 December 2026

`runs/scr/answers.md`, `score.py`, `score.txt`. The working was committed first (0848101 the law, f53f3a3 the rings).

| | Outcome | |
| --- | --- | --- |
| P1 | **Killed** | 4 of 7 rings (B, D, G, I) within 1.5 times; two thirds was needed. A is 1.55 off, C 2.0, H 1.5 |
| P2 | Held | 7 of 9 rings within 30% at the coldest reading (not H, not I); d_c by itself does 6 of 9 |
| P3 | Not told | only two pairs can be put in order by what was seen, and both fall as worked |
| P4 | Not told | no ring has its band given at two waits (below) |

### Where the wait shows

In three large thin rings, G, H and I. How far the count stands from the flux when it first moves, in turns; a half
means the flux alone tells the count:

| Ring, T | Ends, no wait | Worked, with the wait | Seen |
| --- | --- | --- | --- |
| G, 1.40 K | 2.95 | 1.56 | 1.68 |
| G, 1.47 K | 1.98 | 0.45 | 0.76 |
| G, 1.50 K | 1.39 | 0 | 0.50, a point |
| H, 1.35 K | 5.33 | 1.29 | 3.3 |
| H, 1.45 K | 3.76 | 0 | 1.17 |
| H, 1.48 K | 3.16 | 0 | 0.51, a point |
| I, 0.92 K | 3.42 | 2.85 | 2.14 |
| I, 1.12 K | 1.44 | 0.70 | 0.68 |

At 1.48 K ring H's ends still stand three turns off on each side, six or so counts any of which the ring could hold,
and the flux alone tells the count. That is a band worn to a point, as R1812 has it. The law puts it too early in H,
whose wire is the least known.

### Where it does not

In the small rings, A to D. There failure is so dear that the wait takes little off, and the band closes because its
ends come within one count of each other. With the known correction for a short ring, given in brackets before the
answers were opened and not scored, the ends alone come within 5% of six of the seven readings of A, B and C and of
F's warmest (`score.txt`; D's readings lean on its authors' own formula, so they are no check), and the closing is
within 1.5 times for six rings of seven, all but H. P1 stays killed: the correction was known to me and I left it out
of what was scored.

So a band has two ways to a point. It can wear in while it is waited on, which is R1812's. Or its ends can stand less
than one count apart, and then it is a point at any wait. R1812 says nothing of the second.

### The waits

Bluhm and others 2006 say that ring G moves a little later when swept faster, and give no number. Bluhm and others
2007 saw no change in ring F from 0.6 to 9.6 Hz; the law makes it 0.01 of a turn, too small to see. In ring K, not
worked, one more decade of rate takes about 0.2 of a turn. None goes against P4, and none is a band read at two waits.

### What it does not show

- The physics was known, and the papers' own authors fit most of these rings with it. Agreement here is agreement with
them.

- The cost of a failure is known only to a factor of two or so. Polshyn and others found 14 kT where the law gives 24,
and Petković and others 2020 need a factor of 1.2 to 6.

- The agent that gathered the rings read both sides, and chose them. It was told of neither R1812 nor the law.

**Added to R1812, 24 December 2026** (of the sentence offered, Tom: "yes"): a band whose ends stand less than one
count apart is a point at any wait. Where this page says R1812 has nothing of it, that was so when it was scored.

**Correction, 24 December 2026** (found rereading §4). "Why rings" takes the count of turns as a found K. It is a
times round, q, and not K places, as `plans/own-k.md` has it for a flow trapped round a ring. So the run tries how a
found count gives way, which is R1812's subject, and shows nothing of a K. The scores stand.

**Changed, 24 December 2026** (R1812; Tom: "yes, change the last sentence of R1812"): the sentence added after this
run now ends, *if a whole count stands between them, and if none does the count goes back and forth*
(`plans/pbc-plan.md`). The scores stand.
