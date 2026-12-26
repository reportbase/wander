# Written levels: R1809, ruled as a conditional, its premise held

*Written 23 December 2026 (Claude), on Tom's "what if every relation space needs a reader that writes it.  every read is
throttled to a k so that j is not distorted more than allowed by the aggregation."; "let's sit on this and try to get
clear on the logic chain.  lots of moving parts."; and, of the wording below, "yes, keep it beside R1809". An internal
working document (R1203). Nothing here is ruled, and the paper does not carry it; where it differs from *Reads and
Writes*, the paper stands. Tom asked that the word "judge" not be used (23 Dec 2026), so it is not used here.*

## Ruled (24 Dec 2026)

Tom: "split it"; of the wording offered, "Add and record". The mechanism is ruled as a conditional, in *Reads and
Writes* §4 "If a thing is written in levels" (claim C4.16): if a thing is written in levels, a cycle finds the K its
writes need from its own count, K flowing up as a bound and the criterion down, only the whole's chosen. The premise,
that every level of a thing is read and written (step 5 of the chain), is held, not ruled: it waits on something outside
the series' own model. The text below is the record of how it got there.

## R1809 as offered and held

> "Every relation space is a read's, and every read leaves a write: so every level of a thing is read and written, and
> each read is throttled to a K that keeps the level above it holding. K is then handed down from the whole to its
> smallest parts: each level needs about 1.16√m times the K above it, and the bottom about √N times the top. Each
> written level adds its own J, so a thing written in more levels needs finer reads at the bottom than the same parts
> written as one, and the J the whole allows is shared among its levels, not given to each. That reads sit at the least
> K that holds is a premise of economy, physics' and not the stage's; how small J must be is the comparer's criterion."

## The logic chain

