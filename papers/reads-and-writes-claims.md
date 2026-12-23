# Reads and Writes: the claims, for evaluating it

*Kept by hand, in the same pull request as any change to a claim in `papers/reads-and-writes.md`. Begun 23 December
2026 for Part I (Tom: "ai is the audience so they can evaluate and iterate on it."). Parts II and III are not yet in it.
Where this page and the paper differ, the paper stands and this page is wrong: put it right. Each row's place and
references are checked by `python3 -I runs/rw-map/build.py --check`, and its runs by `bash runs/rw-map/checks.sh`.*

## How to evaluate the paper

The paper is an assembly of classical pieces read in its own terms (relation space, the read, the write). It claims no
number of its own (C0.2). So an evaluation is not a test of a new theory against data. It asks four things, in order of
cost:

1. **Do the checks reproduce?** `bash runs/rw-map/checks.sh` reruns every cited script with a saved output and prints
   SAME, DIFF or FAIL (about two minutes; numpy, scipy and sympy). `bash runs/rw-map/checks.sh C4.7 C6a.3` reruns only
   the scripts those claims cite. A DIFF or a FAIL is a finding.
2. **Is each classical claim the classical result?** The paper uses its own words for standard things. The table of
   terms below gives each in standard words. If a claim marked `classical` or `exact` is false once translated, that is a
   finding.
3. **Is each claim of the kind it says?** A `reading` stated as a result or as evidence about the world, a `premise` used
   in a chain where it is not named (R1716), or a number in Part I that the classical account lacks (against C0.2) are
   findings. A number the classical account lacks would be either an error or the first claim of the series' own. Say
   which.
4. **Was it said before?** Each "not found" says how hard it was looked for (the column "Searched"). A prior statement
   of an assembly marked "not found" is a finding: give the citation.

What would count for the paper is set out in C0.2: a number of the series' own, written down before its data, which the
classical account does not give (R1698).

## How to iterate on it

Begin from `papers/reads-and-writes-state.md` (where the paper stands, what is put in, what is left for Tom, how a
ruling is recorded), then `papers/reads-and-writes-map.md` (every paragraph by line). Tom rules on wording. A session
proposes a change with its check and its wording, and records it when Tom approves. It never settles an item listed
"Left for Tom" by itself. A finding from an evaluation goes to Tom the same way. When a claim changes, change its row
here in the same pull request.

## Kinds

| Kind | What it is | How to evaluate it |
| --- | --- | --- |
| `def` | A definition or a name. True by stipulation. | Is it used the same way everywhere? |
| `premise` | Put in, not derived. Named wherever a chain uses it. | Is it named where it is used? Is it needed? |
| `exact` | An identity or a count, checked by a script in fractions, symbols or to stated digits, or a simulation with its sizes stated. | Run the script; diff the `.txt`. Then: does the script check what the claim says? |
| `classical` | A known result restated in the series' words. Cited. | Translate it with the terms table, and compare it with the source. |
| `measured` | Compared with measured data. | Rerun the run named; is the comparison fair? |
| `reading` | The series' interpretation of what precedes it. Neither true nor false. | Is it marked as a reading? Is it consistent with the rest? Is anything claimed from it? |
| `limit` | Something looked for and shown not to follow, or not told. Kept, not closed. | Is the argument sound? Does the paper later use what it said it lacks? |
| `open` | Marked "not ruled" in the paper, or a conjecture. | Nothing to check yet: it is Tom's to rule. |

"Searched" uses the depth words of `plans/assembly-claims.md`: none (not searched), one search, thin, repeated. A
blank means a classical result, whose source is cited and which no search is needed for.

## Terms, in standard words

This is the page's translation, for checking claims against their sources. The paper's own words stand, and a row
here that disagrees with the paper is this page's error.

