# The needle and the pencil: two points, one thumb, and who holds the rest

*The thirty-fifth of a series of essays on what can be known from where one stands. Draft, 30 November 2026. It gathers
the rulings of 29 and 30 November (R1322 to R1341, and R1346 since) in *Reads and Writes* §9 and §1, and one test made
for it, PTB, which puts R1331 (a perturbation needs a new pivot and a new thumb) to exact arithmetic. Nothing here is new physics; the tools
are classical, and the sorting is the series'.*

A pair of compasses has two points. One is a steel needle, pushed into the paper, and it stays put. The other is a pencil,
held off at a fixed spread, and it walks. Turn the handle and the pencil draws a circle. That is all a compass can draw.
It cannot draw an egg, a coastline or a letter U. To draw anything that is not round, you have to change the spread as you
go, or lift the needle and put it down somewhere else.

This essay is about those two moves, and about one more: once the drawing is done, the circle sits on the page, whole,
every part of it at once. Nothing that turned the handle ever held it whole like that. The whole is a synthesis, and
there is more than one way to make one.

---

## 1. Two points, and what each does

*Reads and Writes* §0 starts the geometry with two points: take any point, and from it pick another (R1157). The compass
is that start in steel and graphite. The point taken is the **pivot**, the needle. The point picked is the **trace**, the
pencil. The spread between them is the **thumb**, H, the one length the read holds (R1154, R1170: the thumb is the
hypotenuse, the distance to what is picked).

The two points do opposite work (R1324). The pivot stays put through a sweep, carries no distance, and is where the read
stands. A new pivot is parallax: it places things, and it needs the earlier look kept in a write. The trace sets the
thumb, and with it the corner and the focus. A new trace from the same pivot recentres the same stage (R1168) and gives
new directions, but no place.

With the thumb as the hypotenuse, its legs are the shares h and v. They run over every way h and v can stand in one
facing, from all of h to all of v, with h² + v² = 1. **One facing is the legs.** More facings close the shape: two give
the semicircle, four the circle, eight the sphere. But they do not add a dimension. The number of legs sets that: two
legs for the plane, a third, v₂, for space.

## 2. Which end is the write

It is tempting to give the compass's two ends to the two acts, the pencil (Ω, walking the arc) to the write and the needle
(1/Ω, pointing at it) to the read. Tom asked it that way (R1322), and the answer was no. Both ends belong to the read.
A read has a face (R1316), and its one sweep has both: the needle pointing, reading the slope s toward V, and the pencil
walking, reading 1/s away. A write has no face (R1039). It cannot be either end. And Ω is a limit no count reaches
(R807), where a write is discrete and finite.

What has no face is what the two ends leave together: s × (1/s) = 1, Ω × 1/Ω = 1, both facings at once, no facing, the
discrete value of one thumb (R1033, R1042). **That faceless 1 is the write.** In Tom's words (R1323): *the trace and the
pivot are the read of the write's thumb.* The spread of the compass, set and kept, is the write. Read, it parts into a
needle and a pencil, and their product hands back the spread it read. The thumb is never Ω; Ω stays the read's limit.

## 3. Same spread, a new arc

Keep the spread and draw a second arc. Where does it start? Where the last one stopped (R1328). The needle is shared,
the spread is one thumb, and what is counted is arcs, never thumbs: one thumb is read again and again.

Where the last arc ended sorts what kind of join this is.
- **Stopped partway**, at a slope s, the stopping place is a new zero (R327). The next arc runs on from it, and the
  two compose exactly by s ⊕ a = (s + a)/(1 − sa), rational: the read's own composition.
- **Run to the end of its facing**, the arc meets the horizon, which no read reaches. Starting the next facing there is
  a join of facings, the dual hemispherical vantage's (DHV's, R1105). Four close the circle, eight the sphere, and the
  result is round because every arc is the same thumb's.
- **The needle moved** to where the pencil stopped is not this join at all. Nothing turns; lengths add. That is a count of
  thumbs: parallax, the walk, the contact's sum (§6).

## 4. When the spread changes, the needle cannot tell

