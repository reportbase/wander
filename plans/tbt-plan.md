# TBT: three balls touching at once

*29 December 2026 (Claude), on Tom's "yes, look into three balls touching at once", the third open item of
`papers/pool-engine.md` §14. An internal working document. What it can show is about the engine and about laws put in,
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

- Whether contacts at one moment should be taken at once. It would add no size and no list. Friction and the lost part would have
  to be settled for it (Smith and others have a rule for the lost part).

## Sources

- Smith, B., Kaufman, D. M., Vouga, E., Tamstorf, R. and Grinspun, E. (2012). Reflections on simultaneous impact. *ACM
  Transactions on Graphics* 31(4), 106. Opened in part.
- Hertz, H. (1882). Über die Berührung fester elastischer Körper. *Journal für die reine und angewandte Mathematik* 92, 156–171. Not opened.

## The freeze put right, the same day

Tom: "yes, put the freeze fix in both." The cure tried above was not enough: on 2,342 breaks more it still left 2 frozen. The grazing pair was one cause of two.

**The second cause.** A ball with follow leans on the ball it has struck. It bounces off and comes back in hops that shrink until they are
lost in rounding; the engine then did not ask the pair again until something else happened, and they sank into each other, by up
to 0.007 of the way between them. Pushed apart again, they jammed their neighbours.

**What `simulateEvents` does now.** Two touching balls meet if they close faster than its least speed. If not, they are asked for the moment
they come back faster than `RATIO.press`, or else when they have sunk by `RATIO.sink`, 10⁻⁵ of the way between them. A shot not at rest
in 40,000 events, one ball leaning on two or more for a long time, is played by the tick, which cannot stall.

`runs/tbt/freeze.mjs`, output beside it: of 5,000 breaks none froze, 5 went to the tick, no two balls sank further than 10⁻⁵, and
a break takes 14 ms where it took 82. Shots of the RLE runs that stay on the cloth are bit for bit as they were, 163 of 163; the scale test holds, 75 of
75; all 15 challenges are solved. Against the relations engine 301 of 302 shots in the air agree, where it was 302: in the one
the white leans on the 2, and `relations.mjs` was not given the new rule. `runs/tbt/after.txt` is played on the engine as it is
now, and `check.txt` on the one before; `check.mjs` takes an engine as its argument.

**Tried and left:** giving nothing back at a crawl. It made more shots freeze and not fewer, for the balls then stayed together and leaned.

# Run 2: contacts at one moment taken at once, in the relations engine

*29 December 2026, on Tom's "yes" to trying it in the relations engine first, the pool engine left as it is.*

**The rule, in `runs/rle/relations.mjs`, off unless asked for.** At each moment all the pairs that touch and are closing are taken
together. Each has one push, along its own pair, none pulling, and all are found together so that no pair is closing; then as far
again the other way, times what a contact gives back. If that leaves other pairs closing they are taken next, at the same moment,
till none is. This is Smith and others' rule. The masses come in as ratios. For a pair alone it is what the engine does now.

**Put in, and ours to answer for.** What is given back is taken at each round, as in turn. The grip of each pair is worked out from
the faces' slide before the round and that pair's own push, all of them together. A cushion comes after the balls. The pool engine's
rule for a ball leaning on another (`press`, `sink`) is taken in too, as an option, since a tight rack leans everywhere.

**Predictions, before the rule was written.**

1. Where no two contacts share a ball at a moment nothing changes: the 302 shots in the air are alike with the rule and without it,
   the same order of events and the same places to 10⁻⁹ of the table.
