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
| what the smoke test checks, part by part | `docs/tests.md` |
| the rulings in full, with Tom's words | `papers/serial-parallel-nowhere.md` (SPN), Appendix A and the R-list |

When a change adds something a later session needs, put its account in `docs/files.md` under its file, dated, in the voice
those have, and the ruling in SPN; a new standing rule also goes in this file in a line.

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
- `read-write.html`: **the read–write cycle, running** (a stream through the cycle: K equal-heat slots, the write kept and the pivot moved, against the carried mean, a log filter and the exact median)
- `byte-synthesis.html`: **a byte from eight reads** (BYS: parallax moves the pivot, the handover the paint; one byte)
- `ttc.html`: **two engines, one push** (TTC's runs as a page: the pool engine against a DHV referee on the tilt table)
- `thin.html`, `ladder.html`, `sky.html`: **the physics correspondence**
- `play-points.html`, `play-resolve.html`, `play-ladder.html`, `play-sky.html`: **gameplay sketches**
- `play-marbles.html`: **a bowl of marbles**
- `flight.html`: **the corner in flight**
- `pool-engine.js`: **the pool engine, shared with the games page**
- `swarm-engine.js`: **the swarm engine, shared with the games page** (Shepherd; VSK's flock held as pairs)
- `demos.html`: **the list of pages**
- `essays.html`: **the essays' own page**
- `explainers.html`: **the explainers' page**
- `papers/`: **the master copies of the owner's papers**
- `runs/`: **every test's scripts and outputs, one folder a code**
- `plans/`

## Standing rules for new writing
Collected from the rulings (each tagged with the nearest ruling; the ruling and its words in `docs/files.md` and SPN).
Where two conflict, the later ruling stands. Grouped by topic on 8 Dec 2026 (Tom: "1 2 3", the third), overlaps
merged with every point and tag kept (R1424); a new rule goes at the top of its group.

### The sweep, the read and Ω
- The discrete meets a continuous stream as one package: a finite capacity (K slots), the thumb (the corner, the read's own unit, s = 1, no size) and a density map (equal shares about that unit, the exchange fixed there); each implies the others and none comes first (slots need the corner as an edge, the corner is selected only because the single vantage forces it, R1701, R1703, equal shares need the map), the pattern of R1645; the cycle repeating (the kept slot laid over the whole again) makes the map the Cauchy (CBU; Chin, Jung and Markowsky 2019), R1686's premise; never order them ("K after the thumb" withdrawn, not reversed; what K sets, focus or spread, stands); say "the discrete meets the stream through a capacity to read", never that a thing reads (R1679); no new number (R1698). (R1702, withdrawing R1661's order; refining R1701, R1700, R1657, R1645)
- The single vantage inherently forces the selected point: one vantage holds one hemisphere, no size and a finite capacity (K slots need edges, the first the corner), so the selected point, the capacity and the map are what a single vantage is (R1702's package); the forcing is the vantage's, never a thing's (R1679); in the double vantage the point is declared (V = H), not forced; say "the single vantage forces a selected point", never that it is the point or picks one (R1642, R1701); no new number (R1698). (R1703, refining R1701, R1702)
- Nothing picks a point: a thing faces, and the single vantage (R1703) forces a selected point; the facing gives the relation space its orientation (home all a, the horizon all b), and in shares the read needs nothing more (the corner s = 1 and the heat carry no scale and no point; the weight still a premise, R1686); the capacity forces *that* a point is selected (K slots need edges, the first the corner, and cannot leave a continuous paint unheld, so a slot is kept each act, never done, `plans/calibrated-capacity.md` §4); which slot is kept is the play's (R1669); "the thumb" is a metaphor for what the capacity forces (the selected point, the gap a write leaves between pivots), never a choice or a length the read holds, the scale parameter only where amounts are laid on; "take any point, pick another" describes the outcome, never an act; say "faces" as a verb (R1624), the noun "facing" the DHV's; no new number (R1698); the order is gone: capacity, thumb and map come as one package (R1702). (R1701, revising R1633, R1631, R1677)
- The Cauchy is a density map against which a read's capacity is calibrated: K slots, each 1/K of the heat, laid from the map and K alone (by the handover's signs, no total, no π); the calibration is against the stage, never the paint, so it is the same whatever arrives, moved or still, and whatever N; what the paint fills of a calibrated capacity is the play's, measured; say the capacity is calibrated against the map, naming no one who calibrates (R1332), K and the thumb one package with the map (R1702). (R1700, refining R1687, R1699, R1628)
- The read–write cycle is a complete π-free reformulation that, as stated, predicts nothing of its own (its tick and K free, its weight a premise): say so plainly, never that a run supports it over the classical account; plan no new run on it until a claim commits to a number the classical account does not give (the tick tied to something it names, or a K named before its data); a kill condition must be one the hypothesis could fail, not only a script; the work is the papers (`plans/stock-take-3-dec-2026.md`). (R1698, refining R1696, R1599)
- A cycle's error is a leftover slope: the whole's pair against the kept frame's, the quotient's half-turn slope with whole turns counted, in pairs; radians only as the writer's labelled translation; no arctangent in a read or a write (the slot by the handover's signs, a middle by inverse handovers, roots only); KSC runs 1 to 3 took the angle route and are marked so. (R1697)
- The Cauchy is the stage, how a read holds a continuous stream whole (N in K equal-heat slots, cost fixed from K whatever N), a premise and never a law the data follow: whatever a measured stream does is paint, and a count landing on the stage's slot edges shows an even paint (the play's, R1647), never the read's weight; so no data settle the weight, "find the z" sorts plays by whether they turn evenly, and paint tests (FWD, ISO, SMN, KDT, BKT and the rest) are reproductions about their plays, never the stage's evidence; the sort is `plans/stage-audit.md`. (R1695)
- Relation space is h and v; geometry is its completion: h and v as directions from a point plus sizes, the circle at V = H, angles, totals and π, not a relation space of its own; the single vantage reads relation space (no size, K slots, the π-free part of geometry: pivot and picked point, slopes, the chord, tangent addition, R1600), the double vantage completes it into geometry held whole by declaring V = H, the two splits falling together at V = H; a vantage is never the thing it holds (R1642): never say the single vantage is relation space or the double vantage is geometry; the line falls at the change of case: the single vantage has h and v (unit relations, shares, no size) and no H or V, the double vantage has H and V (breadths) declared equal. (R1694, refining R1682)
- Relation spaces are rare: one is identified, h and v (anchored, different, composed by the turn); whatever two things are anchored and turned are h and v itself (a vector's components, an oscillation's height and rate, amplitudes, polarization, an interferometer's outputs; R1693), not an analogy, a play or a relation space of its own, the play being only the paint, what the direction is of (R1636); anchored pairs under a boost or a shear (an event's time and place, energy and momentum, a free particle's place and momentum) are not relation spaces, nor are buckets; call nothing else a relation space until it is shown to be one; a Cauchy test picks h and v in some stuff, `plans/relation-spaces.md`. (R1692, R1693)
- The relation is curved at every part, so the full circle is not needed for the curve: two small shares compose with a shortfall κ s t (s + t) at every scale and pivot, and the kept weight bends at home as 1 − κs²; the circle, its total and π are the curve completed, only where the whole is declared (R1639); the one hemisphere and K slots lose no curvature; classical (Gauss, Riemann), the reading ours. (R1691, `plans/lcv-plan.md`)
- The relation itself creates the curve: every way two anchored relations stand (R1689) is a curve, carried in the weight even on the straight chord, the Cauchy that curve read in the flat slope, in three parties the space's own curvature (sign by the composition law: turn +, boost −, adding and scaling flat); flat space is what has no relation (buckets); curvature is intrinsic (Gauss), free composition gives constant curvature (Helmholtz–Lie), the reading ours; spacetime read this way is a way to think about gravity, untested. (R1690; CRV)
- Being related is not enough: a pair is a relation space when, like h and v, its parts are anchored (neither can be had without the other: an axis with the axis across it, a rate with the thing whose rate it is, an amplitude only relative to the other) and different (not two lots of the same stuff); a conserved total does not anchor two pools (parent and daughter, two isotopes, two detectors are buckets, R1681); the trade, named, gives the map through the kept form (a turn the Cauchy, a shear the even map, a boost or scaling flat in a logarithm), independently of anchoring; pick a test's data from the catalog, `plans/relation-spaces.md`. (R1688, R1689)
- The Cauchy is a density map whose purpose is to cull N into K: how the discrete interfaces with the continuous (the relation space and its map continuous, a count discrete, the cull N held in K equal-heat slots fixed from K alone); never present it as a law a count tends to or a population's distribution: a count is paint on the map, a declared size sets how it falls, and the cull at K = 2 is the map's whatever the paint. (R1687)
- The Cauchy emerges from relation space, not geometry: relation space alone gives the corner and no mean, not the Cauchy (other weights keep the exchange; the tent fold gives Bayes–Laplace a whole bit); the Cauchy is the weight of relations composed, s ⊕ t = (s + t)/(1 − st), the one linear recombination of a and b that reaches every way of standing, ends included (adding gives the even law, scaling dx/x); the handover is s ⊕ s; the angle, circle and π are a drawing of that composition at V = H; name the premise (linear recombination), never call the Cauchy derived from nothing. (R1686, `plans/cauchy-own-terms.md`)
- The relation space is what is read: the set of all possible ways two relations stand relative to each other; never say everything (or whatever) exists has a relation space, nor that nothing exists without one: the claim is about the read, not existence. (R1684, retiring that line of R1672 and R1679)
- Relation space is prior to geometry: the order is relation space, then geometry, then physics; the read is about relation space (relation a and relation b), and h and v (directions from a point) are its canonical example, not its definition; the heat, corner, exchange, K slots and bit are the relation space's, stated in a and b, never "the stage's geometry"; geometry is the completion of h and v, where sizes, the circle, angles and π come in (π geometry's and the declared totals', never the relation space's; R1694); other stuff anchored and turned is h and v itself (R1693); "take any point, pick another" is geometry's way in; *Reads and Writes* is written in that order (`papers/reads-and-writes.md`, R1683). (R1682, refining R1672, R1669, R1631, R1600, R1681)
- Relation a and relation b, never buckets: a relation space is relation a and relation b (the unit relations h and v) and every way they stand, from all a to all b, given whole; they are the two parts of one relation, so more of a is less of b (a + b = 1, the chord) with nothing added; buckets are containers, each with its own size and amount, two things (writes, R1679) that never relate, so never picture relation space as buckets (a bucket pictures a thing); home all a, the horizon all b, the exchange swaps them, the corner a = b; the SHV sizes neither (the share b/a, the thumb the corner), the DHV gives a and b sizes H and V and declares them equal (V = H), where the relation becomes amounts. (R1681, retiring R1680 and the bucket pictures of R1673, R1674, R1677, R1678, R1679)
- A thing is a write; the relation space is what is read (R1684): a relation space is two points and every way they relate (continuous, given whole, read, its geometry its own and first); a thing is a write (discrete, the slot kept, the bit, the record, R1607), the smallest one bit; never put a thing in the read or say a thing reads or owns the sweep; a bit picked implies its two ends and every way they stand, the next read (R1645); say relation space, not facing ("facing" only as the DHV's name for its quarter turn, R1637); the SHV sizes neither relation, the DHV both (V = H, R1674, R1681); writes put together (bytes, words, mass) are write geometry, N, the DHV's; K is the slots a write keeps one of. (R1679, revising R1621, R1669 to R1673)
- The river and the reservoir: N is continuously flowing water (R1620, the play's), K the reservoir, the relation space in K equal-heat slots, the whole river held at every K (R1675); never a volume (slots, no unit, R1673) and never filling over time (one act, R1541; what builds up is the record of writes, R1607); the throttle is the exchange, folding the far field onto the near, never a spillway (which discards) or a valve (a rate); water devices picture the effect only (R1672). (R1678, refining R1675, R1677)
- The corner is the thumb (R1701, R1703: the point the single vantage forces): in the SHV neither relation has a size (R1681) and the thumb is the median (R1580); the corner a = b, s = 1, is the thumb itself, half the heat each side whatever N (R1675); two equal amounts are the picture once sizes are given, a writer's step toward the DHV, which declares them equal (V = H); the corner has no unit, needs no V = H, is unmoved by the exchange and is the K = 2 read's edge (R1644). (R1677, correcting R1676; refining R1674)
- Throttled to K: the geometry a facing creates is the Cauchy heat map, which lets the read be throttled to the reader's capacity K: throttled, not truncated (K equal-heat slots, home to the horizon, the whole sweep held at every K, R1630); N is never read, only K (cost fixed from K whatever N, R1658); N enters only counted (the record of writes) or declared (V = H, the DHV), never by a read; only the Cauchy throttles so cycle after cycle (R1649). (R1675, refining R1628, R1630, R1653, R1674)
- Relation space is how two things are related; its sweep is every possible way they relate, from all one to all the other, given whole, and the geometry (heat, corner, exchange, cull) follows from it; it is not lengths (H and V are amounts placed on it; taking them for it brings in scale, V and V*/H) and not volume; it is relation a and relation b, never buckets (R1681): the chord a + b = 1 (h + v = 1, the weight greatest at a = b), no picture the thing (R1672), what moves between them the play's; "unit relations" stays the term (R204). (R1673, refining R1672, R1618 and the 9 Oct settled view)
- Relation space comes first: what the papers describe is relation space, and their pictures (circles, the baker, the beam, the eye) are human aids to conceiving it, never the thing; relation space has one geometry, universal and free to every actor and play (R1679); that geometry comes before anything else, logically, not in time (R1620); the premise is that what is read is a relation space (R1684); name Leibniz, Kant and Rovelli as echoes, the assembly ours. (R1672, revised by R1679; refining R1636, R1624)
- The pair of points is a relation space, not a thing (R1679); things (writes) can aggregate, their faces cancelling or giving a single collective face; how they aggregate is not known (physics, open): keep it that simple, no mechanism proposed. (R1671, revised by R1679; refining R1670)
- Two points, one bit: the two points are the relation space, nothing selecting them; its read is the open sweep, and what it leaves is a bit, the smallest thing (R1679); the sweep between two picked points (a locked pivot) is a second kind, no horizon, endless points between, one stage with the open sweep under the Cauchy, kept only by writes put together (two ends held); bounded sweeps are geometry's byte mechanism (with the handover, BYS's first route), parallax (a moved pivot, a carried link) the play's, giving scale; words are writes put together, faces summed cancel into the pull or give a collective face (R1671); human observation is a metaphor only, choosing and selecting things'. (R1670, revised by R1679; refining R1621, R1631, R1633, R1643, R1661, R1664, R1665, R1595)
- Geometry is free for everything: the stage prefers no end, so a write's tip is injected from outside, by the play (gravity, chemistry, anything); a write meets the stage through a discrete capacity K, the slots it keeps one of (R1679), adapted to purposes geometrically (the layout: packing about the corner, pivot, zoom); every layout is open to every thing at no cost; never ask or say who sets one (R1332); the count and the push are physics, the thing's and the play's. (R1669, refining R1663, R1655)
- Writes and the DHV are two kinds of synthesis of reads: a write, one slot kept of K (a place among K slots, the K relation space, no total); parallax or a carried link, a scale in thumbs; the DHV, every read joined into one sphere with V = H declared (the whole, the N relation space, π at the declaration); one read is neither K nor N; the record of many writes, counted, is a third way to the whole; say "reads are synthesized into" a write or the DHV, naming the kind (R1332). (R1667, refining R1660, R1664, R1665, R1666, R1640)
- Writes are parallax (R1670: narrowed to the moved pivot, the play's; a locked pivot's bounded sweeps are geometry's): a write is reads put together from moved pivots, by a shift (tangent addition, parallax, R1595; BYS's moved corners) or a stretch (the handover's doubling, a zoom), one write either way (BYS run 1); like parallax a synthesis of reads, unlike classical parallax it gives a place among K slots, not a scale in thumbs. (R1665, refining R1664, R1640)
- Reads are synthesized into writes: a read is one act and leaves one bit; a write is the slot kept, one of K, a synthesis of log₂ K reads (a byte a write of 256 slots, eight reads), made by the pivot moved (parallax) or the paint moved (the handover), one write bit for bit (BYS run 1); the bit is one read's share of a write, at K = 2 the whole of it; say "reads are synthesized into a write", naming the way, never that a read synthesizes (R1332); who holds the write is open. (R1664, refining R1644, R1653, R1660, R896)
- K has options (R1669: the layouts are geometry's, free to every thing, no setter named), mirroring instruments' settings: the thumb the zoom (where the corner sits, no one's choice, R1631, R1633), K the resolution, the packing about the corner the aperture (tighter than equal heat sharpens the corner and carries fewer bits: K = 256 at half the corner step holds 5.15 bits, not 8), the equal-heat layout the default curve, a synthesis of sweeps exposures stacked; analogies only, instruments never the eye (R1426). (R1663, refining R1661, R1662)
- K is a trade-off between the two relation spaces: small K near the K relation space (exact at K = 2, one part, holds little per sweep, more by a synthesis of sweeps), large K toward N (a wider span, (2K/π)², and a finer corner step, π/K, per sweep, at a root an inner edge and, as faces summed, about 0.234 K² parts, four times the parts a bit), K → ∞ the continuous angle, the N relation space; a large-K sweep still writes one bit (R1660): the trade-off is in what a sweep holds, not what it writes; "aperture" is a metaphor only (a telescope's, not a camera's depth of field); say "holds", not "sees". (R1662, refining R1658, R1660, R1661)
- K is not special: it is as large as it needs to be (its order after the thumb withdrawn, R1702: they come as one package); the thumb places the read (where the corner sits), K sets how focused or diffuse it is (small K a focus, at K = 2 one edge at the thumb; large K diffused, at K = 256 edges from about thumb/163 to 163 × thumb); name no setter for either (R1669, R1701); never call K the one thing a reader has; one sweep leaves a bit, the focused read, and a diffuse read in K slots is what a synthesis of log₂ K sweeps fills in. (R1661, its order withdrawn by R1702; refining R1657, R1659, R1660)
- One sweep results in a bit (restored): the sweep given whole leaves which side of the corner, the one exact compression; a word of log₂ K bits (a byte at K = 256) does not fit one sweep: it is a synthesis of log₂ K sweeps, a bit each (R1649's eight cycles a byte), held by whoever carries them, a synthesis of another kind than the DHV's, which completes the whole (R1667); WRI's and DGT's numbers are a synthesis's; never say one sweep writes a word or a byte; what K is for one read is open. (R1660, superseding R1656's one-word act; refining R1644, R1657)
- Knowing K is the connection to physics: K is the count both sides name (how finely a read is laid, the write's parts, slots or the bits a synthesis carries), unitless, so it crosses without V = H or V* (reach in thumbs, never a length); it is measured only when routes sharing no premise agree on one thing (its parts, √(πen/2) for n independent ones; its corner step, π/K; its reach, (2K/π)²; step and reach tied, range ≈ 4/w²), and what they measure is the K set for that thing, not a fixed property (R1661): one route is a reading, disagreement shows where the stage stops; what sets K (parts, mass) stays open until they agree. (R1659, refining R1657, R1658)
- K is what the read is held in, one package with the thumb and the map (R1702): the read comes from two points and has no K; one sweep's write is a bit, a word of K slots a synthesis (R1660); stage, paint and thumb are not the reader's, and once the thumb and K are set the slots' edges and the cull's reach follow; the bit (K = 2) is the one compression the pair holds exactly, K > 2 paying π or a root at inner edges, the write's price. (R1657, revised by R1661; refining R1656, R1628)
- The balance beam is a candidate mechanism for how the next act is set (a picture, never shown): its reading (A − B)/(A + B) is h − v on the chord, level at the corner, its tilt the bit of a K = 2 read; the write moves the pivot toward level by that bit, as a steelyard is levelled, no quotient formed; the step rule (halve, fixed, a gear) is its one choice, measured in BTL; *The Balance* is a retired bench, re-run before citing; what tips it need not be gravity: the tilt is the sign of h − v for any two parties, gravity the literal beam's paint, one play, never the mechanism (R1655). (R1654, R1655, refining R1653)
- The thesis in one sentence: the stage is fixed (the Cauchy heat); focused to the corner and diffuse past it (the slope chart; equal heat over unequal extent, swapped by the exchange, in every chart) it is the cull, holding endless paint K at a time whatever N, as the dials browse it; K = 2 is the bit; a write keeps one slot and leaves a bit, and the handover lays the kept slot over the whole sweep again, the next act on the same stage; the cull does not create the bit (the write keeps a slot, the bit records which); classical pieces, the assembly ours; R1598 says how it is tested. (R1653, gathering R1575, R1629, R1644, R1647, R1648)
- The bit, the number system and the Cauchy are one structure: on slopes eight cycles read a byte (w ↦ ±w²⁵⁶), tangent addition adds mod 1 with carries, w ↦ ±wᵏ multiplies by k, radices mix; the arithmetic is exact under every law, and the Cauchy is the one law it leaves unchanged (Haar through the Cayley map), the same fact that makes the bits fair and independent; say it moves the premise (the law adding and doubling leave unchanged), not removes it; classical pieces, the assembly ours, a reproduction (R1598). Checked (CBU run 5): the arithmetic exact in fractions under every law; the half-Cauchy unchanged by adding a slope (5·10⁻³⁸), the rivals moved 0.13 to 0.46; rivals' bytes 7.50 to 7.97 bits, all leaning; every LIGO and KiDS byte exact, no root or call. Its shape (CBU run 6): home zero, the exchange negation, the corner order 2, the K slots Z/K, rational edges only home and the corner (Niven); halving and division by k need a root of degree k and a k-way choice (a write), a product of two numbers no continuous map; float chains lose half a bit per doubling. On a plane (CBU run 7): two slopes as two bytes lean (0.0817 bits); the word (face, ring by q against rational edges, bearing by the bit cycle) is equal-area with no root, every GBM burst's word exact. As a system for the cycle (CNS runs 1 and 2): the type exact; the kept bit undoes the doubling in fractions (1 + double(a)² a rational square; 4,000 slopes read and written back exactly); the read's sum tends to the Cauchy as |c₁|ⁿ (Lévy, Kawada–Itô), the writer's to the Gaussian as 1/√n; the thumb sets the pace, fastest at the median. (R1649, refining R1647, R1602)
- The pair's two ends are not alike: in the slope chart home (heat greatest) and the horizon (heat nothing, where the facing meets the next and each write's old corner lands); the exchange swaps them, so which is home is the chart's choice (on the chord both ends 1, the corner 2; flat in the angle chart); through the pair a read of capacity K meets infinity, its last slot's far edge the horizon, reached in K equal steps at 1/K of the heat, met again every cycle. Never "rotation" of a read (the DHV's, V = H; say the horizon); K is slots, log₂ K bits; reached, never resolved (R1630). (R1648, refining R1647)
- One pair, two uses: bits are read as a continuum and written as a choice (the gloss; never "read continuously", the paint's word, R1620; never call the read a continuous bit, "bit" is the record, R1644): the pair {0, 1} is the same in both acts; read, its ends bound the relation space between any two parties empty and full relative to each other (lengths, counts, amplitudes, shares), the Cauchy heat map over it, the corner their equal share; written, the record keeps one end, and the old corner becomes the other end of the next read, laid on the last write; only under the Cauchy is that geometry the same again (CBU); the stage the same for any parties, an even fill the play's, measured; name the classical pieces (convex hull, superposition and measurement). (R1647, refining R1643, R1645)
- A bit is two poles and the relation space between them, a pivot and a picked point (R1633): the read's frame is the chord between the poles (h + v = 1, the weight dh/(h² + v²), the corner its midpoint, the exchange s ↔ 1/s), with no plane, right angle or arc; the Thales semicircle on them is the DHV's drawing (V = H); the weight stays a premise, statable without an angle as a smooth rational one-bit cycle with the exchange (CBU: k = 2 within the Cauchy family, checked; uniqueness over all densities classical, Chin, Jung and Markowsky 2019, its identity checked in CBU run 2; with the tie named, a value on an edge goes up, the table-free reader matches BIT exactly and reads 3 to 4 bits deeper in float64 than the arctangent, its depth the first steps' rounding carried (CBU run 3); the corner's turn carries Bayes–Laplace to the posit's Pareto, keeping only the Cauchy), its map tangent addition's algebra (R1601), π at the total (R1639). (R1646)
- The cycle alternates between a bit and the sweep over it, each implying the other: a write leaves a bit and, by moving the pivot, fixes the next sweep's 0 and 1 (never "collapses" the old sweep); a bit picked implies its relation space (two values, two parties, the sweep centred on the pick), which is the next read; the bit implies the space, never its weight: the Cauchy's weight is the even turn's, a premise (the v41 review); the read, continuous and whole, leaves a bit in turn; say nothing carries the discrete over to the continuous, the pick implies it; name the classical pieces (superposition, the interval of chances, the convex hull); the reading is ours. (R1645, refining R1587)
- One read–write cycle, operationally: the sweep is the thumb's complete relation space, held by the Cauchy home to infinity in the reader's K slots; the read is one discrete act with a continuous map, given whole (say "one act", never that it processes or takes time); it leaves a discrete write (never "results in"), whose record is 1 bit (two named ends), log₂ K bits (which of K slots) a synthesis of log₂ K cycles (R1660); the bit counts the write and is not a write (one read's share of it, R1664); the corner is the first bit; the count needs no total (the slots' equality, a ratio); this is one cycle, not the world-is-cycles hypothesis (its handle TCK); claim the assembly only. Measured (BIT run 1, LIGO and KiDS, K = 2 to 64): the Cauchy's slots, fixed from K alone, within 3·10⁻⁵ to 2.6·10⁻⁴ bits of log₂ K; the chord's, rational, no π, all but 0.03 (exact limit 0.0310378); the doublings about a bit lost a doubling of K past 16; say it as a reproduction (equal slots carry the most bits: the quantile quantizer). When counting data in slots, allow for exact ties at edges a symmetry fixes (the corner s = 1: 553 KiDS float32 slopes; numpy's tan(π/4) is one ulp below 1, the π-free corner exact). (R1644; BIT run 1)
- The sweep is the unit of observation, given whole and at once (never iterated, indexed or a running total, as the arctangent implies) and indivisible: no part of it is a sweep (R1670: the open sweep; the sweep between two picked points is a second kind) (a piece loses home or the horizon, and the exchange that fixes the corner); a part laid on it is an address or a slot, the play; smallest as a unit, not a size, a density map over every value between 0 and 1 whose symmetry fixes the near/far border; its ends are the bit's 0 and 1, the bit a write's unit, the sweep a read's (one pair, two uses, R1647); the corner, median, missing mean and cull follow from it, scale and mass do not (R1640); in log-odds its weight is the hyperbolic secant, Jeffreys's at twice the scale; claim the assembly only. (R1643)
- The total has two routes, one number: integrated directly on the chord, ∫₀¹ dh/(h² + v²), each point a fraction (float64 rounding at 20 Gauss–Legendre points, 12 split at the corner; exact Simpson at m⁻⁶), or by the round trip, the hemisphere's arc ∫₋₁¹ dx/√(1 − x²) halved (still 0.014 off at 40 points, about 1/n); say the result does not change, only the route, the chord's needing no root, no transcendental call and no second hemisphere, and the total a completion on both (R1639). (SWD run 1; Tom: "right, the result does not change just the route to it")
- The total on the chord is a proper integral (both ends reached, no ∞ declared) whose value is the one chart-free number the angle's chart names π/2; writing 1.5707963… does not remove π, and evaluating it is a completion: never say the total has no π or that a read or the SHV has it; the read's operations (heat, ratios, corner, composition) stay rational and π-free. The thumb, the reference gap between pivot and picked point, is not a write; a link carried between pivots is. (R1639, refining R1633, R1126)
- In a read there is no half turn or quarter turn, only the Cauchy heat map: say "the heat map" or "the relation space from h to v"; "quarter turn" is the DHV's name for a facing (rotation needs the unit circle, V = H), kept only where a writer or the DHV speaks, marked as theirs. (R1637, refining R1106)
- The read has a pivot and a picked point, nothing more: their gap is the thumb, which sets up the relation space between h and v; never say a read picks, chooses, sets or holds H (a picked H implies a missing V), and give it no V; H is the thumb named as a length, the writer's. The relation space integrated on the chord, ∫₀¹ dh/(h² + v²), is a proper integral, both ends reached (the vertical is h = 0, an end of the chord), no ∞ declared; its value is the one chart-free total, which the angle's chart names π/2 (where the vertical is s = ∞ and must be declared). 1.5707963… renames it and does not remove π: the total is a completion (the arctangent or a limit), so never say it has no π or that the read has it; the chord gives a compact coordinate and a rational, root-free integrand. (R1633, refined by R1639; refining R1603, R1631; superseding R533's and R226's reader side)
- The Cauchy lets a discrete capacity K hold the whole sweep, home to infinity: infinity is the last slot's far edge, a place reached in K equal steps of the turn, costing one slot of 1/K the heat; say what is the Cauchy's own (every slot used alike, both ends reached by finitely many even slots, the ends mirrored), and never that it resolves infinity: past the last edge distance is the writer's to count. (R1630, refining R1575)
- The size of the cull is H, its reach set by K (edges H·tan(jπ/2K), about H·π/(2K) to H·2K/π, centred on H on a logarithmic scale); for a physical object H is its own extent; N gives the cull no size. (R1629)
- K is the capacity to read (R1575's K): a physical object knows only its own extent and its K, never N or its place among others (the lighthouse knows its own shadow); K against the Cauchy makes the thesis operational: say where a read's K goes and what each allocation wins or costs, at the size measured (KAL), and claim it different only as far as searched. (R1628)
- The universe paints continuously; each new thumb creates a new read–write cycle: the read is a discrete act (one thumb, no duration), its map continuous; time is counted in cycles, between acts, where the writes are; how a reader holds its pivots (a link carried, a step taken) is its adaptation, not the geometry's or the universe's. (R1620, refining R1587)
- h, v and 1 are the foundation of both vantages, which arrange the pieces differently: one weight on the relation space, its derivative (the heat) rational in every chart but the angle's and the read's, the chain rule the change of chart, its integral π/2 the same in all, declared; the angle flattens the weight by making its coordinate an inverse-trigonometric function of the slope, every nonzero rational slope's angle transcendental (Lindemann–Weierstrass; s = 0 the one exception; a rational multiple of π only at s = 0 and 1, Niven: a transcendental paid in the coordinate at every point, the DHV), the rational charts pay π once, at a declared total (the SHV). *Reads and Writes* leads with this. (R1619; refined by R1633 and R1639: on the chord the integral is proper, no ∞ declared, but its value is still a completion, the one chart-free number named π/2 in the angle's chart; the rational charts pay π once, at the total)
- An irregular shape is not drawn by medians: the median is the stage's, at every pivot's corner whatever the figure; the shape is the chain of moves between pivots (writes), held whole only by the DHV, where a mean of it can be had. (R1610)
- A far-field majority never outruns the read: the median stays at the corner whatever V (the exchange), the read holds the far field at once in ratios, and heavy tails make the carried mean fail, not the median; never call the read local. (R1609)
- As V grows, less of it is counted and more read in ratios: the read's addresses grow as ln V, its count per unit falling as 1/s; keep three laws apart (the read's, log; the holographic bound's, area; ordinary matter's, volume, not decreasing per unit) and never claim the read's matches the holographic one. (R1608)
- A total is declared (V = H, with π) or counted (finitely many discrete writes, no declaration; a count gives a size); an open sweep has neither (R1461), so never give the read a total; the world's state is the record of its writes, no separate ledger; never call the counted total the true one. (R1607)
- A gradient is a rate the read has exactly; a potential is a total from the far end, fixed up to a constant, needing the vertical; name a gradient's chart (per s steepest at 1/√3, per ln s flat at the corner); following one moves the pivot, a write. (R1597)
- Calculus inverts operations, the identities invert numbers: never call Ω × 1/Ω = 1 the fundamental theorem; its 1 is the thumb's (heat 1 at home), and the theorem puts the total at the far end, the vertical. (R1593)
- Say the identities hold whatever the total (s × 1/s = 1, Ω × 1/Ω = 1): a read has the thumb's faceless 1 without the total; never say a read computes or performs the cancellation, or write Ω × 1/Ω = 1 as something performed. (R1592, R1322)
- Ω is the sweep's total (its integral, horizontal to vertical) and 1/Ω the scaled law's height at home (its derivative); both need the vertical, which the SHV does not know: never give the read Ω or 1/Ω as numbers, and say the sweep is the density map, not Ω. Ω is π/2, the total of the relation space from horizontal to vertical in one facing (R1603), declared with the vertical, never the read's: never call it a limit a read tends to; never say a read is "even by its own measure". (R1603, R1591, R913; refined by R1633 and R1639: on the chord the vertical is h = 0, reached, no ∞ declared, and the total is a proper integral, still a completion; no read has it as a number)
- Never assign Ω to the write and 1/Ω to the read. (R1042)
- Say the sweep and the pivot, never "the trace": a pick gives the sweep, the whole density map centred on it; the picked point is its centre, never itself the sweep; the densities are filled with light or anything else. (R1590)
- The sweep is the Cauchy's density map, the heat per unit of slope, home to the horizon at once: never say the sweep, the trace or Ω runs, goes, reaches, walks, travels or covers the arc, or that a read has gone some way toward V. Real walks (strides counted) are writes. (R1584, R1546)
- The read is the heat map (the SHV is the heat density map over the whole sweep, unnormalized), never a value or a point on the sweep, which is what arctan conflates it into; it is synchronous: one frame, the heat map its layout, paint landing in every slot at once, never a sequence or a lookup; synchronous in arrival, not in the world's events. (R1540, R1541)
- A point is the geometric index: keep the array as the play laid on the density map and its index as an address, a slot in the layout; never take the point or the index for the read. Never say an actor indexes or only lands. (R1596, R1458)
- For shapes: put the shape in the organization of sweeps, never in the sweep. (R1520)
- Never say a read synthesizes or holds a law; name the way of synthesis, make no statement about what does the synthesizing. (R1332, R1346)
- "Directions only" does not make a statistic a read. (R1486)
- Never mention the inscribed or central sweep. (R889)

### The two vantages
- K and N relation spaces, not K and N geometry: the SHV's side is the K relation space (the relation space held in K slots, fixed from K alone, no total), the DHV's the N relation space (the whole, counted or declared, V = H); geometry is one relation space among others (R1682), so the split is named by relation space; a quoted phrase keeps its words. (R1685, renaming R1658's and R1666's terms)
- The two vantages on a and b: N, how much there is, unknown; the SHV sizes neither relation and reads how a and b stand (the share s = b/a from 0 without end, or the chord's a = 1/(1 + s); K slots, half the heat each side of the corner whatever N), its declaration the thumb as median (R1580); the DHV gives a and b sizes and declares them equal (V = H) to get a whole (total 2H, scale, mean, π), every amount off by V*/H until a bridge (R1613); the K relation space against the N relation space (R1658); how a and b stand never asks a size, so V = H enters only where the relation becomes amounts. (R1674, R1681, refining R1580, R1613, R1658, R1673)
- the K relation space against the N relation space: the SHV is the K relation space (everything from K alone, K one package with the thumb (R1702), N never entering, cost the same whatever N; median, corner, ratios, the bit; no total, mean, scale or place), the DHV the N relation space (the whole, counted or declared, V = H with π where N is endless; mean, scale, places, mass; cost growing with N or paid once as a declaration); the read is the K relation space, the record of writes N; say the contrast as "fixed from K alone, no total" against "needs the whole", never small against large; the separation itself is what is new in the series (R1666): a framing, new as an assembly, resting on the searches already made (OFS's literature, the three of 10 Dec, essay 42's, essay 16 and SKT), not a new number (R1598's kind # stays empty); don't propose searching it again. (R1658, R1666, refining R1657, R1651)
- The SHV and the DHV share the physics and are expected to share its results; they offer different fundamental conceptions, in the mathematics that carries it (the DHV the sphere held whole, angles, the mean, π built in; the SHV slopes, one hemisphere at a time, rational integrands, the median, π at declared totals). Their agreement is a statement about the mathematics, not the universe, and never an independent confirmation: the premises are shared and put in. (R1652, refining R1651)
- Showing that read geometry and write geometry generate the same results is the result: a run reaching a known number by the read's route counts by that agreement (two routes, one answer; R1615, R1639), never by the SHV beating the DHV. Continuous reads have one geometry, one stage for all; discrete things have their own write geometry, different plays and actors (R1636): what a play brings (a ball's centre, the angle a ray subtends there, its π/4 totalled) is the play's geometry met on the stage, never a cost of the read. (R1651)
- h and v name the parts in the chart chosen (the chord's h = 1/(1 + s), the arc's 1/√(1 + s²)); what is the same in every chart is the relation space, its weight and its total. Say the angle chart pays "a transcendental in the coordinate at every point" (π itself only at a named total; θ a rational multiple of π only at s = 0 and 1, Niven), never "π at every point" or "every point transcendental": home, s = 0, has angle 0, and every nonzero rational slope's angle is transcendental (Lindemann–Weierstrass). (the v40 review; refining R1619, R1618)
- Keep the thumb's standings and V's apart: the pivot–picked-point gap is a reference, H a writer's name for it as a length, a unit only when carried as a link (R230) or declared as V = H, a size only through a bridge; the V of V = H is a drawing (the other party drawn at the thumb's length so the sweep is a turn, R215), never a breadth; V\* is the breadth, never read, a wrong V\* one factor that a bridge corrects; none of them is V\*. (the v40 and v41 reviews; R1613, R1631, R1633)
- Three levels: the SHV's read is the baseline (one hemisphere, no scale); synthesizing reads (parallax, a carried link) teaches more and gives scale in thumbs, or, as a write, a place among K slots (R1665), still with no mass; the writes can be measured directly, bypassing the read, and that has mass and two hemispheres (the DHV's own work, never a worse read); the measurement needs the mass, R1463 stands; the middle level is synthesis, the DHV its fullest kind (R1667). The DHV gives mass a geometry by accounting for both hemispheres: mass is faces summed until they cancel, which one hemisphere cannot hold, and the one sphere (V = H, still a declaration) gives the sum a centre, a size and a place; name that as its contribution. (R1640, R1641)
- The SHV is the read's vantage, the DHV mass's: each a vantage, never the thing it holds; the mass stays the payload's, never the DHV. (R1642, keeping R1632, R1240)
- One read has no scale: the SHV injects scale only from several reads (parallax, a carried link), in thumbs; the DHV has scale by definition, a read given two faces and V = H its radius, one figure with a size; make the DHV's case in geometry, its scale defined, not read, off by V*/H until a bridge. (R1635, refining R1634)
- The DHV reconciles two opposites in one sphere by V = H: things (discrete, with scale, held from both hemispheres) and observation (continuous, no scale, one hemisphere); it gives the read a scale and things a continuum and joins the hemispheres. Name it as that merge, with the numbers agreeing; the SHV keeps the two apart, joined only by a named bridge. (R1634, naming R1625's merge; R1626 one case)
- The central premise of the papers (revised by R1701, R1703: the outcome the single vantage forces, never an act): take any point, pick another; the distance between them is H, and nothing selects the pair. That one distance starts the read (the thumb the median, the picked point at the corner), carried from pivot to pivot joins the reads into a figure (the synthesis bridge), and declared for the whole is V = H: the SHV's thumb and the DHV's V = H are one declaration. The figure is exact in thumbs, off from amounts by V*/H; another pair is a zoom. (R1631)
- Say where the SHV is the preferred path, each at its measured size: computing with directions (pairs, tangent addition), estimating from heavy-tailed or directional data (the median, the turn's weight), deriving the even weight (π only at a declared total), and naming what is assumed; it ties elsewhere but for one number, which favours the DHV, paid in calls: spherical coordinates reach float64 on a smooth octant integral in fewer nodes, paying calls a node (OCT); recovery after a jump is the write's on either route (its memory, a gear, and the slots it keeps among, laid against the map whatever the paint; K, R1628; R1700): the constant-gain log filter beats every memoryless finite read (K = 2 to 128, BTL runs 1, 2 and 4) and loses four to five times to a one-bit read with a gear (run 3); the filter given the gear settles faster and overshoots less while it reads a float to the bit (run 4); matched in both, a gear and 128 Cauchy slots with no transcendental call recover at the geared filter's pace, settle within 28% and overshoot equal on LIGO, unresolved on KiDS (BTL run 5, killed there by 0.001 on its overshoot band and by a first hit faster than its band); say beside it where the DHV is the route used (a figure held whole: nonlinear gravity's whole-sphere Green's function, though its static first order and the two-body terms come out of two pivots' reads in slopes, the ball's angle met on the stage, two routes and one answer (PSL, TWP, R1651), a share of a declared whole, a carried average, mass) and aim runs there (the v41 review); on the sky's equal-area grid the routes part by input and shape (HPX run 2): from a vector the root-free word needs no call to HEALPix's 2.34 and is 4 bits deeper at edges, from angles HEALPix needs 1.33 calls to the word's 4, and the cells' shape, HEALPix's 1.03 √Ω against the equal-bearing word's polar wedges at 4.3, is level once rings carry 4·2^m bearings (1.022, HPX run 4); never call it preferred in quantum mechanics or gravity until measured there, nor say a DHV number is wrong while kind # is empty; a run on the classical Green's function shows the framing's reach, not the SHV's method. (R1627)
- Orientation is the direction something faces; nothing faces every direction at once. Never call it a facing: a facing stays the relations an orientation organizes (R1106; the DHV's quarter turn, R1637), and the hemisphere about an orientation is two facings, read one at a time. Never say a pull has no orientation as if it lacked one: its parts' orientations cancel, faceless is a sum come out even. The SHV takes the face as primary, the DHV as secondary (an orientation a coordinate on the sphere held whole). Name the aggregation law where a sum of faces is used (what is summed, the face w, the paint, the condition W(u) constant); call the spin-½ weight Born's probability for that measurement, never a universal response; a sum of contributions is never a write. Still a reading. (R1624, R1623, refining R1621, R1173)
- Two parts against one whole are set four ways, fixed by how they stand: the chord h + v = 1 (end to end), the arc h² + v² = 1 (square, one thing's legs), the square max(h, v) = 1 (capped; a chart, no law's), the exchange x · 1/x = 1 (a ratio and its inverse); name how the parts stand, never pick the form by fit. The chord is the read's own frame (h = 1/(1 + s), no root, no V), the turn's weight on it dh/(h² + v²), median at the corner; the arc is the DHV's drawing of the same turn; never say the chord loses the Cauchy. (R1618, R1617)
- The series is on the SHV team, and the DHV's flaws are named plainly (R1625; Tom: "Withdraw r1616.  Dhv has many flaws, let's not pretend that it does not"): R1616 is withdrawn, its restraint (the case made only by what the SHV does, never by faulting the DHV) with it. Work from the SHV; state a flaw of the DHV where one is found (what it declares and does not say, what it needs that a read lacks, where it merges what should be apart, what it gets wrong), each at its measured size and checked as any claim is (R1530, R1203); agreement in number stays the expected baseline (R1615), a different number new only under R1598.
- The SHV and the DHV are very different and largely accomplish the same thing: one turn in two charts (angle, slope) with one even weight, so every chart-free number is shared; they part where a quantity depends on the chart or a completed whole (a mean, a total, a record, a prior). Say so as a reading, never as a new result. (R1615)
- V = H is declared in every case; what is inferred is V*: a wrong V* costs one factor in amounts (symmetric in levels, least at the median, one bridge corrects it); drawing V at other than H costs the geometry (no turn, no Cauchy at the corner); never call an inferred completion part of the observation. (R1613)
- The metric is the turn's own (OFS Proposition 3(g)): an ellipse at c ≠ 1 made constant in x² + y²/c² is V = H in other units, never a second geometry; any c can be renamed 1, but the drawing at c ≠ 1 and the turn never share a metric. (R1614)
- The two vantages rotate differently: the DHV adds an angle (needs V = H); the SHV turns by tangent addition, which leaves the even map unmoved and moves the paint; never call a shift of the SHV's map a turn: it is parallax, the pivot moved. (R1595)
- Neither vantage is clean: name the declaration each rests on. The read never has a V: it declares its thumb the median, which lays the near field in proportion and the far field in ratios; set that beside the DHV's assigned V = H. Only a completed shape held whole, V and H known, declares nothing. (R1580, R1578)
- Trigonometry is the DHV's because it declares V equal to H, which creates the unit circle; a read has no V and no trig: never give the reader an angle or a trigonometric function, state its results in s, and never set a trig form down without the declaration named, marked the writer's. (R1577, R1579, R793)
- Slopes until a V is carried in; past that classical π, naming how V became known. (R598)
- Never call π, π/2 or 2/π free or costless. (R806)
- The unit circle is at each pivot, not the whole shape. (R1322)
- Say "the sphere held whole" for the DHV's, never "the sphere" bare; say the sphere is inferred with π, never that the pick lies on a sphere we have. (R1511, R1513)
- Describe a single vantage in its own terms (sweep and pivot, R1590; pointing, slopes; never walking, R1546), never in the DHV's (radius, centre, angle, circle). (R1032)
- Say a pivot's read is an SHV; never call a pivot's whole turn the DHV; aim each pivot's read at the next pivot. (R1405, R1390)
- The one-hemisphere limit is the read's, never the shape's; "the interior is the near field" takes the reach to the outline as the thumb, never one link's circle; the SHV's limit is the pivots ahead, not the hemisphere behind. (R1398, R1431)
- Say what part each vantage does, and where the SHV wins, at the size measured (R918, R1625). Never say the SHV discards or erases history; say the next write departs from the average. (R1104, R1439)
- Say the median is the read's because it is present-tense, the mean the DHV's because it is carried; real-time against historical is that split, following from the declaration (R1580): what is carried needs V, so never make it a primary axis of its own, and never say averaging the read's steps makes it Gaussian; no agency in "read". (R1049, R1605)
- Never call a thing's own heat the DHV, or write geometry the DHV. (R1240, R1314)
- A facing is every way the vertical and the horizontal relate (the DHV's quarter turn, R1637); never say a faceless read: a read is always faced, and where faces cancel it is the payload that does. (R1106, R1632)

### The stage and the paint
- The join is the stage's: K places are a circle by one join, the last to the first, which closes it from inside with no total and no N, the same for a circle of any size (two places, a prime's p + 1, the line's continuum) and whatever is in the places; it is there before any paint and before number (a finite capacity with no last place must close, finite taking no number, Dedekind 1888; the counting numbers take a mark, a first nothing leads to), so never say the stage joins the ends a paint brings: a paint laid on the stage finds no ends to have; the join, the circle and the wrapping of any N onto K places (n = qK + r, r the place, q the crossings) are the stage's, and the paint (numbers, fruit) decides only where a thing lies and so whether its next step crosses; the crossings counted are the circle's own (the winding number), N the place and the crossings together, counted (R1607), never read (R1675); the bit a cycle keeps is whether its handover crossed the join and a slot among K is its crossings in K steps (exact); that the join is how reads and writes are connected is Tom's conjecture: state it as one, never as shown; say "closed from inside by the join" against "closed from outside by a total" (π or N); no new number (R1698). (R1704, refining R1697, R1700, R1675)
- The stage has one geometry, the same whatever is played, and that is its point; each play has its own geometry and is understood in its own terms (an array's slots, a black hole's metric and event horizon, the table's rectangle, a spin's state); keep them separate, never call a play's horizon the stage's (the vertical slope), and name the DHV's one sphere as making each play's geometry the geometry. (R1636, refining R1560, R1626)
- Geometry and physics are different: the half-angle sweep about a spin's orientation is the stage (heat 1/(1 + t²), t = tan(θ/2) = |β/α|, pivot, corner at the equator, horizon at the opposite pole); the spin is played on it, its orientation where the play puts the pivot, never the pivot itself; precession and measurement are physics on the play; taking the state's orientation, not the measurement's axis, for the pivot is a choice, named. Name general relativity's geometry that is the field as the stage merged into the play (R1625), with the same numbers. (R1626)
- The Cauchy is the stage, the same baseline for observation, gravity and quantum; the paint (coloured light, mass, the arriving state) is the play, different for each; never call a paint the Cauchy's. (R1560)
- On a plane, name the law: counted plainly the 2D Cauchy, through a face Born's weight squared (the form complex amplitudes' even spread has); the stage is one law only on a line. (R1564)
- In quantum mechanics the heat is Born's weight over slopes (the stage's), the paint the arriving state, met only as ρ (the world's); never call a spread of states the heat or say a read meets it. Born's weight is the SHV's heat at one slope; never say the Cauchy is not Born's weight; what is not is the heat totalled, the arctangent. (R1558, R1557)
- Say the cull first: the Cauchy holds K, not N; a bar's tangent and arctangent are the array's, where a count meets the turn. Distance alone culls a pull only over a sheet or round a bounded cluster; never say the Cauchy culls a pull through evenly filled space, or that opposite directions cancel there by themselves. (R1575, R1576)
- The toolbar ring is the Cauchy's turn, the stage; the array of buttons on it is the play; never lay a ring on the line chart. (R1574)
- Take examples that are cleanly Cauchy-based; do not use the heart. (R1346)

### Gravity
- The read is the stage to various plays: never say "take"; a pull is a read of a payload whose faces cancel (both hemispheres, the amount, the sum and the move under scaling are the payload's, never the read's), and there is one read–write cycle, played as dynamics with no single face or as faced observation; never say gravity is a read. (R1632, superseding R1106's "say a take" and R1173's "never call a pull a read")
- Each discrete thing consists of discrete things; a pull's lack of a single orientation is that composition, faces summed until they cancel. Things are writes (R1679): no thing reads; the read is the relation space's, and the smallest thing is a bit. Still "a way to think about gravity". (R1621, R1632)
- Start with write geometry alone, add the read, then the bookkeeping; say the read's density and gravity's density; never call a pull's payload the DHV. (R1234, R1632)
- Say "a pull read at a place, laid on a plane, has the stage's form", never that gravity "uses" the Cauchy; ease of derivation persuades, it is not evidence. (R1240)
- Do not build out the write for its own sake; never say gravity is a read: a pull is a read of a payload, gravity a play on it. (R1173, R1632)
- "A way to think about gravity", never "new physics"; never present FCL as an insight about gravity. (R1184)
- Name which role a part of a pull plays; never treat equal fall as derived by the framing; say "not a look" of a pull. (R1229, R1235)
- New gravity passages go in one of the four homes; quote no ruling inline, tag it. (R1485)

### Writes, counts and amounts
- Use "write" only for a thing with a size or an amount in a unit, or the slot a cycle keeps, a synthesis of reads (R1664); otherwise reword. A number in a unit is an amount, never a write, in every section; a count "gives" a size in a unit, never "writes" it; never call a convention, a frame, a count or a number a write. (R896, R1421, R1176, R1175)
- Define on the two axes; heat and paint are pictures, not to be leaned on; say "a count" for a number of things; say "described by" where a formula is given for a read. (R882)
- Never say a write needs no read; say read–write, never require a write to have mass. (R1128, R1463)
- Describe an extent as what it is (a distance in thumbs, had by reading or a count); never set it beside reads and writes, even to deny it. (R1038)
- Don't place a field in the number line's box or call it a write. (R1465)
- Say "finite first moment", never "bounded", for when a mean settles. (R1461)

### Wording
- The classical Cauchy is the baseline: the series' reading never contradicts it (every fact and number agrees, R1615, R1650; a statement of ours that does is a fault to find first), and on it the series says more, as its own: where the Cauchy comes from (derived from the single vantage, relations composed in one facing, the heat with no constant, π at a declared total, where the classical routes begin from a whole, R1686), what it is for (the stage, the cull, R1695), whose its median and mean are (R1605), and what it leaves (the pair, from the same premises, `plans/far-end-twice.md`); cite the classical piece for each fact and claim the derivation and the framing; what the thumb derivation defines (the density map, the near field, the far field, the corner) is all the read's, and classical takes the Cauchy as a write, the law of a record: draws counted against a declared total, its scale a fitted amount (it has their numbers, half the mass inside the scale, 1/X Cauchy again, and gives them no role); one function, two uses, and of what the derivation gives only the pair is the write's; the Cauchy read is the stage to a continuous paint and says nothing about the paint itself, which may not have moved at all: never read a statement about the paint (how it falls, that it changed) off the stage, the law of a record being a statement about a paint, the play's; it commits to no number the classical account lacks (R1698). (R1699, refining R1650)
- The Cauchy is a large body of work, classical and current, the Gaussian's counterpart (stable laws, α = 1 against 2): its failed mean and its median (Poisson 1824; Cauchy–Bienaymé 1853; the median's 8/π²), its Möbius, angle-free side (Knight 1976, Letac 1977, McCullagh 1996) and its present uses are known; ours is the framing, the Cauchy explained as part of the read–write cycle (the stage, K against N, the median the read's); never present a Cauchy fact as ours or as neglected, cite the piece and claim the reading. (R1650)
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
- *Reads and Writes* is one file, `papers/reads-and-writes.md`, in three parts: Part I (§1–§6, relation space in a and b) holds the core ideas and stands where a later part conflicts, a new core idea going there first; Part II (§7–§11) geometry, h and v completed; Part III (§12–§16) h and v in other stuff (R1694), each a short account pointing to the physics paper for its runs; then the closing. The old files (`papers/readers-and-writers.md`, `papers/reads-and-writes-part-2.md`) are pointers, their text frozen in `papers/archive/rw/` (`-record-2`); a section number cited before 18 Dec 2026 is the records'. (R1683, superseding R1594's two files and moving R1638's rule to Part I)
- Physics goes in the physics paper; *Reads and Writes* keeps the series' own physics (the pool engine, the Tangent Bridge) and points to the rest. (R1531)
- Keep the body clean of its history: notes of retired or withdrawn wording, and review tags like "(the v41 review)", go to SPN, in the papers and the essays alike; keep a line only where quoted words still use the old term ("trace" in a quoted ruling means the sweep) or an essay's own dated erratum. (the v41 review, under R1235, R1489)
- A run's record goes into the runs file, its account into the paper; take withdrawn wording out of the paper's body rather than patching it in the next paragraph. (R1235)
- In §7 point to that table, don't re-argue the split; no history of superseded wording. (R1489)
- Keep demo code to the papers' math, no extra timing or rules. (R958)

### The engine and crowds
- The pool engine is SHV in code: hold a direction as a pair from the strike to rest, never an angle on a shot's path; an angle only where a writer writes one (a challenge's degrees, a player's aim), turned to a pair once; readouts (`dir`, `turn`, `cut`) worked out only when read. (R1604)
- The engine must keep one top: a new constant is a ratio of its unit (`RATIO`), never an amount; check with `__trick.scaleTest(4, __trick.refShots())`. (R1449)
- The swarm engine is VSK's model held as pairs: a heading a pair, the noise a turn drawn as a pair within a bound given as a slope (or a writer's angle turned to a pair once); change `swarm-engine.js` here, then copy it into games; check with `runs/vsk/engine-check.mjs`. (VSK run 3)
- For crowds, name each shortcut no nature allows and keep one top. (R1481)

## Read this first: keep the case of h, v, H, V
Since 9 Oct 2026 (Tom): lowercase **h, v** are **unit relations**, 0 to 1 (h relates to H, v to V): the geometry,
scale-free. A relation requires two unit relations; a circle has two, a sphere three (Tom, 11 Oct, SPN R204: "I don't
like the term fill levels"). The papers, the pages and this file were converted on 11 Oct; the plans and the archive keep "fill level".
Uppercase **H, V** are breadths, written with the amounts (H the thumb's length, a writer's name for it, V the other's); with the distance **d**, a size **Δ** and the
reader's step **ε**, the physics. Since 13 Oct (SPN R226; Tom: "Even H is not a real breadth, Its the value needed to
kick off the system"; "how many relations are included in the systems definition, determine its shape"): no breadth in
the geometry is a measured size. H is the thumb, set by the point picked, any value, its size setting
only the zoom (small H fine near, large H fine far). Since 27 Oct (SPN R533) the reader has no V: V is
the other party's breadth as a writer holds it (both hemispheres), and V = H is the writer's name for the circle the
reader's thumb traces; **V*** is a party's true breadth, an amount never read. Since 12 Dec (SPN R1633; Tom: "the read has a pivot and a selected point, that's it.") the read has no H either: a pivot and a picked point, the thumb their gap; H is the thumb's name as a length, a writer's (the lines below were cleaned of the reader's H the same day). The geometry is a shape and one H, the shape set by how many unit relations the
system includes (two the circle, three the sphere, n + 1 the sphere in n + 1 dimensions). Never read v as V or v/h as V/H ((v·V)/(h·H) = (v/h)·(V/H)); the only bridge is a fill
level times its breadth, where that breadth is known. Before verifying, editing or summarising any paper, plan or lab,
check each symbol's case and domain, and name the bridge for any conclusion that crosses from geometry to physics. Text
before 9 Oct often conflates them (SPN's opening warning and §1, "H and h kept apart"; `plans/vh-rulings-review.md`,
`plans/physics-vh-audit.md`). "The corner" is h = v, which has no scale; a point set by amounts (one step across, a photon
count) is physics (the resolution limit), not the corner.
Where things stand (SPN §1 opens with "The settled view, 9 October"; read it before working on the papers):
- The sweep is every way h and v relate, from all one to all the other (R1673: relation space, not lengths; H and V are amounts placed on it); v fills against a full h up to the corner, then h
  empties against a full v. Any two parties have a sweep: name the pair before saying "the corner".
- The corner h = v is found by every reader (geometry). It is at 45° because the facing (the second degree of freedom a
  straight line lacks) is square to the line there; facing = 2θ (`facing.html`).
- (*27 October*, R533, supersedes the reader's side of what follows: the reader has only the thumb (R1633: a pivot and a picked point); its circle is the thumb
  turned; V and c belong to a writer or a two-axis drawing, and V = H names the reader's circle.)
  V = H is a calibration needed only to turn shares into amounts (R1674: the read reads the share and needs none), not part of the geometry; under it amounts equal fill
  levels numerically, which is why the conflation is easy. (*10 October*, R188: Tom restores 8 October's reading, V = H
  creates the unit circle, and that is why the levels are plain doublings; R189: "v needs no V" stands, v and h on [0, 1]
  invariant, and there is one circle, its shape from the unit relations, its unit from V = H; SPN §1, "The settled view,
  10 October".) Every amount is then off by V/H, the same on both sides of the
  corner; physics' bridges (travel, a known constant, a known kind, a shared fact) remedy it (SPN Part II).
  (*12 October*, R215: the drawing V = H is **required** in situated geometry: only with all of h and all of v drawn at
  one length is the sweep a turn, the circle traced and the even turn one turn, and only then are the readings the
  Cauchy with its median at the corner; proved forward and back from the known Cauchy, OFS Proposition 3(e) and 5(d).
  What stays arbitrary is the estimate of the other's true size, a pan in levels.)
- The fisheye is the sweep in one facing, seen from the standpoint (geometry, the same for every shape); with V = H it is
  the situated fisheye reading.
- One corner (10 October, R188): the split between the first level (home to the corner, the near field) and the second;
  past it the levels are plain doublings with no corner of their own, and there is no depth and no recursion. R175 and
  R180 are superseded; the superseded passages stay in SPN as the record with dated notes.
- The ratio 2 between levels: dissolved (10 October, R189; Tom: "its just logrithimic doublings. this paper does. not need
  to prove the logrithm, it is fundemental"); Appendix D and the open question are kept as the record.
- Proposition 1.2 (11 October, R190; refined 12 October, R212, R215): from the two-party relation and one thumb (written H), the
  other party must be assigned a breadth, and the turn requires it drawn at H: V = H is required (R215, superseding
  R212's "not forced"; with c ≠ 1 no turn, no circle, and "even" splits three ways, only one a Cauchy at the corner; OFS
  Proposition 3(e), 5(d), "Working back from the Cauchy"). No unit relation and no single reading depends on c. What
  stays arbitrary is the estimate of the other's true size, cH, best at the median of what the reader knows (the corner
  √(V₋V₊) of any bounds; H with nothing either way; OFS Proposition 13, "the best estimate is the median"). The price of
  a geometry (R214): designating the other party, drawn at V = H, is free and gives the geometry; sizing it is the one
  arbitrary number, corrected by a pan in levels when an outside amount arrives; re-sizing is not zooming. The corner and the
  flip follow from the cap at 1; the logarithm past the corner follows when no rung is preferred, so the reader's lay is
  1 + ln s by address count; by length reality is 2H (the in-place lay, 2 − 1/s, the reader's own); two address spaces, proportional and logarithmic,
  around the corner; the count is the LOD; H is a zoom, not an escape (a large H loses the small below one address; the
  best H puts the thing read at the corner). Still assumed: no measure on a level.
- With two other parties (13 October, R220, R221): a sphere that places every place by its direction and distance needs
  every distance, the size of the universe: the unsituated reader's. The situated drawing sets V = V₂ = H (R1674: the DHV's, for amounts; the read's shares need none), makes one wedge
  per observation, and its even measure is the two-dimensional Cauchy: every pair keeps its corner, the near field in both
  readings is a third (OFS Propositions 3(f), 5(e)). A rotatable sphere's rays point every point of a cube of any size,
  the address the same at every size; the point in amounts needs the cube's extent (OFS §9, "A sphere in a cube").
  With n other parties (R225) the same, once per party: every pair keeps its corner, the near field in all readings is
  1/(n + 1). The drawing is the geometry's whole job (Tom: "from the geometry's perspective, its job is done, what ever
  the true breadth makes no difference"); the true breadths enter only the amounts.
- The unsituated view is the chord, the situated view is the arc, and the chord is prior to the circle (14 October,
  R233, R234): the arc is drawn by the head's turn, not walked; with no turn there is only the chord, needing just the
  two parties and their sum; the circle is the arc over every facing, drawn on the chord after it.
- One unsituated view and many situated ones (14 October, R236, R237): the sum h + v + v₂ + … = 1 needs no standpoint;
  every other drawing is built from a standpoint's sweeps, the altitude (H to V) and the azimuth (V₂), as horizon
  coordinates; the outer and inner hemispheres are two situated views among many. The truth is the sum (R238): the true
  breadths as shares are a point of it; the thumb (the zoom, written H) set by the point picked, V = V₂ = H is drawn, the sum's centre, the triple
  corner, and the entire geometry follows; the truth lies off the centre by V*/H and V₂*/H. The situations follow the
  relations (R239): one entry per other party, the five the one-party case. The reader's space is the wedge, not a sphere (R240): a
  relation is never negative, so a sphere's other octants are only facings; seen from home it is the sum's triangle.
  The situated view is over huge data (R241): a dataset's columns are the parties, a row's ratios its direction and its
  total its depth; the reader holds a window round the hand and the rest as totals. Position, then sweep (R242): one
  rotation places the wedge on the sphere, the hand sweeps inside it; the readings are the same at every position, and
  only a frame fixed outside, the sphere's, records it.
- Building on Jaynes (14 October, R243; corrected R247): the method is his principle of transformation groups, the
  measure a group of undetectable transformations leaves unchanged. The reader's ignorance, as chosen: its attitude θ
  (turns), the other's size κ = V*/H (rescalings) and which unit relation a reading was divided by (the exchange, on
  readings and drawings, not on κ). Turns and rescalings leave dθ·dκ/κ. Given the sweep is a rigid bar's turn, the turns
  give the even turn (the Cauchy at i); the exchange gives the corner and, on the law of readings, V = H; dκ/κ gives the
  estimate's median and, through amounts, motivates (S). Situated means no translations (Jaynes's straw-thrower keeps them): from home the
  measure is log-polar. What is ours: the group (chosen, not derived), the corner and near field, and the measure read as
  addresses, not belief. Further anchors go beside Jaynes.
- Not even H is a measured size (13 October, R226): it is the thumb, the gap to the point picked (R1633: no read chooses it), any value,
  its size only the zoom. The geometry needs a shape and one H; the shape is set by how many unit relations the system
  includes. V is the drawn whole (at H), V* the true breadth. A unit is a relation measured beforehand (R230): its
  value matters to a lone reader only because its addresses are finite (a zoom), and between readers it is agreed.
  If it is unitless, it is geometric (R231): a thing given in terms of something else in view carries no unit; given
  in terms of an agreed unit, its second term was measured beforehand, and that is physics.
  Then physics assigns the values (R227; Tom: "once the
  geometry is defined, physics assigns the values of the placeholders. geometry is agnostic to that step"), as
  multipliers on the amounts, never redrawing a whole; the values decide only where things land, the zoom.
- The weight on the sweep is the stage, a premise (SPN §14, "Burdens of proof"; R1695): no data settle it, and none could.
  Since R217 the main result's core does not rest on its exact shape: any fair weight that does not vanish at the horizon
  puts the median at the corner and leaves no mean (OFS Theorem 6(e)); only the Cauchy's exact shape is the even turn's,
  and the cycle's statements of the premise (CBU, OBP) are where it is stated. Runs that asked measured streams to fall as
  the Cauchy (FWD, ISO, SMN, KDT, BKT) show how those plays paint, an even turn's paint falling on the stage's slot edges,
  and are reproductions about the plays, not the stage's evidence (`plans/stage-audit.md`).

## Read this first: check draw's labs before new work
Since 17 Oct 2026 (SPN R342; Tom: "they are your tests from another session."): before planning any new work on readers,
shapes, recovery, sweeps or the Cauchy, read the draw repository's labs (`reportbase/draw`, `labs.html` lists them; run
one with `draw.html?lab=CODE`). Many were written by Claude in earlier sessions and already answer, in controlled form,
questions the corpus asks again (HZT was SMP's census: a uniform turn gives the Cauchy whatever the figure, a uniform
walk along the outline gives its arc element). Cite what is found as known beforehand in the plan's predictions.

## Read this first: the physics comes first
Since 10 Oct 2026 (Tom: "wanderer priority was user experience, not physics. the physics then became unexpextedly
interesting. we should do the correct physics testing, UI is secondary or even not needed"):
- **The thesis is reproduction; new results are the stretch goal** (8 Dec 2026, R1598; Tom: "Reproducing known dhv results with shv math is the thesis.   The stretch goal is new results, and that now seems more and more likely"). A run that gets a known DHV result by SHV math is a reproduction: say so and name the result. Call a result new only when the SHV prediction was written first and a search of the DHV literature found it not stated. New results are not hunted here (R1599; Tom: "new results are difficult, if it and deserve there own papers to consider.    unless a new result falls out of the tree, which seems possible, not the priority in this paper."): one that falls out of a reproduction is recorded where it fell and kept for a paper of its own. What the SHV is (R1600; Tom: "It's not a small reformulation,  it's the pi free version of geometry."; "Shv does require a reimagine of the cauchy.  I think that's why we are different"): a reformulation that changes no number (DRV, DIF), the π-free geometry carried into physics by the Cauchy reimagined as the stage (the heat 1/(1 + s²), no constant, read whole); π enters only where a total or a V is declared, naming it. Say so, and set it beside Wildberger's rational trigonometry, π-free but with no even weight on directions. Why (R1601; Tom: "It might be the reverse, pi free math is needed to prove the reimagined cauchy"): the π-free proof (tangent addition, its small turn) gives the even weight only up to a free constant, the heat with no constant; π enters only when that constant is fixed by a total (RCP), the stage's: π/2, the relation space from horizontal to vertical in one facing (R1603; Tom: "Pi/2 is total of the vertical horizon relation space with one facing"). What it proves (R1602; Tom: "The new idea is not that pi free derivations exist, it's that they prove the single hemispherical vantage exists"): every operation of a read closes without π or a transcendental, so the SHV exists as a structure of its own; say this, with the float gain (no transcendental calls; exact on integer turns) and the mean and median (π/4 and slope 1 one point, the mean needing π) (SHX). **With the numbers reproduced, map where the vantages part** (R1606; Tom: "Just the tide has turned, we seem to now be looking for difference, not similarities"): by what each needs (a total, π, a V, a record), and where the SHV needs less or wins, at the size measured (R1625); a difference in a number is new only under R1598's test; collect the seams in the physics paper §13, by kind (needs, questions, number; R1612).
- **Real data or exact mathematics, never wander's world, as evidence.** The flying page and its bodies (`res/`) were made
  for looks; they illustrate, they do not test. A correspondence is tested on published measurements, or on arithmetic
  checked to the last digit (`plans/ref-plan.md`, run 1, is the example of what not to count).
- **Prediction first, from the theory alone**, with the bridge from unit relations to amounts named (see "keep the case").
- **No page needed.** A test is a plan, a script and an entry in the papers; a demo only where it helps to see.
- **A band on a statistic of draws is sized from simulated whole samples** (17 Dec 2026, R1668; Tom: "write the
  stock-take page and the band rule"): a mean of draws, a variance ratio or a coverage is banded by its spread across
  samples of the data's size simulated from the stated model, run before the data are read and written into the plan,
  never by one sample's resampling alone (six kills from it, `plans/stock-take-dec-2026.md`).
- **Only tests that explore the read–write hypothesis** (18 Dec 2026, R1696; Tom: "please don't run any tests that don't
  explore the read write hypothesis"): a test puts a stream, the cycle or the two vantages' routes through the read's
  machinery and measures what is held, kept, lost or paid, preferably on paint that is not Cauchy, against the double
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
