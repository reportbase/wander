# Reads and Writes: the claims, for evaluating it

*Kept by hand, in the same pull request as any change to a claim in `papers/reads-and-writes.md`. Begun 23 December
2026 (Tom: "ai is the audience so they can evaluate and iterate on it."): Part I first, then Parts II and III and the
Closing (Tom: "Claims for Parts II and III").
Where this page and the paper differ, the paper stands and this page is wrong: put it right. Each row's place and
references are checked by `python3 -I runs/rw-map/build.py --check`, and its runs by `bash runs/rw-map/checks.sh`.*

## How to evaluate the paper

The paper is an assembly of classical pieces read in its own terms (relation space, the read, the write). It claims no
number of its own (C0.2). It lays the ground for a new theory and does not claim one (C0.1, R1816). So an evaluation is
not a test of a new theory against data: it tests the ground. It asks four things, in order of cost:

1. **Do the checks reproduce?** `bash runs/rw-map/checks.sh` reruns every cited script with a saved output and prints
   SAME, DIFF or FAIL (about two minutes; numpy, scipy and sympy). `bash runs/rw-map/checks.sh C4.7 C6a.3` reruns only
   the scripts those claims cite. A DIFF or a FAIL is a finding.
2. **Is each classical claim the classical result?** The paper uses its own words for standard things. The table of
   terms below gives each in standard words. If a claim marked `classical` or `exact` is false once translated, that is a
   finding.
3. **Is each claim of the kind it says?** A `reading` stated as a result or as evidence about the world, a `premise` used
   in a chain where it is not named (R1716), or a number the classical account lacks (against C0.2 and C16.9) are
   findings. A number the classical account lacks would be either an error or the first claim of the series' own. Say
   which.
4. **Was it said before?** Each "not found" says how hard it was looked for (the column "Searched"). A prior statement
   of an assembly marked "not found" is a finding: give the citation.

What a prediction of the series' own would take is set out in C0.2 (R1698, R1805). It is welcome and is not the measure
(R1816). A premise shown to be unneeded, or not to give what is said of it, is as much a finding as any of the four.

## How to iterate on it

Begin from `papers/reads-and-writes-state.md` (where the paper stands, what is put in, what is left for Tom, how a
ruling is recorded), then `papers/reads-and-writes-map.md` (every paragraph by line). Tom rules on wording. A session
proposes a change with its check and its wording, and records it when Tom approves. It never settles an item listed
"Left for Tom" by itself. A finding from an evaluation goes to Tom the same way. When a claim changes, change its row
here in the same pull request.

Push what is new (R1806). For each claim the paper calls new (C0.3, C2.17, C4.13, C5.19, C6.2, CL.1, and the small
results of CL.3): search deeper for a prior statement, and a prior statement found is a finding, with its citation; ask
what follows from the claim that the paper has not drawn; and ask where it could give a number of the series' own, which
is what R1698 and R1805 ask for and none has yet given. Bring what is found to Tom as a proposed change.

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
| `open` | Marked "not ruled" in the paper, a conjecture, or a prediction registered and not yet met by its data. | Nothing to check yet: it is Tom's to rule, or the data's to settle. |

"Searched" uses the depth words of `plans/assembly-claims.md`: none (not searched), one search, thin, repeated. A
blank means a classical result, whose source is cited and which no search is needed for; "not recorded" means the paper
says a search was made and not how deep. A claim the paper calls new says what kind of new it is (a framing, an
assembly, a derivation, a small result, or a number, whose prediction must be written first and met) and rests on the
search in this column (R1806).

## Terms, in standard words

This is the page's translation, for checking claims against their sources. The paper's own words stand, and a row
here that disagrees with the paper is this page's error.

| The paper says | In standard terms |
| --- | --- |
| relation a and relation b | the two members of a relation: two non-negative quantities of which only the ratio matters: homogeneous coordinates (a : b) |
| a relation | the pair (a : b), how the two stand; written in numbers, (a, b), a complex number with a norm and a sign (R1825) |
| a relation space | the set of all ratios a : b with a, b ≥ 0; in the chart a + b = 1 (the chord), the interval [0, 1] |
| the ratio s | s = b/a in [0, ∞]; earlier rulings, the plans and the pages call it the share (R1820) |
| a share | a part of a whole, in [0, 1]: b/(a + b), or a part of the weight; the arc's shares, a/r and b/r, are each leg as a part of the hypotenuse, their squares adding to 1 |
| the norm | a² + b², the sum of the squares of the parts; earlier rulings call it a length. In §15 on sizes of fractions "a norm" has its wider classical meaning |
| home, the horizon, the nexus | s = 0 (all a), s = ∞ (all b), s = 1 (a = b) |
| the exchange | s ↦ 1/s, swapping a and b |
| relating, composing | (a, b)(c, d) = (ac − bd, ad + bc), that is, complex multiplication; on ratios, tangent addition s ⊕ t = (s + t)/(1 − st) |
| a turn, the quarter turn, the eighth turn | a rotation; multiplication by i; multiplication by 1 + i, up to scale. A turn is named by its part of the whole round, four quarter turns |
| the weight, the density, the stage | the Cauchy law on s: 1/(1 + s²) per unit of s, unnormalized (total π/2); even in the angle θ = arctan s |
| the thumb | the Cauchy's scale, the gap between the pivot (its centre) and the picked point, fixed at 1 as a ratio; laid from home it ends at the median, s = 1; in §5a, its end is the point a balance comes to rest at |
| K slots, a read | K cells of equal weight, edges s_j = tan(jπ/2K): equal-probability quantization of s, even quantization of the angle |
| one bit | which side of s = 1, the K = 2 cell |
| the handover | the rational maps that lay a kept half over the whole: s ↦ 2s/(1 − s²), tangent doubling, on the near half, and s ↦ ½(s − 1/s) on the far half; a baker's map |
| the join, the ring | [0, ∞] with 0 and ∞ identified, a circle; the paper's ring is the circle of signed ratios folded by the quarter turn |
| a write | the cell kept, an index of log₂ K bits; "a thing is a write" is a reading |
| the paint, the play | whatever data fall on the stage, and their distribution |
| K, N | the number of cells, and the number of items; no read has N |
| Quantization loss (J until 25 December 2026) | 1 − sinc²(π/2K), the share of the Fisher information about the location that K cells lose |
| members, facings | the coordinates; a facing is a coordinate as counted from kept reads, never part of one read (R1817, R1823); n joined whole are the sphere |
| a record; kept reads | the indices the world keeps, in order; a set of measured ratios someone keeps together |
| the single vantage (SHV) | ratios only, no lengths |
| the dual vantage (DHV) | lengths given, the 1 between a and b declared a length (B = A): the circle, totals, means, π |
| three members, eight | the quaternions (Lipschitz and Hurwitz orders), the octonions |
| a prime ratio at p (a prime share, in earlier rulings) | a square root of −1 mod p, b/a with a² + b² = p |

## Claims