Now let the pencil fall short. If it falls short in direction, stopping before the horizon, that is only a partial
sweep: a shorter piece of the same arc, nothing bent. If it falls short in length, its reach at a direction not one thumb
but r = exp(a₀ + f), the drawing is the circle perturbed (R1329). That is the thing's own shape, write geometry (R1313),
not the thumb's. The size a₀ is in no ratio. The shape, f's modes, would have to come from ratios of reaches.

**But the needle cannot read the shortfall** (R1331). From one pivot the read has directions only. The reach along a
direction is an amount, so every direction reads alike whether the pencil reached one thumb or not. Tom put it in one
line: *a perturbation requires a new pivot and a new thumb.*

PTB checks this in exact arithmetic, at 50 digits (`plans/ptb-plan.md`). The test shape was ln r = ln 3 + τ·f(θ), with f
a few cosines and a sine.
- **One needle at the centre.** The 64 directions it reads, taken as pairs [h : v], were the same for the circle (τ = 0)
  and the perturbed shapes (τ = 1, 2), at two sizes, to 3·10⁻⁵¹. The reaches differed by up to 1.68. Scaling the shape
  by 7 multiplied every reach by 7 and moved no reading.
- **A second needle, 0.4 away.** Crossing the two needles' pairs placed every point at r/0.4, to 10⁻⁴⁷. The modes came
  back exact: 0.3, 0.2 and 0.1 to 10⁻⁴⁹. The mean came back as a₀ − ln 0.4.
- **The new thumb is the baseline.** What the crossing gives is the shape in units of the distance between the needles,
  H₂. The first needle's own thumb, H₁, entered nothing recovered. Saying the shape in H₁ needs H₂/H₁ carried in, an
  amount.
- **The scale test.** Scaling the world (the shape and the baseline together, by 7 or by a thousandth) moved nothing.
  Scaling the shape alone moved the mean by ln k and no mode.

From outside, a needle reads one thing free: the silhouette, the two tangent lines that graze the shape. PTB's run 2 had
the circle's at ± arcsin(3/20) exactly. The perturbed shape's were lopsided, −0.128 and +0.147. The edges move with the
shape, but nothing between them is read.

So a read describes a shape as much as is star-shaped from where it stands, and only in directions. Every bump is held by
more than one standpoint.

## 5. Folds, and more needles

Some shapes have no place to stand from which they are star-shaped: a ray from anywhere meets them more than once. PTB
used a letter U, an octagon with a slot cut down from the top: area 13, its convex hull 16.
- **One needle never sees it whole.** No needle of 165 placed inside it saw more than 70% of its boundary. The U has no
  kernel: its two inner slot walls face each other across the outside.
- **Two needles see everything.** 2,025 pairs of the 165 did, one at the foot of each arm, as the art gallery theorem
  promises (Chvátal: ⌊8/3⌋ = 2 for an octagon).
- **Seeing is not placing.** Parallax places a point only where two needles see it. Among the pairs that saw everything,
  at most 40% of the boundary was seen by both. No triple placed it all. Four did: two needles a quarter apart at the
  foot of each arm. **A fold needs a baseline inside it.**
- **From outside, only the convex hull.** Silhouettes from 360 needles on a circle around it cut out an area of 16.006,
  within 0.04% of the convex hull's 16. They never come near 13. The slot is open to every silhouette from outside
  (the visual hull, Laurentini). Only ranging, a write, reaches a pocket no outside direction enters.

**Rough shapes stop at the level of detail.** With K needle directions, the modes below K/2 come back exact and those
above fold in. At K = 16 a mode at n = 10 turned up at n = 6, to 10⁻⁵⁰: classical aliasing, and where a read's level of
detail runs out. **Rough at every scale** (detail held only down to the finest level resolved, the rest arriving as paint)
stays the least tested of R1331's three cases.

What the sorting adds is where a read runs out: at the first shape not star-shaped from it. That is set by the shape, not
by its distance or size.

## 6. Fill the 1, two ways

Two billiard balls touching satisfy h + v = 1, with h = r_A/d and v = r_B/d: the two radii add to the distance between
centres. A circle satisfies h² + v² = 1. Tom called them "very similar" (R1325), and they are one "fill the 1" for two
ways the parts can stand.
- **The contact's parts lie end to end** along one line, the line of centres, and lengths along one line add.
- **The circle's parts are one thumb's legs**, square to each other, and squares add.

