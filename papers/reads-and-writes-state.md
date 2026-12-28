# Reads and Writes: the state, for a session iterating on it

*Kept by hand, by the session that changes the paper, in the same pull request. It says where the paper stands, what
it rests on and what is left, so that a session can begin from here and not from a read of all 4,600 lines. Where it
and the paper differ, the paper stands and this page is out of date: put it right. Begun 23 December 2026 (Tom: "this
paper is for ai iteration. arrange so it's useful for that purpose.").*

The work is groundwork for a new theory (Tom, 24 December 2026: "we could find new numbers, no problem, but we are
laying the ground work for a new theory"; R1816). Reproduction is how the ground is checked. What is put in, what
follows and where it stops come first; a new number is welcome and not the measure (§16 "Numbers and the groundwork").

## How to begin a session on the paper

1. `CLAUDE.md` is already loaded: its standing rules are the wording the paper must keep, newest first in each group, a
   line or two each. Read the full text of the ones the work touches in `docs/rules.md` (`grep -n R1234 docs/rules.md`).
2. Read this page. To evaluate the paper rather than change it, read `papers/reads-and-writes-claims.md` next: the
   claims by kind and check, the four questions an evaluation asks, and the paper's terms in standard words.
3. Read `papers/reads-and-writes-map.md` for the section and paragraph that the work touches, and read those lines of
   the paper by offset, never the whole paper. The map gives every place a ruling is used.
4. For a ruling's own words, search SPN (`papers/serial-parallel-nowhere.md`) for `**R1234**`.
5. Before and after changing anything a check stands behind, run `runs/rw-map/checks.sh` (about seven minutes on four
   cores, so in the background; given claim IDs it reruns only theirs).

## Recording a ruling in the paper

Each ruling Tom approves ("Add and record", "yes") goes into every one of these in one pull request, then the pull
request is merged without asking (CLAUDE.md):

1. **The paper**: the passage, tagged (R1234), in the section the map shows for its topic; new references in the
   main list, alphabetical, marked "(Not opened.)" or "(Abstract only.)" unless opened.
2. **The standing rules**, at the top of the rule's group in two files: `docs/rules.md` in full, with Tom's words, what
   was checked, what to say and never say, and the rulings it refines; `CLAUDE.md` in a line or two (about 350
   characters), what holds and what to say and never say. An older rule it changes is marked in both.
3. **SPN**: the ruling's entry after the last one, and a "R1234 recorded" bullet after the last such bullet.
4. **`papers/reads-and-writes-changes.md`**: a dated italic line at the end of the paper's own notes, above the physics
   paper's part.
5. **`docs/files.md`**: an entry for each new file, before the newest entry.
6. **The plan** in `plans/` the work came from: a section for the ruling.
7. **This page**, where the ruling moves a premise, a limit or an open item; then
   `python3 -I runs/rw-map/build.py` to regenerate the map.
8. **The claims page** (`papers/reads-and-writes-claims.md`): a row for each claim the ruling adds or changes, with
   its kind, check, search and place; `build.py --check` then checks the row.
9. **Checks**: a new check's script in `runs/<topic>/` with its output beside it as `.txt`, reproduced by
   `python3 -I script | diff - script.txt`.

Before taking a number, check it is free: `grep -c '\*\*R1234\*\*' papers/serial-parallel-nowhere.md`.

## Where the paper stands

- **What it claims.** Reproduction: known results reached by the read's route, and assemblies of classical pieces read
  in the series' terms. It has no number of its own and predicts nothing the classical account does not (R1698,
  confirmed by R1802).
- **What it is.** Part I (§1 to §6a) is relation space and the core ideas (R1683); Part II is geometry, a and b
  completed; Part III is a and b in other stuff, with the runs on measured data. The world-of-cycles hypothesis is a
  separate one (R1745), stated in §15. The noise hypothesis, that physical space finds K by aggregating until the
  fisheye next to home is under its noise, is another (R1940, R1945), stated in §4. What in the world does part or all
  of the write is §15a, and the measured swings are in §15, both moved there from §5 on 26 Dec 2026, as the depths a
  cycle settles at on measured streams were from §4, and on 27 Dec what keeps a place once and what a record could be
  told from (§15a) and the runs of the browse (§15). The primes are §15b, moved the same day from §6a, which keeps
  what the whole numbers say of K, the four exact points, the sign and what the primes changed.
- **Its claims and their searches** are on one page, `plans/assembly-claims.md`. Add a new "not found" there when it is
  recorded, with its search, in the paper's own words for depth.
- **Its reader** is an AI model that evaluates it or iterates on it (23 Dec 2026, Tom: "ai is the audience so they can
  evaluate and iterate on it."). The paper's "For the reader" says so at the top, and the claims page serves the
  evaluator. Every part's claims are on it: the opening's and Part I's 227 rows, by the place each names, and Parts II
  and III's and the Closing's 185. Since 27 Dec 2026 what rests on an argument on paper has a kind of its own,
  `argued` (C2.23, C2.25, C2.27, C2.30 to C2.32, C2.44 to C2.46, C2.48 to C2.51, C2.53, C2.54, C5.89): no
  mathematician has read it.
- **Reads and records** are kept apart throughout (R1872): a read holds its K places at once and leaves which was kept;
  whatever is told from places side by side (laid on a line, four edges, going on, counting or adding round, coming
  home) is a record's. An iteration that writes "a read tells" of any of these undoes it.
- **Its last stock-take** is `plans/stock-take-5-dec-2026.md` (26 Dec 2026).

## What is put in

The paper's first page, "The model on one page", has it as four things, two of them the read's: a third possible, and
K places on every read (R1819, R1830), a, b and c being named so that each lies across from the others; the write's is
that a thing stands at a place on the read, the place of the K it is in is kept, home goes to its middle (the one
point that stands to its two ends alike) and stays there until the next read, and that read's places are no wider than
that step (R1831, R1836, R1847, R1854, R1857, R1862, R1863). That is one of the three ways the next read can be taken,
and one of them has to be put in (R1896; §5, "What the next read is"). It stands beside the read and does not follow
from it. Where each of the eight premises listed before that page went is in `plans/one-page-model.md`, and how
mixture and the change of names came out in `plans/possible-third.md`. Under it is a table of what is left when each
is dropped, with what is open. A change to a premise changes that page too.

Named wherever a chain is stated; never "from nothing" (R1716).

| Premise | Ruling | Where |
| --- | --- | --- |
| A third is possible: there is relation a and relation b and every way they stand, told by one number, which crossing makes the ratio b/a (R1829); any two places have one read between them (enough said of near ones, R1840), and reads join and cross without a jump, near reads to two that cross crossing near by; so the places of three members are a surface (C2.32, R1844). No read holds a third (R1817). Said of a pair alone it comes to the same as mixture, once the K places are put in. Held because a and b have no size, a reason and no proof (R1906); the read between any two places because how b and c stand does not hang on a, a reason too (R1907); reads crossing without a jump because how a, b and c stand is all there is to a place, the same thing as a, b and c being all the members of the relation space spoken of (R1911); that there is no fourth anywhere is not needed (R1932); the one number because how a and b stand is how much of the one to the other, with nothing added (R1915); that there is no gap because the relation space is every way they can stand, and a way that no read rules out is one (R1921). These reasons are of one kind, and one sentence says most of what is put in: how a, b and c stand is how much there is of each to the others, with nothing added, and any way they can stand can be home. Beside it stay no gap, a third possible, and a finite K (R1916, R1918, R1924, R1932). The reasons start from that sentence, which is held, and are no derivation. In all six things are held with no reason under them, three for the read, two for the write and one for size, none following from the other five, and one thing is put in with the word: all a and all b are among a read's values (R1932, as R1935 words them; the reasons use three things more, with two held beside the six: each place kept has a next to either side, which is K's slots being discrete and all that K by itself brings, the curve being the relation space's (R1950), and a and b are different; near places having near b : c comes of there being no gap, R1936, R1947), and the reasons for the rest go back to these and need not go round (R1930; §2, "Why these things are worth putting in") | R1819, R1826, R1829, R1830, R1837, R1844, R1906, R1907, R1911, R1915, R1916, R1918, R1921 | §2 |
| A finite capacity, K places, no size and no N (continuous streams have none to know, R1843); K a whole number of 2 or more; on every read, of its own, one move of the whole, taking reads to reads with no jump, takes each place to the next one along, K steps ending at what lies across and K more coming home; the steps take what lies across along with the reads (R1850). a, b and c are named so that each lies across from the others. Said of a pair alone, a change of names. That K is finite is held because each place has a next one, a write keeping a place and not a point; a reason and no proof (R1926) | R1702, R1703, R1796, R1803, R1826, R1829, R1830, R1926 | §2, §3, §4 |
| The weight, the even turn's: a count of the read's places as K grows, so that places alike weigh alike is what weight means and is not put in (R1924); the law follows from the K places where a third is possible (R1850); for a pair it follows from the linear rule, the join and a peak or a change of names, and is still a premise as far as data go. Recombining a and b by itself leaves two numbers free: the thumb, 1 because neither is preferred, and α, 0 because all b lies across from all a (R1887) | R1686, R1695, R1751, R1819, R1830, R1850, R1887 | §2, §3 |
| Something in the world stands at a place on the read, and at each read the place of the K it is in is kept, for certain or only more often than any other. Each of the K is two places, one across from the other: the one the thing is in is meant, so the write keeps the bit that tells them apart, which the first page's counts leave out. Home goes to its middle for the next read, whose places are no wider than that step, so that K may change from read to read, and nothing of the thing's is put in (R1854, R1857, R1862). How much narrower is left open, and any line under twice the step would close in too; at one step the next read has two places, the fewest any read has, within what was kept, and that it is a read of what was kept is what is put in (§5, "K from home's last step"; R1900). Two parts of all this are held with no reason, that something is kept and that the next read is of what was kept; why home goes to the middle, why it moves and why it stays are argued (§5, "Why the parts of the write"; R1929). That home stays there until the next read is put in too, and favours a thing that holds still: a home that takes its last step again tells a thing that goes on evenly as it tells one that holds still, but needs a ratio under ⅔ and loses twice as much on moves by chance (R1863, the first page's table). Which line the next read is along is not put in: nothing in relation space sets it (R1783), and the write holds on any. It matters for how near home comes, since with a third the line has to turn for home to come near a thing that is off it (R1910; §10, C10.16, C10.17). An answer that leans has less room where the line turns, by one condition for any lines (R1912; §5, C5.85): by places as wide as the step, that the lean misses less than the quantization loss (R1914; C5.86). A beat is wanted for a thing's rests alone, where its leaving a place brings a read (R1866); within the framing it can be another thing's leaving, a second cycle at the same vantage, tied so its leavings bring the first's reads, being put in (R1925, R1933). In a record, a place kept outlasts any number of small knocks, where an amount takes in every one, so the loss is paid once (R1867); home by itself is an amount. When home is knocked, home and its last step tell where the thing is from here as well as a record does, and a record tells where it is from a start knocked less than home, which is put in too and need not be at rest (R1868, R1869). The first page's numbers are by K at the first count that keeps the clause, its places as wide as the step (R1898): a thing that holds still is told by one bit a read, home's steps being the halvings the loss is made of, and for one that moves the loss is about a tenth of the move's mean square, never over a half by small moves of mean zero not told by the ones before. By the half a thing that holds still is told by about a bit and a half a read, and for one that moves the loss settles, on the mean, at about a forty-fifth of the move's mean square, if no move is told by the ones before, and it cannot run away whatever the moves (exact). Kept only more often than any other, it cannot if the lean has a width of its own, but can if the lean goes with the places and those are as wide as the step (§5, "A lean and the next places"; the first page says so). Home itself is off by up to a fifteenth where the thing mostly rests. Where K has to stay as it is the step is fitted instead, each half way between the last and the most the thing can move, which is put in, or two shares in its place, the step growing when the side repeats and shrinking when it turns (R1852). Home and its last step are all that is kept. Or by the handover, the last place laid over the whole, for a place that is held a stretch; for a turn gone through again the start, goes alike and the waits are put in instead. A home drawn to the thing can do both, by laws of motion put in, only as deep as one read and with no place of the K kept at each act; a fall from a ridge keeps one of the K once, set there finely. A grain of dust in a plasma, out of strong light, keeps one of two at each arrival and goes a step always the same, its answer by shares. A sharp answer is a limit, wanted only where every read of a thing that holds still is to leave all its bits, and by the handover; an answer that leans tells such a thing without end as well, more slowly (R1893). A layer of rock that breaks at the middle of each piece does all of this for a thing that holds still, the next places just as wide as home's step, until the pieces are too short to break; for a thing that moves nothing was found that does all of it, though a home held in one of a row of like hollows goes on by one, sharply, with K held (R1895). Ripples under a wave are a fixed part of the water's stroke in width, but the stroke is not home's. Marks home's own moves make halve its step coming back, with no width put in, so the loop closes for a thing that holds still; for one that moves something else has to lengthen the step and the marks have to fade. A thing held by contacts of many strengths lengthens it, by Rayleigh's law, if like pushes toward the thing are added up, and a home that is a wall, what arrives staying on its side, would give and keep those (R1861, argued). A body that falls to a flat sheet, which takes a share of its speed at each passage, has the growing step, the push kept and the answer that turns (R1865), but no place of the K is kept and there are no separate reads | R1713, R1746, R1831, R1832, R1833, R1835, R1836, R1845, R1846, R1847, R1848, R1893, R1849, R1852, R1854, R1855, R1857, R1858, R1859, R1861, R1862, R1863, R1865, R1895, R1925 | §4, §5, §15a |
| A record keeps its order; the laws are the same at all times and places | R1786, R1788 | §6, Part II §11 |
| For the dual vantage, that the 1 is a length (B = A). The single vantage declares nothing beside the rows above: the middle of the kept place stands for where a thing is, and the nexus, a result, does not | R1766, R1885 | §6 |
| For the quantization loss in an aggregate, that parts are composed as lumped values with independent errors | R1804 | §4 |

Used in saying these, and not derived: a step taken *again*, as often as you like. With it the arithmetic of whole
numbers needs no premise of its own, the mark being home and same or different the read's (R1834, §5).

What is not put in, and comes out:

- That what is read is a relation space: the single vantage has one (R1719).
- That a read closes into a ring: one number and the K steps give it (R1837).
- That each place on a read has one place across from it, changing without a jump, that what lies across is itself a
  relation space, and that any two reads cross in one place (R1828, R1830).
- That no member is preferred, a, b or c, and no place, as home or across (R1824, R1830). With a weight the moves
  keep, that no place is preferred gives the K places back, at every K, so either could be put in (R1904). With
  neither a nor b having a size, one of a counts as one of b, the thumb at 1 (R1761), partly true by definition and
  not resting on facings (R1817).
- Nearness (R1826), and the side of home each member stands on, with three (R1827, R1838).
- That crossing names the ratios, by Salzmann's theorem, and with it the linear rule (R1819, R1829). Two earlier ways to
  that rule stand by themselves: for three members, from two conditions (R1741); for a pair, from its being the same
  pair with or without a third (R1742).

## Limits recorded

Each was looked for and is kept as a limit, not closed.

- No record tells the whole's place, turn, size or handedness, seven numbers and a bit (R1784); the dual vantage
  declares only the length (R1786).
- A record tells time's order and nothing of its spacing (R1788). The framing has no tick, which is not a finding that the
  world has none (R1877).
- Which way round a read runs, one of the two things its orientation says (R1897), is no fact by itself, only same or
  opposite against another (R1771).
- What sets which place lies across is not in the relation space, and for a thing that moves, or under the handover, not
  in the record either; for a thing that holds still, read by the first page's write, kept places tell most of it
  (R1783, R1919); and where two cycles at one vantage, one reading a moving thing and one a still one, are tied by one
  rule for both, which is put in, the still one's kept places tell most of it for both (R1931, R1933).
- The primes: 3 on the line, the half points at eight, which K a read uses, a read telling a three-member turn apart,
  the laws that do not commute (R1800).
- K's routes check consistency and give no number (R1802); a K named before its data predicts only by two routes physics
  does not already tie and whose tie hangs on no criterion (R1805); any K works and nothing in a relation is a size
  (R1803). A read's K is the first count at which the fisheye next to home is below the paint's threshold, past which
  discrete or continuous makes no difference in the paint, and the threshold is physical space's (R1876, on R1870); in a
  cycle home's last step sets it (R1871). That K must be found, for a read's places to pass for continuous, follows from
  the stage (R1875), and how it is found is the paint's (R1874). How strong the squeeze is on a line is only the scale,
  and what it may be in the world is open (R1873).
- Where two numbers tell how two things stand, as with quantum mechanics' amplitudes, the whole of it is not a
  relation space of this kind (R1837). All of a spin's states together are such a whole; with the phase held a and b
  stand there on many rings, one number each (R1839).
- No read notices its own quantization loss; it is noticed only against a finer read (R1804). Of a thing that holds
  still it is the steps home has still to take, a bit each (R1853). Of one that moves a cycle holds it to about a tenth
  of the move's mean square with K at the first count (R1898), and to about a forty-fifth with places half as wide
  (R1857), though home is off by up to three times as much if the thing mostly rests, and the mean of many steps does it
  with fewer bits a read (C5.49). How small is enough is not told.
- What is kept helps only while home is nearly right, if both sides of home are taken to last alike. On measured
  swings, home fixed and the pace timed there and back, waits set by the places kept do better than waits set beforehand
  with home within about a twentieth of how wide it swings to a side, and not past it. With each wait set by how long
  that side lasted the last time round the limit goes, on the same recordings, opened before (C5.59). Tried beforehand on
  swings nobody had opened, a bridge deck on springs, that is killed in part (SWB run 6): the limit moves out past a
  tenth and does not go, since a swing that dies down has its long side longer still the next time round. A wide swing's dying
  down costs more, and can mostly be allowed for from its last four crossings, but only where the times are not rough, and
  that was found after the fact (C5.64). No measured swing has given a whole byte even half the time.
- A facing is bookkeeping (R1817). No read holds how many facings there are or how they are packaged: kept reads tell
  the count, at least n of them, only as finely as the loss allows, K growing as √n to tell it (R1808), and none tell
  the packaging, which is in the key kept with them (R1807, R1823).
- If a thing is written in levels, a cycle finds the K its writes need from its own count, K flowing up as a bound and
  the criterion down, only the whole's put in, and taken as the whole's own quantization loss no number is chosen, the
  parts' K then growing as the cube of the whole's; one count cannot set both the whole's K and its middles' criterion,
  and each level taking the loss of the level above determines the nest; in a nest of any depth one criterion moved by
  the whole's own count holds the whole at its share, set by the share and the depth alone, and a shock is undone top
  first, a steady time a level, or under the handed criterion carried by it, the parts climbing too fine before they
  come back; whether things are written in levels is held (R1809).

## Left for Tom

Seams and choices a session must not settle by itself. Remove an item when Tom rules on it.

Held, not ruled:
1. R1809's premise, held: that every level of a thing is read and written. The mechanism, if a thing is written in
   levels, was ruled on 24 Dec 2026 (§4 "If a thing is written in levels"); the premise waits on something outside the
   series' own model, a thing measured at nested levels whose ratio of K between levels follows √m
   (`plans/written-levels.md`, `nested-levels.html`).
2. Whether to rewrite the prose itself in a terser form for an AI reader is Tom's; the change that addressed the paper
    to an AI reader kept the prose, and the claims page now covers every part.
3. R1810's expectation, held: that the K at which a thing holds differs widely between physical systems, and that the
   point may be a band that depends on the past. What makes a K found or handed is ruled (R1811). That point and band
   are one thing, told by the wait against how many failures must come together, is ruled (R1812; §4, C4.21;
   `plans/pob-plan.md`). Tried on superconducting rings, whose count is times round and not a K (C4.22;
   `plans/scr-plan.md`) the wait closes the band in large thin ones, and in small ones the ends come within one count,
   which R1812 now says too. Not shown: that the turning cylinders' rolls are kept so. Tried blind on twelve counts,
   handed and found mixed (`plans/hof-plan.md`): all as sorted, and a sorter without the rule did as well. A third
   kind, a count drawn by chance, is now in R1811, on three cases, one of them a K. Whether the three are all there
   are was looked at (`plans/kinds-of-count.md`): a count its past tells and one the amounts pick from a few in the
   law are missing, and one flow has its count told in three ways at three settings, so they say what tells a count
   and are not kinds of it. A wording is offered and not ruled. Tried on the turning ring of fluid, a K (C4.23;
   `plans/rof-plan.md`), a quiet ring's band does not wear with the wait, as the law has it. Some quiet rings go back
   and forth between two counts. On parts made by us (C4.24; `plans/pbc-plan.md`) a band with no whole count between
   its close ends does so and never rests, which R1812 now says too. Open: which the fluid's rings are; no published
   timing found is long enough to tell, and the words found ("irregular", "non-periodic") lean against a clock
   (`plans/baf-plan.md`).
4a. The words used two ways in Part I are all ruled (R1820 to R1823, R1825, R1884), and Parts II and III use them so.
   "Mechanism" has two uses, both named where they stand: the read's, which the Cauchy is, said as a weight (R1878),
   and §5a's, which drives a thumb (R1756).
5. What more to cut from §5. On 27 Dec 2026 its cases from the world went to §15a, the browse's runs to §15 and the sky
   word to §10, and one passage, "K from home's last step", took the place of the four on how wide the next places are.
   The rest of the list is `plans/section-5-cuts.md`, B2 to B5, C and D.
6. That the read does no logic and no computation, held (28 Dec 2026; Tom: "the read must have no logic or
   computation."; asked whether to rule and record the wording drafted: "save it for later consideration."). No R number
   taken. Drafted for §4 after "Where physical space steps in" (R1801): the density in thumbs is what a read presents,
   with no concept of anything (R1955), and a write of 64 slots is one act and not six halvings (R1780); any computation
   or logic is physical space's (Tom, the same evening: "any computation or logic is in physical space."; "yes, fold it
   into the held draft"): the edges' tangents and square roots, which we work out, we being in physical space; a root of
   degree k and a k-way choice, the write's (CBU run 6), the write being in lengths; the arctangent's total and π; and
   every comparison put in, "no wider than the step" (R1862) and "m at least the thing's most move" alike, so that m may
   stay beside the two shares; that K = 2, 4, 8 … take only square roots is that arithmetic's and gives no K a place in
   the read (R1801). Never say a read finds, takes, works out, halves, chooses or computes anything, nor that anything
   worked out, compared or chosen is the relation space's. With it: §15's "a read finds something at every scale" (in
   "Something to read in every doubling") to "there is something to read at every scale", and rule line 188's "a read …
   leaves one bit" marked as before rule 76. Not yet searched: wordings that do not begin "a read" or "the read"; and
   whether every "put in" in the paper names something physical space can give.
7. The picture put back together, held (28 Dec 2026; Tom, after a chat: "all the pieces are well explored, we are just
   trying to put them back together again"; "hold the picture on the state page"). No R number taken, nothing ruled;
   every piece is classical or on record, and the arrangement is the series'. *Relation space* is how a and b stand: the
   thumb 1, one side seen by a read, home to the horizon, with no backside ("a read has no idea of a backside, there is
   just home and the horizon, and a thumb of 1, that defines the median"), its K places split half and half at the
   nexus, the median meaningful only to the read; no size, no whole, no logic, no options. *Physical space*, which is
   physics (R1939's clause), gives the rest: the things and their sizes ("physical space has already given the relations
   of a and b a size"), the whole, a + b = 1, which is the anchor ("yes, a + b = 1 is the anchor"; "physical space gives
   the whole, a read can't declare it"), which of the two is a, the thumb's value, K, and the write with its strategies,
   history and computation ("any computation or logic is in physical space"; "the various strategies that physical space
   could use is the domain of physics"; item 6). *The read* sees the relation, not the length; *the write* the length,
   not the relation ("they are different perspectives"; R1939's "relation space is the read, physical space the write").
   *The thumb's value* is the one number between them, relation times it being length ("the relation space assigns 1 to
   the thumb. the physical space assigns the actual value to the thumb. both work."; R1939's "1 to the read and a length
   to the write"); the step rules, the handover and the two shares carry no other length, m alone being a second one,
   from the thing. Why relation space matters, though it may seem minor beside physical space (Tom: "the relation space
   may seem not very important relative to the physical space, but it has one critical super power, you can know the
   relation of two anchored relations without knowing their size."; "yes, add it to the held picture"): the relation of
   two anchored relations can be known without their size, the read presenting it in thumbs and no thumb's value needed;
   a size, by contrast, is never known without a relation, a measured length being a relation to a standard. The knowing
   is physical space's, us included, and never the read's, which has no concept of anything (R1955). It is why the two
   shares read a thing of any speed (rule 33), why the step rules carry no length but the first thumb, and why the two
   vantages cannot give different numbers (R1928). *The ring and the circle* are there and needed for the full picture,
   and set aside: they do not help with K ("the ring and the circle are there, and ultimatey need for the full picture,
   but they don't help me understand K"). Classical physics knows both sides and conflates them (Tom: "these two things
   are known, but conflated and not clearly separated by classical physics"), and so do we: the words taken back
   tonight, browse, points, rebuilt, exists, size, halving, were each the length side's put on the relation side. Seams
   against what is ruled, not yet settled: the ring passages (R1711, R1736, R1938, R1946, "K more come home") against a
   read with no backside; the two-sided relation-space bar on `two-toolbars.html`; and R1954's "together they are a
   mathematical space" against the relation space being there in physical space, a and b already oriented, with size.
8. The seam R1955 leaves, held (28 Dec 2026; Tom: "rule and record, leave the first page"). R1955 has the read present
   the density, with no concept of K, and the write lay K. Left as they are by Tom's word: the first page, whose premise
   is that every read has its K places (R1830), and the K note (`papers/k-note.pdf`), which is out with a specialist and
   not to be rewritten; whether its theorem is of the write's K, or still needs K on reads, is not yet known. Still
   giving K, a bit or a slot to the read, to be reworded one by one: `docs/rules.md` lines 39, 56, 58, 61, 62, 65, 68,
   69, 72, 74, 76, 79 ("a read has home and what lies across"), 81, 84, 150, 188, 192, 334 and 382 as numbered on 28 Dec
   before R1955's line; about 49 lines of the paper, among them the section opening of §3 ("what a read is, held in K
   slots that close into a ring") and §3's "One read leaves log₂ K bits"; and 12 claim rows. Found by the pattern
   "(a|the|each|every|one) read (lays|has|holds|leaves) …", "read's K places", "read of K slots or places", "K places of
   its own" and "its K places", which misses other wordings.

## Open questions

The paper's own list is the Closing's "Open questions" (the map gives its line); the first are of relation space, the
read and the write, and the later ones were left by the runs. The handle for a number of the series' own is one: name
a thing's K before its data, by two routes physics does not already tie and whose tie hangs on no criterion (R1698,
R1805). Tying a tick to something was the other until R1877, by which the framing has none.
