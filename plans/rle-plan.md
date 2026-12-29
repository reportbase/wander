# RLE: an engine whose state is relations only

*29 December 2026 (Tom: "why don't you focus on the pool engine. a physics engine that lives in relation space is
possible."). Begun as a sketch apart from `pool-engine.js`, which is not changed.*

**Where the pool engine stands.** It holds a direction as a pair (R1604), has one size at its top (R1449), and meets a
contact where the two shares add to 1. But what it keeps between contacts is each ball's x and z on the table, and its
speed in them: places, with sizes. The shares are worked out from those when wanted. So its contacts are read as
relations and its state is physical space's.

**What is tried.** Keep no place. For every two things keep how they stand and how that is changing, each told against
the first link, the one from the first thing to the second as it stood at the start:

- z = p_ij / p_12, a pair, for how they stand, and w = u_ij / p_12, up to one scale for them all, for how that changes;
- k_i = r_i / r_1 for the sizes, and ρ = r_1² / |p_12|², one number, for the first size against the first link.

Between contacts z goes on by τ·w. Two things touch where |z|² = ρ(k_i + k_j)², which is a + b = 1, a and b being the
two sizes as shares of the distance. A round rail is one more thing, met from inside, where the distance and the ball's
size are shares of the rail's: a + b = 1 again. The push lies along z and needs no unit vector, so it takes no root.
The one root is for when.

**What is put in.** Straight motion between contacts, the masses as the squares of the sizes, a bounce that gives back
24/25 of the closing rate, no spin and no cloth, and that the first link's way of facing at the start is held to.
Working any of it out is physical space's (R1957); what is meant by "relations only" is the state.

**Predictions**, written before the script.

1. *Seven numbers leave no trace.* Moving the whole scene (2), setting all of it going alike (2), turning it, making it
   larger, and making everything faster give the same starting state, exactly, in fractions. Kill: any one differs.
2. *The same play.* On 20 made scenes of 7 balls inside a round rail, 80 contacts each, the state kept as relations and
   the usual one kept as places give the same order of contacts and the same z at the end, to 10⁻³⁰, both worked to
   enough digits. Kill: one scene parts. An identity is expected: this checks the sketch.
3. *In ordinary floating point.* Against the many-digit run, the order of contacts stays right about as long by
   relations as by places told from the rail's centre, the middle count within 5 contacts. By places told from a point
   a million rails off it goes wrong sooner, by 5 contacts or more, and the relations cannot tell the two scenes apart
   beyond what rounding the start costs. Kill: either clause fails.
4. *What cannot be dropped.* Two scenes with every distance alike and every distance changing alike, one turning as a
   whole and one not, part. So how fast the first link turns, against the other rates, has to be in the state. Kill:
   they do not part.

What kind each is: 1, 2 and 4 are identities or classical (Galileo's relativity, similarity, Newton's bucket;
Poincaré 1905; Barbour and Bertotti 1982); 3 is a measure of what each state loses. None is evidence about the world.

## Run 1, 29 December 2026

`runs/rle/check.py`, output beside it. All four held.

1. In fractions the starting state was the same, exactly, under all five changes on all 20 scenes.
2. The same 80 contacts in the same order on 20 of 20, and z alike at the end to 10⁻¹⁸⁷ at 200 digits.
3. In ordinary floating point both the relations and the places told from the rail's centre had all 80 right, on every
   scene. So the first clause held without being put to the test: 80 was too few. By places a million rails off the
   middle scene was right for 61.5, and the relations worked out from those places for 63.5: what was lost, was lost
   in writing the places down.
4. Every distance and its rate alike, exactly, and all 20 pairs of scenes parted, the middle one at the second contact.

*After the fact* (`runs/rle/longer.py`): over 300 contacts the relations were right for 108 and the places for 107.5 in
the middle scene, the relations longer on 10 of 20, the places on 6. Level.

**What it says.** An engine can keep nothing but relations and play the same game. It has no place, no way the whole is
turned, no size, no speed of the whole and no pace, since none of these is in its state to be wrong. Its push takes no
root and no unit vector, and one root is left, for when.

**What it does not say.** It is no more exact than places told from near by. It keeps every pair, 28 here for 8 things,
where places keep 8, so its cost goes as the square. Nothing in the relation space moves, and it works nothing out: the
going on and the working out are physical space's (R1957). And one thing has to be held to that no present distance
tells, how fast the whole is turning, told here by the way the first link faced at the start (Newton's bucket). The
pieces are classical; the assembly was not searched for.

**What would be next.** The cloth, as one more thing: a ball is then told against something it slides on, which brings
in one number, a speed squared against the pull times the size. Then spin, as the ball's own turning told against its
going, which is 1 to 1 when it rolls. With those it could be set beside `pool-engine.js` itself on the reference shots.

## Run 2, the cloth and spin: plan

*29 December 2026 (Tom: "yes, add the cloth and spin"). Written before the script.*

The sketch is made to play the pool engine's own game: its table with jaws and pockets, its cloth, its cushions (Han
2005) and the balls' grip on each other (Alciatore's fit). The state:

