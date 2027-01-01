*`plans/relation-space-note.md` (30 Dec 2026; Tom: "create a note to save these"; "Only our current note is good. If there is a conflict, the note is correct."; rewritten clean the same day, Tom: "lests see if we can get near  a 10 on a read").* The note that governs the physics. Formalized 31 Dec 2026 (Tom, after the eighth cold read, 6.5 of 10: "its not that complicated."; "rewrite it"; "you should formalize what I said."): §1 definitions D1 to D14 and §2 statements S1 to S16, each from Tom's words by T number; §3 what follows, F1 to F7, Claude's derivations with the classical pieces named (the Cauchy and its median as the thumb, K's places from the median, the stage as the Cauchy by doubling the angle, the toolbar's gaps and K, the interlock as the line taken K at a time round a circle, the join); §4 open; §5 Tom's words T1 to T153, verbatim, which stand where the rest differs. R1982, re-ruled from it on 30 Dec 2026, was archived the same day (Tom: "ok"); S7 holds what stood of it. The note before the rewrite is in the history.

*`papers/reads-and-writes.md` (31 Dec 2026; Tom: "Stat the first draft of the new read write paper.").* The first draft of the new *Reads and Writes*, begun from `plans/relation-space-note.md`, which governs: every statement cites the note's item in square brackets, and nothing is taken from the archived papers beyond what the note cites. Nine sections: what is put in, the read's capacity and its median, the Cauchy, the write's dials and the toolbar's gaps, the interlock, the weight, embedding and members, where it stops (the note's §4), and what is not in the draft. Where the two differ, the note is correct and the paper is changed to match. The archived text is at `papers/archive/rw-2026-12-30/reads-and-writes.md`; `runs/rw-map/build.py` still reads that.

*`plans/relation-space-working.md` (30 Dec 2026).* The working behind the note, as it stood before the clean rewrite, Claude's errors kept and marked. The record, not in force.

*`big-table.html`, the big table (31 Dec 2026; Tom: "the entire point is to use cauchy."; asked whether to build the page: "yes"; then "there would be a vertical k and a horizontal k, not just one box.  see recent demos for how this works."; then "still not correct.   where is the k.  where is the pool table.").*
A pool table 252 balls by 156 with 10,000 balls, wood, sights, cushions and cloth, no pockets, no friction and nothing lost, run event by event as VPT run 2's table; and `fisheye-dial.html`'s toolbar over it: K square boxes to a bar, box k laid at P·tan(kπ/K) from the
focus, P = box/tan(π/K), touching there. The dials are the box and the fisheye, the space between the boxes on a bar in pixels, and K, across and down, is the least count whose space is at or under it (that page's rule). The boxes are numbered to K and reused as the bar turns, box k holding every Kth piece.
Every piece is alike in size and drawn at one scale (24 px a ball), so the space opens between the boxes and never in the table. No line is drawn round a box of the array (Tom, the same day: "remove the colored border between the k slots."); the bars keep theirs, to count K by. A button finds the K with no seams in view (Tom, the same day: "add a button to calculate the k that removes the seems in the viewport."; then "only the seems in the viewport need to be removed.   would be nice if there was a clean way to do that."):
K = π/atan(√(b·pixel)/h), h half the bar, the count at which the last space in view, b(h/P)², is under one pixel of the screen; such a space takes the table's own next pixel. (The first build kept every box within half a pixel of its touching place, which asked for nearly three times the K.) The box, the window or the screen changed, it is worked out again; pressed again, or the fisheye moved, the dial has it back (`?seam=1`). Past the view the space opens as before. Under it the whole table, the K by K pieces within a half turn ruled on it and those in view outlined in gold. A white square is the unit square of the world, centred on the focus (Tom, the same day: "the world in this demo is a rectangle.   geometry assumes the unit circle which  requires a square."; "draw a white  square to represent the unit square of the world, centered at where the read is embedded."); its side is the table's short side, which is Claude's choice. A drag on the array moves both ways, on a bar that way alone, a press on the table goes there; the arrows step a piece.
`?gap=` (1 to 4000), `?size=` (20 to 120), `?x=`, `?y=` in balls, `?go=0`, `?seed=`; `window.__bigTable`. Checked in a browser: opened at 1200 px wide it gives K 57 across and 16 down, on a phone 20 and 14; the bars, the array, the press and the dial by real mouse and keys; the energy kept and no ball outside.
The first two builds, the same day, ran a Cauchy look of the table on by itself and coloured the balls it still held, as run 2 does, with boxes of a 64th of a ball: neither the K nor the table could be seen. That comparison stays with the run. Never evidence.

*`plans/vpt-plan.md`, run 2, `runs/vpt/toolbar.cpp`, `read2.py`, `out2.txt` (31 Dec 2026, Tom, offered the table with a Cauchy look: "see the games toolbar for how to do it.").* The look
laid as the toolbar, K places by tangents over the whole table with a thumb, against run 1's cut view and an even ruler of the same K. From K = 2¹² the
toolbar stays right about the middle longer than a cut view 20 across, 1.5 times as long at 2²⁰ as even an exact one; at 2⁸ it is 9% behind, a recorded miss, which kills
"no worse at every K". It beats the ruler by two to three doublings of K. The best thumb was four balls wide at both K tried. Made for it, never evidence.

*`plans/vpt-plan.md`, `runs/vpt/` (31 Dec 2026; Tom: "the change is that discreet things are embedded in continuous things.";
"let's say we just have a large pool table, with say 10000 balls. but you can only see a part of the large pool table. at at
time."): ten thousand balls running on in full, and a view of part of them run on by itself from one look.* The view is its own until
what is outside comes in; each doubling of the look's K adds about 0.4 of a unit of time until then, and past some K a finer
look tells no more: 8, 12, 18 and 27 doublings for views 10, 20, 40 and 80 balls across, to 5%. Three of four predictions held; missed: a
view twice as wide is its own 1.5 times as long, not twice. A made table, never evidence about the world.

*`plans/prw-plan.md`, `runs/prw/` (31 Dec 2026; Tom: "but a real universe has the interface  between the discrete and the
continuous."; "yes, plan the pool table with read-write contacts"; "yes"): a pool table whose contacts are read–write pairs.* At a
contact one of K places a side is kept of how a and b stand, and the balls go on from its middle. The stretch of an ordinary
contact is gone, like starts are drawn together, and the record runs dry (5.2 bits in all at K = 2); a record kept beside the ordinary
table goes on at 1.59 bits a contact, that table's own stretch. Five of eight predictions held, one an identity needing more places,
two missed (paths close, later than foretold; forty balls go on closing). At K = 1 the speeds tell by 2%. A made table, never evidence
about the world (R1745).

*`plans/csp-plan.md`, `runs/csp/` (30 Dec 2026; Tom: "yes", to cushions that give back less when hit harder): `pool-engine.js`'s
cushion now gives back 0.85/(1 + 0.00505·w²/(G·R)), w the speed straight into it (`railGives`, `RATIO.fadeRail`).* The shape is a
measured snooker cushion's (Mathavan and others 2009), the level the engine's own. One number fitted, so no test. The break's
reference shot is now 1.4° at 39. The relations engine (`runs/rle/relations.mjs`, `c.fadeRail`) has the same rule. Told in
`papers/pool-engine.md` §5 and §10. Engine work, and no evidence about the world.

*`plans/place-hand.md`, `runs/place-hand/` (30 Dec 2026; Tom: "yes, measure the hand's error"): how much a slip of the hand
spoils the strike the games' aid finds to leave the white at a place.* With slips put in (0.4° in the aim, 5% in the power, a
twentieth of the radius in the height) the white is within two balls' widths 67 times in 100 on made-up tables and 80 in the
pool games; the aim's slip does the most harm, and other strikes to the same places are spoilt as much. Two of six predictions
held. The run drives the games page (`PAGE`, `GAMES`, `LIBS_DIR`). **A generator to avoid:** `(s * 1103515245 + 12345) % 2147483648` in plain
numbers repeats after some 10,500 draws; use `Math.imul`. Told in `papers/pool-engine.md` §11. Engine work, and no evidence about the world.

*`pool-effects.js`, `effects.html`, special effects on the pool engine (30 Dec 2026; Tom: "take a look at the pool
engine, seems like this could be used for special effects", then "do it in wander for now. with demos.").*
`pool-effects.js` is a layer over `pool-engine.js`, which it needs loaded first and does not change:
`POOL_FX.world(seed)`, `step(world)` a frame of 1/60 s, and `FX`, the effects, each laid at a place on the floor:
`blast`, `throwAt`, `fountain`, `sparks`, `firework`, `hail`. `heap` and `post` are what they are played among. The
engine does the falling, the bounce, the contacts, the breaking and the blast's ring. The layer adds bits with a life,
height for the ring and for what breaks, breaking by a fall, small pieces ground to bits of the same volume, air for a
firework's sparks, and a rougher floor. Seeded, so an effect is the same each time.
One thing found in the engine and left as it is: off the cloth it takes the heights of two balls at their feet, so a
small ball coming down on a large one is met too low, by the difference of their radii. For balls of one size, which
is every game but the ones with pieces, there is nothing in it. The layer raises both to their centres for the contact
(`touch`). To put it right in the engine itself would be a change there and in games.
The page has seven demos, a press on the floor setting the effect off there, the bits passing through each other or
bouncing off, full speed or a fifth, and in the corner how many things move and what the engine takes for a frame on
the visitor's machine. `?fx=` blast, smash, drop, fountain, sparks, fireworks or hail; `?meet=1`; `?slow=1`; `?go=0`.
`window.__effects`. Measured in the sandbox, 450 frames each: 0.2 to 1.2 ms a frame on the mean and 7 at worst with
the bits passing through, up to 1,250 things moving; bouncing off, 0.6 to 7.6 and 14 at worst (the fountain). No
drawing is in those figures. Checked: the seven, a press on each, Enter, the buttons, the same seed twice, 390 and
1,000 wide, no errors; not a real phone, and `npm test` was not run. Pictures, and no evidence about anything.

*`plans/place-white.md`, `runs/place-white/` (30 Dec 2026; Tom: "yes, try placing the white by the share"): the share of a
contact turned round, to say which power and height of strike leave the white at a wanted place when a ball is potted.* With
no cushion met it is there within a ball's width in 2 flights 81 times in 100, about as a search about the best so far does in 16 (84);
with the share called even, 11. After one cushion it is a good start and no more (38 against 23 in 2 flights, behind at 8), after two
or more only a beginning. Four of seven predictions missed; by its own rule it does not fail. Classical mechanics, engine
work, and no evidence about the world; nothing in the engine or the games is changed. Tried in nine-ball
the same day, it won no more games (2,207 to 2,171), and was not taken. Both this and
`plans/aim-write.md` are told in `papers/pool-engine.md` §11 (Tom: "yes, add both results to the paper"). It is put to use for the
player in the games repo, who taps where the white is to stop (games #532 and #534), told in §11 too ("yes, add it to the paper").

*`plans/aim-write.md`, `runs/aim-write/` (30 Dec 2026; Tom: "yes, try aiming by the write"): the first page's write put to
finding the aim of a pool shot, each flight telling which side of the pocket the ball went, against the pages' own fan of
aims and the classical chord rule.* By the rule set beforehand it fails alone: it comes to its mark, the middle of the
pocket's mouth, and the mark is not always a pot (cuts 87 in 100 against the fan's 98, combinations 80 against 88, banks level at 35).
The write for up to 5 flights and then the fan about its home is level or ahead in all six kinds tried (banks among other
balls 67 against 50), an arm added after a trial and before the run. Three of the first five predictions missed. Engine work,
and no evidence about the world; nothing in the engine or the games is changed.

*`pool-engine.js`, the share and the nexus shot (30 Dec 2026; Tom, asking "is there a way to integrate more relation space
ideas into the pool engine such as the Nexus", then "yes, add the share and the nexus shot").* Each contact keeps `share`, of
the energy two balls close with, [along the line of centres, across it], a + b = 1 (`shareOf`): a readout, which no push
reads, so the fifteen reference shots are as they were, bit for bit, by events and by the tick. Two equal balls, one of them
still, nothing lost, no spin: their ways are as b to a (tried from b/a = 1/16 to 9, alike to a part in 10⁵), and alike at the nexus; as the
engine has it, with its loss and grip, 0.875 to 1 there. Classical mechanics; the reading is ours. A sixteenth challenge,
`nexus` (`NEXUS`, `evenShot`): the share across between 2/5 and 3/5 and both balls stopped alike to a fifth, off no cushion.
The stops alone would not do, since a white that rolls stops level with the 1 near 0.3 across. About 2° of aim solves it
by the reference shot's tip and pace. The scale test holds for all 16. In games with it.
In `papers/pool-engine.md` §3 since the same day (Tom: "yes, add it to section 3").

*`plans/two-kept.md`, `runs/two-kept/` (30 Dec 2026; Tom: "yes, check his rule in our cycle").* Jayant's width, from the
place kept and the old width apart, against home's last step, in the cycle on made streams: 0.35 of a bit a read cheaper for a
bell's moves at the same loss, a third as fast for a thing that holds still. Predictions first, two small misses. No ruling.

*`plans/step-again.md`, `runs/step-again/` (30 Dec 2026; Tom: "yes, go back to the paper").* How a write can lay its places
without knowing the Cauchy (R1958): by home's last step, each edge standing to the one before as home does to where it was,
K being how many that takes; the same K as R1871's (exact), with the last place short. Ruled: R1967. Searched for the same day: the width is Stroh's (1970), the laying Meggitt's (1962), the two together not found.

*`plans/fhp-plan.md`, `runs/fhp/` (29 Dec 2026; Tom: "Speed up the heaps").* Heaps on a slope in `pool-engine.js` take about
a third of the time (0.14 s in the middle, 1.4 s at worst): the solves on plain numbers (`room`), longer pieces while
nothing changes (`longer`, `RATIO.long`), no meetings at the speed of rounding (`NEAR1`), over-relaxation (`PAST`). Three of
eight predictions killed, two of them on speed. A ball straight down a steep slope no longer ends its shot at once. Time the
engine loaded as a page loads it, never in Node's `vm`.

*`plans/cup-plan.md`, `runs/cup/` (29 Dec 2026; Tom: "yes", to pool golf's cup by events).* A table's spec may give its
plain holes a `cup: { r, drop, lip }` in `pool-engine.js`: a ball over it falls, and drops if still over it after
√(2·drop·r/G), or else meets the far rim (`fallOf`, `lipOut`, `cupTick`), by events and by the tick. `cup.mjs`: six
predictions held.

*`plans/fxb-plan.md`, `runs/fxb/` (29 Dec 2026; Tom: "yes", to fixed balls by events).* A ball marked `fixed` is a post in
`pool-engine.js`, by events and by the tick: its share of every push and rub is nothing (`massOf`, `lightOf`), where the
tick's rub used to set it going. `posts.mjs`: seven predictions held; a stall it showed in heaps on a slope, there since TLT
and not the posts', was mended.

*`plans/tlt-plan.md`, `runs/tlt/` (29 Dec 2026; Tom: "yes, start on the sloping table").* A sloping table by events in
`pool-engine.js`. When a slip ends and a ball stops is known exactly, K|q| + A·q falling at a steady rate; the way between
goes by pieces (`one.mjs`: three of four predictions held, the rule for a piece's length killed and replaced). `table.mjs`:
a level table bit for bit as before, the tick coming to the events as it is made finer, 80 heaps of 80 at rest at the low
cushion, the scale test bit for bit. Put in for heaps on a slope: grips eased, and a rest called after a second without 0.02
R of motion. Big heaps are slow.

*`plans/tbt-plan.md`, `runs/tbt/` (29 Dec 2026; Tom: "yes, look into three balls touching at once").* Contacts at one moment,
taken in turn (the engine), at once (Smith and others 2012) and by springs: in turn a tight rack's outcome hangs on how the
balls are listed; what has to be put in is how the stuff gives, a power with no size. Six of seven predictions held. Found on the
way: 10 of 352 breaks of the page's own rack freeze, two grazing balls asked about for ever, or one ball
leaning on another and lost track of. Put right the same day ("yes, put the freeze fix in both"; `freeze.mjs`): 0 of 5,000. Run 2 (`together.mjs`): contacts at one moment
taken at once in RLE's `relations.mjs` (`c.together`, off by default; `c.press`, `c.sink` the leaning rule): no listing matters
and a mirror is kept to rest; breaks with a ball held between two still do not end. Run 3 (`lasting.mjs`): contacts
that last, a steady push while two balls stay together (`c.last`, the piece's length, off by default): 4,500 breaks of 4,500 come to rest. Both rules are in
`pool-engine.js` since the same day (`engine.mjs` sets the two engines side by side: 1,399 of 1,400 breaks alike).
Run 4 (`cushion.mjs`): a cushion is a contact that can last too; a ball hardly going, pushed at a cushion by its own spin, had gone through it.
Nine of its 540 made shots parted the two engines; why was found the same day ("yes"; `nine.txt`, `now.mjs`), and all 540 agree.

*`plans/rle-search.md` (29 Dec 2026; Tom: "yes, search for earlier relations-only engines").* Whether RLE's engine has been
written before: the idea is old (Lagrange 1772, Heggie 1974, Barbour 2003) and has been computed for three points (Anderson
2008; Rose and Dullin 2013); none found for things that touch. Read it before calling §9 of the pool engine paper new.

*`papers/pool-engine.md` (29 Dec 2026; Tom: "also start a paper that explains the pool engine."; a first draft).* What the
pool engine asks of two things and how: contact at a + b = 1 (when) and the cut (how it is shared, the one relation pair of
the two), the cloth, the strike, the cushion, no angles, one size at the top, events against steps, the engine that keeps
relations only (RLE), how it stands to measured shots (MPD), places in the play and a look at part of a table (its §12, 31 Dec 2026, Tom: "add what you have learned to the pool paper": PRW, VPT and the K with no seams, K = π/atan(√(b·g)/h), of `big-table.html`), what is put in and what is open. Its numbers are the runs';
change it when the engine changes. Linked from `demos.html`, at the top and on the pool pages' cards ("add paper to
wander.").

*`runs/rebuilt/check.py` (28 Dec 2026; Tom: "with cautchy, the relation space continuously rebuilds around the nexus. there
is no rebuilding of relational space with arctan, that space has all ready been built, you just browse a pre built
structure." R1952):* a home moved to 300 places leaves no thing's ratio as it was, keeps how any two stand, and has the same
K edges each time; a list of N items keeps every number by construction, and one item more changes every turn but the first.
C4.53.

*`plans/rle-plan.md`, `runs/rle/` (29 Dec 2026; Tom: "why don't you focus on the pool engine. a physics engine that lives in
relation space is possible.").* A sketch of an engine whose state is relations only: every pair's z = p_ij/p_12 and its rate
up to one scale, the sizes as ratios, contact at a + b = 1, the push along z with no root. It plays the same 80 contacts as
places do on 20 of 20 scenes, has no place, turn, size or pace of the whole, and is no more exact than places told from near
by; how fast the whole turns has to be kept. Run 2 (the same day; "yes, add the cloth and spin"), `relations.mjs`: the pool
engine's own table, cloth, spin, grip and cushions with one number more, the cloth's pull against the going; 71 of 73 shots
alike, the break parting where the pool engine parts from itself, and one a kill, which was a slip in `pool-engine.js`: its
pocket facings' directions are not of length 1 (0.788, 0.616; 0.242, 0.970), put right the same day, there and in the games
copy (`unit2`). Run 3 ("yes, add balls in the air."), a height and a rate of rising for each ball, each landing and meeting
at its moment: the pool engine, which steps the air by the tick, comes to it as its steps shrink (61 of 62 shots in its
order at 4096 steps a frame, 19 at the page's 4), two kills by a poor measure; the massé's reference shot potted only by the
size of the step. Put right the same day ("yes, make the fix in both and find a new massé shot."): `simulateEvents` gives
the air its moments, 302 of 302 shots as the relations play them (`engine-air.mjs`), a new massé, and a ball 3 R past a
cushion's line is off at any height. A check, never evidence about the world.

*`runs/noise-fisheye/check.py` (28 Dec 2026; Tom: "fish eye is the distortion that noise is compared against"; R1945):* the
first K at which the fisheye next to home is under a noise, the noise told as a share or as an amount. K goes as 1.11/√σ, or
as the cube root of home's scale over the noise. It changes the noise hypothesis's number in §4, C4.47.

*`plans/three-beside.md`, `runs/three-beside/check.py` (28 Dec 2026, Tom, asked whether to test whether any of the three
follows from the six: "yes, test whether any of the three follows"):* as the six are worded none of R1936's three follows, a
case for each. Joining without a jump comes out if "no gap" is said of the places of b : c with a left to run, too. A next
place can be changed for a read's places being alike, and a and b being different for a third being possible. Ruled the same
day (R1947), and §2 changed.

*`plans/six-again.md`, `runs/six-again/check.py` (28 Dec 2026, Tom, asked whether to give the reworded six to a new reader:
"yes, give the reworded six to a new reader"):* the count holds. Two things are used and not said: as much of a at b as of b
at a, and that all a and all b are among a read's values. Two put in by R1934 come out: the one row, once no gap is said of
places from any homes together, and that between any two ways there is another. Reworded again; ruled the same day (R1935),
in §2, "What is left at the bottom", C2.54.

*`plans/section-2-cold-2.md` (28 Dec 2026, Tom, asked whether to read all of section 2 of *Reads and Writes* cold and list
what needs repair: "yes"):* 29 repairs are listed, and were made the same day (R1935, R1936). The chief: what is told of
three members from a = b = c is not their slopes as written; and "What is left at the bottom" leaves out that each place has
a next, that joining makes no jump, and that a and b are different, and lists "no gap", which is given a reason below. Those
three are held beside the six (R1936).

*`plans/six-tried.md`, `runs/six-tried/check.py` (28 Dec 2026, Tom, asked whether to have a fresh reader try to break
the six: "yes, have a fresh reader try to break the six"):* six lines can stand, but not in R1932's words. That two
ways no read tells apart are one follows from any way being home, and does not give one number; that step needs one
row whichever place is home, and no gap said of every collection. A finite K needs a *place* kept, and chance answers
do fit some moving thing. No fourth member being needed was attacked and stands. The six are reworded; ruled the same
day (R1934), in §2, "What is left at the bottom", C2.54.

*`plans/nine-things.md`, `runs/nine-things/check.py` (28 Dec 2026, Tom, asked whether to test whether any of the nine
follows from the others: "yes, test whether any of the nine follows from the others"):* three of R1930's nine are not
separate. Nothing needs that there be no fourth member, the relation space spoken of being that of a, b and c; holding
b : c is what *read* means; something kept is inside the next read being of what was kept. For each of the six left
there is a case that has the other five and not it. Ruled the same day (R1932), in §2, "What is left at the bottom",
C2.54.

*`plans/section-1-cold.md` (28 Dec 2026, Tom, asked whether to read section 1 of *Reads and Writes* cold and list what needs
repair: "yes, read section 1 cold"):* 14 repairs are listed, and were made the same day. The chief: the reason given why
there is no circle would rule out the read's own ring, and totals and π are denied to the relation space, whose weight has a
total by completion. No result falls.

*`plans/what-is-left.md`, `runs/what-is-left/check.py` (28 Dec 2026, Tom, asked whether to trace the reasons, look for
circles, and list what is left at the bottom: "yes"):* nine things are held with no reason under them, five for the
read, three for the write and one for size. As the passages are worded five of the read's reasons stand in one circle
(one number, K places on every read, no gap, reads crossing, a third possible), and three steps said another way open
it with nothing more put in: one number is had from the row, the moves and no gap (Hölder), with no reads at many K.
That K is finite goes back to the write. Ruled the same day (R1930), in §2, "Why these things are worth putting in",
C2.54.

*`plans/opening-cold-2.md` (28 Dec 2026, Tom, asked whether to read the Opening of *Reads and Writes* cold and list what
needs repair: "yes"; then "yes, make the repairs to the Opening"):* 15 repairs, all made, and C0.3 with them. The chief: one
structure follows for every pair only with the two things put in for the read, and the derivation begins from those and not
from the vantage. No premise is moved.

*`plans/first-page-cold-2.md`, `runs/first-page-cold-2/check.py` (28 Dec 2026, Tom, asked whether to read the first page of
*Reads and Writes* cold and list what needs repair: "yes, read the first page cold"):* no result falls. 19 repairs are
listed, and were made the same day: six errors, the chief being that a still thing is not told without end by every answer
that leans, six conditions left out and seven points of clarity. The table gained a row for a home that does not go to the
middle.

*`plans/why-the-write.md`, `runs/why-the-write/check.py` (28 Dec 2026, Tom, asked whether to go through what is put in for
the write and list which parts have a reason: "yes, go through the write"):* two parts are held with no reason, that
something is kept at each read and that the next read is a read of what was kept. The rest have one. Home goes to the middle
because that names no number and is the nearest home can be sure of being, and not because it leaves the most bits, which it
does not. Home moves because it is an edge of its own read, so its step is never nothing (exact). It stays between reads
because nothing is kept in between. R1929 (28 Dec 2026), in §5, "Why the parts of the write", C5.89.

*`plans/why-finite-k.md`, `runs/why-finite-k/check.py` (28 Dec 2026, Tom, asked whether to look for a reason why a read has
only a finite number of places: "yes, look for a reason why K is finite"):* there is one. Each place of a read has a next
one, to either side, with nothing between, and on a ring with no gap only a finite number can (exact). What is then held is
that a write keeps a place and not a point, a point being an amount. The bits do not give it: an answer spread over part of
the ring leaves the same bits and has no places. It says that K is finite and never which K. A swap, no premise saved. R1926
(28 Dec 2026), in §2, "Why a read has a finite number of places", C2.53.

*`plans/why-no-gap.md`, `runs/why-no-gap/check.py` (27 Dec 2026, Tom, asked whether to look for a reason why there is no
gap: "yes, look for a reason why there is no gap"):* there is one. The relation space is every way a, b and c can stand; a
gap is a way that every read allows and that is yet left out, and only something besides a, b and c could say which are left
out. With R1915's half, a way to stand is what reads could tell of it, no less and no more. No read can show whether there
is a gap, the Cauchy's shares do not hang on it, and it gives no fourth member. A second reason, from the weight said of
endless rows of slots, rules out every gapped space that a rule can lay out and stops there. Classical in standard words
(Hilbert's completeness, 1900). A reason and no proof, no premise saved. R1921 (27 Dec 2026), in §2, "Why there should be no
gap", C2.51.

*`plans/weight-count.md`, `runs/weight-count/check.py` (27 Dec 2026, Tom, of the second pick in `plans/open-cells.md`:
"yes, work out the weight as a count of places"). The share of a read's K places that lie in a stretch settles, as K
grows, on the Cauchy's share, with no weight in the argument, and the quantization loss is told by counting too. So
R1850's second clause, that places alike weigh alike, could be what the word weight means and not a thing put in; its
first clause is still needed. Ruled the same day (R1924), on the first page and in §2, "The weight is a count".*

*`plans/one-write-most.md`, `runs/one-write-most/check.py` (27 Dec 2026, Tom, of the first pick in
`plans/open-cells.md`: "proceed"). One write for a K that has a most: the first page's, but beside home, once home's
step is down to the narrowest place, it steps by shares. The floor goes, home is never off by more than a narrowest
place after a rest, and from two places on it is the first page's write. Four of five predictions held; between, it is
up to twice as far off for a strict to and fro. In §5, "One write under a most" (C5.87). A wording for the first page
is offered and not made.*

*`plans/open-cells.md` (27 Dec 2026, Tom, asked whether to go through the open cells of the first page's table: "ok").
The 31 rows sorted: 13 with nothing open, 2 of mathematics, 16 of the world or physics. Three are picked: one write
for a K that has a most, the weight as a count of places, and a cell the paper already has a case for. Two quick
trials, no runs; the paper is unchanged.*

*`plans/first-page-cold.md` (27 Dec 2026, Tom, asked whether to have a Claude that had not seen the work read the
shortened first page: "yes, read the first page cold"). The first page of *Reads and Writes* after that day's cuts,
read by that Claude and by me, apart. No result falls. Three points for Tom, each with a wording (which of two places
home goes to, why a and b have no size, whether anchored and different put anything in), seven sentences the cuts
broke and 17 older repairs. All made the same day, the three wordings with them.*

*`plans/reasons-cold.md`, `runs/reasons-cold/check.py` (27 Dec 2026, Tom, asked whether to read section 2's six new passages
cold and list what to fix: "yes, read section 2 cold"):* the passages of R1904, R1906, R1907, R1911, R1915 and R1916, read
by two Claudes apart. No result falls. Two points are for Tom: that the one sentence uses five things beside it and not
three, and that the reasons go round in a ring until it is said where they start, with the six put together, the sentence
first. Eighteen repairs, three of them steps to mend (amplitudes and order, twice; where a kept weight can lie). All made
the same day (Tom: "yes, settle both and make the 18 repairs"; R1918): in §2, "Why these things are worth putting in".

*`plans/one-sentence.md`, `runs/one-sentence/check.py` (27 Dec 2026, Tom, asked whether to work out whether one sentence can
stand for all that is put in for the read: "yes, work out the one sentence"):* for most of it. "How a, b and c stand is how
much there is of each to the others, with nothing added, and any way they can stand can be home." It has two halves, and
neither gives the other: amounts alone have ends no other place can be carried to, and amplitudes have a phase added.
Together they give one number to a pair, places alike at every K, what lies across, which weight, and how reads cross, the
reads by a short argument with half turns in place of Salzmann's theorem. Outside it stay that there is no gap, how many
members there can be, and that a read has a finite K. A swap, shorter to say than the first page and asking for more; no
premise saved. R1916 (27 Dec 2026), in §2, "One sentence for most of it", C2.50; five things beside it since R1918.

*`plans/lean-loss.md`, `runs/lean-loss/check.py` (27 Dec 2026, Tom, asked whether to work out how much a leaning read
misses in all: "yes, work out how much a leaning read misses"):* two parts, the quantization loss and the lean's own,
which multiply in what is kept and, for a fine read, add in what is missed. In the cycle the two together are how far
off home is after a read. R1912's condition by places as wide as the step is that the lean misses less than the
quantization loss. In §5, "A lean and the next places", C5.86. R1914 (27 Dec 2026), on the first page.

*`plans/why-one-number.md`, `runs/why-one-number/check.py` (27 Dec 2026, Tom, asked whether to look for a reason that one
number, without a gap, tells how a and b stand: "yes, look for a reason for the one number"):* how they stand is how much
there is of the one to the other, with nothing added (R1681), and that is told by more, less or level, with no size; so the
ways on one side of home are in a row, and two that no read tells apart are one. The amplitudes of quantum mechanics fail
it, the phase changing how the two stand and not how much there is of either. Without a gap has no reason: the K places fill
some gaps and never all. A reason and no proof, no premise saved. R1915 (27 Dec 2026), in §2, "Why one number should tell
it", C2.49.

*`plans/lean-turned.md`, `runs/lean-turned/check.py` (27 Dec 2026, Tom, asked whether to work out what a leaning
answer does when the line turns: "yes, work out the lean"):* one condition for any lines. Home cannot run away while
what a read leaves along its line is, by the mean square, under a third of the last step's square, for a lean alike to
either side. A sharp answer by places as wide as the step leaves a quarter, so the place next door may be kept in one
read of twelve on lines that may lie anyhow, about two in five by quarter turns, and at any chance by places half as
wide. In §5, "A lean and the next places", C5.85. R1912 (27 Dec 2026), on the first page.

*`plans/turned-line.md`, `runs/turned-line/check.py` (27 Dec 2026, Tom, asked whether to work out what the first
page's write does when the next read is taken along another line: "yes, work it out"):* one count, e² + ⅜ s², falls at
every read whatever the line, so home cannot run away, and the loss is about a tenth of the whole move however the
line is turned. Only a line that never turns leaves home across from the thing, with no record saying so. By quarter
turns a still thing is closed in on both ways. Places may be up to 2/√3 of the step on any lines, where one line
allows up to twice. In §10, "The first page's write on a line that turns", C10.16 and C10.17, and a row of the first
page's table. R1910 (27 Dec 2026): no line is put in, and the first page says so.

*`plans/crossing-homes.md`, `runs/crossing-homes/check.py` (27 Dec 2026, Tom, asked whether to work out whether reads
crossing without a jump holds from any two homes: "yes, work out whether it holds from any two homes"):* it does. A place is
told by b : c and c : a, two numbers, and two numbers leave near reads no room to pass each other by; so near reads cross
near by whatever the homes, and reads that close all cross (argued, on Brouwer's theorem). It takes a, b and c to be all the
members: with a fourth it fails, so it is R1844 the other way round, one statement said two ways, and no premise is saved.
The reason is that how a, b and c stand is all there is to a place. Why there is no fourth is in no read. R1911 (27 Dec
2026), in §2, "Why reads should cross without a jump", C2.48.

*How far a home is from the nexus (27 Dec 2026, Tom, asked whether to add essay 72's two facts to section 2 and correct
its line on the cost: "yes").* `papers/reads-and-writes.md` §2, a new passage of that name, claim C2.47, and "A read
whose home is the nexus" put right, C2.43: with the names not given, the same half of the answers is left from a as from
the nexus at an even K, so a home there costs nothing more. Section 11 of `runs/nexus-facts/check.py`. No ruling.

*Essay 72, The coat hanger, seen from behind (27 Dec 2026, Tom, asked whether to write an essay on what the nexus as a
home and its page taught: "yes, write the essay on the nexus as home").* `papers/essays/72-the-coat-hanger-from-behind.md`,
on `essays.html` and in the essays' README. New for it, section 11 of `runs/nexus-facts/check.py`: with the names not
given, half the answers are left from either home at an even K and the same half, so a home at the nexus costs nothing
more than one at a, and only puts the names in one bit; and two reads kept, the two changed over between them, leave
twice the way from home to the nexus, whatever the two are, with no size known (Gauss's double weighing). Both went into
the paper the same day (above). No ruling.

*Essay 74, The bicycles in the shed (29 Dec 2026, Tom, offered an essay that sets the demos of §15a side by side: "Write
the demos essay").* `papers/essays/74-the-bicycles-in-the-shed.md`, on `essays.html` and in the essays' README. A table
of seven pages against the parts of the write's rule. Made for it, `runs/side-by-side/check.py`: with J places to each
side of home and the next places f times as wide as its step, the longest step makes places (J − ½)f times as wide as
the last, so a thing that moves is lost where that is under one: at one place to a side, and at two by sand's 0.625. The
paper had this for the half (§5, "What the half costs"). No ruling; since the same day it is §5's "How many places to a
side", C5.94 (Tom: "Add it to section 5").

*Essay 73, The total at the foot (29 Dec 2026, Tom, asked whether to add three findings to the paper and write an essay
on which slips show: "yes, add the three findings and write the essay").* `papers/essays/73-the-total-at-the-foot.md`,
on `essays.html` and in the essays' README. A slip shows from inside only where a record holds more than it needs: one
spare tells that something slipped, a second which, and a slip that takes everything alike goes through however much is
spare. Made for it, `runs/spare/check.py`: round a shape, the gap together with how the first side lies when it comes
round again tells which corner was misread and by how much, if only one was. The findings, in §15a (C5.54, C5.29), are
`runs/two-parts/drawn.py` and `runs/ridge/miss.py`. No ruling.

*`plans/why-one-read.md`, `runs/why-one-read/check.py` (27 Dec 2026, Tom, asked whether to look for a reason why any two
places should have a read between them: "yes, look for a reason for the read between them"):* because how b and c stand does
not hang on how much of a there is. Hold b : c and let a run, and that is a read out of a; every other place has one b : c,
so a has one read with it and no more (exact). Nothing marks a as the only home, so any two places have one, and where no
place is preferred it is enough to ask the clause of one home. For reads out of a, b and c it gives that they cross without
a jump too. A reason and no proof, and no premise is saved. R1907 (27 Dec 2026), in §2, "Why any two places should have a
read between them", C2.46.

*`plans/why-a-third.md`, `runs/why-a-third/check.py` (27 Dec 2026, Tom, asked whether to look for a reason why a third
should be possible: "yes, look for a reason for the third"):* why the other thing put in for the read should hold. Because a
and b have no size: their ratio is then told by reads crossing and not by dividing amounts, and a pair alone has nothing to
cross. Every pair with its places alike has one and the same ring, only the names of its places being free; a third can
always join the places, and crossing names them alike whichever third it is (300 rings in fractions), so a pair is the same
with or without one (R1742, open in the Closing until then). A reason and no proof: counted steps name a pair's places too,
as two lots of one stuff. No premise is saved. R1906 (27 Dec 2026), in §2, "Why a third should be possible", C2.45.

*`plans/why-k-places.md`, `runs/why-k-places/check.py` (27 Dec 2026, Tom: "go back to the read"):* why every read should
have its K places, which the Closing of *Reads and Writes* listed as open. Because no place is preferred: where a third is
possible and reads close, the first page's K places with their two clauses, and moves that keep a weight taking any place to
any other, are one premise said two ways (argued). By the second every K comes out, and what lies across too, as the one
other place on a read that home marks (exact). The stage gives every K and picks none. A swap, and no premise is saved.
R1904 (27 Dec 2026), in §2, "Why every read has its K places", C2.44.

*`plans/clause-forced.md`, `runs/clause-forced/check.py` (27 Dec 2026, Tom, asked whether to work out whether the read
itself forces the write's third clause: "yes"):* it does not. All that is put in for the read is said of one read, and K
held keeps every line of it and breaks the clause. But the clause is the same as this: the next read has at least two places
within home's last step, and two is the fewest any read has (exact). So the line at one step has a reason. Up to it a read
of a still thing brings a whole bit or more on the mean, over it log₂(2/f), and at twice nothing. What is put in is that the
next read is a read of what was kept; no premise is saved. R1900 (27 Dec 2026), on the first page and in §5, C5.84. Then
`runs/clause-forced/two.py` (Tom: "yes, add it to the note"): the write's second and third clauses are one for a thing that
holds still, the least read of the kept place having its home at the middle and twice the K, and not for one that moves,
where held to the kept place K would never come down. The write keeps its three clauses; no ruling, the paper unchanged.

*A read whose home is the nexus (27 Dec 2026, Tom: "proceed").* `plans/nexus-facts.md`, the section of that name, and
section 10 of `runs/nexus-facts/check.py`: the second item that note had left open. The nexus and what lies across from
it are the one read that prefers neither name, and what it costs is the name, which is then wholly which way round the
read runs. The side of home and the K = 2 place change what they say; level is an answer there; at an even K the places
are the same as from a member, at an odd K half a place off; two like things joined have their two kept shapes there. In
the paper since the same day (Tom: "yes"), §2 "A read whose home is the nexus", claim C2.43; no ruling.

*The kinds of place in §2 (27 Dec 2026, Tom, asked whether to add the count of kinds to section 2: "yes").*
`papers/reads-and-writes.md` §2, a paragraph after "K is a read's, and not three members' at once", claim C2.42: a read
to each pair, kept together, leaves (K² + 1)/2 kinds of place at an odd K and as many at the even K after it. Section 9
of `runs/k-for-three/check.py` gives where three edges meet for every K, by Conway and Jones (1976). The nearest
published counts are OEIS A277402 and A092098, of a flat triangle's places and not their kinds (`plans/k-for-three.md`).
No ruling.

*Essay 71, The beach ball and the football (27 Dec 2026, Tom, asked whether to write an essay on what K for three and its
page taught: "yes").* `papers/essays/71-the-beach-ball-and-the-football.md`, on `essays.html` and in the essays' README. A
cake can be cut for any number, a beach ball made of any number of strips, and a football not sewn from a hundred alike
patches: a pair, three members by which way they lean, and three at once. New for it, section 8 of
`runs/k-for-three/check.py`: a read to each pair leaves (K² + 1)/2 kinds of place for an odd K and as many for the even K
after it, never over 24 of a kind, with slivers where three edges all but meet. No ruling, and nothing in the paper changed.

*`next-door.html`, the place next door (27 Dec 2026, Tom, asked whether to build a page of a leaning answer, after
"help me understand": "yes, build the demo page").* `plans/claim-demos.md`, section 29; §5's "A lean and the next
places", C5.85, C5.86 (R1912, R1914). `read` is one read of the write with next door kept by the chance `p`, or a blur
one move wide; `lineOf` the next line, `against` being the worst there is; `growth` a place's growth a read, by the
mean of the squares and in the middling run. Running away is of the mean, and the middling run closes in well past it.
`?p=` 0 to 1 or `blur`, `?wide=1` or `0.5`, `?line=one`, `quarter` or `against`, `?thing=still`, `?go=0`.
`window.__door`. No text on it.

*`city-blocks.html`, city blocks (28 Dec 2026, Tom, after the lamp page: "build the next demo").*
`plans/claim-demos.md`, section 44; §3's "Where a stream comes in parts" (C3.17, R1843). A town in square blocks seen
from above and a walk of n whole blocks, east in blue and north in red, with the read's K places as lines from the first
corner: green where some walk of that length can end, broken where none can, gold as much east as north. Beside it every
number of blocks, a row each, and under both the walk as a bar cut into its blocks over the K places. Drag the end or
the cut, press a square, the arrow keys; every walk of that length in turn. A town, or an open field, where any place
can be ended in. `?K=` 4, 8, 16, 32; `?n=` 1 to 24, to 48 at K = 32; `?on=` town, field; `?north=` the share that goes
north; `?go=0`. `window.__blocks` (`state`, `place`, `edge`, `met`, `share`, `most`, `draw`, `play`). Its check is
`runs/city-blocks/blocks.py`. No text on it.

*`lamp-post.html`, a lamp and a long road (28 Dec 2026, Tom, after the arrow page: "build the next demo").*
`plans/claim-demos.md`, section 43; §3's "Calibrated against the map" and "Where the slots fall", and §9's "Extents by
degrees" (C3.32, C3.28, C9.3; R1629, R1659). A lamp on a post beside a road, tipped from straight down to level by K
even clicks, and the patch of road each click lights; the one that lights the parcel in green, with the post laid down
under it to set it against, and gold one post out. Under it how many doublings of the clicks place a thing to within one
post, for every way out, with a line at the clicks the lamp has; and the same parcel under every height of post, its
patch shortest with the post as tall as the parcel is far. Drag the parcel, or the lamp up and down; press either lower
figure; the arrow keys. Even clicks, or even patches of road, which need an end to the road, at 6 of the 10 drawn. `?K=`
4 to 128; `?by=` clicks, patches; `?post=` 0.4 to 3; `?d=` 0 to 10; `?go=0`. `window.__lamp` (`state`, `patch`, `need`,
`draw`, `play`, `END`, `FAR`, `view`). Its check is `runs/lamp-post/lamp.py`. No text on it.

*`arrow-round.html`, an arrow carried round (28 Dec 2026, Tom, asked whether to build a walk round a triangle on a
globe: "yes").* `plans/claim-demos.md`, section 42; §10's "Gauss–Bonnet, from no standpoint and from one" and "The
relation creates the curve" (C10.12, C10.13; R1690, R1692). An arrow carried along three straight ways on a globe and
home, never turned on the way, with the turn it comes home with in green; beside it the same three lengths walked on a
flat field. Under them the walk with its corners half as far from its middle, again and again, and 260 walks at once,
the area across and the turn up. Drag a corner; drag beside them, or the arrow keys, to look from another side. No side
goes past about 155 degrees and no walk goes round more than a quarter of the globe. The arrow: never turned, set by a compass, one
slip of 19 degrees. `?walk=` eighth, land, small; `?how=` kept, compass, slip; `?go=0`. `window.__arrow` (`state`,
`carry`, `turnOf`, `area`, `shrink`, `draw`, `play`, `MANY`, `P`). Its check is `runs/arrow-round/arrow.py`. No text on
it.

*`round-a-shape.html`, round a shape (28 Dec 2026, Tom, after the push page: "build the next demo").*
`plans/claim-demos.md`, section 41; §9's "A chain of pivots" (C9.4; R1387, R1390, R1703, R1890). An outline of 4 to 16
corners walked round from its dark corner; beside it the same made again from what was kept, its first side laid by hand
from a dark mark to an open one, the view drawn back until the whole walk is in it. Under them all that is kept, each
corner's next side against the last, and how wide a gap each corner leaves if it alone is misread by 12 degrees. Drag a
corner, press on a side for a new one, let one go on its neighbour to take it away. Kept at the corners: turn and
length, all but two, all but three, turns alone, one misread. `?shape=` house, star, boat; `?keep=` all, two, three,
turns, slip; `?corner=` the one misread; `?go=0`. `window.__shape` (`state`, `kept`, `walk`, `bad`, `draw`, `play`, `P`,
`H`, `cam`). Its check is `runs/round-a-shape/walk.py`. No text on it.

*`push-by-push.html`, push after push (28 Dec 2026, Tom, shown the tree page: "build the next demo").*
`plans/claim-demos.md`, section 40; §5's "The cycle as a system" (C5.81; Lévy, Kawada and Itô: classical). A round table
with a mark, pushed n times, every push of one kind, drawn by hand as 24 bars from half a round back to half a round on.
Inside the rim, how many of 4,000 tables have their mark in each of 24 slots, home in the middle of one; a line from the
rim's top through the mark meets a wall at tan of half the turn, where the same marks lie against the Cauchy. How far
off even against the pushes: the exact line on 240 places a round, the tables as dots, forty other kinds thin, and the
band as near even as 4,000 come by chance. A table with four catches (each push goes to the nearest quarter), and a car
on a straight track, with a bell and how far off it. `?kind=` way, two, both; `?on=` round, catches, track; `?n=` 0 to
64; `?pushes=` 24 heights of 0 to 8; `?seed=`; `?go=0`. `window.__push` (`state`, `falls`, `bells`, `off`, `count`,
`play`, `draw`, `X`). Its check is `runs/push-by-push/push.py`. No text on it.

*`tree-sights.html`, how far off a tree is (28 Dec 2026, Tom, asked whether to build the page about how far off a tree
is, sighted from two places: "yes").* `plans/claim-demos.md`, section 39; §9's "Parallax: the pivot moved" (C9.2) and
"The room, without a ruler". `parallax.html` has the same law with stars and standpoints; this one is a path, a tree and
a walk, and can be broken. From straight above: a tree, two places on a path, the two lines sighted with their slip (a
bell of 2 degrees each), the paces walked, and a dot where the lines of each of 200 tries cross. Under it all that is
kept, the two ways it lay and the paces, and the distance they make in the same paces, the miss green; every place for
the tree in bands of the miss, with the half ring where the lines cross square; and the miss as a share of the distance
against how far apart the places are, both by doublings. The second look from along the path, from the same spot, or
with the paces not counted. `?apart=` close, best, far; `?second=` along, same, uncounted; `?x=`, `?d=` the tree,
`?from=`, `?to=` the two places, in paces along a path of 48; `?slip=` degrees; `?seed=`; `?go=0`. `window.__sights`
(`state`, `run`, `law`, `middling`, `draw`, `play`, `set`, `R`, `been`). Its check is `runs/two-sights/tree.py`. No text
on it.

*`breaks-in-half.html`, breaks in half (28 Dec 2026, Tom, after There and back: "build the next demo").*
`plans/claim-demos.md`, section 49; §15a's "A layer that breaks" (C5.40). A stiff layer in something softer, drawn out
harder and harder: over it how hard each piece is pulled along its length, against the strength it parts at; under it a
line for each break, the piece one grain is in, its middle, and the step from the last middle, green where a piece
parted within a twentieth of its middle and violet where not. Below, every break by how long its piece was and where in
it it fell, and for the grain's own breaks the step home took beside how wide the next two places are. The layer short
or long (its pull level past a sixteenth of it), alike or with flaws, the grain or a nick put by a press. `?size=`
short, long; `?stuff=` even, flaws; `?grain=`, `?nick=` 0 to 1; `?drag=` 1 to 100; `?seed=`; `?go=0`. `window.__layer`
(`state`, `reckon`, `mine`, `draw`, `play`, `breaks`, `N`). Its check is `runs/breaks-in-half/layer.py`. No text on it.

*`running-guess.html`, a running guess (27 Dec 2026, Tom, asked whether to build a page about keeping one running guess
in place of the whole list: "yes, build the guess page").* `plans/claim-demos.md`, section 38; §15a's "A body that
grows" (C5.83, R1899). A stick along a rule; each look at its end is jolted by a bell of one unit and tells only whether
it is longer or shorter than the guess. The guess (dark mark) goes on by a step, the first push 1.25 of a jolt, a step
of s followed by s/(1 + s), by half, or by the same. The whole list of the answers is weighed beside it (open mark): the
likeliest length, with a bell eight jolts wide about the first guess, by Newton's steps. Under the rule a glass that
goes in as the root of the looks; then all that is kept each way, two numbers or up to a thousand arrows; then how far
off against the looks, each line ten times the last both ways, the mean lines from the check's `--json` and this run's
dots. What moves: nothing, the stick (0.01 of a jolt longer at each look), or the guess (jolted by 0.3 at each look,
unseen). `?step=` less, half, same; `?moves=` none, stick, guess; `?looks=` 1 to 1000; `?stick=`, `?first=` 1 to 20;
`?seed=`; `?go=0`. `window.__guess` (`state`, `laws`, `run`, `weighed`, `draw`, `play`, `R`). Its check is
`runs/growing-body/guess.py`. No text on it.

*`train-stops.html`, a train and its stops (27 Dec 2026, Tom, asked whether to build a page about a train that only
needs a clock when it stops: "yes, build the train page").* `plans/claim-demos.md`, section 37; §5's "What a beat is
for" (C5.60). A train on a line of nine stations, home a mark on the line and a flag one place either side of it; a read
comes when the train is at a flag, or at a strike of the clock. Under the line the same through a glass as strong as the
flags allow. Then the run, when across and where up, beside the same way gone evenly with its stops left out; under each
what is kept of it, a step across an entry, arrows at the flags and dots at the strikes, green where the other list has
no such entry (the longest run of like entries, kept in order). Last, how wide the places are over a stop of any length,
for a clock that strikes every beat, every second, fourth and eighth, unevenly, and never. The write with a clock is
R1866's, as `runs/one-write/check.py` has it; with none the places stay a station wide ("When the thing has gone a
place"). Drag the train and it is yours: time goes on from the first touch, 24 beats of half a second. `?clock=` 1, 2,
4, 8, uneven, wheels, none; `?train=` on, while, good; `?rest=` beats; `?go=0`. `window.__stops` (`state`, `way`, `cut`,
`evenly`, `reads`, `parts`, `longest`, `work`, `draw`, `play`, `now`). Its check is `runs/one-write/train.py`. No text
on it.

*`find-star.html`, a star by either-or questions (27 Dec 2026, Tom, asked whether to build a page about finding a star
by two questions in turn: "yes, build the star page").* `plans/claim-demos.md`, section 36; §10's "One K, and a ring of
reads" (C10.5) and "What sets the place across". A quarter of the sky laid flat with its areas kept, north (a, home) at
the left, east (c) at the right, overhead (b) at the top, and a star to drag. Each question is a read at K = 2 from home
toward c (along) or b (up), and the kept half is laid over the whole again, the handover. What is left is drawn as the
whole quarter sky brought back through the answers, the next question's line dashed in the colour of the place across.
Beside it a glass as strong as what is left lets it be, with a disc as wide as the Moon. The answers in two rows, up
over along; with the order lost, in one, and then every order's place on the sky, all of them up to nine questions and
512 past that. Under them how wide what is left is after 0 to 40 questions, each division a tenth of the last, for six
ways of asking, by the mean of the logarithm over 1,500 stars, from the check's `--json`, and this star's as dots.
`?way=` along, up, turn, coin, 4, 8 or 16 (up asked once in so many), `?ask=` 0 to 40, `?star=` three amounts, `?coin=`
a seed, `?order=lost`, `?go=0`. `window.__star` (`state`, `laws`, `ways`, `now`, `record`, `order`, `undo`, `flat`,
`lift`, `wide`, `edge`, `work`, `draw`, `view`). Its check is `runs/sharing-k/star.py`. No text on it.

*`sparks.html`, sparks over a floor (28 Dec 2026, Tom, after City blocks: "build the next demo").*
`plans/claim-demos.md`, section 45; §10's "How this stands to §2" (C10.4, R1772) and §2's "More facings" (C2.14). A
floor seen from above with the marks of sparks thrown from one height over its middle: in green the band that holds half
of them by how far along a line they are, in violet the round that holds half by how far out, gold one height along the
line. Beside it how many marks are within each distance, both ways of telling it; under them the line laid sixty ways
round and its middle each time. Both middles are counted from the marks. Drag the floor or the lowest figure to turn the
line, or the arrow keys. Thrown alike every way, or turned and tipped evenly, which is the reads averaged. `?N=` 50,
500, 5000; `?by=` alike, round; `?turn=` 0 to 179; `?go=0`. `window.__sparks` (`state`, `draw`, `play`, `now`). Its
check is `runs/sparks/sparks.py`. No text on it.

*`globe-dots.html`, a globe and its dots (27 Dec 2026, Tom, asked whether to build a page of dots scattered on a globe,
where two even turns crowd them at the poles and an even height does not: "yes").* `plans/claim-demos.md`, section 35;
§10's "Two thumbs crossed" and "Three members" (C10.3, C10.1). Dots by one of four ways: two even turns; a turn and an
even height; three amounts by a bell, and only how they stand kept; three amounts each even between two ends. A globe to
turn, each dot blue, green or red by which of a, c and b is the most, with b along the axis; beside it the sheet the two
numbers are put on, with a patch to drag, an eighth by an eighth, and the area it has on the globe filled in a dashed
square, which is the even share; for the two ways by amounts the sheet is the cloud of the amounts themselves. Under
them all four globes laid flat with their areas kept, shaded by how thick the dots lie, with the dots counted in eight
slices alike in area and a bar of how often a, c and b are the most. `?way=` turns, height, bell or box, `?dots=` 1 to
5000, `?seed=`, `?patch=` two numbers from 0 to 1, `?go=0`. `window.__globe` (`state`, `ways`, `dots`, `counts`,
`dense`, `slices`, `share`, `seen`, `on`, `make`, `draw`). Its check is `runs/swp/globe.py`. `sphere-cube.html?step=7`
has the same thing over the wedge. No text on it.

*`two-trains.html`, two trains (27 Dec 2026, Tom, asked whether to build a page of two trains side by side, where
nothing seen through the window says which of them moved and the platform does: "yes, build the two trains page").*
`plans/claim-demos.md`, section 34; §5's "Two writes, two questions" (C5.62, C5.65, R1868, R1869). Two rides side by
side, each from above and as the window has it, worked from one point behind the window so that the platform, which is
farther, goes less in it; in the second each train goes as the other went in the first, the other way, and a platform on
wheels goes by the two moves together. Under them what is kept of the two, one laid on the other, green where they part.
Then a train jolted before each look, one side of two kept, the record weighed whole on a grid that goes along with it,
and how far off it is for no platform, a still one and five that roll. The lines of that last figure are worked by a
bell put in for what the record says after each look, which the check has within an eighth of the record weighed whole.
`?platform=` hidden, seen or wheels, `?ride=` yours, other or both, `?looks=` 1 to 1000, `?roll=` 0.01 to 1, `?x=` where
the other train stands, `?seed=`, `?go=0`. `window.__trains` (`state`, `place`, `trace`, `law`, `run`, `make`, `rides`,
`curves`). Its check is `runs/two-writes/trains.py`. No text on it.

*`two-heaters.html`, two heaters, left alone (27 Dec 2026, Tom, asked whether to build a page on how a thing seems able
to rest anywhere within a range, and goes to one place if it is watched for longer: "yes, build the point and band
page").* `plans/claim-demos.md`, section 33; §4's "Point and band are one thing" (C4.21, C4.24, R1812). Two rooms alike,
each with its heater, its thermometer and the last hour's looks as dots; the count of bars lit as the wait goes on, from
an hour to a century by its logarithm, over how long each count lasts on the mean; and two maps of every wait and every
number of looks, under light draughts and strong, with how much of the band is left. A run is made at once for a
century, 330 or so times shown, from the hour's chances raised to the hours between them, so any wait can be gone back
to. A marble in a tray of dips was thought of first and dropped: between two dips it would come to rest, where a count
has to go back and forth. `?wait=` day, month, year or century, `?looks=` 1 to 157, `?bars=` small, large or none,
`?draughts=` light or strong, `?one=` and `?two=` the bars begun with, `?seed=`, `?go=0`. `window.__heaters` (`state`,
`law`, `left`, `run`, `before`, `hour`, `times`, `start`, `index`). Its check is `runs/pob/heater.py`. No text on it.

*`coin-photo.html`, a coin in a photo (27 Dec 2026, Tom, asked whether to build a photo with a coin in it, where one
measured thing gives every size: "yes, build the coin photo").* `plans/claim-demos.md`, section 32; §9's "The zero: a
unit carried in" (C9.6) and §6's "B = A and B*" (R1613, R1766, R1768). A photo of a table from straight above; the same
from the side, with the camera and the coin to drag; the things at their true size with the size the photo gives them
over each, in green; what a length, an area and a volume are off by; every factor at once. The coin's height is a share
u of the way up to the camera, 0 to 0.6, and the camera's height D is 1.28 to 2.5. The things are all flat: a die was
tried, and its top is nearer the camera than the table is, so it would come out large. *Your own* takes a photo off the
visitor's device and draws it at the size of life beside a coin held to the screen, by the ring round each; it is read
in the page and nothing is sent. `?coin=` table, held or none, `?up=` the share, `?camera=` near or far, `?size=` the
size declared with no coin, `?go=0`. `window.__coin` (`state`, `mine`, `told`, `drawn`, `things`, `height`, `size`,
`show`). Its check is `runs/coin/check.py`. No text on it.

*`spinner.html`, a spinner and a long wall (27 Dec 2026, Tom, asked whether to build a spinner and a long wall, where
the middle mark settles and the average never does: "yes, build the spinner").* `plans/claim-demos.md`, section 31; §2's
"There is no mean" (C2.6) and §6's "The median is the read's, the mean the dual vantage's" (C6.4, R1605). A spinner one
thumb from a straight wall, flicked or spun, leaves a mark where the line it stops along meets the wall. The middle of
the marks and their average stand under the wall, and beside each other by doublings of the spins, over other people's.
The last figure has twelve walls, from one thumb each way to no end. A place is held as s = tan of the direction, in
thumbs; the marks are kept in order, so the middle is exact. `?wall=` 0 (no end) or 1, 2, 4 to 1024, `?take=out`, `?n=`
marks to begin with `?go=0`, `?seed=`. `window.__spinner` (`state`, `add`, `some`, `middle`, `average`, `crowd`,
`walls`, `wall`, `show`). Its check is `runs/no-mean/check.py`. No text on it.

*`book-turns.html`, a book turned twice (27 Dec 2026, Tom, asked whether to build a book turned two ways, one after the
other, in either order: "yes, build the book turns").* `plans/claim-demos.md`, section 30; §10's "Turns of space by
their half-slopes", C10.10 (R1486). Two books given the same two turns, one in each order, with a wedge for the one turn
between them; one book taken round the loop of both turns and both taken back; the two turns halved again and again;
every two lines and every two turns. Turns are in sixteenths of a whole one, −8 to 8, about `upright`, `across` or
`toward`, held as unit quaternions. `?first=&second=` a line, `?by=&then=` the turns, `?at=0` to `2` how far through,
`?go=0`. `window.__book` (`state`, `turn`, `then`, `ends`, `gap`, `loop`, `facing`, `set`). Its exact check is
`runs/rgc/two-orders.py`. No text on it.

*`two-dials.html`, two dials (27 Dec 2026, Tom, asked whether to build two dials that show the cycle multiplying where
packaging only adds: "yes").* `plans/claim-demos.md`, section 28; §15b's "Packaging adds and the cycle multiplies",
C6a.3 (R1795). A big wheel with K₁K₂ places and a hand, and a chain to small wheels with dials of K₁ and K₂. `how` is
`free`, in no order, or `order`, one inside the other; `folds` is how often each dial goes round to the big wheel's
once, `read` a dial's place off its own hand, `kept` the same counted off, and `fits` the places of the big ring that
leave the dials as they are. Under it the ring laid straight, a table of the first's places by the second's, a package
of the same two counts with one row alone opened, and every two counts from 2 to 9. `?k1=&k2=` 2 to 9, `?read=inside`,
`?kept=one` or `two`, `?at=` a place, `?go=0`. `window.__dials`. No text on it.

*`round-three.html`, round three scales (27 Dec 2026, Tom: "the demos are really useful.   let's create more for the
complicated claims of the paper.").* `plans/claim-demos.md`, section 25; §2's "Closing agrees", C2.3. One of three pages
made together for claims that had none. Three scales are the sides of a triangle, each with a pivot `x` of the way along
from the first pile and a thumb x/(1 − x). `round()` is their product, what a comes back as, and `gap()` the three
places where two of the lines from the corners cross, one place where the product is 1 (Ceva's theorem). `mode` is
`own`, `told` (two tell the third) or `one`. `?mode=`, `?set=true`, `unit` (2, 3, 1/6) or `off` (1.2 each), `?go=0`.
`window.__round` has `state`, `set`, `thumbs`, `round`, `closes`, `gap`, `piles`, `mode`, `preset`, `halt`, `show` and
`place`. No text on it.

*`which-way-round.html`, which way round (27 Dec 2026, the same request).* `plans/claim-demos.md`, section 26; §5's
passages on a read's orientation, C5.10 to C5.12. A letter on a glass door and two that look at it, each from one face.
`ring(L, n, w, h)` is how much of a drawing falls in each of n places right round, seen with the sense w and home h
places on; `best` turns one record to where it fits another, `other` runs it the other way round, and `told()` is 1 for
one face, −1 for opposite faces and 0 for nothing told. The letters are the page's own, in `LET`, so that those that are
their own mirror are so exactly. `?on=` a letter, `?n=` 4, 8, 12 or 24, `?two=1` for both on one face, `?go=0`.
`window.__way`. No text on it.

*`round-a-pole.html`, round a pole (28 Dec 2026, Tom, after the sparks page: "build the next demo").*
`plans/claim-demos.md`, section 46; §11's "Euler's formula as a count of reads" (C11.9). A pole seen from above and a
walk round it in n straight steps, each square to the line to the pole; the ring is as far off as the walk set out,
green how far short it ends and violet how much farther off. Beside it both misfits at every number of steps, a line
down a halving; under them the walk told from the pole, a mark where each step ends, with how far off it is above. Each
step a share of how far off you are, the same on a rope, or all one length. Press or drag the counts, drag along the
strip, the arrow keys. `?n=` 4 to 768; `?by=` share, rope, same; `?way=` once, half; `?go=0`. `window.__pole` (`state`,
`walk`, `whole`, `draw`, `play`). Its check is `runs/round-a-pole/pole.py`. No text on it.

*`runs/constants/`, physics' constants sorted (28 Dec 2026, Tom: "sort the constants"; CST).* `sort.py` writes each of
the 355 entries of `codata2022.txt`, NIST's own file, by a formula with h that has to give the published number, and
carries its units, what it is made of and its π's along; `sort.txt` lists them all. `plans/constants-plan.md` has the
rule and the predictions, written first, and the results; physics paper §12.2.

*`horizon-home.html`, home out to the horizon (28 Dec 2026, Tom: "you can demonstrate this in a demo, just describe the
math that makes it work.", of home's read taken out to the horizon meeting home's, and the construction closing).*
`plans/claim-demos.md`, section 53; `plans/horizon-home.md`, whose check is `runs/horizon-home/check.py`. Two figures.
The straight line of ratios, home's 2K edges above it in blue and a second read's below in violet, the same places with
its home at t, every edge composed with t; and the same places joined, a pair drawn at its double (a² − b², 2ab), with
where the second home has been at each step. Composed by the first edge, the second home lands on a place of home's at
every step; after K it is at the horizon and its horizon on home, in green; after 2K it is home again. Added instead,
equal steps on the line, it never reaches the horizon. No angle or arctangent in the code; e_1 = tan(π/2K) is put in and
the rest composed from it. `?K=` 2, 3, 4, 6, 8, 16; `?by=add`; `?n=` 0 to 2K steps; `?go=0`. `window.__horizon`
(`state`, `edges`, `home2`, `mul`, `ratio`, `draw`, `goTo`). Never say anything in the relation space moves, nor that
this is the join. No text on it. (Added the same day, Tom: "yes, add the figure".) A third figure has the same step
under three bends, (s + e)/(1 − kse): the relation's own, k = +1, reaches the horizon after K and is home again after
2K; flat, k = 0, goes out without end; bent the other way, k = −1, closes in on its edge at ±1, the bars, and never gets
there (`plans/mutual-curve.md`, R1937). (Added the same day, Tom: "yes, add the crossing".) Three small figures of three
members' places, x = b/a, y = c/a, home in the middle, one a bend: a level read, and a read through a place above it
tipped by the pair the steps have composed. Under +1 they always cross, level ones at the horizon, at both ends; flat,
level ones never cross; bent the other way, inside the ring, they miss over a band of tips. A crossing past the window
is a green arrow at its side. That +1 and flat differ only for level reads is the arithmetic, not the drawing.

*`bakers-fold.html`, the baker's fold (28 Dec 2026, Tom: "do one for bakers fold").* `plans/claim-demos.md`, section 52;
§5's "A second ratio, to hold the crossing" (C5.73) and "The handover". Three slabs of dough from the side: as it was,
its near half pale and its far half darker, with raisins to put in, drag and take out; as it is now, stretched and laid
on itself up to 6 times; and taken back by where each raisin is along it and its layer, green where that leaves one
place along and violet lines at every place it could have come from. Under them the ringed raisin's halves written down,
and every count of folds against every count of layers told apart, to press. `?n=` 0 to 6 folds; `?K=` 1, 2, 4, 8, 16,
32 layers told apart, 0 for all; `?way=cut`; `?at=.2-.5_.7-.3` raisins, along and up; `?go=0`. `window.__fold` (`state`,
`after`, `before`, `told`, `fold`, `draw`, `halves`). Its check is `runs/bakers-fold/fold.py`. `handover.html` is the
same stretch with one place kept. No text on it.

*`in-step.html`, in step (28 Dec 2026, Tom, after Wedges round a post: "build the next demo").* `plans/claim-demos.md`,
section 51; §15a's "What a record is told from" (C5.79, R1869). Beads tied each to its next ones by like springs and
shaken without end, in a row of 32, a sheet 64 by 64 and a block 64 by 20 by 20, one line of 32 shown of each, how far
each has been moved up or down; the first and a second picked, and how far the two are out of step, green in a block
whose sides are tied and violet elsewhere. Under them the mean square of it against how far apart, 1 to 1,024, each line
across twice as far: the curves for things with no ends, worked out, the dots measured on the beads. The ties to the
sides as strong, a tenth or cut; the shaking held; every bead moved alike. Press or drag a line, or the arrow keys.
`?ties=` strong, weak, cut; `?d=` 1 to 31; `?moved=1`; `?go=0`. `window.__step` (`state`, `X`, `apart`, `step`, `draw`,
`pick`, `got`, `seen`, `DS`). Its check is `runs/in-step/step.py`. No text on it but the buttons'.

*`wedges-round.html`, wedges round a post (28 Dec 2026, Tom, after Breaks in half: "build the next demo").*
`plans/claim-demos.md`, section 50; §6a's "Why there are four exact points" and §15b's "Which thumbs give exact points"
(C6a.12, C6a.13). Ruled paper, 12 squares either way, a wedge cut on it from the lower left to a corner, every corner
marked and the large green ones those whose wedge closes; beside it copies laid round a post, each round outside the
last, green where they close and violet the gap or lap where not; under them, after each number of wedges to 240, how
far the last edge is from the first, violet where nearer than ever before and green on the ground where there. The
paper's squares square, twice, √2 or √3 as tall, which is the thumb. Whether a wedge closes is told in whole numbers;
how near, by the angle. Press or drag the paper or the bars, or the arrow keys. `?paper=` 1, 4, 2, 3, the thumb squared;
`?along=`, `?up=` 1 to 12; `?n=` 1 to 240; `?go=0`. `window.__wedge` (`state`, `closes`, `turn`, `off`, `lay`, `draw`).
Its check is `runs/wedges-round/wedges.py`. No text on it but the buttons'.

*`there-and-back.html`, there and back (28 Dec 2026, Tom, after the two taps page: "build the next demo").*
`plans/claim-demos.md`, section 48; §11's "Run as code" (C11.2). A toy robot seen from above goes whole steps and turns
by ratios p to q, and is sent back by the same record: the way out in grey, the way back over it, green where it ends
exactly home and violet where it does not. Its heading is kept as fractions or to 1, 2 or 3 decimal places. Below, how
far off home for every number of places from 1 to 16 and for the fractions, each line up ten times farther; and how many
digits the fractions need after every leg, out and back. Press the ground to add a leg; press or drag the counts, or the
arrow keys. `?keep=` 0 for fractions, 1 to 16; `?legs=` 0 to 60; `?seed=`; `?go=0`. Walks are 30 legs because short ones
come home by luck far more often, two in three at 14. `window.__there` (`state`, `walk`, `TURNS`, `made`, `draw`,
`play`). Its check is `runs/there-and-back/walk.py`. No text on it.

*`two-taps.html`, two taps (28 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section 47; §11's "What
makes acts even" (C11.5). Two taps, a in blue and b in red: at the top when each drip fell, in the middle all that is
kept, whose came next, and at the foot a spacing with both even that leaves the same order, where there is one. Where
there is none, two stretches as long are marked in violet, one with two or more red drips over the other. Under them
every pace and start of two even taps, greener the more of the record they would leave, and every length of stretch with
its most red over its fewest. The taps both even, slowing together, one or both by chance, or your own by the two
buttons or the keys a and b; press a drip and it is called the other's. `?by=` even, slow, one, both; `?w=` an order in
a and b; `?seed=`; `?go=0`. `window.__taps` (`state`, `fit`, `stretches`, `flip`, `draw`, `play`). Its check is
`runs/two-taps/taps.py`. No text on it.

*`tune-by-order.html`, a tune by its order (27 Dec 2026, the same request).* `plans/claim-demos.md`, section 27; §11's
"What no record tells about time" and "The spacing given back", C11.4 and C11.14. A tune had back from the order of its
notes alone, laid evenly at a pace the visitor sets, or with the place of a hand on a wheel of K kept with each note.
`kept` and `back` are the record and the tune had from it. It sounds only when asked, by the browser's own oscillators.
`?tune=knock`, `bells` or `own`, `?keep=none`, `even` or `slow`, `?K=` 4, 8, 16 or 32, `?rounds=0`. `window.__tune`. No
text on it.

*`nexus-home.html`, home at the nexus (27 Dec 2026, Tom, asked whether to build a page that shows the same read from a
and from the nexus: "yes").* `plans/claim-demos.md`, section 24; §2's "A read whose home is the nexus", C2.43. The thing
read is a coat hanger with square arms, a ball and a box on its ends, so its slope is (b − a)/(a + b). a is what hangs
at the left, so to look from behind changes the names. Two reads, `kept(home, a, b, K, way)`, by one rule of ratios and
a sign: from a on (a, b), from the nexus on (a + b, b − a); `says` is what the places kept tell, which is the more and
whether both weigh. Drawn on one ring in two tracks, laid straight each from its own home, and at every K from 2 to 9.
The lesser is the one that lifts, so the hanger never goes over the top. `?K=` 2 to 9, `?a=&b=`, `?behind=1`, `?way=0`,
`?go=0`. `window.__home` has `state`, `kept`, `says`, `pair`, `told`, `own`, `look`, `halt` and `show`. No text on it.
The same day it was given the two changed over and a hanger with a fault (Tom, asked whether to add them: "yes, add it
to the page"; §2's "How far a home is from the nexus", C2.47). **Change over** puts the ball where the box hung and the
box where the ball did, and the hanger stays as it is; that is not going round behind it, which carries a fault along.
The fault is the mark its foot is told from, a step off level, or one notch farther in, so that the other side counts
`l` = 1½ times. Both are made to be out by the same where the two are level. Three rows set three looks at the one
hanger against each other, as it hangs, changed over, and from its other side, each read laid over to the other side of
home; what is left is green. Under them what is left for every way the two can stand: nothing, or the same for all, or
most at level and falling. `?hanger=mark` or `notch`, `?over=1`. `window.__home` has `change`, `tilt`, `mark`, `level`,
`reading` and `left` too.

*`places-for-three.html`, places for three (27 Dec 2026, Tom: "Build the page").* `plans/claim-demos.md`, section 23; §2's
"K is a read's, and not three members' at once", C2.41. A ball for every way a, b and c can stand, opposite places one,
cut three ways: `pairs`, a read to each pair at K; `lean`, 2K places about a = b = c; `once`, the nine counts of places
all alike (the places nearest each copy of one place under nine mirrors or the golden fifteen). A copy of the cut is
turned to lay the place picked last on the one picked now (`onto`: middle on middle, longest edge along longest edge,
the least of the turns there are), and lands on the cut where places are alike. Beside it a pair's ring of 2K, all the
places laid on one another on a map that keeps weight (Lambert), K from 1 to 8 for one triangle, and the nine sets. A
place's tone is its weight, a step darker a doubling. `?K=` 1 to 8, `?told=lean`, `?n=` one of the nine, `?turn=1`.
`window.__places` has `state`, `make`, `onto`, `alike`, `begin`, `cells` and `move`. No text on it.

*`plans/k-for-three.md`, `runs/k-for-three/check.py` (27 Dec 2026, Tom: "Explore K for three"):* what K would be for
three members at once, places on the whole of a, b and c and not on one read. There is none in the sense K has for a
pair. Places all alike come in nine counts only, sixty at most, unless they all touch one place; reads at K = 1 and K =
2, one to each pair, give 4 and 24 of them, and past K = 2 a read to each pair is as fine as one likes with its places
unlike. No place is a small copy of the whole, and the handover is a pair's: three relations handed over no longer
multiply to 1. K = 1 and 2 have their places alike for any count of members (tried to six). About a = b = c one number,
the hue, tells which way three lean at any K. Closes the first open item of `plans/nexus-facts.md`. In the paper since the
same day (Tom: "Add K for three"): §2 "K is a read's, and not three members' at once", C2.41. No ruling.

*Essay 70, The stone between two villages (27 Dec 2026, Tom: "Write nexus essay").*
`papers/essays/70-the-stone-between-two-villages.md`, on `essays.html` and in the essays' README. What
`plans/nexus-facts.md` and `plate.html` taught: equal and half way are at one place for a pair, a balance goes by the
one and a read by the other, and three members show it. New for it, both beside the nexus facts: section 9 of
`runs/nexus-facts/check.py`, which of the plate's faults it can tell at rest (its own weight, by making the three ten
times as large; a corner pulled too hard, by moving the weights round; a pulled too hard, by neither), and `ways.cjs`
with `ways.txt`, the same three weights come to by seven ways, at one place to six figures and the plate turned by up to
22 degrees. No ruling, and nothing in the paper changed.

*`plate.html`, a plate for three (27 Dec 2026, Tom: "Build plate demo").* `plans/claim-demos.md`, section 22; §5a's passage of that
name, C5a.11. A three-cornered plate with a, b and c on its corners, rolling without slipping on a fixed ball by its own motion with
a friction, to rest where it tips no way, the three shares. The plate is cut into three from the place it touches, each piece the
share of the corner across, and the colours are never mixed. Beside it the plate laid flat, which can be pressed for the three that
balance there, and one bar; beneath, every way to share nine among three. Two parts to take away: `acts` twice as hard on a, and
`heavy`, a plate with a weight of nine (to its rolling, a third on the middle of each side). `?a=`, `?b=`, `?c=` 1 to 9,
`?times=10`, `?acts=2`, `?plate=heavy`, `?vary=1`. `window.__plate` has `state`, `one`, `many`, `body`, `step`, `loads`, `shares`,
`level`, `rest`, `settle` and `put`. No text on it.

*`plans/section-5-cuts.md` (27 Dec 2026, Tom: "List section 5 cuts"): what could be cut from §5 of *Reads and Writes*,
read whole for it at 1,241 lines. Nothing need be thrown away: about 120 lines could move to Part III with their words,
about 125 come off by joining passages that say a thing twice (the largest, one passage for the four on how wide the
next places are), and about 60 by shortening side results. The passages on whole numbers could go to §6a, which saves
nothing in Part I. Each has what points to it and its claim rows. Tom chose the moves and the joining of the four the
same day ("Make moves and join four"): §5 is 1,083 lines, the cases from the world are in §15a, the browse's runs in
§15 and the sky word in §10, and "K from home's last step" is the one passage, 140 lines from 163. No new rule; one
bound is said more exactly. The rest of the list waits for Tom.*

*`plans/nexus-facts.md`, `runs/nexus-facts/check.py` (27 Dec 2026, Tom: "Gather the nexus facts"):* everything *Reads
and Writes* says the nexus does, side by side, and what each follows from. Two facts and one use: *equal* (the swap
leaves it), *half way* (from home to what lies across), and *as a home*, where difference over total is the ratio told
from it and the chord is what is seen from there, for the Cauchy alone among the laws that recombine a and b. For a pair
the two facts are one place because neither name is preferred, which is why a balance's tip and a read's bit agree. With
three members equal and comparing go on (the shares are the slopes told from a = b = c) and half way stops; a plate with
a weight at each corner, held at one point, tells three at once, as §5a's plank tells two. Exact, classical, not
searched. In the paper since the same day (Tom: "Add nexus findings"): §2 "Two facts at one place", "Comparing is the
ratio told from the nexus", "The nexus with three", and §5a "A plate for three" (C2.38 to C2.40, C5a.11).

*`runs/slope-and-swing/check.py` (27 Dec 2026, Tom: "Contrast and compare swings and geometry as types of relation
spaces"):* the check under §1's "A slope and a swing, side by side" (C1.12). By symbols, a slope tilted on and a swing
let go from a top put two ways of standing together by one rule, with the slope's length and the swing's width and pace
gone from it; what a² + b² is in each; and, computed, that a swing whose pull grows as the cube does not keep the rule.
Classical, and no evidence about the world. Its output is beside it.

*`plans/two-thirds.md`, `runs/two-thirds/check.py` (27 Dec 2026, Tom: "explore whether the two kinds of third are connected"):* the
third member, c in a + b + c = 1, set beside the third party, a thing that meets a pair (R1823). Exact, quantum mechanics put in. A
meeting makes the two things together three members, a, b and *b with the other thing changed*, one new member however many are met;
the pattern, what is kept and the lean are three directions, the pair's own turning and a meeting turns about two of them; no single
read of the pair tells of either; and each kind fixes the pair's weight up to a power, which the turn closes. They part on the keeping
(the same third party turned back undoes it), on one answer left (untouched), and where a pair has no room for a third (R1819). Not
ruled, the paper not changed; a wording is offered at its end. On the side: the quantization loss as the pattern left by a fresh third
party for each step still to come.

*`plans/section-3-4-cold.md`, `runs/section-3-4-cold/check.py` (26 Dec 2026, Tom: "yes, read sections 3 and 4 cold"; "yes, make
the repairs and draft the four wordings"): §3 and §4 of *Reads and Writes* read by a Claude new to them and by the one who wrote
part of them. 29 repairs, all made, one of a number (R1802's 75% choice, 3.29√n), and four wordings where two rulings
disagreed, ruled the same day (R1881 to R1884). `check.txt` has the figures behind the repairs. The runs on measured streams went from §4 to §15, "How deep a cycle
settles on a stream", with C4.25 and C4.28 to C4.36.*

*`mechanism.html`, the read's mechanism (26 Dec 2026, Tom: "the cauchy is component of a large mechanism. it can't be pulled out as a
stand alone part .  it is the mechanism."; asked whether to build a page that shows it: "yes").* `plans/claim-demos.md`, section 21;
C3.25 (R1878). *Reads and Writes* §3 names it (the same day, Tom, asked whether it should: "yes, name the page in section 3"). A weight along a line, cut into places alike in weight, K from home to what lies across and K more back, with a spoke to
each edge from one point. The line, the half ring and the ring are one drawing, rolled up along the spokes, so no spoke moves as the ends come
together. At a step the places go on by their weight and the spokes turn as one piece, s to (s + t)/(1 − st) with t where home has gone; what is
between a spoke and its edge is dark. `?ends=apart`, `near` or `joined`; `?law=cauchy`, `bell`, `buckets` or `own`; `?K=` 2 to 32; `?step=` so
many steps on; `?go=0` begins at rest. A law is its weight against the Cauchy's in 4,096 steps round the ring. `window.__mechanism` has
`state`, `worst(K, joined)`, `Q`, `edges`, `turnOf`, `take`, `weights` and `step`. No text on it.

*`fisheye-dial.html`, the fisheye dial (31 Dec 2026, Tom: "create a demo the has a dial for the fish eye."; "the button width and button height are the dials."; "see the toolbars in draw.").* The note's §2 S8, the write's toolkit: the error dial, into which the fisheye distortion factors (T33, T34), and the toolbar at about 30 buttons (T36). A bar of buttons across, a bar down, and the array laid by both, each bar laid as draw's toolbars are (`draw.html`, `makeRing`, `RING_CAUCHY`, 7 Dec 2026): K buttons share a half turn, button k at the turn (k − f)·π/K from the focus and on the bar at x = P·tan of it, full size, P = pitch/tan(π/K), so the gap a slope s out is 1 + s² the gap at the focus. Three dials: the fisheye, that stretch at the bar's end (1.001 to 20, on a log scale); the button width, which with the fisheye sets K across; the button height, which sets K down. K is the first whole count at or past π/atan(pitch/P), with P from the fisheye, and the fisheye shown is the one that whole K gives. A drag, the wheel or the arrow keys turn the bars; a drag on the array turns both. No margin between buttons (the same day, Tom: "works, but in this case we didn't want a margin between the buttons."): the pitch is the button, so at the focus they touch and the fisheye opens the gaps going out. The first build's params were `fisheye`, `w`, `h`; hook `window.__fisheyeDial` (`state`, `bars()`). Checked once in headless Chromium, no errors: on its 1100-wide test window the fisheye at 1.5 gave K across 39 with 44-pixel buttons and K down 30 with 32-pixel ones, with the first build's 8-pixel margin. A demonstration, never evidence; no text on it but the controls' labels. It derives K (the same day, Tom: "yes.  this demo seems solid.  it could be used to derive K"; the note's §2 S8, T41): Claude's reading in the note's §3, K ≈ (π/b)·√(S³/(12G)) for a bar S long, buttons b and G of space, against the page's 87, 171 and 536. Square buttons, and the fisheye the space between them (the same day, Tom: "yes but square buttons.   so the distortion would be the total space between the buttons"): one button size, width and height alike, in place of the width and height dials; the fisheye dial is the total space between the buttons on a bar, in pixels, the bar's length less what its buttons cover with the focus at a button, from 0.1 to 4000 on a log scale, and K across and K down are the least counts whose space is at or under it. Square corners too (the same day, Tom: "the buttons are not squared"). Params `gap`, `size` (`fisheye`, `w`, `h` gone). Checked once in headless Chromium, no errors: on an 1100-wide window, 44-pixel buttons and 40 pixels of space give K 87 across and 32 down; 10 pixels give 171 and 79; one pixel 536 and 247. The paint (the same day, Tom: "the buttons are continuous because they loop around into a continuous circle but are distrete in count.  the paint is changes when move the buttons."; offered, "yes"): one continuous paint, made up, endless and never repeating, locked in place along the turn; the K buttons are reused, each holding its stretch while it is within a half turn of the focus and, turned past the horizon, coming in at the other end with the stretch K along, as draw's shape browser reuses its tiles; the gaps have none (the same day, Tom: "the paint does not move with the buttons, it l is locked in place.   see the button array in the toolbars"; then "that is the interlock, the k buttons are reused as they are discrete, but the k buttons loop around continuously to capture the complete system."; "yes"; note S10, F5, T44 to T47). Two earlier paints went the same day: one held still while the buttons slid through it, and one carried by each button for ever. `?paint=0` the plain buttons. K from the dial is checked to the digit by `runs/fdk/check.py` (FDK; output `runs/fdk/out.txt`): the page's gap sum, the buttons as the Cauchy density, and the series π²S³/(12b²K²) − π²S/(3K²) agree, and K depends only on S/b and G/b. Exact mathematics on a made-up layout, never evidence about the world.

*`shv-toolbar.html`, the shv toolbar (1 Jan 2027, Tom: "the tool bar is not shv, it's a mixture of things"; "could we rewrite the toolbar as a true embedded reader"; asked whether to build it as a demo page in wander, beside draw's toolbar: "yes").* The note's D15 and F10: the read is shv, the π-free part of geometry, tangent addition, no π, N or arctan (T146, T147). Three rows: a line from home with the paint on it and the read's K places at m·eⱼ, m the median (drag it), the last place open to the horizon; the same K places as the read has them, each an equal share, the paint of each laid in it by the ratio of slopes; and draw's toolbar, n = K, laid and read back as draw does, for comparison. The read's code uses tangent addition alone: its one tangent found by halving as the least whose K-fold sum reaches the horizon, a press placed by comparing slopes with the edges; `window.__shv` exposes `stepFor`, `edgesFor` and `placeOf`, the edges agreeing with tan(πj/2K) to 2.6·10⁻¹⁴ relative (the worst, at K = 47) for K from 2 to 48. A demonstration, never evidence; no text on it.

*`fisheye.html`, the fisheye next to home (26 Dec 2026, Tom, asked whether to build a page that shows it and K coming from home's
last step: "yes, build the fisheye page").* `plans/claim-demos.md`, section 20; C3.22 and C5.66 (R1870, R1871). *Reads and
Writes* §5, "The two ways to K are one", names it (the same day, Tom, asked whether it should: "yes"). The whole straight
line, its places swelling as much at every K; the places next to home looked at closer, with home's last step above them, each cut in
two halves alike in weight and what the outer has over the inner dark; and every count from 2 up with its fisheye next to home, by
doublings, under a line for what is too small to matter. `first(line)` is the one rule for K: the line is home's last step's own
fisheye, or it stays put (`?line=0.01`), and then K stops. `?step=` is home's last step as a part of once round, `?go=0` begins at
rest; `window.__fisheye` has `state`, `first`, `eye`, `matters`, `read` and `jump`. No text on it.

*`plans/k-two-ways.md` and `runs/k-two-ways/check.py`, the two ways to K (26 Dec 2026, Tom: "yes, work out how the two
ways to K stand").* Mathematics, and streams made for it. The fisheye next to home too small to matter (R1870) and
places no wider than home's last step (R1862) are one rule: the first leaves open what matters, and the second fills it
with the step's own fisheye, an eighth of the step's square for a small step. A share that stays put, or one that falls
only as the step does, stops K, and a thing that holds still is then told no closer. Holds and misses (§5a, R1809) ask
nearly the same thing and part from it where the thing is between half a place and a whole one from home (put right the
same day). How K is found is the paint's (R1874). Seven lines written first; two were killed on a number, K being whole,
and are marked so. Ruled the same day (R1871; §5 "The two ways to K are one", C5.66).

*`plans/ivg-plan.md`, `runs/ivg/ivg.py`, `after.py`, an invented gravity played on the stage (26 Dec 2026, Tom: "we
could invent our own physics, just some arbitrary rules, it should be possible, because it's the paint, not the
stage."; "yes, write the plan for the invented gravity"; "yes, run the invented gravity test").* IVG. Two things let
go together on a road: the gap is b, how much it opens for a step of road is a, empty road shifts b/a, and what is
there shifts a/b. Four lines: how much has to be there for them to meet again; what no such pull can change; whether
an uneven pull can hide in the K places (worked by hand, no; the line that could fail); and what a record tells of it
with a beat, without one, and with a second thing in its place. The ring is the stage's and closes whatever is played;
what may not come round is the thing. A made-up world is no evidence about the world, and the plan says so. It also
found that the first page's "Left to physics" does not name when the next read comes. Run 1 (the same day; `ivg.txt`,
49 s, predictions first at 640394d9): three of the four lines held, the third among them, so no uneven pull was found
that keeps the K places alike. The fourth was killed at one number of twelve: two things read together were told
better than said, since over one road they miss together (`after.txt`). `shows(co)` gives how far what lies across is
off half way for a made-up pull; `follow(th)` is the first page's write after any row of places.

*`runs/place-middle/check.py`, what the middle of a place is (27 Dec 2026, Tom: "back to the cycle", then "yes" to the
definition offered):* the write sends home to the middle of the kept place, and the paper had not said which. The point
that stands to a place's two ends alike, found exactly at K = 2 and 4 in surds, is half the place's turn; to K = 16 it
is the middle of the place's weight and the exchange takes it to the mirror's middle, and the middle of the two ratios
lies farther out in every place with two ends. Behind C5.68 and §5 "What the next read is"; output in `check.txt`, a few
seconds.

*`runs/what-rolls/spin.py`, what rolls the place across for a thing that spins (27 Dec 2026, Tom: "back to the cycle",
then "yes" to the plan and to the run):* `runs/place-across/check.py`'s act at K = 2 with the place across rolled about
home between acts by a spin times the wait. Even waits give the fixed roll; waits spread over more than a half turn give
the roll from outside (0.376); a quarter turn on the mean with jitter falls between. Records chance's under all. Five
predictions in `plans/what-rolls.md`, all held; output in `spin.txt`, about eleven seconds.

*`plans/nfm-plan.md`, the noise hypothesis on a measured system (29 Dec 2026; Tom: "plan a measured test of the noise
hypothesis").* After NFC failed C4.47 on the simulated clock model, a plan to try it on measured data: a system with q ≥
5 even places on a ring, a measured washing out, and a measured spread of the direction there, not inferred from the
clock law; σ declared beforehand as the rms neighbour spread in radians. Run 1 is a search, candidates named in order
(the hexagonal manganites first), the first meeting all four criteria chosen; run 2 scores it, M1 (the hypothesis's
count under half of q, which fails it) and M2 (q·s* from 2.5 to 6, the clock law reproduced). A crystal hands its q, so
it tests the hypothesis's number, never that physical space finds K. Run 1 (the same day, Tom: "start run 1") not told:
no candidate met all four criteria, none with a measured spread of the direction at the washing out (YMnO₃'s places wash
out only at T_C, its spread inferred from fits; monolayer NiPS₃'s two heats measured by transport, 124 K and 60 K, with
no spread); nothing scored; Gao et al.'s polarimetry, the one lead left, given by Tom the same day: its two heats
measured (141 K and 120 K), no spread of the direction, so the lead is closed. A second search the same day (Tom:
"search further"), for units seen one by one and for other q ≥ 5 compounds, found none either: ions in a flat trap only
proposed, imaged nanomagnets two- or four-fold, CoCl₂ in graphite and BaNi₂V₂O₈ with no measured spread. The search was
closed the same day (Tom: "close"), not told; run 2 was not run.

*`plans/nfc-plan.md`, the noise hypothesis against the clock model (29 Dec 2026; Tom: "plan the C4.47 test").* The first
plan that could fail C4.47 as R1945 says it: the q-state clock model, whose q even places wash out under heat at about q
= √(8πJ_R/T), one over the spread, where the hypothesis, its σ declared beforehand as the spread, gives one over its
root. Run 1 checks the law of 1977 from its sources; run 2 (`runs/nfc/clock.py`, not yet written) makes the magnets and
measures the border and the spread. The crystal hands q, so it tests the number and never that physical space finds K.
Run 29 Dec 2026: run 1 held, from summaries (η = 4/q², Tomita and Okabe); run 2,
`runs/nfc/clock.py` scored by `score.py`, not told by its own rule, the halves apart on three q; `reading.py`, written
after, puts the border at q·s* ≈ 3.5, the hypothesis's count 3 to 6 times too small. Run 3, a rerun with ten heats near the border, four
independent chains a point and the border by a fitted cubic, planned the same day (Tom: "plan the rerun"), run (`clock3.py`, `score3.py`) and not told: two of four q told, single chains too
noisy past the crossing; a reading of the two puts q·s* at 3.7. Run 4, with a Wolff cluster update in C (`clock4.c`, checked by
`kernel_check.py` against Onsager), planned and run the same day (Tom: "yes"): told, R0 to R4 held, q·s* 3.7 to 4.0,
slope −0.92; the hypothesis fails on this model. No R number.

*`plans/k-layout.md` and `runs/k-layout/check.py`, which count follows from the noise (28 Dec 2026; Tom, of R1940: "look
for data"; "plan the check"):* on the two Fermi GBM hours KMS read, the share of a bin's photons in its second half, and
the box width at which consecutive bins keep one box half the time; worked out before the run, w½ = 2.0795 σ for normal
noise, so the data set the width at the nexus and the count is the layout's, π/(4w) for equal weight and 1/(2w²) + 1 for
equal width. One prediction, P1, w½ within 5% of 2.0795 σ_q at T = 0.01, 0.1, 1 s. Needs heasarc.gsfc.nasa.gov and
astropy at the run. Written and merged before the run. Run the same day (Tom: "allow and run"; heasarc.gsfc.nasa.gov
added, astropy installed), the files matching KMS's sha256: P1 failed on one of six, the first hour at 1 s, w½ 9.5%
under; the other five within 4.5%; the script exits 0 on a failure. `runs/k-layout/robust.py`, written after the run: by
the median absolute deviation all six are within 3%, a few far bins inflating the standard deviation. w½ √n is 1.00 to
1.08 across a hundredfold in n; the data set the width and choose no layout.

*`plans/box-count.md` and `runs/box-count/check.py`, how many boxes, and the thumb's value (28 Dec 2026; Tom: "so how many
boxes is optimal. it must then depend on the value assigned to the thumb."; "yes, write the plan"):* Tom's proposal, not
ruled, that the write lays boxes all as wide as the first, centred at home, each as tall as the Cauchy at its middle; the
first box is where the thumb is given a value, 1 to the read and a length to the write, and the width is the resolution, a
second setting from physical space with nothing to do with the thumb (amended before the run, Tom: "I don't think the thumb
has any thing to do with k."; the first version had tied the count to the thumb as 8 (A/δ)², wrongly). Worked out before the
run: the gap inside boxes of width w is w/(2π); past N boxes about 4/(πNw); the best width 2√2/√N; at resolution w the tail
reaches the floor at N = 8/w². Three predictions; the counting of gaps and the meaning of enough are choices. Written and
merged before the run, and amended before it. Run the same day (Tom: "yes, amend then run"), under two seconds: all three
held, P1 to 0.04% or better, P2 to 1.24% or better, and P3 counts of 8/w² + 1, the one more the box at home; coarse, at w =
2, the gap inside is 11% under w/(2π); at every resolution the gap left at the count is about w/π and the reach about 4/w
thumbs. Recorded the same day as R1939 (Tom: "Rule and sweep"), in §4 "Relation space is the read, physical space the
write", C4.46, with "physics" swept to "physical space" where it names where a value comes from. Its figures gave the noise
hypothesis a number, about 0.8/σ² boxes under a noise σ (R1940, the same day), since changed: the noise is held against the
fisheye (R1945).

*`plans/mutual-curve.md` and `runs/mutual-curve/check.py`, the mutual curve of three, and the fisheye (28 Dec 2026; Tom:
"three things in a b c in a relation space have a mutual curve. seems like the fisheye is related to that somehow"):*
whether the fisheye on one read, dt/(1 + t²), and the curve of three members' places are one number, the sign in ac −
bd. The chart x = b/a, y = c/a with the length g_k that comes with the bend k = +1, 0, −1: exact checks that straight
reads are its shortest ways, that the move composing a with b keeps it and is (s + e)/(1 − kse) on a read, that its
curve is k everywhere, and that along a read through home it is the fisheye and its area the 2D Cauchy; in floats,
triangles of three reads adding to π + k × area, and at k = −1 reads that never cross. Classical pieces (Beltrami,
Klein, Girard); the reading would be the paper's. Run the same day (Tom: "yes, run it"): all held but P2, whose map left
c unscaled and so was no move at +1 and −1; `runs/mutual-curve/move.py`, written after the run, takes the pair of length
one, which keeps the curve at all three. Triangles to 3 × 10⁻¹³; at −1, 0.68 of pairs of reads cross. Recorded the same
day as §10's "The fisheye is the curve on one read", C10.19 (R1937).

*`plans/horizon-home.md` and `runs/horizon-home/check.py`, home taken out to the horizon (28 Dec 2026; Tom: "there is no
actual join. that is just abstract mathematical space.", then what to prove, and "and that this construction closes into
a circle."):* a proof by composition alone that the read whose home is taken out to the horizon, s ↦ −1/s, has home's
home as its horizon and home's places as its own, K along, and that taken on it comes home, closing after 2K steps. An
exact check in Z[ζ] at K = 2 to 32, 48 and 64, and the weight's shares in floats. Whether the paper says "circle" (Tom's
word) or "ring" (R1711, R1731) is for Tom.

*`plans/one-home.md` and `runs/one-home/check.py`, one home between two things (28 Dec 2026, Tom: "Plan the check"):*
the step of R1933 argued and not run, that one home read in turn between two still things a gap apart keeps places about
the gap wide and tells neither closer. By the first page's write on a line, 2,000 reads, 200 paths, three gaps; controls
of two homes read in turn and one home on one thing, in fractions. Predicted: median place 0.5 to 1.5 gaps, median off
0.1 to 0.4 gaps and not shrinking, the same at every gap, and the controls closed in under R1862's bound. Run the same
day (Tom: "yes"): all held, the median place 0.786 gaps and the median off 0.205 gaps late, 1.013 times the early, the
same at every gap; the controls 9.3 × 10⁻⁹ gaps off after 30 reads each; one read in fifty told its thing within 0.01
gap.

*`plans/two-things.md`, is one cycle reading two things the place across in other words (28 Dec 2026, Tom: "yes"):* an
argument, no run. Turning between the two is the place across, but one home cannot follow two things apart: its steps
stay about the gap, so neither is told closer (from R1862, R1898; argued). So R1925 and R1931 put in two homes kept at
one vantage, read in turn, and one tie between them: in R1925 when one is read, a leaving of the other; in R1931 one
rule for both. "Two cycles at one vantage, tied" is the wording proposed.

*`plans/across-pair.md`, `runs/across-pair/check.py`, does a still second thing tell a moving thing's rule for the place
across (28 Dec 2026, Tom, asked whether to write the plan: "yes"):* one vantage reads two things by the first page's
write in space, S still or drifting by 10⁻⁴ to 10⁻² thumbs an act and M moving as in `across-moving`, each with its own
record and one rule rolling the place across for both (put in). The pair is caught where S's record over 12 acts, read
with a rule, leaves no direction a thumb in front; M's own record is the control. Uses `runs/across-told/check.py`'s
`step` and `cell`, which runs that check on loading. Run the same day ("Run the check"): wrong rules caught for 0.95 to
1 of pairs and the right one for at most 0.025, at every drift tried; two predictions killed, one radian caught more
often than foretold (its band read from the other vantage) and the right rule not caught at 10⁻², S's places being
twelve times as wide by act 12 as the plan took. `why.py`, written after the run; output in `check.txt` and `why.txt`,
about 35 seconds.

*`plans/beat-other.md`, `runs/beat-other/check.py`, can another thing's leavings be the beat (27 Dec 2026, Tom: "Look at
the beat", then "yes" to writing the plan for the beat as another thing's leaving):* one cycle reads two things on a
line; A by R1866's rule (`runs/one-write/check.py`'s `Home`, used as it is), its beats B's leavings; B with K held, or
by R1866's rule with A's leavings its beats. Exact in fractions: a still A told a bit at each of B's leavings; both
resting leaves the same record; B with no beat of its own leaves k + 1 times by 2ᵏ, so A is told as the log of B's
distance. By chance, 100 paths: B's rate with K held, about 0.83 a unit; A's home within a place and its places within
six times the most covered between beats, under each the other's beat and either resting nine units in ten. Asks what in
the framing can be a beat, never what in the world gives one. Run the same day ("Run the check"): all held, no kill met;
each the other's beat gave beats bunched, 8.48 a unit, and a loss twenty times that of even beats at the same rate.
Output in `check.txt`, about 16 seconds.

*`runs/beat-across/beat.py`, when the thing's own moves bring the reads, does that beat set the place across (27 Dec
2026, Tom: "Back to the cycle", then "Yes" to the plan and "yes" to the run):* `runs/what-rolls/spin.py`'s act, the
roll a spin times the wait, the waits a thing's on a line, a read each time it has gone a place, drawn from tables made
once in steps of 10⁻³ (the edge moved out by 0.5826 of a step's spread, allowed for). Steady: the quarter roll; with
noise the share falls with the waits' spread; wandering, 0.3996, and with a fast spin the roll from outside. Six
predictions in `plans/beat-across.md`, all held; output in `beat.txt`, about half a minute.

*`runs/key-complete/check.py`, is the record's key complete (27 Dec 2026, Tom: "Back to the cycle", then "yes" to the
key, to the plan and to the run):* a pair's ring, 2K places right round, a million still things read twelve times by
each of R1896's three ways, the records written as places counted from home. A record read by the wrong way loses its
thing (0.75, ½ and ¼ at the second act, and nearly every one by the twelfth); records of things spread evenly tell the
way, and with the paint free the handover makes every record, so the way is not told. Every prediction in
`plans/key-complete.md` held; output in `check.txt`, about fifteen seconds.

*`runs/key-moving/check.py`, is the key complete for a thing that moves (27 Dec 2026, Tom: "Plan the moving case", then
"yes" to the run):* one record by the first page's write, four move laws: the record and its key alone place the thing
at every act, and the handover makes every such record from a still place (exact, in fractions). Then one moving thing
read from two or three vantages, each with its own record, one record shifted by up to two acts and caught where the
kept places share no point (a linear check, scipy): never caught with two vantages in the plane; caught at about half
the acts with three in the plane and with two in space, on every path. Every prediction in `plans/key-moving.md` held;
output in `check.txt`, about two minutes.

*`runs/key-held/check.py`, is the key complete for the move with K held (27 Dec 2026, Tom: "Plan the held move", then
"yes" to the run):* a pair's ring at K = 2, things moving at most 1/32 of a place an act under three laws with a most,
written with home at the middle of what the kept places leave, widened by m = 1/16 after each act (R1847). Read with the
right m the kept places held every thing at every act; with m = 1/32 or 1/8 none at every act. Two writers first part at
act 3, for |m − m′| of things. Every record is the handover's of a still place (exact, fractions). A writer whose m is
under the thing's move loses it. Every prediction in `plans/key-held.md` held; output in `check.txt`, twenty seconds.

*`runs/key-shares/check.py`, do the two shares that stand in for m go in the key (27 Dec 2026, Tom: "Plan the two
shares", then "yes" to the run):* R1852's rule as `runs/fit-step/check.py` has it, on a line at K = 2, the step growing
by 1.33 when the side repeats and shrinking by 0.7 when it turns, things moving by a bell. Read with the right shares
home was the writer's exactly; with one share wrong the step drifted about ±0.06 a read on the log and home was lost, 18
moves off or far more. Every record of sides is the handover's of a still place (exact, fractions). The same shares kept
1.44 moves off at three speeds. Every prediction in `plans/key-shares.md` held; output in `check.txt`, six seconds.

*`runs/across-told/check.py`, is the rule for the place across told by a second vantage (27 Dec 2026, Tom: "Look at the
place across", "Write the plan", then "Run the check"):* two vantages in space, places and facings given, each keeping a
record of a still thing by the first page's write, the place across rolled a quarter turn every act; the second record
read under its own rule and four wrong ones, and caught where the cells share no point. The right rule was never caught
and every wrong one was caught for every thing. "Never rolled", foretold to be caught least, was caught for all by act
5: killed. One record by itself caught most wrong rules, since the write's places nest for a thing that holds still,
which is put in; with the handover (R1783) or a moving thing they need not. `why.py`, written after the run, finds the
act each fails at. Output in `check.txt` and `why.txt`, six seconds.

*`runs/across-moving/check.py`, is the rule for the place across told for a thing that moves (27 Dec 2026, Tom: "Plan
the moving case", then "Run the check"):* `runs/across-told/check.py`'s set-up with the thing moving by a bell of 0.02
thumbs an act and nothing of the move put in, each act tested alone. The right rule was never caught; three wrong ones
were never caught by one record and by both vantages on only 0.43 to 0.68 of paths in a hundred acts (killed: at least
0.95 foretold), the catches falling on some paths and not others. Read never rolled, home went behind the vantage on
0.90 of paths and one record caught it (killed). So for a moving thing the rule is kept with the record. `why.py`,
written after the run, finds where each reading puts home. Output in `check.txt` and `why.txt`, about a minute.

*`runs/read-alone/whole.py`, the Cauchy as the read's mechanism, and which K keep the composition (26 Dec 2026, Tom:
"it can't be pulled out as a stand alone part . it is the mechanism."; "yes").* The check of R1878 and R1879 (output
`whole.txt`, under a second; §3 "The Cauchy is the read's mechanism, said as a weight", C3.25; §6a "What the
composition allows of K", C6a.1). A law's weight and nothing else, its line's ends joined: whether its steps keep
crossings, for four laws; the Cauchy's own step in fractions; the join cut, one place to each share, so that nothing
moves; and a factor K on the way round, whole and between, as a map that keeps the composition. R1880, which end is
home, needed no check.

*`runs/read-alone/squeeze.py`, the squeeze that completes the stage (26 Dec 2026, Tom: "just see something that is needed
to complete the stage."; "yes, record the squeeze ruling and make those additions").* The check of R1873 (output
`squeeze.txt`, about 1 s; §3 "The squeeze completes the stage", C3.23, C3.24). The step on a line at strengths over, at and
under 0; its strength as only the scale, in fractions; that K places ending at what lies across leave it no other form;
half the places within one scale; and, for a pair on a road, the gap half way on, which is the same from everywhere only
where the pull is even. The pulls themselves are `runs/ivg/ivg.py`'s.

*`runs/read-alone/matters.py`, when the fisheye stops mattering (26 Dec 2026, Tom: "relation space does not give K. k is
when the fish eye distortion is small enough not to matter.").* The check of R1870 (output `matters.txt`; §3 "K is when
the fisheye stops mattering", C3.22). `eye(K)` is the fisheye in the place next to home, the outer half over the inner
less 1; `first(f, e)` the first K at which a measure is no more than e. By halves and by the next place over give K one
to two, so name the measure with the number. `all-round.html` finds another K, the first at which the whole round is
under one pixel: that is its own measure, with the screen's pixel for what matters. Its seventh part (the same day, R1876,
which says "below the paint's threshold" for "too small to matter") checks that the fisheye and the quantization loss fall
at every step of K, so that each threshold gives one K.

*`papers/reads-and-writes.md` §6a and §15b (26 Dec 2026, Tom: "yes, move most of section 6a to Part III").* The primes
changed no premise (R1800), and the section was 435 lines of Part I. §6a keeps why K is a whole number and what naming its
edges costs, the four exact points, the sign no read sees, and what the primes changed; all the rest is §15b, "The primes in
the same terms", between §15a and §16. A new thing about a prime goes to §15b, with its claim row there. A pointer to one of
those passages as "§6a" in a plan, an essay or a dated note is from before.

*`papers/reads-and-writes.md` §5 and §15a (26 Dec 2026, Tom: "yes, cut section 5 and move those passages to Part III").*
§5 had gone from 533 lines to 1,611 in three days (`plans/stock-take-5-dec-2026.md`). The eight passages on what in the
world does a part of the write are §15a now, in Part III, and §5 keeps the write's rule, worked out. A new thing found in
the world goes to §15a, with its claim row there; a new part of the rule goes to §5. What is said once at the head of each
(streams made for it, no new number, paint) is not said again in a passage. A pointer to one of the eight as "§5" in a
plan, an essay or a dated note is from before. The same day "A swing read so" went to §15, after the solar wind (Tom: "yes,
move the swing passage to section 15"): a run on measured swings goes there.

*`endless.html`, a drawing with no ends (26 Dec 2026, Tom: "what if the drawing was continuous, with no known size. it's amazing that the same math would apply. it would still join at infininity.", then "yes, build the drawing with no ends"; the same day, "they are joined inverted to each other one side is upside down", and then "the image itself is distorted. the play is unchanged by the read, and should not be distorted.").* `plans/claim-demos.md`, section 19; C5.7, §5's "A paint on the stage".
**Nothing the read does is done to the drawing.** The window shows it flat, at one size all along, the same pixels at every K and with the line straight or joined; the swelling is in the places under it alone. The first two builds showed it as seen from one spot, narrowing and bending as it went out. Keep it as it is now, and keep the drawing off the ring.
`st.s` is the slope the window's middle is at, in distances from home's spot, f pixels each; `edge(j)` = tan(jπ/2K) are the places' edges, `FAR` (a million, the page's own number) standing for the join. `along(d)` goes by the drawing's own lengths, `step(way)` by a place, `to(s, way)` slides where that is near and otherwise gives one picture for the other. `st.turn` is the same place on the ring, moved smoothly.
`none()` is the first K at which `swell(K)` = f(4K tan(π/4K) − π) is under 1, over the ring's 2K places, each faced and flat; the drawing's size and place have no part in it. Keep it so.
The drawing is `sheet(w, h, X0, sx, sy, yb)`, one picture of any stretch of it at any fineness: `noise`, `rnd` and `cells` give each stretch chance numbers of its own, `fine(size)` leaves out what is too small to be seen, `mean` takes the colours over what one pixel holds. A thing added to it goes in there, and must ask only for its own cell. It draws from its own left edge, since a canvas keeps short numbers and a million distances out the shapes came to pieces. `tile(n)` keeps the window's pieces; `small` is the stretch shown in the figure while the line is straight.
`ring()` draws the places under w = x/(1 − icx), `st.c` from 0 (straight) to 1 (even), inside before outside. Only c = 0 has no join in view. Params `K` (2 to 60), `at` (degrees from home, 90 the join), `line=straight`, `size`, `x`, `go=0`; with none of the first three it opens straight, bends and goes round a place at a time. Hook `window.__endless` (`state`, `none()`, `swell(K)`, `edge(j)`, `step(way)`, `f()`, `far`, `draw`). No text on it, no ruling; the paper's §5, "A paint on the stage", names it (the same day, Tom: "yes, name the page in section 5").

*`all-round.html`, all the way round (26 Dec 2026, Tom: "can you create a 360 degree drawing that shows the beginning and ends of the drawing connecting and let the viewer pan the full 360. the viewer can only see about 1/3 of the image at a time. derive the k based on no fish eye distortion."; the same day, of `endless.html`, "the image itself is distorted. the play is unchanged by the read, and should not be distorted.", then "yes, fix all the way round").* `plans/claim-demos.md`, section 18; C6.8.
**Nothing the read does is done to the drawing.** It is a strip L = 3W pixels long, W the window's width in the screen's own pixels, painted once for the size and copied to the window as it is, its end against its beginning at every K. The first build drew it through the places, which stretched it in each of them. Keep the places in the strip under it and in the figure's foot. Everything in it comes round to where it began (whole numbers of waves, 36 arches), and what stands across the join is painted at both ends.
`none()` is the K from no fisheye: the first at which `swell(K)` = f(8K tan(π/4K) − 2π) is under 1, f = L/2π. It follows the window's size until K is moved by hand (`st.auto`). The drawings are `PLAYS`, a painter each with the words the window is described by: `viaduct`, `street`, `planets`, `card`. The button (`#bPlay`; Tom, the same day: "just as a button to show different drawings or plays.") raises `st.play` and calls `size()`, which paints the strip again and touches nothing else. A painter is given (g, L, high, y0, f) and what `tools()` shares; it must come round at x = 1 to where it was at 0, and draw what stands across the join with `round()`. Never let K or the places ask anything of a drawing.
`seen()` draws the window. A place laid flat is `w` wide and has L/4K of the drawing over it; `lap()` shows what lies over the next in whole pixels, so that a lap under a pixel shows nothing: keep that, or the K found is not the one seen. `ring()` draws the band: `arc(p)` is the drawing bent with its length kept, `V` the corners of the flat places, set so that the two places by the middle touch it whatever the bend; joined, all of them do.
`st.c` is how much of a whole turn the band is bent through, 0 flat and 1 closed, and D the straight distance between its ends, which is the gap the window shows while they are apart. One flat look needs the ring closed, so it closes it. Params `K` (2 to 60), `fisheye=look|place|join`, `at` (degrees from the join), `ends=apart`, `go=0`, `play` (1 to 4); with none of the first four it opens apart, closes and turns. Hook `window.__round` (`state`, `none()`, `swell(K)`, `deck()`, `ends`, `draw`). No text on it, no ruling.

*`two-vantages.html`, two vantages close a ring (26 Dec 2026, Tom: "yes, build the side-by-side demo", of §6's "By its curve, or by its coming home").* `plans/claim-demos.md`, section 17; C6.7. The right side's places, kept one at a time, are a record of writes: one read shows none of the curve, its ring closing where home and the horizon meet (put right the same day, Tom: "seems to me this is a writes concern, not the reads").
Each side goes on from what its own vantage has. `ring(p)` takes the dual vantage's middle, radius and bend from three marks' places in lengths, the bend held as a pair, and lays every later mark by them. `step(e)` is `four-edges.html`'s, from four edges and no length. Both are laid by one `land()`, and being home is told by the last edge standing on the first and by nothing else. The slider's K is used only to lay the first three marks and the first four edges.
`shown(e)` is how far the fourth edge stands past the even place when the other three are laid on 0, 1 and 2, from their cross-ratio c as 2/(2 − c) − 3. The glass of "Look closer" is 0.047·K² times as large, never under 1. The line is drawn at one size whatever K is, so the swelling is there at every K: do not make it fit K. A step gives its first 0.3 to the bend and the rest to the side, and the last bend is made as the row closes.
On a narrow screen `.bar` is laid out as if it were not there, so that K comes first, then the figures, the circle with its dial beside it, then the rest. Params `K` (3 to 40), `curve=none`, `len` (0.6 to 1.3), `near=1`, `go=0` (closed); hook `window.__pair` (`state`, `run()`, `fresh`, `all`, `land`, `shown()`, `bends()`). No text on it, no ruling.

*`four-edges.html`, four edges of a ring (26 Dec 2026, Tom: "you can prove this at any N, by showing the first and last items are joined at any N.", then "yes, add the passage and build the demo").* `plans/claim-demos.md`, section 16, for §3's "The stretch tells K" and "Joined at any count" (C3.19, C3.20). The four edges held, the rest laid from them, the count and the vantage are a record's: a read has its places at once and never names its edges (put right the same day, after §6's "By its curve, or by its coming home").
`step(e)` works the step out from the four edges' places on the line, and every later edge comes from it alone; the count on the slider is used only to lay the first four. A mark is held as how much of the first edge and of the second is in it, `[c0, c1]`, so that the end of the line is a mark like any other and nothing divides by nothing there; it is home when `c1` is nought again. The line's tilt, slide and size are laid over that (`pair`, `px`), so none of them can touch the count.
`vantage()` is the pair of marks the step leaves alone, off the line on either side of it, one drawn. Tilt is about the middle of the four, and kept to where all four stay in the frame. The row under it holds a place a step, slides once they are 6 wide, and stops at 400. Moving an edge by hand (`kind` "hand") takes the step from where the four then stand. It goes through seven counts by itself until something is pressed. Params `n` (5 to 48), `step` (turn, even, doubling, called), `tilt` (−1 to 1), `size` (0.6 to 1.4), `from` (where on the ring the
first stands), `seen=1`, `go=0`; hook `window.__four` (`state`, `run()`, `step`, `number`, `four`, `land`, `vantage`, `at(i)`). `runs/read-alone/joined.py` (output `joined.txt`) is the argument's check, and `runs/read-alone/stands.py` (output `stands.txt`) the vantage's (Tom: "yes, add the vantage to section 3"; §3, "Four edges tell where the vantage stands", C3.21). No text on it, no ruling.

*`swing.html`, the view stays put (26 Dec 2026, Tom: "the fish eye distortion is always present with the ring.  is this adequately demonstrated in the demos", then "yes, fix the swing demo").* It was not. The single vantage had stood 52/tan(π/2K) from its line, so that the middle place was as wide at every K, which is a zoom: the frame held 0.82 of the way round at K = 4 and 0.09 at 93, and the swelling seemed to go.
Now it stands still, and the frame holds four fifths of the way round at every K and on every screen (`SHOWN`). A larger K cuts the places finer and they swell as they did, 1 + s² at the slope s. **The view**, over the figure, has the old one as its second way, "Moves in as K grows", with "Least fisheye" beside it there and nowhere else; going from one to the other is drawn, 0.9 s, so that it is seen to be one drawing. The figure stands next to the swing again, on a phone too.
An edge's ink is a third of its narrower place, up to 4, and under 0.3 it is not drawn. So with home following and the seat held, the middle places go first and the far ones last, past K = 2,600 or so. Where the notes below say that the swelling falls with K, or that the fisheye goes, they are of the moving view. Params `view=in` (`K=least` takes it too); hook adds `setView(on, now)`, `near`.
The card and essay 67 said that it gets less with K, and are put right. `runs/read-alone/stretch.py` (output `stretch.txt`): the stretch, and what it tells of K, for Tom's "the fish eye is the only known way that k could be derivred"; `plans/claim-demos.md`, section 15. It is in the paper since the same day (Tom: "yes, add the passage to the paper"): §3, "The stretch tells K", C3.19. No text on the page, and no ruling.

*`phone-swing.html`, a phone on strings (26 Dec 2026, Tom, asked whether to build the page that records their phone swinging: "yes").* For the wide swing SWB had left (`plans/swb-plan.md`, "Four readers"), and `swing-byte.html`'s reads on a swing of the visitor's own. The phone lies in two loops of string, one round each end, hung as the seat of a swing.
**Record** asks for motion (Safari and Chrome ask from a press), keeps the screen awake, and takes the turning rate about sixty times a second, by Chrome's `Gyroscope` with each reading's own time where there is one, else by `devicemotion`. While it records only the swing, eight large squares and Stop are shown, and it reads 3.2 crossings behind, since a crossing is told
only once the next top is in. It stops by itself when the phone has been still for three crossings, swings under 6 degrees, or after 200 s. The recording is cut to 10 s before the swing and 3 s after, kept in the browser (`tangent.phoneSwing.v1`), and **Save** makes `phone-swing.json` of all of them: `{page, form: 1, swings: [{how, t, x, y, z}]}`, ms and degrees a second, no date and nothing of the
device. Nothing is sent. **Open** takes such a file. Then it plays, with the byte page's pace and wait to choose, the wrong bits struck through and a column a crossing below. Where there is no phone, one is made: 1 m of string, let go from 70 degrees.
`work()` in the page and `Swing` in `runs/swb/run7.py` are one method written twice, and agree to 10⁻¹¹ ms on three made recordings: change them together. Whether a browser is fine enough was asked first (`run7.py gate`, `run7_made.txt`): from 45 degrees up on nearly all sensors, below that on some. Run 7's three predictions, their sizing and kills were written before any phone was swung. Params `pace` (last, sides, change), `waits` (kept, even), `from`, `go=0`; hook
`window.__phone` (`work`, `load`, `record(true)` with `take` and `follow` to feed it, `finish`, `pick`, `eight`). Tried with made motion events in real time by both routes, with motion refused, with no sensor, with a bad file, at 1000 and 390 px, light and dark. Not on a real phone, and `npm test` was not run. No text on it, no ruling, and nothing in the paper changed.

*`on-its-side.html`, turned on its side (25 Dec 2026, Tom, asked whether to build a demo where one name, a or b, is preferred: "yes").* `plans/claim-demos.md`, section 14, for the first page's "No member is preferred" (§2, "Its thumb is 1"; R1761, R1830), beside `tipping.html`'s two beams. The visitor's own screen (its shape from `screen.width` and `screen.height`, or a sheet of paper, a square, or any shape by dragging
its corner) stands in a corner, a how wide and b how high, and is turned on its side, where the two change names. Beside it is the relation space laid straight twice, standing and turned, each cut joined to its fellow: upright with one a as one b, leaning with one a as two b, where the screen is in one place standing and another on its side. Below, every way to count from ¼ to 4 at ten K, each square filled by the share of shapes told alike; full
at one a as one b alone, at every K. The K places laid by a thumb stay alike under its own step; what goes is that a change of names changes nothing. Params `count` (0.25 to 4), `K` (2 to 8, 10, 12, 16), `shape` (screen, paper, square), `s` (b/a, 0.05 to 20), `side=1`, `go=0`; hook `window.__side` (`state`, `at`, `alike`, `share`, `cut`, `own`, `turnTo`, `run`). `runs/on-its-side/check.py` (output `check.txt`, and `share.json`, which the page is held against). No text on it, no ruling, and nothing in the paper changed.

*Essay 69, Which lights went out (26 Dec 2026, Tom: "yes, write the essay on what breaking each claim taught").* `papers/essays/69-which-lights-went-out.md`, on `essays.html` and in the essays' README. What the buttons of `plans/claim-demos.md` taught. New for it, `runs/read-alone/breaks.py` (output `breaks.txt`): five breaks of a pair, two buckets, a preferred name, a preferred place, a wave of 8 and the join cut, each held against the same six claims. None breaks one claim alone.
A preferred place and a preferred name come apart in a pair. The nexus stands in four of the five; the K places, tried at every K, fail under each of the four wrong laws, and at K = 2 three of those pass. The join cut breaks "no place is preferred" too, by its two ends, which the plan's table now says. No ruling. The table is in the paper since the same day (Tom: "yes, add the table of breaks to section 3"): §3 "What breaks with what", C3.18.

*One place preferred: `any-centre.html` (25 Dec 2026, Tom, asked whether to add a rule to the page with one place preferred: "yes, add the preferred place to Any centre").* `plans/claim-demos.md`, section 13. A third rule beside the relation and the two buckets: the places near the nexus have more of the weight, 1 + cos 2π(p − ¼) of the even one, which is the read's own density squared, told from the nexus. No recombination of a and b takes that place to another and keeps the weight, which the buckets do have.
The peak then stops half way back from the centre to that place, its height changes as the centre moves, the K slots are not one width on the ring, and they do not end at what lies across. `?rule=place` opens it, `?play=1` with the centre going round. The list on `demos.html` has no "nothing yet" left: every claim of the first page opens working and broken but the paint's, which nothing breaks. Checks in `runs/read-alone/preferred.py` (output `preferred.txt`). No ruling, and nothing in the paper changed.

*Three more parts to take away: `tipping.html`, `plank.html`, `join.html` (25 Dec 2026, Tom, asked whether to add a button for each of the three first-page claims that had a demo and nothing to take away: "yes").* `plans/claim-demos.md`, section 12. On `tipping.html` the lower pair's names can be swapped, the piles left where they are, and its record is the upper beam's move for move; count one a as two b and the two part, equal piles resting at 1/3 and 2/3 and neither at the middle.
The record's tiles now point to the side that was down, and each beam has a chord in its own names. On `plank.html` what acts on a pair can act twice as hard on one of the two (more pull on a, or a's gas twice as hot): the thumb rests at b/(2a + b) and off the gold, at any size. Arrows show how hard it acts on one of each. On `join.html` the join can be cut: K things are laid, and the next is drawn pale past the last place, with nowhere to go.
Each opens as asked from its card (`?count=2&swap=1`, `?acts=2&by=tube`, `?join=cut`), and each has a hook (`window.__tip`, `window.__plank`, `window.__join`). Checks in `runs/read-alone/unequal.py` (output `unequal.txt`). Three of the four rows that said "nothing yet" in the list of claims (the entry below, merged while this was made) open broken now; that no place is preferred is the one left. No ruling, and nothing in the paper changed.

*`how-high.html`, how high does it bounce? (30 Dec 2026, Tom: "yes, build the bouncing ball demo").*
`plans/physics-demos.md`, section 7; *Reads and Writes in Physics* §4.1. Two balls, one a quarter of the other in every
way, bouncing beside a tape, and a film of each in which they look the same. Two ways to how high each bounces: the
tape; or its ticks from bounce to bounce, the fall laid end to end tick by tick, 1, 3, 5, 7 of how far a thing falls in
its first tick, which is carried in. On the Moon with the Earth's pull carried in the ticks say six times too high; the
small one's film slowed to half is the large one's, and says four times. Under them how each looks as the ticks go, and
every height against its ticks. `?high=`, 1 to 9 lengths of the tape; `?place=earth|moon|known`; `?film=true|slow`;
`?t=`, the tick; `?play=0`. `window.__bounce` (`state`, `ticks`, `told`, `tall`, `right`, `share`, `falls`, `draw`). It
links to the physics paper.

*`average-first.html`, which do you average? (30 Dec 2026, Tom, asked whether to build the averaging demo: "yes").*
`plans/physics-demos.md`, section 6; *Reads and Writes in Physics* §7.2. A lighthouse straight out from one place on the
shore, sighted many times from another, each sighting slipping a little on a board. Two ways to its distance: take one
sighting from them all and turn it over once, or turn each over and take one distance. By the average they part, the
more the larger the slip, and the second does not settle; by the middle one they are the same, the lines that never meet
put in order past the far end. Under them each way's answer as the sightings go on, 1 to 3,001, and at every size of
slip over a hundred goes. `?take=average|middle`; `?lost=kept|out`; `?scope=true|off` (every sighting 0.12 over);
`?slip=`, 0 to 1, a share of the true reading; `?n=`, 1 to 1001, odd; `?far=`, 1.5 to 4.5; `?seed=`. `window.__sights`
(`state`, `bell`, `sight`, `both`, `right`, `mean`, `mid`, `midFar`, `sights`, `goes`, `xOf`). It links to the physics
paper.

*`bad-link.html`, which card is wrong? (30 Dec 2026, Tom: "yes, build the bad link demo").* `plans/physics-demos.md`,
section 5; *Reads and Writes in Physics* §7.3 (CHN, LTR). Three, four or five sticks, and a card to every two that says
how many times as long the one is as the other; a card pressed is told too long, then too short, then right. Two ways to
the wrong one, from the cards alone: in one unit, the lengths that suit all the cards best (least squares on how many
times off) and the one card that, put right, suits every other; by loops of three, a stick against what it comes back
as. One card wrong is named with four or five sticks and never with three. With four, two wrong cards that agree make
both ways name a good one; a stick's cards all wrong alike close every loop. Under them every one card and every two
wrong, with three sticks, four and five. `?sticks=4|3|5`; `?wrong=one|two|agree|stick|none`; `?cards=1,0,-1,…` in the
order of `cards(n)`; `?by=`, 1.1 to 2. `window.__cards` (`state`, `cards`, `loops`, `kinds`, `says`, `byUnit`, `byLoop`,
`verdict`, `mix`, `place`, `LEN`). It links to the physics paper.

*`middle-ball.html`, a ball in the middle (30 Dec 2026, Tom: "yes, build the middle ball demo").*
`plans/physics-demos.md`, section 4; *Reads and Writes in Physics* §6.5, known since Huygens. A ball rolls at a middle
one, which hits a last one, and a bar shows what each has of what the first came with. Two ways to what the last ends
with: by the masses, every hit followed, mass by speed and energy kept; by the ratio alone, two balls as parts a and b
of one whole square, four a-by-b pieces laid round it that go over and a hole that is kept, the shares multiplied. The
middle ball can be taken away, made much lighter than both, when it rattles between them and the shares multiplied are
wrong, or the balls made of clay, when both ways are. Under them 21 sizes of middle ball by 11 of last. A ball is pulled
up to make it larger. `?mid=` and `?last=`, masses against the first's, 1/32 to 32; `?middle=away`; `?balls=clay`;
`?play=1`. `window.__balls` (`state`, `balls`, `roll`, `byMass`, `byRatio`, `passes`, `ok`, `helps`, `cell`, `over`,
`N`, `C`); `roll` follows the balls hit after hit. It links to the physics paper.

*`third-glass.html`, a third glass (30 Dec 2026, Tom, asked whether to build the polarizer demo: "yes").*
`plans/physics-demos.md`, section 3; *Reads and Writes in Physics* §8.1 and §8.4, Malus's law (1809). Two dark glasses
with lines across them overlap on a lit panel, and a small third lies between, on top, underneath or nowhere; each
overlap is as bright as what gets through it. Two ways to how much gets through: by the turn, the cosine squared; by how
the lines stand, along and across, a² over a² + b², with no angle. Light can be made to leave a glass as it came, only
sifted, and then no third glass lets any through. Under them 24 ways to lay the third by 13 to lay the last. A glass is
turned by dragging it, and is held as a pair. `?third=between|top|under|out`; `?light=along|sifted`; `?first=`, `?mid=`,
`?last=` as pairs, `1,1` half way; `?play=1` turns the third. `window.__glass` (`state`, `order`, `through`, `byTurn`,
`byLines`, `told`, `ok`, `cell`, `more`, `way`, `R`, `C`); `through` carries the light itself and uses neither way. It
links to the physics paper.

*`buried-pipe.html`, how deep is the pipe? (30 Dec 2026, Tom, offered a buried pipe with both ways side by side:
"yes").* `plans/physics-demos.md`, section 2; *Reads and Writes in Physics* §6.4.3 and §6.4.4. Weights on springs hang
in a row over the ground, higher over an empty pipe. Two ways to its depth: from the two places where the lift is half
its most, one down for one along, the lines meeting at the pipe; and by how much the weights are lifted, with the pipe's
size, how heavy the ground is and G. A second pipe of three tenths the mass beside it, the second taken out, or a round
tank in the pipe's place; the ground's weight guessed; under them 21 depths by 11 guesses, each told both ways. The
pipes are dragged. `?what=pipe|two|out|tank`; `?x=` −6 to 6, `?deep=` 2 to 7, `?x2=`, `?deep2=` 1.2 to 7, in steps;
`?size=` 0.6 to 1.3; `?ground=` 0.5 to 1.5, what it is told as over what it is. `window.__pipe` (`state`, `pull`,
`shape`, `width`, `amount`, `ok`, `cell`, `R`, `C`). It links to the physics paper.

*`two-looks.html`, when will it get here? (30 Dec 2026, Tom: "physics paper needs demos").* `plans/physics-demos.md`,
section 1; the first demo made for *Reads and Writes in Physics*, §4.1's time to contact (Lee 1976). A train comes at a
camera that keeps how large it looks at each tick; under it a toy a third as large, as far off and as fast, whose looks
are the same. Under them the two ways to when it comes, a piece a tick: how large it looked, cut into pieces of what it
has grown since, and how far off it is by a tape, cut into pieces of how far it came (the second way added the same day,
Tom: "the physics is classical, we just show that it can be there are more than one way to get there."); under that ten
sizes by twenty-two distances. `?go=steady|brakes|faster`; `?by=looks|one|angle`; `?size=` 0.5 to 4 (half its height),
`?far=` 8 to 40, `?pace=` 2 to 6 a tick, `?t=` ticks gone, 1 at the second look; `?play=1`. `window.__looks` (`state`,
`at`, `look`, `tell`, `told`, `taped`, `comes`, `right`, `cell`, `last`, `R`, `C`). It links to the physics paper.

*`hanging-mobile.html`, a hanging mobile (30 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section 74;
§2's "Packaging is a way of writing" (C2.15, R1762, R1763). Four things on three rods, two to a rod, each dragged down
to be heavier. Under it each one's share, and what the places of the three hooks alone tell of it; under that all 15
ways to hang the four. `?hooks=level|middle|lost`; `?lost=` 1 to 3, which rod's place is not known, the outermost first
(or press a hook); `?way=` 1 to 15; `?a=`, `?b=`, `?c=`, `?d=` 0.6 to 9. `window.__mobile` (`state`, `WAYS`, `places`,
`back`, `told`, `share`, `right`, `spots`). `runs/nested-pairs/mobile.py` has it in fractions. No text on it.

*`fence-corner.html`, a fence across a corner (30 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`,
section 73; §2's "On shares the density is mild" (C2.36). A lamp stands where two walls meet square and a fence runs
from the one to the other, its ends to drag along their walls; the lamp's lines cut it into K pieces. Under it the fence
laid flat, its longest piece, and its shortest set down twice; under that every K from 2 to 32. `?marks=turn|doubling`;
`?fence=across|square`; `?pieces=` 2 to 32; `?along=` and `?up=` 0.35 to 1.09, how far off the two ends are.
`window.__fence` (`state`, `spread`, `widths`, `slope`). `runs/shares-mild/fence.py` works the numbers out again. No
text on it.

*`how-many-cuts.html`, how many cuts? (30 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section 72;
§5's "What a row takes" (C5.28, R1834). A strip of paper with a star is cut into K alike and the piece with the star
kept, up to 8 times by 2, 5 by 3 and 4 by 4. What is found after: the piece, laid out K at a time until it is a whole
strip; or a card of which piece was kept last; or the piece with no whole strip to stop at. Twelve boxes say which
numbers of cuts fit it, and every place for the star by every number is under them. `?kept=piece|last|alone`;
`?pieces=2|3|4`; `?cuts=`; `?star=` 0 to 1; `?go=0`. `window.__cuts` (`state`, `marks`, `place`, `goings`, `fits`,
`MOST`). `runs/row-and-mark/check.py` is the paper's own run. No text on it.

*`shelf-every-size.html`, a shelf for every size (30 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`,
section 71; §8's "Something to read in every doubling" (C8.4). Things of 8, 16 or 40 sizes, each twice the last, given
room in a cupboard by the density at 2^k thumbs, 2/(2^k + 2^−k), the size in the middle being the thumb; or alike; or to
the nearest five. The cupboard, to drag, with a post at five of the widest shelf; its length as sizes are added; each
size's room by halvings; and every size of the forty in the middle in turn. `?shared=read|alike|near`; `?sizes=8|16|40`;
`?middle=` the power of two, in millimetres; `?go=0`. `window.__shelf` (`state`, `shelves`, `room`, `total`, `SPAN`,
`ROOM`). No text on it.

*`ball-under-cups.html`, a ball under cups (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section
70; §5's "How many places to a side" (C5.94). The first page's write with J cups to each side of home and the next cups
F times as wide as its step; a ball past the end cup is taken as under it. The table, the ball to drag; the last forty
reads; how far off home is and how wide the cups are, by halvings; and J of 1 to 8 by fifteen widths, each run on 60
balls of 400 moves. `?cups=` 1 to 8; `?wide=` 0.125 to 1.875; `?ball=still`; `?go=0`. `window.__cups` (`state`, `find`,
`next`, `follow`, `once`, `again`, `cells`, `FIRST`). `runs/side-by-side/check.py` is the paper's own run. No text on
it.

*`sticky-compass.html`, a compass that sticks (29 Dec 2026, Tom, offered a sticky compass needle for this passage:
"Build compass demo").* `plans/claim-demos.md`, section 69; §15a's "A home that is drawn" (C5.25, R1833). A needle drawn
to a magnet by a push that goes as ab/(a² + b²), its pivot free or sticking by a hold that leaves 4 or 16 like places
right round, in oil or with nothing to slow it, knocked about or not. The compass, magnet and needle both to drag; the
slope that is left, by halvings; and every start right round. `?sticks=` 0, 8 or 2, the K of the hold; `?slows=nothing`;
`?knocks=1`; `?from=` degrees; `?go=0`. `window.__compass` (`state`, `step`, `run`, `release`, `HOLD`, `PACE`, `KNOCK`,
`counts`). `runs/next-home/check.py` is the paper's own run. No text on it.

*`sand-ripples.html`, ripples in sand (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section 68;
§15a's "Ripples under a wave" (C5.44, R1855). Sand under a wave, its hollows as wide as a fixed part of the water's
stroke, with a shell on it. The stroke is the wave's, or is home's last step, home going to the middle of the hollow the
shell is in; and the hollows follow the stroke or stay as wide. The scene; every stroke against every width, by
doublings, with the band the sand holds in; and stroke after stroke, the shell's hollow. `?a=` the stroke, 24 to 420;
`?shell=` 40 to 680; `?stroke=home`; `?width=same`; `?go=0`. `window.__sand` (`state`, `read`, `wave`, `start`, `draw`,
`fits`, `LO`, `NEW`, `HI`, `GRAIN`). `runs/step-wide/check.py` is the paper's own run. No text on it.

*`same-tap.html`, the same tap again (29 Dec 2026, Tom, after the leaning stack: "proceed").* `plans/claim-demos.md`,
section 67; §5's "A turn gone through again" (C5.23, R1832). A wheel turned by the same tap, looked at from the start
again after 1, K, K² … taps, each look keeping only which of 2K parts of the rim its mark is in. The wheel with the
place that is left for one tap; each look; each place inside the one before; and every tap there could be. `?t=` one
tap, in rounds; `?k=` 2, 3 or 6; `?waits=same`; `?alike=0`; `?start=0`; `?go=0`. `window.__tap` (`state`, `looks`,
`draw`, `LOOKS`, `SLIP`). `runs/stretch/check.py` is the paper's own run. No text on it.

*`leaning-stack.html`, a leaning stack (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section 66;
§15a's "A step that grows" (C5.48, R1859). A stack of pads whose joints stick, weakly to strongly, pushed at its top by
weights, one a turn moved to the side a ring is on. Under it the ring and the top turn by turn; every step; the top
against the push, Rayleigh's loops; and for moves from a quarter of the first step to 256 of them how far off the top
is, against a step always the same. `?rub=0`, `?kept=0`, `?go=0`. `window.__stack` (`state`, `run`, `sticky`, `off`,
`every`, `draw`, `FIRST`). `runs/growing-step/check.py` is the paper's own run. No text on it.

*`marble-elastic.html`, a marble on an elastic (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`,
section 65; §15a's "What gives way" (C5.63, R1862). A marble in a grooved card, tied by an elastic to a hand; it holds
until the hand is G grooves off and then goes to the next. Under it the way the hand went and the same way at one pace
with its stops left out, each with its list, green where the two agree and violet where not; and for every reach from a
half to two, what it costs for a hand that goes by chance, and how many goings undo the one before. `?reach=` 0.51 to 2;
`?shaken=1`; `?go=0`. `window.__elastic` (`state`, `run`, `evenly`, `hand`, `shared`, `walk`, `deep`, `reachOf`, `lies`,
`cost`, `draw`, `long`). `runs/gives-way/check.py` is the paper's own run. No text on it.
Since 30 Dec 2026 (Tom: "yes, add it to the demo") the hand can be held still (THE HAND HELD STILL; §15a's "Hollows
that are shaken", C5.95): the goings of a shaken marble, in their order and with no times, place the hand, a band over
the card and the same band by the number of goings in `#told`, which stands where the two ways were. `?still=1`; `?x=`
0 to 8; `?shaken=2` is shaken hard. `hold`, `sides`, `bands`, `SHAKE` on the hook. The knocks are the card's own, not
the paper's.

*`leaf-stream.html`, a leaf on a stream that forks (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`,
section 64; the picture in §15a's "A ridge" (C5.30, R1835). A stream drawn as wide as its flow, forking five times into
32 mouths, and a leaf let go anywhere across it. Under it each branch the leaf was in, drawn as wide as the first
stream; the piece of the first stream the turns tell; every start against ten forks; and every start against the place
told. Green where the piece told holds the start, violet where it does not. `?stirred=` 0, 0.01 or 0.1, the spread of
the knock before each fork in widths of the branch; `?forks=` even, third or mistold; `?at=` 0 to 1; `?go=0`.
`window.__leaf` (`state`, `float`, `draw`, `D`, `DEEP`). `runs/ridge/check.py`, its sixth part, is the paper's own run.
No text on it.

*`on-a-hilltop.html`, a ball on a hilltop (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section
63; §15a's "A ridge" (C5.29, R1835). A round hill from above with 2, 4 or 8 hollows evenly about it, a ridge between
each two, and a wind the same all over it. The ball is let go just on top, a little off, or knocked, and is green where
it ends in the hollow the wind blows to and violet where it does not. Under it every way the wind can blow by the hollow
the ball ends in, and how often it is the right one for every way to miss the top, against chance. The hollows begin at
`TOP`, inside which the hill is round and the knocks are given. `?hollows=` 2, 4 or 8, from 4; `?wind=` 0.0001, 0.001 or
0.01; `?how=` top, off or knock; `?by=` 0.01 to 30, how far off against how far the wind would move it; `?to=` 0 to 359,
the way it blows; `?go=0`. `window.__hill` (`state`, `fall`, `share`, `slot`, `draw`, `long`). `runs/ridge/check.py` is
the paper's own run. No text on it.

*`folded-card.html`, a marble in a folded card (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`,
section 62; §15a's "A fall toward a sheet" (C5.54, R1865). A marble on one of two slopes that are as steep all the way,
so its pull tells the side of the fold and not how far, and felt in the fold that takes a share of its speed against the
card. The card rests, goes on evenly or is shoved about, a new speed by chance at each beat; or it is a round bowl,
whose pull grows with the distance. Under it the ways of the fold and of the marble, the first way down in four even
waits as blocks, and every share the felt can leave. Each piece is worked out in one go from one passage to the next
(`run`, `on`, `until`). `?left=` 0 to 100, the speed left, from 50; `?card=` rest, even or shoved; `?shape=bowl`;
`?from=` −100 to 100; `?go=0`. `window.__fold` (`state`, `run`, `at`, `steps`, `draw`). `runs/folded-card/jumps.py`
holds its shoved card against `runs/two-parts/check.py`'s. No text on it.

*`up-and-down.html`, up by half, down by half (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`,
section 61; §2's "Comparing is the ratio told from the nexus" (C2.39). An amount in blue goes to another in red, and the
same change is made the other way, ten steps in all, green where it is home and violet where it is not. The change is
told against what was there, (b − a)/a, or against the two together, (b − a)/(a + b), which is the ratio told with home
at the nexus. Under it the two as one whole, and the two changed over, with how large the change is told to be from the
gold, and every change from a tenth to ten times by what there and back leaves. `?to=` 10 to 1000, from 100; `?by=both`;
`?n=` 0 to 10 steps; `?go=0`. `window.__updown` (`state`, `run`, `back`, `draw`). `nexus-home.html` is the read with
that home. No text on it.

*`how-heavy.html`, how heavy is it (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section 60; §5's
"What no range costs" (C5.33). A beam with a known weight at one end, blue, and a thing at the other, red. At each look
the pivot is set at the middle of the places still open, by the read's weight, and the beam tips one way; gold is where
the two would be equal. Or a scale that ends at 10, 100 or 1,000 kg, halved evenly. Under it what weights are still open
after each look, and every weight from a third of a gram to 300 tonnes by how many looks it takes, the columns counted
and the line the formula, violet where the scale never tells. Press or drag either for a thing of another weight.
`?thing=` kilograms; `?known=` egg, brick, car; `?top=` 10, 100, 1000; `?part=100`; `?look=`; `?go=0`. `window.__heavy`
(`state`, `open`, `need`, `cost`, `draw`). `no-end.html` is the slider with no largest amount; this is what that costs.
No text on it.

*`with-a-stick.html`, measured with a stick (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section
59; §11's "One length counted makes the rationals; two lengths make square roots; a limit makes the transcendentals"
(C11.8). A plank, the brace of a gate or a wheel rolled once, its size to drag, and against it one stick cut into n
parts and counted, two such counts set square, or halves of halves laid on. The two ends under seven glasses, each ten
times the last; every cut, 1 to 60 or 1 to 20 halvings, by how close it comes; and the three things against the three
ways, green where it comes out, dashed where only without end, violet where never. Whether it comes out is told in whole
numbers. `?thing=` plank, gate, wheel; `?way=` one, two, on; `?plank=` twelfths of a stick, 12 to 60; `?gate=4x3`;
`?wheel=` halves of a stick wide, 1 to 3; `?n=`; `?go=0`. `window.__stick` (`state`, `near`, `ever`, `long`, `draw`,
`count`). No text on it.

*`enlarged.html`, enlarged and brought back (29 Dec 2026, Tom: "build the next demo").* `plans/claim-demos.md`, section
58; §1's "The thumb, assigned and unassigned" (C4.60, R1963) and §6's "B = A and B*". Four squares. A sheet a wide in
blue and b high in red, a + b = 1, its edges laid end to end under it, to draw on and to cut to another shape. The sheet
enlarged, its far corner to drag: with one value for both the corner runs along one line, with one for each it goes
anywhere. What the enlarged one alone gives back, a as h/(h + v), framed green or violet. And every value for a against
every value for b, to press. A sun in the picture can be known to be round, which tells V/H and puts every case right:
that is the bridge. `?way=each`; `?wide=` and `?high=` 1 to 4; `?cut=` a's share, .2 to .8; `?sun=round`; `?go=0`.
`window.__enl` (`state`, `had`, `right`, `set`, `draw`). No text on it.

*The older demos looked over against the new rulings (29 Dec 2026, Tom: "update the old demos if needed").* The cards of the paper's demos were read against R1938 to R1963, and the section names they quote were looked for in the paper: all are there. No figure had to change. How a and b stand, the density, the places' edges and the handover are the same whoever lays the K places (R1955). What had fallen behind was words.
- *Text on four pages.* `read-write.html`, `browse-cycle.html`, `byte-synthesis.html` and `pool-cycle.html`, made 11 to 18 December, still had 100 to 1,800 words each, in the words of then (a reader, the sweep, the corner, "one read writes one bit"). A page that shows the cycle carries no text (21 Dec 2026), so it is off: the paragraphs, headings, readouts, the table of costs and the words on the canvases. A link to the paper and a name for each figure, for a screen reader, are put in. The bits stay. The code is as it was, readouts written into elements that are not shown, because KSW, TRV, LBR and BRS load `browse-cycle.html` and run it. What the pages said is in the entries below, in §5 and §15, and in git.
- *`browse-cycle.html`* is titled *The read–write cycle, on a stream with no end*, "browse" being out of our prose (R1953). Its address is kept.
- *Cards.* Those of the four pages are written again, and say which colour is which. A line at the top of the claims says that a card which gives a read K places speaks as the first page does, and that the places are the write's (R1955). Seven cards that gave a read a write's work are put right, and `two-toolbars.html`'s no longer has the arctangent and the Cauchy browse.
The older pages of the geometry are left in the words of then, as their part of the list says. Looked at in a browser, `browse-cycle.html` at a phone's width too: no errors, and the two routes and the two ways to a slot agree as before. No ruling, and nothing in the paper changed.

*`demos.html`, each claim opened working and broken (25 Dec 2026, Tom, asked whether to list the claims in the first page's order, "each with a link that opens it working and one that opens it broken": "yes, list the claim demos in the paper's order").* The order was already there (the entry below). The list at the top is a table now, a row a claim: its name, which goes to
its cards; a link that opens a demo of it as the paper says it; and one that opens it with a part taken away, named by what is taken. 21 rows, four put in, nine that follow and eight further in ("What keeping a place is for" has its own, going to `keep-place.html`'s card). 15 of them can be broken, one in two ways. Four say "nothing yet", that no place is preferred, that no member is, the
nexus and the ring. The paint says no paint breaks it, and N is asked by the array beside the bar on the page itself. `any-centre.html` takes `rule=buckets` for it. The plan had the two buckets as what breaks "No place is preferred"; they look the same from every centre too (§3), so they are put beside the density, which they do break, and the plan's table says so. No ruling, and nothing in the paper changed.

*`demos.html`, the paper's demos in the order of its claims (25 Dec 2026, Tom, asked whether to put them so: "yes, put the demos in order by claim").* The list went page by page, the newest somewhere in the middle. Now the 32 demos of *Reads and Writes* come first, each once, under the claim it shows: the four things put in, the nine that follow on
the first page, and seven further in, by section. Each claim has its name, a line in the paper's words and its sections, and a list at the top goes to each. A page that shows a second claim is linked there and not repeated; "One density and no other" has no card of its own, only links to `swing.html` and `any-centre.html`. After them come the world and the lab, the
older pages of the geometry, all made before 14 December and in the words of then, the physics correspondence and the sketches, in the order they had. The cards are as they were but one: `byte-synthesis.html`'s said "One read writes one bit" and now says "One read at K = 2 leaves one bit" (R1821). Where a claim's demo goes and what each takes away is in `plans/claim-demos.md`.
Every card's id is kept, so links to them still land. No script, as before; no ruling, and nothing in the paper changed.

*`handover.html`, a place laid over the whole (25 Dec 2026, Tom: "continue making demos for the harder to understand claims and concepts of the papers.", then, asked of this one by name, "yes, make the handover demo").* `plans/claim-demos.md`, section 11. The handover (§5, R1831, R1832, R1836), by the picture the paper has for it, "as a minute hand
lays each hour over the whole dial". The thing is where an hour hand stands. A read leaves which of K places round the dial it is in, and the place kept opens like a fan until it is the whole of the next dial, its hand going with it. At K = 12 the second dial's hand is the minute hand. All of them are laid on one clock, set to the visitor's own time, and any hand can be drawn round to set the others.
Below, every time round the dial at once, as high as the reads tell it rightly, in bits. To take away: the stretch, the last place carried to the next read at its own size and home put at its middle, which tells one bit more and then nothing; or all the places kept and home at the middle of what they leave, a bit a read, which at K = 2 is the handover's own record. And that the hand holds
still: let it go at a clock's pace and each dial goes K times as fast as the last, so that at K = 12 the places kept hold for half an hour, 2½ minutes, 12½ seconds, one second, on the mean, and one the hand has left is drawn empty. The K places are counted from one horizon through home to the other. No text on it, no ruling, nothing in the paper changed. Params `K` (2, 4, 6, 10, 12),
`way` (lay, last, all), `t` (h:mm), `n` (0 to 6 reads), `going=1`, `go=0`; hook `window.__handover`.

*`swing.html`, places cut another way (25 Dec 2026, Tom, asked whether to build it next: "yes").* The third of the five in `plans/claim-demos.md`, for the second thing put in, K places alike. "Places cut even by"
has four choices: the **step**, as it was; the **path**, places as long as one another on it; the **share**, b's part of a + b going up by as much in each (the two buckets); and a **wave**, the read's own law with a wave laid
on it, 1 + cos(2πmp)/2 with p once round from home to home. At m = 8 it is the paper's own example of one K only, right at K = 2, 4 and 8 and wrong at 3, 5 and 16. Under the swing a bar says how long it is in
each place, against a line for an even share; under that, every K from 2 to 32 for each cut and for every wave from 1 to 16, a dark square where the times are level. By the step every square is dark; by the path none is;
by the share K = 2 alone; and a wave of m is dark where K goes into m and nowhere else, so its row ends at m. A press on a square takes that cut and K, and the arrow keys do. The swing goes round at one pace,
which is put in, and it stands in for the step: no evidence for it (R1695). The least fisheye is for the step's cut alone, and the cut is not there while home follows the swing. The single vantage now
comes under the two new figures. `runs/cut-places/check.py`. Params `cut=path|share|wave`, `wave` (1 to 16), and `K` now any from 2 to 32; hook `window.__swing` adds `setCut`, `take`, `edges`, `every`. No text on
it, no ruling, and nothing in the paper was changed.

*`prime-turn.html` and `count-facings.html`, two more of the harder claims (25 Dec 2026, Tom: "continue making demos for the harder to understand claims and concepts of the papers.", then, asked of these two by name, "yes").* `plans/claim-demos.md`, sections 8 and 9. No text on either, no ruling, nothing in the paper changed.
**`prime-turn.html`, which primes turn a quarter** (R1776, on R1775, R1777, R1781). A counter in every row of a board, each x squares on from the last, counted round after p. Turned a quarter round home they all land in the holes they left only where x·x = −1 at p. The cell of the pattern always holds p squares, and is a square itself only then, its side a across and b up.
Beside it the p − 1 steps in one ring: two strides have to end half way round, so there has to be a place a quarter of the way round, and there is only where 4 divides p − 1. Below, every step of every prime to 61, with its one relation or none. Turn twice and any pattern comes back. Params `p` (2 to 61), `x`, `turn` (quarters turned), `go=0`; hook `window.__quarter`.
**`count-facings.html`, kept reads tell the count** (R1807, on R1764, R1808, R1817). Six reads of one thing, a dial each, dark where a read could still fall given the reads kept. With n facings n − 1 dials can be put where you like, and then the rest are told; a thing of 20 is never told in six. Inside, the members, which no read has, and a way of packaging them: package them another way and no dial moves. Below, every count against none to five
reads kept, a staircase. To take away: that the reads are kept (only the last), and a large K. The homes were picked among 240 draws so that no two of the six reads are nearly one; "Elsewhere" takes them as they come. Params `n` (2 to 6, 20), `K` (2 to 64), `kept` (0 to 6), `reads=last`, `homes`, `go=0`; hook `window.__count`.

*`follow.html`, as wide as the step (27 Dec 2026, R1898).* The page opens with the next places as wide as home's last
step, as the first page now has it, and half as wide is the second choice. K is the least whole number that is large
enough and not the nearest, so the figure of seventeen widths breaks at twice the step, where the paper's line is, and
not from 1.625 on. `swing.html` keeps its places half as wide, the narrower case, by which K comes to about the reads
in a crossing.

*`follow.html`, the write broken (25 Dec 2026, Tom, asked whether to build it next: "yes").* The second of the five in `plans/claim-demos.md`, for the third thing put in, whose clause is that the
next read's places are no wider than the step home has just taken (R1862). The page had the half alone. Now the places can be half as wide as that step, as wide, or twice as wide. As wide still closes in, more slowly.
At twice K never grows again, and home goes to and fro by half a place about a thing that never moves. Under the rings a figure tries seventeen widths at once, from a quarter of the step to two and a quarter, over 24 reads of the thing
chosen: a square is as full as home is near the thing, twelve halvings filling it, and a press on a row takes its width. It breaks between 1.5 and 1.625 and not at 2, since K is the nearest whole number (the paper's
1.6). On a ring K is 2 at the least, so home is not seen to run away without end: K falls, to 2 once a move is large enough, and never grows. The buttons that hid either ring are gone. On a phone the ring comes first, then the controls. `runs/write-broken/check.py` has the still
thing's figure in whole fractions. Params as before and `wide` (0.25 to 2.25 by eighths); hook `window.__follow` has `setWidth`, `setThing`, `every`. No text on it, no ruling, and nothing in the paper was changed.

*`steps-to-come.html`, the steps still to come (25 Dec 2026, Tom: "continue making demos for the harder to understand claims and concepts of the papers.").* The quantization loss, which no page showed by itself (R1804, R1853; the fourth in
`plans/claim-demos.md`). A thing stands on a ring cut into 2K places, and each read cuts the place kept in the middle. Three figures of the one number. On the ring a straight line lies across each place, and the dark gap between the lines and the ring is the loss: the lines
together against the ring, squared, is what is held. At the side the whole is a bar, what is left of it is drawn out to full width under it, and so on down: each read brings about three quarters of what was left, and the picture is the same however far
down. Below, home's steps in the half the thing is in, those still to come pale. To take away: the cut in the middle; at a third or a tenth a read is less than a bit, and a third or nearly three quarters is left each time. The plan had two reads and how many more looks the coarse one needs, 1.23 times at
K = 2; that cannot be seen at a glance, so it was not made. The product of cos² is checked in `runs/halvings/check.py`. Params `K` (1 to 64, by doublings), `cut` (third, tenth), `at` (0 to 1, once round from the top), `go=0`; hook `window.__steps`. No text on it, no ruling, nothing in the paper changed.

*`keep-place.html`, `reads-cross.html` and `many-rings.html`, three of the harder claims (25 Dec 2026, Tom: "continue making demos for the harder to understand claims and concepts of the papers.").* Each takes one claim
that is hard to see from the words, puts something of yours in, and has one part of the claim to take away. `plans/claim-demos.md` has what each shows and does not. No text on them, no ruling, nothing in the paper changed.
`keep-place.html`, a place kept, an amount kept (R1867): twenty-five needles set to point at a spot you press, twice over, once with clicks round them (2K places right round) and once without, and the same knocks given to both. With clicks
each goes back to the middle of its place after a knock, so it still points at the spot after 65,536 of them if each is no more than half a place; without, it has wandered off in some hundreds. The line under them has how much is still told, (the mean of cos of
how far off) squared, against the number of knocks: with clicks it starts a little down, by the quantization loss, and stays there. The squares have twelve sizes of knock by nine numbers of them. To take away: putting back at every knock; knocks all small; few places. The numbers are worked from the
waves of a knock, and `runs/keep-place/check.py` has the same from the ring walked and from 40,000 needles. Params `K` (2, 4, 8, 16), `back` (1, 4, 16, 0), `knocks` (even, bell, rare), `size` (1 to 12), `n`, `at=x,y` (0 to 1), `go=0`; hook `window.__keep`.
`reads-cross.html`, two reads cross once (R1827, R1828, R1830; the plan's fifth): a, b and c at the corners of a triangle and two reads across it, each through two places to drag. Counted with none negative the reads end at the triangle's sides and need not cross, and of twelve reads 38 pairs of the 66 do. Counted on both sides of home each
runs on and comes home the other way, and all 66 cross, in one place each. Beside the flat drawing is the same as one vantage faces it, half a ball, its rim one place with the place opposite: two reads drawn alongside cross nowhere on the flat one and at a place like any other there. Two runners
leave the crossing and come home to it together. Bars give how much of a, b and c there is where they cross, up or down by the side of home. Params `count` (none, both), `reads=i,j` (0 to 11), `t`, `go=0`; hook `window.__cross`.
`many-rings.html`, one home, many rings (R1839): a spin's ways to stand on the known ball, home at the top, the place across at the foot, and two of them, each on its ring. Three bars: how each stands to home, and how the one stands to the other. Phase held, both are on one ring and the third bar is on one of two marks, where the turn puts it. Let go, the
first two do not move and the third goes anywhere between the marks. Under them the third bar for every phase, at five shares. Quantum mechanics is put in. Params `p`, `q` (each way's share of b), `phase`, `hold` (free, held), `go=0`; hook `window.__rings`.

*`read-back.html`, draw it, and read it back (25 Dec 2026, Tom: "yes, build the draw it and read it back demo").* The first of the five in `plans/claim-demos.md`, for
the fourth thing put in, that the 1 is a length, and for what no record tells (R1784, R1786, R1766). A line is drawn by finger or mouse, over two vantages, each with the other for its home, so
nothing outside the two is used. Each keeps, for every point, which of its 2K places right round the point is in. From those alone the drawing is had back beside it, in lengths between the two. Drag either
of the two, or let it run: it is moved, turned, resized or seen in a mirror, and read again there it leaves the very bits that were kept, shown under each. Move the two and not the drawing, and the bits that differ are struck
through. Give the length and one size is left; give it wrong and every distance is off by the one factor, the shape as it was: the lower figure has the distances between points together, on one straight line. At a small K
the drawing comes back rough. A place is found by halvings of a pair, with no angle. The plan had said "how each piece stands to the one before"; two vantages were taken instead, since they are the paper's own case.
`runs/read-back/check.py` has the count of what is left free, four, and how near a drawing comes back. Params `draw` (fish, boat), `K` (4, 8, 16, 64, 256), `length` (given, wrong), `wrong` (the factor), `mirror=1`, `moves=two`, `go=0`; hook
`window.__back`. No text on it, no ruling, and nothing in the paper was changed.

*`two-swings.html`, two swings make a swing, and `plans/claim-demos.md` (25 Dec 2026, Tom, of `swing-byte.html`: "this is a really good demo.   we need show
the claims of the paper with demos like this.").* The plan lists the paper's first page claim by claim, what page shows each, and whether that page can be made to
break when a part of the claim is taken away; five to make are named, in order. The page is the first made, before those five, for the first thing put in, which nothing
showed: mixture. Two swings alike a quarter of the way round apart, a share of each by the shared slider, the two parts laid end to end, and a third swing let go as their sum stood.
In proportion the sum stays on the third for good; with a real swing's pull it leaves by how wide it goes; with the cube's at once, at any width. Under them the twelve crossings
drawn out, and 17 shares by 12 crossings, each square as full as the sum is still on. A press on a row takes its share. The three are worked out once, by steps of a sixty-fourth of a crossing, and
`runs/two-swings/check.py` has the same numbers from elliptic functions. How a swing moves is paint, so it shows what mixture is and is no evidence that a read has it. Params `pull` (even, real, cube), `wide` (5 to 90), `b`, `t`, `go=0`;
hook `window.__two`. No text on it, no ruling, and nothing in the paper was changed.

*`swing-byte.html`, the swing first on a phone (25 Dec 2026, Tom: "fix the phone layout so the swing shows first").* At 640 pixels across or less
the swing and its slider come before the controls, which had filled the first screen; the number and Stop or Play share the controls' first row, so they
are in view with the swing; then a measured swing's whole recording, the eight sweeps, and the rest as they were. On a screen 390 by 844 the swing is at 96 to 325,
where it was at 635 to 865. Only the styles changed (`order`, in the page's one narrow rule), so the Tab key still meets the controls first; a wide screen is as it was.

*`swing-byte.html`, a made swing that is not perfect (25 Dec 2026, Tom: "return to the demo", then "yes, add all three to the byte
demo").* What the measured swings taught (SWB runs 2 to 6), to be put in by hand on the made one. **Home can be dragged** along the path, a
quarter of the width either way (arrow keys too; "Home in the middle" puts it back). The swing is then longer on one side of home than
on the other, and the byte goes wrong. **The pace told by side**, already there for the measured swings (the third thing asked for, a wait by how
long each side of home lasted the last time round), now goes for the made one too, and brings it back. **The swing can die down**, a
hundredth of its width a crossing, drawn out again at half its width, and part of the byte goes again. The path is painted from home,
as a measured swing's is, so the ring, the slider and the path agree. While the made swing is uneven the 256 squares are as full as a place comes
back right, and no byte begins until the crossings its pace is told by are behind it. Home is fixed on the measured swings, whose
crossings are all the page has. **Put right on the way:** since the slider went in the dark bars of the eight sweeps had been gone, the slider's name (`bar`)
having taken their function's; it is `part` now. Checked in the page: 256 of 256 with home in the middle, still or dying down, and
by side with home off to either side; 2 by the last crossing; 118 to 132 by side as it begins to die down with home off by 0.05, and 83 near half its
width; `runs/swing-byte/uneven.py` finds the same by SWB's own reader (256, 2, 132, 78.5). The measured swings' reads are what they were, 39,024 bytes alike to
the last place. Also dragging, keys, the slider with home off, a phone's width, and a run past the wrap at 4,096 crossings. A step of a drag
takes about 9 ms. Params `home` (−0.25 to 0.25), `dies=1`, and `pace` for the made swing too; hook adds `home`, `dies`, `made`. A demonstration, never
evidence; no text on it, no ruling, and nothing in the paper was changed. Account `plans/swing-byte.md`, "A made swing that is not perfect".

*`swing-byte.html`, a slider for a + b = 1 (25 Dec 2026, Tom: "show a linear slider that shows a+b=1").* Under the swing is the shared bar and divider (`DIVIDER.scroll`): blue as long as a is, red as long as b is, the two the
whole bar wherever the swing stands, all a at a top, all b at home, half and half over the gold mark at the nexus. The swing drives it over and back once a crossing. Taken hold of, or moved by the arrow keys, it puts the swing where the divider
is, on the side it was on, and lets it go there; the eight reads then begin again. It works on the measured swings too. Its handle is the full dot, the swing's mark on this page. No text on it, no ruling.

*`swing-byte.html`, two measured swings (25 Dec 2026, Tom: "return to the demo").* Beside the made swing, whose pace is known, are an arm
let go from 142 degrees that dies down to 2 (Kaheman and others 2022, Zenodo 6633719) and a string of 57.3 cm seen by a camera (de Souza, Maia and de Andrade 2025, Zenodo 15569631), the one of
SWB run 3's thirteen nearest their middle miss by every reader; both CC BY 4.0. The page carries only how long each crossing lasted and how far out it went, printed by
`runs/swb/page.py`. The reader is told its pace by the last crossing, the last two by side, or the last four, each round changing as the last one did. The dark line goes at the pace
told and the swing at its own, so a miss is seen as the two parting, and a wrong bit is struck through. A new figure is the whole recording, a column a crossing: how far out it went, and how many
bits a byte begun there has right; a press on it starts there. `?swing=arm&pace=change&from=70`. `runs/swb/page-check.mjs` holds the page's reader to the run's: the middle miss is the same in all twelve
settings. The made swing's 512 bytes and waits are as they were. Put right on the way: home's edge lit at a read had stayed lit. No text on it, no ruling; `plans/swing-byte.md`, "Two measured swings".

*`plans/growing-body.md`, `runs/growing-body/check.py`, `after.py`* (25 Dec 2026, Tom: "yes, test the growing body"): does a body that
grows by what hits it weigh its own record? Seven predictions first; six held and one missed (unlike hits settle at 0.41 far more slowly than
foretold). Its step goes as 1/n by count with nobody averaging, but it keeps no place, only home and its weight. Found afterwards: the next
step from the last alone, s/(1 + s), does as well as the whole record weighed for a still thing, so the record need not be kept; the price is
following. A few great hits spoil it, as with planets' spins. Classical (Robbins and Monro 1951). R1899 (27 Dec 2026), in the paper's §15a, "A body that grows".

*`swing-byte.html`, a number put in (25 Dec 2026, Tom: "it would be interesting to enter a number or byte and the animation
shows how to sweep that number").* A box for a number, its bits beside it to press, and a drawing of the eight sweeps. A row is
one crossing laid straight with home in its middle. The thin line is how far the swing goes on before that read, out at the
right end and in at the left; the dark bar is what the read keeps, and the square at the end is the bit. The first sweep is the
byte itself, c/256 of the way from home to what lies across. The second is ⅞ or ⅝ of a crossing, by the first bit. From then
on a sweep is a crossing less 1/16, 1/32, … after a 1, and a crossing and as much more after a 0. With a number put in all
eight are there beforehand, pale, worked out by the lines that take the reads, and the swing goes along them; with none they
come as they are made. A number over 255 is swept a byte at a time, the largest first, up to four bytes, and then again. It
is put in by when the first read is taken: the swing makes no number, and the reads find the one put in. With the wait always
the same the drawing shows why sixteen are left. The lower rows are at true scale, so past the sixth the squares have to say
which side of home it is. Picking a place of the 256 puts its number in the box, and "Any" goes back to bytes by chance.
Checked in the page: 256 of 256 right and swept as drawn, five larger numbers up to 4,294,967,295 read back, sixteen left by
even waits every time, and typing, pressing and picking. Param `number` (`byte` still works); hook adds `number`. No text on
it, and nothing in the paper was changed.

*Essay 68, Tick and tock (25 Dec 2026, Tom: "write an essay on what the pendulum runs taught").* `papers/essays/68-tick-and-tock.md`,
on `essays.html` and in the essays' README. What SWB taught: the run that stood in every part hid the fault and the killed one showed
it; the long and the short crossing give the pace added and home set against each other; "home within a twentieth" was the limit of a
reader and not of the reads. New for it, `runs/swb/both_sides.py` (output `both-sides.txt`): four readers of the last few crossings,
on swings already read. With the last two halved keeping beats waits set beforehand on all thirty rods, where by the last crossing it did
on 11. With the change of the round taken to go on, four crossings and no degrees, the wide arm's miss falls from 26.6 places of 512 to
13.8 past 90 degrees and from 4.9 to 0.6 from 45 to 20, and it is worse where the times are rough. The account is at the end of
`plans/swb-plan.md`. No ruling. The four crossings are in the paper since the same day (Tom: "yes, add the four-crossing result to
section 5"): §5 "A swing read so", *The dying down*, C5.64.

*Essay 67, Always one move behind (25 Dec 2026, Tom: "write an essay about what learned and what this demo demonstrates").*
`papers/essays/67-always-one-move-behind.md`, on `essays.html` and in the essays' README. What `swing.html` taught: the
two uneven drawings are uneven by different things, the swing's pace and the straight line; a button for the least fisheye
has the screen's pixels in it; how much the view swells is how far home has just gone; home is one move behind a steady swing
because it waits between reads (R1863). New in the writing, by the page's own rule: read exactly once a crossing a going swing
is told as a held one, K without end; 1% off that K is about 103, and read twice a crossing home is off by 0.44 of one, the
worst there is. So what holds still is a thing and a way of reading it. It says what the page demonstrates and what it does
not, SWB's mixed answer among it. Nothing in the paper was changed.

*`plans/what-stays.md`, `runs/what-stays/check.py`* (25 Dec 2026, Tom: "yes"): what in the world could be the thing a record is told from.
It need not stay put, only be knocked less than home: at r of home's knocks the record comes to 1.12 √r of one. A thing is knocked less by
weight, by a hold, or as one of many tied in a block, where far parts keep step though none is at rest (a row's and a sheet's do not); a
common middle stays exactly under knocks passed between its members, but is told only from the whole. A pile of lava flows is a case of
keeping and start together, no cycle; the spot under Hawaii is one taken to stay that moved. Classical, abstracts only. R1869, in the paper's §5.

*`plans/two-writes.md`, `runs/two-writes/check.py`* (25 Dec 2026, Tom: "yes, compare the two writes"): the first page's write (home and its
last step) beside one that keeps its record, home knocked at every act. Told from home itself the record gains nothing: a knock to home and
a move of the thing leave the same record (exact). Told from a start that stays put it closes in as one over the root of the reads, where the
first page's stays one knock off; but it has to be weighed and not taken as sure, and only for a thing that moves less than the knocks. So
the record needs something that stays, which is put in. Classical, no source looked up. R1868, in the paper's §5.

*`plans/place-or-sum.md`, `runs/place-or-sum/check.py`* (25 Dec 2026, Tom: "yes, work out place versus sum"): what the write gets from
keeping one place of the K and not an amount. Small knocks never move a kept place, however many (exact), and a sum gathers every
one. So the quantization loss is paid once, against something at every knock; the place has to be over about 3½ knocks wide and
settled again at every act; it does nothing against one large knock. Depth comes from the handing on, and the place makes it
last. Classical (Goodall 1948, of repeaters); ours is only which part of the write does which. R1867, in the paper's §5; of a record, home by itself being an amount.

*`plans/loss.md`, `runs/loss/check.py`* (25 Dec 2026, Tom: "yes, look for the loss"): the comet of `cmt-plan.md` with a share lost at
each act. Mercury's turning is one: the Sun straightens its long axis mostly at the closest passage (0.87 of it in a third of the
time), the spin keeps what is left, and a little is lost inside each round, so it has closed in. It keeps one of its two alike
ends, sharply, but the same one always, so it is no cycle. Close double stars on long paths are another, worked by Vick and Lai
(2018) and not seen. The share lost is how much home stays: all of it is R1863's home that stays, none of it a home that goes
on. What is still missing is a new place kept at each act for a thing that moves. A wording offered; the paper unchanged.

*`plans/cmt-plan.md`, `runs/cmt/`* — CMT, a comet's next wait set by what it keeps (25 Dec 2026; Tom: "the horizon session is
working on some interesting ideas. why dont you take that session as a starting point"). `swing-byte.md` lets what is kept set
the next wait and leaves open what in the world would. Halley's comet does: Jupiter's place at a passage shifts its energy,
and its energy sets the time to the next. The kick worked from mechanics (`cmt.py`), predictions committed before any date,
thirty passage times from JPL's Horizons (`run.py`, `run1.txt`): all five stand, the next wait missed by 0.23 years against
1.27 to 1.60 with any part left out. 25 of the dates were worked back by mechanics; the five waits told from sightings alone
are missed by 0.13. It never closes in, since nothing is lost, and would with a share lost each passage (`after.py`). A
reproduction of Chirikov and Vecheslavov's map; nothing ruled, nothing in the paper changed.

*`plans/swb-plan.md` and `runs/swb/`* — SWB, a byte from a measured swing (25 Dec 2026; Tom: "Plan the pendulum run").
The eight reads of `swing-byte.html` on a real pendulum's arm, whose pace drifts as it dies down: how many of the eight
bits outlast that. Run 1 (the same day; Tom: "stop the no run rule.  proceed."; `run1.txt`): the recording kept for the
test, unopened till then, is only the tail of a swing, never over 3.8 degrees, and all five predictions are void on it; on
PDM run 2's recording (Kaheman and others 2022), whose losses the sizing leaned on, all five stand, with 3, 4, 5 and 6 bits
as said, and 6 where 7 was expected below 8 degrees, the crossings being uneven there. So a match and no test yet.
Run 2 (the same day; Tom: "yes, find another swing"; `run2.py`, `run2-sim.txt`, `run2.txt`): thirty swings nobody here had
opened, Xu and others' Damped Pendulum Dataset (five lengths, three rates of dying down, 21 to 56 degrees at the start; Apache
2.0). Predictions pushed first; Q2, Q3, Q5 and four of Q1's six killed. The byte was worst in still air, where it should
have been best: the middle the crossings go by was off the half-way line between the tops by up to 0.4 degrees, and a pace taken
from one crossing carries that into every wait. After the fact (`run2_after.py`), the pace timed by a there-and-back cancels it
and most of the made swings' figures come back; that is an account of the failure and no prediction met.
Run 3 (planned and run the same day; Tom: "yes" to each; `run3.py`, `run3-sim.txt`, `run3.txt`, `run3_after.py`): thirteen string
pendulums seen by a camera (de Souza, Maia and de Andrade 2025, Zenodo 15569631, CC BY 4.0), home at the app's own zero, which
nobody put right. Five predictions, S1 to S5: a there-and-back halves the miss, three crossings do worse than two, and keeping
pays once the pace is right. All five stand, S4 by a hair: 5.5 of 512 there and back, 28.1 by one crossing, 12.8 by three. One by
one, keeping wins on the seven swings whose home was within about a twentieth of the width and loses on most of the rest; `home_off.py` works
the same limit out for a perfect swing, 4 to 5 hundredths at eight reads, and with home put right (`run3_even.py`) keeping wins on all twelve
that have room. In the paper since the same day (Tom: "yes, add the passage to section 5"): §5 "A swing read so", C5.58 and C5.59. Their md5s are in the script.
Runs 4 and 5 (the same day; Tom: "yes, run the crane test"; `run4.py`, `run5.py`, `run4_after.py`, `run5_after.py` and their
outputs): a load under a gantry crane, left swinging when the trolley stops (AlSaibie, Alfares and Alhazza, Zenodo 23877854,
CC BY 4.0). A poor clock alone favours a there-and-back, so the middle was put off on purpose. Run 4, the short pendulum, is
void: a swing keeps 10 crossings and the scoring wanted 11. Run 5, the long one, six reads, 100 swings nobody had opened: the mended
predictions U1 to U5 all stand. With the middle a fiftieth of the width out a wait timed there and back misses by 2.9 and 4.1 of 512, by one
crossing 18 and 17; a twentieth out it fails too.
The reader's own middle (the same day; Tom: "yes, work it out"; `own_home.py`, `own_home_seen.py`, `own_home_after.py` and their
outputs): the sum of a long crossing and a short one gives the pace and their difference gives home, with no size and no angle. Either the waits
go by the long and the short, or home goes to where the thing stands a quarter of the difference after it enters its long side, exact for a
swing that loses nothing. On swings opened before, the waits put right bring the twentieth out from 6.7 and 7.3 to 1.8 and 3.6 on the crane, and win on
12 of 12 pendulums; home moved once is killed in part, the middle there wandering by a degree.
Run 6 (planned and run the same day; Tom: "yes, look for new recordings and plan the test", then "yes"; `run6.py`, `run6-sim.txt`, `run6.txt`, `run6_after.py`, `run6_after.txt`): the same rule on swings nobody here has opened, a bridge deck let go on springs in a wind tunnel
(Martínez-López and others, Zenodo 20377039, CC BY 4.0). The first deck was opened to size it and the second is the test. The wind puts home off by itself, and in the calm it is put off on purpose. It needs `h5py`.
V1, V3, V4 and V5 stand and V2, the one the paper leans on, is killed by a hair: home a fifth off costs 1.75 times the miss of home not off, where 1.7 at most was said. The limit moves out past a tenth and does not go, the long side being longer
each time round as a swing dies down. §5 "A swing read so" says so since the same day (Tom: "yes, replace the sentence in section 5"), and C5.59.
`swb.py sim 0` to `sim 3` sizes it on a made pendulum, twenty seconds each at most (`sim.txt` is the four): 3 bits held
past 90 degrees, 4 to 45, 5 to 20, 6 to 8, 7 below, and all 8 at any width where the swing never dies down, so it is the
drift that costs. `swb.py run X.csv` reads a recording and prints which of the five predictions stand; `extract.py` takes
the angle out of the `.mat`.

*`swing-byte.html` (25 Dec 2026, Tom: "Let's see if this mechanism can create bytes from just rotating the swing").* The
swing of `swing.html`, touched by nothing, read eight times at K = 2 with home fixed at the middle of its path. Waiting is
all that turns it. A dark line along the path and round the ring is where it could be by what has been kept; it goes with
the swing, and each read cuts it. Under them the 256 places from home to what lies across, sixteen to a row, the ones left
dark, and the bytes made so far, a row each: a full square 1, an open one 0, a pale one not told. Two buttons differ in one
thing, the wait to the next read. **Set by the place kept**, it is a crossing and as much more or less as brings the middle
of the line to home, so home halves it and eight reads leave one place: all 256 bytes come out right. **Always the same**,
a crossing and 1/32, the best there is, eight reads leave 16 of the 256, one row, and never the place in it, since eight
reads whose waits are set beforehand have 32 edges right round between them. So the byte comes of the keeping and not of
the going round. Pick any of the 256 and the next eight reads begin there. Checked in the page: 256 of 256 by the place
kept, 16 left every time by even waits, and the drawn swing on its line in 5,376 drawings. A demonstration, never evidence;
the pace is put in, steady and known. Account `plans/swing-byte.md`, check `runs/swing-byte/check.py`; how it scales is there too
(`runs/swing-byte/scale.py`): more swings are easy, and each bit more from one place asks for a pace known a little more than twice
as well, 1 part in 31,000 for 8 bits and in 2.6 trillion for 32. Params `waits=even`,
`byte` (0 to 255), `go=0`; hook `window.__byte`. No text on it, and nothing in the paper was changed.

*`swing.html`, the write added (25 Dec 2026, Tom: "This may be our thesis in one demo", then, of the write being what the page
lacked, "Add the write").* A second way to run the page; as it was, with home at a top and K put by hand, it draws the same
(25 states compared, drawing for drawing). With **Home** set to follow the swing it runs the first page's write as it stands
since R1857, the read of `follow.html` line for line: at each read the place of the K the swing is in is kept, home goes to
the middle of that place, and the next places are half as wide as the step home has just taken. K is then put by no one. Read
4, 8 or 16 times a crossing, it comes to 4, 8 and 16 in the middle and stays mostly at 3 to 5, 6 to 11 and 12 to 23 (4,000
reads each): a crossing is one, a step is about a crossing over its reads, and a place is half a step with 2K right round. So
the match to the number of reads is the half's, which is an example and no premise (R1860), and the K is this swing's at that
rate, never one without the rate (R1810). **Hold**, or the seat held by hand, keeps the swing out at a top, where it has no
rate and so stands still at all height: home closes in, K goes 17, 68, 272 … past 2⁶⁰ in 40 reads, and in the single vantage
the slots come to lie even, the fisheye gone by itself; let go, and the first read or two bring K back to about 8. In this mode the single
vantage stands at home (a read is taken from home, R1815) and the swing goes out from it between reads; an open circle is
home on every drawing, and a grey bar the step it took. On the path the slots are those of the crossing home is on, the way
back being the way there in a mirror (R1798). Under them K at each read, a line a doubling. The swing goes slower, 4.8 s a
crossing for 2.1, so that a read can be seen. It shows the read and the write in one picture and is evidence of nothing: that
the swing is as long in each place is how a small swing moves, its play (R1695), and that a third is possible, which the read
also rests on, one swing does not show. Params `home=follows`, `reads` (4, 8, 16); hook adds `write`, `setReads`, `hold`,
`read`, `way`. No text on it, and nothing in the paper was changed.

*`swing.html`, a K for the least fisheye (25 Dec 2026, Tom: "Add a way to set to k with the least fish eye distortion").*
A button beside K, "Least fisheye", named by the K it sets. The swelling falls as K grows and never ends, so no K has the
least; the button takes the first K at which it is not to be seen: at the frame's edge, at the slope s, a slot is 1 + s²
times the middle one, and that is under one pixel more. So it is the screen's own, 93 on a wide window and 44 on a phone
390 pixels across, and it follows the window. Measured from the drawing over 60 places of the swing, the widest whole
slot in view is wider than the narrowest by 0.86 of a pixel at 93 and 0.76 at 44, against 7.0 and 1.4 at K = 32 and 211
and 57 at K = 4. It is a K for the picture and not for the read, which holds the whole at any K (R1813), and nothing in
the relation space picks it (R1796). `K=least` in the address sets it; `window.__swing.least()` gives it.

*`swing.html`, the single vantage added (25 Dec 2026, Tom: "Great demo.  The  thing I'd add is a new animation that shows the
shv.   Which is one horizon.   When k is low, this should show the fish eye distortion").* Under the swing and the ring, the
same slots from one vantage, which stands where the swing is. The slots' edges are even spokes from it, turning at one
pace as the swing goes, and a straight line in front of it meets them: there an edge lies at its slope from the swing,
the two relations composed, times the distance from the vantage to the line. So the slots widen as they go out. The
level line through the vantage is the horizon, and it is one: a spoke that goes level at the left comes up at the right.
The slot at the dot is about 52 units wide at every K, so the vantage stands 52/tan(π/2K) from the line: close with K
small and far back with K large. The third slot out is 8.9 times the middle one at K = 4, 1.45 at K = 8 and 1.02 at K =
32. The lens is the same at every K, 1 + s² at the slope s; a small K shows more of it, since the frame then takes in
more of the turn. The frame cuts the line and the read does not: it holds the whole at every K (R1813). This is the
chart's stretch and not the quantization loss, which is what a read of K places misses (R1853). On a narrow screen the
new drawing comes next to the swing, the ring last, and K stays in reach at the top. Nothing in the paper was changed.

*`swing.html` (25 Dec 2026, Tom: "No toolbar this time.    Let's say we have a swing.    Let's draw the k slots that
correspond to the swing.").* The paper's opening example then, drawn (*Reads and Writes*, its Opening until 27 Dec 2026,
and §2, "Which pairs a third could join"). a is the swing's height, blue, and b its rate, red. On the left the swing hangs over its path, and
the path is cut into its slots: K from a top, home, to the middle, what lies across, and K more on to the other top,
home again. On the right are the same slots as the read has them, all alike, round a ring. The slot the swing is in is
marked on both, and the nexus in gold. "Height" is the paper's word for how far out the swing is along its path, not how
far it is off the ground. Where the pull grows in proportion to that, slot j ends at cos(jπ/2K) of the way out, so the
slots are narrow at a top and wide in the middle (at K = 8 from 0.019 to 0.195 of the way, ten times), and the swing is
as long in each as in any other (1.000 of an even share in all 16, sampled from the page's own layout). Pulling the seat
out and letting it go sets how wide it swings: the slots on the path go with it and the ring stays as it was. The ring is
gone round once a crossing, so twice there and back, the relation's sign being in no read (R1798). It is drawn swinging
wide but moves as a small swing does; a real one keeps the slots' times even only as it gets small
(`plans/swing-third.md`). Params `K`, `u` (where it starts, 1 a crossing), `go=0` (still). Hook `window.__swing`. No text
on it. Known mechanics, no new number (R1698); the paper was not changed.

*J is the quantization loss (25 Dec 2026, Tom: "if there is a be standard term for j use that instead of j"; R1851).*
The paper, its state page and claims and `CLAUDE.md` say it so; older plans, runs, the full rules and SPN keep J for
the same thing.

*`plans/write-cold.md`, `runs/write-cold/check.py` (25 Dec 2026, Tom: "Read the write cold"; "Make the six repairs").*
The first page's clauses for the write read cold and run as they are written, on a pair's ring with K whole. The
clauses and their figures hold. Six sentences round them were put right: chief of them, home can be off by more than
the loss, M/15 against 11/480 of M after a jump and a long rest. Six seconds; its output is beside it.

*`plans/halvings.md`, `runs/halvings/check.py` (25 Dec 2026, Tom: "yes, write up J and the halvings once the check is
back").* What a read of K holds is the product of cos² of every step home has still to take, one bit a step, so J is the
steps not yet taken; the mathematics Viète's and Kac's. The script also runs again what a second Claude found when it
checked the J notes (E to H; a minute). Ruled the same day (R1853), with R1845, R1846 and R1848 put right;
`runs/moving-record/jumps.py` (ten seconds) sets one step against the whole record for a thing that mostly rests.

*`plans/home-goes-on.md`, `runs/home-goes-on/check.py` (25 Dec 2026, Tom: "Work it out").* What becomes of the write if
home does not stay between reads but takes its last step again. A thing that goes round steadily is then told exactly as
one that holds still. It takes a ratio under ⅔ of the change in home's step where the first page needs only a comparison,
closes in at about 0.85 of a bit a read against 1½, and loses twice as much on moves by chance. By the half the largest
of three misses shrinks to ⅚ every three reads at the worst (argued). It came from `swing.html`, whose home is always one
move behind. Ruled the same day (R1863): the first page says that home stays put between reads and that this is put in,
and its table has a row for a home that goes on. No new number (R1698).

*`plans/first-count.md`, `runs/first-count/check.py` (27 Dec 2026, Tom: "yes, work out the change").* Whether the first
page's example can be K at the first count that keeps the third clause, its places as wide as home's last step, and not
places half as wide. It can: it is what R1871 and R1876 already say K is, a still thing's steps are then the halvings the
quantization loss is made of, and a moving thing's loss is about a tenth and not a forty-fifth. A new exact ceiling at the
step itself: by small moves of mean zero, none told by the ones before, home's mean square step is at most 6 times the
moves' and the loss at most half. Ruled the same day (R1898) and on the first page, with §5, C5.82 and `follow.html`.

*`plans/any-part.md`, `runs/any-part/check.py` (25 Dec 2026, Tom: "Work it out").* Whether the next read's places have
to be a fixed part of home's last step. They do not: any part, another at every read, if none is over one line under 2,
with the argument, the worst moves and parts together can do, and why K stays at 2 from a ratio of 1.6. It offers the
first page "no wider than the step home has just taken", its clause since R1862. Six seconds. `nearest.py` (27 Dec
2026) is the half with K made the nearest whole number, where home's steps can pass twice the moves; the bound is then
2⅔ (exact).

*`plans/leaning-clause.md`, `runs/leaning-clause/check.py` (25 Dec 2026, Tom: "Work out the lean").* Whether home can
run away under R1862's clause when an answer only leans. A wrong answer is a right one about another point, so not if
the lean has a width of its own. If the lean goes with the places it can, and narrower places mend it. Twelve seconds,
four at a time.

*`plans/known-bounds.md` (25 Dec 2026, Tom: "ok", to looking it up).* What signal coding and control already prove of
a width that follows the last reading. Bounds of the kind are known; the first page's rule and its numbers were not
found, on a thin search.

*`plans/most-k.md`, `runs/most-k/check.py` (25 Dec 2026, Tom: "yes", to working out what the write loses when K has a
most).* A most to K is a narrowest place. The loss stops at the quantization loss of the most K, little felt while the
moves are four such places or more; a home that steps less than half a place goes under it, at a price. About fifteen
seconds.

*`plans/when-it-leaves.md`, `runs/when-it-leaves/check.py` (25 Dec 2026, Tom: "thumb session is working on interesting
ideas.    use that session for ideas.").* K held, and the next read when the thing has gone one place from home. The
first page's third clause is then kept at any K with no beat, size or share put in, and the record is the same at any
pace. A thing that holds still is told no closer than a place. Six seconds.

*`plans/one-write.md`, `runs/one-write/check.py` (25 Dec 2026, Tom: "yes, look for the rule").* One write for a thing
that moves and one that holds still: a read at a beat or a leaving, whichever is first, and the next places as wide as
home has gone since the last beat. With no beat none can. It is no better read for read than the first page's; what it
shows is that a beat is for rests alone. Two seconds.

*`plans/gives-way.md`, `runs/gives-way/check.py` (25 Dec 2026, Tom: "yes, look for one").* What in the world gives way
when a thing has gone one place: a home in a row of like hollows, a superconducting ring's count the case watched. The
reach G is the thing's and one place at one setting; any G from a half to one does, and one place is where an act
leaves a whole bit for a thing that goes by chance. Seven seconds.

*`plans/one-rule.md`, `runs/one-rule/check.py`, `runs/one-rule/rests.py` (25 Dec 2026, Tom: "Work out one rule").* One
rule for the write's places that suits a thing that holds still and one that moves: half as wide as home's last step,
R1854 with its ratio ½ and not 1. About 1.5 bits a read for a still thing; a loss of 0.021 to 0.023 of M under twelve
laws. K is twice as large, and all its places have to be there. Ruled the same day (R1857), and checked from scratch
by a second Claude: `second.py` has what it found, a bound that the rule cannot run away among it. `bound.py` has how
far it can be driven at each ratio: any under 2 has a bound. So since R1860 the first page asks for a fixed part of
the step, with the half its example. `samebits.py` sets it against the mean of ten steps at the same bits a read, by
law, with the reason the mean does better for a thing that moves (it imports `runs/wsc/machine.py` for the moves told
by the ones before). Half a minute each at the most.

*`plans/ripples.md`, `runs/ripples/check.py` (25 Dec 2026, Tom: "Look for one").* Beside `plans/step-wide.md` (R1855),
which another session made at the same time and which agrees. What it adds: ripples follow many strokes and not the
last; the layer of rock gives places as wide as home's step, though the step does not make them; and a width that
follows home's steps on the mean over many reads brings back the band of a twelfth to a ninth, but for a strict to and
fro. Ruled the same day (R1856). `more.py` has eight more laws. A few seconds each.

*`plans/find-k.md`, `runs/find-k/check.py` (25 Dec 2026, Tom: "yes, work out the ruling that the write can find K").*
Takes the place of `plans/j-write.md`'s rule. Make the next read's places as wide as home's last step, and the loss
settles, on the mean, at about a tenth of what the thing's move takes, if no move is told by the ones before, and goes
to 0 for a thing that holds still. Home and its last step are all that is kept. Ruled the same day (R1854), and on the
first page. Five seconds; its output is beside it. A second Claude checked it from scratch the same day, and its
account was put right (`runs/find-k/second.py`).

*`plans/j-write.md`, `runs/j-write/check.py` (25 Dec 2026, Tom: "the write could use this information to figure out k").*
K need be only so large that J is small against what the thing's own move or lean takes, and the write can find that K
from two kept places in a row, told no size: J settles at 0.039 of what the move takes at an even balance and a
bell's move, at every speed. Checked from scratch and corrected the same day: it fails for a thing that mostly rests. Not ruled; a wording is offered. Two seconds; its output is beside it.

*`plans/leaning-k.md`, `runs/leaning-k/check.py` (25 Dec 2026, Tom: "yes, work out leaning answers for K above 2").* The
best steps are not all one size past K = 2, but their mean square is always that of the thing's own move, at every K,
sharp or leaning (exact). A larger K brings a thing that moves little, unless the lean has hard ends. It narrows one
sentence of R1848. `j.py` beside it (Tom: "what about j"): what a leaning read keeps is 1 − J times the lean's own share,
and J does not set the step. Not ruled; a wording is offered. About fifty seconds; its output is beside it.

*`plans/sharp-reads.md`, `runs/sharp-reads/check.py` (25 Dec 2026, Tom: "yes, work out whether the paper needs sharp
reads").* It does not, but where every read of a thing that holds still is to leave all its bits (so said since R1893),
and for the handover. One rule covers sharp reads and reads that lean: the mean of d · g(d) is (s + m²/s)/2, least at s
= m, and one step of m does as well as the whole record at six leans. J is the least a read of K places can miss. Ruled
the same day (R1848). About forty seconds; its output is beside it.

*`plans/world-step.md`, `runs/world-step/check.py` (25 Dec 2026, Tom: "yes, look for things that make a step like
that").* What in the world makes R1845's step. A grain of dust in space does, catching electrons and ions one at a time:
one of two kept at each arrival, a step always the same, toward where the two come alike. Its answer comes by shares,
and for such an answer too one step the size of the thing's own move does as well as the whole record. A block that
sticks and slips is another kind and tells no deeper than one read. Ruled the same day (R1846). About thirty
seconds; its output is beside it.

*`plans/moving-record.md`, `runs/moving-record/check.py` (25 Dec 2026, Tom: "yes, work out how much record a moving
stream needs").* Of a thing that moves m slots between reads, homes set by one fixed step of m toward the kept side do
as well as the whole record: exactly in the worst case, and 1.260 m against 1.259 m for one that wanders. The record or
the stretch (R1836) is the price of a thing that holds still. From half a slot a read on, no cycle gains anything.
Ruled the same day (R1845), and the first page's write says it so. About twenty seconds; its output is beside it.

*`runs/no-range/check.py` (25 Dec 2026, Tom: "yes, add it to section 5").* What it costs to tell a thing when no range Since 29 December 2026 the passage in §5 gives the result and its figures are in `plans/no-range.md`, which keeps the passage as it stood (Tom: "Apply and go on").
is given, for *Reads and Writes* §5 "What no range costs": the bits left by the handover and by a move against the
density's, the least at the nexus, a known size badly chosen, twice as far, and Elias's code for the doubling alone.
About four seconds; its output is beside it.

*Essay 66, The knob that sets itself (25 Dec 2026, Tom: "Write an essay on what you learned").*
`papers/essays/66-the-knob-that-sets-itself.md`, on `essays.html` and in the essays' README. What `follow.html` taught:
the rule never uses where home stands; home lands on a thing that jumps and leaves it at the next read, a third of the
jump's square in all; a K held large enough keeps nearer than the K found, which only nobody had to choose; a fine ring
looks whole; and a whole turn between two reads is not told.

*Essay 65, The calendar with no last page (25 Dec 2026, Tom: "write an essay on what the calendar dial taught").*
`papers/essays/65-the-calendar-with-no-last-page.md`, on `essays.html` and in the essays' README. What the calendar
repository's `endless.html` taught: no end and keeping one's place go together; home has to be put in, since the dial's
two ends add to nothing; the best known thing is as large as the distance, and a poor one costs little; a kept row says
nothing without its key, now included; the names are the paint.

*Essay 64, The slider with no end (25 Dec 2026, Tom: "write an essay on what the slider taught").*
`papers/essays/64-the-slider-with-no-end.md`, on `essays.html` and in the essays' README. What `no-end.html` taught: far
out, one bit a doubling; the handover goes on without the record but cannot say the amount; keep the pair; a read leaves
a place and not a number; and the page says nothing of what keeps a place.

*`follow.html` (25 Dec 2026, Tom: "what we can do in the mean time is show  it working in software", then "Build the
page").* The write of *Reads and Writes*' first page, running, on a thing that need not hold still. The slider and the
calendar have a hand to keep the place; here the rule goes on by itself, as it stands since R1854: the place of the K the
thing is in is kept, home goes to the middle of it, and the next read's places are as wide as the step home has just
taken. Home and its last step are all that is kept, and the rule is told nothing of how the thing moves. Beside it the
same thing is met at the same reads with K held, 2 to 32, and home going to the middle of the place kept, which is the
paper's row "The last place alone kept, and nothing stretched": a thing at rest is then told no finer than half a place.
The thing holds still, moves a little or a lot (by a bell, 1/60 and 1/14 of the way round), or rests nine reads in ten
and then jumps; it can be dragged on either ring at any time.
- **What is drawn.** A pair's ring, all of a at the top and all of b at the foot, with the nexus in gold on both sides;
  2K even places right round from home; outside it the place kept, inside it the step home took, which is how wide the
  new places are. Below, a column a read: the ring cut open at all of a, the place kept in grey with the thing in it, and
  under that K, a line for each doubling, on one scale for both. Edges thin out with the places until none can be drawn.
- **The number format.** What is held is the gap from home to the thing, not the two places, so it stays as fine as the
  places are; a still thing's finer digits are drawn at random as they are wanted. K goes to 2¹⁰⁰⁰, the format's end.
- **Checked** in headless Chromium: the page's own read run 400,000 times for each of three ways of moving gives the
  loss over the moves' mean square as 0.101, 0.086 and 0.112 (a bell, one size, resting nine in ten), to a thousandth or so as
  `runs/find-k/check.txt`, and what is missed before the next read as 1.105, 1.086 and 1.265 (there 1.104, 1.088 and
  1.287, a heavy tail); K doubles at every read of a still thing up to the format's end; with K held at 8 it goes to and
  fro by half a place for ever; mouse, touch, keys, a phone's width with the page still scrolling from inside the ring,
  and no motion where the reader asks for none (it opens stopped). `npm test` not run.
- **What it is not.** A demonstration, never evidence about the world (R1698): the thing's moves are made up. K held is
  not the best that can be done at that K, which has rules of its own (R1845, R1847). Nor does it say that anything in the
  world makes its places so.
Links: `?thing=still|small|large|rest&K=2|4|8|16|32&go=0`; hook `window.__follow`.
Since R1857, the same day, the next read's places are half as wide as home's last step, as on the first page, so K
goes up faster while the thing rests, by four or by a third at a read.

*`no-end.html` (25 Dec 2026, Tom: "what we can do in the mean time is show  it working in software", then "yes, build
the slider with no end").* The cycle put to a use: choosing an amount when nobody knows how large it may be. The four
things of *Reads and Writes*' first page are at work. A read has K places from none of a to none of b; one is kept; the
next read is taken from what is kept; and an amount comes in only with the known thing's size, A, as A times b/a. Change
A and the same place is another amount. The two ways to the next read stand side by side on one record (R1831, R1836):
by a move, home goes to the middle of what all the kept places leave together, log₂ K bits and then one a read; by the
handover, the last place is laid over the whole, log₂ K bits every read, its row of reads drawn pale since its ring
needs none of them. The amount itself asks for the record on both. The number shown is the shortest decimal in what is
kept, a choice of the page's. An ordinary slider with an end stands below and stops there.
- **No angle in the reading.** A place is a pair, an edge the sum of two pairs, and the side a thing lies on the sign of
  a product; the pairs keep their fineness out to the horizon. K is a power of 2 so that every edge is a middle. It
  stops at 1,020 bits, the number format's end and not the method's.
- **Checked** in headless Chromium: 1,220 amounts typed, from 10⁻²⁵⁰ to 10²⁵⁰, at K = 2, 4, 8 and 16, all told back
  exactly; 600 of them held against the arctangent, all in their place; taps, keys, a phone's width. At K = 8, 250 takes
  4 reads by the handover and 10 by a move, 10⁶ takes 8 and 22, 10¹⁰⁰ takes 112 and 334. `npm test` not run.
- **What it is not.** A demonstration, never evidence about the world (R1698). Log scales and searching by halves are
  its known relatives, and neither was looked up for this page; it is not called new.
Links: `?A=&B=&K=2|4|8|16&end=`; hook `window.__slider`.

*`papers/cauchy-note.tex`, `papers/cauchy-note.pdf` (24 Dec 2026, Tom: "yes, write the note for a specialist").* The
step from a finite K to the Cauchy in standard terms, two pages, for a probabilist to check, with three questions: is it
right, is it known, and what could stand in for the step's being linear. Its sharpest line: X, −1/X and 2X/(1 − X²)
alike in law give the Cauchy, with no density assumed. `plans/cauchy-note.md` has the account; `runs/cauchy-note/check.py`
tries it on cases. Build: `pdflatex` twice, in `papers/`; change the two together.

*`runs/no-count/check.py` (25 Dec 2026, Tom: "maybe its not so much not knowing N but that A and B are continuous
streams").* How many of a read's K slots a and b can land in when they come in n whole parts between them: 4 of 8 for
3 parts, all 8 from 11. For §3 "Where a stream comes in parts" (R1843).

*`plans/two-parts.md`, `runs/two-parts/check.py` (25 Dec 2026, Tom: "Look for two parts"): whether anything in the world
has two of R1861's three parts together. A body pulled by a wide flat sheet that takes a share of its speed at each
passage has all three (steps of 1, 3, 5, 7; its speed keeps the pulls; the pull turns). Stars and black holes passing
through discs of gas are nearly that. No cycle: no place of the K is kept. It also finds that R1859's fourth root is a third root for wide moves. Ruled the same day (R1865; Tom: "yes").*

*`plans/what-pushes.md`, `runs/what-pushes/check.py` (25 Dec 2026, Tom: "Look for the push"): what could give home a like
push toward the thing at each read, and keep it (R1859's gap). A wall does both, if what arrives stays on the side it fell
and pulls. It need not be a perfect one. The crest of an ice sheet has nearly this, but is not told when it has passed a
thing, and its step does not grow. Ruled the same day (R1861; Tom: "Record the wall").*

*`plans/growing-step.md`, `runs/growing-step/check.py` (25 Dec 2026, Tom: "Look for a growing step"): something whose step
grows when it goes the same way twice (R1858's gap). A thing held by contacts of many strengths, under a push that adds
up, goes by 1, 3, 5, 7 and starts small on a turn, Rayleigh's law, met in some of the iron in rock. It follows a thing
over a sixty-fourfold range of moves. What gives the push at each read and adds it up is put in. Ruled the same day (R1859; Tom: "Record the growing step").*

*`plans/own-marks.md`, `runs/own-marks/check.py` (25 Dec 2026, Tom: "Look into the loop"): a thing that rests in marks
its own move has made. Coming back it halves its step with no width put in, so the loop closes for a thing that holds
still; for one that moves, something else has to lengthen the step and the marks have to fade. A bouncing drop steered by
its own waves is the nearest thing found, and is made by people. Ruled the same day (R1858; Tom: "Record the loop ruling").*

*`plans/step-wide.md`, `runs/step-wide/check.py` (25 Dec 2026, Tom: "Look for it"): whether anything in the world has
places as wide as its last step (R1854). Sand under waves makes hollows a fixed part of the water's stroke, and cuts
them in two when the stroke falls, but the stroke is the wave's. Rough rock, lava's columns and lightning each have a
part. None does the whole. Ruled the same day (R1855; Tom: "Record and add it").*

*`plans/section-5-cold.md`, `runs/section-5-cold/check.py` (25 Dec 2026, Tom: "yes, read section 5 cold"): §5's
passages on the write read by a Claude new to them. The algebra holds; m is used for the most a thing can move and for
the spread of its moves, and thirteen smaller points, two of them about the world (the grain, the layer), with a
repair for each (all made the same day; Tom: "yes, fix them all"). Read cold a second time the same day (Tom: "Read
section 5 cold"): the passages now go the rule first and the world after, 0.145 is 0.122, and the reason the loss is not
quite f²M/12 is put right (`runs/section-5-cold/second.py`). Read cold a third time on 26 Dec (Tom: "read section 5 cold"; "yes, make
the section 5 repairs"): twenty-five places, all repaired, the figures behind them in `runs/section-5-cold/third.py`; among them the
whole record's two uses, *freed*, and what "spread evenly over its place" means in each passage.*

*`plans/section-2-cold.md`, `runs/section-2-cold/check.py` (26 Dec 2026, Tom, asked whether to read §2 cold: "yes, read
section 2 cold"): the weight's section read whole for the first time, by a Claude new to it and by the one that keeps
the paper. 39 repairs, made on 27 December, and two points for Tom, ruled as R1887 and R1888 (Tom: "yes, make the
repairs and record both rulings"). The two: relations that recombine a and b and leave no ratio where it was have two
numbers free and not one, so 1/(1 + s + s²) is among them beside the Cauchy (R1686); and what stays the same under every
configuration is not only the paint, since a pair's law does (R1732). Among the repairs, a pendulum does not lie between
the two swings, and the lemniscate's nexus is at the ratio 1 as every pair's is.*

*`plans/part-2-cold.md`, `runs/part-2-cold/check.py` (27 Dec 2026, Tom, asked whether to read Part II cold: "yes, read
Part II cold"): the geometry, §7 to §11, read straight through by a Claude new to it and by the one that keeps the
paper, and the two lists put together. Forty-four repairs, made the same day, most of them a result joined to the wrong
thing or without the condition it holds under (KAL's slots, Mercator's formula, the least error along a link, what a
second vantage gives), and two points for Tom, ruled as R1889 and R1890 (Tom: "yes"): the picked point is the nexus and
the density map is centred at home, and a link walked back has its pair turned over and its one slope's sign changed.*

*The cases of the write in the world sorted (29 Dec 2026, Tom: "Add table and fix lines").* *Reads and Writes* §15a has a
table of fourteen, "The cases sorted"; a new case found goes in it as well as in a passage of its own.

*The physics paper's §6.4 read cold, seven changes (29 Dec 2026, Tom: "Make all seven changes").* Motion under a pull is
the "stepped pull", not the read–write cycle; SEP is told in §9.6 and CDW's blurs in §9.3; "the fine read" is "K places
laid on a row".

*The physics paper's §12 read against §13, six faults put right (29 Dec 2026, Tom: "yes").* "Exact on integer turns" has
its limit, the constants' sort (CST) is in §12.4, and the total in space (OCT) is told in full there only.

*The physics paper read cold, nine faults put right (29 Dec 2026, Tom: "yes, make the nine fixes to the physics
paper").* The abstract and §2 explain their words, §9 is "Ratios and slots, on data and in integers", §13.4 says when the
vantages have to agree.

*The physics paper's §2 shortened (29 Dec 2026, Tom: "yes").* The geometry in brief keeps the formulas and results the
later sections use, and points to *Reads and Writes* for the rest.

*The physics paper's opening shortened (29 Dec 2026, Tom: "yes").* The abstract, §1.1 and §1.3 no longer restate *Reads
and Writes* at length; what each vantage stands on before a bridge is told once, in §1.3.

*The physics paper's §13.1 shortened (29 Dec 2026, Tom: "yes").* Ten passages that restated *Reads and Writes* are five:
where sizes and N come in, what a corner carries, the two kinds of sweep, and where the rest is told.

*The physics paper's other runs moved (29 Dec 2026, Tom: "yes, move the other data runs into section 9").* From §13.1:
those on measured data to §9.6, those on primes and number fields to §9.7, word for word but for leads and openings.

*The physics paper's §13 tidied (29 Dec 2026, Tom: "yes").* The address and star-cluster runs (PBY, PIW, XMT, ENS, PLM, BLC, HYC,
CPV) moved from §13.1 to a new §9.5, the one-bit loop told once in §9.4, and quoted messages out of §13.3 and §13.4.

*`plans/cauchy-searches.md` (29 Dec 2026, Tom, asked whether to fix the wording and move the searches: "yes").* The five
searches of 10 and 11 December that stood in *Reads and Writes in Physics* §13.4, word for word, with the references only
they used; the paper keeps what they found and did not find. In the same pass seven faults of wording against later rulings
were put right there (R1821, R1877, R1945, R1954, R1955, R1964; the pool engine's events), §9.3 now "Slots laid on a read".

*The physics paper's §10 repaired (28 Dec 2026, Tom, asked whether to make the 50 repairs: "yes, make the 50 repairs to
section 10").* `papers/reads-and-writes-physics.md`: all 50, under four headings, 10.1 to 10.4. The plans of VSK and
HAF have a dated note each. From §11 the paper is still to be read.

*`plans/physics-cold-15.md`, `runs/physics-cold/fifteenth.py` (28 Dec 2026, Tom, asked whether to read it next: "yes"):
§13 of the physics paper, its last, where the vantages part, read by two Claudes new to it and by the one that keeps
the paper. 49 repairs listed, none made, with a new layout, the main passages drafted and one wording offered.*

*The physics paper's §12 repaired (28 Dec 2026, Tom: "yes, make the 38 repairs to section 12").*
`papers/reads-and-writes-physics.md`: 37 of the 38, row 37 kept for the reading of §13; §12 is 12.1 to 12.4, RWC's runs
3 and 4 are in §6.4.1 and TTC in §10.1. *Reads and Writes*' open questions go with it. From §13 the paper is still to
be read.

*`plans/physics-cold-14.md`, `runs/physics-cold/fourteenth.py` (28 Dec 2026, Tom, asked whether to read it next:
"yes"): §12 of the physics paper, what the sort changes and what is open, read by a Claude new to it and by the one
that keeps the paper. 38 repairs listed, none made, with a new layout and the main passages drafted; no ruling is
moved.*

*The physics paper's §11 repaired (28 Dec 2026, Tom, asked whether to make the 34 repairs: "yes, make the 34 repairs to
section 11").* `papers/reads-and-writes-physics.md`: all 34; §11 is "Where the predictions failed", 11.1 to 11.3. WVD's
plan has a dated note. From §12 the paper is still to be read.

*`plans/physics-cold-13.md`, `runs/physics-cold/thirteenth.py` (28 Dec 2026, Tom, asked whether to read it next: "yes,
read section 11 cold"): §11 of the physics paper, the predictions that failed, read by a Claude new to it and by the
one that keeps the paper. 34 repairs listed, none made, with nine passages drafted; no ruling is moved.*

*`plans/physics-cold-12.md`, `runs/physics-cold/twelfth.py` (28 Dec 2026, Tom, asked whether to read it next: "yes,
read section 10 cold"): section 10 of *Reads and Writes in Physics* read cold, 50 repairs numbered through, ten
passages drafted and nothing changed in the paper; the script works the section's mathematics again in a second or two,
its output in `twelfth.txt`.*

*That the numbers agree is a result (28 Dec 2026, Tom: "yes, record the ruling and put it in the physics paper";
R1928).* `papers/reads-and-writes-physics.md` §13.1: a passage after "Why they agree, and why they part", and the kind
of seam called Number (#) reworded: a mismatch questions the method first.

*The physics paper's §9 repaired (28 Dec 2026, Tom, asked whether to make the 45 repairs: "yes, make the 45 repairs").*
`papers/reads-and-writes-physics.md`: all 45, the section under four headings (9.1 two channels, 9.2 pairs that turn and
skies, 9.3 a read in slots, 9.4 the cycle in a loop). *Reads and Writes* §12 and C12.2 go with it, and the plan of BTL's
third run has a dated note. §13.3 still tells the reads in slots and in a loop with the same figures: for the reading of
§13. From §10 the paper is still to be read.

*`papers/matter-fraction.md` (28 Dec 2026, Tom: "give the prediction it's own paper and pull it out of the read write
paper"; R1927): Ω_m = 1/π, a numerical coincidence being watched, with why it is called one, today's figures, what is
waited for and the line at which it is dropped. It has nothing to do with the read–write cycle, and neither *Reads and
Writes* nor its physics paper names it. New figures from the surveys go here.*

*`plans/physics-cold-11.md`, `runs/physics-cold/eleventh.py` (28 Dec 2026, Tom, asked whether to read it next: "yes"):
the physics paper's section 9, LIGO to the reads in a loop, read by two Claudes new to it and by the one that keeps the
paper. 45 repairs listed, with 7 passages drafted, none made yet. The script works the section's figures and the
readers' points again (numpy and scipy, a few seconds), output in `eleventh.txt`.*

*The physics paper's §8 repaired (28 Dec 2026, Tom, asked whether to make the 45 repairs: "yes, make the 45 repairs").*
`papers/reads-and-writes-physics.md`: all 45. *Reads and Writes* §13 and its claims row go with it, and the plans of DUO
and FRD have a dated note each. From §9 the paper is still to be read.

*`plans/physics-cold-10.md`, `runs/physics-cold/tenth.py` (28 Dec 2026, Tom, asked whether to read it next: "yes"): the
physics paper's section 8, the qubit to Faraday rotation, read by two Claudes new to it and by the one that keeps the
paper. 45 repairs listed, with 7 passages drafted, none made yet. The script works the section's identities and the
readers' points again (numpy and sympy, a second or two), output in `tenth.txt`.*

*The physics paper's §7 repaired (28 Dec 2026, Tom, asked whether to make the 49 repairs: "yes").*
`papers/reads-and-writes-physics.md`: all 49, the section written through again, with one table of the read's interval
against the prior's in SPX, GCP and OCB. *Reads and Writes* §16 and essay 42 go with it, and the plans of GCP and HMD
and the second stock-take have a dated note each. The rows of §13.2 still tell the same runs nearly in full: whether
they are cut is for the reading of §13. From §8 the paper is still to be read.

*`plans/physics-cold-9.md`, `runs/physics-cold/ninth.py` (27 Dec 2026, Tom, asked whether to read section 7 of the
physics paper next: "yes, read section 7 cold"): parallax, its error, the five runs on measured distances and the
ladder, read by two Claudes new to them and by the one that keeps the paper. Forty-nine repairs listed, with six
passages drafted, none made yet. The script works the section's identities and the readers' points again (numpy, scipy
and sympy, about 8 s; its last parts draw samples and read `runs/gcp/run1.txt`), output in `ninth.txt`.*

*The physics paper's §6.5 to §6.8 repaired (27 Dec 2026, Tom, asked whether to make the repairs and record the wording:
"yes, make the 45 repairs and record the ruling"; R1923).* `papers/reads-and-writes-physics.md`: the four sections have
all 45. R1923 is the rule that comes of it, that what lies on an absorbing surface moves the dip's place as well as its
floor. *Reads and Writes* §13 and essay 40 have a figure put right, and the plans of ABR, RWX, DRN and RAP a dated note
each. `plans/to-do.md` asks for Anderson et al. 2008, whose table would say whether Galileo's miss is a copy's slip.
From §7 the paper is still to be read.

*`plans/physics-cold-8.md`, `runs/physics-cold/eighth.py`, `runs/physics-cold/eighth-ge.py` (27 Dec 2026, Tom, asked
whether to read them next: "yes", then "proceed"; no ruling): the physics paper's §6.5 to §6.8 read cold, by two
Claudes that had not seen the work and by the one that keeps it. Forty-five repairs, three passages drafted, and a
wording for Tom that refines R1502. Four sentences are wrong: an absorbing surface's floor is not the breaking squared;
the loss and the film add outright and not in quadrature; the film does move the dip's place; and it is not body rates
that free a chart of gimbal lock. The second script takes a directory with the wafer's data, which are not kept here.
Nothing in the paper is changed by it. From §7 the paper is still to be read.*

*The physics paper's §6.4.4 repaired (27 Dec 2026, Tom, asked whether to make the repairs and record the wording: "yes,
make the 27 repairs and record the ruling"; R1920).* `papers/reads-and-writes-physics.md`: §6.4.4 is written anew with
all 27, and has a passage of its own on whose curve it is. R1920 is the rule that comes of it, that a neighbour moves a
curve's width as it moves its height. *Reads and Writes* §13, essays 4 and 33 with the corrections list,
`papers/physics.md`, and the plans of DEN, OCD and ABR have the lines that go with them. What was done otherwise than
listed is in `plans/physics-cold-7.md`, "What was done". The rest of the paper, from §6.5, is still to be read.

*`plans/physics-cold-7.md`, `runs/physics-cold/seventh.py` (27 Dec 2026, Tom, asked whether to read it next: "yes, read
section 6.4.4 cold"; no ruling):* the seventh part of the cold reading of *Reads and Writes in Physics*, its §6.4.4:
what is taken as given, and the runs on measured ground, Březno, Birmingham and S2. Twenty-seven repairs, the section
drafted anew, and one wording for Tom, refining R1315. The script's eight parts (3 s) fit the measured values again.
Part 5 is the one to know, that a neighbour moves a curve's width as it moves its height; and part 3, that DEN's line
with the depth held at 2.0 m came of a stuck search. Checked: the fits by the script; Stray and others' article and
Blecha and Mašín's preprint. Not checked: the site model's column, whose file could not be had. Nothing in the paper is
changed.

*The physics paper's §6.4.3 repaired (27 Dec 2026, Tom, asked whether to make the repairs and record the wording: "yes,
make the 50 repairs and record the ruling"; R1917).* `papers/reads-and-writes-physics.md`: §6.4.3 is written anew with
all fifty, its title now "One curve, Gauss's total with no π, and the fine read". R1917 is the rule that comes of it,
that the pull at a place and Gauss's total are two sums. *Reads and Writes* §13, §16 and the closing, claims C13.6 and
CL.3, essays 17, 33 and 39 with their corrections list, and the plans of GSH, ACT, ACS and SEP have the lines that go
with them. What was done otherwise than listed is in `plans/physics-cold-6.md`, "What was done". The rest of the paper,
from §6.4.4, is still to be read.

*`plans/physics-cold-6.md`, `runs/physics-cold/sixth.py` (27 Dec 2026, Tom, asked whether to read it next: "yes, read
section 6.4.3 cold"; no ruling):* the sixth part of the cold reading of *Reads and Writes in Physics*, its §6.4.3: one
curve, Gauss's total with no π, the fine read, a survey's stations, what passes for a continuum, and overlapping lines.
Fifty repairs, with all six passages drafted anew, and one wording for Tom, refining R1301. The script's fourteen parts
(50 s) work out what the points rest on. Part 7 is the one to know, that ACT's rows are rods seen end on and point
masses in space do otherwise; and part 14, that a read's own places have a low peak where ACS had them never resonate.
Checked: the arithmetic by the script; Dampney's and Uieda's abstracts. Not checked: the books. Nothing in the paper is
changed.

*The physics paper's §6.4.2 repaired (27 Dec 2026, Tom, asked whether to make the repairs, with the cut in §13.4: "yes";
no new rule).* `papers/reads-and-writes-physics.md`: §6.4.2 is written anew with all forty-nine, its table redrawn, and
§13.4's "Gravity, reproduced" is cut to what each route needs and to the three runs told nowhere else, with the figures
in §6.4.2. *Reads and Writes* §13, essays 6 and 33, `papers/physics.md` and the plans of TWB, TWP, CRC and FRS have the
lines that go with them. What was done otherwise than listed is in `plans/physics-cold-5.md`, "What was done". The rest
of the paper, from §6.4.3, is still to be read.

*`plans/physics-cold-5.md`, `runs/physics-cold/fifth.py` (27 Dec 2026, Tom, asked whether to read it next: "yes"; no
ruling):* the fifth part of the cold reading of *Reads and Writes in Physics*, its §6.4.2, read geometry reading gravity
and the two densities. Forty-nine repairs, with drafts for seven passages. The script's twenty-one parts work out what
the points rest on; part 19 is the one to know, that the term for the delay of arrival in the two-body equations is the
harmonic coordinates' own, so the pulsar's 17.8σ is against leaving it out and not against sums taken at one moment, as
TWB read it. Checked: the arithmetic by the script, the three measured papers' figures in the papers. Not checked: the
page numbers of the classical sources. Nothing in the paper is changed.

*The physics paper's §6.4.1 repaired (27 Dec 2026, Tom, asked whether to make the repairs and record the wording for a
sheet's pull: "yes"; R1908).* `papers/reads-and-writes-physics.md`: the opening of §6.4 and §6.4.1 are written anew with
all forty-one. That a pull is not a look has a paragraph of its own and is told there only; the read–write cycle, the
orbit's own clock, the bounds on a tick and the late and aimed reads are the page's drafts, with the runs' failed
predictions in words. *Reads and Writes* §11, §13 and §15, claim C15.2, essay 38 and `plans/clk-plan.md` have the lines
that go with them. What was done otherwise than listed is in `plans/physics-cold-4.md`, "What was done". The rest of the
paper, from §6.4.2, is still to be read.

*`plans/physics-cold-4.md`, `runs/physics-cold/fourth.py` (27 Dec 2026, Tom, asked whether to read it next: "yes, read
section 6.4.1 cold"): §6.4's opening and §6.4.1 of *Reads and Writes in Physics* (lines 1051 to 1225), read as its
earlier parts were. The paper not changed. Forty-one repairs listed, one with a wording for Tom to rule on (R1576's
sheet); every formula was worked again and is right. Newton's pull from the present place gives no decay, so it does not
pass the double pulsar by itself; a fixed tick's turn of the axis in CLK is 2.4·10⁻² rad an orbit, backward, the run
having divided a wrapped angle; the energy's band goes as the step unless the write is taken in two halves; an orbit's
own clock keeps the ellipse at any number of steps, so what is left over is an even tick's; a pull has its direction
with nothing faced; and the text still has a pull as one read, a thing with a heat of its own and a handle on a tick,
against R1774, R1234 and R1877. The two paragraphs on the cycle are drafted whole. The check's output is beside it, in 9
seconds (it needs numpy and scipy).*

*The physics paper's §6.1 to §6.3 repaired (27 Dec 2026, Tom, asked whether to make them: "yes").*
`papers/reads-and-writes-physics.md`: §6.1 counts each direction by the receiver's cosine and says its letters, and has
the ISR run's failed prediction in words; §6.2 asks two things of a source, where its count is a half and where its
slope is half way, and says that near and far along a ray are another sense; §6.3 is written anew; §6.4.1 no longer
tells the plain count again; §11 has the K0 giants' two failures. What was done otherwise than listed is in
`plans/physics-cold-3.md`, "What was done". The rest of the paper, from §6.4, is still to be read.

*`plans/physics-cold-3.md`, `runs/physics-cold/third.py` (27 Dec 2026, Tom, asked whether to read them next: "yes, read
sections 6.1 to 6.3 cold"): §6.1 to §6.3 of *Reads and Writes in Physics* (lines 905 to 1019), read as its earlier parts
were, by a Claude new to it and by the one that keeps the paper. The paper not changed. Thirty-one repairs listed and
none needs a ruling; every formula was worked again and is right. The K0 giants' range was not complete, and the slopes
lack their errors; the corner is the receiver's cosine's and not any share of directions'; an image charge stands for
the charge gathered on a grounded ball; a source beside the foot mirrors only when its near and far edges pair; two
discs' reads give the distance only far off; the nearby stars' slopes were looked at after the run's predictions had
failed; and in space the front hemisphere is a vantage's reads taken together, not one read (R1772). §6.3 and the
corner's paragraph are drafted whole. The check's output is beside it, in 4 seconds; its last two parts need the star
tables of `plans/mag-plan.md` and `plans/gcn-plan.md`, which are not committed (it needs numpy and scipy).*

*The physics paper's §4 and §5 repaired (27 Dec 2026, Tom, asked whether to make them: "yes, make the 46 repairs").*
`papers/reads-and-writes-physics.md`: §4.1 says when time to contact is one; §4.2 has the three kinds of composition as
one rule and leaves the rest to §2; §4.3 has Γ and 1/τ as twice the standpoint's height; §4.4 and §4.5 say in words what
failed; §5.2 has the quasars with both errors and with who else finds the excess and who does not; §5.3 has the premise
as conformality, with Möbius's maps by complex analysis; §5.4 has the octant's own loop, and leaves the four later runs
on a spin's loop to §8.5 and §11; §5.5 says that the units settle what is an amount and another route parts the rest.
§8.5 and §11 say "a quarter of the sphere" where they had the hemisphere. What was done otherwise than listed is in
`plans/physics-cold-2.md`, "What was done". The rest of the paper, from §6, is still to be read.

*`plans/physics-cold-2.md`, `runs/physics-cold/second.py` (27 Dec 2026, Tom, asked whether to read them next: "yes"):
§4 and §5 of *Reads and Writes in Physics* (lines 519 to 874), read as its first part was, by a Claude new to it and by
the one that keeps the paper. The paper not changed. Forty-six repairs listed and none needs a ruling. The loop of two
quarter turns and back leaves 120° and not 90°; the quasars' excess has been found again by others and is not seen in
two other samples, and the odds against its colour slices are about 0.06 on the errors its run's own check gives; the
phase no purity moves is where the loop encloses a quarter of the sphere; Γ is twice the height of the line's
standpoint; a boost keeps the shapes of small figures of stars and not how far apart they stand; Liouville's theorem is
not the sphere's; hydrogen's 1.0018 is the electron's moment less the proton's motion. A wording is drafted for the
quasars. The check's output is beside it, in under a second (it needs numpy and mpmath).*

*The physics paper's opening and §1 to §3 repaired, R1901 and R1902 (27 Dec 2026, Tom, asked whether to make the 47
repairs and record both wordings: "yes, make the repairs and record both wordings").*
`papers/reads-and-writes-physics.md`: before the abstract stand three paragraphs, what is new, letters and words, and
how the paper is kept, with the prediction's standing said there; its history is the last part of
`papers/reads-and-writes-changes.md`, and a new note on the physics paper goes at the end of that part, one on *Reads
and Writes* above it. §1.2's first test is "Change the units", each base unit by a factor of its own, and "scaling" in
that paper means that; making the world larger is another change wherever a law has an amount in it. §1.3 has the full
account of what the DHV declares, that the 1 is a length, and §2 those of the read, the total, what is a relation space
and what an extent is; elsewhere they are pointed to. "Code and data" has CDW, CHN, CRC, FRM, FWD, GRH, HYP, RLL, RUT,
RWC and VGT. What was done otherwise than listed is in `plans/physics-cold-1.md`, "What was done". The rest of the
paper, from §4, is still to be read.

*`plans/physics-cold-1.md`, `runs/physics-cold/first.py` (27 Dec 2026, Tom: "yes, read the physics paper cold"): the
opening of *Reads and Writes in Physics* and its §1 to §3 (lines 1 to 590), read by a Claude new to it and by the one
that keeps the paper; the rest is to follow a part at a time, a page each. The paper not changed. Two points for Tom,
each with a wording drafted: the front matter is 107 lines of the paper's history, some of it since ruled otherwise,
with a third of a page to stand in its place; and the first test, "scale the world", is not the change of units it
names, and lets a mass or a lifetime through as no amount. Forty-seven repairs listed, about half a condition that a
sentence has lost: a mass speeding up is seen behind where it is and pulls ahead, so the abstract's "seven times as far
along its acceleration as the look points" is of a mass at rest for the moment (computed for a charge; the 7/2 is
§6.4.2's); an extent is had from two slopes and not from their ratio; the density's gradient per ln s; the turn that
leaves the map as it was, with both sides of home counted. The check's output is beside it, in two seconds.*

*`plans/section-5-cold-4.md`, `runs/section-5-cold/fourth.py` (27 Dec 2026, Tom: "Read section 5 cold"): the whole of
§5 read for the fourth time, now that it is cut (`plans/section-5-cuts.md`), by a Claude new to it and by the one that
keeps the paper. The cut broke no pointer, and nearly every figure came out again. Two points for Tom, each with a
wording drafted: "What the next read is" counts two ways to take the next read and the first page's own write is a
third, and "orientation" is said both of the direction faced, which every write moves, and of which way round the ring
runs, which nothing in a cycle changes. Thirty-five repairs listed, sixteen of them a condition that a sentence has
lost: the bound on a most to K, "never over twice" and the ¾ for a lean want K the least whole number large enough and
not the nearest (exact; 1.335 against a bound of 1.186), and a sum of relations goes to the Cauchy as the largest
|c_k|ⁿ and not as |c₁|ⁿ. The check's output is beside it, in four seconds. The repairs were made the same day and the
two wordings ruled as R1896 and R1897 (Tom: "yes"): there are three ways to take the next read, with K held, with K
free, and by the handover, and one of them is put in; and an orientation says which place is home, which a write moves,
and which way round the ring runs, which it does not.*

*`runs/r1958-hold/check.py` (29 Dec 2026, Tom: "check the 15a case"; "Record it"): §15a's "What a hold costs" as R1958's
case, written after the reading. The places a hold cannot tell apart are 2K with K about π/2 times the greatest push
over the hold, and each is an equal share of the Cauchy wherever home stands; standard library only. C5.92.*

*`plans/section-15a-cold.md`, `runs/section-15a-cold/check.py` (27 Dec 2026, Tom: "Read section 15a cold"): the write
in the world, with the five passages that came into it from §5 the day before, read straight through by a Claude new to
it and by the one that keeps the paper, and its cited papers looked up by a third. One point for Tom, with a wording
drafted: for a thing that holds still the layer of rock does all of the write's rule and not the keeping alone, its
pieces being just as wide as home's last step at every act (exact), and for a thing that moves two things do keep one
place at each act, the grain by an answer that leans and a home in a row of hollows sharply, with K held. Thirty
repairs listed, fourteen of them figures or statements that want a condition: the ridge's 70 and 24 in a hundred are 75
and 25 on a round top, a block's far parts come to 0.51 and not 0.50, a steady thing gets nothing for a longer reach.
All were made the same day and the wording recorded as R1895 (Tom: "Repair and record both"). The check's output is
beside it, in seventeen seconds.*

*`plans/section-10-11-cold.md`, `runs/section-10-11-cold/check.py` (27 Dec 2026, Tom, asked whether to read §10 and §11
cold: "yes"): space and the numbers' owners, read by the Claude that keeps the paper alone, the two helpers having
stopped at a usage limit, so the citations were not looked up. Two points for Tom, with wordings drafted: R1919's "the
rest never", where the run went a hundred acts, and §11's key, which gives the rule for the place across with no word of
R1919. Four repairs: "under the handover" said where the next place is even, "kept reads tell" twice, the small loop's
letters, and Niven's shares said of slopes. Lambert's chart, first taken for two measures in one sentence, stands.
Output in `check.txt`, a second.*

*`plans/opening-claims-cold.md`, `runs/opening-claims-cold/check.py`, `runs/opening-claims-cold/new_rows.py` (27 Dec
2026, Tom, asked whether to read them cold: "yes, read the Opening and the claims page cold"): the first page and the
Opening of *Reads and Writes*, and the claims page's head and its 348 rows, each row held against its paragraph, by
three Claudes new to them, a share each, and by the one that keeps the paper, and the lists put together. A hundred and
five repairs and one wording for Tom, on what a sharp answer is wanted for; the repairs made and the wording recorded
as R1893 the same day (Tom: "Repair and record both"). Most were a row that had lost its condition, and the ones that
mattered most were where the claims page misled an evaluator: a term translated so that its formula is false, and kinds
that sent the reader to the wrong check. It has a kind `argued` since, for what rests on an argument on paper, and 374
rows. `new_rows.py` works out what the added rows say where the paper gave no script.
`runs/opening-claims-cold/check.py` counts the claims page as it stands, so its part [2] changes when a row is added.*

*`plans/part-3-cold.md`, `runs/part-3-cold/check.py` (27 Dec 2026, Tom, asked whether to read Part III cold: "yes, read
Part III cold"): a and b in other stuff, §12 to the Closing, read straight through by two Claudes new to it, half each,
and by the one that keeps the paper, and the three lists put together. Sixty-eight repairs, made the same day, most of
them a result that had lost its condition, or a kill that went untold, when the part was cut down from the run records;
one run that went against the read (KNV) was listed as a win for it. Two points for Tom, ruled as R1891 and R1892 (Tom:
"yes"): a thumb splits the same primes as the thumb 1 only where it is a fraction, and a prime ratio is one relation
not two composed with nothing taken out, the nexus the one relation that is its own mirror up to a turn beside home and
the horizon.*

*`plans/section-1-5a-cold.md`, `runs/section-1-5a-cold/check.py` (26 Dec 2026, Tom, asked whether to read §1 and §5a cold:
"yes"): the definition and the mechanism read by a Claude new to them and by the one that keeps the paper. 32 repairs, all
made the same day, and one point for Tom, ruled as R1886 (Tom, of both: "yes"): the beam, the plank and the wall drive the
thumb, and none of them sets the next read. One exact line lacked a condition: two things pushing on what divides them level
it at the share only where each push goes as its amount and once as its arm or against its room.*

*`plans/section-6-cold.md`, `runs/section-6-cold/check.py` (26 Dec 2026, Tom, asked whether to read §6 and §6a cold: "yes"):
the two vantages and the whole numbers read by a Claude new to them and by the one that wrote part of them. 24 repairs, all made
the same day, and one point for Tom, ruled as R1885 (Tom, of both: "yes"): the single vantage declares nothing beside what the first
page puts in. One exact line lacked a condition: the join's crossings tell the sign only where the steps all go one way round, or
each is under an eighth.*

*`plans/two-atoms.md`, `runs/two-atoms/check.py` (25 Dec 2026, Tom: "yes, look up the two atoms"): whether two atoms on a
crystal hop toward each other, for R1852's second way. By Knorr and others 2002, copper atoms on copper hop by whole
spacings, so the step is alike; but the pull goes up and down with distance and is a push close in, so the hops lean
toward a ring four or five hops off, and not toward the atom. §5 and R1852 were put
right by it the same day.*

*`plans/fit-step.md`, `runs/fit-step/check.py` (25 Dec 2026, Tom: "yes, look into what could fit the step"): what could
fit home's step to a moving thing's own move, with nobody saying how large that is. Three ways: the last side as well as
the last step kept, the step growing by a share when a side repeats and shrinking when it turns (Jayant 1970); home
a thing of the same kind as the one it follows; and the thing pushing on the ends of the piece it is in. Ruled the
same day as R1852.*

*`plans/halving-world.md`, `runs/halving-world/check.py` (25 Dec 2026, Tom: "yes, look for something that takes steps
like this").* A layer of rock that breaks at the middle of each piece keeps one of two sharply, act after act, with steps
that halve; for a thing that moves, none found. Ruled (R1849; §15a "A layer that breaks").

*`plans/one-step.md`, `runs/one-step/check.py` (25 Dec 2026, Tom: "yes, run the stock-take of the first page").* The
first page read cold by a Claude new to it (`runs/carrying/check.py`, R1850, two of its findings): what holds, the weakest link (the write), ten smaller findings with a
repair for each (all acted on the same day), and one rule for home's step that serves a thing that moves and one that holds still
(ruled, R1847; §5 "One rule for the step").

*`plans/salzmann-1962.md` (25 Dec 2026, Tom: "yes, read Salzmann 1962 and check our argument").* The paper R1829, R1830
and R1842 lean on, read whole: what each of our facts rests on in it; the even count from his Satz 5.5 in a paragraph;
and R1842's result without his list of planes. Read for a break by a second Claude. The note for the
specialist stays as it is (Tom, the same day).

*`plans/odd-count.md` (25 Dec 2026, Tom: "yes, work out what an odd count leaves"; ruled the same day, R1841, in §2
"What the even count is for").* Any count of 3 or more places right round every read, odd or even, leaves only the
ordinary relation space, with one place across from every home; the even count makes that place one of the read's own.
`runs/odd-count/check.py`. *Reads and Writes* §2's thirteen passages on the read were read cold and tightened the same
day, under the head "What the two things put in do".

*`plans/near-places.md` (25 Dec 2026, Tom: "yes, work out whether that clause has to be put in"; ruled the same day,
R1840, in §2 "One read between any two").* That any two places have at least one read between them cannot go: a torus
with its reads in three directions has the rest, and no mixture. It is enough said of places near each other, since
the K places close every read. `runs/near-places/check.py`.

*`plans/spin-one-number.md` (25 Dec 2026, Tom: "yes, check the spin passages"; ruled the same day, R1839, in §13 "Many
rings" and §15 "Off that ring").* Whether all the papers say of spin keeps to R1837's one number. How one pure state
stands to one other does, at any phases; how all of them stand takes two. So a spin's a and b stand on many rings, one
for each phase, and the sizes say how far along and not which ring. Two sentences of §15 (what a later read gives
back) held on one ring only, and R1645's "every superposition" is not one relation space. No measured result moves.
`runs/spin-one-number/check.py`. Read over since (25 Dec): what is given back by a mixed third party depends on the
meeting, a plate in one way or a turn each way, and §15 names it (`mixed.py`).

*`plans/clauses.md` (24 Dec 2026, Tom: "yes", to listing every separate claim inside the first page's four things; the
move's correction ruled, R1836, the one number, R1837 (25 Dec), with §2 "One number", and the side of home off the
first page, R1838; the rest not ruled).* What fails without each. Two can come off, the side of home and "something
keeps one place". One was used and not said, that one number tells how a and b stand; K of 2 or more gives it where
reads are closed up. And R1831's move was worded wrongly: the next home is at the middle of what all the kept places
leave together, not of the last one. "The surface" (25 Dec): that the places of three members are a surface comes out
of one number to a read and of how reads cross, and the first page says so (R1844); it is in print, and the sources are given there. `runs/clauses/check.py`.

*`plans/ridge.md` (24 Dec 2026, Tom: "yes", to look at whether a ridge could keep one place of the K; ruled the same
day, R1835, in §5).* Something set just on a ridge and pushed toward the thing keeps one place of the K, once and with a
jump. For another act a ridge must stand where it came to rest, with less push each time. An ideal stream that forks
evenly doubles a floating thing's share at each fork, on another law than the stage's. What keeps one of K, act after
act, stays open. `runs/ridge/check.py`.

*`plans/next-home.md` (24 Dec 2026, Tom: "yes, look into the next home"; ruled the same day, R1833, in §5).* What could
put the next home at the kept place. Something that yields to a push toward the thing and stays, as a needle does: where
it rests is both the place kept and the next home. A hold limits it to what one read of as many places leaves, and it
gets there without a jump, so what keeps one place of the K at each act stays open. `runs/next-home/check.py`.

*`plans/stretch.md` (24 Dec 2026, Tom: "yes, look into the stretch"; ruled the same day, R1832, in the paper's
§5).* What in the world does the handover from one read to the next. A turn gone through K times from a known start is the handover with
no place stretched; machines that meet their own like do the stretch each cycle (Kuznetsov 2005); unbuilt, only the
Mixmaster step, uneven and unobserved. A kept place that sets the next home saves both reads and goes.
`runs/stretch/check.py`.

*`plans/row-and-mark.md` (24 Dec 2026, Tom: "yes, work out whether they come from the record"; ruled the same day,
R1834).* Whether the row, the mark and *same or different* that R1716 puts in for the whole numbers are the record's.
They need not be: the mark is a ring's home, same or different is the read's, and one ring's places lie among
another's exactly where the first count divides the second. What a row takes is a step taken again that never comes
back; the four things on the first page use *again* already, and it is not derived. A record can be a row where it
keeps what its places leave together; that only a record can (R1704) is not shown. In the paper, the first page and §5
"What a row takes". `runs/row-and-mark/check.py`.

*The scrolling explainers retired (24 Dec 2026, Tom: "retire them.").* The nineteen explainers written in draw from the
essays (29 Oct to 25 Nov) had fallen behind the corrected essays, which are working notes for AI now. `explainers.html` is
gone, with its links on `essays.html` and `demos.html` and its part of the smoke test; draw takes the scenes down in its own
repository. Essay 10's card keeps its link to the Tangent Bridge explainer, which is about draw's format and stays. The
page as it stood is in the history at 9bb6edf2; SPN's entries that name it (R610, R611, R746 to R750 among them) are the
record.

*`plans/next-read.md` (24 Dec 2026, Tom: "yes, go back to the write"; ruled the same day, R1831).* What the next read is once a place is kept. A
kept place's two ends are not across from each other, so not a relation space by themselves. On from there by a move,
the next home at its middle, a bit a read; or by the handover, a stretch and no move, log₂ K. The same record at K = 2.
In the paper, the first page and §5. `runs/next-read/check.py`.

*`plans/nts-plan.md` and `runs/nts/` (24 Dec 2026, Tom: "what's next"; "plan the nexus between two streams"; held, not
ruled).* NTS run 1: the nexus between two streams. Two amounts, ln a = c − L/2 and ln b = c + L/2, with a shared walk c
and their own parts in L; RTM's moved-pivot cycle reads the relation u = (2/π) atan(b/a), and as the baseline a against
a fixed unit. The law's depth is taken act by act from the step in u, sech(X)/π times the step in the logarithm, from
the streams alone. Four predictions committed first (5a8dfe5), all held: both cycles on the act-by-act law; with a
shared part ten times the own parts the relation 1.0 to 1.7 bits deeper, as the laws give; the held stream in the
first-passage shape. The stream never crossed its nexus. Script `nts.py`, output `run1.txt`, reproduced by diff. Run 2
(Tom: "plan the measured pair"; predictions e4803cd): the relative humidity at Jena, VPact/VPmax, against each pressure
read against its median, with MBM's law from each stream's own first passages; all four held: each cycle within its
law's band, the humidity deeper than VPmax and shallower than VPact as the laws order them, counts exact in rational
arithmetic; seen after, the humidity below its law by 0.14 to 0.29 bits. Script `nts2.py` (takes the zip, checks its
sha256), output `run2.txt`, reproduced by diff. Run 3 (Tom: "plan the crossing"; predictions feb5b0a): a share that
wanders across its nexus, ln(b/a) a walk held about 0; all four held: the depth on the act-by-act law at every distance
from the nexus, shallowest at a = b by 0.72 to 0.79 bits as the laws give; seen after, crossings of the nexus missed 4
to 40 times as often as other acts, because the cycle's halvings from the join put an edge of the kept slot at the
nexus, the K = 2 read's edge (R1677); a control crossing (L = ±1) and that line were added after the first run. Script
`nts3.py`, output `run3.txt`, reproduced by diff. Run 4 (Tom: "yes", to testing whether moving the pivot's first place
moves the mark; predictions 3421359): run 3's streams read by two cycles, the pivot starting at ½ and at u(L = 1); all
four held: the mark follows the start (the nexus under the first, L = 1 under the second, L = −1 under neither) and the
depth does not. Script `nts4.py`, output `run4.txt`, reproduced by diff. Run 5 (Tom: "yes", to testing why the measured
humidity sits below its law; predictions 0a29696): MBM run 3's law written over spells, the humidity's spells classed by
thirds of how far the temperature moves across the hour, and the humidity's steps shuffled; H2, H3, H4 held, H1 killed:
the shortfall is in the order of the steps, gone when shuffled, but the temperature's spells carry little of it. Script
`nts5.py` (takes the zip), output `run5.txt`, reproduced by diff. Run 6 (Tom: "yes", to the drift test; predictions
eb0cb36): the humidity rebuilt from its own steps with signs drawn afresh, in shuffled day blocks and in shuffled hour
blocks; D1, D2, D4 held, D3 killed: the steps run one way, but the excess over the law goes under every surrogate, day
blocks included, so it is not in the order within a day; every surrogate also loses the humidity's bound. Script
`nts6.py` (takes the zip), output `run6.txt`, reproduced by diff. Run 7 (Tom: "yes", to the bound test; predictions
f4e4451): the humidity's shuffled steps held inside its bound, and the law written over thirds of the humidity's own
share; B2, B3 held, B1 killed, B4 killed at 80 minutes only: the bound does not carry the excess; the pace by where the
humidity stands does, the law so written meeting the cycle at 10 to 40 minutes and at the edge at 80. Script `nts7.py`
(takes the zip), output `run7.txt`, reproduced by diff.

*`plans/wsc-plan.md` and `runs/wsc/`* — WSC, the write's rule against the standard coder (25 Dec 2026; Tom: "Write the
test plan"; an exception to R1698 for this test alone). *Planned, not run.* Six recorded streams, each a relation of two
amounts alike in kind, named and not opened. `machine.py` runs every rule one way and counts bits by one code; `size.py`
(twelve seconds, `size.txt` beside it) sizes the test on made-up streams, and there half the last step (R1857) keeps
farther than the standard coder at the same bits for most things that move, and farther than the mean of ten steps for
all. So the claim on trial is expected to fail, and the plan says it would not persuade.

*`plans/byt-plan.md` and `runs/byt/`* — BYT, whether a measured stream holds a byte (25 Dec 2026; Tom: "yes", to
planning the search; predictions d3deb2d). The law's depth measured on every stream of the Jena file before any cycle;
the four deepest run through NTS run 2's cycle. Run 1: all held; no stream holds a byte, the share Tpot/T_K the deepest
at 7.06 bits, deeper than the pressure by the law's gap. Script `byt.py` (takes the zip), output `run1.txt`, reproduced
by diff. Run 2 (Tom: "yes", to a finer stream; predictions 161a80f): the Earth's field at five USGS observatories, a
week of one-second values from geomag.usgs.gov, not committed, checked against `obs2.sha256`; Y4, Y6, Y7 held, Y5 killed
at Sitka: the field holds a byte at middle and low latitudes, the depth set by the record; under the auroral zone it
loses it. Script `byt2.py` (takes the data directory), output `run2.txt`, reproduced by diff. Run 3 (Tom: "yes", to how
deep the field itself goes; predictions bd79519, amended before the run 1e8881d): February 2025 at Boulder,
Fredericksburg and Honolulu (ten days), not committed, checked against `obs3.sha256`; Q2, Q3, Q4 held, Q1 killed: the
field's own depth is set by its daily swing, 11 and 10 bits, and the cycle holds no deeper. Script `byt3.py`, output
`run3.txt`, reproduced by diff. Run 4 (Tom: "yes", to checking ten-a-second data and planning the read-rate test;
predictions 9be81db): the field's vector at Boulder and Fredericksburg, February 2025, ten values a second, not
committed, checked against `obs4.sha256`; R1 to R4 held: read ten times as often, the cycle reaches the field's depth
ten times sooner, at the same pace in acts, and settles near 11, reaching 12 only for hours. Script `byt4.py`, output
`run4.txt`, reproduced by diff. Run 5 (Tom: "yes", to testing whether the day is the right time to set the field's depth
by; predictions 6d3b839, amended before the run d0d3150 for flagged runs over a day, and after it d7a0489 for unflagged
bad values): 2024 at Boulder (1 January to 8 July) and Fredericksburg (17 April to the year's end), one second, not
committed, checked against `obs5.sha256`; T1 to T4 held: read once a second for long enough, the cycle settles near 10,
set by its own time to win back a level, not at the day's 11. Scripts `byt5.py` (as planned, `run5.txt`) and `byt5b.py`
(corrected, `run5b.txt`), both reproduced by diff. Run 6 (Tom: "Plan the rate test"; predictions 3d479b2): run 5's
stretches read at one act a second and at one in ten seconds; U1 to U3 held: on one span the slower read settles lower,
by 1.00 and 0.71, near 9, its cycle's measure. Script `byt6.py`, output `run6.txt`, reproduced by diff. Run 7 (Tom:
"Plan the Boulder test"; predictions b57fd24): V1 to V5 held: Boulder's further drop is the 10 May 2024 storm's, which
took both rates to 7, the slower read needing ten times as long to climb back; outside it Boulder drops 0.67, as
Fredericksburg's 0.71. Script `byt7.py`, output `run7.txt`, reproduced by diff. Run 8 (Tom: "Plan the walk test";
predictions 6676ece): Y1 and Y4 held, Y2 and Y3 killed: at Fredericksburg the field steps with the rate 0.90 a tenth, as
a shuffled walk of its own steps does, 0.90; the staircase predicted from its median time in a slot is not there. Script
`byt8.py`, output `run8.txt`, reproduced by diff. Run 9 (Tom: "Plan that test"; predictions fdac427): the field-alone
stage on 2023 only; Z1 and Z2 killed as planned, then Fredericksburg's 2023 found to hold unflagged values not the
field's and Boulder's three bad single seconds; the cycle not run. Script `byt9a.py`, output `run9a.txt`, reproduced by
diff; `byt9.py` not run; checksums `obs9.sha256`. Run 10 (Tom: "Check the 2024 jumps"; predictions 2bbc7f4):
Fredericksburg's 2024 one-second changes over 20 nT, all 21 clusters local (set against Tucson, Newport and Bay St.
Louis), taken out by a rule; C1 held, C2 to C5 killed: cleaned, Fredericksburg settles at 10.28 at one act a second and
steps 1.22 a tenth of the rate, not 0.90; walks read so step 0.63 to 1.00. Script `byt10.py`, output `run10.txt`,
reproduced by diff. `bursts.py` (Tom: "Check run 4's data"): runs 2 to 4's data checked by run 10's line; none in runs 2
and 4, one burst at Honolulu in run 3 that leaves its day measure at 10; output `bursts.txt`, reproduced by diff. Run 5c
(Tom: "Rerun run 5b"; predictions 46ad20e): run 5b with run 10's rule; U1 to U4 held: Boulder as run 5b;
Fredericksburg's mean from 60 days in 10.051, not 9.689, still near the account's 10. Script `byt5c.py`, output
`run5c.txt`, reproduced by diff. Run 11 (Tom: "Plan the step test"; predictions 2c882e7): the cycle with its pivot
moved, set on the value, or left, at each step deeper; V1 held, V2 and V3 killed: set on the value, Fredericksburg steps
0.891, not 1.217, near n*'s 0.782. Script `byt11.py`, output `run11.txt`, reproduced by diff. Run 12 (Tom: "Plan the
Boulder step"; predictions 480a441): the centre cycle with Boulder's 10 and 11 May storm, and Fredericksburg's 10
October, taken out and the field joined; B1 and B2 killed the other way: the storm is all of Boulder's step above n*,
which without it steps 0.763, not 1.073; the plan's line took the cycle's level after the storm as n*, and the cycle
sits 0.6 to 1.1 above it. Script `byt12.py`, output `run12.txt`, reproduced by diff. Run 12b (Tom: "Recompute n star";
predictions 1843185): n* on run 12's field with and without the storm days, the field alone; N1 and N2 held: Boulder's
n* without the storm steps 0.695, its centre cycle's 0.763 within 0.07 of it; the two days were most of n*, its leaves
at depths 9 and 10 falling from 24 and 70 to 1 and 4, so n* there is a thin measure. Script `byt12b.py`, output
`run12b.txt`, reproduced by diff.

*`papers/archive/rw-2026-12-30/` (30 Dec 2026, Tom: "Archive the papers").* *Reads and Writes* and *Reads and Writes in Physics* as they stood, with their state page, map, claims and change log, archived with the rulings they were written under. The record, not in force; the files at the old paths in `papers/` point here, and the rewrite from `plans/relation-space-note.md` will stand there. `runs/rw-map/build.py` and `checks.sh` read the archived copies.

*`docs/archive/rules-2026-12-30.md` (30 Dec 2026; Tom: "we should archive the rulings and revaluate them"; "I don't want to constantly fight them").* The rulings' rule lines as they stood, archived word for word: `docs/rules.md` in full and `CLAUDE.md`'s standing rules and keep-the-case section. The record, not in force; the note governs.

*`docs/keep-the-case.md` (24 Dec 2026, Tom: "yes, shorten the keep the case section").* The October text of `CLAUDE.md`'s
"keep the case" section, moved word for word, with a list of what later rulings changed in it. `CLAUDE.md` keeps the
rule in today's letters: a and b are relations with no size, A and B sizes, and a conclusion that crosses names its
bridge. No ruling changed.

*`papers/k-note.tex`, `papers/k-note.pdf` (25 Dec 2026, Tom: "yes", to rewriting the note round a shorter argument).*
R1830 and R1841 in standard terms, the one to send (`plans/to-do.md`). Two pages, seven steps, two questions: a
collineation on every line with no fixed point there gives the real projective plane, by Salzmann's list of planes;
with a finite count and naturality the moves are SO(3). In the project's words it is R1842. Build: `pdflatex` twice, in `papers/`.

*`papers/k-note-long.tex`, `papers/k-note-long.pdf` (24 Dec 2026, Tom: "yes, write the note for a specialist"; `k-note`
until 25 Dec).* The long version, which does not use the list of planes. R1830's
argument in standard terms: a natural pairing without fixed points on every line, induced by a collineation, gives the
real projective plane and SO(3). Since 25 Dec 2026 (Tom: "yes, add the new
argument to the note") a second theorem too, R1841's: any count of 3 or more on every line, odd or even. Four pages,
four questions. `papers/crossing-note.pdf` is the older one. Build: `pdflatex` twice, in `papers/`.

*`docs/rules.md` (24 Dec 2026, Tom: "yes, shorten the rules file").* The standing rules for new writing in full, moved
word for word from `CLAUDE.md`, which every session loads and which had grown from 39 KB to 272 KB in two weeks.
`CLAUDE.md` keeps a line or two for each rule, in the same groups and order, about 90 KB in all; the full text stands
where the two differ. A new rule goes in both. No ruling changed.

*`plans/to-do.md` (24 Dec 2026, Tom: "first create a project to do list for things you need me to obtain or people we
should contact").* What only Tom can get and who to ask: books, papers behind a login, people, each with what it would
settle. A session that is blocked on such a thing adds a line there; rulings waiting on Tom stay on the state page.

*R1830 (24 Dec 2026, Tom: "yes, record the ruling and change the first page").* The first page of *Reads and Writes*
puts in two things for the read, a third possible and K places on every read; one place across and no member preferred
are results. `plans/k-for-across.md` has the argument and the ruling.

*`plans/k-for-across.md` (24 Dec 2026, Tom: "yes, work out whether K can replace that clause").* K places said of
every read give what lies across, and that no member is preferred, so the read could rest on two things. An argument
in eight steps, with a statement in standard terms; not ruled. *Reads and Writes* §2 "The K places in place of the
clause"; C2.27. `runs/k-for-across/check.py` works what fails when a part is dropped.

*`papers/crossing-note.tex`, `papers/crossing-note.pdf` (24 Dec 2026, Tom: "yes").* R1829's argument in standard
mathematical terms, three pages, for a specialist to check: a theorem on compact two-dimensional projective planes, its
proof from Salzmann 1975, and three questions. It uses none of the series' words. Build with `pdflatex` in `papers/`;
change the two together. The account is in `plans/crossing-source.md`.

*`plans/twisted-band.md` (24 Dec 2026, Tom: "yes, work out the read on the twisted band").* Salzmann's third kind of
surface of reads: its closed reads are the ball's, its open ones have no K places that hold them whole, and three
members alike are on it for α between −2 and −1. *Reads and Writes* §2 "The read on the twisted band"; C2.26. Check:
`runs/twisted-band/check.py`, its output beside it.

*`runs/one-across/kinds.py` (24 Dec 2026, Tom: "yes").* The theorems behind R1828 looked up: Salzmann 1969 for closed
reads crossing, Bass 1980 for moves that stretch nothing. The script shows his three kinds of surface of reads in one
plane cut three ways, and that only the ball has a place across on every read. *Reads and Writes* "The model on one
page" and §2; C2.23; the end of `plans/one-across.md`.

*`plans/crossing-source.md` (24 Dec 2026, Tom: "yes, look for the source").* The source for crossing naming the ratios:
Salzmann 1975, for planes whose every place can be carried to every other. The steps, with what lies across from each
place, are argued to do that, in place of `plans/nearness.md`'s sketch, which had a hole. An argument on paper, no
script. Ruled since (R1829). *Reads and Writes* §2 "Crossing names the
ratios"; C2.25.

*R1828 recorded (24 Dec 2026, Tom: "yes").* On each read every place has one other across from it; that what lies
across from a home is itself a relation space, and that reads cross, then come out. *Reads and Writes* "The model on
one page" and §2; C2.23; `plans/one-across.md`.

*`plans/three-sides.md` (24 Dec 2026, Tom: "yes, work out the gap").* The first page's premises fail on the triangle of
places with no part negative (§1, R240): reads need not cross in it and a step leaves it. The steps force the side of
home each member stands on to count, which makes four triangles, one vantage's hemisphere; no number changes. Ruled
since (R1827). *Reads and Writes* "The model on one page", §1, §2; C2.24. Check: `runs/three-sides/check.py`, its
output beside it.

*`plans/one-across.md` (24 Dec 2026, Tom: "yes, work out whether it can lose that clause").* What lies across from a
home need not be put in as a relation space: one place across from each, on each read, is enough, and the crossing of
reads comes out too. It cannot go with nothing in its place. Ruled since (R1828). *Reads and Writes* §2, C2.23. Check:
`runs/one-across/check.py`, its output beside it.

*The thumb in eleven essays' notes (24 Dec 2026, Tom: "yes, correct the note in the eleven essays").* The note of 20
December in essays 2, 13, 17, 26, 31, 35, 37, 39, 41, 43 and 54, and the README, called the thumb a metaphor; it is the
gap from the pivot to the picked point, and the read's unit (R1757, R1822).

*Essays 1, 16 and 42 put right for R1821 and R1822 (24 Dec 2026, Tom: "yes, fix essays 1, 16 and 42").* One read of K
slots leaves log₂ K bits, one bit at K = 2; the thumb ends at the corner and is not the corner. Essay 43's
"its thumb is the corner" put right the same day ("yes, fix that line in essay 43").

*R1820's words carried to Parts II and III (24 Dec 2026, Tom: "yes, reword Parts II and III").* *Reads and Writes* says
ratio for b/a throughout; the shares left are parts of a whole; §15 says where "norm" has its wider classical meaning.
Claims unchanged.

*R1826 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the ruling and swap nearness for reads").* The
moves between a read's K places take reads to reads, and nearness comes out. *Reads and Writes* "The model on one
page" and §2; C2.21, C2.22; `plans/nearness.md`.

*R1825 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the relation ruling").* A relation is a and b
together, how the two stand; "relation a" and "relation b" name its two members, and neither is a relation by itself.
Written in numbers it has a norm and a sign, which the ratio has not. *Reads and Writes* §1 "What a relation is", C1.10;
the claims are unchanged.

*`plans/nearness.md` (24 Dec 2026, Tom: "yes, work out whether nearness can be left out").* It can, if a move takes
reads to reads; not if it keeps the weight alone. Ruled since (R1826). *Reads and Writes* §2, C2.22. Check:
`runs/nearness/check.py`, its output beside it.

*R1824 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the ruling and change the first page").* That
no member is preferred is enough, and that no place is comes out of it with K places alike on every read. *Reads and
Writes* "The model on one page" and §2; C0.4, C2.21; `plans/preferred-place.md`.

*R1823 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the members and records ruling").* a, b and c
are members, never parties; a record is what the world keeps; reads kept together are kept reads. *Reads and Writes* is
reworded so, six headings with it; the claims are unchanged. The plans, the scripts and the essays keep the old words.

*`plans/preferred-place.md` (24 Dec 2026, Tom: "yes", to working out the row on some place preferred).* With no member
preferred and K places alike on every read between them, no place can be; a preferred place needs a read without its K
places, and is then the third member. Ruled since (R1824). *Reads and Writes* §2, C2.21. Check:
`runs/preferred-place/check.py`, its output beside it.

*`plans/rtm-plan.md` and `runs/rtm/` (24 Dec 2026, Tom: "what's next"; "plan the two routes"; held, not ruled).* RTM run
1: the byte's two routes (R1664, R1665, BYS) against a moving stream. MBY's cycle run twice on the same streams with the
same reads, count and depth rule: P, the paint moved, slots on the stage's fixed grid, an address, a dropped bit keeping
the parent; V, the pivot moved, the kept slot centred on a pivot moved to the kept half's middle, a dropped bit doubling
the slot about it, a record of moves. Four predictions committed first (60cc5d8), all held: both within the
first-passage band; V deeper at every drift (by 0.18 to 0.42 bits); V's misses never in bursts; both counts exact. Seen
after: V on the law within 0.09 bits, a whole byte at σ = 6.23 × 10⁻⁶; its record the grid's address in about 0.8 of its
holds; MBY's shortfall is the fixed grid's flapping. P reproduces MBY run 1 to the digit. Script `rtm.py`, output
`run1.txt`, reproduced by diff. Run 2 (Tom: "yes"; predictions 43a9454): the two routes on the Jena wind at four
cadences; the moved pivot deeper by 0.04 to 0.08 bits and with fewer bursts, held; within the spell limits, killed at 80
minutes; both counts exact once a script error in V's truth test was fixed. Script `rtm2.py` (takes the zip, checks its
sha256), output `run2.txt`, reproduced by diff. Run 3 (Tom: "plan what each write tells of the place"; predictions
1ce347b): the error from each write's middle to the stream; all four held: the moved pivot nearer on the model (1.5 to
4.4 times) and on the wind (1.03 to 1.11), its held stream between the first-passage shape and an even spread (0.2176 to
0.2887 of the slot), the moved paint's error falling more on its misses; seen after, the model's gain is the moved
pivot's steady depth, more than depth alone gives. Script `rtm3.py` (the zip optional), output `run3.txt`, reproduced by
diff. Run 4 (Tom: "yes"; predictions 5dcaeee): the error ratio split exactly into four factors; the moved paint's depth
swings more and spends long spells shallow, held; the swings carrying at least half the excess over depth, killed at σ =
10⁻² (0.4963), the rest where the stream sits in its coarse slots; the wind's swings smaller, held. Script `rtm4.py`
(the zip optional), output `run4.txt`, reproduced by diff.

*R1822 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the thumb ruling").* The thumb is the gap
between the pivot and the picked point, and the read's unit; laid from home, it ends at the nexus. It narrows R1677.
*Reads and Writes* §2, §3, §5a; C3.15, C5a.4; the physics paper §13. Essay 42 put right the same day.

*R1821 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the ruling").* One read of K slots leaves log₂ K
bits, one bit at K = 2, and the same slot can be had by log₂ K reads at K = 2. It changes R1660. *Reads and Writes*
first page, §1, §3, §4, §5; C3.14, C4.4, C5.1. Essays 1, 16 and 42 put right the same day.

*R1820 recorded (24 Dec 2026, Tom, of a list of words used two ways in Part I: "yes, fix the faults and make the
rewordings").* In *Reads and Writes* Part I the ratio is b/a, a share a part of a whole, the norm a² + b², the eighth
turn relating by the nexus, and what makes no test relation space. Three items on the list are left for Tom: the bits a
read leaves, the thumb, and relation, member, party and record.

*`plans/swing-third.md` (24 Dec 2026, Tom: "yes, start with the swing").* Which pairs a third could join: any with
mixture and the change of names, a swing in proportion among them; not a swing whose pull grows as the cube, which
adds by the lemniscate's rule. So R1819's last sentence described no pair, and was replaced. *Reads and Writes* §2,
C2.20. Check: `runs/swing-third/check.py`, its output beside it.

*R1819 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the ruling and put it on the first page").*
The first page puts in for the read a third possible, no place preferred and a finite K; mixture, the change of names
and the Cauchy come out. Said of a pair alone, mixture and the change of names come to the same premise (its last
sentence, replaced the same day). *Reads and Writes* "The model on one page" and §2, C0.4, C0.5, C2.12, C2.19, the
state page.

*`plans/possible-third.md` (24 Dec 2026, Tom: "yes, work out if one premise replaces the two").* Mixture and the
change of names come out of one premise: no place preferred, as home or across, and what lies across itself a relation
space, which takes a third to be possible. A finite K is still put in. Since ruled (R1819). *Reads and
Writes* §2, C2.19. Check: `runs/possible-third/check.py`, its output beside it.

*R1818 recorded (24 Dec 2026, Tom, of the wording offered: "yes, record the ruling").* For a fine read the least that
can be missed is J = π²/(12K²), and the Cauchy is the law that has it, alone but for a thumb and a power; a property
of the stage, never a reason for it. *Reads and Writes* §3, C3.13, the state page, `plans/between-laws.md`.

*R1817 recorded (24 Dec 2026, Tom: "seems to me facing is just book keeping of the write", then "yes, record the ruling
and reword the paper").* A facing is bookkeeping, kept in the record and never in a read; the thumb is 1 because a and b
have no size and neither is preferred. *Reads and Writes* §1 and §2, C2.2, C2.12, C2.17, the state page, the essays'
corrections.

*R1816 recorded (24 Dec 2026, Tom: "we could find new numbers, no problem, but we are laying the ground work for a new
theory", then "yes, record the ruling").* The work lays the ground for a new theory; reproduction, the thesis since
R1598, is how the ground is checked. *Reads and Writes* Opening and §16 (now "The ground checked"), C0.1, C16.1, the
state page, the physics paper §12.3.

*R1815 recorded (24 Dec 2026, Tom, of the ruling Claude proposed: "yes").* A read is taken from home; the chord
`k-chord.html` draws through its pivot is what is read, not where it is read from. The page is unchanged. *Reads and
Writes* §1, C1.9, `plans/stage-at-a-prime.md` §8.

*R1814 recorded (24 Dec 2026, Tom, of the ruling Claude proposed: "yes").* The dual vantage holds the whole as the
declared circle; the full turn and its record, which `k-chord.html` can make, are a separate way to the whole, counted.
The page is unchanged. *Reads and Writes* §4 and §6, C6.6, essay 58, `plans/stage-at-a-prime.md` §8.

*R1813 recorded (24 Dec 2026, Tom: "yes, record the ruling that one read holds all").* One read of K slots holds the
whole relation space; the two looks of `k-capacity.html` and `k-chord.html`, each holding half, are the drawing's. The
pages are unchanged. *Reads and Writes* §3 and §6, C3.10, essay 58, `plans/stage-at-a-prime.md` §8.

*`plans/mbm-plan.md` and `runs/mbm/` (24 Dec 2026, Tom: "plan a measured stream"; held, not ruled).* MBM run 1: MBY's
moving byte on a measured stream, the wind's direction at the Max Planck Institute for Biogeochemistry's Jena station,
10-minute rows 2009–2016 (the TensorFlow tutorials' copy, storage.googleapis.com, sha256 63d75750…8ba5b, not committed;
the script takes the zip's path). u = wd/360 is the equal-heat share of the slope north over east. The depth was
predicted before the cycle ran from the stream's own first passages: where the mean time to leave a slot of width 2⁻ⁿ
from its middle is π²/(8J(2ⁿ)) ≈ 1.5·4ⁿ acts. Four predictions committed first (9bcf517): the depth within MBY's band at
cadences of 10, 20, 40 and 80 minutes (Z1 held, 1.87 to 1.52 bits); its slope across cadences (Z2 killed, −0.118 against
−0.227); the count the address in every act (Z3); deeper in a steadier wind (Z4 held, 1.48, 1.86, 2.28 by thirds of
speed). The direction jumps rather than diffuses (seen after); it holds about two bits, never a byte. Script `mbm.py`,
output `run1.txt`, reproduced by diff. MBM run 2 (`mbm2.py`, `run2.txt`; predictions 714cc8d): why the depth moved less
across cadences than the law gave. The cycle missed 2.59 to 1.33 times the law's rate from 10 to 80 minutes; on the same
steps shuffled the excess went (X4 held); the vane jittering about a heading was killed (X1, X2), and shuffling did not
mend the slope (X3 killed). Seen after (`spells.py`, `spells.txt`): the step sizes cluster in spells, +0.43 at lag 1.
MBM run 3 (`mbm3.py`, `run3.txt`; predictions 2cff9fe): the law written over spells classed by thirds of the wind's
speed. The excess of misses falls to 1.58 to 1.07 of the law (S1 held), each third holds near its own depth (S3 held),
and the depth lies between the fast-spell and slow-spell limits at three cadences of four (S2 killed at 80 minutes, by
0.033).

*`plans/mby-plan.md` and `runs/mby/` (24 Dec 2026, Tom: "let's explore how bytes are built up with read and write
cycle"; "plan the moving byte"; held, not ruled).* MBY run 1: a byte built against a moving stream. The cycle holds n
bits, a kept slot of the equal-heat share; the stream moves by a Gaussian step each act; the cycle reads one bit finer
about the kept middle, adds a bit (a read at K = 2 inside the kept slot) after a hold and drops its finest after a miss,
its depth moved by its own count at its own J, nothing chosen. Four predictions committed first (2be2639): the depth
within half a bit of K = (6σ²)^(−1/4), the settled first-passage law (Y1 held, 0.09 to 0.42 below); half a bit a halving
(Y2, −0.480); the count the address in all 120,000,000 acts (Y3); coarse bits outlasting fine ones by four a level (Y4
killed: by about two, a bit lost and rewritten at its slot's edge, its life as its width, seen after). A whole byte
needs the stream to move less than about 6 × 10⁻⁶ of the share an act. Script `mby.py`, output `run1.txt`, reproduced by
diff. Builds on BYS and PBY (a byte from eight reads of a value held still) and OWJ.

*`plans/owj-plan.md` and `runs/owj/` (24 Dec 2026, Tom: "a dynamically discovered j seems an interesting way to
synchronize the discreet and continuous. with no free parameters, and relation space than naturally could find the Nexus
between two continuous streams."; "plan the run"; "plan run 2"; of searching it, "yes"; held, not ruled).* OWJ run 1: a
cycle holds two drifting streams level about its read (the relation's slot kept, the pivot its middle), counts its own
misses at 2K and moves K by them, the criterion chosen or its own J(K). Five predictions committed first (309f8c6): the
chosen criterion gave the classical law (H1 held); with q = J(K) the cycle settled at its own J (H4 held) but at K 1.3
to 2.7 times the argued, slope −0.49 against −1/3 (H2, H3 killed); the count agreed with the true slot in all 38,000,000
acts (H5). Seen after: at a fixed K half the misses are re-crossings within ten acts (`bursts.py`), which a cycle moving
its K loses, its misses first passages, about σ²K². Scripts `owj.py`, `bursts.py`, outputs `run1.txt`, `bursts.txt`,
reproduced by diff. OWJ run 2 (`owj2.py`, `run2.txt`; predictions a02efaf): all five held; the first-passage law written
first, K going as σ^(−α/(α+2)) for a drift of stable index α (−0.479, −0.410, −0.320 against −1/2, −3/7, −1/3), the
Gaussian constant carried to new drifts within 0.4%, the re-crossings gone, the cycle missing 1.08 to 1.11 times its own
J under every law. Searched thinly (four searches): the balance of two errors and the form of its exponent classical
(finite differences, ε^(1/(k+2)); delta modulation), a criterion read from the cycle's own J not found; new only as an
assembly.

*`plans/own-k.md` and `runs/own-k/` (24 Dec 2026, Tom: "yes, look for physical systems").* Which physical systems find
their own K: five looked at, two do, one of them within a band. `count.py` (under a second, `python3 -I`) works out
the finest K a sheet of magnets holds against heat and the count of a crystal's faces. *Reads and Writes* §4, claim
C4.18.

*`plans/between-laws.md` (24 Dec 2026, Tom: "yes, explore those laws").* The laws 1/(1 + αs + s²) from the Cauchy (α =
0) to two buckets (α = 2): α is twice how far a and b are the same stuff; a third member leaves only 0 and 2; and of
every smooth law a fine read misses least of the Cauchy, K²J at least π²/12. Since ruled (R1818).
Check: `runs/between-laws/check.py`, its output beside it.

*`plans/one-page-model.md` (24 Dec 2026, Tom: "yes, write the one page model").* The whole model on one page, since
the same day the paper's first section: three things put in for the read (mixture, none preferred, K places joined),
one for the write, one for size. Closing by a change of names alone gives α = 0, in place of the density's peak. The
levels law does not follow from the page alone; with what it puts in, its exponents are 1, 3, 5, 11, 21, 43, each
level down tending to twice the bits. Check: `runs/one-page/check.py`, and `runs/one-page/drop.py`, what is left when
each thing is dropped, their outputs beside them.

*`plans/kinds-of-count.md` (24 Dec 2026, Tom: "yes, look at the kinds of count").* Whether handed, found and drawn are
all: they say what tells a count and are not kinds of it, and asked in order (the law, the amounts, the past, chance)
they are complete by how the question is put. A wording offered. *Reads and Writes* §4, claim C4.19.

*`plans/baf-plan.md` and `runs/baf/` (24 Dec 2026, Tom: "yes, look for the published timings").* Whether rings of
fluid go back and forth evenly or by chance: `law.py` (how many stays it takes to tell), `jets.py` (stays read off one
picture). None of three told: no ring's timings found long enough.

*R1812's last sentence changed (24 Dec 2026, Tom: "yes, change the last sentence of R1812").* A band whose ends stand
less than one count apart is a point at any wait if a whole count stands between them, and if none does the count goes
back and forth. From PBC, below.

*`plans/pbc-plan.md` and `runs/pbc/` (24 Dec 2026, Tom: "yes, test the point between two counts").* Whether a count
can have none to rest at: `law.py` (the exact chances), `pbc.py` (the reads drawn; `bands` for its bands), `check.py`.
All five held; R1812's last sentence needs a whole count between the ends.

*`plans/rof-plan.md` and `runs/rof/` (24 Dec 2026, Tom: "yes, try it on the ring of fluid").* Point and band on a real
K, the waves in a turning ring of fluid: `law.py` (what heat can pay), `rings.py` (each published ring worked first),
`inputs.md`, `answers.md`, `score.py`. None of five killed, three not told.

*`papers/reads-and-writes.md` §4 reread (24 Dec 2026, Tom: "yes, reread section 4").* J's passages brought together,
repeats trimmed, and the superconducting rings' count put right: times round, not a K.

*R1812 added to (24 Dec 2026, Tom: "yes").* A band whose ends stand less than one count apart is a point at any wait.
*Reads and Writes* §4, C4.21.

*`plans/scr-plan.md` and `runs/scr/` (24 Dec 2026, Tom: "yes, test it on superconducting rings").* Nine published
rings worked out before their answers were opened. One prediction killed, one held, two not told. The wait closes the
band in large thin rings; in small ones the ends come within one count. `inputs.md` and `answers.md` were gathered by
an agent. *Reads and Writes* §4, C4.22.

*R1812 recorded (24 Dec 2026, Tom: "yes, record the ruling").* Point and band are one thing, the part R1811 left open.
*Reads and Writes* §4, C4.21.

*`plans/pob-plan.md` and `runs/pob/` (24 Dec 2026, Tom: "yes, work on point or band").* Two pasts begun at the two
ends of TEK's band and run on: point and band are one thing, told by the wait against how many failures must come
together. Five predictions, all held. *Reads and Writes* §4, C4.21.

*R1811 added to (24 Dec 2026, Tom: "yes, add the third kind to the ruling").* A count drawn by chance, and staying no
sign of a handed K: *Reads and Writes* §4, CLAUDE.md, SPN.

*`plans/hof-plan.md` and `runs/hof/key.md` (24 Dec 2026, Tom: "yes, test it on a mix of handed and found").* R1811
sorted blind on twelve counts another agent picked: twelve of twelve, as good without the rule, and a third kind of
count found, drawn by chance. *Reads and Writes* §4, C4.19.

*R1811 recorded (24 Dec 2026, Tom: "yes, record the ruling").* What makes a K handed or found, point or band left
open: *Reads and Writes* §4, CLAUDE.md, SPN, `plans/tek-plan.md`, `plans/sixth-system.md`.

*`plans/sixth-system.md` (24 Dec 2026, Tom: "yes, test it on a sixth system").* TEK's reading of a found K tried on
two systems sorted before the search, a flame in waves round a burner and the polygon of a water jump: none of ten
predictions failed, four not told, and the point-or-band part found weak. *Reads and Writes* §4, C4.19.

*`plans/tek-plan.md` and `runs/tek/` (24 Dec 2026, Tom: "yes, work on what makes a system find its K").* TEK, a K with
two ways to fail, too coarse by J and too fine by jitter, on synthetic parts: `predict.py` (under a second) and
`tek.py` (15 s, four processes), run as `python3 -I`. Four of four held. *Reads and Writes* §4, claims C4.19 and
C4.20.

*R1810 reworded (24 Dec 2026, Tom: "yes, reword the ruling").* Some systems find their own K, others are handed it, and the
point may be a band that depends on the past: *Reads and Writes* §4, CLAUDE.md, SPN, `plans/own-k.md`.

*R1810 recorded (24 Dec 2026, Tom: "yes.").* Geometry makes no test, so whether K is too small is physics' to say:
*Reads and Writes* §4 and §5a, CLAUDE.md, SPN, `plans/scm-plan.md`.

*`plans/scm-plan.md` and `runs/scm/` (24 Dec 2026, Tom: "just pass in streams of unknown sizes and it calibrates
itself."; "yes, write up the run").* SCM, the mechanism closed on synthetic streams: `predict.py` (what was worked out
first, 23 s) and `scm.py` (17 s), run as `python3 -I`. Eight of eight held; the weighing of a hold against a miss is
what is left to choose. *Reads and Writes* §5a, claims C5a.8 and C5a.9.

*Four fixes in Part I (24 Dec 2026, Tom: "yes, make the four fixes").* `papers/reads-and-writes.md`: the thumb the
read's unit (§3, §7), the slots the read's (§3), what is put in named (§1), and the passages on three parties and more
moved from §5 to §6a. State page items removed and the rest renumbered; claims C5.13 to C5.18 now C6a.17 to C6a.22;
the map regenerated. No claim changed.

*`plans/uts-plan.md` and `runs/uts/` (24 Dec 2026, Tom: "we can create synthetic data as needed."; "yes, run the
synthetic stream"; not a ruling).* UTS run 1: how much of the acts' spacing a record gives back, on synthetic streams
spaced four ways (even, jittered, quickening, bursts; 20,000 acts, five seeds, K 2 to 256), the true times known.
Predictions committed first (cafba6a); five of six held, U4 killed (a clock's errors within 3% of a second thing's).
Script `uts.py` (numpy only, 27 s), output `uts.txt`, reproduced by diff. *Reads and Writes* §11 and claim C11.14.

*`plans/cfk-plan.md` and `runs/cfk/` (24 Dec 2026, Tom: "back to the cycle"; "plan the cycle finding its own K"; of the
criterion handed down a nest, "yes"; "plan the nest run"; "plan run 4"; "plan the closed nest"; "plan what picks the
point"; "plan the third level"; held with R1809, not ruled).* CFK run 1: a cycle writing composed wholes counts its own
misses by reading the whole again one bit finer about the kept middle, and moves its K by a staircase (a step finer
after a miss, a quarter or a ninth of a step coarser after a hold). Five predictions committed first (dcbf0c8), all
held: the parts' K found at 1.16 to 1.26 √m · Kw at a fifth, 2.31 to 2.48 at a tenth, slope in m 0.48 to 0.51; the
whole's K found from the parts' at 0.94 to 0.96 of Kp / (1.16 √m); the own count agreeing with the true slot in all
380,000 acts. Script `cfk.py`, output `run1.txt`, reproduced by diff. CFK run 2 (`cfk2.py`, `run2.txt`; predictions
d6b1db3): all five held; in a nest of two cycles the middles' criterion, found from the whole's count, settles at the
composition law's value, depends only on A = √(m₁m₂) · K₃/K₁, rises as the top asks more, and does not exist when K₁ <
1.15 √(m₁m₂) · K₃; only the top's criterion is chosen. CFK run 3 (`cfk3.py`, `run3.txt`; predictions 88275d3): four
held, one killed as written; the whole's criterion its own J, the middles' handed down, nothing numeric chosen: the
whole held at its own J, the handed-down criterion by J(K₃)/A, the parts' K needed growing as the cube of the whole's;
the bound's kill thresholds mis-set, the bound not counted as tested. CFK run 4 (`cfk4.py`, `run4.txt`; predictions
fe07e24): four held, M3 killed as written; the bound K₁ > 0.230 √(m₁m₂) K₃/J(K₃) tested on both sides at K₃ = 8 and 16,
the whole at its own J above it and at its parts' floor below, the bound growing as the cube of the whole's K; M3's
threshold guessed. CFK run 5 (`cfk5.py`, `run5.txt`; `cfk5-settle.py`, `cfk5-settle.txt` seen after; predictions
9b83404): five held, N1 killed on settling time; the closed nest: closed as handed it rests on a ridge, one count fixing
one number; closed level by level it is determined, K by the cube root at each level; the ceiling held. CFK run 6
(`cfk6.py`, `run6.txt`; predictions d59523f): four held, W1 killed on a start transient; the handed closure keeps a line
set by start and step ratio, resting where it meets the ridge; the middles' criterion the whole's own J determines the
nest, the whole's K the fifth root of the parts'; start 5 built wrongly at first and rerun, recorded. CFK run 7
(`cfk7.py`, `run7.txt`; predictions fd2b440): all four held; three written levels, each level's criterion the J of the
level above: determined, every K within 3% of the laws compounded, the whole's K the eleventh root of the parts'.

*`plans/brs-plan.md` and `runs/brs/` (24 Dec 2026, Tom: "record the leftover, then test why the browse rests"; "plan BRS
run 2, which way the kept slots lean"; "plan BRS run 3, how much a write dims the pans"; "plan BRS run 4, why the half's
excursions are short"; held with R1809, not ruled).* BRS run 1 ran `browse-cycle.html`'s own code headless (K 8 to 128,
KSW's five streams, not written, own slot, quarter; 2,000 acts) against six predictions committed first (55d2f4a): every
one killed, three by one run. Unwritten, the reads at rest are alike and at K = 8 the two slots by home are kept in
turn; the slot write at K = 64 and 128 sits at the floor with its reads unlike, so "at rest", the thumb at the floor,
counts a still browse and one held at the finest scale. Driver `brs.mjs`, output `run1.txt`, per run `run1.json`. BRS
run 2 (`brs2.mjs`, `run2.txt`, `run2.json`; predictions 84b97a8): three of four held; the floor holds a browse whose
kept slots lean inside the corners (Spearman 0.980), kept where the paint by home is bright, still or wandering; outward
acts come with it still bright, the near pan dimmed by the write and outweighed by the outer slots, which hold the
stream at larger scales. BRS run 3 (`brs3.mjs`, `run3.txt`, `run3.json`; predictions d1a1a1f; KSW run 4 reproduced to
the act): three of four held; a write frees the browse by dimming the next read's inner pans until the outer win
(Spearman −0.927); a mark takes its span's mean, so a wider one can dim less; the quarter is best because its excursions
last, not because it flips most. BRS run 4 (`brs4.mjs`, `run4.txt`, `run4.json`; predictions e68b2f9): one of four held;
the half's excursions are not shallow (a larger first step, as high), length rising with height; the quarter's advantage
is a tail of long excursions, why not tested.

*`runs/written-levels/leftover.py` (24 Dec 2026, Tom: "its own leftover"; "record the leftover"; held with R1809, not
ruled).* A cycle's next act reads the whole again about the kept slot's middle: one bit finer than it wrote, the
leftover lies by home exactly when the write held and its slot gives the slots missed (every path, 200,000 a setting,
exact in whole parts of a turn); at the write's own K it cannot tell; a cycle reading only changes never holds its
drift. Output `leftover.txt`, reproduced by diff. Account in `plans/written-levels.md`.

*`snap-path.html` (24 Dec 2026, Tom: "are we at the point we're we can put this mechanism to do real work"; "try it in a
clean demo").* The held chain put to a task: drawing with snapped headings. A path of m segments (4, 16, 64, 256), each
turning freely within a third of a half turn either way, each turn snapped to the nearest of K directions round the
whole turn (the write), the turns added; its last heading read at the heading's K (4, 8, 16), and the path holds when
the snapped last heading lies in the drawn one's slot. "By the rule" snaps at round(1.16√m × the heading's K), the held
chain's 1.16 for a fifth missed; fixed snaps 8 to 256 beside it. Drawn: one path as drawn (grey) and snapped (blue, red
when it ends facing another slot), a new one every 1.4 s; the heading's ring of K slots with the drawn heading (a line)
and the snapped one (a dot). Counted live: the share of paths ending in another slot, the K at the turns, and the
longest path that holds at that snap, ⌊(K / 1.16 K_heading)²⌋ (K flows up). Checked in headless Chromium, 20,000 paths
each (seed 7): by the rule 0.189 to 0.209 for every m and heading K, where the 1.16 was found with turns spread over the
whole half turn and here they are not; snapped at 16, 0.12 at m = 4 and K = 4 to 0.92 at 256 and 16. Params `m`, `K`,
`snap` (none: by the rule). Hook `window.__snap` (`rate(m, K, snap, T)`). No text on it (21 Dec rule); held with R1809,
not ruled.

*`plans/written-levels.md` (23 Dec 2026, Tom: "yes, keep it beside R1809"; "don't use word judge"; later, "add it to the
held notes", a floor and no ceiling, and on 24 Dec what pays for levels, the limit on what is held between writes, and K
flows up, the parts' K setting how many levels and how large, and correlated parts, the errors' independence and not the
parts' what the √m needs, and a cycle's own leftover, whether its last write held told by reading the thing again one
bit finer, and a cycle finding its own K from that count, and the criterion handed down a nest of cycles, only the top's
chosen; and "update the chain", the nine steps brought up to date with a reworded R1809 offered; "split it", "Add and
record": R1809 ruled as a conditional on 24 Dec 2026, its premise held; "search for a test", a thin search, none found;
"update the chain" again, after OWJ and CFK runs 3 and 4, the top's criterion its own J and a reworded C4.16 sentence
offered; "update the chain" a third time, after CFK runs 5 to 7, the count rule and the J flowing down, a further C4.16
sentence offered; "update the chain" a fourth time, after the moving byte, MBY and MBM, the cycle's depth from the
stream's movement and a sentence for R1810 offered).* The proposal held as R1809 (written levels, K handed down), its
nine-step logic chain with what each step rests on, the moving parts, the scratch run's numbers, and three refinements
held with it: the whole as the one, the most discrete, the count times J about level down the chain; the descent a
ladder of relation spaces, not one itself (held against missed a made one, the levels composing by scaling); and "J is
the write's, K the level of discreteness", whether a write held told only against something finer. Not ruled; the paper
does not carry it. Listed under "Held, not ruled" on the state page. The word "judge" is not used in it (Tom).

*`nested-levels.html` (23 Dec 2026, Tom: "what if every relation space needs a reader that writes it.  every read is throttled to a k so that j is not distorted more than allowed by the aggregation."; "let's sit on this and try to get clear on the logic chain.  lots of moving parts.   would a demo help?"; "yes, build the demo").* A working figure for a proposal held (R1809 offered, not ruled). The model is R1804's: a relation a turn in a half turn, composed by adding turns, written at K by taking its slot's middle. N parts (16, 64, 256) read into one whole at the whole's K (4, 8, 16), written once (left) and in levels (right: 8 · 8, 4³, 2⁶ and the like), each level's items written at that level's K before they are composed into the level above. "Each level to its own limit": from the top down, each level's K the least at which its m written parts land in the slot of the level above all but the misses allowed (0.1, 0.2, 0.3), searched by binary search over 3,000 seeded draws (seed 1809, the same draws for every K tried). "The whole held": every level's K scaled by one factor until the whole misses no more than allowed. Then wholes are drawn live, 40 a frame, the whole's miss rate counted; each row a bar of its K slots with the first item's true relation (a line) and written one (a dot, blue in the true one's slot, red in another). At N = 64, K = 8, misses 0.2: one level K 73 at the parts, the whole missing 0.20; 4³ each to its own limit K 107, 45, 19 and the whole missing 0.29; 2⁶ with the whole held K 312 at the parts (the scratch run gave 332, the draws differ). Params `N`, `pack` (an index into the packagings), `K`, `q`, `mode` (`whole`). Hook `window.__nest` (`ready()`, `flat`, `nested`, `throttle`, `missRate`). No text on it (21 Dec rule). **The found panel** (25 Dec 2026, Tom: "return to the demo"; "Plan the found K panel"; `plans/fkp-plan.md`, predictions e43305d): a third panel, the same packaging, every level finding its own K by its own count (CFK's staircase: log₂ K up a quarter a miss, down q/(1 − q) of a quarter a hold, averaged over the level's groups, every level from K = 2, K at most 2²⁰). Each to its own limit, each level's criterion q; the whole held, one criterion for every level moved by the whole's own count (CFK run 2's, the top's K given). Its whole's miss rate is over the last 2,000 wholes. Hook `found(shape, Ktop, q, mode, acts, seed)` and `foundPanel`. `runs/fkp/check.mjs`, output `run1.txt`, reproduced by diff: O2 and H1 to H4 held, O1 killed (the found K a few percent above the searched at each level, compounding down the nest); the handed criterion is the composition law's, set by q and depth alone, and a deep nest so held pays at its parts (six levels of pairs about 3.4 times one factor's, at a fifth missed). **A shock through the nest** (26 Dec 2026, Tom: "Do both"; `plans/shn-plan.md`, predictions e949599): the found panel carried to Python (`runs/shn/shn.py`, which first reproduces FKP run 1's handed values for 4·4 and 2⁴ digit for digit), settled, then every level's K set to 2 at once, 400 seeds; output `run1.txt`, reproduced by diff. S1 to S5 held: each to its own limit, the nest comes back top first in a steady time a level, not a factor (eight levels of pairs 320 acts, four 179); handed, the shock pushes the criterion low (to its floor, 0.005, at six and eight levels), the parts climb 2.2 to 7.3 doublings too fine and hold the whole far below its share, and come back 2.4 to 3.9 times as late. The composition law's mean field gives the order and the times, every level coming back 6% to 40% later than it. **Why the law runs fast, SHN run 2** (26 Dec 2026, Tom: "Work out why the law runs fast"; predictions a677945; `runs/shn/shn2.py`, output `run2.txt`): the grid. Above the parts a level's input is the wrapped sum of the lumped values below, so it lies on their grid; while the K's are small its errors are neither even nor independent, and it misses less often than the law gives (0.58 to 0.92 of it over the first 100 acts; with every level of 4·4 at 2 the top cannot miss, worked in fractions). Drawing the law's own miss chance at each seed's K's, or dithering the act, brings every level back with the law (within 9%). G4 was killed by the law-drawn arm's parts back at one nest, 1.20 against a 15% line, the dithered arm within 6% there; spread or the measure's noise, not settled. Seen after: the grid also raises the settled K, 8% to 19% at the parts, about half of the few percent FKP found above the law, the noise of single acts the other half.

*`runs/facings-write/aggregate.py` (23 Dec 2026, Tom: "J and aggregates"; R1808).* A record of reads from one home is no aggregate: it fixes the next read with its reads a few times finer whatever n (3.4 times for a fifth missed, 8.25 for a tenth). Telling a complete record from one a facing short needs K growing as √(n − 1), n·J level, the level the criterion's. Output `aggregate.txt`, reproduced by diff, in about half a minute since 26 December 2026. *Reads and Writes* §4 "J and the count of facings", claim C4.15.

*R1807 recorded (23 Dec 2026, Tom: "Add and record").* Facings are the writes' concern: any assembly of facings is one relation to a read, J the same; the count a record's, after at least n reads and as finely as J allows; the packaging in the key; the count the total's degrees of freedom. *Reads and Writes* §2, §4 and §11; claims C2.17, C2.18; checks `runs/facings-write/check.py`; search `plans/facings-search.md`.

*`plans/facings-search.md` and `runs/facings-write/check.py` (23 Dec 2026, Tom: "why facings are a write concern, any assembly of facings resolves to a single relation space"; "Search it").* Five checks that any assembly of facings, however many and however packaged, is one relation to a read, with J the same, while the count of facings is a record's (rank, at least n reads, as finely as J allows) or a non-Gaussian paint's, and shows as degrees of freedom only in the totalled read. Nine searches, thin: the arithmetic classical, the wall known as a method's indeterminacy (factor rotation, ICA, Locatello et al. 2019), not found placed in the read. Not ruled; the paper unchanged; a proposed R1807 waits.

*`plans/kn-search.md` (23 Dec 2026, Tom: "Search the separation").* The K and N separation's first search of its own: thirteen web searches, snippet depth, none of the papers opened (thin), each listed with what it found. Nearest neighbours: Cayley–Klein's declared absolute, Stevens's permitted statistics, Barbour's ratios; none holds one space two complete ways. Its last section says what a deeper search should open. *Reads and Writes* §6 and claim C6.2 cite it.

*"New", loosened (23 Dec 2026, Tom: "loosen up the what constitutes as new.   this paper should show ai to fully explore and evaluate and iterate."; "Add and record"; R1806).* *Reads and Writes* now says "new" with its kind and its search: the Opening's assembly and derivation, J's assembly, the chain, the K and N separation and the Closing's assembly; a number new only when predicted first and met. "For the reader" gains "To push it", and `papers/reads-and-writes-claims.md` a "Push what is new" paragraph naming the claims to test and push. A wording; no check behind it.

*A K named before its data (23 Dec 2026, Tom: "Rule on the K-prediction wording"; "yes"; R1805).* *Reads and Writes* Opening, §4 ("Which K a read uses", "K is the connection to physics"), §16 ("The cycle's own claims") and the Closing now say a K named before its data predicts only by two routes physics does not already tie, whose tie hangs on no criterion (R1802); ACT's K, named ahead and classical, is the case. A wording; no check behind it.

*J, the read's distortion (23 Dec 2026, Tom: "lets call J distortion"; "J is unoticable well before that"; "aggregatsions must discover a J that is small enough that makes larger aggregations even possible"; "yes"; R1804).* *Reads and Writes* §4, three paragraphs after "Any K, and no size": J = 1 − sinc²(π/2K), its leading term the lumping variance; the edges exact at every K; no read notices its own J; two distortions, the read's by K and the count's by N (`two-toolbars.html`); m·J in an aggregate and K growing at least as √n. `runs/which-k/aggregate.py` (about 4 s, seeded floats; its `.txt` reproduces). Five references added, not opened.

*Two toolbars (23 Dec 2026, Tom: "lets nail this down with a demo that brings it all togther.  you could show both methods, one with an array and one with relation spaces.   is it possible to create a toolbar using relations spaces and unknown N/").* `two-toolbars.html`: one K for both bars, the bar's width over a button's (Tom: "K here is just the computer screen width divided by a chosen button width"). The array is `makeRing` (games, R1574): item k at the turn (k − f)·π/N, x = P·tan, P = ITEM/tan(π/N), a pixel read back by one arctangent, a row while the N fit; past the ends nothing shows; the spacing at the ends is 1 + (πK/2N)² times the middle's (3.2 times at N = 22, K = 21; 1.001 at 1,000). The relation space is K even slots across the bar, a pixel a slot by division, slot m holding the items c + H·s for s between tan((m ∓ ½)π/K), one tangent tan(π/2K) a layout and tangent addition to the horizon, H = 1/tan(π/K) so the middle slot holds the focus alone; the list is asked only whether an item is there (`has`), never its length, the last item found by doubling then halving; a slot holding many is stacked, one card per order of ten, and an empty one dashed. A list of 7 shows seven slots of one item and the rest empty: the parts are few, the bar the same. Drag moves the focus a slot's relation at a time; a tap goes to the slot's middle item. Params `K`, `N`, `end` (`never`), `c`. Hook `window.__toolbars`. No text on it (21 Dec rule); the account is *Reads and Writes* §4, "Two distortions" (R1804). Since 28 Dec 2026 (Tom: "to be accurate, the toolbar buttons would need to vary in height not width. but we clip the buttons height to equal it's width, but this is just a physical space concern."; "rule and record, add the figure"; R1941) a third canvas, `#relh`, under the relation-space bar draws the same buttons unclipped: one width, each as tall as the span of slopes it holds, (tan((m + ½)x) − tan((m − ½)x))/(2 tan(x/2)) with x = π/K, home's the unit and drawn square, the end buttons running off the top with no top, a dashed line on each where the bar above clips it (`drawTall`). `runs/button-heights/check.py` (a computation, no prediction; `check.txt`) checks the formula against the page's own `edges` and gives the heights §4's "The buttons' heights" quotes: on a bar of 41, 1.006 next to home, 1.9 half way out, 6.0 three quarters, 85 the last before the end. Since the same day (Tom: "the hypothesis is that our tool bar is a metaphor for the read write cycle."; R1942) the page is §4's picture of one act of the cycle: the array's spacing carries the curve 1 + t², cut where N puts the ends; the relation space's widths are clamped at 1/K and the curve goes into the heights, the read, the clamped width the write's discreteness. The page itself did not change. Since the same day (Tom: "yes, picture the moves"; "rule and record, build the panel"; R1943) a third panel, `#mv` and `#mvt`: a still thing (red) on a continuous line read by a bar of K + 1 even buttons, home at the middle edge (a black line), the kept button in blue; below, log₂ |thing − home| read by read, a gridline every ten halvings. The write's move: `scale held` (home to the kept button's middle, H held), `as wide as the step` (then H·tan(π/n) = |step|) or `handed over` (the kept button laid over the whole bar, its weight shared evenly under the first read's); reads `one`, `run` (450 ms a read, stopping at 48 reads or where a double runs out), `again`, `new thing` (drawn from a Cauchy of scale 3 by a fixed seed). Params `move` (`held`, `step`, `handover`), `x`; hook `window.__toolbars.moves`, `.movesRead`, `.movesReset`. `runs/toolbar-moves/check.py` (a computation, no prediction; `check.txt`) runs the same three rules on 2,000 still things at counts 4 to 40: 0.00, 0.98 to 1.02 and log₂ n bits a read; the second read of the first page's write can be coarser than the first. Since the same day (Tom: "knowing where the tool bar metaphor breaks down will be useful"; "rule and record, fix the page"; R1944) the relation-space bar is even, home at the middle edge (a black line, also on the unclipped figure), slot j holding c + H·s for s from tan(jπ/K) to tan((j + 1)π/K), edges by tangent addition of tan(π/K) and middles by tan(π/2K); the slot holding the focus is blue and shows its middle item, no item standing at home. `Kof` returns an even count and the K choices are 4, 6, 10, 16 and 22 (an odd `K` param is taken one up). The thumb is its own control, "The thumb, in items", 1, 2, 8, 32 and 128 (param `H`, default 8), no longer 1/tan(π/K): R1939 keeps it apart from K. The arrow keys go to the next slot's middle that is not the focus; drag interpolates between edges. The moves panel lays the same K. The heights on the even bar are in `runs/button-heights/check.py` beside the odd bar's. Since the same day (Tom: "yes, show the ends meeting") a fourth canvas, `#ring`, under the unclipped figure, with a range control, "The bar bent" (param `bend`, 0 to 1, default 1): the same K buttons, one width each, laid along an arc whose turn is the bend times a whole round, home's edge (black) at the top and the focus's button blue; bent all the way, the two end buttons, which hold everything out to the horizon on either side, meet at the bottom, across from home. The bending is the drawing's (R1711, R1731), no place moves, and the list's items are not drawn, since a list from 0 has ends that do not meet (R1944). It takes the toolbar's first break in kind, the ring cut at the horizon, off the picture, not off any bar; no ruling yet (`drawRing`). Since the same day (Tom: "yes, add a moving thing") the moves panel has "The thing": `still`, `moves a little` or `moves a lot`, a normal step of spread 0.05 or 0.5 after each read (param `wander`); a moving thing's reads go on, the last 48 shown, and its trace is centred on its move, a dashed red line at log₂ m and a gridline every two halvings. A thing gone out of a handed-over place stays in its end. `runs/toolbar-moves/check.py` adds it (500 things, 200 reads, counts 6, 16 and 40): the first page's write follows at an eighth to a quarter of the move at every count and both moves; the scale held settles at a level its own scale sets, from twice the move down to a twenty-eighth of it, better than the step where its buttons are fine beside the move; the handover loses the thing, more the longer. Since the same day (Tom: "yes, add the figure"; R1948) a figure between the relation-space bar and the moves panel, `#fn`: the Cauchy's weight F(t) = ½ + arctan(t)/π drawn once, the line t across from −8 to 8 thumbs and the share up, home dashed. The array's way in red: the pointer's x a place on the line, taken up to the curve and across to its share by the arctangent, the share cut into N equal parts by ticks (a band past N = 400) and the item's part filled. The relation space's way in blue: the pointer's y a share, the bar cut into K equal parts by division, taken across to the curve and down to the line, the K slots' edges tan(π(j/K − ½)) marked under the line and the slot filled. The pointer or the arrow keys set both (`drawFn`; hook `window.__toolbars.fn`, `.drawFn`). Checked against the bar's own `edges`: 769 shares from 0.0005 to 0.9989 at K = 4, 6 and 16, every one in the slot the bar has. Split the same evening (Tom: "they are similar in purpose, not function."; "split the figure. that only supports this comparison."; R1949) into two panels side by side, `#fnA` and `#fnK`, no curve shared, stacked under 700 px. Left, the arctangent browsing the N relation space: the screen is the line, at least ±2 thumbs, a centre one thumb above it and the half round cut into N equal turns; a place on the line is taken by its spoke to its turn, and the turn to an item. Right, the Cauchy browsing the K relation space: a bar of K equal places, a pixel a place by division, each edge laid down onto the line by its tangent, tan(π(j/K − ½)), the kept place's slot filled. `FN.t` the array's place, `FN.x` the bar's pixel as a share; `drawFnA`, `drawFnK`. Checked: 769 pixels at K = 4, 6 and 16, every slot's edges the bar's own; 600 places at N = 8, 22 and 10⁶, every turn's item the arctangent's.

*Any K, and no size (23 Dec 2026, Tom: "any k would work"; "a relation has no size. so a miniminum size is meaningless"; "Add and record"; R1803).* *Reads and Writes* §4 "Any K, and no size" and `plans/which-k.md`: any K works, a relation has no size, the smallest a relation space has is a slot, a count; a minimum size is an amount physics inserts. A reading, no new check.

*What K's routes give (23 Dec 2026, Tom: "Test K two routes"; "Add and record"; R1802).* `runs/which-k/criteria.py` and `criteria.txt`, exact, under a second: K for n parts under three criteria, 2.07√n by entropy, 3.14√n a standard deviation apart, 3.29√n by a 75% choice (1.65√n until 26 Dec 2026, a slip of a factor of two). *Reads and Writes* §4 "What K's routes give"; `plans/which-k.md`. K's routes check consistency and do not predict.

*Where physics steps in (23 Dec 2026, Tom: "that's where physics steps in"; "Add and record"; R1801).* `papers/reads-and-writes.md` §4, after "Which K a read uses", and `plans/which-k.md`: relation space has no size and calculates nothing, so it says nothing of whether K is small or large; where K falls for a thing is physics', by how many parts it has. A reading, no check.

*What the primes changed (23 Dec 2026, Tom: "What the primes changed"; "Add and record"; R1800).* `runs/prime-guidepost/reproduce.sh` and `reproduce.txt`: reruns every check of the prime arc (twenty, R1775 to R1799) in parallel and diffs each against its saved output, about 2.5 minutes; all twenty the same. `plans/prime-guidepost.md` gains "What the primes changed"; *Reads and Writes* §6a the passage of that name.

*Past the quadratic (23 Dec 2026, Tom: "Laws past quadratic"; "Add and record"; R1799).* `runs/prime-share/beyond.py`, exact, about 4 s, and `plans/prime-share.md`: Gauss's periods count the cubic, quartic and quintic laws, told by a prime's remainder; cubics with a square discriminant are told by a ring, the rest by none to 400; a thumb's lengths are a ring's law exactly at Euler's idoneal numbers; x³ − 2 splits exactly at p = a² + 27b². *Reads and Writes* §6a "Past the quadratic"; `plans/prime-guidepost.md` open question 3 answered.

*R1795 to R1798 reread (23 Dec 2026, Tom: "Read it through").* `papers/reads-and-writes.md`: the four new passages read in place; the slot as crossings pointed to in §5 rather than restated (R1795, R1796); R1795 tied to "A browse of K" and §2; R1794 points on to R1798; R1797 names §6a; one repeat cut in Part I. No number changed.

*The sign no read sees (23 Dec 2026, Tom: "The unseen sign"; "Add and record"; R1798).* `plans/unseen-sign.md`, `runs/unseen-sign/check.py` and `check.txt` (four parts, about a second, `python3 -I`): no read, relating or record of places tells (a, b) from (−a, −b); the crossings counted in steps under a quarter turn do; at three parties the directions are alike for q and −q, and a record of them in steps under a half turn gives the sign back. The guidepost's fifth open question answered.

*How a prime splits at three parties (23 Dec 2026, Tom: "Three-party primes"; "Add and record"; R1797).* `runs/pair-three-parties/primes.py` and `primes.txt` (four parts, about 2 minutes, `python3 -I`): each prime's turns in classes, p + 1 for odd p and one at 2; the classes onto the shares at p; the turns over p as rotations of the directions; one factoring once the order of the primes is chosen. Plan section in `plans/pair-three-parties.md`; the guidepost's fourth open question answered.

*Which K a read uses (23 Dec 2026, Tom: "Which K a read uses"; "Add and record"; R1796).* `plans/which-k.md`, `runs/which-k/check.py` and `check.txt` (four parts, about 4 s, `python3 -I`): the slot of every K = 2 … 120 told by signs, no root; the stage's share held rising in K; five paints' bits never falling from K to a multiple of K; φ(K) as the price of naming edges, 1 only at 2. The guidepost's second open question answered as a limit.

*Packaging adds and the cycle multiplies (23 Dec 2026, Tom: "Packaging and the CRT"; "Add and record"; R1795).* `runs/prime-share/packaging.py` and `packaging.txt` (five parts, about 13 s, `python3 -I`): the slot of K exactly as quarter turns passed in K relatings; reads in order for every factoring of K = 4 … 60; in no order, the slot told exactly when the parts share no factor; prime-power parts, one way; φ(K) over prime powers; members packaged add, n − 1 relations. Plan section in `plans/prime-share.md`; the guidepost's first open question answered.

*The primes as a guidepost (23 Dec 2026, Tom: "Lay out the map").* `plans/prime-guidepost.md`: a map, not a ruling, of what the premises do with the primes' arithmetic (R1761, R1775 to R1794): forced, not reached, forbidden or open, what the primes say, and the ruling and run for each; the discipline of testing against the primes and not aiming at them; the open questions ranked. No paper change.

*§3 three-party run reread (23 Dec 2026, Tom: "Read it through").* `papers/reads-and-writes.md` §3: R1791 to R1794 placed after the passage on n parties and the handover; R1793 split from R1792; two repeats cut; no number changed.

*Why three (23 Dec 2026, Tom: "Why three"; "Add and record"; R1794).* `runs/pair-three-parties/why-three.py` and `why-three.txt` (four parts, under 1 s, `python3 -I`): the renaming of 2 to 9 parties, turn or mirror; where the turns are relations; both at once only at three; the renaming's cube −1. In `papers/reads-and-writes.md` §3.

*At eight the half points prefer a party (23 Dec 2026, Tom: "Test the gap at eight"; "Add and record"; R1793).* `runs/pair-three-parties/gap-eight.py` and `gap-eight.txt` (four parts, about 4 s, `python3 -I`): the 14 orders closing the whole octets, 7 with 240 turns, cycled by the renaming; no two together; the order the renaming leaves alone, 16 turns, a division that fails. In `papers/reads-and-writes.md` §3.

*Composition stops at eight (23 Dec 2026, Tom: "Where composition stops"; "Add and record"; R1792).* `runs/pair-three-parties/eight.py` and `eight.txt` (four parts, about 10 s, `python3 -I`): what each doubling 1 → 16 keeps; the half-point order at eight, 240 turns; Euclid; 240(1 + p³); the renaming of seven parties, order 7, no relation. In `papers/reads-and-writes.md` §3.

*Three parties have a nexus of their own (23 Dec 2026, Tom: "Three parties first"; "Add and record"; R1791).* `runs/pair-three-parties/half-point.py` and `half-point.txt` (five parts, about 12 s, `python3 -I`): the renaming turn (½; ½, ½, ½); Euclid in two parties and four parts; 4 factored about the renaming axis; turns of length p, whole and with half points; the sixth turn and 3. In `papers/reads-and-writes.md` §3.

*What a relation space needs to count each prime (23 Dec 2026, Tom: "what relation space is needed to create the primes"; "Add and record"; R1790).* `runs/prime-share/turns.py` and `turns.txt` (four parts, about 1 s, `python3 -I`): Gauss sums square to ±q for q = 3 … 13; the p-fold keeps them exactly as reciprocity says; the line's whole relations hold only eighth turns; the edges of q slots solve a polynomial with constant term q. In `papers/reads-and-writes.md` §6a.

*Why 3 is not counted the way 2 is (23 Dec 2026, Tom: "Three and twelfth turn"; "Add and record"; R1789).* `runs/prime-share/three.py` and `three.txt` (four parts, under 1 s, `python3 -I`): 3 a square at p ⇔ quarter turn and sixth turn both or neither ⇔ p = 12k ± 1; no relation a sixth or twelfth turn; the twelfth turn's p-fold at a prime; the line's eighth turns count −1, 2, −2. In `papers/reads-and-writes.md` §6a.

*What makes acts even (23 Dec 2026, Tom: "Work on even acts").* `plans/even-acts.md`, `runs/even-acts/check.py` and `check.txt` (about 40 s; needs scipy, `pip install scipy`): nothing in a cycle makes its acts even; a part that comes back does, its writes kept elsewhere, and stays so while it shrinks only where the round is the same at every size; many meetings counted do if their gaps have a mean. By order alone two things can both be even exactly when the word is balanced (every order of 2 to 13 acts); three can be even two by two and not together from ten acts on. *Reads and Writes* §11 "What makes acts even" and the closing's question on the tick. Offered, not ruled.

*The repeats trimmed again (23 Dec 2026, Tom: "Trim the repeats").* `papers/reads-and-writes.md`: about 470 words of what had been added since the trims of 22 December, each point argued once and pointed to elsewhere, no claim changed, every ruling tag and run code kept. Homes: a read's orientation in §5, what no record tells in §11, what the chain from the single vantage puts in in §5, the tick's bounds in §15, the near field with n other parties in §1; a new passage points to these. The closing's open question on what lies across a read is now three. The Opening, §3 and §6a were left as they stood.

*What no record tells about time (23 Dec 2026, Tom: "Work on time").* `plans/untold-time.md`, `runs/untold-time/check.py` (about 7 s): a record tells the order of its acts and not their spacing; a law put in leaves a start and a pace; a tick is two declarations, that the acts are even and how long each is. A passage in *Reads and Writes* §11; ruled as R1788 (Tom: "Record the ruling").

*Which thumbs give exact points (23 Dec 2026, Tom: "Thumbs and exact points"; "Add and record"; R1787).* `runs/prime-share/thumbs.py` and `thumbs.txt` (three parts, about 40 s, `python3 -I`): four exact points for a thumb in the square class of 1, six for 3, two otherwise, over 225 thumbs; steps home only 1, 2, 3, 4, 6; the naming t ↦ 1/t keeps the count and leaves only t = 1. In `papers/reads-and-writes.md` §6a.

*§6a reread (23 Dec 2026, Tom: "Read 6a through").* `papers/reads-and-writes.md` §6a: the prime passages R1775 to R1785 gathered as "Why the prime shares are as they are", after "The same density at a prime"; pointers turned upward; two repeats cut; no number changed.

*Why there are four exact points (23 Dec 2026, Tom: "1"; "Add and record"; R1785).* `runs/prime-share/exact-points.py` and `exact-points.txt` (four parts, about a second, `python3 -I`): only 0, ∞ and ±1 come home under relating by themselves; that is a² + b² of 1 or 2; non-exact shares never line up with their mirrors; the count with thumbs t² = 1, 2, 3. In `papers/reads-and-writes.md` §6a.

*What the dual vantage declares (23 Dec 2026, Tom: "Work it out").* `plans/eight.md`, `runs/eight/check.py` (about 3 s): of the seven numbers and the bit no record tells, the dual vantage declares the length and only names the rest; a length can be wrong because the world has lengths of its own. A passage in *Reads and Writes* §6; ruled as R1786 (Tom: "Record the ruling").

*What a record cannot tell (23 Dec 2026, Tom: "Gather the list").* `plans/untold.md`, `runs/untold/check.py` (under a second): seven numbers and a bit in space, four and a bit in the plane, are of the whole and told by no record; the rest is told by more reads or kept as the record's key. A passage in *Reads and Writes* §11; ruled as R1784 (Tom: "Yes").

*Why the orientation has nothing to hold at 2 (23 Dec 2026, Tom: "work on why the orientation has nothing to hold at 2"; "yes"; R1782).* `runs/prime-share/orientation-two.py` and `orientation-two.txt` (five parts, about 2 s, `python3 -I`): −1 = 1 only at 2; the exchange is a relating only at 2; every invertible table at 2 has det 1; a ring's reversal is a turn only for 1 or 2 places; a two-slot read still shows its orientation. In `papers/reads-and-writes.md` §6a.

*What sets the place across (23 Dec 2026, Tom: "yes, work on what sets the place across").* `plans/place-across.md`, `runs/place-across/check.py` (about 35 s): nothing in a pair's cycle brings in the third member; the kept slot could set the roll about home, and no record can tell what did. A passage in *Reads and Writes* §10; ruled as R1783 (Tom: "Record the ruling").

*Why 2 comes from the nexus (23 Dec 2026, Tom: "work on why 2 comes from the nexus"; "yes"; R1781).* `runs/prime-share/two-nexus.py` and `two-nexus.txt` (six parts, under a second, `python3 -I`): at 2 every relation is its own mirror; 1 + s² = (1 + s)² at 2; the nexus counted as nothing at 2; 2 enters a length once at most; only 2 has its mirror a turn of itself. In `papers/reads-and-writes.md` §6a.

*Sharing K (23 Dec 2026, Tom: "yes, work on sharing K").* `plans/sharing-k.md`, `runs/sharing-k/check.py` (about 17 s): how one K stands to a vantage's ring of reads. All of K in one read holds the whole; divided between two it loses up to 0.3234 bits; taken in turn, none. A passage in *Reads and Writes* §10; ruled as R1780 (Tom: "yes, record the ruling").

*Why 2 is a square at 8k ± 1 (23 Dec 2026, Tom: "work on why 2 is a square at 8k ± 1"; "yes"; R1779).* `runs/prime-share/two.py` and `two.txt` (four parts, about 3 s, `python3 -I`): the nexus turned p times and its mirror added, in whole numbers; the eighth turn under the p-fold on p² places; 2 as the nexus twice over the horizon; Gauss's lemma by doubling. In `papers/reads-and-writes.md` §6a.

*Why the nexus is the eighth turn (23 Dec 2026, Tom: "work on why the nexus is the eighth turn"; "yes"; R1778).* `runs/prime-share/nexus.py` and `nexus.txt` (four parts, under a second, `python3 -I`): the nexus's powers, its round on shares, half the stage's weight each side, 2 as the nexus twice turned back, and 2 a square at p = 8k ± 1. In `papers/reads-and-writes.md` §6a.

*The Opening and the Closing reread (23 Dec 2026, Tom: "yes").* `papers/reads-and-writes.md`: the Opening defines facing, home and the thumb at first use, gives a write its present wording and states the premises once; the Closing's open questions are brought up to R1777. No number changed.

*Why the quarter turn is the horizon (23 Dec 2026, Tom: "work on why the quarter turn is the horizon"; "yes"; R1777).* `runs/prime-share/horizon.py` and `horizon.txt` (four parts, under a second, `python3 -I`): the horizon is relating's only quarter turn; at a prime 4k + 1 it is carried onto the prime share; at 4k + 3 it lands only on the whole ring of p² places; on shares it is a half turn. In `papers/reads-and-writes.md` §6a.

*Why 3, 7, 11 have no share (23 Dec 2026, Tom: "work on why 3, 7, 11 have no share"; "yes"; R1776).* `runs/prime-share/no-share.py` and `no-share.txt` (five parts, about a second, `python3 -I`): a share exactly when the ring of p holds a quarter turn, when 4 | p − 1; the prime share at its prime is the quarter turn; Euclid gives it back; relating fixes two shares or none; a thumb splits the same primes. In `papers/reads-and-writes.md` §6a.

*A prime share is one relation (23 Dec 2026, Tom: "the prime shares might come from the one relation"; "yes"; R1775).* `runs/prime-share/check.py` and `check.txt` (four parts, about 40 s, `python3 -I`): a relation with its exchange carries a² + b²; primes 4k + 1 from one relation each, 4k + 3 from none; a relation splits exactly when the odd part of a² + b² is not prime. `plans/prime-share.md` has the searches. In `papers/reads-and-writes.md` §6a.

*A pull is the reads of two vantages (23 Dec 2026, Tom: "yes"; R1774).* `papers/reads-and-writes.md` §13, the physics paper, `demos.html`'s card and CLAUDE.md say a pull at a place is the reads of two vantages there, back to back, taken together, where they said one read (R1632); SHF (`runs/shf/shf.txt`) had already checked the two halves; no new run.

*What the world gives two reads (23 Dec 2026, Tom: "work on what of the world two reads share"; "yes"; R1773).* `runs/orientation/shared.py` and `shared.txt` (three parts, about 6 s, `python3 -I`): laws the same in a mirror read the same reversed; D ≈ 1.9μ² for a lognormal at e^μ; two reads' wrong guesses by n·D alone, a coin toss at the nexus. In `papers/reads-and-writes.md` §5, "What the world gives two reads".

*Part III reread (23 Dec 2026, Tom: "yes, read Part III").* `papers/reads-and-writes.md` §12 to §16 against the rulings to R1772: the part's opening, the disc's two relations (§13), the balls' letters (§14), which writes are kept and which are bookkeeping (§15), whose the totals are (§16); long passages split; no number changed.

*A read in space (22 Dec 2026, Tom: "yes"; R1772).* `runs/space-read/check.py` and `check.txt` (four parts, about a second, `python3 -I`; needs sympy and numpy): the hemisphere's density is the Cauchy along every line across with the rest left free, its own middle at √3; the reads averaged round the ring are not it. In `papers/reads-and-writes.md` §10, "How this stands to §2".

*Where the orientation was given (22 Dec 2026, Tom: "work on where the orientation was given"; "yes"; R1771).* `runs/orientation/given.py` and `given.txt` (two parts, about a second, `python3 -I`): a pair's sense times the outside members' is the whole's handedness over every turn and mirror of 3, 4 and 5 members; two reads tell same or opposite only through paint in common. In `papers/reads-and-writes.md` §5, "Where it was given".

*The orientation (22 Dec 2026, Tom: "work on what gives a read its orientation"; "yes"; R1770, merged as R1769 and renumbered).* `plans/orientation.md`, with `runs/orientation/check.py` and `check.txt` (four parts, under a second, `python3 -I`): relating and the handover keep which way the ring runs, the exchange turns it round; one read cannot tell its orientation, two of one paint tell same or opposite; with three members the turns keep which way round. In `papers/reads-and-writes.md` §5, "The orientation is carried, never made".

*The number of facings is the shape's (22 Dec 2026, Tom: "yes"; R1769).* `papers/reads-and-writes.md` §1, §2 and the Closing: how many facings there are belongs to the shape held whole, K to the read; R1732 had both set by the read.

*The mechanism as a bridge (22 Dec 2026, Tom: "rule the bridge reading too"; R1768).* `papers/reads-and-writes.md` §5a, §6 and §9: with a's size known and both amounts on one beam, where the thumb rests gives B*/A.

*B = A, and the dual vantage (22 Dec 2026, Tom: "yes, rename and record the b=a ruling"; R1766, R1767).* `papers/reads-and-writes.md`: the Opening, §1 and §6 say B = A declares that the 1 is a length, not that a and b are equal; the double vantage is renamed the dual vantage in the paper and `CLAUDE.md`.

*The one relation carried further (22 Dec 2026, Tom: "this simplification might be helpful to other parts of the paper"; "yes").* `papers/reads-and-writes.md`: the Opening, §2's table, §3's read by itself (the thumb no longer left free), §6a and the Closing.

*Section 2 rewritten from the one relation (22 Dec 2026, Tom: "yes, rewrite §2 starting from the one relation").* `papers/reads-and-writes.md` §2 begins with the one relation a read has and its thumb at 1; the weight and where it comes from follow; the count, packaging and the configuration stand last, as the shape held whole.

*Where relation space and the world meet (22 Dec 2026, Tom: "that's why the Nexus is so remarkable, it's the hook into physical space."; "record the nexus as a ruling"; R1765).* A passage in `papers/reads-and-writes.md` §5a, after "The nexus is a balance": relation space singles the nexus out and a balance finds it, with no size on either side; a ratio and never a length; K says how finely.

*Joining fixes the thumb (22 Dec 2026, Tom: "yes, add it to Part I and save the check").* `plans/closing-thumb.md`, with checks in `runs/closing-thumb/check.py` (output `check.txt`, about 15 seconds): one pair leaves its thumb free; three pairs close only if their thumbs multiply to 1, so one thumb shared by all is 1; the count of members gives the round shapes; facings force the thumb to 1; packaging, n members as n − 1 relations of two, nested. In `papers/reads-and-writes.md` §2. The thumb ruled after, R1760 and R1761; packaging, R1762 and R1763 (relation space always counts the members); a read is one relation at any number of facings, R1764.

*The mechanism has its own section (22 Dec 2026, Tom: "yes, give the mechanism its own section").* `papers/reads-and-writes.md` §5a, "A mechanism": the passages from "The balance beam" to "What was found of it", moved whole out of §5. Entries below that place them in §5 mean §5a. `demos.html`, essay 63 and `CLAUDE.md` point to §5a.

*A fourth stream on the plank (22 Dec 2026, Tom: "yes, add a fourth stream"; R1759).* `plank.html` now has two pairs, a and b in blue and red, c and d in green and purple, each with its own driver (plank or tube), its own "both times" and its own thumb. The second thumb is the dot in green and purple, looked for on the first plank, the first ring (with its slot) and the trace. At rest its slot is that of (d/c)/(b/a): any of the four moves it, either pair ten times as large does not, nor does which driver either has. This replaces the third stream set against a (next entry), the case where a drops out and the slot is c/b, which stays in *Reads and Writes* §5. In the code a body is one pair (`state` the first, `state.q` the second, `near` and `far` its streams, c and d being `z` and `w`).

*A third stream on the plank (22 Dec 2026, Tom: "yes, do both.   than add a third stream").* `plank.html` shows what the mechanism is for (R1758). c, in green, is set against a on a plank (or in a tube) of its own, `state.q` its thumb, driven by the same `step`; its place is marked on the first plank, on the ring, with the slot it falls in, and in the trace. At rest its slot is the slot of c/b: a moves both thumbs and drops out, b moves c to another slot, all three times ten leave it. "Let them vary" varies a and b and leaves c alone. The figures are two planks over the ring and the first pair's pulls and trace. In *Reads and Writes* §5, "What it is for"; the mechanism is also in its Opening and Closing.

*The resolver converter and the driven thumb (22 Dec 2026, Tom: "yes, work it out").* `plans/resolver-and-thumb.md`, checks in `runs/read-alone/resolver.py` (output `resolver.txt`). One balance: both move by the sign of b p − a q, the converter on the arc, the plank on the chord. Two uses: the converter finds which slot of a fixed ring the share is in and must be told the unit; the driven thumb makes the share the unit, needs no unit told, and its ring says nothing of a and b. A change of unit carries one to the other. The converter's ring is the whole turn, not the read's ring (a correction to `plans/mechanism-literature.md`). In *Reads and Writes* §5; ruled after, R1758.

*Has the mechanism been put together before? (22 Dec 2026, Tom: "yes, search for it").* `plans/mechanism-literature.md`: twenty web searches, thin. No part is new; the assembly was not found. The nearest is the tracking resolver converter, a null loop that uses only the ratio of two signals and gives one of K equal steps of a turn, which are K equal shares of the Cauchy: there the ring is fixed and the level finds a place on it, here the level sets the unit. In *Reads and Writes* §5, essay 63 and the line of R1756 in `CLAUDE.md`.

*The ring counted in the thumb (22 Dec 2026, Tom: "yes, record the ruling and correct them").* `plank.html`'s ring had been turned to stand on the thumb, as if the thumb were the read's centre; by R1757 it is the unit. The ring now stands still: once round is the whole relation space, home just after the join at the top, all b just before it, K even slots, the thumb half way round at every moment, the density per unit of slope a line outside. The places move through it. The slots' edges are marked where they fall on the plank, along the tube, and as cuts on the relation space laid flat at the foot; with K odd the thumb is in the middle of a slot. Gold is still where the two are level, half way round only at rest. Hook: `unit` in place of `centre`, and `edges` now b's shares. The two entries below about the ring describe the page before this.

*Centre or unit (22 Dec 2026, Tom: "work it out first").* `plans/centre-or-unit.md`, checks in `runs/read-alone/centre-unit.py` (output `centre-unit.txt`). Essay 63's open question: the driven thumb is the read's unit, and its centre is home, the orientation's. Ruled after, R1757, and `plank.html` corrected.

*Essay 63, The sliding wall (22 Dec 2026, Tom: "this assembly seems like a mechanism, just plug in a and b", then "yes, write the essay").* `papers/essays/63-the-sliding-wall.md`, on `essays.html` and in the essays' README. The mechanism from start to finish, opening on the gas tube. It found that "the thumb" is used two ways, as the read's centre (`plank.html`, `any-centre.html`) and as its unit (R1580, R1677), which are different reads; `runs/read-alone/tube.py` has the example, a = 8 and b = 2. Settled, R1757. Later the same day (Tom: "yes, add both to the essay") two sections were added, "What it is for" (R1758) and "A second tube" (R1759), with 8 and 2 read against 6 and 3: sixth slot of eight.

*The gas tube on the plank page (22 Dec 2026, Tom: "yes, make the tube demo").* `plank.html` has "Driven by": A plank, or A gas tube. In the tube a (blue) is on the left of a sliding wall and b (red) on the right, as many specks as there is of each; each pushes as its amount over its room, and the wall, which is the thumb, rests at the gold mark where the pushes are equal. The thumb's place is kept in one variable (`state.c`), so the two drivers hand it to each other and the ring, the two pulls and the trace do not ask which drives. The wall moves toward b's end as there is more of a, so under the tube the relation space at the foot is laid the other way about, all b to all a. The wall has a weight, so ×10 gets there sooner and rests in the same place; the plank's motion is the same at any size. With reduced motion the specks stand still.

*The gas tube (22 Dec 2026, Tom: "this assembly seems like a mechanism, just plug in a and b").* `runs/read-alone/tube.py` (output `tube.txt`): a second driver for the thumb, for R1756. A wall sliding in a sealed tube between two gases at one temperature rests at a/(a + b) from a's end, in symbols from the ideal gas law. The page is `plank.html`, "Driven by: A gas tube".

*The ring of K on the plank (22 Dec 2026, Tom: "yes, add the ring of K").* `plank.html` has a second figure beside the plank: `any-centre.html`'s ring, its centre the thumb's place, which gravity moves and no hand does. The places stand still, home at the top; the peak, the K slots and the join go round with the thumb. A place x of the plank is `atan2(x, 1 - x)/pi` of the way round, so the thumb keeps to the right-hand side, the left being home's other side. The gold diamond there is where the two are level, as on the plank, and not the ring's own a = b, which `any-centre.html` marks and this page does not. A control for K. The hook has `centre` and `edges` too.

*The thumb, driven (22 Dec 2026, Tom: "but think about it, without knowing anything about the size of a and b, we know their combined Nexus with the help of gravity.    with that we drive the thumb.", then "yes, make the demo").* `plank.html`: a plank across a round log, a and b hung from its ends. The place it touches at is the thumb, and gravity rolls it to the gold diamond where the two are level. Under it, the two pulls about the thumb as one bar and one divider, which comes to the middle; and the plank laid flat, with the thumb's way (dark) and the level place's (gold) under it, the newest at the top. Sliders for a and b, both times 1, 4 or 10 (the motion is the same), and "Let them vary", two slow swings the thumb follows a little behind. The motion is worked in symbols in `runs/read-alone/plank.py`; hook `__plank` (`state`, `level`, `step`, `shares`, `L`). 300 pairs from any start came to the share within rounding.

*Essay 62, The new nexus (22 Dec 2026, Tom: "yes.   think about it, a and b both have their own nexus or median.   bring a and b  together into a relation space creates  a new nexus between a and b").* `papers/essays/62-the-new-nexus.md`, on `essays.html` and in the essays' README. A median is a nexus of the two parts a cut makes of one thing; two things together have a new one that their own medians do not give; the read by itself in four steps. Checks in `runs/read-alone/two.py` (output `two.txt`), under a second.

*The nexus marked on the pages (22 Dec 2026, Tom: "yes, mark the nexus on the demos.   the Nexus is important because it serves as a balance beam.").* In gold, on `any-centre.html`, `relation-space.html`, `k-chord.html`, `k-capacity.html`, `apex.html`, `members.html` and `tipping.html`, by `divider.js`: `nexus(x, y, r)` a diamond on the cut itself, where the two colours are the same height, and `pivot(x, y)` a balance's pivot under the middle of the scroll bar, the one place its divider makes them equal. It is not the density's peak (R1752): on `any-centre.html` the peak goes past it. There it is marked twice, on either side of home, the ring there showing every way of standing twice; and the join, which was gold, is grey. On `tipping.html` the diamond is where the beam's pivot would rest were the two loads equal. `members.html` has none for one member, which has nothing to be equal to.

*The paint drawn even (22 Dec 2026, Tom: "but notice, the paint is equally dense, only the ratio between red and blue is changed", then "yes, redraw them with the paint even").* On `any-centre.html` (the ring and the line) and in the enlarged slices of `relation-space.html` the colour had been filled up to the density, which looked like more paint at the centre. Every place holds one whole, a + b = 1, so the places are now a band of one height and the density, the read's alone, a line clear of it with no colour under it, the slots' edges running from the one to the other. The slider is for the demo only (Tom: "the slider is just for demo purposes, because colors work well to visuallize the  density"). Blue and red stand for any two relations (Tom, after it: "but notice that blue and red are irrelevant.   they are place holders for any two realtions."), so the band is no paint: a place's ratio is which place it is, and these figures draw no paint at all. The paper says so in §3, "The read by itself".

*One bar and one divider on the relation-space pages (22 Dec 2026, Tom: "yes.    a relation space is a+b=1 naturally or you can create a+b=1 with a scroll bar.").* `divider.js`, loaded by `relation-space.html`, `k-chord.html`, `k-capacity.html`, `apex.html`, `members.html` and `tipping.html`, which had mixed blue and red as light. Two lights are no relation (Tom: "more red does not mean less blue"), so every place is now drawn as both, cut where the divider stands there: `cut(x)` a fill with a hard edge, `strip` the relation space laid straight, `band` the same along an arc (a inside, b outside). The first four also have the scroll bar (`scroll`), whose divider is the centre, or on `apex.html` the place (it took the slider's); at the join it is empty. On `k-chord.html` the paint called Colours is The divider. On `members.html` a dot is blue where there is more of a and red where there is more of b, the two meeting at the pair's nexus, and one member alone has one colour, its band as wide as it is full. Found on the way: the look's arc was laid from `equalWeight(48)`, which that function does not cut evenly (it halves, so it wants a power of two), and showed a flat; the arcs are laid from 64 now. `any-centre.html` keeps its own copy of the bar.

*Any centre (22 Dec 2026, Tom: "make the demo").* `any-centre.html`, the read by itself (R1751). Two colours are no relation by themselves (Tom, the same day: "it's not a true relation space, more red does not mean less blue.  however you can simulate a relation space with a third thing moving the colors again."; it had been a colour wheel, then blue and red mixed as light), so one bar at the top holds a (blue) and b (red) with one divider, the third thing, between them: moved, it makes more of one and less of the other, and it moves the centre. Every place of the other three figures shows where the divider stands there, blue below and red above; the two sides of home mirror, and under the buckets' rule all b begins again at all a. The ring keeps the places still and moves the centre, the density drawn outward; the line keeps the centre still and the places pass under the peak, each slot the same area; the strip counts the K slots, all alike. Controls: the divider, Centre, One slot on, Play, K, and Rule (Relation, or Two buckets, whose density has no peak); every figure can be dragged, the place kept under the finger. Once round is one relation space to either side of the centre. Hook `__centre` (`state`, `share`, `rules`, `edges`). No text on it.

*The read by itself (22 Dec 2026, Tom: "we can understand the read completely without having any idea about the paint").* R1751. `plans/read-alone.md`, exact checks in `runs/read-alone/check.py`: densest at its centre and read evenly from any centre, with a and b recombining linearly, is the Cauchy; a finite capacity makes it the ring of K. The peak is what rules out the two buckets' rule, which the paper's older reasons let in. A passage in §3 of *Reads and Writes*. A read takes nothing back, so essay 61 and `reels.html` now speak of a step out and a step in.

*Two reels, a demo and essay 61 (22 Dec 2026, Tom: "explore it in a demo, then write an essay about what you learned.   I'm thinking like a read and write are inverse operations.").* `reels.html`: two rings of K slots drawn as reels, the second the first with the breath run backward; Read, Write, Play, the breath by hand, K, the second ring there or not, the slots passing the join as a tape, and the Cauchy of width k and 1/k below; hook `__reels`. No text on it. `papers/essays/61-the-two-reels.md` says what was learned, with checks in `runs/breath/inverse.py`: inverse with both rings, one way round only with one, and a read that undoes a write takes the record back where a look leaves it. Not ruled.

*A breath in and a breath out (22 Dec 2026, Tom: "maybe sometime like the read is a breath in and write is a breath out, both inverse cauchies at the Nexus.").* `plans/breath.md`, with exact checks in `runs/breath/check.py`: the Cauchy drawn in and let out are inverses equal only at the nexus, which is a zoom and writes nothing; the handover is the breath out that writes, and its undoing, with the side given back, the breath in. With K on both sides (`runs/breath/rings.py`, Tom: "reading and writing k, via the cautchy rings"): a ring of K pointers is written as one place and one place is read as a ring of K, and the K written has to be the K read. A candidate, not ruled; the paper is unchanged.

*Does a kick keep in our way (22 Dec 2026, Tom: "try the kick next").* `plans/kick-keeper.md`, `plans/keeper.md`'s step looked for in a collision, with exact checks in `runs/kick-keeper/check.py`: the line a ball leaves on is the push's line added to itself, and the other ball's gain holds whether it came back or went on; a row of kicks does not repeat the step. Not a ruling; in the paper as a passage in §14.

*The keeper, through our own reading (22 Dec 2026, Tom: "it might be interesting to explore however through our reading").* `plans/keeper.md`, the question of `plans/keeping.md` asked again in shares alone, with exact checks in `runs/keeper/check.py`: what one relation space drops by crossing its join a second holds as a side of its nexus, by the same step with the two exchanged; a keeper of K places holds log₂ K bits. Not a ruling; in the paper as a passage in §5.

*What keeps a write (22 Dec 2026, Tom: "work on the keeping").* `plans/keeping.md`, a note after `plans/record-in-part.md`, with exact checks in `runs/keeping/check.py`: the kick, the pull and the part kept are one case, what a thing stops holding being with what it has met; a thing cannot settle by itself, and a write stays until what was passed on comes back. Not ruled (Tom: "I don't think we have anything new to say about this."); the paper is unchanged.

*A record kept in part (22 Dec 2026, Tom: "work on the record").* `plans/record-in-part.md`, a note after `plans/what-is-a-write.md`, with exact checks in `runs/record-in-part/check.py`: how much is kept is a share (the arc) and not a whole write now and then (the chord), shown on points ERA had already read; what is kept is kept between the two that met. Ruled the same day, R1750; in the paper at §4 and §15.

*What a pull does, ruled (22 Dec 2026, Tom: "Record the ruling"; R1749).* It passes motion on and makes nothing new, a little at a time; only head on does anything jump. In `papers/reads-and-writes.md` §4 and §13 ("What a pull does"), §5 and the open questions; `plans/pull.md`, `runs/pull/check.py`.

*What a pull does (22 Dec 2026, Tom: "work on the pull").* `plans/pull.md`, a note after `plans/kick.md`, with checks in `runs/pull/check.py`: a pull passes motion on and makes nothing new, a little at a time; the bend is a share; the jump belongs to head on, not to contact. A candidate, not ruled. It corrects a line in `papers/reads-and-writes.md` §4, `CLAUDE.md`, SPN and `plans/kick.md` that said a pull has no crossing.

*What making a write does, ruled (22 Dec 2026, Tom: "Record the ruling"; R1748).* It passes something on and makes nothing new; in a contact it turns closing into leaving, one crossing of the join. In `papers/reads-and-writes.md` §4 and §14 ("Inside the contact"), §5 and the open questions; `plans/kick.md`, `runs/kick/check.py`.

*What a kick does (22 Dec 2026, Tom: "work on the kick").* `plans/kick.md`, a note after `plans/what-is-a-write.md`, with exact checks in `runs/kick/check.py`: a kick passes on what was there and turns closing into leaving, one crossing of the join; the other ball holds what one no longer does. A candidate, not ruled; the paper is unchanged.

*Out of scope (22 Dec 2026, Tom: "things that life do, like consciousness, ideas math, love, those are out of scope. better to not complicate the already very complicated situation." R1747).* What living things do is out of scope: `papers/reads-and-writes.md` §4 drops the examples from the mind that R1746 brought in, and the wording of a write stands.

*What a write is, ruled (22 Dec 2026, Tom: "if humans only do it, and it's in our mind only, its probably not a write. for example, is ai output a write, not really. ideas are not writes."; "Record the ruling"; R1746).* A write is what the reads do not hold, kept in the world whether or not anyone knows it; an idea, a count, a number or an AI's output is not one, the thing that carries it is. In `papers/reads-and-writes.md` §4 (rewritten, with "What the reads do not hold" new), §5, §15, the opening and the open questions, two lines of the physics paper, CLAUDE.md, and `plans/what-is-a-write.md`, whose first wording let in an idea put on paper. What does the keeping stays open.

*What a write is, one candidate (22 Dec 2026, Tom: "Work on the write").* `plans/what-is-a-write.md`, checked by `runs/what-is-a-write/check.py`: a write is what the reads do not hold, kept where a later read can meet it. Two kinds are dropped, which one of K and the size. The first has to jump because the read's places are joined into a ring; the second does not until it is counted in a unit. Nine uses of the word are tried on it, six fit and three fit in part. Nothing is ruled and the paper is unchanged; the question left for Tom is whether a bare size, with no unit, is a write.

*Six small faults of *Reads and Writes* put right (24 Dec 2026, Tom: "yes, fix the six small faults").* From the state
page's "Left for Tom", which is renumbered: Sheppard's year (1898), a "corner" in the Closing, §8's thumb, the depth of
two "not found", SPN's missing R1233, and `runs/two/two_thumbs.txt`, the saved output `checks.sh` compares with. No claim
changed.

*The two older groups of mathematics references checked (24 Dec 2026, Tom: "yes, check the older mathematics
references").* Fourteen, in `plans/references-check.md`, "The two older groups": six opened, three by abstract, five
through later papers. Denjoy goes beside Salem and Daniels beside Parry 1962; that a compact group has one even measure
is von Neumann's; Giampieri and Isola's family is EUC's exactly (`runs/euc/family.py`, `family.txt`). No claim changed.

*The neighbours of the world-of-cycles hypothesis checked (24 Dec 2026, Tom: "yes, check the neighbours passage").*
*Reads and Writes* §15's ten, in `plans/references-check.md`, its last section: eight read (one by abstract), Zuse and
Fredkin not opened. The causal-set slogan is Sorkin's of 2003 as far as found; eleven references added; no claim changed.

*The physics references checked (24 Dec 2026, Tom: "yes, check the physics references").* The 32 in *Reads and Writes*
marked as from memory, in `plans/references-check.md`, "The physics groups": fourteen opened, one in a longer account,
eight by abstract, eight through later papers, one not checked (Englert and Bergou 2000). Put right: Fuchs and Caves
1995 for the overlap, one title, one page number, and Zurek 2003 named; no claim changed.

*`plans/references-check.md` (24 Dec 2026, Tom: "yes, open and check the 33 references").* The 39 references *Reads and
Writes* marked as not opened, and 7 from memory, looked for on the open web and held against the paper: nineteen opened
at the passage used, one in part, eight by abstract, eleven through later papers. Five put right (two titles, Barbour
2003 for size, Dickson's three, Hamilton's product); no claim of the series changed. Each entry in the paper's list says
what was read of it. The last three from memory were looked up on 25 December, and the physics paper's after them (its last two sections); all hold.

*The physics paper's small items put right (24 Dec 2026, Tom: "yes, work through the physics paper corrections").* The 77 left in `plans/physics-paper-check.md`, each checked against its run, plan or *Reads and Writes* first. In `papers/reads-and-writes-physics.md`: the selected point is the single vantage's (R1703); what was said twice is said once (the inverse square in §6.1 and §6.4.1, the disc and the circuits in §7.2, the leftover phase in §8.5 and §11, the number system in §9, told in *Reads and Writes* §5); wrong or loose facts put right (Γτ over eight orders, Euler's split at twenty-four terms, the gold foil 3.2σ below the circle, TTC's 75, the read's short coverage in the brightest bins, five reproductions and not four); any rational pick but 0 and ±1, not any exact one, leaves only the Cauchy unchanged; radiation reaction marked as reached (GWR); §13.2's kinds said; twelve references added. No run was made and no run's record changed.

*The physics paper put right (22 Dec 2026, Tom: "Check physics paper", then "Fix those first").* `papers/reads-and-writes-physics.md` read whole against `papers/reads-and-writes.md` and its serious items fixed: §2 now opens with relation space and K and says the stage's weight is a premise; §1.1's table no longer rests on a continuous read; the paint is no longer credited to the stage (§4.3, §6.4, §9, §12.3, §13.1); §13.4 says the vantages need not agree; the wrong facts are put right; its pointers to *Reads and Writes* use the present section numbers. Four small faults in *Reads and Writes* (§6, §12, §13, §16) fixed with it. The small items, by section, are in `plans/physics-paper-check.md` (all put right since, above).

*The world of cycles, a separate hypothesis (22 Dec 2026, Tom: "Separate hypothesis"; R1745).* That the world is made of read–write cycles (R1320) was called the central hypothesis in `papers/reads-and-writes.md` §9 and §15 and a separate one in §5; it is separate everywhere now, named "the world-of-cycles hypothesis", in the paper, the physics paper, the essays, `essays.html`, `demos.html` and `pool.html`. The one cycle (§5) is the paper's own and stands without it.

*The essays put right (22 Dec 2026, Tom: "Fix them in the essays").* The 87 serious items of `papers/essays/corrections.md` put right in forty essays: things that read, a continuous or sequential read (12, 16 and 26 partly rewritten: a read is a frame, neither an index nor an iterator), K before or after the thumb, LIGO's ratio as a direction, agreement owed, data as evidence for the stage (33 §20, 3 §§7 to 10), the chord and the arc given to the wrong vantage (2 §4, 5 §3), and the wrong facts (half-slope ½ is a speed of 4/5 in 48, 50, 52 and 54; the shares of the halving stretches in 4 and 22; the circle seen side on in 9, SPN R750's open point; the nesting in 10). Dated notes the bodies no longer need are gone. The README's account of reading, writing and the Cauchy is rewritten to the paper; the list keeps the small items.

*The essays' corrections, kept beside them (22 Dec 2026, Tom: "I meant they are not meant for publication,  but for AI iteration.").* `papers/essays/corrections.md`: the check of all sixty essays against the paper, the nine ideas most often out of date first, then each essay's items with line and fix, 87 of them serious. The README and CLAUDE.md send a session there before it builds on an essay. No essay's body is edited.

*The essays checked, and left (22 Dec 2026, Tom: "Check the essays", then "The essays are internal documents only.").* All sixty were read against `papers/reads-and-writes.md`; many are behind it (things that read, a continuous read, K after the thumb, LIGO's ratio as a direction, "half the speed of light" in 48, 50, 52 and 54 for a half-slope of ½, a speed of 4/5) and none was edited. The check found one wrong figure in the paper, §9's SHD share (133,000 and 58,000, not 67,000 and 29,000), put right.

*The opening rewritten (22 Dec 2026, Tom: "Rewrite the Opening").* `papers/reads-and-writes.md`: the opening starts from a swing's height and rate and takes one term a paragraph (relation space, read, stage and paint, write and cycle, vantages, order, claims, standing); it names the stage, the capacity K, the linear premise, the ring and the whole numbers, and marks "write" provisional. New subtitle: "geometry its completion, physics a and b in other stuff". The status, the records, the list of pages and the note on R-numbers moved to "How this paper is kept", before the references. §1 says the orientation gives home (R1744).

*§15 broken up (22 Dec 2026, Tom: "Break up section 15").* `papers/reads-and-writes.md`: ZNO, DCH, QND, ERA, HND, SFT, HTS and EUC now give their result first and run on in short paragraphs with lead-ins (the longest was 877 words, now 238); the central hypothesis, "Writes are parallax" and "Clusters, read as pairs" are cut the same way; an opening paragraph maps the section and says once that no data settle the stage (R1695). Letters: K is the capacity only; ERA's K is written I and its purity p, HND's digit count n. Every number, kill and old title kept. That finishes the read of Part III and of the paper.

*The closing brought up to date (22 Dec 2026, Tom: "Update the Closing").* `papers/reads-and-writes.md`: "What is ours" now has the stage configured by the read (R1732) and the chain from one premise (the vantage, the ring, the whole numbers, the Cauchy; R1716, R1717, R1719), said as a candidate on a thin search with what it puts in named; the open questions open with what a write is, what sets K, what gives a read its orientation and across, why a pair is the same with or without a third, and the join's two conjectures. The opening's line that the vantages "share every number" is worded by R1710. Still open from the read of Part III: §15's length and its letter K.

*Part III put right in nine places (22 Dec 2026, Tom: "Read Part III"; "Fix those first").* `papers/reads-and-writes.md`: five errors (§13's concurrence, twice the density per ln s; §15's SWN keeps the stream's median, not its corner, R1718; §14's restitution and speeds are numbers, not writes, R1421; the cut shot's three pages named; §15's pairs of whole numbers are a and b themselves, no relation space of counts, R1692) and four conflicts (§16's agreement of the vantages, R1710; ACT and Ω_m against "predicts nothing of its own", R1698; no ball reads, R1679; "write" provisional, R1713). Still open from the read: the Closing cites no ruling after R1699 and its open questions lack a write, the orientation and the pair with or without a third; §15 is 8,300 words with six paragraphs of 650 to 880; K does three jobs there.

*Part II's repeats trimmed and its lines rewrapped (22 Dec 2026, Tom: "Trim the repeats").* `papers/reads-and-writes.md`: nine passages of §7, §8 and §11 say once what they said again (about 90 words; Part II repeats less than Part I did), pointing to §7 or Part I, no tag or run code lost; 51 paragraphs of Parts II and III with stray or overlong lines rewrapped, their words compared and the same. That finishes the read of Part II.

*The cycle runs moved to §15 (22 Dec 2026, Tom: "Yes", to moving them).* `papers/reads-and-writes.md`: KSC's nine runs and SWN's stood in §10 "Three loops"; they are in §15 now, five short paragraphs from "A turn kept through the cycle" to "The same write, against a mean carried", every word and number kept. THP's exact step stays in §10, being geometry, with a pointer. Still open from the read of Part II: repeats and stray line breaks.

*What Part II was missing (22 Dec 2026, Tom: "Add what is missing").* `papers/reads-and-writes.md`: §7 "The orientation gives home" (the direction faced is home, a facing is a member; in space the across stays open, R1744, R1733), §7's premise of the turn tied to §2's (R1686, R1741, R1742), and §10 "The axis, and how three close" (§5's closing drawn: four wedges round c's leg and four folded over, R1737 to R1739). No new claim. Still open from the read of Part II: the THP, KSC and SWN runs in §10's "Three loops" belong in §15; repeats and stray line breaks.

*Part II put right in nine places (22 Dec 2026, Tom: "Read Part II"; "Fix those first").* `papers/reads-and-writes.md`: five errors (§7's table, 0 is home; §8's density per ln s, ½·sech(ln s); §10's stretch loop, 0.2086 against 0.2079; §11's fractions are Ω's, and what the share in "a mean share times a length" is) and four wordings (K not before the thumb, R1702; ln(A/metre) an amount, R1421; "write" provisional, R1713; §8's near and far are of distance, R703, where §2's are of a share). Still open from the read: the orientation, the premise's link to §2 and three members are missing from Part II; the THP, KSC and SWN runs in §10's "Three loops" belong in §15; repeats and stray line breaks.

*Terms explained at first use (22 Dec 2026, Tom: "Explain the terms").* `papers/reads-and-writes.md`, a few words each, no glossary: anchored, different, composed by the turn, paint and thumb in the Opening; anchored again, with its reason, in §1's test, and pivot, bridge, handover and stage there; play, join, near and far field, Bayes–Laplace and Jeffreys in §2. The meanings are the rulings' own (R1689 for anchored and different); no claim changed.

*Three long passages broken up (22 Dec 2026, Tom: "Break up the passages").* `papers/reads-and-writes.md`: §2 "Configured by the read", the four points of §3 "Calibrated against the map" and §6a "The same density at a prime" are short paragraphs under their old titles, with small italic headings; no claim changed.

*Part I's repeats trimmed (22 Dec 2026, Tom: "Trim the repeats").* `papers/reads-and-writes.md`: each point argued once and pointed to elsewhere, no claim changed and every ruling tag kept. Homes: N never read, the package and the ring of K pointers (moved from §2) in §3, the lemniscate in §2, the join's crossings in §5, the two vantages' difference in §6; "no number the classical account lacks" (R1698) once in the Opening for the whole of Part I, so a new passage of Part I does not repeat it.

*§2 and §3 put in order (22 Dec 2026, Tom: "Reorder 2 and 3").* `papers/reads-and-writes.md`: whole paragraphs moved, no claim changed. §2 now goes the weight and what is plain of it (median, no mean, total, charts), where it comes from, how it is used and configured; §3 opens with what a read is, K, the selected point, the package and the thumb; the four number theory paragraphs of §3 are a new §6a at the end of Part I, after the join they use. No section is renumbered; an earlier note that puts those four in §3 means §6a.

*Negative shares explained (22 Dec 2026, Tom: "Draft the passage"; "Put both in").* `papers/reads-and-writes.md` §2 gains "What a negative share is" (past the horizon; read back on the ring by t ↦ −1/t, with one crossing of the join; or, where slots lie on both sides of home, a place on the other side), and "What the composition leaves" says that on the ring the pair is s and s ⊕ 1, a nexus apart. `runs/linear-premise/negative.py` and `negative.txt` are the check, exact fractions, under a second.

*R1743 and R1744 recorded (22 Dec 2026, Tom: "Record both").* The single vantage forces that a point is selected and declares that this point, the nexus, stands for where the thing read lies (R1743); a facing is a member, the direction faced is the orientation, and the orientation gives home (R1744). SPN's R-list and log, with a note in R1739; CLAUDE.md, two new lines at the top of "The sweep, the read and Ω" and the lines of R1701, R1735, R1736, R1738 and R1739 reworded; `papers/reads-and-writes.md` §1, §3, §5 and §6.

*Part I put right in four places (22 Dec 2026, Tom: "Read Part I"; "Fix those first").* `papers/reads-and-writes.md`: §5's handover says for each half where home, the old nexus and the horizon go, and a new short paragraph says the two routes are laid on both sides of home, with the same bits; §1 calls "what a read holds is a relation space" what the series is about and not a premise (R1719); §1's miscount and the Opening's "corner" corrected. Whether the thumb is forced or declared, and the three uses of "facing", wait for a ruling.

*The change notes moved (22 Dec 2026, Tom: "Move the change notes").* `papers/reads-and-writes-changes.md` holds the dated notes that stood at the front of `papers/reads-and-writes.md`, word for word, oldest first; a new one goes at its end. The paper keeps its title, authorship and status, one line pointing there, and a new line naming the nine pages that show what it says.

*R1742 recorded (22 Dec 2026, Tom: "Record the ruling").* A pair is the same pair with or without a third member, so the linear rule comes out for two members as for three; a single vantage does not have three members of itself and need not. SPN's R-list and log; CLAUDE.md, a new line at the top of "The sweep, the read and Ω", R1741's and R1719's lines pointed to it; `papers/reads-and-writes.md` §2, two paragraphs, with §5's pointers and a header line; notes in `plans/linear-premise.md`, `plans/cauchy-own-terms.md` and `plans/assembly-map.md`.

*Three members (22 Dec 2026, Tom: "Work on three members").* `plans/linear-premise.md` gains "Three members": a single vantage does not have three members of itself (a two-member vantage with the lemniscate's rule meets everything said of it), but a pair that is the same pair with or without a third beside it must keep the linear rule, so it comes out for two members at the cost of that premise. With a third member, shares are added and multiplied by reads crossing. `runs/linear-premise/members.py` and `members.txt` are the check (three seconds, mpmath). A wording is offered; no ruling, and the paper is unchanged.

*R1741, correcting R1740 (22 Dec 2026, Tom: "Correct the ruling").* With three members the linear rule comes out of two conditions: any place home and any across, and a read being every mixture, in shares, of its home and what lies across, whatever the home. The condition on the ends is withdrawn, and the powers s^k of a share are names for one stage. SPN's R-list and log (R1740 marked); CLAUDE.md's line rewritten in place; `papers/reads-and-writes.md` §2's passage rewritten in three paragraphs, §5's two pointers changed; notes in `plans/linear-premise.md`, `plans/cauchy-own-terms.md` and `plans/assembly-map.md`.

*The ends (22 Dec 2026, Tom: "Work on the ends").* `plans/linear-premise.md` gains "The ends": R1740's third condition does not follow from its first two, which hold for every power s^k; the powers are names for one stage and not rival weights. It can be replaced by one rule for a read from any home, every mixture in shares of the home and what lies across, which leaves k = 1; that is the linear rule in a small form. `runs/linear-premise/ends.py` and `ends.txt` are the check (two seconds, sympy). A correction to R1740 is offered; no ruling, and the paper is unchanged.

*R1740 recorded (22 Dec 2026, Tom: "Record the ruling").* With three members linear recombination is not a premise: it comes out of any place being home and any across, a read from one member keeping the ratio of the other two, and the ends being ordinary places; with two members it is still put in. SPN's R-list and log; a line in CLAUDE.md at the head of "The sweep, the read and Ω", R1719's open point pointed there; `papers/reads-and-writes.md` §2 gains "With three members the first premise comes out", §5's "What the vantage has" and "From the single vantage" point to it; notes in `plans/linear-premise.md`, `plans/cauchy-own-terms.md` and `plans/assembly-map.md`.

*The linear premise (22 Dec 2026, Tom: "Work on the premise").* `plans/linear-premise.md`: whether linear recombination, the one premise the read's geometry puts in (R1719), is forced. With two members it is not. With three, the reads from three homes must meet in the same places, which leaves only the powers s^k of a share, and ordinary ends leave k = 1, so the linear rule and the pair's Cauchy come out. It trades premises and does not remove them; it needs three members. `runs/linear-premise/check.py` and its output `check.txt` are the exact checks (three seconds, sympy and mpmath). A working note with a wording offered; no ruling, and the paper is unchanged.

*§5 of Reads and Writes put in order (22 Dec 2026, Tom: "Tidy section 5").* `papers/reads-and-writes.md` §5 goes in five parts: the cycle (a bit and its relation space to the read's frame), the ring ("The join", "Ring and circle", "The join is the horizon and home at once", "A paint on the stage", "What crosses the join", "Two conjectures about the join", "What the rings write", "The tie", "What is classical in the ring"), three members ("Three members close about one", "The axis", "The pair", "The sky word", "With three parties"), the single vantage ("What the vantage has", then "From the single vantage", its chain now steps) and the cycle run. The ring's, the members' and the vantage's paragraphs are rewritten, the rest moved. Checked by script: every number, name, file and ruling tag of the old section is in the new one, but R1734's tag, which R1735 corrected. No claim changed.

*R1739, the pair (22 Dec 2026, Tom: "Take up the pair"; "Record the ruling").* A read's pair is a home and what lies across it: the facing gives the home; what lies across is a place in the relation space of the other members, only one with two members, open with three. The stage prefers neither: three members give six orders (home, across, axis), exactly one renaming carries any to any other, and the weight is unchanged by every renaming. Not known: what gives a read its facing or its across. *Reads and Writes* §5 a paragraph and a header line, CLAUDE.md a line (R1738's open point pointed there), SPN's ruling and log, `plans/stage-at-a-prime.md` §8. Checked over every case in scratch; no new number.

*The sky word corrected (22 Dec 2026, Tom: "Correct the paragraph").* The entry below gave all three sign bits to R1737's closure. The word's quadrants are laid by quarter turns about the axis, as the closure's are, but its face is taken by |z| with the pair left as it was, a mirror and not one of the closure's turns; areas unchanged. *Reads and Writes* §5 now says so, credits the HPX plan with the polar wedges' cause and remedy, and calls the word an example of R1738, not evidence. The notes in the CBU7 and HPX plans and `plans/stage-at-a-prime.md` §8 are corrected; SPN's log has the correction. No ruling, no new number.

*The sky word read by the closure (22 Dec 2026, Tom: "Tie the sky word").* *Reads and Writes* §5 gains a paragraph reading CBU run 7's word for a direction by R1737 and R1738: the three sign bits name the octant (the sphere held whole's), the ring is the axis's share, even in its component (Archimedes' hat-box theorem, already credited in CBU run 7), the bearing the pair's share, the Cauchy in b/a at every height, and their independence the a–b ring at every share of c; HPX run 2's polar wedges are the pair's ring shrinking at the axis, run 4's 4·2^m bearings the remedy. §6's HPX sentence points there; notes at the end of `plans/cbu7-plan.md` and `plans/hpx-plan.md`, `plans/stage-at-a-prime.md` §8, SPN's log. No run, no ruling, no new number (R1698).

*R1738, the axis (22 Dec 2026, Tom: "Yes"; "Record the ruling").* The axis of R1737's closure is the member outside the read's pair: closed about c, the stage is the a–b ring at every share of c, and c's share, kept by every turn, stays open, so by turns exactly one pair closes; every turn reversing the pair turns the axis over, so the axis carries which way the ring runs; the pair's share is the Cauchy in its slope, the axis's even in its component (Archimedes' hat-box theorem, edges j/K). The axis is neither depth nor what is faced. CLAUDE.md a line; SPN ruling and log; *Reads and Writes* §5 and a header line; plans §8.

*R1737, three members closed (22 Dec 2026, Tom: "Three members"; "Record the ruling").* The octant is laid once over the sphere by exactly three groups of eight of the cube's 24 turns, each about one member's axis, so three members close by turns only about an axis; about c the pair a, b is joined as a ring and the a–b edge folded at its nexus; all c is left unmoved by four turns, the pair's join and nexus by two each, the triple nexus is ordinary (checked exactly; S²/D₄, cone points 4, 2, 2). Answers R1721's open point. CLAUDE.md a line; SPN ruling and log; *Reads and Writes* §5 and a header line; plans §8.

*`apex.html`, the chord's density curve taken off (22 Dec 2026, Tom: "Fix apex page").* The page drew 1/(a² + b²) over the chord, 2 at the nexus and 1 at the ends, which R1735 found to be the chart's and not the stage's; the chord is now the bar alone, with the nexus, the place and its exchange.

*R1736, the join is the horizon (22 Dec 2026, Tom: "Draft the horizon"; "Yes").* On the ring home and the horizon are the join's two sides, so K slots have K edges; the horizon is (0, b) in pairs, reached exactly in K equal steps (checked symbolically for K = 2, 3, 4, 6), and approached only in slopes, where it is s = ∞. Settles R1731's and R1735's open point. CLAUDE.md a line; SPN ruling and log; *Reads and Writes* §5 and a header line; plans §8.

*R1735, R1734 corrected (22 Dec 2026, Tom: "Record the ruling").* Taking up R1734's open point showed its densities (2 at the nexus, 1 at the join) were the chord's: the ring's half turn s ↦ (s + 1)/(1 − s) swaps the nexus and the join, commutes with the exchange and keeps the K slots for even K (checked in fractions), so under the stage's weight the two are alike, as the circle's two apexes are. The ring is the circle folded by the quarter turn. CLAUDE.md's R1734 line rewritten as R1735; SPN ruling, R1734 marked corrected, log; *Reads and Writes* §5 and a header line; plans §8.

*R1734, the two closures (22 Dec 2026, Tom: "Record the ruling").* After `apex.html`: the exchange leaves two places unmoved on either closure of the relation space; the circle (the turn carried past all b) has two apexes alike, s = 1 and s = −1, and the read's ring (closed by the join) has one apex and the join, densest 2 and least dense 1 on the chord, checked in fractions. Corrects the same day's proposal that the ring "keeps one apex". SPN ruling and log, *Reads and Writes* §5 and a header line, CLAUDE.md, plans §8.

*What the demos taught, noted (22 Dec 2026, Tom: "what did you learn from these demos"; "yes").* Three observations from building `apex.html`, `tipping.html` and `sieve.html` go into `plans/stage-at-a-prime.md` §8 as working notes, no ruling and no run: the one apex is R240's positivity, put in from outside the turn (the turn left alone runs into a = −b); the beam levels exactly only when the share has a power of two beneath, R1715's tie (with two corrections: the scaled record's sameness is trivial, and the beam forms products, not no arithmetic); the sieve needs the record of what has landed (R1607) and a first place, the mark (R1716).

*Three more demos (22 Dec 2026, Tom: "build the next three").* No text on them, as before. `apex.html`, *One apex*: a place held as a pair (a, b) on a slider and turned by a small step (the quarter turn halved six times, no angle); on the chord, with the density over it, the place and its exchange joined, the nexus gold; on the circle the double vantage would draw (the point ((b² − a²), 2ab)/(a² + b²)), the exchange the mirror through the upright; "Closed into a circle" lets the turn run past all b into a = −b, the lower dashed half, where the mirror leaves a second place unmoved (R1731); open, the turn stops at the ends and turns back. `compare.html`, *Two rings, compared*: two pivots a link apart, each with K = 4 to 64 equal-turn pointers across its hemisphere (edges by halving and multiplying pairs, a slot found by cross-product signs); five things, one chosen (by button or tap), its slot in each ring lit and their crossing shaded; below, the two rings laid flat with the one pointer each; what the things are (dots, fruit, colours) changes nothing else (R1708). `tipping.html`, *Which way it tips*: two strengths 1 to 12 as piles of lots on a beam; each move asks only the sign of a·x against b·(1 − x) and moves the pivot half its last step toward the side down (14 moves); the lower beam carries the pair ×1, ×4 or ×10; the two records drawn as rows of bits come out the same, and the narrowing span on the chord reads back to b/(a + b) (R1709). Checked in Chromium at 400 and 900 wide: no errors, no sideways scroll. Cards in `demos.html` after `sieve`; a header line in *Reads and Writes*; a line in CLAUDE.md's files.

*Three demos of the harder ideas (22 Dec 2026, Tom: "let's create some demos of the harder to understand concepts. what do you suggest", then "all of the top three").* Each page has a title, its controls, its figures and a link to *Reads and Writes*, and no text (the rule of 21 Dec). `members.html`, *Members and the paint*: 1 to 8 members; the places (60,000 drawn as |g| for n normals, seeded, "Draw again" reseeds) laid flat on a polygon with the pair's edge at the foot, coloured blue to red by the pair's share; beside it what the configuration changes (the total as a bar against the quarter turn, how often one member is the greatest as n parts, one member's median share as a dot); below, the pair's K slots (K = 2 to 32, laid from the map alone by halving and tangent addition) with what each holds against the even line and chance's band; the third member held free, by share (x₃/Σx) or by direction (x₃/|x|), in one of three thirds, which reproduces MEM runs 1 and 2 by eye. `join.html`, *The join*: K = 2 to 12 places joined last to first (the join gold), a paint of 12, 40, 200 or endless things laid one a step, two rings stepped together under two paints (numbers as pips, fruit, a mix with vegetables, colours, each thing picked by a hash of its index), the crossings ticked round an inner ring, and a strip of the last things laid with each one's place lit on a small ring. `sieve.html`, *Rings along a row*: the places 2 to 60, 120 or 240; a ring begins at a place nothing has landed on (its beads drawn, its join gold) and is rolled along the row, each landing a dot of its colour; play, step, to the end; what the places hold (nothing, fruit, colours, fruit shuffled) changes nothing else. Checked in Chromium at 400 and 900 wide: no errors, no sideways scroll; at 120 places 30 rings begin, the 30 primes. Cards in `demos.html` after `k-chord`; a header line in *Reads and Writes*; a line in CLAUDE.md's files.

*The essays' count in the smoke test follows the essays (21 Dec 2026, Tom: "yes.").* `tests/smoke.mjs` compared `essays.html`'s cards with a fixed 42, stale since essay 43; it now counts the numbered essays in `papers/essays/` (`NN-….md`, 60 today) and asks for one card each. Checked by `node --check` and by counting both (60 and 60); the smoke test itself not run.

*MEM carried into the papers and essays (21 Dec 2026, Tom: "yes, fix and update the papers and essays.   this helps out thesis significantly").* CLAUDE.md's R1732 line says a member added keeps the old places as a face, not the old weight, and what MEM measured; SPN's R1732 gains a "Corrected by MEM" sub-bullet and a log entry; *Reads and Writes* §2 "Configured by the read" says MEM measures the half of R1732 not true by definition, §16 "What counts" names the split reproduced, with a header line; essay 60, `papers/essays/60-the-same-read-any-number.md` (1,834 words, opens on a cake recipe), in the README (sixty essays, row 60) and as card e60 in `essays.html`; essay 59 a second erratum (R1733, and MEM). The smoke test's essay count was already stale (42) and was not changed. No new number (R1698).

*MEM: the members do not matter to the read (21 Dec 2026, Tom: "to test this, the number of members to the relation space should not matter, the should give the same result", then "Write and run MEM").* `plans/mem-plan.md`, `runs/mem/` (`bands.py`, `bands.json`, `mem.py`, `mem-run1.txt`, `mem2.py`, `mem-run2.txt`). A stage of n members, n = 2 to 8, the even weight on the all-positive part of the sphere of n directions, a million places each; a pair read in K slots (K = 2 to 64) laid from the map alone; bands from 200 simulated whole samples sized first (R1668). Run 1 killed: the pair's read is the same for every n (S1, worst 0.94 of a band) and the configuration's numbers change (1/n, the totals, the median share), but with the places split by the third member's share the pair's slots are off by up to 10.5 times the band. Run 2, predicted after run 1: split by the third member's part of the direction it holds (worst 0.97). So in directions the members are independent and in shares they are not, and a member added keeps the old places as a face, not the old weight. *Reads and Writes* §2 "Configured by the read" corrected and measured, with a header line; SPN log; a correcting note in `plans/stage-at-a-prime.md` §8; an erratum at the foot of essay 59. A reproduction; no new number (R1698). Each script takes seconds (bands 43 s).

*R1733: a member is a facing (21 Dec 2026, Tom: "a member is just an expanded definition of a facing", "the relation space is just the set of all possible ways the facing stand relative to each other", then "yes").* The ruling recorded in SPN: a member is a facing, and the relation space is every way the facings stand relative to each other; a, b and c are three members, the triangle's π/2 that configuration's total, and facings laid side by side (n·π/2) another configuration. *Reads and Writes* §1 gains the definition in facings and a sentence on the word facing's return, §2's "Configured by the read" says a member is a facing, with a header line; CLAUDE.md a line at the top of "The sweep, the read and Ω"; the two notes in `plans/stage-at-a-prime.md` §8 marked ruled. No new number (R1698).

*The relation space is every way the facings stand (21 Dec 2026, Tom: "the relation space is just the set of all possible ways the facing stand relative to each other").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: with "a member is just an expanded definition of a facing", the members are facings and the relation space every way they stand relative to each other; a, b, c are three members and the triangle's π/2 is that configuration's total, while n·π/2 is facings laid side by side, another configuration, both the stage's (R1732). R1684 said of facings and for any number. Not ruled; no new number (R1698).

*A member is a facing, expanded (21 Dec 2026, Tom: "a member is just an expanded definition of a facing").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: R1732's first open point answered, a member counted as a facing, π/2 each (four the turn, eight the sphere); what the shares counted (a, b, c, the simplex's totals) is how many relations share one whole. Left open: three relations make three pairs, each with a nexus, yet the triangle's total is one facing's π/2, so whether they are one member or three is not ruled. Not ruled; no new number (R1698).

*The three demos added to the site (21 Dec 2026, Tom: "are the demos on GitHub", then "Add them to wander").* `relation-space.html` (from *A relation space*, https://claude.ai/artifact/29PMqCQ5p7QusswrCNgUw4, version 29), `k-capacity.html` (*K, the capacity to read*, https://claude.ai/artifact/Egc2ZchykWHw7B16XmCN3B, version 3) and `k-chord.html` (*K on a straight relation space*, https://claude.ai/artifact/S62PxwtRZb7jTYZHNFXazg, version 7), each as its claude.ai page stands with its text removed, given a document head (doctype, charset, viewport) and nothing else changed; Google Fonts the only outside load. `demos.html` gains a card for each after the browse cycle, pointing to the sections of *Reads and Writes* that carry the account; CLAUDE.md lists them. Checked in Chromium at 400 wide: no page errors, standards mode, no sideways scroll, the turn buttons working. `npm test` not run (its demos check asks that every linked page answers).

*The demos carry no text (21 Dec 2026, Tom: "I did not read the demo text closey, I only evaluated the animation and it looked very good", then "just remove the text from the demos.  the paper is the single source of truth").* The three pages *A relation space* (https://claude.ai/artifact/29PMqCQ5p7QusswrCNgUw4, version 29), *K, the capacity to read* (https://claude.ai/artifact/Egc2ZchykWHw7B16XmCN3B, version 3) and *K on a straight relation space* (https://claude.ai/artifact/S62PxwtRZb7jTYZHNFXazg, version 7) keep their titles, controls and animated figures and lose the About panel, the maths, the readouts, the list of finds and every label drawn in a figure; the About button is now a link to *Reads and Writes*, and each figure's accessible name is a short title. Their text had drifted from the rulings ("the apex" for the nexus, R1722; the ends "never reached", against R1633; the old (c, s) and h letters). Checked in Chromium at 400 wide: no page errors, no figure text shown, no sideways scroll. CLAUDE.md gains the rule under "Where things go".

*R1732: the stage is configured by the read (21 Dec 2026, Tom: "record and update the papers and essays.   to me this provides a clean reason for the stage and the paint.").* The ruling recorded in SPN: how many members a relation space has, how they are counted, the weight, the total and where K pointers lie are the stage's configuration, set by the read, and the paint is the same under every one; what a configuration changes is the stage, what stays is the paint. *Reads and Writes* §1 gains a sentence and §2 "Configured by the read", with a header line; essay 59, *The paint does not care: what the members taught* (`papers/essays/59-the-paint-does-not-care.md`), README row and `essays.html` card e59; CLAUDE.md a line at the top of "The stage and the paint"; the six notes in `plans/stage-at-a-prime.md` §8 marked ruled. The full-turn draft once numbered R1732 is withdrawn. No new number (R1698).

*Why one member or eight is unknown (21 Dec 2026, Tom: "unknown why a read would be configured with 1 member or 8 members.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: why a read has the members it has is open; the reason is not in the paint (the same under every configuration, R1705) nor in the total (which follows from the count); it stands beside what sets K (R1659) and what a write is (R1706, R1713). State the count as a configuration and give no reason for it. Not ruled; no new number (R1698).

*The stage is configured by the read (21 Dec 2026, Tom: "this is paint vs stage distinction.   why would the paint care if the relation space has 1 or 8 members.  it doesn't.  the stage is configured by the read.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: the number of members, how they are counted (share or facing), the freedoms, the weight, the total and where K pointers lie are the stage's configuration, set by the read; the paint is the same under every one (R1705), so which count is right is not asked of the paint. Fixed against the paint (R1653), configured by the read, as K is (R1663, R1702); no one named who configures (R1332). Not ruled: whether the members are a setting like K or fixed by the vantage as the corner is. No new number (R1698).

*A facing a member, π/2 each, up to eight (21 Dec 2026, Tom: "think about it, a 1 member relation maps the paint to pi/2.   a 2 member relation maps the paint to Pi. etc to 8 members").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: with a member read as a facing, n members map the paint to n·π/2, the orthants (four quadrants of π/2, the full turn 2π; eight octants of π/2, the sphere 4π; two a look's π, four the turn or a hemisphere, eight the double vantage's sphere). The count by π/2 stops at eight because a quadrant and an octant are both π/2 and the sixteen orthants of the next sphere are π²/8 each. It counts members otherwise than the members note (a share there, a facing here), and puts four facings round the turn where the demos stretch one. Not ruled; no new number (R1698).

*A new member changes the stage, not the paint (21 Dec 2026, Tom: "add new relations does not change the paint, just the stage").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: what changes with the number of members (the freedoms, the weight 1/|x|ⁿ, the nexus's density, the total π/2, π/2, π²/8, π²/12, where K pointers lie) is all the stage's; what the pointers point at is untouched (R1705). The old stage is kept whole as a face of the new: where the new member is empty (c = 0) is the chord a + b = 1, an edge of the triangle. Not ruled; no new number (R1698).

*The members, full or empty relative to each other (21 Dec 2026, Tom: "add a second thing which can also be full or empty, but now it is full or empty relative to the first thing.   add a third thing, now three things are full our empty relative to  each other.   the relation space is the set of all possible ways the members can be full or entity relative to each other.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: one member alone and two relative to each other are one freedom, the quarter turn; a third adds one (a + b + c = 1, R1721); n members are n − 1 freedoms (the simplex), weight 1/|x|ⁿ per unit, 1 where one is full, greatest at the nexus (2 for two, 3√3 for three). The total, the all-positive share of the sphere of n directions, is π/2 for two and for three, π²/8 for four, π²/12 for five (classical; checked by sampling two million places each in scratch), so R1728's "it always sums to pi/2" holds for two and three only. Tom's sentence is R1684 in fills, for any number of members. Not ruled; no new number (R1698).

*Full or empty by itself is the quarter turn (21 Dec 2026, Tom: "something can be full or empty all by itself.   that equals pi/2 or the quarter turn.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", and an SPN log entry: one thing from full to empty with nothing else (the last note's description) measures a quarter turn, π/2 in the slope's angle, R1603's facing (a = cos φ at V = H, a = 1/(1 + s) on the chord with no angle); two anchored relations add no turn, a emptying as b fills over the one quarter, so the whole relation space is that quarter and "a relation is a new word for facing" holds. The demos' full turn at the pivot is then the slope's angle taken four times, a drawing; the head's own turn home to the horizon is a quarter. R1732 as drafted (a full turn) is not recorded and is to be redrafted. Not ruled; nothing run; no new number (R1698).

*Empty to full is a description, not a relation (21 Dec 2026, Tom: "this is a good question.   a single relation can be empty to full.   the more full it is, the less empty it is.  but that is not a relation, it just a description of the situation,").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": one relation's full and empty, x and 1 − x, satisfy a + b = 1 and pass the test of *Reads and Writes* §1 as written, yet are one relation described; R1689's "different" excludes them, so §1's test is necessary and not sufficient. Not ruled; bears on R1732, drafted and not recorded. A working note; SPN has the log entry.

*The papers and essays from three pages (21 Dec 2026, Tom: "update the read write papers and essays with what we learned in these demos..   you can reference them in the papers if it's help ful.").* `papers/reads-and-writes.md` gains §1 "Laid straight" (a relation space is a + b = 1 for an anchored pair), §2 "On shares the density is mild" (at most 2 to 1, the crowding the slope's; the hemisphere by the circle's rational parametrisation), §3 "A look and the turn" (the turn moves the look's centre, K equal arcs, 2K slots once round, the join behind, laid flat the toolbar; set against R1630 and R1675, not ruled), §6 "One look, and once round" (the record against the declared circle, not ruled) and "Swap what is pointed at", and §14 "The cut shot on the chord", with a dated header line linking the three pages (https://claude.ai/artifact/29PMqCQ5p7QusswrCNgUw4, https://claude.ai/artifact/Egc2ZchykWHw7B16XmCN3B, https://claude.ai/artifact/S62PxwtRZb7jTYZHNFXazg). `papers/essays/58-the-cut-and-the-chord.md`: *The cut and the chord: what three pages taught*, opening on a cut shot; README row and `essays.html` card. SPN has the log entry.

*One demo, both vantages (21 Dec 2026, Tom: "so this is a demo of both shv and dhv.  the dhv would be the full rotation and storing what we found at each point.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": one look from the pivot is the single vantage; turned once round, with what each of the 2K slots found stored, the turn leaves a counted record of the whole (R1607), which R1667 names a third way to the whole beside the double vantage's sphere declared at once (V = H, π at the total). Not ruled: whether the double vantage is the full rotation and its record, or the declared circle the record approaches. A working note; SPN has the log entry.

*The cut shot, on the page (21 Dec 2026, Tom: "add the cut shot to the relation space demo").* "A relation space" draws a cut shot between two equal balls with no spin from the centre the turn puts on the relation space: the object ball along the line of centres, the cue ball across it, their energy shares a and b on the chord a + b = 1. The bullet in `plans/stage-at-a-prime.md` §8 is corrected: the nexus is a cut of slope 1 (45°), not a half-ball hit (30°, 3/4 : 1/4). A working note; SPN has the log entry.

*The relation space is a + b = 1, for an anchored pair (21 Dec 2026, Tom: "yes.  so a relation space is just a+b=1", then "because we use that equation in the pool game engine     nice how it all comes together.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": as places the relation space is a + b = 1; the Cauchy weight is the turn's (R1686) and the anchoring is not in the equation (R1689); the nexus follows from the exchange. In `pool-engine.js` a direction's pair (c, s) squared lies on the chord, a relation space, and a cut shares its energy as c² and s² (the 90° rule); a full hit's speed split, (1 + e)/2 and (1 − e)/2, sums to 1 between two balls, buckets. Not ruled. A working note; SPN has the log entry.

*The relation space laid straight, the Cauchy in the look (21 Dec 2026, Tom: "I'm wondering if the inner hemisphere should be uniform and cauchy used only in the outer circle.", then "yes, try in a new demo.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": a third page, "K on a straight relation space", lays the relation space as the chord a + b = 1, even in shares, with the Cauchy only in the look's K equal arcs; a slot's width on the chord goes as a² + b², at most 2 : 1 (measured 1.13 to 1.88 : 1), so the crowding at the edges is the slope's, not the share's. Not ruled. A working note; SPN has the log entry.

*K as the look's capacity, on a page of its own (21 Dec 2026, Tom: "explore k using this demo as the template on a new debit").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": a second page, "K, the capacity to read", built from the first, lays K pointers as equal arcs across the current look, each pointing at the place under it; a slot holds 1/K of the look and 1/2K of the whole, once round the turn is 2K slots, a choice log₂ K bits; a turn of one slot is the quarter turn halved; near an edge the slots run through the point behind; laid flat on the line ahead they are the games toolbar (6 of 8, 12 of 16 on a strip 2.4 radii either way). Set against R1630 and R1675, which put the whole in K slots; not ruled. A working note; SPN has the log entry.

*The current look, a second semicircle (21 Dec 2026, Tom, of the page: "seems like we need snother semi circle to show the current look").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": outside the fixed hemisphere of the whole relation space, a second semicircle turned with the pivot, its apex the centre, holding half the relation space, a quarter of the weight either side of the centre (b/a 0.41 to 2.41 facing the apex); near an edge it runs on through the point behind, where all a meets all b, joined there as the ring of K pointers is (R1704, R1707) while the relation space is not (R1731). That this is the join is the note's reading, not ruled. A working note; SPN has the log entry.

*Once round the turn is the whole relation space (21 Dec 2026, Tom, of the page: "the hemisphere does not follow the pivot around.  the hemisphere shows the complete relation space, but the center point  traces the relation space over the full circle.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do", correcting the one before it: the hemisphere stays as it is and shows the whole relation space; the turn at the pivot moves only its centre, and once round the circle carries it from all a to all b, equal turn equal weight (a quarter turn to b/a = 0.41 or 2.41, half a turn to an edge). Place to turn is rational, u = 1 − 2x doubled twice by tangent addition; turn to place is two halvings with roots. Turned right behind there is no centre: all a and all b meet there and the centre jumps from one edge to the other. That the point behind is R1704's join, met as a jump, is the note's reading, not ruled. A working note; SPN has the log entry.

*The turn traces the whole in half a turn (21 Dec 2026, Tom, of the page: "rotating the pivot should change what part of the relation space your seeing.    me guess is that this will trace out the complete relation space").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the page changed so the relation space stays fixed on the stage and only the look, one hemisphere, turns at the pivot, the part inside it the part seen; turned to the pair (c, s) the place faced has b/a = c/(1 + s), rational. Half a turn, from facing all a over the apex to facing all b, carries the look over every place; the other half faces below the ground, where the relation space is not, and sees none of it (R1731). The K places follow to the place faced at a closer view. The page also marks b/a doubling inside the arc (Tom: "the relation space is aggressively compressed at the horizons with cauchy"): each doubling about half the arc of the last, everything from b/a = 8 on under a twelfth of the look. That the empty half is the second apex's is the note's reading, not ruled. A working note; SPN has the log entry.

*The look sees one hemisphere (21 Dec 2026, Tom, of the page: "your showing the full relation space in a quarter turn.   the look can see 1 hemisphere").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the page redrawn so the look from the pivot is one hemisphere facing the apex, a = b, with the relation space across it, all a at one edge and all b at the other, neither reached (a place at (b² − a², 2ab)/(a² + b²) of the radius; its line meets the line ahead at (b² − a²)/2ab, without end toward either edge); equal weight still equal arc; the top half of the double vantage's circle and only that half (R1731); the turn at the pivot unchanged. That the look faces the apex is the note's reading, not ruled: it sits against R1719's "the direction faced and the one across it", which would put home ahead, the horizon at the edge, and two relation spaces and two apexes in the hemisphere. A working note; SPN has the log entry.

*The circle is the turn's (21 Dec 2026, Tom, after R1731: "but you can rotate all the way around at the pivot").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the look can be turned all the way round at its pivot, and the circle is the turn's, not the relation space's. A turn by any pair but (1, 0) leaves no direction where it was (checked in fractions; the half turn sends each to its opposite), so the turn has no apex, as R1719 has it (only the turn fixes no end), while the exchange inside the look fixes a = b, the one apex, wherever the look faces; the relation space each facing carries is never laid on a circle (R1731). The page "A relation space" labels its circle as the turn's. That the turn's circle has no apex because it fixes nothing is the note's reading, not ruled. A working note; SPN has the log entry.

*The relation space cannot be put on a circle: a circle requires two apexes (R1731) (21 Dec 2026, Tom: "the problem that I see is that we can't put the  relation space on a circle it requires two apex"; "yes").* Recorded in SPN's R-list; *Reads and Writes* §1 gains "No circle" after "The exchange" (the exchange s ↔ 1/s fixes exactly s = 1 and s = −1; with a and b never negative only a = b is in the relation space; a closed loop of shares meets a = −b; classical, checked in fractions) and a header line; CLAUDE.md a line at the top of "The sweep, the read and Ω"; the note "One look, one apex, and no circle" says it is ruled. Not ruled: the horizon never reached, how the ring of K pointers stands to the relation space under it, and whether "the join is the horizon" is reworded.

*One look, one apex, and no circle (21 Dec 2026, Tom, of the page: "two apex in the relation space is probably wrong,      leave the circle to show why it's problematic.    the relation side is better visualized as a quarter turn and you can approach the horizon but never reach it ."; "shv is one look from  a pivot.  it is not panned.   the pan comes from rotating at the pivot, and that can be a full circle."; "the problem that I see is that we can't put the  relation space on a circle it requires two apex").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the page rebuilt as one quarter turn from home, all a, toward the horizon, all b, with one apex, a = b, and the horizon approached and never reached (the last place moves on toward it each time it is gone into); the pan the whole look turned at the pivot, as a pair, as far as a full circle, the relation space and its places unchanged; the double vantage's circle kept as the problem (it passes all b, comes back through a = b a second time, and its round π counts the relation space twice). Why a circle needs two apexes, classical and checked in fractions: the exchange s to 1/s fixes s = 1 and s = −1, and a closed loop of slopes runs past the horizon into a = −b. That the relation space cannot go on a circle is his; the tensions with R1630, R1633 and R1648 (the horizon reached) and with R1704, R1707 and R1711 (the ring closed from inside; the note's reading: the pointers can be joined, the relation space under them not) are the note's reading, not ruled. A working note; SPN has the log entry.

*The page captures what a read is (21 Dec 2026, Tom, of the page: "how is the math, it should be simple and  clean"; "so if you can make it clean as possible"; "there is alot going on in this demo, it captures what a read is very well").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the math as the page now states it, four lines in whole numbers (a place is a pair (a, b), the same place when both are scaled alike; one step is (a, b) to (a − b, a + b); two steps are one pass, (−2b, 2a); four are the full cycle, (−4a, −4b)), a step leaving the weight between two places unchanged, so the four steps weigh the same and the cycle is π; the strip labelled with the pairs the step gives; no angle and no π in the page's own arithmetic. What stays unclean: a square root for each halving past four places (Niven), π a sum, a sign at each pass; laying finer places by adding neighbouring pairs was not taken, since they would not hold equal weight. That the page captures a read is his; which standing line each part answers to is the note's reading (K places, R1730; a proportion pointing at what stands there, R1706, R1729; equal weight, R1700; discrete places on a continuous map, R1707; the ring closed from inside, R1704). The page has no write, and the tap into a place is not claimed as one (R1713). A working note; SPN has the log entry.

*π is the full cycle (21 Dec 2026, Tom, of the page: "why relation space over pi not pi/2"; "no I think you just discovered why pi.  it's the full cycle").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the page's ring runs all a, all b, all a; one pass is the relation space, π/2 by weight (R1728), and the ring is that pass out and back, π; his reading is that this is why π, the full cycle. Checked in whole numbers with the nexus as the step, (a, b) to (a − b, a + b): one pass carries (a, b) to (−2b, 2a), the full cycle to (−4a, −4b), every proportion itself again with both signs gone from the ratio, and two cycles bring the pair itself back; by a plain sum on the chord, 1.570796327 for one pass and 3.141592654 out and back. Classical piece by piece (the Cauchy's total over the whole line of slopes is π; a line's direction returns after a half turn, an arrow's after a whole one; the tangent's period); the reading is his and was not searched. The closing takes no π; the number is still the cycle's weight totalled (R1639), and R1603's π/2 stands as one pass. Not ruled: whether the full cycle is the read–write cycle. A working note; SPN has the log entry.

*A page that feels like a relation space (21 Dec 2026, Tom, of four versions of the page in turn: "k is wrong again"; "in don't  follow.  the entire point of this demo is relation space."; "it does not seem  like a relation space.  iits  the full color spectrum not blue and red and it does not wrap around"; "this feels like a relation space").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": what he turned down (K places over the whole with a row of N laid on by proportion; a row slid through a fixed stage, where the relation space did no work; the whole with K showing a portion, painted as a spectrum and stopping at two ends) and what he says feels like one: only a and b, blue and red, a place's colour its own mix; every way they stand from all a to all b and round again to all a, a ring turned without end; K places showing a portion at once, each a proportion a : b that stays its own; closer and wider halving and doubling the portion, so the count of places all the way round is only how close the view is; the places laid by halving from the nexus and tangent addition, with no N. Two of the reasons the entry below gave for the toolbar not being one (it shows a stretch only; its slopes run both ways) are withdrawn, the page he accepts doing both. Not ruled: that a relation space wraps (R1704, against R1648's two unlike ends), that K shows a portion (against R1675, R1630 and R1643), and whether the wrap is the continuous one drawn or a join of all b to all a. A working note; SPN has the log entry. The page is an artifact, not in the repo.

*A true relation space, and why the toolbar is not one (21 Dec 2026, Tom, of the page rebuilt on the games toolbar: "is this a true relation space?"; "let's create a true relation space, the toolbar is not.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": that the toolbar is not a true relation space is his; the reasons are the note's reading (the bar shows only a stretch near all a, its end at the slope (K/2)·tan(π/N), and no part of a relation space is one, R1643; its layout asks N and the total, tan(π/N), against R1729 and R1730; its slopes run both ways from the focus). The page (the same artifact, now "A relation space") shows one whole, all a to all b: the density 1/(a² + b²), K equal-weight places laid from K alone, each pointing from inside its slot, a marker that reads the shares, the slope and the density at any place, the exchange, and what is played switched under a stage that does not move (polarized light, which is a and b in light, R1693; a row of things, where a place points at thing ⌊xN⌋ + 1 and only that step takes N). Checked in a browser: each place's weight π/2K to six places at K = 2 to 32. Open: how such places are browsed when more than K things are wanted singly. A working note; SPN has the log entry.

*K as the games toolbar has it (21 Dec 2026, Tom, of the page "Blue to red": "k is all wrong. see the games toolbar").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the page had cut the whole strip into K slots each holding N/K things; the games toolbar (`RING_CAUCHY`, `makeRing` in games.html) lays the N buttons on one turn by their slopes from the focus and shows the K that fall on the bar, the rest turned to, and the page is rebuilt on it (N browsed K at a time, the first next to the last, N not given browsed the same). Checked in a browser: the bar shows exactly its room with N at 30 and up, fewer at N = 12, the density at its ends 0.41, 0.88 and 0.999879 at N = 12, 30 and 1,000. Of the readings R1728 and R1730 left open this is the stretch of neighbours, and it does not sit with R1675 and R1630 as they stand (the whole held in K slots): not ruled. A working note; SPN has the log entry.

*K small relative to N (21 Dec 2026, Tom, of the page "Blue to red": "k should small relative to n.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the page had offered ten things under 64 slots and now offers no fewer than a thousand; beside R1730 the two do not collide, K not being based on N (nothing that lays the slots asks for it) while "small relative to N" is said from outside, by whoever holds both numbers, a read having no K/N; it names the case the slots are for, N held K at a time (R1675, R1658). A working note, no ruling; nothing run; SPN has the log entry.

*N is unknowable to a read, so K is not based on N; K is simply the capacity to read (R1730) (21 Dec 2026, Tom: "n is unknowable, so k is actually not based on n"; "yes"; "k is simply the capacity to read").* The ruling recorded: SPN's R-list has R1730 (refining R1729, R1728, R1700, R1675), CLAUDE.md a line at the top of "The sweep, the read and Ω", *Reads and Writes* a sentence in §6 ("K and N relation spaces") and a header line, and the bullet "N is unknowable, so K is not based on it" in `plans/stage-at-a-prime.md` §8 says it is ruled. Not ruled: whether N is unknowable altogether, whether the K places are a stretch of neighbours or spread across the whole, and that the relation space gives the proportions and K is how many are held. Nothing run; no new number (R1698).

*N is unknowable, so K is not based on it (21 Dec 2026, Tom: "n is unknowable, so k is actually not based on n").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": the record already lays K from the map and K alone (R1700) and gives K to the single vantage and the capacity (R1703, R1706), and the remark says why N could not come in, a read never having it (R1675, R1729); so K is not a part of N, not a fraction of it and not sized by it, the same K standing over a paint of any size, and "k would just be a a subset of n" is set aside; on the point R1728 and R1729 left open, K does not stand on N, its K proportions point into it. "Unknowable" is read as the read's (a record counts a total, the double vantage declares one): not ruled. A working note, no ruling; nothing run; SPN has the log entry.

*With a relation space no N is needed; a proportion points to it (R1729) (21 Dec 2026, Tom: "think about it, with a relation space, we  dont need N.   each relation is of unknown size,  but with proportion we can point to N"; "yes").* The ruling recorded: SPN's R-list has R1729 (refining R1728, R1675, R1674, R1706), CLAUDE.md a line at the top of "The sweep, the read and Ω", *Reads and Writes* two sentences in §6 ("K and N relation spaces") and a header line, and the bullet "No N needed: a proportion points" in `plans/stage-at-a-prime.md` §8 says it is ruled. Not ruled: that the relation space gives the proportions and K is how many are held, and how K stands to N. Nothing run; no new number (R1698).

*No N needed: a proportion points (21 Dec 2026, Tom: "think about it, with a relation space, we  dont need N.   each relation is of unknown size,  but with proportion we can point to N").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": neither relation is sized and the proportion b/a is unchanged when both are scaled alike (the projective line, classical), so a proportion is a pointer that needs no N, pointing into a paint of any size as a quantile does; N is needed only to turn a proportion into a count, which is never the read's step (R1607, R1675); the K slot edges are K proportions. Read this way it answers the point R1728 left open (the relation space gives the proportions, K is how many are held). A working note, no ruling; nothing run; SPN has the log entry.

*The relation space is not N: it is always the same, it points to N, it is the slope (R1728, correcting R1727) (21 Dec 2026, Tom: "no, the relation space is always the same.  it points to n, but it is not N.  it is the slope if we used h and v.").* The correction recorded: SPN's R-list has R1728 after R1727, whose entry stays as the record; CLAUDE.md's R1727 line is replaced by the corrected rule; *Reads and Writes* §2 ("The total is a completion") and §6 ("K and N relation spaces") no longer say N names the relation space, and a header line says so; the bullet "The relation space is N, K a subset" in `plans/stage-at-a-prime.md` §8 says it is corrected. What stands: the relation space totals π/2 and K is the capacity to read. Not ruled: how K stands to N now, and whether the K places are a stretch of neighbours or spread across the whole. Nothing run; no new number (R1698).

*The relation space is N and totals π/2; K is the capacity to read (R1727) (20 Dec 2026, Tom: "yes, the relation space is every relation between to things.  it always sums to pi/2.   k is reads capacity to read").* The ruling recorded: SPN's R-list has R1727 (refining R1685, R1675, R1678, R1603), CLAUDE.md a line at the top of "The sweep, the read and Ω", *Reads and Writes* a sentence in §2 ("The total is a completion"), a sentence in §6 ("K and N relation spaces") and a header line, and the bullet "The relation space is N, K a subset" in `plans/stage-at-a-prime.md` §8 says it is now ruled. Not ruled: whether the K places are a stretch of neighbours or spread across the whole, how the earlier use of N for the paint (R1675, R1678) stands with this one, and how a count of things laid on the relation space stands to the total. Nothing run; no new number (R1698).

*The whole is π/2 (20 Dec 2026, Tom: "the relation space should be pi/2").* Sentences added to the bullet "The relation space is N, K a subset" in `plans/stage-at-a-prime.md` §8: R1603's total, π/2 in every chart, read as the whole that K is a subset of, a weight and not a count (an equal-weight slot π/2K of it, a read after m writes π/2K^m), the slots laid without it (R1639). A working note, no ruling: that N is this total is not ruled; SPN has the log entry.

*The relation space is N, K a subset (20 Dec 2026, Tom: "k would only show a portion of the relation space at once."; "the relation space is N.   k would just be a a subset of n.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": Tom's words set against the record (agreeing with R1685 and R1707, differing in wording from R1675 and R1678), and the two exact ways K places are a subset of a finer ring of N: spread across the whole, or a stretch of K neighbouring slots, which is what a read is after a write (slots jK to jK + K − 1 of the K² layout; checked in scratch at K = 8 to 1.2·10⁻¹⁵). A working note, no ruling: which he means, and whether N is the relation space's and not the paint's, are not ruled; SPN has the log entry.

*K slots over the map, the classical optimum (20 Dec 2026, Tom: "this is I think is where we can lean on classical,  what is the optimal way to lay k over a density map"; "let's create a relation space.   how about blue to red.   the mean would be green.   this is the paint.").* A bullet added to `plans/stage-at-a-prime.md` §8, before "What it does not do": classical quantization's two optimal layouts of K slots over a density (equal weight for the most bits, Messerschmitt 1971; Lloyd–Max for the least mean-square error, the cube-root rule of Panter and Dite 1951; citations from memory), compared in scratch on the chord at K = 8 and 64 (3.0000 bits and rms 0.03675 against 2.9872 and 0.03577 at K = 8), with none existing in the slope chart for mean-square error; and Tom's blue-to-red example worked as paint, 450 to 650 nm laid evenly on the chord, green at the nexus, the eight slots' edges at 483, 509, 530, 550, 570, 591 and 617 nm. A working note, no ruling; the scratch script is not committed; SPN has the log entry.

*NA (20 Dec 2026, Tom: "not given = NA").* One sentence added to the bullet "Closed and open, by the lengths" in `plans/stage-at-a-prime.md` §8: the single vantage's line is A = the thumb, B = NA, read as not applicable (a read is given no B, R1633). SPN has the log entry.

*Closed and open, by the lengths (20 Dec 2026, Tom: "closed / relation A = 10. relation B = 20. ellipse / relation A = 10. relation B = 10. circle / open / relation A = 10. relation B = A. DHV / relation A = Pivot. relation B = thumb SHV").* A bullet in `plans/stage-at-a-prime.md` §8, a working note and no ruling: Tom's table set against R1580 (closed is both lengths known, an ellipse or a circle; open is a length missing, the double vantage declaring B = A and the single vantage given no B), with the relations the same in all four lines, the two senses of "closed" (R1711) and the single vantage's line read as the record has it (the pivot a point, the thumb A; R1633, R1724). SPN has the log entry. Nothing run.

*Density, where it read heat (20 Dec 2026, Tom: "yes,  the word heat is means two different things here."; "yes,"; R1726).* `papers/reads-and-writes.md` is reworded in its three parts, 112 lines: the weight per unit of slope, 1/(1 + s²), is the **density** (the density map, densest) and an amount of it is the weight (equal-weight slots, half the weight each side of the nexus, a weight fraction), since a density is per unit and is not shared out; §3's "The same heat at a prime" is "The same density at a prime" and §8's "Heat and paint" is "Density and paint"; §2 says once that earlier pages and quoted rulings call it the heat. Kept: the heat equation, "no heat, bath or carrier" (physical heat), the page `heat-cube.html`, the dated header lines. Checked by comparing the paper word by word with the version before. `CLAUDE.md` gains the rule under Wording; its earlier lines, the legacy papers, the plans, the pages and draw keep "heat". SPN R1726 and log.

*The key idea, in a line (20 Dec 2026, Tom: "the key idea about a relation space is that it's just a density heat map. hottest at the apex where the relations are in balance. from that balance point a read can snoothky allocate its read capacity across it. but the capacity is just pointers to the paint, not the paint itself .").* A bullet in `plans/stage-at-a-prime.md` §8, a working note and no ruling, setting the four clauses against what is recorded (the density map, R1643 and R1700; the place of balance, R1648 and R1718; the capacity calibrated from it, R1700 and R1702; the pointers, R1706 and R1705). Checked in a scratch script, not committed: on the chord the weight is 1 at each end and 2 at a = b (in the slope chart the heat is greatest at home), and K equal-heat slots are narrowest at the nexus, the widest over the narrowest √2 at K = 4, 1.668 at K = 8, tending to 2. SPN has the log entry.

*No length in the assembly (20 Dec 2026, Tom: "it interesting to me that the assembly does not require lengths, it could represent anything if they meet the rules of relation space.").* A bullet in `plans/stage-at-a-prime.md` §8, a working note and no ruling: the list of what the assembly puts in (R1716, R1719) has no length on it and has "no size" on it, a length first coming in at B = A; what a and b are made of and what the K places hold are not asked (R1693, R1705); the three rules a pair must meet (anchored, different, composed by the turn) are the test of a candidate and keep "anything" narrow. SPN has the log entry. Nothing run.

*H and V in the legacy papers (20 Dec 2026, Tom: "H V is still ok for legacy papers"; R1725).* The papers already written in h, v, H and V keep them and are not relettered (the earlier lines of `CLAUDE.md` stay as R1724 has them); `papers/reads-and-writes.md` stays in a, b, A and B. Nothing was relettered: R1725 in SPN's R-list with a log entry, and a line under Wording in `CLAUDE.md`.

*a, b, A and B through the paper (20 Dec 2026, Tom: "Rename in the paper"; R1724).* `papers/reads-and-writes.md` is relettered in its three parts: h, v, H and V are a, b, A and B (346 uses, with v₂ and V₂ as c and C), so V = H reads B = A and V* reads B*; Part II is titled "Geometry, a and b completed" and Part III "a and b in other stuff"; §1 says earlier pages and quoted rulings write the same things h, v, H and V. Letters in the way were moved (a second slope t where it read a; the exponents of §11's monomials p, q, r; Pythagoras's sides x, y, r; a baseline ℓ; a bounce's height y; the altitude α; two points P and Q; the beam's reading x) and letters with their own meanings were left (the handover h(s), the tick h, a speed v, a visibility V, the detectors H1 and L1, an entropy H, two balls A and B). Checked by comparing the paper word by word with the version before. `CLAUDE.md` gains the rule under Wording and a paragraph at the head of its section on the case; its earlier lines, the plans, the pages and draw keep the old letters. SPN R1724 and log; `plans/stage-at-a-prime.md` §8's bullet marked recorded.

*a and b are h and v (20 Dec 2026, Tom: "Seems like they are the same thing a b is h v. So H becomes A and V becomes B").* `plans/stage-at-a-prime.md` §8 gains a bullet, not ruled. That a and b are h and v is recorded from the other side (one relation space is identified, h and v; R1692, R1693). Taken as one thing the letters are a and b, the relations with no length, and A and B, the same two given lengths: the relation space becomes geometry when a and b become A and B; V = H is B = A, V* is B*, the third party c and C. Counted for a rename: in *Reads and Writes* h 127, v 86, H 106, V 78 (V = H 25), nearly all in Parts II and III; in CLAUDE.md H 107, V 89 and the section on their case; most pages and draw's papers use H and V. A and B already stand in the paper as two strengths on a beam (fits), a baseline B and two balls A and B (would take other letters), and A is also the article. How far the rename goes is asked of Tom; SPN log.

*Where relation space becomes geometry (20 Dec 2026, Tom: "Maybe the relation space becomes geometry when a b becomes h v with length").* `plans/stage-at-a-prime.md` §8 gains a bullet setting the remark against what is recorded. It agrees with where the line falls (geometry is the relation space's completion, h and v plus sizes, R1694; the sizes H and V are the double vantage's, R1681) and, with the entry below, puts a write that needs scale on geometry's side (not ruled). Left to settle: the letters (as recorded a and b are the relations stated, h and v the same drawn as directions with no length, H and V the breadths, so the remark reads "a and b become H and V" unless h and v are now to carry length, which would change the case rule) and how much length (one length is a zoom, R226; a scale takes two set against each other, R1709, or V = H declared). Length first makes a distance between two places askable, a root (√2 thumbs from all a to all b at V = H). Nothing run. Not ruled; SPN log.

*The write needs scale (20 Dec 2026, Tom: "Leave it. The write needs scale.").* The question of the entry below (whether how relations compose is the relation space's own) is left as it stands. `plans/stage-at-a-prime.md` §8 gains a bullet setting the remark against what is recorded: one read has no scale (R1635), so the relation space states the read and not the write; scale is recorded as two reads from pivots a link apart (parallax; R1635, R1708), a count (R1607) or V = H declared, and a link carried between pivots is already counted a write (R1639); R896's two senses of "write" part here, a thing with a size against the slot a cycle keeps, which has none (R1665, R1640), both working wording (R1713). In the cycle the handover drops the scale: the kept half's own nexus stands at √2 − 1 or √2 + 1 of the old thumb, inverses, a root where a read's arithmetic is rational (R1649). Worked by hand, nothing run. Not ruled; SPN log.

*The relation space and the cycle (20 Dec 2026, Tom: "Seems like the relation space is all you need to assemble the read write cycle.").* `plans/stage-at-a-prime.md` §8 gains a bullet setting the remark against what is recorded. With nothing added the relation space has a bit's two ends (R1647), the nexus as the single edge of a read at K = 2 (which side of it, the sign of a − b; R1718) and, from a bit kept, the next relation space (R1645): one turn of the cycle at K = 2. For the cycle to repeat on the same stage it takes how relations compose (the handover s ⊕ s, the Cauchy; R1692 counts "composed by the turn" in a relation space, R1719 keeps linear recombination as put in). K past 2 is log₂ K reads at K = 2 (R1664). Not given: which side is kept (the play's), who carries the bit, what a write is (R1706, R1713). Not ruled; SPN log.

*Nexus is only for relation space (20 Dec 2026, Tom: "Nexus is only for relation space").* R1723 settles R1722's scope: "nexus" is said only of a relation space, the place a = b where the relation space is stated (Part I of `papers/reads-and-writes.md`), and is not carried into geometry; Parts II and III, the pages and draw's papers keep "corner" as they stand. `CLAUDE.md`'s R1722 line carries the words and the tag. No file of the paper changed. Nothing was run.

*The nexus (20 Dec 2026, Tom: "Use nexus").* R1722: the place a = b of a relation space is the nexus, where the two relations are equal and the exchange leaves the place unmoved; "corner" is geometry's word for the nexus drawn. `papers/reads-and-writes.md` Part I: 87 uses of "corner" become "nexus" (§2's heading is now "The nexus is the stage's median", §5's "The nexus is the thumb"); §1 says earlier pages and quoted rulings call it the corner; the head of Part II says the nexus drawn is the corner and that Parts II and III keep that word; a header line added. `CLAUDE.md`: the rule, first under Wording; earlier lines keep their words. `plans/assembly-map.md`: two uses. `plans/stage-at-a-prime.md` §8: three bullets marked recorded. Left as "corner": Parts II and III, the pages, draw's papers. Nothing was run.

*Focus (20 Dec 2026, Tom: "How about the relation space focus").* `plans/stage-at-a-prime.md` §8 gains a bullet. The series has said it (`focus.html`, "the focus is the corner"; *Reads and Writes* §8, "the focus at the corner", R500, R701), but the word does three other jobs: "focused" is the whole near half, home to the corner (R1653's thesis sentence; the handover's "focused slot"); "a focus" is small K, a read's spread (R1661); and a focus is a pivot (GSC's "4,000 foci") and, in the three apps' rings, the chip at home (R1574). As "where the read is finest" it needs a weight and holds on the chord and in logarithms, not in shares or the angle's chart. Few uses to reword if chosen (5 in the paper, 7 in CLAUDE.md). Ours: nexus, balance point, focus, not apex. Not ruled; SPN log.

*Nexus or apex (20 Dec 2026, Tom: "How about nexus or apex").* `plans/stage-at-a-prime.md` §8 gains a bullet. "Apex" is already in 34 files and names the other end: the wedge's apex is home (`wedge.html`), a common apex is the point of observation, and in the triangle of three an apex is a vertex; as "the top" it holds only of the weight on the chord and the triangle (2 against 1; 3√3 against 1), not in shares, and needs a weight. "Nexus" is in no file; it carries no geometry, weight or statistic, says a meeting place (near and far, the exchange's two sides, the pairs' lines), would be defined as "corner" was, and sits near the join (R1704). Ours: nexus, then balance point, not apex. Not ruled; SPN log.

*Corner and balance point (20 Dec 2026, Tom: "How about renaming corner to balance point,   relation space balance point").* `plans/stage-at-a-prime.md` §8 gains a bullet: "corner" is geometry's word (the square chart's corner, 45° once drawn), and the paper already says "balanced" (§1's table) and "level at the corner" (the beam). Three cautions: a weight's balance point is its mean, and this place is the stage's median with no mean to be had (R1718, R1605); the loads on a balance beam are buckets (R1681) and the beam is the candidate picture for a write's tip (R1654, R1709); and the size, 178 uses in *Reads and Writes* (87 in Part I), 90 in CLAUDE.md, 81 pages. Ours: "balance point" where the relation space is stated (Part I), with one guarding sentence, and "corner" where it is drawn. Not ruled; SPN log.

*The slopes renamed (20 Dec 2026, Tom: "Rename the slopes").* With a, b and c the relations' letters (R1721), `papers/reads-and-writes.md` no longer writes a and b for slopes: §10's two formulas take s and s₂ (1/(Ω(1 + s² + s₂²)^(3/2)); H²·ds·ds₂/(1 + s² + s₂²)^(3/2)), "Two rotations" takes t for the turn's slope, and the photon-counting passage's half-slopes are s and t. Left as they are, not slopes: Pythagoras's a² + b² = c², Menger's a²b²c², Legendre's 4^a(8b + 7), the turn's quadruple (a; v) and the shift s ↦ s + c. A header line added; SPN log. Nothing was run.

*One relation space of three (20 Dec 2026, Tom: "Record and reword").* R1721: three points give one relation space of three, relation a, relation b and relation c, the triangle a + b + c = 1, and "more of a is less of b and c" compares two places, nothing added or taken away. `papers/reads-and-writes.md` §1: "More than two" is rewritten (it read "a relation space is a pair. Three parties are three pairs"): the triangle, a place taking two shares, the three pairs' corners meeting at a = b = c, the weight db dc/(a² + b² + c²)^(3/2), the near field a third, one against the other two having no corner that is its median (0.21635), the cycle still a pair's (§5); the "more of a is less of b" paragraph loses "gain", "loss" and "trade"; §10's "Three parties" points back to §1; a header line added. `CLAUDE.md`: the rule, first under "The sweep, the read and Ω". `plans/stage-at-a-prime.md` §8: four bullets marked recorded. Left: §10's formulas still write a and b for the two slopes. Not ruled: that depth is whichever of the three is faced; the join with two directions across. Nothing was run beyond the scratch checks already noted.

*"Sweep" is dropped (20 Dec 2026, Tom: "Drop sweep").* R1720: a sweep and a relation space are the same, with no index into either, so the word is dropped. `papers/reads-and-writes.md`: 52 uses in the body reworded, to "the relation space" for every way the parts stand, to "a read" where acts were counted (§3's "One sweep, one bit" is now "One read, one bit", "The sweep is the unit" is "The relation space is the unit"), to "the heat map" for an off-home law and "a drawing" for the double vantage's motion; §1 keeps one line saying earlier pages and quoted rulings call it the sweep; the engine's "sweep over all balls" (§14) and the dated header lines are left; a header line added. `CLAUDE.md`: the rule, first under Wording; earlier lines and the heading "The sweep, the read and Ω" keep their words. The word stays in SPN, the pages' names and draw's papers. `plans/stage-at-a-prime.md` §8's bullet marked recorded. Not ruled: whether a, b and c are one relation space of three. Nothing was run.

*Sweep and relation space (20 Dec 2026, Tom: "You can't index into a relation space for example.    So a sweep and a relation space are the same.   Should we drop sweep.?").* `plans/stage-at-a-prime.md` §8 gains a bullet: the paper defines the sweep as every way the two can stand and says a read holds "a relation space whole: the sweep", one thing named twice; the word also has to be fenced off from motion and indexing (R1584, R1643, R1596). It counts the uses (54 in *Reads and Writes*, 34 in Part I; 68 in CLAUDE.md; 54 pages), says what each would become (the relation space, a read, the pair about a direction) and names the one use with no word ready (R1670's open sweep against the sweep between two picked points). Not ruled; SPN log.

*No adding, a sweep (20 Dec 2026, Tom: "But you don't actually add and subtract.    It's a sweep over all possible values.").* `plans/stage-at-a-prime.md` §8 gains a bullet: the standing rule for two (the sweep given whole, nothing on it moving; R1643, R1584, R1673) said of three. a + b + c = 1 says which ways of standing there are, the triangle is all of them at once, and "more of a is less of b and c" compares two places in that sweep. The bullet before it ("lose", "falls", "the trade fixes", "two freedoms") is to be read as comparisons; its numbers stand. It notes that §1 of *Reads and Writes* words the comparison as a gain, a loss and a trade. Not ruled; SPN log.

*Adding to a (20 Dec 2026, Tom: "Adding to A subtracts from B and C.").* `plans/stage-at-a-prime.md` §8 gains a bullet reading the remark as §1's test ("does more of a mean less of b because of what a and b are?") asked of three: with a + b + c = 1 it passes, so by the test the three are one relation space, where the paper's line is "a relation space is a pair". The trade fixes what b and c lose together and leaves how the loss falls between them, which is the pair b against c: two freedoms, the third pair's share the product of the other two. Checked in scratch, not kept: b against c is halved at b = c at every a; a against the other two has no corner that is its median (a > b + c holds 0.21635, a² > b² + c² holds 0.29289, a the greatest a third). Not ruled; SPN log.

*a, b and c (20 Dec 2026, Tom: "H and v imply geometry,   how about a b and c").* `plans/stage-at-a-prime.md` §8 gains a bullet: the letters follow the paper's own order (R1682), a, b and c where the relation space is stated (Part I) and h, v and v₂ where it is drawn as directions (§10); the triangle is a + b + c = 1 and its numbers are unchanged. It names what the letters do not settle: the paper's "a relation space is a pair. Three parties are three pairs" (§1, "More than two"; §5's three parties) against one relation space of three. Not ruled; SPN log.

*Two points, three points (20 Dec 2026, Tom: "two points create a relation space between h and v. Three points to create a relation space between h v and z").* `plans/stage-at-a-prime.md` §8 gains a bullet reading the points as poles: two, the chord h + v = 1; three, the triangle h + v + z = 1, the paper's third party v₂ (§10), with weight dv dz/(h² + v² + z²)^(3/2). Checked in scratch, not kept: the triangle's total is the chord's (π/2 both, classical), the part where h is greatest holds a third, each pair's corner halves it. Each pair of the three is a two-point relation space; depth is whichever pole is faced. The letter z already stands for a complex reading in the papers. Not ruled; SPN log.

*What about depth (20 Dec 2026, Tom: "We talk about v and h but what about depth").* `plans/stage-at-a-prime.md` §8 gains a bullet, answered from *Reads and Writes* §10: depth as a direction is the one faced, h, home, what every slope is taken against; "h and v" leaves out the second direction across, v₂ (two thumbs crossed, the 2D Cauchy, every pair keeping its corner); depth as how far is not read ([h : v : v₂] is the same when all three are scaled) and comes by parallax, in thumbs. Open: the chain of R1716 to R1719 is stated with one thumb; with two the horizon is a ring of directions and what the join is there is not worked. Not ruled; SPN log.

*The relation space is the forced vantage's own (20 Dec 2026, Tom: "Record the ruling"; R1719).* `papers/reads-and-writes.md` §5 gains "What the vantage has" after "From the single vantage": the faced hemisphere's home and horizon, with no size, are a relation space; the capacity gives the ring and the need of a map; the ring joined through the horizon leaves only the turn among the linear ways, so the Cauchy; one premise still named, linear recombination (R1686); geometry held whole still takes V = H, the thumb's own declaration (R1631). "From the single vantage" drops the relation space from what the chain puts in, and §1's "The relation space is what is read" points to §5; a status line. SPN R1719 and a log entry; CLAUDE.md, a new first line in "The sweep, the read and Ω" and R1716's line amended; `plans/assembly-map.md` moves the relation space from "Put in" to "Shown"; the prime-stage note's bullet marked recorded. Nothing run.

*All you need, in Tom's words (20 Dec 2026, Tom: "The Capacity of the read and the single vantage is all you need to create the full geometry. That is important because the forcing a vantage has everything needed for a relation space.").* `plans/stage-at-a-prime.md` §8 gains a bullet setting the remark against the rulings: the faced hemisphere's home and horizon, with no size, are a relation space (R1689, R1692), the capacity gives the ring and the need for a map, and the ring joined through the horizon leaves only the turn among linear recombinations, so the Cauchy (R1686, R1706). It would take "what is read is a relation space" (R1684) out of R1716's list of what is put in, leaving linear recombination; "the full geometry" is the read's, geometry held whole still taking V = H. Not ruled; SPN log.

*The corner is the stage's median (20 Dec 2026, Tom: "Why not call the corner simply the median", then "Record the wording"; R1718).* `papers/reads-and-writes.md` §2: "The corner is the median" becomes "The corner is the stage's median", setting the two definitions apart (the corner there before any weight, a median needing one, one place for every weight the exchange keeps) and saying that "median" with no owner named is the paint's; "the stage's" added in §5's "The corner is the thumb" and "A far field never outruns the read"; a status line. SPN R1718 and a log entry; CLAUDE.md, a line at the top of the Wording group. No mathematics, nothing run.

*Map of the assembly (20 Dec 2026, Tom: "Draw the map").* `plans/assembly-map.md`, new: the ideas round the ring of pointers on one page, each with its standing and what it rests on. A text diagram (the ring in the middle; unrolled along a row, arithmetic; shared out on a map, the Cauchy; dotted lines for the two conjectures and the question not ruled), then lists: put in, shown with the classical piece, open, where it runs the other way from classical, the claim. It adds nothing to the rulings (R1698 to R1717) and is where to look first for how they fit. A drawing of it was made for Tom as a page outside the repository.

*An assembly, in Tom's words (20 Dec 2026, Tom: "It's a large assembly of interconnected ideas").* `plans/stage-at-a-prime.md` §8 gains a bullet: the remark, made when asked whether the K pointers come from the Cauchy density or are laid on it, is read (ours, not ruled) as declining an order, which R1702 had already withdrawn; it lists what the assembly holds and what joins each idea to the next, and what is missing (what a write is, R1704's two conjectures). "Come from" not ruled; SPN log.

*The crux, in Tom's words (20 Dec 2026, Tom: "K discrete pointers come from cauchy density, which can point to anything, and are connected continuously is the crux of it").* `plans/stage-at-a-prime.md` §8 gains a bullet setting the sentence against the rulings it gathers (R1705, R1707, R1714, R1700, R1706, R1702) and naming the one word to settle, "come from", which stands against R1706 unless the count K comes from the capacity and the pointers' places from the density. Not ruled; SPN log.

*Has the Cauchy been connected to the primes (20 Dec 2026, Tom: "Has cauchy been connected to primes").* `plans/stage-at-a-prime.md` §8 gains a bullet with four classical connections looked up (Hecke's even angles of the primes that are sums of two squares; π as a product over the primes; zeta's logarithmic derivative as a sum of the Cauchy's shape at the zeros; prime geodesics' linking, Sarnak) and what was not found (a Cauchy law for the primes' own places; the chain's connection through one ring). Summaries only, no paper opened; SPN log.

*Classical treats the Cauchy as a write: the searches' tally (20 Dec 2026, Tom: "classical trears cauchy as a write").* `plans/stage-at-a-prime.md` §8 gains a bullet sorting every Cauchy the two search passes turned up by its use: nine as the law of a record or a draw, one as a kernel totalled with π (the Poisson kernel), none as the map a capacity is laid on. Where classical has the Cauchy and arithmetic together the arithmetic comes first; the chain (R1716) has the map before the record. A reading; R1699 already rules the line; SPN log.

*R1717, where classical builds a circle (20 Dec 2026, Tom: "Add the refinement").* Classical takes the circle as given or builds it from the whole numbers already had; it was not found building it before them, a search's result and not a theorem. Recorded in SPN's R-list as a refinement of R1716, whose candidate narrows to the order (the capacity first) and the Cauchy in the same chain; CLAUDE.md's R1716 line is extended; `papers/reads-and-writes.md` §5's sentence is tagged and a header line added; the note's bullet is tagged. No check run.

*Searched deeper: where classical builds a circle (20 Dec 2026, Tom: "Search deeper").* `plans/stage-at-a-prime.md` §8 gains a bullet: twelve more searches and two papers read found the ring from a finite set and its unrolling as classical lemmas (a single-cycle permutation; the universal cover Z × K of a cyclic order), and classical building a circle only from the whole numbers already had (the Z-torsors; Prüfer's group completed); the two derived together, and a circle built before the whole numbers, were still not found. `papers/reads-and-writes.md` §5's "From the single vantage" names those pieces and gains a reference (Bezem, Buchholtz, Grayson and Shulman 2021). R1716's entry is unchanged; SPN log.

*R1716, the chain from the single vantage (20 Dec 2026, Tom: "Record the ruling").* The Cauchy and the arithmetic of whole numbers both come out of one premise about a single vantage, a finite capacity with no N: recorded in SPN's R-list with each step marked premise, shown or conjecture, what it puts in, and its standing, a candidate for new as an assembly on a thin search. `papers/reads-and-writes.md` §5 gains "From the single vantage" and three references; CLAUDE.md gains the line at the top of "The sweep, the read and Ω"; the two bullets of `plans/stage-at-a-prime.md` §8 are tagged. No check run.

*Searched: the Cauchy and arithmetic derived together (20 Dec 2026, Tom: "Yes").* `plans/stage-at-a-prime.md` §8 gains a bullet: fifteen web searches and four pages opened found no source deriving the Cauchy and the arithmetic of whole numbers together from one premise, nor joining them through a vantage or a finite capacity. The nearest are named there (McCullagh 1996, Series 1985, Vardi 1993, Kesten 1960, Najnudel and Nikeghbali 2026, Rédei's functions, Licata and Shulman 2013, Isaksen 2002). A thin search, no book or full paper opened; the chain stays a candidate as an assembly, no ruling; SPN log.

*That it all falls out of the single vantage (20 Dec 2026, Tom: "That it all falls out of shv feels new").* `plans/stage-at-a-prime.md` §8 gains two bullets: the chain from a single vantage's finite capacity to the ring, the remainder held and the quotient recorded, divisibility and the primes, and the Cauchy as the map, each step marked premise, shown or conjecture; and what the chain puts in, how its order reverses the classical one, and that the joint derivation has not been searched. No ruling, no check, no run; SPN's log has the entry.

*Is the write's mathematics classical (20 Dec 2026, Tom: "Is this classical").* `plans/stage-at-a-prime.md` §8 gains a bullet with the sources looked up (Euclidean division, the doubling map, Euclid's algorithm, Niven's theorem, symbolic dynamics, Sturmian words) and what was not found; `papers/reads-and-writes.md` §4 "What the mathematics says of a write" names symbolic dynamics as the classical field and says the wording was not found there, and §5 "The tie" dates Niven's theorem. SPN's log has the entry. No ruling, no check, no run.

*What the mathematics says of a write (20 Dec 2026, Tom: "Add to the paper").* `papers/reads-and-writes.md` §4 gains a paragraph of that name after "The record": what is written is a division's quotient and what a read holds its remainder, with the five things the checks in `plans/stage-at-a-prime.md` §8 found beyond that and what the mathematics does not say. No ruling, no new check, no run, no page; SPN's log has the entry.

*R1715 recorded (20 Dec 2026, Tom: "Record the ruling").* Divisibility is a tie, and a prime is a place no shorter ring lands on: SPN's R-list; a line in CLAUDE.md at the head of "The stage and the paint"; `papers/reads-and-writes.md` §5 "The tie"; the tag on the bullet in `plans/stage-at-a-prime.md` §8. No new check, no run, no page.

*The tie (20 Dec 2026, Tom: "Follow the tie").* `plans/stage-at-a-prime.md` §8 gains three bullets on a place that lands exactly on the join: the stage's edges are the places that land; a tie's two records are the two slots sharing the edge; what does not land comes back; divisibility is a tie and a prime a place with none; counted lots always land under pairing off and lengths with no common measure never do; the corner is the only edge halving the link and the handover share; and what that says of a write, as a reading. Scratch checks, not committed. No ruling, no run, no page; SPN's log has the entry.

*The first conjecture, tried on three more records (20 Dec 2026, Tom: "Test the conjecture").* `plans/stage-at-a-prime.md` §8 gains two bullets: a scratch check that the records of pairing off, the balance and parallax by a moved pivot are each the crossings of a ring's join, the ring made of the procedure's own things (wrong 0 in each), and what the test can and cannot say (it could hardly have failed; a place on the join has two records; the balance's ring is not the cycle's past the first bit; the pointer left and the order kept are not crossings). No ruling, no run, no page; SPN's log has the entry.

*R1714 recorded (20 Dec 2026, Tom: "Yes").* Tom's second conjecture on the join, that the first and last pointer connected is how the discrete connects to the continuous: SPN's R-list; R1704's line in CLAUDE.md; `papers/reads-and-writes.md` §5 "What crosses the join", with the half that is shown (K joined places hold the whole where K pieces with ends never do) and what is not (that the join alone is the connection; the sharing is the map's); the tag on the bullet in `plans/stage-at-a-prime.md` §8. No new check, no run, no page.

*R1711 to R1713 recorded (20 Dec 2026, Tom: "Yes proceed").* R1711: joined places are a ring, "circle" the double vantage's and classical's word; reworded in CLAUDE.md (R1704's and R1707's lines), `papers/reads-and-writes.md` §3 "The same heat at a prime" and §5 "The join" and "What crosses the join", and `plans/stage-at-a-prime.md` §8 and §9, quoted words and classical clauses left. R1712: in the sieve a number is what the rings write at a place, a prime a place no ring wrote on; the paper's §5 gains "What the rings write", the note's bullet is tagged. R1713: the standing statements of what a write is (R1664, R1679, R1607) are marked provisional in CLAUDE.md and in the paper's "What counts as a write". SPN's R-list and log have the entries. No new check, no run, no page.

*R1710 recorded (20 Dec 2026, Tom: "Record the ruling").* The two vantages are fundamentally different, typically give identical results and need not: SPN's R-list; a line in CLAUDE.md at the head of "The two vantages", with R1652's line reworded; `papers/reads-and-writes.md` §6 "The two are different, and need not agree"; the tag on the bullet in `plans/stage-at-a-prime.md` §8. No new check, no run, no page.

*The two vantages are not the same, and need not agree (20 Dec 2026, Tom: "shv and dhv are not the same. they are fundamentally different, that typically give identical resukts but need not.").* `plans/stage-at-a-prime.md` §8: the bullet "Circles are the double vantage's" now says the agreement at the primes' places is found, not owed; a new bullet has a scratch check of where the rings' share and the row's count part among the primes (equal over whole turns of the rings; with every ring to the root of x in play, off by a ratio tending to 2e^(−γ) = 1.1229, Mertens). No ruling yet, no run; SPN's log has the entry.

*Circles are the double vantage's (20 Dec 2026, Tom: "if it's using circles, that is the dhv").* `plans/stage-at-a-prime.md` §8 gains a bullet sorting the two tellings of the sieve: classical's circles with a circumference and π over all the primes (the whole taken, the double vantage's) against rings closed from inside by the join (the single vantage's side), the same primes either way; it notes that the note, R1704 and the paper have said "circle" for the joined ring, not reworded. No ruling, no check, no run; SPN's log has the entry.

*Is the sieve classical (20 Dec 2026, Tom: "is this classical").* `plans/stage-at-a-prime.md` §8, "The sieve as reads and writes": its sources looked up and named in place of "from memory" (Eratosthenes; Euler's sieve and Gries and Misra 1978; Pritchard's wheel), with what was not found stated on those pages. SPN's log has the entry. No check, no run.

*The sieve as reads and writes (20 Dec 2026, Tom: "this is important clue and it connects to read write somehow").* `plans/stage-at-a-prime.md` §8 gains a bullet: a scratch check of the sieve as three acts (a ring begun where nothing is written, rolled along the row, each crossing of its join written with a pointer back), whose record read back gives every place's factoring, one reading only, the primes the places with nothing written, under any labels. No ruling, no run, no page; SPN's log has the entry.

*Letters for numbers (20 Dec 2026, Tom: "what if we replaced numbers with letters, would primes still show up in the same places").* `plans/stage-at-a-prime.md` §8 gains a bullet: a scratch check that a sieve done with rings rolled along a row, by pointers alone, finds the primes in the same places whatever labels the places carry (numerals, letters in order or shuffled, fruit, nothing), and that only which labels stand at the primes turns on the labelling's ring. No ruling, no run, no page; SPN's log has the entry.

*R1709 recorded (20 Dec 2026, Tom: "yes").* A strength is told only against another, by which way two tip: SPN's R-list; a line in CLAUDE.md at the head of "The sweep, the read and Ω"; `papers/reads-and-writes.md` §5 "Strengths are told against each other"; the tag on the bullet in `plans/stage-at-a-prime.md` §8. No new check, no run, no page.

*R1708 recorded, and telling strengths apart (20 Dec 2026, Tom: "yes. but how do we distinguish between strengths of the values.").* R1708, parallax compares pointers and follows none, a value first appearing as the record of moves: SPN's R-list; a line in CLAUDE.md at the head of "The sweep, the read and Ω"; `papers/reads-and-writes.md` §5 "Parallax compares pointers"; the tag on the bullet in `plans/stage-at-a-prime.md` §8. The note also gains "Telling strengths apart" (no ruling): a scratch check that pointers compared are blind to strength, that which-way-two-tip with the pivot moved by halving gives the share of strength as a record of bits, and that lots paired off give a ratio from tallies. No run, no page.

*Parallax on the pointers themselves (20 Dec 2026, Tom: "but maybe parallax can work with pointers directly and not need to dereference.").* `plans/stage-at-a-prime.md` §8 gains a bullet: a scratch check that parallax needs pointers compared and none followed (two rings in, pairs of places out, the same for eight kinds of thing, some sealed), that the record of a halving pivot's bits read back is the place, that without comparing two things give two readings, and that each thing must be its own pointer. No ruling, no run, no page; SPN's log has the entry.

*Parallax and what the pointers point at (20 Dec 2026, Tom: "we know the write has something to do with parallax. some how parallax dereferences the k ring pointers to their actual values.").* `plans/stage-at-a-prime.md` §8 gains a bullet: a scratch check of what a moved pivot does to a ring of K pointers (a place in thumbs from two slopes and the carried link, exact; a turn moves every thing alike, the moved pivot by depth; only near things get a bounded depth; the ring of four with the pivot moved by halving places a thing a bit a move). No ruling, no run, no page; SPN's log has the entry.

*R1707 recorded (20 Dec 2026, Tom: "you can improve the wording").* The read is a discrete ring of K pointers, and its continuity is the join's: SPN's R-list; a line in CLAUDE.md at the head of "The sweep, the read and Ω", with the lines of R1647, R1651, R1645 and R1634 reworded; `papers/reads-and-writes.md` §2 (two sentences), §5 "One pair, two uses" and one line of the physics list; the tag on the bullet in `plans/stage-at-a-prime.md` §8. No new check, no run, no page.

*The read is the ring (20 Dec 2026, Tom: "but the read is a discreet ring of k pointers that connect the first and last items to give the illusion of continuity.").* `plans/stage-at-a-prime.md` §8 gains "The read is the ring": Tom's sentence, what the earlier scratch checks give it (no first, last or gap from inside; no weight unheld; a ring of K inside every finer ring and the line's circle), and the rulings whose wording it sits against (R1647, R1651, R1634), not edited. No ruling, no new check, no run.

*The write is not understood (20 Dec 2026, Tom: "no, the write is still not understood.").* The reading that a write stays one slot kept of K is taken out of R1706 (SPN), its CLAUDE.md line, `papers/reads-and-writes.md` §2 and `plans/stage-at-a-prime.md` §8; R1706 now says a pointer points at whatever shows up and that what a write is on the ring of pointers is not understood. R1664 and the other rulings on writes are not edited. No check, no run.

*What the pointers point at (20 Dec 2026, Tom: "the single vantage creates the k pointers and they just point to what ever shows up at that pointer.").* R1706's open clause is answered: a pointer points at whatever shows up there, assigned by nothing. SPN's R1706 gains a sub-bullet, its CLAUDE.md line is reworded, `papers/reads-and-writes.md` §2 gains a sentence, and the bullet in `plans/stage-at-a-prime.md` §8 is reworded. R1664 is not changed. No check, no run.

*R1706 recorded (20 Dec 2026, Tom: "yes").* K has the pointers, the Cauchy has none: SPN's R-list, a line in CLAUDE.md at the head of "The sweep, the read and Ω", two sentences in `papers/reads-and-writes.md` §2, and the tag on the bullet in `plans/stage-at-a-prime.md` §8. No new check, no run, no page.

*K has the pointers, not the Cauchy (20 Dec 2026, Tom: "k is created by the single vantage and the capacity of the reader. k has the pointers, not cauchy.").* `plans/stage-at-a-prime.md` §8: the bullet that was "The Cauchy makes the pointers; the write fills them" is retitled "K has the pointers; the Cauchy is what they are laid on" and reworded to Tom's correction: the pointers are K's, K the single vantage's and the capacity's (R1703, R1702), and the Cauchy the one map a ring of K pointers lies evenly on (R1700). No ruling, no new check, no run.

*The Cauchy makes the pointers; the write fills them (20 Dec 2026, Tom: "continuous catchy creates the discrete k pointers. the write assigns a value to each k pointer.").* `plans/stage-at-a-prime.md` §8 gains a bullet: the K equal slots of the heat are one slot turned K times, so the ring's next and join are the composition's (scratch: K = 3 to 16, the Cauchy only, four other weights failing but for K = 4 where the exchange fixes the edges); the second half, a write assigning what each pointer points at, recorded as Tom's beside R1679 and R1664. No ruling, no run; the paper is not changed.

*R1705, and the pointer as the discrete thing (20 Dec 2026, Tom: "yes. the discrete thing is the pointer, and the fact that first and last pointer are connected is how discreet connects to continuous.").* R1705 (the paint says nothing of the stage, R1699 turned round) is in SPN's R-list, in CLAUDE.md at the head of "The stage and the paint", and in `papers/reads-and-writes.md` §2. `plans/stage-at-a-prime.md` §8 gains "The pointer is the discrete thing": Tom's sentence as his, with what is shown (scratch: pieces with ends leave heat unheld; the slot across the horizon holds 1/K as one place, 1,800 turnings; a ring of K pointers as the K-fold points) and what is not (the map still says how much each place holds). No run, no page.

*Fruit, vegetables and numbers together (20 Dec 2026, Tom: "the pointers could point to fruit vegetables and numbers together.").* `plans/stage-at-a-prime.md` §8 gains a bullet: a ring pointing at a mixed lot tests prime as before (scratch: 897 rings), and statements sort by what they ask of what is pointed at, nothing, same-or-different, or an order among them, the last unaskable of a mixed ring. No ruling, no run; the paper is not changed.

*What the pointer points at (20 Dec 2026, Tom: "looking for meaning in the dereferenced pointer is meaningless.").* `plans/stage-at-a-prime.md` §8 gains "What the pointer points at": nothing said of the ring turns on what a place points at (R1699 turned round; classically structuralism, Benacerraf 1965 from a page citing it), with two cautions, and the number of a ring as a record a count writes, larger and smaller had with the join forgotten. No ruling, no check, no run; the paper is not changed.

*A ring of pointers (20 Dec 2026, Tom: "think of it as a ring of pointers, the pointer could point to anything.").* `plans/stage-at-a-prime.md` §8 gains "A ring of pointers": a place holds a pointer to the next place and a pointer to anything, and the test of a prime follows and compares the first kind only (checked in scratch: 2,093 rings under seven paints; two held pointers finding the ring closed, rings of 2 to 599; rings geared by their joins holding n). Classically parametricity (Reynolds 1983, Wadler 1989) and the two-pointer algorithm called Floyd's. No ruling, no run, no page; the paper is not changed.

*Primes with fruit (20 Dec 2026, Tom: "I think this is why primes are misunderstood. they are confusing the read and the write. numbers aee irrelevant, they are just paint. primes could be fruit."; then "you could do this yourself, replace numbers with fruit, it still works.").* `plans/stage-at-a-prime.md` §8 gains seven bullets: a prime, Fermat's and Wilson's theorems, unique factoring and Euclid said of a ring of places holding fruit, with no count (checked in scratch: prime rings to 1,199 places; arrangements on 31 rings; threadings on rings of 3 to 9; rings taken apart to 2,000); "The ring and the row" (what a prime is is the ring's; the order of the primes by size is the row's, counted from a mark); and "The conjecture", Tom's, stated as one. `papers/reads-and-writes.md` §3 gains a clause and Golomb 1956 a reference. No ruling, no run, no page.

*The join comes first (20 Dec 2026, Tom: "but this is all created before the paint even appears, or numbe or fruit."; then "yes").* `papers/reads-and-writes.md` §5 "The join" is reordered, the stage first, into three paragraphs: "The join" (there before any paint and before number: a finite capacity with no last place must close, finite taking no number, Dedekind 1888; number comes after and takes a mark, Peano 1889), "What crosses the join" (the bit and the slot as crossings; the conjecture) and "A paint on the stage" (a paint finds no ends to have; its size counted, never read). R1704 gains "Before the paint, and before number" in SPN and in its CLAUDE.md line; `plans/stage-at-a-prime.md` §8 likewise. Dedekind 1888 and Peano 1889 join the references. One scratch check; no run, no page check (R1698). SPN "The join comes first".

*The join: the paint's two ends (20 Dec 2026, Tom: "think about what this means, despite not knowing the size of the paint, it still connexts the pants first and last items."; then "yes").* `papers/reads-and-writes.md` §5 "The join" gains: the horizon is one far place, the same to either side, so a paint's first and last items meet there whatever its size (an endless paint's too); from inside a paint has no end, a ring of N and an endless row repeating every N showing the same K at a time; N is had only by marking an item and counting its returns, a record, so the paint's size is counted, never read. `plans/stage-at-a-prime.md` §8 gains "The paint's two ends" and "The toolbar" (Tom: "the toolbar in games does this, k is the number of buttons that are visible."; the games ring's code uses the count of buttons to wrap and to space, neither needed; read, not changed). Under R1704; no new ruling, CLAUDE.md unchanged. Two scratch checks; no run, no page check (R1698). SPN "The join: the paint's two ends".

*R1704: the join is the stage's (20 Dec 2026, Tom: "the fact that the first and last connect for any. size N is the most beautiful truth in math, I would not be surprised if this how readsb and writes are connected. furthermore, this has nothing to do with the paint, it's all the stage."; then "yes").* A ruling in SPN and a line in CLAUDE.md under "The stage and the paint": K places are a circle by one join, closed from inside with no total and no N at any size and whatever is in the places; the join, the circle and the wrapping of N onto K are the stage's; that the join is how reads and writes are connected is Tom's conjecture, stated as one. `papers/reads-and-writes.md` §5 gains "The join" (the place what a read holds, the crossings what writes count, N the two together; the bit a cycle keeps is whether its handover crossed the join) and Poincaré 1895 joins the references. `plans/stage-at-a-prime.md` §8 gains "All the stage" and §9 the closed circle as what the line and every prime have alike, still a possibility. Nothing run; no page check; no new number (R1698). SPN "R1704 recorded".

*The stage at a prime: the seam, and numbers as paint (20 Dec 2026, Tom: "the fact the first and last items connects the circle from the inside with out knowing N"; "numbers are not even needed, it would work with fruit. numbers and fruit are the paint.").* `plans/stage-at-a-prime.md` §8 gains "The circle, and what is in it" (K places joined last to first, needing no numbers; numbers and fruit the paint) and "The seam" (the circle closed from inside by one join, no total; a step across it one whole turn, N those crossings counted; on the line the seam is the horizon, the bit a cycle keeps is whether its handover crossed it, and a share's slot among K is how many times its K steps pass the horizon or home). That a ring of ab places is two rings turned together is the circles' own, so which K split is the stage's. The count at a prime, p + 1 or p − 1, is put right: the circle's own size, found from inside, not an N. `papers/reads-and-writes.md` §3 "The same heat at a prime" reworded to match. Checks in scratch, exact in whole numbers; no run, no page check, no numbered ruling (R1698). SPN "The stage at a prime: the seam, and numbers as paint".

*The stage at a prime: a prime is a K browsed (20 Dec 2026, Tom: "the think about k is that you browse n, k at a time. the reader has no concept of n."; "and k is presented as a circle, with the first item connecting to the last item").* `plans/stage-at-a-prime.md` §8 is rewritten: its first pass called the count of shares at a prime (p + 1 or p − 1) a capacity, and that count is an N. Now: browsing K at a time is taking remainders, the slots a circle with exact arithmetic and no N; the carry is the next act's number, a digit an act; a prime is a K that does not split and every browse is its primes'; the primes fall evenly in φ(K) of the K slots, which is the earlier 1/φ(K); the line's circle of shares holds every K's circle; whole numbers browsed and the K-fold on the line take the digits from opposite ends (classically duals, not worked). `papers/reads-and-writes.md` §3 "The same heat at a prime" is reworded to match. Checks in scratch; no run, no page check, no numbered ruling (R1698). SPN "The stage at a prime: a prime is a K browsed".

*The stage at a prime: the paint, and K (20 Dec 2026, Tom: "yes").* `plans/stage-at-a-prime.md` gains §7 (what is painted at a prime: numbers by remainder, and the primes an even paint on every stage, so the open question about the primes is the paint's lean), §8 (K and the primes: the capacity at a prime is p + 1 or p − 1; K slots are laid in fractions at 1/φ(K) of the primes, so what K costs on the line is how rare its primes are; K = 2 free everywhere; the handover's capacities at Mersenne's and Fermat's primes) and §9 (Tom's "maybe the stage is prior to primes and cauchy", recorded as a possibility and no ruling, with what may be missing). `papers/reads-and-writes.md` §3 "The same heat at a prime" gains four sentences and Dirichlet 1837 joins the references. Counts in scratch on the primes below two and five million; no run, no page check (R1698). SPN "The stage at a prime: the paint, and K".

*The stage at a prime (20 Dec 2026, Tom: "yes").* New `plans/stage-at-a-prime.md`, a working note, and `papers/reads-and-writes.md` §3 "The same heat at a prime". From a review by ChatGPT that Tom passed on (primes and the Cauchy map not yet shown to be one kind of object). With size taken at a prime p the weight relating leaves unchanged is ds/|1 + s²| again; where −1 is no square the total is proper, (p + 1)/p, and the p + 1 classes are equal slots named by fractions; where it is, relating is scaling (the paper's w), with no total, and those are the primes with a prime share; a fraction's factoring is its shell at each; every share at p is an edge; the handover there is onto half and stops losing after finitely many passes, so the cycle is the line's; the total π times the heats at the primes is 8 (Dirichlet). Identities in fractions and counts of remainders, in scratch; no run, no page check (R1698). The sources were looked up before writing. SPN "The stage at a prime".

*Essay 57 (20 Dec 2026, Tom: "yes").* `papers/essays/57-a-whole-number-of-teeth.md`: *A whole number of teeth: what the calibrated capacity taught*, on the three working notes of 19 and 20 Dec (`plans/calibrated-capacity.md`, `plans/far-end-twice.md`, `plans/pair-three-parties.md`), opening on a gear wheel's whole number of teeth and the clockmaker's plates. The whole numbers as the composition's only throttles, φ(K) as a calibration's cost, ten classical theorems given roles, the lemniscate (the pair and the fractions have different sources), three and four parties (the cycle is a pair's), what went wrong, what was searched for and not found. No run, nothing new (R1698). Listed in `papers/essays/README.md` (now fifty-seven) and on `essays.html` (card `e57`). SPN "Essay 57".

*The references looked up, and four parties (20 Dec 2026, Tom: "do both").* The nineteen from-memory references of the number-theory passages were looked up: twelve stand; Eisenstein 1845, Gauss 1832, Størmer 1897, Legendre and Lagrange corrected in `papers/reads-and-writes.md`'s list, a duplicate Wantzel removed, Hardy 1915, Jacobi 1828, Kargaev and Zhigljavsky 1997 and Rains 2003 added. In the text: Eisenstein's proof is in sines; the Farey spread is Kargaev and Zhigljavsky's; Coleman and McGuinness read. `plans/calibrated-capacity.md` gains §8, "The references, looked up" (what stands, what was corrected, what was searched for and not found stated, what was not opened); `plans/far-end-twice.md` and `plans/pair-three-parties.md` say what was searched. `plans/pair-three-parties.md` gains §5, "Four parties": three parties' turns are four parties' directions, so four compose and the handover still does not keep their weight; t^(n − 2) to 1 for n parties; two alone have both; the paper's §5 says it in three sentences. No run and no check of the pages (R1698). SPN "The references looked up, and four parties".

*The pair in three parties (20 Dec 2026, Tom: "do both").* New `plans/pair-three-parties.md`, a working note, and `papers/reads-and-writes.md` §5 "With three parties the cycle is still a pair's". Directions do not compose, turns (quadruples) do; a turn composed with itself keeps its direction and leaves a pair on that sweep, and over home lands every far end, one for each direction. The three-party weight is not kept by the handover: one pass takes a turn's share to the pair's heat (the first which 2 − 1/ln 2 = 0.5573 bits, later ones whole), and on directions the even weight closes on it by 4 a pass. So the cycle is a pair's and three parties are a direction and a sweep. Three equal slots are whole numbers on the sweep about (1, 1, 1). All classical, the reading the series'; no script kept; `npm test` not run. SPN "The pair in three parties".

*What each premise gives, in §2 (20 Dec 2026, Tom: "yes").* `papers/reads-and-writes.md` §2 gains "What each premise gives": the lemniscate reaches its ends and leaves the same pair as relating, and has no fractions, so of R1686's two premises reaching the ends gives the pair and recombining the parts gives the fractions; a ratio law is (s + t + αst)/(1 + βst), adding, scaling or relating by the sign of α² + 4β (checked exactly). `plans/far-end-twice.md` gains "The pair is not the Cauchy's alone"; `plans/calibrated-capacity.md` §7 J gives the form. One reference, from memory. No script kept; `npm test` not run. SPN "What each premise gives, in §2".

*The papers and essays in line with R1701 and R1702 (20 Dec 2026, Tom: "update the papers and essays").* `papers/reads-and-writes.md` §3 gains "Nothing picks a point" (a thing faces; the read's capacity forces the selected point; the thumb a metaphor for it) and "Capacity, thumb and map, one package" (each implying the others, none first; the cycle repeating makes the map the Cauchy); §3, §4 and §6 no longer set K after the thumb, and §7's "take any point; from it pick another" is the outcome, never an act. `papers/reads-and-writes-physics.md`: a header line, §2's read and §13.1's K. Thirteen essays (2, 13, 17, 26, 31, 33, 35, 37, 39, 41, 42, 43, 54) end with a dated note, bodies unchanged, and the essays' README has a paragraph. The older working papers are left as they are. Nothing run.

*R1702, capacity, thumb and map as one package (20 Dec 2026, Tom: "so the forcing statement of k geometry becomes that discreteness has a capacity to read, which forces a thumb, a unit in terms of the reads scale, which forces a density map.", then "it's still unclear the order, it all seems to come to together as a package", then "yes").* The discrete meets a continuous stream through a finite capacity, K slots; the slots need edges, the first the corner, which is the thumb (the read's own unit, s = 1, no size); equal shares of the whole need a density map about that unit. Each implies the others and none comes first, as the bit and the sweep each imply the other (R1645). The cycle repeating makes the map the Cauchy (CBU run 2; Chin, Jung and Markowsky 2019), R1686's premise stated as the cycle's. R1661's order, "K is set after the thumb", is withdrawn, not reversed; what K sets (focus or spread) stands. The "after the thumb" clauses of R1657, R1658, R1661 and R1700 in `CLAUDE.md` were reworded, and the R1701 line's flag closed. No number the classical account lacks (R1698): classical quantization, the package the reading. The entry is in SPN before PBY run 1.

*R1701, nothing picks a point (20 Dec 2026, Tom: "nothing  picks a point, they are just facing and  their capacity forces a selected point.", then "the thumb works a metaphor if it means what is forced by the capacity of the read").* A thing faces; the read's finite capacity forces a selected point, the slot kept each act; which slot is kept is the play's. "The thumb" is kept as a metaphor for what the capacity forces. Recorded in SPN (R1701) and CLAUDE.md; revises R1633, R1631 and R1677; R1661's order flagged for Tom. No run, no paper changed.

*More classical results, second batch (20 Dec 2026, Tom: "yes.").* `plans/calibrated-capacity.md` gains §7 and `papers/reads-and-writes.md` §3 "A second batch", with six references. The five the note had left unworked: quadratic reciprocity as two throttles on each other's edges (Eisenstein's proof in tangents); three parties, where a direction (a triple) and a turn (a quadruple) part; Farey neighbours a unit share apart, and a calibration by counting short of equal slots by 0.42154 bits (0.39051 the count's own, 0.03104 the chord's); the total counted (Gauss's circle problem the open part); the lemniscate, which leaves the same pair and has no fractions, so the fractions are the ratio law's. One check was first written wrong (a false converse) and is recorded. All classical, none the series'; no script kept; `npm test` not run. SPN "More classical results, second batch".

*The flagged rewordings applied (20 Dec 2026, Tom: "yes").* Following `plans/recent-runs-r1699.md`: `browse-cycle.html`'s note and *Reads and Writes* §5 name the write written into the stream as the page's play rule, inhibition of return (Posner and Cohen 1984; Itti, Koch and Niebur 1998) read as the cycle (R1699). §6, the summary of BTL's runs and the physics paper's BTL passage say recovery after a jump is the write's, its slots' layout calibrated against the map (R1700), and CLAUDE.md's R1627 line matches. No number changed.

*The recent runs under the new rulings (20 Dec 2026, Tom: "classical cauchy is the baseline, but we read it as a read, not a write, as classical does.", then "yes.   revisit the recent results through the new  rulings").* `plans/recent-runs-r1699.md`: a working note, no run and no script. It sorts BIT, BTL, KSW, LBR, TRV, QRT and APR by the read's part and the write's or the paint's, under R1698 to R1700. Every number measured on data was the write's or the paint's, and none of these runs could fail because the hypothesis was wrong. APR's aperture counter is a calibration against the paint, the write's (a note added under APR's Runs). LBR's "does it find the loudest moments" asked the stage for a statement about the paint. Flagged, not changed: `browse-cycle.html`'s mark is a play's rule; KSW's mark is inhibition of return; the papers' citations of BTL.

*More classical results in the reading (20 Dec 2026, Tom: "that is wonderful.   I suspect that is not the only classical result that can be framed through or framing.").* `plans/calibrated-capacity.md` gains §6 and `papers/reads-and-writes.md` §3 "More of number theory in the same reading", with five references. Five classical results, each worked once: fractions factor one way under relating into prime shares (one for each prime that is a sum of two squares); Euler's product for φ as the price list of passes; Fermat's little theorem as how soon an edge returns (Artin's conjecture the open part); Archimedes' polygons as the calibration; half the total as a product over the primes. All classical, none the series'; no script kept; `npm test` not run. SPN "More classical results in the reading".

*What is forced of K (19 Dec 2026, Tom: "K may be forced, as discrete things can't interface with continuous things, they must do something to throttle the continuous  flow, but it need not flow.").* `plans/calibrated-capacity.md` gains §5 and `papers/reads-and-writes.md` §3 "What the composition forces of K", with three references. A throttle is a whole number, forced by the composition; the whole numbers with sum and product are the throttles; laying K slots exactly costs φ(K) (only K = 2 in fractions, one square root for 3, 4, 6); no whole K finishes a fraction. All classical, the reading the series'; no script kept; `npm test` not run. SPN "What is forced of K".

*Calibrated capacity, four ideas (19 Dec 2026, Tom: "that framing is rich with possibilities for new ideas", then "add the four ideas to the paper, and let's start exploring them.").* `plans/calibrated-capacity.md`: a working note, no run and no script (R1698), continuing `plans/cauchy-own-terms.md` and `plans/far-end-twice.md` from R1700. `papers/reads-and-writes.md` §3 gains "Calibrated against the map" and four bullets, and four references. SPN "Calibrated capacity, four ideas".

The four, each worked once: the capacity is spent two ways, log₂ K = H_K + D_K, the write's bits and the paint's lean against the stage; recalibrating is a Möbius map, three numbers, one for each of §2's compositions; a still paint under the handover leaves another bit every pass, so the cycle's writes do not need the paint to move (and an edge crossed is not the tick); the write's unit is the map's. All classical, the reading as a calibration the series'; no number the classical account lacks. `npm test` not run.

**R1700 recorded** (19 Dec 2026; Tom: "the cauchy is a density map, from which the read can calibrate it's capacity against."). The Cauchy is a density map against which a read's capacity is calibrated: K slots of equal heat laid from the map and K alone, against the stage and never the paint. In SPN's R-list and log, a line at the top of `CLAUDE.md`'s first group, and one sentence in `papers/reads-and-writes.md` §2 ("One function, two uses"). No run; `npm test` not run.

*The Cauchy, read and written, in §2 (19 Dec 2026, Tom: "yes"; then "here is the thing, the cauchy is the stage to  continuous paint, that  says nothing about the paint itself.    the pain might have not moved at all.").* `papers/reads-and-writes.md` §2 gains "Where the weight comes from" (R1686's two premises in a and b), "What the composition leaves: a pair" (`plans/far-end-twice.md`'s argument, its exact checks cited, nothing run again) and "One function, two uses" (the classical Cauchy the baseline and a write, the law of a record; the thumb's derivation a read, with a table of the read's parts against the classical facts; the read the stage to a continuous paint, saying nothing of the paint itself, which may not have moved at all). The opening and the closing each gain a sentence naming the derivation as the series'. SPN "The Cauchy, read and written, in §2", and R1699's "Refined again the same day"; a clause in `CLAUDE.md`. No run, no script; `npm test` not run.

**R1699 recorded** (19 Dec 2026; Tom: "classical does not derive cauchy like we do  from the shv", then "classical cauchy is useful as a baseline, our reading of catchy should not contradict the baseline, but we have much more to say about it."). The classical Cauchy is the baseline: the series' reading never contradicts it and says more on it as its own (the derivation from the single vantage, what the Cauchy is for, whose its median and mean are, the pair it leaves). SPN R1699; a line at the top of CLAUDE.md's Wording group, refining R1650. No paper changed. Refined the same day (Tom: "… those are all part of he read, not the write. classical interprets the cauchy as a write."): the density map, the near and far fields and the corner are the read's; classical takes the Cauchy as the law of a record; of what the thumb derivation gives only the pair is the write's (a bullet in `plans/far-end-twice.md`).

*APR run 1 (19 Dec 2026, Tom: "yes").* `runs/apr/apr.py` (`python3 -I runs/apr/apr.py`, about 4 minutes with the data cached) runs `cycle.py` on the three streams (BIT run 1's loaders by name; the amplitudes from `ligo()` with its last line returning H too) and scores every prediction from `band.json` by the plan's rule. It also runs the cycle as scalar lines under an instrumented `math` for the counts and checks that path against the numpy one to the bit. Outputs `run1.txt`, `run1.json`, `run1-sha256.txt`. KAP not killed; 177 checks of 177 held.

*The far end twice is home (19 Dec 2026, Tom: "we're looking for how cauchy forces writes, something pure geometry, there is some connection to writes, something undeniable and should be clean.", then "yes").* `plans/far-end-twice.md`: a working note, no run and no code (R1698), continuing `plans/cauchy-own-terms.md` on its two premises. SPN "The far end twice is home".

The horizon composed with itself is home, so a relation composed with itself (the handover) lands s and its exchange on one share and forgets exactly the pair {home, the horizon}; adding and scaling land nothing together, so a pair is left exactly where the weight's integral is proper. The Cauchy is the weight under which the pair is fair, independent of the stage and left again every pass; the weight itself forces nothing. Identities checked in exact fractions for the note; no script kept. *Reads and Writes* not changed. Corrected the same day (Tom: "classical does not derive cauchy like we do from the shv"): the facts are classical, the derivation from the single vantage, with the pair from the same premises, is the series'.

*APR, the read–write cycle at K = 4 (19 Dec 2026, Tom: "yes"; planned, not run; QRT set aside for it).* `plans/apr-plan.md` and `runs/apr/`. `cycle.py` holds the cycle (a pivot and an aperture counter, tables made once) and the double vantage's referees, shared by `band.py` (`python3 runs/apr/band.py`, simulated streams only, 35 s; `band.txt`, `band.json`, `band-sha256.txt`) and the data run to come. The band was run before any data were read; the plan's predictions are its 0.5% to 99.5% points widened by 10% (20% for recoveries, 0.01 for slot shares).

*QRT, the spread held in K = 4 slots (19 Dec 2026, Tom: "proceed", then "yes"; planned, not run).* `plans/qrt-plan.md` and `runs/qrt/`. `trackers.py` holds the read (three one-bit pivots from the K = 4 edges) and the DHV's referees, shared by `band.py` (`python3 runs/qrt/band.py`, simulated streams only, 35 s; `band.txt`, `band.json`, `band-sha256.txt`) and the data run to come. The band was run before any data were read; the plan's predictions are its 0.5% to 99.5% points widened by 10% (20% for recoveries).

*Essay 56 (19 Dec 2026, Tom: "yes").* `papers/essays/56-the-fast-dial-first.md`: *The fast dial first: what the handover's route taught*, on HND run 1 and SFT run 1, opening on a water meter's row of dials. Listed in `papers/essays/README.md` and on `essays.html` (card `e56`). SPN "Essay 56".

It tells the paint moved as the second way reads are synthesized into a write: the digits last first with the pivot moved by the digits kept, the chance of a slot as the heat multiplied along the handover's orbit, the median and the mean parting, Higgins and others' sixteen points, the search that found no measured spread, Martín-López and others' four slots and the read against a pivot set wrong on purpose, and the faults. No number of either run changed.

*SFT, the kept slot off an edge and the read against the pivot (19 Dec 2026, Tom: "what's next", then "yes").* `plans/sft-plan.md` and `runs/sft/`. `bands.py` (`bands.txt`) simulates the measured part's bands before any figure is opened. `sft.py` is the exact part (`run1.txt`): pairs in the rationals with √3, the compiled circuit in the Gaussian rationals. `sft_data.py` (`run1-data.txt`) reads two figure files through pdfplumber, `python3 -I runs/sft/sft_data.py <Results03.pdf of arXiv 1111.4147> <Paper_ShorResults_fixed.pdf of 1507.08852>`; the files are not in the repo.

It looked for a measured spread of repeated estimates for HND's median and found none; what it measured instead is four slots with the paint off an edge (0.386, 0.243, 0.124, 0.247 against 3/8, 1/4, 1/8, 1/4) and the read as the pivot is set wrong, which follows the heat where the pair arrives whole and holds at a half where it does not. Nothing killed; the faults (the settings' spacing, a prediction that was the figure's construction, a stated number not reproduced) are in the plan's Runs.

*TRV, the closed cycle's travel against the stream's spectrum (19 Dec 2026, Tom: "yes").* `plans/trv-plan.md` and `runs/trv/`. `trv.mjs band` (12 min) and `trv.mjs test` (3 min) run `browse-cycle.html`'s own cycle on its 25 sines reshaped per scale (W, P, RW, PW, R). The page's `paintMean` is replaced by the same closed form times A_m, which is checked to the bit. `test` also replays KSW run 5's quarter exactly.

The thumb settles where the stream's amplitude lies, and travel follows it (T0 and T2 held, T1, T3 and T4 killed). This ends the browsing series.

*HND, the handover's route to a write, on a measured play (19 Dec 2026, Tom: "what's next", then "yes").* `plans/hnd-plan.md` and `runs/hnd/`. `kit.py` rebuilds the scheme of Higgins et al. (2007, arXiv 0709.2996): one read of a turn stretched p times, the feedback that makes the expected sharpness greatest, the stages' halving, the estimate, Holevo's variance, and `exact`, which enumerates every record. `bands.py` simulates each of the figure's points as whole samples of 1,000 estimates at three settings of the stated contrasts (`bands.txt`, 17 minutes on four processes; run before the plan). `hnd.py` is the exact part (whole numbers and fractions, a slope held as a pair; 14 minutes, most of it the simulated rows). `hnd_data.py` (`python3 -I`, given the e-print's unpacked folder) reads Fig. 4's PDF as coordinates: the axes from their ticks and labels, the three series by the key's shapes and colours, the authors' bars and lines too.

Run 1: nothing killed. With the pivot moved by the digits kept, every read on an edge is a bit, last digit first; off an edge a slot's chance is the product of the heats along the handover's orbit. One read a digit has the limit's median and not its mean (the mean square of the leftover slope is 1 at every L); six reads a digit buy the mean. All sixteen points drawn lie in their simulated bands.

*LBR run 5 (19 Dec 2026, Tom: "yes").* `runs/lbr/lbr5.mjs` is run 4's script with the floor back at one sample and the page's `write` replaced by the same code with the mark at half-width max((√2 − 1)·H₁, M), M = 1/8, 1/2 and 2 s (18 s). A job's `d` is its M; the unwritten balance is run once with d = 0. "Thumb at most 1/8 s" allows 10⁻⁷ (run 4's flaw).

A mark wider than the next read's near field takes the same constant from every near slot. The written browse then retraces the unwritten one (H1 to H5 killed).

*LBR run 4 (19 Dec 2026, Tom: "yes").* `runs/lbr/lbr4.mjs` is run 3's script, arm U only, with the thumb's floor at 1/512, 1/64 and 1/8 s (16 s). A job's `d` is its floor. It reads the thumb back as `exp(log(H))`, which puts 1/8 s a hair above 1/8, so `found` and the windows visited are blind at that floor (recorded in the plan).

A coarser floor makes the written browse rest on it more, not travel (G2 to G5 killed). One browse of 24 travelled: H1, K = 64, 1/64 s.

*LBR run 3 (19 Dec 2026, Tom: "Run LBR run 3").* `runs/lbr/prep3.py` (`python3 -I`; arm E's strain cached in `/tmp/lbr3` by gwpy) makes arm U's unwhitened paint from run 2's strain and arm E's whitened paint from GW150914's 512 s. `runs/lbr/lbr3.mjs` is run 2's script with the two arms: arm E starts at the merger ± 0.5, 4 and 32 s and counts the event's span as found (26 s).

Unwhitened power frees the cycle from the floor (D2), but the browse still does not travel or find the loud places (D3 to D5 killed). GW150914 is found by H1 from close by and by nothing from 32 s (D6 tied the band, killed; D7 held).
*Essay 55 (19 Dec 2026, Tom: "Write an essay on ERA").* `papers/essays/55-the-two-piles.md`: ERA's run told from a box of ruled slides sorted by a notch into two striped piles. The meeting is the loss and a later read sorts; the halves stand at the product of two half-slopes; a record that tells nothing sorts as well; a record met again can go past sorting. The two kills and nine things owed are in the body. Listed in `papers/essays/README.md` and on `essays.html` (card `e55`). SPN "Essay 55".

With it, a correction to *Reads and Writes* §15: that erasure sorts is Schwindt, Kwiat and Englert's own account, not the series' reading; the paragraph now says so. No number of the run changed.

*ERA, what a later read of the record does to the pair (19 Dec 2026, Tom: "Write ERA plan").* `plans/era-plan.md` and `runs/era/`. `era.py` is the exact part, in fractions: a pair met by a third party at overlap h, the third party read later at K = 2 at a pivot. `era_data.py` (`python3 -I`, given the two e-prints' unpacked folders) takes the points of Schwindt, Kwiat and Englert's Figs. 2 to 4 from their Illustrator files and Ma et al.'s Fig. 4 from its PDF, as coordinates.

Run 1: X1 killed on a sign in the plan's wording, M1d killed (K at the fixed basis sits under the square of K at the corner pivot); the rest held. The later read sorts the pair and moves nothing: the meeting is the loss. R1435 stays open.

*LBR run 2 (19 Dec 2026, Tom: "yes, plan and run LBR run 2").* `runs/lbr/lbr2.mjs` sets the floor at one sample (`nextOf` replaced) and holds the read's shares to 2⁻³⁰ (`read` wrapped), so the routes' sums are exact.

The routes agree, but the written browse still rests at one sample (C2 to C5 killed). The reading, not shown: whitened power is white, so its brightness lives at the finest grain.

*LBR, the closed cycle on LIGO (19 Dec 2026, Tom: "yes, plan and run the closed cycle on LIGO").* `plans/lbr-plan.md` and `runs/lbr/`. `prep.py` (`python3 -I`; it needs gwpy, with the strain cached in `/tmp/lbr`) makes the whitened power paint and its running sum. `lbr.mjs` runs `browse-cycle.html`'s own code on it, with `paintMean` replaced by the record's span mean (7 s).

Run 1 is void (LBA): a float tie inside one sample parted the routes once in 352,000 writes. A look after the run found the browse trapped inside a sample at the record's middle, the sample being the stream's own floor. A run 2 would set the floor at one sample and name a tie rule.

*KSW run 5, a quarter against closer neighbours (19 Dec 2026, Tom: "yes, plan and run KSW run 5").* `runs/ksw/ksw5.mjs` runs four pages side by side, from the repo root, in two steps:
- `band` (668 s) is the band from eight sets of forty fresh streams, committed before the test (R1668);
- `test` (78 s) is the forty test streams.

Shares 1/6, 1/5, 1/4, 2/7 and 1/3 were tried. No share beats the quarter beyond its band (Z1), but 1/6 to 1/4 are not told apart (Z2 killed, KSV); above a quarter the browse rests more at every K. The page's quarter stands.

*Essay 53 (19 Dec 2026, Tom: "write an essay on what qnd taught").* `papers/essays/53-the-draught.md`: QND's run told from a window opened for a draught, the wind from one of eight points. A read holds a slope's size from its pivot and not its side, so the pivot is moved; the loss DCH measured and the record's gain are one meeting, the gain never the faster; bits do not add; the paper's eight peaks fall inside the bands with nothing fitted; the stream writes while it is read. What could not be tested and seven things owed are in the body. Listed in `papers/essays/README.md` and on `essays.html` (card `e53`). No number of the run changed. SPN "Essay 53".

*Essay 54 (19 Dec 2026, Tom: "Wrote an easy on what kicks taught us").* `papers/essays/54-the-plain-needle.md`: KSC runs 1 to 6 told from a compass needle with both ends painted alike. The count keeps the whole, the read a place, the gear the following; the read needs no call (the handover's signs, roots for middles); the arctangent did no work (R1697, runs 5 and 6); a slope drops the sign a count of whole turns needs (run 5's kill). Listed in `papers/essays/README.md` and on `essays.html` (card `e54`). No number of any run changed. SPN "Essay 54". Run 7 added the same day (Tom: "yes"): a section on the step drawn at random.

*QND, one write by many reads on a measured play (19 Dec 2026, Tom: "yes, write the QND plan and run it", after "other sessions are working on the hypothesis. avail yourself of their recent work").* `plans/qnd-plan.md` and `runs/qnd/`: `qnd.py` (the exact part, 7 s; `run1.txt`), `bands.py` (the bands from simulated whole samples, R1668; `python3 runs/qnd/bands.py --c 0.674 --p0 0.4535 --Phi 0.233 --pivots=-0.464,-0.229,-0.015,0.261 --order random --R 110 --nbar 3.82 --Tc 0.130 --Tseq 0.0256 --nth 0.05 --nseq 2000 --samples 400`, 43 s; `run1-bands-model.txt`, and `--record paper` for `run1-bands-paper.txt`) and `qnd_data.py` (`pdfimages -png` the e-print of arXiv 0707.3880, then `python3 -I runs/qnd/qnd_data.py <dir>/g-002.png runs/qnd/run1-bands-model.txt runs/qnd/run1-bands-paper.txt`; `run1-data.txt`). It puts §5's two routes to one write on a measured play: a field in one of eight slots, read by atoms at K = 2 at moved pivots (Guerlin et al. 2007). Nothing killed; two measured predictions not testable. A read holds a slope's size from its pivot and not its side; the eight peaks of the paper's histogram are inside the bands with nothing fitted. The e-print and its pictures are not committed. *Reads and Writes* §15 "One write by many reads"; the runs file §80; SPN "QND plan written", "QND run 1".

*KSW into *Reads and Writes* (19 Dec 2026, Tom: "yes, write it into the paper").* §5's closed cycle now has:
- the quarter-share write and the page's counts;
- a paragraph "How much a write takes" giving KSW runs 1 to 4 with their kills;
- a dated status line.

*The quarter-share write on the page (19 Dec 2026, Tom: "yes, put the quarter-share write on the page").* `browse-cycle.html`'s write now takes the paint over the next read's slopes from −(√2 − 1) to √2 − 1 about its pivot, a quarter of that read's heat (WHAT A WRITE TAKES, `QUARTER`, `nextOf`, which the handover shares).
- A choice "a write takes" (`#mark`, `?mark=slot`) keeps the old mark, the kept slot alone.
- K = 64 and 128 are on the page (`?K=64`).
- Measured on the page, stream 0, 2,000 acts: 1,200, 520, 128, 56 and 15 acts at rest at K = 8, 16, 32, 64 and 128. This is run 4's seed 0 exactly; the slot choice gives run 1's.
- The use-check still finds 0 calls and 0 ledger names; √2 − 1 is a root, as the stage's edges are.

*KSW run 4, the best share a write darkens (19 Dec 2026, Tom: "yes, plan and run KSW run 4").* `runs/ksw/ksw4.mjs` (52 s, from the repo root) runs `browse-cycle.html`'s closed cycle with a mark about the next pivot covering a share f of the next read, for f = 1/64 to 1/2.
- The best share is a quarter at every K (KSP killed: it does not rise with K).
- With it, resting falls with K up to 64 (median 56 of 2,000).
- K = 8 is never freed below half (KSR killed).

The page still writes the kept slot.

*KSW run 3, how much a write darkens (19 Dec 2026, Tom: "yes, plan and run KSW run 3").* `runs/ksw/ksw3.mjs` (33 s, from the repo root) runs `browse-cycle.html`'s closed cycle with three marks: the kept slot (the page's), the next read's near field, and a sixteenth of the kept-from read.
- With a sixteenth, K = 64 and K = 128 rest at the K = 16 level.
- With the near field, the rise past K = 16 is gone, but K = 8 rests more (KSL killed).

The rise is the darkened share falling as about 1/K. The page still writes the kept slot.

*KSW run 2, the floor's clamp against the paint's finest scale (19 Dec 2026, Tom: "yes, plan and run KSW run 2").* `runs/ksw/ksw2.mjs` (64 s, from the repo root) runs `browse-cycle.html`'s code in three arms: the page as it is, the floor moved down, and the paint carried down. Results:
- Arm A reproduced run 1.
- Carrying the paint down did not free large K.
- The lowered floor (10⁻¹⁰) was below float's resolution at the pivots reached (KSJ), so that arm is void and the clamp question is open.

The measured finding: a write's mark covers about 1/K of the next read, clamped or not. Its reading, that a write darkens too little of a large-K read, is a look and is not shown.

*KSW, how many slots a closed cycle needs (19 Dec 2026, Tom: "yes, plan and run the K sweep").* `plans/ksw-plan.md` and `runs/ksw/` (`ksw.mjs` runs `browse-cycle.html`'s own code headless, from the repo root; it takes 19 s).

Over K = 4 to 128, five streams, with the writes written:
- K = 4 rests (A1: nothing seen past one thumb);
- K = 8 is the first K freed (A2);
- resting is least at K = 16 and rises again to K = 128.

S3 was killed: the writes do not halve the resting at large K. The cause is open; one candidate is the floor's clamp, which keeps the old pivot off the corner. `browse-cycle.html`'s measured sentence now points here.
*Essay 51 (19 Dec 2026, Tom: "write an essay on what dch taught").* `papers/essays/51-the-footprint.md`: DCH's run told from a step that pushes the walker and marks the ground. A write lands at a meeting with a third party and on no tick; its size is a share set by the slope at which the third party is left, level at home; for a scattered photon the amount added and the slot kept are one event. The atoms, the molecules and the three kills are told, with nine things owed. Listed in `papers/essays/README.md` and on `essays.html` (card `e51`). No number of the run changed. SPN "Essay 51".

*DCH, when a write lands and how much of one (19 Dec 2026, Tom: "explore the read write hypothesis", then "yes, write the DCH plan and run it").* `plans/dch-plan.md`, with one run in `runs/dch/`. It reads decoherence as writes: a pair (one thing on two paths) met by a third party keeps h = 1/√(1 + s²) of its contrast, s the slope between the third party's two states.

- `dch.py` is the exact part (`run1.txt`; it needs mpmath and numpy). X1 to X4 all held: one meeting in fractions, products, the photon's overlap g, and one event as both an amount added and a slot kept.
- `dch_data.py` is the measured part (`run1-data.txt`; numpy only). It reads the plotted points out of two e-prints' figure files, which are drawings: Kokorowski et al. (2001), arXiv quant-ph/0009044, and Hornberger et al. (2003), quant-ph/0303093. The files are not committed. Fetch each e-print's source, unpack it into its own directory and pass the two directories; the script checks each figure's sha256. It carries four small readers, for Igor, Illustrator, CorelDRAW and MATLAB PostScript.

**K2, K3 and H2 were killed; K1 and H1 held.** The kills are of sizes the plan set for the apparatus (the detector's acceptance, the photon numbers' spread, the bare formula for the gases), and no corrected form was tested. The plan's Runs section has every number, what was seen before the measured predictions were evaluated, the choices made on seeing the figures, and one fault found in the script after its first execution. The account is in *Reads and Writes* §15, the record in the runs file §79, the entries in SPN ("DCH plan written", "DCH run 1").

*The guarantee in Reads and Writes (19 Dec 2026, Tom: "yes, write it into the paper").* `papers/reads-and-writes.md` §5 now holds the handover's guarantee as a core idea of Part I. It has three paragraphs:
- "One write, two routes: a guarantee", from HOV;
- "Only the Cauchy", from UNQ, with its band and run 1's kill;
- "The cycle closed, with no ledger", from `browse-cycle.html`.

The status has a dated line. Nothing else in the paper was changed.

*The cycle closed on `browse-cycle.html` (19 Dec 2026, Tom: "yes, close the cycle on the page", after "does the read read the previous write").* The page already laid each read on the last write (the kept slot's middle the pivot, the old pivot the picked point, on a corner). What it lacked was the write reaching the stream: the next read held the stream as if nothing had been written.

Now each write is written into the stream (`#written`, on by default; `?written=0` turns it off). The write takes the paint in the span it kept: a mark {a, b, v} takes v, the span's mean when it was kept, off every moment of the span, so the stream there is left at its level (checked: the kept span's mean after the write is within 4.4·10⁻¹⁶ of 0). The marks are the paint's (`marks`, read only by `paintMean`), not a ledger. The stream grows back, each mark fading by e^(−1/40) an act (`GROW`, `growBack`, the play's). A new line of the use-check (`__uses.ledger`) checks on their text that the read and the write's two routes name neither the record nor the marks: 0 times. The read holds the stream, and the stream carries the writes (R1607).

"The stream changes" is now off by default (`?change=1`), so what moves the browse is the cycle itself. Measured with the stream not changing, over 2,000 acts:

| | Acts at rest at the finest grain |
| --- | --- |
| K = 16, the writes not written | 1,989 |
| K = 16, the writes written | 462 (thumbs over fifteen half-decades) |
| K = 32, the writes written | 631 |
| K = 4, the writes written | 1,970 |

At K = 4 writing frees nothing: its two far slots reach the horizon and hold the stream's level, so with the near paint taken every pan is level. The two routes kept the same slot in all 8,000 writes, and no page errors were raised. The rose marks under the frame's trace are the writes the stream still carries. `demos.html`'s card and its try links follow.

*UNQ, only the Cauchy keeps the routes together (19 Dec 2026, Tom: "yes, plan and run the uniqueness proof").* `plans/unq-plan.md`, with two runs in `runs/unq/` (`unq.py`, `unq2.py`; they need sympy and mpmath). This is HOV's converse.

- **The address.** The handover's address (the binary number spelled by the signs of s, h(s), h(h(s)), and so on) is the Cauchy's heat fraction, defined by signs alone.
- **At one K.** `browse-cycle.html`'s two routes keep the same slot for every paint exactly when every middle of the face lies in the Cauchy slot of its pair, at K/2.
- **At every K.** They agree at every K if and only if the face is the Cauchy's.
- **The band.** A face at distance δ from the Cauchy keeps them together for K ≤ 1/2δ. In 27 of 27 faces it parted them at K* or 2K*.

Run 1 put the criterion at K. Its Q4 was killed when middles strayed into their sibling's slot without parting the routes. Run 2 tested the corrected criterion, and it held. This is a reproduction (doubling's invariant law), and the finite-K statements are ours. `browse-cycle.html`'s route B text points here.

*HOV, the handover's guarantee (19 Dec 2026, Tom: "we're trying to find a geometric truth, something the math guarantees", "yes, prove it exactly").* `plans/hov-plan.md` and `runs/hov/` (`hov.py`, `run1.txt`; it needs python-flint, sympy and mpmath).

The two routes of `browse-cycle.html` keep the same slot for every K = 2ⁿ and every paint, and this is now proved exactly. The proof is the page's own root recursion read through tangent addition:
- the middle is half the sum, mid ⊕ mid = a ⊕ b;
- the handover is h = (x ⊕ x) ⊕ ∞;
- h(mid(a, b)) = mid(h(a), h(b)) holds as a rational identity modulo r² = 1 + t² in each case the recursion meets;
- so, by induction, h lays each half of the K face edge onto edge over the K/2 face.

The page's recursion run in exact arithmetic confirms it for K = 4 to 256. The chord's face, which keeps the exchange, fails at its first inner edge. P5 was killed: it predicted the chord's middles first misread at K = 128, and they were misread from K = 32. The run took 57 s. It is a reproduction (the doubling map's binary digits in the angle's chart); the assembly is ours. `browse-cycle.html`'s route B text now points here.

*Essay 49 (19 Dec 2026, Tom: "write an essay on what zno taught"; the number 48 was taken that day).* `papers/essays/49-the-watched-pot.md`: ZNO's two runs told from a staircase halved toward a ramp and a pot that is checked. The two kinds of write go to different limits as the tick shrinks, and the difference is the density map's, level at home; on a decay a keeping cycle's rate is its tick's and the exponential is the one stream no tick changes; the window, the least tick, the ion's 4,715 s and the tunnelling experiment, with the kills told. Listed in `papers/essays/README.md` and on `essays.html` (card `e49`). No number of the runs changed. SPN "Essay 49".

*The write by two routes (19 Dec 2026, Tom: "we can show how k is continuously culled from n. how is this k processed?", then "yes, show both routes").* `browse-cycle.html` now shows how the K shares become one slot by two routes. Under the balance the two routes keep the same slot.

Route A, the tree (`tip()`). Every two neighbouring spans of equal heat are a fair beam: home splits the face, each corner splits a half, and inward, K − 1 beams in a tree. The read has already filled every pan, so all K − 1 beams tip at once. The write is the path down the tipped beams. That is K − 1 additions and K − 1 comparisons. It picks the same slot as the balance of 19 Dec, which walked the same comparisons one level at a time, so the browse moves as it did.

Route B, reads at K = 2 handed over (`routeB()`). Each slot's share stands at its middle. The read at K = 2 weighs the paint left of home against the paint right of it, and keeps the heavier side. The handover then moves each kept place s to ½(s − 1/s): the slope doubled (s ⊕ s, read from the far side), the same map on either side of home, rational, with no root. It lays the kept half over the whole face, and the next read splits it at home again, log₂ K times. The handover carries the kept half's middles onto the middles of a face of half as many equal-heat slots, middle onto middle. Only the Cauchy's layout does that (R1647), and it is why the routes agree.

Measured (a headless run of the page's own functions, 3,000 writes at each of K = 4, 8, 16, 32, with the stream changing):
- every write was the same slot by both routes;
- the moved middles stood off the face's own middles by at most 1·10⁻¹⁶ at K = 4 and 2.9·10⁻¹⁵ at K = 32 (float rounding);
- the page's own count was 5 of 5 the same in its first acts.

The check on the page's text counts no call of any kind in either route (route B's is counted without the lines that measure the moved middles' distance). It also still counts no trigonometric, hyperbolic, log or exp call and no π in the read, the stage, the handover or the dial. `npm test` was not run.

*The read runs by itself (19 Dec 2026, Tom: "what I want to show is how the full read is automatic with out any complicated mechanism").* `browse-cycle.html` now opens running, and its write is a balance (the play "the balance tips", the default; `tip()`). The two halves of the face hold equal heat, so they are a fair beam. It tips toward the half holding more paint, that half is split again, and after log₂ K tips one slot is left. The tips are the write's bits: first which side of home, then which side of the corner, then inward. An act is sums, log₂ K comparisons and one move: at K = 16, 30 additions and 4 comparisons. The check on the page's own text now counts the balance as well. It finds no call of any kind in it, and still no trigonometric, hyperbolic, log or exp call and no π anywhere in the read, the write, the handover or the dial. The read carries two numbers from act to act, a pivot and a thumb. A new section draws the beams, one row a tip. What the balance does is the play's (R1669). Left to itself, on a stream that does not change, it comes to rest: it is drawn in to a bright moment and holds it at the stream's finest grain, a millionth of a thumb. Its pans are then level, and the write goes back and forth between the two slots by home. Measured: of 2,000 acts from home, 1,981 to 1,991 were at the finest grain for K = 4 to 32. This is R1654's beam levelling, with no rule telling it to stop. "The stream changes" (on by default, `change=0` turns it off) turns every scale's phase at one rate, 0.5 a second, so the stream changes at the same pace at every scale. The moment the browse holds then dims, the far half outweighs the near, and it zooms out until it finds a bright moment again. With an act every 2.25 s, 1,451 of 3,000 acts sat at the finest grain at K = 16, and the rest wandered up to 10. In the page, 17 acts in 39 s went from a thumb of 3 to 150 and back, with no error. A probe checked that the tips spell the slot's bits. `npm test` was not run.

*The read as a dial (18 Dec 2026, Tom: "let's conceptualize the read as the dial. what I what to show is all this possible with simple k geometry").* `browse-cycle.html` leads with a dial, the read drawn as the calendar's dial and games' ring are.
- **The face** is K ticks equal in heat, laid once from K and never changed: every act is the same face, and what turns and scales round it is the stream.
- **The rational map.** A moment at slope s stands at (2s, 1 − s²)/(1 + s²): rational, no angle, no π. Home (the pivot) is at the bottom, the corners at the sides, and the horizon at the top, where the stream's two ends meet. Equal heat comes out as equal arc, so the ticks are even.
- **The marks.** The wedges are what one act holds (each slot's share of the paint), the trace round the rim is the stream, the needle is the pivot, and the ring on the rim is the last pivot, the read's picked point.
- **A tap** on a wedge is the write when the play is yours. Its slope is read back as s = x/(1 + y) on the unit rim.
- **The check of the page's own code.** The functions of the stage, a slot, the read, the write, the handover and the dial are matched against every trigonometric, hyperbolic, log and exp entry point and π. The count is 0, shown on the page (`window.__uses`).
- **What is left over.** The square roots are the stage's, one per tick, once, and the tap's, the hand's. The move's log-scale animation and the bits' label were taken out of the handover into the drawing's helpers. The paint's sines are the stream's.

So the whole browse needs only K geometry: K ticks, a pivot, a thumb and arithmetic on slopes.

*The read–write cycle, browsing a stream (18 Dec 2026, Tom: "the read receives a continuous stream, the read is discrete, only processes k at a time"; "n did not arrive, that's impossible"; "see the dial in calandar or the toolbars on games"; "the read is a browser of a continuous stream based on the density map and k"; "we need to show the full cycle in action").* `browse-cycle.html`, a demo. `read-write.html` and RWS took the stream as values arriving one at a time, a cycle each. That counts the stream (N), and the read never has N (R1675). Here nothing arrives.
- **The stream** is a value at every moment, endless both ways, with 25 scales of sines from 10⁻⁶ to 10⁶ thumbs.
- **The read.** Each act lays the whole stream on the density map about the pivot and holds it in K equal-heat slots, K/2 a side. Each slot holds the paint's mean over its span, the paint's own closed-form integral; the last slot on each side runs to the horizon.
- **The write.** The play picks one slot (yours by a tap, the brightest, the dimmest, or any at even chance; R1669, the tip the play's). The write is recorded as log₂ K bits.
- **The handover.** The kept slot's middle in heat becomes the next pivot, and the old pivot the next read's picked point, so their gap is the next thumb (R1633, R1665: a shift and a stretch). The middles pair to 1 under the exchange, so a slot near home zooms in by what its mirror near the horizon zooms out, and a slot by a corner walks a thumb. The first version made the kept slot's near half the next thumb; every pick then zoomed in and the browse fell to the smallest scale.
- **The cost.** The reader's work an act is K edges, built once from K by roots, scaled by one thumb and moved by one pivot. The record of writes is the browse's address.
- **What is shown.** A phase line shows each step: the read, the write (the kept slot gold a beat), the handover (the frame moving onto it).
- **Options.** "The stream flows past" moves the pivot at a quarter thumb a second. Links: `?K=4|8|16|32&play=you|bright|dim|any&flow=1&run=1`; hook `window.__browse`.

The pieces are known, and the page names them: Furnas's fisheye, Sarkar and Brown, Lamping and Rao's hyperbolic browser, the quantile quantizer. The reading is ours: the read is the browser.

*ZNO runs 1 and 2: the cycle's tick on a write that keeps (18 Dec 2026, Tom: "yes, write the ZNO plan and run it").* `plans/zno-plan.md`, `runs/zno/` (`zno.py` and `run1.txt`, the exact part, 26 minutes; `zno_data.py` and `run1-data.txt`, the two papers' points recovered from their figures; `zno2.py` and `run2.txt`). The predictions came first and were merged before any script. **Run 1 killed Z3, two clauses of Z4 and D2; run 2 held Z3.**
- **Two kinds of write, two limits.** A write that adds an amount (the leapfrog, TCK's kind) goes to the continuous law as the tick shrinks, its error falling by 4 a halving. A write that keeps a slot goes to nothing happening: a turning pair loses 0.708 of home untouched and 0.00098 kept every tick.
- **A decay.** A keeping cycle reads the rate −ln P(h)/h, which depends on its tick except for an exponential. With a threshold and a cutoff: h·ΔE² at short ticks, a plateau Γ − ln|Z|²/h, a power law past a crossover; the tick does not matter (to 1%) only on a window that starts at 100·|ln|Z|²| lifetimes.
- **The kills.** Z3 was the script's quadrature at the shortest tick (run 2, with the peak integrated in pieces, held to 10⁻³⁸). ln|Z|² is not always positive: at p = 3/2 the cycle hastens the decay. The window's top is 3 to 6 lifetimes under the crossover, not within 3.
- **Measurements.** A ¹⁷¹Yb⁺ pair kept a contrast of 0.816 at 960 s (Wang et al. 2021), so keeping writes land on it no oftener than once in 4,715 s. In the tunnelling experiment of Fischer et al. (2001) the formula P_free(h)ⁿ has the side right in every series and the size within 9% at 1 μs; at 5 μs the measured decay falls short of it by up to 28% and 56%: killed.

A reproduction (the Zeno and anti-Zeno effects, Khalfin, Margolus–Levitin); the reading ours. No tick is found. The source figures are not committed; their sha256 are in the plan.

*RWS run 1: the read–write cycle on synthetic streams (18 Dec 2026, Tom: "let's first show that it could be done on a synthetic stream").* `plans/rws-plan.md`, `runs/rws/`. The cycle of `read-write.html`, unchanged, ran on six synthetic paints of 10⁶ values at K = 2, 16 and 256. Beside it ran the carried mean, a log filter, the exact median of all and a window of 256. The predictions came first, the balance points and leans worked from the theory (`predict.py`). **Killed by KS3** on one paint; S1, S2, S4, S5 and S6 were not killed.
- **Two routes, one slot:** the handover and the stage's edges agreed on all 18 million values.
- **Cost fixed from K:** the reader keeps 3 numbers, makes no transcendental call, and its work per value is the same at the start and the end.
- **Place:** the pivot sat at the median on every paint symmetric in ln, and at K = 2 on every paint.
- **The kill:** on skewed paint at K > 2 the pivot settled below the median, as predicted, but only about three-quarters as far as the gear-free balance point. The gear was left out of the prediction and pulls the balance back.
- **The record's lean** was the paint's, predicted to the third decimal with the pivot's jitter folded in.
- **A moving stream:** the pivot was back within 11 to 15 values of a jump, against the log filter's 70 and a window of 256's 152, and tied the filter on the drift. The routes that carry all history never recovered.
- **A steady stream:** keeping values won plainly (the median of all 0.0008 off, the window 0.04, the pivot 0.09 to 0.13).

A reproduction (Robbins–Monro, the frugal streaming median, Jayant's step, the quantile quantizer); the reading ours. The paint is synthetic: the machinery shown working as stated, no evidence about a measured stream.

*ZNO planned (18 Dec 2026, Tom: "explore the read write hypothesis", then "yes, write the ZNO plan and run it").* `plans/zno-plan.md`: the cycle's tick on a write that keeps a slot, asked of a decay (the central hypothesis's open case): Z1 to Z5 exact (a turning pair kept each tick, an amount added, the Cauchy map in energy, a threshold and a cutoff, the least tick), D1 and D2 on published measurements (a ¹⁷¹Yb⁺ pair's coherence; the 2001 Zeno and anti-Zeno experiment from its own uninterrupted curve). Predictions and kills merged before any script. SPN "ZNO plan written".

*The read–write cycle, running (18 Dec 2026, Tom: "let's create a proof of concept the shows the read write hypothesis in action").* `read-write.html`, a demo. A stream with no end goes through the cycle one value at a time:
- **The read.** The value's share against the pivot, r = x/p, is read log₂ K times, with the handover between reads (BYS: r ↦ 2r/(1 − r²) below the corner, ½(r − 1/r) above it, arithmetic only).
- **The write.** The bits are synthesized into a write, one slot of K (R1664). The write is the record: the last 2,048 are counted.
- **The pivot moved.** The write also moves the pivot by its slot's middle share, rooted five times (to the 1/32), with BTL run 3's gear (up after three bits on one side, down on a flip; at most 6), squared once a gear.
- **The stage is fixed beforehand.** Its edges and factors are fixed from K alone before any value arrives, built by square roots from their neighbours (`byte-synthesis.html`'s corners). The reader makes no transcendental call and keeps three numbers.

Beside it run the double vantage's routes (R1605): the carried mean, a log filter (gain 1/32, one logarithm a value, BTL's rival), and the exact median of all N (two heaps, every value kept). Six paints, made up by the page: drifting, jumping ×100, skewed (exponential), heavy tails (1 in 100 off by 10⁴), steady, and the stage's own. The page measures each route's r.m.s. log-error from the paint's median now, over the last 1,000 values. It is a demonstration, not a run and no evidence; the runs on measured streams are BTL, ENS, BYS and BIT.

A probe at 20,000 values (seed fixed) found:
- The handover and the stage's edges named the same slot on all 20,000 values in every paint and K.
- **Moving streams.** The pivot was 0.09 to 0.13 off on the drift (the filter 0.105) and 0.29 to 0.42 after jumps (the filter 0.57, the mean 2.85, the stored median 2.76).
- **Heavy tails.** The pivot was 0.06 to 0.11 off, the filter 0.111 and the mean 3.96.
- **Steady streams.** The stored median won plainly (0.002 to 0.008; 0.003 on the skewed one), and the filter beat the pivot on the steady stream (0.069 against 0.11) and on the stage's own (0.21 against 0.25 to 0.31).

So the cycle holds a moving stream's centre at a cost fixed from K, as well as a filter that pays a logarithm a value. Where the stream holds still, keeping every value wins. A reproduction: Robbins–Monro, the frugal streaming median (Ma, Muthukrishnan and Sandler 2013), Jayant's adaptive step, the quantile quantizer. The reading, the cycle on the stage, is ours.

*The stage audit (18 Dec 2026, Tom: "yes, write the audit. please don't run any tests that don't explore the read write hypothesis").* `plans/stage-audit.md` sorts every plan that names the Cauchy into paint tests (a stream asked to fall as the Cauchy), tests of the read and the write, exact mathematics of the stage, and reproductions by the read's route. R1695: the Cauchy is the stage, a premise; no data settle its weight; paint tests are reproductions about their plays. R1696: only tests that explore the read–write hypothesis are run. Edited: CLAUDE.md (a rule at the top of "The sweep, the read and Ω", a testing rule, the "Still open" line), *Reads and Writes* §12 (a lead, FWD's sentence, "find the z") and §16, physics §9, §12.2 and §13.5. SPN "The stage audit".

*KDT and BKT, the stage and the paint (18 Dec 2026, Tom: "I didn't see about the density map or the stage").* *Reads and Writes* §12's two paragraphs and physics §9's two accounts rewritten to name the stage (the Cauchy density map over the two parts' relation space), the paint (the tide, the wobble) and the count laid on the map (R1687), in place of "the share is the Cauchy". SPN "KDT and BKT, the stage and the paint".

*Essay 46 (18 Dec 2026, Tom: "write an essay on what euc taught").* `papers/essays/46-the-fold-that-ends.md`: EUC's run told beside essay 42's doubling, opening on a sheet of paper with squares cut off. Listed in `papers/essays/README.md` and on `essays.html` (card `e46`). Reworded the same day in R1687's terms (Tom: "I didn't see anything about the density map"): the doubling as the Cauchy density map's cull a bit a pass; Euclid's kept map ds/s with no total, which cannot cull; its slots, cut at fractions, a poor cull of the map; a sentence to the same effect in *Reads and Writes* §15. No number of the run changed. SPN "Essay 46", "Essay 46 reworded".

*BKT in the papers (18 Dec 2026, Tom: "yes, write it into the papers").* *Reads and Writes* §12: "Buckets, and one turn seen twice", "find the z" at four passes and one predicted failure found, the open item removed. Physics paper §9: the BKT account; BKT in the open list and Code and data. SPN "BKT in the papers".

*BKT run 1 (18 Dec 2026, Tom: "run BKT").* `runs/bkt/bkt.py`, `run1.txt`, `run1-sha256.txt`; the account under `plans/bkt-plan.md`'s Runs. Not killed: K1 over M2 at one station is the ratio of independent sines, not the Cauchy; M2 at two stations is the Cauchy at the z named from 2024. SPN "BKT run 1".

*EUC run 1 (18 Dec 2026, Tom: "yes, write the EUC plan and run it").* `runs/euc/euc.py` (integers, fractions, numpy, mpmath; 19 s), `run1.txt`; the account under `plans/euc-plan.md`'s Runs. Nothing killed: Euclid's fold ends on every fraction with the kept bits the fraction, is carried to the doubling by Minkowski's ?, keeps ds/s (no total), has fair bits only under a law with no density, and is the chord's fold with its factor 2 taken out. *Reads and Writes* §15 gains "The fold that ends on a fraction", §11 a clause, §3 the closed form of BIT's limit, (4G/π − ln π)/ln 2, and eight references; the runs file §75; `plans/information-theory.md` Layer 1's row. SPN "EUC run 1".

*EUC planned (18 Dec 2026, Tom: "yes, write the EUC plan and run it").* `plans/euc-plan.md`: Euclid's subtraction as a fold on slopes with the exchange, set beside the doubling: where it ends, what it keeps, under what law its bits are fair, and the four paints of HTS as four folds' kept laws. Predictions E0 to E9 and their kills, written before `runs/euc/` exists; what a quick check saw first is declared at its top. Exact mathematics, a reproduction. SPN "EUC plan written".

*BKT planned (18 Dec 2026, Tom: "yes, plan the buckets test").* `plans/bkt-plan.md`, `runs/bkt/bands.py`, `bands.txt`: on NOAA tide gauges in 2023, K1 over M2 at one station (buckets, predicted the ratio of independent sines, not the Cauchy) and M2 over M2 at two stations (one turn seen twice, predicted the Cauchy at a z fitted on 2024). Not run. SPN "BKT plan".

*KDT in the papers (18 Dec 2026, Tom: "yes, write it into the papers").* *Reads and Writes* §12: a paragraph on the tide and the pole, "find the z" at three passes, the open item replaced by a pass predicted to fail on buckets. Physics paper: the KDT account in §9, and KDT in §12's lists and Code and data. CLAUDE.md's "Still open" line. SPN "KDT in the papers".

*KDT run 2 (18 Dec 2026, Tom: "run KDT run 2").* `runs/kdt/kdt2.py`, `run2.txt`, `run2-sha256.txt`; the account under `plans/kdt2-plan.md`'s Runs. Not killed: the tide's share is the Cauchy at i on six coasts in 2025, and the Chandler wobble's y/x over 1990–2015, nothing fitted. SPN "KDT run 2".

*KDT run 2 planned (18 Dec 2026, Tom: "yes, plan KDT run 2").* `plans/kdt2-plan.md`, with `runs/kdt/bands2.py`, `bands2.txt` and `bands2-sha256.txt`: the tide at six NOAA stations in 2025 and the Chandler wobble in IERS C04 for 1990–2015, each share predicted the Cauchy at i with nothing fitted, the bands from each record's earlier years (R1668). A separate file because nothing above `plans/kdt-plan.md`'s Runs line may change. Not run. SPN "KDT run 2 plan".

*LIGO errata (18 Dec 2026, Tom: "yes").* Essays 03, 07, 17, 33, 40 and 44 each gain a dated erratum: LIGO's L1/H1 is a ratio of buckets, not a direction, and h and v is read in KiDS and SMN. Essay 43 needed none. SPN "LIGO errata in the essays".

*The LIGO audit (18 Dec 2026, Tom: "yes, do the LIGO audit").* `plans/ligo-audit.md` sorts every LIGO citation under R1692:
- **A, stands:** LIGO used as a stream of slopes.
- **B, moves to KiDS and SMN:** the claims that measured h and v carries the turn's weight.
- **C, counted as a direction:** "find the z" goes from two passes to one; LGO's reading as a direction is withdrawn.

Edited: the physics paper (§9 retitled "Two detectors, one ratio", plus §2, the dictionary, the median rule and the lists), *Reads and Writes* §12, and CLAUDE.md's "Still open" line. Seven essays are listed for Tom, not edited. SPN "The LIGO audit".

*R1693 (18 Dec 2026, Tom: "h and v can be many things, but it's still h and v", then "yes, record it").*
- **SPN** gains R1693: whatever two things are anchored and turned are h and v itself; only the paint is the play.
- **`plans/relation-spaces.md`** is retitled "Relation space: one, h and v". Its table "its plays" becomes "h and v as …".
- **CLAUDE.md**'s R1692 line is reworded.

*R1692 and the catalog cut to one (18 Dec 2026, Tom: "I think relation spaces are quite rare, we've only identified one so far.", then "yes").*
- **SPN** gains R1692.
- **CLAUDE.md** gains a line at the top of "The sweep, the read and Ω".
- **`plans/relation-spaces.md`** is rewritten as "Relation space: one, and its plays":
  - **the one space:** h and v;
  - **its plays:** the turned pairs, each with its paint and data;
  - **not relation spaces:** the boosted and sheared pairs, and buckets;
  - **KDT run 2:** worth it only as another play (an LC ringing, a free-induction decay, more tide stations).
- **LCV:** its open point on the shear is closed in R1690's favour.

*CRV run 1 (18 Dec 2026, Tom: "yes, add it and run crv").* `plans/crv-plan.md` gains the C6 addendum (small triangles
  inside one facing, written before the script) and Run 1: all held. `runs/crv/crv.py` (sympy and mpmath, 62 s),
  `run1.txt`; the runs file §73; *Reads and Writes* §10 a paragraph, "The relation creates the curve"; SPN "CRV run
  1".

- **R1692 carried into CRV and HTT** (18 Dec 2026, Tom: "yes, h and v"): §10's CRV paragraph and runs-file §73 now read
  the turn's +1 as the one relation space's curve (h and v) and the boost's −1 and the flat laws as curvatures of laws
  that are not relation spaces; essays 44 and 45, §15 and their essays.html cards no longer call the product's
  logarithms a relation space (a cap on independent amounts, buckets with a lid); HTT run 3 withdrawn in its plan, below
  Runs; a note under CRV's Runs. SPN "R1692 carried into CRV and HTT".

- **R1694, relation space and geometry** (18 Dec 2026, Tom: "so is shv relation space and geometry the dhv", then "yes,
  record the ruling"): relation space is h and v; geometry is its completion (sizes, the circle at V = H, angles, totals,
  π), not a relation space of its own; the single vantage reads relation space with the π-free part of geometry, the
  double vantage completes it into geometry held whole, both splits at V = H; neither vantage *is* what it holds (R1642).
  SPN R1694; a new line in CLAUDE.md and R1682's line reworded. *Reads and Writes* Part I not yet changed.

- **Part I and R1694** (18 Dec 2026, Tom: "yes, update part 1"): *Reads and Writes*' opening, §1, §2's stage and median
  and §6 follow R1692 to R1694 (one relation space, h and v; geometry its completion; the vantages part at V = H); §1's
  examples are h and v in different stuff, with buckets, boosts and shears listed as not relation spaces; Part II is
  "Geometry, h and v completed", Part III "h and v in other stuff". Part I rewrapped at 120, words otherwise unchanged.
  SPN "Part I brought into line with R1692 to R1694".

- **Essay 43 rewritten** (18 Dec 2026, Tom: "yes, rewrite essay 43"): `papers/essays/43-relation-spaces.md` is now
  "Relation space: what it is, with examples", following R1692 to R1694 (one relation space, h and v in different
  stuff, buckets and boost or shear pairs not relation spaces, geometry its completion); the essays.html card follows.
  SPN "Essay 43 rewritten".

- **R1694, the case** (18 Dec 2026, Tom: "but shv has no V", "but it has h and v", "yes, add it"): R1694 in SPN, its
  CLAUDE.md line and *Reads and Writes* §6 now say the line between the vantages falls at the change of case: the
  single vantage has h and v (shares, no size) and no H or V; the double vantage has H and V declared equal.

- **CRV run 2 planned** (18 Dec 2026, Tom: "yes, write the plan for crv run 2"): `plans/crv-plan.md` gains the run 2
  plan below Runs: the excess of small triangles under the turn's metric read as a slope by composing corner slopes
  (tangent addition), at doubled points so every number is a fraction; predictions C0 to C6 and kills written before
  `runs/crv/crv2.py` exists. SPN "CRV run 2 planned".

- **CRV run 2** (18 Dec 2026, Tom: "yes, run crv run 2"): `runs/crv/crv2.py` (fractions in an evidence block that checks
  its own text for roots and transcendentals; sympy for C0, mpmath as referee for C6), output `runs/crv/run2.txt`. C5
  killed on one halving-factor band at one centre; the rest held. Record in the plan, runs file §74, *Reads and Writes*
  §10, SPN "CRV run 2".

- **CRV run 3** (18 Dec 2026, Tom: "run crv3"): `runs/crv/crv3.py` (run 2's evidence functions to d = 1/4096), output
  `runs/crv/run3.txt`; nothing killed, the rate d² settled. Plan, runs file §74, *Reads and Writes* §10, SPN "CRV run 3".

- **CRV run 4 planned** (18 Dec 2026, Tom: "yes, write the plan for crv run 4"): `plans/crv-plan.md` gains the run 4
  plan (the curve in half-slopes, predictions E1 to E5 and kills) before `runs/crv/crv4.py` exists. SPN "CRV run 4
  planned".

- **CRV run 4** (18 Dec 2026, Tom: "run crv run 4"): `runs/crv/crv4.py` (half-slopes, fractions only, run 2's slope
  route read from `crv2.py` for E2), output `runs/crv/run4.txt`; `crv4-diag.py` and `run4-diag.txt` the exact diagnosis
  of E4's kill, written after it. Plan, runs file §74, *Reads and Writes* §10, SPN "CRV run 4".

- **Essay 47** (18 Dec 2026, Tom: "yes, write essay 46"; the number was taken that day): `papers/essays/47-the-leftover.md`,
  what CRV taught; its card on `essays.html` (`#e47`) and its row in `papers/essays/README.md`. SPN "Essay 47".

- **THP planned** (18 Dec 2026, Tom: "yes", to planning the boost run for Thomas's ½): `plans/thp-plan.md`, the two routes
  to Thomas's ½ (pairs in fractions against rapidities and angles), with the cycle's price in bits; predictions P1 to P6
  and kills written first; no `runs/thp/` yet. SPN "THP planned".

- **THP run 1** (19 Dec 2026, Tom: "yes"): `runs/thp/thp.py` (the single vantage's route in an evidence block checked for
  roots and calls, the double vantage's in mpmath), output `runs/thp/run1.txt`; `thp-diag.py` and `run1-diag.txt` the
  diagnosis of P4's kill, written after it. Plan, runs file §77, *Reads and Writes* (Three loops), SPN "THP run 1".

- **THP run 2 planned** (19 Dec 2026, Tom: "yes"): `plans/thp-plan.md`, Q1 to Q4 below run 1's record: P4's series with a
  band scaled to the next term, at fresh speeds and steps, and the t⁶ term new. SPN "THP run 2 planned".

- **THP run 2** (19 Dec 2026, Tom: "yes"): `runs/thp/thp2.py`, output `runs/thp/run2.txt`, nothing killed: P4's series with
  the band scaled to the next term, c₆ new. Plan, runs file §77, *Reads and Writes* (Three loops), SPN "THP run 2".

- **Essay 48** (19 Dec 2026, Tom: "write an essay on what thp taught"): `papers/essays/48-the-half.md`, what THP taught;
  its card on `essays.html` (`#e48`) and its row in `papers/essays/README.md`. SPN "Essay 48".

- **KSC planned** (19 Dec 2026, Tom: "yes, plan the K-slot Thomas cycle"): `plans/ksc-plan.md`, THP's cycle kept in K
  slots against the exact record, floats and the count; K1 to K5 and kills written first; no `runs/ksc/` yet. SPN "KSC planned".

- **KSC run 1** (19 Dec 2026, Tom: "yes, run ksc"): `runs/ksc/ksc.py`, output `runs/ksc/run1.txt`, nothing killed. Plan,
  runs file §78, *Reads and Writes* (Three loops), SPN "KSC run 1".

- **Essay 50** (19 Dec 2026, Tom: "write an essay on what ksc taught"; 49 was taken): `papers/essays/50-below-the-slot.md`,
  what KSC taught; its card on `essays.html` (`#e50`) and its row in `papers/essays/README.md`. SPN "Essay 50".

- **KSC run 2 planned** (19 Dec 2026, Tom: "yes, plan the zoomed-slot run"): `plans/ksc-plan.md`, Z1 to Z4 below run 1's
  record: slots placed by a thumb at the step's scale, fixed or geared by the one-bit read. SPN "KSC run 2 planned".

- **KSC run 2** (19 Dec 2026, Tom: "yes, run ksc run 2"): `runs/ksc/ksc2.py`, output `runs/ksc/run2.txt`, nothing killed;
  about five minutes (the fraction frame to N = 1,000 is most of it). Plan's run 2 record, runs file §78, *Reads and Writes*
  (Three loops), SPN "KSC run 2".

- **KSC run 3 planned** (19 Dec 2026, Tom: "yes, write the plan for ksc run 3"): `plans/ksc-plan.md`, Y1 to Y6 below
  run 2's record: a varying step (smooth and rough), the exact record and the steps listed against fixed slots and three
  one-bit gears (halving, re-opening, floored). SPN "KSC run 3 planned".

- **KSC run 3** (19 Dec 2026, Tom: "yes, run ksc run 3"): `runs/ksc/ksc3.py`, output `runs/ksc/run3.txt`; Y4 killed on
  one value (a double rounding in the plan), all else held; about six minutes. Plan's run 3 record, runs file §78,
  *Reads and Writes* (Three loops), SPN "KSC run 3".

- **Essay 52** (19 Dec 2026, Tom: "write an essay on what ksc taught"): `papers/essays/52-the-gear-and-the-floor.md`,
  what KSC runs 1 to 3 taught; its card on `essays.html` (`#e52`) and its row in `papers/essays/README.md`. SPN "Essay 52".

- **KSC run 4 planned** (19 Dec 2026, Tom: "yes, plan ksc run 4"): `plans/ksc-plan.md`, R1 to R7 below run 3's record:
  HOV's handover route for the slot read (no call) and the middle (roots), and gears moved in heat against runs 2 and 3's
  slope gears. SPN "KSC run 4 planned".

- **KSC run 4** (19 Dec 2026, Tom: "yes, run ksc run 4"): `runs/ksc/ksc4.py`, output `runs/ksc/run4.txt`, nothing
  killed; 9 s. Plan's run 4 record, runs file §78, *Reads and Writes* (Three loops), SPN "KSC run 4".

**KSC errors as slopes** (19 Dec 2026; Tom: "yes, correct the records and restate the errors as slopes"; R1697).
`runs/ksc/slopes.py` restates every KSC error as whole turns and a leftover slope, the whole's pair against the kept frame's,
in pairs with no call; radians stay only as the writer's translation. Runs 1 to 3's slot writes are marked as the angle
route (atan2, atan, tan); run 4's handover route gives the same slots. Recorded in `plans/ksc-plan.md` "Records corrected",
runs §78, *Reads and Writes* Three loops, essays 50 and 52, SPN R1697, and a line in CLAUDE.md.

**KSC run 5 planned** (19 Dec 2026; Tom: "yes"). `plans/ksc-plan.md` "Run 5 plan": runs 1 to 3 again with no arctangent
in a read or a write (R1697), the whole turn's slots read by the handover on pairs, errors as whole turns and a leftover
slope; predictions V1 to V8 written first.

**KSC run 5** (19 Dec 2026; Tom: "yes, run ksc run 5"). `runs/ksc/ksc5.py`, `run5.txt`: runs 1 to 3 with every
transcendental call trapped; V2 killed on the whole-turn count (a kept middle held as a slope drops its sign), the rest
held. Run 6 planned in `plans/ksc-plan.md`: the kept step taken as the short one, predictions unchanged.

**KSC run 6** (19 Dec 2026; Tom: "yes, run ksc run 6"). `runs/ksc/ksc6.py`, `run6.txt`: run 5 with the kept step on one
sheet; nothing killed. Recorded in the plan, runs §78, *Reads and Writes* Three loops and SPN.

**KSC run 7 planned** (19 Dec 2026; Tom: "Plan random step run"). `plans/ksc-plan.md` "Run 7 plan": a step drawn at random
(IID and a walk), the fixed thumb and the gears; bands from `runs/ksc/band7.py` (`band7.txt`), committed before the test
seeds; predictions Q1 to Q5.

**KSC run 7** (19 Dec 2026; Tom: "yes"). `runs/ksc/ksc7.py`, `run7.txt`: a step drawn at random, nothing killed; recorded
in the plan, runs §78, *Reads and Writes* Three loops and SPN.

**KSC run 8 planned** (19 Dec 2026; Tom: "yes"). `plans/ksc-plan.md` "Run 8 plan": run 3's rough play zoomed by
2⁻¹² to 1, gears floored by amounts, by ratios of the thumb and in the log of the thumb; predicted values from
`runs/ksc/pred8.py` (`pred8.txt`), committed before the exact run; predictions Z1 to Z6.

**KSC run 8** (19 Dec 2026; Tom: "yes"). `runs/ksc/ksc8.py` → `run8.txt`: nothing killed; the ratio floors hold under
the zoom and pay about six bits of thumb an act, the amount floors do not hold; record in `plans/ksc-plan.md` "Run 8 record".

**Essay 54 updated with KSC run 8** (19 Dec 2026; Tom: "yes"): a section "A floor with no size", the close and the
open questions; README row and `essays.html` card `e54` follow.

**KSC run 9 planned** (19 Dec 2026; Tom: "yes"). `plans/ksc-plan.md` "Run 9 plan": run 8's gears from 64 starts across
an octave; what each keeps of its start (exact periodicity, record, the zoom as a move of the start); predicted values
from `runs/ksc/pred9.py` (`pred9.txt`), committed before the exact run; predictions W1 to W5.

**KSC run 9** (19 Dec 2026; Tom: "yes"). `runs/ksc/ksc9.py` → `run9.txt`: nothing killed; what a gear keeps of its start;
run 8's reading corrected in `plans/ksc-plan.md`; essay 54 ("What a gear keeps of its start", dated note), its README row
and card, and *Reads and Writes* follow. The gear thread closes.

**SWN planned** (19 Dec 2026; Tom: "yes"). `plans/swn-plan.md`: the cycle on the solar wind (NASA OMNI2 hourly proton
density), the sign rule and KSC's gear against carried means and a day's median, the read's balance A; `runs/swn/swn_common.py`
(data, keepers, statistics; fetches and checks each year's sha256), `band1.py` → `band1.txt` from 2017–2018 only, committed
before 2019 is read. Set `SWN_CACHE` for where the year files go.

**SWN run 1** (19 Dec 2026; Tom: "yes"). `runs/swn/swn1.py` → `run1.txt` (`run1-first.txt` the first output, with an unstated
check folded into P1); nothing killed; runs file §84, record in `plans/swn-plan.md`.

**`papers/reads-and-writes-claims.md`** (23 Dec 2026; Tom: "ai is the audience so they can evaluate and iterate on
it."). The claims of *Reads and Writes* for an evaluator, kept by hand: how to evaluate the paper (four questions: do
the checks reproduce, is each classical claim the classical result, is each claim of its kind, was a "not found" said
before), how to iterate on it, the eight kinds and how each is evaluated, a table of the paper's terms in standard words
(the page's translation; the paper's words stand), and the claims, each a row of seven cells: ID, claim, kind, check or
source, searched, rulings, and place as §N "head". `python3 -I runs/rw-map/build.py --check` fails on a row whose ID
repeats, whose kind is not one of the eight, whose head is not in that section, whose ruling has no SPN entry, or whose
file or saved output is missing. Part I's 102 rows (C0.1 to C6a.16) first; Parts II and III and the Closing added the
same day (Tom: "Claims for Parts II and III"), 126 rows, C7.1 to C16.9 and CL.1 to CL.5, 228 in all; the builder's row
split then learned to keep an escaped \| inside a cell. A change to a claim changes its row in the same pull request.

**`papers/reads-and-writes-state.md`** (23 Dec 2026; Tom: "this paper is for ai iteration. arrange so it's useful for
that purpose."). The paper's state for a session iterating on it, kept by hand: how to begin (CLAUDE.md, this page, the
map, the paper by offset), the eight places a ruling is recorded, where the paper stands (R1698), the premises put in,
the limits recorded, eleven items left for Tom (the six seams of the Part I read-through, three passages marked not
ruled, Sheppard's year, the Closing's "corner" and Parts II and III unread since R1804), and the open questions by
pointer to the Closing.

**`papers/reads-and-writes-map.md`** (23 Dec 2026). Generated by `runs/rw-map/build.py`, never edited: the sections with
their line ranges, every bold and italic paragraph head by line with the rulings, runs, plans and pages it cites, every
place each ruling is used, the runs cited, and the references not opened (28). `python3 -I runs/rw-map/build.py --check`
says whether it is current.

**`runs/rw-map/`** (23 Dec 2026). `build.py` writes the map above. `checks.sh` reruns every check *Reads and Writes*
cites with a saved output, the list read from the paper, in parallel, and prints SAME, DIFF or FAIL for each: 31 of 31
reproduce, about 100 seconds. Needs numpy, scipy and sympy (scipy and sympy were not in the container and were
installed). Not run by it: `runs/vsk/engine-check.mjs` (node, three steps) and the cited scripts with no saved output
(`runs/cnb`, `runs/eng`, `runs/two/two_thumbs.py`). Since the claims page (later the same day): `build.py` also checks
each row of `papers/reads-and-writes-claims.md` and lists each paragraph's claims on the map; `checks.sh` reads the
claims' runs as well as the paper's, and given claim IDs (`bash runs/rw-map/checks.sh C4.7 C6a.3`) reruns only theirs.
43 of 43 then reproduced. Since 26 December 2026 (Tom, asked whether to change it so: "yes") `checks.sh` runs four at a time, the slowest first, and prints each as it ends with its seconds; those not SAME are named again after the count. Started all at once, the 124 there were by then swamped a machine of four cores. 124 of 124 then reproduced there in 561 seconds, one of them, `runs/facings-write/aggregate.py`, taking 470. The same day (Tom, asked whether to speed it up with its output the same: "yes") that one was made to draw its numbers once and keep them for every K tried, where it had drawn them again from the same seed at each try: 21 seconds by itself, its output the same to the byte, and the 124 in 401 seconds, the longest 205, `runs/pair-three-parties/primes.py`. One, `runs/facings-write/check.py`, prints a ratio of two rounding errors, which changes with the number of threads numpy is given, so leave that as it is.

**`plans/assembly-claims.md`** (23 Dec 2026; Tom: "1 than 2", stock-take 4's second recommendation). What the series
claims as its own, on one page: six main assemblies (the frame, the K and N relation spaces, the chain from the single
vantage, the mechanism, the prime share, J), twenty wordings and five small results, each with its classical pieces and
the search behind it, in the paper's own words for depth (not searched, one search, a thin search, repeated searches).
None is a result (R1698); only J has had repeated searches; seven wordings were not searched. Options offered, Tom's
choice: search the chain and the mechanism more deeply, give the K and N separation a search, settle one set of words
and keep new "not found" claims here. No new rule.

**`plans/stock-take-5-dec-2026.md`** (26 Dec 2026; Tom: "yes, write the fifth stock-take"). What the 65 rulings after
R1804 (R1805 to R1869) gained. What is put in is on one page and was tested clause by clause: several premises became
results, by asking K places of every read and so by asking more, and five clauses that had been used unsaid are listed.
That rests on the K note's argument, and what stays if it fails is named. The write's rule needs nothing of the thing's;
nothing in the world does all of it. Still no number and no evidence for the cycle. The cost is §5, from 533 lines to
1,611. Offered, Tom's choice: four lines of work to stop (the search for a thing that does the whole write, the depth of
measured streams, more levels in our own model, WSC), then send the K note, then read §5 whole and cut it. No new rule,
the paper unchanged.

**`plans/stock-take-4-dec-2026.md`** (23 Dec 2026; Tom: "Stock take", of two options Claude offered). The fourth
stock-take: what the 106 rulings after R1698 (R1699 to R1804) gained, sorted as the third was. Nothing offered as
evidence for the cycle, R1698 kept; the premises fewer and named; the limits catalogued; candidate assemblies not found
in searches. Costs: the pace (corrections within hours), the renames, Part I's weight (§6a about 340 lines), 20
references not opened, no single page of assembly claims. Next steps offered, Tom's choice: read Part I through, then
one page of the assembly claims. No new rule.

**`plans/stock-take-3-dec-2026.md`** (19 Dec 2026; Tom: "are we making progress on the read write hypothesis", then "yes").
The third stock-take: every claim of the read–write hypothesis sorted by what could show it false (identities,
reproductions, measured kills, claims the classical account does not make), from the runs file §73 to §84 and SPN. Its
assessment: as stated, no measurement can refute the hypothesis, since its tick and K are free and its weight a premise;
three ways on are offered for Tom to choose. SPN "Stock-take 3".

**R1698 recorded** (19 Dec 2026; Tom: "proceed with your recommendation"). The stock-take's third way: the cycle stated
as a complete π-free reformulation that predicts nothing of its own, in *Reads and Writes* §16 ("The hypothesis's own
claims"), the physics paper §13.5 and the stock-take's "The ruling"; a standing rule in CLAUDE.md. No new run on the
hypothesis until a claim commits to a number the classical account does not give (that stop lifted 25 Dec 2026, R1864).

**Part I in line with R1698** (19 Dec 2026; Tom: "yes"). *Reads and Writes*' opening, §4 and §5 say where the hypothesis
stands: a reformulation predicting nothing of its own, K named before no data, the tick bounded and fixed by nothing. SPN
"Part I in line with R1698".

**Essays in line with R1698** (20 Dec 2026; Tom: "yes"). Essays 42 and 49 to 56 end with a dated note under R1698, and
`papers/essays/README.md` gains "Where the cycle stands". Bodies unchanged. SPN "Essays in line with R1698".

**Essays README intro** (20 Dec 2026; Tom: "yes."). The count (56), the source-of-truth path (`../reads-and-writes.md`),
the "In physics" count (fifteen of the first nineteen) and the DHV's gloss (no "blueprint", R1096) brought up to date.
SPN "Essays README intro brought up to date".

**R1703 recorded** (20 Dec 2026; Tom: "maybe it's better  stated that a single vantage inherently forces this", then
"yes"). The selected point is forced by the single vantage (one hemisphere, no size, K slots), never by a thing's
capacity; R1702's package is what a single vantage is; in the double vantage the point is declared (V = H). A standing
rule in CLAUDE.md, the R1701, R1702, R1631 and R1677 lines brought to it; *Reads and Writes* §3 and §7 likewise. No
number, no essay changed. SPN "R1703".