| The paper says | In standard terms |
| --- | --- |
| relation a and relation b | two non-negative quantities of which only the ratio matters: homogeneous coordinates (a : b) |
| a relation space | the set of all ratios a : b with a, b ≥ 0; in the chart a + b = 1 (the chord), the interval [0, 1] |
| the share s | s = b/a in [0, ∞] |
| home, the horizon, the nexus | s = 0 (all a), s = ∞ (all b), s = 1 (a = b) |
| the exchange | s ↦ 1/s, swapping a and b |
| relating, composing | (a, b)(c, d) = (ac − bd, ad + bc), that is, complex multiplication; on shares, tangent addition s ⊕ t = (s + t)/(1 − st) |
| a turn, the quarter turn | a rotation; multiplication by i |
| the weight, the density, the stage | the Cauchy law on s: 1/(1 + s²) per unit of s, unnormalized (total π/2); even in the angle θ = arctan s |
| the thumb | the Cauchy's scale, fixed at 1 as a ratio; in §5a, the point a balance comes to rest at |
| K slots, a read | K cells of equal weight, edges s_j = tan(jπ/2K): equal-probability quantization of s, even quantization of the angle |
| one bit | which side of s = 1, the K = 2 cell |
| the handover | the rational maps that lay a kept half over the whole: s ↦ 2s/(1 − s²), tangent doubling, on the near half, and s ↦ ½(s − 1/s) on the far half; a baker's map |
| the join, the ring | [0, ∞] with 0 and ∞ identified, a circle; the paper's ring is the circle of signed ratios folded by the quarter turn |
| a write | the cell kept, an index of log₂ K bits; "a thing is a write" is a reading |
| the paint, the play | whatever data fall on the stage, and their distribution |
| K, N | the number of cells, and the number of items; no read has N |
| J | 1 − sinc²(π/2K), the share of the Fisher information about the location that K cells lose |
| facings, members | the coordinates; n facings joined whole are the sphere |
| the single vantage (SHV) | ratios only, no lengths |
| the dual vantage (DHV) | lengths given, the 1 between a and b declared a length (B = A): the circle, totals, means, π |
| three parties, eight | the quaternions (Lipschitz and Hurwitz orders), the octonions |
| a prime share at p | a square root of −1 mod p, b/a with a² + b² = p |

## Claims