- the table is one more thing, and its shape is ratios. The first link is between two of its marks, the ends of its
  middle line. For every two things, z (how they stand) against that link, and w (how that changes) against how fast the
  white is struck;
- k = r/L, each ball's size against the link;
- e = rω, how fast each ball's face turns, against the same rate as w. Rolling is e and w level, 1 to 1;
- one number for the cloth, N = G·L/V²: its pull against the going. Every drag and grip is a pure number times N.

**Predictions**

1. *No trace again.* The balls and the table together moved, set going, turned by any amount, made larger, and the
   pace changed (G as its square) give one starting state, to 10⁻¹², and the same play. Kill: a state or a play that
   differs. Rounding is allowed for as in 2.
2. *The same play as `pool-engine.js`*, on its reference shots that stay on the cloth (13 of 15; the jump and the massé
   leave it) and on 60 made shots of 7 balls with spin: the same contacts, cushions and pots in the same order, and the
   balls at rest within 10⁻⁶ of the table's length. Rounding grows at each contact, so the pool engine is also set
   against itself with the white moved by 10⁻¹⁵ of the table's length. Kill: one shot on which the pool engine agrees
   with itself and the relations do not agree with it.
3. *The one number matters.* With N doubled and nothing else touched, every made shot parts. Kill: one that does not.
4. *What the cloth keeps.* Through a slide w − (2/7)·slip is kept, and what is slipping only shrinks along its own line;
   and what the ball has of energy is (7/10)·(the first)² + (1/7)·(slip)². To 10⁻¹². Kill: a slide that does not. An
   identity (classical, Coriolis 1835).

**To be worked out, not tested:** whether how a ball goes and how it turns are a relation pair by R1688 and R1692.

**Put in:** the cloth's, the cushion's and the grip's laws are the pool engine's, and the table is taken not to turn.
This checks one engine against another. It is no evidence about the world.

## Run 2: what was found, 29 December 2026

`runs/rle/relations.mjs` (the engine), `runs/rle/cloth.mjs` (the checks), output beside them.

1. *Held.* Over 73 shots the starting states agreed to 2·10⁻¹⁴, and 72 played the same. The break parted, where the
   pool engine parts from itself too.
2. *Killed, by one shot.* 12 of the 13 reference shots and 59 of the 60 made ones were the same, event for event, with
   the balls at rest within 3·10⁻¹² of the table's length. The break (85 events) parted, at the 25th event, where the
   pool engine parts from itself at the 61st. Made shot 20 had the same events in the same order and one ball at rest
   2·10⁻⁴ of the table away, where the pool engine agrees with itself: that is the kill.
3. *Held.* With N doubled all 60 parted.
4. *Held.* 743 slides, to 3·10⁻¹⁶.

