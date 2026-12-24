# UTS: how much of the acts' spacing a record gives back, on a synthetic stream

*Plan written 24 December 2026, before the script. Tom: "this is still theoretical. we can create synthetic data as
needed."; "yes, run the synthetic stream". The code was checked free first: no `plans/uts-plan.md`, no `runs/uts/`, no
UTS in SPN or `docs/files.md`. Nothing here is a ruling, and none is asked for.*

**What this can show.** The stream is made by us, so the true times of the acts are known and what the record loses
can be measured. It shows what follows from the premises. It says nothing of whether the world does so.

## The question

A record keeps its acts' order and not their spacing (R1788). Give a cycle a stream whose acts are spaced unevenly in
a way we choose. How much of the spacing comes back from the record alone, how much with a second thing in the
record, and how does that stand beside the dual vantage's route, which is given a clock?

## The stream

20,000 acts, mean gap 1, five seeds, spaced four ways: *even*; *jittered* (each gap lognormal, spread 0.5 in the log);
*quickening* (the gap falls steadily from 1.5 to 0.5); *bursts* (nine gaps of 0.1, then one of 9.1).

The cycle at each act reads a pair, keeps one of K even slots, and opens the next act on the kept slot's near edge.
The slot is told by the handover's signs, with no angle. Only the moves are recorded: the slot kept, counted from the
last one, and, where said, how many times the thing came round (crossings of the join) since. K = 2, 8, 64, 256.

- *Alone.* The paint is a new pair at each act and has nothing to do with time.
- *With a second thing.* It turns steadily, 0.6180 of a round to a mean gap; a round is once round the read's ring.
- *With a second thing that slows*, its pace falling steadily to half, and a third that is steady.
- *With a law put in.* The thing wanders: its place moves by chance, by a spread that grows as the root of the time
  gone (0.02 of a round in a mean gap).
- *The dual vantage's route.* A clock, declared even, its tick 1/K of the second thing's round, and its pace wrong by
  one part in 1,000.

## True by construction, and not counted

Alone, the four spacings give one record, since nothing read depends on time. Quicken or slow everything together and
the record is the same. Acts evenly spaced beside a thing that slows, and acts that quicken beside a steady thing,
give one record. These are run as controls on the script.

## Predictions, worked out first

Write g for a gap in rounds of the second thing and f for the part of gK past a whole number.

- **U1. The slot, by signs, is the true slot** at every act and every K, and the moves added up never drift. Kill: more
  than 1 act in 10,000 off.
- **U2. With the rounds counted, a gap comes back to within a slot.** Its error has spread √(mean of f(1 − f))/K
  rounds, which is 1/(K√6) where the gaps are spread over many slots; the time of an act is told to 1/(K√12), as well
  at the last act as at the first. Kill: any of the 16 settings more than 3% off either, or the last tenth of the acts
  more than 5% worse than the first tenth.
- **U3. With the rounds not counted, gaps of a round or more are lost.** The share told wrong by a whole round or more
  is the mean of gK − K + 1 held between 0 and 1. Kill: more than 0.01 off at any setting.
- **U4. The clock does no better at the same fineness, and brings an amount that can be wrong.** As shares of the whole
  time, the gaps by the clock and by the second thing have errors within 3% of each other; as an amount, the clock's
  whole time is off by one part in 1,000, whatever K. Kill: either fails.
- **U5. A second thing that slows gives a wrong spacing and no sign of it; a third shows that two disagree and not
  which.** Evenly spaced acts are told as gaps closing to half (last hundred to first hundred, 0.50 ± 0.02 at K of 8
  or more). Beside the third, the two paces' ratio goes from 1 to ½. Kill: either fails.
- **U6. A law put in gives the spacing back slowly.** From the wandering thing at K = 256, the time that 100 acts took
  is told to a share √(2(1 + c²)/100), c the spread of those gaps over their mean: 0.141 for even acts. Kill: more
  than 12% off that for even, jittered or quickening. For bursts it is reported and not predicted, the long gaps
  being too few in a hundred for the root to hold. One gap alone is told to 141%, which is hardly told.

## Run 1, 24 December 2026

`runs/uts/uts.py`, output `runs/uts/uts.txt`, 27 s, reproduced by diff. The plan was committed first (cafba6a). **U1,
U2, U3, U5 and U6 held. U4 was killed.**

- *The record alone.* Four spacings, one record. The moves against the gaps show no more than chance (0.017 against
  about 0.018).
- *U1 held.* The slot told by signs was the true slot at all 1,600,000 acts, with nothing drifting.
- *U2 held.* All 16 settings within 0.3% of what was worked out, for a gap and for an act's time, the last tenth of
  the acts as good as the first (0.988 to 1.003). In rounds of the second thing an act's time is told to 0.144 at K =
  2, 0.036 at 8, 0.0045 at 64 and 0.0011 at 256.
- *U3 held.* With the rounds not counted the share of gaps lost was as worked out to 0.0006: for the jittered acts
  0.289, 0.140, 0.115 and 0.113 as K grows, and a tenth of the bursts, the long gaps, at every K.
- *U4 killed.* The clock's errors were to be within 3% of the second thing's. For jittered and quickening acts they
  were (within 0.9%). For even acts and bursts they were not at four of eight settings: 0.956, 1.174, 1.136 and 0.964.
  The half about the amount held: the clock's whole time was off by 0.991 to 1.007 parts in 1,000. *Why, seen after:*
  where gaps come in one or two sizes the error hangs on where that size falls among the slots, √(f(1 − f)), and a
  pace wrong by one in 1,000 moves it (gK by up to 1.4 slots here). U2's own rule, given the clock's pace, gives each
  ratio to within 0.9%, so the prediction was wrong and the rule was not. Neither route is the better by it: it goes
  either way.
- *U5 held.* Even acts were told as gaps closing to 0.502 beside the thing that slows. Beside a steady third the two
  paces' ratio went from 0.998 to 0.501 to 0.503. The record is the same whichever of the two is the uneven one.
- *U6 held.* The time 100 acts took was told to 0.146 (worked out 0.141), 0.161 (0.160) and 0.146 (0.141); for the
  bursts, not predicted, 0.420 (0.407). One gap alone, 1.44 of itself.

**What it says.** The first of a tick's two declarations can be bought with a second thing, or with a law, and each is
itself taken on trust: nothing in the record says that the second thing is even or that the law holds. A clock is a
second thing on which that trust has been declared, with a pace beside it. All of it is worked out from the premises
and none of it is evidence about the world. No new number (R1698), and no ruling.
