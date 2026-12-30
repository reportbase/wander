# Reads and Writes

**Relation space, read and written: geometry its completion, physical space a and b in other stuff**

*Tom Brinkman. Written with AI assistance (Claude). How the paper is kept, and the pages that show it, are at its end.*

## For the reader

This paper is written for an AI model asked to evaluate it or to iterate on it (Tom: "ai is the audience so they can
evaluate and iterate on it."; 23 December 2026).

- **What it is.** An assembly of classical pieces, read in the paper's own terms. It claims no number of its own
  (R1698). It repackages the continuous and the discrete: "read" and "write" name where they meet, and what it adds is
  how they meet, worked out as a geometry (the Cauchy as the density the write's K places are laid on, log₂ K bits a
  write, the loss of K places, home's step, the handover, the nexus), from classical pieces (quantization noise,
  Shannon's bits, bisection, adaptive quantization), the assembly its own. It explains how the two meet, not what either
  is (R1973). They interlock, imperfectly: neither can be said in the other's terms, and the imperfection is the
  quantization loss, never zero at any K (R1974). So it is evaluated by four questions: do its checks reproduce; is each
  classical claim the classical result; is each claim of the kind it says; and was what it calls "not found" said
  before.
- **What it is for.** Groundwork for a new theory (Tom: "we could find new numbers, no problem, but we are laying the
  ground work for a new theory"; 24 December 2026, R1816). It sets out the terms, what is put in, what follows from each
  and where it stops. The theory itself is not claimed: as stated the paper predicts nothing of its own (Opening, "Where
  it stands"). What helps most is work on that ground: a premise shown to be unneeded, or not to give what is said of
  it; a step that does not follow; a term used two ways; a limit closed, or shown to be one.
- **To evaluate it**, begin with `papers/reads-and-writes-claims.md`. It lists every claim of weight with its kind
  (definition, premise, exact, argued, classical, measured, reading, limit, open), its check or source, and how hard it
  was searched, and gives the paper's terms in standard words. `bash runs/rw-map/checks.sh` reruns the checks, all of
  them or a claim's.
- **To iterate on it**, begin with `papers/reads-and-writes-state.md`, then `papers/reads-and-writes-map.md`, and read
  the paper by section, never whole. Tom rules on wording. A change is proposed with its check and recorded once Tom
  approves it.
- **To push it**, take each claim called new (the claims page gives its kind and its search): search deeper for a prior
  statement, which is a finding if found; ask what follows from it; and ask where it could give a number of the series'
  own (R1806).
- **Its words.** Its terms are its own, said on the first page and argued in §1 to §5. "Classical" marks what is not the
  series'. "The reading is the series'" marks what is. "Not found" always says how hard it was looked for, and "new"
  says what kind of new and on what search (R1806).

---

## The model on one page

Part I rests on four things put in: two for the read, one for the write and one for size. Some are said in several
clauses, and the table under this page drops some of the clauses one at a time. What each is, and where it is argued,
is in the sections named.

Five words are used in two senses each. A *read* is a line of places, and it is also the act that lays K slots along
such a line, from a *home*, the place it is taken from. A *place* is one point of the line, and of the K it is also
the slot that starts there. What is said of weight, of the bit and of the write is said of slots and acts, and the
rest of lines and points. A *thing* stands at a place on the read, holds still or moves, and a write is kept of where
it is. And a thing with a size is itself a write, since its size is what no read holds. Where nothing is said, the
first is meant (R1884; §4). The *relation space* of a pair is one read, and of three members it is all the reads
together. A *step* is one of the K, or it is home's, and then it is called so.

**Put in for the read.** Two things (R1819, R1826 to R1830, R1850).

1. *A third is possible.* There is relation a and relation b, the two parts of one relation, and every way they stand,
   without a gap (§2, "Why there should be no gap"; R1921), told by one number (§2, "One number"; R1837). With a
   third, a place is one way a, b and c stand, and a read is a line of such places, along which one relation runs
   through every value. All the ways together are the *relation space*. Any two places have one read between them (§2,
   "One read between any two"; R1840), and reads join and cross without a jump: where two cross, any two near them
   cross near by (R1844). No read holds a third; one only has to be possible (§2; R1739, R1742, R1817, R1826).
2. *K places.* Each read has a finite number K of places of its own, 2 or more, that hold it whole (§2, "Why a read
   has a finite number of places"; R1926). One move of the whole relation space, which takes reads to reads and makes
   no jump, takes every place of the read to the next one along. From any home, K steps come to another place, the one
   that lies *across*, and K more come home. So right round there are 2K, the K and the one across from each. K counts
   each such two as one. The steps take what lies across on one read to what lies across on the read it goes to. The
   weight of a stretch of a read is a count: the share of the read's places that lie in it, as K grows. So places
   alike weigh alike (§2, "The K places in place of the clause", "What carrying the places along is for", "The weight
   is a count"; §3; R1702, R1826, R1829, R1830, R1850, R1924).

And one naming: a, b and c name three places too, all a, all b and all c, each across from the others. Three such
always exist, and any three such are alike (R1830).

**Said of a pair alone,** the second is *a change of names*: for every K, K steps change nothing but which of the two
is called a. With that, a possible third comes to the same as *mixture*, that a read is every mixture of a and b: with
a third mixture follows (below), and a pair that has both leaves room for one (§2, "Which pairs a third could join").

**What follows for the read.** The step from the two things to the ordinary relation space, where any place can be
carried to any other and the moves are turns, rests on theorems of Salzmann's (1962, 1969) and an argument between
them that no mathematician has read (§2, "The K places in place of the clause", "Crossing names the ratios"). The
first four below are that step, and are argued. The rest is exact or classical once that step is granted.

- *A surface.* Two numbers tell the places near any one, so the places of a, b and c are a surface, in one piece and
  with no edge (§2, "One number"; R1844).
- *What lies across* is one place on each read, where the K steps end. Everything across from a home is itself a
  relation space. Any two reads, each carried on until it comes home, cross in one place (§2, "One number", "The K
  places in place of the clause"; R1828, R1830).
- *No place is preferred.* Any place can be home and any place across, and every read is like every other (§2, the
  same passages and "Crossing names the ratios"; R1819, R1824, R1829, R1830).
- *No member is preferred.* The steps carry a, b and c to one another in any order. So neither a nor b has a size,
  since a size of a's would have to stay with a, and the steps take a to b. And naming a as b changes nothing (§2;
  R1739, R1761, R1830).
- *Nearness.* The steps keep how near two places are (§2, "What a move has to keep"; R1826).
- *The sides.* With a third, a place also says which side of home each member stands on (§2, "Which side each stands
  on"; R1827, R1838).
- *The ratio.* Reads crossing make the one number a ratio, how b stands to a, s = b/a (§2, "Crossing names the
  ratios"; R1829). Swapping the names, with nothing turned, turns s into 1/s and leaves one ratio above 0 where it
  was, a = b, the **nexus**. (On the ring, below, it leaves the join as well.) One of a counts as one of b (§2).
- *Mixture.* A read is every mixture of its home and what lies across, all a to all b (§2, "One premise in place of
  two").
- *The turn.* K steps take (a, b) to (−b, a). That changes only the names and which way round, and so no ratio stays
  where it was. A ratio under 0 is a place on the other side of home. The steps are turns, each a K-th of a quarter
  turn. With all a and all b taken as one place, the join, the K places are a ring. Told apart, they are the 2K right
  round. So a read has places at every K, and not only at the one put in, and K can change from one read to the next
  (§2, §3, §5; R1704, R1736).
- *The density.* Since places alike weigh alike, there is one density and no other, whichever K is used: 1/(1 + s²),
  the Cauchy. It gives every K its equal places. Half of it lies each side of the nexus, and it has no mean (§2).
- *The bit.* One read leaves which of its K places was kept, log₂ K bits. At K = 2 that is one bit, and the one edge
  beside the join is the nexus (§3; R1821). Which of two places, each across from the other, is one bit more. This
  page leaves that bit out of every count, and §5 says "right round" where it is in.
- *The quantization loss.* Let what arrives fall as the density does, with its middle a little off the nexus. A read
  of K places misses a share of what the whole tells of how far off it is, 1 − sinc²(π/2K): 0.189 at K = 2 and falling
  as 1/K² (§3, "What K slots hold of the whole"; §4; R1804). Another paint misses another share. The π in it is the
  total's, a place being the total over K, and no read has it (§2, "The total is a completion").
- *The rest is paint.* Whatever shows up in the K places, the *paint*, says nothing of any line above (§2; R1695,
  R1705).

**Put in for the write.** One thing, in three clauses, and it stands beside the read and does not follow from it
(R1847; §4, §5, "K from home's last step"; R1746, R1831, R1836, R1854, R1857, R1862, R1863). Which of its parts have a
reason, and which two have none, is in §5, "Why the parts of the write" (R1929).

1. *A thing.* Something in the world stands at a place on the read, and at each read one place of the K is kept, the one
   it is in, for certain or only more often than any other.
2. *A next read.* For the next read home goes to the middle of that place, the one point in it that stands to its two
   ends alike (§5, "What the next read is"). So there is a cycle. Each of the K is two places, one across from the
   other, and home goes to the one of the two the thing is in. So the write keeps the bit that tells them apart, which
   the page's counts leave out. The first read's home and K are any (R1903). The step home takes is its own, and not
   one of the K. Home stays there until the next read. That is put in too, and it favours a thing that holds still.
   Nothing in relation space sets which line the next read is taken along (R1783), and the write holds on any (§10;
   R1910). The numbers here are for the same line. With a third possible, the line has to turn for home to come near a
   thing that is off it.
3. *Its places.* The next read's places are no wider than the step home has just taken. So K may change from one read
   to the next. It is a whole number, 2 at least and large enough for that, and all its places are there to be kept.

Say first that the place it is in is kept for certain, a *sharp answer*, and that K is the first count that keeps the
third clause, as it is where home's last step sets the threshold (below, "Left to physical space"; R1898). Its places
are as wide as the step, or narrower, by little when the step is small, K being whole. The clause leaves a larger K
open, which loses less and leaves more bits (§5, "Half the last step").

*A thing that holds still* is closed in on without end (exact). After the first read it is always in one of the two
places beside home. So each step is half a place, K doubles, and each read tells one bit more, but for a few near the
start. A read's quantization loss is what the reads after it bring, and it goes to 0 (§5, "As wide as the step", "The
loss is the steps still to come"; R1853).

*For a thing that moves*, the move sets the step, the step sets K, and K sets the loss. What the move takes is its
mean square, once right round being 2π. For a small move that is the share it takes from what a read holds of where
the thing is, so the loss can be set against it. By small moves not told by the ones before, the loss settles, on the
mean, at about a tenth of that (computed), and where their mean is zero it is never over a half (exact). By larger
moves it is a smaller part. After a jump home can be off by more than the loss (§5, "What is lost", "As wide as the
step", "Home can be farther off than the loss").

*Home cannot run away*, whatever the moves are, large or small. In the long run its steps are never more than six
times the moves, by the root of the mean of their squares (exact). Any limit on the places' width under twice the step
would serve, and at twice there is no bound (§5, "K from home's last step").

*What the third clause puts in* is a comparison. It has no size and no ratio to pick, and nothing of the thing's is in
it. Home and its last step are all that is kept. The limit stands at one step because a thing that holds still is within
that step of home, to either side, and the clause says just that the next read has at least two places there, the fewest
any read has (exact; R1900). So what is put in is that the next read is a read of what was kept. How much narrower the
places are is left open (R1862), and how small a loss is enough is physical space's to say (R1810).

*Where K is not free to grow* the clause cannot always be kept. If K has a most, a thing that holds still is told to
half a place and never closer, and the loss stops at the quantization loss of that most (exact; §5, "A most to K").
Home goes under that if it steps by shares, and not to the middle, once its step is down to the narrowest place and
the place kept is beside it. Two shares, one to grow the step by and one to shrink it (below), are then put in (§5,
"One write under a most"). If K has to stay as it is, at 2 say, the step is fitted instead, half way between the last
step and the most the thing can move between reads. That most is then put in, or two shares are that stand in for it
at some cost: the step grows by one when the thing is on the same side again, and shrinks by the other when it is not
(§5, "One rule for the step", "What could fit the step"; R1847, R1852).

*An answer may lean*, the place a thing is in being kept only more often than any other (§5, "An answer that leans"
and "A lean and the next places"; R1848, R1893). Nothing said of the read asks how sharply a place is kept, so long as
the lean is alike at every place. A read then misses the quantization loss and the lean's own part together (R1914).

For the write it matters which kind of lean it is. One with a width of its own only stops the places narrowing, and
home cannot run away. One that goes with the places keeps the place next door as often however narrow they are, and by
it home can run away. By places as wide as the step it cannot, on any line, by moves not told by the ones before and a
lean alike to either side, while the lean's part is smaller than the loss, which is next door in under one read of
twelve; on one line, or by quarter turns, there is more room. By places half as wide any chance of next door is
allowed (R1912). Some leans no narrowing mends.

Running away is said of the mean of the squares over many runs: just past the limit most runs still close in, and a
few go far. A sharp answer is wanted only where every read of a thing that holds still is to leave all its bits, and
by the stretch (the next paragraph). By an answer that leans such a thing is still told without end, more slowly,
where the lean goes with the places and is small enough, or where the step is made to shrink as one over the act.

*The stretch in place of the step.* The last kept place can be laid over the whole again, the *handover*, and each
read then leaves log₂ K bits. The places before it can be dropped. This needs a stretch, which no move is, and of a
thing that moves it soon runs out, since the thing's moves are stretched too. With K held at 2 it leaves the same
record of a thing that holds still as steps that halve. Unless it is stretched so, the kept place's own two ends are
never the next read, since they do not lie across from each other (§5, "What the next read is").

**Put in for size.** One thing: the 1 is a length (§6; R1766). The 1 is the read's unit, by which one of a counts as
one of b. Then there are amounts, a total of them, the circle and its π, which are geometry's (Part II).

**Left to physical space.** What a and b are, which K a thing has, in a cycle how much larger than the third clause
asks, where the thing stands and so which place is kept, what keeps it, and when the next read comes (§4; §5, "When the
thing has gone a place", "What a beat is for"; Part III). K is the first count at which the *fisheye* next to home is no
more than the *paint's threshold*, or a larger one that a thing keeps, unless it is a whole number already in the
thing's own law (§3, §4, "What K is"; R1876, R1883). The fisheye next to home is how much wider the outer half of the
place there is than its inner half, once places alike are laid on a straight line, and the threshold is what is too
small there to matter in the paint. In a cycle that threshold is the fisheye of home's last step, so the third clause of
the write and this are one rule (§5, "The two ways to K are one"; R1871).

**Used in saying the four, and not derived from them.** A step taken *again*, as often as you like. "A finite number
K" says it of places and "the next read" says it of acts. "Without a gap", said in full, speaks of every collection of
places. With *again* the whole numbers need nothing more put in (§5, "What a row takes"; R1834).

**In the paper's words.** These are the words the table uses, and the rest of the paper, beside those above. a and b are
the two parts of the one relation a read is: a is home, and b what lies across. a and b are its *members*. How many
members there are is told by *kept reads*, reads that are kept together, and is not in a read; as those reads count it,
a member is a *facing* (§2; R1764, R1817). a and b are *anchored*, neither to be had without the other; *different*, not
two lots of the same stuff (R1689); and *composed by the turn* (§2). These put in nothing more. Anchored says that there
is only how the two stand, different that each lies across from the other, and composed by the turn that the steps are
turns. Only one relation space has been identified, and wherever relation a and relation b are found so related they are
a and b themselves in other stuff: a direction's two components, a spin's two amplitudes with the phase held (R1692,
R1693, R1839). That one of a counts as one of b is the read's unit, the **thumb** (R1761), and swapping a and b is the
*exchange*. The *chord* is the relation written so that a + b = 1. The weight on a relation space, always the same, on
which a read's places are laid, is the **stage**, and no data settle it (R1695, R1881). Whatever shows up there is the
**paint**: which ratios are found, and how often, is for physical space to say (§2). A *pair's ring* is the K places of
a pair, the last joined to the first. A **write** is what the reads do not hold, kept in the world whether or not anyone
knows it. A thing with a size is itself a write; a stone is one, and no thing reads (§4; R1746, R1884). A *record* is
what the world keeps: which places were kept, in their order (§4; R1823). What does the keeping in general is not known,
and what rests on it is provisional (R1713). A *beat* is something that goes on while a thing rests, and so can bring a
read.

**To explore it, drop one thing.** Each row drops or changes one of the four things, or something that follows from
them or is used in saying them, and keeps the others; some are said of a pair alone. A row says what is left, where it
is worked out, and what is open. The open cells are where to push.

| Dropped or changed | What is left | Where, and how sure | Open |
| --- | --- | --- | --- |
| **No third possible** | A pair with its K places and without mixture, since one with both leaves room for a third. There is such a pair, lacking mixture alone. | §2, "Which pairs a third could join"; exact | As in the next row. |
| **No mixture**, for a pair | Any increasing rule that keeps the exchange, with a density for each, the lemniscate's among them. Asked of three members' homes alone, mixture leaves the powers s^k, one stage under other names. | §2, "What the first premise comes out of"; exact, classical | Things that move by another rule: §2 has one ("Which pairs a third could join"). That is their play and not the read's. What else does is not looked for. |
| **One name preferred** | A thumb of t: the K = 2 edge moves off the nexus, to s = t, and swapping the names no longer keeps the law. For t² a fraction the exact points, the ratios that relating by themselves brings home, are four, six or two (R1787). | §2, "Its thumb is 1"; §6a, §15b; exact | Nothing by itself: what moves a thumb is amounts, the paint's (§5a). |
| **K places on some reads between members and not on others**, so that c can stand apart from a and b | How c stands to the other two follows any law at all. With the read between a and b still having its K places, for every K, the pair a, b keeps its Cauchy, the same at every share of c. With no read having them and only the names alike, the pair keeps its nexus as median and nothing else. | §2, "If some place were preferred"; exact | None seen: no read of the pair could tell that c stands apart. |
| **K places that do not end at what lies across**, so that K steps from a home end at two places, one each way, or, for a pair alone, a ring closed by more than a renaming | 1/(1 + αs + s²), α above −2, with K like places and its median at the nexus. From 0 to 2, α is twice how far a and b are the same stuff: 2 is two buckets, containers with sizes of their own, and above 2 is a boost, the rule by which an event's time and place mix. For three members alike α goes by how far apart they stand and by how the surface they are on is bent. Between −2 and −1 they are on a band with a half twist, whose closed reads, taken from a home to what lies across it, keep the Cauchy and whose open ones have no K places that hold them. A kept place's own two ends, read as a pair, are such a case. So is the positive side of the ratio of two normals of one size and mean 0, correlated by ρ, with α = −2ρ, so a paint can have it. | §2, "One premise in place of two", "The read on the twisted band"; §3, "A renaming in place of the peak", "What α is"; §5, "What the next read is"; exact, the normals classical | What else between 0 and 2 would be. |
| **What lies across chosen read by read**, and not taken along by the steps | The ordinary relation space still, with crossing naming its ratios, and K places on each read. But the steps of two reads can together stretch a third, which draws its places toward one, and then there is no weight they keep: no density, no median, no quantization loss. | §2, "What carrying the places along is for" (R1842, R1850); argued, the stretch exact | None seen. |
| **A weight other than the count of places** | The ordinary relation space, its turns, its nexus and its K places all stand without a weight. Another weight laid on the same places leaves places alike weighing differently, and then there is no one density and nothing to say how much a read misses. | §2, "The weight is a count" (R1850, R1924); by definition | Nothing by itself: a weight that falls otherwise is the paint's. For a pair alone the ways to the law are in §2, "What it rests on". |
| **Moves that keep the weight alone**, and need not take reads to reads | Each read between members still has its K places, the K steps still change only the names, and the even weight can still be kept everywhere. Nearness goes: near places fly apart. | §2, "What a move has to keep"; computed at K = 2 | Whether steps that do take reads to reads, on the reads between members alone, could keep the weight and lose nearness on some other plane of reads, if nothing were said of what lies across. With it said, or with a step on every read, none can (§2, "Crossing names the ratios", "What carrying the places along is for"). |
| **Two numbers to say how a and b stand**, and not one | A read like the surface of a ball: its places are no ring, and home does not cut it in two, so there is no side to count. One step can still come to what lies across, but there are no K places for K of 2 or more, since some place is always back where it was after two goes. | §2, "One number" (R1837); exact, classical | Nothing here. All the states of a spin take two numbers; with the phase held they are rings of one, and a and b stand on many (§13; R1839). |
| **Crossing reads that near ones can pass by**, so that there can be a fourth member | Two reads need not cross, and it takes three numbers to tell a place. Each read still has its K places, and the Cauchy is still the density on it. | §2, "One number" (R1844); exact, classical | None seen. No read is changed by it, and a, b and c among themselves stand as before. |
| **No read between most places**, near ones among them | Reads in three directions only, on a ring of rings. Each has its K places at every K, and a, b and c can each lie across from the others. What lies across from a home is three places and no read; no mixture, no Cauchy. | §2, "One read between any two" (R1840); exact | None seen. Said of near places alone the clause gives all the rest, by an argument no mathematician has read. |
| **No side counted**, with three members | The triangle of a, b and c with none negative. It has no K places alike, and two reads need not cross in it. Each pair can still be read by itself, by mixture and the change of names, and keeps its Cauchy; that no place is preferred, nearness and mixture no longer come out. | §2, "Which side each stands on"; exact | None seen. |
| **Places not all alike** | Any density the exchange keeps, if its whole is finite. The nexus is still its median. | §2 (R1686); exact | What sets one, if a thing has it. |
| **One K only**, no other and no cycle, of a pair alone | The K edges, and nothing between them. A density can agree with the Cauchy at K = 2, 4 and 8 and part from it at 3, 5 and 16. | `runs/one-page/drop.py`; exact | None seen: that a third is possible closes it (§2, "One premise in place of two"), and so does the cycle repeating by §5's handover, which is the turn's own. |
| **No last place**, K without end | The relation space itself: no slot, no bit, no quantization loss. | §3, §4 (R1804, R1707); by definition | None seen. |
| **Nothing keeps a place** | Reads, with no record, no order and no cycle. | §4, §5; by definition | What does the keeping in general (R1713). |
| **A place kept, and the next read not taken from it** | A row of reads that stand alone. With their homes set beforehand, n of them tell a thing that holds still on a pair's ring to log₂ nK bits at most, where what is kept, setting each next read, gives a bit a read or more, without end. | §5, "What the next read is" (R1831); exact | What makes a next read start from what was kept, in general. A grain of dust and a layer that breaks each do it by a law of their own (§15a; R1846, R1849). |
| **K not free to change** from read to read | The step fitted in its place. At K = 2, each step half way between the last and the most the thing can move (up to half a place a read) tells it, by the widest it can be out, as well as the whole record does, but that most is put in, or two shares are. | §5, "One rule for the step", "What could fit the step" (R1847, R1852); exact, the shares computed | For the fitted step, nothing seen. K is held where a home sits in one of a row of like hollows and goes on by one when the thing has gone one (§15a, "What gives way"; R1862, R1895), but that goes by the row *No beat between reads*. |
| **K free to change, but with a most** | The same cycle while the thing's moves are large beside the narrowest place. Under that the clause cannot be kept, and the loss stops at the quantization loss of the most K. A home that steps less than half a place goes under it, at the price of the row above. | §5, "A most to K", "K from home's last step" (R1862); the floor exact, the rest computed | What in the world goes from the one way to the other. One rule does (§5, "One write under a most"). |
| **No beat between reads**, K held, and the next read when the thing has gone one place from home | Home goes that one place, to its end and not its middle, so the write's first two clauses change. For a thing that makes no jump the third is then kept at every K, with nothing of the thing's put in. The record is the same at any pace, and at K = 2 the read comes at the nexus. A thing that holds still brings no read, and is told to a place and never closer. | §5, "When the thing has gone a place" (R1862, R1788); exact | What in the world would be a beat. With one, one rule also closes in on a thing that holds still (§5, "What a beat is for"; R1866). Some things give way so, at a reach of their own (§15a, "What gives way"). |
| **Home not to the middle** of the kept place, but some other part of the way along | The same cycle, and a number put in, the part. For the parts tried, a quarter to two fifths, K grows faster and home ends nearer a thing that moves too, by a larger K. Home is then no longer sure of being within half a place of a thing that holds still. | §5, "Why the parts of the write" (R1929); the half place exact, the rest computed | Which part suits a thing: the thing's. |
| **Home does not stay between reads**, but takes its last step again | The same cycle, home's new step being its last and a correction. A thing that goes on evenly is told as one that holds still is, both more slowly than a still thing is where home stays. The next places have to be under ⅔ of the change in home's step, so a ratio is put in. For a thing that moves by chance the loss is twice as large, the places being half as wide as the step in the one and as the change in the step in the other. | `runs/home-goes-on/check.py`, `plans/home-goes-on.md` (R1863); a steady move and the ⅔ exact, the closing in by the half argued, the rest computed | How far home should go on. Nothing in the write says, and it hangs on how far a move is told by the last, which is paint. |
| **Places wider than home's last step**, or a fixed part of it, f times as wide | The same cycle up to any limit under twice the step. At twice it a thing that holds still need never be closed in on. By a fixed part the loss is about f²/12 of what the move takes for a small f, and about a tenth at f = 1, the first page's example, where a thing that holds still is told by a bit a read. With K the nearest whole number, from f = 1.6 on K never leaves 2 once it is there. | §5, "K from home's last step", "As wide as the step", "Half the last step" (R1854, R1857, R1862, R1898); exact, the losses computed | What in the world keeps a next read's places within home's own step, for a thing that moves. For one that holds still a layer of rock that breaks at its middle does (§15a, "A layer that breaks"; R1895). |
| **The next read along another line**, with a third possible | Home cannot run away, and the loss is about a tenth of what the whole move takes, by any rule for the line that does not look at the thing. How near home comes hangs on the turning: a thing that holds still is closed in on in both directions by quarter turns, and slowly by a slow turn. If the line never turns, home comes as near the thing as that line goes, and no nearer, and no record says so. A pair alone has one line. | §10, "The first page's write on a line that turns"; the bound on home's steps exact where no move is told by the ones before, the rest computed | What in the world turns the line. It is in neither the relation space nor the record (R1783, R1910). |
| **Places as wide as home's steps on the mean** over many reads, and not as the last | No more kept, and the loss is again about a tenth of what the move takes, if no move is told by the ones before. A thing that holds still is told far more slowly, and a strict to and fro badly. For a thing that moves by chance, places three tenths as wide as that mean do better than half the last step, bit for bit. Where few places are kept on each side of home the mean does better too (`plans/one-rule.md`). | §5, "The width by many steps", "Half the last step" (R1856, R1857); computed | None seen. The last step alone suits a thing that holds still and one that moves, where all the places are there. |
| **The last place alone kept, K held, and nothing stretched** | Homes that go half a slot to and fro. A thing that holds still on a pair's ring is told no better after the second read. One that moves a sixth of a slot or more a read is told to a width at most twice what the whole record gives. | §5, "What the next read is", "How much of the record is enough" (R1836, R1845); exact | With home's last step kept too, one rule tells either kind as the whole record does, by the widest it can be out (§5, "One rule for the step"; R1847). What in the world takes each step so, or stretches a place. A grain of dust has a step that is always the same, and a layer that breaks at its middle one that halves (§15a; R1846, R1849). |
| **No sharp answer**, the place a thing is in kept only more often than any other | All that is said of the read, which then misses the quantization loss and the lean's own part together. With places no wider than home's last step home still cannot run away if the lean has a width of its own. If the lean goes with the places it can, once the place next door is kept in more than about half the reads on one line, or one in twelve on lines that may lie anyhow (by moves not told by the ones before and a lean alike to either side). Places half as wide as the step mend that, but not every lean. A thing that holds still is told without end if the step is made to shrink as one over the act, or by the clause if the lean goes with the places and is small enough, but not by all its bits at every read. Where a read tells only the side of home, one step, the spread of the thing's moves, still serves for one that moves. The stretch soon runs out. | §5, "An answer that leans" (R1848, R1893), "A lean and the next places" (R1912, R1914); the step exact in the sense given there, the rest computed or classical | How one answer comes to be left when it leans (§15). |
| **A place kept in part** | A share of a write, held between the two that met. | §4 (R1750); quantum mechanics put in | How one answer comes to be left. |
| **The 1 not a length** | How a and b stand, and no amount, no total of amounts and no circle. | §6 (R1766); by definition | None seen. |
| **The 1 a wrong length** | Every length off by the one factor B*/A, B* being b's true size, which no read has; so an area by its square and a volume by its cube. | §6, §9 (R1613); exact | None seen. |
| **More than two facings** | The same read. The shape held whole and its middle change, and from four on its total. | §2 (R1764, R1807); exact | Why a shape has the facings it has (R1732). |
| ***Again* not said**, each statement one about ratios, with K named | Each K by itself: its places, and which rings lie inside its ring. No one such statement, of all ratios and not of the fractions alone, picks out an endless row, so none is of every count at once. | §5, "What a row takes" (R1834); classical (Tarski 1951) | None seen. |

---

## Opening

Relation a and relation b, neither to be had without the other. The **relation space** is every way they can stand, from
all of a and none of b, to all of b and none of a, all at once. Nothing moves in it, and nothing is added to the one or
taken from the other. a and b are not two amounts, each with a size of its own, nor two lots of one stuff. They are the
two sides of one relation.

It is met in different stuff and is the same in each. The run and rise of a slope stand so: flat is all run, sheer is
all rise, and every other slope is some of each. How long the slope is does not enter.

**Two vantages** (§6). The **single vantage** (the SHV, single hemispherical vantage) faces one hemisphere, gives a
and b no size, and reads how they stand. The **dual vantage** (the DHV, dual hemispherical vantage) holds both
hemispheres, gives a and b sizes, A and B, and declares that the 1 between them is a length, written B = A (R1766).
They are fundamentally different. They have shared every number that asks no chart and no completed whole, as they
should, the question and the premises being the same. Where they ask different things they need not agree (R1615,
R1710, R1928), and they part where a total, a mean or a record is needed.

**A mechanism.** Take any two continuous things that something acts on alike, as gravity does on two weights, each
push going as its amount and once as its arm or against its room, and tie them so that a + b = 1 and a divider that is
off is brought back. Lay the thumb, the read's unit, from a's end. Which way the two tip drives its far end to where
they are level, with neither size known (§5a; R1755 to R1758). So the nexus is where relation space and the physical
world meet: the exchange of a and b leaves it in place, and a balance finds it (R1765).

**The order.** Relation space comes before geometry (R1682). Part I is relation space: §1 to §5 and §6a need no point in
space and no length, and §5a and §6 bring them in. Part II is geometry, which is a and b completed: directions from a
point, the 1 between them given a length (R1694, R1766). Part III is physical space, a and b met in other stuff, but for
§15b, which is arithmetic; its runs are kept in the physics paper, the runs file and the plans. That the world is made
of reads and writes in cycles is a separate hypothesis, and nothing here rests on it (§15; R1745).

**What is claimed.** The work lays the ground for a new theory. Reproducing known results, the dual vantage's, by the
single vantage's route is how the ground is checked, and is not the aim. A new number is welcome and is not the
measure (R1816, R1598). Part I commits to no number the classical account lacks (R1698), and that is said here once
for every passage of it. Every piece used is classical and is named where it comes from, and no known Cauchy fact is
presented as the series' own (R1650). One small result on the Cauchy was not found in print, and is listed as that
(the Closing, "Small results").

What the series adds is a reading and a derivation. The reading is the assembly: one definition, relation a and
relation b, from which, with the two things put in for the read, one structure follows for every pair, the write and
things with a size being kept apart from it. The derivation is the first page's: it begins from the two things put in
for the read and from no total, by relations composed (§5, "From the single vantage", sets it out from the vantage),
where classical takes the Cauchy as the law of a record (§2; R1699), and the Cauchy is the weight that composition
leaves unchanged (R1686). Its premises are named on the first page and argued in §2 and §3, and one step of it rests
on an argument that no mathematician has read. With a third possible, that neither a nor b is preferred comes out of
them, and it is partly true by definition (R1761, R1830); for a pair alone it is put in, as the change of names.

Neither the assembly nor the derivation was found stated, on a thin search, so both are new as such, on that search.
Something is called new with its kind and its search named: a framing, an assembly, a derivation or a small result is
new when it was not found on the search named; a number is new only when its prediction was written first and met, and
none is claimed. Each "new" is a claim to test and to push further (R1806).

**Where it stands.** Where a claim was checked, the run is named; where it is a reading, it is called one (R1530).
Every claim of the cycle checked so far is an identity of its construction, a reproduction, or a simple model that a
laboratory's own theory betters. So it stands as a complete π-free reformulation, adequate wherever it has been taken,
that as stated predicts nothing of its own. It would predict something once a thing's K is named before its data by
two routes physics does not already tie and whose tie hangs on no criterion (§4, §5, §16; R1698, R1802, R1805). Nor
has it a *tick*, a smallest step of time, to predict with (§4; R1877).

---

# Part I. Relation space

## 1. Relation a and relation b

**The definition.** A relation space is relation a and relation b and every way they can stand, from all a to all b,
given at once (R1673, R1681). a and b are unit relations (R204): each runs from 0 to 1, and in the relation space's own
frame, the chord, they add to one,

  a + b = 1.

Nothing else is in the equation. What a and b must be for it to be a relation space is the test two paragraphs on, and
what follows from it is taken a point at a time.

*What a relation is* (R1825). A relation is a and b together: how the two stand. "Relation a" and "relation b" name its
two members, and neither is a relation by itself; "unit relations" is another name for the two. Written in numbers a
relation is (a, b), and that has a norm, a² + b², and a sign of its own, (a, b) against (−a, −b) (§6a; R1820). The ratio
b/a has neither, being the same for both. So "a relation has no size" (§4) is said of how the two stand, which (3, 4)
and (6, 8) share, and the norm is the written pair's.

*More of a is less of b, by what they are.* a and b are not two of anything. They are the two sides of one relation, so
a place with more of a is a place with less of b, with no total fixed from outside. Nothing is added or taken away: the
relation space is every such place at once, and "more" and "less" compare two of them (R1721). This is the test that
separates a relation space from its imitations: **does more of a mean less of b because of what a and b are?** If that
has to be arranged from outside, there are two things, and not one relation by itself (tied from outside they can be
read as one, "Natural or made", below). What makes it so is that a and b are **anchored**, neither to be had without the
other, and **different**, not two lots of the same stuff (R1689), and that they compose by the turn and not by another
law ("Not relation spaces", below; R1692).

*Two ends and a middle.* All a is **home** (a names the end a read is taken from; which end that is comes below), all b
is the **horizon**, and a = b is the **nexus**, where the two are equal. Between them every split is one way the two can
stand, and all of them at once are the relation space. There is no index into it: no place in it is looked up, and none
is reached before another (R1720). Earlier pages and quoted rulings call the relation space the sweep and the nexus the
corner, and write a, b, A and B as h, v, H and V (R1720, R1722, R1724). h and v are a and b with the thumb given a value
by physical space, and their ratio returns a and b (R1961; "π, the sum of the weights" and the passage after it).

*Relation space and physical space* (R1956; Tom: "the relation space may seem not very important relative to the
physical space, but it has one critical super power, you can know the relation of two anchored relations without knowing
their size."). Relation space is how a and b stand. A read of it presents the Cauchy density in thumbs, home to the
horizon, the thumb 1, with no backside and no concept of anything (R1955), and it has no size, no whole, no logic and no
options. Physical space, which is physics named to stand against relation space (R1939) and the only place there is
(R1970), gives the rest: the two things and their sizes, the size of the whole they share (R1959), which of them is a,
the thumb's value, K, and the write with its strategies and its history, and every computation, the write's among it
(R1801, R1972). The whole comes with the two things, so it is not fixed from outside in the sense of the test above. The
read is in relations and the write in lengths. Things are sorted so, the read relation space's and the write physical
space's, as far as they will go; the world may not be so cleanly split, and where a thing does not sort cleanly that is
said, not forced (R1968). Only physical space exists: relation space is no second place but pure mathematics, the
mathematics of how physical space is experienced. A read is done in physical space, an act, and presents that
mathematics; it has no state, does not adapt, iterate or calculate, and does the same thing every time, what differs
from one act to the next coming from physical space, from where it is done and what the write lays (R1970). Reads and
writes alternate, each a discrete act preceded by one of the other kind, so two reads never come in a row, nor two
writes; the read is a discrete act presenting the continuous density, on which the write lays the discrete, K places
with one kept (R1971). The key point is that the discrete interfaces with the continuous: "read" and "write" are
descriptive words for that interface, a read–write pair, neither had without the other, told apart because they are
computationally very different, the read computing nothing and what is computed being physical space's, the write's
among it (R1972). The discrete and the continuous interlock, imperfectly: the discrete cannot be said in the
continuous's terms, nor the continuous in the discrete's, and the imperfection is the quantization loss, 1 −
sinc²(π/2K), never zero at any K (R1974). The read gives no value: it presents ratios, with no scale, and the write is a
perspective with a scale, its own, taking the read at that scale (R1975). One change of perspective is needed: the
discrete cannot meet the continuous while it has a scale, so the write strips out its own scale and the pair meets in
ratios, at the cost of the scale and the quantization loss (R1976). "Read" may be translated as the continuous acting
and "write" as the discrete acting, a read being one act of the continuous, with its write (R1977); and the horizon is
the continuous's end, which is there and cannot be known, not an end that does not exist (R1978); it is known as a
place, [0 : 1], and not knowable as a measure. Relation space needs only that a and b be anchored, one of a counting as
one of b, so their anchors are the same size; without that there is no relation space, and anchored it is known whole at
once. Geometry anchors and then injects a scale, the 1 as a length, and the injection is the cost, free in a drawn shape
and a guess in measurement (R1979). The single vantage's vocabulary has a and b only: A and B exist, in physical space,
in the background, what the paint comes from, and to the single vantage they are neither known nor knowable, and not
considered (R1980). Stating A = B as lengths, the 1 the same size every way, births the unit circle, a² + b² = 1, and
with it π, angle, length and area: geometry. Without it there are only a and b on the chord, a + b = 1. Where A and B
are in fact known, as in a drawn shape, geometry is exact; where not, it is as good as the stated size (R1981). One
number stands between relation space and physical space, the thumb's value: relation times it is length. The step rules,
the handover and the two shares need no other length, and m alone is a second, from the thing. So the relation of two
anchored relations can be known without their size, and a size never without a relation, a measured length being a
relation to a standard. The knowing is physical space's, us included, never the read's. That is relation space's one
power. The ring and the circle are part of the full picture and stay in it; they are not needed to understand K. That
physical space gives K says whose it is, and not that it sets it. What it comes out of is open: the noise hypothesis for
it failed as worded and is retired; on the one model tried, whose count is handed, the classical width rule accounts for
the result (§4, "The noise hypothesis, retired"; R1958, R1945). Every piece is classical or on record, and the
arrangement is the series'.

*Every anchored pair, one relation space* (R1959). The relation space is all the ways a and b stand to each other such
that a + b = 1. It is the same for every anchored pair, whatever a and b are (§1, "One relation space, and prior to
geometry"; R1692, R1693). An anchored pair here is one that passes the whole test above, anchored, different and
composed by the turn: an event's time and place are anchored too, but compose by the boost, and are not one ("Not
relation spaces", below). It holds nothing of physical space, no size and no thing. Its 1 has no size, as the thumb's 1
has none: a and b are shares of it. Physical space gives that 1 its size, as it gives the thumb its value (R1955), so
what the passage above gives physical space is the size of the whole, and a + b = 1 is the relation space's. A sizeless
1 is no size, so relation space still has no size and no whole of amounts. The weight from home to a = b, π/4 = 1 − 1/3
+ 1/5 − …, needs no geometry, and is reached only as a total, at no K (R1607). No read has the total. The dual vantage
has it by declaring B = A, and adding up the weight along the chord has it too, with no length declared (R1766, R1957,
R1964); a = b is only the place it is counted to.

*π, the sum of the weights* (R1960; Tom: "no distance in relation space, that is physical space. pi/2 is the sum of
the weights between a and b."). π/2 is the sum of the weights between a and b: the Cauchy density, dt/(1 + t²), from
all a to all b. The weights are the relation space's; the sum is reached only as a total, at no K (R1607), and the
summing is physical space's (R1957). There is no distance in relation space (R1694): the quarter arc's length is the
same number, π/2, but it is physical space's, once the 1 has a size. π comes with a total. Declaring B = A is the dual
vantage's way to have one; adding up the weight along the chord is another, and declares no length (R1964; §2, "The
total is a completion"). a = b is only a place, the nexus, and needs no declaring: the thumb is the 1 that puts it at
t = 1, so it is already in the weights, and the sum splits evenly about it, π/4 on each side.

*h and v, the thumb valued* (R1961; Tom: "h and v are a and b, with one difference, the thumb has been assigned a
value from physical space."). h and v are a and b with one difference: the thumb has a value, assigned by physical
space (R1955). Dividing v by h divides that value out and returns a and b, the relation space: v/h = b/a = s, and from
s the shares a = 1/(1 + s) and b = s/(1 + s), with a + b = 1, the relation space's sizeless 1 (R1959). The dividing is
physical space's (R1957); what it returns is the relation space's. So h or v alone, a length in thumbs, is physical
space's, and only their ratio is the relation (R1960). H and V stay the two given lengths.

*The sizes, and the declaration* (R1962). There is no A and B, nor H and V, in relation space: they are the total
sizes of the two relations, a physical space concept (R1939, R1956). Geometry makes a declaration about physical
space, that B = A, written V = H in the older letters (R1766). Relation space has a = b only as a place, the nexus,
with no B = A (R1644). The circle and the angle are drawn once B = A is declared, and π is then the length of a half
circle of radius 1 (§6; R1960, R1964).

*The thumb, assigned and unassigned* (R1963). Assigning the thumb's value L is one multiplication, h = L·a and v = L·b,
so it is undone by one division with nothing left over, in three ways, each exact: by L, if it is known, h/L = a and v/L
= b; by v over h, v/h = b/a = t, t being s in the slope chart, L cancelling unknown (R1961); and by the whole, since h +
v = L(a + b) = L, so h/(h + v) = a and v/(h + v) = b, L again unknown. Written in the chord's chart, h + v = L and (h +
v)/L = 1 = a + b; written in the slope chart, the thumb laid from home, h = L and v = t·L, the thumb ending at the nexus
where v = h (R1822). L is not the same stretch in the two. On the chord it is the whole the two make, and the nexus is
half way along it, h = v = L/2; in the slope chart it is the thumb itself, and ends at the nexus. In each it is the
chart's unit, one factor given to both, and it divides out the same way, v/h = t: one assignment in two charts. It is
clean only where one value is given to both. Were a and b given different values, H·a and V·b, the ratio would carry
V/H, which nothing in h and v removes, only a bridge (R1766, §6 "B = A and B*"); that one value serves both is what the
declaration V = H says (R1962). The multiplying and dividing are physical space's (R1957). `enlarged.html` shows it,
with a picture enlarged and brought back from the enlarged one alone.

*Why the two are kept apart* (Tom: "so the question is why bother separating relational space from physical space. it's
because of the read itself is in relational space and the write is in physical space."). The read presents relation
space and the write is laid in physical space (R1939, R1956, R1970), and that is the reason to keep the two apart. The
read asks no size, so it is the same for every anchored pair, whatever a and b are (R1959): kept to relation space's
mathematics, nothing about it changes from one thing to another. The write needs sizes: it lays K places in lengths, the
thumb's value given (R1955), and K comes out of physical space's situation, by what is open (R1958; §4, "The noise
hypothesis, retired"). The thumb's value is the hinge: assigned for the write and divided out for the read, cleanly, so
neither side carries into the other (R1963). Taken together, sizes come into the read, and with them what belongs to
physical space: a total and π (R1964), V = H (R1962), the circle and the angle, and an error B*/A that only a bridge
removes (R1766). The pieces are classical; what classical physics leaves conflated is which side each belongs to (Tom:
"these two things are known, but conflated and not clearly separated by classical physics."). A read is done from
physical space (R1958), and what it presents is relation space's, the density in thumbs.

*The exchange.* Swapping a and b changes how the two ends are written: what was all a is now all b. It moves no home
(§5; R1880), and it leaves the nexus where it is. Written as the **ratio** s = b/a, which runs from 0 at home without
end toward the horizon, the exchange is s ↔ 1/s, and of all the ratios only the nexus, s = 1, is its own inverse.
(Joined into a ring, the relation space has a second place the exchange leaves where it is, the join, where all b meets
all a; one of the two is empty there; §5, R1735.) Because the exchange is a symmetry of the definition, neither end is
preferred: nothing in the relation space says which end is home. The orientation does, the direction a read faces
(R1744). (In this paper a *ratio* is b/a, and a *share* is a part of a whole, from 0 to 1: b/(a + b), or a part of the
weight. Earlier rulings, the plans and the pages say "share" for the ratio as well; R1820.)

*No circle.* The relation space cannot be put on a circle: a circle requires two apexes, two places that the exchange
leaves where they are (R1731). The exchange leaves unmoved exactly the ratios with s² = 1, s = 1 and s = −1; with a
and b never negative only a = b is here, the one nexus. A loop of ratios closed without the join runs past the horizon
into the negative ones and meets a = −b, a second place the exchange fixes (classically, an involution of the
projective line with a fixed point has two). A circle drawn on the relation space as a diameter meets a = b again on
its way back past all b, and its round counts the relation space twice.

*No size.* Nothing in a relation space is a length, a volume or an amount. The size of either member never enters;
only how a stands to b. How much there is of a or b is never negative, and a pair's two parts are its only coordinates
(R240). With three members a place says one thing more, which side of home each stands on, and a negative part says
that and never an amount (R1827; §2, "Which side each stands on").

*Laid straight.* Drawn as its own frame, it is the chord a + b = 1, with b's share standing that far from all a. Drawn
so, neither end is favoured, which is the definition's symmetry and nothing more. Two things are not in the equation.
One is the weight a read presents on it. Physical space has it as a count, the share of a write's K places in a stretch
as K grows (§2; R1850, R1924, R1968), and it is not even along the chord: it is twice as dense at the nexus as at the
ends. That no place is preferred is a result as well (§2; R1824), and does not mean even along the chord. The other is
the test above: two pools with a fixed total satisfy a + b = 1 as well, and are buckets (R1689). So a relation space is
a + b = 1 for a pair that is anchored, different and composed by the turn, and the nexus follows from the exchange once
one of a counts as one of b (R1761). *K on a straight relation space* draws it so, with the chord through that page's
pivot, which there is the chord's middle. The chord is what is read, not where it is read from: a read is taken from
home, one end of the chord, and which end that is comes with the orientation (R1744, R1815).

**What it is not.** Three pictures have been tried and each fails in a way that teaches.

- *Lengths.* A and B, the total sizes of the two relations, are physical space's; relation space has none (R1962).
  Taken for it, they bring in scale, a second size and an error B*/A, B* being b's true size, that only a bridge, an
  amount known from outside, removes (§6). The relation is the same whatever sizes physical space gives the two
  (R1673, R1962).
- *Containers.* A bucket, a tank, an account: each holds its own amount and changes without the other noticing. Two
  containers are two things, and "filling one empties the other" has to be imposed by fixing a total. A container is a
  fair picture of a thing with an amount, a write (§4), and never of a relation (R1681).
- *Facings.* A relation space is every way relation a and relation b stand relative to each other, and it is not put
  together out of facings. A facing is bookkeeping: a member, a or b, as kept reads count it, all there or not there
  at all ("full or empty"; R1817, R1733). Counted alone it measures a quarter turn, π/2, the dual vantage's name for
  it (R1637, R1679; §2, "The shape, member by member"). The direction faced is another thing, the **orientation**, and
  it is the orientation that gives home (R1624, R1744).

**The relation space is what is read.** It is the set of all possible ways relation a and relation b stand relative to
each other (R1684). A thing with a size is itself a write (§4). A write keeps which of the K places it laid, at K = 2
one bit (R1955). The bit's two values, named, are two ends, and every way they can stand is a relation space (R1645,
R1679). For the next read home goes to the middle of the place that was kept (§5; R1831, R1882). What the series is
about is this, in its plainest form: what is read is a relation space. The first page puts it in, as a, b and every way
they stand. It is also what a single vantage has, so it is not put in a second time (§5; R1719). The classical echoes
are Leibniz's space as relations, Kant's space given before experience and Rovelli's relational quantum mechanics
(R1672). What the series adds is that one specific structure follows from two members, with what is put in named, that a
third is possible and that a write lays K places of its own on every read, in physical space (R1955), from which it
comes that the two recombine linearly and that neither is preferred (§2, §3, §5; R1716, R1719, R1761, R1830). It is the
same for every pair.

**One relation space, and prior to geometry.** Relation spaces are rare: one has been identified (R1692), and a and b
are that one (R1724). Whatever two things are anchored to each other, different, and composed by the turn are a and b,
whatever they are made of; none is an analogy to them or a relation space of its own (R1693). What differs between
them is the paint, what the direction is a direction of (a galaxy's shape, a quantum state; R1636). Nothing above
needs a point, a plane or an angle. Geometry is a and b as directions from a point, completed: given a size, the 1
between them made a length A (B = A; R1766), it has distances, the circle, angles and totals of amounts, none of which
the relation space has (R1694). The relation space's weight has a total, and π with it, only as a completion (§2, "The
total is a completion"). Geometry is where the structure was first seen and is the clearest to draw, and Part II works
it out; but the structure belongs to the relation space, and geometry is not a relation space of its own (R1682,
R1694). Pictures of it, circles, a baker's dough, a beam, are aids to conceiving it, never the thing.

**a and b in different stuff.** Each is anchored, different and turned; each has home, horizon and nexus (R1693).

| a and b as | home / horizon | nexus |
| --- | --- | --- |
| run and rise of a slope (geometry's, Part II) | flat / sheer | one-for-one |
| a swing's height and rate, each as a part of its greatest, where the pull is in proportion (R1819) | at rest at the top / passing the middle | halfway in phase |
| a vector's two components (galaxies' shapes, §12 "The turn goes with isotropy, not normality") | along one axis / the other | equal components |
| a spin's two amplitudes, the phase between them held (R1626, R1839) | up / down | equal, on the equator |
| light polarized along a line, Ex and Ey | along x / along y | the diagonal |
| an interferometer's two output amplitudes, the phase between them held | all in one port / the other | balanced |

**A slope and a swing, side by side.** The first two rows are the one relation space met twice, and not two of a kind
(R1693). Set beside each other they show what is the relation space's and what is only the stuff's.

*What is the same.* Each has its two ends and its nexus, and in each two ways of standing go together by one rule. Tilt
a slope of ½ on by a slope of ⅓, and it is a slope of 1: (½ + ⅓)/(1 − ½·⅓) = 1. Let a swing go from a top. After one
time its rate stands to its height as ½, each as a part of its greatest, and after another, shorter, as ⅓. After the two
times together they are equal. It is so for any two, however long the slope, however wide the swing and whatever its
pace (exact, classical; `runs/slope-and-swing/check.py`). That one rule is why the two are the same relation space and
do not only look alike.

*What is not the same.*

| | A slope | A swing |
| --- | --- | --- |
| Beside the relation space it has | lengths, which make it geometry | time: it goes from one way of standing to another, in order and at a pace |
| What a and b are | once given sizes, two lengths, told against each other as they are | two kinds of thing, each taken first as a part of its own greatest |
| What a² + b² is | the length of the slant, squared (Pythagoras) | 1 at every time: a² and b² are the two shares of the swing's energy, which a law of motion keeps |
| A third | space has one beside run and rise | it has none, though one could join (§2, "Which pairs a third could join") |
| How far the one rule holds | on a flat page, exactly | only where the pull is in proportion to the height, which a pendulum nears as its swing gets small |

*What can be carried over.* What is said only of how a and b stand is true of both. What asks what a and b are stays
with its own stuff: a slope has no pace, and there is no distance from height to rate. So nothing moves in the relation
space because a swing moves, and nothing in it has a length because a slope has one. Geometry can be pictured as a
swing, and a swing as geometry, but neither is a kind of the other. Each is a and b with something more.

**Not relation spaces.** Buckets, by themselves: two separate amounts, each with its own size, that change alone (two
ingredients, the loads on a balance beam, signal against noise, two detectors, heads against tails as counts), even
where a conserved total makes more of one less of the other (R1681); the beam's reading is a − b on the chord, and its
tilt the sign of that (§5a; R1654), but its loads are buckets. Anchored pairs under another law, the boost (an event's
time and place, energy and momentum) and the shear (a free particle's place and momentum) (R1692). One quantity alone
(a temperature, a mass, a count), which has nothing to stand against. An object's size against its distance, since it
has its size whatever its distance: two lengths, told against each other (§8). A split of two totals, of two squares
each, which arrives as totals and carries a different weight, the sum share's, even along the chord, with its quarter
marks at 1/3 and 3 where the turn's are at 0.414 and 2.414 (§12, "A ratio of two channels carries the turn's weight").
Essay 43 gives examples at length.

**Natural or made.** A read is the same on any two continuous things held to a + b = 1 (R1752). That relation space may
be natural, as it is for a and b above, where more of one already is less of the other; or it may be made, by something
outside the two that forces the sum, as a scroll bar does with two colours. Two buckets are not a relation space by
themselves (R1681), and a conserved total does not make them a natural one (R1689); tied by such a third thing they can
be read as a made one. The same density, home, horizon and nexus are presented either way, and a write lays the same K
slots on the density. What differs is what they tell. In a natural one a = b is a fact about the two by themselves. In a
made one it says how the two compare there, under the third thing, and nothing of whether they were related before (§5a;
R1756). Natural ones are rare.

**A new nexus.** A stream's own median is the nexus of the two parts a cut makes of it: what lies below the cut and
what lies above are one whole, a made relation space, equal where the cut stands at the median (R1754). Bringing two
streams together into a relation space creates a new nexus, a = b, which neither had, since one alone has nothing to
be equal to; and their own medians do not give it, since a median says nothing of how much there is. For the same
reason they do not give the median of the two laid together. Two streams with medians 1 and 4, each falling as the
half-Cauchy, have one of 3.57, 2.00 or 1.12 as the first is a tenth, a half or nine tenths of the whole. How the two
stand to each other is a third fact, in neither. The pieces are classical (`runs/read-alone/two.py`; essay 62). A
cycle can read that third fact, how the one stands to the other, act after act (§5). Its depth is how many bits of it
the cycle holds. On the series' model that depth is what the ratio's own movement gives, as on one stream. So the
cycle holds the ratio deeper than either stream read against a fixed unit, as far as the two move together: by 1.0 to
1.7 bits with a part shared ten times their own. At Jena, read every 10 to 80 minutes, the relative humidity, which is
the ratio of two vapour pressures, is held deeper than the saturation pressure by less than a tenth of a bit, and
shallower than the actual vapour pressure, which moves slowly by itself, while the ratio carries the temperature's
daily swing. It is also held 0.14 to 0.29 of a bit short of what its own movement gives, which the two pressures are
not, because its pace differs with where it stands, quicker in dry air than in humid, which the law written so bears
out at 10 to 40 minutes and not at 80 (`runs/nts/nts.py`, `nts2.py`; `plans/nts-plan.md`, run 7).

**More than two.** Three members make a relation space of three: relation a, relation b and relation c, its **members**
(R1823), and every way the three can stand, given at once (R1721). In its own frame it is the triangle,

  a + b + c = 1,

as two are the chord. A place with more of a is a place with less of b and c together; nothing is added or taken away.
(That is every way the three stand as amounts, none negative. Counting the side of home each stands on there are four
such triangles, and it takes all four for K places alike; §2, "Which side each stands on", R1827.) A place in it takes
two ratios to say: of the three pairs' ratios one is the product of the other two, (b/a)(c/b) = c/a. Each two of the
three are a pair with its own nexus, the lines a = b, b = c and a = c, which meet at a = b = c. The even measure is the
two-dimensional Cauchy, on the triangle db dc/(a² + b² + c²)^(3/2): each pair's nexus halves it, and the near field,
where a is the greatest, is a third (R220, R221). With n other members each pair's nexus halves the weight still, and
the near field is 1/(n + 1) (R225). One against the other two is not a pair of that kind: no place is both its nexus and
its median (a greater than b + c holds 0.21635 of the weight). Two members alone have both a composition of one place
with another (§2) and a handover, the step that lays the place a write keeps over the whole again, that leaves the
stage, the weight a read presents, as it was (§5). So a cycle by the handover is two members'. Each step of the first
page's cycle, a step of home, goes along one read, and a read is between two members, however many the relation space
has (§5). Drawn as directions they are the same three (§10). How many members a relation space has, and so its freedoms,
its weight and its total, belongs to the shape held whole (§2; R1732, R1769).

## 2. The weight on a relation space

The section begins from the one relation a read is, and then says what is put in to give it a weight. It goes in four
parts: the one relation, its thumb and its weight, with what is plain of the weight (the nexus its median, and the two
facts met there; no mean; its total; its charts; and what comparing is); where the weight comes from, and what each part
of the two things the first page puts in does there; the one function's two uses; and what more members add, which is
the shape held whole and nothing to a read.

**One relation.** A read is a home and what lies across from it, one relation, however many facings there are (R1764).
It has nothing else (R1817). Read from home toward any one place across, it is the same Cauchy with its middle at 1,
whether there are two facings or twenty (checked in `runs/closing-thumb/check.py`; for any pair in MEM, below). So no
one read can tell how many there are, and what is said of a and b here is said of every read. Which member is home comes
with the orientation, which is §5's (R1744, R1770, R1771), and never from relation space, which prefers none. Many
reads, from one home or from several, may tell the number when they are kept together. Those are **kept reads**, and the
number is theirs to say and not a read's (R1823).

So a facing is bookkeeping. Kept reads tell how many there are, and no read has it (R1817, R1807). The count and what
it totals are the shape's, held whole (R1769), and how the facings are packaged is in the key. Nor is it one write's,
since a write keeps one slot and says nothing of a count. The total follows from the count, and where π is in it, it
is declared (R1639). Any assembly of facings, however many and however packaged, is one relation to a read: from a
member or a package as home, toward any place across, its K slots are even and its quantization loss is the same at
every K, for two facings or twenty (`runs/facings-write/check.py`). The parts and their count are not hard to see in a
read; they are not in it. Kept reads tell the count: with home's own direction counted, m of them from one home name
min(m + 1, n) directions, none fixed by the others, so n facings are told by the first read that those already kept
fix, after at least n reads, and only as finely as the reads' loss allows, the gap that marks n closing as K falls and
as n grows, so that K must grow as √n to tell it at a set level, which is the comparer's (§4, "The loss and the count
of facings"; R1808). How they are packaged no kept reads tell, since that changes only which directions are named, and
it is in the key kept with them (§11, "What no record tells"). In a classical word, one read is Student's t with one
degree of freedom, the Cauchy, whatever the number of facings, and home against every place across, totalled and taken
√(n − 1) times, is the t with n − 1: the count is the total's degrees of freedom and no read's. A paint carries a
trace of it only where its parts are not Gaussian, and the trace fades as parts are added; a Gaussian paint with its
members unequal moves only the thumb. The arithmetic is classical (a ratio of two components under spherical symmetry
is the Cauchy in any dimension, and one component against all the rest the t with n − 1; Cacoullos 2014), and so is
the wall, met from outside as an indeterminacy of methods that try to get the parts back from a mix: factor analysis's
rotation, ICA's Gaussian sources (Comon 1994), and the theorem that disentangling needs assumptions put in (Locatello
et al. 2019). Placing the wall in the read itself, with the count sorted to kept reads and the parts to the paint, was
not found on a thin search of its own (`plans/facings-search.md`): new as a framing on that search (R1806). It gives
no number (R1698).

**Its thumb is 1.** One of a counts as one of b, because nothing in the relation could say otherwise (R1761, R1817). a
and b have no size, so there is no unit in which one of a could count as two of b. And neither is preferred (§5, "The
pair"): name a as b and b as a and the relation space is the same, while a thumb of t has become 1/t, and the one thumb
that is its own inverse is 1. This rests on neither being preferred, which is partly true by definition and comes out
where a third is possible and a write's K places lie on every read (R1830, R1955), and not on facings, which belong to
kept reads: a read's unit could not come from there. Amounts are what move the thumb: put loads on a and b and it goes
to where they are level (§5a). So the thumb at 1 is the stage's, and what moves it is laid on a and b, which is the
paint; the scale a classical Cauchy has to have fitted is the paint's. What is fixed is a ratio. As a length the thumb
stays free, and no direction sees it.

*Closing agrees* (R1760). A quarter turn that takes a to t b, and b to −a/t, comes back to the start in four whatever t
is, so a pair's closing does not say what its thumb is. Three pairs' closing does say something. Give a and b, b and c,
c and a a thumb each and go round from a to b to c to a: a comes back as the product of the three thumbs, and unless
that is 1 it comes back different every time and the turns never close. So two of the thumbs fix the third, which is
§1's rule for ratios said of thumbs; and if the three are one thumb, t³ = 1 and so t = 1, and the three pairs' nexuses
meet at a = b = c. Thumbs of 1.01 each do not close. Closing alone does not make it 1, since 2, 3 and 1/6 close too, the
same relation space with each member told in a unit of its own; that none has a unit is the relation's, as above. Put
the three pairs along the sides of a triangle, each a scale level at its own thumb. The lines from the corners through
the level places meet in one place just where the product is 1 (Ceva's theorem), which is where one set of three piles
keeps all three scales level. `round-three.html` shows it: with a pivot each, two of them tell the third; with one for
all three, the lines meet only when it is in the middle. Why thumb 1 gives four exact points is in §6a (R1785), and
which thumbs give any others in §15b (R1787). Checked in fractions (`plans/closing-thumb.md`,
`runs/closing-thumb/check.py`).

**The weight.** A read presents the ways a and b can stand weighted by one law. In the ratio s = b/a it is

  1/(1 + s²) per unit of s,

the **density**, with no constant in front (earlier pages and quoted rulings call it the heat); on the chord, with s =
b/a and a = 1/(1 + s), the same weight is

  da/(a² + b²),

1 at either end and 2 at the nexus. The two are one weight in two charts, carried by the chain rule (R1619). It is the
Cauchy law: in the series' word, the **stage**, the same whatever stuff a and b are made of and whatever is painted on
it (R1560, R1636, R1693). What is laid on the stage, the paint and whatever happens to it, is the **play**.

**The nexus is the stage's median.** The nexus is there before any weight (§1). A median is where half of a weight lies
on each side, and it needs the weight. Under the density the two are one place: the exchange carries the weight below
the nexus onto the weight above it, so half the weight lies on each side of s = 1, with no total taken; the halves are
equal because the exchange swaps them. So it is for every weight the exchange keeps whose whole is finite, not the
Cauchy alone, whatever stuff a and b are, and every read's thumb, laid from home, ends there (R1822). "Median" with no
owner named is the paint's: where half of what arrives falls on each side, the play's, which need not be the nexus
(R1718).

The nexus is not the place of greatest density (R1752). That a and b are equal is known with no density laid and with no
idea of what the paint is. Where the density is greatest depends on the chart: at home per unit of the ratio, at the
nexus per unit of the chord, nowhere in the angle's chart, where it is flat.

**Two facts at one place.** What the nexus does, here and in the sections to come, follows from two facts. It is where
a and b are *equal*, the place that swapping the names leaves where it is (§1). And it is *half way*, by weight, from
home to what lies across. The first asks for no read, no weight and no K, and from it come the balance that is level
there (§5a) and, with any weight that the exchange keeps and whose whole is finite, the median above. The second is a
read's, and from it come the one edge of a K = 2 read, the end of the thumb (§3), the place the handover lays on an
end of the next read (§5) and the eighth turn (§15b).

For a pair the two are at one place, and the reason is that neither a nor b is preferred. Count one of a as two of b and
they part: half way is then at s = 2, and swapping the names still leaves s = 1. So which way a balance tips, and which
place a write at K = 2 keeps, are one bit for as long as neither name is preferred. With three members the two facts
part whatever is preferred ("The nexus with three", below). Exact, and every piece is classical
(`runs/nexus-facts/check.py`; the nexus's jobs side by side, and what each follows from, in `plans/nexus-facts.md`).

**There is no mean.** The density falls off as 1/s² toward the horizon, too slowly for the ratio to have an average: the
integral of s against the density grows without bound. A mean needs a finite first moment, and the Cauchy has none
(Poisson 1824). The median is the statistic of the density a read presents; the mean, where one is wanted, is carried,
and needs a total (§6). The sample median estimates the Cauchy's centre with asymptotic efficiency 8/π² (classical).

So a paint that falls by this law is not settled by averaging. With both sides of home counted, and no mark told by the
ones before, the average of any number of marks falls just as one mark does, while their median closes in on home. Cut
the line at L thumbs on each side and there is an average. But the average of how far out they are is then about (2/π)
ln L, so it says where the line was cut, while their median goes to one thumb, the nexus, as the cut goes out. Cut
nearer than about 3.4 thumbs, the average of the marks is the better of the two at finding home. All of this is
classical (`runs/no-mean/check.py`). `spinner.html` shows it, with a spinner one thumb from a straight wall.

**The total is a completion.** On the chord the weight integrated from all a to all b,

  ∫₀¹ da/(a² + b²),

is a proper integral: both ends are reached, a = 0 is an ordinary end of the chord, and no infinity is declared. Its
value is the one number that does not depend on the chart, 1.5707963…, which the angle's chart names π/2. Writing the
decimals does not remove π: evaluating the total is a completion, by a limit or a transcendental call. So it is the
total that brings π in, and nothing else does (R1633, R1639). Declaring B = A is one way to have a total: the 1 is then
a length, and π/2 is the length of the quarter arc (§1, "π, the sum of the weights"; R1960, R1964). Summing the weight
along the chord, as here, is another, and declares no length. Either way the summing is physical space's and never the
read's (R1957). The π in the quantization loss of K places is this one, a place being the total over K. Relation space's
density, its ratios and the composition of ratios, with the nexus that comes with home ("Where the weight comes from",
below), stay rational. The total has two routes and one number: integrated on the chord, each point a fraction, float64
rounding is reached at 20 Gauss–Legendre points (12 when split at the nexus), exact Simpson error falling as m⁻⁶; by the
round trip through a hemisphere's arc it is still off by 1.4 parts in a hundred at 40 points, falling about as 1/n (SWD
run 1). The result does not change, only the route. A pair's relation space, whole, totals this one number, whatever the
two things are and whatever it points at (R1728).

**Charts.** The same weight in other coordinates: per unit of s it is 1/(1 + s²), steepest descent at s = 1/√3; per unit
of ln s, which is the log-odds of b's share, it is the hyperbolic secant, greatest at the nexus, and Jeffreys's prior,
1/√(x(1 − x)) on a share x, is the same curve twice as wide (R1643); in the angle's chart, which the dual vantage uses,
it is even all along, and every coordinate is then an inverse-trigonometric function of the ratio, every nonzero
fraction's coordinate transcendental (Lindemann–Weierstrass; home the one exception), a rational multiple of π only at s
= 0 and s = 1 (Niven). The rational charts pay π once, at a declared total; the angle's chart pays a transcendental in
the coordinate at every fraction but home (R1619). Geometry's charts are Part II's.

**On shares the density is mild.** Per unit of b's share x the density is 1/(a² + b²): 1 at both ends and 2 at the
nexus, so K slots of equal weight laid on the chord differ in width by at most 2 to 1: by 1.67 to 1 at K = 8 and 1.82 to
1 at K = 16, nearing 2. That is with the thumb at 1. Laid with one member's length r times the other's, r at least 1,
they near 1 + r² to 1, so they are most alike where neither is preferred (`runs/shares-mild/fence.py`). What crowds the
ends is the slope, not the weight: b/a = 2ⁿ stands at the share 2ⁿ/(1 + 2ⁿ), so the doublings bunch against the ends of
any drawing in shares, each taking less room than the one before, and nearing half of it. Drawn instead on a semicircle
at r·(b² − a², 2ab)/(a² + b²), the circle's rational parametrisation (classical), equal arc is equal weight with no
angle computed: the arc from home is 2·arctan(b/a), whose step is 2·ds/(1 + s²). Laying shares evenly round a semicircle
would need cos πx at every point, the dual vantage's price. The page `relation-space.html` draws both, the hemisphere
and the chord. *A fence across a corner* (`fence-corner.html`) shows the chord as a fence lit by a lamp.

**Comparing is the ratio told from the nexus.** Any place can be home (§3), and so can the nexus. With home there, the
ratio s = b/a is (s − 1)/(1 + s), which is (b − a)/(a + b): the difference over the total, the way two amounts are most
often compared, as in the contrast of a pattern or a beam's reading (§5a). From there 3 is ½, and ⅓ is −½. So a ratio
and a comparison are one relation space, told with home at a member or with home where the members are equal. Nothing in
it is added or taken away. The total and the difference are only how the number is had from two amounts.
`up-and-down.html` shows it, by a change made one way and then the same change the other way.

It is also why the chord favours neither end. A share of b, less a half and doubled, is that same number, x, and the
density per unit of share is 2/(1 + x²): the one law again, its home at the nexus and the two members a thumb off on
either side. So "1 at both ends and 2 at the nexus" is not a second fact beside "densest at home". This holds for the
turn alone. Among the laws that recombine a and b with neither name preferred, α twice the overlap (§3, "What α is"),
a ratio told from the nexus is (s − 1)/(s + 1 + α), and that is the difference over the total only at α = 0, where a
and b are wholly different. The 2 that comes from the nexus (§15b) is here as well: told from it, (a, b) is (a + b, b
− a), with a² + b² doubled, and told so twice it is (2b, −2a), the pair again, a quarter turn back, times 2. Exact,
and classical, the Cayley transform; what is the series' is the reading (`runs/nexus-facts/check.py`).

**A read whose home is the nexus.** What lies across from it is then the nexus mirrored, where b/a is −1, and a and b
stand one thumb off, one to each side. From a, the nexus and its mirror stand one thumb off in the same way. So each two
are the nexuses of the other, and relation space prefers neither (R1894). This is the one read that prefers no name.
Write the names the other way round, and what was a home at a is called a home at b. Only the nexus and its mirror are
called as they were, and they are one read's two ends. With home at a member, home has the name in it. With home at the
nexus, all that the names change is which way round the ring runs from there, the bit that nothing in a cycle gives
(R1770, R1897). So from there kept places tell how unlike two are, and which is the more only where a way round is given
from outside. A beam's is the side it is taken from: from behind it, the heavy pan is on the other hand.

That is no cost that a home at a member escapes. Where the names are not given, an answer is one with what it turns into
when they are written the other way round. At an even K that leaves half the answers from either home, and the same
half: how unlike the two are, and whether they are of one sign. (At an odd K one more is left from a, which has a middle
place on each side of home.) From a the names run through the places, and the read has to be folded over about the nexus
to be rid of them. From the nexus they are one bit, and the rest is free of them already.

Two answers change places with the home. From a, the side of home says whether a and b are of one sign, and the one edge
of a K = 2 read says which is the greater. From the nexus the side says which is the greater, and the edge whether they
are of one sign. So what is a write's bit from a member is a side of home from the nexus. Level is an answer there, too.
From a, at an even K, the nexus is an edge, and no place says that two are level. From the nexus the place next to home
says it, the side left out, the closer the larger K. From a only an odd K has such a place, its middle one. At an even K
the places right round are the very same from both homes, and at an odd K each is cut in half by the other's edges.

The handover's s ↦ ½(s − 1/s) is the slope told from the nexus, related to itself. That is why, laid on both sides of
home, a cycle at K = 2 has home at the old nexus every time (§5, "The same on both sides of home"). In the world, two
like things joined, each pulling the other alike, have two shapes that they keep as they go, together and against each
other. Those are the nexus and its mirror, as they have to be where changing the names changes nothing (classical, the
axes of a symmetric form). It is not said that any write sets home there, nor that it is the better home. Exact
(`runs/nexus-facts/check.py`, section 10; `plans/nexus-facts.md`). `nexus-home.html` shows the same two things read from
a and from the nexus. The reading was not found on one short web search.

**How far a home is from the nexus.** Take two read–write pairs from one home, the same way round, and between them put
the two things in each other's place. The first tells s and the second 1/s. (This does not sort cleanly: the swap keeps
no place, so it is no write, and each read has its own.) From the nexus these are one slope with its sign turned, and
related together (s ⊕ t, below) they leave nothing, whatever the two things are. From any other home, h as told from a,
they leave (1 − h²)/2h, again whatever the two things are. That is the gap from the home to the nexus related to itself.
Only from the nexus and from what lies across from it, one read's two ends, do they leave nothing. So a home can be told
against *equal*, with no size known and nothing ever level. One kept place cannot tell it. It takes two, kept together,
and at K they tell it to within one place.

It is not the same as writing the names the other way round. The names take the home with them, and nothing is learnt by
changing them. Here the home stays, and the things change places. So it holds only where two things can be put in each
other's place, as two loads on a beam can. A fault that goes with one of the things, wherever that is put, is not told.
And a home a step off is not the only fault there is. Where one side counts l times, so that a name is preferred, they
leave s(l² − 1)/(l(1 + s²)) from the nexus. That is greatest where the two are level, and falls as they grow unlike. So
one pair cannot tell the two faults apart, and a second pair, less alike, can. Exact (`runs/nexus-facts/check.py`,
section 11), and old: weighers know it as Gauss's double weighing (the name from one web search, no source opened).
`nexus-home.html` changes the two over on a hanger that is true, or has either fault. The reading was not searched for.

**Four ways two parts fill a whole.** The chord, a + b = 1, is how two parts stand end to end, and it is the relation
space's own frame. Three other forms are set by other ways of standing: the arc, a² + b² = 1, for one thing's two legs
at a square, geometry's; the square, max(a, b) = 1, capped, a chart and no law's; the exchange, x · 1/x = 1, a ratio
and its inverse. How the parts stand decides the form, never the fit (R1617, R1618; FRM found all seventeen laws as
predicted). The arc is the dual vantage's drawing of the same weight (§6); the chord does not lose the Cauchy.

**What it rests on.** As far as data go the law is a premise, the even turn's, and is named as one (R1645, R1646,
R1695). Where a third is possible it comes out (argued) of what is put in for the read, the weight, which physical space
has as a count of a write's K places (R1850, R1924, R1968, below). The rest of this passage is of a pair alone. Without
an angle it can be stated as the one smooth rational weight that the exchange and the handover leave unchanged: within
the Cauchy family CBU checked that the doubling, a ratio composed with itself (s ⊕ s, below), keeps only it, and its
uniqueness over all densities is classical (Chin, Jung and Markowsky 2019; its identity checked in CBU run 2). Jaynes's
method of transformation groups is the anchor: the measure a group of undetectable changes leaves unmoved, here the
turns. The exchange and the doubling do the like for a pair, though the doubling belongs to no group, being two to one.

Two more statements of the same premise come from the handover (§5): the weight every other weight with a density is
carried to, pass by pass (OBP), and, among the laws the handover keeps, the one under which a pass yields a whole bit,
each of the 2ⁿ slots cut by the nexus and its preimages carrying 2⁻ⁿ of the weight (Parry 1964; Zdunik 1990); another
fold, the tent on the chord, gives Bayes–Laplace, the weight even in the share x, 1/(1 + s)² per unit of s, a whole bit
too, so the handover itself carries the premise (R1686). That a pass yields a whole bit is stated in a and b alone, with
no chart; the familiar maximum-entropy statement on the line (Kapur) needs a constraint that is the angle's chart in
disguise, the dual vantage's (§15).

Each moves the premise; none removes it. What is the relation space's own, needing no premise about a weight, is the
pair, the ends, the nexus and the exchange (§1); the weight is laid on them.

**Where the weight comes from.** The premise can be stated in a and b with no angle (R1686, R1887). *Relations compose
by recombining their two parts*: a′ = pa + qb, b′ = ra + ub, which moves the ratio by a fractional-linear map. A way of
composing that can be repeated and run backwards is one of three kinds (classical: the one-parameter subgroups of PSL(2,
ℝ)): adding, s ↦ s + t, which leaves unchanged the weight even in s; scaling, s ↦ ts, whose weight is 1/s; and relating,
of which the turn is s ⊕ t = (s + t)/(1 − st), whose weight is 1/(1 + s²). *The composition reaches every way of
standing, the ends included*, and leaves no ratio where it was, negative ones counted: only relating does. Adding never
moves the horizon and scaling never moves either end; the turn carries home to t and the horizon to −1/t, and s ⊕ ∞ =
−1/s is the exchange with the ratio's sign turned.

Relations that recombine a and b, and leave no ratio where it was, are the turn's kind and not the turn alone (R1887).
Two numbers are free in them. One is a scale, the thumb, at whose end the nexus sits, and it is 1 because neither a
nor b is preferred; amounts move it ("Its thumb is 1", above; §5a). The other is α, twice how far a and b are the same
stuff (§3, "What α is"), and it is 0 because all b is what lies across from all a. With both, the weight is the
Cauchy, with no constant. Leave α at 1, and the rule is (s + t + st)/(1 − st) and the weight 1/(1 + s + s²). It leaves
no ratio where it was and prefers neither name, and its horizon composed with itself is −1 and not home (exact,
`runs/section-2-cold/check.py`). What sets α at 0 is that the K steps end at what lies across, which the first page
puts in; for a pair read by itself it is the change of names, or a peak at home (§3, "A renaming in place of the
peak").

So the density is the weight of relations composed, all b lying across from all a. From here on ⊕ is the turn's, and to
relate two ratios is to compose them by it. The handover of §5 is a relation composed with itself, s ⊕ s. The angle, the
circle and π are a drawing of this composition at B = A (§6). The three kinds and their weights are classical; the
derivation in a and b, begun from the thumb, is the series' (`plans/cauchy-own-terms.md`).

**What a negative ratio is.** Relating two ratios can go past the horizon. With 2 and 1 the pairs compose to (1, 2)(1,
1) = (−1, 3), a ratio of −3, though a and b are never negative (§1). The −3 is not a way a and b can stand. It says that
the turn went past all b, and by how much. On the ring, where past the horizon is home again (§5), the place is read
back by taking one quarter turn off: (−1, 3) becomes (3, 1), the ratio 1/3. The rule is t ↦ −1/t. So 2 ⊕ 1 is the place
1/3 and one crossing of the join, and the crossing happens exactly when the two ratios multiply to 1 or more. The
density is the same after reading back, and it makes no difference whether ratios are read back at each step or at the
end (exact on 7,056 pairs of ratios; `runs/linear-premise/negative.py`).

The sign is used in two other ways. Where slots are laid on both sides of home (§5), a negative ratio is a place on the
other side and is not read back. With three members a negative part is that too, and there it cannot be read back
("Which side each stands on", below; R1827). And in §6a the sign is the relation's, (a, b) against (−a, −b): both have
one ratio, so no ratio shows it, and it is the record's (R1798). Each passage says which it means; the next keeps the
sign as composing gives it, and then reads it back.

**What the composition leaves: a pair.** Hold a ratio as the pair (a, b); composing is (a, b)(c, d) = (ac − bd, ad +
bc), with no division, so the ends compose like any other way of standing. Then the horizon composed with itself is
home: (0, 1)(0, 1) = (−1, 0), ∞ ⊕ ∞ = 0. So a relation composed with itself cannot tell s from s ⊕ ∞: both land on s ⊕
s. No third does, since s ⊕ s = t ⊕ t only when s ⊖ t is home or the horizon. What the handover cannot tell apart is a
pair, and the pair is the relation space's own two ends (§5). In it the two are s and 1/s, the far one with its sign
turned; the edge between them is the nexus; and which of the two it was is the sign of a − b, the slot a write at K = 2
keeps (§3).

Read back on the ring, where the two ends are one place, the two are s and s ⊕ 1, a nexus apart: 1/2 and 3 both land on
4/3. It is another pair, a nexus apart and not a horizon apart, and the same bit, which side of the nexus. (With the
sign kept 1/2 goes with −2, and −2 read back is 1/2 itself.) With the which kept, nothing is lost: s ↦ (which, s ⊕ s) is
one to one. No weight, total or π is used in any of this.

Adding and scaling leave nothing: 2s and, on ratios, s² are one to one, and neither has a far end that composes with
itself to home. For a composition that can be repeated and run backwards these are one fact said four ways, negative
ratios counted, but for scaling, which never crosses 0 or the horizon, one side alone (classical: such a composition
is a line or a circle): it reaches every way of standing and leaves none where it was; its weight's total, taken right
round, is finite; some way of standing other than home, composed with itself, is home; composed with itself it is two
to one. So a pair is left exactly where that total is finite, and what gives the density gives the pair. A finite
total from home to the horizon is not enough: two buckets have one, and composed with themselves they are one to one
and leave no pair (exact).

The weight says what becomes of the pair. Under the density f, with T the handover, each of the two ratios that land on
T(s) carries exactly half of what stands there, f(s)/|T′(s)| = f(T(s))/2, a rational identity: the stage is the same
after, and which of the two is fair and independent of what remains (§5, §15). Under another weight the exchange keeps,
the first which is fair and the stage is changed; under one it does not keep, the which leans, at some places if not
over all. So the stage carries no mark of which and cannot give it back: it is kept apart from the stage or it is gone,
and kept, it is the slot a cycle keeps (§4). Which of the two is kept, and that anything keeps it, are not the
composition's. The weight forces no write; the composition whose weight it is leaves the pair a write keeps one of. The
identities were checked in exact fractions on 1,960 ratios held as pairs (`plans/far-end-twice.md`). Each fact is
classical: the circle's members of finite order, the squaring map's degree, the doubling's fair digits, had under one
law only (Parry 1964). The statement in a and b, the bit's two values as the relation space's two ends, from the
density's own premises, is the series', and was not searched for.

**What each premise gives.** The premises do separate work, the first that relations recombine their two parts, the
second that composing leaves no ratio where it was, and a composition that keeps the second without the first shows
which gives what. The lemniscate's weight, dr/√(1 − r⁴) on r from 0 to 1, composes: r ⊕ t = (r√(1 − t⁴) + t√(1 −
r⁴))/(1 + r²t²). Its total is finite, 1.311029, and its far end composed with itself is home. So it leaves a pair as
the turn does: the pair is the second premise's, any composition's that leaves no place where it was. But its law is
no recombination of two parts; it has roots in it. Here r is a height, and the ratio is that height over the one
across from it, √((1 − r²)/(1 + r²)). In the ratio 1/2 composed with itself is 4√41/15, where the turn's is 4/3, and
no fraction between the ends has a fraction for its double: it would need p⁴ + 6p²q² + q⁴ a square, and then two
fourth powers whose sum is twice a square, which happens only when the two are alike (classical). Its nexus is at the
ratio 1 as the turn's is, and as that of every weight the exchange keeps.

What the first premise gives is what a count can name: fractions that compose to fractions, and the prime ratios (§15b).
The nexus at 1, and so the K = 2 read exact (§3), is the exchange's and both have it. A law that is a ratio of
polynomials is (s + t + αst)/(1 + βst), a recombination of the two parts, and it is adding, scaling or relating as α² +
4β is zero, above zero or below it; only when it is below is there no ratio that composing leaves where it was. Negative
ratios have to be counted here. With α = 2 and β = −1, b gains what a loses: that law reaches both ends and leaves only
the ratio −1 where it was, which is no way a and b can stand, and it leaves no pair. What rules it out among a and b
themselves is that its density has no peak (§3, "The read by itself").

The pair, then, is not the Cauchy's alone, and neither is the pair together with the fractions: at α = 1 ("Where the
weight comes from", above) 1/2 and −5/4 both land on 5/3. With the thumb at 1, what is the Cauchy's alone is the two of
them and that the pair is the relation space's own two ends. Each piece is classical (Fagnano 1718; Euler; Abel 1827;
Fermat; Coleman and McGuinness 1991 for the ratio law's form and its three kinds, cited and not worked). Setting the
lemniscate beside the premises is the series': the circle and the lemniscate are often set side by side (Eisenstein 1845
does it for reciprocity), and a search found the contrast nowhere tied to the Cauchy's weight or to the pair
(`plans/calibrated-capacity.md` §7, §8).

**What the first premise comes out of.** Two members by themselves do not force it: any increasing map that keeps the
exchange gives a composition that reaches both ends, the lemniscate's among them. With three it comes out of two
conditions (R1741). *Any place can be home, and any place across*: turns carry any home and any across to any other,
and so reads to reads. *A read is every mixture, in shares, of its home and what lies across, whatever the home.* From
a member this is what a read already is, the ratio of the other two kept and the home's share run from all to none (§5,
"The pair"); any place can be home, so the rule is the same from every home. Reads are then straight in the shares and
turns carry straight to straight, which only a linear recombination does (the fundamental theorem of projective
geometry); and with the members alike and a quarter turn apart (§5) the pair's weight is the Cauchy.

Asked of the three members' homes alone, the second condition leaves a number open. Reads from three homes must meet in
the same places, and that rules out the lemniscate and Bayes–Laplace (they miss by up to 0.111 and 0.139) but holds for
every power s^k of a ratio. One home off the members, the nexus for instance, leaves k = 1. The powers are names for
one stage and not rival weights: the places, the turns, the weight on the places and the K slots are the same under
each, and the Cauchy in s is Jeffreys's weight in s². What differs is what adding ratios does. At k = 1 two places
added lie on the read between them. At k = ½ ratios add as lots pooled, and the pooled lot lies off that read; a and b
are not two lots of the same stuff (§1).

*And so for a pair* (R1742). A pair is the same pair whether or not a third member stands beside it: what composes b/a
with c absent is what composes it with c there. With c there the rule is linear, and the turn about c moves b/a alike
at every share of c; so it is linear with c absent. The lemniscate's pair fails this: it can stand by itself and never
as one of three. A single vantage then need not have three members, and of itself it does not. In space a faced
hemisphere has a ring of directions across it, which is three members, but the space is what puts them there: a vantage
of two members with the lemniscate's rule has a home, a horizon, no size, the exchange with the nexus its median, and K
equal slots closed into a ring (its K = 8 edges 0.168, 0.365, 0.624, 1, … against the Cauchy's 0.199, 0.414, 0.668, 1,
…). That a third could stand there is said of the relation space and not of the thing: a swing's height and rate have
none. The sameness is near what §1 says already, one relation space whatever it is made of (R1692, R1693).

It is also what one would expect if how many there are is only bookkeeping (§2, "One relation"; R1817): a count got from
kept reads changes nothing in the pair. That is a reading, and the premise stays put in. And there is a cost to say
plainly. The argument that gives the linear rule needs a third to be possible, though no read ever holds one. So here
something said of a read leans on what only kept reads can count, and a pair with no third possible does not get the
rule this way.

*What a third gives a pair to do.* With three members ratios are added and multiplied by reads crossing, nothing added
by hand and no crossing outside the relation space (checked on 500 pairs of fractions); the nexus's ratio added to
itself gives 1, 2, 3, 4, 5. Two members have nothing to cross, so a pair alone takes its ratios' names from outside.
Classically this is von Staudt's algebra of throws (1857), and the pattern is Desargues's theorem's: a plane need not
have it, and a plane that lies in a space does.

This moves the premise and does not remove it. The first condition is the sphere's turns said without the word, and the
second is the linear rule in a small form, said of two places and not of how a and b recombine; and for a pair the
premise is its sameness. K plays no part. Checked in symbols, in whole numbers and to 30 digits or more
(`plans/linear-premise.md`). The pieces are classical (the theorem above, from the plane up; Ceva's theorem on the
sphere and Cauchy's functional equation for the powers; the surface with free mobility; Salzmann 1975).

**What the two things put in do.** The first page puts in two things for the read: a third is possible, and each read
has K places of its own. Whose they are is physical space's: a read is done from physical space, and a write lays them
(R1955, R1956, R1957; Tom: "let's keep with the theme that any decisions are made in physical space."). Physical space
does not set K, which would take knowing the Cauchy. It knows only its own situation, the distortion now against what it
can absorb, and K comes out of that; the noise hypothesis held the fisheye against the noise taken as a share or as an
amount, and it failed as worded and is retired (§4, "The noise hypothesis, retired"; R1958, R1876, R1940, R1945; Tom:
"it's unlikely the physical space sets k. that would require knowing what cauchy is."). The arithmetic of this section
is the same whoever lays them, and its "a read has its K places", here and below, is said as the first page says it,
which is left as it was. The passages from here to "Why these things are worth putting in" ask what is then left to
choose about the relation space, and what each part of the two does; the ones after that, why they are put in. What is
left is K (argued). Any place can be carried to any other, crossing names the ratios, the moves are turns and the
density is the Cauchy: call that the ordinary relation space (in standard words, the real projective plane with its
rotations). First come the two things that have to be said of a third, then what the K places give, then what comes out
with it, and last what is left when less is put in.

The places of three members are a surface in one piece with no edge, which comes out ("One number"). A *step* is a
read's own move, and a *move* is of the whole, takes reads to reads and makes no jump. Where the steps are said to take
something along, so does any move made of them, and no stretch is made of such steps, though a stretch takes reads to
reads too. Some passages ask K places of every read, and some only of the reads between a, b and c; each says which. An
*argued* result is an argument on paper, resting on named theorems, read for a break by a second Claude, any gap found
since mended, and by no mathematician. An *exact* one is checked in fractions or symbols by the script named. The pieces
are classical throughout; where no search is spoken of, whether they had been put to this use was not searched for.

*One number* (R1837). The first thing put in also says that one number, b/a, tells how a and b stand, with all a and
all b among its values. So a read is a line of places in one piece. This has to be said. There is another relation
space, in which it takes two numbers, how much of b there is to a, and a place on a ring besides (in standard words,
the plane over the complex numbers). There too any two places have one read between them, any two reads cross in one
place, and on every read one move takes each home to what lies across and back (exact). But a read there is like the
surface of a ball. Its places are no ring, and home does not cut it in two, so there is no side to count.

With one number to a read, that the places of three members are a surface is not one more thing put in. What it takes
is that reads join and cross without a jump: where two cross, any two near them still cross, and near by. Take two
reads that cross at a place, and pick another place on each, p and q. Every place near the crossing is where a read
out of p and a read out of q cross. The read out of p is told by where it meets the second read, and the read out of q
by where it meets the first. So two numbers tell the places near any one, with no place left at an edge, and the reads
out of one home join the whole in one piece. Were there a fourth member, reads near two that cross could pass each
other by, as lines in space do; so it is in how reads cross that the three members are said to be all (R1844). This is
classical. A relation space with reads that cross so is a *stable plane* in standard words, and near any place its
places are those of two reads side by side, one number from each (Löwen 1983, p. 109, stated there as known, for places
locally compact; the argument here does not take that beforehand). The rooms made by reads out of two places are in
Salzmann (1969, 1.3). That the clause on crossing is what keeps out the lines of space is said by Löwen (2023, §2).

Nor is it one more thing put in that a read closes into a ring. On an open line of places a move that brings every
place home, after however many goes, does so by the second, and it leaves some place where it was. So K steps to
another place and K more home close the read. And a read that closes meets every other, so any two reads cross. This
is a lemma of Salzmann's (1969, 1.9), with nothing said of the ratios: the reads through any place make a ring, those
of them that meet the closed read are all of that ring, and so none misses it. It needs the same of how reads join and
cross.

K of 2 or more goes part of the way to the one number. A ball's surface has no such steps: a change without a jump that
leaves no place where it was turns the surface inside out, in kind, so done twice it does not, and leaves some place
where it was. That place is home after two goes and not after 2K (classical: Lefschetz's count of the places kept). The
same count rules out four numbers and eight. And where finitely many numbers tell the places, the places of a read are
told by 1, 2, 4 or 8 of them and no other (Löwen 1983, Theorem 1). So one is left, but only for reads already taken to
close up and to need finitely many numbers. Something has to be put in either way, and the one number is the plainest.

The amplitudes of quantum mechanics are the known case of two numbers. The whole of how two of them stand has a phase
in it besides their sizes, and is not a relation space of this kind ("Why one number should tell it", below). Hold the
phase and it is a ring, one number with its K places; so a spin's a and b stand on many rings, and the sizes alone do
not say which (§13; R1839). Checked on random places (`plans/clauses.md`, `runs/clauses/check.py`).

*One read between any two* (R1840). This says two things. That there is never more than one is needed for a, b and c
each to lie across from the others: on a ball with opposite places told apart, two opposite places have endlessly many
reads between them. That there is always at least one has to be put in too. Take a ring of rings (in standard words, a
torus), and let its reads be the rings in three directions only: along the one, along the other, and along both at
once. Every read is a ring told by one number and has its K places for every K, each step a shift of the whole. No two
places have more than one read. A third is possible, a, b and c can each lie across from the others, and no place or
member is preferred. But from a home only three reads go out, and most places have none with it. What lies across from
a home is three places and not a read, two reads in one direction never cross, and there is no mixture and no Cauchy
(exact).

It is enough to say it of near places. Let every place have some room round it in which any two places have a read
between them, and let no two places anywhere have more than one. The argument, in short. The K places close every read
into a ring. Then the places a home is joined to leave no edge out, since the places on the reads that go out from it
include all their limits. And each of them has room round it that is joined as well. Take some other place near the
joined one: a read out of the home and a read out of that place are each told by one number, the two cross in one place,
and such pairs of numbers fill the room. The places are in one piece, so all of them are joined to the home. That reads
close is needed: a flat stage with a bite taken out of it has open reads, and places either side of the bite with none
between them. It is a clause made smaller and not one saved, so the first page keeps its plain words. Argued; two web
searches did not find it stated (`plans/near-places.md`, `runs/near-places/check.py`).

*Crossing names the ratios* (R1829). That reads crossing name the ratios need not be put in. Not every continuous
plane of reads is of that kind, but by a theorem of Salzmann's (1962, 4.3) one is, if its moves carry any place to
any other. So it has to be shown, with no use of the ratios, that they do. This passage shows it, and so do "The K
places in place of the clause" and "What the even count is for", each from something different put in. Here the K
steps are asked of two reads only, those about c and about a, for one K of 2 or more. It is put in besides that on
each read every place has another across from it, each across from the other, which changes without a jump and which a
move carries along. So every read closes and any two cross ("One place across", below).

The argument, in short. A *reflection* is a move that done twice changes nothing; it keeps one place, its centre, and
every place of one read, its axis (not the axis a closure turns about, R1738). 2K steps about c are a reflection with
c its centre, and what lies across from c is its axis. The steps carry c to endlessly many places, each the centre of
such a reflection, and these pile up somewhere. That by itself gives no small move: at the edge of a plane bent like a
saddle a centre runs into its own axis, and endlessly many reflections leave none. Here it cannot, since a place would
then be across from itself. So there are moves as small as one likes, and they carry c everywhere near it, then
everywhere.

The moves, with all they come near, are then the turns and no others. One of a counts as one of b without its being
said that naming a as b changes nothing. Argued, with no script (`plans/crossing-source.md`). The steps from the
places near to every place were not found stated, on a thin search (six web searches). Not shown: whether steps on two
reads alone would do with nothing said of what lies across.

*The K places in place of the clause* (R1830). That each place has one across is a clause of its own in the last
passage. On every read looked at so far it came to the same as K places holding the read whole, so it goes into the K
places, which are said of every read: *on each read, one move takes every place to the next; from any home K steps
come to another place, and K more come home; and the steps take what lies across on one read to what lies across on
the read it goes to.* What lies across is then where the K places end. That it is one place, never the home itself,
and that each is across from the other are said in that. That it changes without a jump from read to read comes out.
This is what the first page puts in, and the rest of the ordinary relation space comes out of it.

The argument, in short. Reads close, so any two cross. Going once round a read, K steps and K more, leaves each of its
places and is still a move of the whole, with that read as its axis and a centre off it. It is not the identity: were
it, K steps would be an involution moving every place of the read, and in a compact plane of two dimensions an
involution is a reflection, whose axis meets the read in a place it keeps (`papers/k-note-long.tex`, F2). So it is a
move other than the identity that keeps that read, and that it is a reflection follows once it undoes itself, which is
shown next. If going round twice still changed something, it would draw the other places all toward the centre or all
toward the axis. But on a read through the centre the move leaves two places where they were, the centre and its place
on the axis. That read's own K steps change the two over and yet leave the move as it was, so it would have to draw both
ways. So each read has one centre, and what lies across from that centre is that read. Take two reads through any place.
The read through their two centres has a centre of its own, and it has to lie on both, so it is the place begun with. So
every place is a centre, and what lies across from it, over all reads, is one read. From there a count does the rest.
Two reflections near each other are carried to one another by a small move, so small moves sort the places into lots
that can be counted off. A lot cannot be one place, since there would then be one on every read through it, too many to
count. Nor can it be a line of places, since it would have to lie on two reads at once. So each lot has room round it,
and there is only one: every place can be carried to every other. By Salzmann's theorem crossing then names the ratios,
and the moves are all the turns.

*That no member is preferred comes out too.* Name a, b and c so that each lies across from the others, as a home and
where its K steps end are. Three such always exist, any three such are alike, and turns carry them to one another in
any order. Members at other angles need not be alike, and where they are, as at 60 degrees, they are not across from
each other. So the naming has to be said.

So the read rests on two things, a possible third and the K places. The cost is this. The K places are asked of every
read and not only of those between members, which the twisted band shows is needed (below). That they end at a place
which has the home as its own end is put in and no longer comes out. And the choice of K stays the thing's. For a pair
alone the K places give only the change of names, and mixture is the third's ("Which pairs a third could join", below).
Argued. That a plane where every read is the axis of a move is the ordinary one is a theorem of Salzmann's (1962, 5.5,
said there of centres), so for the ordinary relation space the argument could stop where each read is shown to be an
axis; the step from the K places to that was not found stated in two web searches. Planes other than the ordinary one
can have what lies across be a read for every home, so that by itself would not do (`plans/k-for-across.md`,
`plans/salzmann-1962.md`, `papers/k-note-long.pdf` in standard terms, `runs/k-for-across/check.py`).

*What the even count is for* (R1841). K steps to what lies across and K more home make 2K places right round. Where a
third is possible the stage does not need the count to be even. Let every write lay a count of places of its own, 3 or
more, odd or even, with one move taking each place to the next and moves carrying the places laid on a read along. The
relation space is then the ordinary one, the weight is the Cauchy, and every home has one place across from it on every
read. The moves are turns: all of them where the counts have a common part of 2 or more, as counts of 2K have. Otherwise
they come as near as you like to all, and whether they are all is not shown. With an odd count no step from home lands
on the place across: it lies half way between two of the read's own. With three places right round, a step takes a to b,
b to b − a, and that home; between a and b the law is 1/(1 + s + s²), which is the Cauchy named by two places that do
not lie across from each other, and across from a is −2, half way between b and b − a (exact).

So what the even count gives is that the place across is one of the read's own places. That is what lets a write on the
read leave a bit, at K = 2 the half next to home or the half next to what lies across, and what makes K, half the count,
a whole number. For a pair with no third the even count is still needed: with an odd one nothing lies across, and any
rule its steps keep will do.

The argument, in short, sorts the reads into lots as the last one sorts places. No lot is one read, since every read
through some place would then be left where it was, too many to count. No lot is a line of reads: the step of one of
them, taken twice, would keep all the rest, and it keeps no read but its own. So any read can be carried to any other.
Moves that stretch a read are shut out, since a stretch keeps two of its places, and steps of 3 or more keep no set of
one or two. This covers every count but 2, which the last argument covers; for 2 on some reads and odd counts on others
there is only the next. Argued; one web search did not find it stated (`plans/odd-count.md`, `runs/odd-count/check.py`).

*What carrying the places along is for* (R1842). That the steps take what lies across along with the reads is put in
too. Where a third is possible it is not needed for crossing to name the ratios. It is enough that reads close, as a
finite count of places makes them, and that every read has a move which keeps it and leaves none of its places where
it was. That gives the ordinary relation space but for its turns and its weight, and the moves carry any place as near
as you like to any other. (Where no count is, the closing has to be said: on an open read a slide leaves no place
where it was.)

What the carrying gives, with a finite count, 2 or more, is that the moves are turns, and then that the weight, a
count of places, is the Cauchy. Without it the moves could be every move there is that takes reads to reads. The
places could then be chosen read by read in any way at all, what lies across from a home need not be a read, and
nothing picks a weight. So the ratios do not rest on the carrying, and the Cauchy does.

The argument, in short. A read's move keeps no read but that one, so there are more moves than can be counted off, and
small ones among them. The small moves together keep no place, since each read through it would have a second kept
place, by its own move, and so be kept, and in the end every place would be. Nor do they keep a read. So at least
three numbers are free in them, and the planes with so many are all on a list (Salzmann). Beside the ordinary one, one
family on it has no place and no read kept by all its moves. Its reads bend where they cross a ring, and a move keeps
the ring. So the move of a read that crosses the ring takes the piece inside to itself, and leaves some place of it
where it was. That family is out. This is the shortest of the arguments, and it asks neither a count nor the carrying.
It leans on the list, which is long work by others and was read only as two later surveys give it; the ones before it
do not use the list, but they need the carrying. Argued; a few web searches did not find it stated
(`papers/k-note.pdf`, two pages in standard terms for a specialist; `plans/odd-count.md`).

*One clause for the weight* (R1850, R1924). The Cauchy rests on the carrying, and on what weight means (next passage).
Go twice through the K steps of a read, and that is a reflection, which on any read through its centre keeps two
places, the centre and what lies across from it. Take two such on one read. If what lies across was taken along, the
two pairs always part each other, and together the reflections make a turn (exact, 3,862 tried). If it was chosen read
by read, they need not, and together they can make a stretch, 2,541 times in 3,870. A stretch draws all the places but
one toward another, so no weight spread over the read is kept by it. So without the clause there need be no weight to
have. With it the steps make all the turns, and a weight that every turn keeps is the even one, 1/(1 + s²), alone
(classical). One K is enough for that, where a third is possible; a pair alone, with one K and no cycle, has more (the
first page's table) (`runs/carrying/check.py`).

*The weight is a count* (R1924, R1968). The weight is the read's, the density presented; a count is how physical space
has it, and the K places counted are a write's (R1968). They are had with no weight, by the steps alone. Call the share
of them that lie in a stretch its count. As K grows it settles on one number, whichever K's are taken, and that is the
stretch's weight. The reason uses no weight. Take the places at K, at M and at KM. Each place of K holds M of the places
at KM, since the steps are the same steps gone M times. A stretch from home holds whole places of K and part of one more
at most, so its counts at K and at M differ by less than 1/K + 1/M (exact). Places alike then weigh alike, a K-th each,
and since the steps make all the turns the one density with that count at every K is 1/(1 + s²). At doublings it can be
counted in fractions alone, by asking the side of the nexus and handing over: up to b/a = 3 it is 0.750 at K = 4, 0.793
at 256 and 0.79517 at 16,384, and the Cauchy's share is 0.79517.

The count needs the clause above. A read whose steps are drawn out by a stretch has steps still, but not the same
places: up to 3 the count is then 0.626 for twofold and 0.500 for threefold. The quantization loss is told by counting
too. With the paint falling as the count, K places held against M times finer ones miss 0.146, 0.179 and 0.189 at K = 2
for M of 2, 4 and 16, on the way to 1 − sinc²(π/2K). It is a meaning given to a word in the place of something put in.
Another weight could be laid on the same places, and that what arrives falls by this one is never said: that is the
paint's (R1695). It is a count along one read, and not over all the places of three members at once. That even steps
fill a ring evenly is Weyl's (1916), and the one weight the turns keep is Haar's; where the clause can go was not
searched for (`plans/weight-count.md`, `runs/weight-count/check.py`).

*If some place were preferred* (R1824). That no place is preferred is a result, and it takes K places on the reads
between members only. Where crossing names the ratios, let a, b and c each lie across from the others with none
preferred, and let only the reads between them have K places alike, 2 or more, each reached from the last by a move. A
step about c is a turn by one K-th of a quarter round, and so is a step about a. The two together make a turn whose
half has the cosine (1 + cos(π/2K))/2, and that never comes home for any K of 2 or more (exact). So the steps carry
any place as near as you like to any other, and exactly to it with the moves they come near
(`plans/preferred-place.md`).

A place can be preferred only where a read is without its K places. If only the read about c has them, for every K, c
can stand apart, and how it stands to the other two follows any law at all. The pair about it keeps its Cauchy, the same
at every share of c, and does not notice. (With them for one K it keeps that K's edges and no more.) If no read has them
and only the names are alike, the pair keeps its nexus as median and nothing else, and its other places move with how
much of c there is. This rests on "alike" being said by a move (next). K places by the lemniscate's rule on all three
reads do not keep nearness, so such steps do not take reads to reads (computed, not proved). (Classical: the finite
families of turns in space; `runs/preferred-place/check.py`.)

*What a move has to keep* (R1826). A move takes reads to reads. That it makes no jump is put in, and that it keeps how
near two places are need not be. Where crossing names the ratios, the steps between members are turns of a and b, of b
and c, and of c and a. They could still count one of each member as t of the next, but naming a as b, with nothing
changed, forces t = 1 (exact); with K places on every read that comes out too. So they keep a² + b² + c², and nearness
with it. Keeping the weight alone is not enough. There are steps, computed at K = 2, that keep the even weight
everywhere and give each read between members its places, with a, b and c alike, and near places fly apart under them.
So "alike in weight" is not "alike". This is a swap and not a saving; but reads are the relation space's own, and
nearness brings in a distance it has not got (`plans/nearness.md`, `runs/nearness/check.py`).

*Which side each stands on.* With a, b and c never negative (§1), two reads need not cross, and the reads have no K
places alike. On one read a is twice b and c together, and on another b is twice a and c together: no amounts do both,
and the two cross at (−2, −2, 1). Across from a = b = c is a + b + c = 0, which no amounts meet. And one step about c
takes 1/K of the triangle's places out of it. Nor can the triangle be given steps of its own: a move that takes it
onto itself only renames the members and scales them (classical), and a step has to take a to a place between a and b.

The steps say what is missing. The quarter turns about a, b and c carry the triangle onto four, by sign: none
negative, or one member with its sign against the other two. The four hold every place, a quarter of the even weight
each. So with three members a place says how much there is of each, never negative, and also which side of home each
stands on, against the others, which is all that a negative part says (R1827). All three signs turned round is the
same place, the sign no read sees (§6a). This is not put in, since the K places alike give it. The four are together
the hemisphere one vantage faces, whose places across lie on both sides of home (§10; R1772). A read here is carried
on past the place across: it is across after K steps and home again after 2K, and it is reads so carried on that
always cross.

For a pair a negative ratio is read back ("What a negative ratio is", above), because the quarter turn and a step
about the same member may come in either order. With three that fails. Read back about c, (3, 1, 2) and (−1, 3, 2)
would be one place. One step about a, at K = 2, and the reading back again, take them to (1, 3√2, 3) and (1, √2, 5),
which are two (exact). No other way of making places one will do: if two places not opposite each other were one, and
the steps agreed, every place would be one place. No number changes. In each of the four triangles b against a has the
Cauchy's edges, and each member is the greatest over a third of the weight. This is worked where crossing names the
ratios (classical: the projective plane as four triangles; `runs/three-sides/check.py`, `plans/three-sides.md`).

*One premise in place of two* (R1819). The rest of these passages put in less, to see what it leaves. A pair by itself
has two things put in, mixture, and that going on past the last place changes nothing but the names. Where a third is
possible one premise does for both. Its first part is that *any place can be home and any place across, every read
like every other with its K places*. Its second is that *what lies across from a home is itself a relation space* (§5,
"The pair"; R1739). K places on every read give both parts (R1830).

Take the first part by itself, its K places alike and asked only between the members (R1824), and nothing said of
where they end. With nearness kept it leaves three kinds of stage, bent evenly like a ball, flat, or like a saddle
(classical: Helmholtz 1868, Lie 1890); without it there is a fourth, the twisted band (below). On each, reads crossing
name the ratios, and every read is every mixture of its ends. Three members alike, a reach ℓ apart, then have the law
1/(1 + αs + s²), α being 2 cos ℓ on the ball, 2 on the flat (two buckets) and 2 cosh ℓ on the saddle. The second part
picks one. What lies across from a home, at one reach every way round, turns aside from straight by cot r, 1/r or coth
r, and so is a read only on the ball at a quarter turn. There α is 0, the quarter turn takes (a, b) to (−b, a), and
the law is the Cauchy.

One K is enough here, where a pair by itself needs every K, or the cycle repeating by §5's handover, which is the turn's
own: at K = 2 the nexuses are places of their own, and a move that keeps them and a, b and c keeps every place. Two
buckets fall out with nothing said of "different", since the reach from a to b is not the reach from a to the middle of
b and c. Checked in symbols and fractions (`runs/possible-third/check.py`, `plans/possible-third.md`).

*One place across* (R1828). That second part can be cut down to one place on each read: *on each read every place has
one other across from it, and each is across from the other.* It cannot go with nothing in its place. Say only that
the reads between members have K places alike by a move, and not that they end at what lies across. Then three members
60 degrees apart on the ball, places opposite being one place, have everything else: one read between any two places,
any two reads crossing in one place, and a, b and c alike. Their law is 1/(1 + s + s²) and not the Cauchy (exact). The
K steps take a to b and b to αb − a, and if they end at what lies across, that has to be a, so α is 0 (exact). For a
pair, then, one place is enough, and it is the change of names again; mixture is what joining gives.

Where α is not 0 the K steps from b end at two places, one each way, for one of two reasons. On the flat stage and the
saddle's it is the stage that is another: there is no place across on a read there. At 60 degrees, as at any reach on
the ball, the stage is the ordinary one, where each place has its one across, and it is a, b and c that are named at
places not across from each other ("What the even count is for", above). On the band it is both: on each read between
members there are places across, but no three members can each lie across from the others.

For the whole relation space, say too that what is across changes without a jump. Then every read closes on itself,
since on an open one some place would be across from itself, and so any two cross. Another theorem of Salzmann's says
more (1969): surfaces of reads are of three kinds and no more. In the first every read is open, as on the flat stage
and the saddle's. In the second every read closes, and any two cross. The third is a band with a half twist, with
closed reads and open ones through every place. There, in the case worked, a place has one across on each closed read
and none on an open one. (It is what is left of a plane of reads outside the saddle's edge, classically the directions
of space where there are two distances and a time; exact.) So one place across on *each* read picks out the second
kind and no other, and one place across on *some* reads would not do.

That the steps are turns is argued above ("Crossing names the ratios"). Where crossing names the ratios there is
another way to it: no chain of steps can stretch a read, since the place its places are drawn to would need another
such place across from it, and moves that stretch nothing, and leave no place and no read alone, keep one sum of
squares (Bass 1980, Corollary 1.8, by Burnside's argument). Both halves are needed: the flat stage's moves stretch
nothing and keep none. Of 104 ways of setting the steps off the turn, every one was found to stretch some read (K = 2
and 3, computed). So a, b and c stand a quarter turn apart, and what lies across from a home comes out as a read,
whole, which was the second part. Bass and Salzmann were read for what is used here. All of this is said with the
sides counted (R1827): in the triangle alone a place where a, b and c are all present has none across from it
(`plans/one-across.md`, `runs/one-across/check.py`, `runs/one-across/kinds.py`).

*The read on the twisted band.* The third kind shows why the K places are asked of every read. In the case worked
crossing names the ratios, and every place is like every other. From one home there are reads of three sorts. On a
closed read the law is the Cauchy, 1/(1 + s²), with its K places at every K: nothing on it says that it is on a band and
not on the ball. On an open read the law is 1/(1 − s²), and on the two reads that part the closed from the open it is 1,
the same everywhere. Both have weight without end, so no K places hold such a read whole, and going on by one step never
comes home and never comes to what would lie across. So on this family of stages three things go together, on each read:
that it closes, that a place on it has one across, and that K places can hold it whole. The three laws are those of
relating, scaling and adding ("Where the weight comes from", above), or the turn, the boost and the shift, here on one
stage and out of one home.

What is lost is not in any one read. What lies across from a home, over all its closed reads, is a single open read,
so it is not read as any other is, and three members cannot each lie across from the others. And go 2K steps along one
closed read, which bring each of its places home, and then 2K along another: some read is stretched, whatever K is,
and its places run off toward an edge that is not there. On the ball the same steps only turn it.

The band has the laws no other stage has. Three members alike have α above −1 on the ball, since they stand less than
120 degrees from each other; at −1 all three are on one read; and between −2 and −1 they are on the band, every read
between them closed. At α = −7/4 and K = 2 (exact) any two places have one read between them, no member is preferred,
and the K places between members are alike by a move. What is wanting is the place across: the K steps take b on to αb −
a, and other reads have no K places that hold them. In standard words the surface is de Sitter's in two dimensions,
opposite places one (`plans/twisted-band.md`, `runs/twisted-band/check.py`).

*Which pairs a third could join.* Say a pair has mixture, and that K steps change nothing but the names. Then the step
is a turn by one K-th of a quarter round, and a turn of two can always stand beside a third whose part it leaves alone
(exact). So such a pair leaves room for a third, whether or not the thing has one, and a pair that no third could join
lacks mixture or the change of names. Given the change of names, then, mixture and a possible third come to the same
for a pair (R1819; `plans/swing-third.md`).

A swing shows both kinds. At a top it is at rest, all height and no rate, and through the middle it is all rate and no
height. Where its pull grows in proportion to its height, height and rate, each as a part of its greatest, turn evenly
into each other. A third could join them, though the swing has none: a magnet's pointing, turned about one direction,
has this very pair across it, each part the other's rate, with the third part beside them. Where the pull grows as the
cube of the height, take the height now and the height a quarter round on. Neither is preferred, K places are alike in
time, the nexus is the median, and a quarter round changes nothing but the names. But the heights add by the
lemniscate's rule ("What each premise gives", above), its first three edges at K = 8 at 0.168, 0.365 and 0.624, and no
third could join it by the names its heights have. A pendulum has the first only as its swing gets small. By its height,
the angle, it goes off the other way from the cube: the edge a quarter of the way is 0.414 where the pull is in
proportion, 0.365 for the cube, and 0.432 for a pendulum swinging 90 degrees each way. By its rate it goes toward the
cube, meets it there at 90 degrees, and goes past (`runs/section-2-cold/check.py`). How a thing moves is its play and
not the stage (R1636, R1695), and a write lays K equal places on the read over the cubic swing too, in which its time
falls unevenly, as paint may. So the swings say nothing for or against mixture in the read; they show that the other
premises do not bring it with them (`runs/swing-third/check.py`).

**Why these things are worth putting in.** The passages above ask what the things put in give. The next says what is
left with no reason, and the eight after it, up to "One function, two uses", ask why they are put in: seven reasons
and the sentence they share. They start from that sentence, which is held and not shown (R1918), and from the few
other things that the next passage names (R1930). The first page gets back from what it puts in that a and b have no
size and that no place is preferred, and there they are results. Here they are where the reasons begin. So the reasons
say why what is put in is worth holding, and are no derivation of it. Of the seven: each is a reason and no proof, no
premise is saved, and each is argued, with its exact parts in the script named, and was not searched for.

*What is left at the bottom* (R1930, R1932, R1935). Six things are held with no reason under them, and a word is given
its meaning. A *read* is one relation running through every value, with all of the one and none of it among them, and
two members held as they stand count as one (R1762, R1763).

Three are for the read. How the members stand is how much there is of each to the others, as much of the one at the
other as of the other at the one, with nothing added but which side of home. Any way they can stand can be home, by a
move that keeps how much there is of every place at every other and takes reads to reads. And a way that no read rules
out is a way to stand, so there is no gap: where any finite number of the places that could be kept, from any homes,
share a way, their ends counted in, some way is in them all. The places of b : c, with a left to run, are such places
too: all the ways a, b and c stand that have b : c in them (R1947). Two are for the write (§5, "Why the parts of the
write"). Which of the K places is kept hangs on which of them a thing stands in: had it stood in another, that one would
have been kept, or kept more often. And the next read is a read of the place that was kept. One is for size, that the 1
is a length. They do not ask less than the first page, since they say that *any* place can be home.

None of the six follows from the other five. For the first there are two cases, one a clause. Take a ring on which how
much there is of home falls to none over a third of the way round and comes back over the rest: any place can be home,
but there is not as much of a at b as of b at a. K steps come to what lies across, and K more to two thirds of the way
round and not home (exact, `runs/six-again/check.py`). And amplitudes have the rest and a phase added, a read there
being a ring with the phase held (R1839). Amounts, none of them negative, have the rest, with home left where it is and
K doubled, but nothing lies across from an inner one, so it cannot be home. The ways that roots of sums of squares reach
have gaps, with places at K = 2, 4 and 8 and none at 7. Where each place kept is one of K by chance, which is kept hangs
on nothing. No record shows that, since a thing may move by any amount, and any list of kept places is the record of
some moving thing. Where the next read is taken from the old home at the old K, a thing that holds still is told to the
place kept at the first read for ever. And without a length every ratio stands, at any size
(`runs/nine-things/check.py`, `runs/six-tried/check.py`).

What *read* means does its part too. All ratios but the two ends have any place home and nothing added, and no read
there closes (exact, `runs/six-again/check.py`).

*Two things come out*. That a read is one row, the same whichever of its places is home, comes from saying no gap of
places from any homes together. More and less give each home two rows. Let the places be as narrow as one likes, and
that any finite number that share a way leave one in all makes the whole compact, and each row with it (classical:
Alexander's subbase theorem; from memory). So what is near what is the same from every home, and the whole is two rows
joined at both ends, a ring. On a ring a more and less that goes with what is near is told but for its direction. And
that between any two ways there is another comes from the write. If one way had a next, all would, since any can be
home, and with no gap the ring would have a finite number of ways. The next read is of the place just kept, and in such
a ring there comes a place too narrow to lay the next places in, so the write could not go on without end. In a ring of
twelve at K = 6 the first place kept is that narrow (exact). Both are argued.

Two notes on the six. The first page's write sends home to the middle of whatever place was kept, so by itself it gives
most of *can be home* along a read, though not the move that keeps how much. And that two ways no read tells apart are
one is not on the list, since it follows from the second: of two ways, however close, on a read whose home is at the one
farther on they fall in different places.

Three things more may look held, and are not separate. *That something is kept* is inside the next read being a read
of the place that was kept. It is named by itself below because the reason for a finite K leans on that half, and on
its being a place. *That to hold b : c and let a run is a read* is, given the first, what the word means. With b : c
held, only how much there is of a to the rest is left to tell, and the rest is so much of one place, the way b and c
stand with no a. Two members held as they stand count as one. *That there is no fourth member* is not needed. The
relation space is every way a, b and c can stand, and a fourth, if there is one, is in some other relation space, with
this one inside it as it was. Of 2,000 pairs of reads from different homes, taken anywhere among four members, none
crossed; taken among the ways a, b and c stand, all did (computed). How many members there are is the shape's (R1764,
R1769). All this is argued, and no premise is saved: one went into another, one into the meaning of a word, and one
was not used (`runs/nine-things/check.py`; `plans/nine-things.md`, `plans/six-tried.md`).

The reasons for the rest go back to these, and need not go round. With all a and all b among a read's values, the
first two close it. With no gap that gives one number, and a pair's K places at every K. A third is possible by the
pair's places and the first. With what a read is come one read between any two places, and then how reads cross, a
place being told by a, b and c alone. Then the K places of three come by the half turns of the next passage, and
crossing names the ratios. That K is finite leans on each place's having a next, and the reason for that on the write,
on a place being kept that is to last. That K is 2 or more is only that which is kept hangs on where a thing stands.
The write still does not follow from the read. The K places of three can be had by Salzmann's theorem too (R1904,
below). That way has one number and how reads cross in it already, so it is a second way and is not used in the order.
The reasons use two things more that the six do not say, and these are held too, beside the six (R1936, R1947): that
each place kept has a next one to either side (R1926), and that a and b are different and no two lots of one stuff
(§1), for a third (R1906). What each could be changed for is said next. Which reason leans on which was read by hand
(`runs/what-is-left/check.py`; `plans/what-is-left.md`).

*The two beside the six* (R1947). Neither follows from the six. Take slots from home each half as wide as the last,
closing on a way where another slot starts. Every one has a width and can be read again, and the one that starts there
has none next to it on that side (exact). So it is held, and it is all that is held of K by itself: a read has K
discrete slots, and that is it (R1950). That the places laid on a read are alike could be put in instead and would give
the same, but it is not K's to give. The curve is the relation space's, and K is laid on top of it (§3, "K is laid on
top"). And a pair by itself can name its places by counting steps, which makes a and b two lots of one stuff, and all
six still hold. With a third it cannot be so: counted by steps, b to a, c to b and a to c do not multiply to 1, as they
should round three, but for 1 : 2 : 3 to 1.028 (computed). So a third gives that a and b are different, and that they
are different is the reason for a third. One of the two is held, whichever is chosen. That is a swap.

*Near places have near b : c* was a third beside the six, and it comes out of the third line. Count the places of b :
c among those that leave no gap, from any homes, and the whole is compact (Alexander's theorem again). Any two ways
are told apart, by reads from a home off the one through both, cut between them: every way is in one side or the
other, and each of the two in one alone. So two near ways have near reads out of any home but one near them, which is
what was wanted. Said only of places along one read the third line does not give it. The steps along every read can be
counted anew by a rule that keeps adding and scatters places side by side (classical: Hamel 1905, by choice; from
memory). The turns, the reads, the K places and the lack of a gap along each read all stay, and near places by the new
count have far b : c. It is one line made wider, and no premise saved. Argued, and the recount is said and only in
part computed (`plans/three-beside.md`, `runs/three-beside/check.py`).

*One sentence for most of it* (R1916, R1918). *How a, b and c stand is how much there is of each to the others, with
nothing added, and any way they can stand can be home.* "With nothing added" means here that nothing else is needed to
say how they stand but which side of home it is on. (In §1 it means that no stuff is put in where there is more of a
and less of b; R1681.) To be home is to be taken there by a move that keeps how much there is of every place at every
other, all of it at the place itself and none at what lies across, and that takes reads to reads. There is as much of
a at b as of b at a, which is put in (R1935, above), so where there is none of the one there is none of the other, and
what lies across from what lies across is home. So a, b and c have no size, being told by each other alone, and no
place is preferred.

Three things stand beside it. There is no gap. A third is possible. And a read has a finite number K of places, 2 or
more. Two things need not stand there (R1932, above): that to hold b : c and let a run is a read, and that there is no
fourth.

The sentence has two halves, and neither gives the other. Amounts a : b, neither of them negative, have nothing added,
but all a and all b are ends. An end has places to one side of it only, so no move without a jump takes it to a place
between, and no such place can be home (exact). Amplitudes can have any way to stand as home, but something is added,
their phase (next passage). With the two halves together no place is an end, so home has two sides, and a place is
told by how much and by which side. The side is no more than that: it does not change a little at a time while how
much stays as it is, as a phase does.

For a pair, with no gap, the first half gives one number and the second closes it into a ring. What lies across is the
place with none of home there, and a move that keeps how much there is of each place at each takes it along, which was
put in as a clause (R1850). A move that keeps home and its sides moves nothing, so the moves that do not swap the sides
are the turns (classical), and for every K from 2 up one of them has its K-th step at what lies across. The weight they
keep is the even one, and the even one is what the read presents, had from no place being preferred (R1904, argued);
physical space has it as a count of a write's places (R1968). With the places named by crossing, which takes a third
(R1906), it is the Cauchy. Without that it need not be. The cubic swing has places alike, any of them home, a quarter
round to what lies across and the even weight, and the first three edges of its K = 8 places are at 0.168, 0.365 and
0.624, where the Cauchy's are at 0.199, 0.414 and 0.668 (computed, `runs/reasons-cold/check.py`).

For three, with a read between any two places (R1907), the places are those of directions, each with the one opposite,
and the moves are the turns of space (classical in kind: Helmholtz 1868; Lie 1890). They ask that some move turn any
read out of home into any other, and that is had: with no gap the moves leave none out, and a closed set of turns that
takes any place to any other is all the turns (classical). The reads then come out with no need of Salzmann's theorem.
Call the ring of all the mixtures of two places the straight read through them. Half a turn about what lies across from
both keeps every place of it and moves every other but its own axis (exact), and it takes the one read through the two
to itself. If that read left the straight one, two such half turns, one after the other, would be a turn about a place
on it, by any amount in some range and so, done again and again, by any amount at all. A whole ring round that place,
and the place besides, would then lie on one read, and on no one read do they. So reads join and cross without a jump,
any two cross in one place, and crossing names the ratio.

The three beside it do not come out. A pair alone has the sentence, so a third is not in it (exact). The ring has places
at every K and picks none, so that a read has some one K is its own. And numbers with every root of a sum of squares,
and no more, have the sentence and a gap: K places at 2, 4 and 8, and none at 7 (classical). It is a swap for the first
page's two things. Most of what is put in is said at once by it, and of a, b and c, and it asks for more, since it says
that *any* place can be home, where they say it of the K places of a read. So the first page keeps its words. That how
the members stand is how much there is of each is held and not shown. The step by half turns is given in short form. And
most of what is said of three is likely to be known (`plans/one-sentence.md`, `runs/one-sentence/check.py`).

*Why one number should tell it* (R1915). Because how a and b stand is how much there is of the one to the other, and
nothing else is needed to say it. How much is told by more, less or level, as a balance tells it, and that needs no
size. So of two ways to stand, on one side of home, one has more of b to a, or the two are the same way, and the ways
on a side are in a row, from all a to all b. From a place part of the way along there are two ways to go. Where no
place is preferred there are two from home as well, so the whole is two such rows, both from all a to all b, and
closes into a ring. That gives each home a row of its own. That they are one row, whichever place is home, comes from
no gap being said of places from any homes together ("What is left at the bottom", above). Said of each home's places
by themselves it would not. There is a pair with two full rows from every home, and moves that keep how much, whose
rows are not one: it has places at K = 2, 4, 8 and on, and none at 3 (the K exact, `runs/six-tried/check.py`; that its
rows can be full is argued, `plans/six-tried.md`).

What stands in such a ring is told by one number, if there is no gap ("Why there should be no gap", below; R1930). Any
place can be home, by a move that makes no jump and so takes a side of home, which is in one piece, whole to a side.
And of the moves that do not swap the sides just one takes home to each place. (If the one had swaps them, it leaves
some place where it was, there being no gap. Seen with that place as home it is a mirror, so home has a mirror as
well: do that first.) So to go to one place and on from it as far as another is to add. Then no step is too small to
add up. Say one were, so that, done again and again, it never got past some place. With no gap the places it does get
past have an end. One step back from that end is a place it gets past, so with one step more it is past the end, which
cannot be. So each way to stand is told by counting steps, as small as one likes, and that is one number (classical:
Hölder 1901). It takes no reads at many K. Reads at K of 2, 4, 8 and on, once they are had, leave the same number as a
row of bits (classical: Cantor 1895). The K-th part of the way to what lies across is one of the places, so a pair has
its K places at every K. That the number is b/a comes from crossing (R1829, above).

That says "no gap" of every collection of the places that could be kept, from any homes. To say it of endless rows of
kept places, each within the last, is not enough. There is a ring in which any place can be home, every such row has a
way in it, and reads part any two ways, and yet some steps are too small to add up, so no one number tells how a and b
stand (classical: the hyperreals; from memory). Say it of any collection of which any finite number share a way, ends
counted in, and there is none such (R1935). An easier ring with steps too small to add up, with any place home and K
places at every K, has a gap in a single row: the one from n small steps to 1/n of the round closes on nothing (exact,
`runs/what-is-left/check.py`).

The amplitudes of quantum mechanics fail it at the first step. Turn the phase of b and leave a as it was: how much
there is of either has not changed, and how they stand has (exact). So the phase is something added. Nor is there some
other more and less there that belongs to how the two stand. A third of a turn of the phase keeps home and what lies
across, and done three times it moves nothing. So it can neither change the two rows over nor turn one round, since
three goes would do the same. It keeps the order of each. But it moves some place, to more say, and each go would then
take it to more again, where three bring it back. In standard words, take out home and what lies across, and a ring
falls into two pieces, each with an order. The amplitudes' places stay in one piece, and a space in one piece has such
an order only if two of its points cannot change places without meeting (classical: Eilenberg 1941). There they can.
So no more and less that goes with what is near will do, whatever it belongs to. Two buckets pass, since how much is
in the one to how much is in the other is one number too. What tells a relation from them is that the K steps end at
what lies across and come home (§3).

*Why there should be no gap* (R1921). Because the relation space is every way a, b and c can stand (R1684). The
fractions alone have a home, a nexus and more and less, but no place half way from home to the nexus, which takes the
root of 2. That is a gap: reads close on it as on any place, by an endless row of kept places, each within the last,
and nothing stands there. No read rules that way to stand out, and nothing of a, b or c says it is missing. Something
besides them would have to say which ways are left out. So a way that no read rules out is a way to stand: where any
finite number of the places that could be kept, from any homes, share a way, ends counted in, some way is in them all.
A record's own places come one within another, and to say it of those alone is less, and not enough ("Why one number
should tell it", above). That two ways no read tells apart are one comes by itself, since either can be home (R1935).
So a way to stand is what reads could tell of it, no less and no more.

Nothing is upset if every way is there: the ring with no gap has them all, and any of them can be home. That is all
the reason needs (R1930). A relation space that has gaps can be filled in as well, by its places at every K
(`plans/why-no-gap.md`). With no gap nothing more can be put in, since a further way would have to be told from those
there by some read. In standard words the relation space is then complete, as Hilbert's axiom of completeness has it
(1900).

No record can show whether there is a gap: by the handover the fractions leave every record that the whole does, however
many reads are kept, and the Cauchy's shares come out by them alone (exact). It gives no fourth member. A fourth is
something else for a, b and c to stand with, and no way for the three to stand. The K places by themselves give less.
They fill some gaps and never all, since the places of every K can be counted off in a row and the whole cannot
(classical: Cantor).

A second reason, from the weight, stops just short. Say of endless rows too that slots which together weigh less than
the whole do not hold the whole. Then the places cannot be counted off: shut the first in a slot of a quarter of the
whole, the next in an eighth, and on, and all are held by slots that weigh a half. Nor can a pair's ring have gaps in
any way that a rule lays out. Its steps would weigh nothing (classical: Steinhaus 1920), and a ring with gaps whose
steps cannot be weighed at all takes the axiom of choice to have (classical: Solovay 1970).

What is held, and not shown, is that "can stand" means "is ruled out by no read". One may hold instead that a way
nobody could finish telling is no way, and no read is against it. So it is a swap for the clause
(`plans/why-no-gap.md`, `runs/why-no-gap/check.py`).

*Why any two places should have a read between them* (R1907). Because how b and c stand does not hang on how much of a
there is. Take home at a. A place is one way a, b and c stand, so every other place has one b : c. That is only which
way b and c stand; crossing names it as a ratio afterwards (R1829). Hold it as it is and let a run through every
value: that is a read out of a, by what a read is ("What is left at the bottom", above), and it goes through the
place. There is one such read for each b : c, so a has one read with every other place and never two (exact). Both
halves of the clause come at once. The ring of rings ("One read between any two", above) fails here: from a home most
of its places have no b : c, and are not ways that a, b and c stand. And two opposite places of a ball have the same a
: b : c, so they are one place.

That is said from a, b and c. But any place can be home, by moves that take reads to reads, and what a has every place
has. So it is enough to ask the clause of one home. Without that it is not enough: let the only reads be those out of
a, b and c, and each of the three has a read with every place, while most other places have none between them. The K
places by themselves bring more such homes, since a step takes a to the next place along, reads and all. In the
ordinary relation space at K = 2, after 0, 1, 2 and 3 steps there are 3, 9, 21 and 45 of them, and they come in the
end as near as one likes to any place. That they reach every home with nothing else said is not shown.

It gives a part of how reads cross as well. A place off the read through a and b is told by b : c and c : a together,
so a read out of a and a read out of b, other than the one that joins the two, cross in one place, near ones near by.
The next passage says it of any two homes. It is R1741's two conditions met from another side, with nothing said of
shares (`plans/why-one-read.md`, `runs/why-one-read/check.py`).

*Why reads should cross without a jump* (R1911). Because how a, b and c stand is all there is to a place. A place is
told by two of b : c, c : a and a : b, the first two unless it is on the read through a and b, and that is two
numbers. Take two homes p and q, and a read out of each, two different reads, that cross at a place x, neither p nor
q. Where no place is preferred, joining makes no jump from any home, since it makes none from a (that near places have
near b : c comes of there being no gap, "The two beside the six", above). So each place near x is told by its two
reads, the one out of p and the one out of q, and no two places have the same two. Two numbers told by two numbers,
without a jump and never twice the same, fill some room round where they start (classical: Brouwer 1912). So every
read out of p near the first crosses every read out of q near the second, and near x. Reads near those two that miss p
and q cross too, since near x each goes from one side of the other to the other side.

And any two reads do cross. Reads close, so no row of places runs off to one that is not there. Then the pairs of
reads out of p and q that cross have room round them and leave no edge out, and they are in one piece, so they are all
the pairs, but for the read that joins p and q.

It takes a, b and c to be all the members of the relation space spoken of. Among the places of four, a read out of p
and one out of q that cross can be moved a little and pass each other by. So this is "One number" the other way round.
There how reads cross gave two numbers to a place; here two numbers to a place give how reads cross. With the rest
given, *reads cross, near ones near by* and *a, b and c are all the members* are one statement said two ways, and
either can be put in. It is a swap. That there is no fourth anywhere is not said, and is not needed (R1932): no read
is changed by one, and the ways a, b and c stand are as they were. The reads that miss p and q, and the crossing of
all pairs, are in short form; that crossing comes by itself on a surface is classical in kind (Salzmann 1969; Löwen
1983) (`plans/crossing-homes.md`, `runs/crossing-homes/check.py`).

*Why every read has its K places* (R1904). Because no place is preferred and reads close. That they close is had where
a read is two rows, both from all a to all b (R1915, above), or is put in. It is needed: on a flat stage slides keep a
weight and take any place to any other, and no read closes or has K places. K places on every read give that no place
is preferred ("The K places in place of the clause", above), and with the rest given it holds the other way round too.
Where a third is possible and reads close, put in only this: moves that keep a weight take any place to any other.
Nothing is said of K, nor of what lies across. Both come out, and so does the Cauchy. So the K places, whose steps
take what lies across along, and this are, the rest being given, one premise said two ways. On their face the first
asks for less: one K on each read, and no weight. The weight here is laid over all the places of three members at
once. By the K places it comes out, since their steps make all the turns, and along one read it falls as the count
does (R1924, above). It is a swap.

The argument, in short. Reads close, so any two cross, and moves take any place to any other: by Salzmann's theorem
(1962, 4.3) this is the ordinary relation space. A run of moves that stretched without end would draw nearly every
place toward one read or one place, and a weight they kept would lie wholly on one read and one place (Furstenberg
1976): a : b : c to 4a : b : c/4, done again and again, draws nearly all to all a and keeps a weight half at all a and
half at all b. But this weight lies everywhere, since any place can be taken to any other. So no such runs are among
the moves, and they are turns (classical). Take all the moves that keep the weight. They leave out none that they come
near, and they take any place to any other, so they are all the turns, and the weight is the even one. The turns that
keep a home and a read through it keep one other place on that read and no more (exact). That is what lies across, and
every turn takes it along. Then for every K from 2 up some turn has its K-th step there and its 2K-th home.

So the stage gives every K and picks none: a uniform ring can be cut in any count of like places, and the count comes in
with the write. Without the weight home marks nothing on its read, since some move keeps both and takes any other place
there to any other (exact). The first page keeps the K places, which are said of a read. What this adds is a reason for
them: nothing marks a place, and that every place is like every other is, said of a read that closes, that its K places
are alike. A pair by itself needs more, as before (`plans/why-k-places.md`, `runs/why-k-places/check.py`).

*Why a read has a finite number of places* (R1926). Because each place has a next one, to either side, with nothing
between. Go from home by the next place, and the next, and say it never ended. A read closes, so the places cannot run
off, and their edges close on some way to stand. With no gap (above) that way is there, and it is in some slot or
starts one. If it is inside one, that slot takes in all the edges near it, and those are endless. If it starts one,
the slot next to it on the near side has some width with nothing between, and the endless edges would have to be
there. So the row ends, and K is finite (exact; classical in kind, Bolzano's and Weierstrass's). Edges at b/a = 0, 1,
2, 4, 8 and on never end, but the horizon is a place like another: give its slot any width, and only so many are left
before it.

It needs no weight, nor places alike. It does need that there is no gap: among the fractions, edges can close from
both sides on the root of 2 less 1, and endless slots, each with a next to either side, hold every fraction. And it
needs that reads close, which must be had here from the one number (R1915) or put in, not from the K steps. In §5 a
finite capacity with no last place has to close ("The join"). This is the other half: what closes, with no gap and a
next place to each, is finite.

What is held, and not shown, is that each place has a next, so that a write keeps a place and not a point. That is what
it is for the slots to be discrete (R1950). The write's words, *a read of the place that was kept*, give the half of it
that a place is no point: a cycle that kept a point and sent home there would have no K (R1934). They do not give the
next. Slots each half as wide as the last can close on a way where another slot starts, and that one, with a width like
the rest, has none next to it on that side (exact). So a next to either side is held besides ("The two beside the six",
above; R1936, R1947). The reason for a place is the write's, and is one only if what is kept is to last. A point is an
amount, and any knock makes it another point, while a place kept can be put back to its middle and outlasts knocks under
half its width (R1867). That a write leaves a finite number of bits is no reason. An answer spread evenly over a third
of the ring round where the thing is leaves log₂ 3 bits, as three places do, and has no places. So it is a swap for the
word "finite". It says that K is finite and never which K; that K is 2 or more is only that with one place nothing is
told (`plans/why-finite-k.md`, `runs/why-finite-k/check.py`).

*Why a third should be possible* (R1906). Because a and b have no size. What is to be told is a ratio, b/a. With sizes
it would be one amount over another. Without them it has to be told by how places stand to each other. Reads that cross
name it, and a pair alone has nothing to cross.

Take a pair whose places are alike at every K, and so weigh alike. The one sentence and no gap give that of a pair by
itself ("Why one number should tell it", above; R1930), so nothing of three members is used. By itself it has its
ring, its steps, home, what lies across and the nexus. What it does not have is the names, which place is b/a = ½ for
one: any increasing rule that the exchange keeps would do. So every such pair has the same ring, and pairs differ in
the names alone. A third can always join the places, since the ring is that of any read. Crossing then names them,
home 0 and the nexus 1. The names are told by where the places stand on the pair's own ring, and are the same
whichever third it is (300 rings in fractions, the third put anywhere; the naming is von Staudt's). So the pair is the
same pair, in its places, with or without a third, as R1742 has it, and what any third brings is the one set of names
its own ring has. For a pair, then, the Cauchy is two things said together: its places are alike, and they are named
by crossing.

The cubic swing's *places* ("Which pairs a third could join", above) are on that ring too, and a third could join
them. What no third could do is give them the names its heights have, which are one amount over another, B over A, and
not b/a.

A pair alone can also name its places by counting steps, j to K − j. That needs no size and no third, but it makes a
and b two lots of one stuff, which they are not (§1), and carried on right round it does not come home. So crossing is
not the one way with no size: of the ways looked at it alone keeps a and b different and comes home. And this is a
reason for a pair's ratio only, not for how the places of three are joined, which has the reasons above. It is of one
kind with the reason for the K places. With no size nothing marks a place, so places are alike, and there is nothing
to divide by, so ratios are told by crossing (`plans/why-a-third.md`, `runs/why-a-third/check.py`).

**One function, two uses.** The classical Cauchy is the baseline: every fact and number here agrees with it, and a
statement that did not would be a fault (R1699). Classical statistics takes the Cauchy as a write, the law of a record:
where draws land, each an amount in a unit, counted against a declared total with π in it, the centre and the scale
fitted from the sample, a mean looked for and not found (Poisson 1824; Cauchy and Bienaymé 1853). Its routes to the law
begin from a whole: the tangent of an angle laid evenly round a circle, the ratio of two normal amounts, the stable
law, the place where Brownian motion first meets a line. The nearest to the route above, the Möbius characterization
(Knight 1976; Letac 1977; McCullagh 1996), needs no angle; it characterizes the normalized family and names no read and
no pair. The derivation from the thumb gives the same function as a read: the density map, the near field (a the
greater), the far field (b the greater), the nexus, the exchange. None of them is a record. Classical has each as a
number and gives it no role:

| The read's part | The classical fact |
| --- | --- |
| the thumb, at 1 | the scale parameter, a fitted amount, which is the paint's ("Its thumb is 1", above) |
| the nexus | the quartile, one scale from the centre |
| the near field and the far field | half the mass within one scale of the centre, half beyond |
| the exchange | 1/X is Cauchy again |
| the density map, with no constant | the density, normalized by 1/π |

So it is one function used two ways, and they say different things. Read, it is the stage to a continuous paint: the
weight one act presents, the relation space whole, and it says nothing about the paint itself. The paint may fall evenly
or any other way, and it may not have moved at all between one act and the next; the stage is the same (§8). It holds
turned round as well: the paint says nothing about the stage. Nothing said of the stage turns on what lies in its
places, of whatever kinds and mixed, so no meaning found in what a place holds is the stage's, and no data settle the
weight (R1705, R1695). What the map gives is something to calibrate a write's capacity against (§3; R1700, R1965).
Written, it is a statement about a paint: that a record's draws fall as the density, which is so when the paint is even
and not otherwise, the play's to settle and never the stage's (R1695).

Of everything the derivation gives, only the pair that composing cannot tell apart ("What the composition leaves: a
pair", above) bears on the write: it is where composition along the read leaves something untold, and what it leaves
untold is two-valued. That pair is the stage's, left whatever is painted, by a paint that stood still as by one that
moved. That is as far as the connection is shown. It does not show that a record is kept, why a draw lands where it
does, or that anything in the paint changed. The classical routes are listed as known; the derivation from the thumb was
searched for and not found stated (`plans/far-end-twice.md`).

**More facings: the shape held whole.** Add up every place across from home at once, and the number of facings shows:
the middle is then not at 1 but at 1.73 with three facings, 2.26 with four and 6.34 with twenty. So it is in all the
reads from one home taken together, and in none of them (§10; R1772). It counts the members of the shape held whole, the
dual vantage's, and what follows is about that shape. Taken √(n − 1) times, home against every place across is Student's
t with n − 1 degrees of freedom, so the count is the total's and no read's ("One relation" above; R1807).

**The shape, member by member.** Build a relation space one member at a time. One thing full or empty by itself is one
freedom, a share from 0 to 1, the quarter turn, π/2 in the share's angle. A second adds a partner and no freedom, the
chord, still one share. A third adds one, the triangle (§1). With n members, two or more, the relation space is every
way n shares stand that total 1, n − 1 freedoms (classically the simplex).

*The weight and the total.* The weight on that relation space is 1/|x|ⁿ per unit, |x| the root of the sum of their
squares: 1 where one member is full and the rest empty, greatest at the nexus where all are equal, 2 for two and 3√3 for
three. Its total is the all-positive share of the sphere of n directions, 2π^(n/2)/Γ(n/2)/2ⁿ: π/2 for two, π/2 again for
three (an octant, 4π/8), π²/8 for four, π²/12 for five.

*The nexus with three.* Of the two facts met at a pair's nexus ("Two facts at one place", above), *equal* goes on and
*half way* stops. a = b = c is the one place that the renaming a to b to c leaves. Comparing goes on there: told from
it, the slope toward each member is (3/√2)·(share − ⅓), three in all, so to compare three things is to read their
shares. But nothing single lies across from a member. The read from a that goes through a = b = c has the nexus of b and
c for its horizon, and a = b = c is 0.608 of the way there by weight. It is an edge of no write's places from a member,
at any K, so no kept place tells it. A read meets three members pair by pair, each pair at a nexus of its own, and three
writes at K = 2, one on each pair's read, leave six answers and not eight, one for each order of a, b and c. With n
members the place where all are equal is at a slope of √(n − 1) from a member. That is half way for two and two thirds
of the way for four, an edge at K = 3, and for any other n it is an edge at no K (Niven). A balance can tell three at
once (§5a, "A plate for three"). Exact (`runs/nexus-facts/check.py`).

*K is a read's, and not three members' at once.* A pair's relation space can be cut into any whole number of places, all
alike. That of three members cannot. Alike is said here as it is of the places laid on a read, by moves of the whole
that take reads to reads and the set of places to itself (R1826). Then either every place in the set touches one same
place, which is so preferred, or there are 3, 4, 6, 10, 12, 15, 24, 30 or 60 of them and no other count (the finite
turns: Klein 1884). A write on each pair's read gives two of these: at K = 1 four places, on which side of home a place
stands for each member, and at K = 2 twenty-four, the sides and the order, six of them in the triangle with none
negative. Past K = 2 the places kept on such reads, taken together, tell three members as finely as one likes, and the
places of three members they cut out together are never alike. So a K that can be any whole number is had only where one
number tells, and that is a reason three members are read pair by pair.

*Past K = 2 the places left are of many kinds.* Two places are of one kind where a move of the whole that takes the
reads to themselves takes one to the other. From K = 2 on there are 24 such moves, the renamings of a, b and c with
their sides, so no kind has more than 24 places at any K. A larger count on each read then gives three members more
kinds of place, and never more of one kind. There is one kind at K = 1 and 2, five at 3 and 4, thirteen at 5 and 6,
and (K² + 1)/2 at any odd K, with as many at the even K after it. A pair's read has one kind at every K. The counts
hold at every K because three edges, one from each read, meet in one place, off the triangle's sides, only where one
slope is 1 and the other two are s and 1/s (from a theorem of Conway and Jones on sums of cosines, 1976). Where three
all but meet they leave a sliver: the largest place is 3,500 times the smallest at K = 7, and 1.5 million times at K =
11. No read is touched by this. Each has its K places alike, and the kinds are among what the three leave when they
are kept together. Exact, and the largest against the smallest computed (`runs/k-for-three/check.py`, sections 8 and
9). The kinds were not found counted on two short web searches; the nearest found counts a flat triangle's places,
with its angles or its sides cut evenly, and not their kinds (OEIS A277402 and A092098).

The reason is in the places. On a pair's read every place is the whole again but for its length. With three members, how
a place's edges meet settles its weight (by its angles, in geometry: Girard 1629), so none is a smaller copy of the
whole. The handover needs such a copy, and only for two does it leave the stage as it was (§5, "With three members the
cycle is still a pair's"). So what goes by *half way* is a pair's: the thumb's end, a K that can be any whole number,
the handover. What goes by *equal* is for any count of members: comparing, order, a balance, and the reads at K = 1 and
K = 2, whose places are alike for every n, 2^(n − 1) and 2^(n − 1)·n! of them. One of the sets that touch one same place
still has a, b and c alike in it. From a = b = c, which way the three lean is one number, √3(b − c)/(2a − b − c), told
at any K, with how far they are from equal left untold; for a screen's red, green and blue it is the hue. Exact, the
pieces classical (`plans/k-for-three.md`, `runs/k-for-three/check.py`); `places-for-three.html` shows it. The reading was
not found on two short web searches.

*Counted by facings.* This is another count, of pieces laid side by side at π/2 each and not of members (R1733). One is
π/2, two π, four 2π, eight 4π, the sphere held whole, and the count stops there because the next orthant is π²/8.

*The count makes the shape.* With the members alike and joined whole, each pointing either way, all that is left to
choose is how many there are. One member is two opposite points; two are the circle, four pieces; three are the sphere,
eight; four are the sphere one dimension up, sixteen. These are the round shapes and only those.

*A member added* keeps the old places as a face of the new, where the new member is empty, but not the old weight
there: on the face c = 0 of the triangle the weight is 1/(a² + b²)^(3/2), not the chord's 1/(a² + b²) (MEM run 1).

*Packaging is a way of writing* (R1762, R1763). Take four members as a with b and c with d, and there are three
relations of two: a to b, c to d, and the one package to the other. Nothing is lost: from the three ratios every member
comes back, and the outer ratio is the same whatever the inner ones are. A package need not point anywhere to be a
member. It has only to be full or empty relative to the other, which is all a member is. So n members, packaged down to
pairs, always make n − 1 relations of two, one for the circle and two for the sphere, and every relation space is one
kind of thing, a relation of two, nested. *A hanging mobile* (`hanging-mobile.html`) shows it: four things on three
rods, hung in any of the 15 ways, and each one's share had back from where the rods hang level. Which packaging was
written no kept reads tell: it names the directions and moves nothing, so it is in the key kept with them (R1784,
R1807). Relation space makes no choice in this. No member is preferred, and b and c are still members inside a package,
so *the members inside always count*: a against the package of b and c has its middle at 1.73, each of the three is the
greatest a third of the time, and joined whole they are the round sphere however they were packaged. Whole against whole
narrows about the nexus as the packages grow, half of all ratios from 0.58 to 1.73 for two against two and from 0.92 to
1.09 for sixty-four against sixty-four; large things told so look settled against each other, which is averaging. So
packaging adds; read–write pairs taken one inside another, each read in the slot the last write kept, multiply, and
there the primes split them (§15b, R1795).

*A package that counts as one* is made so from outside relation space. The thumb between packages is then 1, whole
stands to whole as a stands to b, and the Cauchy is the same at every level, without end. But a is now the greatest 53%
of the time and b and c 23% each. The members are not alike, and who was packaged with whom has been added, which
nothing in relation space could have said. Packages of one inside another go outward as a cycle by the handover goes
inward, where a slot kept is laid out as a whole relation space (§5), and they give shapes the count does not: a ring
whose every place is a ring is a torus. What makes some things count as one is a question about the world, how things
aggregate (R1671), and two finished systems with nothing tying them are still two amounts (§1).

*The stage is what is configured.* The stage's configuration has two parts, and they have different owners (R1769). The
count of facings, how it is counted, the freedoms, the weight over all of them and the total belong to the shape held
whole. How finely a write is laid on the read, K, and so where its places lie, belong to the write (R1955). A read
neither sets the number of facings nor can tell it (above; R1764). The paint is whatever shows up where a pointer
points, and it is the same under every configuration: the paint has no reason to care whether the relation space has one
member or eight (R1732).

That gives the split a clean reason. What a configuration changes is the stage's and never the paint's, and the paint is
the same under every configuration. It does not go the other way (R1888). A pair's law, its nexus and its thumb are the
same under every count and every K too, and they are the stage's. What is the stage's is what asks nothing of what is
pointed at (R1705). So every total, π included, is a configuration's and never the paint's, the completion said for
every count (R1639), and no data settle the weight (R1695), though kept reads tell the count (R1807). "The stage is
fixed" means the same whatever is played, and a configuration, the shape's or the write's, is never the paint's to set.

**Measured (MEM).** The read of a pair does not change with the number of members: for n = 2 to 8, a million places
each, the pair's median and its K slots (K = 2 to 64, laid from the map alone) stand within bands sized beforehand from
simulated whole samples, while one member's being the greatest (1/n), the total and one member's median share change
with n as the configuration's own (MEM run 1). The same holds with the others held in direction (x₃/|x| in thirds, run
2) and fails with their share of the whole held (x₃/Σx in thirds, run 1, killed, by up to 10.5 times the band): in
directions how a pair stands is independent of the others' part, and in shares it is not. A reproduction, the classical
fact the turn-invariance of the even weight on directions (`plans/mem-plan.md`).

That the paint is the same under every count is partly true by definition. That a pair's read is the same is not, and
this measured it. The one place the count reaches into a pair is where a whole, the dual vantage's, has been put in
(essay 60).

**What is put in, what is not known, and what is ours.** Two things are put in for the read, premises and not choices:
that a third is possible, and that every read has K places of its own that hold it whole, K steps ending at what lies
across and K more coming home, the steps taking what lies across along with the reads (R1819, R1830, R1850). What is put
in is of two kinds: what physical space gives, laws, sizes, orientation and every comparison (R1956, R1957); and the
first page's premises, which are said of relation space and are premises, not gifts (R1957). Nothing more is put in for
the weight, which physical space has as a count of those places, a write's (R1924, R1968). That each place on a read has
one other across from it is said in the K places. That it changes without a jump and is, over all reads, one read comes
out, and so does that no place is preferred, no member among them, with a, b and c named so that each lies across from
the others. Said of a pair alone, the K places are that the K steps change nothing but the names, and a possible third
then comes to the same as mixture, that a read is every mixture of a and b; together they say that a and b recombine by
the turn (R1741, R1742, R1819). One thing is not known: why a shape held whole has the members it has. A read's
orientation is not a second (§5; R1770, R1771). Why a shape has its members is no question a read can put (R1764), and
its reason is not in the paint, which is the same under every count, nor in the total, which follows from the count.

a, b and c are three members standing relative to each other, the triangle's π/2 that configuration's total. Counted as
facings, π/2 each and laid side by side, they are another configuration (R1733), and which count is meant is for the key
of the kept reads to say (R1817). That the paint is the same under every configuration is partly true by definition, the
paint being what is pointed at, and bears on data only where data are shown to fall on one side. The pieces are
classical (loops that must multiply to 1, as exchange rates do; the cube's turns; the spheres' areas and the orthants';
nested spherical coordinates; the F law; a chart chosen freely and what is described indifferent to it; parametricity,
Reynolds 1983). The assembly is the series', not searched.

## 3. The read

The section goes in six parts: what a read is, the density a write lays K slots on that close into a ring (R1955); the
read by itself, with nothing said of what is read, and what breaks when one thing in it is changed; what the single
vantage forces, a point, a capacity and a map together, and what one write keeps; N, which is never read; where the
slots fall on a line, and what four of their edges, kept, tell, which K it is, and what the squeeze on that line is;
and what K slots hold, and what they are calibrated against. It ends with a drawing of a look.

**What a read is.** A read presents the whole, every way a and b stand, as the Cauchy density, dt/(1 + t²), in thumbs,
and has no concept of anything, K or N (R1955, R1881, R1584). A write lays its K places on it, from home to the
horizon, all at once, in the value physical space gives the thumb; the density map is the weight the K places share.
Neither the read nor the write is a value or a point in the relation space, which is what the arctangent, turning a
ratio into an angle, makes of it (R1540). The laying is one act, discrete, with no duration; what is continuous is the
density it is laid on, never the act (R1620). It is synchronous: whatever arrives lands in every slot of the layout in
one frame, not in a sequence or a lookup (R1541). The relation space is not walked, run, covered or indexed; nothing
goes some way toward the horizon (R1584, R1546).

*The read in the thumb, the write in its value* (R1955, R1881, R1950; Tom: "the read is in terms of the thumb, the
write is in terms of the assigned value to the thumb. the read has no concept of N, so it would not care about were
the Nexus is. that just separates K."). The read presents the Cauchy density in thumbs: home, the horizon and the
weight between, with no K, and no concept of anything. The write lays its K slots on top, in the value physical space
gives the thumb. The nexus is where the write's K is separated, half before and half after; it is nothing to the read.
The count and each slot's weight are the same in thumbs and in the thumb's value, so the value sets no K (R1939). What
is kept, one of K slots, and its log₂ K bits, are the write's; the read lays, keeps and marks nothing. The first page
is left in its own words, and its "every read has its K places" is said of the read done from physical space (R1958).

**K is laid on top** (R1950; Tom: "we have k discrete slots thats it. but a relation space creates the curviture. we
just overlay k on top."). Two things meet in a read–write pair, and each brings its own. K brings slots, a finite number
of them, each with a next, and nothing else: no curve, no weight and no widths. The relation space brings the curve,
which along a read is its weight, dt/(1 + t²), the same at every K and with no K at all (§10, "The fisheye is the curve
on one read"; R1690, R1937). Laid on it, the slots come out alike in weight and unlike in width along a straight line.
So that the K places are alike is said of slots laid on that weight, and is no property of slots by themselves: K slots
laid on two buckets are as discrete and have no curve.

*The density does not rest on K.* K is the write's (R1955), so the first page, taken by itself, seems to get the read's
curve from something of the write's. It need not. The other way round puts in no K: where a third is possible and reads
close, let moves that keep a weight take any place to any other, and the Cauchy follows, with room on it for every K
(R1904; argued, on Salzmann's theorem). So the density stands with nothing laid on it, and the write's K places are laid
on it. The first page's way is a swap for this one, and neither saves a premise; what does the work on the first page is
the move, which is of the whole relation space, and not the count.

**The relation space is the unit.** It is given whole and is indivisible: no part of it is that relation space, for a
piece loses home or the horizon, and with them the exchange that fixes the nexus (R1643). The K slots laid on it are
the write's (R1955); how many facings there are is the shape's (R1769). Which slot is kept is the play's (R1669), and
so is an address or an index into what is played (R1596). It is smallest as a unit, not as a size. Its ends are the
bit's 0 and 1 (§5).

**Throttled to K, not truncated.** A write lays K slots of equal weight on the relation space, each 1/K of the whole,
the first from home and the last reaching the horizon, so that the whole relation space is held at every K and only
the resolution changes (R1630, R1675). Nothing past an edge is cut away. The last slot's far edge is the horizon,
reached in K equal steps at 1/K of the weight each. That finitely many slots reach it needs nothing added: the horizon
is home's own other side (§5, "No join is put in"), and any law cut into K equal shares has it; how the weight is
shared among them is the Cauchy's. And infinity is reached, not resolved: past the last edge, distance is a writer's
to count (R1630). K is how finely the write is laid.

**A write's K places are a ring of K pointers.** The capacity is K pointers, each to the next and the last to the first
(how the ring closes is §5), and it is the single vantage's (R1703); the map has no pointers and makes none. Each
pointer points at whatever shows up there. What a write lays is that ring, K places and no more; the read has no
pointers and no K, and presents only the density (R1955). Joined, the ring has no first place, no last and no gap, and
it is still K places, discrete; the continuum is the relation space's, the map's and the paint's, what the read presents
(R1707, R1971, R1974). The map is the one on which such a ring lies evenly, each slot the last one turned (R1706).

**The read by itself.** The whole of a read can be put as two facts, and a capacity for the write that lays slots on
it (R1955), with nothing said of what is read (R1751). *It is densest at its centre*: with a side either way, the
density per unit of s is greatest there. *It is read evenly*: every slot holds the same share, and any place could
have been the centre, the read looking the same from there. The two seem to pull against each other. For the Cauchy
they are one fact seen two ways; for other laws they come apart ("What breaks with what", below). Density times width
is the same for every slot, so the slots are narrow near the centre and wide far out; and the peak is no mark on a
place, since every place has it when it is the centre.

Every place is one whole, a + b = 1. No place has more in it than another; what differs from place to place is only the
ratio of a to b, and that ratio is which place it is. So the peak can't come from the places. It is the density's, and
it goes where the centre goes. This is the same whatever a and b are (`any-centre.html`).

Let a and b recombine linearly (§2), which is what moves a centre. The densities that look the same from every centre
are then 1/(1 + αs + γs²), with two numbers free. A peak at the centre needs the density level there, so α = 0, and
falling on either side, so γ is above 0. What is left is 1/(1 + γs²), and the exchange makes γ 1: swapping a and b turns
it into 1/(s² + γ), the same only at γ = 1, which is the thumb at 1 (§2, "Its thumb is 1"). That is the Cauchy. Adding
is flat, a boost is least at its centre, and only the turn has the peak. The peak also tells a relation from two
buckets. Let b gain what a loses, the total kept: that is linear too, moves both ends and closes into K even slots, but
per unit of s its density, 1/(1 + s)², falls to one side of home and rises to the other, so no centre is a peak (§1;
R1681). On the chord it is the same all along, and there the Cauchy has no peak at home either, being 1 at home and 2 at
the nexus (§2). So the two are held against each other per unit of s.

*A renaming in place of the peak.* The peak can be had from the ring instead. Leave α and γ free, and let K steps, each
the same recombination, take home to the horizon. Together they take (a, b) to (−γb, a + αb). Only at α = 0 and γ = 1 is
that a change of names and nothing else, b for a and a for b, the sign saying which way round. So if going on past the
last place changes nothing but the names, the law is the Cauchy and no peak is asked for. That a ring closes is not
enough. Every α closes if what lies past the horizon is put back at home by undoing the K steps, but elsewhere the
putting back mixes a with b. At α = 2 it takes away a whole, which is the two buckets, and above 2 it is a boost. On all
of them a write's K places are alike, and, with γ = 1 as in the run, each law's median is at the nexus. A peak alone
leaves γ free, which the renaming fixes. So the renaming, and the peak with neither name preferred, are two ways of
saying one condition, and one of them is put in. Checked in symbols and to rounding (`runs/one-page/check.py`,
`runs/one-page/drop.py`). The laws and their three kinds are classical (Coleman and McGuinness 1991), and this use of
the renaming was not searched for.

*What α is.* Take two unit parts, and let them overlap by half of α. The square of a of the one with b of the other is
then a² + α·ab + b², so α is twice how far a and b are the same stuff. At 0 they share nothing; at 2 they are one stuff
in two lots, the two buckets. So *different* (§1; R1689) is α = 0, and the laws between run from the one to the other.
On each a write's K places stay alike, its nexus is the median, and it has a cycle with fair bits and a handover of its
own that leaves it unchanged (§5's is the one at α = 0). So the cycle does not pick the Cauchy among them. A third
member does, nearly. Let three overlap alike and read from a toward the place (βb, γc): on that read the overlap is α(β
+ γ)/√(β² + γ² + αβγ), which is α toward every place only at α = 0 or 2. So where a read is the same toward any place
across (§2; R1764), a and b are wholly different or not at all, and nothing between. That gives the quarter turn between
members too. At 2 it is the law that is the same every way and not the reach, which leaves 2 out as well (§2, "One
premise in place of two"). Exact (`runs/between-laws/check.py`, `plans/between-laws.md`); not searched for.

The capacity does the rest. K places with no last one close into a ring, the last slot turned into the first. The edges,
the nexus with its exchange, the far end reached in K steps, the bit and the want of a mean all follow, and none of them
asks what falls in a slot. The paint falls in the K slots, evenly or not, and is not changed by being read. So a read
can be understood completely with no idea of the paint. What is put in here, where one pair is read, is the linear rule
or what it comes out of (R1819), that the capacity is finite, and either that going on past the last place changes
nothing but the names, or a peak with neither a nor b preferred ("A renaming in place of the peak", above). For the
whole relation space it is a third possible and the K places laid on every read, and that neither is preferred comes out
(R1830). The size of K is left free, and the thumb only as a length. The price is the same fact turned round: no paint
could show it (R1695). Checked in symbols and in fractions; the pieces are classical, and that the peak picks the turn
was not searched for (`plans/read-alone.md`).

**What breaks with what.** The facts above are said one after another, and it is easy to take them for one. For a pair
by itself they come apart. Below, five things are changed one at a time, and each is held against the same six
statements. The K places in the table are a write's, laid as the K equal parts of the way from home to the horizon. On
two buckets a write's K places are alike too, laid elsewhere ("What α is", above), and so are those on the pair with a
name preferred.

| Changed | The law, per unit of s | The names swapped, nothing changes | Half the weight on each side of the nexus | Steps that recombine a and b, and keep the weight, take any place to any other | Densest at the centre, wherever the centre is | The K places weigh alike | Past the last place, only the names change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Two buckets for the relation | 1/(1 + s)² | yes | yes | yes | **no** | **at K = 2 only** | **no** |
| One a counted as two b | 1/(1 + s²/4) | **no** | **no** | yes | yes | **at no K** | **no** |
| One place, the nexus, given more of the weight | (1 + s)²/(1 + s²)² | yes | yes | **no** | **no** | **at K = 2 only** | **no** |
| A wave of 8 laid on the law | the Cauchy's, times a wave | yes | yes | **no** | **no** | **at K = 2, 4 and 8 only** | **at K = 2 and 4 only** |
| The join cut | the Cauchy's | yes | yes | **not past the ends** | **not at the ends**, which have one side | yes | **nothing goes past** |

The relation's own law, joined, keeps all six. No row loses one thing alone, and no two rows are alike.

- *No place preferred and no member preferred are two statements.* Where a third is possible both come out of the K
  places (the first page). In a pair either can go without the other: the second row prefers a name and no place, and
  the third a place and no name.
- *The nexus says least of the law.* Half the weight lies on each side of it in four rows of the five, as it does under
  every weight the exchange keeps whose whole is finite (§2, "The nexus is the stage's median"). The one edge a write at
  K = 2 lays is the nexus, so three of the four other laws pass there.
- *The last statement goes in every row.* It has to. That K steps change nothing but the names is what is put in for a
  pair, with mixture (the first page), and those two leave the relation's law and no other. The K places at every K
  leave no other either, but one K does not show it: the wave passes there at 2, 4 and 8, and in the last column at 2
  and 4, where a turn by one K-th of the way keeps it.

So a check that finds the nexus where it should be, or that is made at one K, is a weak check of the rest. This is said
of a pair alone. With a third possible one K is enough (§2, "One premise in place of two"), and the wave has no room.
It says which statements go together, and not why any of them holds, nor anything of the world (R1695). Exact
(`runs/read-alone/breaks.py`, every K tried to 32, and to 5,000 by the first place alone); the laws are classical, and
the table was not searched for. The pages that show each row are `any-centre.html`, `tipping.html`, `swing.html` and
`join.html`; what else can be dropped is in the first page's table.

**Nothing picks a point.** A thing faces, and the single vantage inherently forces a selected point (R1701, R1703): one
vantage holds one hemisphere, no size and a finite capacity, and the forcing is the vantage's, never a thing's. The
direction faced is the orientation, and it sets which end is home, all a, and which the horizon, all b (R1744). In
ratios nothing more is needed: the nexus, s = 1, and the density carry no scale and no point; the density is what the
read presents, had by physical space as a count of a write's places, and its law rests on what is put in for the read
(§2; R1850, R1924, R1968). The single vantage forces *that* a point is selected: K slots must have edges, the first of
them, at K = 2, the nexus. They leave nothing of a continuous paint unheld, so whatever arrives is in some slot, moved
or still. That the slot it is in is *kept* is the write's, and put in beside the read (the first page; R1847). Which
slot is kept is the play's: the write's tip comes from outside (R1669).

The thumb is the gap between the pivot, where a read is taken from, and the picked point, and it is the read's unit,
what the read is counted in (§5a, §7; R1822, R1757). As a ratio it is 1, one of a counting as one of b (§2; R1761), so
laid from home it ends at the nexus, the selected point. After a write, home goes to the middle of the place that was
kept (the first page; R1847, R1882), and the thumb does not say where home goes: the gap from the old home to the new is
home's step. Only by the handover, which is put in, does the old nexus become an end of the next read (§5, "The
handover"). Nothing picks the thumb. The single vantage forces it (R1701, R1703), so it is never a choice, and never a
length the read holds; it is the Cauchy's scale parameter only where amounts are laid on. "Take any point; from it pick
another" (§7) describes the outcome, never an act. Classical: a finite-state system on a continuous input must quantize,
and which cell is kept is the input's.

The single vantage declares nothing beside what the first page puts in (R1885). The nexus is the stage's median, a
result, and it does not stand for where a thing is: that is the middle of the place that was kept, put in with the
write. The dual vantage declares one thing more, that the thumb is a length, B = A, and draws it as a radius (§6, §7;
R1766).

**The Cauchy is the read's mechanism, said as a weight** (R1878, R1702; Tom: "the cauchy is component of a large
mechanism. it can't be pulled out as a stand alone part. it is the mechanism."). The discrete meets a continuous stream
at a read and its write, and the finite capacity there is the write's (R1965, R1972). The Cauchy is not one part of the
read, made by another part. The ratio, the join, the nexus, what lies across and the steps that keep it, of every size,
come with it, all together and none first. The K places do not: they are the write's, laid on it, and it has even room
for them at every K (R1965). Pulled out, as a curve on a line with two ends, no step leaves it as it was. Joined, and
read as b/a, its steps are relations composed. It does not say which K, where home is, or what is kept.

*Capacity, thumb and map, one package.* They come together in a write, none first (R1702, R1965). A read has the thumb
and the map and no capacity: the density in thumbs, the same at every K and with none. The capacity is the K places,
joined, with the steps from each to the next. The thumb is the unit they are counted in, from home to the nexus. The map
is the weight. A single vantage that is to write has all three (R1703). The slots need the thumb: they must have edges,
and at K = 2 the one edge is the nexus. The thumb is 1 with no slots, since neither a nor b is preferred (§2; R1761),
but nothing selects the point where it ends except the capacity. The slots need the map, to be equal shares of
something, and equal shares are laid about a unit, so many of them. The pattern is §5's, a bit and its relation space
each implying the other (R1645). The package is the reading of classical quantization.

Capacity alone does not say which map, since any density can be cut into K equal shares. With a third possible the K
places laid on every read have the Cauchy at any one K (§2; R1830, R1850). A pair with no third has it where, at every
K, K steps that recombine a and b change nothing but the names (above). Or it has it by the cycle repeating with §5's
handover, the kept slot laid over the whole again, the Cauchy being the one map the same after it (§5; CBU; Chin, Jung
and Markowsky 2019). That handover is the turn's own: each law between has another, which leaves that law as it was
("What α is", above). So this is §2's premise stated as the cycle's.

*What comes back from the weight.* Take the weight and nothing else, and make the two ends of its line one place. The
moves that keep it, make no jump and turn nothing round are the steps along it, one for each share of the whole. That
much is so of any law. What only the Cauchy has, from whatever home and by whatever thumb, is that its steps keep
crossings, so that a place on it can be read as the ratio b/a. Counted from home by a thumb of 1, each step is then a
relation composed, s to (s + t)/(1 − st). K of them, each a K-th of the way, end at the horizon at every K, and half
the weight lies each side of the nexus. Of the normal law, the logistic and two buckets, tried beside it, none has
steps that keep crossings, and that no other law's do is classical (§2, "Where the weight comes from"). With the join
cut the steps go: a move of the open line that keeps the order and the weight below each place moves nothing, and that
is so of every law with some weight all along (`runs/read-alone/whole.py`).

`mechanism.html` shows it. A weight on a line, with a spoke to the edge of each place, is rolled up along its spokes
into a ring. At a step the places go on by their weight, and the spokes turn as one piece, which is relations composed.
Under the Cauchy no spoke leaves its edge, at any K from 2 to 32. With the ends apart the last place has nowhere to go.
A bell curve or two buckets goes round too, and at every K but 2 its spokes slip off the edges. The page counts from
home by a thumb of 1, so a Cauchy laid by another thumb would be shown slipping, though its steps keep crossings.

*What it is not.* It is the read's mechanism and not the whole cycle's: K has to be found (§4; R1875), home comes with
the orientation (§5; R1880), and keeping a place is the write's. §5a's mechanism is another, what drives a thumb. And
saying it takes away nothing put in. That a third is possible and the K places, with what lies across taken along, are
put in as before (R1850, R1695). Physical space has the weight as a count of those places, a write's (R1924, R1968).

**The thumb ends at the nexus.** The single vantage gives neither member a size (§6), and its one reference is the
thumb. Laid from home it ends at the nexus, a = b, s = 1, which is the stage's median (R1580, R1822): half the weight
falls where b stands below a and half where it stands above, whatever N. So the thumb is a gap and the nexus a place,
the one at the other's end. The nexus has no unit, needs no B = A, and is unmoved by the exchange; and "nearer than a
thumb, or farther" is one bit, a write at K = 2, whose single edge is the nexus (R1644, R1677). A cycle that reads in
halvings, its first slot the whole with its edge at the join, meets the nexus again and again: a share crossing it is
missed far more often than one crossing another place, 0.016 to 0.026 of crossings against 0.006 or less, and a cycle
whose first slot's edge is elsewhere marks that place instead, at the same depth (`runs/nts/nts3.py`, `nts4.py`). Two
equal amounts are the same nexus once sizes are given, a step toward the dual vantage. Where a passage speaks of where
the thumb is, or of what lies on each side of it, the place meant is the thumb's end.

**One write keeps log₂ K bits.** A write lays all of K on the read in one act (§10; R1780; R1955), so what it keeps is
which of its K places, log₂ K bits (R1821). At K = 2 that is one bit, which side of the nexus. The same slot can be had
by log₂ K writes at K = 2, a bit each, where K is a power of two (§4, §5); for another K by writes of its factors, one
inside the last (§15b). A byte is one write of 256 slots or eight writes of two, each with its read. The two differ in
how many acts they take and in what each act needs held, 256 slots or 2, and not in the slot. The bits are the length of
the record. How much of them is news about the paint is less wherever the paint leans ("The capacity is spent two ways",
below).

**N is never read, only K.** N, how many things lie out there, never enters a read, and nor does how much there is.
The reason is not that N is hidden. A and B are continuous streams, so there is no N in them to know: a count comes
only where a stream is cut into parts, or where writes are kept and counted. The one count there is K, and it is the
write's (R1843, R1955). The slots, their edges and their reach follow from K alone, and an act costs the same whatever
N (R1658, R1675). So K is not based on N: it is simply the capacity to read, not a part of N and not sized by it, the
same K over a paint of any size (R1730). Nor does pointing need N. The relation space is always the same and is not N;
N is what it points at (R1728). Neither member is sized, the ratio b/a is the same when both are scaled alike, and a
proportion points into N whatever N is, as a quantile does. N enters only where a proportion is turned into a count,
and that step is never the read's (R1729): N is counted, as the record of many writes, or declared, B = A, the dual
vantage's (§4, §6). This is the **cull**: the Cauchy holds K, not N (R1575). **Checked**: a ring of 23 tools held the
same at every N from 100 to 10¹⁵ and without end (`ring.html`).

**Where a stream comes in parts.** Some do, as light does. Then there is an N, and the read never asks it: the slots
are the same. What changes is what can land in them. A and B that come in n whole parts between them stand in n + 1
ways and no more. Three parts can land in 4 of the slots at K = 8, seven in 6, and from 11 parts on in all 8 (counted,
`runs/no-count/check.py`). Two continuous streams can land in every slot at every K. So a stream in many parts is, to
a write of few slots, like a continuous one, and this too asks only how n stands to K. That the streams are continuous
is the paint's, and is put in, not shown. That the relation space has no gap is its own, whatever is laid on it (§2).
And being continuous takes away the count, not the amount: a stream with no N in it can still be so many litres. That
neither a nor b has a size comes from elsewhere, neither being preferred (§2; R1843).

  *City blocks* shows it (`city-blocks.html`, `runs/city-blocks/blocks.py`). A walk of n whole blocks, some east and the
  rest north, ends at one of n + 1 corners, and a place of the K with no corner in it is one no walk ends in. The
  narrowest places are the two beside the nexus, each t/2 of the whole wide, t = tan(π/2K), so 2/t parts, about 4K/π,
  are always enough; the counts say as much, or one fewer (every even K to 128). Below that one part more can lose a
  place: at K = 8, nine parts land in all 8 and ten in 7. Over an open field every place can be ended in.

**The river and the reservoir.** A picture for the throttle (R1678): N is a river, flowing continuously, the play's; K
is a reservoir, the relation space laid in K slots of equal weight, the whole river held at every K. The reservoir is
not a volume (K is a count of slots, with no unit) and does not fill over time (the read is one act; what builds up is
the record of writes). What keeps the river throttled is the exchange, folding the far field onto the near so that half
of an endless river stands each side of the nexus. No water device does that: a spillway holds a level by throwing the
excess away, which the Cauchy never does; a valve meters a rate, and a read has none. The picture is a picture only.

**A far field never outruns the read.** However large the far side grows, the stage's median stays at the nexus (the
exchange), the far field is read at once in ratios, and heavy tails make a carried mean fail, never the median
(R1609). The K slots do not change as the far side grows. What grows is what it takes to place a thing out there: the
bits go as the logarithm of how far it is ("The write's unit is the map's", below), so a list kept in doublings has a
count per unit that falls as 1/s (R1608). Less of the far side is counted, and more read in ratios. This is a law of
its own, kept apart from the holographic bound's area law and ordinary matter's volume.

**Where the slots fall.** The edges lie where the weight's share reaches j/K. Their positions in ratios are written, by
the dual vantage, s_j = tan(jπ/2K), and only home and the nexus are rational (Niven; CBU run 6). Scaled by the thumb
they run from about π/(2K) to 2K/π thumbs, centred on the nexus on a logarithmic scale (R1629): the reach spans a
factor (2K/π)², and the step at the nexus is about π/K. At K = 256 the edges run from about thumb/163 to 163 × thumb.

**The stretch tells K.** Laid on a straight line, the K places swell toward the horizon, and as much at every K: alike
in weight, wider on the line. Any four edges in a row, held on the line, tell K exactly, with no home, no size and no
count of the rest. Edges evenly spaced tell none. It is the K that was laid. Which K that is comes from the swelling
too, once physical space says how much of it matters (the next passage; R1870). Held edges are kept places and so a
record's: a read is one act and never names its edges (R1643, R1796), and what four of them tell is the record's too.
The swelling is 1 + s² at the slope s, §2's density turned over, so half way round to the horizon a place is twice as
wide as the one straight ahead (2.02 at K = 8). A drawing that keeps the middle place one width at every K moves in as
K grows, and only leaves the swelling out of the picture (`swing.html` shows both). What tells K is the edges'
cross-ratio, (e₃ − e₁)(e₄ − e₂)/((e₃ − e₂)(e₄ − e₁)). It is 4/(3 − t²), t the slope of one step, tan(π/2K) as the dual
vantage writes it: 2 at K = 2, 1.351 at K = 8, and 4/3 where the edges are even, which no K gives. It is the same
wherever on the ring the four are and on whatever straight line, the chord a + b = 1 among them. Three edges tell
nothing, and four have no other number that a change of line leaves alone; so from a few places on a line and nothing
else there is no other way to K. With more known there are other records: the places counted right round (R1814), or
one step where home and the thumb are known; and in the write K comes from home's last step (§5). The swelling is a
poor gauge of a large K: to tell K from K + 1, four kept edges have to be placed to about one part in 900 of a place's
width at K = 8, and one in 55,000 at K = 32. That a cross-ratio is the same on every line is classical (Möbius 1827);
that four kept edges tell the K they were laid at was not found in three searches. **Checked**
(`runs/read-alone/stretch.py`).

**K is when the fisheye stops mattering** (R1870). Relation space does not give K. It gives how the places lie at each
K, and every K holds the whole (§4; R1796, R1803). The *fisheye* is the swelling as one place shows it, the ring seen on
a straight line, and it is there at every K. K is the first count at which the fisheye in the place next to home is no
more than the paint's threshold, past which whether the places are discrete or continuous makes no difference in the
paint (§4, "What K is"; R1876). How the fisheye falls as K grows is relation space's: the outer half of that place,
alike in weight with the inner half, is wider than it by √(1 + t²) − 1, t the slope of one step. That is 8.2% at K = 4,
2.0% at 8 and 0.12% at 32, and for a fine read π²/(8K²), half as much again as the quantization loss. The scale and the
threshold are physical space's (R1810). In a cycle home's last step sets the threshold (§5, "The two ways to K are one";
R1871), and that is the paint's side too, as any way of finding K is (§4; R1874). With the threshold at a tenth K is 4,
at a hundredth 12, and at a thousandth 36. Where it is an amount, the scale K divides comes in, and K goes as the cube
root of how many times that amount the scale is: 10 at a thousand times and 99 at a million. Where the threshold was
taken to be a thing's own noise this was the noise hypothesis, retired: on the one model tried, whose count is handed,
the noise taken as a share or as an amount failed, and the classical width rule accounts for the result, the fisheye
against a fitted part of the noise's square being that rule in the fisheye's words (R1871) (§4, "The noise hypothesis,
retired"). A larger K hides the fisheye there and never takes it out of the ring. Half way round to the horizon a place
is about twice as wide as the one next to home at every K, and the fisheye in it falls only as 1/K. Of the last two
places before the endless one the outer is nearly three times as wide as the inner, however large K is. But any place
can be home (§2; R1824), and the fisheye next to it is then the same.

Three things go with it. That K is the *first* such count is part of what K is said to be, since every larger K passes
too; what would stop a thing there is not said (R1811). *Its halves* are a choice of measure: held against the next
place over, the same share takes twice the K. And nothing laid at K shows its own fisheye. The two halves are places
of a write of 2K, so only a finer one tells them (R1804). All this is of a K that is found, and not of a count that
stands in a thing's law already, as a crystal's six directions do (R1811). The pieces are classical, and the reading
was not searched for. **Checked** (`runs/read-alone/matters.py`).

**The squeeze completes the stage** (R1873). The stage's places are alike, and on a straight line equal steps never
reach the horizon. Squeezed, however lightly, they reach it and come home. The squeeze is in the step: from s the next
place is (s + t)/(1 − κ·s·t), where t is the step next to home and κ is how strong the squeeze is. At κ = 0 the steps
are even and never arrive, and under 0 they stay short of a place they never pass. Over 0 they arrive, however small κ
is: the step of K = 8 is at the horizon at step 8 for κ = 1, and at it or past it by step 16 for ¼ and by 79 for a
hundredth. Whether they land on it, and on home, is for "Joined at any count", below. The going on along the line is a
record's, and a write's places are laid at once (R1872, R1955). The squeeze is not added. It comes with K places that
end at what lies across and come home after as many more, since no other step that takes mixtures to mixtures does that
(exact). How strong it is on a line is only the scale, which is physical space's: at κ = r² the step is the stage's own,
with the line counted in lengths of 1/r (exact). By it a play with no end is held whole. Half the stage holds the play
out to one scale, and the other half holds all the rest, with the nexus between them. The play is not changed (§5, "A
paint on the stage"), and one that goes round as the places do, as a wheel does, is not squeezed at all. The fisheye is
this squeeze seen in one place.

*An uneven one is the play's.* The stage's squeeze is even everywhere, since any place can be home (§2; R1824), so one
that is stronger in some places than in others is always the play's. An even one may be the play's too, and no record
tells it from the stage's. Whether an uneven one could hide, the places still seeming alike, was tried in a made-up
world (IVG). Two things are let go together on a road. The gap between them is b, and how much it opens for a step of
road is a. Empty road adds to b/a, and what is there takes from a/b, which draws the two together. Home is where they
meet, and what lies across is where the gap stops opening. Let any two come home after the same length of road, wherever
they are let go, and let what lies across be half way. Then the pull is the same everywhere (exact). From each place
take the gap half way on of two let go there. As the place is moved that gap changes by two parts, and each is 0 because
what lies across is half way, once on the way out and once on the way home. So it is the same from everywhere. How much
the gap between any two opens is then a fixed number of times what it was half way back, with the sign turned, and a
pull that does this is even. Coming home is not enough by itself. A pull twenty-five times as strong at one place as at
another brought every two home after one length, and what lay across was then off half way by up to two of the sixteen
places at K = 8. None of 2,000 made-up pulls hid, nor any of the ten that came nearest when a search pushed them. With
a, b and c no half way need be asked for. If going on along every read comes home, what is there is even, for anything
smooth (Pries 2009; Green 1963 where all come home after one length and none crosses itself).

That a pair's pull has to be even is known in other words, for a pull that is nowhere 0: of all smooth round outlines
with a centre, only an ellipse is cut into four equal parts by every two of its diameters that lie across from each
other (Alonso and Benítez 1997, as given by Balestro, Martini and Teixeira 2019, Theorem 5.3). This use of it was not
found in two quick searches. The world is one we made up, and is no evidence about ours, about gravity or for the
stage. What the squeeze may be in the world is left open. **Checked** (`runs/read-alone/squeeze.py`;
`runs/ivg/ivg.py`, `plans/ivg-plan.md`).

**Joined at any count.** Let one and the same step take each place to the next, and let the last step land on the first.
Then the places swell on a straight line as a ring's do, whatever the count. Even steps never come back, nor do
doublings; only a turn does. And the count needs no formula: a record that holds any four edges in a row can go on by
the same step, out past the end of the line and in at the other, and count until the first comes round. For the K places
laid on a read that is 2K: K out to what lies across, and K home. The going on and the counting are the record's; a
write's places are laid at once (R1643, R1814, R1955). The joining by itself is not enough: a row of even marks whose
last is only called next to its first has one step unlike the rest. A step here takes every mixture to a mixture, as a
read's does (§2), and a line has only three kinds of it. Their fours have one number each, wherever the four begin: 4/3
for even steps, under it for doublings and their like (9/7 for 1, 2, 4, 8), and over it for a turn. A turn comes home
after N steps at certain steps only, and the K places are one of these, the one that does so the first time round. What
is counted is the places laid. How many things a stream holds never enters, and the edges are the same whatever that
number is (R1730). The three kinds, and that a step which comes home is a turn, are classical; the use made of them here
was not searched for. **Checked** (`runs/read-alone/joined.py`): in fractions for N = 3 to 120, and by going on from
four edges for N = 4 to 200, 997 and 1000 (`four-edges.html` shows it).

**Four edges tell where the vantage stands.** Two places side by side on a line look alike only from where the
distances to their two outer edges are as the two widths, and those places make a circle (Apollonius's). Three places
in a row give two such circles. For the edges of a ring the two cross, once on each side of the line, and from either
crossing every later step looks the same. So four edges held on the line, kept places and so a record's, tell the
vantage's place with K: the spot on the line straight ahead of it, and how far off the line it stands, all but which
side it is on. Even steps have two straight lines in place of the circles, which never cross, and doublings have one
circle inside the other. So what never comes home has no place off the line from which its steps look alike. A read is
one act and never names its edges (R1643, R1796); the edges are a record's, and so is what they tell. Three things are
not told. The spot straight ahead is the line's and not the read's home, since any place can be home. The distance
comes in the widths on the line, and is a length only where the line is measured, so nothing is sized by it (R1674).
And the place goes with the line, as K does not: the same four in a picture of the line tell the same K and another
vantage. It is told as well as K is and no better: the vantage is out by the share of its distance off the line that K
is out by of itself. The circles are classical; that four kept edges give the vantage and the K together was not found
in two searches. **Checked** (`runs/read-alone/stands.py`): in fractions, on 3,000 vantages and lines got by chance.

**Equal slots carry the most.** Slots with equal shares of the paint carry the most bits, the quantile quantizer's
classical result. The stage's slots have equal shares of the stage, so they carry the most only as far as the paint
falls as the stage does: of a paint that leans toward home, 2/(1 + s)³, they carry 0.811 of a bit at K = 2, where that
paint's own halves would carry 1. **Measured** (BIT run 1, on LIGO's strain and KiDS's galaxy shapes, K = 2 to 64): the
Cauchy's slots, fixed from K alone, came within 3·10⁻⁵ to 2.6·10⁻⁴ bits of log₂ K; the chord's equal steps, rational and
π-free, fell short by up to 0.03 bits (exact limit 0.0310378, which is (4G/π − ln π)/ln 2 with G Catalan's constant;
EUC); and the doublings about one bit lost a doubling of K past 16 (R1644). When data are counted in slots, exact ties
at an edge a symmetry fixes must be allowed for: 553 KiDS float32 ratios sit exactly on the nexus, and numpy's tan(π/4)
is one unit in the last place below 1, where the π-free nexus is exact.

**What K slots hold of the whole.** A write of K equal-weight slots keeps the share sinc²(π/2K) of what the whole
relation space holds about where the nexus sits (its Fisher information, ½ under the weight): 8/π² for one bit, 0.95
for two, 0.997 for four, rising as 1 − π²/(12K²) (KAL's closed form; checked to 15 digits at K = 2 to 64). The slots
need no total; the share does, since it is stated against the whole, and as a ratio of two informations it is the same
in every chart. The median's 8/π² (§2) is its K = 2 case, and so are the price of a bit met in AUG's dipole and BTL's
loops; XTL's and CRS's are the same computation on other paints, an exponential tail's (ln 2)² and a power law's,
which depends on its window (`plans/information-theory.md` Part D).

**A fine read misses least at the Cauchy.** Lay K places of equal weight on any law, and take the share missed of what
the whole holds about where the nexus sits, as above. As K grows, K² times that share tends to (1/12)∫h″²/∫h′², where
h(x) is the density per unit of ln s at the place with a share x of the weight below it, 0 at both ends. In sines, h = Σ
cₙ sin nπx, that is (π²/12)Σn⁴cₙ²/Σn²cₙ². So it is never below π²/12, which is Wirtinger's inequality (classical), and
is π²/12 only for h = c sin πx, which is s = t·tan(πx/2)^k: the Cauchy, up to a thumb t, 1 where neither is preferred,
and the power k that §2 also leaves over. Two buckets have 1 in place of 0.822. This asks nothing of mixture or of a
ring. It holds for a fine read and not for few places, where a law with its corners at the edges can lose nothing. It is
a property of the stage, not a reason for it, since nothing in relation space tests how much is missed or brings the
least about (R1810, R1818). The inequality is classical; that it singles out this law was not found in three searches,
so it is new as a small result on that thin search (R1806; `plans/between-laws.md`).

**Calibrated against the map.** The Cauchy is a density map, and what it gives is something to calibrate a capacity
against (R1700): K slots, each 1/K of the weight, their edges laid from the map and K alone. Which slot a ratio is in
is told by signs, with no total and no π: the handover's where K is 2ⁿ (§5), and otherwise the crossings in K
relatings (§4, "Which K it is"). The calibration is against the stage and never the paint, so it is the same whatever
arrives, moved or still, and whatever N. Four things follow from holding the map this way. Each is an identity or a
classical theorem, and each has had a first working, in exact fractions or to 30 digits, in
`plans/calibrated-capacity.md`.

- **The capacity is spent two ways.** For a paint ν on the stage μ, with p_j the paint's share of slot j, log₂ K = H_K
  + D_K exactly: H_K the bits the kept slot carries, D_K = Σ p_j log₂(K p_j) the paint's lean, its relative entropy
  against the stage as K slots hold it. An even paint fills the capacity and says nothing of itself (D_K = 0); a paint
  that always arrives in one slot leaves the write nothing (H_K = 0, D_K = log₂ K). D_K never falls as K doubles and
  rises to D(ν‖μ): for Bayes–Laplace 0, 0.0213, 0.0293, 0.0315 bits at K = 2, 4, 8, 16, to 0.0323 = (ln(π/2) + π/2 −
  2)/ln 2; for 2/(1 + s)³, which the exchange does not keep, 0.189 at K = 2, to 0.311.

  What a record learns of the paint is this lean: the chance that an even paint leaves a record with these slot counts
  falls as 2^(−n·D_K) in n writes (Sanov 1957; Stein's lemma, Cover and Thomas 2006). The stage is the reference that
  entropy on a continuum needs (Jaynes 1963, 1968, the limiting density of discrete points).

  The shortfalls from log₂ K measured above are D_K for those paints; a test that asks whether a stream falls as the
  Cauchy measures D, the play's lean, and never the stage.

- **Recalibrating is a Möbius map.** A calibration is a pivot m and a thumb c, and the ratio against it is w = (x −
  m)/c. Recombine the two parts by any real Möbius map g that keeps the order: the pivot and the thumb go to g(m + ic)
  (McCullagh 1992), the density's form c dx/((x − m)² + c²) is unchanged, and the new ratio is the old with one
  relation composed, w′ = w ⊕ τ, τ the same for every x.

  So two calibrations differ by three numbers and no more: a pivot moved, a thumb changed, the slots slid. These are
  §2's three ways of composing, adding, scaling and relating, each doing one part of every recalibration (classical:
  Iwasawa 1949). The Cauchy family's closure under Möbius maps, which classical has as a fact about a family of laws, is
  here the set of all calibrations of one map. K slots land on K slots only when τ composed K times is home or the
  horizon; otherwise they are slid. Checked exactly on 209 maps.

- **A still paint and a moved one.** With the pivot, the thumb and K left as they are, a paint that has not moved
  leaves the same slot, and a change registers only when an edge is crossed.

  Under the handover it is otherwise: a paint that has not moved leaves another bit at every pass, the next digit of
  its address, and the digits do not end. Of 294 fractions none came to home, the nexus or the horizon in 11
  passes, and each one's bits were the binary digits of its weight fraction (classical: Niven; the doubling map); the
  exact remainder is a fraction twice as long at each pass. So the cycle's writes do not need the paint to move.

  A finite capacity laid on a continuous paint leaves a remainder at every pass, and under the Cauchy the remainder
  stands on the same calibrated stage (§5), so one calibration serves every pass. A lean is paid in the first passes:
  Bayes–Laplace's carry 1, 0.979, 0.992, 0.998 bits, and 0.99999 at the eighth.

  That a paint moved shows as digits that differ on a second reading; that it has not moved is never shown, only
  bounded, the bound halving at each pass. This gives no tick: a pass on a still paint writes as a pass on a moved one
  does.

- **The write's unit is the map's.** A write keeps one of K calibrated slots, so its unit is one of K, the same at every
  pass and under every paint. On a still paint n passes are one write of 2ⁿ slots (§5), its last finite edge 2·2ⁿ/π
  thumbs out, 163 at n = 8; a paint that moves between passes breaks the compounding: the passes follow it for a few
  acts, and then say nothing of where it is (the first page; §5, "How much of the record is enough"). To place a thing d
  thumbs out to within a thumb takes K = (π/2)(1 + d²) slots, about 2 log₂ d bits. This lands on the step and the reach
  as they are already tied (R1659) and adds only where the unit comes from.

  *A lamp and a long road* shows it (`lamp-post.html`, `runs/lamp-post/lamp.py`). The post is the thumb, its foot home
  and the level the horizon; the lamp is tipped by K even clicks, and all that is kept of a parcel on the road is the
  click that lights it. The patch a click lights from e posts out is t(1 + e²)/(1 − e·t) posts wide, t one click's slope
  (exact), so twice as far takes about four times the clicks, two doublings. The figure is the slot's width at the
  thing; for the slot it lies in never to be wider takes a little more, 1.24 times as many at 4 posts and 1.06 at 16.
  Cut the road into even patches instead and distance costs nothing, but the road has to have an end, and past it no K
  places anything.

**A look and the turn.** One read presents the whole relation space, home to the horizon, and one write lays its K slots
on all of it, as "Throttled to K", above, has it (R1955); a look that holds half of it is a drawing's, not the read's
(R1813). The page `k-capacity.html` lays the relation space as a fixed hemisphere about a pivot and a look as one
hemisphere from it. The turn at the pivot, a unit pair (p, q), moves only the look's centre, and once round it carries
the centre over the whole relation space, equal turn equal weight: from the turn, t = q/(1 + p) and u = t/(1 + √(1 +
t²)) give b's share (1 − u)/2; back, all in fractions, u = 1 − 2x, t = 2u/(1 − u²) and the pair ((1 − t²), 2t)/(1 + t²).
Facing behind, (−1, 0), there is no centre: halving the turn has two answers, and the centre goes from all a to all b
there, the join (R1704). The look holds half the relation space about its centre, laid as K equal arcs, so a slot is 1/K
of the look and 1/2K of the whole, once round the turn is 2K slots, and one slot among K is log₂ K bits. A turn of one
slot is the quarter turn (0, 1) halved, (1 + p, q) made a unit, once for each doubling of K: a root a halving, no angle.
Near an edge the look's slots run through the join. Laid flat on the line ahead, slot j meets it at the slope of its
turn from straight ahead, which is the games toolbar's layout: on a strip 2.4 radii either way 2 of 2, 2 of 4, 6 of 8,
12 of 16, 24 of 32 and 48 of 64 slots fall. So on the page the whole takes two looks. The factor of two is the drawing's
choice, the inner hemisphere holding the whole in a half turn and the turn needing a whole one. Two looks back to back,
as drawn, show the 2K equal slots that one write of 2K lays over the whole, so a look drawn at K is half of a write of
2K and as fine as that write is.

## 4. Things are writes

The section goes in six parts: what a write is, and what making one does; how reads are put together into a write; the
record writes build; K, what it is and what read and write share in it; the quantization loss, what a write of K slots
misses, and what it comes to in an aggregate; and where a thing's K comes from. It ends on how things aggregate, which
is not known.

**A thing is a write.** "Thing" is said in two senses (R1884). A thing stands at a place on the read, holds still or
moves, and a write is kept of where it is. And a thing with a size is itself a write, since its size is what no read
holds. Where nothing is said, the first is meant. This passage, the section's title and its last passage, on how things
aggregate, mean the second. A relation space is continuous and read; a thing is discrete and written: the slot kept, the
bit left, and the record those build. The smallest slot kept whole is one bit (R1679); how much of it is kept can be
less (below; R1750). No thing reads, and the structure of §1–§3 does not come from things. Carrying a thing into the
read, as if it read or owned the relation space, is the confusion this division keeps out.

**What counts as a write.** A write is what the reads do not hold, kept in the world whether or not anyone knows it
(R1746). A stone is one: a thing with a size is a write, whether or not it is measured (R896). What living things do,
consciousness, ideas, mathematics as something people do, love, is out of scope, and nothing here is said of it (R1747).
A number in a unit is an amount and never a write; a count gives a size and does not write one; and a convention or a
frame is never a write (R1421, R1176, R1175). The slot a cycle keeps (R1664) is a write when something in the world
keeps it, as a scattered photon keeps which path an atom took (§15). Where nothing does, it is the mathematics of what a
write would have to keep, and the bits this paper takes from data by running the cycle on them are bookkeeping about the
data. A write need not have mass (R1463), and there is no write without a read, nor a read without its write: the pair
is read–write (R1128, R1972). What making a write does is below (R1748); what does the keeping is known only where the
other party can be named, and what rests on it stands provisionally (R1713).

**What the reads do not hold** is of two kinds (`plans/what-is-a-write.md`). One is *which one of K*. The handover lands
s and s ⊕ 1 on one ratio (§5), so the next read is of that ratio, and not of which of the two it came from. The other is
*the size*. A ratio is the same for two amounts, A and B, and for every multiple of the two together, so what is read is
the ratio and no size.

The first has to jump. Go once round the ring of ratios handed on, and the ratio before has gone one K-th of the way
round; so no rule names the slot without a break, and the breaks always come to one slot in all. Open the ring and
there are K unbroken rules; join it and there is none, so it is the join that does this, with no total and no weight.
The size need not jump: the sum A + B names it, unbroken from home to the horizon. It jumps once it is counted in a
unit, the count the times round and the ratio left over the next read. So a slot is discrete by itself, and a stone's
size is not made of steps until someone counts it. The mathematics is classical (coverings of a ring; a quotient and a
choice of representative; the unit as such a choice); the one wording for both was not found, on a thin search.

**Making a write passes something on; it makes nothing new** (R1748; `plans/kick.md`). What a thing stops holding,
something else in the world holds. The case worked is a kick, one ball striking another head on (§14). Equal balls
swap: each leaves with the motion the other brought, so one ball alone no longer shows how it came in, and the other
holds that. If they stick, the two together no longer show how fast they closed, and their warmth holds it. In a
contact the write also turns closing into leaving, which in relation space is one crossing of the join (R1946); head
on there is nothing between none and one, and a graze has the one with as little motion in it as you like. That the
total is kept is a law of motion put in, and relation space does not give it.

A pull passes motion on and makes nothing new, as a kick does, but a little at a time (R1749; §13). Along its own push
it turns the motion over, by as little as you like. Only head on does anything jump: the thing comes back, or it does
not.

**A write can be kept in part** (R1750; `plans/record-in-part.md`). A photon that scatters off an atom going two ways
at once may only half tell which way. How much is kept is a share, from none to all: how far the photon has been
turned. A part kept is not a whole one kept now and then, and measurements tell the two apart (§15). What is kept is
kept between the two that met: the atom no longer shows its whole two-way pattern, the photon by itself does not hold
what is missing, and the two together have lost nothing. One meeting seldom keeps the whole. Many come as near to it
as you like, and so a stone, met more often than can be counted, is written whole for any measurement that could be
made, with many things each holding part of the same record. Nothing jumps when a part is kept; the jump is where the
photon is read and one of two answers is left, and how one comes to be left is not said here.

**Reads are synthesized into writes.** A write, where it is a slot kept, one of K, holds log₂ K bits. It can be laid in
one act, and it can be put together from log₂ K acts at K = 2, a bit each: a byte, a write of 256 slots, is one act of
256 or a synthesis of eight read–write pairs at K = 2 (R1664, R1821, R1972). Two ways of synthesis give the same write
bit for bit (BYS run 1): the **pivot moved**, each new read taken from the middle of what the kept places leave so far
(R1836), as parallax moves a standpoint; and the **paint moved**, the handover laying the kept slot over the whole
relation space again (§5). The first is a move and the second a stretch, put in where it is used (R1831). Against a
moving stream they part. With the same reads and the same count the pivot moved holds deeper, on the first-passage law,
and its misses come less in bursts, while the fixed slots of the paint moved are left and entered again at their edges;
what the pivot moved gives up is the address, its write the record of its moves (`runs/rtm/rtm.py`; on the wind at Jena
by a tenth of a bit, `rtm2.py`). The way is named, and nothing is said about what does the synthesizing (R1332).

**Three kinds of synthesis.** A write: one slot kept of K, a place among K slots, with no total. Parallax or a carried
link: a scale, in thumbs. The dual vantage: every read joined into one figure with B = A declared, the whole, π at the
declaration (§6). And apart from these, another way to the whole: the record of many writes, counted (R1667, R1814).
One read is no synthesis, though one write of K slots laid on it is the same write as the first kind (R1821, R1955).

**Parallax compares pointers.** Two rings laid from pivots a link apart give a thing's place in thumbs from its two
places on the rings and the link. The pointers are compared, this one with that one, and none is followed: nothing is
asked of the thing but that it is the same thing in both rings, so the place comes out the same whatever the thing is.
With the pivot moved by halving, each move leaves a bit and the record of the bits, read back, is the place. The value
is the record the moves leave; it is not fetched from the thing (R1708). Against a moving stream the record of the
pivot's moves places the stream nearer than a slot kept on the stage's fixed grid, though it is that grid's address only
about four times in five: on the series' model by 1.5 to 4.4 times, more than its depth gives, since the fixed slots,
left in bursts, fall back to coarse ones for long spells, with the stream off-centre in them; on the wind at Jena by
about what its depth gives (`runs/rtm/rtm3.py`, `rtm4.py`).

**Strengths are told against each other.** Pointers compared give places and nothing of how strong a thing is: the
places are the same whatever the strengths. A strength is told against another. Two things on a link, the pivot between
them moved by halving, each move asked only which side is down: the answer is a bit, and the record of the bits, read
back, is the share B/(A + B), the same when both are scaled alike. So a strength alone has no value; one taken as the
thumb, the rest are in thumbs. Three questions, then, by what they ask of what is pointed at: same or different, of
two, gives places; which is more, of two, gives shares of strength; how much, of one, is an amount, and is not read
(R1709). The balance is the lever's, classical, and here a picture (§5a; R1654).

**The record.** The world's state is the record of its writes, kept nowhere else (R1607). That is provisional, since
what does the keeping in general is not known (R1713). So a record is what the world keeps. Reads kept together are
another thing, kept reads: they tell how many facings there are (§2). What no record tells (§11) no kept reads tell
either. A total is either declared (B = A, with π) or counted (finitely many writes, no declaration; a count gives a
size); a relation space open to the horizon has neither, so a read is never given a total. The counted total is never
called the true one.

**What the mathematics says of a write.** In every record the series has, what is written is the quotient of a
division and what is left to read is its remainder: n = qK + r, q the times round and r what is left over (§5). For a
kept slot q is which of the K it is, and r the ratio handed on. That is exact for the bit a cycle keeps, a slot among
K, the sieve's marks, lots paired off, a balance's tips and parallax by a moved pivot, each on a ring made of its own
things (`plans/stage-at-a-prime.md` §8). It is weaker than six instances sound, since any record that is a division
with a remainder is a count of times round by what division is.

Four things were not put in. A record is forced except at a tie: where the paint lies decides every bit, and only a
place exactly on an edge leaves two records and a rule to pick one (§5, "The tie"). That is said of these records; how
one of two answers comes to be left when a photon is read is not one of them, and is open. A record ends only at a
landing: counted things paired against each other always land, with same or different alone and no number, and a
continuous paint almost never does. A record is relative to a ring: the same ratio gives different records on different
rings, and only the first bit, which of two is more, is the same on all. And times round are not the whole record: the
order they came in, and in the sieve the pointer left at each, are kept too. A fifth thing holds only by the handover,
which is put in (§5; R1831): the remainder is then the next read, each act writing its quotient and handing its
remainder on. In pairing off the remainder is the next ring, so Euclid's taking away in turn has that form in whole
numbers.

The mathematics does not say what does the writing, why the paint lies where it does, which ring or which rule at a
tie, or whether an amount in a unit or a mass is a count of times round at all. Every piece is classical, and so is
the shape: a record as the pieces an orbit visits in turn is an itinerary (symbolic dynamics; Hadamard 1898, Morse and
Hedlund 1938), a place doubled round giving a number's binary digits and a ring rolled along a row a cutting sequence
(Morse and Hedlund 1940). The wording, the quotient written and the remainder held, was not found there in a thin
search.

**What K is** (R1876; Tom: "k is the first size that the fish eye distortion is below the paints threshold that the
difference between discreteness and continuity can be detected"). K is the first count at which the fisheye next to
home is no more than the paint's threshold: from there on, whether the places are discrete or continuous makes no
difference in the paint. The fisheye falls at every step of K and is never nothing (§3), so each threshold gives one
K, the least whose places pass for continuous, and with no threshold there is none. A thing may keep a larger one.
What holds it there is not the threshold, and where it could keep any of several, its past says which (R1883; "Point
and band are one thing", below). That each count a ring of fluid can keep is past its threshold is not shown. Nobody
has to be looking: an aggregate that holds or comes apart is a difference in the paint. The first and last places join
at every K (§5; R1707), so the joining does not say which K. At K = 2 they join with a fisheye of 41%. This is a K
that is found; one handed over as a count is not come by so (below; R1811).

**Where read and write meet.** The read and the write meet at the thumb's value, which is 1 to the read and a length
to the write (R1939). K is the write's: the slots it lays and keeps one of (R1679, R1955). It is a count, with no
unit, so naming it asks for no B = A and no B*, and its slots can be told against the thumb or in the thumb's value
alike. Its layouts are free to every thing, as the relation space is (R1669): packing about the nexus, the pivot, the
zoom; none names a setter, and the count and the push are physical space's, the thing's and the play's.

**K's settings and its trade-off.** K mirrors an instrument's settings, as analogies only (R1663): the thumb the zoom
(where the nexus sits), K the resolution, the packing about the nexus the aperture (tighter than equal weight sharpens
the nexus and carries fewer bits: K = 256 at half the nexus step holds 5.15 bits, not 8), equal weight the default
curve, a synthesis of reads exposures stacked. Small K stays near the bit (exact at K = 2, one part); large K reaches
farther and steps finer at the nexus, pays a root at inner edges and, as faces summed, needs about 0.234 K² parts,
four times the parts a bit; with no last place there are no slots, and what is left is the relation space itself,
which the dual vantage lays as an angle (the first page; R1662). A write at a large K keeps more, log₂ K bits (R1821),
and needs more, so the trade-off is what a write keeps against what it has to hold. K is not special; it is as large
as it needs to be (R1661), and in a write it comes with the thumb and the map (§3; R1702, R1965).

**Which K it is** (R1796). Nothing in the premises or the primes picks it. That K is a whole number, 2 or more, is put
in (§6a; R1879), and all the stage says of K runs one way as K grows: each slot 1/K of the weight, the bits log₂ K, the
share of the whole held sinc²(π/2K) (§3, "What K slots hold of the whole"), rising at every K. Nor do the bits a paint
leaves in the kept slot pick one, though how K is found is the paint's (below; R1874): they never fall from K to a
multiple of K (five paints, from the stage's own to a lognormal far from the nexus, K to 128); between K and K + 1,
whose slots do not nest, they can dip. The primes price K, and the price is the write's. Naming the edges as ratios
costs φ(K), free only at 2 (§6a). Telling which slot a ratio is in costs no root at any K: the slot is the crossings in
K steps (§5, "What crosses the join"): relate the relation with itself K times and read the quarter turns passed off the
signs of its two parts, as the handover's signs tell it at K = 2ⁿ; the whole numbers only grow longer, to 195 digits at
K = 120 for parts up to 30 (65,985 slots, K = 2 to 120, none unlike the angle's). So which K is the thing's, told only
where two routes agree (below; R1659, R1802). This is classical (Lehmer 1933; Niven 1956; a refined partition never
loses entropy, Cover and Thomas 2006); the reading is the series' (`runs/which-k/check.py`). A cycle can come to its own
K as it goes, by home's last step (§5, "K from home's last step", "Half the last step"; R1854, R1857), and that K is the
cycle's on a thing and not the thing's.

**Where physical space steps in** (R1801). K is a count, discrete, laid by the write on the relation space, which is
continuous, and it is that at every K (R1950, R1955). Relation space has no size and calculates nothing, so it says
nothing of whether K is small or large: the same structure is free at every K (R1669), and the stage's quantities
running one way as K grows describe the Ks side by side, never a lean toward large ones. Where K falls for a thing is
where physical space steps in: how many parts it has, how it aggregates. That most things have a large K, so that what
is seen reads as continuous, is the world's if it is so, never the stage's; a thing of few parts, two outcomes and no
more, has a small one.

*The read does no logic and no computation* (R1957, R1801; Tom: "the read must have no logic or computation."). The read
presents the density in thumbs, with no concept of anything (R1955), and a write of 64 slots is one act, not six
halvings (R1780). Nothing in a read is found, worked out, halved, compared or chosen. Any computation or logic is
physical space's (R1956): the edges' tangents and square roots, which we work out, we being in physical space; a root of
degree k and a k-way choice, which are the write's (CBU run 6), the write being in lengths; the arctangent's total and
π; and every comparison put in, "no wider than the step" (R1862) and "m at least the thing's most move" alike. That the
edges take only square roots at K = 2, 4, 8 … and at every other K whose 2K-gon can be drawn with ruler and compass (3,
5, 6, 10 …), and higher roots at the rest, is a fact of that arithmetic and gives no K a place: every K is free alike
(R1801).

**Relation space is the read, physical space the write** (R1939; Tom: "I don't think the thumb has any thing to do with
k."). The read presents every way a and b stand, with no size; what is kept, and every value, is physical space's. Two
settings come from physical space, neither tied to the other. One is the thumb's value: there relation space meets
physical space, the thumb 1 to the read and a length to the write (§9; R1766). The other is the resolution, K, turned
finer or coarser and never chosen. How the density lies under the places at each resolution is relation space's, and is
worked out before any resolution is set. Laid as boxes all one width w, the first centred at home and each as tall as
the Cauchy at its middle, they leave w/(2π) of the weight inside them at any count; for N boxes the best width is
2√2/√N, leaving 2√2/(π√N); and at resolution w the count past which more boxes stop helping is 8/w² and one more, the
gap left about w/π (`plans/box-count.md`, three predictions written first, all held). The thumb's value enters none of
it. The boxes are the write's, a proposal of Tom's; how they stand to the K places of equal weight is not worked.

**The noise hypothesis, retired** (R1940, R1945; retired 30 December 2026, Tom: "retire our fisheye hypothesis if a
better theory is available"). It held that physical space finds K indirectly: things aggregate finely enough that the
distortion of laying discrete places on the continuous Cauchy goes unnoticed under their own noise, the distortion being
the fisheye in the place next to home (§3, "K is when the fisheye stops mattering"), so that K would be about π/√(8σ)
for a noise told as a share σ, and the cube root of home's scale over the noise where the noise is an amount
(`runs/noise-fisheye/check.py`).

*How it did* (NFC run 4, `plans/nfc-plan.md`). In its one test it failed. The test was a simulated sheet of small
magnets, each favouring one of q even directions and jostled by heat, the noise declared beforehand as how far a
magnet's direction strays from its neighbour's. With 6, 8, 10 and 12 directions the noise at which they pass for
continuous was 0.66, 0.47, 0.38 and 0.31, so the count goes as one over the noise; by the hypothesis it would have gone
as one over its square root and been 1.4 to 2.0, or 1.1 to 1.5 as an amount.

*The better theory, which is classical.* The places washed out when a place was about 1.6 to 1.7 times as wide as the
noise, and that is the model's own law: its border, η = 4/q² (José, Kadanoff, Kirkpatrick and Nelson 1977), puts q times
the spread between neighbours at √(4π) = 3.54 on the square lattice, against 3.7 to 4.0 measured. For a quantizer the
like is Widrow's: by his theorem and its rule of thumb the steps act as added noise once each is no wider than about the
noise (Widrow 1956). What failed is the hypothesis as worded, the noise taken as a share or as an amount. The plan named
one re-reading beforehand, the share taken as the noise's square, so that it could not be made later as a rescue: it
gives the right exponent and a count 1.7 to 3.6, still under half of q by a factor of 1.7 to 1.8, and it does not change
the verdict. Held against a fitted part of the noise's square, about a third with the count set at half of q, the
fisheye does meet the run; but near home the fisheye goes as a place's width squared, so that is the width rule said in
the fisheye's words (R1871), seen after the fact, and no second reading. What the run tested is what the fisheye is held
against, not which measure is used: the fisheye and the width are each a measure of every K. In the run, and in both
readings of it, the count is handed by the model and not found (R1811), and gives no number of the series' own (R1698).
So the hypothesis is retired, and on this model what accounts for the result is physics' own. What stays is R1958's:
physical space does not set K, and what it comes out of is physical space's situation. It is one model, a simulation
with a handed count, and no measured system was tried (`plans/nfm-plan.md`).

**K is a setting from physical space.** It is not where relation space meets physical space: that is where the thumb is
given a value, and K, the resolution, is a second setting, not tied to it (R1939). It is the write's, laid where the
discrete meets the continuous, at each read–write pair, and the read has no concept of it (R1955, R1972). Because it is
a count, with no unit, it can be measured for a thing with no size brought in: only when routes sharing no premise agree
on one thing's K, from its parts (about √(πen/2) for n independent ones), its nexus step (π/K) or its reach ((2K/π)²),
step and reach tied (range about 4/w²). One route is a reading; disagreement shows where the stage stops. What they
measure is the K that has come out for that thing, not a fixed property. "Setting" is R1939's noun for what is given:
physical space gives K and does not set it (above, R1958), and what it comes out of, parts or mass, stays open (R1659).

**What K's routes give** (R1802). No number of the series' own. Relation space names no K (above, R1801), so each route
takes it from physical space, and where two routes agree on a thing the law tying them is physics' own. K from a bin's
photons was √(πen/2) to under 1%, the counting limit (KMS). A Fabry–Pérot cavity's transmission is exactly the stage's
density with its finesse as K, the Airy function, and in a wedge cavity the two routes parted on the apparatus (FPK).
Where two routes' constants differ, the difference is the criterion for telling two counts apart and not the world: for
n parts K is about 2.07√n by entropy, 3.14√n with neighbours a standard deviation apart, and 3.29√n by a two-way choice
right three times in four, the same √n each way (`runs/which-k/criteria.py`). So K's two routes check that the stage and
a thing are consistent, and do not predict. A K named before its data would be a number of the series' own only if two
routes met it that physics does not already tie, and whose tie hangs on no criterion (R1805). That is the one way the
cycle could predict a number the classical account does not. None is known, and a thing's K is inferred by logic for
now.

**Any K, and no size** (R1803). Any K works: every whole K of 2 or more holds the whole relation space in K even slots,
and the slot is told by signs at each (above, R1796); nothing breaks at any K and nothing prefers one. And a relation
has no size: scaling a and b alike leaves it where it was (§1; R1681), so nothing in it is small or large, and a minimum
size means nothing there. The smallest a write lays on a relation space is a slot, 1/K of the weight, a count and never
a size; the near end is near home, not small, and is held with the same weight as any other slot. A minimum size, where
the world has one, is an amount physical space inserts, as the parts K comes out of are (above, R1801), never the
relation's. So the series names no K and no smallest size: what it says, it says at every K and every scale, and where
it has content of its own it is there.

**The quantization loss** (R1804, R1851). What a write of K even slots misses of the whole is 1 − sinc²(π/2K) (§3, "What
K slots hold of the whole"): greatest at K = 2, 1 − 8/π² = 0.189, falling as π²/(12K²), each bit taking three quarters
of what is left, and 0 only in the limit. It is the steps home has still to take (§5, "The loss is the steps still to
come"; R1853). *Quantization loss* is the standard name for this, the information lost by telling something in slots and
not exactly; here it is given as a share. Some fields give it in decibels, or give what is kept, the quantization
efficiency. This is where the place is kept sharply. No K places all leaning alike miss less, and one that leans misses
more: a half by one photon's law at K = 2 (R1848). What more is the lean's own part (§5, "A lean and the next places").
Its leading term is the variance of a relation lumped into its slot: on the stage the turn is even, so the lumping is an
error even over one slot of the turn, and its variance is (π/K)²/12 (Bennett 1948; Widrow 1956; that the loss falls
exponentially in bits, Farias and Brossier 2013). Before the limit the slot edges are nonetheless exact: each edge is
exactly the quantile j/K of the map at every K, the nexus first, at K = 2. The loss lies between the edges, and it is
how the discrete and the continuous interlock, imperfectly: they fit exactly at no K, neither being said in the other's
terms (R1974). And the loss does not show at the K that has it: it stays below one slot at every K, 38% of a slot at K =
2 and 4% at K = 21, falling as 0.82/K (a share of information set against a share of weight, so a reading). The loss is
noticed only against a finer write, one whose slots fall inside the coarser one's; how much finer counts as noticing is
a criterion, the comparer's, never the read's or the relation space's. The loss is the same for every assembly of
facings, each being one relation to a read (§2, "One relation"; R1807), and what an assembly costs is paid in kept
reads, which tell the count of facings only as finely as the loss allows.

*Two distortions.* A toolbar over an array of N does what a read and its write do, very differently
(`two-toolbars.html`). There K is the bar's width over a button's, each item stands at its own turn, exact, and what
lies past the bar's ends is not shown: the array cuts, and its quantization loss is 0. Its distortion is the count's:
the spacing at the bar's ends is 1 + (πK/2N)² times the spacing at its middle, 3.2 times at N = 22 and K = 21, and past
seeing by N = 1,000, so the bar is smooth because N is large beside K. A bar of K even slots over a relation space never
asks N: it holds every item, the end slots out to the horizon, and lumps, so its loss is above 0 at every K and only K
brings it down. A thing of few parts is distorted by its parts, never by the relation space, which has no N. So there
are two distortions, the write's, by K, which is the quantization loss (R1955), and the count's, by N, and only the
first is a relation space's. The fisheye next to home (§3) is not a third: it goes by K alone, as the loss does. The
loss is what the K places miss, and the fisheye is how unlike the two halves of one place are on a straight line. The
array lays an index to a pixel by one tangent and back by one arctangent; a pixel's slot is found by division, in
physical space (R1957), with one tangent a layout, and no arctangent.

*Alike in purpose* (R1949, R1953, R1954; Tom: "they are similar in purpose, not function."). The arctangent and the
Cauchy are alike in purpose, not in function. The Cauchy is the simpler. A write lays K places of equal weight on it,
their edges laid by tangent addition and a slot found by division, which needs K only, with no arctangent and no π: the
single vantage's way, the relation-space toolbar. The arctangent gives out a turn for each item of an array of N, and
its modifications to the Cauchy are the N relation space's: N, the whole round, π, and the turn as the coordinate: the
dual vantage's way, the array's toolbar. `two-toolbars.html` sets the two side by side, and only for this comparison.
That arctan(t)/π + ½ is the Cauchy's weight out to t is classical arithmetic, and not their likeness. The relation space
is the mathematical space of the relation pair a and b: it comes with them, and is not created, built or gone through
(R1953, R1684, R1679; Tom: "the k relation space just exists, it does not need to be created"). a and b are a relation
pair, not points: together they are a mathematical space (R1954). The relation space has no facing, no size and no
resolution of its own; physical space gives it all three: a facing, which way home looks; a size, the scale the thumb is
laid at; and a resolution, K. What is built is the arctangent's array of N, from N and the whole round. The read takes
no arctangent.

*Told afresh, or already built* (R1952, R1953). This is where the two part. With the Cauchy nothing stands ready. A
home is all it takes: from it the whole is laid out anew, home to the horizon, its nexus one thumb off and coming with
it (R1894), the K edges the same numbers from every home. Nothing is brought over from the last home. When home moves,
every thing's ratio to it changes, none is left as it was, and how any two things stand to each other stays (exact).
So no thing has an address of its own, only how it stands from here.

With the arctangent the structure is there before anyone looks. Every item has its turn, given out once from N and the
whole round, and a tap only brings another part of it under the middle of the bar. No item's number changes, and there
is no nexus that the rest is laid about. That is why it needs N and π and the Cauchy needs neither: a thing built
beforehand has to be built whole. One item more in the list, and every turn but the first has to be given out again.

*Told afresh* is said of how everything stands from home, at each read, and home can be anywhere, with no steps between
homes. The relation space is not made or changed by it: it is every way a and b stand, given whole (R1643). Between
reads nothing is laid out beforehand: there is only the one write between them (R1620, R1971). And classical arithmetic
gets the same ratios from a table of turns by taking one from another, so this is a difference in what is needed and
what is kept, and not in a number (`runs/rebuilt/check.py`).

*The buttons' heights* (R1941; Tom: "to be accurate, the toolbar buttons would need to vary in height not width. but we
clip the buttons height to equal it's width, but this is just a physical space concern."). The boxes laid on the read
are all one width and differ in height: each holds 1/K of the weight, and drawn as tall as the span of slopes it holds,
home's the unit, it grows nearly as 1 + t², t the slope at its middle (`runs/button-heights/check.py`, checked against
the page's own edges). On a bar of 41 the button next to home is 1.006 as tall as home's, the one half way out 1.9, the
one three quarters out 6.0 and the last before the end 85; the end buttons hold everything out to the horizon and have
no top. A toolbar that draws them square has clipped them. The clipping is physical space's, the write's display, and it
hides the swelling: next to home it is too small to notice from a few dozen buttons on, and toward the horizon no count
makes it small (R1870). `two-toolbars.html` draws the same buttons unclipped under the bar. These boxes are equal in the
read's weight, each 1/K of it; the box figures of "Relation space is the read, physical space the write" are for boxes
equal in the ratio, a different layout. The clipped buttons are not the read.

*The toolbar as a picture of the cycle* (R1942; Tom: "the distortion is because discreteness is fixed at K and N grows
the width, but our width is clamped at discrete k."). The two bars carry one curve, 1 + t², in different places. The
array's buttons keep one height, and their spacing grows as 1 + t² toward the bar's ends. The bar cuts at t = πK/2N, so
the curve shows in the widths only as far as N puts the ends: 3.2 times the middle at N = 22 and 21 buttons, and past
seeing by N = 1,000. The relation space's buttons are clamped at one width, 1/K of the bar, so the curve goes into their
heights. Nothing is cut, and they grow out to the horizon. The height is the read, presenting the curve as it is. The
clamped width is the write's discreteness, physical space's setting, the same at every place (R1939). The distortion is
the clamp's: K boxes of one width laid on a curve that does not have one width. Turning K finer narrows the clamp, and
no K takes the curve out of the heights. A picture, an aid and never the thing (R1672). It shows one act, the read and
the write's discreteness, and not the cycle's moves: where home goes after the write, and what places the next write
lays. The N is the array's, and no read has or needs one.

*The toolbar's moves* (R1943). The bar also pictures the write's three ways (R1896), with its count clamped at K by the
screen, on a bar of even buttons with home at the middle edge, as the paper's home is (`two-toolbars.html`, its third
panel; `runs/toolbar-moves/check.py`, 2,000 still things drawn from the Cauchy). A tap that sends the focus to the kept
button's middle, and lays the bar again at the same scale, is the move with K held: a still thing stops being told after
a few reads, 0.00 bits a read from the tenth on at every count from 4 to 40 (R1836). The same tap, with the next bar
laid so the buttons next to home are as wide as the step just taken, is the first page's write. The count stays clamped,
and the bar narrows by what each button holds, which stands in for K only near home. A still thing is then told one bit
a read at every count, 0.98 to 1.02: with the count clamped, more buttons buy nothing per read (R1898). The bar its
first write lays can be coarser than the one it was given, its places as wide as a long first step, the more so the more
buttons. Opening a stacked button, so its items are laid over the whole bar, is the handover: log₂ K bits a read (4.45
at 22), by a stretch that is put in. The moves need home at an edge: on a bar with a button centred at home, a thing in
that button gives a step of nothing. On the same panel a thing can wander instead: the first page's write follows it,
the scale held stays at a level its own scale sets, and the handover loses it, as R1854, R1857 and R1845 have it; the
figures (`runs/toolbar-moves/check.py`) are distances, not the quantization loss. A picture, never the thing (R1672). A
toolbar does not read, and its scale is not K.

*Where the toolbar picture breaks* (R1944). It holds for one act, the read in the heights and the write's discreteness
in the clamped width (R1942), and for the write's three ways on a still thing (R1943). The page sets the thumb on its
own, 1 to 128 items, since the thumb's value and K are kept apart (R1939), and lays an even bar with home at the middle
edge, as the paper's home is; no item stands at home, and the button just past it holds the focus. On 40 even buttons
the heights of "The buttons' heights" are 1.013 next to home's two and 81 the last before the end
(`runs/button-heights/check.py`). The picture breaks in seven places. One is this page's: its list is counted, from 0,
where what is read is continuous and has no N (R1843). Six are any toolbar's. The bar cuts the ring at the horizon, its
two end buttons apart where the read's meet. `two-toolbars.html` bends its bar until the two end buttons meet, across
from home; the bending is the drawing's, never the relation space's (R1711, R1731), the list's items are left off it,
and a straight toolbar still cuts the ring. Its K is handed by the screen, never found (R1875). A tap is a choice, where
nothing picks the place kept (R1701). The bar moves and its reads take time, where a read is one act and nothing in the
relation space moves (R1644). It shows one pair, never a third member or reads crossing (R1844). Its handover has ends
and no horizon. None of the seven is the read's, so a figure from the toolbar has to say which part it rests on. A
toolbar that ties its scale to K, at 1/tan(π/K) items a thumb, or has a button for its home, breaks in those two ways as
well.

*The loss in an aggregate.* Composed, lumped parts carry their errors with them, and the errors add: m lumped parts
composed carry m times one part's loss (to 1% at K = 16 and 64, m to 64; `runs/which-k/aggregate.py`). So an aggregate
written at the parts' own K falls in another slot about half the time with two parts and with four (0.49 and 0.54) and
0.83 of it with 64, whatever K, and holds its slot only if its parts' places are laid about √m finer than its own (wrong
a steady 0.22 of the time with the parts at 8√m against 8, m = 1 … 256, and 0.87, nothing told, with the parts held at
8). With K growing as √m the aggregate's whole loss, m times one part's, stays level at every size, at π/(6e) = 0.193 by
entropy or 1/12 with neighbours a standard deviation apart (the level the criterion's, R1802, the √m not); K growing as
m^0.4 or log m lets it pile up without bound (13 and 2,154 at m = 2²⁰). So aggregates that hold are those whose K grows
at least as √m, the root of counting by parts (R1659), and nothing has to decide it: one whose K grows more slowly does
not hold. This is Schrödinger's √n law (1944), the laws of n cooperating parts true only to about 1/√n, said of a
write's places. It assumes the parts are composed as lumped values with their errors independent, which is physical
space's question; writes laid one inside another lose nothing (R1795). That 0.193 lies near the loss at K = 2, 0.189, is
not taken as anything. The pieces are classical (Schrödinger 1944; Bennett 1948; Widrow 1956; Gray and Neuhoff 1998);
the assembly is classical too, error budgeting for independent quantizers, whose losses add so that each step must go as
1/√m (an outside reading, 29 December 2026, called it standard; no source is named); the reading is the series'.

*The loss and the count of facings* (R1808). Kept reads from one home are not an aggregate in this sense. A further read
is a mix of the kept reads whose weights' squares sum to 1, so their lumping averages and does not pile up: a complete
set of them, the n − 1 reads from one home, puts the next read in its own slot all but a fifth of the time with its
reads at most 3.4 times finer than the next read, and all but a tenth with them at most 8.25 times finer, for 2 to 128
reads, the factor growing only as about (n − 1)^0.13 (`runs/facings-write/aggregate.py`). What grows with n is telling
the count (§2, "One relation"; R1807). One facing among n is 1/n of a read, so it shows against the reads' loss only
while n times that loss stays below a level: to tell a complete set from one a facing short, by the short one missing
the next read 0.3 more often, K grows as √(n − 1) (exponents 0.52 to 0.54 over three levels), with n times the loss
level at about 0.10 (0.29 to 0.39 at a difference of 0.2, 0.034 to 0.043 at 0.4). It is the same √n as an aggregate that
holds and as counting by parts (R1659); the level is the comparer's criterion, the √n is not. The pieces are classical
(the variance of a mix with unit weights; a 1/n share found against quantization noise); the assembly is not searched.

**Whether K is too small is physical space's to say** (R1810). Relation space makes no test (Tom: "geometry can't do any
tests or logic itself.", geometry there being relation space's own and not Part II's). The stage is continuous and the K
slots are discrete, and nothing in relation space holds one against the other. It fixes how much a write of K slots
misses, the quantization loss, the same for everything read at that K; it cannot say that the loss is too much, or
enough. Saying so takes a test, whether a write holds or an aggregate does, and a test is something that happens in the
world. So the K at which a thing holds is that thing's.

*There is no tick* (R1877; Tom: "there can't be a tick, on our framing, its just a threshold small enough to not be
noticed by the physics"). What is read is continuous, which is put in (§3; R1843); a read is one act and takes no time
(§3; R1540); and nothing sets reads an even time apart (§11; R1788). What looks like a smallest step is K's places, with
the fisheye next to home below the paint's threshold. This says what the framing holds, and not that the world has been
found to have no tick: steps finer than the threshold would show in nothing. A tick is an amount physical space may put
in, and what is measured is a limit on it (§15, "The tick's bound").

*How K is found is the paint's too* (R1874; Tom: "how k is found is the paints concern."). The stage says what K
places hold and what they miss, at every K, and nothing of which K there is or how it was come by. The fisheye held
against home's last step (§5), holds and misses (§5a) and a count handed over (§4; R1811) are all ways the paint can
come to a K. That the first is one rule with the fisheye's own is arithmetic (§5, "The two ways to K are one"). Which
of them a thing follows is not relation space's to say.

*K must be found* (R1875; Tom: "k must be found. discreteness would not be continuous if was not."). The K places are
discrete and what is read is continuous, and at no K is the difference nothing: the quantization loss is 19% at K = 2,
5% at 4 and 0.6% at 12, and the fisheye next to home 41%, 8% and 0.9%. The places pass for continuous only below the
paint's threshold, and relation space does not say where that is. So that K must be found follows from the stage, and
how it is found is the paint's. A count handed over is not found, and its steps may show. All this is said of one act.
With K held at 2 a cycle can still close in on a thing that holds still, by smaller and smaller steps, and what is
fitted there is the step (§5, "One rule for the step"; R1847).

It is expected, and not shown, that the K at which a thing holds differs widely from one physical system to another
(Tom: "it probably very different for different physical systems. each one finds that point itself, probably."), that
some systems find their own K and others are handed it, and that the point may be a band that depends on the past. In
the series' own models K is found, from the count of its own writes, and goes as one over the streams' jitter in one
(§5a) and about as one over the root of their drift in another (`plans/owj-plan.md`), so with the test and the
disturbance changed the law K follows changes too. Built bit by bit against a moving stream the K the cycle holds goes
the same way, and on measured ones, a wind, a humidity and the Earth's field, how deep the cycle settles is set by the
stream and by how often it is read, together (§15, "How deep a cycle settles on a stream"). Of five physical systems
looked at, two find their own count of places, a turning ring of fluid and a crystal's faces, and by different laws
(`plans/own-k.md`). A sheet of small magnets is told by heat how fine a K it can hold, one over the spread as in the
first model, but is handed its K by the crystal; a magnetic grain is handed its own; and a flow trapped round a ring
keeps the times round and not a K. The point is a band in the ring of fluid: up to five counts of waves are steady at
one setting, and which one it has depends on how it got there (von Larcher and Egbers 2005). All of it is known physics
read in these terms.

*What makes a K found and not handed* (R1811). The two differ in what K is. A handed K is a whole number already in
the law, as a crystal favours six directions: change the heat or the size and it stays six, held or washed out. A
found K is not in the law. It is what one amount is to another, made whole because the K places close into a ring, so
it moves when the amounts do. And finding takes something against K on both sides. A jitter alone sets how fine K may
be and leaves every coarser K as it was: a limit, which is all the sheet of magnets has. The other side is a push
toward finer that never stops, as in the closed mechanism (§5a) and in a cooling crystal, which shows every face heat
allows, or it is a failure at the coarse end, as in the ring of fluid, where waves too long give way as waves too
short do. Two more rings were sorted by this before their counts were looked up, both as found
(`plans/sixth-system.md`). A flame round a burner's rim breaks into one, two or several waves (Nie and Wang 2026): one
wave can use only so much gas, so when more comes it splits, and each wave needs a least flow to live, so K is what
the supply is to one wave's use. The round jump of water falling on a plate becomes a polygon of 1 to 13 corners
(Martens and others 2012). In both the count moves with the amounts, and keeps its past within a band. Of ten
predictions none failed and four were not told. Then twelve counts were picked by another hand, handed and found
mixed, and sorted before the answers were opened (`plans/hof-plan.md`). All twelve did as sorted, but so they did for
a sorter who was not told the rule, so the rule puts in order what physics already knows and has not been shown to
foretell anything. Two things came of it. That a count stays does not show it is handed: it stays too when what was
changed is not one of the two amounts. And a count can also be drawn by chance, the amounts setting only how large it
runs. Gas cooled in a ring holds a whole number of turns of its phase (times round, and not places), none, one or two,
one way round or the other, and which it is falls by chance each time; how fast it cools sets only how large they run
(Corman and others 2014). A superconducting ring cooled quickly does the same (Monaco and others 2009), and a K can be
drawn too: the waves round the axis of a flow between two spheres, 3 or 4, which its amounts tell when it is speeded
up slowly, its past when quicker, and, it seems, chance when quicker still (Zhilenko and others 2018). So one thing's
count can be told in more than one way (`plans/kinds-of-count.md`).

*The coarse end can be the loss's.* A thing of m parts holds as a whole only if its parts' places are laid finely enough
(above, "The loss in an aggregate"), so the loss presses the parts' K from below while the jitter presses it from above.
How large the loss is, is relation space's; that the whole then fails is the world's (R1810). On parts made for it, with
σ the jitter in turns of the ring and the whole written in Kw slots, the two failures are equally common at K = √(0.23√m
· Kw/(1.128σ)): one over the root of the jitter, where a push and one end give one over the jitter (`runs/tek/tek.py`;
four predictions written first, all held). What K does between them turns on what it takes to move it. Where K moves at
every failure it rests at that one point and forgets its past. Where it moves only when failures pass a fifth, every K
between the ends stays as it is for a long while, a band. In the case run a jitter raised threefold and let down again
leaves K at 26 where it had been 60. The ends meet as m grows, and past that no K holds, so a jitter gives an aggregate
a largest size, 92 parts in the case run and a quarter of that at twice the jitter; the fifth is put in, and with it the
92. The band is known in patterns (Eckhaus 1965), and so is its closing to one point where one end of the pattern is let
fade out (Kramer and others 1982). The streams here are made by us and are no evidence about the world; the assembly is
not searched.

*Point and band are one thing* (R1812). A found K moves when enough failures come together, so it is a band to a wait
too short for that and a point to a longer one. How many must come together, and how likely each is, are the thing's.
A band whose ends stand less than one count apart is a point at any wait if a whole count stands between them, and if
none does the count goes back and forth. A K in a band is not held for good. Its moves are only rare: with n acts
taken together for a move and a share q of them needed, the chance is about e^(−nD), D = q ln(q/p) + (1 − q) ln((1 −
q)/(1 − p)), p the chance of one failure (Cramér 1938; Chernoff 1952). So a wait of T blocks wears the band in from
both ends, and what is left of it turns on ln T over nD₀, D₀ being D at the K where both failures are equally common,
the one point above. Well under 1 it is a band that keeps its past, well over 1 a point.

On parts made by us, begun from two pasts at the band's two ends (`runs/pob/pob.py`; five predictions written first, all
held), one shaking and one wait left 1% of the band with 25 acts together and 58% with 400, and longer waits left less.
Shaken four times as much, but with 1,000 acts together, half of it was left. So shaking alone does not say which it
will be: it tells only through p, and how much must fail together can outdo it. Magnets are the known case: a large
grain keeps the way it was magnetised and a small one, at the same warmth, does not, the time growing exponentially with
the volume (Néel 1949). A strongly turbulent flow between turning cylinders keeps 6 rolls or 8 at one setting, by its
past (Huisman and others 2014), as it would if many failures must come together to lose a roll, which for the flow is
not shown. The law is classical and the reading the series'; n, q and the wait are the thing's and not relation space's,
and that the failures are independent is put in.

A point can stand between two counts (`plans/pbc-plan.md`; `runs/pbc/pbc.py`, five predictions written first, all
held). On parts made by us, K put to move by one a block and the band's ends half a count apart, the count rests where
a whole one stands between them, 0.987 of the time in the case run. Where none does it never rests, going from the one
below to the one above and back at nearly every block, the more exactly the more must fail together. With two counts
between them, which both hold, it goes back and forth as well, but by chance, and the more seldom the more must fail
together. The stays tell the two apart, even as a clock's in the first and spread as much as their mean in the second.
That steps larger than the gap make a thing hunt is known of controls. That a thing leaves by chance one state that
holds for another, exponentially more seldom the more stands between them, is Kramers's (1940, §5); the
reading is not searched.

A heater makes it plain (`two-heaters.html`, worked out in `runs/pob/heater.py`). It has some of its bars lit, and each
hour it takes n looks at a thermometer that draughts shake. Where more than half of them are too cold a bar goes on, and
where more than half are too hot one goes off. Two alike, begun with too few bars and with too many, stay apart if left
for a short while and come to one count if left for longer. In the case worked, with 25 looks an hour, about half of the
band is left after a day and none after a year; with 150, two fifths of it is left after a century. With bars so large
that the band's ends stand less than one count apart, both come to one count within hours if a whole count stands
between the ends. If none does, a bar goes on and off without end. The count is of bars and not a K, and the heaters are
made up.

Superconducting rings show both ways to a point (`plans/scr-plan.md`, `runs/scr/`). Their count is times round and not
a K, as with the trapped flow above, so what is tried is how a found count gives way; what must fail together is told
by the wire and its warmth (Langer and Ambegaokar 1967). Nine published rings were worked out before what was seen in
them was opened. In large thin rings near the warmth where the wire stops superconducting, the wait closes the band
while its ends stand well apart (Bert and others 2011; Bluhm and others 2006; Polshyn and others 2018). In small rings
failure is dear, the wait takes little off, and the band is gone when its ends come within one count of each other
(Petković and others 2016). Of four predictions one held; one was killed, the warmth where the band closes, right for
four rings of seven; and two could not be told, one of them that a longer wait narrows it. The authors fit these rings
with the same known physics, so this shows how far the reading reaches and is no evidence for the stage.

In a turning ring of fluid the count, of waves, is a K (`plans/rof-plan.md`, `runs/rof/`). A wave there costs some
million million times the heat of a molecule, taking a thousandth of its motion as the cost, and the longest wait pays
about 40 times that heat, so by the law the band stands open until its own ends or some larger shaking close it. In a
quiet, steady ring it does: counts stayed for 6 to 12 hours where two of them could be had by the past (Vincze and
others 2014). Of five predictions none was killed, but three could not be told, among them that a slower sweep leaves
the band as it is and that stronger shaking wears it.

What the law did not foresee is that some quiet rings go back and forth between two counts by themselves, the flow
being unsteady of itself (Vincze and others, arXiv 1309.0321; Rodda and others 2021); in one, where the past tells
nothing, and not where it does (von Larcher and Egbers 2005). Such a ring may have no whole count between its ends, a
thought had after the look, or two that both hold; which, if either, is not known. No published timing found is long
enough to sort (`plans/baf-plan.md`; three predictions, none told). The words lean against a clock: "switched at
irregular intervals" (Früh and Read 1997, the abstract), "apparently non-periodic" (von Larcher and Egbers 2005). But
a word is not a spread, since a ring with no whole count is uneven too where few act together, and a flow can be
irregular with nothing shaking it. Known physics again, and no evidence for the stage.

*If a thing is written in levels* (R1809). If a thing is written in levels, each level's kept values composed into the
next, three things follow for a cycle, and none needs a comparer outside it. First, a cycle tells whether its last write
held by reading the thing again about the kept slot's middle, one bit finer than it wrote: the leftover lies in a slot
by home exactly when the write held (exact; `runs/written-levels/leftover.py`). At the write's own K it cannot tell, and
a cycle that reads only changes never can. Second, moving its K by that count alone, a step finer after a miss and a
fraction of a step coarser after a hold, it finds the K its writes need: the parts' K about 1.2√m times the whole's with
a fifth missed, about 2.4√m with a tenth (`runs/cfk/cfk.py`). The √m is the loss in an aggregate's, and the constant is
the criterion's. Third, nested, K flows up and the criterion flows down. The parts' K bounds every level above them: no
criterion holds a whole that the parts could not hold written flat (K₁ below 1.15√(m₁m₂)·K₃). Only the whole's criterion
is put in, and each level below finds its own from the count of the level above (`runs/cfk/cfk2.py`), the criterion
handed down being the whole setting its middles' K. In a nest of cycles of any depth, the whole's share put in, one
criterion moved by the whole's own count holds the whole at that share; it is the one the composition gives, set by the
share and the number of levels alone, and a nest so held needs its parts finer than scaling every level by one factor
(`nested-levels.html`, `runs/fkp/check.mjs`). A shock that knocks every level coarse is undone top first, each level a
steady time after the one above, where each finds its own limit; held by one criterion from the whole's count, the
criterion carries the shock: pushed low while the whole misses, it lets the parts climb past where they settled, and
they come back two to four times as late (`runs/shn/shn.py`). The whole's criterion can be the whole's own quantization
loss, so that no number is chosen: the nest then holds its whole at the loss at K₃ (`runs/cfk/cfk3.py`), and the parts'
K a whole needs grows as the cube of the whole's K, K₁ > 0.230 √(m₁m₂) K₃/loss(K₃); below that the whole misses at its
parts' own lumping, about 0.230 √(m₁m₂) K₃/K₁ (`runs/cfk/cfk4.py`). That a write may miss as often as its K places miss
of the whole is a premise with no number in it. One count cannot set both the whole's K and its middles' criterion:
handed by the count, the nest rests where its start leaves it (`runs/cfk/cfk5.py`, `cfk6.py`). Taking at each level the
loss of the level above as its criterion determines the nest with no number chosen, the whole's K the fifth root of the
parts' over two written levels and the eleventh over three (`runs/cfk/cfk6.py`, `cfk7.py`). The √m needs the writes'
errors independent, not the parts: parts alike to within a slot write the same error, and K must then grow as m. Whether
a thing's parts are so is physical space's. That a cycle settles at the coarsest K that holds is its rule's, an economy
put in. Whether things are written in levels at all is not said here; it is held and not shown (R1809), and how things
aggregate stays open (R1671). The pieces are classical: the lumping variance (Bennett 1948; Widrow 1956), the up-down
staircase (Levitt 1971; Robbins and Monro 1951), and an error budget, the levels' lumpings adding in quadrature. The
assembly is not searched.

**Things aggregate; how is not known.** Writes put together are larger things: their faces may cancel, as in a pull
whose parts sum to no single direction (§13), or give one collective face. How they aggregate is physical space's and
open; no mechanism is proposed (R1671).

## 5. The cycle

The section goes in six parts: the cycle, a bit and the relation space it implies, and how the next read is taken from
what is kept; the handover worked out, its arithmetic, and the law that it leaves unchanged; the ring the write's K
places make, and what whole numbers take; what closes when there are three members, and which way round a read runs,
which is carried and never made; how the ring and the map follow from the single vantage and the two things put in with
it; and the cycle closed, run on a page. What sets the next read is the write, and that is put in. A mechanism that
drives the thumb, and so does not set the next read, has a section of its own (§5a).

The passages on the write give its rule, worked out, in this order. "What the next read is", "How much of the record is
enough" and "The loss is the steps still to come" say what the next read needs and what further reads bring. "K from
home's last step" says how wide its places are, by the last step or by a mean of many, and "The two ways to K are one"
what that has to do with the fisheye. "A most to K", "An answer that leans" and "A lean and the next places" say what is
lost where K has a most, or where a place is not kept for certain. "When the thing has gone a place" and "What a beat is
for" say when the read comes, and "What keeping a place is for" and "Two writes, two questions" what a kept place and a
kept record are good for. "A turn gone through again" has a turn's handover with no place stretched. "What no range
costs" gives the price, in bits, of not being told how far off a thing may be.

What in the world does any of it act after act is §15a's question, and in general it is not known. A layer of rock that
breaks at its middle does all of it for a thing that holds still, sharply, until its pieces are too short to break
(R1849, R1895). For a thing that moves nothing was found that does all of it. A grain of dust keeps one of two at each
act and starts the next read from it, by an answer that leans (R1713, R1846), and a home held in one of a row of like
hollows, at one setting, goes on by one when the thing has gone a place, with K held (R1862). A home can be drawn to the
thing with no place of the K kept, and a ridge keeps one, once (R1833, R1835). Other cases each have a part of what
would make the next places, or home's next step, as large as they should be (R1855, R1858, R1859, R1861, R1865).

Four things hold of all these passages and are not said again in each. A read here is the act done from physical space,
and its write is laid on it, the two a read–write pair, neither had without the other (R1972). So where a read is said
to have places so wide, to leave or bring a bit, or to tell something, the places, the bits and what is kept are the
write's, and the read itself presents only the density (R1955, R1957, R1958). What the read presents is the same every
time; what differs from one act to the next is where it is done from and what the write lays (R1970). The streams their
figures were worked on were made for them, and are no evidence about the world. And there is no new number (R1698). And
a letter holds only for the passage that says what it is: s is home's step in most of them and b/a in the rest, and σ,
r, e, w and q each stand for more than one thing in the section.

**A bit and its relation space imply each other.** A write leaves which place was kept, a bit at K = 2, and the next
read is taken from it (R1831). A bit's two values, named, are two ends, and every way those relate is a relation space
(R1645). The bit implies the space, never its weight: the weight is the premise of §2. Nothing carries the discrete over
to the continuous; the pick implies it. The classical pieces are superposition with the phase held (every superposition
is many such spaces, §13; R1839), the interval of chances and the convex hull; the reading is the series'.

**What the next read is** (R1831, R1896). It is not the kept place's own two ends. A relation space's two ends lie
across from each other, K steps apart (§2; R1830), and a kept place's are one step apart. Take them by themselves as a
and b, and every mixture of them has the weight 1/(1 + αs + s²), with α √2 at K = 2, √3 at K = 3, and nearing 2, two
buckets, as K grows (α is 2 cos ℓ, as in §2, their reach ℓ one step). It is a stretch between two picked points, which
has no horizon (R1670). What makes a cycle is that what is kept *sets* the next read. It can do so in three ways, and
one of them has to be put in.

*The middle of a place.* By either of the two moves below home goes to a middle, and it is this: the one point that
stands to a place's two ends alike, so that relating it to the near end gives what relating the far end to it gives. The
same holds of any stretch that kept places leave. It is the middle of the place's weight and half its turn, and the
exchange takes it to the middle of the place's mirror. It is not the middle of the two ratios, which always lies farther
out and which the place that ends at the horizon does not have: at K = 2 the middles are √2 − 1 and √2 + 1, where the
inner place's two ratios have ½ between them (exact; `runs/place-middle/check.py`). Classically it is the angle's
bisector, the dual vantage's name for it, and the scripts behind this section that lay places by the turn take it so;
those that lay them evenly on a line are the fine read's picture, where the two middles come together.

*With K held, by a move.* Home goes to the middle of what all the kept places leave together, and K stays as it is. This
is the pivot moved (§4). One edge falls in what is left, at home, and the thing is on one side of it or the other: one
bit, and the same again without end. It is never more than one, for a pair, since the next edges are as far apart as the
first kept place is wide. So for a pair a write at a K above 2 tells log₂ K bits at the first write and one at each
after it.

*With K free, by a move.* Home goes to the middle of the last kept place, and the next places are no wider than the step
it has just taken (R1854, R1862, R1882). That is the first page's write. More than one edge can then fall in what is
left. So a further write is not held to one bit: with places half as wide as the step it tells about a bit and a half of
a thing that holds still ("K from home's last step", below).

*By the handover* (its arithmetic is in "The handover", below). The last kept place is laid over the whole again, as a
minute hand lays each hour over the whole dial, and every write keeps log₂ K bits. Moves keep how near two places are
(R1826), and this takes two ends one step apart to two that lie across, so it is no move. It keeps the even weight and
not mixture, and nothing keeps both. So where a passage uses it as the cycle of a place that is held, it is put in.

*What each needs* (R1836). The move with K held needs the record kept, and nothing stretched. The place kept at a read
is always one step wide, so taken from the last one alone home goes half a step on and then on or back, and stands at 4K
places at most, right round: the place kept at the second read tells one bit more, and none kept later tells anything
new of a thing that holds still. What goes on is what all the kept places leave *together*, half as wide after each act.
The record need not be a list, since from a known start and K no two runs of picks end at the same home: home holds it,
if it stands as finely as all that has been told. Home's last step can stand in for the record, each step being half the
last ("One rule for the step", below; R1847). The move with K free keeps home and its last step and no more. Nothing is
stretched, and K has to be free to grow. The handover needs only the last place, and stretches it. One rule serves
whatever was kept, home holds nothing of the earlier picks, and it runs on with the record dropped. So one of the three
is put in with the keeping. All this is of a thing that holds still.

At K = 2 the move with K held and the handover leave the same record of a thing that holds still, bit for bit (BYS run
1). With a third, moves alone can use a larger K, for a thing on the pair's own ring: the axis, the member outside the
pair, stands near the kept place, a little off the ring, and more of the edges cut it (at K = 2, with the axis placed
for it, they cut it in four parts all alike, so that an act leaves two bits; exact). Which rule was used is in no
record, and is kept with its key (§10, §11; R1783, R1784). None of this picks a K for a thing (R1796). Searching by
halves is classical, and the reading was not searched for (`runs/next-read/check.py`, `runs/clauses/check.py`;
`plans/next-read.md`, `plans/clauses.md`).

**How much of the record is enough** (R1845). A stream goes on changing (§3; R1843), and then old places go out of
date. Say the thing moves at most m slots between reads, m no more than a half. Before a read it is known to some
width; the edge at home cuts that in half; and the thing then moves up to m either way. So the width W goes to W/2 +
2m, and settles at 4m before a read and 2m just after one. No choice of homes does better. There home goes from one
middle to the next by exactly m, toward the side the kept place is on. So by the widest the thing can be out one step,
always the same, does all the whole record does, and home by itself holds all that is needed.

*A thing that wanders* has a second size, the spread of its moves, σ, their root mean square, and it is less than the
most, m, unless every move is as large as every other. On the mean it is σ that counts, and there the record is best
used in another way. Above, home goes to the middle of all that the record allows. Here, and wherever a mean distance is
given, it goes to the record's best guess, the mean of where the thing may be, each place counting by how likely it is.
If the moves follow a bell, no way preferred, one step of σ keeps home at 1.260 σ from the thing before a read (root
mean square), and the whole record at 1.259 σ (computed). By a step of s (home's step, in these passages, and not b/a)
the mean distance is exactly σ · (s/σ + σ/s)/2, whatever the law of the moves, no way being preferred and no move told
by the ones before, so long as the thing stays in the slots next to home. It is least at s = σ, since the square of the
distance d changes on the average by −2sd + s² + σ², which in the long run is nothing. For a thing that moves one read
in ten the whole record holds home 1.47 σ from it and one step of σ only 1.66 σ (computed,
`runs/moving-record/jumps.py`): the record can tell that the thing has rested, and one step always the same cannot.

*No one step is best both ways.* Let a thing move evenly by up to m either way, σ being 0.577 m. Just after a read a
step of m leaves home 0.577 m from it, root mean square, and never more than m, as the middle of all the record allows
does; a step of σ leaves it 0.394 m, as the record's best guess does, but now and then far more than m, with no bound
(computed, `runs/section-5-cold/check.py`, `third.py`). With no step chosen, home at the middle of the last kept place,
the step is half a slot and the thing is told to 1/2 + m, within twice the best from m = 1/6, and from half a slot on no
rule for homes does better at the widest than leaving home where it is, though on the mean a cycle still gains, 0.197 of
a slot against 0.289 for read–write pairs whose homes are set beforehand, for even moves up to half a slot
(`runs/moving-record/average.py`). So what a cycle gains is most from what is slow against the slots: without end from a
thing that holds still, and down to 2m, at the widest, from one that moves.

*One rule for the step* (R1847), where K stays as it is. The still thing and the moving one need not be two cases.
Before a read all the kept places leave the thing within a width W, with home at the middle. The next middle is W/4
away, and W goes to W/2 + 2m. So the step s is W/4, and the next one is (s + m)/2: *each step is half way between the
last step and the most the thing can move*. After a first read, which leaves one slot with home put at its middle, the
first step is (1 + 2m)/4. Where m is nothing the steps halve, and where it is not they settle at m. By this rule home
stands at the middle of all the record tells, at every read (exact, for m up to a half). It is as quick as the record,
too, where a fixed step may take 1/(2m) reads to come up with a thing that holds still. So by the widest the thing can
be out home and its last step hold what is needed, and the record can be dropped with nothing stretched. The last step
is what says which act it is (R1836). m is put in as before, though it can be fitted (below; R1852). For a thing that
wanders with no most, σ stands where m does, and the rule comes to the one step above. It is close to searching by
halves, and was not searched for (`runs/one-step/check.py`; `plans/one-step.md`).

*What it costs, and what is not shown.* The size of the step is one number, the stream's, and the whole record needs
it too, to say how far old places are out of date. A thing that goes on away by as much as the step is never come up
with, and one that goes by more is left behind. The handover stretches the thing's moves by K at each act, so after
about log(K/2m)/log K of them it says nothing of the next read. What in the world makes such a step is in §15a, "A
grain of dust". One bit an act and a fixed step is the up-and-down method (Dixon and Mood 1948) and delta modulation;
that it equals the whole record, by the widest, was not found stated, on one search (`runs/moving-record/check.py`;
`plans/moving-record.md`).

*What could fit the step* (R1852). How large the thing's move is need not be put in. For the step to be right for a slow
thing and a fast one alike, home can have no step size of its own. So either its step changes by shares of itself, or
its size comes from the thing (§15a, "A size from the thing"). *Two kept places in a row* can tell it. If the thing
outruns home, home keeps finding it on the same side, and if the steps are too large, the side turns each time. So let
the step grow by a share when the side is the same as the last, and shrink by a share when it turns. Up by 1.33 and down
to 0.7, home keeps 1.44 σ off before a read, where the best step, told, keeps 1.26 σ, and that is so for a σ of 1/16 of
a slot and of 1/4096 (computed, at K = 2). Let σ grow sixteen times, and home is settled again in about forty reads.
What is kept is one thing more, the last side. What is put in is the two shares, which have no size, and up times down
has to be under one, or home may run away. For a thing that holds still the same rule closes in without end, but slowly,
by 0.13 of a bit a read on the mean over reads 10 to 40 and by 0.18 from there on (computed,
`runs/section-5-cold/third.py`), where halving leaves one. This is adaptive delta modulation (Jayant 1970, as described
in Dandach, Dasgupta and Anderson 2011, read in part), and nothing in the world, not made by people and not living, was
found that does it (`runs/fit-step/check.py`; `plans/fit-step.md`).

**The loss is the steps still to come** (R1853). What a write of K places misses (§4, "The quantization loss") is just
what further acts would bring. After one, home goes to the middle of the place kept. Read again at K = 2, and home
goes to the middle of one half of that place or the other, a step of π/4K, once right round being 2π. (A phase is told
in that measure. Once right round is half of the relation's own whole round, "Ring and circle" below, so by that
measure each step is half as large.) The two acts together are one write of 2K. And what is held at K is what is held
at 2K times cos² of that step, exactly. Go on so, and what is held, one less the loss, is the product of cos² of every
step still to come: at K = 2, cos²(π/8) cos²(π/16) … = 8/π², or 0.811.

*In ratios* each factor is 1/(1 + t²), the Cauchy's own density, t being half the place about to be cut, as b to a
from the place's edge: √2 − 1 at K = 2. Each next t is half the last by one square root, t/(1 + √(1 + t²)). So no
factor has π in it, and only all of them together do.

*Why they multiply.* Where a thing stands in its place is the sum of the steps still to come, each one way or the other.
If it is as likely anywhere in the place, the sides are even and say nothing of each other: they are bits. A step whose
side is not told keeps its cosine, and bits that say nothing of each other multiply. So what the read presents and what
the write lays meet here. Each further bit is a whole bit, and each brings about a quarter of what the last one did. The
bits have no end, and what they bring adds up to the loss. For a fine read the loss is the sum of the squares of the
steps.

*The count over the whole.* What is held is also (K sin(π/2K))² over (π/2)², the total squared: 2 over it at K = 2, 9/4
over it at K = 3, and from either by square roots at each doubling. The top is the count's, and the bottom is the same
for every K. In a writer's drawing the top is Archimedes' polygon and the bottom the circle (§15b). So the loss is how
wide the gap is between the discrete and the continuous, and the cycle is what goes across it, a bit at a time and never
to the end.

*Its limits.* All this is of a sharp read, a thing that holds still, and a small shift of the nexus; a finer pattern
is lost sooner. The steps are halvings, as home takes them by "One rule for the step" and by the first page's write,
its places as wide as home's last step (the next passage). By "Half the last step" they are not. There the squares of
home's own steps come, on the mean, to 1.04 times the loss of the place it starts in, since after a step of a place
and a half the thing can be in only two thirds of the next place kept (computed, `runs/write-cold/check.py`). The
product is Viète's (1593), and that it says the bits are independent is Kac's (1959). The share held is the known one
for a phase told in 2K places. That the loss is the steps not yet taken was not found on two searches (R1806;
`runs/halvings/check.py`; `plans/halvings.md`).

**K from home's last step** (R1854, R1862). The place kept says how far home has to go. So the step home has just taken
can set the places the next write lays, and the first page's clause is the plainest way: *they are no wider than that
step*. It is a comparison, with no ratio to pick, and home and its last step are all that is kept. With a step of s,
once right round being 2π, places f times as wide ask for a K of π/(fs), a whole number and 2 at least. The part f may
be another at every read. So long as none is over one line F, itself under 2, a thing that holds still is closed in on,
and home cannot run away from one that moves. That the places are kept so is put in. In the world a layer of rock that
breaks has them just as wide as that step, for a thing that holds still, and nothing was found that keeps them so for
one that moves (§15a; R1855, R1895).

*Why one step* (R1900). One read–write pair by itself does not ask for the clause. All that is put in for the read is
said of one pair, and with K held all of it stands and the clause is broken, a step beside home being half a place
(exact). But the clause can be said in the read's own terms. Home's last step tells that a thing that holds still is
within that step of home, to either side, and it is off by just that where it was at the end of a place beside home.
Home is an edge between places. So the next write lays two places or more within the step, one or more to each side,
just where a place is no wider than the step (exact), and two is the fewest any write lays. The clause then says that
the next read is a read of what was kept, which is home and its last step, and not only one laid over the whole. That is
put in, and no premise is saved.

*The two lines.* A line under twice the step closes in on such a thing as well. The line at one step is where places
that wide stop bringing a whole bit. With places f steps wide, f from 1 to 2, a write brings log₂(2/f) of a bit, some of
the side it leaves being told already, and at twice the step it brings nothing (exact). With narrower places it brings a
bit or more, on the mean (computed). For a thing that moves, it is the step and not the kept place that the next read is
held against, and so K can come down again. If two places had to lie within the kept place, K would at least double at
every read and never come down (`runs/clause-forced/check.py`; `plans/clause-forced.md`).

*Why* (exact). Let s be home's last step and d how far off the thing is. Take the largest of s, 1½ d and 1½ (s − d). A
write on a thing that holds still never makes it larger. If home steps to the middle of the first place its step is at
most F/2 of the last, and if to a later one, at most 1½ d, with the thing no more than a third of that step off. A write
can leave the largest as it was only by a step near 1½ d or by one onto the thing, and the write after brings it down.
So every two writes take it to F/2 of itself or less, or to a half where that is more; by the clause, to a half. A move
adds at most 1½ times itself. So, by the mean of the squares, home's steps are never over 3/(1 − F/2) times the moves,
F/2 being taken as a half where it is less: six times by the clause. Where F is under 1 they are never over 1/(1 − F)
times, twice where F is ½, since what is left after a read is at most half a place, F/2 of a step, and the next step is
the move with what was left before it and after it. The worst that a search on a grid found was 3.1 times and 1.9
(computed). Nothing in this asks that the moves be small. At twice the step there is no bound, and the places need not
narrow even for a thing that holds still.

*It has to be one line.* It is not enough that each part is under 2, since parts that creep up to 2 can leave a still
thing not closed in on. And K is a whole number. Made the nearest one, it gives places at most 1¼ times as wide as was
asked, so the bound holds for a ratio under 1.6, and by the half, so made, it is 2⅔ and not twice: there are moves, turn
about, that take home's steps to 2.1 times them (exact). From 1.6 on K never leaves 2 once it is there: home's shortest
step is then half a place, a part f of it asks for a K of 4/f, and that is no more than 2½ and is made 2. If K is the
least whole number that is large enough, the places are never wider than asked.

*K must be free to grow without end.* With K held under some most, home cannot be kept within a fixed number of times
the moves, for moves of any size. It is known in control, where a fixed most of bits a reading rules out such a bound
(Martins 2006, as Liberzon and Nešić and Sharon and Liberzon, cited below, give it). In the words here it is short
(argued). Say home were never farther off than C times the largest move, once its start has died away. Let the thing
rest a long while and then go on evenly for n reads, n well over C. Home's place then tells the size of the move to
within a fixed factor. The longer the rest, the more sizes there are to tell apart, without end, while n writes of at
most K places can leave only so many answers. So the six and the two are had only because the places narrow with the
step and all of them are there: a long rest makes K large, and the first write after it is the one that needs them. With
a most, home can still be kept within bounds set by the moves, but by no fixed number of times them ("A most to K",
below).

*What is lost.* Places w wide miss w²/12, where they are fine (§4, "The quantization loss"), so places f times the step
lose f²s²/12. Let M be the mean square of the thing's moves, σ², which is what a small move takes from what is held. Say
no move is told by the ones before, and that at every read the thing is spread evenly over the place it is kept in,
whichever place that is, with home at the middle. What home misses just before a read is, on the mean, the square of the
step it takes and the loss together. It is also M and the loss together, since the move has been added to what the last
write left. So in the long run the step's square is M, on the mean, and the loss is f²M/12, whatever the law of such
moves: M/12 at the ratio 1 and M/48 at ½ (exact, where the spread is so at every read). It is not quite so. In each
place the thing lies a little toward home's side, since places farther out are less likely, and so home's steps are a
little longer than the moves. For places that do not change, and moves wide against them, the loss is f²M/(12 − 2f²):
M/10 and M/46, which is about what a bell's moves gave (exact; `runs/section-5-cold/second.py`). So the clause gives no
number for the loss, which hangs on how narrow the places are. The numbers from here on are by the first count, whose
places are as wide as the step, and by examples.

*As wide as the step* (R1898) is the first page's example, K being the least whole number that is large enough. That is
the first count at which the fisheye next to home is no more than the step's own ("The two ways to K are one", below),
so no ratio is picked for it. After the first read a thing that holds still is always in one of the two places beside
home, whose middles are half a place off. So each step is half a place, K doubles, and each write tells one bit of the
thing, but for some near the start, at most about log₂ of the first K (computed, from K = 2 to 1,024): begun at K = 2
the third write tells nothing new where home's first step was a place and a half (exact). Home's steps are then the
halvings of "The loss is the steps still to come", one by one, and this is "One rule for the step" with nothing moving.
Were a thing that moves as likely anywhere in a place of the next read, the step's mean square would be M and up to a
quarter of a place's square more: p(1 − p) of it, p being how far a move goes past a whole number of places, as a part
of one (exact; the classical dither, Gray and Neuhoff 1998), and the loss would be on the mean between M/12 and M/9. The
rule does not quite meet that: after a step of half a place the next places are half as wide, and the thing is spread
over two of them and not one. So the loss was run: about a tenth of M where no move is told by the ones before (the
table, below), and 0.07 to 0.16 of M by moves that keep a pattern (computed). For a thing that mostly rests the mean
says little, since nearly all the loss is in the few reads after a jump.

*A ceiling for it* (exact). Let the moves be small beside the ring, of mean zero and none told by the ones before. With
s home's last step and x how far off the thing is, take V = s²/6 + x² − ⅔ s|x|, which is never negative. A write whose
places are s wide takes home t = (j + ½)s, to the middle of place j, and V falls by t²/6 at the least: by ⅔ j(j − 1)s²
more at the near edge of the place, and by no less farther into it. A move adds M to x² on the mean and makes |x| no
smaller, so it adds at most M to V. In the long run, then, home's mean square step is at most 6 M, and the loss at most
M/2. What was run came to 1.04 to 1.46 M. The way of showing it is ordinary, and it was not searched for
(`runs/first-count/check.py`; `plans/first-count.md`).

*Half the last step* (R1857) is the narrower case worked through, K being the whole number nearest to 2π/s, about twice
the first count. Nothing picks it: a smaller ratio gives a smaller loss at a larger K, none is best, and how small is
enough is not the loss's to say (R1810). A thing that holds still is, after the first read, always in one of the four
places nearest home (exact; `runs/section-5-cold/fourth.py`), and each write tells about a bit and a half of it
(computed). One that moves is told at a loss of about a forty-fifth of M, and that hardly asks how its moves are spread,
if none is told by the ones before. Against M it is much the same as long as the spread of a move, when one is made, is
no more than a third of the way to what lies across; but M is the share taken from what is held only for a small move,
and against the share the loss is more, a twenty-eighth for a bell's moves of that spread, and about a thirtieth for
moves by the Cauchy itself, however slow the thing. When the move grew sixteen times the width was right to about 2 in
100 one read after. Moves fitted to the places do worse, a to and fro so fitted with a loss of 0.078 M, missed by 2.15 M
before a read (computed; `runs/write-cold/check.py`). Whatever the moves are, chosen against it or not, the loss is
between M/108 and M/12, and where they have a mean of zero and none is told by the ones before, between M/72 and M/24
(exact, for moves small beside the ring and K not made whole). With K the least whole number that is large enough it is
never over M/12, for moves of any size (exact).

*Home can be farther off than the loss.* The loss is what a write misses of a thing as likely anywhere in its place.
Where a few moves are much larger than the rest home is off, after a read, by more. Let a thing jump by J, once, and
then rest. The step was J, so by the first count the next places are J wide and home is the edge between two. Home goes
to the middle of one of them, J/2 off the thing, though it had stood on it, and then is J/4 off, and J/8. So for a thing
that rests for long home's own misses come to M/3 and the losses to M/9, a third as much. By the half home is off by
J/4, J/16 and J/64, and the two come to M/15 and 11/480 of M (all exact).

*What the half costs.* Its loss, smaller than the first count's (above), is wholly paid for in bits, and for a thing
that moves other widths do better for the same bits (the table, below). With only four places on each side of home a
bell's moves are missed by 1.57 M before a read, and a thing that rests nine reads in ten by about 18 M. With only two
on each side home's longest step is a place and a half, so the next places are always narrower, and a thing that moves
is lost (computed).

*How many places to a side.* The same goes for any part. Let there be J places to each side of home, a thing past the
last being taken as in it, and the next places f times as wide as home's step. The longest step is J − ½ places, so no
next place is more than (J − ½)f times as wide as the last. Where that is under one the places only narrow, and home can
go in all no farther than (J − ½)/(1 − (J − ½)f) of the first places, so a thing that goes farther is lost (exact). With
only the place next door, J of 1, that is so for places as wide as the step, and for any f under 2. At one step wide,
two to a side will do, and a bell's moves then leave home 0.78 of their spread off after a read, against 0.32 with 64.
By 0.625, a new ripple's part of the stroke (§15a), two are too few and three will do (computed). So going to the middle
of the place next door, kept sharply, and making places as wide as that step do not together follow a thing that moves:
the far places have to be there as well, as a write's K are. (A home that goes on by a whole place, to its end, keeps
its places as wide as they were, and follows no closer than one: "When the thing has gone a place", below.) The run is
`runs/side-by-side/check.py`, and it was not searched for. *A ball under cups* (`ball-under-cups.html`) shows it, with 1
to 8 cups to a side.

*The width by many steps* (R1856, R1857). The places can follow home's steps over many reads, as ripples in sand follow
the water's strokes, which are not home's (§15a): at each read the square of their width goes a part 1/T of the way to
the square of the last step. The width is then a mean over some T reads, with no more kept, and T = 1 is the ratio 1. A
width that hardly changes mends what broke that ratio's band of a twelfth to a ninth: a thing spread evenly over its
place, all the places taken together, then stays so, whatever its moves are (exact). That is less than "What is lost"
asks for, an even spread in each place by itself, so the loss is inside the band and not at its foot: M/10 for moves
wide against the places. The rules side by side, no move being told by the ones before but in the to and fro; the first
was run under fourteen laws, the second under twelve and the third under eleven:

| The next places | A thing that holds still, bits a read | The loss, in M | Missed before a read, in M | A strict to and fro: the loss, and home off after a read, in M | Bits a read, a bell's moves |
| --- | --- | --- | --- | --- | --- |
| As wide as the last step, the first page's | 1 | 0.086 to 0.122 | 1.09 to 1.24, and to 4/3 where it mostly rests | 0.069 and 0.102 | 2.6 |
| Half as wide | about 1.5 | 0.0213 to 0.0234 | 1.02 to 1.07 | 0.020 and 0.024 | 3.8 |
| The mean of 10 steps and more | half the log₂ of 1/(1 − 3/(4T)): 0.056 at 10, 0.018 at 30 | 0.099 to 0.113 | 1.09 to 1.17 | 0.27 and 0.70 at 10, 0.31 and 0.89 at 30 | |
| Half the mean of ten | under 0.1 | as half the last step, by a bell's moves | | 0.034 and 0.089 | 3.1 |
| Three tenths of that mean | | about a third of what half the last step loses | | 0.013 and 0.032 | 3.8 |

(Computed, but for the bits of a thing that holds still; the to and fro in `runs/section-5-cold/third.py`.) A strict to
and fro goes one way and back by the same, turn about. The mean of many steps passes a ninth by a little, and only for a
thing that rests for longer than the mean is over. Three tenths of the mean takes at most a fifth of a bit a read more
than half the last step, under all the laws run. So for a thing that moves half the last step is not the best to be had
for its bits, but for a strict to and fro. There it leaves home nearer after a read, 0.024 of M off against 0.032 by
three tenths of the mean, though it loses more, 0.020 against 0.013. A width that follows one step is too wide after a
large step and too narrow after a small one, and against one width held all along it pays half the log₂ of the steps'
mean square less the mean of their log₂: for places far narrower than the moves nothing for steps all of one size, 0.92
bits a read for a bell's, and without end the more a thing rests (exact). What stays with half the last step is that it
is one rule for both kinds, with nothing of the thing's told and no T to choose (`runs/one-rule/samebits.py`).

*A short memory: the place kept and the old width.* Jayant (1973) sets the width from those two apart, and finds it
better than the last step alone, by few places and values that come fresh each time. In our words his rule is
w′² = ½w² + ½(f·s)², with s home's last step, w the old width and f how wide the places are beside a steady step: the
mean of many steps with T = 2, home and one width kept. Put into the cycle, with every place there and one thing
followed, his finding carries over, at a price. The cost here is bits a read at the same loss, the bits a kept place
leaves with half the log₂ of the loss in M added, so less is better and only differences mean anything:

| | T = 1, home's last step | T = 2, Jayant's | T = 10 |
| --- | --- | --- | --- |
| A bell's moves, places as wide as a steady step: cost | 0.95 | 0.60 | 0.42 |
| The same, half as wide | 1.04 | 0.50 | 0.32 |
| A thing that holds still, as wide: bits of narrowing a read | 1.00 | 0.34 | 0.06 |
| The same, half as wide | 1.54 | 0.46 | 0.07 |
| A bell whose moves go sixteenfold in size, up and down, every 20 reads, as wide: cost | 2.59 | 2.46 | 2.77 |

(Computed on made streams, on a line, the bits counted with the moves' law known; `runs/two-kept/check.py`,
`plans/two-kept.md`.) For a bell's moves the cost falls as the memory grows, and T of 1.5 already has about half of what
there is to gain. The narrowing for a thing that holds still falls the same way. So no one memory is best for both, and
the last step, the first page's, stays the one that tells a still thing a whole bit a read. Under twelve laws Jayant's
costs less than the last step by eleven, and by moves all of one size, either way by chance, 0.12 more. It gives up two
things: by a bell's moves its next places are wider than home's last step after 63 reads in 100, so it is outside the
first page's third clause, and its width is no step of home's, so the step no longer lays the places ("The step lays the
places"). Home still cannot run away, at any T, by places as wide as a steady step and moves not told by the ones
before: home's miss squared, with T/2 times the width's square, falls at each read by at least an eighth of that
square, less what the move adds, so the width's mean square is at most 8M and the loss at most two thirds of M (exact);
by the runs it is about a tenth.

*What such a rule is for.* Where no move is told by the ones before, no rule can miss less than about M just before the
next read: what is missed then is M and what the last write left, which is about the loss, or more after a jump. A K
held large enough misses M and no more, at more bits a read. So none of these is the rule that misses least. A rule by
the last step finds a K fit for the thing with nothing told, and the K found is the cycle's, on that thing, and not the
thing's own.

*What is known beforehand.* That the next width is the last one times a number set by the place just kept is known in
signal coding (Jayant 1973, read in part), and this rule is that, the number being how many places home went. The rule
itself is known there too: with two places to a side, the next places as wide as the last step, bar a correction at the
end place, is what Jayant gives as the simplest case of Stroh's (1970), to within half of one in a hundred. There it is
a guess at the size of what comes next. Jayant finds it does less well than a width set from the place kept and the old
width apart, for few places and a bell's values. So is it known there that such a width settles where each value is not
told by the ones before (Goodman and Gersho 1974, the abstract read), and that it does not run away: on the mean, for
such values (Goodman and Gersho; Mitra 1974 for four levels), and for some kinds of values that hang on each other
(Kieffer 1982). Setting it by a running mean is likely known there too, and was not looked up beyond one search. For a
reading of one side only, with a step that grows or shrinks by a factor, there is a bound for any input that has a most,
given for factors under 2 with a random error put in for the working (Aldajani and Sayed 2001); that 2 is of the step's
growth and not of this passage's line. Nearest is control by coarse readings. There how far off a thing is stays within
bounds set by its knocks alone, whatever they are and with none of them known, by finitely many places whose width, or
width and middle, are set again as it goes, widening and narrowing by turns (Liberzon and Nešić 2007; Sharon and
Liberzon 2012). So a bound of this kind is not ours, nor is the half claimed to be. Neither paper has the rule by the
last step alone, which is Stroh's. The line at 2, and the six and the two, were not found stated, on eight searches,
with one paper read and those two in part; nor was a width told by how many places home went, with a loss at one part of
the move, on five searches of summaries. Both are thin (R1806; `runs/find-k/check.py`, `runs/find-k/second.py`,
`runs/one-rule/check.py`, `runs/one-rule/rests.py`, `runs/one-rule/second.py`, `runs/one-rule/bound.py`,
`runs/any-part/check.py`, `runs/any-part/nearest.py`, `runs/ripples/check.py`, `runs/ripples/more.py`;
`plans/find-k.md`, `plans/one-rule.md`, `plans/any-part.md`, `plans/ripples.md`).

**The two ways to K are one** (R1871). K is the first count at which the fisheye next to home is too small to matter
(§3; R1870), and that leaves open what matters. The write says it, on the paint's side: the stage settles no K (§4;
R1874). Places no wider than the step home has just taken are places whose fisheye, next to home, is no more than that
step's own, however the fisheye is measured (exact). Too small to matter has to mean no more than that here, and not
less than it, or the first count would be one more and nothing would halve exactly. So the least K the clause allows
is that first count, and for a small step what is too small to matter is an eighth of the step's square, once right
round being 2π (§3, "K is when the fisheye stops mattering"). Held against a share that stays put instead, K has a
most ("A most to K", below); held against the step's length and not its square, K stops as well.

For a thing that holds still the fisheye never stops mattering. By places as wide as the step, the two places the next
write lays beside home are the two halves of the place just kept, unlike as seen from the old home and alike from the
new (exact). For a thing that moves the fisheye settles at about a seventh of what the move takes by places as wide as
the step, and at about a thirtieth by places half as wide (computed). The step comes of the thing's moves, so what
matters is still the world's (R1810), and that the places are held against it is still put in. Every K has one fisheye
next to home, so any rule for K can be said in its words; what is found is what it may be held against. The reading was
not searched for (`runs/k-two-ways/check.py`; `plans/k-two-ways.md`). `fisheye.html` shows it for a thing that holds
still: held against home's last step K doubles at each read, and held against a share that stays put K stops.

**The step lays the places** (R1967; Tom, of the wording offered: "yes, record the ruling and add it to section 5"). A
write lays its K places alike in weight, which is alike by the Cauchy, and physical space does not know the Cauchy
(R1958). Home's last step is enough to lay them. Each edge the next write lays stands to the one before as home now
stands to where it was, out to either side, until what lies across is reached, and K is how many that takes. With the
step a pair of whole numbers (p, q), the edge after (a, b) is (ap − bq, bp + aq), and the places end where a is no
longer above 0. So whole numbers and one sign do it, with no weight, no total, no π and no count beforehand (exact).
That the places come out alike is a result. How many it takes is the K of the passage above, the first count whose
places are no wider than the step, at every step (exact). No width is held against the step, since the step is the
width.

*What it costs.* The step seldom goes a whole number of times, and then the place that ends at what lies across is
short, the places are not all alike, and K steps do not come to the place across, as the first page's do. A step in
whole numbers lands there only at the nexus (classical, Niven 1956; R1785). The short place is by the horizon. No place
is wider than the step, so what the third clause gives still holds: a thing that holds still is closed in on, each step
half the last from the second on, and home cannot run away. On streams made for it, home is off by up to about a tenth
more or less than by K alike places (computed).

*What is put in.* The step is taken as a relation, by the turn, the first page's own move being home's last. Taken as a
length along a straight line it never gets across (R1873). *Again* here says how each edge stands to the one before, and
the laying is one act (R1541, R1872). It is the clause said another way, that the next read is of what was kept (R1900),
and saves no premise. The K is the cycle's and not the thing's (R1854), and nothing was found in the world that does
this for a thing that moves (R1895). A compass that sticks comes to K places with no Cauchy too, by a push and a hold
(§15a; `runs/step-again/check.py`; `plans/step-again.md`).

*What is known beforehand.* Both halves. That the last step sets the width is Stroh's (1970; "K from home's last step",
above). To turn a pair by one turn again and again, by adding alone, until one of the two would go below nothing, and to
count the times, is how Meggitt (1962) finds an arctangent, his turn being a fixed one; the HP-35 calculator worked so.
That one turn taken again cuts a ring into places alike but for a last one is as old as dividing a circle. Not found:
home's last step as the turn, K as the count that comes of it where the coders hold the number of places fixed, or
either on a ring. That is on seventeen searches of summaries, with Jayant's paper read in part and Meggitt's method in
another's account, which is thin (R1806).

**A most to K** (R1862, R1810). Say K can grow no further than some most. The places laid on a read are alike right
round, so none is missing and the thing is never out of reach. All that a most does is stop the places from narrowing,
at w = π/K for the most K. But the clause is lost there. Home is an edge, so its step is half a place at the least,
and a step of w/2 asks for places no wider than w/2, and there are none.

*A thing that holds still* is then never closed in on past half a place. Home goes to and fro across it by w/2 without
end, and all the kept places together leave it a width of w/2 however many reads there are (exact). The loss stops at
w²/12, which is π²/(12K²), the quantization loss of a fine read of the most K. With no most it goes to 0.

*A thing that moves.* Let r be the root of its mean square move, and the places half as wide as the step, K being the
least whole number that is large enough, up to the most. The width's root mean square is never over (r + 2√(r² +
3w²))/3, for moves of any size (exact), so the most adds a floor and takes no hold away. Where r is four of the
narrowest places or more the loss is little more than it was with no most, at two it is half again as much or three
quarters, and at one place and under it is mostly the floor (computed).

*The floor is home's and not K's.* It comes of home going to the middle of a kept place. With the same most, a home that
can step less than half a place goes under it: to the middle of what all the kept places leave together, by which a
still thing is told by a bit a read without end (exact; R1836), or by a step as large as the thing's own move, or one
that grows and shrinks by shares (R1852). There the kept place tells only the side. Each does less well than the write
with K free, 0.59 and 1.08 M off by the last two against 0.022 M (computed, by a bell's moves), and each has its price:
the whole record, or the size of the move, or two shares and the last side. The handover goes under the floor too, by a
stretch and no move (R1831).

*After a rest* the price of the most shows even so. Let the thing hold still for some reads and then go on evenly. With
K free home is never more than about 0.3 of a move off after a read. With the most, and the step that grows, the worst
is about 6 moves after 10 reads at rest and 63 after 160 (computed), and it goes on growing, as "K from home's last
step" says has to happen.

The most is put in, and so is the half. Whether a most to K holds for a thing, and which side of the floor its moves
are, is physical space's. Nothing was found that keeps by the places while its moves are large and by the step when they
are small. 1/12 is the classical number for an even place (`runs/most-k/check.py`; `plans/most-k.md`).

**One write under a most.** Is there one rule that keeps by the places while the moves are large, and by home's step
when they are small? Yes, at a price. Take the first page's write up to the most, and add one thing. Where home's last
step was no more than w, and the place kept is one of the two beside home, home does not go to its middle. It goes
toward it by its last step, made larger by a share if the side is the same as the last and smaller by a share if it
has turned, and never past the middle (1.33 and 0.7 here, as in "What could fit the step"). The kept place itself says
when to change over. So what is kept is home, its last step and the last side.

*What it gives.* The floor goes, at every most tried, a K of 2 among them. With r the root of the moves' mean square,
home's mean square miss after a read is about 1.08 r² for moves far under w, where going to the middle leaves w²/12
however little the thing moves. From 2w on it is the first page's write, to within a few hundredths. A thing that
holds still is told by about 0.18 of a bit a read (computed). And the trouble after a rest is mended. After a read
home is never farther off than w, or half the place kept if that is more, however long the thing has rested (exact),
where the step by shares alone is off by more the longer the rest. Home does not run away on any of 300 laws of move
tried. The next places are just those of the write with a most, so this rule is that write with home knocked by no
more than w/2 at a read (exact).

*What it costs.* The two shares are put in, and are in the record's key with the most K (§11; R1913). For moves far
under w it is about ten times farther off, by the square, than the write with K free, because only the side is told
there. Between, with r from about half of w to w, it can be worse than going to the middle: by a tenth for a bell's
moves, a quarter for a steady one, and twice for a strict to and fro. That was named beforehand as a thing that would
count against it. Other shares were not tried, and nothing in the world was found that does this or looked for
(`runs/one-write-most/check.py`; `plans/one-write-most.md`).

**An answer that leans** (R1848). A grain of dust (§15a) and a photon (§15) both only lean to an answer. So what in this
paper needs a *sharp* one, the place the thing is in kept for certain? Not the read. A third possible and K places alike
speak of places and moves, and not of what is kept. So the density, the nexus and the rest stand, so long as the lean is
alike at every place. A write still keeps which of its K places, log₂ K bits (R1955). Less of that is news of the thing:
by one photon's law, a² against b², 0.44 of a bit in place of one.

*Nor a cycle on a thing that moves.* At K = 2, let g(d) be how much more often the answer is toward the thing than away
from it, d being how far off it is: 1 if sharp, less if it leans. The spread of the thing's moves is σ, no way preferred
and no move told by the ones before, and home goes a step s. Once settled, the mean of d · g(d) is (s + σ²/s)/2,
whatever the lean, since the square of d changes by −2s · d · g(d) + s² + σ² on the mean, and in the long run by
nothing. That is least at s = σ, and σ is the best step in that sense. By the mean of d² it need not be: for a bell's
moves and a sharp answer 1.05 σ does better by a five-hundredth, which is nothing, but for a thing that moves one read
in ten 1.4 σ does better by a tenth (`runs/halvings/check.py`, H). And it is of a kept place that tells only the side: a
write of more places can take steps of more than one size. So the sharp read's step and the grain's are one rule. And
for a bell's moves one step of σ does as well as the whole record at each of six leans, from sharp to one thirty times σ
wide (computed). What a wide lean costs is that home stands farther off, and that it takes longer to come there.

*What does need it* (R1893). That every write on a thing that holds still leave all its bits, and the handover. An
answer that leans tells such a thing without end as well, more slowly. There the steps of "One rule for the step" halve
faster than answers that lean can put home right, and it stops short, 0.04 of a slot off with an edge blurred over a
tenth (computed). The step has to shrink as one over the act instead, and what is left falls as the root of the number
of reads (Robbins and Monro 1951). No count has to be kept for that: a step of s, as a share of the first push, is
followed by one of s/(1 + s) (exact; R1899). With places no wider than home's last step it goes on being closed in on by
itself, while the place next door is kept in up to about half the reads (the next passage). The handover needs a sharp
answer, since a wrong digit, once stretched, is never put right: with one in a hundred wrong, the first comes after 99
right ones on the mean. So sharpness is a limit, as a point is, and what would give it need not be known for the rest to
stand. Three members' reads were not worked, and the rule for d · g(d) was not searched for
(`runs/sharp-reads/check.py`; `plans/sharp-reads.md`).

**A lean and the next places.** If an answer only leans, can home run away with its places taken from its own step? It
hangs on whether the lean has a width of its own or goes with the places.

*A wrong answer is a right one about another point* (exact). Say the place kept is not the one the thing is in, and that
the gap between the thing and that place is e. It is then the right place for a point e from the thing. So home follows
that point, for certain, and the point's moves are the thing's own with e put on at one read and taken off at the next.
All that "K from home's last step" says holds of it. By the first page's clause home's steps are never over six times
what the thing's moves and twice e come to together, each by the mean of the squares. By the half they are never over
twice what they come to, with K the least whole number that is large enough, and never over 2⅔ times with K the nearest.

*A lean with a width of its own,* the same however narrow the places are. Then e has a size that the places do not
change, and home cannot run away. The places stop narrowing at about the lean. For a thing that holds still home's
step comes to 1.5 leans and home is off by 1.1, by the whole step and by the half much alike, though the loss stops at
about a fifth of what the lean takes by the whole step and a twenty-third by the half (computed).

*A lean that goes with the places,* the place next door being kept as often however narrow the places are. Then e
grows with home's own step, and home can run away. Say the place on either side is kept with the chance p/2 each, so
that the right one is kept more often than either for p under 2/3. With places as wide as the step, a still thing's
step shrinks by its mean square only for p up to about 0.50, or 0.38 if the places may be any part of the step and the
worst is taken (computed). Past that home nearly always still closes in, up to 0.80, but now and then goes so far off
that no number of moves bounds its steps, only the ring. So with a lean of this kind the first page's third clause is
not enough by itself, as it says.

*Narrower places mend it* (exact). Let K be the least whole number that is large enough, so that places by the half
are never more than half the step. What is left after a read is e and half a place together. If that is under one
place, by the mean of the squares and wherever in its place the thing is, then by the half home cannot run away; for
places no more than F of a step it has to be under 1/(2F) of a place. The argument is the one for 1/(1 − F) in "K from
home's last step". With the place next door kept as above it is √(¼ + p) of a place at most, so by the half home
cannot run away for any p under ¾, which takes in every case where the right place is kept most often. (With K the
nearest whole number the places can be ⅝ of a step, and the argument reaches only p under 0.39.) This is a reason for
places narrower than the step where an answer leans by places. It is no reason for the half: which part is narrow
enough hangs on the lean.

*On any line, one condition* (R1912; exact). The next read need not be along the same line (R1910), and then there is
less room for a lean. Take what is left after a read, how far home then is from the thing along that line, by the mean
of its squares and at the worst place the thing can be in. If the faults are alike to either side, home cannot run
away on any lines, by moves not told by the ones before, while that is under a third of the last step's square. For
any other lean under a quarter is enough. A sharp answer by places as wide as the step leaves just a quarter, so a
lean has only what lies between a quarter and a third.

So by places as wide as the step the place next door may be kept in one read of twelve, and no more where the lines
may lie anyhow: past that, lines can be picked by which home runs away. By quarter turns it is about two reads in
five, and by lines drawn by chance a little more (computed), where one line allows about half. By places half as wide
as the step any chance of next door is taken, on any lines and so on one line too. If only the right place is kept
most often, 0.6 of a step is narrow enough. A lean with a width of its own cannot make home run away on any lines
(exact). The loss, the least that can be missed, stays about a tenth of the whole move while the lean is small, 0.116
of it with next door kept once in twenty (computed; `runs/lean-turned/check.py`; `plans/lean-turned.md`).

*What a leaning read misses* is two parts (R1914). Let the lean be alike at every place and to either side, and the
thing as likely anywhere. What is kept is then what a sharp answer keeps, sinc²(π/2K), times the square of the mean of
cos(jπ/K), j being how many places over the kept one is (exact). The first is the stage's and the second the lean's. For
a fine read what they miss adds: w²/12, the quantization loss, and q²w², q² being the mean square of the fault in
places. In the cycle the two together are just how far off home is after a read, by the mean of the squares, within
three in a hundred (computed). With next door kept once in twenty, by places as wide as the step and by quarter turns,
they are 0.116 and 0.070 of the whole move, 0.186 in all, where a sharp answer misses 0.101. By the half it is 0.036 in
all. A lean with a width of its own misses its own square, whatever the places are, so there narrower ones bring little.

So the condition can be said by what is missed (exact, for small places). By places as wide as home's last step, home
cannot run away on any lines while the lean misses less than the quantization loss. It is enough and not always
needed: a lean with a width of its own misses more than that, and home does not run away. By the half the lean may
miss 13 times as much as the loss there. The two parts are ordinary (Bennett 1948; Widrow 1956), and the condition
said so was not searched for (`runs/lean-loss/check.py`; `plans/lean-loss.md`). `next-door.html` shows it, on one
line, by quarter turns and on lines picked against it. There the middling run goes on closing in for a good while
after the mean of the squares has begun to grow, a few runs going far.

*What no part mends.* One answer in ten kept anywhere on the ring sends home that far off each time, at any part. A
lean that falls off only as the inverse square of the distance, counted in places, has no mean square but the ring's,
and at a quarter of the step home's steps were still 6 to 10 times the moves (computed).

*What is known beforehand.* Signal coding meets wrong places as faults on the way to a far copy, which then keeps
another width than the sender's, and mends it by letting the width forget its past, at a cost in how well it follows
(Goodman and Wilkinson 1975, the abstract read). Here there is one home and no copy, and what is wrong is the answer
itself. A lean that goes with the places, and how wide it may be, were not found stated, on a thin search.

Which kind a thing's lean is belongs to the thing and is paint (R1695); nothing in the world was looked for here
(`runs/leaning-clause/check.py`; `plans/leaning-clause.md`).

**When the thing has gone a place** (R1862, R1788). So far the next read comes at some beat that nothing here sets, and
K follows from how far the thing goes between two. It can be the other way about. Hold K, let nothing happen while the
thing is within one place of home, and let the next read be when it has gone one place, to either side, home going that
one place. Then, for any path with no jump in it (exact): the third clause is kept at any K, a place being just as wide
as the step, so neither a size nor a share is put in for the thing; home goes only among the places the write laid, and
what an act leaves is a side, one bit; home is never a whole place off, the mean square of what it is off being under 12
times the quantization loss of a fine read, 4 times for a thing that goes on steadily and 2 for one that goes by chance;
the same path gone through at any other pace, even or not, leaves the same record, so no beat is in it; where 2 or 3
divides K, the record with places twice or three times as wide is read off this one alone; and at K = 2 a place ends at
the nexus, so the read comes when a and b are level, which a balance can tell with no size known (R1765).

So one of the two is put in and the other follows from the thing: a beat, and then K, or K, and then when. At as many
reads as there are acts, the first page's write, worked with places half as wide as the step, leaves home off by as much
for a steady thing, and by about three times as much, in the mean square, for one that goes by chance (computed). And
the records alone tell something of how the thing goes, with no clock: with places half as wide the acts are twice as
many if it goes steadily and four times if by chance. That is paint.

*What it gives up.* A thing that holds still brings no read, so it is told to a place and never closer. Two of the first
page's clauses are changed: what is kept is which end of the places next to home the thing has come to, not which place
it is in, and something has to give way just then (§15a, "What gives way"); and home goes to that end, by one of the K
steps, not to the middle of a kept place. Told with knocks, a tenth of a place does little harm, and at three tenths
nearly all the acts are the knocks' (computed, at a hundred looks to a step). After a jump the read is the first page's
again. One rule can also close in on a still thing, but it needs a beat (the next passage).

*Known.* A coder that sends a side when its input has gone a fixed step, with no clock, is asynchronous delta
modulation, of the 1960s; that reads so taken do better than even ones for a thing that goes by chance is Åström and
Bernhardsson's (2002); and records that nest are the crossing tree of Jones and Shen (2004). Three searches, summaries
only. What is said here is where these stand in the read: the step is one of the K, and at K = 2 it ends at the nexus
(`runs/when-it-leaves/check.py`; `plans/when-it-leaves.md`).

**What a beat is for** (R1866). Can one rule follow a moving thing as the last passage does, and also close in on one
that holds still? Not with no beat: a record that is the same at any pace is the same whether or not the thing rested on
its way, so a rest leaves nothing in it (exact). Something has to go on while the thing does not, and a beat will do.
With a beat one rule does both, the first page's third clause read a little more widely. A read comes at a beat, or as
soon as the thing has gone one place from home, whichever is first; at a beat home goes to the middle of the place the
thing is in, as on the first page, and at a leaving it goes the one place. *The next places are as wide as home has
gone, at the farthest, since the last beat.* For a thing that makes no jump, one that holds still is told by a bit at
every beat, without end, and the loss goes to 0 (exact). Home is never more than a place off, and the places are never
more than six times as wide as the most the thing covers in a beat (argued; the widest found was about twice). A rest is
paid for when it ends: the places double at each leaving, so a thing that goes on after ten beats at rest brings some
twelve reads in the first beat, after forty some forty-two, and then it is as before. And no time is asked, only which
came first, a beat or a leaving, so the beats need not be even and their length need not be known, and neither of a
tick's two declarations is made (§11; R1788); at rest K doubles at each beat, so it counts them. So a beat is for rests
and for nothing else. While the thing goes on without a jump, the order of the places it comes to is enough.

*A train and its stops* is the case (`train-stops.html`, `runs/one-write/train.py`). Two flags stand one place either
side of home, and an entry is made when the train comes to one. A way with a stop in it, and the same way gone evenly
with none, leave the same list, all 2,000 times tried; a clock on the train's own wheels does no better, since it rests
when the train does. With a clock on the wall they part, and a train that has stood for twenty strikes is told to a
millionth of the way between two stations, at even strikes or uneven. So what is needed is not a clock but something
that does not stop when the thing does.

*It is no better write.* The first page's write is this rule with the leavings bringing no read, and it does both things
already, by reading at every beat. Against it, worked with places half as wide as the step and to as many reads, this
rule leaves home off by about as much for a thing that goes by chance, 0.27 of what the move takes against 0.25, and by
more for a steady one, 0.17 against 0.12, and loses more, a twentieth to a fifth of what the move takes by the paths
tried, against about a forty-fifth (computed). What is found is what the beat does there. If a thing at rest is seen
with knocks, the places stop narrowing at 1.4 to 3 times the knocks' spread, the more the oftener it is looked at
(computed).

*What is put in* is a beat, and that a leaving brings a read. What in the world would be the beat is not said; for the
leaving see §15a, "What gives way". It was worked on a line, for moves small beside the whole round, and K was not held
to a whole number. Coders whose steps follow their own answers are old, and control by coarse readings has widths that
narrow and widen by events. This rule was not found stated, on two searches, summaries only, which is thin (R1806;
`runs/one-write/check.py`; `plans/one-write.md`).

*Another thing's leavings* (R1925). In this framing what goes on is a thing read, so a beat can be another thing's
leaving: two cycles at one vantage, each with its own home, tied so that each time the second leaves a place the first
has a read at a beat (R1933). One home cannot do it alone. Read between two things that are apart, its steps stay about
the gap between them, so neither is told closer than that (argued from R1862 and R1898, and computed on a line with
places even: read in turn between two still things, its places stay about four fifths of the gap wide and it is about a
fifth of the gap off at the median, as much after 2,000 reads as after 100, while two homes close in on each as on one
thing; `runs/one-home/check.py`). A still thing is then told by a bit at each of the other's leavings, a rest of both
leaves nothing, and the beats need not be even (exact). What it costs is the other's going on. Read with K held, a thing
that moves by chance leaves about 0.83 times in a unit of its moves, looked at in steps (computed); read by this rule
with no beat of its own, its places double at each leaving, so the first is told only as the log of how far the other
has gone (exact). Where each is the other's beat the beats come bunched, since a leaving narrows the other's places and
narrower places are left more often: 8.5 beats a unit, and a loss about twenty times that of even beats at the same rate
(computed). In every case tried, home stayed within a place, and the places within six times the most covered between
beats. What in the world would be that second thing is not said, nor that anything keeps two homes at one vantage or
ties them so; both are put in (`runs/beat-other/check.py`; `plans/beat-other.md`).

**What keeping a place is for** (R1867). To keep one of the K costs the quantization loss. What does that buy? Set it
beside keeping an amount, as a comet keeps every push it is given in its speed. Let what is kept be knocked, a little
at each act. The amount takes in every knock. The place, put back each time to the middle of the place it is in, is
not changed by any number of knocks that are each under half a place (exact). So it pays the loss once, where the
amount pays something at every knock.

*How long.* Let the knocks follow a bell, their spread a hundredth of a round. An amount then holds 4.6 bits after one
knock, 2.9 after ten, and 0.03 after a thousand. Eight places right round (K = 4) hold their 3 bits after a thousand,
and 2.99 after a million (computed). They have to be wide against the knocks. Under about 3½ knocks wide the amount
does better, and thirty-two places have lost nearly all after a thousand. Past that a longer wait costs little: the
best width is 9 knocks for a thousand of them and 14 for a billion.

*It takes the act by act.* Between one putting back and the next the place gathers knocks as an amount does. Eight
places over a thousand knocks hold their 3 bits if they are put back after each, and under one bit if after every
fifth. Each putting back brings several beginnings to one end, so something is passed on (R1748).

*Two halves.* Keep a byte in a row of eight, each the one before doubled, which is the handover. A row of amounts goes
as deep as a row of places at first, and after a thousand knocks it has nothing left, where the places still have it
after a million (computed). So moving home, or handing over, makes the place kept at the next read tell something new,
and keeping a place makes it stay told.

*Its limits.* One knock of half a place or more undoes a kept place, and where such knocks are common it gains next to
nothing. It is said of a record, whose places stay as they were kept. The first page's write keeps only home and its
last step, and home is itself an amount: if it is knocked, that is to the write just what a move of the thing's would
be, and the next reads put it right as they would that (exact). So this is a reason to keep places, and no proof that
a write must. How knocks come is paint. The gain is well known in passing signals on: a signal cut to steps can be
made fresh at each station, and gathers no noise (Goodall 1948). Only the reading of which half does which is ours,
not searched for (`runs/place-or-sum/check.py`; `plans/place-or-sum.md`).

**Why the parts of the write** (R1929). Given a thing to be told, two parts of the first page's write are held with no
reason for them: that something is kept at each read, and that the next read is a read of what was kept (R1900). (In
§2, "What is left at the bottom", these two are one line, and that which place is kept hangs on which of them a thing
stands in is another; R1935.) Together they are what a cycle is. The others have reasons. That what is kept is a
place, and no amount, has the one just given. That the next places are no wider than home's last step has the one in
"K from home's last step". The three that are left are home's.

*Why home goes to the middle.* It names no number. Change the ends of the kept place over, and only two points stay
where they were, its middle and the point across from that, and only the middle is in the place (exact). The two ends
can be told apart, one being nearer the old home, so home could go some part of the way along instead; which part
would then have to be put in. The middle is also the nearest home can be sure of being to a thing that holds still,
half a place at most (exact; classical). And with home short of the middle, in a place beside the old home, such a
thing can be farther off than the step, while past the middle the two sides of home no longer hold as much of the
place each. It is not the home that leaves the most bits. In made things, home a third of the way along made K grow
faster and ended nearer a moving thing too, by a larger K (computed).

*Why home moves at all.* A thing that holds still does not need it. Leave home where it was and double K, and each kept
place is half the last and inside it, a bit a read (exact). What moving gives is the step. Home is an edge of the places
laid about it and never inside one, so the middle of any place is half a place from it or more, and the step is never
nothing. So a finite K always serves (exact; §2, "Why a read has a finite number of places"). With home left where it
was, the gap between the middles of the last two kept places could stand in for the step, but that gap can be nothing,
as when one place is kept twice, and then no finite K is large enough. This does not show that no other rule would do.

*Why home stays until the next read.* What moves home is a write, the one between two reads, and nothing else is kept
between them. If home went on by itself, how far would have to be said: by its last step, or by that and the change in
it, and so on. Each is one more count put in, and staying puts in none. It favours a thing that holds still all the
same, and which way suits a thing is the thing's (R1863).

*What is not put in.* Nothing is said of whether the act leaves the thing where it was, and nothing need be. Only how
home and the thing stand counts, so a thing knocked one way and home knocked as much the other leave one record (exact).
A knock by the act is then a move of the thing's. If it goes with the place kept, the figures for moves not told by the
ones before are not for it. All this is argued, and no proof that a write must be so (`runs/why-the-write/check.py`;
`plans/why-the-write.md`).

**Two writes, two questions** (R1868). A write can go on from home and its last step, as the first page's does, or
from every place kept, the record. When home is knocked a little at each act, they turn out to answer different
questions. Lengths here are in knocks, a knock's spread being 1.

*Where the thing is from here.* Let each place be told from the last home, and home go on from wherever it is. Then a
knock to home and a move of the thing the other way leave the same record, so nothing made of the kept places can tell
the two apart (exact). And before a read there is one fresh knock that nothing kept can hold. So of a thing that holds
still no write is off by less than 1 then, and the first page's is off by 1.0 however long it runs (computed). For
this question a record adds next to nothing.

*Where the thing is from something that stays.* Let there be a start that is not knocked, and put home to its place
against that start at each act, one knock off. The first page's write is still off by 1, since home and its last step
are all it keeps. The record of a thing that holds still, at K = 2, is off by 0.63 after ten reads, 0.14 after a hundred
and 0.04 after a thousand, falling, in the end, as one over the root of the reads (computed).

*What the record asks for.* A start that is knocked less than home, which the next paragraphs take up. It asks also
how large the knocks are, for its places have to be weighed. Taken each as sure, one place kept wrongly is never put
right, and the record stops at 0.69, where the first page's write mends such a place in a few reads. And it asks for a
slow thing. Its old places go out of date ("How much of the record is enough"), and once the thing moves about as far
at each act as home is knocked, the gain is gone.

*The start need not stay put* (R1869). Let it be knocked too, but by a share r of what home is. To the record a knock to
the start is as a move of the thing's, so of a still thing the record closes in for a while and then stops, at about
1.12 √r of a knock for r up to a third: 0.35 at a tenth, 0.11 at a hundredth (computed, K = 2). So nothing has to be at
rest. The start has only to be knocked less than home, and how much less sets how close the record can come. Home cannot
be it, since home is what goes, and no record tells where the whole stands (§11; R1784), so it is brought. Nor can the
record say whether its start has moved. It takes something else to tell that. What in the world could be such a start is
in §15a, "What a record is told from".

*Two trains side by side* make both plain (`two-trains.html`, worked out in `runs/two-writes/trains.py`). Through a
window of yours, your train gone one way and the other gone the other way leave the same record (exact). With a platform
seen as well the two rides part, unless both trains went, equally far and opposite ways, which is one ride. With a
platform that can roll too, every ride has another that leaves the same record, platform and all. Then let your train be
jolted before each look, the other stand still, and each look keep only which side of yours it is on. After a thousand
looks with no platform it is known to one jolt where the other train is from here, and to 31 where it was from the
start. Told from a still platform it is known to 0.04 of a jolt, and from one that rolls a tenth of a jolt at each look
to 0.36, much as after thirty (computed). The trains are the play, and the platform is brought.

So the first page's write brings in nothing from outside to follow a thing. A record tells where the thing is from a
start, as well as its start is steadier than home, and it brings that start in. A record can also be weighed without
being kept, of a thing that holds still, where home is not itself knocked by as much at every act. A body that grows
by what hits it does that by its weight (§15a, "A body that grows"; R1899). This was worked on a line, with knocks by
a bell. Averaging coarse answers, and dead reckoning, which gathers its errors where a fixed mark does not, are well
known, and no source was looked up for them. Only the reading of which write answers what is ours, not searched for
(`runs/two-writes/check.py`, `runs/what-stays/check.py`; `plans/two-writes.md`, `plans/what-stays.md`).

**A turn gone through again** (R1832). No move stretches a place, but a turn can be gone through more than once. Say
something turns by t at each go, alike every time, and begins at a known home. After K goes it stands at t ⊕ t ⊕ … ⊕ t,
K of them, and that is the handover of the turn, with no place stretched. Read from that one home after 1, K, K², …
goes, each time from a fresh start, the places kept are the digits of the turn: log₂ 2K bits at the first read, counted
right round, and log₂ K more at each after it. What is put in there is the start, that the goes are alike, which no
record tells and which is declared (R1788), and the waits. With sharp reads the kept place tells which of K and sets
nothing, so these are read–write pairs whose kept places set no home, and they go deep since each waits longer than the
last. The photon sent again and again through one plate is the case measured (§15, HND), though its one answer is not a
sharp read, and there the digits kept do move its homes. A place that is only held has nothing that goes through a turn
again, and for it the handover stays put in. A thing doubled at every cycle is §15a's ("The stretch in the world"). *The
same tap again* (`same-tap.html`) shows it, and what goes when the start, the likeness or the waits are taken away.

*What a kept place saves.* After j goes the writes have laid 2Kj edges right round, so the places kept by writes with
homes set beforehand, each from a fresh start, tell at most as many parts as 2K times all their goes together. At K = 2,
the places kept by sixteen writes of one go each then tell 6 bits at most, and n bits need 2ⁿ/4 goes or more. With what
is kept setting each next home, n − 1 writes of one go do it. For sixteen bits that is 15 writes and 15 goes, against
16,384 goes with homes spread beforehand, or 15 writes and 32,767 goes with the waits doubled. So waiting saves writes,
and only what is kept, setting the next home, saves both. Measured swings are read so in §15, "A swing read so". The
home has then to be placed as finely as the thing is to be told. What could place it, though no finer than one read, is
in §15a, "A home that is drawn" (R1833).

*Fair bits do not show what is read.* Let something be doubled at every act, and be knocked by about e at each. Its
first place is told to a little short of log₂ 1/e bits, and every later act still leaves a fair bit, but of the knocks
and not of the thing. Finding a period by waiting longer is classical; the reading was not searched for
(`runs/stretch/check.py`; `plans/stretch.md`).

**What no range costs.** A read is never given how far off a thing may be (R1730). That has a price, and the price is in
the density. With s = b/a, the density per ln s is ab, where a² + b² = 1 (§2 "Charts"): s/(1 + s²), greatest at the
nexus and the same at s and 1/s. So to tell b to within a small part f of itself takes log₂(π/(2ab·f)) bits, by a move
or by the handover. The formula is known for any density (Lindstrom 2019, eq. 17); here the density is the Cauchy. Give
a and b their sizes, A and B, with A known, the bridge, put in. The fewest bits are needed at A = B, the nexus,
log₂(π/f), where an even list over a known range takes log₂(1/f). So the price of no range is log₂ π, 1.65 bits, at the
least, the π being the density's total, which we add up and no read does (R1639). An A out by a factor r adds log₂((r +
1/r)/2), 0.3 of a bit for 2, 2.3 for 10, 9 for 1,000: how far off a thing is need only be guessed, and a bad guess costs
little (`how-heavy.html`). Two buckets pay 2 bits at the nexus and the law of one kind of posit 1, and far out the order
turns round, the posit's paying 0.35 of a bit more than the Cauchy and the buckets' 0.65 less.

*What this does not show.* The Cauchy is not the cheapest law, at the nexus or far out, and cheapness is no reason for
it. Writing on the read is not the shortest way to say how large a thing is: to say which doubling it lies in, from 2⁴⁰
to 2⁴¹, it takes about 42 bits where a code that counts the doublings takes 11 (Elias 1975). Nor does any of it pick an
A or a K. That a weight fixes a length in bits is classical (Shannon 1948). The Cauchy's own case was not found stated
in fourteen web searches, nor in four papers of Lindstrom's; it is his formula with the Cauchy put in. The figures, and
what it costs far out, are in `plans/no-range.md` (`runs/no-range/check.py`; essay 65).

**One pair, two uses.** The pair {0, 1} is the same in both acts (R1647). Read, its ends bound the relation space
between two members, and the nexus is their equal share; written, the record keeps one of the two, and by the handover
the old nexus becomes an end of the next read. The continuum is the relation space's, the ring of K places the write's,
laid on the read (R1707, R1955), and a bit is the record's, not the read's (R1644). The frame needs no angle: two poles
and the chord between them, the weight da/(a² + b²), the exchange s ↔ 1/s, with no plane, right angle or arc (R1646);
the Thales semicircle on the poles is the dual vantage's drawing. Worked out by us with no table and no transcendental
call, every ratio of two measured records came to the slot that edges laid by the tangent give it, the working going 3
to 4 bits deeper in float64 than the arctangent (BIT run 1, CBU runs 1 to 3). By this handover, among laws with a
density, only the Cauchy gives the next read the same structure again (CBU). Two buckets' law has a handover of its own,
and the eighth turn takes it to the law of one kind of posit ("What no range costs", above); of the four laws tried, the
Cauchy alone goes to itself (CBU run 3).

**The ends and infinity.** With home written as 0, the ratio's chart gives home the greatest density and the horizon
none, and by the handover, at K = 2, a write's old nexus lands on one of the two, on the horizon when the half next to
home is kept and on home when the other is (R1882). Which end is home comes with the orientation, the direction a read
faces, and no chart chooses it (R1880, R1744). A chart chooses only which end is written as 0. In the ratio's chart
the density is greatest there, and that does not make it home: on the chord the two ends weigh the same, 1 each, and
the nexus 2. The exchange, taken as another way to write the two ends, moves no home. Taken as a move of the places it
is a mirror (R1897; "The orientation is carried, never made", below). The relation space prefers neither end (R1739).
Through the pair a write of capacity K meets infinity, the last slot's far edge, reached in K equal steps and met
again every cycle (R1648).

**The handover.** After a write keeps a half, that half is laid over the whole relation space again, a stretch and one
of the three ways on (R1831, R1896). The focused half, from home to the nexus, is laid by s ↦ 2s/(1 − s²): home stays
home and the old nexus goes to the horizon. The diffuse half, from the nexus to the horizon, is laid by s ↦ ½(s − 1/s):
the old nexus becomes home and the horizon stays the horizon. Either way the kept half's own middle, √2 − 1 or √2 + 1,
is the new nexus. Each is a rational map (R1653), the first s ⊕ s and the second (s ⊕ s) ⊕ ∞. This is the baker's fold:
stretch, fold, and the slab is a slab again, even, ready for the next (essay 42). The kept half's bit is recorded, and
the next read presents the whole again, as every read does.

**The same on both sides of home.** From here to the end of "With no density asked" the slots are laid on both sides of
home, from one horizon through home to the other, and a ratio has a sign that says which side. The one edge a write at K
= 2 lays is then home and not the nexus, and s ↦ ½(s − 1/s) lays either half over the whole, its middle becoming home.
It is the same arithmetic: in each laying the handover doubles a place's weight fraction and drops the whole, so the
bits are the fraction's binary digits in both (on 2,000 places at K = 128 both gave the same slot).

**One write, two routes: a guarantee.** A write of K slots can be had two ways.
- **Held whole.** Every two neighbouring spans of equal weight are a balance that rests level (§5a), K − 1 balances in a
  tree. With the paint in the slots, all of them tip at once, and the write is the path down them.
- **Read at K = 2, log₂ K times.** Each read's write lays one edge, at home, and lays the kept half over the whole
  relation space by s ↦ ½(s − 1/s): that is the handover.

The two routes keep the same slot for every paint and every K = 2ⁿ. The relation space's own arithmetic guarantees it,
with no angle:
- the middle of two ratios, built as the slots are built, is half their sum under tangent addition (m ⊕ m = a ⊕ b);
- the handover is a ratio added to itself and turned to the horizon, h(s) = (s ⊕ s) ⊕ ∞;
- so h carries the middle of two ratios to the middle of their images, a rational identity once each square root is held
  to its square;
- so, by induction, h lays each half of the K slots, edge onto edge, over the K/2 slots.

**Checked** (HOV run 1): the identities are exact, and the slots' own construction, run in exact algebraic numbers, is
exact to K = 256 and within 10⁻³⁰⁰ to K = 1024. In the dual vantage's chart this is angle doubling read as binary
digits, which is classical, so it is a reproduction. The statement in ratios, as the two routes of one write, is the
series'.

**Only the Cauchy.** The converse holds too.
- **The address.** The signs of s, h(s), h(h(s)), … spell a binary number, and that number is the Cauchy's weight
  fraction from the left horizon. So the Cauchy's slots are defined by signs alone, with no total and no π. Checked
  against ½ + arctan(s)/π, the dual vantage's name for it, it agrees within 4·10⁻¹¹⁵.
- **At one K.** Lay the K slots by any other law with its median at home, and let what falls in a slot be handed on at
  the slot's middle. The two routes then agree for every paint exactly when each slot's middle lies in the Cauchy slot
  that holds its pair at K/2.
- **At every K.** They agree at every K only when the law is the Cauchy (UNQ runs 1 and 2).
- **The band.** A law whose weight fraction differs from the Cauchy's by at most δ keeps the routes together for every
  K ≤ 1/2δ, so the band closes on the Cauchy as K grows. The chord's equal steps part them at K = 32. A law laid in
  s^σ, which keeps home, the nexus and the exchange, parts them at K = 1024 when σ = 1 ± 1/128. In all 27 laws tried,
  the parting came at the first power of 2 past 1/2δ or the next.

So keeping home, the nexus and the exchange is not enough; the Cauchy's weight is. The uniqueness is classical: among
laws with a density, the Cauchy is the one the handover leaves unchanged (Chin, Jung and Markowsky 2019, Lemma 6; Umeno
1998; Aaronson 1978). The criterion at finite K and its band are the series' own statements; they were not searched for.

**With no density asked.** The handover alone is then not enough. It also leaves unchanged all the weight at the
horizon, half of it at each of 1/√3 and −1/√3, and laws with no weight at any one place whose bits are fair and lean on
each other. The change of names with its sign, s ↦ −1/s, is what is missing: a law that it and the handover both leave
unchanged is the Cauchy. It takes each ratio to one on the other side of home, and the handover lays the two on one
place, h(−1/s) = h(s). So which side is kept is fair, whatever comes after it, and the handover carries that to every
bit: the bits are fair and independent, which is the Cauchy. Exact on cases (`runs/cauchy-note/check.py`), with the
proof in `papers/cauchy-note.pdf` for the handover's other form, s ↦ 2s/(1 − s²), which is h followed by that change.
Ten web searches did not find it stated, and it may well be known.

**The Cauchy as a number system.** On ratios the cycle is arithmetic (R1649). With a ratio written w = (1 + is)/(1 −
is), eight cycles, eight read–write pairs, keep a byte, w ↦ ±w²⁵⁶; tangent addition adds positions mod 1 with carries; w
↦ ±wᵏ multiplies by k; radices mix. The arithmetic is exact under every law, and the Cauchy is the one law it leaves
unchanged (Haar measure through the Cayley map), which also makes the bits fair and independent. So the premise moves,
to the law that adding and doubling leave unchanged; it is not removed. Checked (CBU run 5): the arithmetic exact in
fractions under every law; the half-Cauchy unchanged by adding a ratio, to 5·10⁻³⁸ in 50 digits; rival laws moved by
0.13 to 0.46 and their bytes leaning, 7.50 to 7.97 bits; every LIGO and KiDS byte exact. On the pair's ring (CBU run 6),
where w and −w are one place, home is zero, the exchange negation, the nexus of order 2 and the K slots Z/K, and the
only rational edges are home and the nexus; halving and division by k need a root of degree k and a k-way choice, a
write; a product of two numbers is no continuous map; floating-point chains lose half a bit per doubling. On a plane two
ratios as two bytes lean, by 0.0817 bits, and a word of a face, a ring and a bearing (§10, "The sky word, read by the
closure") is equal-area with no root (CBU run 7).

**The cycle as a system.** (CNS runs 1 and 2.) The kept bit undoes the handover in fractions: with y the handover of a
fraction, on either half 1 + y² is a rational square, and 4,000 ratios were handed over and written back exactly.
Composed one after another, n ratios drawn from one law tend to the Cauchy as the largest |c_k|ⁿ, c_k the mean of w²ᵏ
over that law (Lévy; Kawada–Itô); a writer's sum, of a law with a mean and a spread, tends to the Gaussian as 1/√n. On
the lengths of gamma-ray bursts, the one record tried, the largest was the first, and the thumb set the pace: four terms
with it at the record's median, twenty-four with it 18.7 times off. *Push after push* shows it on a round table
(`push-by-push.html`, `runs/push-by-push/push.py`), pushed again and again by one crooked kind of push, none told by the
ones before; its mark's place, as a ratio, is the tangent of half the turn, and with the side of home counted c_k is the
mean of wᵏ. Pushes one way, never over three eighths of a round, leave the marks 0.65 off even after one, 0.21 after
eight and 0.0001 after 64, off even being the share that would have to move for 24 slots to hold alike, falling by |c₁|
= 0.871 a push. A table that stops only at four catches has |c₄| = 1 and stays 0.83 off: every |c_k| has to be under 1.
A straight track has no even to go to: the pushes only add, the spread grows as √n and the shape goes to a bell. The
round is the play's, and where marks land is paint.

**The join.** K places are a ring when a step on from the last is the first. That one step is all that closes it, the
same whether the ring has two places or the p + 1 of a prime (§15b), and it is there before anything is in the places
and before number. A finite capacity with no last place must close: step from any place to its next and go on, and with
finitely many places, each with a next, the steps come back to a place already had; where no two places share a next,
they come back to the one begun from. So the places so gone through are a ring, and all K are one ring where every one
of them is reached from home, as on a read they are (the first page). The line's continuum has no last place and no
next, and what joins it is its one far place, the same to either side. Finite, here, takes no number: a collection is
finite when it cannot be matched one to one with a part of itself (Dedekind 1888). Both halves are in hand: the capacity
is finite (R1702), and the horizon is a place and no edge, relating two ratios always giving a ratio (R1630). So the
join is the stage's, all of it, and no paint enters it (R1704). Number comes after, and takes a mark: the counting
numbers begin at a first that nothing leads to (Peano 1889), and a ring has a first once it is cut at a marked place,
its home, but it has a last as well ("What a row takes", below).

**Ring and circle.** A ring is closed from inside, where home and the horizon meet, with no total. A circle is closed
from outside, by a total, π or N, and is the dual vantage's (R1711). Closed where home and the horizon meet, all b next
to all a with no place between, by composition alone (R1938, R1946), the relation space is the read's ring. Carried on
past all b instead, the turn makes the circle, by way of a = −b, outside the relation space, and four steps of the nexus
come home, in whole numbers. The exchange leaves two places unmoved on either, as a reflection of any ring does (R1735):
the nexus and the join on the ring, the nexus and a = −b on the circle. (A turn is named by its part of the relation's
whole round, which is four quarter turns: the horizon is the quarter turn and the nexus the eighth, on the ring as on
the circle.) The ring is the circle folded by the quarter turn: the circle's two apexes fall together into the one
nexus, and its two ends into the one join. Under the stage's even weight the two unmoved places are alike. On the ring
the eighth turn s ↦ (s + 1)/(1 − s), which is half way round it, carries each to the other, commutes with the exchange
and keeps the K equal-weight edges for even K; so the nexus is told from the join only by the orientation the ring was
closed from, home all a (R1703, R1744). (On the chord they are not alike, which is the chord's and not the stage's: "The
ends and infinity", above.) The relation space is never put on a circle (R1731).

**The join is the horizon and home at once** (R1736). On the ring all a and all b are one place, so K slots have K
edges, not K + 1; "home" and "the horizon" name the join's two sides, the first slot's and the last's, as the
orientation names them. Whether the horizon is reached is the chart's: in slopes it is s = ∞, approached and never a
slope; in pairs it is (0, b), and K equal steps of the turn land on it exactly, the denominator 1 − st becoming zero
and nothing more. On the circle past all b comes the next quarter turn, a = −b in it; on the ring past the horizon is
home, and the relation space meets itself.

**A paint on the stage.** A paint laid on the stage finds no ends to have, since the horizon is one far place, the same
to either side, before any paint is on it. A paint laid in order, however long, has its first and last items in the two
slots adjoining the horizon once it runs past the last edge, and an endless paint has both there, with no count of what
lies between. From inside, then, a paint's end is one more pair of neighbours, and a ring of N items seen K at a time
shows what an endless row repeating every N shows. N is had from inside in one way only, by marking an item and counting
until it comes round again, which takes a record: the size of the paint is never read, it is counted, and what is
counted is crossings of the join and what is left over (R1607). The games page's toolbar ring is the example, K the
buttons shown (R1574); `two-toolbars.html` sets one beside a bar over a relation space, which never asks N (§4, "Two
distortions"). `endless.html` shows an endless paint, a drawing given no length: at every K its two far sides lie in the
two places beside the join, and need not match there, since what is joined is the places (R1704).

**What crosses the join.** The join is where going round is registered. A step across it ends one time round the
read's ring, which is a quarter turn. The whole numbers that count times round are the ring's own, and anything
wrapped K at a time is n = qK + r, q the crossings and r what is left over, for a row the place among K. The paint
decides only where a thing lies, and so whether its next step crosses. The bit a cycle keeps at K = 2 is whether its
handover crossed the join, since the handover of a ratio passes the horizon exactly when the ratio is past the nexus,
and a slot among K is the number of crossings in K steps (K = 2 to 16, exact in whole numbers;
`plans/stage-at-a-prime.md` §8), what is left over being the ratio handed on. So what is left over is the ratio, which
is read, the crossings are what writes count, and N is the two together, had by neither alone (R1675, R1607). The
relation's sign, (a, b) against (−a, −b), is two crossings, so it too is the record's and never a read's (§6a, R1798).

**No join is put in** (R1938). The join was two conjectures: that it connects reads and writes, and that it connects the
discrete and the continuous (R1704, R1714). Neither is kept, for there is nothing for a join to do. "The join" names
where home and the horizon meet (R1736), and they meet by composition alone. The read whose home is the horizon is s ↦
−1/s: its horizon is home, the places laid on it are home's K along, and K more come home (`plans/horizon-home.md`,
exact at K = 2 to 64). So K places hold the whole with nothing added. Pieces with ends on the line leave some of the
weight unheld however far out the ends go (R1630; classically the line with one point added is covered by finitely many
pieces, and the open line by none with ends). The last place laid on the read is no piece with an end: it is home's own
other side, as seen from the horizon, and nothing more is needed for the discrete to meet the continuous, which they do
at the read–write pair, and never exactly (R1972, R1974). How the whole is shared among the places is the map's (R1700,
R1702). What the first conjecture rested on stays, said of kept places. The bit, the slot and a count are crossings of
where home and the horizon meet (§4), and a contact cannot happen without one (§14; R1748). A path bends under a pull by
crossings as small as you like (§13; R1749). The times round, which a ring cannot hold, are had as a record ("A second
ratio, to hold the crossing", "From the single vantage"); that only a record can is not shown (C5.8). A stone's size,
not counted, is a write with no crossing (R1746), and a crossing is no write until something in the world keeps it.

*The join is in relation space only* (R1946; Tom: "there is no join. in physical space, only in relational space.").
It names where home and the horizon meet, and those are places on a read. Nothing in physical space is joined there.
What physical space has is things, and which places were kept. A row laid out in it has two ends, and nothing holds
them together. A wheel goes round with no first or last place on it, and where its rounds are counted from is a mark
put there. So to say that a thing crosses the join is to say how two amounts of its stand to each other, a passing
from one side of the horizon to the other. In a contact closing turns to leaving, and that is the crossing; the two
balls meet no join. (The word has another use in §2, where a read *joins* two places. That is only that a read goes
through both.)

**A second ratio, to hold the crossing** (`plans/keeper.md`). The record of crossings has a plain form in ratios. What
one ratio drops by crossing its join, a second ratio, kept, can hold as a side of its nexus. The handover takes s and s
⊕ 1, one on each side of the nexus, to one place, and which side it was is dropped; let a second ratio t be halved to
the side s stood on. Then nothing is dropped from the two together, and the step undoes itself, the two exchanged
(69,458 pairs in fractions, none wrong): one act is a crossing on one ring and a place on another, times round, which
the first cannot hold, and a side. With K places the crossings in K steps on the one ring are the place among K on the
other; a keeper of K places, K a power of two, holds the last log₂ K bits, the next pushing the oldest out, and a row of
rings, each moved on when the one before crosses, is one bigger ring whose crossings none in the row holds, so there is
no last keeper. *The baker's fold* shows it with dough, raisins had back from where they lie along it and how high, and
lost once there are more folds than log₂ K (`bakers-fold.html`, `runs/bakers-fold/fold.py`); the dough is an aid, its
two ends lengths of one stuff.

This is a form for the record of crossings, and no proof that only a record can hold them. The second ratio, and its
keeping, are put in, by asking that nothing be dropped. In the world one act of this form is found, in a kick and in any
meeting that keeps the speed (§14), given the laws of motion, and a row of kicks does not repeat it on what it leaves,
as the cycle does. The step is the baker's map, and that its two numbers are the least that make the doubling lossless,
and the only such up to renaming, is classical (Rokhlin 1961, as Bruin and Kalle 2014 give it); the statement in the
join and the nexus was not found, on one search.

**What the rings write.** The sieve is the join at work on a row of places, and it asks nothing of what the places hold.
There are three acts and no other. A ring is begun at a place past the first that nothing is written on, with a place
for each place from the mark to there. It is rolled along the row, K places at a time, the row never held whole. And
each time it is at its join, that crossing is written on the place under it, with a pointer back along the row. The
record read back gives every place its factoring, in one way only, and the places past the first with nothing written
are the primes (3,000 places, 430 rings begun, 6,416 crossings written, the same under numerals, letters and no labels,
no exception; `plans/stage-at-a-prime.md` §8). So a number is what the rings write at a place, and a prime is a place no
ring wrote on, where a new ring begins (R1712). The number is the record read back and not itself a write; the writes
are the crossings recorded, where something in the world records them; the sieve itself is mathematics, and "write" here
is a picture (R1746). The wording is the series', and it is a wording, not a result. It is said of the sieve only: that
a write in general is a join's crossing recorded is not shown.

**The tie.** A tie is a place that lands exactly on a join. On the row a ring of k places is at its join exactly where k
divides. So divisibility is a tie, a place's arithmetic is its list of ties, and a prime is a place past the first that
no shorter ring of two places or more lands on (R1715; the same 430 of the 3,000). On the line the places that land are
the stage's own edges: the edges of K equal-weight slots are the places the K-fold step takes to the horizon or home (K
= 2 to 40), so a tie is a paint's place being one of those edges. An edge belongs to both slots it parts, so a place on
it has two records, and a rule, not the ring, says which is kept (R1646's tie: a value on an edge goes up). Counted lots
always land on rings of their own, pairing off ending on their common measure; lengths with no common measure never do;
and with a continuous paint a tie almost never happens. Halving a beam's length, as a balance that halves its step does
(§5a), and halving by the handover share one edge only, the nexus, which is why such a balance's tips and the cycle's
bits agree in the first bit and no further (`plans/stage-at-a-prime.md` §8). That a write is a landing is not shown
(R1706).

**What a row takes** (R1834). The whole numbers are said of a mark, of things the same or different, and of a row.
None of the three is one more thing put in.

*The mark is home.* Every read is taken from one, and any place can be home (R1824), which place being only a naming
(R1786). Counted by the turns, one mark is had with nothing named: the turn that moves nothing.

*Same or different is the write's* (R1955). Its K places are different places, K steps come to another and K more come
home, the same again. The arithmetic asks no more than whether a ring is at its join (R1705).

*Divisibility needs no row.* From one home, every place of a ring of k is a place of a ring of n exactly where k divides
n. So a prime is a ring of two places or more with no shorter ring inside it but home, and the common measure of two is
the largest ring inside both. The sieve above finds the same primes by rolling rings along a row; here they are laid on
each other. A sum and a product are had from K-folds (§6a). One ring has only the rings inside it, and so only the
primes that divide its count. A ring of every count comes with the Cauchy, whose turns are every part of the round.

*A row is a step taken again and again that never comes back.* It has a first that nothing in the row leads to, and
always a next. The relation space has steps that never come back: any fraction but the three, 0, 1 and −1, that
relating brings home, the horizon being the fourth such place (R1785; classical, Niven 1956). Take 1/2: begun at home,
its places are home, 1/2, 4/3, 11/2, and on, and never home again. Not every ratio is one: √3 is home again after
three. That leaves *again*. No single statement about all ratios, made by adding, multiplying and which is
more, picks out an endless row (classical: Tarski 1951). Of the fractions alone one does (J. Robinson 1949), but a
relation space has no gap. One way to have a row is to speak of every collection of places at once: it is then the
smallest that has home in it and the next of each of its own (Dedekind 1888).

*The four things use* again *already* (the first page). A finite number K, not named, can be said as a step whose
repeats come home; that a relation space has no gap, said in full, is said of every collection of its places; and the
next read says it of acts. So the whole numbers ask for nothing the four do not use. But they do not follow from the
four as the density does, being already in the saying of them.

*A record can be a row in the world, as far as places are kept.* Its acts have a next (R1831). Which of the K was kept
last is not enough to keep: there are only K, so one comes up again within K + 1 acts. What all the kept places leave
together is enough. Of a thing that holds still it is smaller at every act, by the handover a Kth as wide and by the
move with K held half as wide after the first, so it is never the same twice. Going back it widens by 2 or more each
time and nothing is wider than the whole, so such a record has a first act; of a stream that moves, a first can only be
named. *How many cuts?* (`how-many-cuts.html`) shows this with a strip of paper. That *only* a record can hold the times
round is not shown (C5.8).

Checked exactly (`runs/row-and-mark/check.py`): rings inside rings in pairs, with no angle and no root, 2,304 pairs to
48 places; 1/2 for 2,000 steps; √3 home at three; records by the move with K held and by the handover, 400 things each.
It is argued in `plans/row-and-mark.md`. A second Claude read that, and another this passage and the first page, and
their corrections are in. Every piece is classical; the use, which of the first page's things supplies what the
arithmetic needs, was looked for in one web search and not found (R1806).

**What is classical in the ring.** Every piece of it: the pigeonhole argument and Dedekind's finite; division with
remainder; the winding number (Poincaré 1895); the doubling map and its digits; the line closed by one point and the
line laid round the circle; Eratosthenes' sieve, Euler's, found again by Gries and Misra 1978, and Pritchard's wheel,
1979 to 1987; Euclid's common measure (*Elements* X.2); and Niven's theorem for the tangent (Lehmer 1933, Niven 1956).

**Three members close about one.** With three members the closing is not a ring (R1737). The octant a, b, c ≥ 0, total
π/2, is laid once over the sphere by exactly three groups of eight of the cube's turns, each built on the quarter turns
about one member. Every turn keeps its axis (Euler), so no closure of a sphere by turns leaves every place moved, as the
ring's does. Closed about c, the quarter turn joins all a to all b and the a–c edge to the b–c edge, which is the pair's
ring made as for two, and a half turn folds the a–b edge at the pair's nexus. Three places stay unmoved: all c by four
turns, the pair's join and the pair's nexus by two each. The eighth turn about c, s ⊕ 1 on the pair, swaps the pair's
join and nexus and keeps the closure, so the stage tells all c from them and not the two apart, as for two members. The
triple nexus a = b = c is an ordinary place on the closed stage. Closing so keeps the quarter turns about c and loses
the steps about a and b, so it closes what a read of one pair presents. The relation space of three keeps all the steps
and is four such octants, not one (§2, "Which side each stands on"; R1827).

**The axis** is the member outside the read's pair (R1738). Closed about c, the stage is the a–b ring at every share of
c, shrinking to a point at all c and folded by the pair's exchange at c = 0. The share of c is the one thing every turn
keeps, and it stays open: by turns exactly one pair closes, and the third is a share across. Every turn that runs the
pair the other way round turns the axis over, so the axis carries which way the pair's ring runs. The pair's ratio is
the Cauchy in its slope at every height; the axis's is even in its component (Archimedes), its K equal-weight edges
j/K. What is faced is the pair's home, inside the read, and the axis is outside it; so the axis is not depth, a name a
writer gives to whichever member it means.

**The pair** is a home and what lies across it (R1739), and the stage prefers neither. Written as home, across and axis,
three members give six reads; one renaming carries any to any other, and the weight is the same under every renaming.
The orientation gives the home, as the direction faced (R1744). With two members only one is left to lie across, and the
pair is settled. With three, what lies across is a place in the relation space of the other two: the horizon of a is
every way b and c stand to each other, and a read runs from home toward any place in it with the same Cauchy, b and c
its two ends. A turn that only carries the three members into one another changes which is home and never which way
round they run; a quarter roll about home puts the third member across. What sets the place across is in neither the
relation space nor the record (§10; R1783), and which way round the read runs is carried and never made (below).

**The orientation is carried, never made** (R1770, R1897). A read's orientation says two things. One is the direction
faced, which place is home, and a write moves that. The other is which way round the ring runs from there, through the
nexus to the horizon. That is one bit, and nothing in a cycle gives it or changes it: only a mirror turns it round. That
bit is what *orientation* means in this passage and the two after it. On the ring home and the horizon are the join's
two sides (R1736), so where the ring is joined, to say which side is home is to say which way round. Relating by t has
determinant 1 + t², above 0, and keeps which way three places run; the exchange, taken as a move of the places, has −1
and is a mirror, and no chain of compositions reaches it. The handover keeps the bit on either half, s ↦ 2s/(1 − s²) and
s ↦ ½(s − 1/s). Which half is kept is the paint's, and the write moves where home stands (by the handover, at K = 2, the
old nexus becomes home when the diffuse half is kept), but never which way the ring runs. With three members, the turns
that keep the octant keep which way round a, b and c run, and the mirrors turn it round (R1738, R1739). So that bit is
carried from read to read. That an asymmetry in an effect is found in its causes is classical (Curie 1894), and relation
space, the composition and the cycle are each the same in a mirror, so none of them can make one.

One vantage alone cannot tell its read's orientation. Read with home all b, the same paint falls in slot K − 1 − j where
it fell in j, and a paint mirrored and read the other way round leaves the very same record. The records of two reads of
one paint, if it is not the same in a mirror, tell whether their orientations are the same or opposite, and not which:
it is told only against another, as a strength (R1709) and a ratio (R1758) are, and it is what R1759 has to match
between two pairs of members. At the prime 2 it has nothing to hold, since there −1 = 1 and the exchange is a turn
(§15b; R1782). Checked in fractions, the mirrored record in floats (`plans/orientation.md`,
`runs/orientation/check.py`); the pieces are classical, and the reading was not searched for.

**Where it was given** (R1771). By itself, nowhere. Since nothing kept, and no record, can tell it, a read's orientation
by itself is no fact, and it was never given, as the thumb's length never was (§2). What is fixed is how orientations
stand to each other, same or opposite, and that is given in two places. *A pair's, by the members outside it*: the sense
the pair is carried to, times the sense of the members outside it, is the whole's handedness under any turn or mirror
(all 48 ways for three members, 384 for four, 3,840 for five); with three, the axis carries which way the pair runs
(R1738). This moves the question outward and does not end it: at every level the orientation is relative to what lies
outside. *Two reads', by something of the world they have in common*: the records of two reads of one paint tell same or
opposite exactly, if the paint is not the same in a mirror, and two of paints with nothing in common cannot, nor is
there a fact of it, as two finished systems with nothing tying them are still two amounts (§1). Leibniz held that a
world with east and west exchanged would be no different (Leibniz and Clarke 1717), Kant argued the other way from a
left hand and a right (1768), and the series takes Leibniz's side, as it does for size. The identity for a pair is
classical; checked exactly over the signed permutations (`plans/orientation.md`, `runs/orientation/given.py`); the
reading was not searched for.

**What the world gives two reads** (R1773). A paint that is not the same in a mirror. Paints known only to follow one
law tell it after enough draws, and the law need not be known. A law the same as its mirror, s as likely as 1/s, tells
nothing however long the record: the stage's own weight is one (§2), and so is any paint balanced about the nexus, as a
beam is at rest (§5a). A law that is not tells at a pace set by D, the divergence of its slot weights from their
reverse: about 1.9μ² near the nexus for a lognormal paint of spread 1 with its median at e^μ, so a paint leaning a
little tells slowly. Two records of n draws each, taken as same when the other's counts lie nearer their own than
reversed, are wrong half the time at the nexus for every n, and elsewhere nearly by n·D alone, about a fifth of the time
at n·D = 4.8 with nearer told by each two counts' squared difference over their sum and one time in a thousand from
about 50. So what tells how two reads face is how the paint leans, and that is the world's, the play's, and never the
stage's. Hypothesis testing's rate is classical (Chernoff 1952). Checked with K = 8, by simulation; the figures for
other spreads and comparers are in `plans/orientation.md` (`runs/orientation/shared.py`,
`runs/section-5-cold/fourth.py`); the reading was not searched for. `which-way-round.html` shows this passage and the
two before it by a sign on a glass door, read from either face.

**With three members the cycle is still a pair's.** A ratio composes with a ratio; a direction of three members does not
compose with a direction. What composes there is a turn, a quadruple (a; v), its law the pair's with one term more, w ⊕
w′ = (w + w′ + w × w′)/(1 − w·w′) (Rodrigues 1840). The turns about one direction are a relation space of their own,
home to a far end, composing as pairs, in which two land together and no third, so the bit is a bit in every one. The
weight is not kept: under the turns' own weight a turn's ratio t has weight t²/(1 + t²)², and its two that land together
carry weights as t² to 1, which added give exactly 1/(1 + t²). So one handover takes the three-member weight to the
pair's density, its which telling 2 − 1/ln 2 = 0.55730 bits, and every later one is a whole bit on an unchanged stage.
On directions, with a home named, the even weight closes on the pair's by a factor of 4 a pass.

So three members are held as a direction and a relation space about it; that relation space carries the cycle, and the
direction is not had by a handover (§1, "More than two"; R1564). For directions of n members the two that land together
carry weights as t^(n − 2) to 1, so of two, three and four members two alone have both a composition and a handover that
leaves the stage as it was. The edges of three equal slots, a square root for a pair (§6a), are whole numbers about (1,
1, 1), whose norm is 3. Checked in whole numbers and by quadrature, the figures in `plans/pair-three-parties.md`; each
piece is classical (Rains 2003), the reading the series'; the 0.55730 bits were searched for and not found stated.

What the primes ask of three members and more is in §15b ("With three members and more"): the renaming of the members as
a turn, where composition stops, and how a prime splits (R1791 to R1794, R1797). The sign of a relation, which no read
sees, is in §6a (R1798).

**What the vantage has.** One hemisphere faced has a home and a horizon, the direction faced and the one across it. (In
space a whole ring of directions lies across, and home with each is a read of its own, of which this is said; §10,
R1772.) They are anchored, neither had without the other, and different (R1689), and with no size there is nothing of
them but how they stand, from all a to all b: a relation space, the one identified, a and b. (No size is said of the
vantage; that there is none is not put in on the first page, and comes of no member being preferred.) So the single
vantage, forced, has a relation space, and is not one (R1642), and with no size the exchange leaves the nexus unmoved
(§2). Geometry held whole, with sizes, the circle and π, takes one thing more, the declaration B = A (§6): the thumb
once more, carried from read to read, its 1 declared a length (R1631, R1766).

**From the single vantage.** The rest can be set in one chain, each step marked for what it stands on.
- **The premise.** A single vantage holds one hemisphere, no size, and a finite capacity, K places, which are a write's
  (R1703, R1702, R1965).
- **The ring** (shown). A finite capacity with no last place, no two of its places sharing a next, must close: the steps
  from any place come back to it, and where every place is reached from home the K are one ring, closing where home and
  the horizon meet ("The join"; R1938). Classically a cyclic order on a finite set is a permutation with a single cycle.
  The ring has no N in it.
- **The wrapping** (shown). Anything longer laid on the ring wraps, n = qK + r, and the ring holds the place r and
  cannot hold the times round, q. Classically this is the ring unrolled along a line, its universal cover, the whole
  numbers given to unroll with. That q, if it is had at all, is had as a record is not shown (C5.8).
- **The arithmetic** (shown, in whole numbers). A ring rolled along a row lands where it divides, which gives
  divisibility, the primes, the common measure and a number's digits.
- **The map.** K equal shares need a map: the Cauchy comes with its steps, and a write's ring of K places is laid on it,
  neither made by the other, the Cauchy standing with no K laid on it (R1965; §3, "The Cauchy is the read's mechanism,
  said as a weight"; R1878). A picture of it: the ring closes through the horizon, so neither end is kept fixed, and of
  the ways a and b recombine linearly only the turn does that and is densest at its centre, neither name being preferred
  (adding fixes one end, scaling two, and moving a share from one bucket to the other fixes neither but has no peak;
  §3). With a third possible the turn comes out with the K places laid on every read, at any one K; a pair with no third
  has it at every K, or by the cycle repeating with the handover (§2; R1686, R1702, R1830, R1850).

The chain puts in what the vantage does not give: that a third is possible, and that the K places laid on every read are
alike, one move taking each to its next, K steps ending at what lies across and K more coming home, the steps taking
what lies across along with the reads (§2; R1719, R1819, R1830, R1850). From these come that neither a nor b is
preferred, which puts the thumb at 1 (§2; R1761, R1763), and that a and b recombine linearly (R1686, R1741, R1742). The
relation space is not put in a second time: the first page has it as a, b and every way they stand, and the vantage has
it (R1719). The arithmetic of whole numbers uses nothing more, *again* being already in the saying of these (R1716,
R1834). The order is the reverse of the classical one, the ring first, from the capacity, and the whole numbers after:
the order of the argument, not of how one part is made by another (R1702, R1878).

Every piece is classical. The ring and the Cauchy derived together, from a vantage and the two things put in with it,
were searched for and not found, on a thin search (some thirty web searches, two papers read, no book). The nearest are
the Cauchy as a Brownian particle's first exit from the half-plane, its parameter the point it began at (McCullagh
1996), beside the Farey tessellation's continued fractions in the same plane (Series 1985); the circle's loops as the
whole numbers (Poincaré 1895); and the carry, the classical name for the crossing written (Isaksen 2002). Each of these
takes the circle, or the plane it lies in, as given; the chain builds the ring up from the capacity. Where classical
does build a circle, it builds it from the whole numbers already had (as the Z-torsors, Bezem, Buchholtz, Grayson and
Shulman 2021; as the completion of the finite rings at a prime, Prüfer's group); it was not found building it before
them (R1717). It is new as an assembly and a derivation, on a thin search, and not as a number, nor as an account of
what the continuous or the discrete is (R1698, R1806, R1973).

**The cycle closed, with no ledger.** Run on a page (`browse-cycle.html`), the cycle needs nothing beside the read and
the write:
- the K slots are laid once, from K, on both sides of home, as in "The same on both sides of home";
- the paint lands in them;
- the balances tip, and that is the write;
- the kept slot's middle becomes the next pivot, and the page lays the next thumb as long as that step, so the old pivot
  stands on the next read's nexus;
- the write is written into the stream, taking the paint over a quarter of the next read about its pivot: its slopes
  from −(√2 − 1) to √2 − 1, the K = 8 face's two slots by home, a root and no angle.

The next read is of a stream that carries the write. Nothing reads a record of writes, because there is none apart from
the stream: the world's state is, provisionally, its writes (§4, "The record"; R1607, R1713). Writing the write into the
stream is the page's rule, a play's: the read and its map say nothing of the paint, which in another play need not
change at all (R1699). The rule is the classical one of inhibition of return (Posner and Cohen 1984; in scans of
saliency, Itti, Koch and Niebur 1998), read as the cycle; a further search was not made. What follows, the share a write
takes and where the cycle goes, is the play's tuning on that rule, and its runs are in §15 ("The browse, run on a
page").

In all of those runs the cycle's own claims stood: the whole stream held in K slots each act, at a cost fixed from K,
and one slot kept and carried into the next read, by both routes alike. Where the cycle goes, and whether it covers a
record, is its play, not the read's. The cycle is not a search, and it is not offered as one.

**One cycle, not a world of cycles.** This is one read–write cycle, stated operationally. Whether the world is made of
such cycles is a separate hypothesis (R1745): nothing the paper claims of relation space, the read, the stage or the
cycle rests on it. §15 states it, with what was measured. Time, where it enters, is counted in cycles, between acts,
where the writes are (R1620), and nothing sets the acts an even time apart, so the cycle has no tick (§4; R1877). The
world of cycles is a reading, and no run is planned on it (R1698).

## 5a. A mechanism

A read presents the whole (§3), and where its thumb goes is not the read's to say (R1701). This section gives one thing
that says it: a mechanism that drives the thumb to the nexus. It comes to the mechanism by way of a balance beam, says
how a plate does for three members what a plank does for two, says what it does not set and what it is for, and says
what was found of it. Neither the read nor the cycle rests on it.

**The nexus is a balance** (R1753). Set two streams of unknown size against each other, on a beam with its support in
the middle. They are level only where a = b, and which way they tip says which is the greater. Neither size is known or
needed: make both ten times as large and nothing changes. So the nexus is found with no amount, no total and no density.
The beam is also a third thing that ties the two (§1, "Natural or made"): with the support moved until the beam is
level, its place divides the beam's fixed length between them, and that length is what makes a + b = 1. What compares
them must act on both alike, as gravity does on weight; two streams of different kinds need something else that acts on
both. The lever's law is classical, and the reading is the series' (`tipping.html`).

**Where relation space and the world meet** (R1765). Relation space makes no choices, so it can meet the world only at a
place that both can find without being told (Tom: "that's why the Nexus is so remarkable, it's the hook into physical
space"). The nexus is that place. Relation space singles it out: exchange a and b and it stays where it is, with no
size, unit or direction. And a balance finds it, by which way the two tip, with no size known. What it finds is where
the two are equal, and the one edge of the simplest read is half way from home; for a pair these are one place (§2, "Two
facts at one place"). Any other place takes more than that: to say that a is three of b takes something to count in, and
to say that they are level takes nothing. The exchange leaves the join unmoved as well (§5), but there one of the two is
empty and there is nothing to set against the other; so of the two places the nexus is the one a balance can settle on.

It carries a ratio and never a length: where the support stands when the two are level is how a stands to b, shown as a
place along the beam, and a size takes something carried from place to place (§9). Something has to act on both alike,
which relation space cannot supply; that is the world's half of the meeting, and why there is a pull is not said (§13).
K is a setting from physical space as well (§4), and the two do different work: the nexus is where the two sides meet,
and K is how finely. The lever's law and the exchange are classical, and the reading is the series'.

**The balance beam.** A beam is a picture of how a thumb can be driven (R1654, R1655). Its reading, (A − B)/(A + B), is
a − b on the chord, level at the nexus. Its tilt is the sign of that and no more, the bit a write at K = 2 keeps. The
support is moved toward level by that bit, as a bismar's is, the balance whose support slides, and no quotient is
formed. Its one choice is the step rule, to halve the step, to keep it or to gear it (§15, "The beam, measured"). What
tips it need not be gravity: the tilt is the sign of a − b for any two members. *The Balance*
(`papers/archive/the-balance.md`), an earlier paper on it, is retired, and its numbers are to be run again before one is
cited.

**A plank on a log.** The step rule need not be chosen (Tom: "without knowing anything about the size of a and b, we
know their combined Nexus with the help of gravity. with that we drive the thumb"; R1755). Lay a thin plank across a
round log and let a and b pull on its ends. It touches the log in one place, and the thumb, laid from a's end, ends
there. The heavier side goes down, the plank rolls, and the place it touches at moves toward the heavier side until the
two turn it equally. Rolling without slipping, it rests at the share b/(a + b) from a's end, exactly and stably, so long
as the tilt it needs there is under a right angle. It always is where half the plank is no longer than 1.57 times the
log's radius; a longer one can slide off (`runs/section-1-5a-cold/check.py`). Both loads k times as large make the same
motion (in symbols, `runs/read-alone/plank.py`; `plank.html` shows it). So the read forces a thumb, and something
outside it, here gravity, drives the thumb's end to the nexus, by which way the two tip and without either size.

With the support in the middle, level means that a = b. With the support free, it moves to where the two balance about
it. That place is their share, and counted in the thumb that ends there the two are equal, which is the nexus. The read
is counted in the thumb (R1757, below): beside the plank the page draws its ring of K, which stands still, the thumb
half way round at every moment, and marks on the plank where the slots' edges fall, which go with the thumb. The plank
needs friction to come to rest, it lags behind streams that change, and a plank with a weight of its own rests nearer
the middle. It is one thing in the world that drives a thumb so, and not a showing that every thumb is driven. The
rocking plank is classical, the reading the series'.

**A plate for three.** What the plank does for two members, a plate does for three. Put a, b and c as weights at the
corners of a light three-cornered plate and hold it up at one point. It tips no way at one point only, and where that
point is on the plate is how the three stand, their shares, with no size known. All equal, it is the plate's middle
(classical: Möbius 1827). The plate is the triangle a + b + c = 1 (§1), as the plank is the chord. Laid on a ball, and
not held at a point, it rests with that place on the ball and no other, and stably, as the plank does on its log, if it
does not slip and the tilt it needs is under a right angle. So a balance tells three at once, where a read presents one
relation, and three are read pair by pair (§2, "The nexus with three"). What it gives is two ratios and no size, and
something must act on all three alike. That the plate has no weight of its own is put in, as for the plank: with one it
rests nearer its middle, less so the larger the three are, so their size comes in. Exact (`runs/nexus-facts/check.py`);
`plate.html` shows it. The reading is the series', and was not searched for.

**One mechanism.** The whole assembly is one mechanism (Tom: "this assembly seems like a mechanism, just plug in a and
b"; R1756). Plug in any two continuous things that something acts on alike, tied so that a + b = 1, and all goes as on
the plank, on one condition: that the push of each goes as its amount, and once as its arm, as there, or once against
its room, as in the tube below, and that a divider that is off is brought back. Then only a and b change, and the
mechanism does not. Two whose pushes fall as the square of the distance, as light spreads, come level somewhere else,
for eight parts to two at 0.667 of the way and not at 0.8 (`runs/section-1-5a-cold/check.py`). What acts on both can
change as well. Seal a gas on each side of a wall that slides in a tube, both at one temperature. The harder push moves
the wall until the two pushes are equal, and the wall then cuts the tube as a is to b, exactly and stably, with no
gravity in it (the ideal gas law; `runs/read-alone/tube.py`). That is the bar cut by a divider that the demos draw, as a
thing, its divider moved by a and b themselves. The plank and the wall rest opposite ways round, the plank touching
toward the heavier side and the wall standing away from the greater amount, so home must be matched in going from one to
the other. `plank.html` has both drivers and matches it: changing the one for the other when all is at rest leaves the
share and the read as they were.

The plank and the tube both make the relation space (R1752), so what they give is how a and b compare there, and it says
nothing of whether they were related before.

**None of them sets the next read** (R1886). The beam, the plank and the wall are ways to drive the thumb. Where they
come level is where the thumb ends, and home stays where it was. So none of them sets the next read. That is the
write's: home goes to the middle of the place that was kept, which is put in (§5; R1847, R1882). They are two different
changes of a read. A thumb driven to m takes every ratio s to s/m and leaves home alone; a step of home takes home to
another place; and the two, done in the other order, do not come to the same (`runs/section-1-5a-cold/check.py`).

**The thumb is the unit.** The thumb is the read's unit, and not its centre (R1757). What drives it says how a stands to
b, one number, and leaves the two ends alone, all a and all b; and a linear recombination that keeps both ends is a
change of unit and nothing else. So the thumb's value is the one thing amounts can move, and it is physical space's
(R1970); with none laid on, it stays at 1 (§2; R1761). Half of the read lies on each side of where the thumb ends, at
every share: from home to there, and from there to all b. Stood on that place as a centre, the read would have 2
atan(b/a)/π of its weight on a's side, 0.156 at eight parts to two, and a half only at a = b; and it would have to be
told that one of a counts as one of b before anything was level. The read's centre is home, which the orientation gives
(R1744), not a and b. So what drives the thumb sets how far, and the orientation from where: the pivot and the picked
point of R1633, the thumb the gap between them. Any place can still be home (§3); two streams do not say which
(`plans/centre-or-unit.md`, `runs/read-alone/centre-unit.py`).

**What it is for.** The level sets the unit, and by itself the mechanism tells nothing more (R1758). Its own ring says
nothing of a and b, the thumb being half way round it whatever they are; what they did is in where the thumb went, a
place along the beam and not one of K. The ring is for reading other things against them. A ratio, like a strength, is
told in slots only against another. Where the thumb went is still worth having: with both amounts set on one beam, the
place it rests at gives B*/A, and where a's size is known it gives b's. So the mechanism is one of the bridges of §6 and
§9 (R1768).

Take two more streams, c and d, and give them a mechanism of their own, with a thumb of its own. That thumb rests where
c and d are level, and its place falls in one of the K slots of the first thumb's ring: the slot of d/c counted in b/a,
which is (d/c)/(b/a). Now any of the four, changed by itself, moves it. So c and d can go to another slot when b
changes, though neither of them has changed. Either pair made ten times as large, with the other left alone, leaves it
where it was, so the two pairs need no size and no unit in common. Nor need the same thing act on both pairs: gravity
can drive the one thumb and two gases the other. Only the ratio is carried across (R1759). What must be matched is which
of each pair is home, since c and d named the other way round put c/d in place of d/c, and that is another place, often
another slot. The slot says how the two ratios stand to each other, and that is all there is to tell.

One stream more, and not two, is told against b alone. Set c against a, with a on both planks, and its slot is that of
(c/a)/(b/a) = c/b: a moves both thumbs and, once they are at rest, drops out. It is the third pair's ratio, got from
the other two (§1; R1721). `plank.html` shows two pairs, each on a plank or in a tube.

**It calibrates itself.** Pass in streams of unknown size and one thing alone need be set by hand, said below (Tom:
"just pass in streams of unknown sizes and it calibrates itself."). Three tools do it, each with one job, and only the
second is relation space's, in what its read presents; its slots are the write's. Something outside drives the thumb to
where a and b are level. Another pair's ratio is read in that thumb, and a write lays K slots on it. And K is found by
reading the same ratio again: where the second reading falls in the slot that was kept, the slot holds and K goes up by
one, and where it does not, it misses and K goes down by one. That is one of the paint's ways to a K (§4; R1874). It is
not the first page's, since home stays where it is throughout. The quantization loss comes with K. On synthetic streams
with sizes over 24 powers of ten, each stream jittering by a share j of itself, K comes to rest at about 1.08/j for a
ratio near the nexus, wherever it starts, and follows when the jitter changes. Sizes drop out exactly. The jitter's law
moves K by less than a tenth over the three laws tried, and the thumb's own jitter not at all where both readings share
it.

*What is left to choose.* How a hold is weighed against a miss, and relation space cannot say. The stage is continuous
and the K slots are discrete, two different things, and relation space makes no test of one against the other (Tom:
"geometry can't do any tests or logic itself."). How much a write of K slots misses is fixed by K; whether that is too
much is nothing relation space can tell (§4; R1810). A hold or a miss is a test, so it is physical space's to make, and
in the run the script makes it in physical space's place. Counted the same, no number is put in, and K rests where half
the kept slots miss. A miss counted nine times a hold takes K down to a fifth. The thumb's 1 is no support for counting
them the same: that is relation space's, which prefers neither a nor b (§2), and this is not. So the mechanism closes
only with physical space in it. K is then found and not made best: a finer one would keep up to 0.22 bits more. And the
tools must be kept apart. Let K also set the size of the thumb's steps, and in half the sets K ran far past where it
should rest, since a thumb still far from level puts everything in an end slot, where every kept slot holds. All of it
follows from the premises, on streams made for it, and is no evidence about the world. The rule for K is classical, a
staircase (Dixon and Mood 1948; Levitt 1971); the closed assembly was not searched (`runs/scm/scm.py`, eight predictions
written first, all held; `plans/scm-plan.md`).

**What was found of it.** The parts are old, and a thin search (twenty web searches, few of the papers opened;
`plans/mechanism-literature.md`) found no one who had put them together so. Balances that give a proportion with
neither weight known are an old trade (Ward 1988 names several). The nearest thing found is an electrical one, the
tracking resolver converter: two signals go in, a loop is driven by which way they are out until nothing is left over,
only their ratio counts, and the answer is one of K equal steps of a turn.

It is the same balance. Each holds a pair (p, q) and is moved by the sign of b p − a q, the converter on the arc and the
plank on the chord, and they are level at the same ratio. They part in what the ratio is for. The converter asks which
slot of a ring already there the ratio falls in, and so must be told the unit beforehand; its ring is the whole turn,
closed from outside, the slots a write lays on a read one quarter of it. The driven thumb makes the ratio the unit, and
need not be told. A change of unit carries the one to the other, and the converter's answer is where one driven thumb
falls on another's ring (`plans/resolver-and-thumb.md`, `runs/read-alone/resolver.py`, in fractions).

## 6. The two vantages

The section says what each vantage gives a and b and what it declares; what the nexus is to each, and how each meets the
paint; how a ring is known to close, by the dual vantage and by a record, and what the places' widths add up to round
it; what each then has, K or N; what B = A costs, and what the dual vantage declares and what it only names; where each
is the route to take; whose the median is, and whose the mean; and that the two need not agree. It ends with two
readings from the pages.

**Sizes or none.** The two vantages differ on one question: does the relation get sizes? (R1674, R1681)

- The **single vantage** (SHV) gives a and b no size. It reads how they stand, the ratio s = b/a or the chord's a = 1/(1
  + s), and its write lays K slots on it, half the weight each side of the nexus whatever N. It declares nothing beside
  what the first page puts in (R1885). What stands for where a thing is, is the middle of the place that was kept, and
  that is put in with the write. The nexus does not stand for the thing: it is the stage's median, and that is a result
  (§2). That a point is selected at all is forced and not declared (§3; R1743).
- The **dual vantage** (DHV) gives a and b sizes, A and B. That they are equal is not its to declare: with neither
  preferred, one of a already counts as one of b (§2; R1761). It declares one thing more, that the 1 is a length,
  written B = A (R1766, R1885). That buys a closed figure, the sphere held whole, with a total 2A, scale, positions, a
  mean, the circle and π. It assumes what there is fits, so every length is off by B*/A, the ratio of b's true size to
  the declared one, an area by its square and a volume by its cube, until a bridge supplies it (R1613).

How a and b stand never asks a size, so B = A enters only where the relation is turned into amounts. The line falls at
the change of case. The single vantage reads relation space: a and b, unit relations, ratios with no size, and no A or
B, with the π-free part of geometry (a pivot and a picked point, slopes, the chord, tangent addition; R1600). The dual
vantage completes it into geometry held whole: A and B, the total sizes of the two in physical space (R1962), the 1
between them made a length, with the circle, angles, a total and π (R1633, R1694). Neither is the thing it holds
(R1642). Neither vantage is clean. The single rests on what is put in, for the read and for the write, and the dual on
B = A besides. Two wholes declare no size: a completed shape held whole, both sizes and N known (R1578), and one
counted round, find by find, by a record ("One look, and once round" below; R1607).

**The nexus, to each vantage** (R1894). The relation space is uniform: no place in it is preferred, and any place can be
home, a write's K places alike from it (§2; R1824; R1955). Uniform is said of that, and not of how its weight lies along
the chord or a line (§1, "Laid straight").

- The **single vantage** gives it a preferred place, and the first one is home, the way it faces. What lies across comes
  with home, and so does the nexus, half way between them. With home elsewhere the nexus is elsewhere: home at a slope
  of ⅓ has its nexus at (⅓ + 1)/(1 − ⅓) = 2. So every place is the nexus of some home, and no place is the nexus by
  itself. It is special to the single vantage, which gives home and the nexus with it (R1894). The Cauchy is the same
  even weight laid along a line from one home, crowded near home and thin far out, so the unevenness is the vantage's
  and not the relation space's.
- To the **dual vantage** the nexus is nothing special. It holds the whole and faces no one way, and the whole turned
  about its centre is as it was ("Declared and named", below). So it has no home, and nothing to be half way from. Two
  axes can be drawn on it and the line half way between them marked, but those are names, and the axes could have been
  drawn any other way round.

Something besides a vantage can mark a nexus: the stuff, where it sets a apart from b itself. On a page any direction
can be called flat. In a swing height is height and rate is rate (§1, "A slope and a swing, side by side"), and a beam
has its two weights. There a = b is a fact of theirs, to either vantage, and the beam settles at it with no choice made
(§5a; R1765). So the nexus is special where something has set a apart from b. A vantage does it by facing, and some
things do it by what they are. The dual vantage by itself does not. (A reading, not searched; that a turn leaves a
circle as it was is classical.)

**A way to meet the paint, built in.** The single vantage has one, the nexus. That something in the world stands at a
place on the read is put in (the first page). Where on the read to tell it from is not. A vantage that faces has a home,
and with home it has a nexus. At K = 2 the nexus is the edge between the write's two places, so a thing is on home's
side of it or on the far side, and which of the two is what is kept, one bit. No size and no unit has entered, and
nothing is given but the facing and the count. At every even K the nexus is an edge so. At an odd K it lies inside a
place, and other edges tell. The nexus gives the meeting, and K how finely (§5a, "Where relation space and the world
meet"; R1765).

The dual vantage has none built in. Draw two axes on it, and a thing is on one side or the other of the line half way
between them, with no size asked there either. But the axes are names, put on it. What it brings to the paint of its own
is the length it declares, for amounts, and that can be wrong until a bridge puts it right ("B = A and B*", below;
R1613, R1766). So the one vantage meets the paint by a middle it has, and the other by a length it declares.

The nexus is where the paint is told, and not where the paint is. A thing can stand at any place, the paint's own median
need not lie at the nexus (R1718), and the nexus does not stand for the thing (R1885). Nor does what is told there say
anything of the stage (R1705). A balance is the same meeting out in the world: two weights tip to one side or the other,
and level is the nexus. It takes something that acts on both alike, which is the world's half (§5a). (A reading, not
searched.)

**By its curve, or by its coming home.** In the dual vantage the curve has a size, one over the radius, which no count
makes smaller, and the circle closes because its bends add up to a whole turn. In the single vantage the curve has no
size, and a read shows none of it: it presents the density, and a write's K places are given on it at once, alike from
the vantage, their ring closing where home and the horizon meet (R1955, R1938) (§3; R1704, R1830). The curve is shown
only by places kept, a record of writes. Laid one at a time, four kept edges show less of it the larger K is, yet the
last place still lands on the first. The dual vantage knows the circle by its curve, declared. A record knows the ring
by its coming home, and that shows plainly at any K. Four edges held exactly tell a record the ring and its K too (§3,
"The stretch tells K"), but they have to be held the more finely the larger K is. One write lays the ring whole, its
places at once, and the place it keeps tells neither.

Three marks on the circle, with their lengths, give the dual vantage its one over the radius at any count, and as right
as the length it declared. The single vantage has no lengths, so a record of its places takes four edges, and what they
show is how far the one number that four edges have, their cross-ratio (§3, "The stretch tells K"), stands over 4/3, the
number of even steps. That is t²/(3 − t²), t the slope of one step: 1.34% at K = 8 and 0.08% at K = 32. For a fine read
it is π²/(12K²), as the quantization loss is, though the two are different things and part where K is small (0.5 against
0.189 at K = 2). It is never nothing. Steps that show nothing are even ones, however the line is tilted, and even steps
never come home (§3), so the little that is left is what brings the last place to the first. Nor is the whole line any
straighter for a larger K: a place half way round to the horizon is still about twice as wide as the one straight ahead,
each taken about its middle (2.41 times at K = 2, 2.02 at K = 8). The curve can go out of sight and the ring still
close, because what four edges show goes as the square of the step. All the places' showing, added together, falls away
as K grows, while K of the steps themselves always reach what lies across. How little is too little to matter is
physical space's to say (R1810), and with that said K is told, by the swelling next to home (§3, "K is when the fisheye
stops mattering"; R1870). A read is one act and steps nothing (R1643); going round and keeping what is found is a record
("One look, and once round" below; R1814), and what is left of the curve is told only against a finer read (R1804). The
pieces are classical (Menger's curvature; the Schwarzian, Ovsienko and Tabachnikov 1995); the contrast was not found in
two searches. **Checked** (`runs/read-alone/closes.py`; `two-vantages.html` shows it).

**The swelling added round.** On the line each place is 1 + s s′ times as wide as the place next to home, s and s′ its
two edges (exact). That is its swelling, and the places' widths added up from home to what lies across have no total,
the last being endless. Taken out place by place, the swelling leaves every place as wide as the one next to home, t,
the slope of one step, so the K places from home to what lies across add to K t. As K grows, K t falls to π/2, the
relation space's total from home to the horizon (R1603), always from above: by 27% at K = 2, 1.3% at K = 8 and 0.08% at
K = 32, and for a fine read by π²/(12K²), the same as the quantization loss (§3) and as what four edges show (above).
The three are different things and part where K is small. K t is a quarter of the way round a polygon of 2K sides drawn
outside the circle (§15b, "Archimedes' polygons are the calibration"). A quarter of the way round the one of 2K sides
drawn inside is K sin(π/2K), less than π/2, and that over π/2, squared, is what a write of K keeps, one less the
quantization loss, at every K. So the swelling taken out counts more than the circle and the polygon inside less, one
from each side. Adding round is a record's, as coming home is, and π/2 is reached only as a total, at no K (R1607,
R1814). The polygons are Archimedes', the inside one Viète's (R1853). The inside one's ratio, squared, is what is kept
of a phase told in even places, known in antenna arrays (R1851), though no source found draws the polygon; the outside
one tied to the loss, and the two on either side of it, were not found on a thin search (`plans/swelling-search.md`).
**Checked** (`runs/read-alone/round.py`). `all-round.html` shows it with each place faced at its middle, and its sum at
K is then this one's at 2K: over by 5.5% at K = 2 where the text has 27%.

**K and N relation spaces.** The single vantage's side is the **K relation space**: everything from K alone, at a cost
that is the same whatever N (§3). It has the median, the nexus, ratios and the bit, and no total, mean, scale or
position. The dual vantage's side is the **N relation space**: the whole, declared (B = A, with π where N is endless),
at a cost paid once. It has the mean, scale, positions and mass. A record can have the whole too, counted and with no
size declared, at a cost that grows with N (R1658, R1814; "One look, and once round" below). How many facings there are
is the whole's (§2; R1764, R1769). So the read–write pair's is the K relation space, and the record's the N.

The two names are for what each vantage has. The relation space itself is one and the same under both. Its total, once
completed, is π/2, and an equal-weight slot has π/2K of it; no read has the total (§2; R1639, R1728). The contrast is
"fixed from K alone, no total" against "needs the whole", never small against large. The separation is new as an
assembly and a framing, on a thin search of its own (thirteen web searches, no paper opened; `plans/kn-search.md`). Its
pieces are found, and its nearest neighbours each have one side of it: Cayley–Klein's metric, added to a geometry with
none by declaring an absolute (Cayley 1859; Klein 1871), as the dual vantage declares B = A; Stevens's permitted
statistics, the median kept by every map that keeps order and the mean only by linear ones (Stevens 1946); and Barbour's
shape space, where arrangements that differ only in place, turn or size are one, so that only ratios are left (Barbour
2003; Barbour and Bertotti 1982 had taken out place and turn and not size). None was found holding one space two
complete ways, one from K alone and one from the whole. It gives no number (R1666, R1806).

**B = A and B*.** B = A is declared in every case where amounts are wanted; what is inferred is B*, b's true size. How
far the true sizes stand from the declared one, B*/A, is the amounts', the paint's, as amounts are what move a thumb
(§2; R1766). A wrong B* costs one factor in every length, the same everywhere, its square in an area and its cube in a
volume, and one bridge corrects it. Where B* is known only to lie between two bounds, the guess that can be least wrong
is their middle by ratio, 3 between 1 and 9 (R1613). The mechanism of §5a is one such bridge (R1768).

Drawing B at other than A costs the structure, where a step up and a step across are measured alike: no turn, no Cauchy
at the nexus (R1613, R215). Measured each by its own size they are B = A again, in other units (R1614). The B of B = A
is a drawing, never a measured size; B* is b's true size, never read (R1633).

**Declared and named** (R1786). No record tells seven numbers and a bit, the whole's place, its turn, its size and its
handedness (§11; R1784). The dual vantage declares one of them, the length. One sphere held whole is a centre and a
radius, and the turns about its centre and the mirror through it leave it as it was, so it has no turn and no bit to
declare. Its amounts, mean distances, areas, volumes, change with the length and with nothing else; only a sense,
which way round something runs, asks for the bit. The centre is a vantage already in the record. Where a turn or a bit
is wanted, that vantage's home, across, axis and orientation supply it. These are names, taken from inside, and a name
cannot be wrong.

A declared length can be wrong, because the world has lengths of its own to set against it. Three unequal bodies under a
pull and a push that has a length, balanced at rest, stay so; the same three made three times larger do not, and with
the law's length made larger too they balance again. So a length, like a strength (R1709), is told only against another.
Moved or turned, a scene runs on as before under any law that is the same everywhere and every way round, which physics
finds its laws to be. That leaves a place and a turn with nothing to be wrong against. The bit is another matter. A law
that is not the same in a mirror tells it (§5; R1773), so a bit that was declared could be wrong. None is declared,
since no amount asks for it. The pieces are classical (Galileo's square and cube; a frame chosen from inside the data);
the reading was not searched for. **Checked** (`runs/eight/check.py`; `plans/eight.md`).

**What the dual vantage reconciles, and what it costs.** It joins two opposites in one figure by B = A: things
(discrete, with sizes, held from both sides) and the relation (continuous, without size); it gives the relation a scale
and things a continuum (R1634). That is its contribution, and mass has its geometry there: faces summed until they
cancel, which one side cannot hold, given a centre, a size and a place (R1641). Its flaws are named plainly, each at its
measured size (R1625): it declares what it does not say (a size A as if measured); it needs what a read lacks (a total,
a transcendental in every coordinate but home's, a record carried); it merges what should be apart (a play's geometry
made the geometry, R1636).

**Where each is the route.** The single vantage is the preferred path, each at its measured size (R1627): computing
with directions (pairs, tangent addition); estimating from heavy-tailed or directional data (the median, the turn's
weight); deriving the even weight, with π only at a declared total; naming what is assumed. Elsewhere it ties, or
loses where the errors are honest and the sample clean (§16); and of the numbers both compute one favours the dual
vantage, paid in calls: spherical coordinates reach float64 on a smooth octant integral in fewer nodes, paying
transcendental calls at each (OCT).

*After a jump.* The thing read jumps, and the question is how soon home is back on it. That is the write's on either
route, as in the classical account (Robbins–Monro, Kesten). It hangs on what the write remembers, above all on whether
its step has a *gear*, growing while the kept side repeats and shrinking when it turns. It hangs on how many places the
write keeps among as well, and these are laid on what the read presents, against the map, whatever the paint (R1699,
R1700); that layout and its cost are fixed from K. The dual vantage's route was a filter that takes in the whole
distance at each read, as a float and its logarithm. With no gear on either side the filter beats every way that keeps
one of K places, K = 2 to 128 (BTL runs 1, 2 and 4), and it takes four to five times as long as a way that keeps one bit
and has a gear (run 3). Given the gear, the filter settles sooner and overshoots less (run 4). With the gear on both,
one of 128 places kept at each read, with no transcendental call, brings home back at the filter's pace. It settles
within 28% of the filter's time, and overshoots as far on the LIGO stream; on the KiDS one that was not settled (run 5,
killed there on its bands).

*On the sky.* On the sky's equal-area grid the routes part by input and shape (HPX runs 2 and 4): from a vector, the
root-free word needs no transcendental call to HEALPix's 2.34 and is 4 bits deeper at edges; from angles HEALPix needs
1.33 calls to the word's 4; the cells' shapes are level once each ring carries its own 4·2^m bearings, the farthest
reach of a cell then 1.022 times the root of its area, to HEALPix's 1.031 (`plans/hpx-plan.md`).

*The dual vantage's.* The dual vantage is the route used for a figure held whole (nonlinear gravity's whole-sphere
Green's function), a share of a declared whole, a carried average, and mass. Neither is called preferred in quantum
mechanics or gravity until measured there.

**The median is the read's, the mean the dual vantage's.** The median is present-tense, the read's; the mean is carried,
needs B and a total, and is the dual vantage's. Real time against history is that split, and it follows from B = A being
declared on one side and not on the other (R1605, R1885); it is not a primary axis of its own. Averaging the steps home
takes from read to read does not make them Gaussian.

**The two are different, and need not agree.** The single vantage and the dual vantage are fundamentally different:
the sphere held whole with angles and π built in, against ratios, one side at a time, rational weights and π at
declared totals. They share the physics and typically give identical results, but need not (R1710). Where they agree,
the agreement is found, case by case. It is the expected baseline, their premises being shared (R1615), and a
statement about the mathematics that carries the physics, not a second confirmation of it (R1652). Where they part,
each has asked its own question: a share fixed from K alone, or a count or total over the whole.

One case where they part is among the primes: the rings' share of places on no join equals a row's count over whole
turns of the rings and stands off it otherwise, by a ratio that tends to 2e^(−γ) = 1.1229 where every ring to the root
of the row is in play (classical; Mertens). A known number reached by the read's route (the single vantage's way of
working, in ratios with no total and no prior; a read itself computes nothing, R1970) still counts by that agreement,
never by the single vantage beating the dual (R1651).

**One look, and once round.** The page *K on a straight relation space* (`k-chord.html`) draws one look from the pivot,
which is the single vantage's and half of the whole (§3; R1813): K pointers, each pointing at whatever is there, nothing
kept from one look to the next. The page's K counts one look, so a write there lays 2K places, sixteen at K = 8. The
page can also turn the pivot once round, a slot at a time, and store what the centre found at each step: 2K finds,
evenly in weight (at K = 8, from 50 : 50 toward all a, through one join, and back from all b), the turn ending where it
began. The 2K finds are the relation space once, home to the horizon. They are not the 2K places right round of the
first page, which go on past the horizon and home again.

That is a record of the whole at the slots' resolution, counted find by find, with no π and nothing declared (R1607).
It is not the dual vantage, which holds the whole as the declared circle (R1814): every read joined into one sphere by
declaring that the 1 is a length (B = A, R1766), the whole at once, every point, and π at the total. On the page that
is the turn's dotted circle, closed behind where the turn crosses the join (R1711, R1731). The full turn and its record
are a separate way to the whole, the counted one (R1667). More slots make the record finer and never make it the
circle, since however many finds are kept, none declares a length. The two typically agree and need not (R1710).

**Swap what is pointed at.** On the same page the paint can be swapped: the colours, a continuum with no count; ten
fruit laid along the chord; or a million things numbered. The pointers, the slots, the turn, the join and the record do
not change, since they are laid from the map and K alone; only what shows up at each pointer does, and a record made
over one paint is unchanged in its places over another (checked on the page: the sixteen stored places identical before
and after each swap). Singling out one thing among N takes about log of N to the base K reads by the handover, which is
put in (§5, "What the next read is"): 2 for ten at K = 8, 7 for a million, 4 for a million at K = 64. By moves, which
leave one bit a read after the first, a million takes 18 at K = 8 and 15 at K = 64. Either count is the record's, never
the read's (R1730, R1831). What is swapped is the paint: the relation space is the same in each (R1728).

## 6a. Whole numbers in the same terms

What a whole number and a fraction are in the terms of §2, §3 and §5. A fraction here is a ratio b/a with a and b whole
numbers, and what a whole number is, is what the first passage is about. It stands last in Part I because it uses the
join, and a reader can pass over it to Part II. How a ring rolled along a row gives divisibility and the primes is §5's
("What the rings write", "The tie"); here the whole numbers are met in the composition of ratios. The section takes what
the composition allows of K, why there are four exact points, the sign no read sees, and what the primes changed. The
primes themselves, with the classical results said in these terms, the density where size is taken at a prime and what
changes with three members and more, are §15b's.

**What the composition allows of K** (R1879). That there is a count K is put in, and so is that what lies across is
one of the places (§2; R1830, R1841). Which K is laid is the paint's (§4; R1874), and the primes do not pick it (§4,
R1796). What the composition adds is that nothing between one whole K and the next will do. Up to a mirror, the only
maps of the relation space to itself that keep the composition and make no jump are a relation composed with itself K
times, the *K-fold*, with K whole (classical: the circle's endomorphisms; at K = 0 every place goes home). A factor
between two whole ones tears the ring at the join, and misses there by a part of a round (`runs/read-alone/whole.py`);
under adding and under scaling any factor will do, and no count is singled out. So a continuous composition singles
out separate maps, one for each whole number. Saying this uses the whole numbers already, so they do not come out of
it (§5, "What a row takes"; R1834), and the composition stands on what the density and the pair stand on (§2). The
K-fold composed with the L-fold is the (K + L)-fold, and one after the other is the KL-fold: the K-folds of a relation
space add and multiply as the whole numbers do (exact in pairs on 33,744 cases).

One place laid is the whole, and keeping it tells nothing; the least that keeps a bit is 2 places. The ratios that the
K-fold sends to the join, home or the horizon, are the edges of K slots, and laying them exactly costs Euler's φ(K), the
degree of the edges as algebraic numbers (Lehmer 1933; Niven 1956; found so for K = 2 to 13): 1 at K = 2, the one
capacity laid in fractions; 2 at K = 3, 4 and 6, one square root, √2 laying four slots and √3 six; and at K = 7, 9, 11
and 13 no power of 2, so no chain of square roots lays them (Gauss 1801; Wantzel 1837). The most slots for a cost of 1,
2, 4, 8, 16, 32 are 2, 6, 12, 30, 60, 120.

No whole K finishes a fraction: a fraction other than home and the nexus has an endless address at every K (Niven), and
the nexus has one at every odd K. So what a count names exactly and what a capacity lays exactly meet only at home, at
the horizon and, where K is even, at the nexus. The address of 1/2, taken to 100,000 digits, is not told from an even
paint: 49,957 ones, a longest run of 15, a lean below an even paint's own sampling bias at K = 2, 4, 16 and 256. Whether
it is even without end is a classical open question, the normality of an arctangent's digits.

Every fact here is classical; the reading, the whole numbers as K-folds and φ(K) as what a calibration costs, is the
series' and was not searched for (`plans/calibrated-capacity.md`).

**Why there are four exact points** (R1785). Because, beside home and the horizon, which are turns themselves, the nexus
is the one relation that is its own mirror up to a turn (R1892). An exact point is a ratio that relating by itself
brings home. Of every ratio b/a in lowest terms with a and |b| up to 60, the horizon included (4,408), related by itself
up to 60 times, four come home: home at once, the horizon after 2, the nexus either way round after 4. A ratio comes
home exactly when its norm a² + b² is 1 or 2. Every other ratio has a prime 4k + 1 in its norm, a relation whose mirror
is another relation and no turn of it (§15b, "A prime ratio is one relation"), so its powers never line up with its
mirror's: for 1/2, 2/3, 1/3, 3/4 and 5/12, none of the first 60 does. So the ratios that come home are made of the nexus
and turns alone, the eighth turns (§15b, R1778). The count is the thumb's. With a thumb of t, one of a counted as t of
b, the nexus is at s = t and relating is (s + u)/(1 − su/t²) (§15b, "Fractions factor one way under relating"): at t² =
2 only home and the horizon come home; at t² = 3 six do, ±1 and ±3 with them, the ratio 3 a sixth turn of a relation
after 3 steps. The thumb is 1 (§2, "Its thumb is 1"), and with it the count is four; which thumbs give any others is
§15b's (R1787). Classical: the only rational tangents of rational parts of a turn are 0 and ±1 (Niven 1956), here by
Gaussian factoring (`runs/prime-share/exact-points.py`).

*Wedges round a post* shows it (`wedges-round.html`, `runs/wedges-round/wedges.py`). Cut a wedge on squared paper, its
corner a whole number of squares along and a whole number up, and lay copies of it side by side round a post. Laying one
more is relating by the same ratio once more, and the post's round is two of the ring's. Of the 359 wedges to 24 squares
either way one closes, 1 along and 1 up, eight to a round. The nearest of the others comes within 2 parts in 100,000 of
a round and is not there. With the squares √3 as tall as wide two close, six and twelve to a round; √2 as tall, none;
twice as tall, one, 2 along and 1 up.

**The sign no read sees** (R1798). It is the record's. On the line a kept place is a place on the ring, and the ring is
the circle folded by the quarter turn (§5, R1735), so a relation shares its place with itself turned by any whole number
of quarter turns: (a, b) and (−a, −b), two quarter turns apart, are one place. No kept place tells them apart, nor does
relating, nor a record of places: over 368 relations the place and the slot of every K to 16 are the same, the place of
a product is the same whichever sign each part has, and eight relatings with each step's sign at random read the same
places. The crossings of the join tell it (§5, "What crosses the join"), if the steps all go one way round and each
turns less than a quarter, or if they go either way and each turns less than an eighth and is taken the near way. Then
the relation is its place turned on by the crossings, and it is the negative exactly when they come to 2 or 3 past a
multiple of 4 (2,000 records of steps one way, none wrong; 4,000 of each kind again, none wrong); (3, 4) related with
itself four times is (−527, −336), after two crossings. Steps that go either way and turn up to a quarter lose the
count: (1, 3), (2, 1), (1, 3), (2, 1) and (1, 3), (1, −2), (1, 3), (1, −2) leave the same four places and end at (−48,
−14) and (48, 14) (`runs/section-6-cold/check.py`). So does one step of a quarter turn or more, (1, 1) and its quarter
turn leaving one place. At three members the directions' turn is the same for a relation and its negative (2,400
relations), so no place kept of the directions tells them apart: a half turn about a member twice, or the renaming of
the members three times (§15b, R1791), brings the directions home and the relation turned round, and twice as many bring
it back. A record of the directions tells it, if each step turns them less than a half turn and is taken the near way:
the sign read back from the directions alone, with no root, is the relation's in 1,000 records; with half turns allowed,
(0; 1, 0, 0) twice and (0; 1, 0, 0) then (0; −1, 0, 0) turn the directions alike and end at −1 and +1. The stage never
has the sign, since (a, b) and (−a, −b) are one place on it. A part of a place that is negative, as one can be with
three members, says a side of home, and is another sign (§2; R1820, R1827). So the sign is kept where the whole turns
are, in the record of how a relation got where it is (R1704), and never in where it is. Classical: the turns of three as
quadruples cover the directions' turns twice (the half angle, Rodrigues 1840; the quadruples, Hamilton 1843, who does
not yet turn a direction with one), and a path of small steps lifts one way; the reading is the series'
(`runs/unseen-sign/check.py`).

**What the primes changed** (R1800). No premise. Tested against the primes over R1775 to R1799, no premise was added,
withdrawn or moved. What changed is what the premises were seen to hold: three members have the nexus as a turn, the
renaming at norm 1 (§15b, R1791, R1794); the slot is told with no angle at every K, not only at 2ⁿ (§15b, R1795; §4,
R1796); and the sign is the record's (above, R1798). Five limits are recorded and kept, none closed: 3 on the line
(§15b, R1789), the half points at eight (§15b, R1793), which K it is (§4, R1796), kept places telling a three-member
turn apart (§15b, R1797), and the laws that do not commute (§15b, R1799). The stage and the handover were left as they
were, and so were the linear rule, the thumb at 1 and the pair, which were premises then and are results now (the first
page; R1819, R1830). Where the premises reach the primes they agree with the classical results, and that agreement is
about the mathematics, not the world (R1652). The primes are counted, not made (R1790), so they give the series no
origin of its own and no new number (R1698). Every check of the arc, twenty, reproduces
(`runs/prime-guidepost/reproduce.sh`; the map, `plans/prime-guidepost.md`).

---

# Part II. Geometry, a and b completed

Part I wrote relation space in a and b, with no point, plane or length. Geometry is a and b as directions from a point,
completed, and the case the series grew from: two points and the directions between them. The letters do not change
(R1724): a and b are the unit relations of a direction, each from 0 to 1 (R204), and where a writer gives them lengths
these are A and B. The read, the slots, the nexus and the cycle of Part I are met again in their canonical form. The
nexus drawn is the **corner**, a = b, and Parts II and III keep that word (R1722). What geometry brings that relation
space did not have (points, the plane, the circle, angles and π) is named as it comes in; it is a completion, not a
second relation space (R1682, R1694).

## 7. Two points

The section goes from a pivot and a picked point to the density they carry, then to how directions compose; what the
dual vantage's drawing adds; the Cauchy family and its routes; the charts, rates and totals; and what read geometry
and write geometry each hold.

**Take any point; from it pick another.** That is geometry's way in (R1156, R1157), and it describes the outcome, never
an act: nothing picks, a thing faces and the single vantage forces the selected point (§3; R1631, R1701, R1703). The
point taken is the **pivot**. Alone it has every direction from it, all alike: no density, no corner, no near or far, no
length (R1286). The direction faced breaks that sameness and gives home (below; R1744). The picked point is the nexus,
where the thumb laid from home ends (§3). The density map is centred at home, the direction faced, and not on the picked
point (R1889). What is had is never one point in a relation space. It is the whole **relation space**, with its density
map on it (R1590, R1881).

**The thumb.** The gap from the pivot to the point picked is the **thumb**, the one length given (R1154). As a ratio it
is 1 already, one of a counting as one of b (§2; R1761); what is given here is a length. It is the read's unit (§5a;
R1757), and neither measured nor chosen: the single vantage forces that a point is selected (R1701, R1703), and whatever
is selected is one thumb off. As a length the thumb is named A, a writer's name (R1633); what the read presents has a
pivot and a picked point, nothing more, and no A or B. The thumb is a reference, not a write: one read's thumb scales
with the world. A link carried between pivots, whose size scaling moves, is a write (R1639; §9). Through Part II a pivot
moved is called a write, and by §4's wording it is one only where something in the world keeps it (R1746); what does the
keeping is provisional (R1713).

**The orientation gives home.** From the pivot alone every direction is alike, so which direction is all a takes one
thing more: the direction faced, the **orientation** (R1624, R1744). Home is the direction faced and the horizon the one
square across it. The orientation is not a facing. A facing is a member, a or b, as kept reads count it (R1733, R1817),
and it measures a quarter turn when it stands alone; the orientation says which of them is home. In the plane that
settles the pair, since only one line lies square to home. In space it does not, since a whole ring of directions does,
and home with each of them is a read (§10; R1772). What gives the orientation itself is §5's question (R1770, R1771).

**a and b as directions.** The thumb is drawn as the hypotenuse, not as a leg, the same length in every direction
(R1170). The legs are its shares, with the premise that they have one extent (R1159), which is the one for one of a and
b made a length, B = A (§6; R1766): in the plane a² + b² = 1, in space a² + b² + c² = 1. These are the **arc's** shares,
the dual vantage's drawing of a direction. The read's own frame is the **chord**, a + b = 1, a = 1/(1 + s), with no root
and no B (R1617, R1618; §1, §2). Either way the reading is a ratio of legs, the **slope** s = b/a, 0 at home and without
end toward the horizon; in space a second slope s₂ = c/a. The arc's legs in the slope, a = 1/√(1 + s²), b = s/√(1 + s²),
carry a square root, the dual vantage's, which no reading uses (§11). Scaling every length moves no reading (GEN, G1 and
G13).

**One derivation.** Laying the thumb along a leg would make every reading a leg, but a leg's length changes with
direction and the turn does not keep it; so the hypotenuse is the one consistent choice, and the leg's fractions
survive as the readings. Dividing x² + y² + z² = r² by x² gives 1 + s² + s₂² = (r/x)², done to the readings, never to
the thumb. "Radius" is the dual vantage's word for the hypotenuse (R1110).

**The turn, and the premise it carries.** For the read the relation space is the density map, given at every reading at
once (R1540, R1541, R1546); the **turn** is how the dual vantage draws it. The turn keeps the hypotenuse, so a² + b² = 1
in every direction. That is not free: a drawing that is one linear motion repeated, continuous, and returns after a
whole turn keeps exactly one inner product, up to its size, and in it the legs are square (*Observation from Somewhere*,
here OFS, Proposition 3(g); R263, R547). So the premise is a rigid motion that returns. It is §2's premise drawn, with
both of its free numbers set. There, with no length kept, a and b recombine linearly, which leaves the thumb and α free
(R1887), and a round drawing whose legs are square has the thumb at 1 and α at 0. The linear rule comes out in turn of
two conditions (R1741, R1742). The rigid motion is the first of those, that any place can be home and any across, which
the K places laid on every read give (R1830), said of directions, and drawing it as one length turned declares that the
1 is a length, B = A (R1766). The premise is moved here as it is there, and not removed.

Other measures taken as the length kept (the sum, a + b = 1, the thumb's end on a straight edge; the largest component,
on a square) give other densities; only the round one gives the Cauchy (§2's four fills, FRM). Every rational direction
with rational shares comes from one half-slope t: a = (1 − t²)/(1 + t²), b = 2t/(1 + t²) (G3).

**The weight per unit of slope.** Each step ds carries weight ds/(1 + s²) = a²·ds (G5), the Cauchy's shape before any
constant. It is the cost of laying the readings on a line (R1163, R1170): lay each s as a place on a line square to a
one thumb out, the lighthouse's shore, and a step ds along the line turns the thumb by a²·ds, one a for the slant and
one for the line's being 1/a thumbs out. No angle, no arctangent, no change of variable. On a screen of n readings there
is one slant and n factors of distance, so the measure per unit of screen is a^(n+1) = (1 + |r|²)^(−(n+1)/2): 1/(1 + s²)
in the plane, (1 + s² + s₂²)^(−3/2) in space (GEN run 3). The lighthouse, the flat screen's cos³ and the Jacobian of
central projection are classical; that they are one cost is the paper's reading.

**The exchange, the corner, the horizon.** Laid on the other leg's line the slope is 1/s, the exchange, and the density
is the same read either way, so as much lies below s = 1 as above: the **corner** halves the weight with no total (G6).
The density thins to nothing while the slope runs on: the **horizon**, s = ∞ in the slope chart, a = 0 on the chord, an
end. Weighted by the density, s·ds/(1 + s²) never closes: a median and no mean (G7). On one side of home, where a
write's K places are laid, the quartiles are √2 − 1 and √2 + 1, one square root (§6a); with the corner they are the
edges of four slots.

**The total and the one constant.** On the chord the total is a proper integral, ∫₀¹ da/(a² + b²), both ends reached;
its value, 1.5707963…, is a completion, named π/2 in the angle's chart (R1633, R1639; §2). Dividing by it is the only
place a constant enters: the law (1/Ω)·1/(1 + s²) totals 1. Ω is the relation space's total and 1/Ω the law's height at
home (R1591); that the two multiply to 1 is arithmetic, that they sit at the two ends is the paper's reading, and
nothing performs the product (R1389, R1592). No rational step of the turn but ±1 ever lands on the horizon, and each of
those does in two; of all rational half-slopes only 0 and ±1 come back home (G8).

**Turns compose.** s ⊕ t = (s + t)/(1 − st), exactly in fractions, and the composed shares again square to 1. The
density is the one weight composition leaves alone (G4, G5). The landing map w(s) = (1 + is)/(1 − is) sends home to +1,
the corner to i, the horizon toward −1, and a pointing and its exchange multiply to w(s)·w(1/s) = −1 for every s (G12):
the read's form of Euler's identity, whose one member pairing home with the horizon, e^(iπ) = −1, is the dual
vantage's.

**Two rotations** (R1595). The dual vantage rotates by θ ↦ θ + δ, which needs B = A. The single vantage rotates by
tangent addition, s ↦ s ⊕ t, which leaves the density map in place: the standpoint m + iγ = i goes to (i + t)/(1 − it) =
i exactly, for every t (R243's undetectable turn). A turn moves the paint, not the stage. An off-home density map is
carried as a point (McCullagh 1992): at t = 1, centre 1 width 1 goes to centre −1 width 2. A shift s ↦ s + c keeps the
width and moves the centre: on a line one thumb off, that is the pivot moved, parallax, a write (§9). Both keep a Cauchy
a Cauchy, and they agree only near home for a small turn. **Checked** exactly, and in two million draws: a turn of 0.7
left the centred map, both sides of home counted, at median 0.0001, width 0.999; t = 1 took 1 + i to median −0.9992,
width 2.0001.

**Trigonometry is the dual vantage's** (R1577, R1579). The dual vantage's circle is x = A cos θ, y = B sin θ, round
only when B = A; cos and sin exist only because it declares a length to turn, B = A. Divided by x², the circle's
equation is 1 + s² = (r/x)², and turned over, 1/(1 + s²) = (x/r)² = a², the read's density. So the circle and the
Cauchy are one equation in two denominators:

| | the dual vantage's circle | the read's Cauchy |
|---|---|---|
| point or reading | (A cos θ, B sin θ), amounts | s = b/a, a ratio |
| equation | (x/A)² + (y/B)² = 1 | 1 + s² = (r/x)² |
| law | none needed | (1/Ω)/(1 + s²) = (1/Ω)·a² |
| states | area πAB, circumference, points | on one side of home, median 1, quartiles √2 ∓ 1; horizon, no mean |
| if B ≠ A | an ellipse | a Cauchy of scale B/A |
| world scaled, unit fixed | everything moves | nothing moves |

In a unit, 9 + 16 = 25; in shares of r, 0.36 + 0.64 = 1, closing because both shares are read against one denominator.
(3, 4), (21, 28) and (0.03, 0.04) give the same shares and slope. The slope needs only the two lengths; the shares need
r, a square root. An ellipse at c ≠ 1 made constant in x² + y²/c² is B = A in other units, never a second geometry
(R1614).

**The Cauchy family, by what is held.** Location m, scale γ, three forms:

| form | what is held | scale | location | kind |
|---|---|---|---|---|
| one length turned | the thumb | 1 | 0 (home) | read |
| two axes drawn | A and B | B/A | 0 | extent |
| a line in the world | the line's place | d | m | amounts |

The scale is 1 for the first because neither a nor b is preferred (§2; R1761); a B other than A enters only as a scale,
which is the amounts', the paint's. The lighthouse d away from a shore lands at x = m + d·s, and both sides of the lamp
counted its quartiles are m ± d, where the slope is ±1, the lamp's corners. The ratio of two zero-mean normals gives the
same three (equal spreads; spreads σ₁, σ₂, scale σ₁/σ₂; correlated by ρ, location ρσ₁/σ₂ and scale (σ₁/σ₂)√(1 − ρ²));
with nonzero means it is no Cauchy. m + iγ is the standpoint's place relative to the line. A change of standpoint
carries a Cauchy into a Cauchy (closure under the real Möbius maps); an edge, a square, or an amount of another law
added on breaks it. So the Cauchy here is the law of the even turn, not of what is measured. The sorting is a
**reading**.

**The routes to a Cauchy.** Every Cauchy is the Poisson kernel of the upper half-plane seen from z = m + iγ, the
harmonic measure of a line from a point off it. Routes: an even turn on the line (the lighthouse, the ratio of a
rotation-invariant pair, a circle seen from a point of it); a random walk leaving the half-plane from z (Kakutani 1944);
a pole, p(x) = (γ/π)·|1/(x − z)|², with Fourier pair e^(imt − γ|t|); a sum of Cauchys, the points adding; a real Möbius
map. In every dimension the even turn and the walk agree on a flat boundary and part on a curved one. A Möbius map keeps
the law only on a line (§10). One sample never tells routes apart. The turn does not own the Cauchy; it is the read's
route. "Find the turn" becomes "find the z". **Checked** (CRT).

Between standpoints the Fisher metric of C(m, γ) is (dm² + dγ²)/(2γ²), half the half-plane's own metric, Poincaré's.
With ρ the half-plane's distance between two standpoints, the divergence of their Cauchys is 2·ln cosh(ρ/2) (Chyzak and
Nielsen). For two heights over one foot, in ratio r, ρ is |ln r|. **Checked** (FRG).

**What the density is counted per.** Per direction there is none. Per slope, 1/(1 + s²); per unit of a flat screen, (1
+ r²)^(−3/2) over 2π: the 2D Cauchy, 0.35 of its peak at r = 1, ⅛ at √3, none at the horizon; half-peak at r =
√(2^(2/3) − 1) ≈ 0.77, with a fifth of the directions inside; the share within r, 1 − 1/√(1 + r²), half within √3. A
camera's vignetting is that density times one more (1 + r²)^(−1/2) for the aperture's slant: 0.35 against the
photograph's 0.25 at one thumb.

The density is the half-plane's Poisson kernel, and stepping back composes kernels as e^(−d|k|): Laplace's equation,
steady, not the heat equation, the Gaussian e^(−tk²). The density is a weight over readings, never diffusion in time.
Density maps have no boundary, so they add without reconciling: readings added give one Cauchy (standpoints adding, z₁ +
z₂); maps overlaid are two peaks where their centres lie more than 2/√3 ≈ 1.155 widths apart, and one peak where they
lie nearer (two alike). Averaging n readings gives the same Cauchy, no narrower; the median gains.

**Gradients** (R1597). What a read presents has rates exactly: density 1/(1 + s²), gradient −2s/(1 + s²)², had over the
whole map at once. A potential is a total from the far end of distance, fixed up to a constant, which no finite span
reaches; physics measures gradients and carries potentials as bookkeeping. A gradient belongs to a chart: per slope it
is zero at home and steepest at s = 1/√3, −9/(8√3) ≈ −0.6495; per ln s, density ½ sech(ln s), it is zero at the corner.
The stage's gradient is the same for every read; the paint's tells reads apart. Following a gradient moves the pivot, a
write: finding by gradient is read, step, read.

**Calculus.** The pivot carries the rate, 1/(1 + s²), a fraction at every fractional s with no limit taken: the
derivative, needing no Ω. The relation space carries the total: the integral, a completion. The turn between them is
the fundamental theorem (R1113). The identities invert numbers and the theorem inverts operations: Ω × 1/Ω = 1 is not
it; its 1 is the thumb's (R1593).

**The plane.** ln(z/A) = ln(d/A) + iθ: direction up, distance across (Euler's plane). Up is the read, the direction [a :
b]; the dual vantage draws θ, read geometry holds s and composes by ⊕. Gaps across are extents, ln(d₁/d₂). The across
axis's zero tied to an outside unit, ln(A/metre), is the one number scaling moves: an amount, had once a unit is carried
in, and the carrying in is the write, not the number (R1421). Each axis has a zero, home and the thumb, and they are not
alike: up closes, home to horizon (wrapping only when turns are joined); across is open both ways, with no total and no
mark but the thumb, so no read gives the overall size until a unit is carried in.

The two corners are the plane's mirrors: s = 1 fixed by s ↦ 1/s, d = A by d ↦ A²/d; a turn carries the paint past the
first, and a change of thumb past the second. On the dual vantage's plane every straight line is one curve moved, and a
logarithmic spiral is a straight line. The thumb's lay of distance is itself a turn: the share of 1/(1 + x²) below x =
d/A is ½ + gd(ln(d/A))/π, gd the Gudermannian, Mercator's function; on the stereographic sphere scaled so one thumb
lands on the equator, Euler's plane is its Mercator chart, d ↦ A²/d reflection in the equator, and a thumb k times
larger is the boost of rapidity ln k applied to distance (§8). Jaynes's dθ·dκ/κ, his κ a scale, is the plane's area.
**Checked** to thirty digits (`euler.html`).

**π with direction, e with distance.** The two ignorances of what a read presents (Jaynes 1968) are turns and
rescalings, each with an exponential map. Turns close, so they have a period (2π oriented, π for a line's direction);
rescalings never close, so they have only a base. π is a period forced; e is a base chosen (counting in thumbs serves as
well). Both are the dual vantage's; what a read presents has the closing and the openness and states neither. They meet
at e^(iπ) = −1, where (a + ib)² sends the horizon, which a read presents as the finite pair [0 : 1]. π is transcendental
(Lindemann 1882). The assignment is a **reading**.

**Read geometry and write geometry.** Read geometry has no length: directions, shares, corner, horizon, Cauchy, order.
Its neighbours: projective geometry seen from a standpoint (Klein 1872; von Staudt 1847 from incidence and order),
with no measure; Cayley–Klein (Cayley 1859; Klein 1871), whose absolute a² + κb² = 0 gives the measure ds/(1 + κs²)
and the composition (s + t)/(1 − κst) for κ = 1, 0, −1 (PYK, §11) but not the corner, which needs home and the horizon
named; oriented projective geometry (Stolfi 1991), which keeps front and back. None holds one hemisphere from one
place with the Cauchy as its stage.

Write geometry is a thing's own, shape with size, moved by scaling: the apple's roundness, a black hole's spacetime with
its horizon at 2GM/c² (R1636). Physical space's amounts enter with the write: a unit's bearer is a write carried in. The
two are orthogonal; physical space assigns amounts and moves no read.

A measured number can carry three things, the standpoint's geometry, the thing's and what the thing sends. On M87\*
(EHO, Event Horizon Telescope data) the standpoint's part came off exactly and was negligible (the ring moved at most
0.05 μas of its 42), while the thing's and what it sends stayed tangled in the fits (the diameter fitted on four days of
one week lay a quarter apart once the emission was given more room), to be parted by the photon subrings the present
array does not resolve. "Negligible is not absent." **Reading**, the numbers **checked**.

## 8. Near and far, and the paint

Two things are kept apart here: the split of distance at one thumb, which the thumb lays on the directions, and the
paint, which is whatever arrives.

**Near and far.** In Part I the near field and the far field are the two sides of the nexus in a ratio, b below a and b
above it (§2). Here two lengths are told against each other, the thumb's, A, and a thing's distance, d. They are no pair
of a relation space, since the thumb is as long whatever the distance, as a thing's own size is (§1, "Not relation
spaces"). Written x = d/A, in place of s, they are equal one thumb off. The split is at one thumb on every direction. In
the near field a thing reads as d/A, in proportion; in the far field as A/d, in ratios: one in two, one in four, one in
eight (R1116, R1117). The density in distance, (1/π)·sech(ln(d/A)), splits half and half at the thumb: sech is 0.8 at
two thumbs, 0.47 at four, 0.25 at eight, and the share beyond is 0.295, 0.156, 0.079. Joined to the near field at one
thumb, the far field can be laid in two ways: by doublings, at 1 + ln(d/A), which has no end, or by what is read, at 2 −
A/d, which ends at 2. The Cauchy of directions has no length in it, and so no near and far of this kind: the split in
distance is an overlay the thumb lays on it, and its law is a chart chosen (R703). Counted per doubling of distance,
what the read presents is densest at the point picked, the focus at the corner (R500, R701); another selected point
moves the split, no law moving with it (R1107). Per ln s the density is ab = ½·sech(ln s), a and b the arc's shares, the
same at s and 1/s.

**The crosshairs.** The pivot's two legs crossed at one thumb are the crosshairs: the corner is their diagonal, √2
thumbs in the plane and √3 in space. In the 2D Cauchy the share within one thumb of the centre is 1 − 1/√2 = 0.293, the
dense spot. Laid flat on Lambert's equal-area map about the centre, a reading r lands at radius √(2(1 − 1/√(1 + r²))),
so equal rings hold equal shares; its radial scale is off by 0.9%, 3.4% and 7.6% at what the dual vantage calls 15°,
30° and 45° (`crosshairs.html`). Three thumbs at the crosshair: THM.

**A is a zoom.** The read is counted in the thumb, from where the orientation gives (R1757), and K sets how finely the
write's places are laid on it (R1661), the thumb and K coming together with the map in a write (§3; R1702, R1965): a
small thumb is fine near, a large one fine far, and re-sizing is not zooming. The cull's span is about (2K/π)², 0.4·K²,
for a large K, 8.80 in ln at K = 128; at K = 2, with one edge, it is 1. A toolbar is the case in use (`ring.html`): in a
bar 1,200 pixels wide with the thumb at 8 tools, the ring shows 23 at every N, and the line chart, s/(1 + |s|), which
keeps a place for every tool however far off, tells 27 apart.

**Where K goes** (KAL, runs 1 and 2; R1628). Even slots, each with 1/K of the weight, hold the most, log₂ K bits. Slots
laid all but one in the near field hold 1 + ½·log₂(K − 1) bits, with an error in ln r of at least 0.375. The least error
is had by slots laid by the square root of the density, about 2.2/K, where the even slots' falls only as (ln K)/K and is
twice the least at K = 512. One prediction was killed, by 0.012 bits: that half the slots near and half far is always
best. For distances kept to a band with hard ends it is not quite. On a flat face that scatters evenly (Lambert's) the
even slots' error is within 0.05% of the least at K = 512. That face's own rings of equal light, at √(j/(K − j)), hold
more bits there and err 1.83 times as much.

**Something to read in every doubling.** The density at 2^k thumbs is sech(k ln 2): there is something to read at every
scale (R1957), a decimal digit per 3⅓ doublings. With each doubling given its share, all of them together, without end
either way, cost about 4.5 times what the middle one does as measured on the walk, against π/ln 2 ≈ 4.53 (TWK runs 4 and
5). *A shelf for every size* (`shelf-every-size.html`) shows it. As a control, the read's chart is a dial: s = sinh ζ,
the corner at ζ = 0.881, a turn of the dial a scale (`dial.js`, in the calendar's repository; Shepard 1964 for a scale
that never ends). A record at the size of what it records is a map at full scale (Carroll 1893, Borges 1946); a circle
that cycles is N known (R1289; PYT, BLD).

**Density and paint.** The density is the read's; the **paint** is what arrives, coloured light, a count, a state
(R1560). No colour carries distance: the *of* is the paint, the *per* the read (Gibson 1979 for the hand's case). The
payload is not lost under the density, four ways: by ratios (Stokes U/Q; Faraday rotation, RM·λ², Burn 1966); by
dividing the density out, a flat field; by undoing the blur, the Cauchy kernel e^(−γ|k|), though "unique in principle is
not the same as stable"; and by averaging. A shape drawn by Cauchy kernels is a sum of wrapped Cauchys, the
Takenaka–Malmquist basis (Qian and Wang 2011). To a part in a thousand, an outline with one sharp dent took 11 such
terms where even circles, Fourier's, took 85, and a broad one took 19 where they took 10 (EPI).

**The lighthouse and Mercator.** §7's lamp in the dual vantage's form is (x − α)/β = tan θ, α its median and β half its
interquartile range. A chart c times as stretched north as east draws a course of bearing ψ at tan ψ′ = tan ψ/c, the
ellipse again in other units (§7; R1614). Mercator's (1569) has c = 1 at every latitude, so it draws every course true
and pays in area: Greenland is drawn 8.5 times too large at 70° north and 14.9 times at 75°.

**A moving sky.** Aberration is z ↦ z/k, k = e^η, a Möbius map: the stage unmoved, the paint slid. The sky's even
density, (1/π)·dA/(1 + |z|²)², is carried to density D²/4π, with D = √(1 − β²)/(1 − β cos θ′), and the D⁴ of a moving
source is D² × D². In pseudorapidity, ξ = −ln tan(θ/2), aberration is a slide by η. The rapidity is no read: it is a
coordinate of the map between standpoints (R827).

## 9. Extents and amounts

Three grades follow one another: one vantage's reads, which have directions only; an extent, two vantages' reads held
together, which has distance in strides; and an amount, which takes a unit carried in. A shape is a chain of pivots with
extents between them.

**The room, without a ruler.** From a corner of a room, noting each thing's "so far round, so far up" gives every
direction and no distance; a room twice as large gives the same notes. That is one vantage's reads, taken together (§10;
R1772). Take one stride and note again: the directions cross, and the room has shape and size in strides; twice the room
with twice the stride gives the same. That is still reading, two vantages' reads held together, an **extent**, unitless.
The stride itself is a write; the number of strides is a count laid over it. Against a metre bar the room is in metres,
and twice the room gives twice the numbers: an **amount**, bookkeeping about writes, not a write (R896, R1038).

**Parallax: the pivot moved.** Two reads from the ends of a baseline ℓ give ℓ/d = 1/s₁ + 1/s₂, so d/ℓ = s₁s₂/(s₁ + s₂):
slopes 3 and 6 give 2. The circle on the link is its corner all the way round: there s₁·s₂ = 1 and d/ℓ = s/(1 + s²).
Straight out from the link's middle the error, as a share of the depth, is least half a link off, and (k + 1/k)/2 times
that a factor k nearer or farther; round the circle toward either end it grows. In landing maps D = ℓ/conj(w_a + w_b)
(McCullagh 1992). With both reads taken every way round, the depth is exactly Cauchy, a 1/d² tail and no mean. With each
turning a quarter turn, so that they always cross ahead, the tail is 1/d³ and there is a mean. **Checked** (PXS;
`papers/parallax.md` §5¾; `runs/part-2-cold/check.py`). A turn moves no pivot; a walk does, and that is the write
(R1595, R1426).

*How far off a tree is* does it on a path (`tree-sights.html`, `runs/two-sights/tree.py`). A tree is sighted from two
places, each sighting slipping by a bell of two degrees, and the paces between are counted. Least is with the places
twice as far apart as the tree is off: the middling miss is then one part in 30 of the distance. An eighth of that
apart, or eight times it, makes the miss about four times as much, and half or twice only a quarter more. The second
sighting taken from the same spot gives no distance at all. With the paces not counted the two give none either, only
the shape of the triangle: every tree along the first line fits, each with its own walk (exact). The distance had is in
paces, an extent.

Moving toward a thing gives its time to contact τ, read with no distance (Lee 1976), τ̇ ≥ −½ for a stop. Holding such a
ratio constant is enough to arrive (Srinivasan et al. 2000; Baird et al. 2013). Walked at an even stride from x₀ corners
out to the foot, the landing point (§7) falls about 2/x₀ short of a half circle. The strides from the corner to the foot
are exact fractions, 3600/7 for a house, 18000/7 for a tower and 900000/7 for a mountain (WLK). Touch and a count of
steps are extents too (R1048).

**Extents by degrees.** An extent read a factor k off the corner carries, as a share of itself, the step's error ε times
cosh(ln k) = (k + 1/k)/2: 10.025·ε at k = 20, ε the reader's step. A tower of extents multiplies: 3/4 × 2/5 = 3/10 on a
slide rule (`slide-rule.html`). A sharp turn read in a few terms overshoots by about 9% (Wilbraham 1848, Gibbs 1899); on
73 outlines written as text, the length of a leaf file went with how fast the outline turns (rank correlation 0.85) more
than with its corners (0.55), and an SVG file's with its corners (0.59) and not with the turning (0.00) (TXT).

**A chain of pivots** (R1387–R1390). The next pivot here is a point of the shape, and not the middle of a kept place,
where a cycle's home goes (R1882), nor the nexus (R1889). Take it as the pivot, a point selected there as at the first,
forced by the single vantage (R1703): the whole of §7 repeats, the same stage on a new pivot (R1107). Moving the pivot
is the write; a new pick from the same pivot moves none and is a new relation space (R1168, R1328). A **shape** is a
chain of pivots: the relation space at each is the read's, continuous and scale-free, ending on the next pivot as a
direction; the link between them, with a size and no face, is the write.

Each link is told by the place kept at the read that ends on it. Walked back, the pair is turned over, z to 1/z. As one
slope it changes sign, s to −s, and it is 1/s only where a and b change names (R1890). The unit circle is at each pivot,
never round the whole shape; the one-pivot round is a chain of one. For a closed chain the interior is the near field,
the exterior the far, the outline the corner all round, with the reach to the outline as the thumb (R1484, R1398). A
shape has no face, so the next pivot may lie back past square, as at a star's tip: a pair's sign says so where a single
slope cannot. Read, write, read, write: the cycle drawn as a shape. That the world is made of such cycles is the
separate hypothesis (§5, §15; R1745), not a result.

**Checked** exactly (CHN): with the read at a pivot defined as the next link against the last, n pivots are 2n − 4
fractions, unmoved by place, turn and size; the outline is rebuilt exactly; walked back each read is the reciprocal
pair; one pivot sees 72% of a letter U and 38% of a spiral, the chain all of both; a misread link shows as a gap at
closure. Several checks are identities by construction. A square's unit disc lies 75% outside it, a star tip's 92%.

*Round a shape* walks it (`round-a-shape.html`, `runs/round-a-shape/walk.py`). At each corner is kept the next side
against the last, how far to turn and how many times as long, and no place, way faced or size. Lay the first side
anywhere and the outline follows, exactly. The pairs of the last two corners tell nothing new: the last corner is had
without them, and the way home from it is then given. Leave out a third and the last corner may be anywhere, and still
the walk closes. So the two that are spare are what a slip shows by. One corner misread carries every later side round
it, and the walk ends off its start by just what the slip carries the start through about that corner: the farther the
corner from the start, the wider the gap (exact).

**Irregular shapes are the split's worked example** (R1431, R1610). The read gives the stage: the median at each
pivot's corner whatever the figure, and from one pivot every star-shaped outline reads alike (R1331). The write gives
the shape: a moved pivot tells outlines apart, and the chain of moves is the outline (R1458). The shape is in how
relation spaces are organized, never in one (R1520). The single vantage draws it forward, one pivot at a time, the
limit the pivots ahead, never closing exactly; the dual vantage holds it whole, every vertex a position, which is the
chain completed and plotted (R1428), and only it has a mean of the figure. A circle needs neither: one length turned
(R1427). **Checked** (PTB): two pivots place what one cannot; silhouettes give the convex hull.

**The zero: a unit carried in.** No read or extent gives a size; an amount needs a unit carried in, a write (R230,
R231). The routes are physical space's bridges: a survey from one measured baseline (Snellius 1617; Roy 1784–85); a
bounce, whose height and period give g = 8y/P²; a candle of known output, d = √(L/4πF); a balance, both amounts on one
beam and a's known, the thumb resting at b's share of the two (§5a; R1768). The dual vantage gets amounts by declaring B
= A, every length then off by B\*/A, an area by its square and a volume by its cube, until a bridge corrects it (R1613).
Set side by side on one scene the two came out the same, "0 missing and 0 extra"; the record keeps up with the read (TWK
runs 15 to 17).

A photograph taken from straight above a table is a plain case. It tells how the things on the table stand to each
other, and no size. A coin of known width, lying among them, gives them all their sizes, and so would any one of the
things, were it known. But a bridge serves only what it stands with. Held a share u of the way up to the camera, the
coin makes every length come out 1 − u of itself, an area (1 − u)² and a volume (1 − u)³. How the things stand to each
other stays right all the while, so nothing among them shows it. A camera straight above and things lying flat are put
in: seen aslant there is no one factor (`runs/coin/check.py`). `coin-photo.html` shows it.

**Similarity, from one standpoint and from none** (SHD). An embedding holds every vector in one frame, each coordinate
an amount on its own axis: the dual vantage, its cosine x·y/(|x||y|) a function of an angle with no standpoint and
both hemispheres. Read from a query q, a is the part along q and every reading is over that one a: the shared
denominator ties the readings, their logs correlating at exactly ½ against 0 over their own denominators, and the
share with every reading inside its corner is 1/(n + 1) against ½ⁿ, one in 769 against 2⁻⁷⁶⁸ at 768 readings. In
front, s grows as the cosine falls, so the two rank alike.

On GloVe with SimLex-999 and WordSim-353 both ranked 0.265 and 0.503, unmoved when each vector is scaled by its own
factor, where Euclidean distance, an amount, fell to 0.04 and below 0.15; own denominators scored worst, 0.192 and
0.238; 1.4% of WordSim's pairs lie behind q, where cosine ranks and the read does not reach. Two findings are the
embedding's: on SimLex Euclidean edges cosine, 0.276 against 0.265 (the prediction that cosine beats it on both lists
was killed), and its directions are far from an even sky, about 133,000 times the even share within 45° of a word
(58,000 with the mean removed). Neither vantage is called better (essay 27).

**A worked example: the mountain and the thumb.** Hold out a thumb, one mile wide in an agreed unit, at a range twenty
miles wide and ten miles off.

- *From the standpoint.* The range's ends are at slope ±1: the pair (half-width, distance) is at its corner. Of
  thirty-six fingers spread evenly over the half turn in front (the dual vantage's), eighteen land on the range.
  Scale the world by a thousand and nothing moves: slope 1, eighteen fingers.
- *Mountain equals thumb.* A writer drawing the range at the thumb's length has it one thumb wide at half a thumb away:
  B = A. Every length is then off by B\*/A = 20, the same on both sides of the corner. Read, the ends give s = 1 and 1/s
  = 1, near times far 1, the thumb's faceless 1 (R1592); the mountain never enters.
- *Walk one thumb.* Step one thumb toward it and read again: the half-width's slope goes from 1 to 10/9, so the distance
  is d = A·s′/(s′ − s) = 10 thumbs and the range 2·s·d = 20 thumbs, extents exactly; counted in miles, 10 and 20 miles,
  amounts. Walking toward the range, its own corner is met at d_c = B\*·L/A, L how far off the thumb is held
  (`approach.html`).
- *In space, a tower and two thumbs.* Cross the thumbs, one reading up (b/a), one across (c/a). A tower's top reads (¼,
  ⅓), its foot (0, ⅓): two directions, no distance. Step one thumb across: the top reads (¼, ¼). Only the across
  reading moved, by 1/12, so the tower is 12 thumbs off, 4 to the side and 3 tall: extents exactly. The up reading did
  not move: in space each step gives two changes for one unknown, the spare one a check (the epipolar condition). Step
  forward instead and the top reads (3/11, 4/11), giving 12 either way. Count the thumb as 5 metres and the tower is 15
  metres tall and 60 away, the one amount. **Checked** (`runs/two/two_thumbs.py`).

## 10. In space

Three members drawn as directions, and what drawing them needs: the wedge, the axis and the ways it closes; what one
vantage has of it; the sphere and what makes one; turns, loops and curvature.

**Three members.** With a third member the relation space is [a : b : c], the relation space of three (§1) drawn as
directions, two slopes a direction, and the directions fill one octant, **the wedge**. Its even measure is even in
azimuth and in height (Archimedes' hat-box; Lambert), and in the slopes it is the 2D Cauchy, 1/(Ω(1 + s² + s₂²)^(3/2))
over the octant, 1/(2π(1 + r²)^(3/2)) over the whole screen. Every pair keeps its corner with half its readings each
side; the near field in both is a third; each of the six orders of the legs is a sixth (G9; R220, R221). Unequal extents
move the corner off 1 (G10). The triple corner, a = b = c, lies at what the dual vantage calls azimuth 45° and altitude
35.26°, 54.74° off a leg, each leg 1/√3 of the thumb; the three pairs' corners are three planes meeting in one line.
**Checked** (THM).

**The axis, and how three close.** Part I's closing (§5) can be seen in the drawing. The wedge is laid once over the
sphere by turns in exactly three ways, each built on the quarter turns about one leg (R1737). Closed about c, a quarter
turn carries a's leg to b's and b's to −a's, so four wedges stand round c's leg, and a half turn about the a–b corner
folds the other four onto the far side. The leg of c is the one line every turn keeps or turns over: c is the **axis**,
the member outside the read's pair (R1738). The pair's slope b/a is the Cauchy at every height along c, and c's own
share is even in its component, the hat-box above. The pair is home and what lies across it, and the wedge prefers none
of the three for either (R1739). The orientation gives home and leaves the across open: b, c and every direction
between them lie square to a, and a quarter roll about a puts c across and makes b, turned over, the axis. So the axis
is not depth, and it is not what is faced; what is faced is home, inside the pair.

**The sky word, read by the closure.** CBU run 7's word for a direction is an example of the axis and the pair (§5). It
is a face by the sign of c, a ring by q = (a² + b²)/c² against rational edges, and a bearing by the quadrant and the bit
cycle on b/a; within an octant it reads two numbers and no more. The ring is the axis's share, open and even in its
component, so its equal-area edges are rational: Archimedes' hat-box theorem in slope form. The bearing is the pair's
ratio, read by the line's own bit cycle, and the two are independent under a round law. The four quadrants are laid by
quarter turns about the axis, as the closure's are. The face is not the closure's: dropping the sign of c is a mirror,
where a turn would run the pair the other way round. So the word is four quarter turns and a mirror, and not the
closure's eight turns.

It was built before R1738, and any grid of latitude and longitude parts a direction so: this is an example, not
evidence. Its wedges at the poles are where the pair's ring shrinks to a point, the cost of equal bearings on every
ring (HPX run 2), and rings with different numbers of bearings mend them (run 4). The pieces are classical
(Archimedes; the igloo grids, Crittenden and Turok 1998; HEALPix, Górski et al. 2005).

**Two thumbs crossed.** Space is the one thumb crossed with itself, not Cartesian: the law's dimension is the number of
thumbs square to the read's direction (R1633), one in the plane and two in space. One thumb gives the 1D Cauchy, the two
crossed the 2D. A writer's B = C = A says that the 1 is one length every way (R1766); the right angle is unmoved by
scaling. The Cartesian frame, X = A·cos α·cos ψ, is the dual vantage's cube. Drawing the thumbs one after another by
angle piles directions up (b < a for 0.343 of readings, not ½; near field 0.233, not ⅓); drawn together the fill is
even, Haar's measure (SWP). A linear map gives an elliptical Cauchy, the standpoint 5 numbers in space against the
plane's m + iγ.

*A globe and its dots* shows it (`globe-dots.html`, worked out in `runs/swp/globe.py`). Put a dot on a globe by two even
turns, one round and one from pole to pole, and the dots lie thickest at the poles: at the middle they are 2/π as thick
as an even spread has them, and at a pole they thicken without end. Take the height evenly and not the turn, and they
are even everywhere. Three amounts taken together, each by the same bell, and only how they stand kept, are even too.
Three amounts each even between two ends are not: the corners of their box show, 2.72 times as thick there against 0.52
square to a face. Yet b is less than a half the time in that spread, and each of the three is the most a third of it. So
the half and the thirds are needed for an even spread and are not enough. The dots are the play, and the globe is held
whole.

**The wedge is the dual vantage's; one vantage has the hemisphere's density.** The hemisphere is four wedges, one with
no leg turned round and one for each leg turned against the other two, and with three members it takes the four for
the K places laid on a read to be alike (§2, "Which side each stands on"; R1827). The wedge with its faces and edges
is drawn whole from outside. One vantage has, in its reads taken together, the density over every direction in front
out to the horizon, densest where it points; pointed down the diagonal [1 : 1 : 1], every pair is at its corner.

*How this stands to §2* (R1772). From home toward any one place across, a read is one relation with its middle at 1,
however many facings there are (R1764). In space a whole ring of places lies across from one home, so one vantage has
a ring of reads, and the hemisphere's density is all of them taken together. Read along any one line across, with the
rest left free, it is 2/(1 + s²), the Cauchy; and what it is along every line settles what it is, with no other
density possible (classical: Cramér and Wold 1936). Its middle is at √3, the 1.73 by which three facings show, and the
reads' are all at 1. So the number is in the reads together and in no one of them.

Together does not mean averaged. Averaged evenly round the ring, what the reads present has its middle at 1, and the
weight piles up at home without end. Taken together they are the one density that gives every one of them. Two of them
place a direction, the two thumbs crossed, above; it takes them all to give the weight.

One vantage, then, has many reads at once in space, as lines in the mathematics and not as acts, and in the plane it has
two, one to each side of home (R1624). **Checked** in symbols and with two million draws (`runs/space-read/check.py`).

*Sparks over a floor* shows it (`sparks.html`, `runs/sparks/sparks.py`). A firework one height above a floor throws
sparks alike every way. By how far along a line they fall, half are within one height, whichever way the line is laid;
by how far out from its foot, half are within √3 heights. They are the same marks, and a spark near along one line can
be far along the other. Turn it evenly and tip it evenly instead, which is the reads averaged, and half are within 1
out, but along any line half are then within 0.55, and no line has the Cauchy.

*One K, and a ring of reads.* One act is one read, and the write on it has all of K (R1780, R1955). K is not divided
among a vantage's reads: they are taken in turn, each an act with its write. A vantage has one capacity, and K slots for
each of endlessly many reads would be no finite capacity. The write on one read uses all of K and has nothing over: its
K slots, with the third share left free, are K slices round the axis, each 1/K of the weight, and together they are
every direction the wedge holds. K joined places, each the last one turned, go round one axis, so a ring of K is always
one write's, laid on one read.

Were K divided, K₁ slots toward b and K₁ toward c in one act, it would be two rings, and they would overlap, having home
in common. Both ratios are nearer than a thumb for a third of the weight, not a quarter, and what is held falls short of
what is paid for by 0.0817 bits at 2 × 2, rising to (ln 8π − 3)/ln 2 = 0.3234. Taken in turn, each read with a write of
all of K, they lose nothing. The handover (§5) about one axis leaves the third share where it was and lays the kept slot
evenly over the whole, so what the next write keeps, toward any place across, repeats nothing the last one kept: log₂ K
bits every act. Read always toward b, the acts never place a direction. Read toward b and c in turn they do, in the
middle case to about 4° after 16 acts at K = 2 and 0.12° after 32 (27° and 3.8° in the worst of those drawn), with no
root needed, the parts held as squares.

*A star by either-or questions* is the case at K = 2 (`find-star.html`, worked out in `runs/sharing-k/star.py`). In a
quarter of the sky, home is north, and a question is whether the star is nearer north or nearer east, or whether it is
nearer north or nearer overhead, asked each time of the half just kept, laid over the whole again. Every answer halves
the patch of sky that is left, by whatever order they are asked (exact). Asked only along the horizon, the patch narrows
for ever and still goes from the horizon to overhead. With up asked too, once in four, it is as narrow as the Moon, half
a degree, after 40 questions in the middle case; the two in turn have it at an eighth of a degree after 32; drawn by a
coin, at 0.45 (computed). Lose which question each answer was to, and twenty answers leave places 22 degrees from the
star in the middle case, where two places drawn with no answers at all are 37 apart. That the star holds still is put
in.

So the ring of reads is all there at once in the mathematics, and each read a vantage does, with its write, is one of
them. That K is what one write lays is put in, and which place lies across in a given act is taken up next. The pieces
are classical; the reading was not searched for. **Checked** (`runs/sharing-k/check.py`; `plans/sharing-k.md`).

*What sets the place across.* Nothing in relation space does, and under the handover no record can tell what did
(R1783). Relating, the exchange, the handover and reading back past the horizon all leave the third member's share as it
was, so only a roll about home can bring another place across. The kept slot could set the roll: slot j can point at the
place across j/K of the way round. But nothing says it must. Under the handover the next place after an act is even over
the whole, so any rule that does not look at the paint gives the same log₂ K bits and the same records; eight rules, ten
acts each on a million places, could not be told apart. A rule that turns the place across to where the thing lies shows
at once, near being kept for 0.293 of the weight and not half. The first page puts no rule in: its write holds on any
line, and its numbers are for the same one, which is no roll at all (R1910).

That no record tells the rule is the handover's, which lays the kept place over the whole again, so that every record
fits every rule (R1919). By the first page's write it holds only for a thing that moves. For a thing that holds still
each kept place lies inside the last, and read under a wrong rule they stop doing so: in space one record caught most
wrong rules for most things, an eighth roll for every thing by the seventh act, and a second vantage, its place and
facing given, caught the rest. For a thing that moves, with nothing of its move put in and one read a vantage an act,
the places need not nest. One record then caught no wrong rule but one that put home behind the vantage, and two
vantages caught the others on under half to about two thirds of paths in a hundred acts, and the rest not in that time.
So the rule is kept with the record where the thing may move. Where it holds still, which is put in and which no record
tells, kept places tell most of it (`runs/across-told/check.py`; `runs/across-moving/check.py`).

*Another thing beside it* (R1931). Where two cycles at one vantage, each with its own home, are tied by one rule that
rolls the place across for both (R1933), the kept places of a second thing that holds still tell most of that rule, and
so tell it for a thing that moves, whose own record does not. One vantage read the two in space, each with its own
record, home and K. Over twelve acts the still thing's record caught each wrong rule tried for 0.95 to 1 of pairs and
the right one for none. It did so still with the still thing drifting a hundredth of a thumb an act at ten thumbs off,
its places by then some five hundredths of a thumb wide; at that drift the right rule was caught for 0.025 of pairs. How
far it may drift before a catch says only that it moved was not found. The moving thing's own record caught none of the
wrong rules that keep home in front. That two homes are kept at one vantage is put in, and so is the tie, one rule for
both. What in the world the still thing is, is not said (`runs/across-pair/check.py`; `plans/across-pair.md`).

Where it is not told, what set the place across has to be kept with the record if the record is to place a direction:
the same record under two rules is two places. In this it is like the orientation (§5; R1771). What a rule does change
is how the narrowing divides between a direction's two ways. Never rolled, one way gets none of it. At K = 2 a quarter
roll every act, which puts the axis across, gives the narrower way 0.491 of it, nearly the even half and the most of the
fixed rolls tried; rolled at random from outside it gets 0.376. That makes the quarter roll the best of those tried for
placing a direction, the two thumbs crossed taken in turn, and not a thing the read asks for. Where a thing spins about
home, the roll from one act to the next is its spin times the wait between them. Even waits make it a fixed roll, and
the quarter roll needs them even and a quarter turn long. Waits spread over more than a half turn make it the roll from
outside, 0.376. Nothing in this framing sets the acts an even time apart (§4; R1877). Where the reads come when the
thing has gone a place (§5, "What a beat is for"), the waits are the thing's own. One that goes on steadily gives the
quarter roll; one that wanders, whose waits spread by two thirds at any size, gives 0.400, and on a fast spin the roll
from outside (`runs/beat-across/beat.py`). Where something in the world sets the roll, what was found keeps it beside
the record, turning in step with the acts: a scanning radar's reference, a spinning craft's clock started by the sun. A
crystal grown about a screw dislocation turns each layer from the last by a set small part, and it is no cycle: no place
is kept (`runs/what-rolls/spin.py`; seven searches, summaries only). The pieces are classical; the reading was not
searched for. **Checked** (`runs/place-across/check.py`; `plans/place-across.md`; `runs/what-rolls/spin.py`;
`plans/what-rolls.md`; `runs/beat-across/beat.py`; `plans/beat-across.md`; `runs/across-told/check.py`;
`plans/across-told.md`; `runs/across-moving/check.py`; `plans/across-moving.md`).

*The first page's write on a line that turns* (R1910). That write takes its places from home's last step. A thing off
the line looks still along it, so home's step could shrink, and the places narrow, while home is far off the other
way. That happens only on a line that never turns. Home then comes to stand straight across from the thing and no
nearer, K doubling all the while, and nothing in the record says that home is off.

Turn the line, by any rule that does not look at the thing, and the write holds. Let e be how far home is from the
thing, both ways together, and s home's last step, both small beside the ring. Then e² + ⅜ s² falls at every read by
at least an eighth of the new step's square, whatever line the read is along (exact). So a still thing's steps die out
on any lines. Where no move is told by the ones before, home's steps are never more than √8 times the moves, about
2.8, by the root of the mean of their squares and in the long run (exact). By quarter turns they are never more than
13 times for moves of any kind (exact), and the worst found was 2.8.

The loss does not hang on the turning either. It is about a tenth of what the whole move takes, both ways together, by
quarter turns, by lines drawn by chance, and by slow turns: 0.098 to 0.112 by the laws run. On one line it is about a
tenth of the part along the line (computed). What does hang on it is how near home comes. By quarter turns K doubles
0.63 times a read for a still thing, and home closes in both ways at that rate, about a bit and a quarter a read in
all. By lines drawn by chance it is 0.48 times. By a tenth of a half turn it is 0.08 times, the step staying wide as
long as home is off (computed).

The third clause has to be a little tighter here. On one line any limit under twice the step serves. On lines that may
lie anyhow the limit has to be under 2/√3 of the step, about 1.15: just past that, lines can be picked by which a
still thing is never closed in on (exact). One step, the first page's, is inside it. An answer that leans has what
room is left between the two (§5, "A lean and the next places"). Closing in on a place by lines taken in turn is old
(Kaczmarz 1937). The rest was not searched for. **Checked** (`runs/turned-line/check.py`; `plans/turned-line.md`).

A screen of half-width slope 1.2 on a 16:9 window takes about 1.78 of the 2π in front, some 28% of directions and
weight; no flat screen reaches the horizon (`sky-city.html`). An equal-area disc reads as a ball and gives what the read
presents a false shape. In a cube of dots read from one of them (`heat-cube.html`, 12 a side), 436 lie nearer than one
thumb and 1,291 farther. Along a direction without end each field holds half the weight; the box ends, and by distance
its nearer dots hold a quarter of the dots' weight (`runs/part-2-cold/check.py`). The box closes, the density map is
open.

**The sphere without B, and the cone.** A, B and C held as amounts make the dual vantage's sphere. With B unknown two
things go: the sign (the sphere folds onto the projective plane) and the closing (the great circle square to home goes
to the horizon). The wedge loses its cap, and what is left is the **cone**, three flat faces open at the pivot, which
scaling about its apex carries onto itself: "the cap was where the scale lived". Wedge and cone are the dual vantage's
drawing. One vantage has neither: it has the hemisphere's density, in its reads taken together (above; R1772).

Cut one thumb out the cone shows 1/(Ω(1 + s² + s₂²)^(3/2)); cut elsewhere, the same law at another size, which is why
A only zooms. In the plane, a quarter disc with its arc against a right angle with none.

**One pick, three surfaces, and where π enters.** The pivot and the point one thumb in front of it, at home, set three
surfaces that touch there: the screen, the thumb's sphere x² + y² + z² = A², and the near sphere on the diameter from
the pivot to that point (R1889). Inversion in the thumb's sphere, d ↦ A²/d, swaps the screen and the near sphere, the
pivot with the horizon, and carries the far field onto the near, which is why each holds half of every direction's
weight in distance, the density A/(Ω(A² + d²)) along a ray. Projection from the pivot carries measure for measure: 1 +
s² + s₂² = (A/x)², area A²·ds·ds₂/(1 + s² + s₂²)^(3/2), exactly the 2D Cauchy over the front half.

Free with the pick, with no π: the density, the ratios, the corner halving, the shares round the centre. Every total
takes π: 4πA², and the 1/(2π). **The Cauchy is the single vantage's, given by the pick; the sphere held whole, closed
and even, is the dual vantage's, inferred with π.**

Without π, by differences: one pivot gives a direction, two a distance, three a curvature (Menger, curvature² = 16·Area²
over the squares of the three sides multiplied together, in fractions); a loop of three reads on a surface returns
turned by its excess (Girard), whose half-slope is a fraction (Van Oosterom–Strackee); summed over the whole, 4π (SCI;
`thumb-sphere.html`).

**A sphere needs a mechanism; the Cauchy does not** (R1516, R1521). The Cauchy is given whole. How many facings there
are says which round shape it is, the sphere for three members, eight pieces (§2). A sphere held whole is those eight
joined, and joining them needs a mechanism, here a turning repeated and not §5a's: the same thumb, the same step
repeated, signs held, and in space one bounded rigid kind of turn (R1637). The relation space never changes; shape
lives in how relation spaces are organized: one axis and one thumb a circle, every axis evenly a sphere, spin a
spheroid (Newton 1687; Maclaurin 1742, Jacobi 1834), a thumb or pivot changing an irregular shape, no join an open
path.

A roundness gauge measures against a spindle's turn (R1517); circles joined by anything but true rotations leave a twist
(BRL); a ball lapped about every axis has half-slopes that are the 3D Cauchy (CLK). Marks laid on a sphere so that a
turn carries each to any other are at most 60 (120 with reflections), but for rings about one axis, which can have any
number; and a hexagon near-tiling carries exactly 12 pentagons (Euler, V − E + F = 2), each a deficit of π/3, totalling
Descartes's 4π (R1522). A regular sphere is the record of one mechanism repeated. A **reading**.

**Turns of space by their half-slopes** (R1486; RGC). g = n̂·tan(θ/2) (Rodrigues 1840; Gibbs 1901); composition
R(g₂)R(g₁) = R((g₁ + g₂ + g₂ × g₁)/(1 − g₁·g₂)), the plane's tangent addition plus one term, exact in fractions. The two
orders differ by exactly 2(g₂ × g₁)/(1 − g₁·g₂); a small loop, g₁ then g₂ then each undone, returns turned by about 2(g₂
× g₁). Two quarter turns give (1, 1, −1) and (1, 1, 1) in the two orders, each a 120° turn, 120° apart (EUL). The
horizon is the half turn, where the composition fails exactly at g₁·g₂ = 1 and unit quaternions take over (Cayley 1846).
In one plane turns commute; in two, a loop comes back turned, but where both are half turns about axes square to each
other (`runs/rgc/two-orders.py`). `book-turns.html` shows the two orders and the loop.

**Three loops.** A turn and a scaling close. Two turns leave cos(Θ/2) = 1 − 2·sin²(α/2)·sin²(β/2)·sin²φ, about αβ·sin φ
(1.741° at 10° and 10°, against 1.745°), bounded. A turn and an unequal stretch, B = cA, leave cosh ζ = 1 +
2·sin²α·sinh²(½ ln c), about |α·ln c|, the same at c and 1/c (0.2086 against 0.2079 at α = 0.3, c = 2), growing n-fold
when repeated: they close only at c = 1 or a half turn (BRL).

Two boosts along one axis add rapidities; along two, Thomas–Wigner, tan(Θ/2) = pq·sin φ/(1 + pq·cos φ), p and q the
half-slopes of the two boosts, inferred from three stars with no frequency or distance, its small loop ε²·sin φ, of
curvature −1 against the turns' +1 (TWG, to 10⁻⁵⁸; Thomas 1926, Wigner 1939). That a one-to-one angle-keeping map of the
whole sky is Möbius is classical complex analysis; Liouville's theorem (1850) is for three dimensions and more.

Held as pairs at rational half-slopes, two boosts leave the turn 1 + q p̄ in fractions, and Thomas's step is exact in
slopes, tan(Θ/2)/t = (1 − γ)/(1 + γt²), t the half-slope of the step, its ½ the limit of γ²/(γ + 1); the angle route
reaches 1 − γ only as the step shrinks, and a cycle of steps keeps the pair exactly at a price in bits each step (THP
run 1; Thomas 1926; the pair is Ungar's gyration); the angle route's departure is the arctangents' series, its terms
growing as γ^(k+1)·t^(2k) (THP run 2, to γ ≈ 99.5). What the cycle keeps of such a turn, step after step, is §15's ("A
turn kept through the cycle").

**Gauss–Bonnet, from no standpoint and from one.** Whole, it is Girard (1629), Gauss (1828), Bonnet (1848): 4π for the
sphere, the dual vantage's, a completion. From one standpoint the turn between frames is ρ = −z_ij/z_ji, composed by
⊕, and the leftover's half-slope squared is rational (HLX); the angle sum's π is a name. In the plane, three
standpoints' turns multiply to exactly 1, their readings to exactly −1; six mutual bearings carry 5 numbers in the
plane, 11 in space.

Let the three then turn their frames toward agreeing, round after round, each by a share α of what it is off, with S the
turn left over round the loop. In the plane S is 0, and they come to agree. On the sphere it is not, and no exchange
changes it. Where each turns toward both of the others they come to rest with every pair off by S/3. Where each turns
toward the next one only, every frame goes on turning, α·S/3 a round for ever. N standpoints split into their own turns
plus E − N + 1 loop leftovers (the discrete Hodge decomposition), settling at the Laplacian's rate. **Checked** (TLP,
MNY, exact at 50 digits).

What survives in space: direction against payload, the corners, every pair's median at its corner; the plane's one law
parts on the sphere, harmonic measure keeping the powers and the mean, the spherical Cauchy the Möbius maps. No flat
chart keeps turns of space rigid: turned by φ, Lambert's equal-area chart is stretched by 1/cos(φ/2) at the old centre
and up to 2 at a quarter turn, and the stereographic chart keeps angles and loses density, a quarter as dense at its
rim (Euler 1777; Gauss 1828); the plane's chart keeps both because a line times a circle is flat (FLC).

**The relation creates the curve** (CRV, R1690 to R1692). The one relation space, a and b composed by the turn, stands
in a curve. With three members read in slopes, the turn's compositions keep one metric up to scale, the one whose area
is the 2D Cauchy, with curvature +1 at every point. Other laws give other curvatures but are not relation spaces: the
boost's compositions keep Beltrami's, −1; adding and scaling, the compositions of independent amounts, keep only flat
ones. The curve is in every piece: a small triangle deep inside the octant, corners at rational slopes, has excess equal
to its weighted area at every size, so no circle and no total are needed to have it; the octant's excess is a quarter
turn as a count (each corner's half-slope 1), and only its area names π/2. The plain area in slopes misses by exactly
the weight there: the curve is carried in the weight.

The single vantage finds it without B: each corner's turn kept as a slope, the three composed by tangent addition,
miss closing by a leftover slope equal, as the triangle shrinks, to its weight times its area; positive for the turn,
negative for the boost, nothing for flat corners; the parts compose to the whole with no total.

*An arrow carried round* shows it on a globe (`arrow-round.html`, `runs/arrow-round/arrow.py`): an arrow never turned on
the way round a triangle comes home turned by the area walked round, and round the same three lengths on a flat field it
comes home as it set out. The turn, had from the arrow alone, and the area, had from the corners alone, have one
half-slope, a fraction (exact; Girard 1629). It is the same from whichever corner the walk begins. A slip on the way is
composed with it and has no size to go by: as the walk shrinks the ground's turn goes to a quarter at each halving and
the slip stays, so small walks part the two. Set by a compass the arrow comes home as it set out on any ground, and
tells nothing of it: its north is had from outside the walk.

Read in half-slopes, where an edge's direction is the composition carried to two dimensions, (Q − P)(1 + P·Q̄), every
number is a fraction at every rational point; the root a slope point can cost is the chart's choice of rational
points, not the route's. A leftover past a quarter turn is kept as the pair, not the slope. **Checked** (CRV runs 1 to
4, exact; areas to 40 digits; run 2's kill a halving-factor band set too tight near home, run 4's a sign read from the
slope where only the pair keeps it). A reproduction of Helmholtz–Lie, Beltrami and Gauss–Bonnet; the reading, the
curve the relation's, is the series'.

**The fisheye is the curve on one read** (MCV, R1937). One line read has no curve of its own, and its weight, dt/(1 +
t²), is by itself only a way to count along it. The curve is three members'. Laid on any read through home, the curve
above is dt/(1 + t²), the read's own weight, on which the K places a write lays widen out to the horizon; so the fisheye
(§3, "K is when the fisheye stops mattering") is what that curve leaves on one read. It asks nothing of the places laid
on it: the curve is the same at every K, and how much of it one place shows is that place's width, never the curve's
(R1870). It is the same from every home because the curve is the same at every place: a composition by a pair of length
one keeps the curve, and on the read it is s ⊕ e. With the bend the other way the same steps give dt/(1 − t²), and flat,
dt. Only the turn's has every two reads crossing (R1827): bent the other way, about a third of pairs never meet inside
its edge, and flat, parallel ones never meet. At the far end the fisheye's last place has no end, and the line read with
the horizon as home, s ↦ −1/s, has the same weight: home and the horizon are each the other's horizon, and K steps
further come home (`plans/horizon-home.md`). **Computed** exactly at the three bends (`runs/mutual-curve/check.py`; its
move as first written left c unscaled and failed; `move.py`, written after the run, takes the pair of length one). The
pieces are classical (Beltrami 1865, Klein 1871); the reading, the fisheye the curve's trace on one read, is the
series'.

## 11. Which numbers belong to whom

Each number is given to the vantage that can have it: rates and tangent addition to read geometry, angles, π and e to
the dual vantage. The long checks, the Tangent Bridge among them, are here because they show where the line falls.

**Rates, not angles.** "Six in twelve", "10%", "one in twelve": a pitch is a ratio had at once; degrees need the whole
turn. The dual vantage's measure is the arc over the radius, its rate 1; θ/sin θ and sin θ/θ need θ and π and at the
corner do not meet at 1 (1.1107 and 0.9003). The read's s and 1/s multiply to 1 everywhere and meet at 1 at the corner
(R1043).

**Tangent addition is read geometry's; tan and arctan the dual vantage's.** Read geometry composes readings by ⊕, turns
s to 1/s and puts them in order. A read itself does none of the three, and its write leaves only which slot was kept
(R1872). Trigonometry is the dual vantage's for §7's reason, and the arctangent for one more: it names a single place as
if it could be had apart from the whole density map (R1584), so it is kept to the dual vantage's formulas.

**Run as code.** A turn is a half-slope p/q, giving ((q² − p²)/(q² + p²), 2pq/(q² + p²)); a heading is whole steps;
1/(2π) cancels; √cosh(ln ρ) = √((ρ + 1/ρ)/2). Beside that root one remains, √(1 + s²), to normalize a direction. Gains:
three pair slopes multiply to exactly 1, scaling moves none, a walk retraced comes back exactly, places exact 10¹⁰⁰
units out. Costs: fractions grow digits (so the place is put on a grid at each change of heading, a write), turns come
in steps, it is slow, and classical fixes reach the same. **Checked**: 0 trig calls in 300 steps, 100 of 100 walks
retraced exactly (`thumbs-walk.html`, `sky-city.html`; TWK, PWL).

*There and back* shows it (`there-and-back.html`, `runs/there-and-back/walk.py`). A toy robot goes 40 legs of whole
steps, each turn told as a ratio, and is sent back by the same record. With its heading kept as fractions 300 walks of
300 end exactly home, on every place of the way out again. With the heading put to d decimal places after each turn
about one in ten does, by luck, and the middle miss is some 17 of the last place whatever d is. The fractions grow to
about 18 digits going out and shrink to one coming home. Whole degrees added up, and looked up afresh each time, come
home as well, the classical fix, by places a little off where the turns lead.

Pair-keeping algorithms (Bresenham, atan2, rational turns, the median, inverse depth, CORDIC's direction) were exact
where their angle forms misrounded, drifted, lost the side or overflowed; CORDIC's gain, the DFT's roots of unity and
the mean are completions (ALG, 15 of 16, the sixteenth's successor not killed).

**What no record tells** (R1784, R1903, R1905, R1909, R1913). Some numbers belong to no read and to no record of reads.
Move everything, vantages and all, turn it, make it a thousand times larger or see it in a mirror, and every read is the
same. So no record tells where the whole stands, which way it is turned, how large it is, which is the thumb's length
(R1635), or which of a mirror's two it is, which is the orientation's bit (R1771). In space that is three numbers,
three, one and a bit; in the plane two, one, one and a bit.

There is no more of this kind. Two vantages in space, standing apart, in no special place and turned anyhow, reading the
same five things or more, leave exactly seven numbers free, and more vantages or more things leave the same seven. In
the plane it takes three vantages to come down to four. The count is classical, bundle adjustment's (Triggs et al.
2000). So everything a record never tells is of the whole, and how things stand to each other is told by more reads
kept, as finely as their slots go, so long as they are reads of the same things (§5; R1771). One vantage leaves each
thing's distance free, and so do two at one place. In space a second standing apart gives them, in thumbs (§9); in the
plane a third does, or the second where each reads the other. Kept reads, from one home or many, tell how many facings
there are, which no one kept place can: n facings take at least n reads, told only as finely as their quantization loss
allows (§2; R1764, R1807).

A record needs its key as well. One record under two keys is two places, so the key is kept with it: K, since one act at
K = 4 keeps the very slot that two acts at K = 2 toward the same place keep; which way the next read is taken, with K
free its first K and its ratio, since a record read by another way loses its thing, and with the paint free the handover
makes every record (§5; R1896, R1903); the rule for the place across, where no record tells it: under the handover, and
for a thing that moves, while for one that holds still, read by the first page's write, kept places tell most of it
(§10; R1783, R1919, R1922); and which thing in one record is which in another (R1708). What the thing is, how much there
is, a strength by itself and how long the acts took are no record's to tell, being the paint's or an amount (R1705,
R1675, R1709). That the first kind is complete is shown. The key is complete for a thing that holds still on a pair's
ring, by sorting every input of an act. It is complete too for one record of a thing that moves, read by the first
page's write: the record and its key place the thing at every act, and how it moves is the paint. Which acts of two
records go together is told by three vantages in the plane or two in space, as finely as the places go; with two in the
plane it is kept with the records. With K held the key holds what fits the step, the most the thing can move or the two
shares that can stand in for it (§5, "What could fit the step"): the record is not read without it and none tells it. So
with K free nothing of the move is kept, and with K held that much is; the shares have no size, so they read a thing of
any speed. The sorting is a reading, not searched for. **Checked** (`runs/untold/check.py`; `plans/untold.md`;
`runs/key-complete/check.py`; `plans/key-complete.md`; `runs/key-moving/check.py`; `plans/key-moving.md`;
`runs/key-held/check.py`; `plans/key-held.md`; `runs/key-shares/check.py`; `plans/key-shares.md`).

**What no record tells about time** (R1788). A record has an order. Each act begins from what the ones before it kept,
by a move of home or by the handover (§5; R1831, R1882), so which came first is told. How far apart the acts were is
not: space them any other way and the record is the same. So what is untold is the whole spacing, one number for every
act. Order alone does tell one rate against another. Where two things repeat and the ends of their rounds are in one
record, how many of each there are gives the ratio of their rates, finer as the record grows, with no clock and no law.
Whether both ran faster together is not told. So a rate, like a strength (R1709) and a length (§6; R1786), is told only
against another.

A law put in tells more. Read things that move anyhow, and the seven numbers above are free again at every act: that
count was of things that hold still. Put in that things left to themselves go evenly, and three of time's numbers are
left: a start, a pace and one more, since a pace that slows cannot be told from a whole that shrinks (t to t/(1 + ct),
every distance divided by 1 + ct, no ratio changed). Let two of them keep their distance, or let them pull on each other
as gravity does, and a start and a pace are left. (A pull that falls as the cube of the distance leaves the third as
well.) Add a push with a rate of its own and only the start is.

The start can only be named, from an act in the record, for under a law that is the same at all times it has nothing
to be wrong against. The pace is like the length: said to be an amount, it can be wrong, because the world has rates
of its own. So a tick is two declarations and not one: that the acts are evenly spaced, and how long each spacing is
(§15). Equal times as those in which a thing left to itself goes equal distances is classical (Neumann 1870; Lange
1885), and so is the third number (Niederer 1972). The reading was not searched for. **Checked**
(`runs/untold-time/check.py`; `plans/untold-time.md`).

**What makes acts even** (`plans/even-acts.md`). Nothing in a cycle does. Its acts are alike in what they keep, log₂ K
bits on the same stage, and that says nothing of how far apart they come. In the world there are two ways.

*A thing comes back.* If it is again in the state it was in, and the laws are the same at all times, the next round runs
as the last one did and takes as long (Weyl 1918). But a write kept is a way the world has not come back (§4; R1746). So
what comes back is a part, with its writes kept elsewhere. Making them passes something on (R1748), so unless it is fed
the part comes back smaller: its ratios return and its size does not. Under most pulls a smaller round takes another
time. Where the pull grows in step with the distance, as for a weight on a spring, the round is the same at every size,
and a thing that loses the same share of its size each round stays exactly even. Among pulls that grow as a power of the
distance it is the only one. This is the linear rule of §2 said of time: a state twice as large runs the same course
twice as large.

*Many meetings are counted.* Writes land at meetings, each as it comes (§15, DCH), and one gap is not like the next.
But the time that n of them take is even to a share that falls as 1/√n, if the gaps have a mean and a spread. Gaps
that fall by the stage's own law have no mean, and they never come to a rate: their time grows as n ln n, and its
spread closes only as 1/ln n.

*Order alone tells which.* Take the acts of two things in one record, both having gone on before it began and after it
ends. A spacing that makes both even exists exactly when, in any two stretches with the same number of acts, the
number that are the one's differs by at most one. Two things that come back keep to that however long the stretch;
with meetings the difference goes on growing. A third thing says more. From ten acts on there are orders in which each
two of three things can be even and not all three at once, a a b a b c a a b c for one. But what is told is always
evenness against another, and never whether all are uneven alike (R1788).

*Two taps* shows it (`two-taps.html`, `runs/two-taps/taps.py`). Two taps drip, and only whose drip came next is kept. Of
the 4,096 orders of twelve drips, two even taps can leave 224. A tap that drips by chance beside an even one is told by
the eighth drip half of the time, and by the fifteenth nine times in ten. Two taps that slow down together leave the
very order two even ones would, and are never told.

So the first of a tick's two declarations holds of a part that comes back, and nearly of a great many meetings, and
not of a cycle's acts as such. The pieces are classical (the orders are the balanced words, Morse and Hedlund 1940);
the reading was not searched for. **Checked** (`runs/even-acts/check.py`).

**The spacing given back, on a synthetic stream** (UTS, `plans/uts-plan.md`). Take acts spaced unevenly in a way we
choose, so that the true times are known, and look for the spacing in the record. This shows what follows from the
premises and nothing of whether the world does so. The record alone gives none of it: four different spacings leave one
record. Put a second thing in the record, turning steadily and kept in K even slots, and with its rounds counted the
spacing comes back to a slot: each act's time to 1/(K√12) of the second thing's round, the last of 20,000 as well as the
first. With the rounds not counted, a gap of a round or more is lost. A law put in gives it back slowly: from a thing
that wanders, the time 100 even acts took is told to about 14%, and one gap hardly at all.

The dual vantage's clock is itself a second thing, declared even and given a pace. At the same fineness neither route
was the better: the clock's errors on single gaps ran from 0.96 to 1.17 of the second thing's, by where the gaps
happened to fall among the slots. (That they would agree within 3% was predicted, and failed where the gaps come in only
one or two sizes.) What the clock adds is an amount, and with its pace wrong by one part in 1,000 that amount was wrong
by the same, where the shares of the whole time were not. If the second thing slows to half, even acts are told as
quickening, with no sign of it in the record. A third thing shows that the two disagree, and not which of them is
uneven. The pieces are classical (an even lumping's error; the random walk). **Checked** (`runs/uts/uts.py`).
`tune-by-order.html` shows a tune had back from its order alone, and with a second thing kept beside it.

**The Tangent Bridge: proved from no standpoint, run from one.** Draw's *Tangent Bridge* proves, in the angle chart,
the Dirichlet kernel K_N(φ) = sin(Nφ/2)/(N·tan(φ/2)) exact at its places, its error within the Lebesgue constant, ≈
(2/π)·ln N times the change over one spacing, convergent when the modulus of continuity beats the log. In the slope
chart, s_k = tan(θ_k/2), its places are for even N exactly N evenly spaced Cauchy quantiles; K₂ = 1/(1 + s²), K₄ = (1
− s²)/(1 + s²)²; the places are built from s = 1 by halving, s ↦ s/(1 + √(1 + s²)), and tangent addition. With the
trig counter at zero the round trip held to 10⁻¹⁶ at N up to 64, the lattice alone to N = 2,048 within 3·10⁻¹⁵; the
textbook (√(1 + s²) − 1)/s drifts to 1.6·10⁻⁹ there, where the other form holds 10⁻¹³. The dual vantage enters at the
halving's root: reachable N are 2^m, and with seeds 1/√3 and tan(π/10) also 3·2^m and 5·2^m, not 33 or 72 (Gauss);
roots of unity are exact in fractions only for N = 1, 2, 4.

The bridge sorts its own field: the constructive half (Lebesgue's lemma, 1 + Λ, each doubling adding (2/π)·ln 2 =
0.44127; aliasing by counting; Jackson; Bernstein) needs no completed total; the existence of a best approximation,
density as a limit and equioscillation are the dual vantage's. In energy it is a frame with bounds ½ and 1 at every even
N, no logarithm; the log is the sup norm's, the worst point's.

Line by line through the read's direction (TBH): a², b² and ab held to about 10⁻¹⁴ and b·c to 4·10⁻¹³ from 8 × 4 places,
smooth content to 10⁻¹² by N = 64 with no trig; signed b and c ring at the rim at every N and come out exact only with
the back hemisphere; half the places lie within one thumb, against 29% of the weight.

Tao (2026) proved the sharp floor (4|I|/π²)·log n for the average Lebesgue function by Fourier series and residues, the
dual vantage's route; whether order and counting reach it is open; in his model on the circle the constant, 8 = 4 × 2,
came with no angle, even spacing least in every minimization tried (FAB).

Behind the calendar's dial, y = (x − c)/(x + c) with Chebyshev leaves held ratio content to the same error from 10 to
10¹² thumbs (1.14 to 1.23·10⁻³ at 24 leaves), K terms and no N, while content with a size was lost by a ratio window
at once (DBR, `dial-bridge.html`). **Checked** (`tb_algebra.md` and `tb_spectral.md`, in the draw repository; Merilees
1973, Orszag 1974).

**What the read alone holds: what is rational in its slopes** (RAH). The read alone is here one vantage's reads taken
together (§10; R1772), against both hemispheres. Of the 84 monomials a^p b^q c^r to degree 6, the 50 of even degree are
rational in the slopes and the 34 of odd degree carry √(1 + s₁² + s₂²). The read alone holds the 50 to 4·10⁻¹³ with no
trig and none of the 34 exactly (those with a^p reached as N^(−p), those without a never); both hemispheres hold all 84
(6·10⁻¹⁵). Rational in the slopes, even on the sphere, held by the read alone: one class. The halving's root marks where
the second hemisphere is needed.

On measured lists (MSR): WikiText-103's ranks from about 300 to 30,000 are held in ratios with 6 leaves at every
centre, while its head needs 32 and 16, not ratio content; the San Francisco tide's 12.42 h cycle needs 48 leaves in a
96 h window anywhere in the year, and a ratio window 64 at one day out and more than 128 from four.

**One length counted makes the rationals; two lengths make square roots; a limit makes the transcendentals.** Counting
thumbs gives rational multiples of the thumb, and read geometry's operations (reciprocal, ⊕, order) keep a rational
direction rational; the corner is 1, met whole. √2 is the diagonal of [1 : 1] and needs two axes held at once; halving a
ratio is read geometry's, halving a turn, (√(1 + s²) − 1)/s, the dual vantage's; straightedge and compass give nested
square roots only (Wantzel 1837). A transcendental is reached as a value only through a limit, though it may have a
finite exact definition (tan 1, Ω = 2·arctan 1); tan 1 is met whole in what a read presents, and no read makes it.
`with-a-stick.html` shows the three, on a plank, the brace of a gate and a wheel rolled once.

Ω completes the relation space: Ω/2 = 1 − 1/3 + 1/5 − … (Madhava, Gregory, Leibniz); Machin's 1/5 composed four times by
⊕ is 120/119, taken back by 1/239 to exactly 1, the corner, rational; Viète's 1/Ω is a product of nested roots. e
completes the scale: one in eight is a ratio in what a read presents; ln 2 is a series. Three grades: free, a square
root, a limit. Counted, Ω comes as fractions (11/7, 355/226); Niven (1956): the rational slopes at rational angles are 0
and 1 only, and the horizon.

**Euler's formula as a count of reads** (ELM). n reads [1 : θ/n] composed by ⊕ give (1 + iθ/n)ⁿ, exact at every n and
rational when θ/n is, tending to e^(iθ). At finite n the turn falls short by θ − n·arctan(θ/n), about θ³/(3n²), and the
length stretches by (1 + θ²/n²)^(n/2), about θ²/(2n), which no reading sees: a thousand reads of π/1000 land at −1.005.
Normalized, each factor read, kept and read again, the limit-free form is i × i = −1; e^(iπ) = −1 is the cycle's limit,
the dual vantage's (Euler 1748; Trotter 1959). The finite count of reads, each with its write, the limit the dual
vantage's: our reading.

*Round a pole* shows it (`round-a-pole.html`, `runs/round-a-pole/pole.py`). Walk round a pole in n straight steps, each
setting off square to the line to the pole and θ/n as long as you are far off. In 24 steps you come 0.022 of the way
short, and 2.2 times as far off as you set out. Twice the steps bring you half as much too far off and a quarter as much
short, in the limit. Every step is the same turn, however far off you have got, so on a rope, put back on the ring after
each, the turns are the very same. With steps all of one length they are not one turn over and over, and the shortfall
only halves.

**The Cauchy's constant, from the same turn.** §7's landing map, w = (1 − s² + 2is)/(1 + s²), has |w| = 1 and rational
parts for rational s; it is the cross-ratio CR(0, s; −i, i), so the angle is Laguerre's (1/2i)·ln CR. (1/2i)·d(ln
w)/ds = 1/(1 + s²): the kernel is the turning rate per unit of reading. Home to horizon, ln w gathers iπ, so the total
is Ω, and over the whole line π, the standard Cauchy's 1/π. Composing multiplies the w's: (1 + is)(1 + it) = (1 − st)
+ i(s + t), which is ⊕ (Cayley 1846; Laguerre 1853).

The kernel's one pole at z = m + iγ has the Fourier transform e^(imt − γ|t|), one phasor e^(izt) at every t from 0 up,
which no other kernel tried has (Student's t₃ gives (1 + t)·e^(−t); two poles beat; sech's poles give a series; the
Gaussian and Laplace have no off-line point). **Checked** (OPL, to 25 digits). That the pole is the standpoint is our
reading.

**Pythagoras, from no standpoint and from one.** The circle's equation is the Cauchy's in another denominator (§7); in
shares, 1/(1 + s²) + s²/(1 + s²) = 1, equal at s = 1. A read lacks the hypotenuse as a length: √(1 + s²) is its one
root, and 1/√2 is no fraction. Whole-number triangles are rational slopes with rational roots, 4/3 for (3, 4, 5), 12/5
for (5, 12, 13). Exact (PYT): 1 + (s ⊕ t)² = (1 + s²)(1 + t²)/(1 − st)² (Brahmagupta–Fibonacci), so a composed turn
keeps one unit circle; only the power 2 works; of the directions whose shares are both fractions only the quarter turns
close a turn. With §7's κ (PYK), 1 for turns, −1 for boosts and 0 for Galilean motion, 1 + κ(s ⊕ t)² = (1 + κs²)(1 +
κt²)/(1 − κst)², the read's form of γ² − (γβ)² = 1; only the turn has a total, π; the boost has no corner, its exchange
s ↦ −s fixing rest and the light cone s = ±1 never reached.

**Four identities, one exchange.** a² + b² = 1, e^(iπ) = −1, Ω · 1/Ω = 1 and (1/Ω)∫₀^∞ ds/(1 + s²) = 1 are each the dual
vantage's completion of a rational fact about s ↔ 1/s: 1/(1 + s²) + s²/(1 + s²) = 1; w(s)·w(1/s) = −1; s · 1/s = 1; ∫₀¹
ds/(1 + s²) = ∫₁^∞ ds/(1 + s²). The first holds on what one read presents; the other three need the horizon declared, or
on the chord a completion (R1633, R1639). And w = (a + ib)² = (a² − b²) + 2i·ab: a² − b² and 2ab are the double slit's
predictability and visibility, and |w| = 1 their bound (Part III).

**What the one pole carried, and the rest of the count.** Reads add as z₁ + z₂, parallax depth, read every way round, is
exactly Cauchy (§9), and a relay of n rounds is one read from Σ(m_k + iγ_k) (RLY, to 10⁻⁴¹; Lévy; McCullagh 1996): a
demonstrated unity, not a principle.

A step passing the same weight each time, its slope t a fraction other than 1, never lands on the corner or the horizon
(Niven), and is past the horizon after ⌈(π/2)/arctan t⌉ steps (CLK); Kepler's orbit at e = 0.88 clocked by weight held
its pericentre to 1.2·10⁻¹⁴ rad in 1,000 orbits where an even tick of as many steps turns it back by 2.4·10⁻² rad an
orbit (Bondi 1964; Mikkola–Tanikawa 1999; Preto–Tremaine 1999).

Completions sort by the degree under the root: the read sits at degree two, √(1 + s²); eleven runs found no elementary
form past it (WOS, CPL, ARC, SEC, PND, PDM, DEG, RPT, RGZ, TPG, TPS; Liouville, Abel, Schneider), though DEG has one for
each of its cases of degree three and four in elliptic integrals. The Student t's peaks carry π at odd ν (1/π, 2/(π√3),
8/(3π√5)) and none at even (1/(2√2), 3/8) (STT).

The doubling map s ↦ 2s/(1 − s²) is Boole's (1857) and the logistic map's (Ulam–von Neumann 1947), ln 2 a step; from
3/7 its twelfth denominator has 9,950 binary digits (CHS); the fold that does end on every fraction is Euclid's
subtraction, which keeps no law with a total (EUC, §15). A gain in the pool engine runs 1.5 to 2 digits a contact (POL
runs 8 and 9).

The thumb is a mean share times a length, the share here being how much of each step along the path lies along one
leg: summed over the path it is 1, chord 1/√2 × √2, arc 1/Ω × Ω, square ½ × 2 (Cauchy 1841, Crofton 1868, Buffon 1777;
ONE, exact).

The joins: 2Ω = π the semicircle, 4Ω = 2π the circle, 8Ω = 4π the sphere, each a join of relation spaces that changes
none (R1105, R1114). tan 1 = 1.5574… is the dual vantage's account of where a direction is: met, not made.

# Part III. a and b in other stuff

Geometry is a and b as directions. Physical space meets a and b in other stuff, read the same way (R1693): the two
components of a measured direction, an oscillation's height and rate, a spin's two amplitudes with the phase held, the
distance along an axis and the reach across it. It meets buckets and boosts beside them, which are not relation spaces
(R1692), and it puts through the machinery of reads and writes much that is not claimed to be one: two detectors' ratio,
the slots of a stream, a cluster's members against its field.

The part goes in seven sections: directions in data (§12); spin, light and a pull (§13); the engines (§14); the cycle
put to work (§15); what in the world does part or all of the write (§15a); the primes, with a and b whole numbers, which
is arithmetic and no physics (§15b); and what it all comes to (§16). Each section names what plays a and b, what
is the stage and what the paint, and what was checked, and points to *Reads and Writes in Physics*
(`papers/reads-and-writes-physics.md`) and the runs file (`papers/reads-and-writes-runs.md`) for the run-by-run record.
Every number is a reproduction of a known result (R1598) unless it says otherwise. "Write" is the working wording here
as in Part II, provisional until what does the keeping is known (§4; R1713, R1746).

## 12. Directions in data

**What these runs test.** The section reads directions taken from measured parts, then sets beside them the same law in
other roles, how it is misread, and a sort of plays by whether they turn. The stage is the read's weight, a premise
(§2); no stream measured can confirm it, since whatever a stream does is paint (R1695). The runs below asked measured
streams whether they fall as the Cauchy. What they show is how each play paints: an even turn's paint fills the stage's
equal-weight slots alike, and a paint that is not even does not. They are reproductions about the plays (a galaxy's
shape is isotropic, a tide's phase goes evenly in time), kept as such; the read–write pair itself is tested where a
stream is put through K slots, the cycle or the two vantages' routes (§15; `plans/stage-audit.md`).

**A ratio of two channels carries the turn's weight** (FWD). Every weight the exchange leaves alone has its median at
the corner, and any of them with a density at home has no mean. So the corner alone does not say which weight a ratio
carries; the quartiles do. The turn's are tan(π/8) = 0.41421 and tan(3π/8) = 2.41421, the sum share's 1/3 and 3, the
line's 1/2 and 2. On two LIGO segments, with predictions committed before the fetch, |L1/H1| had quartiles 0.41366,
2.41393 and 0.41186, 2.41731: the turn's within 0.6%, 17% to 24% from the others. From the same samples a split of two
totals, P = (H₁² + H₂²)/(L₁² + L₂²), carries the sum share's instead (0.33370, 3.00487 and 0.33212, 3.05012). Per ln s
both are flat at the corner, and their curvature there parts them: −0.486 and −0.466 against the turn's −½, −0.243 and
−0.236 against the sum share's −¼. So one pair of channels gives both: their ratio falls as the turn's weight, and a
split of two totals, of two squares each, as the sum share's. In the geometry the weight stays a premise, and what the
data decide is how the paint falls, never the stage's weight (R1695).

The ratio of two normals predicts the same numbers. LIGO's two detectors are two instruments, each had alone: buckets,
not a and b (R1692), so this shows the law in a ratio of buckets; the relation space itself is read below, in KiDS's
shapes. Physics §9.

**The turn goes with isotropy, not normality** (ISO). A normal pair is both isotropic and normal, so FWD cannot say
which carries the turn. On SDSS DR17 shapes the premise failed (the doubled position angle not uniform, Kolmogorov
distance 0.025 against a bound of 0.01, an instrumental elongation), so nothing was counted there. On KiDS-450's lensfit
shapes, corrected for the point-spread function (five patches, about three million galaxies; G9 alone 598,791), the
doubled angle is uniform to 0.0031 and the direction carries the turn: quartiles within 0.6%, curvature per ln s −0.50
to −0.53; a shuffle that keeps each part and makes the two independent moves the law 4.0% to 5.8% toward the sum share.
Reproduced: Arnold and Brockett (1992), any scale mixture of elliptically symmetric pairs has Cauchy ratios. Killed: e₁
far from normal (it is within 0.016 on every patch).

**a and b in an oscillation and in the pole** (KDT). Two more plays of a and b, each named from its equations before the
data. In the tide, a is the M2 height η and b its rate η′/ω: an oscillation's two parts, which the forcing turns into
each other, keeping η² + (η′/ω)² (KFM's definite class). The stage is the Cauchy density map over their relation space,
the ratio s = η′/(ωη) from home (all height) to the horizon (all rate), the corner where the two parts are equal; it is
fixed by the relation alone, with no size and nothing fitted, and it is the same at every coast. The paint is the tide:
how high it runs at each place, whether the day's tide is semidiurnal or mixed, the weather on it, what the Moon and the
basin put there. The hours are a count laid on the map (R1687).

Because the turn goes evenly in time, the paint falls evenly over the map, so the count fills its equal-weight slots
alike: four slots have their edges at −1, 0 and +1, and on six coasts in 2025 the hours' quartiles land within 0.0035 of
those edges and 0.002 of the centre, every statistic inside bands sized from each station's 2024. η itself is far from
normal (excess kurtosis −1.49, a sine's): the even fill is the turn's, not the paint's shape. The tide's height, 0.35 m
at Newport and 0.95 m at Boston, the mixed tides of the Pacific with M2 under half the variance, move nothing on the
stage.

In the pole, a and b are its place on the crust, x and y, turned by the Chandler wobble, Earth's free nutation; the
stage is the same map, the paint the wobble's size (about 0.1 arcsecond) and its wandering pace. Over 1990–2015, about
20 turns, the days' quartiles land at −0.956, +0.017 and +1.000, and x and y are within 1.4% in amplitude: the paint
falls about as evenly on x as on y, the triaxial ellipse named beforehand not shown at that size.

A reproduction: an evenly turning phase gives its tangent the Cauchy, and the tide and the wobble are classical; what
it shows is one map under two more paints, where two parts are anchored and turned (R1693). Physics §9.

**Buckets, and one turn seen twice** (BKT). The same gauges, 2023, the same method, with only the anchoring changed.
Two tidal constituents at one station, M2 (twice a day) and K1 (once a day), are each an oscillation with its own
stage (its height and rate), but nothing turns the one's height into the other's: buckets (R1692). Between them there
is no relation space, so no map under their ratio; what a count of that ratio shows is the paint alone, each sine's
own spread of values, divided. Predicted from that paint, |s| over its median has quartiles 0.5905 and 1.6936, not the
map's own 0.4142 and 2.4142 (tan(π/8), tan(3π/8)); Seattle and Los Angeles give 0.5915, 1.6907 and 0.5906, 1.7130,
0.091 from the map in Kolmogorov distance and 0.005 to 0.006 from the paint's own law.

M2 at two stations a continent apart is two instruments, each had alone, as LIGO's two detectors are; but one phase
drives both, so their heights are two components of one turned vector, a and b (R1693), and under their ratio stands
the same map, seen through a skewed pair: the ratio is (b/a)(cos φ + sin φ tan θ), which keeps the stage and moves its
frame, the pivot to Re z and the thumb to |Im z|, with z = (b/a)e^{iφ} from 2024's amplitudes and lag. Seattle over
Boston and Charleston over Boston put 2023's hours in slots laid on that map, the centre and the edges within 0.007 of
where z put them (−0.116 − 0.761i, −0.094 − 0.550i).

What decides whether a map stands under a ratio is what turns what, not how many instruments read it; LIGO's ratio
showed the map's numbers with no map under it, because its paint, two centred normals of equal spread, happens to fall
that way. A reproduction in its pieces (the ratio of independent arcsine laws, a Möbius map carrying a Cauchy to a
Cauchy, tidal harmonic constants); the sort is what was tested. Physics §9.

**The same law in other roles** (physics §12.3). On Gaia DR3 (GSC, 168,766 stars to G 8.95, 4,000 foci), the pooled near
share is within 0.23% of the stage's third and the quartiles within 0.42%, whatever the paint. The share at each focus
shows the paint, with 54 times the even sky's spread: the near disc, which holds 0.293 on the stage, holds 0.366 at |b|
< 10° and 0.180 beyond 60°.

In line widths (VGT, CO₂ by cavity ring-down, CO and CH₄ by FTS), Lorentzian widths are linear in pressure through the
origin within 1.2%, the Gaussian is the thermal Doppler width to 0.4% at 0.2 mbar, and CH₄'s widths go as √T within
0.7%; the Doppler layer kept apart at 50–100 Torr was killed, so the thermal spread joins the Lorentzian as a separate
layer only below a few tens of millibars, the clearest boundary found.

In upward continuation of gravity (GRH, NGS surface gravity over Colorado to GRAV-D's flight at 5.2–7.9 km) the kernel
Δz dA/(2πr³) is the even weight over the hemisphere below the flight point: RMS 8.1 mGal plain and 4.6 with model and
terrain removed and restored (correlation 0.994), beating no carrying, half and double the height difference, and a
Gaussian of the same half-width; the accuracy bounds of 6 and 4 mGal were killed.

One law in three roles, the law of a direction from two parts, the profile whose widths add and the kernel that
carries a pull; two are one property, a Cauchy carried over a Cauchy being a Cauchy at the summed scale. Several agree
by construction (GRH's kernel is Poisson's; ISO is Arnold and Brockett; FWD follows from the ratio of normals), so
they show consistency, not that the reading adds anything.

**The Cauchy is repeatedly misread as a law of amounts.** Where a turn can be named, the law is the law of directions
it lays, the amount carried by something else; the standard numbers are right in every case, and what is misread is
what the law is.

LIGO's heavy tail was a t and one transient, the Cauchy in the ratio L1/H1 (two detectors, buckets: the ratio of two
normals). Canonical correlation's "shared variance" is a squared cosine of a principal angle between two planes of data:
amounts cancel to 5·10⁻⁵⁵, and with no association the first pair "shares more than half its variance" in 89% to 99.95%
of datasets of 5 to 9 samples, with two to four measures a side (CCA). Fieller's "exclusive" interval for a ratio is one
arc of directions through the slope chart's infinity, holding the vertical in about a third of random cases (FLR). The
half-space's Poisson kernel is held as part of gravity's formula where it is the stage and gravity's part the paint
(GRV, FCL). The wrapped Cauchy sits in Kepler's dE/dν, set by the eccentricity alone, beside the payload r/a (ORB). The
same misreading misled the series' own earlier work, the turn's 2/π taken for the payload's (CAH).

On 30 cases not looked at before, classed blind with predictions first (CMU): 17 a turn or a pole off the line (2
turns, 15 resonances and line shapes, read as a phase turning and fading, physics §4.4), 4 stable sums, 1 a mixture of
amounts, 7 a designer's choice of the Cauchy for its tail, where nothing produces it and the reading does not apply, 1
other; in none did the standard account name the angle or phase the law belongs to. An assessment, stated plainly, to
change with the evidence (Tom, 25 November: "This is an internal document so we didn't need to be careful, just
accurate, our assessments can can be modified later.").

**Find the z: a sort of plays.** A Cauchy met in data is paint, never the stage: the count of a play that turns
evenly, filling slots of equal weight alike (R1695). "Find the z" asks whether a play turns evenly, with the point z
and what is even named apart from the curve; a fat tail alone is no evidence of a turn, since a mixture of amounts
makes one too (R719).

The rule has sorted where it was tried, the turn named from the apparatus before the data each time: four passes on a
and b, ambient seismic noise at 1–4 Hz (LIGO's ratio of two detectors, counted here before, is buckets, R1692; SMN, the
direction of horizontal motion Cauchy at the second moments' z at 7 of 9 station-weeks by the bound set beforehand and
at 8 by one of 0.034, unmoved by loudness at 8, while the amounts carry kurtosis in the thousands in both parts at 6;
two predictions of its first run were killed, both by the microseism band), a tide's height and rate (z = i, named from
the forcing's kept form; KDT, six coasts), the pole's two coordinates in the Chandler wobble (z = i, from the free
nutation; KDT) and one tidal constituent at two stations (z from the year before; BKT); one failure predicted and found,
two constituents at one station, buckets, whose ratio is two independent sines' and not the Cauchy (BKT); and four
refusals, where no turn could be named and no Cauchy was claimed: seed dispersal (Clark's 2Dt with p = ½ predicted, the
median p 0.10 on Bullock et al. 2017; physics §11), the microseism band (directional), one-minute wind (the turn below
the data's step, WND) and the geomagnetic field's changes (preferred directions that move with the disturbance, the
undone angle 0.075 to 0.132 from uniform, GMF).

The geomagnetic amounts also show the warning: a tail within 0.014 to 0.041 of a Cauchy in shape with no turn anywhere
(R923, R924, R929, R1233, R1243).

## 13. Spin, light and a pull

One stage, many plays (R1560): the Cauchy is the same baseline for observation, gravity and quantum; the paint,
coloured light, mass or the arriving state, is the play, different for each, and never the Cauchy's. Each play has its
own geometry, understood in its own terms (R1636). The section takes light, then spin and its measurements, then a
pull: what it is, how its faces cancel, what it does, and its neighbours.

**Light: the inverse square as density and paint** (physics §6.1–6.3). Take a place on the axis of a lit disc, d away
from it. The disc's radius is a, which in this passage is no member. The two members are how much of the direction to
the rim lies along the axis and how much across it, an axis and the one across it (R1689). The lengths d and a
themselves are told against each other and are no relation space (§1). The slope is s = d/a, and the light on the axis
is flat in the near field and falls as 1/s² in the far, the exchange making the two complements and the corner d = a.
The paint per direction does not carry the law (the radiance theorem); the law is in the count of directions.

An even emitter on a flat receiver is the (D − 1)-dimensional Cauchy of scale d, ½·c_D·d/(d² + r²)^(D/2), c_D =
Γ(D/2)/π^(D/2); its height is the inverse square only at D = 3, the receiver catching exactly half: the cos³ law, a lens
adding the fourth cosine. On its axis a Lambertian disc gives E/(πL) = 1/(1 + s²), so E(s) + E(1/s) = πL, half each at
the corner (ISX, exact at 50 digits); the log slope is −2s²/(1 + s²), σ(s) + σ(1/s) = −2; only at D = 3 does the disc's
share keep its exchange and its half at one radius (ISD, D = 2 to 5). A payload summed with no face counts plain solid
angle, (1 − cos α)/2, and keeps the falloff, (a/d)²/4, but loses the corner: the falloff is in both counts, the corner
only in the one with a face (R1345, R1632).

Paired sources (PRX, exact at 40 digits): E(d) + E(c²/d) = πL exactly when the law of ln ρ over the turn is symmetric
about ln c, where ρ is how far the outline lies from the foot of the axis, right round, and c is its middle value, the
mean by ratios. On Hipparcos, G0–G5 dwarfs fall as d^(−2.02 ± 0.16) (83 stars) and K0 giants as d^(−1.93 ± 0.15) (533, a
fifth of them too faint for the catalogue to be complete); counts by light go as S^(−1.23), not 1.5, and a count by flux
needs no distance. The order Cauchy, inverse square, gravity or light is one of need, and the last step, the inverse
square carrying an amount, is a premise (R1343, R1344).

The thin lens and Brewster's angle are the same ratio: x·x′ = f² is s · 1/s = 1, f/u + f/v = 1 is a + b = 1, r_p = 0
where the slopes multiply to 1, and r_s = (1 − n²)/(1 + n²) = a² − b² of [1 : n] (BLS, RWX).

**Spin: the stage and the play** (R1626, R1839; physics §8). Here a and b are a spin's two amplitudes with the phase
between them held, |α|² = 1/(1 + t²) and |β|² = t²/(1 + t²), t = |β/α| = tan(θ/2): two parts of one whole in the arc's
form, the corner equal amplitudes. The half-angle relation space about an orientation is the stage, density 1/(1 + t²):
pivot along n (density 1), corner at the equator (½), horizon at the opposite pole. The spin is played on it: its
orientation is where the play puts the pivot, never the pivot; precession and measurement are physics on the play;
taking the state's orientation rather than the measurement's axis for the pivot is a choice, named. The paint is the
arriving state, met only as its density matrix; a click, kept by the counter, is a write (§4; R1746), and it records one
of the two ends the play names (R1643).

**Many rings** (R1839). How one pure state of a spin stands to one other is one number, t, whatever the phases, and
Born's weight is 1/(1 + t²) at it. All its states together take two numbers (§2, "One number"). From a home, a and b
stand on many rings, one for each phase, a phase and its opposite being one ring, and all of them share the home and
the one place across. The sizes |α| and |β| say how far along and not which ring, so a turn cannot compose them: if
one state stands to a second at s and the second to a third at t, the first stands to the third at a ratio of size
anywhere from |s ⊖ t| to |s ⊕ t|, and on one ring at one of those two. Every superposition is all the rings together,
never one relation space. Nor is this space's arrangement, where one home has a whole ring of places across and one
read to each (§10). The statements about spin here take two states at a time, or states on one ring, except where they
name a phase or a loop. Quantum mechanics is put in. The mathematics is classical and checked
(`runs/spin-one-number/check.py`, `plans/spin-one-number.md`); the reading was not searched for.

Born's weight is the stage's density at one slope, a² = 1/(1 + |ζ|²), with ζ = β/α, one amplitude over the other; what
is not Born's weight is that density totalled, the arctangent (R1557, R1558). With the phase held the Bloch point is
(2ab, 0, a² − b²), the doubled angle, in slopes (1 + is)/(1 − is) (Majorana 1932; Bloch 1946); the reading as pivot,
corner and horizon is ours.

Checked exactly: the spin-½ weight (1 + n·u)/2 = 1/(1 + t²), averaged over orientations I/2, cancelling exactly on any
balanced set (SML). Real amplitudes spread evenly give ζ the standard Cauchy and the arcsine law for Born's weights;
complex ones give 1/(π(1 + |ζ|²)²) (Fubini–Study), weights uniform; only the corner is shared (QRC).

On a plane, name the law (R1564): counted plainly a³, the 2D Cauchy, half within √3 and no exchange; through a face
a⁴, Born's weight squared, half within the corner and s ↔ 1/s exact; a complex phase does what a face does (PFL).
Arctan replaced by slopes and a count of quarter turns agrees to 10⁻⁴⁰ with no trig call: CHSH = 82/29 at slopes
0, 1 | ±2/5, and exactly 2√2 at √2 − 1 (QSL).

**Spin in data.** The duality relation V² + P² ≤ 1, V here the visibility and P how well the path is told, has V ≤ 2ab =
sech(ln(b/a)) and P = |a² − b²| (Greenberger and Yasin 1988; Englert 1996): on single photons 2ab = 0.997 and 1.000
against contrasts 0.69 and 0.56 (WVP; Aspden, Padgett and Spalding 2016), on neutrons foils keep √a and a chopper a, for
a of 0.05 and up, the three weakest foils (a under 0.005) falling off it, which killed the prediction for the foils
(DUO).

A Bell test: the share of what the read presents gives E = −v·cos φ; the linear share a total would give needs v = 1.365
± 0.012 to meet Weihs et al.'s S = 2.728 ± 0.024, 30σ past 1, and is killed, while the share of what the read presents,
at v = 0.965, gives 2.729, though that one v would serve all four settings was predicted and killed (χ² 40.1 on 3); on
Dehlinger and Mitchell the triangle's third harmonic is excluded at 8.3σ (BNT). No mechanism for the correlations is
offered; that is Bell's.

Concurrence is 2ab = sech(ln s), twice the density per ln s (§8; Wootters 1998), and the Bell maximum 2√(1 + (2ab)²)
runs from 2 at home to 2√2 at the corner (ENH, exact on 2,000 rational slopes).

Berry's phase per turn round a cone is a full turn × b² (BWL, HOL), the loop crossing many rings: on Leek et al., read
for the solid angle, the slope is 1.013 ± 0.003, on axes good to about 1%; killed on an NV centre whose field path bent
(slope 1.204 ± 0.003). On Ericsson et al. the line's slope is 1.0065 ± 0.0025, 2.6σ from 1, and both predictions were
killed (χ² 194 on 113 and 167 on 112). Faraday rotation from the angle alone gives the rotation measure on 14 of 15
sources, median 0.19σ from the full fit, dividing by intensity moving it 10⁻¹⁴; that a straight line would fit the angle
to its errors was predicted and killed, 5 of the 15 (FRD; Anderson et al. 2016).

**A pull** (R1632, R1774; physics §6.4). A pull at a place is the reads of two vantages there, back to back, taken
together, with a payload whose parts' orientations cancel. It is reads and not one read: in space a read is home and
one place across, and one vantage has a ring of them (§10; R1772), which cover one hemisphere, where a pull takes in
every direction. The sum and the move under scaling are the payload's, never the reads'.

Motion under a pull can be stepped as a read and a write in turn, but its write adds an amount and keeps no place of
the K. So it is not the read–write cycle of §5, and its steps are put in (R1966). Gravity is a play on the reads,
never a read itself (R1173). The weight per direction is the stage, the column along it the paint, and the body's mass
the occupant, which cancels, so equal fall is a premise (R1229).

Read geometry and write geometry meet only in what each direction carries; all the hard parts are on the write side
(R1234). Say "a pull read at a place, laid on a plane, has the stage's form", never that gravity uses the Cauchy; ease
of derivation persuades and is not evidence (R1240, R1343). It is **a way to think about gravity**, not new physics
(R1184).

The passages sit in four homes (R1485; physics §6.4.1–6.4.4):

- *Write geometry and the stepped pull.* A point mass laid on a plane is 2πGM × the 2D Cauchy of scale d: half the pull
  crosses any plane, half of that within √3·d (GRV, FCL). Distance alone culls a pull round a bounded cluster, and over
  a sheet only the part of it square to the sheet, never through evenly filled space (R1576, R1908; Seeliger 1895). The
  halves of what a read presents add, a pull's subtract. Motion stepped as read, write, read is a symplectic splitting:
  momentum and angular momentum exact at every step, energy in a band over 10⁴ orbits, Newton's ellipse the limit (RWC
  runs 1 and 2).
- *Read geometry reading gravity.* Faced parts summed give Newton's field and Poisson's equation with no inverse square
  put in (GEQ, exact; TOY's flux −52.640 ± 0.077 against −4πM = −52.638), the 4π a declared total. Tensor paint gives
  linearized general relativity, the post-Newtonian γ = 1 and a bend of 4M/b, rational with no π, 0.9σ from Cassini's γ
  − 1 = (2.1 ± 2.3)·10⁻⁵ (Bertotti, Iess and Tortora 2003), mass in g₀₀ 4·10⁴σ off and Nordström's scalar 9·10⁴σ (TNS).
  One hemisphere at a time, density (1 + |s|²)^(−3/2), a ball gives M/D² exactly on the pole and two single vantages
  added make the whole sphere; a thing crossing at speed v, light's being 1, couples as (2M/r)(1 + v²), and light's
  doubling is 1 + s² at s = 1 (SHF). Newton's shell theorems come from a chord's equal angles, only the inside one
  shorter (CLM). A lens goes by the column, the plane's shell theorem one dimension down (LNS); a ball's light and pull
  are alike outside at every distance, a cube's not (COS, LGS); the pull at height z + y is the pull at z continued up
  by y (CRC); a moving mass's pull points at its present place where arriving paint points at the retarded one (MVM);
  the pull of a source that speeds up at a rate g points (7/2)·g·T² ahead of where its light points from, T the light's
  time, as Einstein, Infeld and Hoffmann's equation has it (ACC); and a point lens's mass, times 1 + z of its redshift
  z, comes from its two images' delay and brightness ratio, with no distance (LDL). The moving lens bends as (4M/b)(1 −
  v_z)/√(1 − v²) (QFC).
- *The first nonlinear order.* GR's source gives the post-Newtonian β = 1 and Mercury's 42.98″ a century, 0.5σ from the
  ephemerides' β − 1 = (−4.1 ± 7.8)·10⁻⁵, where field energy read as mass gives β = −1/4, 16,000σ off (PRH; Gupta 1954,
  Deser 1970). The Einstein–Infeld–Hoffmann acceleration comes out exactly and the double pulsar's periastron advance at
  16.918 ± 0.039° a year against 16.899323(13) measured, 0.49σ; without the momentum paint it is 5.65 (865σ off),
  without the delay's term, which belongs to the harmonic coordinates used, 17.62 (17.8σ off) (TWB; Kidder 1995; Kramer
  et al. 2021). Both used the whole-sphere Green's function; the same orders come out of two pivots' reads in slopes,
  β = 1 and 42.980577″ with no π in the result, each pivot's π/4 cancelling in the sum (PSL), and TWB's paints by two
  pivots to 10⁻⁴⁰, the double pulsar again at +0.49σ (TWP): two routes, one answer (R1651). Radiation by the read route
  gives Peters and Mathews' f(e) exactly, B1913+16 at 0.99829 of it (−1.0σ) and the double pulsar at 0.999977 (−0.4σ)
  (GWR). Both roads stop where the tensor and the second-order source are put in rather than derived, short of strong
  fields.
- *Bookkeeping and measured ground.* Overlapping Cauchys pulled apart, each a point m + iγ as a standpoint is: how
  closely two given shares can be told hangs on their half-plane distance alone where the noise is the paint's own
  count, and with the same noise in every channel pairs at one distance were 20% to 29% apart (SEP); a row of stations'
  twin x/sin x (ACS); marks one step apart pass for a continuum once their ripple, about 2e^(−2πA) either way for a
  thumb of A steps, is too small to be told (CDW). Tunnels from gravity: Březno's depths 18.9 ± 2.3 m and 13.6 ± 1.8 m
  against 16.25 and 17.25 m, the values seen before the predictions were written (FCL run 11); 1.64 ± 0.39 m against 2.0
  m by Stray et al.'s gravity gradiometer (FCL runs 13 and 14); the mass line −3,778 ± 1,434 kg/m against −7,454 for a
  tunnel with no wall, killed at 2.6σ, or 2.1σ where the depth moves with it, and within half an error of the authors'
  whole site model's −4,377 (DEN); the curve's total, divided by the share the survey keeps at the built depth, gives
  the missing mass, 71 and 61 t/m, where the clay's density as logged makes 61 to 68 and as found in two laboratories 70
  to 97 (OCD). A neighbour moves a curve's width as it moves its height, so neither the depth nor the mass is one body's
  until the others are taken out (R1920). Gauss's total with no π, whether a mass lies inside a closed surface told by
  half-slope pairs joined by multiplying (Van Oosterom and Strackee 1983), to 5.6·10⁻¹⁵; it is a sum over the surface,
  and not the one the pull at a place is, over the directions there (GSH; R1917). A smear and a row of N like rods seen
  end on part at a K in proportion to N, 4.807·N for the layout tried first and from 2.5·N to 38·N over six, each
  foretold within 0.4%. It is where |x/sinh x − 1| = 1 for the complex number x = (K/N)·ℓ·u/2, with ℓ the row's length
  and u the rate, at the row's slower end, of ln q along it, q the factor by which the error falls with each place more.
  These are the first numbers here worked out ahead rather than recovered, and they come from the classical pull (§16);
  the closed form was not found in a snippet-depth search (ACT; Trefethen and Weideman 2014). S2 about Sgr A\* gives 8.6
  kpc, within 4% of the published distance, and 4.6·10⁶ suns, within 4% of what the published S2 orbit implies there and
  8% above the 4.28·10⁶ published from all the stars, the period in the observer's years from the kept reads alone (KPL;
  Gillessen et al. 2017).

*Two vantages, checked.* A ball lying across the plane between two opposite vantages gives each of them half its pull,
with sideways parts that cancel, and the two halves add to Newton's M/D² (SHF, to 10⁻¹⁶). Which way the two face makes
no difference to the sum, the weight per direction being the same in every direction. No length is declared by taking
them together, so this is not yet the dual vantage, which declares that the 1 is a length (R1766).

**When faces cancel.** The aggregation law, named where it is used (R1624): the paint along each direction, P(u) = ∫ρ dr
(or ∫T_μν dr), ρ the paint in each volume, and the pull Σᵢ ∫ w(nᵢ·u) P(u) u dΩ, faceless when W(u) = Σᵢ w(nᵢ·u) is
constant; then ∫ P(u) u dΩ = ∫ ρ (x − p)/|x − p|³ dV, mass giving Newton and energy and momentum linearized GR. A sum of
contributions is never a write.

By Funk–Hecke, W cancels iff Σᵢ Y_ℓ(nᵢ) = 0 for every ℓ ≥ 1 with a nonzero coefficient: the spin-j face ((1 + x)/2)^(2j)
cancels exactly on a spherical 2j-design (Delsarte, Goethals and Seidel 1977), spin ½ on any set whose directions add to
nought, spin 1 on four directions at the least, the tetrahedron's, spin 2 on twelve, the icosahedron's, spin 3 on none
of the regular solids; Lambert's max(0, x) never cancels on a finite set (spread 0.34, 0.16, 0.091 on the tetrahedron,
icosahedron, dodecahedron) (QFC, RAD; the three-case statement assembled, not found).

Measured: a spin face carrying the pull is excluded by 19 to 21 orders of magnitude (Heckel et al. 2008; Venema et al.
1992), and the random residue per thing is under 0.14 (MICROSCOPE), the prediction of under 0.1 killed (FRS).

The face-sum is a decomposition consistent with gravity, not shown to be its make-up: things are writes, and how they
aggregate is not known, no mechanism proposed (R1671, R1679). A search on 10 December found the coherent monopole and
cancelling dipole said of spin (Wen, Xiao and Yan 2026) but not the pull's lack of orientation as the exact sum of
faced parts' orientations; four searches are not a survey.

**What a pull does** (R1749; `plans/pull.md`, `runs/pull/check.py`). Two bodies pass and bend each other's paths. What
one gains the other loses, motion and energy both, and seen moving along with the pair each has only been turned; so the
pull puts in nothing. A stone thrown up slows, and what its speed no longer holds its height does. How far the path
bends is a ratio, the slope of half the bend, GM/(b v²) (physics §6.6): straight on at home, a right angle at the
corner, straight back, as a head-on kick is, at the horizon; and one bend after another adds by tangent addition.

Along the line of its own push the motion is turned over, and across it kept, as in a glancing kick; that is so of any
change that keeps the speed, whatever caused it. The amount turned over can be as small as you like, and so can a
graze's, so the jump is not contact's. It is head on's: a stone thrown straight up comes back, with one crossing, or is
gone, with none. The directions before and after hold the ratio and not the times round, which a pull steep enough close
in can make several.

An orbit gives back all the motion it passed on, and what is left changed is the times round, by one. That motion and
energy are kept is put in, and why there is a pull is not said. A pull takes time to arrive, so something between must
hold the motion meanwhile, classically the field; that is not worked here. The mechanics is classical, and no number
is new (R1698).

**Neighbouring cases** (physics §6.5–6.8). Rutherford scattering by the half-slope, s·b = d/2 from Hamilton's hodograph
and the exchange, within the Geiger–Marsden counts (gold 0.89 to 1.28, silver at 15° killing the ±50% band; RUT); flybys
four of five within 0.13%, Galileo off by 0.62%. A drone's attitude agrees with the exponential to 8.9·10⁻⁵ rad at worst
in the Cayley chart and to 1.4·10⁻¹¹ in the modified Rodrigues one, against gyro errors of 10⁻² to 10⁻¹ rad, no root or
trig call a step, gimbal lock being the angle chart's and not the turn's (DRN). The rapidity plateau on the detector's
chord fits the boost's law with log residual 0.028 to 0.047 against 0.43 for the turn's, the pPb frame 104/41 (RAP).

## 14. The engines

This section holds the pool engine (its contacts, its arithmetic, its one top, and its match against a referee), a
flight, the swarm engine, and what an engine keeps.

**The pool engine is the single vantage in code** (R1604). A collision sorts in four steps. Before contact there are
only reads, with no push written between them, so this does not sort as the cycle does: from the first ball the second
is read as b = r₂/d, and a = r₁/d is told; the product r₁·r₂/d² is shared, the ratio b/a = r₂/r₁ is the sizes, and they
touch where the sum a + b = 1, equal balls at the corner; all three are unmoved by scaling. The last read before the
push is the one at a + b = 1. The push's direction is a read; its share a read only under a carried premise, one
material, the mass ratio (b/a)³. Restitution, cloth grip, gravity and speeds are numbers put in, amounts and ratios of
amounts; the write is the push that leaves each ball its new motion, not the numbers it is worked from (R1421).

When, for all balls at once, is the dual vantage's: the world frame, and which event comes first over the whole table.
"Where and which way is read, how much is written, and when is the double vantage's." The engine goes from event to
event: between two of them each ball's path on a level cloth is known whole, and two balls meet at a root of a quartic;
on a slope a ball goes by pieces of steady pull, since where two such paths meet is the root of no polynomial. Steps of
a shared tick are left for crowds of more than 40 balls and for a few games' own rules, and while two balls are held
together the shot goes by pieces of a set length, a step put in (*The Pool Engine*, `papers/pool-engine.md`, §8). Every
contact sits on a + b = 1 to 2·10⁻¹⁶ (POL runs 1 and 9).

Contact is the chord's sum, not the arc's squares (R1325): the two agree at the quadrant's ends and part at the
corner, (½, ½) against (1/√2, 1/√2); the sum joins two parties' readings, stays a sum in every dimension, and needs no
root. In space whether two balls touch is one sum on one line; where the contact points takes legs, one slope in the
plane and two in space; an engine holding positions compares d² with (r₁ + r₂)², the frame's (R1326).

**Inside the contact** (R1748; `runs/kick/check.py`). Take two balls head on, nothing lost. The pair keeps its total
motion, and the rate at which they close keeps its size and changes its sign; that is the whole change, and the same
kick again undoes it. The kick's size is not made by it: each ball changes by twice the closing rate times the
*other's* share of the mass.

While they touch, the rate of pressing and how far they are pressed are a and b, a thing's rate and the thing (R1692).
Their ratio b/a starts at home, with nothing pressed; runs out to the horizon at the deepest press, where the rate is
nought; and comes back in from the other side to home. The ratio is as it was, and what changed is the times round, by
one. It is one for any push that only pushes back and loses nothing, since the rate can only fall and so passes nought
once. A ball rolled at a soft lump comes back, with one crossing, or goes over, with none; stopping exactly on top is
the tie (R1715).

Put a wall behind the light ball and two kicks, ball then wall, make a turn by the handover of √(m/M); the kicks
counted until they stop are 3, 31, 314, 3141 as the heavy ball is 1, 100, 10,000 and 1,000,000 times the light one,
π's digits by crossings alone (Galperin 2003, a reproduction).

In a glancing hit this is said of the part along the line of centres. The mechanics is classical, and contact as one
time round was not found stated, on a thin search.

**What the other ball holds** (`plans/kick-keeper.md`). A kick keeps by the step of §5, once. Take the line of
approach as home, and let m be the slope of the push, the line of centres at contact. In the pair's own frame, nothing
lost and no spin, each ball leaves on the line m ⊕ m, which is the handover, and what each gained lies along m (4,000
kicks, any two masses, exact in fractions).

The pushes m and −1/m, one on each side of the corner, give the same leaving line. They differ in which way along it the
ball goes: back when |m| < 1, on when it is past the corner. So the leaving line, taken as a ratio, does not keep
whether the ball came back or went on, and the slope of the other ball's gain holds it, as the side of the corner it is
on. A ball that was at rest leaves along m itself.

Contact is not needed: whatever keeps a thing's speed gives it a gain whose line, added to itself, is its new line, so
a pull does the same (§13), and so does light off a mirror.

The fit is not whole. The ball's own motion still has the bit, and only its line taken as a ratio lacks it; the other's
gain holds all of m and not the side alone, and shows it only if how that ball stood before is known; and the leaving
line is m ⊕ m in the pair's own frame only. Where the closing rate comes back at a part e of itself, back and on part at
|m| = √e and not at the corner.

Nor does a row of kicks repeat the step. A ball on the line s, pushed along n off something heavy, leaves on (n ⊕ n) ⊖
s: the push is doubled and not what the last act left. The stretching known in such rows comes of the flights between
and the roundness of what is struck, by lengths, which are the play's (Sinai 1970). The mechanics is classical, the
slope across two equal sides halving the angle between them; no new number (R1698).

**The cut shot on the chord.** The engine holds a direction as a pair, along and across, with along² + across² = 1
(R1604); squared, a = along² and b = across², it lies on the chord, and along and across are anchored, an axis and the
axis across it (R1689).

A cut shot reads it off. Between two equal balls with no spin and nothing lost, the cue ball comes in as the pair (√a,
√b) about the line of centres; the object ball leaves along it with speed √a and the cue ball across it with √b, at
right angles, sharing the energy as a and b (classically the 90° rule; in the engine near it, since E_BALL < 1). A
full hit is all a, the cue ball stopping; a graze is all b; and the energy is shared equally at the corner, a cut of
slope 1, 45° (a half-ball hit is a 30° cut, 3/4 to 1/4). The engine's own cut slope, across over along, is √(b/a).

The split of speed on a full hit, (1 + e)/2 to the object ball and (1 − e)/2 kept by the cue ball, also sums to 1, but
that 1 is a total kept between two balls: buckets. On three pages, `relation-space.html`, `k-capacity.html` and
`k-chord.html`, the cut is drawn as a spoke from the turn's centre to the energy's chord, and so is each edge of the K
places. No new number (R1698).

**Audited** (ENG). Every arithmetic call counted over 60 shots: contact, push direction and mass ratio use no angle and
no trig function; trig entered once a shot, the aim turned to a direction, 12 or 13 calls whatever the shot did. The
dual vantage sat in the integrator and in two jobs not predicted, the stop and the order of pairs; both come off: with
no pass over all balls the original to the bit on 60 of 60 shots, and with every pair resolved together from the tick's
start, independent of numbering, 60 of 60 within 10⁻⁹ and all 15 challenges solved, parting only where contacts chain
within one tick. Five predictions were killed. Since PSV the aim and the white's leaving direction are held as pairs,
divided once: zero trig calls against 13 a shot, an angle only where a writer writes one, the 15 reference shots solved
as before and the break moved by 7·10⁻¹¹ of a table.

**On slopes, and the bridge across its aims** (PEB, runs 1 to 5). With the aim and the cue's tilt held as half-slopes
and the cut kept as its sine, every shot plays as the angle path does, to 10⁻¹², with no trig call. Held as one shot
across every aim, a fixed tick rounds every event to a whole step (26 jumps in one piece of a single cut); with the
tick replaced by events, each the least root ahead in closed-form motion, the old program converges to the new at
first order (×3.6 and ×4.2 for each ×4), the same outcome on 36 of 36 shots: "the fixed tick was the dual vantage's
clock".

The table's own edges are of two kinds, contact order changing (rest places linear in the distance to the edge) and a
graze (√distance on the side where the contact happens, the cut's own √(1 − f²)). On three maps, a cut, two rails and
the break, 107 of 284 pieces were held by the bridge, where 90% was foretold (run 4). With the clipped rules made
events, and the break left out, 160 of 184 were, most by 6 leaves (run 5); of the 24 left, 5 hide a jump the map missed
and 19 converge slowly, cause not found. Killed: P2, P3 and P4; runs 2 and 3's maps; run 4's Q3 above, its two clauses
on grazes (Q3a, Q3b) and Q4, that a piece costs more leaves with each contact; run 5's S2, at 87% against 90%, and the
root's clause of its S3.

**One top** (R1449; PEX, PTA, MJA). The engine's constants are each stated in terms of the one above, a/b · b/c = a/c,
one amount at the top: every number a ratio of the ball's radius R or the table's pull G, the tick a share of √(R/G).
Han's cushion in s = h/R − 1 and √(1 − s²), squirt as a slope, cloth tilt as a share of G and pockets in R came in
with no new top. Scaling the top by 4 plays the game the same bit for bit, 35 shots of 35; with the tick left in
seconds, none (`__trick.scaleTest(4, __trick.refShots())`).

Two conventional engines passed only after hidden amounts were named and scaled by hand: pooltool three, MuJoCo its
soft contact's stiffness and width.

The collapse is not everywhere (a screw thread's pitch against diameter is a table of amounts, ISO 261; MOD), partly
imposed (the world does not scale: Galileo's square and cube), and makes nothing more correct. Buckingham's π groups
(1914) are the same collapse with one base unit; about two dozen pure numbers of physics (the fine-structure constant,
the proton–electron mass ratio) are levels that do not collapse, as atoms keep their size. In slopes and shares a
system's tower shows; in angles, each term through a transcendental, it must be dug out. A reading.

**Two engines, one push** (TTC; `ttc.html`). The pool engine against a referee of the dual vantage on the tilt table:
on 2.04 million collisions the bound 10⁻¹² + 64ε/g² held, the largest error a third of it (run 1's bare 10⁻¹² killed by
1,068 misses, 993 of them grazing); games identical on 48 to 99 of 100 boards a level, times to clear within 4%, cost a
tick 0.96 to 1.07. The one need: a mass not following its size parts from the textbook by exactly 2/1.343 until carried
in. It does not show the single vantage is the better engine.

**A flight, many writes** (CNB). In a vacuum every shape number is a fraction of the launch slope s: range share 2s/(1 +
s²), the same at s and 1/s and greatest at the corner; the apex at half range, at slope s/2 from the cannon; the landing
at −s; g only writes how far and how long. With air the shape depends only on one more number, v₀²/(gL), v₀ the speed at
the launch and L the drag length: any (v₀, g, L) that share it fly one shape to 10⁻¹¹, the best slope falls below the
corner, and the flat shot of each pair carries farther.

A real flight has many writers (gravity, air, wind with height, spin, the surface), each adding a ratio, and the path
alone cannot tell which did what. Pool is the clean case, little written between contacts; a flight the opposite.
Checked one write at a time (CNB runs 1 and 2, exact).

**The swarm engine** (VSK; `swarm-engine.js`). Vicsek et al.'s flock (1995): N points at one speed, each taking the mean
heading of those within r plus a turn within η/2. The mean heading is the neighbours' pairs added and divided once by
the length; the noise is a turn (p, q) by tangent addition, drawn even in the sector by rejection against the bound
pair, the writer's, so that evenness in angle is the model's declared law, not the stage's. One step agrees to
3.3·10⁻¹⁶; the order parameter against noise and density within the seeds' scatter at 16 seeds; zero trig in 3.65·10⁹
particle-steps against the angle route's 3 a particle-step. The critical exponents were reproduced on neither route (the
order's, 0.16 to 0.20 against 0.45 ± 0.07): the fit's failure, not the vantage's, and not counted against either
(Grégoire and Chaté 2004 contest continuity). Checked by `runs/vsk/engine-check.mjs` against `vicsek.py`.

**Laws and memory.** The engines keep a law, not a history. Tangent addition, w(s)·w(1/s) = −1 for the turn's writing
w(s) = (1 + is)/(1 − is) (§7), and Euler's formula hold for every pair of steps at once: what steps do is a law,
given; which steps were taken is a history, and only history needs keeping. A law leaves an empty place (n, or s) that
a write fills (which place) or a count (how many, so far); it shortens a chain of writes to its least, and the least
is one counted step, never zero: "the law gives the expression; one write fills its empty place". A law is a synthesis
across reads (R1332) and is held where it is stated.

What is kept is a count laid over writes, held only in things: a number with nothing holding it is nowhere in the
world. The geometry keeps no memory and no unit; a count keeps memory and no unit; a write both.

Of 125 laws the series states, 23 are chains (the middle denominators cancel) and 10 shared sums, against three quarters
predicted: the prediction killed, and chains and shared sums are how laws look that relate reads to each other, not
every law (LWS). Of the same 125, 82 carry π or e; by a rule written first (restatable in slopes and shares, fractions
and roots only, exact to 10⁻³⁰), 33 are notation, three of them since HLX: 10 of 11 projections and identities, 20 of 34
chart laws, 3 of 4 laws of loops, none of 32 limits, and not the one of Kepler's, a whole turn; π or e is content only
where a limit is taken, where a chart or total is what the law states, or in a whole turn as a period (PIE, NTN, HLX).
Across eight further lists from Wikipedia, classed blind, exact restatement held for 335 of 358 of the chart cases, and
the edge between a direction and an amount of turn never settled (DVB to DVJ).

## 15. The cycle, measured

The runs here put the cycle to work, in five groups: when a write lands and what it takes (TCK, ZNO, DCH, QND, ERA, HND,
SFT); what a pass holds and forgets (OBP); what a cycle keeps of a turn or a stream (KSC, SWN, SWB, and the beam's
loops), how deep it settles on one (MBY, MBM, NTS, BYT), and where the cycle goes on one (KSW, LBR, TRV); streams and
catalogues read by address, pairs and votes; and the cycle on whole numbers (GPD to EUC). Each long passage gives its
result first.

Two kinds of run are here, and "write" is said of both. In ZNO's measured plays, DCH, QND, ERA, HND and SFT something in
the world keeps what a meeting left, so a write is one by §4's wording (R1746). Where a list or a stream already
recorded, or one made up, is put through the cycle, as in OBP, KSC, SWN, MBM, NTS, BYT, SWB, KSW, LBR, TRV, PBY and the
beam's loops, what is called a write is bookkeeping about the data: the mathematics of what a write would have to keep.

One thing is said here for all of them: no data settle the stage (R1695). Where slots are even in the writer's turn,
as in QND, HND and SFT, that is the play's layout, and bears on nothing of the Cauchy's.

**The world-of-cycles hypothesis** (R1320, R1745; Tom: "This is read write cycle is very elegant, so much so that it
might be engine of reality. Just a hypothesis."). What happens in the world is reads and writes in turn: a read presents
a relation space whole, a write is what it leaves, the next read is of the writes accumulated, and continuous laws are
the cycle at its limit (R807, R1239). It is a separate hypothesis and not the paper's thesis: the read, the stage and
the one cycle of §5 stand without it. Nor is it a result. It fails where a write has no read behind it (R1319); a
nucleus decaying is the open case (R1435). It stands as it was worded (R1966), and loses gravity as a case: motion under
a pull is no case of the cycle, since its write adds an amount and keeps no place, so gravity, the continuous law it was
first said of, does not speak for it.

**The tick's bound** (TCK). The cycle has no tick (§4; R1877), so this is a limit on any that a law of motion might be
given. A finite tick h turns the periapsis by C(e)·(2πh/P)² an orbit, backward, P the period and e the eccentricity
(C = −1.81 at Mercury's, −3.95 at ½), so, at one error, Mercury puts any tick under 3·10⁻⁷ of its orbit (2.4 s) and the
double pulsar under 0.05 s. Reads from the retarded place are excluded, and on the binary pulsars the aimed read fails
too. With it the period would lengthen by π(4μ/M)(v/c)³ of itself an orbit, μ the reduced mass, M the whole mass and v
the speed of one body past the other, 1.2·10⁸ times what the double pulsar allows. Of the reads tried only the present
one, Newton's, adds nothing there. By itself it does not pass either, since it gives the orbit no decay, and the
pulsar's is measured to one part in 16,000; general relativity's late field gives that decay (physics §13.4; R1503,
R1506). One shared tick is the dual vantage's (ENG, PEB); late reads at the speed of light add 4π(μ/M)(v/c) of itself to
the angular momentum an orbit, and aimed reads add to it at third order only (RWC runs 3 and 4; Laplace 1805; in general
relativity aberration is cancelled by velocity terms, Carlip 2000); a clock per pair keeps momentum exactly. Open: a
first read, whether the limit is reached.

**The hypothesis's neighbours** (checked on 24 December 2026, `plans/references-check.md`). The nearest is Whitehead's
*Process and Reality* (1929): "The many become one, and are increased by one" (p. 32), each new thing the togetherness
of the many it finds and one more among the many it leaves. Older: Heraclitus's fire, "with measures of it kindling, and
measures going out"; Leibniz's monads (1714), each state a consequence of the one before and each a mirror of the whole,
but with no windows, so nothing one does is left for another to meet, as a write is; Peirce (1891), the laws of nature
as habits that grew. The world as a computation: Zuse (1969), Fredkin (1990), Wolfram (2002, 2020). In physics: Wheeler,
putting Bohr's point in a sentence, "No elementary phenomenon is a phenomenon until it is a registered (observed)
phenomenon" (1983); Rovelli (1996), a thing's state only relative to another, any thing able to be the observer; causal
sets (Bombelli, Lee, Meyer and Sorkin 1987), "geometry = order + number" in Sorkin's later words (2003). What the series
adds is the sort by a test, and the classical result wherever the cycle can be computed (R1229); unlike Rovelli's, no
thing here reads (R1679).

**The tick on a write that keeps** (ZNO). Two kinds of write have two limits. A write that adds an amount goes to a
continuous law as the tick shrinks. A write that keeps a slot goes to nothing happening at all, and at any tick what it
gives is a rate the tick sets. Nothing measured finds a tick.

TCK's write adds an amount, a kick; the write of §5 keeps a slot (R1664). The two go to different limits as the tick
shrinks, so a continuous law is the limit of the first and not of the second, and only the second is §5's cycle
(R1966).

**The smallest cases,** exactly. The stepping that reads a height and adds to its rate (the leapfrog on x″ = −x) keeps
x²(1 − h²/4) + v² at every tick h (a time here, TCK's letter) and its error falls by 4 a halving, the continuous turn
at the limit; a turning pair composed 1,024 times with no write loses 0.7081 of home, the writer's cos² to 10⁻⁴¹, and
with home kept at Born's weight 1/(1 + s²) every tick it loses 9.8·10⁻⁴, the loss halving with the tick: at the limit
nothing happens (the quantum Zeno effect; Misra and Sudarshan 1977).

**A decay.** On the hypothesis's open case, a decay, a keeping cycle at tick h reads the rate −ln P(h)/h off the play,
P the play's survival when untouched. That rate is the same at every tick only when P is exponential (Cauchy's
functional equation), which a Cauchy map in energy gives (by quadrature to 10⁻³⁸ at ticks from 10⁻³ to 30 lifetimes, in
run 2; run 1's quadrature failed at the shortest tick and is recorded killed) and no map with a least energy can (Paley
and Wiener 1934; Khalfin 1957). The map is paint, the play's (R1695).

**Three regimes.** Given a threshold, from which it rises as E^p, and a cutoff Λ, the same map has three regimes: at
short ticks the rate is h·ΔE², ΔE the spread (0.9999 of it at h = 0.01/Λ); then a plateau, Γ − ln|Z|²/h, Z the pole's
residue (within 0.2% at 1 to 10 lifetimes where the line stands 100 of its widths or more above the threshold, and 2% to
13% off where it stands 10); and past a crossover t_L, 25 to 55 lifetimes on the four sets tried (p = ½ at 10, 100 and
1,000 widths, and p = 3/2 at 100), a power law t^(−2(p+1)). To 1% the tick does not matter only on a window, from
100·|ln|Z|²| lifetimes (3.5, 0.35 and 0.035 with the line 10, 100 and 1,000 widths above the threshold) to a few
lifetimes short of t_L, wider as the threshold recedes. Two predictions were killed there: ln|Z|² is negative at p =
3/2, where the cycle hastens the decay at every tick up to the crossover, by 4.75 times at its worst (the anti-Zeno
effect; Kofman and Kurizki 2000); and the window's top lies 3.3 to 5.9 lifetimes under t_L, not within 3, the pole and
the background beating.

**The least tick for a bit.** In the least tick that can write a certain bit, the phase of the state written on, at its
mean energy above its lowest, goes a quarter turn: the stage's total, from home to the horizon, the corner at half of it
(Margolus and Levitin 1998; held on 1,000 spectra). The tick in its unit is the run's (`plans/zno-plan.md`).

**An ion that kept its contrast.** On measurements: one pair of a ¹⁷¹Yb⁺ ion's states kept a Ramsey contrast of 0.816
after 960 s (Wang et al. 2021, the points recovered from the figure's drawing), so keeping writes land on that pair no
oftener than once in 4,715 s, 9·10⁴ times the 0.05 s ceiling on the adding tick: one tick for both kinds of write is
excluded, which the hypothesis does not ask for.

**The tick turned by hand.** And where the tick was turned by hand (Fischer, Gutiérrez-Medina and Raizen 2001: sodium
atoms tunnelling out of an accelerated standing wave, the decay interrupted every 1 or 5 μs), the formula P_free(h)ⁿ,
from the paper's own uninterrupted curve with nothing fitted, has the side right in every series whose interruption the
paper counts complete, slower at 1 μs and faster at 5 μs, and the size within 9% at 1 μs; the 5 μs series fall short of
it by a share that grows with the ticks, 28% after four and up to 56%, outside the 15% band: killed. The plan's rule
for the side, the rate at the tick against the late rate, was killed as well: late, the curve is |Z|²·e^(−Γt), and |Z|²
is under 1 there.

**What follows.** So a keeping cycle on a continuous stream gives no continuous law at any tick; it gives a rate set by
the tick, and the exponential is the stream whose rate no tick changes. The tick costs ln|Z|² a tick on the plateau and
everything at the limit. Nothing here finds a tick, or says whether a decay is written (R1435 stays open). Every piece
is classical, a reproduction (R1598) with four clauses killed; the reading, two kinds of write with two limits, is ours
and was not searched for.

**When a write lands, and how much of one** (DCH). A write lands at a meeting, and no tick is needed to say when; it is
mostly a part of one: its size is set by how far the third party met is turned. On measured atoms and molecules the
contrast is lost by the count of meetings, and the loss starts level. Three predictions were killed, on the apparatus
and not on the meeting.

ZNO found no tick, and a pair that turned about 10¹³ times with at most a fifth of a keeping write landed: a pair's own
turning does not write. The hypothesis says what does, a write records a read (R1319), and physics has measured it as
decoherence: a pair (one thing on two paths) is met by a third party, which leaves in one of two states by the path it
met. Those two states are anchored and turned, a and b themselves (R1693): a is their overlap, s = b/a. With the third
party not looked at, the pair's contrast is multiplied by a = 1/√(1 + s²), and a² is the density at that slope, Born's
weight (R1558); what the third party alone can tell of the path is b, so the contrast and the knowledge lie on the arc
(Englert 1996); meetings compose as products.

**The arithmetic.** Exactly, in fractions at twelve Pythagorean slopes and on the joint state built to ten meetings: for
the pair, a meeting of overlap a is a whole write landing with chance 1 − a; at the corner 0.7071 of the contrast is
kept and the record of the best K = 2 read of the third party holds 0.3991 bits (Helstrom 1976); at home both go by s²,
1/ln 2 = 1.4427 bits for each unit of contrast lost; and the record's bits do not add (64 meetings at s = 1/8 hold 0.520
bits, not 0.712).

**A photon's kick.** For a photon scattered the overlap is the characteristic function of its kick at the paths'
separation (Stern, Aharonov and Imry 1990), g(x) = (3/2)[sin x/x + cos x/x² − sin x/x³] for the dipole's pattern, x the
separation in the photon's unit. So the one event is both of ZNO's writes: an amount added to the thing, and a slot
kept, in part, on its two paths (10⁶ seeded kicks: the mean turned relation is e^(ix)g(x) within 1.2 standard errors,
the kick's variance (2/5)k₀²). A kick with a variance starts level, 1 − x²/5; Cauchy kicks would give e^(−γd), the
first power, and are the one case where n kicks at d equal one at nd.

**Atoms scattering photons.** On measurements, the points recovered from the e-prints' figure files, which are
drawings: sodium atoms scattering photons in an interferometer (Kokorowski et al. 2001) lose contrast as exp(−½κ′²d²)
with κ′ within 5.6% of the value worked from the paper's stated photon numbers, nothing fitted, and the power of d
fitted to the points is 1.89 ± 0.10 and 1.99 ± 0.11: the level start, not the first power. The single photon's curve in
the file touches zero at d/λ = 0.4369 (g's first zero is 0.4367). With about one photon scattered, the contrast far
apart settles at 0.289, the share that met none. A whole write for every photon misses the points nearer than 0.3λ by
0.32 to 0.47 in contrast, where the partial write, one number fitted a series, is within 0.02 to 0.03.

**Molecules in a gas.** C₇₀ molecules in methane (Hornberger et al. 2003) lose visibility as the chance of no
collision, a line in ln V against pressure over 2.9 mean collisions, at p₀ = 0.810·10⁻⁶ mbar, 15% under the paper's
formula as worked here.

**What was killed.** Three predictions were killed, each on a size the plan set for the apparatus and not for the
meeting. The contrast against photon number at d/λ = 0.06 falls below the plan's envelope past seven photons (5 of 8
points inside): the plan's form for the detector's acceptance flattens too much there. The photon numbers' spread
fitted on the few-photon series is σ_n²/n̄ = 0.12 to 0.73, narrower than Poisson's and under the plan's band at two
series of four, and one series scatters past its allowance (19 of 26 points). And the decoherence pressures of nine
gases are 0.50 to 0.86 of the bare formula's, 6 of 9 within 30%, the paper's own plotted theory standing at 0.80 to
0.85 of it. The ratios of the rates for each photon between separations held (4.05 and 7.26).

**In part, or now and then** (R1750; `runs/record-in-part/check.py`). On the pair alone a meeting of overlap a cannot be
told from a whole write landing with chance 1 − a. On the pair and the third party both it can. Whole writes by chance f
leave a contrast of at most 1 − f and tell the way at most f, so a + b ≤ 1, the chord; a write in part has a² + b² = 1,
the arc, where a + b reaches √2 at the corner (R1618's two ways for parts to stand, end to end and square). The points
of Schwindt, Kwiat and Englert (1999), as ERA read them from the figure, pass 1 by more than 0.03 at six settings of
seven and reach 1.397. So the part is a part each time. The chord comes back in the reading: a read–write pair on the
third party that is never wrong, and sometimes gives no answer, gives one with chance 1 − a exactly (Ivanovic 1987;
Dieks and Peres 1988), so a record can be read all or nothing and is not kept so. After the meeting the two are left
equally mixed, each alone short of the same amount, and together short of nothing (741 slopes, exact). A thousand
meetings at a = 99/101 leave 2·10⁻⁹ of the contrast, never nought (Zurek's many holders of one record, 2003). Quantum
mechanics is put in, the seven points are one experiment's, and the chord against the arc as the test was looked for in
two searches and not found, which is thin.

**What follows.** So on these measurements a write lands at a meeting, by the count of meetings, and no tick is needed
to say when; its size is 1 − a, a share set by the slope at which the third party is left; and it starts level because
the kick has a variance. ZNO's ion, read so, had at most 0.204 of a whole write's worth land in 960 s, over every
meeting in that time. Every piece is decoherence theory (Joos and Zeh 1985; Zurek 1991), a reproduction (R1598) with
three predictions killed. Nothing here says whether a record never read is a write (Chapman et al. 1995 regained the
contrast by selecting on the photon). By the wording of §4 it is one, kept in the world whether or not anyone reads it
(R1746); that is the wording's doing and not a measurement's. The reading is ours and was not searched for.

**One write by many reads** (QND). A write of one slot in eight was synthesized from 110 read–write pairs, each telling
0.176 bits of the slot and each write moving the pivot, and it came out as the arithmetic says with nothing fitted.
Nothing was killed.

DCH measured what a pair loses at a meeting and never which slot was kept. §5 says a write of K slots can be held whole
or synthesized from reads at K = 2, and a measured play does the second (Guerlin et al. 2007). A field of a few photons
stands in one of eight slots. Atoms cross it one at a time; each leaves at a half-slope s from a pivot, set by the
slot, and is read at K = 2 with the density 1/(1 + s²) as its chance.

**The arithmetic.** Exactly: two slots at half-slopes s and t from the pivot give records of overlap (1 + |s||t|)/√((1 +
s²)(1 + t²)), the overlap a of the two slopes' sizes subtracted by tangent addition. So what is kept holds a slope's
size from its pivot and not its side: a slot and its mirror image in the pivot are not told apart, and with one pivot
the eight slots are five classes however many reads (2.25 of log₂ 5 = 2.32 bits at 64 reads). The play moves the pivot
(R1665); four pivots an eighth of a turn apart tell every two slots apart, neighbours at the pair's own overlap. No kept
place tells two slots apart at less than their own overlap (Fuchs and Caves 1995): the loss DCH measured and the
record's gain are two sides of one meeting, and the gain is never the faster.

**What one read–write pair tells.** One such pair tells 0.45 bits of the slot at full contrast and c²/(4 ln 2) at small
contrast c, the level start again; bits do not add (a cycle of four holds 1.40, not 1.80); and the chance that the kept
slot is wrong falls, late, by the neighbours' overlap a read (its logarithm by 0.0834 a read against the overlap's
0.0792, at full contrast). From a flat start, 100,000 simulated sequences keep each slot as often as the paint weights
it, within 1.9 standard errors.

**The field measured.** On the measurement, at the paper's stated numbers (contrast 0.674, a photon's turn 0.233π, four
pivots in random order, 110 atoms in 0.0256 s, the cavity's time 0.130 s, a mean of 3.82 photons, 2,000 sequences) and
with nothing fitted: the eight peaks of the paper's histogram, read from its picture, are 0.043, 0.089, 0.142, 0.158,
0.145, 0.098, 0.058, 0.032 against simulated 0.036, 0.089, 0.149, 0.163, 0.142, 0.100, 0.057, 0.032, all eight inside
the band for 2,000 sequences; the share of sequences that settle is 0.769 against the paper's 0.77; and the kept slots
follow the paint as it stood at the middle of the reading (a mean of 3.46 against 3.82·e^(−T/2T_c) = 3.461, not blind,
and the paper's own account). In the simulation the number of photons changed by itself, by one lost or gained, in half
the sequences while it was read.

**What the write cost.** A read–write pair there tells 0.176 bits of the slot, so 3 bits need at least 18 reads and the
play used 110; the record holds 1.14 bits at 10 reads and 2.74 at 110. The reads a write costs were tested only weakly
(the paper's "after ~50 atoms" of two sequences against a simulated median of 49). Two predictions could not be tested:
the paper draws the same slot read again and the stream's own steps down, and states no number for either.

**The route not taken.** The paper names the other route itself, a photon's turn halved from read to read, "each atom
providing a bit", the fewest atoms: that is the handover's route (§5), not taken there and not tested here.

**What is known.** Every piece is the theory of repeated measurement (Brune et al. 1990; Bauer and Bernard 2011), a
reproduction (R1598) with nothing killed; the plan's first clause on the two routes was misstated and is recorded so.
The reading, one route of a write by two on a measured play, is ours and was not searched for.

**What a later read sorts** (ERA). A later read of the third party, with its write, sorts DCH's pair of members and
moves nothing: each half stands on the arc again, and that pair, unsorted, is as the meeting left it, whatever is read
later. On two experiments the halves follow the rule. Two predictions were killed.

DCH closed on a record never read and QND on one write by many reads. Between them stands what the eraser experiments
ask (Scully and Drühl 1982): a pair is met by a third party at overlap a, and the third party is read later, at K = 2.
Let the third party's two states stand either side of their midline at the half-slope tφ, so a = (1 − tφ²)/(1 + tφ²)
and D = 2tφ/(1 + tφ²), and let the read's pivot stand at slope τ from the midline, with c = (1 − τ²)/(1 + τ²) and w =
2τ/(1 + τ²).

**The arithmetic.** Exactly, in fractions, with no root: the write sorts DCH's pair into two halves, each on the arc,
with contrast (1 − t²)/(1 + t²) and lean 2t/(1 + t²) at t = tφ·τ, the product of the meeting's half-slope and the
pivot's; the second half is the first at the pivot −1/τ. The halves' contrasts are a ⊞ c and a ⊟ c, where x ⊞ y = (x +
y)/(1 + xy), in shares (1 ± c·a)/2, and their signed sum by share is a at every pivot: no later read moves the pair as
DCH left it, wherever the pivot stands. The meeting is the loss; the later write sorts, and what is given back below is
that sort's, by what is kept.

**What is told and given back at one read.** These pivots all lie on one ring, the one through the third party's two
states (§13). There the place kept at one read tells I = D·w of the way (the papers' K, a letter kept here for the
capacity), and E = max(|c|, a) of the contrast is given back, and E² + I² = 1 only at the midline (nothing told,
everything given back, as two halves half a period apart), at the corner pivot (D told, nothing given back) or when a is
0 or 1; between them it falls short by a²w² or D²c² (Englert 1996; Björk and Karlsson 1998; Englert and Bergou 2000).

**Off that ring** (R1839). A pure third party can be read with nothing lost at every share of telling, and not at the
ends alone: E² + I² = 1 at every read whose two answers come evenly, on the ring or off it, from D told to nothing
told and everything given back. At that last, the read square to the ring, the halves are not half a period apart:
each is turned from the unsorted fringe, one each way, by the phase whose cosine is a. That is for a pure one; for a
mixed one it depends on how the two were met (below). The unsorted pair is as the meeting left it, and each half of a
pure one is on the arc, at every read (exact, `runs/spin-one-number/check.py`; likely in the papers just cited, which
were not opened for it).

**A mixed third party.** Take a meeting that puts a half-wave plate in one of the two ways, as the experiment below
does. A third party of purity p is then sorted as well as a pure one: the pair's contrast is V_u = p·a, I = p·D·w, the
halves V_u ⊞ c and V_u ⊟ c, at full contrast at the midline for every p, p = 0 included, where the third party tells
nothing of the way at any pivot. The read square to the ring gives back p.

**The meeting counts too.** Let each way turn the third party instead, one on and the other back by as much, about the
axis square to the ring. The overlap a of a pure one is the same, and so is what is told, p·D at the most. But the two
reads change places. The pair's contrast is a at every purity; the read square to the ring gives back everything at
every purity; and the midline gives back only the greater of a and p. So for a mixed third party a and p do not say
which later read gives the contrast back, and the meeting has to be named. For a pure one both reads give back all, by
either meeting (exact, `runs/spin-one-number/mixed.py`; not searched for).

**A fourth party.** A record met again, by a fourth party at overlap G on the third's corner slots, gives back less: G
multiplies the pivot's c, and once G ≤ a no pivot on that ring gives anything back. The read square to it still does,
for a pure third party at any G above 0: it gives back √(a² + G²D²), 0.721 at a = 0.6 and G = 0.5.

**One photon and its polarization.** On the measurements, the points taken from the e-prints' own figure files as
coordinates, every predicted contrast times the empty interferometer's stated 0.98, and nothing fitted but the chart of
one figure (its axis's origin and sense). Every miss given here allows 1° on a plate's setting; at the settings as
stated they are given at the end. Schwindt, Kwiat and Englert (1999), one photon with its polarization the third party:
the unread pair's contrast follows 0.98·a and I at the corner pivot follows D (rms 0.004 and 0.001); at purity 0.65, V
follows 0.98·p·a and I follows p·D (0.010, 0.017); with the third party fully mixed I and V stay under 0.052; and one
half's contrast, as the pivot is moved, follows |V_u ⊞ c| in four series of 80 points (rms 0.005 to 0.012), the settings
of no contrast read at −15.67 and +60.70 on the figure's axis against −15.68 and +60.68, the fully mixed series at 0.981
and 0.975 at its midline and across it. At the settings as stated the first two misses are 0.019 and 0.006 and the
others 0.021 to 0.049. One prediction more, I at the pivot τ = tφ against D², held by the allowance alone (0.018, for
0.034 as stated and a band of 0.030), and in the series with its plate at 10° one point as stated lies outside its band
(0.153 off, for 0.120).

**A third party read far away.** Ma et al. (2013), the third party a second photon read far away: ten points on the arc
scaled by the authors' own factors, none farther from it than one of its own bars.

**What was killed.** Two predictions were killed. With no setting used, I at the pivot τ = tφ was to be the square of I
at the corner pivot; it sits under the square at five of seven settings (by 0.018 to 0.052, rms 0.034 against a band of
0.030, past the points' own bars at three). A pivot 2° to 4° off the stated one, a writer's angle, would account for
it; that was worked after the verdict and is not established. And the plan's sentence on the second half had the wrong
sign turned (the lean's turns, not the contrast's). A record met again and the signed sum were not measured.

**What is known.** Every piece is the theory of which-way marking and erasure, a reproduction (R1598); that erasure
sorts and destroys nothing is the authors' own account (Schwindt et al.: it "sorts the photons into sub-ensembles", and
their mixed case is "non-erasing quantum erasure"). The series' part is the statement in slopes, the halves at the
product of two half-slopes and an eraser a pivot at the midline; it was not searched for.

**What follows.** The unsorted pair is the same whether or not the third party is ever read, so nothing measured on
the pair alone says whether a record never read is a write. The wording of §4 says it is (R1746), and no measurement
does.

**The handover's route, measured** (HND). On the handover's route each read's write keeps a digit. With the paint on an
edge the slot is kept exactly; off an edge the chance is the product of the densities along the handover's orbit. One
read a digit then has the limit's median and not its mean, and repeats buy the mean at the median's cost. Every point
drawn lies in its band; nothing was killed.

QND measured one of §4's two ways reads are synthesized into a write, the pivot moved, and the paper it read names the
other. Higgins, Berry, Bartlett, Wiseman and Pryde (2007) take it: a photon, a pair on two ways, is sent p times
through an unknown turn and read at K = 2, p halved from stage to stage, with a feedback set by the earlier outcomes
(Kitaev's algorithm at one read a stage).

**Both ways in one scheme.** In slopes: a read at K = 2 has the density 1/(1 + t²) at the half-slope t of the stretched
turn; the passes doubled is t ↦ t ⊕ t, the handover on the focused slot (§5), the paint moved; the feedback is t ⊖ f,
the pivot moved. Both ways stand in one scheme, each with its part. A slope read by its sign is certain everywhere, so
§5's digits come first digit first with no pivot moved. A share is certain only at home and at the horizon. With the
paint on an edge of L = 2^n slots even in the writer's turn, the most stretched read stands at home or at the horizon
and its write keeps the last digit; with the pivot moved by the digits kept, so does every later read: n reads, n bits,
exactly, on every edge to L = 1024. With no pivot moved the same reads' writes keep 1.5 bits of 2 and 3.28 of 6, and
first digit first holds no more with the best pivot at each read. The goes doubled stretch no place: they are one turn
gone through again (§5; R1832).

**The chance of a slot.** Off an edge, with the paint a leftover half-slope u from it, the chance that the edge's slot
is kept is the product of the densities along the handover's orbit, Π 1/(1 + u_j²) with u_(j+1) = u_j ⊕ u_j, equal in
fractions to U²(1 + u²)/(L²u²(1 + U²)), U where the orbit stands after the last read (Fejér's kernel in the writer's
chart). Over paint even in the turn the sharpness, the mean of (1 − u²)/(1 + u²), is exactly N/(N + 1), N = L − 1 the
passes, so Holevo's variance is (2N + 1)/N², the paper's 2/N + 1/N²: the pair (N, √(2N + 1)) on the hypotenuse N + 1,
the deviation a leftover slope (R1697).

**Median and mean.** The leftover parts the two measures. The nearest edge is kept in 0.7737 of the records, and the
median of |u| falls as 1/L (0.2705 of a slot's width), the limit's scaling, from the first; the mean of |u| falls as
(ln L)/L; the mean of u² does not fall at all, 1 exactly at every L; and the dual vantage's capped mean, of u²/(1 +
u²), is 1/(2L) exactly, which falls only as N single reads' does. The tail is an inverse square, L·P(|u| > 1) → 1/π. So
one read a digit has the limit's median and not its mean: simulated, its median stays at 0.54π/N while its deviation
grows past it as √N (10.1π/N at N = 511), all but 0.4% of the capped squared slope beyond the 90% point; with six reads
a digit the deviation settles at 1.56π/N (simulated at N = 3,066) and the median at 1.01π/N, nearly twice the single
read's. The repeats buy the mean and cost the median.

**What the record holds.** The record of n single reads holds n − 1.22 bits about the slot, 0.88 of a bit a read at L =
1024, where each of QND's read–write pairs told 0.176 (0.45 at full contrast).

**The deviations measured.** On the measurement, Fig. 4's points taken from its file as coordinates, each against a
band from simulated whole samples of 1,000 estimates (R1668) running from full contrast to the lowest the paper states,
nothing fitted: all sixteen points drawn lie in their bands, and in the sharper bands that end at the paper's typical
contrasts (two of the single-read series' six are off the figure's axis). Six reads a digit give 0.486, 0.209, 0.109,
0.0540, 0.0269, 0.0153 at N = 6 to 378, which is 0.93 to 1.84 times π/N, the last 1/√4,266 against the paper's stated
4,333. The slopes on logarithms are −0.845 (six reads a digit), −0.535 (N single reads) and −0.422 (one read a digit,
four points), each in its band. The points lie within a tenth of the simulated medians at the typical contrasts, and
the paper's own lines, drawn in the file, agree with the scheme as rebuilt from its words within 0.5%. Nothing was
killed. The median and the 90% point were not measured: the paper draws deviations only.

**What is known.** Every piece is known: Kitaev's algorithm, the phase estimation of Cleve et al., Fejér's kernel,
Holevo's variance, Berry and Wiseman's limit, and the authors' own remark that with one read a stage a confidence
interval narrows as 2^(−n) while the deviation does not, for the "broad wings". A reproduction (R1598). The series'
part is the statement in slopes: §4's two ways in one measured scheme, the chance of a slot as the product of the
densities along the handover's orbit, the pair (N, √(2N + 1)), and the mean square that stays at 1; it was not searched
for.

**The kept slot off an edge, measured** (SFT). With an even mixture of three paints, two of them a third of a slot off
an edge, the four slots are kept in the shares the product of the densities gives, the nearest in 0.70 of the records,
and the four outputs measured are within 0.011 of them. The pivot set wrong on purpose draws the density itself. Nothing
was killed.

HND's product of the densities was arithmetic; its paper draws deviations only. A search for a measured spread of
repeated estimates made with one read a digit found none in six papers, so the leftover's median, its 90% point and its
tail stay unmeasured.

**The smallest case.** What was found is the smallest case in which the product is not trivial. Martín-López, Laing,
Lawson, Alvarez, Zhou and O'Brien (2012) find the order 3 of 4 modulo 21 to two bits with one control photon used
twice, by the semiclassical Fourier transform of Griffiths and Niu: the paint is at none, a third or two thirds of a
turn, mixed evenly; the slots are four; a photon is sent through the turn doubled and read at K = 2, the last digit,
and a second through the turn as it is, with the pivot moved a quarter turn if that digit was 1. Two paints of three
are a third of a slot's width off an edge.

**The shares.** There the leftover half-slopes from the four edges are √3, 2 − √3, −1/√3 and −(2 + √3), and the product
of the densities along each orbit keeps the slots in 1/16, 3/8 + (3/16)√3, 3/16 and 3/8 − (3/16)√3, exactly: the
nearest slot in 0.6998 of the records. Mixed over the paints the four outputs are 3/8, 1/4, 1/8, 1/4, the paper's
ideal, and the compiled circuit's amplitudes give the same.

**The pivot set wrong.** The experiment then sets the pivot wrong on purpose. With the pivot off by a half-slope f the
records part in two: on the half of the records where the pair arrives whole its shares are the density 1/(1 + f²) and
f²/(1 + f²), and on the other half they are a half each, whatever the pivot. Where the pair arrives whole its slot is
kept in 1/(1 + f²) of the records, half of them at f = 1.

**The outputs measured.** On the measurement, the paper's Fig. 3 taken from its file as coordinates, against bands from
simulated whole samples (R1668): the four outputs are 0.386, 0.243, 0.124, 0.247 on 121 counts, each within 0.011 of
the product's shares where the bands are a tenth wide; the first digit is 0 in 0.510; over sixteen pivots, about 400
counts each, the share where the pair arrives whole follows the density's shape with an rms of 0.025 (band 0.050) at a
contrast of 0.986, and where it does not it holds at a half, its fitted part along the pivot 0.007 (band 0.041).
Nothing was killed.

**What the figure does not show.** Three things are said plainly. The figure's two panels are one series and its
complement to a half, so the complement predicted was the figure's construction and tested nothing. The settings are a
fourteenth of a turn apart on the figure's axis, not the sixteenth the plan assumed, and the points' own period is
nearer a fifteenth; at a fifteenth the fringe's zero would stand half a setting from the pivot called correct. And the
paper's stated 91.6% for these panels is 0.977 from the figure by the paper's own measure. Monz et al. (2016), 15
factored to three digits with the paints on edges of eight slots, is reported beside it: 0.90 to 0.97 of the records on
the orbit's slots, where the arithmetic has every read at home or at the horizon.

**What is known.** Every piece is known: Shor's order finding, the semiclassical Fourier transform, the iterative order
finding of Parker and Plenio and of Mosca and Ekert, Fejér's kernel, and the authors' own ideal curves. A reproduction
(R1598). The series' part is the statement in slopes: the four shares as products of densities along the handover's
orbit, and the read against the pivot as the density from home to the horizon, with the corner where the pair does not
arrive whole.

**One bit a pass** (OBP). The handover T has stretch T′(s) = 2(1 + T(s)²)/(1 + s²) on both branches, and (1/n)Σ ln T′ =
ln 2 + [ln(1 + (Tⁿs)²) − ln(1 + s²)]/n: under the Cauchy the mean stretch is ln 2 exactly, one bit a pass
(Kolmogorov–Sinai), checked in fractions, along 10⁷ orbit points (within 3·10⁻⁶), on LIGO (0.229% under) and KiDS
(0.016% over). Another law leans by its relative entropy to the Cauchy, KL(ν‖μ)/ln 2: Bayes–Laplace 0.0323 bits,
Jeffreys 0.543, a log-normal matched to the Cauchy's quartiles 0.0409; the lean never rises (data processing), and for a
law with a density and a finite lean it goes to nothing, as sums are carried (CNS). A law with no density need not go
there: half at 1/√3 and half at −1/√3 stays so for ever (§5, "With no density asked"). What a pass forgets is H(b₁ |
T(s)) = 1 − [KL(ν‖μ) − KL(T#ν‖μ)]/ln 2: one whole bit under the Cauchy, 0.972, 0.764 and 0.977 under the rivals; LIGO
and KiDS within bias. This moves the premise to the law that any density comes to, pass after pass; it does not remove
it.

**Where letting go costs.** The read keeps nothing (Bennett 1973), and the write with its record, s ↦ (b₁, T(s)), is
one to one, undone in fractions (CBU run 6, CNS run 2). Only dropping the record, (b₁, T(s)) ↦ T(s), is two to one
(Landauer 1961), at kT ln 2 times the conditional entropy (Sagawa and Ueda 2009; del Rio et al. 2011). Under the
Cauchy the record of n passes holds exactly n bits beyond the state, so nothing lets it go for less than n kT ln 2;
any other law saves at most its lean, once (checked for n = 1 to 4 to 2·10⁻¹¹). There is no heat, bath or carrier in
the series, nothing in the cycle lets a record go (R1607, R1620), and what holds a record in general is not known
(R1713): a reading.

**The most a pass can yield.** Given E[log(1 + s²)], the Cauchy has the most entropy on the line (Kapur): the dual
vantage's statement, its constraint the angle's Jacobian; unconstrained, Bayes–Laplace has more (2.000 nats against
1.838). The single vantage's: the handover is two to one, so no kept law yields more than ln 2 a pass, and a whole bit
a pass needs each of 2ⁿ slots to carry 2⁻ⁿ, the Cauchy alone (Parry 1964; Zdunik 1990); Jeffreys's shortfall climbs
0.156, 0.358, 0.498, 0.540 toward 0.543. A third route to the weight, beside CBU (kept) and OBP (carried to).

**A turn kept through the cycle** (KSC). The step here is §10's, the small turn two boosts leave (THP), taken again and
again; the question is what the cycle keeps of the whole turn. Kept through the cycle in K slots of the frame's turn,
the step is held to log₂ K binary digits of a turn and its rounding repeats: nothing is kept until the step reaches past
the middle of home's slot (K = 256 here), and above it the drift is linear; the count of steps with the one step pair
keeps the whole exactly in 29 bits (KSC run 1). Laid about the kept frame at the step's own scale (the scale is the
slope that is counted as the read's 1), the slots keep a turn at every K, and from K = 8 up the drift falls by one to
three orders at the same K; at K = 2 it falls by half and at 4 to between a quarter and a fifth. With the scale geared
by the one-bit write, K = 2 and no call, the drift stops at a leftover slope of 0.0026, paid for by a scale that gains a
bit each step (KSC run 2).

**Memory in the gear.** When the step varies, the count's shortcut is gone and the one-bit cycle follows only with
memory in its gear: a gear that only converges fails, one that re-opens follows a smooth change but sinks below a jump,
and a floor on its step bounds a jump's lag (a leftover slope of 0.21 here) by giving up precision (KSC run 3).

**No call in the read.** The slots need no call: read by the handover's signs they are the slots the angle route gives
at every K to 2²⁰, and the kept middle needs only square roots; a gear moved in equal weight is no cheaper than one
moved in the slope, so the read is free in weight and a write of the scale cheapest in the slope (KSC run 4, HOV's
route). KSC's errors are leftover slopes, the whole's pair against the kept frame's with whole turns counted, and runs 1
to 3's angles are the writer's (R1697); carried again with every transcendental call barred, the whole turn's slots read
by the handover on the frame's pair, they come out the same in every slot and slope, the whole turns counted only when
the kept pair keeps its sign (KSC runs 5 and 6).

**A step at random, a zoom, a period.** With the step drawn at random, a one-bit gear keeps the median and the whole
drifts from it by the mean's excess; its memory pays only on a play with memory of its own, and a play with none is kept
only by keeping more of each step in the write (KSC run 7). A floor carried as an amount ties the gear to one zoom of
the play; for a gear with no amount, a ratio floor or the gear in the log of the scale, a zoom is only a move of its
start (KSC run 8, R1449, R1635). On a periodic play a gear whose moves up and down undo each other falls into an exact
cycle and carries its start for ever as which cycle, its record bounded; a ratio floor never repeats, pays about six
bits an act, and still keeps part of its start (KSC run 9).

**The same write, against a mean carried** (SWN). On a measured stream, the solar wind's density, the one-bit write
keeps home at the stream's median by a count, half the hours above it, where a mean carried at the same rate has 43%
above it at a rate of a sixteenth and 47.5% at a quarter (SWN run 1, R1605).

**How deep a cycle settles on a stream** (MBY, MBM, NTS, BYT; R1810). The depth is the stream's and the rate's together:
how long the stream stays in a slot, against how long the cycle takes to win back a level. It is the cycle's K on the
stream and not the stream's (§4, "Whether K is too small is physical space's to say"). Built bit by bit against a moving
stream the K the cycle holds goes, in the series' own model, about as one over the root of the stream's drift
(`runs/mby/mby.py`). On a measured one, the wind's direction at Jena, it is set by the stream's own times to leave a
slot, written over its spells (`runs/mbm/mbm.py`, `mbm3.py`).

*The humidity.* On the relative humidity at Jena the spells are of where the stream stands: dry air leaves a slot four
to nine times sooner than humid, and the law written over thirds of the humidity's own share meets the cycle at acts of
10 to 40 minutes, where one mean time to leave over all starts, set long by the humid ones, puts it 0.14 to 0.22 bits
too deep. At 80 minutes the one mean is 0.29 out, and the law by thirds missed there as well, which killed that
prediction (`runs/nts/nts5.py` to `nts7.py`).

*The Earth's field.* A measured stream holds a byte: the Earth's field, read once a second against its own size at
middle and low latitudes, does not leave a byte's slot in a week, a storm included, and there the cycle's depth is set
by how long it has written, 9 bits in the week; near the auroral zone the field moves more than a byte's slot within an
hour and the cycle loses the byte for a day and more (`runs/byt/byt2.py`). How deep the cycle settles on the field is
set by how long the field stays in a slot against the cycle's own time to win back the level below, which goes as one
over the read rate, so the depth is the field's and the rate's together, never the field's alone: at two middle-latitude
stations about 11 bits read ten times a second, 10 once a second and 9 once in ten seconds, the last two over the same
months of 2024 and the first in another month, where a day's measure gives 11 and names no rate (`runs/byt/byt3.py`,
`runs/byt/byt4.py`, `runs/byt/byt5b.py`, `runs/byt/byt6.py`).

*A storm, and the rate.* A storm takes the cycle down several levels at once, and it climbs back at its own pace, ten
times as slowly at a tenth of the rate (`runs/byt/byt7.py`). Read at one act in one to thirty seconds, the depth steps
1.22 for each tenth of the rate at one station once local bursts are taken out, and 1.27 at another with a storm in the
span; a walk read so steps 0.6 to 1.0 from one step set to the next, so no one walk measures the step
(`runs/byt/byt10.py`). Its times in a slot give 0.78 at the first. Most of what 1.22 has over that is where the cycle
puts its pivot on a step deeper: set on the value instead, the field steps 0.89, and at the other station 1.07, which is
the climb back from its storm: with the storm's two days taken out it steps 0.76 (`runs/byt/byt11.py`,
`runs/byt/byt12.py`).

**A swing read so** (SWB; R1832, R1836, R1864). Keeping tells where a swing is more closely than waits set beforehand
do, but only while home is nearly right. This is what a kept place saves (§5, "A turn gone through again"), tried on a
measured thing. A swing's height and rate go round the read's ring once a crossing of its middle, so home can stay at
the middle of the path, and waiting does the turning. Take K = 2 and eight reads, and let each wait be a crossing and as
much more or less as brings the middle of what the kept places leave to home. On a made swing that never dies down, its
pace known, that leaves one of the 256 places from home to what lies across, and the place kept at the first read tells
which half of the ring as well: one place of 512 right round. With the waits set beforehand, whatever they are, no more
than 32 of those can be told apart (exact; `runs/swing-byte/check.py`). So the swing turns by itself, and it is the
keeping that tells it so finely.

*The pace.* A measured swing gives no pace, so one has to be taken from its own crossings, and every wait is reckoned
by it. If home is a little off the middle, crossings go long and short by turns, and a pace taken from the last one
carries that into every wait after. Over two crossings, there and back, the long and the short cancel. That was
foretold of thirteen string pendulums seen by a camera, none swinging over 19 degrees, with home where an app had put
it (de Souza, Maia and de Andrade 2025), and it stands. By the pace of one crossing the middle miss is 28 places of
the 512, there and back 5.5, and over three crossings 13, which is a longer timing but an odd one.

*Home.* With the pace taken there and back, keeping tells the place more closely than waits set beforehand by the same
pace, but only while home is nearly right. The middle miss, in places of 512, home's error given as a part of how wide
it swings to a side; the crane's pace is by the last there-and-back, the pendulums' by the last five:

| The swing | Home off by | Kept | Set beforehand |
| --- | --- | --- | --- |
| A load under a crane, six reads, 8 to 20 degrees | about 1/350 | 1.5 | 5.5 |
| | 1/20, on purpose | 6.7 | 6.2 |
| The same, 3 to 8 degrees | about 1/250 | 3.7 | 5.9 |
| | 1/20, on purpose | 7.4 | 7.0 |
| String pendulums, eight reads | under 1/20, seven of them | 2.8 | 4.4 |
| | more, to about 1/5, six of them | 8.3 | 7.4 |

The crane is AlSaibie, Alfares and Alhazza's (2026). That keeping does better with home right was foretold of its
narrower swings, and of the thirteen pendulums taken together, where it stands at 0.82 of the other's miss. The split
of the pendulums by how far home is off was made after the fact. But a perfect swing, its pace known, gives the same
limit: at eight reads keeping stops doing better with home 4 to 5 hundredths off, and at six the two are nearly level
from there to a tenth (computed; `runs/swb/home_off.py`). And with home put right, by a line known only from the whole
swing, keeping does better in all twelve of the pendulums that have room for the reads. So it is home that sets the
limit, and not the camera. Each wait set by a kept place is reckoned from home, so a home that is off comes back at
every read.

The pace asks for no middle. The reads do only if both sides of home are taken to last alike. With home off the middle
one crossing is long and the next short, and how long each lasted the last time round can be kept, and the waits set by
that. On the same recordings, read again, keeping then does better on all twelve pendulums with room, and a home a
twentieth out costs the crane's reads next to nothing (`runs/swb/own_home_seen.py`; a perfect swing, computed,
`runs/swb/own_home.py`). That is whole only for a swing that loses nothing. As one dies down, its long side is longer
still the next time round. Said beforehand of a bridge deck let go on springs, the second of two (Martínez-López and
others 2026), it was killed in part. On the twenty swings let go in calm, with home off by a fifth, the miss is 0.30 of
what it is with the two sides taken alike, but it is still 1.75 times the miss with home not off, and 1.7 at most was
foretold. On fifteen let go in wind, home off by 0.15 to 0.6 of the width, the first of these is 0.62. So the limit
moves out, from a twentieth of the width to past a tenth, and does not go.

*The dying down.* A wide swing's pace changes as it dies down. One read from 142 degrees down (Kaheman and others 2022),
by the pace of its last crossing, has the first 3 bits of 8 right at least half the time while it swings past 90
degrees, and the first 6 from 20 degrees to 8. The long and the short kept apart are no help with that. But the next
round can also be taken to change as the last one changed from the one before. That asks for its last four crossings and
for no width. The middle miss by each way, in places of 512, eight reads, and last by waits set beforehand that allow
for the change in the same way:

| The swing | By the last crossing | By the long and the short | And how the round changed | Set beforehand, by the same |
| --- | --- | --- | --- | --- |
| The wide one, past 90 degrees | 26.6 | 30.7 | 13.8 | 12.9 |
| 90 to 45 | 11.4 | 12.7 | 2.5 | 4.4 |
| 45 to 20 | 4.9 | 5.4 | 0.6 | 3.9 |
| 20 to 8 | 1.8 | 2.4 | 1.0 | 4.1 |
| 8 to 2 | 2.3 | 1.4 | 1.8 | 4.0 |
| The string pendulums | 27.8 | 3.4 | 8.7 | 8.8 |

So from 90 degrees down to 20 most of what the dying down costs can be had back from four crossings. From 45 to 20 the
first 7 bits are then right at least half the time, and the whole byte 0.44 of the time. Past 90 it halves the miss,
but waits set beforehand then miss by no more, so little of that is the keeping's. And where the times are rough
beside the change, as the camera's are, it does worse than the long and the short alone. This was found after the
fact, on swings all read before, so it is no test (`runs/swb/both-sides.txt`). Each of these ways takes something to
be the same next time: every crossing, each side of home, or how the round changes. No place kept says which, so it is
put in.

*What it leaves out.* No measured swing has given a whole byte even half the time, and no other from past 90 degrees has
been read. The read–write pairs were made afterward on recordings and are bookkeeping about them, not pairs in the world
(R1746), and what in the world would set a wait by the place kept is not said. The usual account of a clock and an
uneven beat gives every figure here. So none of it speaks for the series over that account, and no number is the series'
own (R1698; `plans/swb-plan.md`).

**The browse, run on a page** (`browse-cycle.html`; §5, "The cycle closed, with no ledger"). Each write takes the paint
over a quarter of the next read about its pivot, by the page's rule, which is a play's. What that does to the cycle,
over 2,000 acts with the stream not changing:
- with the writes not written, the balance comes to rest at a bright moment, at every K: 1,981 to 1,991 acts at the
  finest grain;
- with them written, home keeps moving by itself, with nothing outside changing. At K = 8, 16, 32, 64 and 128 the acts
  at the finest grain are 1,200, 520, 128, 56 and 15.

At K = 4 it rests with the writes written as it does without them: its two far slots reach the horizon and hold the
stream's level.

**How much a write takes** (KSW runs 1 to 4, five streams, every prediction written first; `plans/ksw-plan.md`). The
share of the next read a write darkens is what sets whether home keeps moving; K does not. Say the cycle is *freed* at a
K when, with the writes written, home rests at the finest grain for at most half the acts it does without them. A write
that takes only its own slot darkens a share of the next read that falls as about 1/K, and home comes to rest again past
K = 16 (run 1, where that kill stands). A fixed share holds K = 64 and 128 at the K = 16 level, but half the next read
is too much at K = 8 (run 3, KSL killed). Of six shares from 1/64 to 1/2, each laid evenly about the pivot, a quarter
leaves home least at rest at every K from 8 to 128; that the best share grows with K was foretold and killed (KSP). It
frees every K from 16 up, and none of the six frees K = 8 (KSR) (run 4). In run 1 K = 8 was freed, by a write that takes
only its own slot, which lies to one side of the pivot and is 0.24 of the next read there. A finer grain at which the
thumb stops could not be tested, since float blurs the slots there (void, KSJ). That a quarter is best is placed only
between neighbours a factor of two apart, and it is not explained. The page checks on its own code that the read and
both routes call no angle, trigonometric function or π. It is a demonstration on a made-up stream, not evidence about
any play.

**Where the browse goes is the stream's** (LBR runs 1 to 5 on LIGO strain, TRV run 1 on exact streams, every prediction
written first; `plans/lbr-plan.md`, `plans/trv-plan.md`). The page's stream has the same amplitude at every scale, and
on it home keeps moving. On 508 s of LIGO strain from each of two detectors it rests at one sample on whitened power,
with or without the writes, and on unwhitened power it moves only milliseconds to tens of milliseconds. It finds
GW150914 in one detector only, from 0.5 s and 4 s before the merger, and not the record's loud places, which a full scan
of every sample does. On exact streams the cycle's thumb settles where the amplitude lies, and how far it travels
follows the thumb; equal amplitude at every scale is not needed for it. And a write steers only by darkening part of the
next read: a mark wider than the next read's near field takes the same from every slot on both sides of home, which
cancels in the beams.

**The lean read from how a reading is taken** (FDD, FDC, GRC). Whitened LIGO H over L as a ratio of totals of d squared
samples has law F(d, d): Jeffreys at 1, Bayes–Laplace at 2, and the ratio itself, not squared, the Cauchy. In all, d = 3
leans least (0.0167 bits), then 2 (0.032), 4 (0.074) and 1 (0.543); at four slots 2 and 4 lean exactly alike (0.021). On
one segment every prediction held; on the other the order held and the sizes missed by 7% to 10% at eight levels, and by
as much as a quarter at the first few (two kills); the first's under-lean is H1 louder and quieter in stretches, the
second's a single sample's law (kurtosis 3.24). Gamma-ray burst directions (GBM 4,441, BATSE 1,637): |tan RA| carries
the Cauchy, lean nothing; |tan δ| leans 0.169 and 0.187 bits against its exposure's 0.170 and 0.184; every prediction
held, the largest departure 1.76 sd.

**A shift and a stretch, one write** (R1665, R1670). A write put together from moved pivots comes out the same by
either: reading s against tan(3π/8) is shifting the paint by √2 − 1 and reading against 1 (no difference on a million
slopes); the handover is a zoom; BYS's two routes give one byte bit for bit. Carried on, the moved pivots give every
value its exact equal-weight address, address order slope order: every LIGO and KiDS slope's 8-, 16- and 24-bit
address exact, LIGO's slots filling as evenly as chance with every edge from K alone (PBY).

**Streams joined and streams at length.** Two streams addressed apart merge by address into their joint sort, bit for
bit, lookups stepping out of the slot as predicted (3.140% against 3.150%), and edges taken from one stream's data
double the other's shortfall where the stage's add none (PIW). 67 million LIGO slopes over 4.55 hours fill 65,536 slots
as evenly as chance at every N from a million to the whole, Miller's shortfall to the percent, no edge moved, where an
index with edges from the first million is 61 times as uneven (ENS run 3); on a leaning stream the shortfall floors at
the paint's lean, the model's to 2.5%, and addresses stay exact: "what K geometry gives up on a leaning stream is
balance, never place" (ENS run 4).

**A catalogue matched, and a word weighed.** Hipparcos-2 in Gaia DR3 at 2″: the same 1,850 pairs as a k-d tree on the
sphere held whole, Gaia's published best neighbour for 99.73% (XMT). A word of K slots carries log₂ K less the paint's
contrast with the stage, 8.000 bits a byte of the turn's paint and 7.50 of Jeffreys's, 47 of 47 within tolerance (WRI;
another prediction, the faces summed in the order of time, was killed, 15 of 28 numbers out), the miss lying at the two
ends, the corner whole (DGT). Reproductions: a radix tree on the Cauchy's distribution, bucket merging, interpolation
search, a gnomonic grid match.

**Clusters, read as pairs.** A cluster's motion is a pair: the bearing scale-free, shared with the field; the speed's
mode by parallax, the cluster's. The Pleiades: 96% of members at 83% purity against one published list, then with a
second pivot at its parallax 89% against the same list and 99% against that list and a later one together, tangential
speed 31.90 against 32.02 km/s (PLM runs 3 and 4; runs 1 and 2 killed). The route run on 37 clusters, five sets of them
blind (BLC, runs 1 to 12): clusters and members reproduced (90% recovery or more in 28 of the 31 run by run 11's rule,
all six that were blind to it among them), their edges not (purity not reproduced; lost where a second group shares the
cone). The Hyades' convergent point from bearings alone, 0.145° from the mean velocity's, every distance from one bridge
(v_r) to 0.7% in the median, 46.32 against 46.43 km/s (HYC); by votes, one bit a star, no squares, 0.034° from the
least-squares point, and with a tenth field stars 0.74° against 17.65° (CPV, both carried off at a quarter).

**One bit an event.** Correlation from comparison bits with pivots at the ratio's quartiles: within 0.0038 of full
resolution and 0.0006 of Van Vleck's one-bit correlator, no π (OBC). The Z's peak by votes, one bit an event: 90.758
against the Voigt fit's 90.765 GeV, the quartiles' half-width 1.698 against the blurred line's 1.719, both 0.43 under
the PDG's (ZBW, 2,304 CMS dimuons).

**Air showers.** Cosmic rays: a dipole within 0.1 to 0.4σ of Rayleigh, variance ratio 0.80 to 0.83 against 8/π² = 0.811
(AUG); the spectral index within 1σ in three windows, the ankle at 5.4σ. One read–write pair tells about ¾ of the
information in a narrow window and half in the wide one read blind, and six tell all of it; the blind index is 3.267 ±
0.051 by reads and 3.296 ± 0.037 by the likelihood, against the published 3.31 (CRS; a second knee by reads was killed).
Λ is 49.6 ± 4.0 against 47.9 ± 2.9 g/cm² (XTL; the price of a bit was killed there, 0.530 for 0.480).

**The beam, measured** (R1654). On the beam the reading is x = a − b = (1 − s)/(1 + s), the density over its travel 1/(1
+ x²); and the bench's own rule goes next to √2 − 1 after bit 0 and to 1 + √2 after bit 1. That rule is chosen, and it
is not the write's (R1886); none is needed where the two are left to tip and drive the thumb (§5a; R1755). On the bench,
halving locks in O(log 1/ε) but follows no jump. A lock matched the full record's median within 3% to 9% and followed
none of 36 jumps (RTD); a hold band lowered the steady error toward √(δ/2), and its trade between settling and following
is 0.69 to 0.77 of a finer move's (TOB); gear plus band settled at 0.095 to 0.115 in ln and followed 5- and 10-decade
jumps in 40 to 66 cycles (BGR).

The variance of the pivots, carried in six running sums with no sample stored, gave a tail index of 0.89 to 1.01 times α
on every stream, true where the centre was wrong (TIX), and matched Hill's estimator with about 256 kept values (HLR).

The loop's recovery (BTL runs 1 to 5) is all of it the write's (R1699, R1700), and what it hangs on is in §6 ("After a
jump"). The runs' own figures: held scale at 1.013 and 0.993 of the log filter's error, the turn's rational score 10%
tighter (0.909 and 0.901 against √8/π = 0.900), efficiency sinc²(π/2K), the one-bit loop's predicted lead at small jumps
killed.

**The two laws as Haar measures.** The Cauchy is the circle's Haar measure through the Cayley map, dx/x the ray's; ℂ× is
ray × circle (Haar 1933; Hecke 1918, 1920; Tate 1950). So doubling keeps both, they combine as a product, and the routes
agree. On a rational slope b/a the write's test is b ≥ a and the handover squares a + bi; a byte is eight sign tests and
squarings.

Every byte of 664,360 Gaussian primes and every 12-bit word to 10⁷ equals the 50-digit angle; the variance over the
mean rises with ln K at slope 0.092 against Rudnick and Waxman's 0.109, with a floor at 0.84 of chance that is the
small primes' sieve (the primes to 100 make 90% to 97% of it; the series' edge picture of the switch killed) (GPD).

The Eisenstein integers' rigidity 0.374 against 0.361 (EIS); Z[√−5]'s medians 0.4473 and 0.4471 against 1/√5 (CLS);
Z[√2]'s 1.55376 against √ε = 1.55377 (RQF); Z[∛2]'s 2.7474 against ε^¾ = 2.7471 (CUB); Z[2cos(2π/7)], every word
exact, 9.27 comparisons a two-bit digit (TRC).

A reproduction of Hecke; the identification is the reason, not an instance, and it neither removes the premise nor
says anything of observation.

**The cutoff paints, the Cauchy culls** (HTS, HTT). Fractions counted up to a size fall on the map in a way the size
sets, four sizes four ways, while K slots laid on the map stay where they are; and the cull at K = 2, half on each
side of the corner, is exact under all four, for pairs and for triples.

A pair of whole numbers in lowest terms, b/a, is the direction of a point of the whole-number grid, its two components
with the size removed, a and b themselves (R1692, R1693): the rational slopes are a discrete count, N points laid on the
relation space. The Cauchy is the density map over it. A write lays its K slots on the map, of equal weight from home to
the horizon, fixed from K alone (R1955), and on the map a write culls N into K (R1687). The discrete meets the
continuous at the read–write pair, the read presenting the density and its write laying the K places on it, and they
meet imperfectly, with a loss at every K (R1971, R1972, R1974).

**Three sizes, three paints.** Counting the points needs a declared size, and the size sets how the paint falls on the
map, never the map. Sized by the length, √(a² + b²), the root of Part I's norm (the Gaussian integers), the paint
falls as the map does, with the map's quartiles, tan(π/8) and tan(3π/8); sized by the sum (fractions up to a
denominator) it leans to the ends, the sum share's 1/3 and 3; by the larger it leans to the corner, the line's 1/2 and
2: FWD's three laws, in integers, as three paints on one map, within 1.4·10⁻⁴ at N = 10⁴, the lean settling as 1/N,
lowest terms changing nothing.

**A size that is no norm.** Here "norm" is the word's wider classical use, a size that grows in step with the pair and
is never more for two put together than for the two added; the sum, the length and the larger are norms. Sized by the
product, which is not one, the counts have no total (the cutoff only caps the logarithms' sum, independent amounts
under a lid) and the paint never settles: ln s spreads as ln N, the ray's dx/x, more of the count landing in the end
slots as N grows, while K slots laid on the map still hold all of it; the paint's quartiles at finite N, of ln s over
ln N, are ±(½ + c/ln N), the lattice's rows giving c = γ − ½ and lowest terms c = γ − ½ − ζ′(2)/ζ(2) (Dirichlet's
hyperbola method; a guess from the area alone, a smooth stand-in for the count, was killed, this one held blind at N =
10⁸ to 2·10⁻⁵).

**What the size does not touch.** What is the map's alone held without exception: the cull at K = 2, half the points
each side of the corner, exactly, under all four sizes at every N. The four sizes are R1618's four ways two parts
stand against a whole, now as four paints on one map. A reproduction (Peyre 1995; Franel and Landau 1924); the four
read as one fact was not found in two searches. In 256 slots of equal weight laid on the map the Gaussian lattice is
some 600 times more even than chance, where the Gaussian primes sit near chance (GPD): that evenness is the primes'.

**Triples.** In three members (HTT) the map is the 2D Cauchy on the octant and the cull at K = 2 holds again: the six
orderings of (a, b, c) equal in count at every N. Under the sum, the length and the larger each pair's paint falls on
its two-member map as with two members, while statistics of all three tell the paints apart at values fixed beforehand
(the cone a² ≥ b² + c² holds 1 − ln 2, 1 − 1/√2 and π/12 of the triples, within 2.7·10⁻⁴ at N = 400); under the product
the counts have no total, the cutoff caps the three logarithms' sum at ln N (independent amounts under a lid, not a
relation space), and read against that cap the pair's paint narrows, its scaled quartile from ½ to 1 − 1/√2, approached
as 0.303 at N = 10⁹, its first-order term the count's (an even simplex of total ln N + 3γ − 1, held blind). Where one of
those three norms declares a total a pair's paint is the same read alone or in the whole; under the product the third
member moves the pair's share of the cap; in every case the cull is the map's and the paint the count's.

**The fold that ends on a fraction** (EUC). Euclid's subtraction ends on every fraction, where the handover never does;
but the law it keeps has no total, and no law with a density gives it fair bits at every pass. Of the two folds only
the doubling has a density, a total and a whole bit a pass together. Nothing was killed.

The handover never closes on a fraction (§11, CHS), and number theory has a fold that does: Euclid's subtraction, the
smaller count taken from the larger, which on the ratio s = b/a is s/(1 − s) below the corner and s − 1 above it. Like
the doubling it is rational, with no root and no π, commutes with the exchange, lays each side of the corner over the
whole, and keeps which side: one bit a pass.

**On fractions.** Set beside the doubling, in fractions and integers: on every fraction with a + b ≤ 1,000 (304,191 of
them) it reaches the corner, in as many passes as the partial quotients add up to less one, and the kept bits written
back are the fraction, its path in the Stern–Brocot tree. Read as a binary number the word is Minkowski's ?(b/(a + b)):
that is the chart carrying Euclid's fold to the doubling, as the turn's share (the dual vantage's writing) carries
the handover, and it sends every fraction to a dyadic one, where the turn's share of a rational slope is rational only
at home and the corner (Niven).

**What it keeps.** What Euclid's fold keeps is ds/s, the product's paint above, which has no total; a law with a total
passed through it drains to the ends, the weight between ½ and 2 falling from 1/3 to 0.185 in twenty passes from
Bayes–Laplace and from 0.410 to 0.187 from the Cauchy, where the doubling brings Bayes–Laplace within 10⁻⁸ of the
Cauchy's 0.409666 in twelve. Its bits are fair only under Minkowski's law, which has no density (Denjoy 1932, 1938;
Salem 1943). Under a law with a density the n-th bit holds less each pass, 0.918, 0.865, … 0.596 at n = 24 under
Bayes–Laplace and 0.976, 0.919, … 0.602 under the Cauchy, the shortfall 7.03 bits of 24 under Bayes–Laplace and 6.61
under the Cauchy, and rising, where the doubling's stops at the lean, 0.0323 for Bayes–Laplace and nothing for the
Cauchy; and its 2ⁿ slots hold weights from (2/π)·arctan(1/n) at the ends to (2/π)·arctan(1/F₂ₙ) at the alternating word,
2·10⁸ to 1 at n = 24.

**What its record costs.** The record is long: over the fractions with a + b ≤ 3·10⁴ the mean word is 72.6 bits,
(6/π²)·ln²N to leading order (Yao and Knuth 1975), against the 28.0 that naming one of them needs.

**One family of folds.** And Euclid's fold is the chord's fold (§2) with its factor 2 taken out: λs/(1 − s) below the
corner and (s − 1)/λ above keeps ds/((s + c)(1 + cs)), c = λ − 1, the sum's paint and a whole bit at λ = 2; its total is
2 ln(1/c)/(1 − c²) and a pass's entropy goes as π²/(6 ln(1/c)) when λ → 1, the bit a pass going to nothing as the total
goes without bound (Giampieri and Isola 2005, their r being 2 − λ; `runs/euc/family.py`). So each of the four paints is
the kept law of a fold with the exchange: the length's of the composition, the sum's of the chord's fold, the larger's
of the doubling carried through its own share (four pieces), the product's of Euclid's.

**Two folds, two jobs.** The reading: Euclid's fold works on the counts and ends at their common unit, a counted total
reached in finitely many steps (R1607), a writer's arithmetic; the doubling works on the relation and asks no count. A
density, a total and a whole bit a pass come together only for the doubling of the two; an end on every fraction is
Euclid's alone.

**Against the map.** In the map's terms (R1687): the discrete side's own fold keeps no density map that culls. Its
ds/s reaches neither end in any number of slots of equal weight, where K slots laid on the Cauchy reach both (R1630);
its 2²⁴ slots, cut at fractions, hold on the Cauchy density map what about 172,000 slots of equal weight would (24
bits less the 6.61 above), the edges of slots laid evenly on the map being fractions only at home and the corner
(Niven); and the cull's cost is fixed from K where Euclid's is set by N.

**What is known.** Every piece is classical (Euclid; Stern 1858; Brocot 1861; Minkowski 1904; Daniels and Parry 1962;
Thaler 1983): a reproduction, nothing killed, the reading ours. It places Euclid's fold beside the handover and does not
force the Cauchy, since the chord's fold has a whole bit too (R1686).

## 15a. The write in the world, in part

A place is kept, home goes to its middle and stays there, and the places the next write lays are no wider than that
step. That is the rule of the write, and §5 works it out. As there, the places, the bits and what is kept are the
write's, laid on a read's density, also where a read is said to have them (R1955). This section asks what in the world
does any of it, and what does all of it; "The cases sorted" has most of them in one table.

It asks three things. What keeps one place of the K, act after act, and starts the next read from what is kept? "A grain
of dust" does, by an answer that leans (§5, "An answer that leans", says what the lean costs), and "A layer that breaks"
does, sharply, of a thing that holds still (R1713, R1846, R1849). Two more come near it. "A home that is drawn" brings
home to the thing with no jump, and keeps no place of the K, and "A ridge" keeps one with a jump, once. What holds while
a thing goes on, and gives way when it has gone one place? "What gives way" finds one, a home held in a row of like
hollows, and "Hollows that are shaken" says what shaking them tells of a thing that holds still. And what makes the
places the next write lays, or home's next step, as large as they should be? "A size from the thing", "Ripples under a
wave", "Marks of its own making", "A step that grows" and "Home as a wall" each find a part, and "A fall toward a sheet"
has the parts of a home that follows a thing, but keeps no place of the K. Last come three passages that serve other
parts of §5: what stretches a kept place, as the handover would ("The stretch in the world"), what a record could be
told from ("What a record is told from"), and what weighs one without keeping it ("A body that grows").

Four things hold of every passage here, and are not said again in each. The law a case goes by is its own: it is paint,
and no support for the stage (R1695). No case shows that the world is made of cycles (R1745), or that a thing finds its
K so. The streams the figures were worked on were made for them, and are no evidence about the world. And there is no
new number (R1698). The words are §5's: s is home's step, d how far off the thing is, w the width of a place, σ the
spread of the thing's moves, σ² their mean square, which is called the move's, and m the most it can move between reads.

**What was found, and what was not** (R1895). For a thing that holds still, something in the world does all of the
write's rule: a layer that breaks at its middle. The piece is the place kept, home goes to its middle, and the next
places are just as wide as that step, act after act, until the pieces are too short to break (exact;
`runs/section-15a-cold/check.py`). For a thing that moves nothing was found that does all of it. A grain of dust keeps
one of two at every arrival, by an answer that only leans. A home held in one of a row of like hollows goes on by one
when the thing has gone a place, sharply, with K held and no beat. Neither has places that narrow with home's step.

**The cases sorted.** Three things are asked of each, the three the write's rule asks: is one place of the K kept, does
home go to its middle for the next read, and are the next places no wider than home's step? One line does most of the
sorting. A case that keeps a place *picks* one of the K. A case that takes in a whole *amount*, as a body does its pull,
keeps none, and is no cycle (R1865, R1899, R1966). Only the layer meets all three. The ring and the point miss by the
first two: what they keep is which end of the places next to home the thing has come to, not which place, and home goes
to that end, and nothing brings a read while the thing holds still (§5, "When the thing has gone a place").

| case | one place of the K kept | home goes to its middle for the next read | places no wider than home's step |
|---|---|---|---|
| *All of the rule* | | | |
| a layer of rock that breaks at its middle (R1849) | yes | yes | yes, until its pieces are too short to break |
| *In part* | | | |
| the count of a superconducting ring, which people built (R1862) | no: an end, not a place | no, to its end | yes, just as wide, K held |
| a point drawn over a crystal by a spring (R1862) | no: an end, not a place | no, to its end | yes, just as wide, K held |
| a grain of dust in a plasma (R1846) | one of two, by an answer that leans | no, one step toward its side | no, the step is always the same |
| a quantum measurement, made again (R1643, R1645) | yes, the outcome | in part: what is asked next is the setting's | no |
| *One write, and no cycle* | | | |
| a ball on a ridge (R1835) | yes, once | no | no |
| lava's grains caught along the earth's field (R1869) | a direction, held for good | no flow sets the next | no |
| a photon that meets an atom on two paths (DCH, §15; R1750) | in part | no | no |
| *No cycle* | | | |
| motion under a pull (§13; R1966) | no, an amount is added | | |
| a star that falls through a disc of gas (R1865) | no, an amount is added | | |
| a body that grows by what hits it (R1899) | no, an amount is added | | |
| a needle drawn to a field (R1833) | no, it comes to the thing itself | | |
| a grain in sand's ripples under a wave (R1855) | its hollow, which sets nothing | no, the stroke is the wave's | |
| *Open* | | | |
| a nucleus that decays (§15; R1435) | whether it is a write is not known | | |

The grain of dust is the nearest call. What it gains is a charge, an amount; but each arrival is one of two kinds, so
one of two is picked, and that this is a place kept is a reading ("A grain of dust"). The sorting is a reading
throughout, from what the passages here and in §§13 and 15 say of each. It is no count of what the world does, since
the cases are those that were looked for.

**A grain of dust** (R1846). Something in the world does go one step toward a side, always the same (§5, "How much of
the record is enough"). Take a grain of dust in a plasma, a gas whose electrons have come loose, and out of strong
light. It is met by two streams, electrons and ions, and whichever meets it stays. Home, here, is the charge aboard, and
the thing is the level at which the two would come alike. So each arrival keeps one of two, as one step of charge, and
the steps are alike, since every electron has the same charge, and so has every ion of one charge. The next act is taken
from what is kept: the more electrons aboard, the more the next ones are turned away. So home comes to where the two
come alike, a = b, and goes on stepping to and fro there. Where the streams change, the thing moves, and home follows.
The grain holds neither the order of the arrivals nor their number, only where it now stands. Two things make it so. The
parts are all alike, and what is kept makes the next of its kind less likely. In sunlight, as between the planets, most
of what charges a grain is another thing, light that knocks electrons out of it, and it stands at about +5 volts (Srama
and others 2011, a review of Cassini's dust instrument, as a search gave it). That case was not worked.

*An answer by shares.* A sharp read's kept place says the side for certain, and an arrival only leans to it. Say it
comes from the thing's side with the share (1 + d/ρ)/2, d being how far off the thing is and ρ the distance at which it
would be certain. For a thing whose moves have the spread σ, small against ρ, a step of s keeps the mean of d² at ρσ ·
(s/σ + σ/s)/2, exactly while d stays under ρ. That is least at s = σ, where it is ρσ, and the whole record gives ρσ too,
to within a hundredth (computed). So here too one step the size of σ does as well as the whole record. It does so for a
thing that mostly rests as well, since by so wide a lean home comes up with it over many reads, and its rests and moves
even out (computed, ρ = 30 σ, `runs/moving-record/jumps.py`). And it goes deeper than one act: from a level that stays
put home stands √(ρ/2) steps (root mean square). At a level of 1,000 electrons, where one arrival leans to a side by one
part in 621 for each step off, that is about 18 steps (computed).

*Another kind* lets go when it has been pulled far enough, as a block dragged by a spring sticks and slips ("What gives
way", below). Its step is the distance at which it lets go, and it tells the thing no closer than that, one read's
depth.

*What it is not.* The shares change by the grain's charge and the heat of the streams. What the grain keeps is an
amount, a charge; that this is §5's write, a slot kept, is a reading. The grain is textbook: Cui and Goree 1994 worked
out its to and fro from single arrivals (the abstract read), and Shotorban 2014 writes it, for ions of several charges
as well, as a law of steps (read in part). Single steps watched on a grain in space were not found reported
(`runs/world-step/check.py`; `plans/world-step.md`).

**A layer that breaks** (R1849). Something in the world does keep one place of the K sharply, act after act. Take a thin
stiff layer of rock in softer rock that is slowly drawn out lengthwise. The soft rock drags on the layer all along, and
the drag adds up from each end inward, so a piece not too long for it is pulled hardest at its middle, and there it
breaks. Each piece is then a shorter layer with two ends, and breaks at its own middle next. Let any one grain of it be
the thing. After a break the grain is in one piece or the other, for certain, and the break keeps that. The next home is
that piece's middle, since the drag is counted from the piece's own two ends. So the steps halve, as §5's "One rule for
the step" has them for a thing that holds still, at every act (exact), and nothing else is kept. The next two places are
just as wide as the step home has taken, so the first page's third clause is met as well, at every act (exact;
`runs/section-15a-cold/check.py`). All it takes is a piece with two ends alike, which parts where it is farthest from
both.

*Off the middle.* A flaw puts a break to one side. The grain is still in one piece for certain, and the next break is
taken from that piece. The act only leaves a little less than a bit: 0.96 where strength is spread widely, 0.99 where it
is spread less (computed), and 1/(2 ln 2), 0.72, for a break that falls anywhere alike (exact). In a long piece the pull
can be level over most of the length, and there flaws choose. So the clean halves are for pieces short enough, or held
hard enough, that the pull still comes to a peak.

*Breaks in half* shows it (`breaks-in-half.html`, `runs/breaks-in-half/layer.py`), on a made layer drawn out harder and
harder. Short, and alike all along, it parts six times at the middles into 64 pieces, each time at twice the drag.
Sixteen times as long as the reach over which its pull builds up from an end, it parts on the mean an eighth of a piece
off the middle while its pieces are longer than twice that reach, and at the middle once they are shorter.

*Where it stops.* It runs out. Half a piece is dragged half as hard, so each act asks for twice the drag, and below some
length nothing breaks. So each act leaves its bit, or nearly, and the acts come to an end (R1893). Nor are layers so
tidy: where the soft rock grips hard for the layer's strength, some new cracks start close to the old ones, and others
still at the middle (in models, Schöpfer and others 2011). And it is not the read. A layer's two parts are two lengths
of one stuff (R1688), and after the first break, at a = b, its breaks are at even lengths, 1/4 and 3/4, where the edges
a write lays on the read's density are at 0.293 and 0.707. It keeps every grain's place at once and reads no one of
them. That new cracks come half way between old ones is what the plain account of cracked layers says (Price 1966, as
cited in Schöpfer and others 2011, read in part; for a fibre the drag that adds up from the ends is Kelly and Tyson's,
1965, cited there too). The reading as a cycle was not searched for (`runs/halving-world/check.py`, on layers made for
it; `plans/halving-world.md`).

*For a thing that moves* nothing was found that does it so, though each half of the rule is met by itself. Two like
things that share evenly, one holding s and one m, come to (s + m)/2, which is the step. And a piece that grows by m at
each end between acts, and parts at its middle, settles at the rule's widths and always holds a thing that moves by no
more than m (exact). What could make a piece grow so is the thing itself ("A size from the thing", below; R1852).

**A home that is drawn** (R1833). What keeps a place and what puts the next home there can be one thing, though only as
finely as one read and with no jump. Say home is where something stands that yields to a push toward the thing, as a
needle does to a field. That is a choice, and ours. Then where it comes to rest is the place kept, and the next home as
well. It is none of the three ways of §5's "What the next read is", since home comes to the thing itself. And it is home
that is drawn here, and not the thumb, which §5a's plank drives.

Take first no knocks and nothing that holds home back, its motion passed on at once, so that its pace goes with the
push; and a push that goes as ab/(a² + b²), a and b being how the thing stands from home. The leftover slope, u = b/a,
then falls by the same factor in each equal wait, u = u₀e^(−ct), c being the pace, exactly, from any start but one just
across. So nothing has to place home finely: the push fades as home comes near, and n bits take a wait in proportion to
n. (For a needle it is the slope of half its turn that falls so.) With nothing passed on, home swings through and out
again for ever. And against knocks it takes a hold as well, something that resists a small push: friction, a dent, water
turned to mud.

*What a hold costs.* Home stops where the push falls to the hold, a little short of the thing, and a thing nearer than
that does not move it. By the push above the places a hold cannot tell apart are alike wherever home stands, 2K of them
right round, with K about π/2 times the greatest push over the hold. This K is a limit on how fine, and not a K found
(R1811): only the knocks stop the hold from being as small as you like. It has R1958's form, though the push stands
where R1958 has the fisheye: only the greatest push and the hold go in, and no Cauchy, and the 2K places the hold cannot
tell apart come out of the two, each an equal share of the Cauchy wherever home stands (computed;
`runs/r1958-hold/check.py`). What is compared is the push against what the thing can absorb, not the fisheye against its
noise (R1876), so this K is a ceiling and not the K at which a thing holds. So where home stands, taken by itself, tells
log₂ 2K bits at most, what one write of K places keeps right round (R1821; R1955), and waiting tells no more. It is
somewhat less, since a thing just across gives no push either, and home cannot tell it from a thing at home: from a
start anywhere, 1.2 bits for 2 at K = 2 and 3.7 for 4 at K = 8 (computed; `runs/section-15a-cold/check.py`).

*What is kept so.* Home gets there without a jump, and where it stands is one of K only when told against another ring.
So this is not §5's cycle, which keeps one place of the K at each read. Held by friction, home goes again once the thing
is far enough off. What is held for good has no next read, as with grains that turn to the earth's field in still water
and are then caught in mud. All of it is laws of motion put in, and it is one way and not a showing that every write is
kept so. The mechanics is classical, and the reading was not searched for (`runs/next-home/check.py`;
`plans/next-home.md`). *A compass that sticks* (`sticky-compass.html`) shows the drawing in, what the hold costs and
what it is for.

**A ridge** (R1835). One place of the K can be kept with a jump, once. Set a ball just on top of a round hill with
hollows evenly about it, one to a slot, and push it toward the thing. Let nothing knock it, its motion be passed on at
once, the push be the same all over the hill and the land alike on both sides of every edge. Then it falls into the
hollow of the thing's own slot, however weak the push: on an edge only the push acts across, and it acts toward the
thing. What jumps is where it ends, since two things close by on either side of an edge send it to different hollows.
(The hollows right round are the 2K places if the push is alike for (a, b) and (−a, −b); by any other they tell the
relation's sign as well, R1798.) §5a's beam made top-heavy is the case of two, the nexus its edge.

But it has to be set on the ridge more finely than the push is strong. Set off by as much as the push would move it, any
way round, it goes right three times in four with two hollows, where chance gives one in two, and once in four with
eight, where chance gives one in eight (exact, for a top that is round; `runs/section-15a-cold/check.py`). A tenth as
far off, it goes right 98 times in a hundred with two hollows, 96 with four and 92 with eight, and ten times as far off
hardly more often than by chance. And the push has to be more than the knocks: it always falls some way, so a whole bit
is always kept, and it need not be the thing's. Knocked by as much as it is pushed, it goes right 73 times in a hundred
with two hollows, 52 with four and 31 with eight (computed, for a round top, `runs/ridge/miss.py`). And nothing in what
is kept says whether it is the right one: the ball lies in the wrong hollow just as it would in the thing's own. Only
something beside it can tell, such as another read and its write. *A ball on a hilltop* (`on-a-hilltop.html`) shows
both, with a wind for the push.

For another act a ridge must stand where it came to rest, as where a valley's floor forks; lifted back to the first
ridge it has lost the place. And the push goes as what is left over, about half as much at each fork in two. On the
ridge itself no wait makes up for that, since the push and the knocks grow alike there. So against knocks it has to wait
on flat ground before each fork, four times as long as before the last.

*A picture of the whole cycle* is an ideal stream, forking evenly with nothing mixing. What floats goes one way of two
at each fork, and its branch is the next stream, so its share of the flow is doubled, less one if it went past the tip:
the kept half is taken as the whole. That is the handover's doubling on another law. Apart from the nexus its edges are
not those a write lays on the read's density, and two flows are two lots of one stuff (R1688). So it is not a read. The
stream was not found so read in one search, and the rest was not searched for (`runs/ridge/check.py`; `plans/ridge.md`).
*A leaf on a stream that forks* (`leaf-stream.html`) shows it, and what stirring the water does to it.

**What gives way** (R1862). Is there something in the world that holds while a thing goes on, and gives way when it has
gone one place (§5, "When the thing has gone a place")? Yes: a home held in one of a row of like hollows and tied to the
thing. A ring of wire that superconducts is a case that has been watched. The flux through it is the thing. Its count of
times round is home, and rests at whole numbers. As the flux goes on the count holds, then gives way and goes by one,
and it does the same on the way back. In every ring of four sizes, at every warmth tried, it went by one and never by
two (Petković and others 2016). Colder rings, before these, had gone by more than one at a time, as that paper says.

*How far first.* Call the reach G, the number of places the thing gets from home before home gives way. In the rings G
is √(R²/3ξ² + 1/6), R being the ring's size and ξ a length set by the wire and its warmth. That is the authors' law, and
they found the slips where it puts them. So G is one place where R is 1.58 ξ. By their own fits three of the four rings
pass through that, at about a third, a half and two thirds of the warmth where the wire stops superconducting, the
larger the ring the warmer. The smallest is under it at every warmth. So nothing makes G just one place. It is a value
passed through as the wire warms.

*It need not be just one.* Let home go one place whenever the thing is G places off, G a half or more, and let the
thing make no jump. The places are w wide. Then (exact):

- *Home is never more than G places off,* and the record is still the same at any pace.
- *Up to G = 1 home can go nowhere but the next place.* A hollow can hold home only while the thing is within G of it,
  so when one gives way only the next is there to go to. Past G = 1 there is another, and what decides is how home is
  slowed.
- *What home is off by,* in the mean square, is (G² − G + 1/3) w² for a steady thing and (G² + (1 − G)²) w²/6 for one
  that goes by chance. At G = ½ both are w²/12, which is the quantization loss alone. But there a thing that goes by
  chance, once at the edge, has home going to and fro without end.
- *At G = 1 each act tells most.* A thing that goes by chance goes on or turns back alike, so an act leaves a whole
  bit; at any other G it leaves less. And of all G this one leaves home the least off for as many acts.

So the loss is what home is off by at the least reach, and for a thing that goes by chance the rest is what is paid to
have fewer acts. A steady thing makes as many acts at any reach, one for each place it goes, and gets nothing for the
rest. For the one that goes by chance one place is the best bargain, and for the steady one a half is.

*Two more of the kind.* A point drawn over a crystal's face by a spring sits in one of its hollows and goes to the
next. There G is one place when the hollows' depth over the spring's pull is 4.603, and near that, 4.604, is where
slips of two places are known to begin (Medyanik and others 2006, as a review gives it). The two are one number for
the reason just given. And the hollows can lie right round, as the like easy directions of a magnet in some crystals
do. Turn a field round it, and home goes from each to the next, either way round, so K of them come to what lies
across. With six right round, K is 3, and G is one place when the field is 0.24 of the one that nothing holds against
(computed; no measurement of single steps was found, and real crystals are more mixed). A block that drags on a table
is not of this kind. It has no hollows, and goes only part of the way to the thing, two fifths if the hold when it
moves is four fifths of the hold at rest.

*What is kept* is where home now is, and nothing else. That is enough, since with K held the next read is taken from
home alone. As with the grain of dust, the sides are not kept one by one.

*What it does not show.* The size of a place is the wire's or the crystal's, so it is put in by the thing and is no
ratio of the read's. The flux and the spring are lines, with no place across; only the magnet's ring has one. Knocks
spoil the sameness at any pace: a home that is shaken gives way early if it is left long enough, so a rest does leave
something, and home goes to the nearest hollow and no nearer. The rings are built. It is a case for a thing that moves,
and it gives no beat. Jumps at a set reach are well known (play, or hysteresis), and the ring's and the spring's laws
are the authors' and textbook. Whether what is said of G = 1 is stated somewhere was looked for once and not found,
which is thin (R1806; `runs/gives-way/check.py`; `plans/gives-way.md`). *A marble on an elastic* (`marble-elastic.html`)
shows it, at any reach, and what shaking does to it.

**Hollows that are shaken** (R1862, R1895). By "What gives way" a thing that holds still brings no read. Shake the
hollows and it does. Say home sits in a row of like hollows a place apart, tied by a spring to a thing at x, and is
shaken by T, so that it goes from a hollow n to a next one at the paces of a shaken thing (put in). Then each going is
a read with an answer that leans: home goes up rather than down with the share 1/(1 + e^((n − x)/T)) (exact).

*The record closes in, and needs no clock.* The paces cancel out of that share. So the order of the goings tells where
the thing is, and how long home waited is not used, if T is the same throughout. At T = 0.2 the record is off by 0.067
of a place after a hundred goings, 0.021 after a thousand and 0.0068 after ten thousand (computed, on 300 made runs
each). That is half a bit for each doubling of the goings, where the layer of rock leaves a bit an act.

*Home does not.* Taken by itself it does worse than unshaken: off by 0.20 of a place squared at T = 0.2, on the mean,
where unshaken it is 1/12. So the goings have to be kept, or weighed. Of seven sizes of shaking tried, 0.2 asks for
the fewest goings at the worst place of the thing, 61 for a tenth of a place. At 0.05 it is 5,507, since home hardly
turns to the far side, and at 1 it is 503. The size has to be known: taken a tenth too large, a thing at 0.3 is told
as 0.313.

*What it does not give.* The places stay as wide as the hollows and home goes to no middle, so it is not all of the
write. The record tells the thing from the row of hollows, and is no closer than the row stays put ("What a record is
told from"). That noise lets a coarse scale tell less than one of its steps is dither, and old (Gray and Neuhoff
1998), and the paces are textbook. That the order alone does it was not found stated on one search, which is thin
(`runs/shaken-ring/check.py`; `plans/shaken-ring.md`).

**A size from the thing** (R1852). In §5's "What could fit the step" the size of home's step is told by two kept places
in a row, and changes by shares of itself. It can come from the thing instead, in two ways.

*Home of the thing's kind.* Say home is a thing of the same kind as the one it follows. If the one goes by hops of one
size, so does its like, and the step is right because the two are alike. Say the answer comes by shares, the more often
from the thing's side the farther off it is ("A grain of dust"). If home alone leans, that step is the best such a home
can do. If both lean, as two alike would, they keep closer, and a home whose hop is 0.41 as long does better by a sixth,
by the mean of the squared distance. How strongly it leans to the thing is still put in. Two copper atoms on copper have
the step, hopping by whole spacings of the crystal and no other way (Knorr and others 2002), and do not have the lean:
their hops lean toward a distance, a ring four or five hops round the other atom, and not toward each other (worked out
from their curve, `runs/two-atoms/check.py`; `plans/two-atoms.md`).

*The thing pushing on the ends.* Say each write parts a piece at its middle and keeps the half the thing is in, and
between reads the thing pushes along any end it meets. The piece then always holds the thing and settles at a width of
about 0.59 σ, with nothing told and no shares put in. After a read its middle is 0.32 σ from the thing, where sides
alone, by the step σ, give 0.77 σ. Before the next read the thing is 1.05 σ from that middle, against 1.26 σ, and 0.65 σ
from the middle of the piece as pushed, where the next write will part it (computed; `runs/section-15a-cold/check.py`).
It does better because it is more than the write: a pushed end keeps how far the thing has gone. Nothing was found that
parts a piece at its middle again and again with the thing loose in it (`runs/fit-step/check.py`; `plans/fit-step.md`).

**Ripples under a wave** (R1855). The layer's places are kept no wider than home's last step, for a thing that holds
still. Is there anything in the world whose places are kept so for one that moves? §5's "K from home's last step" asks
for three things together: a place is kept and home goes to it, the next places are no wider than a step because of
that step, and the step is home's. The second is met. A wave moves the water at the bottom to and fro, and the sand
lies in ripples. While the wave is not too strong for the grain, their width is a fixed part of the water's whole
stroke, about 0.65 of it (Miller and Komar 1980, as cited in Wiberg and Harris 1994), whatever the grain or the beat.
The stroke is what makes it so, by the eddy it leaves behind each crest. And let the stroke fall far enough, and a new
ripple grows between each two of the old, so each hollow becomes two (Hansen and others 2001), as a write's places are
cut when K doubles. They follow many strokes and not the last: in one tank a new crest took a quarter of an hour to
come up, some 700 strokes (Nienhuis and others 2014, read in part).

*What is missing* is that the stroke is the wave's. Which hollow a grain lies in changes nothing about the next stroke,
so the width follows a step, and the step follows nothing that is kept. It is no cycle. Were the step home's, sand's way
would do. In one sand the ripples held while they were 0.565 to 0.725 of the stroke, and past either end some were made
or lost (Andersen and others 2002). Places held so, inside that band of home's step, settle at a loss of 0.036 to 0.039
of what the move takes, for four ways of moving, and 0.035 to 0.039 with a new width at every read (computed). So the
ratio need be neither 1 nor held exactly.

*Others have a part.* Two rough faces of broken rock have no size of their own over a wide range, and after a slip the
gap between them has a pattern as wide as the slip, in proportion (Auradou and others 2006). There the step is the
faces' own, but it goes with the push and not to a place kept. The columns of cooled lava are as wide, in proportion, as
the steps their cracks went in by (Goehring and Morris 2008, the abstract), but how fast the lava cooled set both. So a
width that follows a step asks for little, since a stroke leaves a mark as long as itself where the stuff has no size of
its own near that length. The loop is the hard part, as in "A size from the thing". And sand stops at its grain. It
rests on eight searches, with one paper read and two read in part (`runs/step-wide/check.py`; `plans/step-wide.md`).
*Ripples in sand* (`sand-ripples.html`) shows the hollows cut in two and joined, and what is missing: whose the stroke
is.

**Marks of its own making** (R1858). The ripples have a width that follows a step, and the step is not home's. Say
home's own move makes the places, as each break does in the layer. It goes from one place to the next and leaves a
trough as long as the step, so the ground it came over has two ends, the old home and the new. At each read it is told
which side the thing is on, and goes to the middle of the ground between home and the nearest end on that side, where
two ends that push alike balance.

*Coming back, the step halves,* and no width is put in. The trough is as long as the step because it is the step. So it
goes as by the ratio 1 of §5's "K from home's last step", with one of two places told at a read and no more, and it does
not give the narrower places of "Half the last step". What is put in, beside the side being told, is that only the
nearest end on each side pushes, and the two alike. So for a thing that holds still the loop closes by itself, a whole
bit a read while the ends last: 1.1 × 10⁻⁶ off after 20 reads, where 2⁻²⁰ is 9.5 × 10⁻⁷ (computed). The ends are the
record, kept in the ground (R1836). The layer of rock is this case, each break an end of its own making (R1849).

*By itself it can only narrow* (exact). A place between two ends is no longer than the longest stretch gone over. So
the ground gone over tells how to come back and never how far to go on, and a thing that moves is lost. Something else
has to make the step longer over new ground, as the larger share does in §5's "What could fit the step". And the ends
have to fade, since home stops at each old one it meets: with the step made longer by a half, the mean square off
after a read is 1.7 times the move's where an end lasts one read, 9 where it lasts three and 45 where ten. That best
is 1.64 σ off before a read, the move's own square being added in, where shares picked freely give 1.44 and the best
step, told, 1.26 (computed). For a thing that holds still it is the other way, and the longer the ends last the
better.

*A whole row of marks* does the reverse. Say a move leaves a row of hollows all about where home stopped, each a part f
of the step wide, and home lies at the bottom of one. For a thing that moves nothing more is put in, if f is under 1. At
0.625 of the step, where new ripples came in one sand, the mean square off settles at 0.062 of the move's, for moves by
a bell, and at 0.42 for a thing that rests nine reads in ten (computed). At f = 1 the row never gets finer (exact). But
once the thing holds still home is soon told no more, 1.4 bits in all at 0.625, since the thing lies in home's own
hollow and home does not move. So home has to be at an edge of its places, as it is in the write's rule, and an edge has
to be held ("A ridge").

*In the world* nothing was found that does this for a thing that moves, on six searches of summaries, which is thin. A
drop that bounces on a shaken liquid is steered by the waves of its own earlier bounces, and they fade over a time the
shaking sets (Fort and others 2010, searched for these lines). So a loop through a thing's own marks can be had. But
people make it, the waves' width is the liquid's and the shaking's and not the step's, and it is told of no other
thing (`runs/own-marks/check.py`; `plans/own-marks.md`).

**A step that grows** (R1859). Home's own marks tell it how to come back. Going on over new ground wants a longer step,
and something in the world gives one. Take a thing held by a great many small contacts, each letting go at a strength of
its own, weak ones and strong ones alike in number. A small push frees the weakest, and more push the same way frees
more, so the distance gone is as the square of the push added since the start. Let each write add one like push toward
the thing. Then home's steps the same way are 1, 3, 5, 7. After a turn every contact has first to be turned round, which
takes twice the push, and the steps start small, ½, 1½, 2½ (exact). Nothing is kept for it but how each contact stands.
This is Rayleigh's law of 1887, first found for iron in a weak field, and some of the iron-bearing grains in rock follow
it (Hamilton and others 2024, searched for the law).

*How well it follows* a thing that moves. Say σ is the spread of the moves, counted in home's first step. Home is off
before a read by 2.4 σ at a σ of 1, 1.9 at 4, 2.1 at 16, 2.9 at 64 and 4.5 at 256, and by about that for four ways of
moving. A step always the same gives 1.3 at 1 and 12 at 16. So one size serves a wide range of moves (computed). But
the steps grow by adding and not by shares, so a distance D takes the root of D reads, and far past the best place
home is off by about the third root of σ, in σ (argued; "A fall toward a sheet"). The shares of §5's "What could fit
the step" have no size and give 1.44 at every σ. And the steps grow only until the strongest contact has let go. A
thing that holds still is not closed in on: that has the marks of the passage before.

*What is still put in* is the push. In rock it is a field from outside, and nothing there gives one like push at each
read toward the side a thing is on, or keeps the pushes added up. If each came and went the steps would not grow. The
grain of dust keeps every arrival, but as a step it has taken and not as a push (R1846). The plain part that goes beside
the square in Rayleigh's law was left out of the sums, and it would make the first step larger. So what is left is not
the step but what pushes home toward the thing and holds what it has pushed, and the next passage takes that up. A body
on ice also goes by steps that grow, 1, 2, 3, but a turn does not shorten them, and it swings past. This rests on seven
searches of summaries, which is thin (`runs/growing-step/check.py`; `plans/growing-step.md`). *A leaning stack*
(`leaning-stack.html`) shows the steps, and what is lost when nothing sticks or the pushes are not kept.

**Home as a wall** (R1861). What gives home a like push toward the thing at each read, and keeps it? One thing can do
both. Let home be a wall, with something coming from the thing at each read and staying on the side it fell. Then the
wall itself tells the side: what comes from the left stays left. And it keeps the pushes, since what each side has
gained is still there at the next read, one side less the other. They are alike where what arrives is alike. So
nothing more has to be put in for either (argued). Which way home goes is not free. What arrives has to *pull*, or the
thing has to *take* from its own side. What only presses, as gas let into a room does, drives home away from the
thing.

*It need not be a perfect wall.* Let home be held by a great many small contacts, as in the passage before. With one
part in 100 of what is kept lost at each read, and the thing staying within a quarter of the farthest home can go, home
is off by 2.2, 1.7, 2.0 and 2.9 σ where σ is 1, 4, 16 and 64 of its first steps, against 2.4, 1.9, 2.1 and 2.9 with all
of it kept (computed). What is lost is reach. With a share λ lost the pushes never add to more than 1/λ, so home can go
no farther than 1/λ² first steps from where it began, 10,000 at one part in 100. A wall that presses back as it goes
loses the growing step instead: by a hundredth of a push for each first step gone it does as well, and by a whole push
it is 11 σ off at 16.

*The crest of an ice sheet comes nearest.* Snow falls to one side of it or the other and stays, till the flow has
carried its mark away, and for the place of the crest that takes about 200 to 350 years at Siple Dome in Antarctica
(Nereson, Hindmarsh and Raymond 1998, the abstract read). The crest there has gone toward the snowier side (Nereson,
Raymond and others 1998). A slow growth in the lean of the snowfall would do that, and so would a change at the ice's
edges, and neither paper says which it was. Three things are missing. When the crest has moved the next storm still
comes from where it came, so nothing tells it that it has passed a thing. Its step does not grow. And storms are not
alike. So a growing step (rock), a push told by the side and kept (ice, nearly) and an answer that turns once home has
passed (the grain of dust) have each been met alone here. The next passage has them together. This rests on eight
searches, which is thin (`runs/what-pushes/check.py`; `plans/what-pushes.md`).

**A fall toward a sheet** (R1865). The three parts are met together in one plain case. Let the thing be a wide flat
sheet, and home a body that it pulls. Such a pull is alike at any distance, so it tells the side and not how far. *The
step grows*: from rest the body goes 1, 3, 5, 7 in the reads that follow (exact). *The push is kept*: the body's speed
is the pulls added up, and nothing else has to hold them. *The answer turns*: once the body has gone through, the
sheet pulls the other way. That alone goes to and fro without end. But let the sheet take a share of the body's speed
at each passage, leaving q of it. Then the body goes out q² as far after each, ¼, 1/16, 1/64 with half the speed left
(exact), and it closes in on a sheet at rest. A sheet that goes on evenly is the same as one at rest, since what is
taken is of the speed against the sheet (exact).

*How well it follows* a sheet that moves by chance, σ being counted in the way the body goes in one read from rest. Let
each move be made in one jump between two reads. With half its speed taken at a passage it is off before a read by 1.4 σ
at a σ of 1, 2.2 at 4, 3.8 at 16 and 6.6 at 64, where the contacts of "A step that grows" give 2.4, 1.9, 2.1 and 2.9
(computed). So it does better for small moves and worse for wide ones, and the more is taken at a passage the better.
Both have a size. In T reads either home can go about T², and the thing wanders about σ√T, so the two meet at a T of
about σ to the ⅔, and home is off by about the third root of σ, in σ (argued). The runs come near that far out.

*A move drawn out is easier to follow*, up to a point. Let the sheet be where it was at every read, and go from the one
place to the next evenly instead of in a jump. What is taken is of the speed against the sheet, so it now carries the
body along. With half taken the body is off by 0.6, 1.2, 2.1 and about 5.6 σ, at a σ of 1, 4, 16 and 64, where the jumps
give 1.4, 2.2, 3.8 and 6.6. But the more is taken the better holds no longer. With all of it taken the body is off by
0.6 σ at a σ of 1, and by 2.4, 11 and 46 at the others, far worse than for jumps. It leaves each passage with the
sheet's own speed, and by the next read the sheet has another (argued; the figures computed, `runs/two-parts/drawn.py`).

*In the world* a star or a black hole that goes round a great mass on a tilted path, through a disc of gas twice a
round, is nearly this. By theory the gas takes a share of its speed against the gas, near enough the same share each
time on a path that is nearly round (Vokrouhlický and Karas 1998), and in simulations of black holes the tilt lost at a
passage is in proportion to the tilt there was, while that is small (Whitehead and others 2025). Bursts of X-rays from
two galaxies may be such passages, as those who timed them take them to be, and the time between them is getting shorter
(Xian and others 2025); other readings were not looked into. But the pull there is mostly the great mass's and grows
with the height above the disc, so it tells how far as well as which side.

*It is not the cycle.* No place of the K is kept, and no width gets narrower. The pull never stops, so there are no
separate reads, and the read in the figures is a length of time put in. And home goes on between, which is the other
home of the first page's table (R1863). So the three parts are enough to follow a thing, and they are not a read–write
pair. What is not found is still something that does all of the write's rule for a thing that moves (R1895). This rests
on eight searches and no paper read whole, which is thin. The mechanics is classical (`runs/two-parts/check.py`;
`plans/two-parts.md`). *A marble in a folded card* (`folded-card.html`) shows the fall: a slope as steep all the way for
the sheet's pull, and felt in the fold for what it takes.

**The stretch in the world** (R1832). The handover stretches a kept place over the whole, and for a place that is held
that is put in (§5, "What the next read is", "A turn gone through again"). So is there something in the world that
stretches a thing so, act after act? The ideal stream of "A ridge" doubles a share at each fork, if nothing mixes. A
thing that meets its like is related with itself, (a, b) going to (a² − b², 2ab). Machines built on that do the doubling
at every cycle, near enough, whether or not anything is kept (Kuznetsov 2005, by computing; Kuznetsov and Seleznev 2006,
a circuit). Of things nobody built one case is known, on a thin search, and in a model: the Mixmaster, in which space
shrinks toward a beginning by turns (Misner 1969; Belinskii, Khalatnikov and Lifshitz 1970; neither opened). The rule
from one turn to the next takes a ring twice round itself, the other way about (Brehm 2016). It has not been observed,
and its stretch is uneven, from 1 at three places to 3 at three others, so the even weight is not kept (exact;
`runs/stretch/check.py`, `runs/section-15a-cold/check.py`; `plans/stretch.md`).

**What a record is told from** (R1869). A record tells where a thing is from a start that is knocked less than home, and
that start is brought (§5, "Two writes, two questions"). What in the world could be one? A heavy thing is moved less by
the same knock, but it is an amount and gathers them, so that only puts it off. A held thing falls back after each
knock, as a magnetic grain in cooled lava does (Néel 1949), and that is a kept place (§5, "What keeping a place is for";
R1867). The best case found is to be one of many tied together. Tie each thing to its next ones by like springs and
shake them all, and ask how far two of them are out of step, by mean square. In a row it goes as how far apart the two
stand, as an amount gathers knocks in time. In a sheet it grows slowly and without end. In a block it comes to a fixed
amount however far apart the two are, 0.51 against 0.33 for next ones, where next ones in a row are out by 1 (computed;
Mermin 1968, and for the sheet see Illing and others 2017). No part of a block is at rest, and none is preferred, and
still far parts tell the same place. Where the block itself stands nothing in it tells. The springs are put in, and
relation space gives none of this.

*In step* shows it (`in-step.html`, `runs/in-step/step.py`): beads tied in a row, a sheet and a block, all of them
shaken, and two of a line picked. A thousand and more apart, those of a sheet are out by 2.72 and those of a block by
0.505. The ties to the sides need not be as strong. At a tenth as strong a block still comes to a fixed amount, 1.96,
and a sheet still has none. Cut, both are rows. Move every bead of the block alike and no two are further out of step.

*A case and a warning.* A pile of lava flows is a case of a record and its start together. Each flow's grains are caught
along the earth's field as it was, and the rock is what every direction is told from. It is a record and no cycle, since
no flow sets the next. The warning is the hot place under Hawaii. It was taken to stay, so that the sea floor's going
could be told from the chain of volcanoes it made. The lavas' own magnetism then said that it had most likely gone south
itself (Tarduno and others 2003; the abstract read, and some dispute how much). The chain alone could not say so
(`runs/what-stays/check.py`, `runs/section-15a-cold/check.py`; `plans/what-stays.md`).

**A body that grows** (R1899). A record can be weighed without being kept. Let a body take in everything that hits it,
and let the thing told be the middle speed of what comes, which holds still. Home is the body's own speed. Each hit
moves it by less as its weight grows. Say it begins as heavy as one hit. Then at the nth of n like hits its step is
1/(n + 1) of the gap, by the number of hits and not by the time, and its speed is the plain mean of them all and its
first (exact). Nobody averages. Nothing is left in it of any one hit: the same hits in another order give the same
body (exact).

*Home and its last step do as well.* Where each hit tells only the side it came from, a K of 2, let the first push be
1.25 of a knock, which is put in, and let a step of s, as a share of that push, be followed by one of s/(1 + s). That
is ½, ⅓, ¼ and so on, with no count kept. After a thousand reads home is then 0.040 of a knock off, and the whole
record weighed is 0.040 off too (computed). So the record is one way to tell a still thing ever more closely, and not
the only one (§5, "Two writes, two questions").

*A running guess* sets the two side by side on the same looks (`running-guess.html`, `runs/growing-body/guess.py`). A
stick's end is told only by whether it is longer or shorter than the guess, each look jolted, the first guess about a
jolt off. After a thousand looks the guess and its last step are 0.039 of a jolt off, and the whole list of the same
answers, weighed, is 0.039 off. It is the next step that does it. With each step half the last the guess stops 0.59 off,
though the list still tells the end to 0.042. With every step the same it is 0.70 off for ever, and does not fall behind
a stick that grows, as the shrinking step does and the list with it. From eight jolts off the two are not level: after a
thousand looks the guess is 0.51 off and the list 0.05 (computed).

*Its limits.* The longer it has gone on the slower it is to follow: once the thing moves it falls behind without end,
and from far off it hardly comes there. The knock here is in each hit. Where home is itself knocked in its speed by as
much at every act, it wanders off, 18 knocks after a thousand (computed), and a start knocked less than home is needed
after all (R1868, R1869). And hits of all sizes spoil it, since a few great ones hold most of the weight, as a
planet's spin may be by chance for that reason (Dones and Tremaine 1993, as told by Visser and others 2020). It keeps
no place of the K, so it is no cycle, and what is not found is what it was (R1895). The mechanics and the shrinking
step are classical (Robbins and Monro 1951; `runs/growing-body/check.py`, `runs/growing-body/after.py`;
`plans/growing-body.md`).

## 15b. The primes in the same terms

a and b are whole numbers here, and nothing is measured: it is exact arithmetic and no physics. §6a has what is needed
of it. The K-fold is a relation related with itself K times, its edges are the ratios it sends to the join, and laying
them exactly costs Euler's φ(K). This section takes that arithmetic to the primes: ten classical results said in these
terms, the density where size is taken at a prime, why the prime ratios are as they are, and what changes with three
members and more. The results are classical, but for one constant that was searched for and not found stated (the lean
of the Farey neighbours), and what the series adds is the reading. The primes changed no premise (§6a, "What the
primes changed"; R1800), and agreement with number theory is about the mathematics and never about the world (R1652).

**Five classical results in these terms.** Each was worked once, and none is a result of the series; what the reading
adds is the roles (`plans/calibrated-capacity.md`).

*Fractions factor one way under relating.* Every fraction is, in one way only, one of the four exact points (home, the
nexus, the horizon, the nexus mirrored; why four, §6a, R1785) composed with whole multiples of prime ratios, one for
each prime that is a sum of two squares: 1/2 for 5, 2/3 for 13, 1/4 for 17, 2/5 for 29 (Fermat; Gauss 1832; Tan 1996;
exact on 1,960 ratios). The sums of two squares weigh a and b alike, which is the thumb at 1 (§2, "Its thumb is 1"):
with one of a counted as t of b, relating would be (s + u)/(1 − su/t²), the ratio that composes with itself to the
horizon s = t and not a = b, and the sums t²a² + b² (checked in fractions). So 1/3 is the nexus less 1/2, 1/5 the nexus
less 2/3, and Machin's identity (§11) is the one prime ratio 2/3 cancelling (Størmer 1897).

*Euler's product for φ is the price list of passes.* The first pass at a prime p costs p − 1, each later pass at p
costs p, a root of that degree, and passes at different primes multiply: at 2 the first pass is free and each later
one a square root, which is the handover (found so for sixteen K to 30).

*Fermat's little theorem is how soon an edge comes back.* Where K and M share no factor, an edge of M slots returns
under the K-fold after as many passes as K's order among the remainders of M, never more than φ(M): at K = 2, three
passes for M = 7, five for 31, seven for 127. The M slots here go right round. A write's M slots, from home to the
horizon, have edges between those as well, and at an even K the edges between go over to the others and do not come
back, seven of the thirteen at K = 2 and M = 7. For how many primes the handover visits every edge is Artin's
conjecture, open; of the 9,591 odd primes below 100,000 it does for 3,603, a share 0.3757 against Artin's 0.3740
(Hooley 1967).

*Archimedes' polygons are the calibration.* K times the first slot's width is a quarter of the 2K-sided polygon drawn
round the circle; by the handover's square roots alone it closes on the total by a factor of 4 a pass and reaches it
at no K (Archimedes; Viète 1593).

*The total knows the primes.* Half the total is a product over the odd primes, p/(p − 1) for each that gives a prime
ratio and p/(p + 1) for each that gives none; that its value is π/4 is the same fact as the factoring being of one
kind (Dirichlet 1839), so the one number a read lacks is fixed by the arithmetic of what counts can name.

**Five more, the same way** (`plans/calibrated-capacity.md` §7). These are classical too, and none is a result of the
series.

*Quadratic reciprocity is two throttles on each other's edges.* For an odd q, call the ratios the q-fold sends home
q's edges. The q-fold is the ratio composed with each of them and multiplied out, [q](s) = s · Π (f ⊕ s)(f ⊖ s) over
q's positive edges f, which themselves multiply to √q. Whether q is a square among the remainders of a prime p is the
sign of the q-fold on p's positive edges (Gauss's lemma), so it is a product over every pair of an edge of p and an
edge of q. With the two changed about, relating keeps its value and taking back changes its sign, one sign a pair, and
that is the law (Eisenstein 1845, who has it in sines and remarks that tangents spare a constant; so for the 240 pairs
of odd primes below 60).

*In three members a direction and a turn part.* With two members a pair is both, and the arithmetic above is the
arithmetic of pairs. With three, a direction of whole parts is a triple and a turn a quadruple: every whole number is
the norm, the sum of the squares, of a turn (Lagrange 1770; Jacobi 1828 for how many), those of the form 4^a(8b + 7) are
the norm of no direction (Legendre 1798), and turns do not commute. With the renaming of the members as a turn of norm
1, the half point, turns factor one way for each order of the primes, and hold the sixth turn (below, R1791, R1797).

*Farey neighbours are a unit fraction apart.* Two fractions p/q and p′/q′ differ under relating by (p′q − pq′)/(qq′ +
pp′), and neighbours among the fractions to a height N by 1/(qq′ + pp′), whose weight is the slot between them. So
counting lays slots too, about 3N²/π² in the near field, with no root and not from the map. Held against the map they
fall short of equal slots by a lean that tends to 0.42154 bits whatever N: 0.39051 the count's own, (ln(3/π²) +
12ζ(3)/π²)/ln 2 (from the even spread of neighbours' heights, whose law of gaps is Hall's, 1970, found again by Kargaev
and Zhigljavsky 1997; the constant was searched for and not found stated), and the chord's 0.03104 (§3), the chord being
the slope taken from the nexus (§2, "Comparing is the ratio told from the nexus").

*The total can be counted.* The pairs of whole parts to height R, over R², close on half the total (0.78539814 at R =
10⁵), a third route beside declaring it and laying it; how fast is Gauss's circle problem, open (Hardy 1915; Huxley
2003).

*The lemniscate reaches its end and has no fractions.* It is worked in §2, "What each premise gives". So the pair and
the whole-number throttle are any composition's that leaves no place where it was, and the fractions, with the prime
ratios, are what recombining a and b gives.

**The same density at a prime.** The identity that makes the density the weight relating leaves unchanged is algebra,
so it holds however size is taken, so long as size respects multiplying. Take size at a prime p, a number small as p
divides it more often (Hensel 1897): the weight relating leaves unchanged is ds/|1 + s²| again, with that size. What it
is like turns on whether −1 is a square at p.

*Where −1 is not a square* (3, 7, 11, …), relating leaves no ratio where it was, the total is proper, (p + 1)/p, and
the p + 1 classes of ratios by their remainders are equal slots, with p more in each at every further pass: slots named
by fractions at no cost, where on the line only K = 2 is (§6a).

*Where it is* (5, 13, 17, …), two ratios are left where they were, the w = (1 + is)/(1 − is) of §5 is a number there
and turns relating into scaling, and there is no total: every shell about a fixed ratio holds (p − 1)/p. Those are the
primes with a prime ratio, and the prime ratio is the fraction whose composing is one step of that scaling at its own
prime and moves no shell at any other, so a fraction's factoring into prime ratios is its shell at each.

*Every ratio is an edge.* At p the (p + 1)-fold, or the (p − 1)-fold, sends every ratio home. The handover there is
two-to-one and lands on half the ratios only, and after as many passes as 2 divides p ± 1 it loses nothing more, so the
cycle of §5, a fair which on every pass, is had with size taken on the line and not at a prime.

*The total over the primes.* The product for half the total is the weights multiplied: π for all slopes, 2 at the prime
2, and for each odd prime its total or one shell come to 8, a whole number (Dirichlet 1839: the four exact points, and
fractions factoring one way).

*What is painted at a prime* is numbers by their remainders, and the primes are an even paint there, as their prime
ratios are on the line (Dirichlet 1837; Hecke 1918, 1920; GPD): how fast that paint's lean falls away is the open
question about the primes, and it is the paint's, never the stage's (R1699).

*A prime is a K.* The whole numbers are taken K at a time by their remainders: K equal slots, fixed from K alone
however far the numbers go, and a ring, the first slot joined to the last, on which slots are added and multiplied
with no count of how many times round (Gauss 1801); that count, where it is kept, is what the next act takes, a digit
an act. The join and its crossings are the ones the line has at the horizon (§5, "What crosses the join"; the slot by
signs, R1697, R1700).

*None of this needs numbers.* A ring of K places holding fruit closes the same way, and the numbers are a paint on the
ring as the fruit would be.

*A ring of K* is its primes' rings, side by side and one after another, in one way: a ring of six places is a ring of
two and a ring of three turned together, so which K split is the rings' own.

*Packaging adds and the cycle multiplies* (R1795). Members packaged as one member of another add: m members in a package
that is one of n make m + n − 1, and N members always make N − 1 relations of two, however they are packaged (§2), so
the primes have nothing to say of it. Writes taken one inside another multiply. A write of K₁ slots whose kept slot is
laid out as a whole, which is the relation related with itself K₁ times, then laid in K₂ slots, is a write of K₁K₂
slots, for any factoring, and the order goes into the record as digits: (7, 5) is in slot 2 of 6, recorded (0, 2) read
two then three and (1, 0) read three then two. The same slot is had in no order exactly when the parts share no factor,
as a ring of six is rings of two and three turned together (above): K₁ slots of the relation related with itself K₂
times, and K₂ slots of it related K₁ times, each give the slot's remainder, and together the slot, one way. The finest
split in no order is into K's prime powers, one way; a prime power can be had only in order, so a byte is eight
read–write pairs at K = 2, each of the next fold. The cost of laying the edges exactly splits the same way, φ(K) the
product of its prime powers' costs. A read is still one act (R1780): in no order means across acts taken in any order,
never at once. Checked exactly in pairs, the slot counted as crossings (§5, "What crosses the join"), with no angle: 400
relations, K = 2 to 60, every factoring (`runs/prime-share/packaging.py`). This is classical (the Chinese remainder
theorem; Gauss 1801); the reading is the series'. `two-dials.html` shows both: two dials on a chain whose places tell a
third, in no order or one inside the other, beside a package opened in one of its members alone.

*A prime needs no number either.* On a row it is a place no shorter ring lands on (§5, "The tie"; R1715). By itself it
is a ring of places on which every turning other than none takes one place through every place, so fruit of several
kinds, unless all one kind, looks different under every turning, which counted is Fermat's theorem (Golomb 1956). The
stage at p is the whole numbers taken p at a time, carried on without end, where no whole number is far.

*What a capacity costs, at the primes.* The ratios at p are a ring too, of p + 1 or p − 1, its size found from inside
by composing until home returns. The edges of K slots, which cost φ(K) on the line, are remainders at p exactly when
2K divides that count, and that is so at 1/φ(K) of the primes (K = 2 to 16, the primes below five million), the primes
falling evenly in φ(K) of the K slots of a ring: what a capacity costs on the line is how rare the primes are at which
its edges are remainders, and K = 2 is free on the line and at every odd prime.

*What it stands on.* The account at a prime was checked for the odd primes below 200, by exact count
(`plans/stage-at-a-prime.md`). Every piece is classical. No relation space and nothing read is shown at a prime
(R1692); what is shown is the density's form where size is a prime's.

**Why the prime ratios are as they are.** The same arithmetic, one relation at a time: what a prime ratio is, which
primes have one, the horizon and the nexus at a prime, the primes 2 and 3, which thumbs give exact points, what turns
count each prime, and which laws past the quadratic a ring tells. Each piece is classical and named where it is used;
what the series adds is the reading (R1775 to R1779, R1781, R1782, R1787, R1789, R1790, R1799). Why there are four
exact points is §6a's (R1785).

*A prime ratio is one relation.* A relation in lowest terms is two others composed, neither an exact point, exactly when
its **norm**, a² + b², with its 2s taken out, is not a prime (8,706 relations below 120, every divisor tried). (Earlier
rulings and the scripts call the norm a length. A length proper is an amount, and relation space has none; §1.) So a
prime ratio is one relation that is not two composed, nothing being taken out of what the two give (R1775, R1892). Where
something is taken out it can seem to be two: 1/3 related with 1/7 is the ratio 1/2, but the relation they give is (20,
10), and it is (2, 1) only with the 10 both share taken out. Its prime is that relation held against itself with its
names exchanged: (a, b) related to (b, a), the exchange (§5), lands on the horizon carrying a² + b² (R1775). 2 is the
nexus, the same with its names exchanged. Each of 5, 13, 17, … comes from one relation, read the same from either end,
1/2 and 2 for 5, 2/3 and 3/2 for 13 (all 4,783 below 100,000). Each of 3, 7, 11, … comes from none (all 4,808), and is a
whole number on home with no prime ratio. Which primes split is not the relation's but the arithmetic's, whether −1 is a
square at p (above). All of it is classical: the norm, the Gaussian primes (Gauss 1832), and the ratios' free group with
one generator for each prime 4k + 1 (Eckert 1984, with the doubled angle; Tan 1996). The reading was not found in four
searches.

*Why 3, 7, 11 have no prime ratio.* Their ring of turnings holds no quarter turn (R1776). On the line, relating by the
horizon is a quarter turn: twice, it turns home round. At p a quarter turn is a turning x with x·x = −1, and the p − 1
turnings run in one cycle ("A prime is a K", above). Every odd prime has the half turn, −1, but a cycle of p − 1 steps
quarters only when 4 divides p − 1; for 3, 7, 11, 19, 23, p − 1 is twice an odd number, and the cycle halves but does
not quarter. A prime has a prime ratio exactly when it has a quarter turn (all 9,591 odd primes below 100,000). Where it
does, the prime ratio taken at its own prime is the quarter turn: 1/2 is 3 at 5, and 3·3 = −1 there; 2/3 is 5 at 13, and
5·5 = −1 there. Read from the other end it is the quarter turn the other way round, so the two prime ratios of a prime
are the two senses of one turn (R1770). Back again, the quarter turn alone gives the ratio, by Euclid on (p, x) stopped
below √p (all 4,783 primes 4k + 1 below 100,000). The two ratios relating leaves in place at 4k + 1 ("Where it is",
above) are the quarter turns; at 4k + 3 there are none, and the total is proper. One expression does both jobs: 1 + s²
is the denominator of the stage's weight (§2, and at a prime, above), and its zeros at p are the quarter turns, so where
p splits the weight has two places it is not finite, and where p does not split it is finite everywhere (classical: the
norm a² + b² is a²(1 + s²); a reading, not a result). A thumb that is a fraction changes none of it: it splits the same
primes as the thumb 1, those 4k + 1, apart from any that divide it. A thumb whose square is not the square of a fraction
splits others: √3 splits 7, 13 and 19, and not 5 or 17 (R1891). Classical: Euler's criterion, Gauss's primitive roots
(1801), the ratio from √−1 (Serret 1848; Hermite 1848; Brillhart 1972).

*Why the quarter turn is the horizon.* Because relating has no other (R1777). Relating home with the horizon again and
again gives (1, 0), (0, 1), (−1, 0), (0, −1) and home. Relating multiplies the norm, so a turn that changes no norm has
a² + b² = 1, and of the four such relations only the horizon, either way round, squares to home turned round. It keeps
the sense; the exchange is the horizon with b turned round, and reverses it (§5). A prime's ring is relating with that
prime's relation counted as nothing: c + di goes to c + d·x at p, x = b/a, keeping every product and sum, and the
horizon is carried along and lands on the prime ratio, the quarter turn there (3 at 5, 5 at 13, 13 at 17; all 609 primes
4k + 1 below 10,000). Counted at the mirror (a, −b), it lands on −x, the quarter turn the other way round. At 3, 7, 11
no relation short of p counts as nothing, so there is no such ring of p places and the horizon lands only on the ring of
p² places, which stays whole, every relation but nothing having an inverse; at 4k + 1 that ring breaks, the relation and
its mirror both nothing (all primes below 200). On ratios, which forget the sense, the horizon goes half way round, s to
−1/s, and twice brings a ratio home; the quarter turn is a relation's. Classical: a Gaussian prime counted as nothing
gives the ring of p places, an inert prime a whole ring of p² (Gauss 1832; Dedekind 1871).

*Why the nexus is the eighth turn.* Because it halves the quarter turn from home to the horizon (R1778). Relating home
with the nexus again and again gives (1, 0), (1, 1), (0, 2), (−2, 2), (−4, 0), … and (16, 0) at the eighth: twice it is
the horizon. On ratios, which forget the sense, the same step goes a quarter of the way round, 0, 1, ∞, −1 and home
again, so the four exact points are its round. And it is the stage's middle: the stage runs the quarter turn from home
to the horizon, half its weight lies below the nexus, and relating any ratio below the nexus by the nexus moves it on by
half the weight exactly (10,000 ratios, to rounding). Its price is a norm. No relation in whole numbers is an eighth
turn of norm 1, which would need a = b = 1/√2, and the nexus's norm is 2. So 2 is the nexus twice, turned back a quarter
("Why 2 comes from the nexus", below). At a prime 4k + 1 the nexus is 1 + x, and (1 + x)(1 + x) = 2x, the eighth turn at
norm 2 still (every such prime below 100,000). The root of its norm, √2, is there at p exactly when 2 is a square there,
p = 8k ± 1 (all 9,591 odd primes below 100,000), and a true eighth turn is there exactly when 8 divides p − 1 (all below
20,000): 17 has both, 7 the square only, 5 and 13 neither. So the horizon answers to 4 and the nexus to 8. Classical: 2
is a square at p = 8k ± 1 (Euler; Gauss 1801), 2 = −i(1 + i)², the one prime that ramifies, and the stage's weight is
even in angle.

*Why 2 comes from the nexus.* Because at 2 turning round is nothing (R1781). There −1 = 1, so every relation is its own
mirror, and the quarter turn's two senses meet. Where the horizon lands at a prime is a zero of 1 + s² (above): two at
5, 13, 17, none at 3, 7, 11, and at 2 one, counted twice, s = 1, the nexus, since 1 + s² is (1 + s)² there. So both
senses land together, on the nexus, and 2 reads the same from either end where 5 does not. Counted as nothing at 2, c +
di goes to c + d, keeping every product and sum: the nexus and its mirror go to 0, and the horizon to 1, home, the
quarter turn no turn since the half turn is none. On the line, beside home and the horizon, which are turns themselves,
the nexus is the one relation that is its own mirror up to a turn (R1892), (1, −1) being (1, 1) turned back a quarter,
so 2 is one relation twice: of the 610 primes below 10,000 that come from a relation, 2 alone has its mirror a turn of
itself. And 2 enters a norm in lowest terms once at most: the nexus divides (a, b) exactly when a and b are both odd,
exactly when a² + b² is even, and a² + b² is never a multiple of 4 (all 54,635 such relations with a, b below 300). At 2
the four exact points are three, 0, 1 and ∞, the nexus mirrored the nexus itself. Classical: 2 is the one prime that
ramifies, 2 = −i(1 + i)².

*Why the orientation has nothing to hold at 2.* Because it is a sign, same or opposite, and at 2 the two signs are one,
−1 = 1 (R1782). The exchange turns the sense round and relating keeps it (§5). At every odd prime below 200 the exchange
is no relating, so turn and mirror stay two classes and the orientation survives as turn against mirror, positivity
meaning nothing at a prime. At 2 the exchange is the horizon's quarter turn, (0, 1): every mirror is a turn, all six
invertible 2 × 2 tables there have determinant 1, and on the ratios at 2, 0, 1 and ∞, the exchange s to 1/s and the
horizon s to −1/s are one map. A ring of places has a reversal that is a turn only when it has 1 or 2 places (every ring
up to 200), so a ring of 2 places run backward is the same ring run on. This is the prime 2, not K = 2: a write of two
slots has home marked, below the nexus or above, and the reverse read moves every ratio but the nexus to the other slot,
so the read's orientation stays. Classical: in characteristic 2 a determinant's sign is trivial and a reflection is a
rotation.

*Why 2 is a square at 8k ± 1.* Because the line counts eight turns (R1779). The root of the nexus's norm, √2, is the
eighth turn and the eighth turn back added together. Turn the nexus p times and add its mirror turned p times: in whole
numbers the result is +2^((p+1)/2), the root kept, when p = 8k ± 1, and −2^((p+1)/2), the root turned round, when p = 8k
± 3 (every odd p below 2,000, prime or not). At a prime the p-fold keeps exactly the values of the ring of p places
(Fermat, above). The ring of p² places always holds an eighth turn z, and z + 1/z squares to 2; the p-fold keeps z + 1/z
exactly when it carries z to itself or back, p = 8k ± 1, the line's own count. So 2 is a square at p exactly then (all
1,228 odd primes below 10,000). Where the horizon is at p, it is one step shorter: 2 is the nexus twice over the
horizon, (1 + x)²/x, a square exactly when the quarter turn halves into an eighth turn, p = 8k + 1 (all 4,783 primes 4k
+ 1 below 100,000). Doubling counts it too: double each of 1 … (p − 1)/2 at p, and the number carried past the middle is
even exactly when 2 is a square (Gauss's lemma; all 9,591 odd primes below 100,000). Classical: the second supplement
(Gauss 1801, art. 112–116), Gauss's lemma (Gauss 1808), and √2 as the eighth turn and its reverse under the p-fold.

*Why 3 is not counted the way 2 is.* Because the line has no twelfth turn (R1789); three members hold the sixth turn it
lacks (below, R1791). Whether 3 is a square at p is two questions, whether p has the quarter turn and whether it has the
sixth turn, a turning y with y·y − y + 1 = 0; 3 is a square exactly when the two answers are the same, both or neither,
p = 12k ± 1 (all 9,590 primes from 5 below 100,000: 12k + 1 both, 12k + 11 neither, 12k + 5 and 12k + 7 one each). The
line answers the first, since the quarter turn is the horizon (above), and not the second: no relation is a sixth or a
twelfth turn at any norm, every relation with |a|, |b| up to 60 whose 12-fold lands on home or home turned round doing
so already at the 4-fold, an eighth turn (all 480). At a prime both are there: the ring of p² places holds a twelfth
turn z, z + 1/z squares to 3, and the p-fold keeps it exactly when p = 12k ± 1 (all 1,227 primes from 5 below 10,000),
the step that for 2 had a form on the line, the nexus turned p times, and for 3 has none. So 2 is counted by the line
alone and 3 at the prime: the line's eighth turns count −1, 2 and −2 (8k + 1, 8k + 3 for −2; all 9,590), and of what 3
needs they share only −1, the horizon. Reciprocity says it the same way: 3 at p is p at 3, turned round by the horizon
at p. 3 has no prime ratio itself (above), and nothing here makes it one. Classical: the first supplement and the law
for 3 (Gauss 1801), √3 as the twelfth turn and its reverse.

*Which thumbs give exact points.* The thumb's square class decides (R1787). With every ratio b/a with a and |b| up to 40
related by itself up to 30 times: a thumb that is a fraction gives four exact points, at its own nexus, s = ±t (t² = 1,
4, 1/4, 9/4), the stage of thumb 1 told in other units; a thumb of √3 times a fraction gives six, the sixth and twelfth
turns (t² = 3, 12, 27, 1/3, 4/3, 3/4, 1/12); every other thumb gives two, home and the horizon (t² = 2, 5, 6, 7, 2/3).
Over 225 thumbs t² = p/q, p to 30 and q to 12, there is no exception, and the only steps home are 1, 2, 3, 4 and 6, so
no thumb gives a turn of any other order. Naming a as b turns t into 1/t (§2, "Its thumb is 1") and keeps the count,
since t² and 1/t² share a square class: the six-point stages come in pairs the naming swaps, √3 and 1/√3, and the one
thumb it leaves where it is is 1. So the series' four exact points are those of the one stage that has no unit and that
the naming leaves alone. Classical: only the Gaussian and the Eisenstein fields have roots of unity beyond ±1, and a
rational turn has order 1, 2, 3, 4 or 6 (Niven 1956; the crystallographic restriction).

*What a relation space needs to count each prime.* That prime's turns (R1790). With z a q-th turn, add the turns z^a
with + where a is a square at q and − where it is not: in whole numbers the sum squares to ±q, + for q = 4k + 1 (q =
3, 5, 7, 11, 13), as z + 1/z for the eighth turn squares to 2 (above). At a prime p the p-fold sends z to z^p, and
keeps the sum exactly when ±q is a square at p, exactly when p is a square at q, which is reciprocity (each of the
five, all 1,227 odd primes below 10,000). The line's whole relations hold the eighth turns only: of every relation
with |a|, |b| up to 40, the 320 whose 8-, 12-, 20-, 28-, 44- or 52-fold is real are the same 320, already real at the
4-fold. So the line counts 2 and the horizon alone. The stage holds every prime's turns, as the edges of slots laid on
it, the ratios the q-fold sends home, laid at the cost q − 1 (above); the polynomial they solve has q for its constant
term, so q's positive edges multiply to √q, as in reciprocity read on the edges ("Five more", above). So the stage
counts every prime, each at the price of laying q slots, and 2 alone is counted free, by a whole relation. The chain
is relating, the K-folds, the edges of K slots, each prime's root as its turns summed or its edges multiplied, and
reciprocity as the p-fold keeping it: the primes' quadratic laws come from the turns, and the turns from relating. It
is how primes are counted, not made; a prime itself is a K-fold that does not factor. Past the quadratic the turns
still count every law that commutes, and no more (below, R1799). Classical: Gauss's sums (Gauss 1811), Eisenstein's
edges (Eisenstein 1845), Kronecker–Weber (Kronecker 1853; Weber 1886).

*Past the quadratic* (R1799). The turns still count every law that commutes. Sum a prime q's turns in k groups rather
than two, by which k-th powers at q the exponents are (Gauss's periods): the sums solve a polynomial in whole numbers,
and at p the p-fold keeps each sum exactly when p is a k-th power at q, so the polynomial splits there exactly then
(cubes at 7 to 43, fourth powers at 5 to 41, fifth powers at 11 to 41, every prime below 20,000 but one or two at which
a root repeats). Such a law is told by a prime's place on one ring, its remainder, and every law a ring tells is one of
these, which is Kronecker–Weber: a cubic whose discriminant is a square splits by the remainder at 7, 9, 13 or 19, and
one whose discriminant is not by none of the rings up to 400. A law that does not commute is told by no ring. x³ − 2
splits at p exactly when p is a norm a² + 27b² (all 4,784 primes 3k + 1 below 100,000; at 3k + 2 never), and 7, 13 and
31 stand at one place on the ring of three, only 31 = 2² + 27 a norm. A thumb's norms, p = a² + nb², are a ring's law
exactly at Euler's idoneal n, 11 the first that is not (n to 100, on the ring of 4n places); that p divides some a² + n
is a ring's law at every n (R1776), and the thumb's square class does not decide it, 3 and 12 told and 27 not (R1787).
So what a relation space needs to count the laws that commute is the turns, as for the quadratic (above); the rest ask
how a prime is a norm, counted, and that is the Langlands program, open classically. That the three-member relations do
not commute (below, R1792) is another matter and not this one. Classical: the periods (Gauss 1801), Kronecker–Weber
(Kronecker 1853; Weber 1886), the density of each law (Chebotarev 1926), the idoneal numbers and x³ − 2 (Euler; Gauss;
both in Cox 1989), the program (Langlands 1970); the reading is the series' (`runs/prime-share/beyond.py`).

The checks are in `runs/prime-share/` (`check.py`, `no-share.py`, `horizon.py`, `nexus.py`, `two-nexus.py`,
`orientation-two.py`, `two.py`, `three.py`, `turns.py`, `thumbs.py`), and the searches and counts in
`plans/prime-share.md`. Only the first reading was searched for; the rest are readings of results the books have.

**With three members and more.** What the primes ask for once there are more members than two: the renaming of the
members as a turn, how far composition goes, and how a prime splits at three. The sign of a relation, which no read
presents, is §6a's (R1798). That the cycle stays a pair's there, and why, is §5's ("With three members the cycle is
still a pair's").

*Three members have a nexus of their own* (R1791). With three members the renaming a to b to c is a turn, about the
triple nexus, where with two the renaming a ↔ b is a mirror (§5). A renaming that prefers no member changes no norm, so
it is the turn (½; ½, ½, ½), of norm 1: it carries a's leg to b's, b's to c's and c's to a's, three of it turn home
round and six bring it home. In whole parts the nearest is (1; 1, 1, 1), all four parts alike as a = b in the pair's
nexus, renaming the same way at norm 4 = 2·2. The primes ask for the half point too. In two members the farthest point
from a whole relation, (½, ½), lies at norm ½, so a relation divided by another always leaves a shorter remainder; in
four parts the farthest, (½, ½, ½, ½), lies at norm 1, and (1; 1, 1, 1) divided by 2 leaves none shorter (of 20,000
random divisions, 2 fail in whole parts and none with the half points). About the renaming axis, a + b·u with u·u = −3,
whole parts factor 4 two ways, 2·2 and (1 + u)(1 − u); with the half point, 1 + u is 2 times the renaming turn, and
there is one way. With it the turns of norm 1 are 24, not 8, and every odd prime p is the norm of 24(p + 1) turns (all
below 200), 3, 7 and 11 among them, which on the line come from no relation (above). And the renaming is a sixth turn,
the turn the line lacks: three members hold both of the turns 3 needs, the quarter turn about a leg and the sixth about
the renaming axis, where the line holds one (above, R1789; all 9,590 primes from 5 below 100,000). So the half point the
primes ask for is the one the premises give. Classical: the Lipschitz and Hurwitz quaternions (Lipschitz 1886; Hurwitz
1896, 1919) and Jacobi's count (Jacobi 1828); the reading, the renaming as a turn of norm 1 because it prefers no
member, is the series' (`runs/pair-three-parties/half-point.py`).

*Composition stops at eight* (R1792). Relations that compose keeping the norm have 1, 2, 4 or 8 parts and no other, and
each doubling gives something up: on 2,000 random whole relations of each size, 4 parts no longer commute, 8 no longer
bracket freely though x(xy) = (xx)y still holds, and at 16 the norm itself is lost, two relations of norm 2 composing to
nothing. At eight the primes ask for half points again: whole octets have 16 turns of norm 1, and closed with one half
point they have 240, the half points on 14 sets of four parts; whole octets fail to divide with a shorter remainder (184
of 5,000 random divisions) and with the half points none fails; every odd prime p is the norm of 240(1 + p³) turns (all
below 50), where four parts gave 24(p + 1). But there the renaming of the seven members, e_i to e_(i+1) in the triads
e_i e_(i+1) = e_(i+3), keeps every composition and is no relation in it: it has order 7, and the 240 turns have orders
1, 2, 3, 4 and 6 only (R1787), none of them carrying each e_i to e_(i+1). Classical: Hurwitz 1898 for the four sizes,
the integral octaves (Dickson 1923, who counts three systems of them where there are seven, below; Coxeter 1946); the
reading is the series' (`runs/pair-three-parties/eight.py`).

*At eight the half points prefer a member* (R1793). The whole octets close to 240 turns of norm 1 in seven ways, and the
renaming carries each to the next in one cycle, leaving none where it was; no two can be had together, and what all
seven share is the all-alike half point (½, …, ½), at norm 2. The order the renaming leaves alone, the whole octets with
that half point, has 16 turns of norm 1, and there division fails at the farthest points, as with whole quadruples: (1,
1, 1, 1, 0, 0, 0, 0) by 2 leaves a remainder of norm 4. So at three members the premises give the half point and at
eight they forbid it: the primes' clean order at eight is a choice of one member's way in seven. Classical: the integral
octaves, seven of them about the whole octets (Coxeter 1946; Conway and Smith 2003); the reading is the series'
(`runs/pair-three-parties/gap-eight.py`).

*Why three* (R1794). Three is the one count of members at which the renaming of the members is a turn and the turns are
relations. The renaming a to b to … to a, as a table on the legs, keeps the sense exactly when the count is odd (2 to 9
members, by its determinant). The turns compose as relations, a sphere that keeps the norm, only where their free
directions, n(n − 1)/2, match a composing sphere's, 0, 1 or 3, the 7 of eight parts left out because it does not bracket
freely (above): at two members and three, and checked at three on 500 random whole quadruples, each a turn of the legs
and composing as they compose. So three alone has a nexus the premises give (above): at two the renaming is a mirror,
from four on the turns are not relations (the directions of four compose, §5, their turns do not), and at seven the
renaming is no relation. As two alone keeps the stage under the handover (§5), three alone has the nexus as a turn.
Three renamings bring every leg home and the relation turned round (above), as a full round about a leg does: the sign
by which (a, b) and (−a, −b) are one ratio on the line (§5), kept by a turn and not presented by a read (§6a, R1798).
This says why three in the series, not why space has three dimensions. Classical: the turns of three by their half
angles (Rodrigues 1840), the quadruples and their product (Hamilton 1843), the composing sizes (Hurwitz 1898); the
reading is the series' (`runs/pair-three-parties/why-three.py`).

*How a prime splits at three members* (R1797). Every prime splits there. Up to a turn of norm 1 taken after it, each odd
prime p is a norm in p + 1 ways (all below 50, out of its 24(p + 1) turns, above), and 2 in one way, which holds the
three pairs' nexuses, (1; 1, 0, 0), (1; 0, 1, 0) and (1; 0, 0, 1): 2 comes from the nexus here as on the line (above).
On the line 2 splits once, a prime 4k + 1 twice, a relation and its mirror, and a prime 4k + 3 not at all. The p + 1
ways are the p + 1 classes of ratios by their remainders at p (above, "The same density at a prime"): taken at p, a
three-member relation is a table of two rows and two columns, one of norm p sends every pair onto one line, and that
line is a ratio at p, home and the horizon included; each way names one ratio and the ways name them all. A split prime
is a turn of the three-member directions in whole numbers over p, keeping the norm and not mirroring, 12(p + 1) of them;
(1; 1, 1, 0) turns the legs to (1/3, 2/3, −2/3), (2/3, 1/3, 2/3) and (2/3, −2/3, −1/3). On the line a turn over p comes
only at the primes 4k + 1. That kept places tell such a turn apart is not shown. A norm factors one way once the order
of its primes is chosen, and the other order gives other factors: (1; 1, 1, 0)(1; 2, 0, 0) = (−1; 3, 1, −2) is (−3/2;
−1/2, 1/2, −1/2) then (1/2; −3/2, 1/2, 3/2) with 3 first, and (−2; 0, 0, 1) then (0; −1, −1, 1) with 5 first (seven
orders checked, from 3·5 to 13·5, each one way). That is reading in order (above, R1795), at three members; a whole
number is not one way, every way of 3 dividing 3 itself. Classical: the primes of the three-member relations and their
factoring in order (Hurwitz 1919: p + 1 for an odd p, one for 2, and one factoring for each order of the primes; Conway
and Smith 2003, not opened); the reading is the series' (`runs/pair-three-parties/primes.py`).

## 16. The ground checked

This section takes stock: what counts, what was reached without π, where the two vantages part and why, where the read
wins, what stays a reading, and how far it all persuades.

**What counts.** The ground is checked by reproduction: known results of the dual vantage got again by the single
vantage's math (R1598, R1816). A result that comes out right shows that the terms and the premises carry it, and shows
nothing more. New results are not hunted (R1599). The single vantage reads the π-free part of geometry, a vantage and
never the thing it holds (R1642, R1694), carried into physics by the Cauchy reimagined as the stage (R1600; Tom: "It's
not a small reformulation, it's the pi free version of geometry."), beside Wildberger's rational trigonometry (2005),
π-free but with no even weight on directions; π-free proofs show it exists as a structure of its own (R1602).

**Numbers and the groundwork.** On 8 December 2026 reproduction was called the thesis and new results the stretch goal
(R1598). Since 24 December the aim is the groundwork (R1816; Tom: "we could find new numbers, no problem, but we are
laying the ground work for a new theory"). So a new number is welcome and is not what the work waits on or is measured
by. None of the series' own has been found so far and no route to one is known (R1698, R1802). Should one turn up, it
counts when its prediction was written first and met; a K counts only when two routes meet it that physics does not
already tie and whose tie hangs on no criterion (R1805). Runs do not wait for one, and each says that it gives none
(R1864).

The two vantages are fundamentally different and need not agree; that they typically do is found case by case, never
owed (R1710). Drawn, they are one turn in two charts with one weight, which is why the numbers that ask no chart and
no completed whole have come out shared, and where they have parted a quantity asked for one or the other (R1615);
their agreement is about the mathematics, not the universe (R1652), and a known number reached by the read's route
counts by that agreement (R1651).

The split between stage and paint is itself reproduced (MEM): a pair's nexus and its K equal-weight slots come out the
same for 2 to 8 members, within bands sized first, where what the others have is left free or only their direction is
held (with their share held it fails; §2, "Measured"), while the numbers of the shape held whole (1/n, the totals)
change (R1769), the classical fact the turn-invariance of the even weight on directions (§2).

**The π-free core, exact.** Tangent addition leaves 1/(1 + s²) unchanged and the small turn leaves only C/(1 + s²) with
C free; on the plane C(1 + s₁² + s₂²)^(−3/2); only the total fixes C, the one step with π (RCP; the free constant as π's
one door was not found stated in two searches, read as snippets). On the line (SHX): the quarter point √2 − 1, the
equal-weight test rational, the near field ⅓ by an order-three rational map, the mean angle π/4 the slope-1 median,
floats exact on integer turns below 2⁵³ and 2 to 4 times as accurate as angles on random chains. The q equal-weight cuts
from Re(1 + it)^q with no π, exact to q = 64, and every rational slope but home and the corner with an irrational share
(SHR, 2,203 slopes; Niven).

On the sphere (SHS): the Gibbs vector, the median cap slope √3 (the hat-box), about twice the float accuracy of angles
or Rodrigues matrices; the mean polar angle 1 radian, slope 1.557, 10% off √3.

Where π comes from in the 39 results that agree by construction: 10 have none, 10 only at totals, none from the
geometry or the density; the rest from a declared B, mostly a period in radians, or a convention (PIT; the prediction
that every total is the stage's own killed by three laws laid over the stage).

Simpler to derive? On three cases, no: widths adding equal, carrying up 7 steps against 4, a ratio of normals equal
(DRV). A live different number? Of 49 tagged passages, classed blind, 39 the textbook's formula by construction, 7 a
reading, 2 mathematics only, 1 different and killed by the binary pulsars and Mercury (the cycle's late and aimed
reads): "the framing is a reformulation, and its evidence is reproduction" (DIF).

**The seams, by kind** (R1606, R1612; physics §13). Where the vantages part is mapped by what each needs: a total, π,
a B, a record. *Needs* (the same number by another structure): a share, a turn, chord against arc (FRM), where π is
paid, the total (SWD, OCT), capacity in bits (BIT), slots bit by bit (CBU), arithmetic on slopes (CBU, HPX, CNS), a
scale across a stream (BTL), the next pivot (RTD, TOB, BGR), the tail index (TIX), what a write carries (WRI), the
engines (POL, PSV, VSK, TTC, DRN), gravity (PRH, TWB, PSL, TWP, GWR), the boosts (HYP: boosts multiply σ, the dual
vantage adds a logarithm a boost; RAP), the dial in integers (GPD to TRC), cosmic rays (AUG, CRS, XTL).

*Questions* (each asks a different thing): the middle on the line and the sphere (SHX, SHS), a flock's order (VSK), a
rate against a total (R1597), how much of B is counted (R1608), the far field's estimate (R1609); and every interval
below.

*Readings*: TNS, SHF, QFC, quantum's weirdness (16 paradoxes, classed twice, the second time blind: the two agree that 7
dissolve and that 6 are numbers no framing touches, and part on 3, which killed the prediction that they would agree;
QCL). *A different number for the same question*: empty, four candidates searched and found stated.

Under the kinds lies the K relation space against the N relation space (R1658, R1666), a framing, not a number.

**The dual vantage's flaws** (R1625). No number it gives for a question the read also answers has come out wrong; its
flaws cost steps and declarations, not correctness. Its middle, the mean, misses (SHS's 10%; PLX, where the prior set
the per-star answer, 4.6 kpc against 2.4 in one cluster and 2.0 against 4.55 in the other); its turns by angles are 2
to 4 times less accurate in floats (SHX, SHS); it calls transcendentals a read does not, 13 a shot (PSV), 3 a
particle-step (VSK), 2 a step beside two roots (DRN); its coordinate is transcendental at every nonzero rational
slope; it declares without naming (that the 1 is a length, B = A, R1766; the whole-sphere Green's function with 4π
built in, SHF); it merges stage and play (general relativity; spin-½'s half angle, R1626).

Beside the flaws, its contribution: it gives mass a geometry (R1640, R1641).

**Where the read wins, measured, and only there** (physics §13.5; `plans/stock-take-dec-2026.md`,
`plans/stock-take-2-dec-2026.md`). Three conditions, all from one thing, the read's having no total, mean or declared
B:

- *The carried route declares what it cannot check* (a prior on distance, every quoted σ). The parallax interval by the
  read's route held 65.6% to 69.3% against a nominal 68.3% at fractional errors from 0.2 up, where Bailer-Jones et al.'s
  held 25.2% to 52.4% from 1 up (SPX); across 32 globular clusters (175,368 members) the read's route held 66.6% to
  69.3% at every fractional error above a half, its misses even (65.3% from 0.2 to 0.5 and 53.5% below 0.2, where the
  error of the cluster's own distance and the survey's small faults count), while the prior held 51.6%, 28.6% and 6.7%
  at fractional errors of 1 to 2, 2 to 5 and past 5, short in all 26 clusters at 6 kpc or more (GCP). Huchra's 583
  values of the Hubble constant: median 68, inverse-variance mean 66.4 with one stray entry left out, eight formal
  errors below, 25% of entries beyond 2σ (HMD). On 46 trials of G, the proton radius and the neutron lifetime the order
  interval holds 0.848 against a nominal 0.751, the weighted mean 0.370, Birge-scaled 0.478, at 3.5 to 9.3 times the
  width (CCV).
- *The sample is contaminated.* A convergent point at 0.74° with a tenth field stars against least squares' 17.65°
  (CPV); on two dwarf spheroidals of four, those with about a tenth foreground, the quartiles 7% to 10% off and the
  likelihood 66% to 73% high, while on the two with 2 and 3 in a hundred the likelihood was nearer, and three
  predictions were killed (DSV); on 252 planets, 20 beyond 3σ against 0.67 expected, the median nearer in 14 of the 20,
  which does not clear chance (0.058) (EXM).
- *The arithmetic is the question*: CBU, HPX, DRN, PSV, VSK, the dial in integers.

Where the errors are honest and the sample clean the carried route matched or won: EXM's core (nearer in 0.544, 1σ
holding 0.722), DSV's clean members, OCB's six open clusters (the prior 73.9% to 78.8% against the read's route's 67.7%
to 71.3%), the bit's price in AUG, CRS and XTL. It did on KNV's 172 particle-physics quantities as well, scored against
values known later, where the errors are not honest. The weighted mean is the nearer in 0.628. Its 1σ interval holds
0.471 against a nominal 0.683, and the median's own 0.599 against 0.821, short by as much; that the median would hold
where the mean fails was predicted, and killed. GCP and OCB are the cleanest pair: the read's route held 67% to 71% in
halo and disc alike, while at fractional errors of 2 to 5 the prior held 29% and 74%, by where its length lay. Each win
is classical in theory (Neyman, Huber, Boscovich); the series' part is that the three conditions follow from one thing,
the K relation space against the N relation space.

**What stays a reading.** What K comes out of, for a thing (R1659, R1958): shot noise was reproduced (KMS, Fermi GBM,
entropy within 0.014 bits of the binomial's, K_eff = √(πen/2) to 0.71%), and a Fabry–Pérot cavity's finesse is K,
transmission the density in tan(δ/2) and the reach 1 + (2𝓕/π)² exactly, though on the measured wedge cavity the routes
parted (FPK); Tom: "inferring k through logic is fine for now". Where two routes agree, they check consistency and
give no number of the series' own (§4, "What K's routes give"; R1802). Energy not at a point (R1607), how much of B is
counted (R1608) and facts relative to an observer have no data test that would not be the play's physics reproduced.
The weight on the relation space is the stage, a premise; no data settle it (R1695), and the runs once cited for it
(FWD, ISO) show how their plays paint.

**How much the reproductions persuade.** Plainly: they show the single vantage's math consistent with known physics in
many unrelated fields, on published measurements, every prediction written first and its kills kept. They do not yet
show it doing work the dual vantage's does not: several agree by construction, the precision promised mostly failed, and
the three conditions where the read's route wins are each classical in theory. What would persuade a reader not already
inclined is a place where the numbers differ and the data choose, or a derivation measurably simpler (R918); neither has
been found.

**The cycle's own claims** (R1698; `plans/stock-take-3-dec-2026.md`). Sorted by what could show it false, every claim
tested so far is an identity of the construction (no call, cost from K alone, the read's balance a count of steps, the
curvatures), a reproduction (QND to SWN on measured plays, and all above), or a simple model of the cycle meeting a
laboratory whose own theory does better (DCH, ZNO).

The one claim the classical account does not make is a physical K, a count that comes out of a thing's situation, its
distortion now against what it can absorb (R1958). For no thing has it yet been worked out ahead in a way physics does
not already have (R1802, R1805). A tick is no second such claim: the cycle has none (§4; R1877), and measured orbits
bound any that is put in (§15; TCK).

So the read–write cycle stands as a complete π-free reformulation, adequate wherever it has been taken, that as stated
predicts nothing of its own. One number named elsewhere is not the cycle's: ACT's K, 4.807·N for its first layout (§13),
was worked out ahead from the classical pull of a row of rods, so the classical account gives it too.

It becomes testable when a thing's K is named before its data by two routes physics does not already tie and whose tie
hangs on no criterion (R1802, R1805); ACT's K, named ahead, shows that naming ahead is not enough.

---

## Closing

**Classical, and ours.** The mathematics and physics are classical throughout unless marked (R1530). The Cauchy is a
large body of work (R1650): its failed mean and its median (Poisson 1824; Cauchy and Bienaymé 1853), its Möbius side
(Knight 1976; Letac 1977; McCullagh 1992, 1996), the lighthouse, harmonic measure.

**What is ours** is the framing, and first the assembly: relation space prior to geometry (R1682), a read as one
relation with its thumb at 1, however many facings there are (§2; R1761, R1764), read and write as the words for the one
interface where the discrete meets the continuous, a read–write pair, neither had without the other (R1972), the Cauchy
as the stage, the weight a write's K places are laid on (§3; R1878; R1955), held as a read's where classical takes it as
the law of a record (§2; R1699), and the K relation space against the N relation space (R1658, R1666). The stage is
configured, by the shape held whole in how many facings there are and by the write in K, and the paint is the same under
every configuration (§2; R1732, R1769).

Then comes a chain from the single vantage and what the first page puts in (§5; R1716, R1719). The vantage's finite
capacity closes into a ring from inside, where home and the horizon meet, with no total and no N (R1704, R1711). The
ring rolled along a row gives the arithmetic of whole numbers (§5, §6a), and the Cauchy comes with its steps, a write's
K places laid on it, neither made by the other (on the first page's way it is had from the K places and the move, §2).
It is what the read presents, said as a weight, and it stands with no K laid on it (§3; R1878, R1955, R1957, R1965). The
order is the reverse of the classical one, which takes the circle as given or builds it from the whole numbers already
had (R1717). The chain is not from nothing, and §5 names what it puts in, a third possible and K places on every read
(R1819, R1830). Every piece is classical; as an assembly and a derivation it is new, on a thin search (R1806). What it
works out is how the discrete and the continuous meet, imperfectly, with a loss at every K, and not what either is
(R1973, R1974).

There is a mechanism besides, for driving the thumb (§5a; R1756): any a and b that something acts on alike, tied so
that a + b = 1, a thumb driven by which way they tip to where they are level, and the ring of K counted in it, with no
size known. The level sets the unit, for reading other things against a and b (R1758), and the nexus is where relation
space and the physical world meet (R1765). Driving to level is not ours, but the assembly was not found, on a thin
search. Neither the chain nor the mechanism gives a new number (R1698).

**Small results,** not found in print, each from one snippet-depth search and so unconfirmed: the K, in proportion to N,
at which a row of N rods, seen end on, parts from its smear, 4.807·N for the layout tried first (ACT); that a source's
light pairs at two distances where the law of ln ρ is symmetric about ln c, ρ its outline's distance from the foot (PRX,
§13); the linear term ln(1 + 1/√2)·k in the Grassmannian corner probability (GRS); the orbit as a wrapped-Cauchy stage
times the payload r/a (ORB). That the Cauchy is the only law on slopes unchanged by tangent addition of one fixed
rational slope other than 0 and ±1 is not among them: it is a corollary of Niven's theorem and the unique ergodicity of
an irrational turn (Weyl, Kronecker), pulled back by the tangent, and so classical (an outside reading, 29 December
2026).

**Searched for.** On 10 and 11 December 2026, on the web, read as the searches' summaries and no paper read whole
(physics §13.4), so thin. The assembly was not found stated for: the π-free path, in eleven searches (Wildberger,
quaternions, Penrose–Terrell, Kato–McCullagh, egocentric frames, Kalman filters); the thumb as a synthesis bridge, in
six (Weyl 1918, Helmholtz, Reichenbach, SLAM's Sim(3)); K against the Cauchy, in four (posits; Schwartz's map). Jaynes's
transformation groups (1968, 1973) give the method; Poincaré's universe made a thousand times larger overnight is the
first test; Leibniz's order of coexistences, Kant and Rovelli are echoes; Klein's programme is the form of the sort.

**Open questions.** The first are of relation space, the read and the write; the later ones were left by the runs.
- *What keeps a write.* What a write is has its wording, and making one passes something on and makes nothing new (§4;
  R1746, R1748, R1749). The other party does the keeping in a contact, and in a pull too, apart from the time it takes
  to arrive; where a record is kept in part it is kept between the two that met (R1750). What keeping a place is good
  for has its answer (§5; R1867). What does it in general is open (R1664, R1706), and so is how one answer comes to be
  left when a record is read (§15); what rests on it is provisional (R1713).
- *What makes the next read start from what is kept* (§5; R1831, R1836, R1845, R1896): by a step of home's with K held,
  each half way between the last and the most the thing can move (R1847); by places no wider than home's last step, with
  K free (R1862); or by the handover, which is a stretch. A thing that gains and loses in equal parts makes a step that
  is always the same, as a grain of dust in a plasma does, by an answer that comes by shares (R1846). A layer of rock
  that breaks at its middle does it sharply, one of two kept and the next places just as wide as home's step, for a
  thing that holds still, until its pieces are too short to break (R1849, R1895). A home held in one of a row of like
  hollows does it sharply for a thing that moves, by the other rule, going on by one when the thing has gone a place,
  with K held (R1862). A thing that moves can have its own move told by two kept places in a row, or give it by being of
  home's kind or by pushing on the ends of its piece, but none of these was found whole in the world (R1852). Where K
  may change none of that is needed, if the places the next write lays are no wider than home's last step (R1854, R1857,
  R1862). Ripples under a wave have a width that is a fixed part of the water's stroke, but the stroke is the wave's;
  for a thing that moves nothing was found where such a step is home's, going to a place kept (R1855). Marks of home's
  own making close the loop for a thing that holds still, and for one that moves they need a step that grows over new
  ground and marks that fade (§15a; R1858). Such a step is given by a thing held by contacts of many strengths, if like
  pushes toward the thing are added up, and a home that is a wall, with what comes from the thing staying on its side,
  would give and keep those. A body that falls to a sheet and loses speed at each passage has a growing step, a push
  kept and an answer that turns, all three, but keeps no place of the K, so for a thing that moves nothing in the world
  was found that is all of it (§15a; R1859, R1861, R1865). A sharp answer is not wanted there (R1848). A cycle needs
  such a step as much as the keeping. One thing can do both, a home that is drawn to the thing (§15a; R1833), but only
  as deep as one read, and with no place of the K kept at each act. Something falling from a ridge keeps one of the K,
  but once, and it has to be set there finely (§15a; R1835).
- *What K comes out of, for a thing* (R1659). Physical space does not set it (R1958). Until this is named, by routes
  physics does not already tie and whose tie hangs on no criterion (R1802, R1805), the cycle predicts nothing of its
  own.
- *What gives the beat.* The cycle has no tick (§4; R1877) and the write asks for none: a beat is wanted for rests
  alone, and need not be even (§5, "What a beat is for"; R1866). What in the world would be that beat is not known. In
  the framing it can be another cycle at the same vantage, whose leavings bring the first's reads (§5; R1925, R1933).
  What makes acts even, where they are, is a part that comes back or many meetings counted, and nothing in a cycle
  (§11; R1788).
- *What sets which place lies across* from one act to the next, for a thing in the world. It is not the relation
  space's, and for a thing that moves not in the record either; for one that holds still, read by the first page's
  write, kept places tell most of it (§10; R1739, R1783, R1919). Within the framing, where two cycles at one vantage,
  one reading a moving thing and one a still one, are tied by one rule that rolls the place across for both, the still
  one's kept places tell most of it for both (§10; R1931, R1933).
- *Which laws of the world are not the same in a mirror.* Two reads are told how they face by a paint, or a law of
  paint, that is not the same in a mirror, and by nothing in a cycle (§5; R1744, R1770, R1771, R1773). Which laws are
  so is physical space's question, and is not worked.
- *Why a shape held whole has the members it has.* No read can put the question (§2; R1732, R1764).
- *Whether a third has to be possible* (§2; R1742, R1906). A pair is the same pair with or without a third, since
  every pair with its places alike has the same ring, and crossing names the places alike whichever third it is (§2,
  "Why a third should be possible"). With a third possible and K places on every read, linear recombination, and so
  the Cauchy, comes out (R1819, R1829, R1830), and every read has its K places because no place is preferred and reads
  close (§2, "Why every read has its K places"; R1904), the K places being a write's, laid in physical space (R1955),
  where that no place is preferred is held and not shown (§2, "Why these things are worth putting in"; R1918). That a
  third is possible has a reason too, that a and b have no size, and no proof: a pair alone could count its steps, and
  does not force the rule. No read holds a third (R1817).
- *How things aggregate*, faces cancelling or giving a collective face: physical space's, no mechanism proposed
  (R1671). With it goes what makes some things count as one (§2; R1763, R1764).
- *A different number for the same question*, the data choosing: the last kind of seam in §16, and none yet.
- *Joinings with no gap.* Orders (R792) and maps between reads (R825, R826) are different structures: an order has no
  cycle, a map has an inverse and can cycle, and two quarter turns of space joined in the two orders land 120° apart.
  That the maps are the Möbius maps is conditional on the four premises of the next item (ORD illustrates it, nine
  maps and six slopes, and proves nothing); a cross ratio is an invariant of maps, not a fourth joining (R1243). Open:
  whether orders and maps exhaust the joinings with no gap, and whether extents, orders and maps exhaust the relations
  between reads.
- *Why the sky is conformal.* Four premises (a change of standpoint acts on directions alone, is fixed by finitely
  many numbers, includes the turns, and carries directions from the back toward the front) with Lie's classification
  (1880) leave the Möbius maps: so(3, 1), six numbers, in space; PSL(2, ℝ), three, in the plane (SRB runs 1 and 2).
  Two premises carry physics, neither follows from reading, and the classification is local (R1243, R1244). A
  reconstruction, not an explanation.
- *The Doppler factor and relations between standpoints.* The rapidity is the dual vantage's coordinate on a map
  between reads (R824 to R827); the Doppler factor is two variables with one value, the map's stretch at a direction
  and the ratio of frequencies received, their equality a premise of physics (MBR); a time to contact d₁/ℓ is an
  extent, and read as ticks still to come it is bookkeeping (R1243). Found by a blind classification (BCL run 2).
  Open: whether relations between standpoints need a name of their own, and whether the rapidity is always recoverable
  from one sky.
- *Is the thing read put on the nexus?* At a scale chosen to suit it, it is; that is a "should", not a claim about any
  instrument.
- *The stepped pull without a shared tick* (RWC runs 3 and 4): whether a read that carries more closes the momentum's
  budget, as a shared tick does.
- *Which of physics' constants belong to a vantage* (physics §12.4). Sorted: 355 published ones, by a rule written
  first. Those whose number turns on the units are the dual vantage's to need, which is dimensional analysis; the pure
  numbers are the same in both, and neither gives them (§14, "One top"). That a 2π or a 4π marks the dual vantage's
  declared whole is broken: some are of another total, and most come and go with writing ħ for h.
- *Small ones in physics* (physics §12.2): why the counts by light give 1.2; one factor on every distance, from an
  error in the length carried in, against a parallax zero-point, which is added to every parallax; the duality
  relation with photons at unequal shares; and the change of units generalised as a test for convention.
- *Left by single runs:* posits and Schwartz's map against the slots; the gravitational energy reading; why cluster
  edges are not reproduced (BLC); where the primes' switch to chance lies (GPD); a clean single-mode cavity for FPK; a
  carried interval widened to match the read's route's (CCV).
- *Why the cycle should yield the most*, a whole bit a pass (§15).

**Code and data.** Every check cited is in this repository (reportbase/wander). A code XXX names a run, its plan written
before it was run, `plans/xxx-plan.md`, and its scripts, `runs/xxx/`; the short exact checks have no code and are cited
by their script; POL's scripts are in `plans/pol/`, and CMU's lists in `plans/cmu/`; the run-by-run record is in
`papers/reads-and-writes-runs.md`. The known physics sorted by the same tests is *Reads and Writes in Physics*
(`papers/reads-and-writes-physics.md`). Pages, beside those named below: `read.html`, `crosshairs.html`,
`heat-cube.html`, `euler.html`, `approach.html`, `slide-rule.html`, `byte-synthesis.html`, `ttc.html`, `ring.html`,
`dial-bridge.html`, `thumb-sphere.html`, `sky-city.html`. The read as a control: reportbase/calendar (`dial.js`). The
engines: `pool-engine.js` and `swarm-engine.js`. The rewrite's map and checklist: `plans/rw-relation-space-outline.md`;
the records it was written from: `papers/archive/rw/`.

## How this paper is kept

The paper is for AI iteration (Tom: "this paper is for ai iteration. arrange so it's useful for that purpose."; 23 Dec
2026), and its reader is an AI model that evaluates it or iterates on it (Tom: "ai is the audience so they can evaluate
and iterate on it."; the same day). Four things are kept beside it for that. `papers/reads-and-writes-claims.md`, by
hand, gives every claim with its kind, its check or source and its search, and the paper's terms in standard words, and
says how to evaluate the paper. `papers/reads-and-writes-state.md`, by hand, says where the paper stands, what is put
in, the limits recorded, what is left for Tom, and how a ruling is recorded in it. `papers/reads-and-writes-map.md`,
generated by `runs/rw-map/build.py` and never edited, gives each paragraph's line, the rulings, runs, plans, pages and
claims it carries, every place each ruling is used, and the references not opened; the same script checks each claim
row's place, rulings and files. `runs/rw-map/checks.sh` reruns every check the paper and the claims cite that has a
saved output and compares, or only a claim's.

Rulings are tagged R-numbers in SPN (`papers/serial-parallel-nowhere.md`), with Tom's words; runs are three-letter
codes with their plans in `plans/` and their scripts in `runs/`. This is an internal working document: it states
assessments plainly, and they change with the evidence (R1203). What has changed, dated and in order, is in
`papers/reads-and-writes-changes.md`.

Pages that show what the paper says, with no text of their own: *A relation space* (`relation-space.html`), *K, the
capacity to read* (`k-capacity.html`) and *K on a straight relation space* (`k-chord.html`), for §1 to §3 and §6;
`apex.html` and `enlarged.html` for §1, `members.html`, `round-three.html`, `spinner.html`, `nexus-home.html`,
`up-and-down.html`, `fence-corner.html`, `hanging-mobile.html` and `places-for-three.html` for §2; `compare.html` and
`tipping.html` for §4 and §5a; `two-heaters.html` for §4; `join.html`, `sieve.html`, `reels.html`,
`which-way-round.html` and `train-stops.html`, `two-trains.html`, `push-by-push.html`, `bakers-fold.html`,
`how-heavy.html`, `same-tap.html`, `ball-under-cups.html` and `how-many-cuts.html` for §5; `any-centre.html`,
`lamp-post.html` and `city-blocks.html` for §3; `plank.html` and `plate.html` for §5a; `wedges-round.html` for §6a;
`shelf-every-size.html` for §8; `tree-sights.html`, `round-a-shape.html` and `coin-photo.html` for §9;
`book-turns.html`, `arrow-round.html`, `globe-dots.html`, `sparks.html` and `find-star.html` for §10;
`there-and-back.html`, `tune-by-order.html`, `two-taps.html`, `round-a-pole.html` and `with-a-stick.html` for §11;
`running-guess.html`, `breaks-in-half.html`, `folded-card.html`, `sticky-compass.html`, `on-a-hilltop.html`,
`leaf-stream.html`, `marble-elastic.html`, `sand-ripples.html`, `leaning-stack.html` and `in-step.html` for §15a;
`two-dials.html` for §15b.

The paper was rewritten from relation space, begun 18 December 2026 (R1682, R1683), from the paper as it stood, kept
unchanged as `papers/archive/rw/readers-and-writers-record-2.md` and
`papers/archive/rw/reads-and-writes-part-2-record-2.md`. Section numbers cited before 18 December are the records'. The
order, the map from the records and the checklist of what must survive are in `plans/rw-relation-space-outline.md`.

## References

- Aaronson, J. (1978). Ergodic theory for inner functions of the upper half plane. *Annales de l'Institut Henri Poincaré
  B*
  14(3), 233–253.
- Åström, K. J. and Bernhardsson, B. (2002). Comparison of Riemann and Lebesgue sampling for first order stochastic
  systems. *Proceedings of the 41st IEEE Conference on Decision and Control*. (A search's summary only.)
- Aldajani, M. A. and Sayed, A. H. (2001). A stable adaptive structure for delta modulation with improved performance.
  *Proceedings of ICASSP 2001*, 2621–2624. (Read.)
- AlSaibie, A., Alfares, M. and Alhazza, K. (2026). *Experimental data: nonlinearity-compensating shapers for a damped
  overhead crane*. Zenodo, doi:10.5281/zenodo.23877854. (The data read.)
- Andersen, K. H., Abel, M., Krug, J., Ellegaard, C., Søndergaard, L. R. and Udesen, J. (2002). Pattern dynamics of
  vortex ripples in sand: nonlinear modeling and experimental validation. arXiv:cond-mat/0201529. (Read in part.)
- Auradou, H., Drazer, G., Boschan, A., Hulin, J. P. and Koplik, J. (2006). Flow channeling in a single fracture
  induced by shear displacement. arXiv:physics/0603058. (Read in part.)
- Bert, J. A., Koshnick, N. C., Bluhm, H. and Moler, K. A. (2011). Fluxoid fluctuations in mesoscopic superconducting
  rings. *Physical Review B* 84, 134523. (Opened as arXiv 1008.4821.)
- Bezem, M., Buchholtz, U., Grayson, D. R. and Shulman, M. (2021). Construction of the circle in UniMath. *Journal of
  Pure and Applied Algebra* 225(10), 106687 (arXiv:1910.01856).
- Bluhm, H., Koshnick, N. C., Huber, M. E. and Moler, K. A. (2006). Magnetic response of mesoscopic superconducting
  rings with two order parameters. *Physical Review Letters* 97, 237002. (Opened as arXiv cond-mat/0608287.)
- Chin, W., Jung, P. and Markowsky, G. (2019). A note on invariance of the Cauchy and related distributions
  (arXiv:1908.04006).
- de Souza, M. P. M., Maia, J. G. and de Andrade, L. N. (2025). Pendulum Tracker – SimuFísica: a web-based tool for
  real-time measurement of oscillatory motion. arXiv:2506.07301. (Read; the data, doi:10.5281/zenodo.15569631.)
- Eilenberg, S. (1941). Ordered topological spaces. *American Journal of Mathematics* 63, 39–45. (Not read; cited for
  the theorem.)
- Elias, P. (1975). Universal codeword sets and representations of the integers. *IEEE Transactions on Information
  Theory* 21(2), 194–203. (Not opened.)
- Fort, E., Eddi, A., Boudaoud, A., Moukhtar, J. and Couder, Y. (2010). Path-memory induced quantization of classical
  orbits. *PNAS* 107, 17515–17520. (Searched for the lines used.)
- Goehring, L. and Morris, S. W. (2008). The scaling of columnar joints in basalt. *Journal of Geophysical Research*
  113, B10203. (The abstract.)
- Hamel, G. (1905). Eine Basis aller Zahlen und die unstetigen Lösungen der Funktionalgleichung: f(x + y) = f(x) +
  f(y). *Mathematische Annalen* 60, 459–462. (Not opened.)
- Hamilton, M., Jackson, M., Chadima, M., Egli, R. and Elmore, R. D. (2024). Strongly negative low-field variation of
  magnetic susceptibility: rock magnetic character of the basement-cover interface of northeastern Oklahoma. *Journal
  of Geophysical Research: Solid Earth* 129, e2023JB028606. (Searched for Rayleigh's law.)
- Hansen, J. L., van Hecke, M., Ellegaard, C., Andersen, K. H., Bohr, T., Haaning, A. and Sams, T. (2001). Stability
  balloon for two-dimensional vortex ripple patterns. *Physical Review Letters* 87. arXiv:cond-mat/0106465.
- Isaksen, D. C. (2002). A cohomological viewpoint on elementary school arithmetic. *American Mathematical Monthly*
  109(9), 796–805. (The paper not opened; volume and pages checked, its result as later papers give it.)
- Jones, O. D. and Shen, Y. (2004). Estimating the Hurst index of a self-similar process via the crossing tree. *IEEE
  Signal Processing Letters* 11(4), 416–419. (As a later paper gives it.)
- José, J. V., Kadanoff, L. P., Kirkpatrick, S. and Nelson, D. R. (1977). Renormalization, vortices, and
  symmetry-breaking perturbations in the two-dimensional planar model. *Physical Review B* 16, 1217–1241. (Not read.)
- Kaheman, K., Fasel, U., Bramburger, J. J., Strom, B., Kutz, J. N. and Brunton, S. L. (2022). The experimental
  multi-arm pendulum on a cart. arXiv:2205.06231. (The data read, doi:10.5281/zenodo.6633719.)
- Kieffer, J. C. (1982). Stochastic stability for feedback quantization schemes. *IEEE Transactions on Information
  Theory* 28(2), 248–254. (The abstract read.)
- Lange, L. (1885). Ueber das Beharrungsgesetz. *Berichte der Königlich Sächsischen Gesellschaft der Wissenschaften,
  Math.-phys. Classe* 37, 333–351.
- Langer, J. S. and Ambegaokar, V. (1967). Intrinsic resistive transition in narrow superconducting channels. *Physical
  Review* 164, 498–510. (Abstract only.)
- Letac, G. (1977). Which functions preserve Cauchy laws? *Proceedings of the American Mathematical Society* 67(2),
  277–286.
- Lindstrom, P. (2019). Universal coding of the reals using bisection. *CoNGA '19*, ACM. (§3 read.)
- Martens, E. A., Watanabe, S. and Bohr, T. (2012). Model for polygonal hydraulic jumps. *Physical Review E* 85,
  036316. (Opened as arXiv 1111.4599.)
- Martínez-López, G., Aldereguía Sánchez, C., Roncallo, L., Piccardo, G., Wüchner, R., Repetto, M. P. and Lázaro, C.
  (2026). *Free-vibration wind tunnel tests of a distortionable bridge deck cross-section (ERIES-DisDeck)*. Zenodo,
  doi:10.5281/zenodo.20377039. (The data read.)
- Martins, N. C. (2006). Finite gain l_p stabilization is impossible by bit-rate constrained feedback. *Hybrid
  Systems: Computation and Control*, Lecture Notes in Computer Science 3927, 451–459. (Not opened; its result as
  Liberzon and Nešić 2007 and Sharon and Liberzon 2012 give it.)
- Medyanik, S. N., Liu, W. K., Sung, I.-H. and Carpick, R. W. (2006). Predictions and observations of multiple slip
  modes in atomic-scale friction. *Physical Review Letters* 97, 136106. (Not opened; as given in Vanossi and others,
  *Reviews of Modern Physics* 85, 529, 2013, opened as arXiv 1112.3234.)
- McCullagh, P. (1996). Möbius transformation and Cauchy parameter estimation. *Annals of Statistics* 24(2), 787–808.
- Meggitt, J. E. (1962). Pseudo division and pseudo multiplication processes. *IBM Journal of Research and Development*
  6(2), 210–226. (Not opened; as J. Laporte gives it in "HP35 inverse trigonometric algorithm", archived.hpcalc.org.)
- Mitra, D. (1974). Mathematical analysis of an adaptive quantizer. *Bell System Technical Journal* 53(5), 867–898.
  (The abstract read.)
- Monaco, R., Mygind, J., Rivers, R. J. and Koshelets, V. P. (2009). Spontaneous fluxoid formation in superconducting
  loops. *Physical Review B* 80, 180501. arXiv 0907.2505. The measurements read.
- Morse, M., and Hedlund, G. A. (1940). Symbolic dynamics II: Sturmian trajectories. *American Journal of Mathematics*
  62, 1–42.
- Petković, I., Lollo, A., Glazman, L. I. and Harris, J. G. E. (2016). Deterministic phase slips in mesoscopic
  superconducting rings. *Nature Communications* 7, 13551. (Opened as arXiv 1601.02643.)
- Polshyn, H., Naibert, T. R. and Budakian, R. (2018). Imaging phase slip dynamics in micron-size superconducting
  rings. *Physical Review B* 97, 184501. (Opened as arXiv 1703.08184.)
- Robinson, J. (1949). Definability and decision problems in arithmetic. *Journal of Symbolic Logic* 14(2), 98–114.
  (Not opened.)
- Rodda, C., Harlander, U. and Vincze, M. (2021). Extreme events in a polar warming scenario: a laboratory
  perspective. arXiv:2108.11865. (Read in part, sections 2 and 3.)
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal* 27, 379–423, 623–656.
  (Not opened.)
- Vincze, M., Borchert, S., Achatz, U. and others (2014). Benchmarking in a rotating annulus: a comparative
  experimental and numerical study of baroclinic wave dynamics. *Meteorologische Zeitschrift*; arXiv:1403.2715. (Read
  as the arXiv text.)
- Vincze, M., Harlander, U., von Larcher, Th. and Egbers, C. (2013). An experimental study of regime transitions in a
  differentially heated baroclinic annulus with flat and sloping bottom topographies. arXiv:1309.0321. (Read as the
  arXiv text.)
- Series, C. (1985). The modular surface and continued fractions. *Journal of the London Mathematical Society* (2) 31,
  69–80. (The paper not opened; volume and pages checked, its result as Arnoux and Schmidt, arXiv:2605.09230, give it.)
- The pool engine audited (§14, "The engine, audited"): `plans/eng-plan.md`, `runs/eng/eng.mjs`, `runs/eng/eng2.mjs`.
- The pool engine as SHV in code (shots held as pairs): `plans/psv-plan.md`, `runs/psv/`.
- The engine on slopes and the bridge across its aims (§14): `plans/peb-plan.md`, `runs/peb/` (the event-driven copy
  `play-trick-event.html`).
- A cannonball under drag (§14, "A flight, many writes"): `plans/cnb-plan.md`, `runs/cnb/cnb.py`, `runs/cnb/cnb2.py`.
- Abbott, R. et al. (LIGO, Virgo and KAGRA Collaborations) (2023). Open data from the third observing run of LIGO,
  Virgo,
  KAGRA and GEO. *Astrophysical Journal Supplement Series* 267, 29.
- Abel, N. H. (1827–1828). Recherches sur les fonctions elliptiques. *Journal für die reine und angewandte
  Mathematik* 2, 101–181; 3, 160–190.
- Anderson, C. S., Gaensler, B. M., Feain, I. J. et al. (2016). A study of broadband Faraday rotation and polarization
  behavior over 1.3–10 GHz in 36 discrete radio sources. *Astrophysical Journal* 825, 59. Data: VizieR J/ApJ/825/59.
- Archimedes. *On the Sphere and Cylinder*, Book I.
- Aspden, R. S., Padgett, M. J. and Spalding, G. C. (2016). Video recording true single-photon double-slit interference.
  *American Journal of Physics* 84, 671.
- Baird, E., Boeddeker, N., Ibbotson, M. R. and Srinivasan, M. V. (2013). A universal strategy for visually guided
  landing. *Proceedings of the National Academy of Sciences* 110(46), 18686–18691.
- Barbour, J. (2003). Scale-invariant gravity: particle dynamics. *Classical and Quantum Gravity* 20, 1543–1570
  (arXiv:gr-qc/0211021).
- Barbour, J. B. and Bertotti, B. (1982). Mach's principle and the structure of dynamical theories. *Proceedings of the
  Royal Society of London A* 382, 295–306. (Abstract only, and as Barbour 2003 describes it.)
- Bass, H. (1980). Groups of integral representation type. *Pacific Journal of Mathematics* 86(1), 15–51. (§1 read.)
- Belinskii, V. A., Khalatnikov, I. M. and Lifshitz, E. M. (1970). Oscillatory approach to a singular point in the
  relativistic cosmology. *Advances in Physics* 19, 525–573. (Not opened.)
- Bennett, W. R. (1948). Spectra of quantized signals. *Bell System Technical Journal* 27, 446–472.
- Bernoulli, J. (1690). *Quæstiones nonnullæ de usuris.* Acta Eruditorum.
- Bernstein, A. J. (1966). Analysis of programs for parallel processing. *IEEE Transactions on Electronic Computers*
  EC-15(5), 757–763.
- Berry, M. V. (1984). Quantal phase factors accompanying adiabatic changes. *Proceedings of the Royal Society of London
  A* 392, 45–57.
- Bitter, T. and Dubbers, D. (1987). Manifestation of Berry's topological phase in neutron spin rotation. *Physical
  Review
  Letters* 59, 251–254.
- Blakely, R. J. (1995). *Potential Theory in Gravity and Magnetic Applications.* Cambridge University Press.
- Bondi, H. (1964). *Relativity and Common Sense.* Garden City, NY: Doubleday.
- Bonnet, O. (1848). Mémoire sur la théorie générale des surfaces. *Journal de l'École Polytechnique* 19, 1–146.
- Boole, G. (1857). On the comparison of transcendents, with certain applications to the theory of definite
  integrals. *Philosophical Transactions of the Royal Society of London* 147, 745–803.
- Borel, É. (1914). *Introduction géométrique à quelques théories physiques.* Gauthier-Villars, Paris.
- Brehm, B. (2016). Bianchi VIII and IX vacuum cosmologies: almost every solution forms particle horizons and converges
  to the Mixmaster attractor. arXiv:1606.08058. (Read in part, for the rule from one turn to the next.)
- Bridgman, P. W. (1922). *Dimensional Analysis.* Yale University Press.
- Brillhart, J. (1972). Note on representing a prime as a sum of two squares. *Mathematics of Computation* 26(120),
  1011–1013. (Abstract only.)
- Brinkman, T. (2026). *Observation from Somewhere: addresses given, payloads met.* Working paper, archived.
- Bullock, J. M., Mallada González, L., Tamme, R., Götzenberger, L., White, S. M., Pärtel, M. and Hooftman, D. A. P.
  (2017). A synthesis of empirical plant dispersal kernels. *Journal of Ecology* 105(1), 6–19.
- Brouwer, L. E. J. (1912). Beweis der Invarianz des *n*-dimensionalen Gebiets. *Mathematische Annalen* 71, 305–313.
  (Not read; cited for the theorem.)
- Bruin, H. and Kalle, C. (2014). Natural extensions for piecewise affine maps via Hofbauer towers. *Monatshefte für
  Mathematik* 175(1), 65–88. arXiv:1306.5451. (Introduction and Definition 1 read: the smallest invertible system that
  holds a given one, any two such alike by Rokhlin, and the baker's map for the doubling.)
- Burn, B. J. (1966). On the depolarization of discrete radio sources by Faraday dispersion. *Monthly Notices of the
  Royal
  Astronomical Society* 133, 67–83.
- Buffon, G.-L. Leclerc, comte de (1777). Essai d'arithmétique morale. *Histoire naturelle, générale et particulière*,
  Supplément, tome 4. Imprimerie Royale, Paris.
- Buckingham, E. (1914). On physically similar systems; illustrations of the use of dimensional equations. *Physical
  Review* 4, 345–376.
- Cantor, G. (1895). Beiträge zur Begründung der transfiniten Mengenlehre. *Mathematische Annalen* 46, 481–512. (Not
  read; cited for the order of the line.)
- Carter, F. W., Khaire, T., Novosad, V. and Chang, C. L. (2016). scraps: an open-source Python-based analysis package
  for analyzing and plotting superconducting resonator data. *IEEE Transactions on Applied Superconductivity*. Data:
  Zenodo 10.5281/zenodo.61575.
- Chebotarev, N. (1926). Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen
  Substitutionsklasse gehören. *Mathematische Annalen* 95, 191–228. (Not opened; volume and pages checked.)
- Chyzak, F. and Nielsen, F. (2019). A closed-form formula for the Kullback–Leibler divergence between Cauchy
  distributions. arXiv:1905.10965.
- Clark, J. S., Silman, M., Kern, R., Macklin, E. and HilleRisLambers, J. (1999). Seed dispersal near and far:
  patterns across temperate and tropical forests. *Ecology* 80(5), 1475–1494.
- Cacoullos, T. (2014). Polar angle tangent vectors follow Cauchy distributions under spherical symmetry. *Journal of
  Multivariate Analysis* 128, 147–153. (Abstract only.)
- Cauchy, A.-L. (1841). Note sur divers théorèmes relatifs à la rectification des courbes et à la quadrature des
  surfaces. *Comptes rendus de l'Académie des Sciences* 13, 1060–1063.
- Cayley, A. (1846). Sur quelques propriétés des déterminants gauches. *Journal für die reine und angewandte
  Mathematik* 32, 119–123.
- Cayley, A. (1859). A sixth memoir upon quantics. *Philosophical Transactions of the Royal Society* 149, 61–90.
- Coleman, R. F. and McGuinness, F. O. (1991). Rational formal group laws. *Pacific Journal of Mathematics* 147(1),
  25–27.
- Comon, P. (1994). Independent component analysis, a new concept? *Signal Processing* 36(3), 287–314. (Not opened;
  volume and pages checked, its Theorem 11, at most one Gaussian source, as later papers give it.)
- Conway, J. H. and Jones, A. J. (1976). Trigonometric Diophantine equations (On vanishing sums of roots of unity).
  *Acta Arithmetica* 30, 229–240. (Not opened; its Theorem 7 read as Lángi, arXiv:1706.03036, gives it.)
- Conway, J. H. and Smith, D. A. (2003). *On Quaternions and Octonions.* Natick, MA: A K Peters. (Not opened; the count
  of seven orders as a later paper cites it, and confirmed by the check.)
- Cover, T. M. and Thomas, J. A. (2006). *Elements of Information Theory*, 2nd ed. Wiley.
- Corman, L., Chomaz, L., Bienaimé, T., Desbuquois, R., Weitenberg, C., Nascimbène, S., Dalibard, J. and Beugnon, J.
  (2014). Quench-induced supercurrents in an annular Bose gas. *Physical Review Letters* 113, 135302. (Opened as arXiv
  1406.4073; searched, not read whole.)
- Cox, D. A. (1989). *Primes of the Form x² + ny²: Fermat, Class Field Theory, and Complex Multiplication.* New York:
  Wiley. (Contents and introduction read, in the second edition: Euler's idoneal numbers, §3C; Gauss's law for x³ − 2,
  §4.)
- Coxeter, H. S. M. (1946). Integral Cayley numbers. *Duke Mathematical Journal* 13, 561–578. (Not opened; volume and
  pages checked, its seven orders as later papers give them.)
- Crofton, M. W. (1868). On the theory of local probability. *Philosophical Transactions of the Royal Society* 158,
  181–199.
- Cui, C. and Goree, J. (1994). Fluctuations of the charge on a dust grain in a plasma. *IEEE Transactions on Plasma
  Science* 22, 151–158. (The abstract read.)
- Dampney, C. N. G. (1969). The equivalent source technique. *Geophysics* 34(1), 39–53.
- de Moivre, A. (1733). *Approximatio ad summam terminorum binomii (a + b)ⁿ in seriem expansi.* London.
- Dedekind, R. (1871). Supplement X. In Dirichlet, P. G. L., *Vorlesungen über Zahlentheorie*, 2nd ed. Braunschweig:
  Vieweg. (Not opened; Dedekind's 4th edition, 1894, cites its §§159 to 170.)
- Dedekind, R. (1888). *Was sind und was sollen die Zahlen?* Braunschweig: Vieweg.
- Dickson, L. E. (1923). A new simple theory of hypercomplex integers. *Journal de Mathématiques Pures et Appliquées*
  (9) 2, 281–326. (Theorem XV gives three maximal systems; there are seven.)
- Dirichlet, P. G. L. (1837). Beweis des Satzes, dass jede unbegrenzte arithmetische Progression, deren erstes Glied
  und Differenz ganze Zahlen ohne gemeinschaftlichen Factor sind, unendlich viele Primzahlen enthält. *Abhandlungen der
  Königlichen Preußischen Akademie der Wissenschaften zu Berlin* 48, 45–71.
- Dirichlet, P. G. L. (1839). Recherches sur diverses applications de l'analyse infinitésimale à la théorie des
  nombres. *Journal für die reine und angewandte Mathematik* 19, 324–369.
- Dones, L. and Tremaine, S. (1993). On the origin of planetary spins. *Icarus* 103(1), 67–92. (Not opened; as told by
  Visser and others 2020.)
- Eckert, E. J. (1984). The group of primitive Pythagorean triangles. *Mathematics Magazine* 57(1), 22–27. (The paper
  not opened; volume and pages checked, its result as Krylov and Kulzer, arXiv:1107.2860, give it.)
- Eckhaus, W. (1965). *Studies in Non-Linear Stability Theory.* New York: Springer. (Not opened; the band as later
  papers give it.)
- Eisenstein, G. (1845). Applications de l'algèbre à l'arithmétique transcendante. *Journal für die reine und
  angewandte Mathematik* 29, 177–184.
- Ellis, G. F. R. and Baldwin, J. E. (1984). On the expected anisotropy of radio source counts. *Monthly Notices of the
  Royal Astronomical Society* 206, 377.
- Englert, B.-G. (1996). Fringe visibility and which-way information: an inequality. *Physical Review Letters* 77,
  2154–2157.
- Euclid. *Elements*, Book III, Proposition 20.
- Euler, L. (1748). *Introductio in analysin infinitorum.* Lausanne.
- Euler, L. (1776). Formulae generales pro translatione quacunque corporum rigidorum. *Novi Commentarii Academiae
  Scientiarum Petropolitanae* 20, 189–207.
- Euler, L. (1778). De repraesentatione superficiei sphaericae super plano. *Acta Academiae Scientiarum Imperialis
  Petropolitanae* 1777, I, 107–132.
- Farias, R. C. and Brossier, J.-M. (2013). Optimal scalar quantization for parameter estimation. arXiv:1310.6945.
- Furstenberg, H. (1976). A note on Borel's density theorem. *Proceedings of the American Mathematical Society* 55,
  209–212. (From memory; not opened.)
- Gauss, C. F. (1801). *Disquisitiones Arithmeticae*, Section VII. Leipzig: Fleischer.
- Gauss, C. F. (1808). Theorematis arithmetici demonstratio nova. *Commentationes Societatis Regiae Scientiarum
  Gottingensis* 16. (Read in his *Werke* II.)
- Gauss, C. F. (1811). Summatio quarumdam serierum singularium. *Commentationes Societatis Regiae Scientiarum
  Gottingensis Recentiores* 1. (Read in his *Werke* II.)
- Gauss, C. F. (1828). Disquisitiones generales circa superficies curvas. *Commentationes Societatis Regiae Scientiarum
  Gottingensis Recentiores* 6, 99–146.
- Gauss, C. F. (1832). Theoria residuorum biquadraticorum, commentatio secunda. *Commentationes Societatis Regiae
  Scientiarum Gottingensis Recentiores* 7, 89–148.
- Gibbs, J. W. (1899). Fourier's series. *Nature* 59, 606.
- Gibson, J. J. (1979). *The Ecological Approach to Visual Perception.* Houghton Mifflin.
- Gill, R. D. (2023). Optimal statistical analyses of Bell experiments. *Entropy*; arXiv:2209.00702.
- Gillessen, S., Plewa, P. M., Eisenhauer, F. et al. (2017). An update on monitoring stellar orbits in the Galactic
  Center. *The Astrophysical Journal* 837, 30.
- Girard, A. (1629). *Invention nouvelle en l'algèbre.* Blaeuw, Amsterdam.
- Golomb, S. W. (1956). Combinatorial proof of Fermat's "little" theorem. *American Mathematical Monthly* 63(10), 718.
- Gosset, W. S. ("Student") (1908). The probable error of a mean. *Biometrika* 6(1), 1–25.
- Goodall, W. M. (1948). Removing the distance limitation in communication. *Engineering and Science* 11(3), March
  1948. (Read in part.)
- Goodman, D. J. and Gersho, A. (1974). Theory of an adaptive quantizer. *IEEE Transactions on Communications* 22(8),
  1037–1045. (The abstract read.)
- Goodman, D. J. and Wilkinson, R. M. (1975). A robust adaptive quantizer. *IEEE Transactions on Communications*
  23(11), 1362–1365. (The abstract read.)
- Gray, R. M. and Neuhoff, D. L. (1998). Quantization. *IEEE Transactions on Information Theory* 44(6), 2325–2383.
  (Abstract only.)
- Greenberger, D. M. and Yasin, A. (1988). Simultaneous wave and particle knowledge in a neutron interferometer.
  *Physics Letters A* 128, 391–394.
- Haar, A. (1933). Der Massbegriff in der Theorie der kontinuierlichen Gruppen. *Annals of Mathematics* 34, 147–169.
  (Not opened; as von Neumann, *Compositio Mathematica* 1, 1935, 106–114, gives it: that such a measure exists. That a
  compact group has only one is von Neumann's there.)
- Hall, R. R. (1970). A note on Farey series. *Journal of the London Mathematical Society* (2) 2, 139–148.
- Hamilton, W. R. (1843). On a new species of imaginary quantities connected with a theory of quaternions. *Proceedings
  of the Royal Irish Academy* 2, 424–434. (Read 13 November 1843, printed 1844.)
- Hammer, S. (1945). Estimating ore masses in gravity prospecting. *Geophysics* 10(1), 50–62.
- Hardy, G. H. (1915). On the expression of a number as the sum of two squares. *Quarterly Journal of Mathematics* 46,
  263–283.
- Hecke, E. (1918, 1920). Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen.
  *Mathematische Zeitschrift* 1, 357–376; 6, 11–51.
- Hensel, K. (1897). Über eine neue Begründung der Theorie der algebraischen Zahlen. *Jahresbericht der Deutschen
  Mathematiker-Vereinigung* 6, 83–88. (The volume is for 1897; some sources date it 1899.)
- Hermite, C. (1848). Note de M. Hermite. *Journal de Mathématiques Pures et Appliquées* 13, 15.
- Hooley, C. (1967). On Artin's conjecture. *Journal für die reine und angewandte Mathematik* 225, 209–220.
- Hopf, H. (1935). Über die Drehung der Tangenten und Sehnen ebener Kurven. *Compositio Mathematica* 2, 50–62.
- Hilbert, D. (1900). Über den Zahlbegriff. *Jahresbericht der Deutschen Mathematiker-Vereinigung* 8, 180–184. (Not
  opened.)
- Hölder, O. (1889). Ueber einen Mittelwerthssatz. *Göttinger Nachrichten*, 38–47.
- Hölder, O. (1901). Die Axiome der Quantität und die Lehre vom Mass. *Berichte über die Verhandlungen der Königlich
  Sächsischen Gesellschaft der Wissenschaften zu Leipzig, Mathematisch-Physische Classe* 53, 1–64. (Not opened.)
- Huisman, S. G., van der Veen, R. C. A., Sun, C. and Lohse, D. (2014). Multiple states in highly turbulent
  Taylor–Couette flow. *Nature Communications* 5, 3820. (Opened as arXiv 1604.04410.)
- Hurwitz, A. (1896). Über die Zahlentheorie der Quaternionen. *Nachrichten von der Gesellschaft der Wissenschaften zu
  Göttingen, Math.-phys. Klasse*, 313–340.
- Hurwitz, A. (1898). Über die Composition der quadratischen Formen von beliebig vielen Variablen. *Nachrichten von der
  Gesellschaft der Wissenschaften zu Göttingen, Math.-phys. Klasse*, 309–316.
- Hurwitz, A. (1919). *Vorlesungen über die Zahlentheorie der Quaternionen.* Berlin: Springer.
- Huxley, M. N. (2003). Exponential sums and lattice points III. *Proceedings of the London Mathematical Society* (3)
  87, 591–609.
- IAU (2015). Resolution B2, on recommended zero points for the absolute and apparent bolometric magnitude scales
  (the parsec as 648000/π au). XXIXth General Assembly, Honolulu.
- Illing, B., Fritschi, S., Kaiser, H., Klix, C. L., Maret, G. and Keim, P. (2017). Mermin–Wagner fluctuations in 2D
  amorphous solids. *Proceedings of the National Academy of Sciences* 114(8), 1856–1861.
  https://arxiv.org/abs/1510.05804 (Read in summary.)
- Iwasawa, K. (1949). On some types of topological groups. *Annals of Mathematics* 50(3), 507–558.
- Jacobi, C. G. J. (1828). Note sur la décomposition d'un nombre donné en quatre quarrés. *Journal für die reine und
  angewandte Mathematik* 3, 191.
- Jain, R. and Chlamtac, I. (1985). The P² algorithm for dynamic calculation of quantiles and histograms without storing
  observations. *Communications of the ACM* 28(10), 1076–1085.
- Jayant, N. S. (1973). Adaptive quantization with a one-word memory. *Bell System Technical Journal* 52(7), 1119–1144.
  (Read in part, its §3 closely.)
- Jaynes, E. T. (1963). Information theory and statistical mechanics. In K. W. Ford (ed.), *Statistical Physics*
  (Brandeis Summer Institute 1962), 181–218. Benjamin.
- Jaynes, E. T. (1968). Prior probabilities. *IEEE Transactions on Systems Science and Cybernetics* 4(3), 227–241.
- Jaynes, E. T. (1973). The well-posed problem. *Foundations of Physics* 3, 477–492.
- Kac, M. (1959). *Statistical Independence in Probability, Analysis and Number Theory.* Carus Mathematical Monographs
  12. Mathematical Association of America. (Not opened; read of in search summaries.)
- Kaczmarz, S. (1937). Angenäherte Auflösung von Systemen linearer Gleichungen. *Bulletin International de
  l'Académie Polonaise des Sciences et des Lettres* A 35, 355–357.
- Kakutani, S. (1944). Two-dimensional Brownian motion and harmonic functions. *Proceedings of the Imperial Academy
  (Tokyo)* 20(10), 706–714.
- Kargaev, P. and Zhigljavsky, A. (1997). Asymptotic distribution of the distance function to the Farey points. *Journal
  of Number Theory* 65, 130–149. (The paper not opened; title, volume and pages checked, its result as Marklof,
  arXiv:2310.11251, gives it.)
- Klein, F. (1871). Über die sogenannte Nicht-Euklidische Geometrie. *Mathematische Annalen* 4, 573–625.
- Klein, F. (1872). *Vergleichende Betrachtungen über neuere geometrische Forschungen.* Erlangen.
- Klein, F. (1884). *Vorlesungen über das Ikosaeder und die Auflösung der Gleichungen vom fünften Grade.* Leipzig:
  Teubner. (Not opened; the list of finite turns from memory, and checked for the sets used.)
- Knorr, N., Brune, H., Epple, M., Hirstein, A., Schneider, M. A. and Kern, K. (2002). Long-range adsorbate interactions
  mediated by a two-dimensional electron gas. *Physical Review B* 65, 115420. (Read.)
- Kramer, L., Ben-Jacob, E., Brand, H. and Cross, M. C. (1982). Wavelength selection in systems far from equilibrium.
  *Physical Review Letters* 49, 1891. (The abstract only.)
- Kramers, H. A. (1940). Brownian motion in a field of force and the diffusion model of chemical reactions. *Physica*
  7(4), 284–304. (§5 read.)
- Früh, W.-G. and Read, P. L. (1997). Wave interactions and the transition to chaos of baroclinic waves in a thermally
  driven rotating annulus. *Philosophical Transactions of the Royal Society A* 355(1722), 101–153. (The abstract read,
  in a catalogue; the paper not opened.)
- Kronecker, L. (1853). Über die algebraisch auflösbaren Gleichungen. *Monatsberichte der Königlich Preussischen
  Akademie der Wissenschaften zu Berlin*, 365–374. (Not opened; as Weber 1886 reports it, the powers of 2 left
  unproved.)
- Kummetz, R. (1999). Convergence of automorphisms of compact projective planes. *Journal of Geometry* 66(1–2),
  136–143. (Abstract only.)
- Lambert, J. H. (1772). *Anmerkungen und Zusätze zur Entwerfung der Land- und Himmelscharten.* In *Beyträge zum
  Gebrauche der Mathematik*, Theil III. Berlin.
- Kuznetsov, S. P. (2005). Example of a physical system with a hyperbolic attractor of the Smale–Williams type.
  *Physical Review Letters* 95, 144101. arXiv:nlin/0503041. (Read as its e-print.)
- Kuznetsov, S. P. and Seleznev, E. P. (2006). A strange attractor of the Smale–Williams type in the chaotic dynamics
  of a physical system. *Journal of Experimental and Theoretical Physics* 102, 355–364. (Abstract only.)
- Lagrange, J. L. (1770). Démonstration d'un théorème d'arithmétique. *Nouveaux Mémoires de l'Académie Royale des
  Sciences et Belles-Lettres de Berlin*, année 1770 (printed 1772), 123–133.
- Laguerre, E. (1853). Note sur la théorie des foyers. *Nouvelles annales de mathématiques* 12, 57–66.
- Langlands, R. P. (1970). Problems in the theory of automorphic forms. In *Lectures in Modern Analysis and Applications
  III*, Lecture Notes in Mathematics 170, 18–61. Berlin: Springer.
- Lee, D. N. (1976). A theory of visual control of braking based on information about time-to-collision. *Perception*
  5, 437–459.
- Legendre, A.-M. (1798). *Essai sur la théorie des nombres.* Paris: Duprat, an VI (1797–98).
- Lehmer, D. H. (1933). A note on trigonometric algebraic numbers. *American Mathematical Monthly* 40(3), 165–166.
- Leibniz, G. W., and Clarke, S. (1717). *A Collection of Papers … Relating to the Principles of Natural Philosophy and
  Religion.* London.
- Levitt, H. (1971). Transformed up-down methods in psychoacoustics. *Journal of the Acoustical Society of America*
  49(2B), 467–477.
- Liberzon, D. and Nešić, D. (2007). Input-to-state stabilization of linear systems with quantized state measurements.
  *IEEE Transactions on Automatic Control* 52(5), 767–781. (Read in part, on the first author's page: the rules and
  the results, not the proofs.)
- Lie, S. (1880). Theorie der Transformationsgruppen I. *Mathematische Annalen* 16, 441–528.
- Lie, S. (1890). Über die Grundlagen der Geometrie. *Berichte über die Verhandlungen der Königlich Sächsischen
  Gesellschaft der Wissenschaften zu Leipzig* 42, 284–321 and 355–418. (Not opened.)
- Lindemann, F. (1882). Ueber die Zahl π. *Mathematische Annalen* 20, 213–225.
- Liouville, J. (1850). Extension au cas des trois dimensions de la question du tracé géographique. Note VI in
  G. Monge, *Application de l'analyse à la géométrie*, 5th ed., Paris, 609–616.
- Lipschitz, R. (1886). *Untersuchungen über die Summen von Quadraten.* Bonn: Max Cohen & Sohn. (Foreword read, and as
  Hurwitz 1896 describes it.)
- Locatello, F., Bauer, S., Lucic, M., Rätsch, G., Gelly, S., Schölkopf, B. and Bachem, O. (2019). Challenging common
  assumptions in the unsupervised learning of disentangled representations. *Proceedings of the 36th International
  Conference on Machine Learning*, PMLR 97, 4114–4124.
- Lopez et al. (2025). Performance study of the vibrating wire technique to determine longitudinal magnetic field
  profile using scans to high wire harmonic. Data: Zenodo 10.5281/zenodo.15485044.
- Löwen, R. (1983). Topology and dimension of stable planes: On a conjecture of H. Freudenthal. *Journal für die reine
  und angewandte Mathematik* 343, 108–122. (Pages 108 to 110 read, not the proofs. It gives his "Vierdimensionale
  stabile Ebenen", *Geometriae Dedicata* 5 (1976), 239–294, for the basic facts; that was not opened.)
- Löwen, R. (2023). Helmut Salzmann and his legacy. arXiv:2310.09209. (§§2–3 read.)
- Machin, J. (1706), in W. Jones, *Synopsis palmariorum matheseos.* London.
- Malmquist, F. (1926). Sur la détermination d'une classe de fonctions analytiques par leurs valeurs dans un ensemble
  donné de points. *Comptes Rendus du Sixième Congrès des Mathématiciens Scandinaves* (Copenhagen, 1925), 253–259.
- McCullagh, P. (1992). Conditional inference and Cauchy models. *Biometrika* 79, 247–259.
- Mercator, G. (1569). *Nova et aucta orbis terrae descriptio ad usum navigantium emendate accommodata.* Duisburg.
- Mermin, N. D. (1968). Crystalline order in two dimensions. *Physical Review* 176, 250–254. (Not read.)
- Mikkola, S. and Tanikawa, K. (1999). Explicit symplectic algorithms for time-transformed Hamiltonians. *Celestial
  Mechanics and Dynamical Astronomy* 74, 287–295.
- Miller, M. C. and Komar, P. D. (1980). Oscillation sand ripples generated by laboratory apparatus. *Journal of
  Sedimentary Petrology* 50, 173–182. (Not opened; as cited in Wiberg and Harris 1994.)
- Misner, C. W. (1969). Mixmaster universe. *Physical Review Letters* 22, 1071–1074. (Not opened.)
- Möbius, A. F. (1827). *Der barycentrische Calcul.* Barth, Leipzig. (Not opened.)
- Néel, L. (1949). Théorie du traînage magnétique des ferromagnétiques en grains fins avec application aux terres
  cuites. *Annales de Géophysique* 5, 99–136. (Not opened; pages checked, its law as later accounts give it.)
- Nereson, N. A., Hindmarsh, R. C. A. and Raymond, C. F. (1998). Sensitivity of the divide position at Siple Dome,
  West Antarctica, to boundary forcing. *Annals of Glaciology* 27, 207–214. (The abstract read, the rest searched.)
- Nereson, N. A., Raymond, C. F., Waddington, E. D. and Jacobel, R. W. (1998). Migration of the Siple Dome ice divide,
  West Antarctica. *Journal of Glaciology* 44, 643–652. (The abstract read.)
- Neumann, C. (1870). *Ueber die Principien der Galilei-Newton'schen Theorie.* Teubner, Leipzig.
- Newton, I. (1687). *Philosophiæ Naturalis Principia Mathematica.* London.
- Nie, X. and Wang, S. (2026). Edge-stabilized rotating flames in a circular Hele-Shaw cell. arXiv 2603.22116; and
  Cavity-stabilized rotating flames in a circular Hele-Shaw burner. arXiv 2604.08035.
- Niederer, U. (1972). The maximal kinematical invariance group of the free Schrödinger equation. *Helvetica Physica
  Acta* 45, 802–810.
- Nienhuis, J. H., Perron, J. T., Kao, J. C. T. and Myrow, P. M. (2014). Wavelength selection and symmetry breaking in
  orbital wave ripples. *Journal of Geophysical Research: Earth Surface* 119, 2239–2257. (Read in part.)
- Niven, I. (1956). *Irrational Numbers.* Carus Mathematical Monographs 11. Mathematical Association of America.
- Ovsienko, V. and Tabachnikov, S. (1995). Sturm theory, Ghys theorem on zeroes of the Schwarzian derivative and
  flattening of Legendrian curves. arXiv dg-ga/9510007. (Read at the passage used, p. 6.)
- Peano, G. (1889). *Arithmetices principia, nova methodo exposita.* Turin: Bocca.
- Poincaré, H. (1895). Analysis situs. *Journal de l'École Polytechnique* (2) 1, 1–121.
- Poincaré, H. (1902). *La Science et l'hypothèse.* Paris. (1908). *Science et méthode.* Paris.
- Preto, M. and Tremaine, S. (1999). A class of symplectic integrators with adaptive time step for separable Hamiltonian
  systems. *The Astronomical Journal* 118, 2532–2541.
- Qian, T. and Wang, Y.-B. (2011). Adaptive Fourier series, a variation of greedy algorithm. *Advances in
  Computational Mathematics* 34, 279–293.
- Rains, E. M. (2003). Images of eigenvalue distributions under power maps. *Probability Theory and Related Fields*
  125, 522–538.
- Rayleigh, Lord (1887). On the behaviour of iron and steel under the operation of feeble magnetic forces.
  *Philosophical Magazine* 23, 225–245. (Not opened.)
- Rieger, D., Günzler, S. et al. (2023). Fano interference in microwave resonator measurements. Data: Zenodo
  10.5281/zenodo.7767046.
- Robbins, H. and Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics* 22(3),
  400–407. (Abstract only.)
- Rodrigues, O. (1840). Des lois géométriques qui régissent les déplacements d'un système solide dans l'espace. *Journal
  de Mathématiques Pures et Appliquées* 5, 380–440.
- Rokhlin, V. A. (1961). Exact endomorphisms of a Lebesgue space. *Izvestiya Akademii Nauk SSSR, Seriya
  Matematicheskaya* 25, 499–530. (Not opened; as Bruin and Kalle 2014 give it, from its Hungarian printing of
  1964.)
- Roy, W. (1785). An account of the measurement of a base on Hounslow-Heath. *Philosophical Transactions* 75, 385–480.
- Schöpfer, M. P. J., Arslan, A., Walsh, J. J. and Childs, C. (2011). Reconciliation of contrasting theories for
  fracture spacing in layered rocks. *Journal of Structural Geology* 33. (The authors' copy, read in part; it cites
  Price, N. J., 1966, *Fault and Joint Development in Brittle and Semi-Brittle Rock*, and Kelly, A. and Tyson, W. R.,
  1965, *Journal of the Mechanics and Physics of Solids* 13, 329–350, neither opened.)
- Salzmann, H. (1962). Kompakte zweidimensionale projektive Ebenen. *Mathematische Annalen* 145, 401–428. (Read whole.)
- Salzmann, H. R. (1969). Geometries on surfaces. *Pacific Journal of Mathematics* 29(2), 397–402. (Read whole.)
- Salzmann, H. (1975). Homogene kompakte projektive Ebenen. *Pacific Journal of Mathematics* 60(2), 217–234. (Pages 217
  to 223 read. The case used here, proved in the paper of 1962, is stated on p. 217 as known.)
- Sanov, I. N. (1957). On the probability of large deviations of random variables. *Matematicheskii Sbornik* 42(84),
  11–44.
- Schrödinger, E. (1944). *What Is Life? The Physical Aspect of the Living Cell.* Cambridge: Cambridge University Press.
- Secrest, N. J. et al. (2021). A test of the cosmological principle with quasars. *Astrophysical Journal Letters* 908,
  L51.
- Serret, J.-A. (1848). Sur un théorème relatif aux nombres entiers. *Journal de Mathématiques Pures et Appliquées* 13,
  12–14.
- Sharon, Y. and Liberzon, D. (2012). Input to state stabilizing controller for systems with coarse quantization.
  *IEEE Transactions on Automatic Control* 57(4), 830–844. (Read in part, on the second author's page: the rules and
  the results, not the proofs.)
- Shepard, R. N. (1964). Circularity in judgments of relative pitch. *Journal of the Acoustical Society of America*
  36(12), 2346–2353.
- Shotorban, B. (2014). Intrinsic fluctuations of dust grain charge in multi-component plasmas. *Physics of Plasmas* 21,
  033702. arXiv:1308.3173. (Read in part.)
- Sinai, Ya. G. (1970). Dynamical systems with elastic reflections. *Russian Mathematical Surveys* 25(2), 137–189.
  (Abstract only.)
- Snellius, W. (1617). *Eratosthenes Batavus.* Leiden.
- Solovay, R. M. (1970). A model of set-theory in which every set of reals is Lebesgue measurable. *Annals of
  Mathematics* 92(1), 1–56. (Not opened.)
- Srama, R. and others (2011). The cosmic dust analyser onboard Cassini: ten years of discoveries. *CEAS Space Journal*
  2, 3–16. arXiv:1802.04772. (As a search gave it.)
- Srinivasan, M. V., Zhang, S. W., Chahl, J. S., Barth, E. and Venkatesh, S. (2000). How honeybees make grazing
  landings on flat surfaces. *Biological Cybernetics* 83(3), 171–183.
- Staudt, K. G. C. von (1847). *Geometrie der Lage.* Nürnberg: Bauer und Raspe.
- Steinhaus, H. (1920). Sur les distances des points dans les ensembles de mesure positive. *Fundamenta Mathematicae*
  1, 93–104. (Not opened.)
- Stevens, S. S. (1946). On the theory of scales of measurement. *Science* 103(2684), 677–680.
- Stolfi, J. (1991). *Oriented Projective Geometry: A Framework for Geometric Computations.* Academic Press.
- Stroh, R. W. (1970). *Optimum and Adaptive Differential Pulse Code Modulation.* Ph.D. thesis, Polytechnic Institute of
  Brooklyn. (Not opened; as Jayant 1973 gives it.)
- Størmer, C. (1897). Sur l'application de la théorie des nombres entiers complexes à la solution en nombres rationnels
  de l'équation c₁ arctg x₁ + … + cₙ arctg xₙ = kπ/4. *Archiv for Mathematik og Naturvidenskab* 19(3), 1–95.
- Stray, B., Lamb, A., Kaushik, A., Vovrosh, J., Rodgers, A., Winch, J., Hayati, F., Boddice, D., Stabrawa, A.,
  Niggebaum, A., Langlois, M., Lien, Y.-H., Lellouch, S., Roshanmanesh, S., Ridley, K., de Villiers, G., Brown, G.,
  Cross, T., Tuckwell, G., Faramarzi, A., Metje, N., Bongs, K. and Holynski, M. (2022). Quantum sensing for gravity
  cartography. *Nature* 602, 590–594.
- Takenaka, S. (1925). On the orthogonal functions and a new formula of interpolation. *Japanese Journal of
  Mathematics* 2, 129–145.
- Tan, L. (1996). The group of rational points on the unit circle. *Mathematics Magazine* 69(3), 163–171.
- Tarduno, J. A. and others (2003). The Emperor Seamounts: southward motion of the Hawaiian hotspot plume in Earth's
  mantle. *Science* 301, 1064–1069. (The abstract read.)
- Tarski, A. (1951). *A Decision Method for Elementary Algebra and Geometry*, 2nd ed. Berkeley: University of
  California Press. (Not opened.)
- Tate, J. T. (1950). *Fourier Analysis in Number Fields and Hecke's Zeta-Functions.* Thesis, Princeton. In Cassels,
  J. W. S. and Fröhlich, A. (eds.) (1967), *Algebraic Number Theory*, 305–347. London: Academic Press.
- Thomas, L. H. (1926). The motion of the spinning electron. *Nature* 117, 514.
- Tomita, A. and Chiao, R. Y. (1986). Observation of Berry's topological phase by use of an optical fiber. *Physical
  Review Letters* 57, 937–940.
- Trefethen, L. N. and Weideman, J. A. C. (2014). The exponentially convergent trapezoidal rule. *SIAM Review*
  56(3), 385–458.
- Trotter, H. F. (1959). On the product of semi-groups of operators. *Proceedings of the American Mathematical Society*
  10, 545–551.
- Uieda, L., Barbosa, V. C. F. and Braitenberg, C. (2016). Tesseroids: forward-modeling gravitational fields in
  spherical coordinates. *Geophysics* 81(5), F41–F48.
- Ulam, S. M. and von Neumann, J. (1947). On combination of stochastic and deterministic processes (abstract).
  *Bulletin of the American Mathematical Society* 53(11), 1120.
- Umeno, K. (1998). Exactly solvable chaos and addition theorems of elliptic functions (arXiv:chao-dyn/9704007, v3).
- Van Oosterom, A. and Strackee, J. (1983). The solid angle of a plane triangle. *IEEE Transactions on Biomedical
  Engineering* BME-30(2), 125–126.
- Viète, F. (1593). *Variorum de rebus mathematicis responsorum liber VIII.* Tours.
- Visser, R. G., Ormel, C. W., Dominik, C. and Ida, S. (2020). Spinning up planetary bodies by pebble accretion.
  *Icarus* 335, 113380. https://arxiv.org/abs/1907.04368 (The introduction only.)
- Vokrouhlický, D. and Karas, V. (1998). Stellar dynamics in a galactic centre surrounded by a massive accretion disc.
  I. Newtonian description. *Monthly Notices of the Royal Astronomical Society*.
  https://arxiv.org/abs/astro-ph/9805011 (Searched for the loss at a passage.)
- von Larcher, Th. and Egbers, C. (2005). Experiments on transitions of baroclinic waves in a differentially heated
  rotating annulus. *Nonlinear Processes in Geophysics* 12, 1033–1041. (The narrow-ring results opened.)
- Wallis, J. (1656). *Arithmetica infinitorum.* Oxford.
- Wantzel, P. L. (1837). Recherches sur les moyens de reconnaître si un problème de géométrie peut se résoudre avec la
  règle et le compas. *Journal de Mathématiques Pures et Appliquées* 2, 366–372.
- Weber, H. (1886). Theorie der Abel'schen Zahlkörper. *Acta Mathematica* 8, 193–263. (First page read.)
- Weihs, G., Jennewein, T., Simon, C., Weinfurter, H. and Zeilinger, A. (1998). Violation of Bell's inequality under
  strict Einstein locality conditions. *Physical Review Letters* 81, 5039–5043.
- Weyl, H. (1918). *Raum, Zeit, Materie*. Springer, Berlin. English translation by H. L. Brose, *Space–Time–Matter*,
  Methuen, London, 1922.
- Whitehead, H., Rowan, C. and Kocsis, B. (2025). Hydrodynamic simulations of black hole evolution in AGN discs II:
  inclination damping for partially embedded satellites. *Monthly Notices of the Royal Astronomical Society* 543,
  3768–3782. https://arxiv.org/abs/2505.23899 (The abstract read, and searched for the loss at a passage.)
- Wiberg, P. L. and Harris, C. K. (1994). Ripple geometry in wave-dominated environments. *Journal of Geophysical
  Research* 99, 775–789. (As later papers give it.)
- Widrow, B. (1956). A study of rough amplitude quantization by means of Nyquist sampling theory. *IRE Transactions on
  Circuit Theory* 3(4), 266–276. (Abstract only.)
- Wigner, E. (1939). On unitary representations of the inhomogeneous Lorentz group. *Annals of Mathematics* 40(1),
  149–204.
- Wilbraham, H. (1848). On a certain periodic function. *Cambridge and Dublin Mathematical Journal* 3, 198–201.
- Xian, J., Zhang, F., Dou, L. and Chen, Z. (2025). The secular periodic evolution of X-ray quasi-periodic eruptions
  driven by star-disc collisions. https://arxiv.org/abs/2505.02596 (The abstract read, and searched for the rates.)
- Zhilenko, D., Krivonosova, O., Gritsevich, M. and Read, P. (2018). Wave number selection in the presence of noise:
  experimental results. *Chaos* 28, 053110. The introduction and results read; the randomness is quoted there from
  their earlier work, not opened.

The entries were checked against Crossref and library catalogues on 3 November 2026; Malmquist (1926) is given as it is
usually cited, Lie (1880), added 10 November, as `plans/srb-plan.md` cites it, and Buffon (1777), Cauchy (1841) and
Crofton (1868),
added 10 November: Crofton checked against the Royal Society's catalogue, Cauchy against a later reference list, and
Buffon to the volume only; Niven (1956), de Moivre (1733), Wallis (1656) and the IAU's resolution (2015) as they are
usually cited.

- Arnold, B. C. and Brockett, P. L. (1992). On distributions whose component ratios are Cauchy. *The American
  Statistician* 46(1), 25–26. (Abstract only.)
- Parry, W. (1964). Intrinsic Markov chains. *Transactions of the American Mathematical Society* 112, 55–66. (Abstract
  only.)
- Vicsek, T., Czirók, A., Ben-Jacob, E., Cohen, I. and Shochet, O. (1995). Novel type of phase transition in a system of
  self-driven particles. *Physical Review Letters* 75(6), 1226–1229. (Opened as arXiv:cond-mat/0611743.)
- Whitehead, A. N. (1929). *Process and Reality: An Essay in Cosmology*. Macmillan. (Opened at p. 32.)
- Triggs, B., McLauchlan, P. F., Hartley, R. I. and Fitzgibbon, A. W. (2000). Bundle adjustment: a modern synthesis.
  In *Vision Algorithms: Theory and Practice*, LNCS 1883, 298–372. Springer. (Opened at §9.)
- Wildberger, N. J. (2005). *Divine Proportions: Rational Trigonometry to Universal Geometry*. Wild Egg. (Its first
  chapter opened, not the book.)

*Added with the rewrite, 18 December 2026, and checked on 24 December 2026 (`plans/references-check.md`); the sources of
the runs are in the physics paper and the plans.*

- Brocot, A. (1861). Calcul des rouages par approximation, nouvelle méthode. *Revue Chronométrique* 3, 186–194. (Not
  opened; as Backhouse and Ferreira, arXiv:1506.05981, give it.)
- Daniels, H. E. (1962). Processes generating permutation expansions. *Biometrika* 49, 139–149. (Abstract only.)
- Denjoy, A. (1932). Sur une fonction de Minkowski. *Comptes rendus de l'Académie des Sciences* 194, 44–46; and (1938).
  Sur une fonction réelle de Minkowski. *Journal de Mathématiques Pures et Appliquées* (9) 17, 105–151. (Not opened; as
  Beaver and Garrity, arXiv:math/0210480, give them.)
- Giampieri, M. and Isola, S. (2005). A one-parameter family of analytic Markov maps with an intermittency transition.
  *Discrete and Continuous Dynamical Systems* 12(1), 115–136. (Opened as arXiv:math/0308020.)
- Minkowski, H. (1904). Zur Geometrie der Zahlen. *Verhandlungen des III. Internationalen Mathematiker-Kongresses in
  Heidelberg*, 164–173. (Opened at pp. 171–172.)
- Parry, W. (1962). Ergodic properties of some permutation processes. *Biometrika* 49, 151–154. (Not opened; what it
  proves of pairs is from a search's account.)
- Salem, R. (1943). On some singular monotonic functions which are strictly increasing. *Transactions of the American
  Mathematical Society* 53, 427–439. (Not opened; as Beaver and Garrity give it.)
- Stern, M. A. (1858). Ueber eine zahlentheoretische Funktion. *Journal für die reine und angewandte Mathematik* 55,
  193–220. (Opened at the opening and p. 208.)
- Thaler, M. (1983). Transformations on [0, 1] with infinite invariant measures. *Israel Journal of Mathematics* 46,
  67–96. (Not opened; as Lenci, arXiv:1511.05906, gives it.)
- Yao, A. C. and Knuth, D. E. (1975). Analysis of the subtractive algorithm for greatest common divisors. *Proceedings
  of the National Academy of Sciences* 72(12), 4720–4722. (Abstract only.)

*Added with EUC, 18 December 2026, Daniels and Denjoy with the check; all checked on 24 December 2026
(`plans/references-check.md`).*

- Fischer, M. C., Gutiérrez-Medina, B. and Raizen, M. G. (2001). Observation of the quantum Zeno and anti-Zeno effects
  in an unstable system. *Physical Review Letters* 87, 040402.
- Fock, V. and Krylov, N. (1947). On the uncertainty relation between time and energy. *Journal of Physics (USSR)* 11,
  112–120. (Not opened; as Khalfin gives it.)
- Itano, W. M., Heinzen, D. J., Bollinger, J. J. and Wineland, D. J. (1990). Quantum Zeno effect. *Physical Review A*
  41, 2295–2300.
- Khalfin, L. A. (1958). Contribution to the decay theory of a quasi-stationary state. *Soviet Physics JETP* 6,
  1053–1063. (In Russian, December 1957: 33, 1371–1382.)
- Kofman, A. G. and Kurizki, G. (2000). Acceleration of quantum decay processes by frequent observations. *Nature* 405,
  546–550. (Read in their longer account, arXiv:quant-ph/0102002.)
- Mandelstam, L. and Tamm, I. (1945). The uncertainty relation between energy and time in non-relativistic quantum
  mechanics. *Journal of Physics (USSR)* 9, 249–254. (Not opened; as Margolus and Levitin give it.)
- Margolus, N. and Levitin, L. B. (1998). The maximum speed of dynamical evolution. *Physica D* 120, 188–195.
  arXiv:quant-ph/9710043.
- Misra, B. and Sudarshan, E. C. G. (1977). The Zeno's paradox in quantum theory. *Journal of Mathematical Physics* 18,
  756–763. (Abstract only.)
- Paley, R. E. A. C. and Wiener, N. (1934). *Fourier Transforms in the Complex Domain*. American Mathematical Society.
  (Not opened; the theorem as Khalfin gives it.)
- Wang, P., Luan, C.-Y., Qiao, M., Um, M., Zhang, J., Wang, Y., Yuan, X., Gu, M., Zhang, J. and Kim, K. (2021). Single
  ion qubit with estimated coherence time exceeding one hour. *Nature Communications* 12, 233.

*Added with ZNO, 18 December 2026. Fischer et al. and Wang et al. were read in their arXiv e-prints (quant-ph/0104035,
2008.00251); the rest checked on 24 December 2026 (`plans/references-check.md`).*

- Chapman, M. S., Hammond, T. D., Lenef, A., Schmiedmayer, J., Rubenstein, R. A., Smith, E. and Pritchard, D. E.
  (1995). Photon scattering from atoms in an atom interferometer: coherence lost and regained. *Physical Review
  Letters* 75, 3783–3787. (Abstract only.)
- Gallis, M. R. and Fleming, G. N. (1990). Environmental and spontaneous localization. *Physical Review A* 42, 38–48.
  (Not opened; as Tegmark gives it.)
- Helmholtz, H. von (1868). Über die Thatsachen, die der Geometrie zum Grunde liegen. *Nachrichten von der Königl.
  Gesellschaft der Wissenschaften zu Göttingen* 9, 193–221. (Not opened.)
- Helstrom, C. W. (1976). *Quantum Detection and Estimation Theory*. Academic Press. (Not opened; the best read
  of two states as Fuchs's thesis, arXiv:quant-ph/9601020, gives it.)
- Hornberger, K., Uttenthaler, S., Brezger, B., Hackermüller, L., Arndt, M. and Zeilinger, A. (2003). Collisional
  decoherence observed in matter wave interferometry. *Physical Review Letters* 90, 160401.
- Joos, E. and Zeh, H. D. (1985). The emergence of classical properties through interaction with the environment.
  *Zeitschrift für Physik B* 59, 223–243. (Not opened; as Joos's later review, arXiv:quant-ph/9803052, gives it.)
- Kokorowski, D. A., Cronin, A. D., Roberts, T. D. and Pritchard, D. E. (2001). From single- to multiple-photon
  decoherence in an atom interferometer. *Physical Review Letters* 86, 2191–2195.
- Pfau, T., Spälter, S., Kurtsiefer, C., Ekstrom, C. R. and Mlynek, J. (1994). Loss of spatial coherence by a single
  spontaneous emission. *Physical Review Letters* 73, 1223–1226. (Abstract only.)
- Stern, A., Aharonov, Y. and Imry, Y. (1990). Phase uncertainty and loss of interference: a general picture. *Physical
  Review A* 41, 3436–3448. (Abstract only.)
- Tegmark, M. (1993). Apparent wave function collapse caused by scattering. *Foundations of Physics Letters* 6,
  571–590. arXiv:gr-qc/9310032.
- Zurek, W. H. (1991). Decoherence and the transition from quantum to classical. *Physics Today* 44(10), 36–44.
  (Read in his revision of 2002, arXiv:quant-ph/0306072.)
- Zurek, W. H. (2003). Decoherence, einselection, and the quantum origins of the classical. *Reviews of Modern Physics*
  75, 715–775. arXiv:quant-ph/0105127.

*Added with DCH, 19 December 2026, and Zurek 2003 with the check. Kokorowski et al. and Hornberger et al. were read in
their arXiv e-prints (quant-ph/0009044, quant-ph/0303093); the rest checked on 24 December 2026
(`plans/references-check.md`).*

- Bauer, M. and Bernard, D. (2011). Convergence of repeated quantum nondemolition measurements and wave-function
  collapse. *Physical Review A* 84, 044103. arXiv:1106.4953.
- Brune, M., Haroche, S., Lefevre, V., Raimond, J.-M. and Zagury, N. (1990). Quantum nondemolition measurement of small
  photon numbers by Rydberg-atom phase-sensitive detection. *Physical Review Letters* 65, 976–979.
  (Abstract only.)
- Chernoff, H. (1952). A measure of asymptotic efficiency for tests of a hypothesis based on the sum of observations.
  *Annals of Mathematical Statistics* 23, 493–507. (Abstract only.)
- Cramér, H. (1938). Sur un nouveau théorème-limite de la théorie des probabilités. *Actualités Scientifiques et
  Industrielles* 736, 5–23. (Read in Touchette's translation, arXiv:1802.05988, which gives the pages as 2–23.)
- Fuchs, C. A. and Caves, C. M. (1995). Mathematical techniques for quantum communication theory. *Open Systems and
  Information Dynamics* 3, 345–356. arXiv:quant-ph/9604001.
- Guerlin, C., Bernu, J., Deléglise, S., Sayrin, C., Gleyzes, S., Kuhr, S., Brune, M., Raimond, J.-M. and Haroche, S.
  (2007). Progressive field-state collapse and quantum non-demolition photon counting. *Nature* 448, 889–893.
  arXiv:0707.3880.

*Added with QND, 19 December 2026. Guerlin et al. was read in its arXiv e-print (0707.3880); the rest checked on
24 December 2026 (`plans/references-check.md`).*

- Björk, G. and Karlsson, A. (1998). Complementarity and quantum erasure in welcher Weg experiments. *Physical Review
  A* 58, 3477–3483. (Abstract only.)
- Englert, B.-G. and Bergou, J. A. (2000). Quantitative quantum erasure. *Optics Communications* 179, 337–355. (Not
  opened; what it says not checked.)
- Ma, X.-S., Kofler, J., Qarry, A., Tetik, N., Scheidl, T., Ursin, R., Ramelow, S., Herbst, T., Ratschbacher, L.,
  Fedrizzi, A., Jennewein, T. and Zeilinger, A. (2013). Quantum erasure with causally disconnected choice. *Proceedings
  of the National Academy of Sciences* 110, 1221–1226. arXiv:1206.6578.
- Schwindt, P. D. D., Kwiat, P. G. and Englert, B.-G. (1999). Quantitative wave-particle duality and nonerasing quantum
  erasure. *Physical Review A* 60, 4285–4290. arXiv:quant-ph/9908072.
- Scully, M. O. and Drühl, K. (1982). Quantum eraser: a proposed photon correlation experiment concerning observation
  and "delayed choice" in quantum mechanics. *Physical Review A* 25, 2208–2213. (Abstract only.)

*Added with ERA, 19 December 2026. Schwindt et al. and Ma et al. were read in their arXiv e-prints (quant-ph/9908072 and
1206.6578); the rest checked on 24 December 2026 (`plans/references-check.md`).*

- Berry, D. W. and Wiseman, H. M. (2000). Optimal states and almost optimal adaptive measurements for quantum
  interferometry. *Physical Review Letters* 85, 5098–5101. arXiv:quant-ph/0009117.
- Cleve, R., Ekert, A., Macchiavello, C. and Mosca, M. (1998). Quantum algorithms revisited. *Proceedings of the Royal
  Society of London A* 454, 339–354. arXiv:quant-ph/9708016.
- Fejér, L. (1904). Untersuchungen über Fouriersche Reihen. *Mathematische Annalen* 58, 51–69.
- Higgins, B. L., Berry, D. W., Bartlett, S. D., Wiseman, H. M. and Pryde, G. J. (2007). Entanglement-free
  Heisenberg-limited phase estimation. *Nature* 450, 393–396. arXiv:0709.2996.
- Holevo, A. S. (1984). Covariant measurements and imprimitivity systems. *Lecture Notes in Mathematics* 1055, 153–172.
  (Not opened; the variance as Berry and Wiseman give it.)
- Kitaev, A. Yu. (1995). Quantum measurements and the Abelian stabilizer problem. arXiv:quant-ph/9511026.

*Added with HND, 19 December 2026. Higgins et al. was read in its arXiv e-print (0709.2996); the rest checked on
24 December 2026 (`plans/references-check.md`).*

- Griffiths, R. B. and Niu, C.-S. (1996). Semiclassical Fourier transform for quantum computation. *Physical Review
  Letters* 76, 3228–3231. arXiv:quant-ph/9511007.
- Martín-López, E., Laing, A., Lawson, T., Alvarez, R., Zhou, X.-Q. and O'Brien, J. L. (2012). Experimental realization
  of Shor's quantum factoring algorithm using qubit recycling. *Nature Photonics* 6, 773–776. arXiv:1111.4147.
- Monz, T., Nigg, D., Martinez, E. A., Brandl, M. F., Schindler, P., Rines, R., Wang, S. X., Chuang, I. L. and Blatt,
  R. (2016). Realization of a scalable Shor algorithm. *Science* 351, 1068–1070. arXiv:1507.08852.
- Mosca, M. and Ekert, A. (1999). The hidden subgroup problem and eigenvalue estimation on a quantum computer. *Lecture
  Notes in Computer Science* 1509, 174–188. arXiv:quant-ph/9903071.
- Parker, S. and Plenio, M. B. (2000). Efficient factorization with a single pure qubit and log N mixed qubits.
  *Physical Review Letters* 85, 3049–3052. arXiv:quant-ph/0001066.
- Shor, P. W. (1997). Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer.
  *SIAM Journal on Computing* 26, 1484–1509. arXiv:quant-ph/9508027.

*Added with SFT, 19 December 2026. Martín-López et al. and Monz et al. were read in their arXiv e-prints; the rest
checked on 24 December 2026 (`plans/references-check.md`).*

- Ward, W. (1988). Proportionate rocker balance. US Patent 4,792,002.

*Added with the mechanism's search, 22 December 2026; its front page and first two columns were read.*

- Bombelli, L., Lee, J., Meyer, D. and Sorkin, R. D. (1987). Space-time as a causal set. *Physical Review Letters* 59(5),
  521–524. (Abstract only.)
- Burnet, J. (1920). *Early Greek Philosophy*, 3rd ed. A. & C. Black. (Heraclitus, Burnet's fragment 20, Diels's 30.)
- Fredkin, E. (1990). An informational process based on reversible universal cellular automata. *Physica D* 45(1–3),
  254–270. (Not opened; its title and pages only.)
- Leibniz, G. W. (1714). *Monadology*. In R. Latta (trans.), *The Monadology and Other Philosophical Writings*, Oxford,
  1898. (§§7, 22 and 56.)
- Peirce, C. S. (1891). The architecture of theories. *The Monist* 1(2), 161–176.
- Rovelli, C. (1996). Relational quantum mechanics. *International Journal of Theoretical Physics* 35(8), 1637–1678.
- Sorkin, R. D. (2003). Causal sets: discrete gravity. arXiv:gr-qc/0309009.
- Wheeler, J. A. (1983). Law without law. In J. A. Wheeler and W. H. Zurek (eds.), *Quantum Theory and Measurement*,
  182–213. Princeton University Press.
- Wolfram, S. (2002). *A New Kind of Science*. Wolfram Media. (Opened at p. 486.)
- Wolfram, S. (2020). A class of models with the potential to represent fundamental physics. *Complex Systems* 29(2),
  107–536.
- Zuse, K. (1969). *Rechnender Raum*. Vieweg. (Not opened; as catalogues and Wolfram 2020, which lists its article of
  1967, give it.)

*Added with §15's neighbours, 24 December 2026; each read at the passage used except where marked
(`plans/references-check.md`).*

- Alonso, J. and Benítez, C. (1997). Area orthogonality in normed linear spaces. *Archiv der Mathematik* 68(1), 70–76.
  (Not opened; as Balestro, Martini and Teixeira give it.)
- Balestro, V., Martini, H. and Teixeira, R. (2019). A new geometric view on Sturm–Liouville eigenvalue problems.
  *Monatshefte für Mathematik* 190, 213–236. (Section 5 read, in arXiv 1809.02975.)
- Green, L. W. (1963). Auf Wiedersehensflächen. *Annals of Mathematics* 78(2), 289–299. (Not opened; as Pries gives it.)
- Pries, C. (2009). Geodesics closed on the projective plane. *Geometric and Functional Analysis* 18(5), 1774–1785.
  (Abstract and introduction read, in arXiv 0710.0951.)

*Added with §3's squeeze, 26 December 2026.*