The two agree at the ends of the quadrant and part at the corner: two equal balls touch at (½, ½), the circle passes
(1/√2, 1/√2). They also differ in whose parts they are. The sum joins two readers' readings, each ball its own. The
squares are one read's shares of its one thumb.

The sum stays a sum in every dimension, because the line of centres is always one line. So deciding whether two balls
touch in space takes no third leg (R1326) and no square root. An engine that holds positions finds the distance from
three legs, but that is the frame's, the DHV's. Where the contact points does take a leg a dimension: one slope in the
plane, two in space. So does what crosses it sideways, where friction, throw and spin act. *Whether* is one sum on one
line; *where* and *what* take a leg a dimension.

## 7. One thumb, one facing, and who holds the rest

The circle is the one shape that costs nothing past the thumb (R1332). It needs one needle and one spread, arcs joined
end to start, with no new pivot and no new thumb, since every arc is the same length and nothing has to be compared.
Every other shape costs a new pivot, a new thumb and a look kept (§4), the more so the further from round.

But closing even the circle goes past one facing, and **a read does not synthesize** (Tom). A read holds one facing,
keeps nothing (R652) and composes only within it. The joins of facings are the DHV's, and the DHV is a synthesis (R1239).
So the drawn circle is a synthesis: the arcs joined into a round. The paper holds it, every facing at once, and it is then
read one facing at a time.

A geometric law is a synthesis too. w(s)·w(1/s) = −1 holds every slope at once, where a read holds one: a read is one
member of the law and never holds it. The law needs no memory of steps taken (§1 of the paper, "A law needs no memory"),
but it is held when it is stated.

## 8. Ways of synthesis

A sweep is synthesized into larger shapes, and that can be done in various ways (Tom, R1346). Each way adds one thing
the sweep does not have, and each reaches only some shapes. The compass has met most of them already:

| Way | What it builds | What it adds |
| --- | --- | --- |
| facings joined | the semicircle, circle and sphere | the signs, and the turn's total to close the round |
| a new arc from the same needle | a second value, s ⊕ a (§3) | nothing past the sweep; stopped partway it stays a read |
| a new needle | a changed spread's shape, in the baseline (§4) | a step between the needles |
| more needles | a fold placed whole (§5: four for the U) | the needles' places |
| silhouettes from outside | the convex hull (§5: 16.006 against the U's 13) | nothing, and the fold stays open |
| a count of steps | a size in strides | a repeated step |

The ways are not interchangeable. Joining facings gives the round but never a bump. Silhouettes give the hull but never a
fold. Nothing here names an agent that does the synthesizing (R1346, narrowed by R1354 below): the essay names the way. What stands from
§7 is that a read takes none of them: it keeps nothing and joins nothing.

The read–write cycle is a way too, and perhaps the one under most of the others (R1348). It adds keeping: a read is
recorded as a write and read again. Look down the table's last column and every entry that adds a step, a place, an
edge or a count is something kept from one read for the next, so those ways are the cycle, differing in what each write
keeps. The cycle reaches shapes: gravity read as a kick and written as a drift, taken in turn, traces an orbit, the
closed ellipse its limit (RWC). But it never completes a count, so it closes a shape only as a limit; the round closed
with its total is exact only on paper at the limit. That the others are its forms is a sorting by hand, not a test, and
the part most likely to break it is the total in "facings joined". Whether the world takes the cycle is the series'
central hypothesis.

A heartbeat shows the cycle at work (R1351–R1354). A beat is not one write but several, each with its own job: the
sinoatrial node fires, the atria top up the ventricles, the AV node holds them while they fill, the ventricles eject, the
valves shut in turn, the muscle resets. Each is set off by reading the one before, so the beat is a read, then a write,
repeatedly; nothing stitches them from outside, and the synthesis is the complete cycle, which is the beat. It completes
because its last write, the reset, is the return: exact in order every round, never in amounts, for no two beats are
equal. Unlike Euler's alternation, complete only at the limit, it completes in a handful of steps, and unlike a circle
that cycles it holds no count of the round. What drives the rate is the read: running or asleep the writes are the
same, and what the chemoreceptors read sets how steeply the node climbs to its threshold, so how soon the next beat
comes (a faster read shortens the filling far more than the ejection). And what organizes the reads and the writes is
itself a write, one that lasts: the conduction system, tissue laid down before any beat, fixes where each starts, which
way it runs, how long it is held, what fires next, and every beat reads along it. So the organizer may be named, but
only as a lasting write within the cycle, never as an agent outside it. The physiology is classical; the sorting is the
series'.

## 9. Continuous or discrete, by the way it is held

Is the universe continuous or discrete? The question is about the whole, and the whole is a synthesis, so the answer
depends on the way it is held (Tom, R1334, read by R1346 as the way rather than who holds it).
- **Held by a page**, the paper at the limit (R808), it is continuous: a count completed, the number line whole, π and e.
  The page's marks as actually made are discrete writes; the continuity is the limit's, not the ink's.
- **Held by a read–write cycle**, it is discrete in what is written and continuous in each read, the two alternating and
  never whole at once.
- **No read can decide between them.** Past the corner a continuous read cannot tell discrete writes from a continuum:
  the ripple is about 2e^(−2πH), four parts in a thousand at one thumb (CDW). And any test of the question is itself a
  read.

This is a reading, and a consequence of the central hypothesis where the whole is held as the cycle holds it. It is not a claim about the
world (R645, R900). Whether the world is discrete is physics' question, settled by measurement, not by this sorting.

## 10. What it comes to

The compass makes the whole of this essay visible.
- The needle points and the pencil walks: both ends are the read's, Ω and 1/Ω, and the spread they leave together, the
  faceless 1, is the write.
- The same spread draws only the round, arc after arc. A shape that is not round takes the spread changed, which the
  needle cannot see, so it takes another needle, and the baseline between the needles is the new thumb.
- A fold takes needles inside it; from outside, only the convex hull.
- Touching is a sum on one line; the round is squares of one thumb's legs.
- The circle drawn whole is a synthesis, held on the page. A sweep becomes a larger shape in several ways (facings
  joined, new needles, silhouettes, a count), each adding one thing. Continuous or discrete depends on the way.

What is classical: triangulation, the art gallery theorem, visual hulls, sampling and aliasing, Pythagoras, impulse
contact. All of PTB's numbers could be predicted, and were, before it ran. What the series adds is the sorting:
- which end of the compass is a read,
- what the needle cannot know,
- where a read runs out (at the first shape not star-shaped from it),
- and the ways a sweep becomes the circle and the shapes beyond it.

The read–write cycle remains the series' central hypothesis, not a result.

---

## Sources

*Reads and Writes* (`papers/readers-and-writers.md`) §9: "Which is the read and which the write" (R1322, R1323), the
same thumb and a new trace (R1328), a trace short of its thumb (R1329), the needle that cannot read it (R1331), "One
thumb, one facing, and who synthesizes" (R1332), "A sweep is synthesized into larger shapes, in various ways"
(R1346, which narrows R1338's organizer to the way), the heart as a read–write cycle (R1351–R1354: the synthesis the
complete cycle, the read driving the rate, the organizer a lasting write), "Continuous or discrete, by who synthesizes"
(R1334), "The two points' roles, the legs and the facings" (R1324); §1, "The sum for contact, the squares for the circle"
(R1325, R1326). *Reads and Writes in Physics* §1.1 and §10 (R1336, R1340).

PTB: `plans/ptb-plan.md`, `runs/ptb/ptb.py` (runs 1–2; run 1's Q1(c) killed by my code, atan2's cut, and run 2's Q1(c′)
not). Known beforehand: draw's RCC, UDV and SMP labs (`reportbase/draw`, `labs/`); wander's SHG, CFH, RSH and CDW.
Classical: Chvátal (1975), the art gallery theorem; Laurentini (1994), the visual hull; Nyquist and Shannon on sampling.

Earlier essays: 26, *A face* (§7, the bar's two ends); 30, *Reading each other* (the contact's sum); 31, *Calculus from one
standpoint*; 33, *One stage, two plays* (a pull is not a read).

*Demos: `two-points.html` (the pivot and the trace, facings 1, 2 and 4); `levels.html` (a perturbed circle across the
levels); `pool.html` (contact on h + v = 1); `one-read.html` (one turn, one read).*
