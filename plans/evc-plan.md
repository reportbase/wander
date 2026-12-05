# EVC: the event engine for crowds (5 Dec 2026)

Tom: "2 3", the third being games' crowds (more than `CROWD_N` = 40 balls) moved onto the event engine. `eventsFit` keeps
them on the tick. This is a probe of speed and of what happens, not a test with predictions. Its outcome: **the engine is
unchanged, and crowds stay on the tick.**

## What was measured
`runs/evc/probe.mjs` builds LCK run 3's crowd racks: half-size balls in a triangle of 9 to 17 rows, the white at power 52.
It plays each one on the tick and by `simulateEvents`, forced past `eventsFit`.

Times are milliseconds, the first rack of each size, on one core here.

| balls | tick | events, every pair asked each event | events, pairs kept (below) | events by count |
| ---: | ---: | ---: | ---: | ---: |
| 46 | 88–106 | 326–351 | 269 | 559 / 706 |
| 92 | 212–226 | 1,650 | 991 | 1,515 / 1,535 |
| 154 | 409–436 | 11,379 | 10,588 | 12,643 / 30,492 |

**Two tries at a crowd path, both reverted:**
1. **A cell grid,** with each step capped at a frame and then at a radius's travel. It changed nothing (about 11 s at 154 balls). The racks
   are packed, so a ball's 3 × 3 cells still hold some 13 others: about 2,000 pair tests an event, over 12,600 events.
2. **Pairs kept.** A pair's next meeting is kept until either ball changes its motion, or its two-frame stretch runs short of the
   step. The diff is in `runs/evc/cached-crowd.diff`. It cut the cost an event to a third. But at 154 balls the run had 30,492 events, 12,792 of them contacts,
   and 11,000 of those contacts belonged to two pairs in one touching chain (0–34, 34–104). Rolling balls that touch, with
   different decelerations, push each other again and again, a near-Zeno chatter. The tick settles such a chain by
   overlap in one substep.

In every case the pots part from the tick's. A crowd break is chaotic (LCK run 3), so this is no fault of either engine.

## What it says
Events cost 3 times the tick at 46 balls and 25 to 28 times at 154. The rest is not in the pair search. It is the events
themselves: every contact in a packed rack, and the chatter of touching chains. Faster crowds by events would need a
resting-contact rule: touching balls joined into one moving group, as LCK run 2's `group` joins contacts at one instant.
That is new physics in the engine, Tom's call. Not done. Nothing in games changes.