Part I only. Each row: the claim in brief, its kind, its check or source, how hard a "not found" was looked for, its
rulings, and where it is (§, and the paragraph's head as the map gives it).

### Opening

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C0.1 | The thesis is reproduction: known results, the dual vantage's, reached by the single vantage's route. | reading | | | R1598 | Opening "What is claimed" |
| C0.2 | Part I commits to no number the classical account lacks, and predicts nothing of its own. It would predict once its tick is tied to something it names, or a thing's K is named before its data. | limit | | | R1698, R1802 | Opening "Where it stands" |
| C0.3 | The assembly (one definition from which one structure follows for every pair) and the derivation (the Cauchy from composition, beginning from the single vantage and no whole) were not found stated. | reading | `plans/assembly-claims.md` | thin | R1699, R1716 | Opening "What is claimed" |

### §1. Relation a and relation b

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C1.1 | A relation space is relation a and relation b and every way they stand, from all a to all b, given whole; a + b = 1; the two anchored and different. | def | | | R1673, R1681, R1689 | §1 "The definition" |
| C1.2 | Home, the horizon and the nexus are the two ends and the middle; the exchange leaves only the nexus in place among a, b ≥ 0. | classical | | | R1722, R1735 | §1 "Two ends and a middle" |
| C1.3 | The relation space cannot be put on a circle: a closed loop of shares runs past the horizon to a = −b, a second fixed place of the exchange. | classical | an involution of the projective line with a fixed point has two | | R1731 | §1 "No circle" |
| C1.4 | Scaling a and b alike leaves the relation where it was; nothing in it has a size. | classical | homogeneous coordinates | | R240, R1681 | §1 "No size" |
| C1.5 | Only one relation space is identified, h and v (anchored, different, composed by the turn); anything so related is h and v in other stuff. Buckets with a conserved total are not one. | reading | `plans/relation-spaces.md` | none | R1681, R1692, R1693 | §1 "One relation space, and prior to geometry" |
| C1.6 | A relation space may be made (a third thing forcing a + b = 1) or natural; ends, nexus, density and slots are the same either way. | reading | | | R1752 | §1 "Natural or made" |
| C1.7 | Two streams brought together have a nexus, a = b, that neither stream's median gives: medians 1 and 4 laid together have a median of 3.57, 2.00 or 1.12 by how much there is of each. | exact | `runs/read-alone/two.py` | none | R1754 | §1 "A new nexus" |
| C1.8 | Three relations are one relation space, the triangle a + b + c = 1, with weight db dc/(a² + b² + c²)^(3/2), the two-dimensional Cauchy carried there. | classical | `plans/pair-three-parties.md` | | R1721 | §1 "More than two" |
| C1.9 | The chord through the pivot as the place the read is taken from. | open | | | R1689 | §1 "Laid straight" |

### §2. The weight on a relation space

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C2.1 | A read is one relation, home and what lies across, however many facings: toward any one place across it is the same Cauchy with its middle at 1, for 2 to 20 facings. | exact | `runs/closing-thumb/check.py` | none | R1764 | §2 "One relation" |
| C2.2 | The thumb is 1, because no facing is preferred: renaming a and b turns a thumb t into 1/t. Partly true by definition. | premise | | | R1739, R1761 | §2 "Its thumb is 1" |
| C2.3 | Three pairs close only where their thumbs multiply to 1; one thumb shared gives t³ = 1, so t = 1; closing alone does not make it 1 (2, 3 and 1/6 close). | exact | `runs/closing-thumb/check.py` | none | R1760 | §2 "Closing agrees" |
| C2.4 | The weight is 1/(1 + s²) per unit of s, and da/(a² + b²) on the chord, one weight in two charts. | premise | | | R1619, R1686 | §2 "The weight" |
| C2.5 | The nexus is the median of every weight the exchange keeps, with no total taken. It is not the peak, whose place depends on the chart. | classical | | | R1580, R1718, R1752 | §2 "The nexus is the stage's median" |
| C2.6 | The share has no mean; the sample median estimates the centre with efficiency 8/π². | classical | Poisson 1824 | | | §2 "There is no mean" |
| C2.7 | The total, ∫₀¹ da/(a² + b²), is a proper integral whose value 1.5707963… the angle's chart names π/2; evaluating it is where π enters, and the read's own operations stay rational. | classical | SWD run 1 | | R1633, R1639 | §2 "The total is a completion" |
| C2.8 | The Cauchy is the weight that composing by the turn leaves unchanged; adding leaves the even law and scaling dx/x. | classical | Haar measure through the Cayley map; `plans/cauchy-own-terms.md` | thin | R1686 | §2 "Where the weight comes from" |
| C2.9 | A negative share records a crossing of the join: read back by t ↦ −1/t, the density is the same, read back at each step or at the end. | exact | `runs/linear-premise/negative.py` | none | | §2 "What a negative share is" |
| C2.10 | Any composition that reaches its two ends leaves a pair the handover cannot tell apart; the lemniscate's does too, so the pair is the second premise's. The fractions are the first premise's. | classical | `plans/calibrated-capacity.md` | one search | | §2 "What each premise gives" |
| C2.11 | With three members the linear rule comes out of two conditions (any place can be home and any across; a read is every mixture of its home and what lies across). | classical | fundamental theorem of projective geometry; `plans/linear-premise.md` | thin | R1741 | §2 "What the first premise comes out of" |
| C2.12 | For a pair the linear rule rests on the pair being the same with or without a third. | premise | `plans/linear-premise.md` | thin | R1742 | §2 "And so for a pair" |
| C2.13 | Every fact and number of the classical Cauchy agrees with the read's; a statement that did not would be a fault. | limit | | | R1699 | §2 "One function, two uses" |
| C2.14 | With many facings totalled over every place across, the count shows (the middle at √3 for three): the shape held whole, which no read can tell. | exact | `runs/space-read/check.py` | none | R1764, R1772 | §2 "More facings: the shape held whole" |
| C2.15 | n members packaged as relations of two, nested, make n − 1 relations however packaged, and nothing is lost. A package counted as one makes its members unalike, which nothing in relation space could say. | exact | `plans/closing-thumb.md` | none | R1762, R1763 | §2 "Packaging is a way of writing" |
| C2.16 | A pair's median and K slots do not change with the number of members, n = 2 to 8, in directions; they do change with the others held as shares. | measured | MEM runs 1 and 2, `plans/mem-plan.md` | | R1732 | §2 "Measured (MEM)" |

### §3. The read

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C3.1 | A read holds the relation space whole, at once, in K slots of equal weight; the last slot reaches the horizon; nothing is cut away. | def | | | R1630, R1675 | §3 "Throttled to K, not truncated" |
| C3.2 | The read is a ring of K pointers, and its continuity is only the join's; the continuum is the map's and the paint's. | reading | | | R1706, R1707 | §3 "The read is a ring of K pointers" |
| C3.3 | Densest at a centre and read evenly, with a and b recombining linearly: the densities the same from every centre are 1/(1 + αs + γs²), and a peak needs α = 0, γ > 0, the Cauchy. | exact | `runs/read-alone/check.py` | none | R1751 | §3 "The read by itself" |
| C3.4 | Nothing picks a point; the single vantage forces that one is selected, and which slot is kept is the play's. | reading | `plans/calibrated-capacity.md` | | R1701, R1703, R1743 | §3 "Nothing picks a point" |
| C3.5 | Capacity, thumb and map come as one package, none first. | reading | | | R1702 | §3 "Capacity, thumb and map, one package" |
| C3.6 | No read has N; K is not based on N, and a proportion points into N whatever N is. | def | | | R1675, R1729, R1730 | §3 "N is never read, only K" |
| C3.7 | Equal-weight slots carry the most bits. On LIGO strain and KiDS shapes, K = 2 to 64, the Cauchy's slots came within 3·10⁻⁵ to 2.6·10⁻⁴ bits of log₂ K; the chord's equal steps fell short by up to 0.0310378 = (4G/π − ln π)/ln 2. | measured | BIT run 1; EUC | | R1644 | §3 "Equal slots carry the most" |
| C3.8 | K equal slots hold sinc²(π/2K) of the Fisher information about the nexus: 8/π² at K = 2, rising as 1 − π²/(12K²). | exact | KAL; `plans/information-theory.md` | | | §3 "What K slots hold of the whole" |
| C3.9 | The slots' edges are laid from the map and K alone, by the handover's signs, with no total and no π. | exact | `plans/calibrated-capacity.md` | | R1700 | §3 "Calibrated against the map" |
| C3.10 | Whether the whole relation space is in two looks (the pages) or in one read of K slots. | open | | | R1630, R1704 | §3 "A look and the turn" |

### §4. Things are writes

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C4.1 | A thing is a write: what the reads do not hold, which of K slots or a size, kept in the world. Provisional. | def | | | R1679, R1713, R1746 | §4 "A thing is a write" |
| C4.2 | Making a write passes something on and makes nothing new. | reading | `runs/kick/check.py` | none | R1748, R1749 | §4 "Making a write passes something on; it makes nothing new" |
| C4.3 | A write can be kept in part. | reading | `runs/record-in-part/check.py` | none | R1750 | §4 "A write can be kept in part" |
| C4.4 | A write of K slots is log₂ K reads put together, by the pivot moved (parallax) or the paint moved (the handover), the same write bit for bit. | exact | BYS run 1 | | R1664 | §4 "Reads are synthesized into writes" |
| C4.5 | Parallax compares pointers and follows none: a place in thumbs from two rings a link apart. | classical | triangulation | | R1708 | §4 "Parallax compares pointers" |
| C4.6 | A strength is told only against another, by which way two tip; the record read back is B/(A + B). | classical | the lever | | R1709 | §4 "Strengths are told against each other" |
| C4.7 | Nothing in the premises or the primes picks K: what the stage says of K runs one way; the slot is told by signs at every K (65,985 slots, none unlike the angle's). | exact | `runs/which-k/check.py` | | R1796 | §4 "Which K a read uses" |
| C4.8 | Relation space says nothing of whether K is small or large; where K falls for a thing is physics'. | reading | | | R1801 | §4 "Where physics steps in" |
| C4.9 | K's routes check consistency and give no number: for n parts K is 2.0664√n by entropy, π√n a standard deviation apart, 1.6468√n by a 75% choice, the difference a criterion. | exact | `runs/which-k/criteria.py` | | R1802 | §4 "What K's routes give" |
| C4.10 | Any whole K of 2 or more holds the whole; a relation has no size, so a minimum size means nothing there. | reading | | | R1803 | §4 "Any K, and no size" |
| C4.11 | J = 1 − sinc²(π/2K): 0.189 at K = 2, falling as π²/(12K²), 0 only in the limit; the slot edges are the quantiles j/K exactly at every K; J·K < 1 at every K; J is noticed only against a finer read. | exact | `runs/which-k/aggregate.py` | repeated | R1804 | §4 "J, the read's distortion" |
| C4.12 | An array toolbar's distortion is the count's, its edge stretch (πK/2N)²; a relation space, having no N, has none. | exact | `two-toolbars.html` | repeated | R1804 | §4 "Two distortions" |
| C4.13 | m lumped parts carry m·J, so an aggregate holds its slot only if K grows at least as √n; assumes independent errors. | exact | `runs/which-k/aggregate.py` | repeated | R1804 | §4 "J in an aggregate" |
| C4.14 | Things aggregate; how is not known. | open | | | R1671 | §4 "Things aggregate; how is not known" |

### §5. The cycle

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C5.1 | A bit picked implies its relation space, the next read, and the read leaves a bit. | reading | | | R1645 | §5 "A bit and its relation space imply each other" |
| C5.2 | The handover lays a kept half over the whole by a rational map, s ↦ 2s/(1 − s²) or ½(s − 1/s), the kept half's middle the new nexus. | classical | tangent doubling | | R1653 | §5 "The handover" |
| C5.3 | Only the Cauchy is left unchanged by the handover, cycle after cycle. | classical | Chin, Jung and Markowsky 2019; CBU | | R1646, R1649 | §5 "Only the Cauchy" |
| C5.4 | Read as a number system, eight cycles read a byte and tangent addition adds mod 1 with carries, exactly under every law; the Cauchy is the one law the arithmetic leaves unchanged. | exact | CBU runs 5 to 7 | | R1649 | §5 "The Cauchy as a number system" |
| C5.5 | A finite capacity with no last place must close into a ring, before number. | classical | Dedekind 1888 | | R1704 | §5 "The join" |
| C5.6 | The ring is the circle folded by the quarter turn; the half turn s ↦ (s + 1)/(1 − s) swaps the nexus and the join, so the stage cannot tell them apart at even K. | exact | in fractions (R1735) | | R1735 | §5 "Ring and circle" |
| C5.7 | The join is home and the horizon at once; K slots have K edges. | def | | | R1736 | §5 "The join is the horizon and home at once" |
| C5.8 | The times round, q, are had only as a record. | open | | | R1704, R1714 | §5 "Two conjectures about the join" |
| C5.9 | With three members the relation space closes by turns only about one member, the axis. | exact | over the cube's 24 turns (R1737) | | R1737, R1738 | §5 "Three members close about one" |
| C5.10 | The orientation is carried, never made: every composition keeps it, only a mirror turns it, and one read's record fits either orientation. | exact | `runs/orientation/check.py` | none | R1770 | §5 "The orientation is carried, never made" |
| C5.11 | A read's orientation by itself is no fact; only how orientations stand to each other is. | limit | `runs/orientation/given.py` | none | R1771 | §5 "Where it was given" |
| C5.12 | What tells two reads how they face is a paint that is not the same in a mirror; a paint balanced about the nexus tells nothing however long the record. | exact | `runs/orientation/shared.py` | none | R1773 | §5 "What the world gives two reads" |
| C5.13 | At three parties the renaming a → b → c is the turn (½; ½, ½, ½), a nexus at length 1; with it division leaves a shorter remainder and turns factor one way. | exact | `runs/pair-three-parties/half-point.py` | | R1791 | §5 "Three parties have a nexus of their own" |
| C5.14 | Composition keeping length stops at 1, 2, 4, 8 parts. | exact | `runs/pair-three-parties/eight.py` | | R1792 | §5 "Composition stops at eight" |
| C5.15 | At eight the half points cannot be had without preferring a party: seven ways, carried each to the next by the renaming. | limit | `runs/pair-three-parties/gap-eight.py` | | R1793 | §5 "At eight the half points prefer a party" |
| C5.16 | Three is the one count of parties at which the renaming is a turn and the turns are relations. Not why space has three dimensions. | exact | `runs/pair-three-parties/why-three.py` | | R1794 | §5 "Why three" |
| C5.17 | At three parties each odd prime p splits p + 1 ways, 2 one way. | exact | `runs/pair-three-parties/primes.py` | | R1797 | §5 "How a prime splits at three parties" |
| C5.18 | The sign is no read's; it is the record's, two crossings of the join. | exact | `runs/unseen-sign/check.py` | | R1798 | §5 "The sign no read sees" |
| C5.19 | From the single vantage, with named premises, come the ring, the whole numbers as times round, divisibility and the Cauchy, in that order, the reverse of the classical one. | reading | `plans/assembly-claims.md` | thin | R1716, R1717, R1719 | §5 "From the single vantage" |
| C5.20 | The cycle closes with no ledger: each write takes the paint over part of the next read, which holds a stream carrying the writes, never a record. | reading | `browse-cycle.html` | none | R1699 | §5 "The cycle closed, with no ledger" |
| C5.21 | One cycle is described; that the world is made of cycles is a separate hypothesis, and nothing here rests on it. | limit | | | R1745 | §5 "One cycle, not a world of cycles" |

### §5a. A mechanism

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C5a.1 | Two streams of unknown size on a beam are level only where a = b, and which way they tip says which is greater. | classical | the lever | | R1753 | §5a "The nexus is a balance" |
| C5a.2 | A plank rolling on a round log rests at b/(a + b) from a's end, exactly and stably, at any size. | exact | `runs/read-alone/plank.py` | | R1755 | §5a "A plank on a log" |
| C5a.3 | Any two continuous things that something acts on alike, tied so that a + b = 1, drive the thumb to where they are level; a wall between two gases in a sealed tube is a second driver. | exact | `runs/read-alone/tube.py` | thin | R1756 | §5a "One mechanism" |
| C5a.4 | The thumb is the read's unit, not its centre: half the read lies on each side of it at every share. | exact | `runs/read-alone/centre-unit.py` | | R1757 | §5a "The thumb is the unit" |
| C5a.5 | Only the share is carried across: two pairs can be read against each other with no size, unit or driver in common. | reading | `plank.html` | | R1758, R1759 | §5a "What it is for" |
| C5a.6 | The nearest prior is the tracking resolver converter, the same balance put to the other use; the assembly was not found. | reading | `runs/read-alone/resolver.py`; `plans/mechanism-literature.md` | thin | R1756, R1758 | §5a "What was found of it" |
| C5a.7 | The nexus is where relation space and the world meet: the exchange leaves it in place and a balance finds it, with no size known. | reading | | | R1765 | §5a "Where relation space and the world meet" |

### §6. The two vantages

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C6.1 | The single vantage gives a and b no size; the dual vantage declares the 1 a length (B = A) and so has amounts, a total, a mean, the circle and π. | def | | | R1694, R1766 | §6 "Sizes or none" |
| C6.2 | K and N are two relation spaces, the read's and the whole's. | reading | | none | R1666 | §6 "K and N relation spaces" |
| C6.3 | No record tells the whole's place, turn, size or handedness, seven numbers and a bit in space; the dual vantage declares only the length and names the rest. | limit | `runs/eight/check.py` | none | R1784, R1786 | §6 "Declared and named" |
| C6.4 | The median is the read's, the mean the dual vantage's. | reading | | | R1580, R1605 | §6 "The median is the read's, the mean the dual vantage's" |
| C6.5 | The two vantages are different and need not agree. | reading | | | R1615, R1710 | §6 "The two are different, and need not agree" |
| C6.6 | Whether the dual vantage is the full turn and its record, or the declared circle the record approaches. | open | | | R1711 | §6 "One look, and once round" |

### §6a. Whole numbers in the same terms

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C6a.1 | The composition forces K to be a whole number of 2 or more: a map of the relation space to itself that respects the composition is a K-fold, and the K-fold after the L-fold is the KL-fold. | classical | the circle's endomorphisms; exact in pairs on 33,744 cases | | R1796 | §6a "What the composition forces of K" |
| C6a.2 | Ten classical results restated in the read's terms (factoring under relating, Euler's φ, Fermat's little theorem, Archimedes' polygons, reciprocity, Farey neighbours and others). | classical | `plans/calibrated-capacity.md` | | | §6a "Five classical results in these terms" |
| C6a.3 | Packaging adds and the cycle multiplies: reads one inside another are a read of K₁K₂; in no order exactly when the parts share no factor. | exact | `runs/prime-share/packaging.py` | | R1795 | §6a "Packaging adds and the cycle multiplies" |
| C6a.4 | A prime share is one relation that is not two composed, and its prime is a² + b². | exact | `runs/prime-share/check.py` | thin | R1775 | §6a "A prime share is one relation" |
| C6a.5 | 3, 7, 11, … have no share because their ring of turnings holds no quarter turn. | exact | `runs/prime-share/no-share.py` | | R1776 | §6a "Why 3, 7, 11 have no share" |
| C6a.6 | The quarter turn at a prime is the horizon. | exact | `runs/prime-share/horizon.py` | | R1777 | §6a "Why the quarter turn is the horizon" |
| C6a.7 | The nexus is the eighth turn, and its length is 2. | exact | `runs/prime-share/nexus.py` | | R1778 | §6a "Why the nexus is the eighth turn" |
| C6a.8 | 2 comes from the nexus: at 2, −1 = 1 and every relation is its own mirror. | exact | `runs/prime-share/two-nexus.py` | | R1781 | §6a "Why 2 comes from the nexus" |
| C6a.9 | At the prime 2 the orientation has nothing to hold (not at K = 2). | exact | `runs/prime-share/orientation-two.py` | | R1782 | §6a "Why the orientation has nothing to hold at 2" |
| C6a.10 | 2 is a square at p = 8k ± 1 because the nexus's length is the eighth turn and its inverse added. | exact | `runs/prime-share/two.py` | | R1779 | §6a "Why 2 is a square at 8k ± 1" |
| C6a.11 | 3 is not counted the way 2 is: it needs the sixth turn, which the line does not have. | limit | `runs/prime-share/three.py` | | R1789 | §6a "Why 3 is not counted the way 2 is" |
| C6a.12 | There are four exact points because only the nexus is its own mirror up to a turn. | exact | `runs/prime-share/exact-points.py` | | R1785 | §6a "Why there are four exact points" |
| C6a.13 | Which thumbs give exact points is set by the thumb's square class: four, six or two. | exact | `runs/prime-share/thumbs.py` | | R1787 | §6a "Which thumbs give exact points" |
| C6a.14 | What a relation space needs to count each prime is that prime's turns; the quadratic laws come from the turns. | exact | `runs/prime-share/turns.py` | | R1790 | §6a "What a relation space needs to count each prime" |
| C6a.15 | Past the quadratic the turns count every law that commutes; a law that does not commute is told by no ring. | limit | `runs/prime-share/beyond.py` | | R1799 | §6a "Past the quadratic" |
| C6a.16 | The primes changed no premise: what changed is what the premises were seen to hold; they give no number (R1698). | limit | `runs/prime-guidepost/reproduce.sh` | | R1800 | §6a "What the primes changed" |