*After the fact, what the kill was* (`runs/rle/facings.mjs`). It is a slip in `pool-engine.js`, not in the relations.
The facings of the pockets are given there as pairs of three digits, (0.788, 0.616) and (0.242, 0.970), whose squares
add to 1.0004 and 0.99946 and not to 1, and its cushion (`han`) puts a ball's motion back together as if they added to
1. So a ball off a facing leaves up to about 0.04% too fast or too slow in part of its motion. Given a length of 1 in
both engines the shot agrees, 72 of 73 are alike and the break still parts. In the pool engine by itself that changes
one of the 73 shots, by 10⁻⁴ of the table, and all 15 reference shots are still solved. `pool-engine.js` is not changed
here: the games page carries it word for word, so a change goes to both.

**What it says.** The pool engine's game, with its cloth, spin, grip, cushions and pockets, can be played with a state
of relations only: how every two things stand and how that is changing, how each ball turns against the same rate, the
sizes as shares, and one number for the cloth. Radii and masses never come in as amounts: a ball's size and its spin
only come together, as how fast its face goes, and the masses only as a ratio of sizes.

**What the cloth changes.** Run 1 had nothing under the balls, so how fast the whole turns had to be held to. Here the
table is a thing that every ball is told against, and it is taken not to turn, which is the same thing put in at
another place. And since every ball is told against the table, those pairs alone would do: the pairs between balls
follow from them. That is the pool engine's own list of places, told in table's lengths. So with a table there the two
engines differ by what is divided out and by nothing else.

**How a ball goes and how it turns are not a relation pair** by R1688 and R1692 (argued). Each is had without the
other: each is told against the cloth by itself, and a ball can go with no turning or turn where it stands. And what
the cloth does to them is no turn: it trades one for the other along a straight line, 2 parts of the slip to the going
and 5 to the turning, until they are level. They are two amounts, as two balls' sizes are at a contact, where
a + b = 1 says when they touch.

**Not done.** A ball off the cloth (the jump and the massé), a slope, a crowd.

## The facings put right, 29 December 2026

Tom: "yes, fix the pocket directions in both places". In `pool-engine.js` each facing's pair is now divided by its length
(`unit2`), and the games page's copy is changed with it. After it the made shots agree on 60 of 60 and the break still
parts; the 15 reference shots are solved by the events and by the tick, end where they did, and scale bit for bit
(`runs/psv/check.mjs`). The outputs beside run 2 are of the engine as it was then, and are kept.

## Run 3, a ball in the air: plan

*29 December 2026 (Tom: "yes, add balls in the air."). Written before the script.*

A ball gets a height above the table and a rate of rising, told against the same link and the same rate as the rest.
Off the cloth nothing grips it and it falls at N, the one number the cloth had already brought in, so nothing new is
put in the state but those two. The rules are the pool engine's: it comes back up from the slate with half its rate,
or stays down under a small one; it meets another ball where a + b = 1 with the height counted in, pushed along z in
three parts, with no grip; it meets a cushion only while its foot is no higher than the cushion's nose, goes over it
otherwise, and is off the table once wholly past; and a pocket takes it only when it is low.

The pool engine takes a ball in the air by small even steps of time, everything on the table with it, and finds what it
meets late by up to a step. Here each landing and each meeting is worked out as a moment, as on the cloth. So the two
do not agree to rounding. What is asked is whether the pool engine comes to this one as its steps are made smaller.

**Predictions.** Shots: the jump, the massé, and 60 made ones of 7 balls with the cue raised by a slope between ⅓ and
2. The pool engine is run at 4, 16, 64, 256 and 1024 steps a frame.

1. *It comes to it.* Where the pool engine's last two agree with each other (the same order, places within 10⁻³ of the
   table), it has the relations' order, and is no farther from the relations than three times what its last two are
   from each other, or 10⁻⁹. Kill: one shot that does not.
2. *As its step.* Over those shots the middle distance from the relations falls by about 4 with each 4 times as many
   steps, between 3 and 5 each time from 16 on. Kill: one outside.
