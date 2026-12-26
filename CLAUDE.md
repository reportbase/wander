# wander: notes for Claude

A world of solids you fly through, with a "lab" of experiments comparing what a
reader can recover from arriving signals against known physics. Two pages and the
world they share, served by GitHub Pages at https://reportbase.github.io/wander/. The owner works through
Claude Code: changes go on a branch, as a PR. **Merge it when the edits are done** (6 Dec 2026, Tom: "auto merge from now
on"): open the PR and squash-merge it without asking, then say what was merged and what was and was not checked.
Merging to `main` publishes.

## Where things are

| Working on | Read |
| --- | --- |
| a page, a run, a plan or a paper: what it is, its params and hook, and the dated rulings behind it (R-entries) | `docs/files.md` |
| anything written: a standing rule in full (this file has a line or two of each) | `docs/rules.md` |
| what the smoke test checks, part by part | `docs/tests.md` |
| the rulings in full, with Tom's words | `papers/serial-parallel-nowhere.md` (SPN), Appendix A and the R-list |
| *Reads and Writes*: where it stands, what it rests on, what is left, how to record a ruling in it; then its map | `papers/reads-and-writes-state.md`, then `papers/reads-and-writes-map.md` |
| *Reads and Writes* to evaluate: its claims by kind and check, its terms in standard words | `papers/reads-and-writes-claims.md` |
| what only Tom can get or ask for (books, papers behind a login, people to write to); add a line when blocked on one | `plans/to-do.md` |

**Reads and Writes is for AI iteration** (23 Dec 2026, Tom: "this paper is for ai iteration. arrange so it's useful for
that purpose."; "ai is the audience so they can evaluate and iterate on it."): its reader is an AI model that evaluates
it or iterates on it. A pull request that changes `papers/reads-and-writes.md` also brings
`papers/reads-and-writes-state.md` up to date where it moves a premise, a limit or an item left for Tom, changes the row
of `papers/reads-and-writes-claims.md` for any claim it adds or changes, regenerates the map (`python3 -I
runs/rw-map/build.py`, which also checks the claim rows), and, where it touches a check, runs `runs/rw-map/checks.sh`.
Read the paper by section from the map, never whole.

When a change adds something a later session needs, put its account in `docs/files.md` under its file, dated, in the voice
those have, and the ruling in SPN; a new standing rule also goes in `docs/rules.md` in full and in this file in a line or
two.

## Files
Since 6 Oct 2026 (Tom's choice) the site is three files, no build step. Since 13 Oct things may load from outside (Tom:
"things can be loaded from outside"): Google Fonts, and three.js from the jsDelivr CDN for `sphere-cube.html`:
**Wander is for physics moving forward** (5 Dec 2026, Tom: "Wander is for physics moving forward."): new work here is physics,
tested on measured data or exact mathematics; pages and engine work only where they serve a physics test.
**No games in wander** (5 Dec 2026, Tom: "I never want games in wander"): a new game goes in the games repo
(`reportbase/games`), never here. Domino chains (`play-chain.html`, built here the same day) was taken out; the older
`play-*.html` gameplay sketches predate the rule and stay until Tom says otherwise.

In brief (each in full in `docs/files.md`):
- `world.js`: **Wander's world, shared by both pages**
- `index.html`
- `labs.html`: **the lab, and the file to edit for any lab.**
- `res/`
- `sweep.html`: **the sweep device**
- `dial.html`: **the H dial**
- `sphere.html`: **the sphere**
- `facing.html`: **the facing**
- `levels.html`: **the levels**
- `walk.html`: **the walk**
- `mountain.html`: **the mountain and the thumb**
- `approach.html`: **walking to the mountain**
- `shv.html`: **one vantage**
- `crosshairs.html`: **crosshairs in a field**
- `heat-cube.html`: **a cube of heat**
- `thumb-sphere.html`: **the sphere and the Cauchy**
- `cube-atmosphere.html`: **the payload cube and the hemisphere**
- `uncompressed.html`: **the Cauchy, uncompressed**
- `euler.html`: **Euler's plane**
- `two-points.html`: **two points, turned**
- `dial-bridge.html`: **a bridge behind the dial**
- `ring.html`: **a ring of slopes**
- `flashlight.html`: **the flashlight** (the 2D Cauchy, a beam moved with a finger)
- `flashlight-browse.html`: **browsing by flashlight** (an endless 2D array read K of N, equal-area in the 2D Cauchy)
- `sky-browse.html`: **the sky around a star** (Gaia DR3 about Alcyone, browsed by flashlight; data `res/sky-stars.bin`, fetched by `runs/sky/fetch.py`)
- `separate.html`: **two lines apart**
- `simplify.html`: **one standpoint, simpler**
- `gravity-ring.html`: **fingers browsing gravity**
- `look-pull.html`: **a look and a pull**
- `conic-exchange.html`: **the conics' exchange**
- `notation.html`: **only a name**
- `two-pegs.html`: **two pegs**
- `three-kinds.html`: **three kinds**
- `faces.html`: **two faces on H**
- `read.html`: **the read, geometry only**
- `cauchy-map.html`: **the Cauchy map**
- `plane-thumbs.html`: **two thumbs in the plane**
- `zoom.html`: **H is a zoom**
- `parallax.html`: **parallax from the corner**
- `sphere-cube.html`: **the sphere in the cube**
- `wedge.html`: **the wedge**
- `wedge-browse.html`: **browsing the wedge**
- `paths.html`: **one sweep, three paths**
- `h-limits.html`: **what is H?**
- `h-chain.html`: **the chain from H**
- `two-readers.html`, `pinhole.html`, `write.html`: **reading and writing**
- `room.html`: **the room**
- `room-walk.html`: **walking the room**
- `room-ratios.html`: **the room in ratios**
- `one-read.html`, `sweep-zero.html`, `writer-readers.html`, `theorem6.html`: **visuals of the math**
- `array-sweeps.html`: **arrays on the sweeps**
- `grassmannian.html`: **planes of directions**
- `online-corner.html`, `dynamic-array.html`: **online decisions**
- `focus.html`: **the focus is the corner**
- `fpv.html`: **the crosshair is the corner**
- `fpv-game.html`: **friend or foe**
- `slide-rule.html`: **the reader is a slide rule**
- `plane-sphere.html`: **why the plane is special**
- `epicycles.html`: **circles and standpoints**
- `head-turn.html`: **turning the head**
- `recover.html`: **recovering a body**
- `moon.html`: **one moon**
- `from-home.html`: **the face from home**
- `depth.html`: **the floor's depth**
- `boost-sky.html`: **sampling a boosted sky**
- `payload-free.html`: **the payload doesn't matter**
- `payload-free-3d.html`: **the payload doesn't matter, in 3D**
- `star-field.html`: **an infinite star field**
- `star-field-3d.html`: **an infinite star field, in 3D**
- `star-dial.html`: **browsing the stars**
- `blueprint.html`: **one blueprint, three vantages**
- `blueprint-3d.html`: **one blueprint in 3D**
- `writer-box.html`: **the writer's box**
- `glass-box.html`: **the stained-glass box**
- `central-reader.html`: **the central reader**
- `ground.html`: **one's own height**
- `pool.html`: **pool from inside**
- `pool-infinite.html`: **the infinite table**
- `pool-cycle.html`: **the read–write cycle, on the pool table** (the engine's contacts as cycles, R1620)
- `browse-cycle.html`: **the read–write cycle, browsing a stream** (the read a browser of a continuous stream: the whole stream held in K equal-heat slots each act, the play's pick the write, the kept slot's middle the next pivot and the old pivot its picked point; it runs by itself, the write a balance, by two routes to one slot: K − 1 beams tipping at once, or log₂ K reads at K = 2 handed over by ½(s − 1/s); the cycle closed: each write takes the paint over a quarter of the next read about its pivot (KSW run 4; `?mark=slot` the kept span alone), so the next read holds a stream carrying the writes, never a record; that mark is the page's play rule, inhibition of return read as the cycle, never the stage's, R1699)
- `relation-space.html`, `k-capacity.html`, `k-chord.html`: **a relation space, K, and K laid straight** (the three pages of 20 and 21 Dec 2026, made as claude.ai pages and added here; no text on them, the account the paper's)
- `two-toolbars.html`: **two toolbars, an array and a relation space** (23 Dec 2026; the games ring over an array of N, N known, each item exact and what lies past the ends cut, smooth only when N is large next to K; and a bar of K even slots over a relation space, N never asked, the list asked only whether an item is there, every item held, the end slots out to the horizon, lumped slots stacked; one tangent a layout on each, of π/N and of π/2K; no text on it)
- `snap-path.html`: **snapped headings, how fine the parts** (24 Dec 2026; Tom: "are we at the point we're we can put this mechanism to do real work"; "try it in a clean demo"; a path of m segments, each turn snapped to K directions, its last heading read at the heading's K; by the rule, 1.16√m times the heading's K, a fifth missed at every length; the mechanism put to a task; R1809, ruled as a conditional; no text on it)
- `no-end.html`: **a slider with no end** (25 Dec 2026; Tom: "what we can do in the mean time is show  it working in software"; "yes, build the slider with no end"; an amount of any size kept by one place of K at each read, told only against a known A, no largest amount given; the two ways to the next read side by side on one record, R1831, R1836; an ordinary slider beside it; a demonstration, never evidence; no text on it)
- `follow.html`: **home follows a thing** (25 Dec 2026; Tom: "what we can do in the mean time is show  it working in software"; "Build the page"; the write as the first page has it since R1854, running on a thing that rests, moves or is dragged: a place kept, home gone to its middle, the next read's places half as wide as that step (R1857), or as wide, or twice as wide, at which it breaks, a figure trying seventeen widths at once (`plans/claim-demos.md`); beside it the same thing with K held; under each the reads so far and K by doublings; a demonstration, never evidence; no text on it)
- `swing.html`: **the K slots of a swing** (25 Dec 2026; Tom: "Let's draw the k slots that correspond to the swing."; the paper's opening swing, a its height and b its rate, its path cut into K slots from each top to the middle, narrow at a top and wide in the middle, the swing as long in each; the same slots even on a ring beside it; the seat pulled out sets how wide it swings and the ring does not change; under them the single vantage, standing where the swing is, its even spokes met by a straight line, one horizon, the slots swelling as they go out at every K, a larger K only cutting them finer, the view staying put since 26 Dec 2026 (Tom: "the fish eye distortion is always present with the ring"; "yes, fix the swing demo"); or the view moves in as K grows, and they look even because it holds a small piece of the line, a button setting the first K at which the swelling is under a pixel on that screen: never say the stretch falls with K; the places can be cut by the path, by the share or by a wave instead of by the step, with how long the swing is in each and every K from 2 to 32 at once, only the step's level at them all (`plans/claim-demos.md`); with home set to follow the swing, the first page's write, `follow.html`'s read: K then comes from how often it is read, and grows while the seat is held out; a demonstration, never evidence; no text on it)
- `four-edges.html`: **four edges of a ring** (26 Dec 2026; Tom: "you can prove this at any N, by showing the first and last items are joined at any N."; "yes, add the passage and build the demo"; four edges on a straight line, and from them alone the rest laid by the same step (the edges held and the rest laid a record's, never the read's, which has its places at once and never names its edges), out past one end of the line, in at the other, the last landing on the first and the row under it closing into a ring; even steps and doublings never land, an edge moved by hand misses, and even places with the last only called next to the first close with one place unlike the rest; the step worked out from the four, never from the count; `plans/claim-demos.md`, section 16; a demonstration, never evidence; no text on it)
- `two-vantages.html`: **two vantages close a ring** (26 Dec 2026; Tom: "yes, build the side-by-side demo", of §6's "By its curve, or by its coming home"; one ring of 2K places closed twice at once: the dual vantage's circle from three marks and their lengths, its radius the same at every K and its bends filling one whole turn; the single vantage's line, its places kept one at a time (a record of writes: a read shows none of the curve, its ring closed by the join), four kept edges laid so that three are even, the fourth past the even place by less the larger K is, and the last landing on the first all the same; a glass that grows as K² keeps that little in sight; with the curve taken away neither comes home; never say K makes the curve nothing, nor that the swelling falls with K; `plans/claim-demos.md`, section 17; a demonstration, never evidence; no text on it)
- `all-round.html`: **all the way round** (26 Dec 2026; Tom: "can you create a 360 degree drawing that  shows  the beginning and ends of the drawing connecting and let the viewer pan the full 360. ... derive the k based on no fish eye distortion."; §6's "The swelling added round", C6.8; a drawing round the viewer, a third seen at a time, its two ends meeting in the moon; the drawing the same at every K (Tom, the same day: "the play is unchanged by the read, and should not be distorted."; "yes, fix all the way round"), and under it 4K flat places, K to a quarter turn, which alone have the fisheye: across one flat look, in each place, or added round as a lap at the join; K found as the first at which all of it, right round, is under one pixel of the screen, the pixel put in; a button puts another drawing on it and the stage does not change (Tom, the same day: "just as a button to show different drawings or plays."); never say K takes the fisheye out of one flat look, nor that this is the K a thing should have; `plans/claim-demos.md`, section 18; a demonstration, never evidence; no text on it)
- `endless.html`: **a drawing with no ends** (26 Dec 2026; Tom: "what if the drawing was continuous, with no known size.  it's amazing that the same math would apply.    it would still join at infininity."; "yes, build the drawing with no ends"; §5's "The join is the horizon and home at once", C5.7, and "A paint on the stage"; a made-up drawing on a straight line with no end, made as it is come to and never repeating, shown flat and one size all along, the read's swelling in the places under it and never in the drawing (Tom, the same day: "the image itself is distorted.   the play is unchanged by the read, and should not be distorted."); K steps to the horizon, where its far right and far left stand side by side, both the right way up, home again after 2K; the line straight or joined, the least bend making it a ring; no length asked, K found from the screen alone, 18 on a window where the drawing with ends needs 25; buttons change the drawing's size and place along it and no place moves; never say the drawing matches at the join, nor that K takes out the places' widening along the straight line; `plans/claim-demos.md`, section 19; a demonstration, never evidence; no text on it)
- `fisheye.html`: **the fisheye next to home** (26 Dec 2026; Tom: "yes, build the fisheye page"; §3's "K is when the fisheye stops mattering" and §5's "The two ways to K are one", C3.22, C5.66; the whole line, swelling as much at every K, the places next to home looked at closer with home's last step above them, what each outer half has over its inner dark, and every count from 2 up with its fisheye next to home under a line for what is too small to matter; the line home's last step's own, and K goes on doubling for a thing that holds still, or a line that stays put, and K stops; never say relation space gives K by it, nor that the swelling along the line falls; `plans/claim-demos.md`, section 20; a demonstration, never evidence; no text on it)
- `on-its-side.html`: **turned on its side** (25 Dec 2026; Tom, asked of a demo where one name is preferred: "yes"; the visitor's own screen turned on its side, its width a and its height b changing names, and which of the K places it is in both ways: the same counted from the other end with one a as one b, another with one a as two b, R1761; every way to count from ¼ to 4 at ten K, one way alone doing for every shape; `plans/claim-demos.md`, section 14; a demonstration, never evidence; no text on it)
- `handover.html`: **a place laid over the whole** (25 Dec 2026; Tom: "yes, make the handover demo"; the handover by a clock: which place the hour hand is in, that place laid over the whole dial, and the hand in it is the minute hand; any hand can be drawn round; without the stretch, by a move from the last place, one bit more and then nothing, R1836; with the hand going, each dial K times as fast as the last and the finest places out of date first; `plans/claim-demos.md`, section 11; a demonstration, never evidence; no text on it)
- `prime-turn.html`, `count-facings.html`: **which primes turn a quarter; kept reads tell the count** (25 Dec 2026; Tom: "continue making demos for the harder to understand claims and concepts of the papers.", then, asked of these two by name, "yes"; counters on a board turned a quarter round home, landing in their own holes at 5 and never at 7, R1776; six dials on one thing, of which one fewer than its facings can be put where you like, the rest then told, and no one of them telling anything, R1807; each has one part of its claim to take away; `plans/claim-demos.md`; demonstrations, never evidence; no text on them)
- `steps-to-come.html`: **the steps still to come** (25 Dec 2026; Tom: "continue making demos for the harder to understand claims and concepts of the papers."; the quantization loss, which no page showed by itself: the gap between a ring and the straight lines across its places, what is left drawn out again and again, and home's steps not yet taken; each place cut in the middle, or at a third or a tenth, where a read brings less; the fourth in `plans/claim-demos.md`, R1853, R1804; a demonstration, never evidence; no text on it)
- `keep-place.html`, `reads-cross.html`, `many-rings.html`: **three of the harder claims** (25 Dec 2026; Tom: "continue making demos for the harder to understand claims and concepts of the papers."; needles with clicks and without, given the same knocks, R1867; two reads across a triangle of three members, which can miss with none negative and cross in one place counted on both sides of home, the plan's fifth, R1827, R1830; a spin's two ways to stand, whose own bars stay while the phase moves how they stand to each other, R1839, quantum mechanics put in; each has one part of its claim to take away; `plans/claim-demos.md`; demonstrations, never evidence; no text on them)
- `read-back.html`: **draw it, and read it back** (25 Dec 2026; Tom: "yes, build the draw it and read it back demo"; the first of the five in `plans/claim-demos.md`; you draw, two vantages, each the other's home, keep which of their places each point is in, and it is had back from that alone: moved, turned, resized or in a mirror it leaves the same bits, the two moved alone it does not; the length between the two given, one size is left, and given wrong every distance is off by one factor, the shape as it was; a demonstration, never evidence; no text on it)
- `two-swings.html`: **two swings make a swing** (25 Dec 2026; Tom, of the byte page: "this is a really good demo.   we need show the claims of the paper with demos like this."; mixture, the first thing the paper puts in: a share each of two swings a quarter of the way round apart, their sum beside a third swing let go as they stood; it stays on where the pull is in proportion and leaves where it is not; which claims have a page, which can be broken and what is still to make is `plans/claim-demos.md`; a demonstration, never evidence; no text on it)
- `swing-byte.html`: **a byte from a swing** (25 Dec 2026; Tom: "Let's see if this mechanism can create bytes from just rotating the swing"; the same swing touched by nothing, home fixed at the middle, eight reads at K = 2: with each wait set by the place kept all 256 bytes come out, with waits set beforehand 16 of the 256 at best, so the keeping makes the byte and not the going round; a number put in, its eight sweeps drawn beforehand for the swing to follow, a larger one a byte at a time; its pace put in; beside it two measured swings, an arm and a string, their pace told by the crossings just gone and the wrong bits struck through; on the made one home can be dragged off the middle, which breaks the byte until its pace is told by side, and the swing can die down, which breaks part of it again; `plans/swing-byte.md`; a demonstration, never evidence; no text on it)
- `phone-swing.html`: **a phone on strings** (26 Dec 2026; Tom, asked whether to build the page that records their phone swinging: "yes"; `swing-byte.html`'s reads on the visitor's own phone, hung in two loops of string as the seat of a swing: its gyroscope recorded in the browser, bytes read off it as it swings and again from the recording, wrong bits struck through, a file saved and nothing sent; a made phone where there is none; also the instrument of SWB run 7, foretold before any swing, whose script `runs/swb/run7.py` works a recording out as the page does, so change the two together; `plans/swb-plan.md`; a demonstration, never evidence; no text on it)
- `nested-levels.html`: **levels written, K handed down** (23 Dec 2026; Tom: "what if every relation space needs a reader that writes it.  every read is throttled to a k so that j is not distorted more than allowed by the aggregation."; "let's sit on this and try to get clear on the logic chain."; "yes, build the demo"; the same N parts written once and written in levels, each level throttled to the least K that holds it in the level above, or every level made finer until the whole holds; a third panel, found (25 Dec 2026, FKP), every level finding its own K by its own count, each to its own limit or one criterion handed down from the whole's count; a working figure for R1809, ruled 24 Dec 2026 as a conditional, its premise held; no text on it)
- `members.html`, `join.html`, `sieve.html`: **members and the paint, the join, rings along a row** (22 Dec 2026; MEM's pair read under 1 to 8 members, the ring of K places under two paints, its join to cut (25 Dec 2026), the sieve as rings; no text on them, the account the paper's)
- `divider.js`: **one bar and one divider, shared by the relation-space pages** (22 Dec 2026; a place is drawn as a bar cut where the divider stands, a in blue and b in red, a + b = 1; never blue and red mixed, which is no relation; `cut`, `strip`, `band`, `scroll`, the scroll bar, and `nexus` and `pivot`, the gold marks where a = b: gold is the nexus's on these pages)
- `plank.html`: **the thumb, driven** (22 Dec 2026; a plank on a round log, a and b at its ends, gravity rolling the thumb, where it touches, to the place where the two are level, b/(a + b) from a's end at any size; no step rule; beside it the ring of K counted in the thumb (R1757), which stands still with the thumb half way round while the slots' edges move on the plank; a second driver, two gases pushing a wall along a sealed tube, with the read untouched; a second pair, c and d, with a thumb and a driver of its own, its thumb marked on the first thumb's ring with the slot it falls in, which at rest is that of (d/c)/(b/a); what acts on a pair can act twice as hard on one of the two (25 Dec 2026), and the thumb then rests off the gold; R1755, R1756, R1758; no text on it, the account the paper's §5a)
- `any-centre.html`: **any centre** (22 Dec 2026; the read by itself, R1751: a ring, the density by distance from the centre, and the K slots counted even; the centre moved anywhere and the peak with it; the two buckets' rule, which has no peak; one place given more of the weight (25 Dec 2026), and the peak then stops half way back to it; no text on it, the account the paper's §3)
- `reels.html`: **two reels** (22 Dec 2026; a step out and a step in, one step seen from its two ends, neither a read nor a write, R1751; the second ring's figure the first's with the breath run backward, essay 61; no text on it)
- `apex.html`, `compare.html`, `tipping.html`: **one apex, two rings compared, which way it tips** (22 Dec 2026; R1731's one place the exchange leaves, parallax as pointers compared (R1708), a strength told by tipping (R1709), the names to swap and one a to count as two b (25 Dec 2026); no text on them, the account the paper's)
- `read-write.html`: **the read–write cycle, running** (a stream through the cycle: K equal-heat slots, the write kept and the pivot moved, against the carried mean, a log filter and the exact median)
- `byte-synthesis.html`: **a byte from eight reads** (BYS: parallax moves the pivot, the handover the paint; one byte)
- `ttc.html`: **two engines, one push** (TTC's runs as a page: the pool engine against a DHV referee on the tilt table)
- `thin.html`, `ladder.html`, `sky.html`: **the physics correspondence**
- `play-points.html`, `play-resolve.html`, `play-ladder.html`, `play-sky.html`: **gameplay sketches**
- `play-marbles.html`: **a bowl of marbles**
- `flight.html`: **the corner in flight**
- `pool-engine.js`: **the pool engine, shared with the games page**
- `swarm-engine.js`: **the swarm engine, shared with the games page** (Shepherd; VSK's flock held as pairs)
- `demos.html`: **the list of pages**, the demos of *Reads and Writes* first and in the order of its claims (25 Dec 2026; Tom: "yes, put the demos in order by claim"); a new demo's card goes under the claim it shows, and its row in the list at the top opens it working and, where it can be, broken
- `essays.html`: **the essays' own page**
- `papers/`: **the master copies of the owner's papers**
- `runs/`: **every test's scripts and outputs, one folder a code**
- `plans/`

## Standing rules for new writing
Each rule here is a line or two: what holds, what to say and what never to say. **Its full text is in `docs/rules.md`**,
in the same groups and order, with Tom's words, the checks, what is put in and what is open. Read the full text of the
rules a piece of work touches before writing on them (`grep -n R1234 docs/rules.md`); where a short line and the full
text differ, the full text stands. (24 Dec 2026, Tom: "yes, shorten the rules file".) Where two rules conflict, the later
ruling stands. A new rule goes at the top of its group in both files: here in a line or two (about 350 characters), there
in full. The short lines use the current words; a line kept from before 20 Dec 2026 has h, v, H, V, "heat" and "sweep".

### The sweep, the read and Ω
- Each threshold gives one K, the least whose places pass for continuous. A thing may keep a larger one: what holds it there is not the threshold, and where it could keep any of several its past says which. Never say a thing must have the least, nor that the threshold keeps a larger one. (R1883, on R1876, R1812)
- After a write home goes to the middle of the place that was kept, and the gap from the old home to the new is home's step, never the thumb, which does not say where home goes. Only by the handover, which is put in, does the old nexus become an end of the next read. (R1882, changing a clause of R1822)
- A read lays K places from home to the horizon, all at once, and by them holds the whole; the density map is the weight they share. Say "laid on the map", never "the read is the map". (R1881, changing R1540)
- Which end is home comes with the orientation, and no chart chooses it: a chart chooses only which end is written as 0. In the ratio's chart the density is greatest there, and that does not make it home; on the chord the two ends weigh the same. The exchange swaps how the ends are written and moves no home. (R1880, correcting R1648)
- That there is a count K is put in, and what lies across is one of the places. The composition adds that nothing between one whole K and the next will do: up to a mirror, the only maps that keep it and make no jump are the K-folds, K whole. Say "allows", never "forces"; the whole numbers are used in saying it and do not come out of it. (R1879, on R1796, R1834)
- The Cauchy is the read's mechanism, said as a weight: the ratio, the join, the K places, the steps, the nexus and what lies across come with it, all together and none first. Pulled out, as a curve on a line with two ends, no step leaves it as it was. Never say the cycle or the K places make the map the Cauchy: it "comes with" them. Say the read's, not the cycle's; nothing put in is saved. (R1878, extending R1702)
- There is no tick in this framing: what is read is continuous (put in), a read is one act and takes no time, and nothing sets reads an even time apart. What looks like a smallest step is K's places, the fisheye next to home below the paint's threshold. Never say the world has no tick: finer steps would show in nothing. Never call K, a place or a read a tick. What gets small is the fisheye, never the threshold. The one way to a number of the cycle's own is a K named before its data. (R1877, on R1788, R1843, R1876)
- K is the first count at which the fisheye next to home is below the paint's threshold: from there on, discrete or continuous makes no difference in the paint. The fisheye falls at every step of K and is never nothing, so each threshold gives one K and with none there is none. First and last join at every K, so never give the joining as a reason for a K. Say "count", never "size"; of a found K only. (R1876, on R1870, R1875)
- K must be found: a read's places are discrete, what it reads is continuous, and at no K is the difference nothing, so they pass for continuous only where it is too small to matter, which relation space does not say. That it must be found follows from the stage, how is the paint's. Say "pass for", never "are"; say it of one read. A handed count is not found, and its steps may show. (R1875, on R1707, R1811, R1874)
- How K is found is the paint's concern: the stage says what a read of K places holds and misses, at every K, and nothing of which K a read has or how it came by it. Home's last step, holds and misses, and a count handed over are all the paint's ways to a K, and which of them a thing follows is not relation space's to say. How the fisheye next to home falls with K is the stage's, where it stops mattering the paint's. (R1874, on R1796, R1810, R1870, R1871)
- The squeeze completes the stage: on a line equal steps never reach the horizon, and squeezed, however lightly, they do and come home. It is not added; it comes with K places that end at what lies across, and its strength is only the scale. The play is not changed. The stage's squeeze is even everywhere, so an uneven one is the play's. Never call it a force or gravity: what it may be in the world is left open. (R1873, on R1824, R1870)
- A read holds its K places at once and leaves only which was kept: it steps, counts and compares nothing, names no edge and shows none of the curve. Places laid on a line, edges held, going on by a step, counting or adding round, coming home and the join's crossings are a record's, places kept. Say "kept places tell" of these, never "a read tells". (R1872, on R1643, R1796, R1814)
- The two ways to K are one rule: places no wider than home's last step are places whose fisheye next to home is no more than that step's own. So in a cycle home's last step says what is too small to matter, an eighth of its square for a small step; a line that stays put is a most to K. Never say relation space gives K by it, nor that a premise is saved. (R1871, on R1870, R1862)
- Relation space does not give K. K is the first count at which the fisheye, in the place next to home, is too small to matter; how it falls with K is relation space's, the scale and what matters are physics'. Say "next to home" every time: toward the horizon no K makes it small, and the swelling along the line never falls with K. Say it of a read's K, never of a count already in a law. (R1870, on R1661, R1796, R1810)
- The quantization loss is the steps home has not yet taken: what a read of K holds is the product of cos² of every step still to come as its place is halved, one whole bit a step, each bringing about a quarter of the last. It is how wide the gap is between discrete and continuous; the cycle goes across it. Say it of a sharp read and a thing that holds still; the mathematics is Viète's and Kac's. (R1853, on R1804)
- Two clauses of the K places are put in for the Cauchy: the steps take what lies across on one read to what lies across on the read it goes to (never "moves carry a read's places along"), and places alike weigh alike. Without the first, steps can stretch a read and no weight is kept; without the second there is no density. Never say the Cauchy comes from K places alone. (R1850, on R1830, R1842)
- That the places of three members are a surface is a result, not put in: it comes out of one number to a read and of how reads cross, any two near two that cross crossing near by. Without that last part there can be a fourth member, and no read is changed. Say it with what follows, never among the things put in; it is classical (Löwen 1983), never ours. (R1844)
- With a third possible, that moves carry a read's places along is not needed for the ordinary relation space: reads that close, each with a move that keeps it and leaves none of its places where it was, are enough. The carrying gives the turns and the Cauchy. Say "argued", and that it leans on Salzmann's list; the first page keeps its words. (R1842)
- With a third possible, any count of 3 or more places right round every read, odd or even, gives the ordinary relation space and the Cauchy. The even count makes the place across one of the read's own, so a read can leave a bit and K is whole. A pair alone still needs it. Say "argued"; the first page keeps its words. (R1841)
- That any two places have a read between them is put in: a torus with reads in three directions has all the rest, and no mixture. It is enough to say it of near places, the K places closing every read and no two places having more than one. Say a clause made smaller, never saved, and "argued"; the first page keeps its plain words. (R1840)
- With a third, the side of home each member stands on counts because the K places alike give it: say it with what follows, never among the things put in. (R1838, on R1827)
- One number tells how a and b stand (crossing makes it b/a, R1829): put in, inside the first of the four things. With it the K steps close a read into a ring, so never put the ring in as well. K of 2 or more gives the one number only for reads taken to close up and need finitely many. Where two are needed, as for quantum amplitudes, the whole is not a relation space of this kind. (R1837)
- The whole numbers use nothing the first page's four things do not: the mark is home, same or different is the read's, and k's ring lies inside n's exactly where k divides n. *Again* is used in saying the four and is not derived: never say the whole numbers follow from them. A record can be a row where it keeps what its places leave together; that only a record can is not shown. (R1834)
- The read rests on two things: a third is possible, and on every read, from any home, K places of its own hold it whole, K steps ending at what lies across and K more coming home. One naming: a, b and c each across from the others. One place across and no member preferred come out. Say the clause went into the K places, never that it was saved; say "argued". (R1830)
- That crossing names the ratios need not be put in: reads join and cross without a jump, on each read every place has another across from it, never itself, and the moves carry that along (name this as put in). The theorem is Salzmann's (1975); the argument up to it is "argued", never "proved". Never say centres piling up give small moves by themselves. (R1829)
- On each read every place has one other across from it, each across from the other, without a jump: a result since R1830, and enough by itself where the K places are not asked of every read. That what lies across is itself a relation space, and that reads cross, come out. Say a clause made smaller, never a premise saved; never call the whole proved. (R1828)
- How much there is of a, b or c is never negative. Never say that of every place of three members: there a negative part says which side of home the place stands on and nothing more, and the triangle with none negative is one of four. Say "any two reads, each carried on until it comes home, cross in one place". (R1827)
- Say the moves take reads to reads and make no jump, not that they keep nearness: with no member preferred, nearness then comes out. A swap of one premise for another, not a saving. Moves that keep only the weight are not enough: "alike in weight" is never "alike". (R1826)
- That no place is preferred is a result, not put in: it holds where every read between the members has its K places alike by a move that takes reads to reads. That no member is preferred, put in here, is itself a result since R1830. (R1824)
- The thumb is the gap from the pivot to the picked point, the read's unit; laid from home it ends at the nexus. Never call the thumb itself the median or the corner. (R1822, changing R1677; its clause on the gap a write leaves changed by R1882)
- One read of K slots leaves log₂ K bits, one bit at K = 2; log₂ K reads at K = 2 give the same slot. Say "leaves which of its K places was kept"; never "one read, one bit" without K = 2. (R1821, changing R1660)
- A third possible and K places on every read (R1830) give mixture, the change of names and the Cauchy; for a pair alone the first is the same premise as mixture with the change of names. Never say a premise was saved, nor "from nothing". A swing's own rule is its play, not the read's. (R1819; "no place is preferred" is R1824's result)
- For a fine read the least that can be missed is π²/(12K²), and the Cauchy is the law that has it, alone but for a thumb and a power. Say "a fine read" every time; never that the Cauchy is there because it misses least, that anything seeks it, or that it is evidence about the world. (R1818)
- A facing is bookkeeping: a read has home and what lies across, and nothing else. How many facings there are and what they total are kept reads'; how they are packaged is in the key. The thumb is 1 because a and b have no size and neither is preferred: never say facings force or fix it. (R1817)
- A read is taken from home; the chord is what is read, not where it is read from. Never say a read is taken from the chord or from the whole relation space. (R1815)
- One read of K slots holds the whole relation space, home to the horizon. The pages' two looks, half each, are the drawing's: never say a read holds half, or that the whole takes two reads. (R1813)
- Point and band are one thing: a found K is a band to a wait too short and a point to a longer one. Say which closed a band, the wait or the ends; never say which a thing will be without its n, p and wait, nor that going back and forth shows no count between the ends. (R1812)
- A K is handed where it is a whole number already in the law, found where it is what one amount is to another with something against it on both sides; a count can also be drawn by chance. Sort by what the count is, never by whether it moved; never say these are all there are, or that the rule foretells. (R1811)
- Geometry makes no test: it fixes the quantization loss and cannot say it is too much or enough; the K at which a thing holds is that thing's. That it differs widely between systems is "expected" or "held". Never say each system finds its own K, nor support a criterion by the thumb's 1. A measured stream's spells are found by test, stream by stream (the wind's speed; the humidity's own level): never name them beforehand. A measured stream's depth is set by the stream or by how long the cycle has written, whichever binds: never call a depth the record set the stream's. A swing's depth is set by its range against the cycle's own time to win back a level: reading it more often moves the writing's limit and the depth. A depth is the stream's and the rate's together: never name one without the rate it was read at. A walk read by this cycle steps 0.6 to 1.0 a tenth of the rate from one step set to the next: never measure a stream's step against one walk's. A depth over a span with a storm in it carries the storm as long as the cycle's climb back lasts, longer at a slower rate: never give a step with the rate over such a span as the stream's alone. (R1810)
- If a thing is written in levels (that things are is held, not ruled), a cycle finds the K its writes need from its own count: m parts need about √m times the whole's K, their writes' errors independent. K flows up, the criterion down. Never say things do this, that the nest derives its criterion, or that the K found is the thing's; never use the word "judge". (R1809)
- Kept reads from one home are not an aggregate: their lumping averages, and no loss piles up. Telling the count of facings costs √n, at a level that is the comparer's criterion: always name it. (R1808)
- Any assembly of facings is one relation to a read. Kept reads tell the count, n facings after at least n reads; none tells the packaging, which is in the key. Say "not in a read", never "hard to see". That a read cannot tell the parts is known from outside, never the series' discovery: new only as a framing. (R1807)
- Say "new" of a framing, an assembly, a derivation or a small result not found on a named search, giving the search's depth; a number is new only when its prediction was written first and met, and none is so far. (R1806)
- A K named before its data is the series' own prediction only when two routes meet it that physics does not already tie and whose tie hangs on no criterion. None is known; never say "named before its data" alone. (R1805)
- The quantization loss, 1 − sinc²(π/2K), is what a read of K even slots misses: greatest at K = 2 (0.189), falling as π²/(12K²). It is noticed only against a finer read: never say anything judges or decides it. An aggregate of m lumped parts holds only if they are read about √m finer, their errors independent, which is physics' question. (R1804)
- Any K works, and a relation has no size: the series names no K and no smallest size. The least a relation space has is a slot, a count; a minimum size is an amount physics inserts, never said wrong. ħ and the Planck length stay out of the paper. (R1803)
- K's two routes check consistency: never call their agreement a prediction or evidence for the stage. The law tying them is physics' own, and where their constants differ it is by the criterion. Plan no K run until a tie is named that physics lacks and that hangs on no criterion. (R1802)
- Relation space says nothing of whether K is small or large; where K falls for a thing is physics'. Never call a small K unlikely as geometry's, nor rare among the simplest things. (R1801)
- The primes changed no premise: say what the premises were "seen to hold", never that the primes added, forced or moved one. Agreement with number theory is about the mathematics, never evidence about the world. (R1800)
- The turns count every law that commutes; one that does not is told by no ring, and asks how a prime is a norm. Say "a ring tells" of the first; never tie this to three members' relations not commuting; name Langlands only as classical and open, the series adding nothing to it. (R1799)
- The sign of a relation, (a, b) against (−a, −b), is the record's, two crossings of the join: never say a read or the stage holds it. Keep spin and the belt trick out of the paper. (R1798)
- With three members every prime splits, an odd p in p + 1 ways. Say "a split prime is a turn of the directions", and that a read telling it apart is not shown. (R1797)
- Nothing in the premises or the primes picks K: it is the thing's. The slot is told by signs at every K; never say a read names its edges. Record the limit and add no machinery. (R1796)
- Packaging adds and the cycle multiplies: a read of K₁, then one of K₂ inside its kept slot, is a read of K₁K₂, and in no order only where the parts share no factor. "In no order" means across acts, never at once; never say the primes split a package of members. (R1795)
- Three is the one count of members at which the renaming is a turn and the turns are relations. This says why three in the series, never why space has three dimensions. (R1794)
- At eight the half points cannot be had without preferring a member, so the premises "forbid" them. The count of seven orders is classical. (R1793)
- Relations that compose keeping their norm have 1, 2, 4 or 8 parts and no other. The half points at eight are a gap, not given by the premises, recorded and not closed. (R1792)
- With three members the renaming a → b → c is the turn (½; ½, ½, ½), and with it turns factor one way. It is a turn only from three members on; that its norm is 1 is the series' reading of "none preferred". (R1791)
- What a relation space needs to count a prime is that prime's turns. Say "counted", never "made" or "created"; only the quadratic laws were checked. (R1790)
- 3 needs a turn the line does not have and is counted at the prime: a limit of the line. Never offer the sixth turn as the series' own. (R1789)
- A record tells the order of its acts and nothing of how they are spaced. A tick is two declarations, that the acts are even and how long each is: say which is meant, never "one free number". Never say a record leaves only a start and a pace without naming the law put in. (R1788)
- The thumb's square class sets how many exact points there are: four for a fraction, six for √3 times a fraction, two for any other. Never offer the six-point stage as one the series has. (R1787)
- There are four exact points, home, the nexus, the horizon and the nexus mirrored: "an exact point is a ratio that relating by itself brings home". (R1785)
- No record tells where the whole stands, how it is turned, its size or which of a mirror's two it is: seven numbers and a bit in space. Nor does it tell anything without its key (K, the rule for the place across, which thing is which), which is not shown complete. (R1784)
- Nothing in relation space sets which place lies across next, and no record tells what did, so the rule is kept with the record. Never say the kept slot, the stage or the closure sets it. (R1783)
- At the prime 2 the orientation has nothing to hold, −1 being 1. At a prime say "turn against mirror". Never carry this to K = 2, which keeps its orientation, home being marked. (R1782)
- 2 comes from the nexus because at 2 every relation is its own mirror: 2 is one relation twice, and enters a norm in lowest terms once at most. (R1781)
- One act is one read, and that read has all of K. Never say K is shared or split among a vantage's reads: they are taken in turn, an act each. (R1780)
- 2 is a square at p = 8k ± 1, where the p-fold carries the eighth turn to itself or back. Say "doubling" for the lemma's count, never "the handover". (R1779)
- The nexus is the eighth turn and the stage's middle, said as one fact, and its norm is the prime 2. (R1778)
- The quarter turn at a prime is the horizon: the prime ratio is the horizon seen from its prime. The quarter turn is a relation's and not a ratio's; on ratios the horizon is a half turn. (R1777)
- 3, 7, 11, … have no prime ratio because their ring of turnings holds no quarter turn. A thumb of t splits the same primes as the thumb 1, those 4k + 1, said of p dividing some a² + t², never of p = a² + t²b². (R1776)
- A prime ratio is one relation that is not two composed, and its prime is that relation held against its own mirror, a² + b². Never say the relation makes the primes, or where primes are made; cite Eckert 1984 and Tan 1996. (R1775)
- What tells two reads how they face is how a paint leans, the world's and the play's, never the stage's; a paint the same as its mirror tells nothing. The weak interaction stays out of the paper. (R1773)
- A read in space is home and one place across; the hemisphere is the reads toward every place across, taken together, never averaged. Never call its density a read's, say "one vantage, one read" of space, or say one read gives a direction (it takes two). (R1772)
- A read's orientation by itself is no fact; how orientations stand to each other is, by something in common. Never say a read has one of its own to be found, nor that the stage, the paint or the write gives one. (R1771)
- Nothing in a cycle gives a read its orientation or changes it; only a mirror turns it round. Say "the write moves home", never that it turns the read round. (R1770)
- The nexus is where relation space and the physical world meet: found with no choice made, and by a balance with no size known. It carries a ratio, never a length; say it is the one a balance can settle on, never the only place left unmoved. (R1765)
- A read is always one relation, home and what lies across, however many facings there are. The number is the shape's, held whole: say "no one read" can tell it, never that no reads can, since many kept may. (R1764)
- Packaging is only a way of writing: the members inside always count, and a package counts as one only from outside. Never call how it counts a choice of the read's or of relation space's. (R1763)
- Any relation space can be packaged as relations of two, nested, with nothing lost. Say which count is meant, members or packages; never that the round sphere is a nest of packages each counted as one. (R1762)
- The thumb is 1 as a ratio, for a pair by itself, since renaming a and b turns a thumb of t into 1/t; only amounts move it, and it is never a length. (R1761; its reason is said without facings since R1817)
- Relations that close fix the product of their thumbs at 1, so one thumb shared by all is 1. Never say closing alone makes it 1: 2, 3 and 1/6 close too. (R1760)
- Two pairs can be read against each other with "no size, no unit and no driver in common". Never "nothing in common": which member is home has to be matched. (R1759)
- The mechanism tells nothing of a and b by itself: a share is told in slots only against another share. Never claim the driving to level as ours (the tracking resolver converter has it), nor say that converter has the read's ring. (R1758)
- The thumb is the read's unit, not its centre, which is home: say the read is counted in the thumb, never that it stands about the thumb or that its peak follows it. (R1757)
- The whole assembly is one mechanism: any two continuous things that something acts on alike, tied so that a + b = 1. Say what acts on both and what ties them; never tie it to gravity; name the tracking resolver converter with it. (R1756)
- The read forces a thumb, and something outside it, such as gravity, drives the thumb to where the two are level, with no size known. Never say every thumb is driven so, nor that it must be gravity; friction, no slipping and a weightless plank are put in. (R1755)
- Bringing two streams together makes a new nexus, which neither had and their medians do not give. Say of which two parts a nexus is; a stream's median stays the paint's. A cycle on their share holds it deeper than either against a fixed unit as far as the two move together: never say a relation is steadier than its parts in general. (R1754)
- The nexus is a balance: two streams of unknown size are level only where a = b. Say what acts on both alike; gravity is one play among others. (R1753)
- The read is the same on any two continuous things held to a + b = 1, a natural relation space or a made one. The nexus is where a and b are equal, known with no density and no paint: never define it by the peak, whose place is the centre. (R1752)
- The read can be understood by itself, with no idea of the paint: densest at its centre and read evenly, for the Cauchy one fact seen two ways. Keep the write out; a read is not its inverse. Name what is put in (the linear rule, a finite capacity). Never say the turn alone "reaches every way of standing" or "fixes no end" without counting negative shares or naming the peak. (R1751)
- A facing is a member; the direction faced is the orientation, and it gives home. "Faces" stays the verb. (R1744)
- The single vantage forces that a point is selected; what it declares is that this point, the nexus, stands for where the thing read lies. Never say it declares the point: that is the dual vantage's. (R1743)
- A pair is "the same pair with or without a third", and with that the linear rule comes out for two members as for three. Name R1741's conditions; never say the vantage or the capacity forces the rule, that nothing is put in, or that MEM is evidence for it. (R1742)
- With three members the linear rule comes out of two conditions: any place can be home and any across, and a read is every mixture of its home and what lies across. Name both; never say the vantage or the capacity forces it. (R1741, correcting R1740)
- A read's pair is a home, which the orientation gives, and what lies across it; the stage prefers neither. Never say a facing, the stage, the closure, the paint or the play gives the pair. (R1739)
- Say "the axis" for the member a closure turns about, the one outside the read's pair; what is faced is the pair's home, inside the read. "Depth" is only a writer's name: say which member it means. (R1738)
- Three members close by turns only about one: say "closed about c", naming the axis, never that three members close into a ring. (R1737)
- The join is home and the horizon at once, so K slots have K edges. Say "the join" for the place, "home" or "the horizon" for the side; "approached" only in the slope chart; "the facing meets the next" only of the circle. (R1736)
- The ring of K pointers, closed by the join, and the circle, closed by a total, are two closures. Say "one apex and the join" of the ring and "two apexes" of the circle, never that the ring has one fixed place; "densest" and "least dense" are the chord's. (R1735, correcting R1734)
- Say "facing" for a member as kept reads count it, and "relation space" for every way relation a and relation b stand (R1817, R1823). Three members are the triangle a + b + c = 1, total π/2, never three quarter turns added; facings laid side by side, π/2 each, are another configuration. (R1733)
- The relation space cannot be put on a circle, which needs two apexes: never write that it lies on one or is closed into one. (R1731)
- A and B are continuous streams, so there is no N in them to know: a count comes only where a stream is cut into parts or writes are kept and counted, and the one count in a read is K. Where a stream comes in parts, as light does, there is an N and the read never asks it. Say the streams' being continuous is the paint's, put in; it takes away the count, not the amount. (R1843, refining R1730)
- N is unknowable to a read (its reason R1843's), so K is not based on N: K is simply the capacity to read. Never write that K is a subset, a part or a fraction of N, or that a read has K/N. (R1730)
- With a relation space no N is needed: a proportion points to N. Never say a read has, knows, reads or needs N, nor that a proportion gives how many things there are. (R1729)
- The relation space is always the same, the ratio b/a through every value; it points to N and is not N. Say "totals" in our own prose, "sums" where quoted. (R1728, correcting R1727)
- a, b and c are one relation space of three; write a, b and c, never z. "More of a is less of b and c" compares two places and is never an act: nothing is added, gained, lost or traded. The cycle is still a pair's. (R1721)
- The single vantage has a relation space (never "is one"), and with the capacity to read the read's geometry follows. Name linear recombination wherever the chain is stated, never "from nothing"; geometry held whole still takes a declaration. (R1719)
- A finite capacity with no size and no N closes into a ring; the whole numbers and, with a map, the Cauchy follow. That the times round are had only as a record is a conjecture. Say "new as an assembly and a derivation, on a thin search", never "from nothing"; cite the classical lemmas; name what is put in (linear recombination; the row and the mark no longer, R1834). (R1716, R1717)
- A strength is told only against another, by which way two tip. Say "told against another" and "share of strength"; never a strength's own value, a strength read or measured, or two strengths a relation space. (R1709)
- Parallax compares pointers: never say it dereferences or looks into what is pointed at. It gives a place in thumbs, never what the thing is nor an amount. Against a moving stream the record "places nearer" than a slot on the fixed grid, by more than depth gives on the model and about what it gives on the wind; never say the record is the write. (R1708)
- The read is a discrete ring of K pointers, and its continuity is the join's. Say "a discrete read on a continuous map", never "a continuous read" or "reads continuously"; "the appearance of continuity", "illusion" only where quoted. (R1707)
- K has the pointers; the Cauchy is the map they are laid on, and creates nothing. Say "the capacity to read", naming no reader. What a write is on the ring is not understood: state nothing of it as settled. (R1706)
- Capacity, thumb and map come as one package, none first: never order them. Say "the discrete meets the stream through a capacity to read", never that a thing reads. (R1702)
- Say "the single vantage forces a selected point", never that it is the point or picks one; the forcing is the vantage's, never a thing's. (R1703)
- Nothing picks a point: a thing faces, and the vantage forces one. "Take any point, pick another" describes the outcome, never an act; the thumb is never a choice or a length the read holds; which slot is kept is the play's. (R1701)
- The Cauchy is a density map against which a read's capacity is calibrated: K slots, each 1/K of the weight, laid from the map and K alone, never from the paint. Name no one who calibrates. (R1700)
- The read–write cycle, as stated, predicts nothing of its own: say so plainly, never that a run supports it over the classical account. Runs on it no longer wait for a number of its own: a run says beforehand what kind it is (an identity, a reproduction, a measure of what is kept or lost) and has a kill the hypothesis could fail, not only a script. (R1698, its stop on runs lifted by R1864)
- A cycle's error is a leftover slope, held in pairs; radians only as the writer's labelled translation, and no arctangent in a read or a write. KSC runs 1 to 3 took the angle route and are marked so. (R1697)
- The Cauchy is the stage, a premise and never a law the data follow. Whatever a measured stream does is paint, so no data settle the weight, and paint tests are reproductions about their plays, never the stage's evidence (`plans/stage-audit.md`). (R1695)
- Geometry is relation space completed: a and b as directions from a point, with sizes, the circle, totals and π. The single vantage has a and b and no A or B; the dual has A and B. Never say a vantage is relation space or geometry. (R1694)
- Relation spaces are rare: one is identified, a and b, anchored, different and composed by the turn. Any two things anchored and turned are a and b itself, never an analogy or a relation space of their own. Buckets, and pairs under a boost or a shear, are not relation spaces; call nothing else one until it is shown (`plans/relation-spaces.md`). (R1692, R1693)
- The relation is curved at every part, so the curve needs no full circle: the circle, its total and π are the curve completed, only where the whole is declared. (R1691)
- The relation itself creates the curve; what has no relation (buckets) is flat. Spacetime read this way is "a way to think about gravity", untested. (R1690)
- Being related is not enough: a relation space's parts are anchored (neither had without the other) and different (not two lots of one stuff). A conserved total does not anchor two pools. Pick a test's data from `plans/relation-spaces.md`. (R1688, R1689)
- The Cauchy's purpose is to cull N into K, how the discrete interfaces with the continuous. Never present it as a law a count tends to or a population's distribution. (R1687)
- The Cauchy is the weight of relations composed, s ⊕ t = (s + t)/(1 − st); relation space alone gives the nexus and no mean. Name the premise, linear recombination; never "derived from nothing". (R1686)
- The relation space is what is read. The claim is about the read, not existence: never say everything that exists has one, nor that nothing exists without one. (R1684)
- The order is relation space, then geometry, then physics. The density, nexus, exchange, K slots and bit are the relation space's, stated in a and b, never "the stage's geometry"; "take any point, pick another" is geometry's way in. (R1682)
- Relation a and relation b, never buckets: more of a is less of b, with nothing added. Buckets are containers with sizes of their own that never relate, so never picture relation space as buckets. (R1681)
- A thing with a size is itself a write (provisional, R1713; the second sense of "thing", R1884); the relation space is what is read. Never put a thing in the read, or say a thing reads or owns the relation space. (R1679)
- The river and the reservoir picture the effect only: N the flowing water, K the reservoir, the whole river held at every K. Never a volume, never filling over time, never a spillway or a valve. (R1678)
- The nexus has no unit, needs no B = A, is left unmoved by the exchange and is the K = 2 read's edge, which a cycle of halvings from the join meets again and again: say it marks the stage's edge, never the two amounts' balance. (R1677; its "the corner is the thumb" narrowed by R1822)
- Say throttled, not truncated: K even slots hold the whole at every K. N is never read; it enters only counted or declared. (R1675)
- Relation space is every way two things stand, given whole. It is not lengths, which are amounts placed on it, nor a volume; what moves between the two is the play's. (R1673)
- Relation space comes first, logically and not in time; pictures of it (circles, the baker, the beam, the eye) are aids, never the thing. Name Leibniz, Kant and Rovelli as echoes, the assembly ours. (R1672)
- The pair of points is a relation space, not a thing (R1679); things (writes) can aggregate, their faces cancelling or giving a single collective face; how they aggregate is not known (physics, open): keep it that simple, no mechanism proposed. (R1671, revised by R1679; refining R1670)
- Two points are the relation space, open to the horizon, and nothing selects them. The stretch between two picked points, the pivot locked, is a second kind, with no horizon. Parallax, the pivot moved, is the play's and gives scale; human observation is a metaphor only. (R1670)
- Geometry is free for everything: the stage prefers no end, so a write's tip comes from the play, and the count and the push are physics. Never ask or say who sets a layout. (R1669)
- Reads are synthesized into a write, or into the dual vantage's whole; a counted record is a third way to the whole. Name the kind; one read is neither K nor N. (R1667)
- Reads put together from moved pivots, by a shift or a stretch, make a write: a place among K slots, where classical parallax gives a scale in thumbs. Not the only way: one read of K slots leaves such a write too (R1821). (R1665; narrowed by R1670)
- Reads are "synthesized into a write", the pivot moved or the paint moved, one write for a value held still; one read of K slots leaves one too (R1821). Name the way; never say a read synthesizes. Against a moving stream the pivot moved holds deeper and gives up the address: never call it the better write, and the gain's size is the stream's. (R1664; provisional, R1713)
- K's layouts mirror instruments' settings (the thumb the zoom, K the resolution, the packing the aperture): analogies only, of instruments and never the eye. (R1663)
- K trades a small K's exactness against a large K's wider span and finer step. The trade-off is in what a read holds; say "holds", not "sees"; "aperture" is a metaphor only. (R1662; its one bit at any K changed by R1821)
- K is not special: it is as large as it needs to be, and sets how focused or diffuse the read is, the thumb where it sits. Name no setter for either; never call K the one thing a reader has. (R1661; its order withdrawn by R1702)
- Changed by R1821: a read leaves one bit at K = 2 only. A byte can still be a synthesis of eight reads, of another kind than the dual vantage's, which completes the whole. (R1660)
- Knowing K is the connection to physics: a count both sides name, with no unit. It is measured only where routes sharing no premise agree on one thing; one route is a reading. (R1659)
- K is what the read is held in; the two points have no K. K = 2 is the one compression the pair holds exactly, inner edges past it costing π or a root. (R1657)
- The balance beam is a candidate for how the next act is set: a picture, not something shown to be so. Its step rule is its one choice; what tips it need not be gravity. *The Balance* is a retired bench: re-run it before citing. (R1654, R1655)
- The thesis in one sentence: the stage is fixed, focused to the nexus and diffuse past it, holding endless paint K at a time; a write keeps one slot, and the handover lays it over the whole again, the next act on the same stage. The cull does not create the bit. (R1653)
- The bit, the number system and the Cauchy are one structure: the arithmetic is exact under every law, and the Cauchy is the one law it leaves unchanged. Say this moves the premise, not removes it; a reproduction, the assembly ours. (R1649)
- The two ends are not alike in the slope chart; which is home is the orientation's (R1880). Never "rotation" of a read; K is slots, log₂ K bits; the horizon is reached, never resolved. (R1648)
- Bits are read over a continuum and written as a choice, one pair with two uses. Never "read continuously", never call the read a continuous bit; an even fill is the play's; name the classical pieces. (R1647)
- A bit is two poles and the relation space between them, on the chord, with no plane, right angle or arc; the semicircle on them is the dual vantage's drawing. The weight stays a premise. (R1646)
- The cycle alternates between a bit and the relation space over it, each implying the other. Never "collapses"; the bit implies the space, never its weight; nothing carries the discrete over to the continuous, the pick implies it. (R1645; the next read is R1831's)
- Say a read is "one act", never that it processes or takes time; it "leaves" a write, never "results in" one; the bit counts a write and is not one. Counting data in slots, allow for exact ties at edges a symmetry fixes. (R1644)
- The relation space is given whole and at once, never iterated, indexed or a running total. No part of the open one is itself one (between two picked points is a second kind, R1670); a part laid on it is an address or a slot, the play's. Scale and mass do not follow from it. (R1643)
- The total has two routes and one number, directly on the chord or by the round trip halved. Say only the route changes, and that it is a completion on both. (SWD run 1)
- The total on the chord is a proper integral, whose value the angle's chart names π/2. Never say it has no π, or that a read or the single vantage has it. The thumb is not a write; a link carried between pivots is. (R1639)
- In a read there is no half turn or quarter turn, only the density map; "quarter turn" is a writer's name or the dual vantage's, marked as theirs. (R1637; refined by R1744)
- The read has a pivot and a picked point, nothing more, and their gap is the thumb. Never say a read picks, chooses, sets or holds A, and give it no B: A is a writer's name for the thumb as a length. (R1633)
- A finite K holds the whole, home to infinity: infinity is the last slot's far edge, reached in K equal steps of the turn. Never say it resolves infinity. (R1630)
- The size of the cull is H, its reach set by K (edges H·tan(jπ/2K), about H·π/(2K) to H·2K/π, centred on H on a logarithmic scale); for a physical object H is its own extent; N gives the cull no size. (R1629)
- K is the capacity to read: a thing knows only its own extent and its K, never N. Say where a read's K goes and what each allocation wins or costs, at the size measured. (R1628)
- The universe paints continuously, and a read is one discrete act on a continuous map. Time is counted in cycles, between acts, where the writes are. (R1620)
- a, b and 1 are the foundation of both vantages: one weight on the relation space, its total the same in every chart and a completion. The rational charts pay π once, at the total; the angle's pays a transcendental in its coordinate. (R1619)
- An irregular shape is not drawn by medians: the median is the stage's, at every pivot's corner whatever the figure; the shape is the chain of moves between pivots (writes), held whole only by the DHV, where a mean of it can be had. (R1610)
- A far-field majority never outruns the read: the median stays at the corner whatever V (the exchange), the read holds the far field at once in ratios, and heavy tails make the carried mean fail, not the median; never call the read local. (R1609)
- As V grows, less of it is counted and more read in ratios: the bits it takes to place a thing grow as ln V, the K slots staying as they are; keep three laws apart (the read's, log; the holographic bound's, area; ordinary matter's, volume, not decreasing per unit) and never claim the read's matches the holographic one. (R1608)
- A total is declared (with π) or counted; an open relation space has neither, so never give the read one. The world's state is the record of its writes (provisional, R1713); never call the counted total the true one. (R1607)
- A gradient is a rate the read has exactly; a potential is a total from the far end, fixed up to a constant, needing the vertical; name a gradient's chart (per s steepest at 1/√3, per ln s flat at the corner); following one moves the pivot, a write. (R1597)
- Calculus inverts operations, the identities invert numbers: never call Ω × 1/Ω = 1 the fundamental theorem; its 1 is the thumb's (heat 1 at home), and the theorem puts the total at the far end, the vertical. (R1593)
- Say the identities hold whatever the total (s × 1/s = 1, Ω × 1/Ω = 1): a read has the thumb's faceless 1 without the total; never say a read computes or performs the cancellation, or write Ω × 1/Ω = 1 as something performed. (R1592, R1322)
- Ω is the relation space's total, π/2, and 1/Ω the scaled law's height at home. Never give the read either as a number, call Ω a limit a read tends to, or call a read "even by its own measure". (R1603, R1591, R913)
- Never assign Ω to the write and 1/Ω to the read. (R1042)
- Never say "the trace", and never take the picked point for the relation space itself. (R1590; its "sweep" is "relation space" since R1720)
- Never say the relation space or Ω runs, goes, reaches, walks, travels or covers the arc, or that a read has gone some way toward the horizon. Real walks (strides counted) are writes. (R1584, R1546)
- A read is one frame given at once, laid on the density map (R1881): never a value or a point on it, a sequence or a lookup. Synchronous in arrival, not in the world's events. (R1540, R1541)
- A point is the geometric index: keep the array as the play laid on the density map and its index as an address, a slot in the layout; never take the point or the index for the read. Never say an actor indexes or only lands. (R1596, R1458)
- For shapes: put the shape in the organization of sweeps, never in the sweep. (R1520)
- Never say a read synthesizes or holds a law; name the way of synthesis, make no statement about what does the synthesizing. (R1332, R1346)
- "Directions only" does not make a statistic a read. (R1486)
- Never mention the inscribed or central sweep. (R889)

### The two vantages
- The dual vantage holds the whole as the declared circle. Turning once round and keeping what is found is a record, a separate way to the whole, counted with nothing declared: never call that the dual vantage. (R1814)
- The dual vantage declares one thing, the length; the place, the turn and the mirror it only names, and a name cannot be wrong. Where that is said, name what is put in: that the world's laws are the same everywhere and every way round. (R1786)
- The mechanism is a bridge: where a's size is A, the place the thumb rests at gives B*/A. It is an amount carried in, not a read, needs both amounts on one beam with something acting on both alike, and gives neither size alone. (R1768)
- Say the dual vantage gives a and b sizes and declares that the 1 is a length, never that it declares them equal or that the equality is its guess. A wrong B* costs one factor, and a bridge corrects it. (R1766)
- The two vantages are fundamentally different, typically give identical results and need not. Say agreement as found, case by case, never owed; where they part, say what each asks and the gap, measured. (R1710)
- Say the K relation space and the N relation space, not K and N geometry. (R1685)
- The single vantage sizes neither a nor b and reads how they stand; the dual gives them sizes, every amount off by B*/A until a bridge. How a and b stand never asks a size. (R1674; "declares them equal" reworded by R1766)
- The single vantage's side is the K relation space, the dual's the N: say "fixed from K alone, no total" against "needs the whole", never small against large. The separation is new as a framing; don't propose searching it again. (R1658, R1666)
- The two vantages share the physics and offer different conceptions of it. Their agreement is about the mathematics, not the universe, and never an independent confirmation: the premises are shared and put in. (R1652)
- A run reaching a known number by the read's route counts by that agreement, never by the single vantage beating the dual. What a play brings (a ball's centre, its π/4) is the play's, never a cost of the read. (R1651)
- a and b name the parts in the chart chosen; the same in every chart are the relation space, its weight and its total. Say the angle chart pays "a transcendental in the coordinate at every point", never "π at every point" or "every point transcendental" (home's angle is 0). (the v40 review)
- Keep apart the thumb (a gap, a reference), A (a writer's name for it as a length), the B of B = A (a drawing, never a breadth) and B* (the breadth, never read, a wrong one put right by a bridge). (the v40 and v41 reviews; R1613, R1631, R1633)
- Three levels: one read has no scale; reads synthesized give scale in thumbs or a place among K slots, and no mass; writes measured directly have mass and two hemispheres, the dual vantage's own work, never a worse read. (R1640, R1641)
- The SHV is the read's vantage, the DHV mass's: each a vantage, never the thing it holds; the mass stays the payload's, never the DHV. (R1642, keeping R1632, R1240)
- One read has no scale; several give it, in thumbs. The dual vantage's scale is defined, not read, and off by B*/A until a bridge: make its case in geometry. (R1635)
- The dual vantage merges things (discrete, with scale) and observation (no scale) in one sphere: name it as that merge, the numbers agreeing. The single vantage keeps the two apart, joined only by a named bridge. (R1634)
- The papers' central premise: take any point, pick another; the gap is the thumb, and nothing selects the pair. It is the outcome the vantage forces, never an act (R1701). The figure is exact in thumbs, off from amounts by B*/A. (R1631)
- Say where the single vantage is the preferred path, each at its measured size, and beside it where the dual is the route used; read the full rule for the list and its runs. Never call the single vantage preferred in quantum mechanics or gravity until measured there, nor say a number of the dual's is wrong while kind # is empty. (R1627)
- Orientation is the direction something faces; nothing faces every direction at once. Never call it a facing, nor say a pull lacks one: its parts' cancel. Name the aggregation law where a sum of faces is used; such a sum is never a write. Call the spin-½ weight Born's probability for that measurement, never a universal response. (R1624, R1623)
- Two parts against one whole stand four ways: the chord a + b = 1, the arc a² + b² = 1, the square max(a, b) = 1, the exchange x · 1/x = 1. Name how they stand, never pick by fit. The chord is the read's own frame; never say it loses the Cauchy. (R1618, R1617)
- The series is on the single vantage's team, and the dual's flaws are named plainly, each at its measured size and checked as any claim is. Agreement in number stays the expected baseline. (R1625, withdrawing R1616)
- The two vantages are one turn in two charts and share every chart-free number; they part where a quantity depends on the chart or a completed whole (a mean, a total, a record, a prior). Say so as a reading, never a new result. (R1615)
- What is inferred is B*: a wrong one costs one factor in amounts, which a bridge corrects; drawing B at other than A costs the geometry. Never call an inferred completion part of the observation. (R1613)
- The metric is the turn's own (OFS Proposition 3(g)): an ellipse at c ≠ 1 made constant in x² + y²/c² is V = H in other units, never a second geometry; any c can be renamed 1, but the drawing at c ≠ 1 and the turn never share a metric. (R1614)
- The two vantages rotate differently: the DHV adds an angle (needs V = H); the SHV turns by tangent addition, which leaves the even map unmoved and moves the paint; never call a shift of the SHV's map a turn: it is parallax, the pivot moved. (R1595)
- Neither vantage is clean: name the declaration each rests on (the single's R1743, the dual's R1766). Only a completed shape held whole, both sizes known, declares nothing. (R1580, R1578)
- Trigonometry is the dual vantage's. Never give the reader an angle or a trigonometric function: state its results in s, and a trig form only with its declaration named, marked the writer's. (R1577, R1579, R793)
- Slopes until a V is carried in; past that classical π, naming how V became known. (R598)
- Never call π, π/2 or 2/π free or costless. (R806)
- The unit circle is at each pivot, not the whole shape. (R1322)
- Say "the sphere held whole" for the DHV's, never "the sphere" bare; say the sphere is inferred with π, never that the pick lies on a sphere we have. (R1511, R1513)
- Describe a single vantage in its own terms (sweep and pivot, R1590; pointing, slopes; never walking, R1546), never in the DHV's (radius, centre, angle, circle). (R1032)
- Say a pivot's read is an SHV; never call a pivot's whole turn the DHV; aim each pivot's read at the next pivot. (R1405, R1390)
- The one-hemisphere limit is the read's, never the shape's; "the interior is the near field" takes the reach to the outline as the thumb, never one link's circle; the SHV's limit is the pivots ahead, not the hemisphere behind. (R1398, R1431)
- Say what part each vantage does, and where the SHV wins, at the size measured (R918, R1625). Never say the SHV discards or erases history; say the next write departs from the average. (R1104, R1439)
- The median is the read's because it is present-tense, the mean the dual vantage's because it is carried. Never make that a primary axis of its own, nor say averaging the read's steps makes it Gaussian; no agency in "read". (R1049, R1605)
- Never call a thing's own heat the DHV, or write geometry the DHV. (R1240, R1314)
- Never say a faceless read: a read is always faced, and where faces cancel it is the payload that does. (R1106, R1632; a facing is a member since R1744)

### The stage and the paint
- How one pure state of a spin stands to one other is one number, whatever the phases; all its states together take two. So its a and b, the two amplitudes with the phase held, stand on many rings, one a phase, sharing home and the one place across. The sizes |α| and |β| never say which ring. Never call every superposition one relation space, nor the sizes alone one. (R1839)
- How many facings there are belongs to the shape held whole, K to the read. Never say the read sets how many members there are, or can tell it. (R1769)
- What a configuration changes (the members, the weight, the total, K) is the stage; what stays the same under every one is the paint. So every total, π included, is a configuration's. Never say the paint or the play sets the members, or that a count is preferred. (R1732; the count is the shape's, R1769)
- A tie is a place that lands exactly on a join, and a prime a place no shorter ring lands on. With a continuous paint a tie almost never happens: never treat ties in measured data as the paint's own without asking whether the data are a record. (R1715)
- In the sieve a number is what the rings write at a place, read back, and a prime a place no ring wrote on. A wording, of the sieve only: that a write in general is a join's crossing is not shown. (R1712)
- The paint says nothing of the stage: never look for the stage's meaning in what a place holds. A statement is the stage's when it asks nothing of what is pointed at, or only whether two are the same thing. (R1705)
- The join is the stage's: K places close into a ring from inside, with no total and no N, before any paint. Never say the stage joins the ends a paint brings. That the join connects reads and writes, and the discrete to the continuous, are Tom's two conjectures: state them as conjectures. (R1704, R1714)
- The stage has one geometry, whatever is played, and each play its own: keep them apart, and never call a play's horizon the stage's. (R1636)
- Geometry and physics are different: a spin is played on the stage, its orientation where the play puts the pivot, never the pivot itself; taking the state's orientation for the pivot is a choice, named. Name general relativity as the stage merged into the play, with the same numbers. (R1626)
- The Cauchy is the stage, the same baseline for observation, gravity and quantum; the paint (coloured light, mass, the arriving state) is the play, different for each; never call a paint the Cauchy's. (R1560)
- On a plane, name the law: counted plainly the 2D Cauchy, through a face Born's weight squared (the form complex amplitudes' even spread has); the stage is one law only on a line. (R1564)
- In quantum mechanics Born's weight is the stage's and the arriving state the paint. Never call a spread of states the density, say a read meets it, or say the Cauchy is not Born's weight: what is not is its total, the arctangent. (R1558, R1557)
- Say the cull first: the Cauchy holds K, not N; a bar's tangent and arctangent are the array's. Never say it culls a pull through evenly filled space, or that opposite directions cancel there by themselves. (R1575, R1576)
- The toolbar ring is the Cauchy's turn, the stage; the array of buttons on it is the play; never lay a ring on the line chart. (R1574)
- Take examples that are cleanly Cauchy-based; do not use the heart. (R1346)

### Gravity
- A pull at a place is the reads of two vantages there, back to back, taken together. Say "a pull is reads" or "a pull read at a place", never "a pull is a read"; it is not yet the dual vantage, and its payload is never called that. (R1774)
- The read is the stage to various plays: never say "take". There is one read–write cycle, played as dynamics or as faced observation; a pull's amount, sum and move under scaling are its payload's. Never say gravity is a read. (R1632)
- Each discrete thing consists of discrete things; a pull's lack of a single orientation is that composition, faces summed until they cancel. Things are writes (R1679): no thing reads; the read is the relation space's, and the smallest thing is a bit. Still "a way to think about gravity". (R1621, R1632)
- Start with write geometry alone, add the read, then the bookkeeping; say the read's density and gravity's density; never call a pull's payload the DHV. (R1234, R1632)
- Say "a pull read at a place, laid on a plane, has the stage's form", never that gravity "uses" the Cauchy; ease of derivation persuades, it is not evidence. (R1240)
- Do not build out the write for its own sake; never say gravity is a read: a pull is reads of a payload (R1774), gravity a play on them. (R1173, R1632)
- "A way to think about gravity", never "new physics"; never present FCL as an insight about gravity. (R1184)
- Name which role a part of a pull plays; never treat equal fall as derived by the framing; say "not a look" of a pull. (R1229, R1235)
- New gravity passages go in one of the four homes; quote no ruling inline, tag it. (R1485)

### Writes, counts and amounts
- What a record is told from need not stay put: it has only to be knocked less than home, and a still thing's record then comes as close as the root of how much less. A thing is knocked less by weight, by a hold, or as one of many tied in a block, where nothing is at rest, none is preferred and far parts still keep step (a row's and a sheet's do not). Say it is brought, never home, and that a record cannot tell whether its start has moved. No reason for space having three dimensions. (R1869, correcting R1868's "stays put")
- The first page's write, home and its last step, tells where the thing is from here; for that a record adds next to nothing, since a knock to home and a move of the thing leave the same record. A record tells where the thing is from a start knocked less than home (R1869), closer the more reads are kept, and that start is put in. It gains only for a thing that moves less than home is knocked, and only weighed, never taken as sure. Never call either the better write without saying for which question. (R1868, on R1845, R1867, R1784)
- To keep one of the K costs the quantization loss once; to keep an amount costs something at every knock. A kept place outlasts any number of knocks each under half a place, if put back at every act; one larger undoes it. Moving home, or handing over, makes the next read tell something new; keeping a place makes it stay told. Say it of a record: home by itself is an amount, and a knock to it is as a move of the thing's. A reason, never a proof that a write must keep a place, nor ours: only the reading is. (R1867, on R1836, R1853)
- A beat is for rests alone. While a thing goes on without a jump, the order of the places it comes to is enough; with no beat, a rest leaves nothing in the record. The beats need not be even, nor their length known. Say it of a thing whose leaving a place brings a read, which is put in. Never call the rule that shows it the better write: the first page keeps its own. Never say what in the world gives the beat, nor that this finds a tick. (R1866, on R1862, R1788)
- A growing step, a push kept and an answer that turns are met together in a body falling to a flat sheet that takes a share of its speed at each passage: enough to follow a thing, and no cycle, since no place of the K is kept, there are no separate reads and home goes on between. Stars and black holes passing through discs of gas are nearly that. Never say a falling body reads or writes. (R1865, on R1861, R1859, R1863)
- Home stays where it has gone until the next read: put in, and it favours a thing that holds still. A home that takes its last step again tells a thing that goes on evenly just as it tells a still one, but needs places under ⅔ of the change in its step, a ratio, closes in more slowly and loses twice as much on moves by chance. Never call going on the better write, nor say how far home should go on: that is paint. (R1863, on R1862, R1824)
- The next read's places are no wider than the step home has just taken. It is a comparison, put in, with no ratio to pick; how much narrower they are, and whether by the same part each time, is open. A still thing is closed in on by at least a half every two reads, and home cannot run away, for moves of any size (exact). The half is the example the numbers are by. Where an answer leans, home still cannot run away if the lean has a width of its own; if it goes with the places it can, and they have to be narrower than the step. Never say a premise was saved, nor that the bound is new. (R1862, on R1860, R1857)
- One thing can push home toward the thing and keep the pushes: home as a wall, where what comes from the thing stays on the side it fell and pulls (what only presses drives home away). It need not be a perfect wall; a small loss costs reach, not closeness. The crest of an ice sheet has nearly this, but is not told when it has passed a thing and its step does not grow. Say "argued"; the three parts together are R1865's, and that is no cycle. (R1861, on R1859)
- (Its "a fixed part" is "no wider than the step" since R1862.) Nothing picks which part of home's step the next places are, so the half is an example, no premise, and numbers by it are said to be by the half. With K the nearest whole number, past about 1.6 K never leaves 2 once there. (R1860, on R1857)
- A step that grows when home goes the same way twice is met in the world: a thing held by contacts of many strengths, under a push that adds up, goes by 1, 3, 5, 7 and starts small on a turn (Rayleigh's law, in some of the iron in rock). It grows by adding, not by shares, so it has a size. What gives a like push toward the thing at each read, and keeps them added up, is put in: never say it makes a cycle by itself. (R1859, on R1858, R1852)
- Home resting between marks its own moves made comes back by halves with no width put in, so for a thing that holds still the loop closes by itself, a bit a read while the marks last (the layer of rock is a case). By itself it only narrows: for a thing that moves something else must lengthen the step over new ground, and the marks must fade. Say "computed"; never that it gives the ratio ½ of R1857, nor that it is found for a thing that moves. (R1858, on R1849, R1852, R1854)
- One rule suits a thing that holds still and one that moves: the next read's places half as wide as home's last step, the first page's example (R1860). About a bit and a half a read for a still thing; for a moving one a loss of about a forty-fifth of what the move takes, if no move is told by the ones before. For any ratio under 2 it cannot run away, whatever the moves: no reason for the ½. Say "computed" of the forty-fifth, and that the ½ is a choice, never the best. All the places have to be there. For a moving thing the mean of many steps does better bit for bit, a strict to and fro aside: never call this the better rule for one that moves. (R1857, changing R1854's ratio)
- Places can be as wide as home's steps on the mean over many reads, with no more kept: the loss is then about a twelfth to a ninth of what the move takes, if no move is told by the ones before; a still thing is told far more slowly and a strict to and fro badly. Bit for bit it does better than half the last step for a moving thing. Say "computed", and never "the better rule" without saying for what. (R1856, on R1854)
- Places as wide as a step are met in the world, not the whole of R1854: ripples in sand under waves are a fixed part of the water's stroke, about two thirds, following many strokes and not the last, and a stroke made smaller cuts each hollow in two; but the stroke is the wave's, not home's to a place kept, so it is no cycle. Rough faces of broken rock have a pattern as wide as their slip. Nothing found does both: never say anything in the world finds its K so. (R1855, on R1854)
- The write can find K from home's last step: the next read's places as wide as that step. K doubles for a thing that holds still; for one that moves the quantization loss settles, on the mean, at about a tenth of what the move takes, if no move is told by the ones before. Say "computed", never that the tenth is exact or the least that can be missed. Put in: that ratio, a choice (½ since R1857), and K free to change. Say the K is the cycle's, never the thing's, nor that anything in the world does it. (R1854, on R1847, R1853, R1810)
- A moving thing's own move need not be put in as a size: the step can grow by a share when the kept side repeats and shrink by one when it turns (adaptive delta modulation, classical), about a seventh farther off; or home is of the thing's kind; or the thing pushes on the ends of its piece. A swap, never a saving; none found whole in the world. (R1852, on R1845, R1847, R1849)
- Something keeps one place of the K sharply, act after act, for a thing that holds still: a stiff layer drawn out by softer rock breaks at its middle, each piece at its own after; a grain of it is in one piece for certain and the steps halve, until pieces are too short to break; in a long piece flaws choose the break. Its law is its own: never the read's, nor support for the stage. None found for a thing that moves. (R1849, on R1847)
- No sharp read is needed: an answer may lean, alike at every place, and the read's side stands. Where a read tells only the side of home, a step as large as the thing's own move is best in one sense however it leans (the mean of d · g(d)); never "the best step" without the sense. Sharpness is a limit, wanted only of a thing that holds still told without end, and by the handover; the quantization loss is then the least a read misses. Say "computed", and "for a bell's moves", of one step matching the record; it is paint how an answer leans. (R1848)
- The write stands beside the read, not from it: something stands at a place on the read, and the place of the K it is in is kept. One rule for home's step where K stays as it is (else R1854's), still thing or moving: half way between the last step and the most the thing can move (put in). By the widest the thing can be out, home and its last step do as well as the whole record; on the mean the good step is the spread of its moves, and no one step is best both ways. Never say what in the world makes it is known, nor that it is new. (R1847, refining R1836, R1845)
- Something in the world makes R1845's step: a thing that gains and loses in equal parts, where what it has gained makes the next of its kind less likely, as a grain of dust in a plasma, out of strong light, met by electrons and ions (never "between the planets", where light does most of the charging). Its answer comes by shares, no sharp read, and by so wide a lean one step matches the whole record. Never call its law the Cauchy or support for the stage, nor say the world is made of cycles from it. What keeps one of the K sharply, act after act, is R1849's, of a thing that holds still. (R1846)
- Of a thing that moves between reads the whole record is not needed: home goes one step toward the kept place at each read, and tells it as closely: with a step of the most it can move by the widest it can be out, and with a step of the spread of its moves on the mean, if they follow a bell, not if it mostly rests. The record or the stretch is the price of a thing that holds still, where the step halves at every act. The step's size is the stream's, put in; what makes one is R1846's. From half a slot a read on, a cycle narrows nothing at the widest, and on the mean still gains. (R1845, refining R1836)
- (Of a thing that holds still, R1845.) By a move the next home stands at the middle of what all the kept places leave together, one bit a read, so the whole record has to be kept, or home and its last step (R1847); from the last place alone no read after the second tells more. By the handover the last place is enough, but it is stretched. One or the other is put in: never say the keeping of one place makes a cycle by itself. (R1836, correcting R1831)
- Something set just on a ridge and pushed toward the thing, more than the knocks, keeps one place of the K, once and with a jump; it has to be set there more finely than the push is strong. An ideal forking stream pictures the cycle, on another law: never call it a read or say it of a river. What keeps one of K, act after act: R1849. (R1835)
- What keeps a place and what puts the next home there can be one thing: a home that yields to a push toward the thing, a choice, named. A hold limits it to what one read leaves, and it gets there without a jump. Never give §5a's plank as a case (it drives the thumb), nor say every write is kept so; what keeps one place of the K at each act: R1849. (R1833)
- No move stretches a place, but a turn gone through K times from a known start is the handover of that turn; there the start, goes alike (declared) and the waits are put in, not a stretch. For a place only held the handover stays put in. A kept place that sets the next home saves reads and goes. Never take fair bits as showing what is read. (R1832)
- The next read is taken from what is kept: by a move, home at the middle of what all the kept places leave together (R1836), one bit a read; or by the handover, log₂ K bits, a stretch and no move, so name it as put in. At K = 2 the two leave the same record of a thing that holds still. Never say a kept place's two ends are the next read: they do not lie across from each other. (R1831)
- A write can be kept in part: how much is a share, kept between the two that met, and a part kept is not a whole one kept now and then. Never say one photon wrote a whole write, nor how one answer comes to be left. (R1750)
- A pull passes motion on and makes nothing new, a little at a time; only head on does anything jump. Never say a pull has no crossing, nor that the jump is contact's; why there is a pull is not said. (R1749)
- Making a write passes something on; it makes nothing new. That totals are kept is a law of motion put in, never relation space's. (R1748)
- What living things do (consciousness, ideas, mathematics as something people do, love) is out of scope: say nothing of it, neither that it is a write nor that it is not, and take no example from it. Keep examples to things such as a stone. (R1747)
- A write is what the reads do not hold, kept in the world whether or not anyone knows it. "3 metres" is an amount. Bits got by running the cycle on data are bookkeeping about the data: never call them writes. What does the keeping in general is not known. (R1746)
- That the world is made of read–write cycles is a separate hypothesis, never the paper's central one: call it "the world-of-cycles hypothesis", and keep it apart from the read–write cycle itself, which is the paper's own. Nothing claimed rests on it, and no run is planned on it. (R1745)
- What a write is has its wording (R1746), and what making one does (R1748); what does the keeping in general is open. The older statements (a slot kept, a synthesis of reads, a thing is a write, the world's state the record of its writes) stay as vocabulary: say "provisional" where a claim rests on one, never treat one as settled. (R1713; narrowed by R1746)
- Use "write" only for a thing with a size, or a slot something in the world keeps. A number in a unit is an amount; a count "gives" a size, never "writes" it; a convention, a frame, a count or a number is never a write. (R896, R1421, R1176, R1175)
- Define on the two axes; heat and paint are pictures, not to be leaned on; say "a count" for a number of things; say "described by" where a formula is given for a read. (R882)
- Never say a write needs no read; say read–write, never require a write to have mass. (R1128, R1463)
- Describe an extent as what it is (a distance in thumbs, had by reading or a count); never set it beside reads and writes, even to deny it. (R1038)
- Don't place a field in the number line's box or call it a write. (R1465)
- Say "finite first moment", never "bounded", for when a mean settles. (R1461)

### Wording
- "Thing" has two senses: a thing stands at a place on the read, holds still or moves, and a write is kept of where it is; and a thing with a size is itself a write, its size being what no read holds. Where nothing is said the first is meant, so say when it is the second. (R1884, on R1679, R1847)
- Say "quantization loss" ("the loss" once named) for the share a read of K places misses, 1 − sinc²(π/2K), never J, which in statistics is often the information itself; what is kept is the "quantization efficiency". It is a share of information, never of the relation space: a read still holds the whole. Older texts keep J. (R1851, on R1804)
- A relation is a and b together. "Relation a" and "relation b" name its two members; say "member" where one side alone is meant. Written (a, b) it has a norm and a sign; the ratio b/a has neither. (R1825)
- a, b and c are members, never parties; "party" is a thing in the world that meets another. A record is what the world keeps; reads kept together are "kept reads". (R1823)
- The ratio is b/a, 0 without end; a share is a part of a whole, 0 to 1; the norm is a² + b², never a length; a turn is named by its part of the whole round. Say "relation space", not "geometry", for what makes no test, names no K and fixes the loss. Name the sign meant: a ratio past the horizon, a side of home, or the relation's own, (a, b) against (−a, −b). (R1820)
- Say "dual vantage" for the DHV; "double vantage" stays in quoted words and in older texts. (R1767)
- Say "density" for the weight per unit and "weight" for an amount of it; "heat" is the physical thing, which is paint. Older texts and page names keep "heat". (R1726)
- h, v, H and V are still right in the legacy papers, with the same case rule. (R1725)
- New writing uses a and b (unit relations, no length) and A and B (the same two given lengths): B = A, B*, s = b/a, the third member c and C. Never read b as B or b/a as B/A. Keep A from beginning a sentence; a second slope is t, a baseline ℓ. (R1724)
- The place a = b of a relation space is the nexus; with three members the lines meet at a = b = c. Say "nexus" only of a relation space, never in geometry: there the word is "corner", the nexus drawn, which stays in Parts II and III, the pages and older texts. Keep the nexus apart from the join. (R1722, R1723)
- "Sweep" is dropped: say "relation space"; where it counted acts, a read; where it meant the weight, the density map; for the dual vantage's motion, the turn. Quoted words, page names and older texts keep it. (R1720)
- Say "the nexus, the stage's median" where the nexus is introduced; that nexus and median are one place is a result, never a definition. A median with no owner named is the paint's and need not lie at the nexus: read nothing of the stage's off the paint's, or the reverse. (R1718)
- Say "ring" for places joined last to first, closed from inside by the join; "circle" is the dual vantage's word, closed by a total, and classical's. Never call a joined ring a circle in our own prose. (R1711)
- The classical Cauchy is the baseline: a statement of ours that contradicts it is a fault to find first. What the series claims on it is the derivation and the framing; cite the classical piece for each fact, and never read a statement about the paint off the stage. (R1699)
- The Cauchy is a large body of work, classical and current: never present a fact of it as ours or as neglected; cite the piece and claim the reading. (R1650)
- Classical does not mean well known: name each piece's source, and say whether the assembly was found stated; where the pieces are trivial and the package obscure, claim the assembly only. (R1619)
- Begin the geometry with "take any point; from it pick another"; say two points turned, not a bar; no eyes: say points taken and picked, and don't explain geometry with eyes or human vision. (R1156, R1153, R1165, R1426)
- Say read geometry and write geometry. (R1091)
- Not "blueprint"; never say reads or writes make, give, join into or add up to it, and do not call it a read; "synthetic read" is not used. (R1096, R889)
- Never say π, e, a read, a write or anything else is "real" or "not real". (R900)
- Say what the framing makes simpler to build or check, and where it wins, at the size measured; the method is the referee. (R918, R1625)
- Do not stamp a result "classical" or "no new physics"; mark only what was checked, what is a reading, and what was searched for and not found. (R1530)
- A shorter wording must not drop a passage's point. (R1424)
- In the internal working documents (Reads and Writes, SPN, the plans), state assessments accurately and plainly, unhedged; they change with the evidence. (R1203)

### Where things go
- The essays (`papers/essays/`) are for AI iteration, not publication: read `papers/essays/corrections.md` before building on one, the paper being the source of truth; put a stale idea right in the body and strike its item there; spend nothing on polish. (Tom, 22 Dec 2026)
- A demo carries no text; the paper is the single source of truth. A page made to show the relation space, K or the cycle keeps its title, controls and figures and links to *Reads and Writes*: no prose panel, readouts, figure labels or maths. (Tom, 21 Dec 2026)
- *Reads and Writes* is one file in three parts: Part I (§1–§6a) holds the core ideas, takes a new one first and stands where a later part conflicts; Part II is geometry; Part III is a and b in other stuff, pointing to the physics paper for its runs. The old files are pointers; a section number cited before 18 Dec 2026 is the records'; change notes go at the end of `papers/reads-and-writes-changes.md`. (R1683)
- Physics goes in the physics paper; *Reads and Writes* keeps the series' own physics (the pool engine, the Tangent Bridge) and points to the rest. (R1531)
- Keep the body of the papers and essays clean of its history: retired wording and review tags go to SPN; keep a line only where quoted words use the old term, or for an essay's own dated erratum. (the v41 review, under R1235, R1489)
- A run's record goes into the runs file, its account into the paper; take withdrawn wording out of the paper's body rather than patching it in the next paragraph. (R1235)
- In §7 point to that table, don't re-argue the split; no history of superseded wording. (R1489)
- Keep demo code to the papers' math, no extra timing or rules. (R958)

### The engine and crowds
- The pool engine is SHV in code: hold a direction as a pair from the strike to rest, never an angle on a shot's path; an angle only where a writer writes one (a challenge's degrees, a player's aim), turned to a pair once; readouts (`dir`, `turn`, `cut`) worked out only when read. (R1604)
- The engine must keep one top: a new constant is a ratio of its unit (`RATIO`), never an amount; check with `__trick.scaleTest(4, __trick.refShots())`. (R1449)
- The swarm engine is VSK's model held as pairs: a heading a pair, the noise a turn drawn as a pair within a bound given as a slope (or a writer's angle turned to a pair once); change `swarm-engine.js` here, then copy it into games; check with `runs/vsk/engine-check.mjs`. (VSK run 3)
- For crowds, name each shortcut no nature allows and keep one top. (R1481)

## Read this first: keep the case of a, b, A, B
Two kinds of thing are written with the same letters, and the case tells them apart (9 Oct 2026, Tom: "geometry is v and
h. physics is V and H."; the letters a and b since R1724). Taking one for the other is the mistake made most often here.
- **a and b** (h and v in older texts) are the relations: no size, no unit, no length. What is read is how they stand,
  s = b/a. The nexus, a = b, has no scale.
- **A and B** (H and V) are sizes, amounts, as are a distance d, a size Δ and a step ε. A is a writer's name for the
  thumb as a length; the read has only a pivot and a picked point (R1633). B = A is the dual vantage's drawing, never a
  measured size (R1613, R1766); B* (V*) is the true size, never read. How a and b stand never asks a size (R1674).
- **Never read b as B or b/a as B/A**: (b·B)/(a·A) = (b/a)·(B/A). Drawn at B = A the two are equal in number, which is
  why the slip is easy; the amounts are then off by B*/A until something measured puts them right (a bridge).
- **A thing told against something else in view needs no unit, and that is geometry; told in a unit measured beforehand,
  it is physics** (R231). A place set by amounts (one step across, a photon count) is a resolution limit, not the nexus.
- **Before checking, editing or summarising** any paper, plan or lab, see which kind each symbol is, and name the bridge
  for any conclusion that crosses from one to the other. Text before 9 October often mixes them.

This section's October text ("the settled view", V = H, the reader's circle, the wedge, Jaynes) is kept word for word in
`docs/keep-the-case.md`, with what later rulings changed. It is the record: read it for the older papers, never for how
things stand now, which is in `papers/reads-and-writes-state.md`. (24 Dec 2026, Tom: "yes, shorten the keep the case
section".)

## Read this first: check draw's labs before new work
Since 17 Oct 2026 (SPN R342; Tom: "they are your tests from another session."): before planning any new work on readers,
shapes, recovery, sweeps or the Cauchy, read the draw repository's labs (`reportbase/draw`, `labs.html` lists them; run
one with `draw.html?lab=CODE`). Many were written by Claude in earlier sessions and already answer, in controlled form,
questions the corpus asks again (HZT was SMP's census: a uniform turn gives the Cauchy whatever the figure, a uniform
walk along the outline gives its arc element). Cite what is found as known beforehand in the plan's predictions.

## Read this first: the physics comes first
Since 10 Oct 2026 (Tom: "wanderer priority was user experience, not physics. the physics then became unexpextedly
interesting. we should do the correct physics testing, UI is secondary or even not needed"):
- **The work lays the ground for a new theory** (24 Dec 2026, R1816; Tom: "we could find new numbers, no problem, but we are laying the ground work for a new theory"; of the wording offered, "yes, record the ruling"). Reproducing known results is how the ground is checked, and is not the aim. A new number is welcome and is not the measure. So put first what is put in, what follows from it, where it stops and which words are used two ways; never say that a theory is had or claimed, nor that a reproduction is evidence for one: it shows the terms and premises carry the result (R1652); R1698, R1802, R1805 and R1806 stand as they are (no number of the series' own, what would count as new; R1698's stop on runs lifted by R1864); refines R1598, whose "thesis" and "stretch goal" are of 8 December.
- **Reproduction is how the ground is checked** (called the thesis, with new results the stretch goal, until R1816; 8 Dec 2026, R1598; Tom: "Reproducing known dhv results with shv math is the thesis.   The stretch goal is new results, and that now seems more and more likely"). A run that gets a known DHV result by SHV math is a reproduction: say so and name the result. Call a result new only when the SHV prediction was written first and a search of the DHV literature found it not stated. New results are not hunted here (R1599; Tom: "new results are difficult, if it and deserve there own papers to consider.    unless a new result falls out of the tree, which seems possible, not the priority in this paper."): one that falls out of a reproduction is recorded where it fell and kept for a paper of its own. What the SHV is (R1600; Tom: "It's not a small reformulation,  it's the pi free version of geometry."; "Shv does require a reimagine of the cauchy.  I think that's why we are different"): a reformulation that changes no number (DRV, DIF), the π-free geometry carried into physics by the Cauchy reimagined as the stage (the heat 1/(1 + s²), no constant, read whole); π enters only where a total or a V is declared, naming it. Say so, and set it beside Wildberger's rational trigonometry, π-free but with no even weight on directions. Why (R1601; Tom: "It might be the reverse, pi free math is needed to prove the reimagined cauchy"): the π-free proof (tangent addition, its small turn) gives the even weight only up to a free constant, the heat with no constant; π enters only when that constant is fixed by a total (RCP), the stage's: π/2, the relation space from horizontal to vertical in one facing (R1603; Tom: "Pi/2 is total of the vertical horizon relation space with one facing"). What it proves (R1602; Tom: "The new idea is not that pi free derivations exist, it's that they prove the single hemispherical vantage exists"): every operation of a read closes without π or a transcendental, so the SHV exists as a structure of its own; say this, with the float gain (no transcendental calls; exact on integer turns) and the mean and median (π/4 and slope 1 one point, the mean needing π) (SHX). **With the numbers reproduced, map where the vantages part** (R1606; Tom: "Just the tide has turned, we seem to now be looking for difference, not similarities"): by what each needs (a total, π, a V, a record), and where the SHV needs less or wins, at the size measured (R1625); a difference in a number is new only under R1598's test; collect the seams in the physics paper §13, by kind (needs, questions, number; R1612).
- **Real data or exact mathematics, never wander's world, as evidence.** The flying page and its bodies (`res/`) were made
  for looks; they illustrate, they do not test. A correspondence is tested on published measurements, or on arithmetic
  checked to the last digit (`plans/ref-plan.md`, run 1, is the example of what not to count).
- **Synthetic data may be made as needed** (24 Dec 2026, Tom: "this is still theoretical. we can create synthetic data as
  needed."): a stream made with its truth known measures what the read, the write or a record keeps and loses. It shows
  what follows from the premises and is never evidence about the world: say so where it is written up (UTS).
- **Prediction first, from the theory alone**, with the bridge from unit relations to amounts named (see "keep the case").
- **No page needed.** A test is a plan, a script and an entry in the papers; a demo only where it helps to see.
- **A band on a statistic of draws is sized from simulated whole samples** (17 Dec 2026, R1668; Tom: "write the
  stock-take page and the band rule"): a mean of draws, a variance ratio or a coverage is banded by its spread across
  samples of the data's size simulated from the stated model, run before the data are read and written into the plan,
  never by one sample's resampling alone (six kills from it, `plans/stock-take-dec-2026.md`).
- **Only tests that explore the read–write hypothesis** (18 Dec 2026, R1696; Tom: "please don't run any tests that don't
  explore the read write hypothesis"): a test puts a stream, the cycle or the two vantages' routes through the read's
  machinery and measures what is held, kept, lost or paid, preferably on paint that is not Cauchy, against the dual
  vantage's route; a test that only asks whether a stream falls as the Cauchy (or any law) is not run (`plans/stage-audit.md`).
- **A new code is checked free first** (14 Dec 2026, OBP): `plans/<code>-plan.md` and `runs/<code>/` must not exist,
  and the code must not be in SPN, before a plan is written under it (RWC was reused and overwrote a plan; SPN "OBP, renamed from RWC").
- **Data.** Until 14 Oct 2026 the cloud environment's network access was the default, Trusted, which reaches GitHub, PyPI
  and npm but not the astronomy archives (VizieR, CDS, ESA), arXiv, Wikipedia or the CDNs (jsDelivr, unpkg, cdnjs). On
  14 Oct Tom set it to Full (at claude.ai/code: the cloud button above the message box, the environment's gear, Network
  access); VizieR, arXiv and jsDelivr then answered. The smoke test still serves three.js from `node_modules`; GitHub's CI
  runner reaches the CDNs. Record each dataset's source, licence and sha256 in its plan, and do not commit large data. A large download through the session's proxy can come back cut short with no error (17 Dec 2026, BLC run 3: Gaia strips at multiples of 8,192 lines): check each piece against the server's own count (`runs/blc/fetch3.py`); a VizieR member list against its catalogue's N, from the CfA mirror (the IDIA mirror sent lists empty or cut short, BLC run 10, `runs/blc/fetch10.py`).

## Read this first: THE LAB GUIDE
The labs have their own rules, written in `labs.html`. Read two comments
before touching anything lab-related:
- **THE LAB GUIDE**, at the top of the lab section of the script
- **THE LAB BUDGET** comment, before `#labPane`

In short:
- A lab's prediction and kill condition are written into its note **before** it
  runs.
- A killed run stays recorded as killed. A fix is a new run with its own
  prediction; never edit an old prediction to fit.
- After every change, run `labs.html?lab=all` (or its "run every lab"). A
  lab going from "not killed" to "killed" or "error" means something broke; fix
  that before adding anything.

## Testing
- `npm test` runs `tests/smoke.mjs` in headless Chromium; what each part checks is in `docs/tests.md`.
  It fails on an uncaught error, or on a lab returning "error" or no verdict.
  "Killed" is listed but doesn't fail the run, because the page treats it as a
  recorded result. When this was set up, WOB, ELV and EQV were the killed ones.
- Run `npm test` only when Tom asks (22 Oct 2026: "npm test takes to long.  don't do it unless I ask."). Since 3 Nov 2026
  (Tom: "stop the excessive testing."; "Yes, I'm tired of your excessive testing.") CI no longer runs it on pull requests
  or pushes: `.github/workflows/smoke.yml` runs only by hand (`workflow_dispatch`). Don't wait on CI before merging, don't
  add a smoke check for every new page unless asked, and keep checks to one quick probe of what a change touches.
  (Until 22 Oct: before every PR that changes a page, a script or the tests, not for doc-only changes.)

## Related repos
games, draw, 3d and flare are the owner's other projects. wander doesn't depend
on any of them.