| # | Step | Rests on |
|---|---|---|
| 1 | A read holds the relation space in K even slots and misses J(K) of the whole. | ruled, exact (R1804) |
| 2 | A read leaves a write, the slot kept; a relation taken at its slot's middle is that write. | ruled (R1645, R1664) |
| 3 | Written parts composed carry m·J. | exact, with the parts' errors independent (physics') |
| 4 | So a whole holds its slot only if its parts are read about √m finer. | measured; "holds" by a criterion |
| 5 | Every level of a thing is read and written: a thing is a nest of written levels. | put in (Tom's) |
| 6 | Each read is throttled to the least K that keeps the level above holding. | put in: an economy |
| 7 | K is handed down: about 1.16√m times the K above, a level. | measured |
| 8 | The bottom needs about √N times the top's K, and more for each written level. | measured |
| 9 | Each level throttled to its own limit, the whole holds less often (0.20 to 0.32). | measured |

The moving parts, not settled: which way K flows (the whole setting its parts' K, or the parts' K limiting the whole,
one inequality read two ways); what makes a level (what counts as one, R1763, R1671); where the top K comes from
(physics', R1801); "least", an economy put in (no K is preferred, R1803); and the parts' errors independent (R1804).

The scratch run (seed 11, 20,000 wholes, a whole at K = 8, a fifth missed allowed), K at the parts for the whole to
hold: 64 parts written once 75; as 8 · 8, 114; as 4³, 156; as 2⁶, 332. With 256 parts: 150, 232, 430. Each level to
its own limit, from the bottom: 4³ gives 104, 44, 19, and the whole misses 0.30. `nested-levels.html` shows it (its
own draws: 107, 45, 19 and 0.29).

## A search for a test of the premise (24 Dec 2026)

*Tom: "search for a test". Six web searches, thin, one each; references not opened, snippets only. Held, not ruled.*

**What a test needs.** The premise is that every level of a thing is read and written. The √m is not what is in
question: it is ruled, as a conditional, and classical. A test of the premise needs a thing that sets its own K at each
of its levels, with each level's K measurable and its part count known, so that the ratio of K between adjacent levels
can be set against √m across levels or things with different m. The constant is the criterion's, so only the scaling in
m can be tested, not the 1.16.

**What was found.**

- **The √m everywhere, testing only the ruled conditional.** Root-sum-square tolerance stack-up sets part tolerances so
  that an assembly holds, assuming independent deviations and failing when they are not (Scholz 1995, Boeing; the
  textbook rule): the conditional exactly, as a design rule, and set by an engineer, not by the thing. Calibration
  chains combine levels' errors in quadrature. Path integration in desert ants accumulates error with distance, mostly
  systematic (Müller and Wehner 1988; Merkle, Knaden and Wehner 2006); no √n law for the ant was found.
- **The correlated case has a physical twin, as a pointer only.** Phase estimation with m independent probes reaches
  1/√m, the standard quantum limit, and with entangled probes 1/m, the Heisenberg limit (Giovannetti, Lloyd and Maccone
  2004). That is the same arithmetic as the correlated-parts note: independent errors give √m, errors alike give m. It
  is averaging, not composition, and it is physics' own; it tests nothing of the premise.
- **A chain that sets its own K at each joint: the arm.** Angular acuity is finer at the shoulder and elbow than at the
  finger, while in fingertip displacement the distal joints do better (Hall and McCloskey 1983). That is the shape of a
  criterion handed down from the whole: each joint read as finely as the endpoint needs. But the scaling is the lever
  arm, a joint's distance from the tip, not √m of parts composed, and the arm has four or so joints, too few to set a
  scaling against.
- **Nested resolutions measured: grid cells.** The entorhinal grid map comes in discrete modules whose spacings step by
  about 1.42 from one to the next, the same in every animal (Stensola et al. 2012), and efficient-coding theories
  predict √2 or √e (Wei, Prentice and Balasubramanian 2015). A K ratio between nested levels, measured. But the modules
  are not composed of one another, so no m is there to set it against.

**The verdict.** No test found. Where the √m is measured it tests the conditional, already ruled and classical. The two
places where a system sets its own resolution at nested levels, the arm and the grid map, are biological, and neither
has a part count that the ratio could follow: the arm's follows the lever, the grid map's is fixed. Nothing in physics
proper was found where a thing's own levels carry a measured K; there, K is an instrument's or a model's. So the premise
stays held, and on this search it may not be testable inside physics as wander takes it: what a test needs is a thing
that reads and writes itself, which is what the premise says and what physics does not measure.

**What would come closest.** A chain whose joints are many and alike, so that m is large and the lever the same: a
biological or engineered chain where each link's own resolution is measured (a snake's or an octopus arm's
proprioception, a robot arm's encoders set by its own learning). Whether such a case belongs in wander, which is for
physics, is Tom's.

**Decided** (24 Dec 2026, Tom, of whether wander takes biological chains as tests of the premise: "leave it held"). No
biological or engineered chain is taken up as a test; the premise stays held, and wander stays with physics.

## The chain brought up to date (24 Dec 2026)

*Tom: "update the chain". The table above is the chain as first held (23 Dec). This is the same nine steps with what
the runs since show; each is named by the note or run it rests on, all held with R1809 and none ruled.*

| # | Step | Rests on now |
| --- | --- | --- |
| 1 | A read holds the relation space in K even slots and misses J(K) of the whole. | ruled, exact (R1804); unchanged |
| 2 | A read leaves a write, the slot kept; a relation taken at its slot's middle is that write. | ruled (R1645, R1664); and a cycle tells whether its write held by reading the thing again one bit finer, exactly (`leftover.py`) |
| 3 | Written parts composed carry m·J. | exact, with the writes' errors independent, not the parts: correlated parts keep it, parts alike to within a slot break it and K then grows as m (correlated parts); whether a thing's parts are alike is physics' |
| 4 | So a whole holds its slot only if its parts are read about √m finer. | measured again on a paint it was not found on (`snap-path.html`: 0.189 to 0.209 missed at every m) and found by a cycle's own count (CFK run 1: m^0.48 to m^0.51); the constant the criterion's, about 0.23 over the miss rate |
| 5 | Every level of a thing is read and written: a thing is a nest of written levels. | put in (Tom's); unchanged |
| 6 | Each read is throttled to the least K that keeps the level above holding. | found by a cycle from its own count (CFK run 1), not put in as a choice; what is put in is the cycle's rule, coarser after a hold, so the economy is moved into the rule, not removed |
| 7 | K is handed down: about 1.16√m times the K above, a level. | reread: K flows up and the criterion flows down. The parts' K bounds every level above them (K flows up; CFK run 1, the whole's K found from the parts' at 0.94 to 0.96 of Kp / 1.16√m); what the whole hands down is its criterion (CFK run 2) |
| 8 | The bottom needs about √N times the top's K, and more for each written level. | measured (the scratch run); not rerun |
| 9 | Each level throttled to its own limit, the whole holds less often (0.20 to 0.32). | answered: each level must not take the top's criterion; a criterion handed down from the whole's count holds the whole at its own (CFK run 2: 0.200 and 0.100), shared among the levels as an error budget, and exists only when K₁ > 1.15 √(m₁m₂) · K₃ |

**The moving parts, now.**
- **Which way K flows: settled, both ways, as two things.** K flows up as a bound, from the parts; the criterion flows
  down, from the whole. They were one inequality read two ways (23 Dec); the nest shows them as two counts, each
  cycle's own.
- **"Least": moved, not removed.** A cycle that counts its own misses and goes coarser after a hold settles at the
  coarsest K that holds at its criterion. The coarsening is its rule; the economy is put in there.
- **The parts' errors independent: sharpened.** The writes' errors, not the parts, must be independent; parts alike to
  within a slot write the same error. Physics' question, now a narrower one.
- **What makes a level: open** (R1763, R1671). The runs build levels; none says what in the world makes one.
- **Where the top's criterion comes from: open, and the one choice left.** Every level below the whole finds its own;
  the whole's is chosen. The top K, the whole's, is physics' (R1801), at the floor of two where it is the one.

**R1809, reworded to match** (offered, held; not ruled):

> "Every relation space is a read's, and every read leaves a write: so every level of a thing is read and written. A
> cycle that reads its thing again one bit finer tells whether its last write held, and from that count finds the K
> its writes need. K flows up: the parts' K bounds every level above them, a level holding about (K below / 1.16 K)²
> parts. The criterion flows down: only the whole's is chosen, and each level below finds its own from the level
> above, the J the whole allows shared among the levels, not given to each. The √m needs the writes' errors
> independent, which parts alike to within a slot break; whether a thing's parts are so is physics'. That a cycle
> settles at the coarsest K that holds is its rule's, an economy put in; the whole's criterion is chosen."

**Before a ruling.** What the chain still puts in: that every level of a thing is read and written (step 5), the
cycle's coarsening rule (step 6), and the whole's criterion. Every check is on the series' own model, turns snapped and
composed, and none on measured data. It names no number of its own: the √m is the composition's, classical (Sheppard,
Widrow), the constants the criterion's, and the staircase and the error budget classical methods (Levitt 1971; cascade
control). So if it is ruled, it is ruled as a mechanism with its premises named, and no new number (R1698).

## The chain brought up to date again (24 Dec 2026, after OWJ and CFK runs 3 and 4)

*Tom: "update the chain", a second time. The section above is the chain as of the split; this gives only what moved
since, from OWJ runs 1 and 2 (`plans/owj-plan.md`) and CFK runs 3 and 4 (`plans/cfk-plan.md`). Held, not ruled; no paper
text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 4 | So a whole holds its slot only if its parts are read about √m finer. | unchanged in the √m; the constant is no longer only a chosen criterion's: with the criterion its own J the constant comes out of J (CFK run 3) |
| 6 | Each read is throttled to the least K that keeps the level above holding. | the criterion the throttle aims at can be the cycle's own J, settled at 1.06 to 1.11 times J under every drift law tried (OWJ runs 1 and 2) and 0.99 to 1.01 in a nest (CFK runs 3 and 4); the coarsening rule is still put in, and with it the economy |
| 7 | K is handed down. | K flows up, now with no criterion chosen: a whole held at its own J needs parts finer as the cube of its K, K₁ > 0.230 √(m₁m₂) K₃/J(K₃), tested on both sides (CFK run 4: above it the whole at J, below it at the parts' floor 0.230 A; 7.97 times for a doubling) |
| 9 | Each level throttled to its own limit, the whole holds less often. | answered further: with the whole's criterion its own J and the middles' handed down, the whole holds at J exactly where its parts allow (CFK runs 3 and 4) |

**The moving parts, now.**
- **Where the top's criterion comes from: no longer a chosen number.** It can be the whole's own J, q₃ = J(K₃), and the
  nest then holds its whole there with nothing numeric chosen (CFK run 3). What replaces the choice is a premise with no
  number in it: that a write may miss as often as its read already misses of the whole. A miss rate and J are not the
  same kind of quantity, and equating them is the premise; equality is a balance between the two, not the least total
  error (OWJ's search).
- **What is left is the thing's.** With the criterion its own J, the K a cycle finds is set by what it holds: for a
  drifting stream, by the drift, as σ^(−α/(α+2)) for a drift of stable index α (OWJ run 2); in a nest, by the parts' K,
  the whole's K and the part counts (CFK runs 3 and 4). And partly by the cycle itself: the exponent is the first
  passage's because the cycle re-lays its slots after a miss (OWJ run 1, seen after; run 2, predicted and met).
- **Still put in:** that every level of a thing is read and written (step 5, held); that the criterion is the cycle's
  own J (a premise, no number); the cycle's coarsening rule; and the thing's Ks and counts (physics'). What makes a
  level stays open (R1763, R1671).
- **Twice a threshold was guessed** (CFK run 3's L5, run 4's M3): both killed as written, the results they guessed at
  seen after. Every threshold is now to be worked from the law or the staircase first.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). §4 "If a thing is written in levels"
(C4.16, R1809) says "Only the whole's criterion is chosen". On these runs it would read: "Only the whole's criterion is
put in, and it can be the whole's own J, so that no number is chosen; then the parts' K a whole needs grows as the cube
of the whole's K, K₁ > 0.230 √(m₁m₂) K₃/J(K₃)." That is Tom's to rule; until then the paper stands as ruled.

**Added** (24 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1809.

## The chain brought up to date a third time (24 Dec 2026, after CFK runs 5 to 7)

*Tom: "update the chain". What moved since the second update, from CFK runs 5, 6 and 7 (`plans/cfk-plan.md`): the whole
finding its own K too, what picks the point when it does, and the J flowing down over three levels. Held, not ruled; no
paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 7 | K flows up; the criterion flows down. | K flows up as a ceiling: with the whole finding its K by its own J, its K stays under what its parts, its jitter and its middles' finest allow (run 5). "The criterion flows down" is now two different things: a criterion moved by the whole's count (runs 2 to 4), or the whole's J itself taken as the criterion below (runs 6, 7). Only the second survives the whole finding its own K. |
| 9 | Each level throttled to its own limit, the whole holds less often. | three closures sorted by the count rule (below): handed by the count, determined only with the whole's K put in; level by level, each its own J, determined and coarse (the cube root a level, run 5); each level the J of the level above, determined from either start, the whole's K the fifth root of the parts' over two levels and the eleventh over three, every K within 3% of the laws (runs 6, 7) |

**The moving parts, now.**
- **A count fixes one number** (the count rule). A nest is determined when it has as many counts as free numbers. Closed
  as handed with the whole finding its own K it has two counts for three numbers; its two cycles, moved by one count,
  keep log₂ q₂ + 0.4 log₂ K₃ act by act, so it rests where a line set by its start and the ratio of its steps meets the
  ridge (five lines met within 4%; the same start with the step doubled at 14.9 not 16). Nothing of the thing's picks
  that point (runs 5, 6).
- **The closure with no number and no start in it: each level takes the J of the level above as its criterion.** The
  whole takes its own; each level below the J of the one above. Determined at two and three levels, the laws compounding
  (runs 6, 7). It is a premise, like the whole's own J, and being determined says nothing of whether a thing does it.
- **Its price: coarseness and slowness.** Each added level shrinks the root: the whole's K goes as the cube root of the
  parts' read directly, the fifth over two written levels, the eleventh over three (about 6 from parts at 2²⁴). The
  lower levels' criteria become small and their cycles slow to climb from below (run 7 started them high, worked first).
- **Which closure, if any, a thing uses: open.** Level by level is determined too, and coarser (the ninth root over two
  levels). Nothing in the runs picks between the closures; all are on the series' own model.
- **Thresholds and settling worked first** after run 3's L5, run 4's M3 and run 5's N1: run 7 was the first of the
  series with every threshold and the settling time worked from the laws, and all four held.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). §4 "If a thing is written in levels"
(C4.16) says each level below finds its criterion "from the count of the level above". That stands with the whole's K
put in. If the whole finds its own K too, it would add: "One count cannot set both the whole's K and its middles'
criterion: handed by the count, the nest rests where its start leaves it (`runs/cfk/cfk5.py`, `cfk6.py`). Taking at each
level the J of the level above as its criterion determines the nest with no number chosen, the whole's K the fifth root
of the parts' over two written levels and the eleventh over three (`runs/cfk/cfk6.py`, `cfk7.py`)." That is Tom's to
rule; until then the paper stands as ruled.

**Added** (24 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1809.

## The chain brought up to date a fourth time (24 Dec 2026, after MBY and MBM runs 1 to 3)

*Tom: "update the chain". What moved since the third update, from the moving byte (`plans/mby-plan.md`,
`plans/mbm-plan.md`): one cycle building its bits against a stream that moves, on the series' own model and on one
measured stream, the wind's direction at Jena. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 2 | A read leaves a write, the slot kept. | On a moving stream the write is an address, kept until the stream leaves it, and the cycle's own count, one bit finer about the kept middle, tells exactly when: in all 120,000,000 acts of the model (MBY Y3) and all 788,534 of the wind at four cadences (MBM Z3). Exact, as `leftover.py` had it for a still one. |
| 5 | Every level of a thing is read and written. | Not moved, and kept apart: a byte's bits are reads one inside another, K = 2 each, which multiply and lose nothing (R1795), not written levels of composed parts carrying m·J (step 3). The moving byte is one cycle's K read in order, log₂ K bits, not a nest. |
| 6 | Each read is throttled to the least K that keeps the level above holding. | With the criterion its own J, against a moving stream the cycle's depth comes out of the movement: settled first passage out of a slot meets J where K = (6σ²)^(−1/4), half a bit deeper a halving of the movement (MBY: within half a bit at six drifts, slope −0.480). Written without σ, where the mean time to leave a slot from its middle is π²/(8J(K)) ≈ 1.5K² acts, it holds on the wind through the wind's own first passages (MBM Z1), about two bits, never a byte. |

**The moving parts, now.**
- **Where the K comes from, for a cycle on a moving stream: the stream's movement.** Not chosen, not 8: the depth a
  cycle can hold is set by how fast the stream leaves a slot, through the first-passage law, on the model (MBY) and on a
  measured stream (MBM). It is the cycle's K on that stream, never the stream's own (R1810): the wind finds no K; the
  cycle reading it does.
- **A stream whose movement comes in spells is held spell by spell.** On the wind, one mean time to leave a slot set the
  depth too deep: the cycle missed 2.6 to 1.3 times the law (MBM run 2), an excess in the order of the steps, gone when
  they are shuffled (X4). Written over spells classed by the wind's speed, each with its own time to leave, the excess
  came within the law's range at every cadence (S1), each spell held near its own depth (S3), and the depth lay between
  the fast-spell and slow-spell limits at three cadences of four (S2 killed at 80 minutes by 0.033). By Jensen's
  inequality the fast limit ≤ the slow ≤ one mean, held at every cadence.
- **Coarse bits outlast fine ones, by less than the widths squared.** A bit is lost at its slot's edge and rewritten
  there, so near the top its life goes as its width, about two a level on the model (MBY Y4 killed, seen after), less on
  the wind. Built from the coarse end, worn from the fine.
- **Still open.** Why the depth drifts above the law at a bit or less on independent steps (MBM X3, a residual slope of
  about +0.06 to +0.08 a doubling of the act); why the excess fades as the act lengthens; whether any measured stream
  holds a byte, which needs it to take about 1.5·4⁸ ≈ 98,000 acts to leave a 1/256 slot from its middle.
- **Thresholds worked first, and readings that failed.** MBY Y4 rested on an assumed scaling, MBM Z2 on an allowance for
  jumps; both killed. MBM run 2's reading, a vane jittering about a heading, was killed three ways out of four before
  the spells were seen. The runs that held were those whose numbers came from a law written out.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). R1809 is untouched: the moving byte
is not a nest of written levels. R1810's paragraph in §4 ("Whether K is too small is physics' to say") says that in the
series' own models K is found, "about as one over the root of their drift in another (`plans/owj-plan.md`)". After that
it could add: "Built bit by bit against a moving stream the K the cycle holds goes the same way (`runs/mby/mby.py`); on
a measured one, the wind's direction at Jena, it is set by the stream's own times to leave a slot, written over its
spells (`runs/mbm/mbm.py`, `mbm3.py`): the cycle's K on the wind, not the wind's." That is Tom's to rule; until then the
paper stands as ruled.

**Added** (24 Dec 2026, Tom: "yes"): the sentence is in §4, recorded under R1810, with C4.25.

## The chain brought up to date a fifth time (24 Dec 2026, after RTM runs 1 and 2)

*Tom: "update the chain". What moved since the fourth update, from the two routes on a moving stream
(`plans/rtm-plan.md`): MBY's cycle run by the moved paint and by the moved pivot, the same reads, count and depth rule,
on the series' own model and on the Jena wind. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 2 | A read leaves a write, the slot kept. | For a value held still the two routes leave one write (BYS). Against a moving stream they part: the moved paint keeps a slot of the stage's fixed grid, an address; the moved pivot keeps a slot about a pivot moved to the kept half's middle, a record of moves, which gives the grid's address in only about 0.8 of its holds (RTM run 1). Both counts exact in every act, on the model (R4) and on the wind (Q4). |
| 6 | Each read is throttled to the least K that keeps the level above holding. | The depth the law gives is the moved pivot's: on the model within 0.09 bits of n* at six drifts, a whole byte at σ = 6.23 × 10⁻⁶, where the moved paint fell 0.18 to 0.42 bits short (RTM R1, R2). MBY's shortfall was the fixed grid's, not the law's. On the wind the moved pivot is deeper by 0.04 to 0.08 bits, the gain shrinking as the steps grow (Q1). |

**The moving parts, now.**
- **Which write a cycle keeps matters once the stream moves.** Kept as an address, the slot is left and re-entered at
  its edges: after a miss the moved paint keeps the parent, and half the time the stream lies just outside it, so misses
  come in bursts, 0.23 to 0.36 of them within 3 acts of the last on the model (RTM R3). Kept as a record of moves, the
  slot doubles about the pivot and holds the stream, and on the model its misses never come in bursts.
- **The stream sets the size of the gain.** On smooth steps the moved pivot holds a third of a bit more; on the wind,
  which jumps, a tenth, and its bursts are four fifths of the moved paint's rather than none (RTM Q2). The order held on
  both streams.
- **The spell limits fall short at a bit or two.** At 80 minutes both routes lie above the slow-spell limit (MBM S2; RTM
  Q3 killed, 1.562 against 1.495), and the moved pivot lies above it at cadences 2 and 4 as well. The limits come from
  the settled law, which already fell below itself on independent steps at that depth (MBM X3).
- **Still open.** Whether a write is the slot kept or the record of how the pivot moved (R1708 left it open): on a
  moving stream the record of moves goes deeper, and gives up the address. Why the depth drifts above the settled law at
  a bit or two. Whether any measured stream holds a byte.
- **Thresholds worked first.** RTM run 1's four predictions came from the first-passage law and the geometry after a
  miss, and all held. Run 2's band borrowed run 1's 0.09 as a tolerance, and was killed where it was guessed rather than
  worked. A script error in run 2's truth test (a slot open at both ends against the read's half-open one) killed Q4 at
  first; it was found, fixed and recorded.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). R1809 and R1810 are untouched. *Reads
and Writes* §4 "Reads are synthesized into writes" says the two ways of synthesis "give the same write bit for bit (BYS
run 1)". After its sentence on the paint moved it could add: "Against a moving stream they part. With the same reads and
the same count the pivot moved holds deeper, on the first-passage law, and its misses do not come in bursts, while the
fixed slots of the paint moved are left and entered again at their edges; what the pivot moved gives up is the address,
its write the record of its moves (`runs/rtm/rtm.py`; on the wind at Jena by a tenth of a bit, `rtm2.py`)." That is
Tom's to rule; until then the paper stands as ruled.

