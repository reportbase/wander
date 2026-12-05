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

## Run 2: the rules loosened (5 Dec 2026)
Tom, after run 1: "With lots of balls we need to loosen up the rules and allow optimizations that would not be possible on
the natural world." So a crowd (more than `CROWD_N` balls) now plays by events in `pool-engine.js`, with three changes,
all in the crowd path:

1. **Pairs kept.** Each pair's next meeting is asked once, over the stretch until either ball's motion ends, and asked again
   only when one of the two has changed. A pair farther apart than both can still go (`travel`) is not asked at all.
2. **One law let off.** A pair that has just met is not asked again for one tick (the tick's own substep, a ratio of the
   top). In nature, rolling balls pressed together bounce ever more finely. Here they meet at most once a tick, and any
   overlap a tick leaves is settled then, as the tick settles it.
3. **Holes asked only near an edge.** A crowd's ball farther inside the cushions' box than every hole's radius asks no
   hole.

(`eventsFit` let crowds in for this run.)

| balls | tick | events (run 2) | events by count | contacts |
| ---: | ---: | ---: | ---: | ---: |
| 46 | ~0.1 s | ~0.3 s | 517 | |
| 92 | ~0.3 s | ~1.4 s | 1,656 | |
| 154 | ~0.5 s | ~2.6 s | 2,855 (30,492 before the rule) | 1,371 (12,792 before) |

**Checks.**
- The fifteen reference shots come out the same to the bit as on `main`, and so does the ×4 scale test.
- Six crowd breaks (9, 13 and 17 rows) end at rest with no overlap, and two pass the ×4 scale test bit for bit.

**What is left.** Events still cost about 5 times the tick on a crowd. What is left is the quartic roots
(`rootsIn`'s halving), the pair scan at every event, and per-ball work. The pots part from the tick's, as any crowd break
does (it is chaotic).

**Not done.** Copying the engine into games, and baking games' crowd boards again (`tools/bake-pool.mjs`). Those wait
until this is merged.

## Decision (5 Dec 2026)
Tom, after run 2: "Why events again?" Then, to keeping crowds on the tick: "Yes".

Run 2's crowd path gave a crowd the tick's own rule (a pair met is not asked for a tick), at 5 times the tick's cost. The
exactness events buy is in aimed single shots. In a scramble of 154 small balls nobody can see it, and the pots part
anyway. So **`pool-engine.js` is back as on `main`**, and crowds play on the tick (`eventsFit` turns them away). Run 2's
change is kept as a record in `runs/evc/run2-crowd-events.diff`. It applies to `main` as of this date.

The rule stands: for crowds, shortcuts no nature allows are allowed, each named and keeping one top. The tick is already
such a shortcut.
