# CSP: a cushion that gives back less at speed

30 Dec 2026. Tom: "yes", to cushions that give back less when a ball hits them harder. Engine work: it puts right the fault
MPD run 1 found (its clause C2, killed) and is no evidence about the world. **No prediction was written beforehand.** One number
was fitted, to measurements already read, so its agreement with them is a fit and not a test.

## What was known

- **Snooker, by speed.** Mathavan, Jackson and Parkin (2009), a ball rolling square into a snooker cushion, 0.28 to 3.5 m/s:
  the share of its speed it keeps falls from 0.95 at 1 m/s to 0.80 at 3.5 (their fitted curve; the points are only in a figure).
- **Pool, at one speed.** A search found one measurement open to read: a forum post (AzBilliards, "Measuring Rail Rebound
  without a high-speed camera", May 2026; poster nataddrho), a ball with a spin sensor rolled softly into a pool rail. It turned 7.7
  times a second before and 4.0 after, 0.519, on a day of 47 °F, and 0.548 at 80 °F. It is one person's rail, not a published
  study, and "after" is taken here as once it rolls again. 7.7 turns a second is 1.38 m/s for a pool ball.
- No measurement of a pool cushion at several speeds was found. Alciatore's pages refuse automated reading.

## The rule

What the cushion gives back is e = 0.85/(1 + 0.00505·w²/(G·R)), w the speed straight into it. In metres a second that is
0.85/(1 + 0.018·w²).

- **The shape is the snooker cushion's.** The restitution Han's model needs to give their curve was worked out at six speeds from
  1 to 3.5 m/s. This form with one number for the fall fits it to within 0.006. Under 1 m/s their curve falls off again,
  which their fit's constant term does by itself, and it was not followed.
- **The level is the engine's own, 0.85, unchanged.** At 1.38 m/s a ball that has come to roll again keeps 0.525 of its speed,
  between the two pool figures; with the old rule it kept 0.548. The snooker cushion's level is higher, by 0.15 at 1 m/s.
- **The number is a pure one,** the speed told against √(G·R), so the table four times as large still plays the same game.
  That is a choice about how to write it: rubber has a stuff of its own, and a real larger table need not follow.

Put in: that only the speed straight into the cushion counts, for a ball coming in at a slant; that a pool cushion falls off as a
snooker one does; and all of it past 3.5 m/s, where nothing was measured (the hardest strike is 3.8).

## What came of it (`runs/csp/check.mjs`, `out.txt`)

| Speed, m/s | Kept before | Kept now | Snooker, measured |
| ---: | ---: | ---: | ---: |
| 0.5 | 0.811 | 0.808 | 0.897 |
| 1 | 0.811 | 0.797 | 0.948 |
| 2 | 0.811 | 0.755 | 0.908 |
| 3 | 0.811 | 0.695 | 0.836 |
| 3.5 | 0.811 | 0.661 | 0.797 |

- Each over its own value at 1 m/s, the two now part by 0.011 at most.
- 16 of 16 reference shots are the same bit for bit on a table four times as large.
- 15 of the 16 reference shots still did what they are for. The break potted nothing, and is now struck at 39 and 1.4°, where
  aims over 1.2° all pot a ball by either of the engine's clocks. "Two rails" still works, in a window a tenth of a degree
  wide by events; by the tick it misses at that aim, where before it did not.
- The relations engine was given the same rule and plays the same game: 60 of 60 made shots to 6·10⁻¹² of the table
  and 13 of 14 reference shots, the break parting as before (`runs/csp/relations.txt`).

The figures in the paper's §11 (the aim, the aid, the hand) were counted on the old cushion and were not counted again.