**Added** (24 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1664, with C4.26.

## The chain brought up to date a sixth time (24 Dec 2026, after RTM runs 3 and 4)

*Tom: "update the chain". What moved since the fifth update, from what each write tells of the place
(`plans/rtm-plan.md`, runs 3 and 4): the distance from each route's write to the stream, on the model and on the Jena
wind, and why the record of moves gains more than its depth gives. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 2 | A read leaves a write, the slot kept. | On a moving stream the place is in the record of moves, not the address: the moved pivot, the stage's address in only about 0.8 of its holds, puts its write nearer the stream at every drift and cadence, by 1.5 to 4.4 times on the model and 1.03 to 1.11 on the wind (RTM W1, W3). Inside its held slot the stream lies between the settled first-passage shape and an even spread, 0.2205 to 0.2459 of the width against [0.2176, 0.2887], as worked (W2). |
| 6 | Each read is throttled to the least K that keeps the level above holding. | How steadily a cycle holds its depth counts as well as how deep: a burst of k misses leaves a cycle shallow for about 1.2k·4ⁿ acts, near a slot's own life, so the moved paint, which has bursts, spends 4% to 15% of its acts two bits or more below the law, in spells up to 82,965 acts long; the moved pivot almost never (RTM T1, T4). |

**The moving parts, now.**
- **Why the address places worse.** Two reasons, split exactly: its coarse spells after each burst (0.50 to 0.71 of the
  excess over depth, in bits) and the stream lying off-centre in the coarse slots it falls back to (the rest). The
  record of moves avoids both. The prediction that the spells carry at least half was killed at σ = 10⁻², at 0.4963 (RTM
  T2).
- **On the wind neither matters much.** Both routes have bursts there, the swing ratio is 1.06 to 1.08 against the
  model's 1.16 or more (T3), and the gain is about what depth gives.
- **Still open.** Whether R1708's "the value is the record the moves leave" is to be said of a moving stream too; why
  the stream sits off-centre in the moved paint's coarse slots, seen and not worked; why the depth drifts above the
  settled law at a bit or two; whether any measured stream holds a byte.
- **Thresholds worked first.** W2's band came from the first-passage shape and an even spread, both worked, and held.
  T2's half was the reading's own criterion, not an allowance, and was killed by 0.004 at the coarsest drift: run 3's
  reading, drawn by elimination, was half right.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Parallax
compares pointers" ends: "The value is the record the moves leave; it is not fetched from the thing (R1708)." After it
could come: "Against a moving stream the record of the pivot's moves places the stream nearer than a slot kept on the
stage's fixed grid, though it is that grid's address only about four times in five: on the series' model by 1.5 to 4.4
times, more than its depth gives, since the fixed slots, left in bursts, fall back to coarse ones for long spells; on
the wind at Jena by about what its depth gives (`runs/rtm/rtm3.py`, `rtm4.py`)." It would be recorded under R1708. That
is Tom's to rule; until then the paper stands as ruled.

**Added** (24 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1708, with C4.27.

## The chain brought up to date a seventh time (24 Dec 2026, after NTS runs 1 and 2)

*Tom: "update the chain". What moved since the sixth update, from the nexus between two streams (`plans/nts-plan.md`,
runs 1 and 2): RTM's moved-pivot cycle on the share of two amounts, against the same cycle on one amount read against a
fixed unit, on the series' own model and on the vapour pressures at Jena. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | A cycle reading a relation, the share of two amounts, finds its depth as a cycle on one direction does: from its own count, at the first-passage law for the step its share moves, taken act by act (NTS N1, within 0.16 bits on the model; M1, within its band on the measured pair). Nothing in the cycle changed to read a relation rather than a direction. |

**The moving parts, now.**
- **What two streams share leaves their relation, and the cycle's depth follows.** On the model, with a part shared ten
  times their own, the relation was held 1.0 to 1.7 bits deeper than either amount against a fixed unit, as the laws
  give (N3); with nothing shared, about a quarter of a bit shallower, since the relation carries both own parts.
- **A relation is steadier than a part only by what that part shares with the other.** At Jena the humidity,
  VPact/VPmax, was held deeper than VPmax, which the temperature moves and VPact partly follows (by 0.06 to 0.08 bits,
  M2), and shallower than VPact, whose water moves slowly by itself (by 0.29 to 0.32, M3). The order was the laws',
  measured from the streams' own first passages before any cycle ran.
- **The measured relation sits below its law.** The humidity's depth fell 0.14 to 0.29 bits below its law, more as the
  act lengthened, while the two pressures sat on theirs, within 0.07. A reading, not tested: the humidity moves in
  spells, as the wind did (MBM run 2).
- **Still open.** How a cycle meets a nexus crossed: on the model the share never crossed a = b; at Jena it touched
  saturation and did not cross, and there the kept slot held the nexus in 99% to 100% of acts. Why the measured relation
  sits below its law. Whether any measured stream holds a byte.
- **Thresholds worked first.** Every NTS threshold came from the law and the streams alone: on the model from the step
  in the share, sech(X)/π of the step in its logarithm, taken act by act; at Jena from first passages measured before
  any cycle. All eight held. The gap worked from the start, 1.68 bits, would have been wrong at σ_i = 10⁻⁴, where the
  shared walk carried a far over the run; the act-by-act law caught it.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). R1809 and R1810 are untouched. *Reads
and Writes* §1 "A new nexus" ends: "how the two stand to each other is a third fact, in neither. The pieces are
classical (`runs/read-alone/two.py`; essay 62)." After it could come: "A cycle reading that third fact, the share of the
two, holds it at the depth the share's own movement gives, as on one stream, and so holds it deeper than either stream
read against a fixed unit as far as the two move together: on the series' model, with a part shared ten times their own,
by 1.0 to 1.7 bits; at Jena, the relative humidity deeper than the saturation pressure by less than a tenth of a bit,
and shallower than the actual vapour pressure, which moves less by itself than the temperature the share carries
(`runs/nts/nts.py`, `nts2.py`)." It would be recorded under R1754. That is Tom's to rule; until then the paper stands as
ruled.

**Added** (24 Dec 2026, Tom: "Add and record"): the sentence is in §1, recorded under R1754, with C1.11.

## The chain brought up to date an eighth time (25 Dec 2026, after NTS runs 3 and 4)

*Tom: "yes", to updating the chain. What moved since the seventh update, from a share that crosses its nexus
(`plans/nts-plan.md`, runs 3 and 4): RTM's moved-pivot cycle on b/a, ln(b/a) a walk held about a = b, and the same
streams read by a cycle whose pivot starts elsewhere. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 1 | A read holds the relation space in K even slots and misses J(K) of the whole. | The K = 2 read's edge, the nexus (R1677), is met by a cycle that reads in halvings from the join: near the nexus its kept slot ends exactly there in about one act in eleven to sixteen, and a share crossing it is missed at 0.016 to 0.026 of crossings, against 0.006 or less at a point such as ln(b/a) = −1 (NTS run 3; run 4, Y1). |
| 6 | Each read is throttled to the least K that keeps the level above holding. | Across the nexus the depth follows the law at every distance from it, on each side, shallowest at a = b where the share moves fastest, by 0.71 to 0.79 bits against the laws' 0.75 (X1, X2); where the pivot starts does not reach it (Y3). |

**The moving parts, now.**
- **What a cycle has of the nexus is the stage's edge, not the balance.** Started elsewhere, at u(ln(b/a) = 1), the
  cycle never has the nexus as an edge, and marks its own start instead: crossings of ln(b/a) = 1 are then the ones
  missed (run 4, Y1, Y2). The mark is where the halvings start, and from the stage's middle, the whole slot's edge at
  the join, that is the nexus.
- **The depth is the stream's, the mark the cycle's.** The dip at the nexus is the slope's, the same under either start;
  the extra misses at a crossing are the halvings'.
- **Still open.** Why, under the moved start at the coarsest step, crossings of the nexus were still missed more than
  the control (a reading: the moved grid's coarse edges near ½); why the measured relation sits below its law; whether
  any measured stream holds a byte.
- **Thresholds worked first, one statement wrong.** Run 3's thresholds came from the law and held; its plan's "nothing
  in the cycle marks the nexus" was a statement, not a threshold, and it was wrong. The control that showed it was added
  after the first run, and run 4 tested the reading with predictions written first.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §3 "The thumb ends
at the nexus" says: "and "nearer than a thumb, or farther" is one bit, the K = 2 read, whose single edge is the nexus
(R1644, R1677)." After it could come: "A cycle that reads in halvings, its first slot the whole with its edge at the
join, meets that edge again and again: a share crossing the nexus is missed far more often than one crossing another
place, 0.016 to 0.026 of crossings against 0.006 or less, and a cycle whose first slot's edge is elsewhere marks that
place instead, at the same depth (`runs/nts/nts3.py`, `nts4.py`)." It would be recorded under R1677. That is Tom's to
rule; until then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "Add and record"): the sentence is in §3, recorded under R1677, with C3.16.

## The chain brought up to date a ninth time (25 Dec 2026, after NTS runs 5 to 7)

*Tom: "yes", to updating the chain. What moved since the eighth update, from why the measured relation, the relative
humidity at Jena, sat below its law (`plans/nts-plan.md`, runs 5 to 7): the law written over spells of the temperature's
pace, then surrogates of the humidity's own steps, then the law written by where the humidity stands. Held, not ruled;
no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | On a measured relation the depth is set by its movement where it stands: written over thirds of the humidity's own share, the law meets the cycle at 10 to 40 minutes (miss rate over the law's 0.91 to 1.03) and is at the edge at 80 (1.60), the fast-spell limit within 0.08 bits of the depth found at every cadence (run 7, B4). One mean time to leave a slot over all starts sets the law 0.14 to 0.29 bits too deep, by the humid starts, which leave four to nine times later than the dry (B3). |

