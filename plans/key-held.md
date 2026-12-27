# Is the key complete for the move with K held, for a thing that moves?

*Plan, 27 December 2026 (Tom: "Plan the held move"). Made-up places and moves, never evidence about the world. Script:
`runs/key-held/check.py`, seed 31. Written and merged before it is run.*

**The question.** R1905 found that one record of a moving thing, read by the first page's write (the move with K free),
needs nothing of the move: how it moves is the paint. It left out the move with K held, where home goes to the middle of
what all the kept places leave together, widened after each act by the most the thing can move between acts, m (R1847,
R1896). That m is put in (§1, "Where K has to stay as it is"). Is it also needed to read the record, so that it goes in
the key, and is it told by the records?

**The set-up.** A pair's ring at K = 2, as in `runs/key-complete/check.py`, places a quarter turn wide, home an edge. A
hundred thousand things start spread evenly and move for 200 acts by at most 1/32 of a place between acts, by one of
three laws with a most, for R1847 is exact only for those: evenly within the most, the most either way, and the most one
way. The record is written with m = 1/16, more than the most, and is the place kept at each act counted from home. With
m kept so, home's steps are R1847's, (1 + 2m)/4 of a place and then half way between the last and m.

**Part 1: is m needed?**

- **The right m holds the thing at every act**, for all three laws: **1.0000** (R1847, exact for moves up to m).
- **A wrong m loses it.** The record read with m = 1/32 or 1/8 holds the thing at every one of the 200 acts for **under
  0.01** of things, for every law (a choice). The reasoning: the reader's home goes by the same kept places with steps
  settling at its own m, so it drifts from the writer's by about |m′/m − 1| of the way the writer's home has gone, and
  the told place is only about m wide. One way, that drift is 3 places or more by act 200; evenly within the most, it
  passes the told width within about a dozen acts on the typical path.
- **Where the record first depends on m.** Two writers, m = 1/16 and m′, write the same record through act 2
  (**1.0000**, exact: after act 1 home goes to the middle of the kept place whatever m is). Through act 3 they agree for
  **1 − |m − m′|** of things: home's second step is (1 + 2m)/4, so the two homes differ by |m − m′|/2 of a place on each
  side, and the thing, spread evenly there, falls between them that often. So **0.96875** for m′ = 1/32 and **0.9375**
  for 1/8, each **± 0.004** (five standard deviations at a hundred thousand).

**Part 2: is m told?** With the paint and the moves free, every such record is the handover's record at K = 2 of some
place that holds still: **1.0000**, on 10,000 records, their first 40 acts worked exactly in fractions. After the first
act its places are −1 or 0, which the handover also writes. So no record rules out any m, and none tells it.

**Part 3: the m put in must be at least the most the thing moves.** A thing that moves 1/32 of a place one way each act,
written with m = 1/16 and 1/32: **never lost** (R1847). With m = 1/64: **lost, every thing, by act 200** (exact): home's
steps sum to at most 200/64 + 2 × (1/4 + 1/128) places, under 3.7, while the thing goes 6.25, and the told place is
never wider than two.

**Kills.** A 1.0000 foretold that is not; a wrong m holding 0.01 of things or more through all 200 acts, for any law; an
act-3 agreement outside its band; any loss with m at least the move; any thing not lost with m = 1/64.

**What it would come to.** If all hold, then with K held, m, the most the thing can move, goes in the key beside
R1903's: the record cannot be read without it, and no record tells it. So with K free nothing of the move is kept with
the record, and with K held one number of it is. Which way the next read is taken decides whether anything of the move
is put in, not the thing. No R number is taken; a wording goes to Tom after the run.

**Not taken up.** The two shares that can stand in for m (R1852, adaptive steps): by R1903's reason they would be in the
key in its place. Laws with no most, such as a bell. Which acts of two records go together with K held.

## Results (27 December 2026, Tom: "yes")

Run as written, twenty seconds; output `runs/key-held/check.txt`. Every prediction held.

*Part 1.* The writer, and the record read with the right m, held the thing at every act for 1.0000 of things under all
three laws. Read with m = 1/32 or 1/8, none of the hundred thousand was held at every act, under any law. At act 200
alone a wrong m still held the thing for 0.19 and 0.36 of things evenly within the most and 0.11 and 0.22 the most
either way, the reader's home having wandered back over it, and for none one way. Two writers wrote the same record
through act 2 for 1.0000 of things, and through act 3 for 0.9688 (m′ = 1/32, foretold 0.96875) and 0.9375 (m′ = 1/8,
foretold 0.9375).

*Part 2.* Every one of the 10,000 records, over its first 40 acts, is the handover's of a place that holds still:
1.0000.

*Part 3.* Written with m = 1/16 or 1/32, a thing going 1/32 one way was never lost. With m = 1/64 every thing was lost,
the last first lost at act 10: the bound in the plan, by act 200, was a sufficient one, and loss comes much sooner.

**What it comes to.** With K held, m, the most the thing can move, goes in the key beside R1903's: the record is not
read without it, it first shows at the third act, and no record tells it. It must be at least the thing's most move, so
it is a number about the thing kept with the record. With K free (R1905) nothing of the move is kept. No wording is
made; that goes to Tom.
