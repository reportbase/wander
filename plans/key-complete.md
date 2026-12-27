# Is the key complete?

*Plan, 27 December 2026 (Tom: "Back to the cycle"; of the three offered, the key: "yes"; asked whether to plan it:
"yes"). Exact mathematics on made-up places, never evidence about the world. Script: `runs/key-complete/check.py`, seed
29. Written and merged before it is run.*

**The question.** R1784 says a record tells nothing without its key, kept with it: K, the rule for the place across
(R1783) and which thing is which (R1708). It records that the key is not shown complete (§11, "What no record tells").
Since then R1896 has said there are three ways to take the next read, and that one of them has to be put in. Which way
it was is not in the key. Is it needed to read a record? Is it told by records? If it is needed and not told, it belongs
in the key, and the list is short by one.

**What is run.** A pair's ring, once round 2π, with 2K even places right round, read from home, which is an edge. The
things hold still and are spread evenly on the ring, a million of them. Each is read twelve times, each time by one of
three ways (R1896):

- **the handover** (H): the kept place laid over the whole ring again, home at its middle. Here it leaves log₂ 2K bits a
  read, the read being right round;
- **a move with K held** (M): home at the middle of what all the kept places leave together;
- **a move with K free** (F, the first page's write): home at the middle of the last kept place, the next places f times
  as wide as the step it has just taken, as `runs/find-k/check.py` has it. The first K and f are put in.

A record is the list of kept places, each written as its place counted from home: 0 the first one way round, −1 the
first the other. That writing is a choice. It is the same for all three ways, so a record made by one can be read by
another.

**Why the identity of R1896 is not tried here.** R1896 says that at K = 2 the move with K held and the handover leave
the same record. That is of a read of K places from home to what lies across, a bit a read. Here a read is right round,
2K places, and the handover leaves two bits at K = 2 where the move leaves one, so the two part at the second act.

**Predictions.** Every number below is worked out from the three rules before the run.

*1. Needed.* Read a record by another way than made it, and see whether it still holds the thing: it does exactly when
the thing's record is the same by both ways. The share of things for which it is the same, through acts 1, 2 and 12:

- **H against M, K = 2 and K = 4**: 1.0000 at act 1, since both read first from the same home with the same places. At
  act 2 M's place is one of the two next to home, the thing lying within half a place of it, and H's is one of 2K, even.
  They are the same only where H's is one of those two, a share 1/K: **0.5000 and 0.2500**. At act 12, at most K^−11,
  H's places being even and independent: **under 0.001 and under 0.0001**.
- **H against F (½), K = 2**: 1.0000 at act 1. At act 2, where the first step was half a place (half the things), F's
  next places are a quarter as wide, eight right round, and so are H's: the same. Where it was one and a half places,
  F's are 3 right round and the thing is within a quarter turn: the same only where H's place is one of the two next to
  home, half of these. So **0.7500**. Through act 12: F never keeps a place one and a half from home twice running (−2
  or 1, then −2 or 1), since after such a step the thing lies within the two places next to home. So the share is at
  most that of H's records without it: 377 strings of 12 sides out of 4,096, **at most 0.0920** (the strings with no two
  such places running, a Fibonacci count).
- **F (½) against F (1)**, first K 2: 1.0000 at act 1. At act 2, after a step of half a place F (½) has 8 places right
  round and F (1) has 4: the same where the thing is within the inner half, a half. After a step of one and a half
  places both have two places next to home, wide enough to hold the thing: the same. So **0.7500**. Through act 12:
  **under 0.01**, a choice. Roughly F (½) has to keep to the two places next to home at every act, about 2^−10.
- **F (½), first K 2 against first K 4**: at act 1 the same only for a thing in the place just past home on the one side
  or the other at K = 4: **0.2500**. Through act 12: **under 0.01**, a choice.

Bands: ±0.003 on 0.7500, 0.5000 and 0.2500 (five standard deviations at a million is ±0.0022; the 0.003 is a choice).
1.0000 at act 1 is exact.