**The moving parts, now.**
- **What a spell is depends on the stream.** On the wind the spells that carried the excess were classed by the wind's
  speed (MBM run 3); on the humidity by its own level, not by the temperature's pace (run 5, H1 killed), the bound it is
  held in (run 7, B1 killed) or the order of its steps within a day (run 6, D3 killed). Each time the law written over
  the right classes meets the cycle, and one mean over all starts sets it too deep.
- **The order mattered only as a tie.** Every surrogate that rebuilt the humidity from its own steps lost the excess,
  signs drawn or blocks shuffled or held inside the bound. A reading, not tested: each cut the tie between a step's size
  and the level it was taken at.
- **Still open.** Why the law so written is at the edge at 80 minutes; why the humidity's pace differs with its level as
  it does (meteorology's, not asked here); whether any measured stream holds a byte.
- **Thresholds worked first, three kills.** Every band was the law's or MBM's, worked before the runs; the three
  readings tested in turn (the temperature's spells, a drift within the day, the bound) were each killed by its own
  prediction, and the fourth, written by the humidity's level, held at three cadences of four. D4's 0.1 was borrowed
  from run 5's spread and said so.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" says: "on a measured one, the wind's direction at Jena, it is set by the stream's own
times to leave a slot, written over its spells (`runs/mbm/mbm.py`, `mbm3.py`): the cycle's K on the wind, not the
wind's." After it could come: "On the relative humidity there the spells are of where the stream stands: dry air leaves
a slot four to nine times sooner than humid, and the law written over thirds of the humidity's own share meets the cycle
at acts of 10 to 40 minutes, where one mean time to leave over all starts, set long by the humid ones, puts it 0.14 to
0.29 bits too deep (`runs/nts/nts5.py` to `nts7.py`)." It would be recorded under R1810. That is Tom's to rule; until
then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "yes"): the sentence is in §4, recorded under R1810, with C4.28.

## The chain brought up to date a tenth time (25 Dec 2026, after BYT runs 1 and 2)

*Tom: "yes", to updating the chain. What moved since the ninth update, from the search for a measured stream that holds
a byte (`plans/byt-plan.md`, runs 1 and 2): every stream of the Jena file, read at 10 minutes, and the Earth's field at
five observatories, read once a second. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | Where the stream sets no depth within the record, the record does. On the Earth's field at Fredericksburg, Honolulu and Boulder, read once a second against its own size, the field never left a byte's slot in a week, storm included; the cycle climbed near its no-miss pace, depth n at 0.405 × 4^n acts, held 8 or more through the second half and ended at 9. Near the auroral zone the field moved more than a byte's slot in an hour and the cycle lost the byte for 32 to 34 hours (Sitka, College). On the Jena file at 10 minutes no stream holds a byte, the deepest the station's own Tpot/T_K at 7.06 bits (BYT run 1). |

**The moving parts, now.**
- **A measured stream holds a byte.** The open item since MBY is answered for one stream: the Earth's field at middle
  and low latitudes, once a second, against its own size. Where it holds is the place's, here latitude, as R1810 has it.
- **Two limits on the depth, and which one binds.** The stream limits it where it leaves a slot within the record (the
  wind, the humidity, the Jena pressure); the writing limits it where it does not, at 0.405 × 4^n acts to reach depth n
  with no miss, so a week of seconds reaches 10 at most. On the quiet field the second binds, and the law from first
  passages cannot place a depth: no start left a byte's slot in the week.
- **The search runs on the streams.** On the Jena file the law, from each stream's own first passages, named the deepest
  stream and its depth before any cycle ran, and the cycles agreed within 0.3 bits.
- **A drop costs hours.** A miss takes a level and a unit of credit; at depth 7 a unit takes about 20,000 holds to win
  back.
- **Still open.** How deep the field itself goes, which a longer record would find; whether a depth set by the record is
  the stream's at all, or only the cycle's age; the stage was the stream's whole size, and a stage set otherwise gives
  other depths.
- **Thresholds.** The byte's ± nT, the no-miss climb and Y6's one-level allowance were worked; Y4's factor 2 and Y5's
  99% were choices and said so. Y5 was killed at Sitka by a wrong premise, that Sitka is quiet; it sits near the auroral
  zone's edge.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its measured streams with the relative humidity at Jena. After it could come: "A
measured stream holds a byte: the Earth's field, read once a second against its own size at middle and low latitudes,
does not leave a byte's slot in a week, a storm included, and there the cycle's depth is set by how long it has written,
9 bits in the week; near the auroral zone the field moves more than a byte's slot within an hour and the cycle loses the
byte for a day and more (`runs/byt/byt2.py`)." It would be recorded under R1810. That is Tom's to rule; until then the
paper stands as ruled.

**Added** (25 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1810, with C4.29.

## The chain brought up to date an eleventh time (25 Dec 2026, after BYT run 3)

*Tom: "yes", to updating the chain. What moved since the tenth update, from how deep the Earth's field itself goes
(`plans/byt-plan.md`, run 3): a month of one-second values at Boulder and Fredericksburg, ten days at Honolulu. Held,
not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | Both limits found on one stream. The field's own depth is the deepest slot that holds half its daily range, 11 bits at Boulder and Fredericksburg and 10 at Honolulu: below it the field leaves a slot within hours, the time halving with each level as a swing's does; above it, in days or not at all. The cycle, writing once a second, reaches 11 in about 25 days and is pushed back within hours; in a month it held no deeper than the field at any station. |

**The moving parts, now.**
- **The stream's limit, found for a swing.** A walk leaves a slot in a time that goes as the width squared, and MBM's
  law is written for it; a swing leaves a narrow slot in a time that goes as the width, and not at all once the slot
  holds its range. The field is a swing: its depth is set by its daily range, not by a pace.
- **Where the two limits meet.** At one act a second the writing reaches 11 in about 20 days with no miss, and the
  field's own depth is 11: a month is where they meet. A finer act would let the writing go deeper sooner and the field
  would still stop it at 11; a coarser one would leave the writing's limit binding.
- **The cycle does not hold past the stream.** No act at any station had it deeper than the field's own depth.
- **Still open.** Whether the day is the right time to set the field's depth by; why the cycle left 11 at Boulder and
  Fredericksburg within 600 acts of each other; whether the meeting of the two limits is general or this stream's.
- **A planning error, killed.** Q1 applied the swing's factor 2 at a slot as wide as half the swing, where the worked
  law does not hold; recorded as the plan's error. Honolulu's missing days were handled by an amendment committed before
  the run.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its measured streams with the Earth's field holding a byte. After it could come: "How
deep the field itself goes is set by its daily swing: the deepest slot that holds half the day's range, 11 bits at two
middle-latitude stations and 10 at a low-latitude one; the cycle, writing once a second, reaches that depth in about 25
days and is pushed back from it within hours, never holding deeper (`runs/byt/byt3.py`)." It would be recorded under
R1810. That is Tom's to rule; until then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1810, with C4.30.

## The chain brought up to date a twelfth time (25 Dec 2026, after BYT run 4)

*Tom: "yes", to updating the chain. What moved since the eleventh update, from whether reading more often goes deeper
(`plans/byt-plan.md`, run 4): February 2025 at Boulder and Fredericksburg, ten values a second, beside the same series
taken one in ten. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | The read rate moves only the writing's limit. Read ten times as often, the cycle reached the field's depth, 11, in 2.5 days against 25, at the same pace in acts (1.27 to 1.34 times the no-miss climb), and settled there: its mean over the month's second half was 10.88 and 10.81, where a walk read so would sit at 11.8. At ten a second it reached 12, the slot of ±19 nT, for 3.2 and 19.2 hours in all, and was pushed back. |

**The moving parts, now.**
- **The climb is counted in acts.** Both rates reach 11 at about the same multiple of the no-miss act, 1.27 to 1.34, and
  10 at 1.26 to 1.50; a faster read brings the depth sooner in time only because there are more acts in the time.
- **The stream's limit holds when the writing's is lifted.** At one a second the month ends just after the writing
  reaches 11, so the two limits meet and cannot be told apart; at ten a second the writing has ten times the acts and
  the cycle still settles near 11, the field's own depth from its daily swing.
- **A swing does not follow the walk's law.** A walk read ten times as often holds a quarter of log₂ 10, 0.83 bits,
  deeper; the field held no deeper on the mean. That is the eleventh update's swing, now tested by the read rate.
- **Past the field's depth, for hours.** At ten a second the cycle reached one level past the field's depth and the
  field pushed it back within hours; the day's measure of the field's depth (run 3) is a choice, and a slot the field
  stays in for hours can be reached once the writing has acts to spare. Run 3's "never holding deeper" stands of once a
  second only.
- **Still open.** Whether the day is the right time to set the field's depth by; whether a third rate, finer still,
  changes the share at 12; the stage was the field's whole size, and a stage set otherwise gives other depths.
- **Thresholds.** The no-miss acts, the walk's 0.83 bits and the day's limit on R2 were worked; R1's factor 2 was a
  choice and said so. The plan's no-miss act for 13 was written wrong (27,198,075 for 27,198,165) and no prediction
  used it.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its measured streams with how deep the field itself goes. After it could come: "Read
ten times as often, the field brings the cycle to that depth ten times sooner, at the same pace in acts, and the cycle
settles there, not the quarter of log₂ 10 deeper that a walk would; it reaches one level deeper only for hours
(`runs/byt/byt4.py`)." It would be recorded under R1810. That is Tom's to rule; until then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1810, with C4.31.

## The chain brought up to date a thirteenth time (25 Dec 2026, after BYT run 5)

*Tom: "Fix and update", to correcting R1810's clause on the read rate and updating the chain. What moved since the
twelfth update, from whether the day is the right time to set the field's depth by (`plans/byt-plan.md`, run 5): 2024 at
Boulder and Fredericksburg, one second, each over its longest stretch with no flagged run over a day. Held, not ruled;
no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | Where the cycle settles is told by its own time to win back the level below, not by the day. Read once a second over half a year and more, the field holds it near 10 (mean 9.92 and 9.69; at 11 or more 6 and 12 percent of the time), the deepest slot the field stays in for longer than that time, 88.5 hours at 10 and 14.8 days at 11; by the day the depth is 11. At ten a second, where the time is a tenth, the field held it at 11 (run 4). |

**The moving parts, now.**
- **The cycle's own time.** At depth n the cycle wins one unit of credit in (1 − J)/J holds, and a miss costs a level and
  a unit. So it settles at the deepest level whose slot the field stays in for longer than the cycle needs to win back
  the level below. That time is the cycle's, set by J and the read rate; the day is no part of the cycle.
- **The read rate can move the depth.** Twelfth update: "the read rate moves only the writing's limit". Not so at one a
  second given time: the cycle settled a level shallower than at ten a second, since winning back a level takes ten
  times as long. The two rates were read in different months, and Fredericksburg's field in 2024 left an 11-slot sooner
  than in February 2025 (28.6 hours against 68.6), so how much is the rate is not settled. R1810's clause is corrected.
- **The account is rough.** From February 2025's 70 hours it gave a mean of about 10.2 and 0.17 of the time at 11; the
  cycle was at 9.92 and 9.69, at 11 for 0.065 and 0.121, and at 9 or less for 0.116 and 0.409, which the account left
  out.
- **Bad values the service does not flag.** Boulder's files hold values near −22 nT and Fredericksburg's single
  seconds 1,900 nT off; the cycle reads each as the field, and a run of them takes it to depth 0. The corrected run
  treats a value more than 1,000 nT from the median as flagged; the run as first made held its predictions too.
- **Still open.** Both rates on one span; whether the account holds for a walk; whether a stream's depth should be named
  at all apart from the rate it is read at.
- **Thresholds.** The holds to win a unit and the two measures were worked; T3's midpoint and T4's factor 2 were
  choices and said so; the bad-value threshold was chosen after run 5 was seen and said so.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its measured streams with the field read ten times as often. After it could come:
"Which depth the cycle settles at is told by its own time to win back the level below, not by the day: read once a
second over half a year and more, the field holds it near 10, a level shallower than at ten a second, though the two
rates were read in different months (`runs/byt/byt5b.py`)." It would be recorded under R1810. That is Tom's to rule;
until then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1810, with C4.32.

**Fixed** (25 Dec 2026, Tom: "Fix and record", after BYT run 5c): Fredericksburg's figures above, 9.69, 0.121 (12
percent) and 0.409, were read with its local bursts in (C4.36). Cleaned, the cycle there is at a mean of 10.05, at 11 or
more 0.210 of the time and at 9 or less 0.152; Boulder's are unchanged. It still settles near 10 at both. C4.32 gives
the cleaned figures.

## The chain brought up to date a fourteenth time (25 Dec 2026, after BYT run 6)

*Tom: "Update the chain". What moved since the thirteenth update, from the read rate on one span (`plans/byt-plan.md`,
run 6): run 5's 2024 stretches at Boulder and Fredericksburg read at one act a second and at one every ten seconds.
Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | On one span the read rate moves the depth. Read ten times less often, the same field holds the cycle lower by 1.00 and 0.71 (second-half means 8.91 and 9.16 against 9.91 and 9.87), near 9, the deepest slot the field stays in for the slower cycle's time to win back the level below (9.2 days at 9, 36.9 at 10), where at one a second it is 10. The slower cycle reached 10 before the second half began, so the writing did not bind. |

**The moving parts, now.**
- **The rate's part, settled on one span.** The thirteenth update left open how much of the level between ten a second
  and one a second was the rate and how much the months. Here the months are the same and the slower read is still a
  level lower: the cycle's time to win back a level goes as one over the rate, and the field does not stay in a slot
  that long.
- **No depth of the field apart from a rate.** Three rates now give three depths on the field: about 11 at ten a
  second (February 2025), 10 at one a second and 9 at one in ten seconds (2024). A depth named for the field alone, as
  the day's 11, names no rate.
- **The account is good for the level, not the share.** It gave the level at both stations and the drop at
  Fredericksburg (0.7, measured 0.71); at Boulder it gave 0.5 and the drop was 1.00, more than a walk's 0.83, the cycle
  at 8 or less for 0.24 of the time, which the account leaves out. Why Boulder dropped further is not looked at.
- **Still open.** Why Boulder's drop is larger than its field's medians give; a walk read at the same rates beside it;
  an average of ten values in place of every tenth.
- **Thresholds.** The holds to win a unit, the writing's climb and the cycle's measure were worked; U1's 0.25 was a
  choice and said so.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its measured streams with the cycle's own time, not the day. After it could come:
"Read on one span ten times less often, the same field holds the cycle lower by 0.7 to 1.0 of a level, so the depth the
cycle settles at is the field's and the rate's together, never the field's alone (`runs/byt/byt6.py`)." It would be
recorded under R1810. That is Tom's to rule; until then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "Add and record"): the sentence is in §4, recorded under R1810, with C4.33.

## The chain brought up to date a fifteenth time (25 Dec 2026, after BYT run 7)

*Tom: "Update the chain". What moved since the fourteenth update, from why Boulder's slower read dropped a whole level
(`plans/byt-plan.md`, run 7): run 6's data, both rates, both stations, with the field's drift, off-centre starts and
storms looked at first on the field alone. Held, not ruled; no paper text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | A storm costs the cycle levels at once, and the climb back takes the cycle's own time. The 10 May 2024 storm (a daily range of 993 nT, wider than an 8-slot) took both rates at Boulder to 7; at one a second the cycle was back at 10 after 8.1 days, at one in ten seconds the climb takes 48 days with no miss, and all of the slower read's 22 days at 8 or less fell in the storm's 49. Outside them Boulder drops 0.67 from one rate to the other, as Fredericksburg's 0.71. |

**The moving parts, now.**
- **A depth at a rate carries its storms.** Where the cycle settles is the field's time in a slot against the cycle's
  time to win back a level (thirteenth update); a storm adds a cost of its own, the levels it takes at once, paid back
  at the cycle's own pace. At a tenth of the rate the same storm costs ten times the time.
- **The rate's own drop, without storms, is alike at two stations.** 0.67 and 0.71 of a level for a tenth of the
  rate, where a walk would drop 0.83 and a depth set by the range alone would not drop.
- **Two causes set aside on the field alone.** The slow drift runs the wrong way between the stations; starting off
  the slot's middle, as the pivot rule leaves the field, shortens its time in a slot by about the same factor at both.
- **Still open.** Half of the slower read's time at 8 or less comes from misses during the climb back, not looked at;
  one storm at one station; why the rate's own drop is 0.7 and not another number is not worked.
- **Thresholds.** The slots' widths, the storm's span against them and the climb back were worked; V2's 0.05 and V5's
  factor 2 were choices and said so.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its measured streams with the depth as the field's and the rate's together. After it
could come: "A storm takes the cycle down several levels at once and it climbs back at its own pace, ten times slower at
a tenth of the rate, so a depth read at a rate carries the storms in it; outside a storm two stations drop alike from
one rate to the other (`runs/byt/byt7.py`)." It would be recorded under R1810. That is Tom's to rule; until then the
paper stands as ruled.

**Folded in** (25 Dec 2026, Tom: "Rule and record"): not added as offered; the storm is a clause of §4's field passage,
rewritten as one account under R1810, with C4.34.

## The chain brought up to date a sixteenth time (25 Dec 2026, after BYT run 8)

*Tom: "Update the chain". What moved since the fifteenth update and the rewrite of §4's field passage under R1810, from
whether the field steps with the rate as a walk would (`plans/byt-plan.md`, run 8): run 6's data, the field and a walk
of its own shuffled one-second steps, read at one act in 1, 2, 3, 5, 10, 20 and 30 seconds. Held, not ruled; no paper
text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | Over the read rates, the depth steps as a walk's would at one station: at Fredericksburg the field steps 0.90 a tenth of the rate, as a walk of its own steps does (0.90), near the law's 0.83, though its time in a slot shrinks by 2.7 to 7.0 a level, 2.3 to 18 at the two stations, not a walk's even 4. The staircase predicted from its median time in a slot was not there (Y2 and Y3 killed). Boulder's field steps 1.27, its storm in each read's second half. |

**The moving parts, now.**
- **The step with the rate is a walk's at one station.** Over 1.5 decades of the rate the field's slope at
  Fredericksburg is its walk's, to 0.01; the field sits 0.69 to 1.00 of a level deeper than the walk at every rate. So
  the step with the rate and the depth at a rate part: the walk gives the first and not the second.
- **The median time in a slot does not give the steps.** Set against the cycle's time it named the depth near which the
  cycle settles in runs 5 and 6; it put the steps at the wrong rates here (10 held at one in two seconds where it said
  it would not).
- **Local drops scatter.** Even the walk's drop over one or two factors of the rate ranges 0.47 to 0.87 where the law
  gives 0.58; a test of the step has to take the slope over a span, not a drop between two rates.
- **Still open.** Why the field's slope is a walk's when its time in a slot is not; one station with no storm; one
  shuffle; Boulder's 1.27 with its storm.
- **Thresholds.** The law's step was worked; Y1's band ±0.13 and Y2's and Y3's lines (midway) were choices and said
  so; the lines fell inside the walk's own scatter, seen only after.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "Whether K is
too small is physics' to say" ends its field passage: "Whether the depth steps with the rate as a walk's would, a
quarter of log₂ 10 for each tenth, is not settled: the steps measured are 0.7 to 1.0." That sentence could become: "At
one station with no storm in the span, read at one act in one to thirty seconds, the depth steps 0.90 for each tenth of
the rate, as a walk made of the field's own steps does, though the field's time in a slot does not shrink as a walk's
does level by level (`runs/byt/byt8.py`)." CLAUDE.md's R1810 clause "Whether a walk's law gives its step with rate is
open: never say it does, nor that it does not" could become: "A stream's step with rate can be a walk's where its time
in a slot is not: say so only where it was measured against a walk of the stream's own steps." It would be recorded
under R1810. That is Tom's to rule; until then the paper stands as ruled.

**Put right** (25 Dec 2026, before the sentence was added): the step-6 row had the field's time in a slot shrinking by
"2.6 to 18 a level"; run 8's worked step gives 2.7 to 7.0 at Fredericksburg and 2.3 to 18 at the two stations
(Boulder's 2.31 from 10 to 9).

**Added** (25 Dec 2026, Tom: "Add and record"): the §4 sentence in place of the open walk sentence, with C4.35, and
the R1810 clause in CLAUDE.md and the full rule.

**Withdrawn** (25 Dec 2026, Tom: "Fix and record", after BYT run 10): the added sentence and clause rested on
Fredericksburg's 2024 read with local bursts in; cleaned, the field steps 1.22 a tenth of the rate, and walks read so
step 0.63 to 1.00. §4 and R1810 now say so.

## The chain brought up to date a seventeenth time (25 Dec 2026, after BYT runs 9 to 11 and 5c, and FKP run 1)

*Tom: "Yes" (to "Update the chain?"). What moved since the sixteenth update: Fredericksburg's local bursts found and
taken out (BYT runs 9 and 10, the check of runs 2 to 4's data, run 5c; R1810's rule), why the cleaned field steps as it
does with the rate (run 11), and the levels demo's found panel (`plans/fkp-plan.md`, run 1). Held, not ruled; no paper
text changed.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | The sixteenth update's walk step was the bursts': cleaned, Fredericksburg steps 1.22 a tenth of the rate, not 0.90, and a walk read by the cycle steps 0.63 to 1.00 from one step set to the next (run 10; §4 and R1810 say so). Set on the value at each step deeper, in place of a quarter of the old slot toward it, the cycle steps 0.89 there, near n\*'s 0.78 (run 11): most of the extra step is where the cycle puts its pivot, not the field's time in a slot. At Boulder the same change leaves 1.07 against n\*'s 0.81. At one act a second, cleaned, Fredericksburg settles at 10.05 from 60 days in, not 9.69 (run 5c, C4.32). |
| 7 | K is handed down: about 1.16√m times the K above, a level. | Every level of the demo's nest can find its K from its own count, with no search and no exact values: it lands a few percent above the searched K at each level (0.95 to 1.09 a step, 1.03 on the mean), which compounds down the nest, to 1.37 at the parts of 2⁸ and 1.45 at the level above them (FKP O1 killed: its 10% line was not worked through the compounding). With one criterion moved by the whole's count, every level takes the same ratio to the one above, and the criterion is the composition law's, set by q and the number of levels alone (0.98 to 1.00 of it; 4·4, 8·8 and 16·16 within 2%). |
| 9 | Each level throttled to its own limit, the whole holds less often (0.20 to 0.32). | Found, not searched, the whole misses the same: 0.253 to 0.331 at a fifth allowed, within 0.017 of the searched panel's. Handed one criterion, it misses 0.200 exactly; a deep nest so held pays at its parts, about 3.4 times one factor's K at six levels of pairs and 6.2 at eight (the law's 2.5 and 4.3, the staircase's few percent compounding again). |

**The moving parts, now.**
- **Which way K flows has a working answer in the demo.** The parts' K bounds the levels above (cfk2); the criterion
  flows down. Handed from the whole's own count, one criterion is enough at any depth, and it is not chosen: it is set
  by q and the depth. What a nest costs for holding its whole is then paid at the parts, more with every level.
- **The cycle's own staircase sits a few percent high.** At one level it hardly shows (CFK run 1; FKP's single levels
  1.04 to 1.10, and 0.95 at 256 parts with a tenth allowed); down a nest it multiplies. A threshold on a nest has to be worked through it.
- **The field's step with the rate is partly the cycle's.** Where the pivot goes on a step deeper moves the step as
  much as the field does; which placement is the paper's is settled (run 2's), and the controls are not new cycles.
  Boulder's step stays above n\*'s with the pivot centred, its storm in the span.
