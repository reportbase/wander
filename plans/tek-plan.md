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