*2. Told, the paint even and known.* Two samples of a million things, each spread evenly, and a table of their first
four kept places. Records by one way against records by the same way: the two-sample chi² is within dof ± 5√(2 dof), the
band a choice. These are H against H, M against M and F against F. Records by two ways: beyond the band, for every pair
in 1. So with the paint known, records tell which way they were made, its K and its f. The rule for the place across is
not told even so: records are chance's under every one (R1783; `runs/place-across/check.py`, part 2).

*3. Told, the paint free.* The handover's record of a place is the place's digits in base 2K, so every string of places
is the handover's record of some place.

- Every record M or F makes is the handover's record of some place, at the same K, or at K = 2 for F from a first K of 2
  and at K = 4 for F from 4. Share: **1.0000** for each of the five.
- Not the other way: of H's records at K = 2 (paint even), **0.9080** keep a place one and a half from home twice
  running, which F (½) never does (F's own: **0**). And **0.9995** keep a place other than the two next to home after
  the first act, which M never does (M's own: **0**).

So with the paint free a set of records can show that it was not made by F, or not by M, and never that it was not made
by the handover. Then which way was taken is not told, and has to be kept with the record. That is R1783's reason, in a
weaker form: the rule for the place across is not told even with the paint known.

**Kills.** Any exact value outside its band; a bound broken; a pair of one way within its band in 2 when it should be
beyond, or a pair of two ways beyond it when it should be within; a share in 3 below 1.0000; a count other than 0 where
0 is foretold.

**What it would come to.** If all hold, the key needs one more part: which way the next read is taken, with K free its
first K and its ratio. Then for a thing that holds still on a pair's ring every input of an act is sorted. They are the
thing's place, which is told. The start home is a turn of the whole for one vantage, and for several it is told by the
things they share (`runs/untold/check.py`, part 1). K, the way and the ratio are the key, and in space the rule for the
place across (R1783). Which thing is which is the key (R1708). That sorting is argued from the three rules' code, not
searched.

**Not taken up.** A thing that moves, where the most it can move is put in beside the move with K held (R1847); which
acts of two records go together, for a thing that moves; records kept as bits, where the handover and the move with K
held are the same at K = 2 (R1896). No R number is taken; a wording goes to Tom after the run.

## Results (27 December 2026, Tom: "yes")

Run as written, fifteen seconds; output `runs/key-complete/check.txt`. Every prediction held.

*1. Needed.* The share of things still held through acts 1, 2 and 12: H against M at K = 2, 1.0000, 0.4999, 0.000001; at
K = 4, 1.0000, 0.2496, 0; H against F (½), 1.0000, 0.7497, 0.0011; F (½) against F (1), 1.0000, 0.7502, 0; first K 2
against 4, 0.2497 at act 1 and 0 at act 12. The bound of 0.0920 for H against F held with much to spare: the two keep to
one record far more rarely than that bound allows.

*2. Told, the paint even and known.* One way against itself: chi² 306 on 255, 48 on 31, 103 on 111, all within the band.
Two ways: 1,556,241 on 255; 1,938,427 on 4,095; 843,642 on 255; 1,492,789 on 111; 711,094 on 135, all far beyond. (A
warning that numpy prints there comes from empty cells, which are then left out; it changes nothing.)

*3. Told, the paint free.* Every record M or F made is the handover's of some place, share 1.0000 for all five. H's
records at K = 2 that keep a place one and a half from home twice running, 0.9076 (foretold 0.9080), F's 0; with a place
other than the two next to home after the first act, 0.9995, M's 0.

**What it comes to.** Which way the next read is taken is needed to read a record, and the records of things spread
evenly tell it; with the paint free they can rule out a move, never the handover. So, by R1783's reason, it is kept with
the record, and R1784's key is short by one: which way the next read is taken, with K free its first K and its ratio.
With it, every input of an act on a pair's ring, for a thing that holds still, is sorted (argued from the three rules,
not searched). A thing that moves, and which acts of two records go together, are still open. No wording is made; that
goes to Tom.