2. The V, nothing lost and no grip: 0.693 each and the white straight back at 0.2, to 10⁻⁹.
3. The tight rack broken 3.25° off: the same pots under all 20 listings (the pool engine's 18 of 20 differ), and no ball farther off
   than ten times what a nudge of 10⁻¹⁵ does.
4. The tight rack hit dead straight: the whole shot keeps its mirror to rest, to 0.01 R, and all 20 listings pot the same.
5. No round adds to what is moving (going and turning together).
6. Of the breaks the pool engine gives to its tick for running out of events, at least half come to rest within 40,000 events by this
   rule, and fewer do in turn.

Killed where a number falls outside. Script `runs/tbt/together.mjs`, output beside it.

## Results of run 2, the same day

Output `runs/tbt/together.txt`. Five of the six held. The leaning rule goes with both ways, so that they differ only in how the contacts of a
moment are taken.

| | Said | Found | |
| --- | --- | --- | --- |
| 1 | 302 shots in the air alike with the rule and without | 302, to 2·10⁻⁸ R | held |
| 2 | the V: 0.693 each, white back at 0.2 | 0.692820323 (2√3/5), 0.2, white straight | held |
| 3 | tight rack 3.25° off: the same pots under 20 listings, no ball farther off than ten nudges' worth | none differs; 1.7·10⁻¹¹ R, a nudge 9·10⁻¹² (in turn 19 of 20 differ) | held |
| 4 | tight rack dead straight: its own mirror to rest, to 0.01 R; the same pots under 20 listings | 5·10⁻¹⁴ R; none differs (in turn the mirror is off by 25 R, and 3 of 20 differ) | held |
| 5 | no round adds to what is moving | none does; each takes some | held |
| 6 | of the breaks given to the tick, half come to rest within 40,000 events | none of 8; in turn 1 of 8 | **killed** |

**What it comes to.** With contacts at one moment taken at once the list is gone: how the shot goes is told by how the balls stand,
and by nothing else that was looked at. It adds no size. It is less work too in a tight rack: 83 steps to rest where in turn takes
2,297. The rule is Smith and others'; that it goes with this engine is what was tried.

**Why the sixth failed.** Those breaks do not have three balls meeting at one moment. In four looked at, one ball is held between two
others (the 6 between the 4 and the 13, say) and meets them by turns, first the one and then the other, a moment apart each time, for as
long as it was watched. Taking one moment's contacts together does nothing for that. What it wants is a contact that lasts, a push that is held
while two balls stay together, which neither engine has.

**By the way:** given the pool engine's leaning rule, the relations engine agrees with it on all 302 shots in the air again.

**Not settled.** It is right about the list, not about the world: run 1 found this rule 0.07 of the white's speed from springs of Hertz's power,
and the two springs 0.15 from each other. How balls give is still to be put in. And a cushion met at the same moment as a
ball is still taken after it.

# Run 3: contacts that last, in the relations engine

*29 December 2026, on Tom's "yes, try contacts that last". The pool engine is left as it is.*

**The rule, `c.last` in `runs/rle/relations.mjs`, off unless asked for.** It goes with run 2's.

- A meeting slower than `press` gives nothing back, and the balls stay together. All the touching pairs are then settled as one.
- While they stay together each pair has a steady push, never a pull, just large enough that the two do not come closer. Where a pair
  would part by itself its push is nothing and it is let go. All the pushes of a moment are found together. This is the
  classical way with touching bodies (Moreau; Baraff 1994), not ours.
- A ball that slides takes the whole of a push, a rolling one 5/7 of it, the cloth holding the rest; one at rest does not stir under less
  than its rolling drag. The two faces grip as in a meeting.
- A held ball's path has no quartic, so while any pair is held the shot goes by short pieces of time, `c.last` of the thing's own
  pace each, and the held are put back to touching after each. Everything else is still found at its moment. **This is a step put
  in**, where the rest of the engine has none.

**Predictions, before the rule was written.**

1. Of the 8 breaks of run 2 that did not end, at least 7 come to rest within 40,000 steps.
2. Of 300 breaks of the page's own rack all do.
3. The list stays gone: the tight rack, 3.25° off and dead straight, has the same pots under all 20 listings, and dead straight it keeps its mirror
   to rest to 0.01 R.
4. Of the 302 shots in the air at least 290 are as they were, to 10⁻⁶ of the table.
5. It is what the hops come to. The white with follow into two that touch, and into a line of two: at rest no ball is more than 0.05 R from where the
   hops leave it (run 2's rule), and pieces half as long, or `press` a tenth, move it by less than 0.01 R.
6. No held pair is ever nearer or farther than touching by more than 10⁻⁵ of the way between them.

Killed where a number falls outside. Script `runs/tbt/lasting.mjs`, output beside it.

## Results of run 3, the same day

Output `runs/tbt/lasting.txt`.

| | Said | Found | |
| --- | --- | --- | --- |
| 1 | at least 7 of the 8 breaks that did not end come to rest | all 8, in 214 to 2,804 steps | held |
| 2 | all of 300 ordinary breaks | all of 4,500, none in more than 3,280 steps; a pair is held at some time in 2,081 of them | held |
| 3 | no listing matters, and the mirror is kept | other pots in 0 of 20, both ways; the mirror to 5·10⁻¹⁴ R | held |
| 4 | at least 290 of 302 shots in the air as they were | 301; in the other a ball moves by 2·10⁻⁴ R | held |
| 5 | within 0.05 R of where the hops leave them; pieces half as long or `press` a tenth move it less than 0.01 R | into a line of two the hops had not come to rest after 200,000 steps, so there was nothing to be near: 12 R from where they were stopped; pieces half as long, 0.001 R; `press` a tenth, 0.004 R. Into two that touch no pair is ever held | first part **killed**, second held |
| 6 | no held pair off touching by more than 10⁻⁵ | 1.0002·10⁻⁵ at most, `sink` itself and a little over: a pair that had sunk so far before it was held | **killed**, by a hair |

**What it comes to.** The fault that was left is gone from the relations engine: where a ball leans, or is held between two others, the shot goes
on and comes to rest, with no list, and nothing handed to a tick. With `press` a tenth the balls hop ten times nearer to rest before they are held,
and the end is the same to 0.004 R, which is what stands in for the comparison with the hops.

**What it cost.** The pieces are a step, 0.02 of the thing's own pace, √(R/G); it has no size, and is there only while a pair is held. About
half of ordinary breaks have a held pair at some time.

**Three loops met on the way, each put right after the predictions.** All were rounding: a held ball going to and fro between sliding and
rolling; a pair asked for again at a closing of 10⁻¹⁹; and a ball at rest but for 10⁻¹⁸. Before the last, 23 of the 4,500 did not end. The
cures are thresholds taken as shares of `press` and of a piece, no new numbers beside them but a millionth and a thousandth.

**Left out.** A ball pressed against a cushion still hops there. A rolling ball under a push is taken to go on rolling, though a hard enough push would
make it slide. No push is held in the air. None of it is against anything measured.

# Both rules in the pool engine and games

*29 December 2026, on Tom's "yes, put both rules in the pool engine and games".* `simulateEvents` meets the balls of one moment
through `meetAll` and holds touching pairs through `holdOf`. A pair by itself goes through `meet` as before.

- **Set beside the relations engine** with the same rules (`runs/tbt/engine.mjs`): 1,399 of 1,400 breaks alike to 0.001 R, the middle one to
  6·10⁻¹³ R; the other parts by 0.002 R.
- **6,000 breaks** (`freeze.txt`): none froze, none went to the tick, 8 to 10 ms a break.
- **The list:** tight or not, straight or not, no listing changes a pot (`after.txt`).
- **What did not change:** 162 of 163 cloth shots bit for bit; the other is a break where a ball had leaned, and a ball ends 0.002 R off. The scale
  test 75 of 75; all 15 challenges solved.

**Found on the way.** In clusters of balls of mixed sizes, a pair sank 0.4% into each other: once past `sink` it was no longer taken as
touching. It is now, and pairs that meet at a crawl are put back to touching. `relations.mjs` has this as `c.part`, so that run 3's
output still comes out as it was.

**Left.** In such clusters 3 of 400 still end elsewhere under another listing by more than a nudge of 10⁻¹⁴ moves them: two by up to 0.03 R, and one,
  where a nudge grows as well, by 1.2 R. It was not seen with
the grip between balls turned off: where balls close a ring their pushes can be shared out in more than one way, and the grip
hangs on the shares. Not seen in a rack of like balls. And a ball pressed against a cushion by another can take some
thousands of events in one moment before it settles; none came to the limit.

# Run 4: a ball that stays against a cushion

*29 December 2026, on Tom's "yes, work on the ball pressed against a cushion".*

**The rule.** A cushion met slower than `press` gives nothing back, and the ball stays against it: a steady push square to the cushion, no pull,
found together with the pushes between held balls, and Han's friction along it by that push. A cushion takes any push and does not
move. It counts as a cushion met once, when the ball comes to it.

**Predictions, before the rule was written.**

1. Of 6,000 breaks none freezes and none goes to the tick, and no shot has more than 200 events at one moment (now some have thousands).
2. At least 150 of the 163 cloth shots end with every ball within 0.01 R of where it does now, and all 15 challenges are solved.
3. A ball driven into a cushion by its own follow, and a ball held on a cushion by one that leans on it: with pieces half as long, or
   `press` a tenth, no ball ends more than 0.02 R elsewhere.
4. The relations engine with the same rule: at least 1,390 of 1,400 breaks alike to 0.001 R.

Script `runs/tbt/cushion.mjs`, output beside it.

**What came out** (`cushion.txt`).

1. **Passed.** 6,000 breaks: none froze, none went to the tick, at most 21 events at one moment.
2. **Passed.** 162 of 163 cloth shots bit for bit; in the other, a break, a ball ends 0.18 R off. All 15 challenges solved.
3. **Killed.** With pieces half as long a ball ends up to 0.068 R elsewhere (the middle shot by 0.002 R with three balls together, by nothing with one or
   two). With `press` a tenth, up to 0.088 R, the middle shots about the same.
4. **Passed.** 1,400 of 1,400 breaks alike, the middle one to 6·10⁻¹³ R. But breaks hardly ask for the rule: without it in the relations
   engine they agree as well. So the made shots are the test.

**The made shots.** 540 shots struck from afar never pressed a ball on a cushion. So the white was put close to a cushion as a head-on hit
leaves it, hardly going and its follow kept: 540 again, by itself, behind a ball on the cushion, behind two. The engines agree to 0.001 R on 531. The
other 9 are all behind two, by up to 0.024 R. There one engine finds a ball and the cushion met at one moment and the other finds them
one after the other; why is not known. Without the rule in the relations engine 187 of the 540 come out otherwise.

**A fault found and mended.** Until this run a ball touching a cushion, hardly going and pushed at it by its own spin, was not asked about
again, and it went through the cushion: in 56 of 360 of these shots. No break did.

**And another, in run 3's rule.** A touching pair that parted by a hair and came back was missed if a rounding had it sunk by 10⁻¹⁶, and then
waited until it had sunk by `sink`. It is told now from where it is. With that, 0 of 1,200 clusters of mixed sizes hang on the listing (it was 3 or 4 in
400), and the two engines, 1,399 of 1,400 before, agree on all. So what is written above of the grip and the ring was not the cause.

**The nine** (29 December 2026, on Tom's "yes" to looking into them; `nine.txt`). No prediction was written: a fault was looked for, by
following the two engines event by event. It is not that these shots are touchy: moved by 10⁻⁸ R at the start each engine moves by up
to 0.02 R in two of the eight traced and by under 10⁻⁴ R in the other six; and nudged by 10⁻¹⁰ R none comes near the other engine's end. There were two causes.

1. *In the pool engine.* When two balls meet, `respond` slides them back to where they touched, along their present going. The tick needs it,
   since it finds a meeting late. By events the pair is found on time, and what gap there is, 10⁻⁹ R, is what `mendHeld` leaves. The slide
   opened the next pair by as much, so that two meetings of one moment came one after the other. And where a held pair had crept into each
   other by `sink`, its line was turned back by about a thousandth, which in one shot changed the push by a tenth. By events a meeting is
   now taken as it stands (`now` in `respond`).
2. *In the relations engine.* After a slow meeting the pool engine puts the balls back against the cushions as well as each other;
   `relations.mjs` did so only for the balls. It does both now.

With both, 540 of 540 agree, the furthest to 8·10⁻⁸ R, and 360 of 360 fresh ones, to 5·10⁻⁷ R. Ordinary play is as it was: 750 shots
and 750 breaks against the engine before, all within 4·10⁻⁵ R. The scale test is bit for bit, and so is
the engine's crowd against EVD's scheduler. The crowds themselves, which double any error, go another way: over 20 seeds at η 0.3 they
have 9,221 contacts on the mean (±34) where they had 9,225 (±35).