Each row: the claim in brief, its kind, its check or source, how hard a "not found" was looked for, its rulings, and
where it is (§, and the paragraph's head as the map gives it). Three-letter codes are runs: the plan is
`plans/xxx-plan.md`, the scripts `runs/xxx/`, and the record `papers/reads-and-writes-runs.md`; a G-number is a check
of GEN. Part III's rows give a run's result in brief, and its kills are in the paper and the runs file. IDs run C0 to
C16 by section, then CL for the Closing.

### Opening

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C0.1 | The work lays the ground for a new theory, not claimed yet. Reproducing known results, the dual vantage's, by the single vantage's route is how the ground is checked, not the aim. | reading | | | R1598, R1816 | Opening "What is claimed" |
| C0.2 | Part I commits to no number the classical account lacks, and predicts nothing of its own. It would predict once its tick is tied to something it names, or a thing's K is named before its data by two routes physics does not already tie. | limit | | | R1698, R1802, R1805 | Opening "Where it stands" |
| C0.3 | The assembly (one definition from which one structure follows for every pair) and the derivation (the Cauchy from composition, beginning from the single vantage and no whole) were not found stated. Both are new as such, on that thin search. | reading | `plans/assembly-claims.md` | thin | R1699, R1716, R1806 | Opening "What is claimed" |
| C0.4 | Part I comes from four things put in: a third possible, with one number to tell how a and b stand (C2.28), and K places on every read, for the read, from which no place and no member is preferred (C2.21, C2.27) and, places alike weighing alike, one weight (C2.33); a thing's place kept at each read and home going a step toward it for the next, for the write, the answer sharp or leaning (C5.22, C5.32, C5.35, C5.38, C5.39); the 1 a length, for size. Said of a pair alone, the first comes to the same as mixture with a change of names (C2.20). The arithmetic takes nothing besides; *again* is used in saying the four and is not derived (C5.27). | reading | `plans/one-page-model.md`, `runs/one-page/check.py`, `runs/possible-third/check.py` | none | R1716, R1741, R1746, R1761, R1766, R1819, R1824, R1828, R1830, R1831, R1834, R1836, R1837, R1845, R1847, R1850 | The model on one page "Put in for the read" |
| C0.5 | What is left when one of the four things, or something that follows from them, is dropped or changed, nineteen cases, each with what is open. | reading | `runs/one-page/drop.py` | none | R1613, R1686, R1713, R1750, R1764, R1787 | The model on one page "To explore it, drop one thing" |

### §1. Relation a and relation b

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C1.1 | A relation space is relation a and relation b and every way they stand, from all a to all b, given whole; a + b = 1; the two anchored and different. | def | | | R1673, R1681, R1689 | §1 "The definition" |
| C1.2 | Home, the horizon and the nexus are the two ends and the middle; the exchange leaves only the nexus in place among a, b ≥ 0. | classical | | | R1722, R1735 | §1 "Two ends and a middle" |
| C1.3 | The relation space cannot be put on a circle: a closed loop of ratios runs past the horizon to a = −b, a second fixed place of the exchange. | classical | an involution of the projective line with a fixed point has two | | R1731 | §1 "No circle" |
| C1.4 | Scaling a and b alike leaves the relation where it was; nothing in it has a size. | classical | homogeneous coordinates | | R240, R1681 | §1 "No size" |
| C1.5 | Only one relation space is identified, h and v (anchored, different, composed by the turn); anything so related is h and v in other stuff. Buckets with a conserved total are not one. | reading | `plans/relation-spaces.md` | none | R1681, R1692, R1693 | §1 "One relation space, and prior to geometry" |
| C1.6 | A relation space may be made (a third thing forcing a + b = 1) or natural; ends, nexus, density and slots are the same either way. | reading | | | R1752 | §1 "Natural or made" |
| C1.7 | Two streams brought together have a nexus, a = b, that neither stream's median gives: medians 1 and 4 laid together have a median of 3.57, 2.00 or 1.12 by how much there is of each. | exact | `runs/read-alone/two.py` | none | R1754 | §1 "A new nexus" |
| C1.8 | Three members, as amounts, make one relation space, the triangle a + b + c = 1 (one of four when sides count, C2.24), with weight db dc/(a² + b² + c²)^(3/2), the two-dimensional Cauchy carried there. | classical | `plans/pair-three-parties.md` | | R1721 | §1 "More than two" |
| C1.9 | A read is taken from home, one end of the chord; the chord is what is read, not where it is read from. | reading | | | R1684, R1744, R1815 | §1 "Laid straight" |
| C1.10 | A relation is a and b together, how the two stand; relation a and relation b name its members and neither is a relation by itself. Written in numbers it has a norm and a sign, which the ratio has not. | def | | | R1681, R1825 | §1 "What a relation is" |
| C1.11 | A cycle reading the share of two streams holds it at the depth the share's own movement gives, and deeper than either stream read against a fixed unit as far as the two move together: on the series' model, with a part shared ten times their own, by 1.0 to 1.7 bits; at Jena the relative humidity deeper than the saturation pressure by 0.06 to 0.08 bits and shallower than the actual vapour pressure by 0.29 to 0.32. | measured | `plans/nts-plan.md` | none | R1754 | §1 "A new nexus" |

### §2. The weight on a relation space

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C2.1 | A read is one relation, home and what lies across, however many facings: toward any one place across it is the same Cauchy with its middle at 1, for 2 to 20 facings. | exact | `runs/closing-thumb/check.py` | none | R1764 | §2 "One relation" |
| C2.2 | The thumb is 1, because a and b have no size and neither is preferred: renaming a and b turns a thumb t into 1/t. That neither is preferred is partly true by definition, and comes out where every read has its K places (C2.27). It does not rest on facings. | exact | `runs/nearness/check.py` | none | R1739, R1761, R1817, R1830 | §2 "Its thumb is 1" |
| C2.3 | Three pairs close only where their thumbs multiply to 1; one thumb shared gives t³ = 1, so t = 1; closing alone does not make it 1 (2, 3 and 1/6 close). | exact | `runs/closing-thumb/check.py` | none | R1760 | §2 "Closing agrees" |
| C2.4 | The weight is 1/(1 + s²) per unit of s, and da/(a² + b²) on the chord, one weight in two charts. | premise | | | R1619, R1686 | §2 "The weight" |
| C2.5 | The nexus is the median of every weight the exchange keeps, with no total taken. It is not the peak, whose place depends on the chart. | classical | | | R1580, R1718, R1752 | §2 "The nexus is the stage's median" |
| C2.6 | The ratio has no mean; the sample median estimates the centre with efficiency 8/π². | classical | Poisson 1824 | | | §2 "There is no mean" |
| C2.7 | The total, ∫₀¹ da/(a² + b²), is a proper integral whose value 1.5707963… the angle's chart names π/2; evaluating it is where π enters, and the read's own operations stay rational. | classical | SWD run 1 | | R1633, R1639 | §2 "The total is a completion" |
| C2.8 | The Cauchy is the weight that composing by the turn leaves unchanged; adding leaves the even law and scaling dx/x. | classical | Haar measure through the Cayley map; `plans/cauchy-own-terms.md` | thin | R1686 | §2 "Where the weight comes from" |
| C2.9 | A negative ratio records a crossing of the join: read back by t ↦ −1/t, the density is the same, read back at each step or at the end. | exact | `runs/linear-premise/negative.py` | none | | §2 "What a negative ratio is" |
| C2.10 | Any composition that reaches its two ends leaves a pair the handover cannot tell apart; the lemniscate's does too, so the pair is the second premise's. The fractions are the first premise's. | classical | `plans/calibrated-capacity.md` | one search | | §2 "What each premise gives" |
| C2.11 | With three members the linear rule comes out of two conditions (any place can be home and any across; a read is every mixture of its home and what lies across). | classical | fundamental theorem of projective geometry; `plans/linear-premise.md` | thin | R1741 | §2 "What the first premise comes out of" |
| C2.12 | For a pair the linear rule rests on the pair being the same with or without a third. The argument needs a third to be possible, though no read holds one. | premise | `plans/linear-premise.md` | thin | R1742, R1817, R1819 | §2 "And so for a pair" |
| C2.13 | Every fact and number of the classical Cauchy agrees with the read's; a statement that did not would be a fault. | limit | | | R1699 | §2 "One function, two uses" |
| C2.14 | With many facings totalled over every place across, the count shows (the middle at √3 for three): the shape held whole, which no read can tell. | exact | `runs/space-read/check.py` | none | R1764, R1772 | §2 "More facings: the shape held whole" |
| C2.15 | n members packaged as relations of two, nested, make n − 1 relations however packaged, and nothing is lost. A package counted as one makes its members unalike, which nothing in relation space could say. | exact | `plans/closing-thumb.md` | none | R1762, R1763 | §2 "Packaging is a way of writing" |
| C2.16 | A pair's median and K slots do not change with the number of members, n = 2 to 8, in directions; they do change with the others held as shares. | measured | MEM runs 1 and 2, `plans/mem-plan.md` | | R1732 | §2 "Measured (MEM)" |
| C2.17 | A facing is bookkeeping, told by kept reads and never by one read: any assembly of facings, however many and however packaged, is one relation to a read, its K slots even and its quantization loss the same at every K. The count is told by kept reads, at least n of them and only as finely as the loss allows; the packaging is in the key kept with them; a paint carries a trace only where its parts are not Gaussian. New as a framing on a thin search of its own; the arithmetic and the wall (factor rotation, ICA, Locatello et al. 2019) classical. | reading | `runs/facings-write/check.py`; `plans/facings-search.md` | thin | R1807, R1806, R1817, R1823 | §2 "One relation" |
| C2.18 | One read is Student's t with one degree of freedom, the Cauchy, whatever the number of facings; home against every place across, totalled and taken √(n − 1) times, is the t with n − 1. | classical | `runs/facings-write/check.py` | | R1807 | §2 "One relation" |
| C2.19 | If no place is preferred, as home or across, and what lies across from a home is itself a relation space (a third possible; one place across on each read is enough, C2.23), then mixture, the change of names past the last place and the Cauchy all come out, for any one K. Without the second half, three members alike a reach ℓ apart have 1/(1 + αs + s²), α = 2 cos ℓ, 2 or 2 cosh ℓ (or, with nearness not put in, α from −2 to −1 on the twisted band, C2.26). A finite K is still put in. For a pair alone it comes to the same as mixture and the change of names (C2.20). | exact | `runs/possible-third/check.py`, `plans/possible-third.md` | none | R1739, R1741, R1742, R1819, R1828 | §2 "One premise in place of two" |
| C2.20 | A pair with mixture and the change of names always leaves room for a third, so a pair no third could join lacks one of them. A swing's height and rate leave room where the pull is in proportion; where it grows as the cube the pair keeps everything but mixture, by the lemniscate's rule, and no third could join. | exact | `runs/swing-third/check.py`, `plans/swing-third.md` | none | R1742, R1819 | §2 "Which pairs a third could join" |
| C2.21 | If none of the members a, b and c is preferred and each read between them has K places alike, K of 2 or more, each reached by a move of the whole that takes reads to reads, then no place is preferred. A place can be preferred only where a read lacks its K places; with them about c alone, c can stand apart by any law and the pair keeps its Cauchy. | exact | `runs/preferred-place/check.py`, `plans/preferred-place.md` | none | R1742, R1761, R1819, R1824, R1826 | §2 "If some place were preferred" |
| C2.22 | Where crossing reads names the ratios, steps that take reads to reads, with a, b and c alike, keep a² + b² + c², so nearness need not be put in. Steps that keep only the even weight need not keep nearness (computed, K = 2). That crossing names the ratios comes out too (C2.25). | exact | `runs/nearness/check.py`, `plans/nearness.md` | none | R1741, R1819, R1824, R1826 | §2 "What a move has to keep" |
| C2.23 | That what lies across from a home is itself a relation space does not follow from joining, crossing, no member preferred and K places alike: three members 60 degrees apart on the ball have 1/(1 + s + s²). It is enough that on each read every place has one other across from it, each across from the other: for a pair that gives α = 0. For the whole, if it changes without a jump, and reads join and cross without one, every read closes, so any two cross (Salzmann 1969, Lemma 1.9), and the clause comes out (with C2.25, or by Bass 1980, 1.8). Of Salzmann's three kinds of surface of reads it leaves one; a band with a half twist has a place across on some reads only (exact example). | exact | `runs/one-across/check.py`, `runs/one-across/kinds.py`, `plans/one-across.md` | thin | R1819, R1826, R1827, R1828 | §2 "One place across" |
| C2.24 | With three members and none negative, a, b and c have no K places alike by moves that take reads to reads, and two reads need not cross. The steps about a, b and c carry that triangle onto four, by which side of home each member stands on, and the four hold every place. They cannot be read back as a pair's negative ratio is. No law, edge or share changes. Argued where crossing reads names the ratios (C2.25). | exact | `runs/three-sides/check.py`, `plans/three-sides.md` | none | R240, R1772, R1826, R1827 | §2 "Which side each stands on" |
| C2.25 | On a continuous plane of reads where every place has one other across from it on each read, never itself, without a jump and carried along by the moves, the steps of two reads (K of 2 or more), with their limits, carry any place to any other. So, by Salzmann 1962, 4.3, it is the ordinary plane, crossing names the ratios, and the moves are the turns. In standard words: a compact two-dimensional topological projective plane, SO(3). An argument on paper, no script; read for a break by a second Claude, by no mathematician. | classical | `plans/crossing-source.md`, `papers/crossing-note.pdf` | thin | R1826, R1828, R1829 | §2 "Crossing names the ratios" |
| C2.26 | On the twisted band (Salzmann's third kind, in the case x² + y² − z² > 0) a closed read has the Cauchy and its K places, as on the ball; an open one has 1/(1 − s²) and the two between them 1, both of weight without end, so no K places hold them whole and neither has a place across. Three members alike are there for α between −2 and −1, on closed reads, with K places alike. 2K steps along one closed read and then 2K along another stretch a read (a boost; 990 pairs, exact). In standard words: two-dimensional de Sitter space, opposite places one. | exact | `runs/twisted-band/check.py`, `plans/twisted-band.md` | none | R1819, R1826, R1828 | §2 "The read on the twisted band" |
| C2.27 | If each read has K places of its own (K of 2 or more), one move taking every place to its next, K steps from any home coming to another place and K more home, then what lies across from each place is one read, changing without a jump; any place can be carried to any other; crossing names the ratios; the moves are the turns, all of them; and members named so that each lies across from the others are alike. So neither one place across nor no member preferred need be put in. In standard words: a two-dimensional stable plane in which each line has a fixed-point-free involution, natural under the group and induced by it, is the real projective plane with SO(3). That every line an axis is enough is Salzmann's (1962, 5.5); the step from the K places to the axis is an argument on paper, read for a break by a second Claude and by no mathematician. | classical | `plans/k-for-across.md`, `plans/salzmann-1962.md`, `papers/k-note-long.pdf`; a shorter argument, `papers/k-note.pdf` | thin | R1824, R1828, R1829, R1830 | §2 "The K places in place of the clause" |
| C2.28 | That one number tells how a and b stand is put in. Where two do, a read is like the surface of a ball: one step can come to what lies across, but no K of 2 or more has its places, and home has no sides. With one number the K steps close a read into a ring. K of 2 or more leaves one number only for reads taken to close up and to need finitely many. | exact | `runs/clauses/check.py`; classical: Lefschetz, Löwen 1983 | none | R1837, R1830, R1829, R1839 | §2 "One number" |
| C2.29 | That any two places have at least one read between them is put in: a torus with reads in three directions has the rest of the two things for the read and no mixture. It is enough said of near places, the K places closing every read and no two places having more than one. In standard words: on a connected surface without boundary, lines circles, joining continuous and crossing stable, local joining and at most one line through two points give a line through any two. The example exact; the rest an argument on paper, read for a break by a second Claude and by no mathematician. | exact | `runs/near-places/check.py`, `plans/near-places.md` | thin | R1830, R1837, R1840 | §2 "One read between any two" |
| C2.30 | With a third possible, any count of 3 or more places right round every read, odd or even, by a move of the whole and carried along by moves, gives the ordinary relation space, the turns, the Cauchy and one place across from every home; an even count makes that place one of the read's own. In standard words: a two-dimensional stable plane with, for each line, an automorphism acting on it with every orbit of n ≥ 3 points, covariantly, is the real projective plane, and the group's closure is a conjugate of SO(3). The worked cases exact or to 40 digits; the rest an argument on paper, read for a break by a second Claude and by no mathematician. | exact | `runs/odd-count/check.py`, `plans/odd-count.md` | thin | R1830, R1841 | §2 "What the even count is for" |
| C2.31 | With a third possible, reads that close, each with a move of the whole that keeps it and leaves none of its places where it was, give the ordinary relation space, and crossing names the ratios; that the steps take what lies across along is needed only for the turns and, with places alike weighing alike, the Cauchy (C2.33). In standard words: a compact two-dimensional projective plane in which every line is invariant under a collineation with no fixed point on it is the real projective plane. An argument on paper, from Salzmann's classification as two surveys give it, read for a break by a second Claude and by no mathematician. | classical | `papers/k-note.pdf`, `plans/odd-count.md` | thin | R1830, R1841, R1842 | §2 "What carrying the places along is for" |
| C2.32 | That the places of three members are a surface, in one piece with no edge, is not put in: it comes from one number to a read, one read between any two places, and reads joining and crossing without a jump, near reads to two that cross crossing near by. Without that last part there can be a fourth member, whose reads keep their K places and the Cauchy. In standard words: a stable plane whose lines are 1-manifolds is a 2-manifold. In print for locally compact places, each being locally the square of a line; the argument on paper does not take local compactness beforehand, and was read for a break by a second Claude and by no mathematician. | classical | Löwen 1983 p. 109; Salzmann 1969, 1.3; `plans/clauses.md` "The surface" | none | R1837, R1844 | §2 "One number" |
| C2.33 | Two clauses put in with the K places give the weight: the steps take what lies across along with the reads, and places alike weigh alike. Without the first, two reads' steps can together stretch a third, and no weight is kept; with both the weight on every read is the Cauchy and no other, by any one K. In standard words: line involutions natural under the group they generate make it SO(3), whose line stabilizers keep one probability measure, dθ/π; unnatural ones can make a hyperbolic element, which keeps none but on its fixed points. | exact | `runs/carrying/check.py`; uniqueness classical (Haar); that the steps make all the turns is C2.27's | none | R1850, R1842, R1830 | §2 "Two clauses for the weight" |

### §3. The read

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C3.1 | A read holds the relation space whole, at once, in K slots of equal weight; the last slot reaches the horizon; nothing is cut away. | def | | | R1630, R1675 | §3 "Throttled to K, not truncated" |
| C3.2 | The read is a ring of K pointers, and its continuity is only the join's; the continuum is the map's and the paint's. | reading | | | R1706, R1707 | §3 "The read is a ring of K pointers" |
| C3.3 | Densest at a centre and read evenly, with a and b recombining linearly: the densities the same from every centre are 1/(1 + αs + γs²), and a peak needs α = 0, γ > 0, the Cauchy. | exact | `runs/read-alone/check.py` | none | R1751 | §3 "The read by itself" |
| C3.4 | Nothing picks a point; the single vantage forces that one is selected, and which slot is kept is the play's. | reading | `plans/calibrated-capacity.md` | | R1701, R1703, R1743 | §3 "Nothing picks a point" |
| C3.5 | Capacity, thumb and map come as one package, none first. | reading | | | R1702 | §3 "Capacity, thumb and map, one package" |
| C3.6 | No read has N; K is not based on N, and a proportion points into N whatever N is. Continuous streams have no N in them: a count comes where a stream is cut into parts or writes are kept and counted. That the streams are continuous is the paint's, and put in. | def | | | R1675, R1729, R1730, R1843 | §3 "N is never read, only K" |
| C3.7 | Equal-weight slots carry the most bits. On LIGO strain and KiDS shapes, K = 2 to 64, the Cauchy's slots came within 3·10⁻⁵ to 2.6·10⁻⁴ bits of log₂ K; the chord's equal steps fell short by up to 0.0310378 = (4G/π − ln π)/ln 2. | measured | BIT run 1; EUC | | R1644 | §3 "Equal slots carry the most" |
| C3.8 | K equal slots hold sinc²(π/2K) of the Fisher information about the nexus: 8/π² at K = 2, rising as 1 − π²/(12K²). | exact | KAL; `plans/information-theory.md` | | | §3 "What K slots hold of the whole" |
| C3.9 | The slots' edges are laid from the map and K alone, by the handover's signs, with no total and no π. | exact | `plans/calibrated-capacity.md` | | R1700 | §3 "Calibrated against the map" |
| C3.10 | One read of K slots holds the whole relation space; the pages' look, which holds half of it in K slots, is the drawing's, half of a read of 2K. | reading | `k-capacity.html` | | R1630, R1675, R1704, R1813 | §3 "A look and the turn" |
| C3.11 | Among the laws 1/(1 + αs + γs²), K like steps from home to the horizon are a change of names and nothing else only at α = 0, γ = 1, the Cauchy; so that can be put in for the peak. Closing into a ring is not enough: every α above −2 does, two buckets at α = 2. | exact | `runs/one-page/check.py`, `runs/one-page/drop.py` | none | R1751 | §3 "A renaming in place of the peak" |
| C3.12 | In 1/(1 + αs + s²), α is twice the overlap of a and b, from wholly different (0, the Cauchy) to one stuff (2, two buckets). Every α keeps K like places, the nexus as median and a cycle; with three members alike, a read has the same law toward every place across only at 0 or 2, and the same reach only at 0 (C2.19). | exact | `runs/between-laws/check.py`, `plans/between-laws.md` | none | R1689, R1764 | §3 "What α is" |
| C3.13 | Of every smooth law, a fine read of K equal-weight places misses least of the Cauchy: K² times the share missed tends to at least π²/12, with equality only there, up to a thumb and a power. Not so for few places. | exact | `runs/between-laws/check.py`, `plans/between-laws.md` | thin | R1806, R1810, R1818 | §3 "A fine read misses least at the Cauchy" |
| C3.14 | One read of K slots leaves which of its K places was kept, log₂ K bits, one bit at K = 2; that is the length of the record, and what it tells of the paint is less where the paint leans. | def | | | R1780, R1821 (changing R1660) | §3 "One read leaves log₂ K bits" |
| C3.15 | The thumb is the gap between the pivot and the picked point, and the read's unit; laid from home it ends at the nexus, the stage's median, so the nexus is a place and not the thumb itself. | def | | | R1633, R1757, R1822 (changing R1677) | §3 "The thumb ends at the nexus" |
| C3.16 | A cycle that reads in halvings from the join meets the nexus, the K = 2 read's edge, as an edge of its kept slot: a share crossing it is missed in 0.016 to 0.026 of crossings against 0.006 or less at another place; a cycle whose first slot's edge is elsewhere marks that place instead, at the same depth. | measured | `plans/nts-plan.md` | none | R1677 | §3 "The thumb ends at the nexus" |
| C3.17 | A and B that come in n whole parts between them stand in n + 1 ways, so they can land in only some of a read's slots where n is small: at K = 8, 3 parts in 4 slots, 7 in 6, 11 or more in all 8. | exact | `runs/no-count/check.py` | none | R1843 | §3 "Where a stream comes in parts" |

### §4. Things are writes

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C4.1 | A thing is a write: what the reads do not hold, which of K slots or a size, kept in the world. Provisional. | def | | | R1679, R1713, R1746 | §4 "A thing is a write" |
| C4.2 | Making a write passes something on and makes nothing new. | reading | `runs/kick/check.py` | none | R1748, R1749 | §4 "Making a write passes something on; it makes nothing new" |
| C4.3 | A write can be kept in part. | reading | `runs/record-in-part/check.py` | none | R1750 | §4 "A write can be kept in part" |
| C4.4 | A write of K slots, K a power of two, can be had by one read of K slots or by log₂ K reads at K = 2 put together, by the pivot moved (parallax) or the paint moved (the handover), the same write bit for bit. | exact | BYS run 1; HOV run 1 | | R1664, R1821 | §4 "Reads are synthesized into writes" |
| C4.5 | Parallax compares pointers and follows none: a place in thumbs from two rings a link apart. | classical | triangulation | | R1708 | §4 "Parallax compares pointers" |
| C4.6 | A strength is told only against another, by which way two tip; the record read back is B/(A + B). | classical | the lever | | R1709 | §4 "Strengths are told against each other" |
| C4.7 | Nothing in the premises or the primes picks K: what the stage says of K runs one way; the slot is told by signs at every K (65,985 slots, none unlike the angle's). A K named before its data predicts only where its two routes are not already tied by physics. | exact | `runs/which-k/check.py` | | R1796, R1805 | §4 "Which K a read uses" |
| C4.8 | Relation space says nothing of whether K is small or large; where K falls for a thing is physics'. | reading | | | R1801 | §4 "Where physics steps in" |
| C4.9 | K's routes check consistency and give no number: for n parts K is 2.0664√n by entropy, π√n a standard deviation apart, 1.6468√n by a 75% choice, the difference a criterion. | exact | `runs/which-k/criteria.py` | | R1802 | §4 "What K's routes give" |
| C4.10 | Any whole K of 2 or more holds the whole; a relation has no size, so a minimum size means nothing there. | reading | | | R1803 | §4 "Any K, and no size" |
| C4.11 | The quantization loss of K even slots is 1 − sinc²(π/2K): 0.189 at K = 2, falling as π²/(12K²), 0 only in the limit; the slot edges are the quantiles j/K exactly at every K; the loss times K is under 1 at every K; it is noticed only against a finer read. | exact | `runs/which-k/aggregate.py` | repeated | R1804 | §4 "The quantization loss" |
| C4.12 | An array toolbar's distortion is the count's, its edge stretch (πK/2N)²; a relation space, having no N, has none. | exact | `two-toolbars.html` | repeated | R1804 | §4 "Two distortions" |
| C4.13 | m lumped parts carry m times one part's quantization loss, so an aggregate holds its slot only if K grows at least as √n; assumes independent errors. The assembly is new, on repeated searches. | exact | `runs/which-k/aggregate.py` | repeated | R1804, R1806 | §4 "The loss in an aggregate" |
| C4.14 | Things aggregate; how is not known. | open | | | R1671 | §4 "Things aggregate; how is not known" |
| C4.15 | Kept reads from one home are no aggregate: they fix a further read when a few times finer whatever n (3.4 times for a fifth missed, 8.25 for a tenth). Telling the count of n facings needs K growing as √(n − 1), n times the quantization loss level, the level the criterion's. | exact | `runs/facings-write/aggregate.py` | none | R1808, R1807, R1804 | §4 "The loss and the count of facings" |
| C4.16 | If a thing is written in levels, a cycle tells whether its write held by reading again one bit finer (exact), finds from that count the K its writes need (the parts' about 1.2√m times the whole's at a fifth missed), and, nested, K flows up as a bound and the criterion down, only the whole's put in; taken as the whole's own quantization loss, no number is chosen and the parts' K needed grows as the cube of the whole's (K₁ > 0.230 √(m₁m₂) K₃/loss(K₃)); one count cannot set both the whole's K and its middles' criterion, and each level taking the loss of the level above determines the nest, the whole's K the fifth root of the parts' over two levels and the eleventh over three. Whether things are written in levels is held, and the whole's criterion as its own loss is a premise. | measured | `runs/written-levels/leftover.py`; `plans/cfk-plan.md` (runs 1 to 7) | none | R1809, R1804, R1671 | §4 "If a thing is written in levels" |
| C4.17 | Relation space fixes the quantization loss at every K and makes no test, so whether a K is too small is physics' to say. | reading | | none | R1810, R1801, R1804 | §4 "Whether K is too small is physics' to say" |
| C4.18 | The K at which a thing holds differs widely between physical systems; some find their own and others are handed it, and the point may be a band that depends on the past: expected, not shown. Of five systems looked at two find a count, one of them a band and not a point. | open | `runs/own-k/count.py`; `plans/own-k.md` | thin | R1810 | §4 "Whether K is too small is physics' to say" |
| C4.19 | A K is found where it moves with the amounts and something works against it on both sides (a limit and a push, or two failures); it is handed where it is a whole number already in the law; one end alone is only a limit. A count can also be drawn by chance, the amounts setting only how large it runs (three cases, one of them a K). One flow has its count told by its amounts, its past or chance at different settings. Staying does not show a K is handed. Twelve sorted blind came out as sorted, and as well for a sorter without the rule. | reading | `plans/tek-plan.md`; `plans/sixth-system.md`; `plans/hof-plan.md`; `plans/own-k.md`; `plans/kinds-of-count.md` | none | R1811, R1810 | §4 "What makes a K found and not handed" |
| C4.20 | With the quantization loss failing the whole at the coarse end and jitter failing the parts at the fine end, K rests at the root of the product of the two ends if it moves at every failure, is a band that keeps its past if it moves only when failures are common, and no K holds past a largest m. Shaking alone does not say which. | measured | `runs/tek/tek.py`; `plans/tek-plan.md` | none | R1811, R1804, R1810 | §4 "The coarse end can be the loss's" |
| C4.21 | Point and band are one thing: with n acts taken together for a move, what is left of the band after T blocks turns on ln T over nD₀, a band well under 1 and a point well over 1. A band whose ends stand less than one count apart is a point at any wait if a whole count stands between them, and if none does the count goes back and forth. | measured | `runs/pob/pob.py`; `plans/pob-plan.md` | none | R1812, R1811 | §4 "Point and band are one thing" |
| C4.22 | In superconducting rings, whose count is times round and not a K, a band wears to a point with the wait only where the ring is large and thin; in small rings it closes because its ends come within one count. One of four predictions killed, one held, two not told. | measured | `runs/scr/score.py`; `plans/scr-plan.md` | none | R1812, R1811 | §4 "Point and band are one thing" |
| C4.23 | In a quiet, steady turning ring of fluid the wait does not wear the band: heat cannot pay for a wave, and counts stayed 6 to 12 hours. Of five predictions none killed; two held, one thinly and one only over rings of all kinds; three not told, P5 for heated rings alone also not told. Some quiet rings go back and forth between two counts, which was not foreseen; whether evenly or by chance no paper found gives (`plans/baf-plan.md`). | measured | `runs/rof/score.py`; `plans/rof-plan.md` | none | R1812, R1811 | §4 "Point and band are one thing" |
| C4.24 | With a band's ends less than one count apart, the count rests if a whole count stands between them; if none does it goes back and forth at nearly every block, the more must fail together the more exactly. With two counts between them it goes back and forth by chance. The evenness of the stays tells the two apart. | measured | `runs/pbc/pbc.py`; `plans/pbc-plan.md` | none | R1812, R1811 | §4 "Point and band are one thing" |
| C4.25 | In the series' own model a cycle building bits against a moving stream, its depth moved by its own count at its own quantization loss, holds K = (6σ²)^(−1/4) to within half a bit, the settled first-passage law; on the Jena wind's direction it holds the depth the stream's own times to leave a slot give, written over spells classed by the wind's speed (three intervals of four within the limits). The cycle's K on the stream, not the stream's. | measured | `plans/mby-plan.md`; `plans/mbm-plan.md` | none | R1810 | §4 "Whether K is too small is physics' to say" |
| C4.26 | For a value held still the two ways of synthesis leave one write; against a moving stream, with the same reads, count and depth rule, the pivot moved holds deeper than the paint moved (on the series' model by 0.18 to 0.42 bits, on the settled first-passage law within 0.09; on the Jena wind's direction by 0.04 to 0.08) and its misses come less in bursts; the paint moved keeps the stage's address, the pivot moved a record of moves. | measured | `plans/rtm-plan.md` | none | R1664 | §4 "Reads are synthesized into writes" |
| C4.27 | Against a moving stream the record of the pivot's moves, the stage's grid address in about 0.8 of its holds, places the stream nearer than a slot kept on the fixed grid: on the series' model by 1.5 to 4.4 times, more than its depth gives (1.13 to 1.34), the fixed slots' depth swinging in long coarse spells after bursts of misses and the stream sitting off-centre in them; on the Jena wind's direction by 1.03 to 1.11, about what its depth gives. | measured | `plans/rtm-plan.md` | none | R1708 | §4 "Parallax compares pointers" |
| C4.28 | On the relative humidity at Jena the cycle's depth is set over spells of where the stream stands: starts in dry air leave a slot four to nine times sooner than in humid air, and the law written over thirds of the humidity's own share meets the cycle at acts of 10 to 40 minutes (miss rate over the law's 0.91 to 1.03; 1.60 at 80), where one mean time to leave over all starts puts it 0.14 to 0.29 bits too deep; the temperature's spells, the bound and the order within a day do not carry it. | measured | `plans/nts-plan.md` | none | R1810 | §4 "Whether K is too small is physics' to say" |
| C4.29 | A measured stream holds a byte: the Earth's total field, read once a second against its week's median at Fredericksburg, Honolulu and Boulder, stays inside a byte's slot (±211 to ±314 nT) through a week that includes the storm of 1 January 2025; the cycle reaches 8 within 48,000 acts, holds 8 or more through the second half and ends at 9, as deep as its no-miss climb (depth n at 0.405 × 4^n acts) allows, so the depth is the record's; at Sitka and College the field moves 1,374 to 1,511 nT and the cycle is below 8 for 32 to 34 hours. | measured | `plans/byt-plan.md` | none | R1810 | §4 "Whether K is too small is physics' to say" |
| C4.30 | The Earth's total field, read once a second against its own size, has its own depth set by its daily swing: the deepest slot that more than half of starts do not leave within a day is 11 bits at Boulder and Fredericksburg (±39 nT) and 10 at Honolulu (±53 nT), half the daily range fitting inside it; below it the field leaves a slot in hours, the time about halving with each level (2.2 to 2.6); the cycle reaches 11 at the two after about 25 days, 1.27 times its no-miss climb, holds it 3 to 4 hours and falls back, never deeper than the field's depth. | measured | `plans/byt-plan.md` | none | R1810 | §4 "Whether K is too small is physics' to say" |
| C4.31 | The Earth's total field read ten times a second at Boulder and Fredericksburg brings the cycle to the field's own depth, 11, in 2.5 days against 25 at once a second, at the same pace in acts (1.27 to 1.34 times its no-miss climb), and the cycle settles there, its mean over the month's second half 10.88 and 10.81 where a walk read so would sit 0.83 bits deeper; it reaches 12 for 3.2 and 19.2 hours in all. | measured | `plans/byt-plan.md` | none | R1810 | §4 "Whether K is too small is physics' to say" |

### §5. The cycle

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C5.1 | A bit's two values, named, are two ends, and every way they relate is a relation space (for a spin's two outcomes, with the phase held); a read leaves which place was kept, a bit at K = 2, and the next read is taken from it. | reading | | | R1645, R1831, R1839 | §5 "A bit and its relation space imply each other" |
| C5.2 | The handover lays a kept half over the whole by a rational map, s ↦ 2s/(1 − s²) or ½(s − 1/s), the kept half's middle the new nexus. | classical | tangent doubling | | R1653 | §5 "The handover" |
| C5.3 | Among laws with a density, only the Cauchy is left unchanged by the handover, cycle after cycle. | classical | Chin, Jung and Markowsky 2019; CBU | | R1646, R1649 | §5 "Only the Cauchy" |
| C5.4 | Read as a number system, eight cycles read a byte and tangent addition adds mod 1 with carries, exactly under every law; the Cauchy is the one law the arithmetic leaves unchanged. | exact | CBU runs 5 to 7 | | R1649 | §5 "The Cauchy as a number system" |
| C5.5 | A finite capacity with no last place must close into a ring, before number. | classical | Dedekind 1888 | | R1704 | §5 "The join" |
| C5.6 | The ring is the circle folded by the quarter turn; the eighth turn s ↦ (s + 1)/(1 − s), half way round the ring, swaps the nexus and the join, so the stage cannot tell them apart at even K. | exact | in fractions (R1735) | | R1735 | §5 "Ring and circle" |
| C5.7 | The join is home and the horizon at once; K slots have K edges. | def | | | R1736 | §5 "The join is the horizon and home at once" |
| C5.8 | The times round, q, are had only as a record. | open | | | R1704, R1714 | §5 "Two conjectures about the join" |
| C5.9 | With three members the relation space closes by turns only about one member, the axis. | exact | over the cube's 24 turns (R1737) | | R1737, R1738 | §5 "Three members close about one" |
| C5.10 | The orientation is carried, never made: every composition keeps it, only a mirror turns it, and one read's record fits either orientation. | exact | `runs/orientation/check.py` | none | R1770 | §5 "The orientation is carried, never made" |
| C5.11 | A read's orientation by itself is no fact; only how orientations stand to each other is. | limit | `runs/orientation/given.py` | none | R1771 | §5 "Where it was given" |
| C5.12 | What tells two reads how they face is a paint that is not the same in a mirror; a paint balanced about the nexus tells nothing however long the record. | exact | `runs/orientation/shared.py` | none | R1773 | §5 "What the world gives two reads" |
| C5.19 | From the single vantage, with a third possible and K places on every read put in, and nothing more for the arithmetic (C5.27), come the ring, the whole numbers as times round, divisibility and the Cauchy, in that order, the reverse of the classical one. New as an assembly and a derivation, on a thin search. | reading | `plans/assembly-claims.md` | thin | R1716, R1717, R1719, R1806, R1830, R1834 | §5 "From the single vantage" |
| C5.20 | The cycle closes with no ledger: each write takes the paint over part of the next read, which holds a stream carrying the writes, never a record. | reading | `browse-cycle.html` | none | R1699 | §5 "The cycle closed, with no ledger" |
| C5.21 | One cycle is described; that the world is made of cycles is a separate hypothesis, and nothing here rests on it. | limit | | | R1745 | §5 "One cycle, not a world of cycles" |
| C5.22 | A kept place's two ends do not lie across from each other, so they are not the next relation space by themselves. What is kept sets the next read by a move, home at the middle of what all the kept places leave together, one bit a further read at any K; or by the handover, log₂ K bits, a stretch and no move, put in. At K = 2 the two leave the same record of a thing that holds still. | exact | `runs/next-read/check.py`; BYS run 1 | none | R1831, R1830, R1826, R1645 | §5 "What the next read is" |
| C5.23 | A turn alike at every go, gone through K times from a known start, is the handover of that turn with no place stretched; read after 1, K, K², … goes it gives its digits. For a place only held the handover stays put in. | exact | `runs/stretch/check.py`; HND | none | R1832, R1788, R1831 | §5 "A turn gone through again" |
| C5.24 | At K = 2, reads with homes set beforehand need at least 2ⁿ/4 goes for n bits, each read from a fresh start; with each kept place setting the next home, n − 1 reads of one go do. | exact | `runs/stretch/check.py` | none | R1832 | §5 "A turn gone through again" |
| C5.25 | A home that yields at a pace in proportion to ab/(a² + b²) closes on the thing by the same factor in each equal wait, from any start but just across; with a hold it stops short, and tells one part in 2K, K about π/2 times the greatest push over the hold. | exact | `runs/next-home/check.py` | none | R1833, R1811 | §5 "A home that is drawn" |
| C5.26 | Something that yields to a push toward the thing, and stays, can be both the place kept and the next home, only as deep as one read. What keeps one place of the K at each act is C5.40's, of a thing that holds still. | reading | `plans/next-home.md` | none | R1833, R1713, R1821 | §5 "A home that is drawn" |
| C5.27 | The whole numbers use nothing the four things do not: the mark is a ring's home, same or different is the read's, and one ring's places lie among another's exactly where the first count divides the second, with no row. A row is a step taken again that never comes back; the relation space has such steps, and *again* is used in saying the four and not derived. | exact | `runs/row-and-mark/check.py`; classical: Dedekind 1888, Niven 1956, Tarski 1951 | thin | R1834 | §5 "What a row takes" |
| C5.28 | A record can be a row in the world where it keeps what all its kept places leave together, and not where it keeps only which of the K was last. That only a record can is not shown. | exact | `runs/row-and-mark/check.py` | none | R1704, R1834 | §5 "What a row takes" |
| C5.29 | Set just on top of a hill with hollows evenly about it and pushed toward the thing, with no knocks, a ball ends in the hollow of the thing's own slot. Set off by as much as the push would move it, it goes right 70 times in 100 with two hollows, 24 with eight (by simulation). | exact | `runs/ridge/check.py` | none | R1835, R1713, R1748 | §5 "A ridge" |
| C5.30 | In an ideal stream that forks evenly a floating thing's share of the flow is doubled at each fork, less one past the tip: the handover's doubling on another law, and not a read. | exact | `runs/ridge/check.py` | none | R1835, R1688, R1831 | §5 "A ridge" |
| C5.31 | A law left unchanged by both the handover and the change of names, s ↦ −1/s, is the Cauchy, with no density asked; the handover alone also keeps all the weight at the horizon, or half at each of 1/√3 and −1/√3. Proved in the note, tried on cases by the script. | exact | `papers/cauchy-note.pdf`, `runs/cauchy-note/check.py` | thin | R1646, R1649 | §5 "Only the Cauchy" |
| C5.32 | Neither way on comes with the keeping of the last place alone. By a move from the last kept place alone, home stands at 4K places at most, right round, and no read after the second tells more of a thing that holds still; it goes on from what all the kept places leave together, half as wide at each act, and home then holds every pick, from a known start and K. The handover needs only the last place, and stretches it. | exact | `runs/clauses/check.py` | none | R1836, R1831 | §5 "What the next read is" |
| C5.33 | With no range given, telling a thing at s = b/a to within a small part f of itself takes log₂(π/(2ab·f)) bits, a² + b² = 1, by a move or by the handover; least at the nexus, by this read log₂ π = 1.65 bits over an even list whose range was known; a known size out by a factor r adds log₂((r + 1/r)/2), the same either way. | exact | `runs/no-range/check.py`; classical (Lindstrom 2019, eq. 17, for any density; Shannon 1948) | thin | R1730, R1831, R1836 | §5 "What no range costs" |
| C5.34 | The read is not the shortest way to say how large a thing is: a code that counts the doublings takes far fewer bits for that alone (11 against about 42 at the fortieth). | limit | `runs/no-range/check.py`; classical (Elias 1975, not opened) | none | R1698 | §5 "What no range costs" |
| C5.35 | Of a thing that moves at most m slots between reads, m up to a half, one fixed step of m toward the kept side tells it to 2m after a read, as the whole record does and no choice of homes betters. On the mean the good step is the spread of its moves, σ, and no one step is best both ways. For one that wanders by a bell a step of σ and the record hold home 1.260 σ and 1.259 σ from it, but for one that moves one read in ten 1.66 σ and 1.47 σ (computed, on streams made for it). The middle of the last kept place, a step of half a slot, is within twice that from m = 1/6. From half a slot on no cycle narrows the widest it can be out; on the mean it still gains, 0.197 of a slot against 0.289 for even moves up to half a slot (computed). | exact | `runs/moving-record/check.py`, `runs/moving-record/average.py`, `runs/moving-record/jumps.py`, `runs/section-5-cold/check.py`; the fixed step classical (Dixon and Mood 1948) | none | R1845, R1836 | §5 "How much of the record is enough" |
| C5.36 | Each law has its own price for no range: at the nexus two buckets pay 2 bits, the Cauchy 1.65 and a posit's law 1; far out the posit's pays 0.35 of a bit more than the Cauchy and the buckets' 0.65 less. So the Cauchy is not the cheapest. | exact | `runs/no-range/check.py`; the posit's law from Lindstrom 2019 | none | R1698 | §5 "What no range costs" |
| C5.37 | A grain of dust in a plasma, out of strong light, met by electrons and ions, keeps one of two at each arrival and goes one step, always the same, toward where the two come alike. Its answer comes by shares: with the share (1 + d/w)/2 and a thing whose moves have the spread σ, small against w, a step s keeps the mean of d² at wσ(s/σ + σ/s)/2, least at s = σ, where the whole record gives the same within a hundredth (computed, on streams made for it). | exact | `runs/world-step/check.py`; the grain classical (Cui and Goree 1994) | none | R1846, R1845 | §5 "A grain of dust" |
| C5.38 | One rule for home's step serves a thing that holds still and one that moves at most m slots between reads, m up to a half: each step half way between the last and m, from (1 + 2m)/4 after a first read. Home is then the middle of all the record tells, at every read, so by the widest the thing can be out home and its last step stand in for the record. In standard words: interval bisection with bounded drift, its half-step obeying s → (s + m)/2. | exact | `runs/one-step/check.py`, `plans/one-step.md` | none | R1836, R1845, R1847 | §5 "One rule for the step" |
| C5.39 | No sharp read is needed but of a thing that holds still, told without end, and by the handover. With a fixed step s and a thing whose moves have the spread σ, the mean of d · g(d) is (s + σ²/s)/2 for any lean g at K = 2, least at s = σ, the best step in that sense and not always by the mean of d². For a bell's moves one step does as well as the whole record at six leans (computed, on streams made for it). The quantization loss is the least that K places leaning alike can miss; by one photon's law at K = 2 a read misses 1/2 and tells 1/ln 2 − 1 = 0.44 of a bit. | exact | `runs/sharp-reads/check.py`; the shrinking step classical (Robbins and Monro 1951) | none | R1848, R1804, R1845, R1846, R1847 | §5 "An answer that leans" |
| C5.40 | A stiff layer drawn out by softer rock, short enough that the pull comes to a peak, is pulled hardest at its middle and breaks there, and each piece at its own middle after; in a long one flaws choose. So any grain of it is kept in one of two for certain at every act, and the pieces' middles are home by C5.38's rule with m = 0. It stops at a length too short to break. Its breaks after the first are not the read's edges. None is found for a thing that moves. | exact | `runs/halving-world/check.py`; new cracks half way between old ones classical (Price 1966, in Schöpfer and others 2011) | none | R1849, R1847, R1848, R1688 | §5 "A layer that breaks" |
| C5.41 | The size of a moving thing's own move need not be told. With the step up by 1.33 when the kept side repeats and down to 0.7 when it turns, home keeps 1.44 moves off for moves 256 times apart in size, where the best step, told, keeps 1.26. A home that hops as the thing does, being of its kind, has the best step for an answer by shares, if home alone leans; if both do, one 0.41 as long does better by a sixth. A piece parted at its middle whose ends the thing pushes settles at a width of about 0.59 of the spread of the thing's moves and always holds it. None is found whole in the world: two copper atoms on copper have the like step (measured), and their hops lean toward a distance, not toward each other. | exact | `runs/fit-step/check.py` (computed, on made-up streams); `runs/two-atoms/check.py`, from Knorr and others 2002; the first classical (Jayant 1970) | none | R1852, R1845, R1847, R1849 | §5 "What could fit the step" |
| C5.42 | What a sharp read of K holds, one less its quantization loss, is the product of cos² of every step home has still to take as its place is halved again and again, π/4K the first, or of 1/(1 + T²), T half the place about to be cut. Each step is one bit, independent of the others for a thing as likely anywhere; each brings about a quarter of what the last did. | exact | `runs/halvings/check.py`; the product Viète's (1593), its bits Kac's (1959) | thin | R1853, R1804, R1806, R1847 | §5 "The loss is the steps still to come" |
| C5.43 | A cycle whose next places are as wide as home's last step finds its K with nothing told of the thing. For a thing that holds still K doubles at each read and the quantization loss goes to 0. For one that moves, as likely anywhere in its place, the loss is on the mean between a twelfth and a ninth of the move's mean square, whatever the law of its moves; run for seven laws, 0.086 to 0.113. In standard words: an adaptive quantizer with a one-word memory, its multiplier the size of the last output. | exact | `runs/find-k/check.py`, `plans/find-k.md`; the kind of quantizer classical (Jayant 1973), the mean square the theory of dither (Gray and Neuhoff 1998) | thin | R1854, R1853, R1847, R1810 | §5 "K from home's last step" |

### §5a. A mechanism

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C5a.1 | Two streams of unknown size on a beam are level only where a = b, and which way they tip says which is greater. | classical | the lever | | R1753 | §5a "The nexus is a balance" |
| C5a.2 | A plank rolling on a round log rests at b/(a + b) from a's end, exactly and stably, at any size. | exact | `runs/read-alone/plank.py` | | R1755 | §5a "A plank on a log" |
| C5a.3 | Any two continuous things that something acts on alike, tied so that a + b = 1, drive the thumb to where they are level; a wall between two gases in a sealed tube is a second driver. | exact | `runs/read-alone/tube.py` | thin | R1756 | §5a "One mechanism" |
| C5a.4 | The thumb is the read's unit, not its centre: half the read lies on each side of its end at every share. | exact | `runs/read-alone/centre-unit.py` | | R1757 | §5a "The thumb is the unit" |
| C5a.5 | Only the ratio is carried across: two pairs can be read against each other with no size, unit or driver in common. | reading | `plank.html` | | R1758, R1759 | §5a "What it is for" |
| C5a.6 | The nearest prior is the tracking resolver converter, the same balance put to the other use; the assembly was not found. | reading | `runs/read-alone/resolver.py`; `plans/mechanism-literature.md` | thin | R1756, R1758 | §5a "What was found of it" |
| C5a.7 | The nexus is where relation space and the world meet: the exchange leaves it in place and a balance finds it, with no size known. | reading | | | R1765 | §5a "Where relation space and the world meet" |
| C5a.8 | Given streams of unknown size, the thumb at level, a read of K slots and a K found by reading writes again calibrate themselves: sizes drop out, K rests at about 1.08 over the streams' jitter near the nexus, and the quantization loss comes with K; the tools must be kept apart. | exact | `runs/scm/scm.py`; `plans/scm-plan.md` | none | R1755, R1759, R1804, R1809 | §5a "It calibrates itself" |
| C5a.9 | Relation space makes no test, so whether a write holds, and how a miss is weighed, is physics'; counted the same no number is put in, which is the run's choice and not relation space's, and K so found is not the K that keeps the most bits. | open | `runs/scm/scm.py` | none | R1810, R1804, R1809 | §5a "What is left to choose" |

### §6. The two vantages

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C6.1 | The single vantage gives a and b no size; the dual vantage declares the 1 a length (B = A) and so has amounts, a total, a mean, the circle and π. | def | | | R1694, R1766 | §6 "Sizes or none" |
| C6.2 | K and N are two relation spaces, the read's and the whole's. New as an assembly and a framing, on a thin search of its own; its nearest neighbours each have one side of it (Cayley–Klein's declared absolute, Stevens's permitted statistics, Barbour's ratios). | reading | `plans/kn-search.md` | thin | R1666, R1806 | §6 "K and N relation spaces" |
| C6.3 | No record tells the whole's place, turn, size or handedness, seven numbers and a bit in space; the dual vantage declares only the length and names the rest. | limit | `runs/eight/check.py` | none | R1784, R1786 | §6 "Declared and named" |
| C6.4 | The median is the read's, the mean the dual vantage's. | reading | | | R1580, R1605 | §6 "The median is the read's, the mean the dual vantage's" |
| C6.5 | The two vantages are different and need not agree. | reading | | | R1615, R1710 | §6 "The two are different, and need not agree" |
| C6.6 | The dual vantage holds the whole as the declared circle; the full turn and its record are a separate way to the whole, counted, with nothing declared. | reading | | | R1607, R1667, R1711, R1766, R1814 | §6 "One look, and once round" |

### §6a. Whole numbers in the same terms

C6a.17 to C6a.22 were C5.13 to C5.18 until 24 December 2026, when their passages moved from §5; the old numbers are not
used again.

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C6a.1 | The composition forces K to be a whole number of 2 or more: a map of the relation space to itself that respects the composition is a K-fold, and the K-fold after the L-fold is the KL-fold. | classical | the circle's endomorphisms; exact in pairs on 33,744 cases | | R1796 | §6a "What the composition forces of K" |
| C6a.2 | Ten classical results restated in the read's terms (factoring under relating, Euler's φ, Fermat's little theorem, Archimedes' polygons, reciprocity, Farey neighbours and others). | classical | `plans/calibrated-capacity.md` | | | §6a "Five classical results in these terms" |
| C6a.3 | Packaging adds and the cycle multiplies: reads one inside another are a read of K₁K₂; in no order exactly when the parts share no factor. | exact | `runs/prime-share/packaging.py` | | R1795 | §6a "Packaging adds and the cycle multiplies" |
| C6a.4 | A prime ratio is one relation that is not two composed, and its prime is a² + b². | exact | `runs/prime-share/check.py` | thin | R1775 | §6a "A prime ratio is one relation" |
| C6a.5 | 3, 7, 11, … have no prime ratio because their ring of turnings holds no quarter turn. | exact | `runs/prime-share/no-share.py` | | R1776 | §6a "Why 3, 7, 11 have no prime ratio" |
| C6a.6 | The quarter turn at a prime is the horizon. | exact | `runs/prime-share/horizon.py` | | R1777 | §6a "Why the quarter turn is the horizon" |
| C6a.7 | The nexus is the eighth turn, and its norm is 2. | exact | `runs/prime-share/nexus.py` | | R1778 | §6a "Why the nexus is the eighth turn" |
| C6a.8 | 2 comes from the nexus: at 2, −1 = 1 and every relation is its own mirror. | exact | `runs/prime-share/two-nexus.py` | | R1781 | §6a "Why 2 comes from the nexus" |
| C6a.9 | At the prime 2 the orientation has nothing to hold (not at K = 2). | exact | `runs/prime-share/orientation-two.py` | | R1782 | §6a "Why the orientation has nothing to hold at 2" |
| C6a.10 | 2 is a square at p = 8k ± 1 because the root of the nexus's norm is the eighth turn and its inverse added. | exact | `runs/prime-share/two.py` | | R1779 | §6a "Why 2 is a square at 8k ± 1" |
| C6a.11 | 3 is not counted the way 2 is: it needs the sixth turn, which the line does not have. | limit | `runs/prime-share/three.py` | | R1789 | §6a "Why 3 is not counted the way 2 is" |
| C6a.12 | There are four exact points because only the nexus is its own mirror up to a turn. | exact | `runs/prime-share/exact-points.py` | | R1785 | §6a "Why there are four exact points" |
| C6a.13 | Which thumbs give exact points is set by the thumb's square class: four, six or two. | exact | `runs/prime-share/thumbs.py` | | R1787 | §6a "Which thumbs give exact points" |
| C6a.14 | What a relation space needs to count each prime is that prime's turns; the quadratic laws come from the turns. | exact | `runs/prime-share/turns.py` | | R1790 | §6a "What a relation space needs to count each prime" |
| C6a.15 | Past the quadratic the turns count every law that commutes; a law that does not commute is told by no ring. | limit | `runs/prime-share/beyond.py` | | R1799 | §6a "Past the quadratic" |
| C6a.16 | The primes changed no premise: what changed is what the premises were seen to hold; they give no number (R1698). | limit | `runs/prime-guidepost/reproduce.sh` | | R1800 | §6a "What the primes changed" |
| C6a.17 | At three members the renaming a → b → c is the turn (½; ½, ½, ½), a nexus at norm 1; with it division leaves a shorter remainder and turns factor one way. | exact | `runs/pair-three-parties/half-point.py` | | R1791 | §6a "Three members have a nexus of their own" |
| C6a.18 | Composition keeping the norm stops at 1, 2, 4, 8 parts. | exact | `runs/pair-three-parties/eight.py` | | R1792 | §6a "Composition stops at eight" |
| C6a.19 | At eight the half points cannot be had without preferring a member: seven ways, carried each to the next by the renaming. | limit | `runs/pair-three-parties/gap-eight.py` | | R1793 | §6a "At eight the half points prefer a member" |
| C6a.20 | Three is the one count of members at which the renaming is a turn and the turns are relations. Not why space has three dimensions. | exact | `runs/pair-three-parties/why-three.py` | | R1794 | §6a "Why three" |
| C6a.21 | At three members each odd prime p splits p + 1 ways, 2 one way. | exact | `runs/pair-three-parties/primes.py` | | R1797 | §6a "How a prime splits at three members" |
| C6a.22 | The sign is no read's; it is the record's, two crossings of the join. | exact | `runs/unseen-sign/check.py` | | R1798 | §6a "The sign no read sees" |

### §7. Two points

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C7.1 | "Take any point; from it pick another" describes the outcome, never an act. The pivot alone has every direction alike, and what is picked is the whole relation space, centred on the pick. | reading | | | R1156, R1590, R1701, R1703 | §7 "Take any point; from it pick another" |
| C7.2 | The thumb is the gap from the pivot to the pick, the one length given. As a ratio it is 1; as a length it is A, a writer's name. It is a reference, not a write. | def | | | R1154, R1633, R1761 | §7 "The thumb" |
| C7.3 | The orientation gives home. In the plane that settles the pair; in space a whole ring of directions lies across. | def | | | R1744, R1772 | §7 "The orientation gives home" |
| C7.4 | The arc's shares, a² + b² = 1, are the dual vantage's drawing of a direction (B = A); the read's frame is the chord. Scaling every length moves no reading. | def | GEN G1, G13 | | R1617, R1618, R1766 | §7 "a and b as directions" |
| C7.5 | The turn keeps the hypotenuse only under a premise, a rigid motion that returns; that is §2's linear rule drawn, moved and not removed. Only the round measure gives the Cauchy. | premise | OFS Proposition 3(g); FRM | | R263, R1686, R1741, R1766 | §7 "The turn, and the premise it carries" |
| C7.6 | The weight per unit of slope, ds/(1 + s²) = a²·ds, is the cost of laying readings on a line; on a screen of n readings it is a^(n+1). That the lighthouse, the flat screen's cos³ and central projection's Jacobian are one cost is a reading. | classical | G5; GEN run 3 | | R1163, R1170 | §7 "The weight per unit of slope" |
| C7.7 | The exchange halves the weight at s = 1 with no total; there is a median and no mean; the quartiles are √2 ∓ 1. | classical | G6, G7 | | | §7 "The exchange, the corner, the horizon" |
| C7.8 | Dividing by the total is the only place a constant enters. Of all rational half-slopes only 0 and 1 come back home. | classical | G8; Niven 1956 | | R1591, R1633, R1639 | §7 "The total and the one constant" |
| C7.9 | Turns compose by tangent addition, exactly in fractions, and w(s)·w(1/s) = −1 for every s, the read's form of Euler's identity. | exact | G4, G5, G12 | | | §7 "Turns compose" |
| C7.10 | Tangent addition leaves the centred map in place, the standpoint i fixed for every t: a turn moves the paint, not the stage. | exact | exact, and two million draws | | R243, R1595 | §7 "Two rotations" |
| C7.11 | The circle and the Cauchy are one equation in two denominators; trigonometry needs B = A and is the dual vantage's. | classical | | | R1577, R1579, R1614 | §7 "Trigonometry is the dual vantage's" |
| C7.12 | The Cauchy family sorted by what is held: the thumb (scale 1), two axes (B/A), a line in the world (d, m). The sorting is a reading. | reading | | | R1761 | §7 "The Cauchy family, by what is held" |
| C7.13 | Every Cauchy is the Poisson kernel of the half-plane seen from z = m + iγ; its routes agree on a flat boundary and part on a curved one; one sample never tells them apart. | classical | CRT; FRG | | | §7 "The routes to a Cauchy" |
| C7.14 | A read has rates exactly; per slope the gradient is steepest at s = 1/√3; a potential needs a total. | classical | | | R1597 | §7 "Gradients" |
| C7.15 | Euler's plane, ln(z/A): up is the read, across is distance; the thumb's lay of distance is Mercator's Gudermannian. Checked to thirty digits. | exact | `euler.html` | | R1421 | §7 "The plane" |
| C7.16 | π goes with direction and e with distance, both the dual vantage's. | reading | | | | §7 "π with direction, e with distance" |
| C7.17 | Read geometry has no length, and no neighbour (projective, Cayley–Klein, oriented projective) holds one hemisphere from one place with the Cauchy as its stage. On M87\* the standpoint's part came off exactly and was negligible. | reading | EHO | none | R1636 | §7 "Read geometry and write geometry" |

### §8. Near and far, and the paint

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C8.1 | Near and far split at one thumb, the density in distance (1/π)·sech(ln(d/A)); the split is an overlay the thumb lays, its law a chart chosen. | classical | | | R703, R1116, R1117 | §8 "Near and far" |
| C8.2 | In the 2D Cauchy the share within one thumb of the centre is 1 − 1/√2 = 0.293. | exact | `crosshairs.html`; THM | | | §8 "The crosshairs" |
| C8.3 | The cull's span is (2K/π)²; slots spent near the corner carry 1 + ½·log₂(K − 1) bits, and slots by the square root of the density place best. One prediction killed by 0.012 bits. | measured | KAL runs 1 and 2 | | R1628, R1661 | §8 "A is a zoom" |
| C8.4 | A read finds something at every doubling; the walk measured about 4.5 doublings a factor against π/ln 2 ≈ 4.53. | measured | TWK runs 4 and 5 | | R1289 | §8 "Something to read in every doubling" |
| C8.5 | The density is the read's and the paint what arrives; the payload is recoverable four ways. | classical | EPI | | R1560 | §8 "Density and paint" |
| C8.6 | Aberration is a Möbius map, the stage unmoved and the paint slid; the rapidity is no read. | classical | | | R827 | §8 "A moving sky" |

### §9. Extents and amounts

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C9.1 | Three grades: a read (directions), an extent (two reads held together, unitless), an amount (a unit carried in). | def | | | R896, R1038 | §9 "The room, without a ruler" |
| C9.2 | Parallax: d/ℓ = s₁s₂/(s₁ + s₂), least error at the link's corner, (k + 1/k)/2 off it; the depth has a 1/d³ tail. | exact | PXS; WLK | | R1426, R1595 | §9 "Parallax: the pivot moved" |
| C9.3 | An extent read a factor k off the corner carries the step's error times cosh(ln k). | exact | TXT; `slide-rule.html` | | | §9 "Extents by degrees" |
| C9.4 | A shape is a chain of pivots: n pivots are 2n − 4 fractions, unmoved by place, turn and size, and the outline is rebuilt exactly. Several checks are identities by construction. | exact | CHN | | R1387, R1390, R1703 | §9 "A chain of pivots" |
| C9.5 | The read gives the stage and the writes give the shape: two pivots place what one cannot. | exact | PTB | | R1431, R1520, R1610 | §9 "Irregular shapes are the split's worked example" |
| C9.6 | An amount needs a unit carried in, by one of physics' bridges; the dual vantage's amounts are off by B\*/A until a bridge corrects them. | classical | TWK runs 15 to 17 | | R230, R1613, R1768 | §9 "The zero: a unit carried in" |
| C9.7 | Read from a query, word similarity ranks as cosine does (0.265 and 0.503) and is unmoved by scaling each vector; the prediction that cosine beats Euclidean on both lists was killed. | measured | SHD | | | §9 "Similarity, from one standpoint and from none" |
| C9.8 | One thumb walked gives distance and extent exactly: the range 20 thumbs, the tower 12 thumbs off. | exact | `runs/two/two_thumbs.py`; `approach.html` | | R1592 | §9 "A worked example: the mountain and the thumb" |

### §10. In space

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C10.1 | The wedge's even measure is even in azimuth and height (the hat-box) and in slopes the 2D Cauchy; each pair keeps its corner; each order of the legs is a sixth. | classical | G9; THM | | R220, R221 | §10 "Three members" |
| C10.2 | The wedge is laid once over the sphere by turns in exactly three ways, each about one leg, the axis. | exact | over the cube's 24 turns (R1737) | | R1737, R1738, R1739 | §10 "The axis, and how three close" |
| C10.3 | Thumbs swept one after another by angle pile directions up (b < a for 0.343, not ½); swept together the fill is even. | exact | SWP | | R1633, R1766 | §10 "Two thumbs crossed" |
| C10.4 | The hemisphere's density is one vantage's reads taken together, not averaged: along any line across it is the Cauchy, and its middle is at √3. | exact | `runs/space-read/check.py`; Cramér and Wold 1936 | none | R1772 | §10 "How this stands to §2" |
| C10.5 | K is not divided among a vantage's reads: divided, it loses 0.0817 bits at 2 × 2, tending to 0.3234; taken in turn it loses nothing. | exact | `runs/sharing-k/check.py` | none | R1780 | §10 "One K, and a ring of reads" |
| C10.6 | Nothing in relation space sets the place across and no record tells what did; the quarter roll is the best of the fixed rolls tried (0.491). | limit | `runs/place-across/check.py` | none | R1783 | §10 "What sets the place across" |
| C10.7 | With B unknown one vantage's shape is the cone: the sign and the closing go. | reading | | | | §10 "The sphere without B, and the cone of one vantage" |
| C10.8 | Projection from the pivot carries measure to the 2D Cauchy with no π; every total takes π. | classical | SCI; `thumb-sphere.html` | | | §10 "One pick, three surfaces, and where π enters" |
| C10.9 | A sphere held whole needs a mechanism, and a regular sphere is the record of one mechanism repeated. | reading | BRL; CLK | | R1516, R1521, R1522 | §10 "A sphere needs a mechanism; the Cauchy does not" |
| C10.10 | Turns of space compose by their half-slopes, exactly in fractions; the two orders differ by 2(g₂ × g₁)/(1 − g₁·g₂). | classical | RGC; EUL | | R1486 | §10 "Turns of space by their half-slopes" |
| C10.11 | Two turns close, bounded; a turn and an unequal stretch close only at c = 1; Thomas's step is exact in slopes. | exact | BRL; TWG; THP | | | §10 "Three loops" |
| C10.12 | In the plane three standpoints' turns multiply to exactly 1; on the sphere they split into own turns and loop leftovers. | exact | TLP; MNY | | | §10 "Gauss–Bonnet, from no standpoint and from one" |
| C10.13 | The turn's compositions keep curvature +1, the boost's −1, adding and scaling none; a small triangle's excess equals its weighted area. That the curve is the relation's is a reading. | exact | CRV runs 1 to 4 | | R1690, R1692 | §10 "The relation creates the curve" |

### §11. Which numbers belong to whom

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C11.1 | Rates, not angles: tangent addition is the read's; tan and arctan are the dual vantage's. | reading | | | R1043, R1584 | §11 "Rates, not angles" |
| C11.2 | Run with rational turns: 0 trig calls in 300 steps, 100 of 100 walks retraced exactly. | exact | TWK; PWL; ALG; `thumbs-walk.html`; `sky-city.html` | | | §11 "Run as code" |
| C11.3 | No record tells the whole's place, turn, size or handedness: seven numbers and a bit in space, and no more of that kind. That the key is complete is not shown. | limit | `runs/untold/check.py` | none | R1784 | §11 "What no record tells" |
| C11.4 | A record tells time's order and nothing of its spacing; a tick is two declarations. | limit | `runs/untold-time/check.py` | none | R1788 | §11 "What no record tells about time" |
| C11.5 | Nothing in a cycle makes acts even: in the world a part that comes back does, or many meetings counted, nearly; order alone tells which. | exact | `runs/even-acts/check.py`; `plans/even-acts.md` | none | R1746, R1788 | §11 "What makes acts even" |
| C11.6 | In the slope chart the Tangent Bridge's places are N evenly spaced Cauchy quantiles; with no trig the round trip held to 10⁻¹⁶ at N up to 64. | exact | TBH; FAB; DBR; `dial-bridge.html` | | | §11 "The Tangent Bridge: proved from no standpoint, run from one" |
| C11.7 | Of the 84 monomials to degree 6, the 50 of even degree are rational in the slopes and held by the read alone; the odd ones need both hemispheres. | exact | RAH; MSR | | R1772 | §11 "What the read alone holds: what is rational in its slopes" |
| C11.8 | One length counted makes the rationals, two make square roots, a limit the transcendentals. | classical | Wantzel 1837; Niven 1956 | | | §11 "One length counted makes the rationals; two lengths make square roots; a limit makes the transcendentals" |
| C11.9 | n reads composed by ⊕ give (1 + iθ/n)ⁿ, exact at every n; e^(iπ) = −1 is the limit, the dual vantage's. | exact | ELM | | | §11 "Euler's formula as a count of reads" |
| C11.10 | The kernel is the turning rate per unit of reading; its pole's Fourier transform is 1 at t = 0, unique among familiar kernels. That the pole is the standpoint is a reading. | exact | OPL | | | §11 "The Cauchy's constant, from the same turn" |
| C11.11 | 1 + (s ⊕ t)² = (1 + s²)(1 + t²)/(1 − st)², and with κ the same for boosts and Galilean motion; only the turn has a total. | classical | PYT; PYK | | | §11 "Pythagoras, from no standpoint and from one" |
| C11.12 | Four identities are each the dual vantage's completion of a rational fact about s ↔ 1/s. | reading | | | R1633, R1639 | §11 "Four identities, one exchange" |
| C11.13 | Completions sort by the degree under the root; eleven runs found no closed form past degree two. | exact | RLY; WOS; STT; CHS | | R1105, R1114 | §11 "What the one pole carried, and the rest of the count" |
| C11.14 | On a synthetic stream the record alone gives none of the acts' spacing; a second steady thing in K slots, its rounds counted, gives each act's time to 1/(K√12) of its round; a clock is a second thing declared even, no finer for it, with a pace that can be wrong. | exact | `runs/uts/uts.py`; `plans/uts-plan.md` | none | R1788 | §11 "The spacing given back, on a synthetic stream" |

### §12. Directions in data

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C12.1 | No measured stream can confirm the stage; the runs of Part III are reproductions about their plays. | limit | `plans/stage-audit.md` | | R1695 | §12 "What these runs test" |
| C12.2 | LIGO's \|L1/H1\| has the turn's quartiles, tan(π/8) and tan(3π/8), within 0.6%, predicted first; a split of totals carries the sum share's. The two detectors are buckets. | measured | FWD | | R1692, R1695 | §12 "A direction from two parts carries the turn's weight" |
| C12.3 | On KiDS shapes the doubled angle is uniform to 0.0031 and the direction carries the turn; on SDSS the premise failed and nothing was counted. | measured | ISO | | | §12 "The turn goes with isotropy, not normality" |
| C12.4 | A tide's height and rate, and the pole's x and y, fill the stage's slots evenly: quartiles within 0.003 of the edges on six coasts. | measured | KDT | | R1687, R1693 | §12 "a and b in an oscillation and in the pole" |
| C12.5 | Two constituents at one station are buckets and show the paint's law, not the map; one constituent at two stations sits in the map through z. | measured | BKT | | R1692, R1693 | §12 "Buckets, and one turn seen twice" |
| C12.6 | One law in three roles (directions, line widths, gravity's upward continuation); several agree by construction, so they show consistency only. | measured | GSC; VGT; GRH | | | §12 "The same law in other roles" |
| C12.7 | The Cauchy is repeatedly misread as a law of amounts; of 30 cases classed blind, 17 were a turn or a pole off the line. | measured | CCA; FLR; ORB; CMU | | | §12 "The Cauchy is repeatedly misread as a law of amounts" |
| C12.8 | "Find the z" sorted plays where it was tried, with the turn named first; a fat tail alone is no evidence of a turn. | measured | SMN; KDT; BKT; WND; GMF | | R719, R1695 | §12 "Find the z: a sort of plays" |

### §13. Spin, light and a pull

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C13.1 | An even emitter on a flat receiver is the (D − 1)-dimensional Cauchy, the inverse square only at D = 3; a Lambertian disc on its axis gives 1/(1 + s²). | exact | ISX; ISD; PRX; BLS | | R1343, R1344, R1345 | §13 "Light: the inverse square as density and paint" |
| C13.2 | A spin's two amplitudes with the phase between them held are a and b, and Born's weight is the stage's density at one slope; CHSH is exactly 2√2 at √2 − 1 with no trig. The reading as pivot, corner and horizon is the series'. | exact | SML; QRC; PFL; QSL | | R1557, R1558, R1626, R1839 | §13 "Spin: the stage and the play" |
| C13.3 | On data: the duality relation as 2ab and \|a² − b²\|; in a Bell test the linear share a total would give is killed at 30σ; Berry's phase held on one set, killed on another. | measured | WVP; DUO; BNT; ENH; BWL; FRD | | | §13 "Spin in data" |
| C13.4 | A pull at a place is two vantages' reads back to back, with a payload whose orientations cancel: a way to think about gravity, not new physics. | reading | | | R1173, R1184, R1632, R1774 | §13 "A pull" |
| C13.5 | By the read's route: γ = 1 (0.9σ from Cassini), β = 1 and Mercury's 42.98″, the double pulsar's advance 0.49σ off, Peters and Mathews' f(e) exactly; it stops short of strong fields. | measured | GEQ; PRH; TWB; PSL; TWP; GWR | | R1651 | §13 "A pull" |
| C13.6 | A smear and a row of N masses part at K ≈ 4.807·N, worked out ahead from the classical pull. | exact | ACT | one search | | §13 "A pull" |
| C13.7 | Two opposite vantages each get half a ball's pull, adding to M/D²; that is not yet the dual vantage. | exact | SHF | | R1766 | §13 "Two vantages, checked" |
| C13.8 | Faces cancel exactly on a spherical design; a spin face carrying the pull is excluded by 19 to 21 orders. The face-sum is consistent with gravity and not shown to be its make-up. | classical | QFC; RAD; FRS | thin | R1624, R1671 | §13 "When faces cancel" |
| C13.9 | A pull puts nothing in: bends add by tangent addition, the half-bend's slope GM/(bv²), and an orbit changes only the times round. No new number. | classical | `runs/pull/check.py`; `plans/pull.md` | | R1698, R1749 | §13 "What a pull does" |
| C13.10 | Rutherford by the half-slope, flybys within 0.13%, a drone's attitude with no trig, the rapidity plateau on the boost's law. | measured | RUT; DRN; RAP | | | §13 "Neighbouring cases" |
| C13.11 | How one pure state of a spin stands to one other is one number at any phases; all its states together take two. From a home, a and b stand on many rings, one for each phase, sharing the home and the one place across. The sizes do not say which ring, so a turn cannot compose them: two ratios s and t give a third of size from \|s ⊖ t\| to \|s ⊕ t\|. Every superposition is all the rings together. In standard words: a great circle of the Bloch sphere against the whole of it. | exact | `runs/spin-one-number/check.py`, `plans/spin-one-number.md` | none | R1839, R1626, R1837 | §13 "Many rings" |

### §14. The engines

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C14.1 | The pool engine's contact, push direction and mass ratio are reads, unmoved by scaling; every contact sits on a + b = 1 to 2·10⁻¹⁶; when is the dual vantage's. | exact | POL runs 1 and 9 | | R1325, R1326, R1604 | §14 "The pool engine is the single vantage in code" |
| C14.2 | In a contact the ratio goes once round, and the kick changes only the closing rate's sign. | exact | `runs/kick/check.py` | thin | R1715, R1748 | §14 "Inside the contact" |
| C14.3 | In the pair's own frame each ball leaves on m ⊕ m, the handover; the other ball's gain holds the side. | exact | `plans/kick-keeper.md` | | R1698 | §14 "What the other ball holds" |
| C14.4 | A cut shot shares the energy as a and b on the chord, equally at a 45° cut. | classical | | | R1604, R1689 | §14 "The cut shot on the chord" |
| C14.5 | The engine's contact, push and mass ratio use no trig, and since PSV no trig at all; the dual vantage sat in the integrator, the stop and the order of pairs. | exact | ENG; PSV | | | §14 "Audited" |
| C14.6 | On half-slopes every shot plays as on angles to 10⁻¹²; a fixed tick was the dual vantage's clock. | exact | PEB runs 1 to 5 | | | §14 "On slopes, and the bridge across its aims" |
| C14.7 | Every constant is a ratio to one top; scaled by 4 the game plays the same bit for bit (35 of 35), and with the tick in seconds none. | exact | PEX; PTA; MJA | | R1449 | §14 "One top" |
| C14.8 | Against a dual-vantage referee the bound held on 2.04 million collisions; it does not show the single vantage the better engine. | measured | TTC; `ttc.html` | | | §14 "Two engines, one push" |
| C14.9 | In a vacuum every shape number is a fraction of the launch slope; with air one β flies one shape. | exact | CNB runs 1 and 2 | | | §14 "A flight, many writes" |
| C14.10 | Vicsek's flock in pairs and tangent addition: one step to 3.3·10⁻¹⁶ and no trig; the critical exponents were reproduced on neither route. | exact | `runs/vsk/engine-check.mjs`; VSK | | | §14 "The swarm engine" |
| C14.11 | Of 125 laws the series states, 23 are chains and 10 shared sums (three quarters predicted, killed); π or e is content only at a limit, a chart or total stated, or a period. | measured | LWS; PIE; NTN; DVB to DVJ | | R1332 | §14 "Laws and memory" |

### §15. The cycle, measured

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C15.1 | That the world is made of read–write cycles is a separate hypothesis, not a result; it fails where a write has no read behind it. | open | | | R1319, R1320, R1435, R1745 | §15 "The world-of-cycles hypothesis" |
| C15.2 | A finite tick turns the periapsis back: Mercury puts any tick under 2.4 s, the double pulsar under 0.05 s; only the present read passes. | measured | TCK; RWC runs 3 and 4 | | R1503, R1506 | §15 "The tick's bound" |
| C15.3 | The hypothesis's neighbours, the nearest Whitehead; Fredkin and Zuse not opened. | reading | `plans/references-check.md` | none | R1229 | §15 "The hypothesis's neighbours" |
| C15.4 | A write that adds goes to a continuous law as the tick shrinks; a write that keeps goes to nothing happening (Zeno), and its rate is set by the tick except for an exponential. Two predictions killed. | exact | ZNO | none | R1664, R1695 | §15 "The tick on a write that keeps" |
| C15.5 | An ion that kept its contrast excludes one tick for both kinds of write; on the tick turned by hand the 5 μs series was killed. | measured | ZNO | | | §15 "An ion that kept its contrast" |
| C15.6 | A write lands at a meeting, on no tick, its size 1 − a; contrast is lost by the count of meetings and starts level. Three predictions were killed, on the apparatus. | measured | DCH | none | R1319, R1558, R1693 | §15 "When a write lands, and how much of one" |
| C15.7 | A write in part (a² + b² = 1) and whole writes by chance (a + b ≤ 1) are told apart on the pair and the third party: measured points pass 1 at six settings of seven. | measured | `runs/record-in-part/check.py`; ERA | thin | R1618, R1750 | §15 "In part, or now and then" |
| C15.8 | A write of one slot in eight synthesized from 110 reads of 0.176 bits each, as the arithmetic says with nothing fitted. Nothing killed. | measured | QND | none | R1665 | §15 "One write by many reads" |
| C15.9 | A later read sorts the pair into halves on the arc and moves nothing. At the pivots on the ring through the third party's two states, telling and giving back are both full only at the ends. Two predictions killed. | measured | ERA | none | R1839 | §15 "What a later read sorts" |
| C15.10 | On the handover's route the chance of a slot is the product of the densities along its orbit; one read a digit has the limit's median and not its mean. Nothing killed. | measured | HND | none | R1668, R1697 | §15 "The handover's route, measured" |
| C15.11 | With the paint a third of a slot off an edge the four outputs measured are within 0.011 of the product's shares. Nothing killed. | measured | SFT | | R1668 | §15 "The kept slot off an edge, measured" |
| C15.12 | Under the Cauchy the handover's mean stretch is ln 2 exactly, one bit a pass; any other law leans by its relative entropy, which never rises. This moves the premise, not removes it. | exact | OBP; CNS | | | §15 "One bit a pass" |
| C15.13 | Only dropping the record is two to one, and under the Cauchy n passes hold exactly n bits. | reading | | | R1607, R1620, R1713 | §15 "Where letting go costs" |
| C15.14 | No kept law yields more than ln 2 a pass, and a whole bit a pass needs the Cauchy alone. | classical | Parry 1964; Zdunik 1990 | | | §15 "The most a pass can yield" |
| C15.15 | Kept through the cycle in K slots, a turn is held to log₂ K digits; a thumb geared by the one-bit read stops the drift; the slots need no call to K = 2²⁰. | exact | KSC runs 1 to 9 | | R1449, R1697 | §15 "A turn kept through the cycle" |
| C15.16 | On the solar wind the one-bit write keeps the thumb at the median, where a mean carried has 43% above it. | measured | SWN | | R1605 | §15 "The same write, against a mean carried" |
| C15.17 | The lean read from how a reading is taken: on LIGO one segment held and the other missed by 7% to 10%; on burst directions every prediction held. | measured | FDD; FDC; GRC | | | §15 "The lean read from how a reading is taken" |
| C15.18 | A shift and a stretch are one write; every address is exact, and 67 million LIGO slopes fill 65,536 slots as evenly as chance. | measured | PBY; PIW; ENS | | R1665, R1670 | §15 "A shift and a stretch, one write" |
| C15.19 | A catalogue cross-match as a k-d tree; a word carries log₂ K less the paint's contrast with the stage. | measured | XMT; WRI; DGT | | | §15 "A catalogue matched, and a word weighed" |
| C15.20 | Clusters read as pairs: members reproduced on 28 of 31 blind clusters, their edges not; the Hyades' convergent point from bearings alone. | measured | PLM; BLC; HYC; CPV | | | §15 "Clusters, read as pairs" |
| C15.21 | Correlation from comparison bits and the Z's peak by votes, one bit an event. | measured | OBC; ZBW | | | §15 "One bit an event" |
| C15.22 | Cosmic rays read by votes: the dipole, the spectral index and Λ reproduced. | measured | AUG; CRS; XTL | | | §15 "Air showers" |
| C15.23 | The beam with a chosen step rule locks but follows no jump; a hold band and a gear follow; six running sums give the tail index. | measured | RTD; TOB; BGR; TIX; HLR; BTL | | R1654, R1755 | §15 "The beam, measured" |
| C15.24 | The Cauchy is the circle's Haar measure through the Cayley map and dx/x the ray's; every byte of 664,360 Gaussian primes equals the 50-digit angle. | exact | GPD; EIS; CLS; RQF; CUB; TRC | | | §15 "The two laws as Haar measures" |
| C15.25 | Counted up to four sizes, fractions fall as four paints on one map, while the cull at K = 2 is exact under all four. The four read as one fact was not found. | exact | HTS; HTT | thin | R1618, R1687 | §15 "The cutoff paints, the Cauchy culls" |
| C15.26 | Euclid's fold ends on every fraction but keeps ds/s, with no total; only the doubling has a density, a total and a whole bit a pass together. | exact | EUC | | R1607, R1630, R1686 | §15 "The fold that ends on a fraction" |
| C15.27 | A pure third party can be read off the ring of its two states with nothing lost: E² + I² = 1 at every read whose answers come evenly, and square to the ring nothing is told and all the contrast given back. After a fourth party at overlap G that read still gives back √(a² + G²D²), where no pivot on the ring gives more than a once G ≤ a. | exact | `runs/spin-one-number/check.py` | none | R1839 | §15 "Off that ring" |
| C15.28 | For a mixed third party the later read that gives the pair's whole contrast back depends on how the two were met: with a half-wave plate in one way it is the midline, and the read square to the ring gives back p; with each way turning it, one on and one back, it is the read square to the ring, and the midline gives back the greater of a and p. For a pure one both do, by either meeting. | exact | `runs/spin-one-number/mixed.py` | none | R1839 | §15 "What a later read sorts" |

### §16. The ground checked

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| C16.1 | The ground is checked by reproduction; the two vantages need not agree, and their agreement is about the mathematics, not the universe. | reading | MEM | | R1598, R1599, R1652, R1710, R1816 | §16 "What counts" |
| C16.2 | Tangent addition leaves C/(1 + s²) with C free, and only the total fixes C; the equal-weight cuts come from Re(1 + it)^q with no π. | exact | RCP; SHX; SHR; SHS | thin | | §16 "The π-free core, exact" |
| C16.3 | Of 49 passages classed blind, 39 are the textbook's formula by construction and 1 a different number, killed: the framing is a reformulation. | measured | PIT; DRV; DIF | | | §16 "The π-free core, exact" |
| C16.4 | Where the vantages part is mapped by what each needs; "a different number for the same question" is empty. | limit | | | R1606, R1612 | §16 "The seams, by kind" |
| C16.5 | No number the dual vantage gives for a question the read also answers has come out wrong; its flaws cost steps and declarations. | reading | | | R1625, R1766 | §16 "The dual vantage's flaws" |
| C16.6 | The read wins only where the carried route declares what it cannot check, the sample is contaminated, or the arithmetic is the question; elsewhere the carried route matched or won. | measured | SPX; GCP; HMD; KNV; CCV; DSV; EXM; OCB | | | §16 "Where the read wins, measured, and only there" |
| C16.7 | What sets K for a thing stays a reading (shot noise and a cavity's finesse reproduced; the routes parted on the measured cavity); where two routes agree they check consistency and give no number. | reading | KMS; FPK | | R1659, R1695, R1802 | §16 "What stays a reading" |
| C16.8 | The reproductions show consistency with known physics, not work the dual vantage does not do; what would persuade has not been found. | limit | | | R918 | §16 "How much the reproductions persuade" |
| C16.9 | Every claim of the cycle tested is an identity, a reproduction or a simple model bettered; the cycle predicts nothing of its own, and ACT's K ≈ 4.807·N, named ahead, is the classical account's too, so naming a K ahead is not enough. | limit | `plans/stock-take-3-dec-2026.md` | | R1698, R1788, R1805 | §16 "The cycle's own claims" |

### Closing

| ID | Claim | Kind | Check or source | Searched | Rulings | Where |
| --- | --- | --- | --- | --- | --- | --- |
| CL.1 | What is the series' own is the framing and the assembly; the chain and the mechanism were not found, each on a thin search, and are new as assemblies on it; neither gives a new number. | reading | `plans/assembly-claims.md` | thin | R1698, R1716, R1756, R1806 | Closing "What is ours" |
| CL.2 | One physical prediction is registered, Ω_m = 1/π, its derivation not accepted: 0.4σ from Planck, 2.4σ below DESI DR2, to be killed if more than 3σ off on DESI's five-year data. | open | physics §12.2 | | | Closing "One prediction, and small results" |
| CL.3 | Small results not found in print: ACT, PRX, GRS, ORB, each from one snippet-depth search, and the Cauchy as the only law unchanged by tangent addition of one fixed rational slope other than 0 and ±1 (four searches). | exact | ACT; PRX; GRS; ORB | one search | | Closing "One prediction, and small results" |
| CL.4 | The assembly was not found stated for the π-free path, the thumb as a synthesis bridge, and K against the Cauchy. | reading | physics §13.4 | thin | | Closing "Searched for" |
| CL.5 | The open questions, of relation space, the read and the write first, then those the runs left. | open | | | R1659, R1698, R1713, R1783, R1805 | Closing "Open questions" |
