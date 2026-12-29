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