- **Data first.** A station's unflagged one-second changes over 20 nT are taken as local until another station shows
  them (R1810); runs 2 to 4's data have one such burst, at Honolulu, and none moves a recorded figure.
- **Still open.** Why Boulder steps 1.07 with the pivot centred; one station with no storm; what in a thing, if
  anything, does what the found panel does (R1809: nothing here says a thing does).
- **Thresholds.** FKP's O1 band (10%) and H3's (15%) were choices; H1 and H2 were worked from the law; O1's was not
  worked through the compounding, said so in the run's record. Run 11's V1 and V2 lines were
  carried from runs 9 and 10, choices, and said so.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "If a thing is
written in levels", after "the criterion handed down being the whole setting its middles' K.", could add: "In a nest of
any depth one criterion, moved by the whole's own count, holds the whole at its allowed misses; it is the one the
composition gives, set by the share allowed and the number of levels alone, and a deep nest so held needs its parts
finer than scaling every level by one factor (`nested-levels.html`, `runs/fkp/check.mjs`)." And the field passage, after
"so no one walk measures the step (`runs/byt/byt10.py`).", could add: "Most of the 1.22 is where the cycle puts its
pivot on a step deeper: set on the value instead, the field steps 0.89, near what its times in a slot give (0.78)
(`runs/byt/byt11.py`)." Each would take a claims row and be recorded under R1809 and R1810. That is Tom's to rule; until
then the paper stands as ruled.

