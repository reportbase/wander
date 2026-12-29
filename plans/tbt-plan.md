# TBT: three balls touching at once

*29 December 2026 (Claude), on Tom's "yes, look into three balls touching at once", the third open item of
`papers/pool-engine.md` §12. An internal working document. What it can show is about the engine and about laws put in,
never about the world: every number is worked out, none measured.*

## The question

Two balls that touch are one pair: a + b = 1 says when, and the pair says which way. Where a ball meets two at the same
moment there are two pairs, each at 1 at once. The engine takes them one after the other, in the order the balls are listed.
Nothing it asks says which is first. How much hangs on that, does any rule need no order, and what is
the least that must be put in for an answer?

It is a known fault of taking contacts in turn. Smith, Kaufman, Vouga, Tamstorf and Grinspun (2012, *Reflections on
simultaneous impact*) ask that a mirror-alike scene come out mirror-alike, and give a rule, *generalized reflections*, that
does. Bernoulli's problem, one ball into two, is theirs as an example. So nothing here will be new.

## Four ways of answering

- **In turn:** the engine's, each closing pair by itself, again and again, until none is closing. Any order.
- **At once:** all closing pairs together, each push along its own pair, none pulling, so that together they stop closing;
  then as far again the other way; again until none is closing (Smith and others).
- **By springs:** each touching pair pushes back as its squeeze to the power p, from the moment of touching until all are apart.
  p = 3/2 is Hertz's law for round things (1882), p = 1 a plain spring. The ways to each other are held, which is the
  limit of hard stuff, and then how hard it is drops out (it sets only how long the meeting takes).
- **On the table:** the engine itself, whole shots, its balls listed in other orders.

## Predictions, before any script was run

White straight into two that touch each other (the V), nothing lost, speeds as shares of the white's:

1. *In turn* sends one ball off at 0.866 and the other at 0.433, two to one, whichever is listed first, and the white aside. *At once*
   sends both at 0.693 (2√3/5) with the white straight back at 0.2, and *springs* of either power do the same.
2. For balls in a line, white head-on, the order does not matter, and *at once* gives the same as *in turn*: the last ball alone
   goes. *Springs* at p = 3/2 do not: the last of three takes 0.95 to 0.995.
3. A tight rack of fifteen, hit dead straight: over 200 orders, the speeds just after differ from order to order by 0.2 of the white's
   speed or more, for at least one ball. *At once* is nearer the 3/2 springs than the middle one of the 200 orders, but misses them
   by 0.05 or more for some ball.
4. The two powers differ in the tight rack by 0.02 or more for some ball. So what is put in is not how hard the stuff is but how it
   gives.
5. On the table, a tight rack broken 3.25° off: listing the balls in other orders ends in different pots for at least half of
   20 orders.
6. The page's own rack stands 0.02 apart (R is 0.45), so it has an order of its own. Broken at the reference 3.25° it comes out
   the same under every listing, up to what a nudge of 10⁻¹⁵ does. Dead straight it does not.
7. Of the fifteen reference shots none has two contacts sharing a ball at one moment.

A prediction is killed if its number falls outside what is said. Script `runs/tbt/check.mjs`, output beside it.

## Results, the same day

Output `runs/tbt/check.txt`. Six of the seven held.

| | Said | Found | |
| --- | --- | --- | --- |
| 1 | the V in turn 0.866 and 0.433, white aside; at once and springs 0.693 each, white back at 0.2 | the same, all three | held |
| 2 | in a line no order matters; 3/2 springs give the last of three 0.95 to 0.995 | 50 orders alike to the bit; 0.9945 | held |
| 3 | tight rack: a ball's speed spans 0.2 or more over 200 orders; at once nearer the springs than the middle order, and off by 0.05 or more | 0.70; at once off by 0.070, the middle order by 0.27, the best of the 200 by 0.21, the engine's own listing by 0.38 | held |
| 4 | powers 3/2 and 1 part by 0.02 or more | 0.15 | held |
| 5 | tight rack on the table, 3.25° off: other pots in at least half of 20 listings | 8 of 20 | **killed**, by a fault found below |
| 6 | the page's rack has an order of its own, but for dead straight | off line, listings move a ball 4·10⁻⁹ R, a nudge 3·10⁻⁹; dead straight, 22 R | held |
| 7 | no reference shot has two contacts sharing a ball at one moment | none | held |

**What it comes to.**

- Taken in turn, a scene that is its own mirror comes out lopsided: every one of the 200 orders does so, by 0.24 to 0.68 of the white's
  speed. Nothing in the scene asks for it. It is the list that shows.
- *At once* needs no list and keeps the mirror, and here its miss is a third of the best order's.
- No rule of that kind is the answer by itself. The two springs part by 0.15, twice what *at once* is off by. So what has to be put in, beyond the pairs,
  is how the stuff gives when it is pressed: the power, a number with no size. How hard it is drops out.
- That a relation says when and which way but not how it is shared among three is a reading of this, not a finding.
- For the page's games it hardly matters: their balls stand a little apart, so one contact comes first. It matters for a rack
  set tight, and for a dead straight hit.

## A fault found on the way: shots that freeze

The tight rack's shot in prediction 5 made 199,234 contacts, all but some 400 of them between the 5 and the 15 at one
moment. They were grazing: by rounding they closed at about 10⁻¹⁹, the push was too small to change either ball's motion, and
the engine asked again until it gave up (200,000 events), with other balls still moving. **It is not only the tight rack's.** Of 352
breaks of the page's own rack, aim within 12°, power 20 to 60, any tip within 0.4, 10 froze so.

Tried in a copy, not in the engine: two touching balls count as closing only when they close faster than the engine's own
least speed (`poly[1] < -2 * EPS * rr` in `simulateEvents`). Then none of the 352 freezes, no two balls overlap more than
before, and 298 of the 342 that had not frozen are the same bit for bit. With that copy (`runs/tbt/after.txt`, after the fact) the tight rack has other pots under 18 of 20 listings, and
under none of ten nudges of 10⁻¹⁵: it is the listing and not the rounding.

## Left

- The freeze put right in `pool-engine.js` and the games copy, and the baked games checked.
- Whether contacts at one moment should be taken at once. It would add no size and no list. Friction and the lost part would have
  to be settled for it (Smith and others have a rule for the lost part).

## Sources

- Smith, B., Kaufman, D. M., Vouga, E., Tamstorf, R. and Grinspun, E. (2012). Reflections on simultaneous impact. *ACM
  Transactions on Graphics* 31(4), 106. Opened in part.
- Hertz, H. (1882). Über die Berührung fester elastischer Körper. *Journal für die reine und angewandte Mathematik* 92, 156–171. Not opened.
