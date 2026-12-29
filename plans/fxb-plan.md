# FXB: balls that do not move, by events

*29 December 2026, Tom: "yes", to bringing fixed balls into the engine's events. Engine work. Not a test of the read–write hypothesis, and no
evidence for it.*

A fixed ball is a post: bumper pool's bumpers, pool golf's posts, demolition's steel. By events the pool engine plays none, so every shot on a
table with a post is stepped.

A fixed ball is one that nothing can move: its share of any push is nothing, and so is its share of any rub. As a ratio, the other ball's mass over its is 0. Nothing
else in the engine's laws needs changing. The tick has the first half only: a post takes no push, but the rub of the faces still sets it going and turning,
by one over its mass, unless its game holds it.

What is put in: `lightOf` (one over the mass) is 0 for a fixed ball, and so is one over its `m` where the rub is shared. Two fixed balls touching ask nothing of each other,
nor does a fixed ball of a cushion. It is at rest on any slope.

## Run 1

`runs/fxb/posts.mjs`. Written before the script.

1. A table with no fixed ball plays bit for bit as it did, by events. Killed by one shot of 265.
2. A fixed ball's place, speed and spin stay bit for bit what they were set to, by events and by the tick. Killed by one bit.
3. One ball on one post, at the moment of meeting: its speed along the line comes back at 0.96 of what it was; across the line and in spin it changes by the
   rub, which is the smaller of the grip times the push and what stops the slide, worked out apart from the engine. Killed at 10⁻⁹ of the speed.
4. Shots among posts: the tick made 1, 2, 4 and 8 times as fine comes nearer the events' end each time, in the middle.
5. Breaks into a rack among posts, on a level table, end: none frozen, no ball in another or in a post by more than 2·10⁻⁵ of a width.
6. A heap let onto a slope with posts on it comes to rest: the same three.
7. The scale test with posts is bit for bit.

### What came out

`runs/fxb/posts.txt`. All seven held, prediction 6 only after a fault it showed was mended.

1. 265 shots of 265 bit for bit.
2. No post moved, in 600 shots by events or by the tick, 240 breaks, 128 heaps and 10,000 meetings asked both ways round.
3. Within 2·10⁻¹⁵ of the speed of the law worked out apart, whether the rub slid throughout (about 87 in 100) or stopped the slide.
4. The tick from the events, in the middle of 40 shots, by three seeds: 4.5 to 6.2·10⁻² R; made 2, 4 and 8 times as fine, 2.0 to 3.7, 1.4 to 1.9 and 0.6 to 0.7·10⁻².
   A few shots stay far off, up to 2 R at the finest: a ball sent from post to post parts from a near one quickly.
5. 240 breaks of 240 end: none frozen, none given to the tick, none in another by 10⁻¹⁵ of a width.
6. 128 heaps of 128 at rest, on seeds (31 to 46) first used after the last change: none frozen, none given to the tick, none in another by more than 10⁻¹¹ of a width. As in TLT, a big one is slow, usually a second or two and half a minute at worst.
7. 15 of 15 bit for bit.

The fault was the slope's and not the posts'. On the first seeds two runs of 8 heaps did not end in 150 s: a pair was met at one moment without end. After a meeting `holdOf` took a hair of slip out of a ball's going,
and set a ball all but stopped to rest; either had the pair closing again. Both now leave the going alone on a slope. TLT's 80 heaps had not met it; 80 more without posts, run since, all come
to rest too (`runs/tlt/heaps-again.txt`).

Limits: the other engine (`relations.mjs`) was not given posts, so nothing sets the many-ball shots beside a second engine but the tick.

## Run 2. A post overlapped

The same day. Games' Demolition, played by the tick, still had its steel moved by up to 0.14 after run 1. Two balls sunk into each other and not closing are put apart by half the overlap each,
and the post took its half: run 1's posts were never set down sunk, so prediction 2 held on what it asked and did not ask this. Now the post stays and the other
takes the whole (`respond`). `posts.mjs lap`, a check of the mending and no prediction: of 6,000 such meetings the post moved in 3,954 before and in none after, and no pair is
left sunk. Predictions 1, 3, 4, 5 (60 breaks) and 7 asked again: the same.