**Added** (25 Dec 2026, Tom: "yes"): both sentences in §4, with "the whole's share put in" added to the first, so that
the nest is not read as giving its own share, and Boulder's 1.07 against 0.81 to the second, so that it is not read as
both stations'; C4.16 and C4.35 extended; recorded under R1809 and R1810.

**Answered** (25 Dec 2026, BYT run 12; Tom: "Add and record"): Boulder's 1.07 with the pivot set on the value is the
climb back from its 10 and 11 May storm; with those two days taken out it steps 0.763, below n\*'s 0.806. §4's clause
says so.

## The chain brought up to date an eighteenth time (25 Dec 2026, after BYT run 12)

*Tom: "Update the chain". What moved since the seventeenth update: how much of Boulder's step is its storm
(`plans/byt-plan.md`, run 12), and the two clauses added to §4 since. Held, not ruled.*

| # | Step | What moved |
| --- | --- | --- |
| 6 | Each read is throttled to the least K that keeps the level above holding. | Boulder's 1.07 with the pivot set on the value is all its storm's: with 10 and 11 May taken out and the field joined it steps 0.763, below n\*'s 0.806 (run 12; §4 says so). At every rate the storm sent the cycle to 7, and the climb back was near the fastest the rule allows: back at 9 after 2.3 days at one act a second and 32.6 at one in thirty (fastest 1.0 and 31.1), not back at 10 in the span at one in 20 and 30. Both predictions were killed the other way: the plan took the cycle's level after the storm as n\*, and it sits 0.6 to 1.1 above. |

**The moving parts, now.**
- **What the field's step with the rate was not.** Four things in turn looked like the field's: a walk's law (no one
  walk measures it, run 10); Fredericksburg's local bursts (runs 9 and 10); where the cycle puts its pivot on a step
  deeper (run 11); and a storm's climb back (run 12). With these out, the centre cycle steps 0.76 at Boulder against
  n\*'s 0.81, and 0.89 at Fredericksburg against 0.78. What is left of the step is near what the field's times in a slot
  give.
- **The cycle carries a storm as long as its climb lasts.** Each level deeper takes about four times the reads of the
  one before to win back, and the reads are counted in acts, so a slower read carries a shock longer: days at one act a
  second, months at one in thirty. A depth over a span with a storm in it is the stream's, the rate's and the cycle's
  history together.
- **A with-and-without comparison has noise of its own.** Taking out a day that cost the cycle about a level moved
  Fredericksburg's later means by up to 0.43 and its slope over the half by 0.08, from the cycle's later path alone.
  Boulder's 0.31 is about four times that. No band for it was sized beforehand; the next such test should size one from
  several cuts or several starts (R1668's way).
- **Still open.** n\* over the half was computed with the storm days in, so 0.76 against 0.81 is not quite like with
  like; Fredericksburg's 0.11 above n\*; one storm at one station.
- **Thresholds.** Run 12's least cost was worked from the law, on a level that was not: the plan named the approximation
  and did not check it against run 11's figures, which had the cycle 0.2 to 0.6 above n\*. Worked with the cycle's own
  level, after the run, the fastest climb gives 0.438 against 0.519 measured. A split at the storm alone could not have
  answered, since the parts' slopes average to the whole's; that was seen before the run.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). §4 already says a storm takes the
cycle down several levels at once and that it climbs back ten times as slowly at a tenth of the rate (`runs/byt/byt7.py`),
and now that Boulder's 1.07 is that climb (`runs/byt/byt12.py`). CLAUDE.md's R1810 line could add: "A depth over a span
with a storm in it carries the storm as long as the cycle's climb back lasts, longer at a slower rate: never give a step
with the rate over such a span as the stream's alone." It would be recorded under R1810, with the full rule. That is
Tom's to rule; until then the rule stands as it is.

**Added** (26 Dec 2026, Tom: "yes"): the clause in CLAUDE.md's R1810 line and in the full rule in `docs/rules.md`,
recorded under R1810; §4 not changed.

**Put right** (26 Dec 2026, after BYT run 12b; Tom: "Do both"): two statements above were n\* lowered by the storm, not
the cycle's. "It sits 0.6 to 1.1 above" n\* was against n\* with the storm days in; against n\* without them Boulder's
cycle sits 0.30 to 0.57 below at every rate, and Fredericksburg's 0.20 to 0.70 below. And the first item under "Still
open" is answered: without the storm Boulder's n\* steps 0.695 and its centre cycle 0.763, like with like (run 12b, N1
and N2 held). Run 12b also showed that n\* at these depths is a thin measure: Boulder's leaves at depths 9 and 10 over
95 days fall from 24 and 70 to 1 and 4 without the two days, so a step set against n\* should be given with its count of
leaves. "What is left of the step is near what the field's times in a slot give" stands, with that caution.
Fredericksburg's gap is 0.31 without its day, not 0.11, within the path noise run 12 found. Nothing ruled changes.

## The chain brought up to date a nineteenth time (26 Dec 2026, after SHN run 1)

*Tom: "Update the chain". What moved since the eighteenth update: what a shock does to the found nest
(`plans/shn-plan.md`, run 1; `runs/shn/shn.py`), every level of five nests knocked to K = 2 at once and followed, in
both of the found panel's modes. Held, not ruled; no paper text changed. Synthetic data on the series' own model.*

