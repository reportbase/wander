# TEK: what makes a system find its K, and not be handed it?

*Working note and plan, written 24 December 2026 before the run's script. Tom: "yes, work on what makes a system find
its K". The code was checked free first. An internal document (R1203). Nothing here is a ruling. The run's streams are
made by us: they show what follows from the premises and are no evidence about the world.*

## The answer offered, in three parts

**1. Handed or found is told by what K moves with.** A handed K is a whole number already in the law: a crystal favours
six directions, and six it is, for a large piece or a small one, warm or cold. Heat can only wash it out. A found K is
not in the law. The law has amounts, a jitter, a length, a push, and K is what one amount is to another, made whole
because the places are joined in a ring and must close. So change the amounts. If K moves, it was found. If K stays, and
only holds or fails to hold, it was handed.

**2. To be found, K needs something against it on both sides.** Too fine, and the places are lost to the jitter. That is
one end, and one end is a limit and no more: it says how fine K may be and leaves every coarser K alone. That is the
sheet of magnets, told how fine and not which. A K is found when something also works against its being too coarse. There
are two kinds:
   - *a push toward finer* that never stops, as in SCM (one place more after every write that holds) and in a cooling
     crystal, which shows every face that heat allows;
   - *a failure at the coarse end*, as in the ring of fluid, where waves too long give way as waves too short do.

**3. Point or band is told by whether a K that holds is left alone.** Where a K is always being moved, by a push or by
now and then a miss at each end, it rests where the two sides are equal: one point, the past forgotten. Where a K between
the ends is hardly ever moved, every K there stays: a band, and the past says which.

## The coarse end is J's

In the paper's terms the coarse end need not be brought in from outside. A thing made of m parts holds as a whole only
if its parts are read finely enough (§4, "J in an aggregate"; R1804, R1809). So the parts' K is pressed from both sides:
J loses the whole below, the jitter loses the parts above. Neither end is geometry's to call (R1810). Geometry gives how
large J is; that the whole then fails is the world's.

With m parts, a whole read in Kw slots, and a jitter s in turns of the ring:
- too coarse: the whole lands in another slot, chance A(m)·Kw/K, with A(m) about 0.23 √m;
- too fine: a part read again lands in another slot, chance 1.128·s·K.

The two are equal at K = √(A Kw / 1.128 s), whatever counts as too often. If a K holds only while neither chance passes q,
the ends are A Kw/q and 0.886 q/s, and the point lies at the root of their product. And the ends cross when m is large
enough: past that no K holds. So a jitter gives an aggregate a largest size.

## The run

Two rules on the same parts. *Each*: K moves by one at every miss, finer if the whole missed, coarser if the part did, and
stays if both or neither. *Often*: K moves by one only when more than a fifth of 2,000 acts miss at that end. The fifth is
put in (R1809's criterion). In both the script makes the test, in the world's place. The parts' places are even, and each
read is laid about any home.

Predictions, from `runs/tek/predict.py` (output beside it), which works each walk out exactly from the two chances:
- **T1.** *Each* rests at K = 20.5, 40.9, 81.6 for a jitter of 0.008, 0.002, 0.0005 with four parts, and at 30.0, 57.5 and
  81.1 for 1, 16 and 64 parts at 0.002: as one over the root of the jitter, and as the fourth root of m. Kill: any more than
  3% off.
- **T2.** *Often*, four parts at 0.002, after 300 blocks: from 6 and 12 to 21.7; from 30, 45 and 60 not moved; from 80 and
  120 to 78.2 and 78.9. Kill: an end more than 1.5 off, or a middle one moved more than 0.5.
- **T3.** The jitter raised threefold and let down again (0.002, 0.006, 0.002). *Often* goes 60, 26.2 and stays at 26.2.
  *Each* goes 40.9, 23.7 and comes back to 40.9. Kill: *often* more than 1.5 off, *each* more than 3%.
- **T4.** At 0.002 a whole of 46 parts has a K at which both chances are under a fifth, and one of 184 parts has none; the
  largest is 92. At the K where they meet both chances are 0.168 and 0.238. Kill: either more than 0.01 off, or a K for 184.

T1 differs from SCM, where a push and one end gave K as one over the jitter. Here two ends give one over its root.

## Run 1, 24 December 2026

`runs/tek/tek.py`, output `tek.txt`, 15 s. The plan and its numbers were committed first (1c0b252). **All four held.**

- *T1.* *Each* rested at 20.51, 40.85 and 81.57, and at 30.01, 57.36 and 81.14 for 1, 16 and 64 parts; all within
  0.3%.
- *T2.* *Often* came to 21.7 and 21.4 from below, 78.2 and 78.7 from above, and 30, 45 and 60 did not move.
- *T3.* *Often* 60, 26.2, 26.2. *Each* 40.9, 23.7, 40.9.
- *T4.* 46 parts: 0.1688 and 0.1643 where the two meet, and K from 64 to 80 held (steps of 8). 184 parts: 0.2385 and
  0.2362, and no K from 40 to 160 held.

## What it says

The two chances were worked out by hand and the run drew the parts, so what was tested is the working and not the
world. What is the reading's own is the sorting: what K moves with, one side or two, left alone or not. Held against
the five systems (`plans/own-k.md`) it sorts them as the survey did: the grain and the sheet of magnets handed, the
crystal's faces and the ring of fluid found, the fluid a band. It was made with the five in view, so that is no test.
A test would be a sixth system, sorted before its count is looked up; ratios that lock (a planet's turning to its
orbit) are one not yet looked at.

The largest size hangs on the fifth. With the criterion q it is m near (q²/(0.26 Kw s))², so it goes as one over the
square of the jitter whatever q is, and its number is the criterion's (R1802). Writing the thing in levels does not
get round it, since the parts' K bounds every level above (R1809). It takes the parts' errors as independent, which is
physics' to say.

*Known before.* A pattern that repeats has a band of lengths that hold (Eckhaus 1965, not opened). Let one end of the
pattern fade out slowly, so that waves can come and go there, and at most one length holds (Kramer, Ben-Jacob, Brand
and Cross 1982, the abstract). That is the band closing to a point when a K that holds is no longer left alone. The
balance of two errors, one falling with K and one rising, is an everyday one. The assembly was not searched.

*Tried the same day on two more systems, sorted first* (`plans/sixth-system.md`). None of ten predictions failed and
four were not told. The third part, point or band, was found weak: nothing in it says beforehand which a thing will
be.

**Ruled, R1811** (24 December 2026; Tom: "yes, record the ruling"). A K is handed where it is a whole number already
in the law, and found where it is what one amount is to another, with something against it on both sides. Whether a
found K is a point or a band is open.