3. *No trace.* Moved, set going, turned about the upright, resized and repaced, each shot has one state, to 10⁻¹², and
   one play, but where the relations part from themselves under a nudge of 10⁻¹⁵ of the table. Kill: one other.
4. *What was there stays.* The shots of run 2 play as they did, to the last digit. Kill: one that does not.

## Run 3: what was found, 29 December 2026

`runs/rle/relations.mjs` now carries the height; `runs/rle/air.mjs` the checks, output beside it.

1. *Killed, by two shots.* 31 of 62 were alike by the rule. On 29 the pool engine's last two did not settle, so nothing
   was asked of them. Made shots 3 and 52 had the relations' order, but stood farther from them than three times what
   the last two were from each other.
2. *Killed.* The middle distance over the 31 fell by 6.4, 6.6, 5.2 and 2.6 at each 4 times as many steps, not by 3 to 5.
3. *Held.* The states agreed to 2·10⁻¹⁴ and all 62 played the same.
4. *Held.* Run 2's checks give the same output, to the letter, before and after.

*After the fact* (`runs/rle/air-after.mjs`). The rule of 1 was a poor measure. A meeting in the air falls somewhere inside
a step, and where in the step changes with every step size, so the pool engine comes in by jumps and not evenly, and two
sizes can agree by luck. Made shot 3 is 0.012 of the table off at 700 steps, 0.0003 at 1500, 0.005 at 2048 and 0.0003 at
3000. Over all 62 shots, asked at more and more steps:

| Steps a frame | The relations' order | Within 0.01 of the table | The middle distance |
| ---: | ---: | ---: | ---: |
| 4 (the page's) | 19 of 62 | 6 | 1.9·10⁻² |
| 64 | 46 | 38 | 2.9·10⁻³ |
| 1024 | 60 | 56 | 3.2·10⁻⁴ |
| 4096 | 61 | 60 | 6.8·10⁻⁵ |

So the pool engine does come to the relations. Both kills stand as kills.

**What it shows of the pool engine.** With a ball in the air, at the page's 4 steps a frame, it is not settled. The massé
of the challenges pots the 2 at 4 and at 8 steps and does not at 16, at 4096, or by the relations: that reference shot
goes in by the size of the step. The jump pots the 2 at every size. On the cloth this was put right when the events came
in (EVT); the air was left to the step. It could be given its moments in `pool-engine.js` as here, and the massé's
reference shot would then have to be found again. Not done: it is Tom's to say.

## The air by events in `pool-engine.js`, 29 December 2026

Tom: "yes, make the fix in both and find a new massé shot." `simulateEvents` now gives a ball off the cloth its moments
as `relations.mjs` does, and the games page's copy goes with it. `runs/rle/engine-air.mjs`, output beside it:

- 163 of 163 shots that stay on the cloth play as they did, bit for bit;
- 302 of 302 that leave it agree with the relations, the middle one to 3·10⁻¹⁵ and the farthest to 2·10⁻¹¹;
- at four times the top 75 of 75 are the same bit for bit; a shot in the air takes 2.0 ms where it took 2.4.

**A gap closed on the way.** A ball flown low over a side pocket's mouth, under the height of the nose, was neither
potted nor off the table, and landed outside and rolled on (1 made shot in 2,000 by the events; the rule was the
stepped engine's too). A ball more than 3 R past a cushion's line is now off the table at any height, by events and by steps
(`RATIO.gone`; no pocket reaches so far).

**The massé's reference shot** is found again: aim 17.6°, power 23.5, the cue raised 60°, struck 0.2 to the left (it was 23.15°,
28, 66° and 0.3). The white is back on the cloth before the 1, goes round it 2.4 R off, middle to middle beside it, and pots the 2.
It has room: aim −0.48° to +0.52°, power −0.6 to +0.7, the rise −0.85° to +0.65°. It goes in by steps as well. All 15 challenges are
solved by both. At the old rise of 66° no setting tried had 0.3° of aim and 0.5 of power to spare on each side.

Run 3's two scripts take the engine as it was then as their argument, since the one here no longer steps the air.