| # | Step | What moved |
| --- | --- | --- |
| 7 | K is handed down: about 1.16√m times the K above, a level. | With each level to its own limit, a shock that knocks every level to 2 is undone top first, since each level counts against the one above: the top is back in 62 to 68 acts and each level below 25 to 61 acts after the one above. A level adds a time, not a factor: the parts of eight levels of pairs are back in 320 acts against 179 for four, 1.79 times (the law's 1.76), where BYT's cycle takes about four times as long for each level deeper. |
| 9 | Each level throttled to its own limit, the whole holds less often (0.20 to 0.32). | Handed one criterion from the whole's count, the criterion carries the shock. Pushed to between a sixth and a thirtieth of where it settled while the whole misses, and to its floor at six and eight levels, it lets the parts climb 2.2 to 7.3 doublings too fine; the whole then misses 0.05 to 0.11 over acts 100 to 300, far under its 0.2. The parts come back 2.4 to 3.9 times as late as with each level to its own limit (386 to 779 acts), and the criterion within 336 to 502. From act 1,000 on the whole misses 0.200 again: the carrying ends. |

**The moving parts, now.**
- **Which way K flows, after a shock.** The parts' K still bounds the levels above, and the criterion still flows down.
  What a shock shows is the order of the climb back: top first, each level a steady time after the one above, because
  each level's count is against the level above's K. That is the order of the counts, not a third direction.
- **A handed criterion pays for a shock twice.** Once in the misses during the shock and once in parts held too fine
  after it, the more the deeper the nest. Holding the whole at its share by one criterion is bought with that.
- **Two climbs, two laws.** The found staircase moves log₂ K at a steady rate, so depth adds time; BYT's cycle wins a
  level with credits of 1/W(n), W about quadrupling, so depth multiplies it. Both are rules put in, and which a thing
  would have, if any, is not said (R1809).
- **Still open.** Why the mean-field law runs fast: every level came back later than it gives, 6% to 40% with each level
  to its own limit and 17% to 94% handed, most at the top of the deep nests. How much of the deep nests' overshoot is the
  floor's (0.005, put in; reached at six and eight levels). What in a thing, if anything, does what the found panel does.
- **Thresholds.** S1's band (1.4 to 2.5) and the 40% lines of S2 and S5 were choices, said so in the plan; the law's
  figures under them were worked from the composition law before the run. S2 held at its edge, 40% at one level.

**What the ruled text would need, if this were ruled** (offered, held; not ruled). *Reads and Writes* §4 "If a thing is
written in levels", after "(`nested-levels.html`, `runs/fkp/check.mjs`).", could add: "A shock that knocks every level
coarse is undone top first, each level a steady time after the one above, where each finds its own limit; held by one
criterion from the whole's count, the criterion carries the shock: pushed low while the whole misses, it lets the parts
climb past where they settled, and they come back two to four times as late (`runs/shn/shn.py`)." It would take C4.16
extended and be recorded under R1809. That is Tom's to rule; until then the paper stands as ruled.

**Added** (26 Dec 2026, Tom: "Add and record"): the sentence in §4 as offered; C4.16 extended and the state page's
line with it; recorded under R1809.

**Answered** (26 Dec 2026, SHN run 2; Tom: "Work out why the law runs fast"): the first item under "Still open" is
the grid. Above the parts a level's input lies on the grid of the lumped values below it, and while the K's are small
its errors are not even and independent, so it misses less often than the law gives and climbs late. With the grid
taken away, by the law's miss chance drawn at each seed's K's or by dither, every level comes back with the law. The
grid also accounts for about half of the few percent the seventeenth update's "staircase sits a few percent high" found,
the noise of single acts the rest. One measure at one nest was left unsettled (G4, `plans/shn-plan.md`).

## Refinements since, held with it

**The whole is the one** (Tom: "so discreteness is maximum a 1 and minimum at the limit.   that is a continuous
transition right there."; "yes, 1 would logically be the whole."). J falls from the whole's K toward 0 in the limit
with no jump: every step is smaller than the last, about π²/(6K³), so the transition is graded, a ladder whose rungs
close up only at the limit. The whole, one thing, is the most discrete level; read into its parts level by level, the
count grows from 1 and J falls. The 1 is a count, not a K: the whole is still read with K of 2 or more (R1803), its K
physics' (R1801). The whole's J is shared among its parts: the count at a level times its J is 0.0128, 0.0091, 0.0065,
0.0046 down the 4³ chain (K 8, 19, 45, 107), falling about 1.4 a level, 1.16² the written level's cost; written once,
64 × J(73) = 0.0099. There is no absolute top: every part is a whole to its own read (R1764).

**A ladder of relation spaces** (Tom: "could this be reframed as a relation space itself"). Not itself one. Held
against missed, sinc²(π/2K) + J = 1, makes a chord: held equals missed at K = 1.129, between the one and the first read,
so every read of K 2 or more holds more than it misses, and held over missed, about 12K²/π², grows with the count at a
level (77, 110, 154, 218 a part down the 4³ chain). But the two are pools of one conserved weight, buckets by R1689, at
most a made relation space, the read the third thing (R1752); and the levels compose by multiplying, scaling, flat in a
logarithm (R1688), not by the turn (R1686), so not a relation space by R1692. One against its parts is: each step down
is a read, a whole as home and its parts across, counted as one (R1764). So the descent is a ladder of relation spaces
joined by multiplying, the chain of them the record's (R1607). It is not R1795's nested reads, which zoom into one
thing and lose nothing; this puts many written things together, and that adds J at each level.

**J is the write's, and K the level of discreteness** (Tom: "only a write would know the distortion of it's read.";
"so k is the level of discreteness."; of the wording offered, "yes, keep it beside R1809"; "don't use word judge"):

> "J is the write's: a read holds the whole in K slots, and what it misses inside them becomes a distortion only when a
> slot is kept, at the write. So K is the level of discreteness, each level of a thing its own K. Whether a write at K
> held is told only against something finer, and what shows it is the whole going on holding."

In every run so far (R1804's, R1808's, the demo's) the error enters at the write and nowhere else. A write has only
what it kept, the true relation being what it lost, so whether it held is told against something finer (R1804); in the
demo only the exact values tell it. If ruled, §4's "J, the read's distortion" would be said as the distortion a write
at K carries, the read setting how large it can be.

**A floor and no ceiling; the sweet spot the thing's** (Tom: "can something be to discrete or to continuous, is there a
natural sweet spot"; "add it to the held notes"). Relation space has none. Each doubling of K, one bit, cuts J to the
same share of itself: J(2K)/J(K) is 0.266 at 2, 0.254 at 4, 0.251 at 8, 0.250 from 16 on to 4096, so every bit takes
three quarters of what is left (R1804) and a trade-off with one ratio at every scale has no knee (R1803: any K works,
none preferred). Too discrete is real and is a floor: below it the whole's written parts carry m·J and land in another
slot of the level above, the bound about √n finer than the whole (R1804) and more for each written level, the
aggregate's and not the stage's. Too continuous costs nothing in relation space: above the floor a finer read holds more
than the whole needs, too much only where K costs something (bits an act, R1780; a record that grows; time), and that
cost is physics'. So the sweet spot is the thing's, the least K that keeps the whole holding, and there is one only
where a whole that must hold (a criterion) and a cost of K (an economy) are both put in, step 6 of the chain, which is
why which K stays the thing's (R1796). The model adds a question: written levels never save anything in it, each making
the bottom need more K, so if things are built in levels, something else pays for the levels (each level holding as one
thing by itself, parts used again); the chain raises this and does not answer it.

**What pays for levels** (Tom: "yes, what pays for levels"; of the wording offered, "add it to the held notes"):

> "What pays for levels is the limit on what can be held between writes: an unwritten composite of m relations grows
> with m, since relations multiply, and a write bounds it at log₂ K. Written once holds most and writes least; written
> in levels holds least and writes most, so with both costed there is a sweet spot in the number of levels, its place
> physics'. Reuse pays where parts repeat."

The model had held each composite exactly and for nothing until it was written. In the series relations compose by
multiplying whole numbers, no angle added (R1697), so the exact composite grows with every part: about 6, 24, 72, 350
bits for 1, 4, 16, 64 relations each about 8 across, and 12, 46, 174, 720 at about 64 across (seeded). A write at K
replaces it with log₂ K bits. For 64 parts, the whole held at K = 8 with a fifth missed, the most held unwritten at once
(m written relations composed, about 2 log₂ K bits each) against all that is written: written once (K 76), 800 bits held
and 400 written; 8 · 8 (K 114, 35), 109 and 478; 4³ (K 169, 72, 31), 59 and 592; 2⁶ (K 319 down to 25), 33 and 964. So
with nothing bounding what is held, written once always wins; with it bounded, levels are forced once N log₂ K passes
the bound; with both costed, the number of levels has a sweet spot, where it falls physics' (R1801, R1803). The growth
is the series' own: held as angles that add, a composite would grow only as log m and the cost would all but go.
Classical: a product's word length grows with every factor, a sum's with the logarithm of the count. Two weaker payers:
reuse, an item written once serving many wholes, its parts' reads paid once (classical modularity), only where parts
repeat; and holding as one thing, a level pointed at and compared by itself, which names a benefit and not a payer, what
counts as one being the world's (R1671, R1763). Scratch run, not saved as a check.

**K flows up** (Tom: "yes, which way K flows"; of the wording offered, "ok"):

> "K flows up. Parts are written first, so the parts' K bounds every level above them: a level of m read finer than
> about K_below / 1.16√m does not hold. Read downward, the same inequality says what the parts need for a given whole;
> nothing hands K down, since no whole is there before its parts are written. Going up, the finest K that holds falls by
> about 1.16√m a level until it reaches 2, the coarsest read, so the parts' K sets how many levels a thing can have and
> how large it can be, about (K_parts / 1.16 K_whole)² parts at one level, and the whole, the one, is where K runs down
> to the bit."

The largest whole that holds with a fifth missed, parts written at K_p and the whole read at K_w, against (K_p / 1.16
K_w)²: at K_w = 2, 43 (48), 757 (761), 3,137 (3,044) for K_p = 16, 64, 128; at 4, 9 (12), 187 (190), 801 (761); at 8, 1
(3), 47 (48), 200 (190). Going up from the parts four at a time, each level read at the finest K that still holds: from
64, K 27, 11, 4 (three levels, 64 parts); from 256, 111, 47, 21, 9, 3 (five, 1,024); from 1,024, 449, 189, 77, 33, 14,
5, 2 (seven, 16,384), each level about 2.3 coarser (1.16 × √4), the chain ending where the next level would need fewer
than 2 slots (R1803). So R1809's "K is handed down" is said as K bounded from below, upward; step 6, the economy, is not
needed for the top, which the parts' K sets; a level can always be read coarser than its finest, which only ends the
chain sooner, and where a cost is put in the economy still sets the sweet spot. On a criterion (a fifth missed),
independent errors and parts four at a time; scratch run (3,000 draws), not saved as a check.

**Put to a task: snapped headings** (Tom: "are we at the point we're we can put this mechanism to do real work"; "try it
in a clean demo"). For engineering the held chain is a working rule; for physics not yet, the 1.16 being the criterion's
(R1802), the errors' independence put in, and no number of the series' own (R1698). `snap-path.html` puts it to drawing
with snapped headings: a path of m turns, each snapped to K directions, its last heading read at the heading's K.
Snapped by the rule, round(1.16√m × the heading's K), the path ends facing another slot 0.189 to 0.209 of the time for
every m from 4 to 256 and every heading K of 4, 8 and 16 (20,000 paths each), with turns spread within a third of a half
turn either way, not over the whole half turn the 1.16 was found on; snapped at a fixed 16 it runs from 0.12 to 0.92. So
the rule carries to a paint it was not found on, as it should, the lumping error being even over a slot whatever the
paint once the slots are finer than its spread. Classical as a rule (word-length choice; half a bit more per doubling of
terms, Widrow 1956). A browser that zooms into a list is not this: reads one inside another lose nothing (R1795).

**Correlated parts** (Tom: "test correlated turns"; of the wording offered, "add it to the held notes"):

> "The √m needs the writes' errors independent, not the parts: parts that differ from one to the next by about a slot or
> more give independent errors however correlated they are, and a finer K makes them so. Parts alike to within a slot
> write the same error each time, and then K must grow as m, not √m. Whether a thing's parts are alike to within a slot
> is physics'."

Snapped headings as in `snap-path.html` (the heading read at K = 8, a fifth missed, 4,000 paths a setting, seed 3), each
turn correlated with the one before by ρ (Gaussian, the demo's spread), ρ = 1 the same turn all along, an arc. By the
rule, the miss for m = 16, 64, 256: 0.205, 0.186, 0.198 at ρ = 0; 0.201, 0.202, 0.200 at 0.5; 0.192, 0.215, 0.200 at
0.9; 0.203, 0.204, 0.195 at 0.99; 0.336, 0.215, 0.201 at 0.999; 0.700, 0.851, 0.932 for an arc. The K needed for a
fifth: 38, 71, 142 at ρ = 0 (m^0.48); 40, 73, 147 at 0.5; 37, 78, 148 at 0.9; 38, 75, 145 at 0.99; 52, 78, 145 at 0.999
(m^0.37); 158, 643, 2,520 for an arc (m^1.00). The next snaps' errors correlate −0.003 to +0.084 up to ρ = 0.999, +1.000
for an arc; at ρ = 0.99 by the snap's K, +0.55 at 8, +0.24 at 16, +0.01 at 32, none from 64 on. So a snap's error
depends on where the turn falls in its slot, and neighbours a slot or more apart fall at unrelated places; near-arcs
fail on short paths and come back on long ones as the turns wander. Classical: quantization error is noise independent
of the input only when the input moves by more than a step between samples (Widrow 1956); a constant input gives a
coherent error, which engineering meets with dither or by carrying each error into the next step (noise shaping, error
diffusion). This sharpens R1804's "independent errors", physics' question, to whether a thing's parts are alike to
within a slot. Scratch run, not saved as a check.

**A cycle's own leftover** (Tom: "I'm interested in the read write cycle.   what can it do now with our framing."; "its
own leftover"; "record the leftover"):

> "A cycle tells whether its last write held by reading the thing again: about the kept slot's middle and one bit finer
> than it wrote, the leftover lies in a slot by home exactly when the write held, and the slot it lies in tells by how
> many slots it missed. At the write's own K the next read cannot tell, its edges falling at the old slots' middles. A
> cycle that reads only changes never reads the thing again, so nothing it reads holds its drift. The finer read a write
> is told against can be the cycle's own next act."

`runs/written-levels/leftover.py` (output `leftover.txt`, exact: turns in whole parts of a turn divisible by every K, so
no tie at an edge; 200,000 paths a setting). Snapped headings, the whole kept at the heading's K and its slot's middle
the next pivot, the whole read again about it with the pivot an edge. For m = 16, 64, 64, 256 and heading K 8, 8, 8, 16,
with the parts at 37, 74, 24, 64 (and 16 for m = 16): the write held 0.803, 0.802, 0.456, 0.324 (0.546); at the
heading's own K the leftover lay by home 0.996, 0.996, 0.776, 0.595 (0.868) of the time, and of those held only 0.806,
0.806, 0.587, 0.545 (0.629), so the next read at the same K tells nothing of whether the write held; one bit finer, the
leftover lay by home exactly when the write held, and the slot it lay in gave the slots missed, every path (a miss of
half the ring, +4 or −4 at K = 8, one place either way). A carried cycle reading only the parts: the largest correlation
of a part's read with the whole's drift 0.032, the drift's variance 0.98 of m(slot)²/12, as R1804. Near definitional: a
partition refined by one bit holds the old edges, as a successive-approximation converter compares at them. What it
adds: the held "told only against something finer" sharpened to one bit finer, exact; the finer read the cycle's own
next act, at K = 2 inside each slot the handover's bit, so the next bit is also the check on the last write; and only
where the cycle reads the thing again. The browse of `browse-cycle.html` is of that kind, the stream read again each act
about the kept middle (§5), so its J does not build.

**A cycle finding its own K** (Tom: "back to the cycle"; "plan the cycle finding its own K"; `plans/cfk-plan.md`,
`runs/cfk/cfk.py`, five predictions committed first, all held). Counting its own misses by the leftover read one bit
finer and moving its K by a staircase, the cycle found the parts' K at 1.16 to 1.26 √m times the whole's at a fifth
missed and 2.31 to 2.48 at a tenth (slope in m 0.48 to 0.51), and with the parts' K fixed at 64 the whole's K at 0.94 to
0.96 of 64 / (1.16 √m): K flows up, found by the cycle. The √m is the composition's; the constant the criterion's, about
0.23 over the miss rate, set by the staircase's steps. So the finer read a write is told against can be the cycle's own
next act, and with it the cycle finds the K its writes need; what it cannot find is the criterion.

**The criterion handed down** (Tom, of handing the criterion down a nest of cycles: "yes"; `plans/cfk-plan.md` run 2,
`runs/cfk/cfk2.py`, five predictions committed first, all held). In a nest of two cycles, each moved by its own count,
the middles' criterion found from the whole's count settled within 0.5% to 10% of the composition law's, q₂ = c /
√((q₃/A)² − c) with A = √(m₁m₂) · K₃/K₁ and c = 0.0529; two nests with one A handed down one criterion (within 2%); a
finer top asked finer middles; and with the parts' K too coarse to hold the whole written flat (A = 2) the middles'
criterion ran to its cap and the whole missed 0.48. So only the top's criterion is chosen, the whole, the one; every
level below finds its own from the level above, within the bound the parts' K sets. Handing the criterion down is the
whole setting the middles' K through them; the law is an error budget, classical.

**A nest with no chosen number** (Tom: "plan the nest run"; `plans/cfk-plan.md` run 3, `runs/cfk/cfk3.py`, five
predictions committed first, four held, one killed as written). With the whole's criterion its own J, q₃ = J(K₃), and
the middles' handed down from the whole's count, the nest held its whole at its own J (0.99 to 1.00), the handed-down
criterion within 5% to 8% of run 2's law, the same for one J(K₃)/A; a whole read twice as finely needed parts eight
times finer, the parts' K needed growing as the cube of the whole's, about 0.28 √(m₁m₂) K₃³. So R1809's one chosen
number, the whole's criterion, can be its own J: nothing numeric is then chosen in the nest, and what is left is the
thing's, its parts' and whole's K and its part counts. The bound past which no criterion holds was not cleanly tested
(the kill thresholds mis-set). A premise with no number in it; held, not ruled.

**The bound, tested** (Tom: "plan run 4"; `plans/cfk-plan.md` run 4, `runs/cfk/cfk4.py`, five predictions committed
first, four held, M3 killed as written). Under its own J a nest holds its whole exactly when its parts could hold it
written flat at that J, K₁ > 0.230 √(m₁m₂) K₃/J(K₃): above, the whole missed 1.00 to 1.01 times J; below, it missed at
its parts' floor (1.01 to 1.03 times 0.230 A), above J; the bound grew 7.97 times for the whole's K doubled, the cube.
So with nothing numeric chosen a whole is limited by its parts alone, K flowing up as R1809's conditional has it. M3's
threshold on the middles' criterion was guessed, not worked from the staircase. Held, not ruled.

**The closed nest** (Tom: "plan the closed nest"; `plans/cfk-plan.md` run 5, `runs/cfk/cfk5.py`, six predictions
committed first, five held, N1 killed on a run too short to settle). With the whole finding its K by its own J, closed
as handed (the middles' criterion from the whole's count) it holds its whole at its own J (0.98 to 1.03) but rests on a
ridge: one count fixes one number, and its two starts did not overlap, each held by the bound on the middles' criterion
it began by. Closed level by level (every level its own J) it is determined, K by the cube root at each level, and
coarse: parts at 2²⁰ give a whole of about 6. Either way the whole's K stays under what its parts, its jitter and its
middles' finest allow. So R1809's whole can find its own K or set its middles', not both from one count; held, not
ruled.

**What picks the point** (Tom: "plan what picks the point"; `plans/cfk-plan.md` run 6, `runs/cfk/cfk6.py`, five
predictions committed first, four held, W1 killed on a start transient). Closed as handed, the nest's two cycles keep a
line, log₂ q₂ + 0.4 log₂ K₃, set by the start and the ratio of their steps, both the script's; the nest rests where it
meets the ridge (five lines, within 4%; the same start with the step ratio doubled rests at 14.9 not 16). Handing the
whole's own J down as the middles' criterion leaves nothing to pick: determined from either start, the whole's K the
fifth root of the parts' (within 3%). So the closure with no number and no start in it is each level taking the J of the
level above as its criterion. A count fixes one number. Held, not ruled.

**The J flowing down over three levels** (Tom: "plan the third level"; `plans/cfk-plan.md` run 7, `runs/cfk/cfk7.py`,
four predictions committed first, all held). Each level taking the J of the level above as its criterion, a nest of
three written levels is determined from either start, every level's K within 3% of the laws compounded and every level
held at the J of the level above (0.999 to 1.019); the whole's K the eleventh root of the parts' (slope 0.0926 against
0.0937), as two levels gave the fifth. A premise with no number in it; held, not ruled.

## If ruled

§4 beside "J in an aggregate" and "J and the count of facings"; the scratch run saved as a check in
`runs/facings-write/`; a claim row or two; the state page's limits. The pieces are classical (quantization noise adds
through a chain, as in word-length choice for fixed-point filters; Widrow 1956); the assembly not searched; no new
number (R1698).
