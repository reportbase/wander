# One pair, read and written: the cycle the bit makes

*The forty-second of a series of essays on what can be known from where one stands. Draft, 14 December 2026 (Tom: "let's
turn out attention to the read write hypothesis and how the read and write differ in how they manage the bit, and the
cycle that that creates."; "much of this is also been explored classically.   however, we have some new ideas that may
finally explain how that are connected into a cycle."; "do the search first"; "this deserves a new essay."). It gathers
R1643–R1649 and R1652 (and, since 15 December, R1657–R1658 and, since 16 December, R1660–R1667, with R1821 and R1822, and the BYS, PBY, PIW, XMT, ENS, PLM, BLC, HYC, CPV, OBC, KNV, ZBW and GPD runs in §7), the runs behind them, CBU, CNS and BIT (`plans/cbu-plan.md` to `plans/cbu7-plan.md`,
`plans/cns-plan.md`, `plans/bit-plan.md`), and a search of the literature made the same day. It can be read alone.
Every piece below is classical, and the essay names where each comes from. What is the series' own is the hinge that
joins them into a cycle, and that is a reading, searched for and not found stated.*

A baker kneads dough. The slab is stretched to twice its length, folded back on itself, stretched again, folded again.
A raisin somewhere in it lands, after each fold, either in the half that stayed put or in the half that was turned over.
Write down which, fold by fold, and the list of halves is a string of 0s and 1s; read the string back and the raisin's
first place is recovered to one part in two, four, eight, as many as there were folds. Two things make this work. Each
fold takes the whole slab, not some part of it, and leaves one answer, which half. And after the fold the slab is a slab
again, the same shape, evenly spread, ready for the next.

This essay is about those two things. Its claim is that the series' read and write are the baker's two moves: the read
holds the whole pair and its relation space at once and keeps nothing; the write keeps one end and moves on. They
handle the same pair, the bit, in opposite ways, and the way the one hands over to the other is a cycle. Each piece of
that is classical, mathematics a century old or more. The cycle, the relation space's continuum held in a read and the
write's choice joined so that each makes the next, is what the series adds.

---

## 1. How the read holds the bit

A bit is two ends, 0 and 1, and the space between them (R1633, R1647). Take any point; from it pick another. Their gap is
the thumb, and it sets up the relation space between two parties, h and v, from all of the one to all of the other. In
slopes s = v/h the space runs from home, s = 0, through the corner, s = 1, to the horizon, s = ∞.

The read holds that whole space at once, as one act (R1644). It does not pass along it or take time over it; it is given
whole, the Cauchy heat 1/(1 + s²) laid over every value between the two ends (R1643). Its symmetry is the exchange,
s ↔ 1/s, which swaps home and the horizon and fixes the corner, so the corner is the read's median, its equal share, the
first thing any reader finds (R1630, R1648). What the read does not have is as important. It has no record: nothing is
kept, no end preferred. It has no scale: one read has a ratio, never a size (R1635). It has no total as a number: the
heat's total, the one chart-free number the angle's chart names π/2, is a completion the read never makes (R1639).

So the read uses the pair as a *frame*. Both ends are present, as the bounds of a continuum, and neither is chosen. In
the series' gloss, bits are read over a continuum and written as a choice (R1647): the continuum is the relation
space's and its map's, and the read on it is a ring of K places (R1707).

## 2. How the write uses it

The write does the opposite. It keeps one end. Its record is one bit, which of two named ends; log₂ K bits, which of the
K equal slots laid on the space, is a write too, the slot kept, and one read of K slots can leave it, or log₂ K reads at
K = 2 (R1644, R1664, R1821). The bit counts the write: at K = 2 it is the whole of it. A write is the slot a cycle keeps or the change a
thing undergoes, with a size.

Keeping an end breaks the exchange. The read was even between home and the horizon; the record is not. And keeping an
end moves the pivot: the next read is taken from where the write left things (R1645). A write does not undo or collapse
the read before it. It fixes the ends of the next one.

That is the difference in one line. The read holds the pair as two bounds of a continuum, symmetric and unkept; the
write holds it as a choice, one end kept and the symmetry spent. One pair, two uses (R1647).

## 3. The handover

Here is the hinge. When the write keeps an end, the read's corner, its median, the point it found and could not choose,
becomes the *other end* of the next read. The next relation space runs from the end kept to the old corner, and the
next read's corner falls in the middle of that.

On slopes this is exact, and it is a map every mathematician knows. Keep the near half (bit 0, s below the corner) and
the next read's space is laid by

  s ↦ 2s / (1 − s²),

which keeps home where it was and sends the old corner to the horizon. Keep the far half (bit 1, s above the corner) and
it is

  s ↦ ½(s − 1/s),

which keeps the horizon and sends the old corner home. Each branch is the slope of a doubled turn, and together they
are the doubling map, written on slopes; the second is half of Boole's map s − 1/s. Run the cycle and each pass peels
off one binary digit of where the first picked point lay: the record of the writes is the binary word of that place on
the relation space's continuum, digit by digit, as the baker's list of halves is the raisin's place (CBU run 1,
CNS run 1).

The cycle can also be run backwards, but only with the record. Without the kept bits the map is two-to-one, and the
past is lost; with them each step is undone exactly, in fractions: 1 + double(a)² is a rational square, so the inverse
needs no root, and four thousand slopes, half LIGO's and half KiDS's, were read eight bits deep and written back to the
digit (CNS run 1). The arrow from read to write is the record's: the read keeps nothing, the write keeps the bit, and it
is the bit that lets the past be recovered.

## 4. Why only the Cauchy makes the cycle repeat

The baker's second condition was that the slab comes out even after each fold. The cycle needs the same: the next
read must be like the last, or the bits it leaves are not fair and not independent, and the record leans.

Under the Cauchy, and only under it, the handover leaves the geometry the same. The half-Cauchy on slopes is unchanged
by both branches, so every pass of the cycle meets the same heat it met before, the bits come out fair and independent,
and the arithmetic built from them is exact under every law but leaves only this one unmoved (CBU runs 1 and 5: the
Cauchy unchanged by adding a slope to 5·10⁻³⁸, its rivals moved 0.13 to 0.46; rivals' bytes 7.50 to 7.97 bits, all
leaning). That the Cauchy is the one smooth law the doubling keeps is classical (Chin, Jung and Markowsky 2019; its
identity checked in CBU run 2); the series' use of it is to say what it means for the cycle: it is the condition for a
read–write cycle to repeat with the same geometry. Other priors on a ratio, the uniform of Bayes and Laplace, Jeffreys's,
the posit's Pareto, are each turned by the handover into something else (CBU run 3). The cycle does not leave them
there: each pass carries them nearer the Cauchy, and the bits they leave lean by exactly their relative entropy to it,
spent pass by pass (OBP run 1, below). Under the Cauchy every pass is already one fair bit; under any other law the
first passes are spent arriving at it. On measured readings the lean is the readings' own: how they were
taken, d squared samples to a total, sets the law, and the law sets the lean (FDD and FDC runs 1, below).

Do the primes force the stage? Tom guessed they might: "my guess is that there may be a forcing statement in the
somewhere". The search split the guess in two. Asking the folds to stay even at every depth forces nothing, because
"even" already means even in the Cauchy's heat. But asking the stage to stay the same when one exact point is picked
does force it. Pick a point whose slope is a fraction, say 3/4, from a pivot that stays put. Turning by that slope over
and over never comes back to where it started (Niven: only the slopes 0 and ±1 do), so the turns fill every direction,
and the one spread of directions that such turns leave unchanged is the even one (Weyl, Kronecker), which in slopes is
the Cauchy. Each piece is old; the statement in slopes was not found. The catch is that no prime is needed: any fraction
but 0 and ±1 will do. The primes are the turns every fraction is built from, and they fill the law evenly, as Hecke
showed and the dial's runs reproduced. The premise is smaller now, one exact pick and a stage the pick leaves unchanged,
but it is still a premise.

The weight stays a premise (R1645, R1646). The pick implies the relation space, two ends and the continuum between them;
it does not imply the Cauchy's weight on it, which is the even turn's. What the series shows is that, given that weight,
the cycle closes; not that the cycle forces it.

## 5. The classical pieces, kept apart

Every move above is classical. What each piece has, and what it lacks for the cycle, is this.

- **Von Neumann's two processes** (1932). Process 2 carries a state forward, continuous and reversible; process 1 is a
  measurement, which leaves one outcome. The nearest classical pair to the read and the write, and the series names it
  so (R1647: superposition and measurement). It keeps them as two postulates, and the outcome of process 1 hands the
  next process 2 a state, not a frame: nothing in it says the old median becomes the next end.
- **The doubling map as the Bernoulli shift.** The map that doubles and folds, the baker's, shifts a binary word one
  digit a step and yields one bit per step, its Kolmogorov–Sinai entropy ln 2; Shaw (1981) tied that rate to the
  Lyapunov exponent, and it was argued over at the time (Z. Naturforsch. 1986). It has the cycle and the bit stream. It
  has no read and no write: one map, applied, with no account of what holds the pair whole and what keeps an end.
- **Boole's map and the Cauchy.** Boole's s − 1/s leaves Lebesgue measure on the line unchanged, and the Cauchy is the
  invariant law of its relatives (Letac 1977; generalized Boole maps with exact Lyapunov exponents, PTEP 2016, 021A01;
  a criterion for maps fixing i, arXiv:1908.04006). It has the stage, kept by the map. It has no bit and no cycle of two
  uses.
- **Quantum shifts with measurement.** The Bernoulli shift has quantum versions (arXiv:1110.5122), measurement and
  feedback have been run on it (arXiv:2309.04520, 2405.14936), and the quantum baker's map tends to the classical shift
  with measurement as a coarse-graining (arXiv:quant-ph/9908040). These join the shift and measurement. They do not make
  the measurement's outcome the next frame's end, and they carry no Cauchy stage.
- **Landauer** (1961). Letting a bit go costs at least kT ln 2. In the cycle the place for it is where a kept bit is let
  go, the two-to-one step of §3 run without the record [reading]; not the read, which keeps nothing to erase, and not the
  write, which keeps. What that step forgets is one whole bit only under the Cauchy (OBP run 1, §8); over n passes the
  record holds n bits beyond the state under the Cauchy alone, so it cannot be let go for less (§7).
- **Wheeler's "it from bit"** (1989). Physics from yes-or-no answers. It has the bit as the root and no mechanism: no
  read, no handover, no law that makes the answers fair.
- **Barandes's indivisible stochastic processes** (arXiv:2309.03085, 2507.21192). The nearest current programme: quantum
  theory as a non-Markovian stochastic process, the measurement postulate dissolved into it. It has a single process
  where the series has two uses of one pair, and it has no geometry of the pair and no Cauchy.
- **Whitehead's process** (*Process and Reality*, 1929). An occasion takes in its world, completes itself, and becomes a
  datum for the next: a read–write cycle in philosophy, its completion the next one's given. It has the cycle's shape. It
  has no bit and no geometry, and its commentators find a strain exactly at the hinge, where the completed occasion
  "loses its subjectivity" as it passes on.

## 6. What the search found and did not find

The search was made before this essay, ten searches across the mathematics, the quantum literature and the philosophy.
Every piece of §§1–4 was found, each in its own field: the doubling map and its bit a step, the Cauchy kept by Boole's
maps, the two processes, the cost of erasure, the cycle of occasions. Not found stated, as far as searched:

- process 1 and process 2, or their counterparts, as two uses of one pair, a frame and a choice;
- the handover, the old median become the next end, as the step of the cycle;
- the Cauchy as the condition for such a cycle to repeat with the same geometry;
- a cycle whose record is the digit stream of a place on the relation space's continuum.

That is the claim and its limit: the pieces are known; the assembly is the series' reading, new only as far as searched
(R1598, R1650). It changes no number. The SHV and the DHV share the physics and are expected to (R1652); what this
reading offers is a way to see why the read and the write are two and how they make one cycle.

## 7. The bit, the word, and K

Back to the baker. Each fold leaves one answer, which half, and the essay has spoken as if a write were that answer,
one bit. On 15 December Tom asked whether it need be: "maybe a write is bytes not bits. a sweep is over a range of
values which are written as bytes" (R1656). A day later he took it back: "Restore the sweep results in a bit .   I
don't think bytes works for one sweep, maybe bytes are a synthesis similar to dhv." (R1660). What stands has something of both
(R1821). The read holds every density from home to the horizon at once, in K slots, and what it leaves is which of them
was kept: log₂ K bits. The baker's fold is a read at K = 2, and it leaves one bit, which side of the corner, the one
compression the pair holds exactly. A word, which of K equal-heat slots, a byte at K = 256, can be had two ways. One
read of K slots leaves it in one act, the slab marked off into K even strips and the raisin's strip named. Or many folds
kept together leave it, the raisin's list of halves: a synthesis of log₂ K reads at K = 2, a bit each, the first the
corner and each later one a finer stretch, held by whoever keeps the list, perhaps as the DHV holds a whole. That last
is Tom's "maybe". The slot is the same either way; the two differ in how many acts they take and in what each act holds.

What such a word carries was measured (WRI run 1, LIGO and KiDS, K = 3 to 256): log₂ K bits less the contrast between
the paint's heat and the stage's, 47 of 47 numbers as the laws give. Paint laid as the stage lays it fills a byte,
8.000 bits; Jeffreys's paint, hot near the horizon, 7.50. And where it falls short was measured digit by digit (DGT
run 1): at the two ends, home and the horizon, alike, never at the corner. This is Shannon's entropy, the quantile
quantizer and the chain rule, classical; what is the series' is that the stage places the slots, so the compression
needs no data to set them.

Does K cost the essay its beginning, two points? It does not. Tom first said "k is what the read compresses to."
(R1657), and then: "don't't think k is special, it is as large as it needs to be, and probably a second choice after
selecting the thumb"; and "Small k is a focus, large k is diffused" (R1661). What holds of that is the size and the
focus, not an order: the capacity, the thumb and the map come as one package, each implying the others and none first
(R1702). The pivot and the picked point stand as before, the picked point the one a finite capacity forces, since K
slots need edges and the first is the corner (R1701). K is as large as it needs to be. The thumb places the read, where
the corner sits; K sets how focused or diffuse it is. At K = 2 there is one edge, where the thumb ends: the baker's one fold,
nearer or farther. At K = 256 the edges run from about a hundred-and-sixtieth of the thumb to about a hundred and sixty
thumbs, the heat spread evenly over all of it. The bit is the smallest K and the one compression the pair holds
exactly: its edges are home, the corner and the horizon, rational, no π. Every finer compression pays π or a root at
its inner edges (Niven) when it is one read, or takes log₂ K folds, which pay neither.

K is a trade-off, and it has settings. Small K is exact and cheap and holds little per sweep; large K holds a wider
span and a finer step at the corner, paid in roots at its inner edges and in about 0.234 K² parts, four times the
parts for each bit of resolution; K without bound is the continuous angle, the DHV's (R1662). A large-K read
leaves more, log₂ K bits, and has more to hold (R1821). Tom: "Point is k has options and they mirror the normal
settings that people are familiar with,"; then "Yes, k is the readers to adjust" (R1663). The thumb is the zoom, no
one's choice; K is the resolution; how tightly the K slots are packed about the corner is the aperture; the equal-heat
layout is the default curve, as a log or gamma curve is; and a synthesis of sweeps is exposures stacked. The Cauchy's
equal slots are already packed most tightly at the corner, and packing them tighter still sharpens the corner and
carries fewer bits: at K = 256, 8 bits at equal heat, 6.94 laid evenly in ln s at the same corner step, 5.15 at half
the step. The baker can mark finer strips near the middle of the slab, but each read still says one thing, which strip.

A later word sharpened "the reader's". Tom: "geometry does not care about who, geometry is what is free for
everything" (R1669). The settings are not anyone's to own: every way of laying the slots, tight about the corner or
even in heat, is open to every thing at no cost, as the stage is. What a write has is a discrete capacity, K, the
slots it keeps one of, and it meets the endless stage through it, the layout adapting that capacity to a purpose. And what tips a fold one
way rather than the other comes from outside the fold: "Its injected into the cycle from the outside, gravity is the
obvious injection but it could be chemical or whatever." The stage prefers neither end; a pull on a beam, a gradient
in a cell, any two parties weighed against each other gives the tilt. The baker's hands are the play's, not the
dough's.

What does the smallest thing do, then? Tom: "the smallest thing however faces.  it's only got one face.   it doesn't
select points, it just points somewhere.   but it only has one face, which inherently picks only one point." A thing
with one face points at one place, and that is the whole pair the read needs: the thing and where it points. It folds
once, a bit, and something from outside turns its face for the next fold. Folding between two marks on the slab, the old
cut and the new, needs two marks held at once, and one face holds one; so a byte, eight folds each between the ends the
last one kept, belongs to many things together, never to the smallest. Between any two marks there are endless points,
so the folds never run out. The pair of points, where it stands and where it points, turned out to be the relation space, not the thing (R1671, R1679). Many things can gather into one: their faces may cancel, and that sum is the pull, the payload's, or they may line up into a single face for the whole; how they gather is not known. The baker
is a picture, and so is any person observing: "human observation is built from the principles but is much more complicated, so
it's just a metaohore" (R1670).

Then Tom stepped back from the pictures: "we humans need to have a picture in our mind to conceptualize.      really
what we are talking about is relations space." The baker, the beam, the circle are ways of seeing it; the thing itself
is the space of relations between two points. "every body gets this for free, simplly by existing and existing means you
face somewhere, not everywhere." What is read is a relation space: two points and every way they relate,
with its one geometry: the heat, the corner, the exchange. Nothing pays for it
and nothing sets it up; "the geometry that follows from that facing is universal, free and happen before anything else"
(R1672). Before, here, is not earlier in time but first in order: whatever is played, light or mass or anything, is
played on a stage already there. Leibniz, Kant and, nearer us, Rovelli said kin things; the series' version names the
geometry.

What, then, is the relation? Tom first: "typically this is conceptualized with H and V.  these are lengths.   but that
conflates the relation space." And then, to get it right: "it's the relation space, how two things are related, and the
sweep and geometry that it creates.    it's not  lengths, its not volume, it's relation space that is created, it's the
sweep between all possible ways two things relate." Call the two parts relation a and relation b. They are not two of
anything: they are the two sides of one relation, so the more of a, the less of b, by what a relation is. All a, all b,
and every split between are the ways the two can stand, and all of them at once are the sweep. a equal to b is the
corner, swapping them is the exchange, and the stage's heat is greatest at the corner. How much there is never enters,
only how a stands to b (R1673, R1681).

The two vantages part on one question: does the relation have sizes? The single vantage gives a and b none. It looks
only at how they stand, from all a to all b; half of what it can hold falls where b is the less, half where it is the
more, and the line between is the corner; none of that cares how much there is. The double vantage wants the whole, so
it gives a a size, the thumb, and declares b the same size. Now there is a total, a middle, a circle, a mean, and π; and
if b was really more than a thumb's worth, every length it gives is off by the same factor, until something from outside
tells it the true size. Neither is free of a guess: one lets the middle of the place that was kept stand for where the
thing is, which is put in with the write (R1885), the other says that its thumb is a length (R1766).

Then Tom put the point in one line: "the geometry that creates is a cauchy destiny heat map.  which allows the read to
be throttled to readers capacity, named K"; and, "yes.   point is N is never read, only  k." However much water there
is, and however many things are out there, a read holds the same K slots, each with the same share of the heat, the
first at home and the last reaching the horizon. Nothing is cut off; the picture is just coarser or finer. How much
there is never comes into the read at all. It comes in only by counting what was written, or by the double vantage
declaring it (R1675).

And the corner needs no sizes. The single vantage has only how a stands to b, so its middle is where a equals b. The
thumb is the gap from the pivot to the picked point, the read's unit, and laid from home it ends there (R1822).
Half of what a read holds falls below that middle, half above, and "below or above" is the one question a fold answers. Two
equal amounts is that middle once someone gives the two sizes, which is already a step toward the double vantage; the
single vantage never needs it (R1677).

Then Tom changed the water into a river: "think of n as continuously flowing water, k as the resivour" The river never
stops, and nobody can say how much has flowed. The reservoir is the relation space, marked off into K bands
that each hold the same share of what a read can hold, so the whole river always has a band to stand in. It is not a
tank that fills up: each read is one look at where the water stands, and what piles up is the list of bands the reads
leave. And what keeps the water throttled? "what is the device to keep water throttled" A spillway holds a reservoir's
level by letting the extra pour away; the single vantage keeps every drop, folding the far water in toward the corner so
that half of an endless river always stands on each side of it. No dam does that; the geometry does it for nothing
(R1678).

Then the smallest thing came apart into two kinds. Tom: "that not correct, the geometry does not come from things, it
comes from relation spaces"; and "a things a  is discrete write  and we were using that  in continuous reads, that is
why we're confused" A relation space is the two points and every way they relate, read whole, nothing in it; a thing is
what a write leaves, a bit at the smallest, and bigger things are bits put together. The baker's fold is the relation space; the half
kept is the thing. "a facing is the relation space itself, it the two points" So the word "facing" can go. The relation space
is what is read, every way two relations can stand relative to each other, and every bit kept names two ends, and two
ends are the next fold (R1679, R1684).

Then the buckets went. Tom: "wait.   for buckets to be a relational space, filling one must empty the other"; and then,
"buckets are not relations to each other" A bucket holds its own water and has its own size; it fills and empties
without the other noticing, so two buckets are two things, not a relation, and the trade between them has to be added
from outside. "replace buckets with just relation a and relation b.   explain what a relation space is and it's not
buckets." A relation space is relation a and relation b: two sides of one relation, so the more of one, the less of the
other, with nothing added; every way they can stand, from all a to all b, given at once. The single vantage reads how
they stand and sizes neither; the double gives them sizes and declares them equal, and only then can it count amounts
(R1681).

How are the folds put together? Tom asked to see it: "Can we show how to create a bytes as a synthesis of reads,
similar to parallax" (BYS). There are two ways, and the first is parallax's: move the standpoint between reads. The
baker can keep the slab still and move the knife: each new fold is made at the middle, in heat, of the half kept so
far, and the 255 places a byte's folds can fall are the stage's own, each found from its two neighbours by one square
root. Or the baker can keep the knife at the middle and move the dough: the handover stretches the kept half over the
whole slab again, 2s/(1 − s²) below the corner and ½(s − 1/s) above it, with nothing but arithmetic. On every one of
LIGO's two million slopes and KiDS's six hundred thousand the two ways gave the same byte and the same eight bits (BYS
run 1, `byte-synthesis.html`). Tom: "Wow, this seems a clean insight, reads synthesis into bytes or writes as we call
them"; then "Yes. This fits our entire thesis" (R1664). Each fold is a read at K = 2 and leaves one bit; the write is the
half finally kept, one of K, after log₂ K folds. Reads are synthesized into writes, and one read of K slots leaves the
same write (R1821). At K = 2 a single fold is the
whole write; a byte is a write eight folds deep. Who keeps the write is still open.

Tom then: "So writes are paralax" (R1665). In the series' own terms they are. Moving the knife is a shift, the slab
read from a new place, and a shift of the map by tangent addition is what the series has called parallax all along
(R1595). Keeping the knife and stretching the dough is a zoom. Either way the write is reads put together from moved
pivots, as parallax is. What differs is what comes out: classical parallax, two reads across a baseline, gives a
distance in thumbs; the folds give a place among K slots, how finely the raisin is found, with no length in it at all.

And Tom again: "Dhv is a synthesis of reads as well,. Writes are just another kind of synthesis" (R1667). The DHV was
always called a synthesis of reads; the write is one too, of another kind. The baker's list of halves stops at K, the
raisin found to one slot in K, with no length and no total in it: the K relation space. The DHV joins every fold of every slab
into one loaf held whole, with V = H declared, and has the mean, the totals and the places: the N relation space. One fold is
neither; it is only the fold. So the open guess earlier in this section, that a word might be held as the DHV holds a
whole, was right in kind and not in extent.

Then the two vantages fall into place. Tom: "so it's really k geometry vs n geometry" (R1658). The read is the K relation space:
everything from the capacity alone, the same whether ten things lie out there or no end of them; it has the median,
the corner, ratios and the bit, and no total, mean, scale or place. The DHV is the N relation space: it needs the whole,
counted, or declared with π where the count has no end, and has the mean, scale, places and mass. The world's record
of writes, a slot kept each, counted, is the N relation space. The two reach one number where it needs neither a chart nor the whole,
and part where it needs the whole. The contrast is not small against large: Hill's estimator of a tail keeps a fixed
top k too, and raced against six running sums a writer carries over the beam's pivots it matched them with about 256
values stored and beat them with more (HLR). It is fixed from K alone, with no total, against needing the whole. And
that separation is what is new: Tom: "Separating k geometry from n  geometry is what is new" (R1666). The baker's
folds, the dough's evenness, the raisin's digits are all old; the series' own is holding the slab two ways, by the
folds alone or by the whole, and showing where the two agree and where they part.

The folds were then put to work (PBY, PIW, XMT). A baker who keeps folding past eight finds the raisin to 24 places, and
the list of halves is an address: sorted by it, the raisins come out in order, and on LIGO's two million slopes the
halves fill as evenly as chance allows, with no slab measured first. Two bakers folding apart, who never compare notes,
put their raisins in one order by the same lists, and each finds the other's nearest; a baker who instead cut the slab
where the first baker's raisins happened to fall, and handed those cuts to the second, made the second's halves twice as
uneven as chance. On the sky the same folds, in two slopes about a star, find Hipparcos's stars among Gaia's: the same
pairs as a search on the sphere held whole and the published match for 99.73%. The folds' own cuts are the stage's, the
same for every slab; cuts taken from one slab carry that slab's luck. That is the K–N separation doing work, and all of
it is known machinery; the reading is the series'.

Then the baker kept folding while the dough kept coming (ENS). Four and a half hours of LIGO, 67 million raisins, went
through the same folds as they arrived. At every size, from a million to the whole, the halves filled as evenly as chance
allows, and the folds never changed: no slab measured first, nothing redone as the slab grew. A baker who had cut the
slab where the first million raisins fell, and kept those cuts, stopped getting better and ended 61 times as uneven; one
who kept recutting had to sort everything again each time the slab doubled. The dough never leaned away from the folds
in those hours, so they were never pushed; dough that leans is the harder test.

So the baker was given dough that leans (ENS run 4), the same hours read so that the raisins bunch near the middle by an
amount known in advance. The folds, never changed, filled unevenly by exactly that amount, at every size, and more dough
did not even it out. A little lean, and the folds still beat the baker who cut where the first million fell; a large
lean, and the cutting baker won by five times. Every raisin still landed in its right half at every fold: leaning dough
costs evenness, never place.

Then the folds found something in the sky (PLM). Each star near the Pleiades drifts, and its drift is a pair: which way,
and how fast. Which way has no scale, and the cluster's stars share it whatever their distance; but the field drifts
that way too, the Sun's own motion, so the direction alone is a slab where the raisins and the dough are mixed. How fast
carries the distance. A baker who folds about the middle of the whole slab finds the cluster's raisins far out at one
edge, in a coarse half where the dough crowds in with them. Moving the knife to where they were found and folding again
puts them in the middle, where the halves are finest: 96% of the published members found and the field's stray dough cut
from 381 pieces to 63. That is a read, a write that moves the knife, and a read again, one turn of the cycle this essay
is about, done on a star cluster; their speed across the sky came out at 31.9 km/s against the published 32.0, the
classical moving cluster.

Then the knife moved a second time, to how far away the cluster's stars sit, and the slab was folded once more about
that (PLM run 4). No member was lost and no stray dough was left. What remained were 140 stars the published list leaves
out; a newer list, made another way, holds 129 of them. The raisins the first list missed were raisins: what was left
over was where two lists disagree, not dough the folds let in. Two moves of the knife, two middles: the drift's and the
distance's.

Then the same folds, set down and not touched, were tried on two other clusters (BLC). In Praesepe they found the
raisins as before. In α Persei they found nothing: that slab lies near the plane of the Milky Way, so crowded that the
dough fills every direction more thickly than the raisins can, and the first fold, a count of one thing, went to the
dough. Counting two things at once, which way and how fast together, put the raisins on top in all three slabs, because
the dough is spread in both and the raisins gathered in both; the folds after were unchanged. The second try was made
after seeing the first fail, so on α Persei it is a check, not a blind test.

On four more slabs the two-thing count found one cluster and lost three (BLC run 3). These were near and thin: a few
hundred raisins spread over a wide slab of dough, and the dough's thickest heap, slow distant stars, outweighed the
raisins' heap even where the raisins sat close together and apart. So the folds were changed to weigh, not to count:
each heap set on a balance against the ring of heaps around it, the one that tips furthest kept (runs 4 and 5); and the
knife's width set after it moved, the same for every slab. Then the folds were set down again and tried on six slabs
they had never seen, with what they would find written down before the slabs were cut (run 6). They found the five they
were said to find, nearly every raisin and nearly no dough, and missed the sixth, NGC 6633, whose raisins drift as
slowly as the dough, as written. Ten clusters of thirteen, one set of folds. The ones missed are lost at the first fold,
where the raisins' heap does not rise above the dough's chance heaps; weighing, not counting, is what the rest needed.

Then the folds were pushed until they broke (BLC runs 7 to 12). Counting three things at once, which way, how fast and
how far, found raisins in every slab but not always the cluster asked for: where two clusters share a slab, the richer
heap wins, and NGC 2451A was taken by its neighbour, CWNU 1044 by IC 2391 a degree away. Holding the first fold to the
middle of the slab found the cluster asked for, or the heap beside it, in 33 slabs of 37. Then the knife's width about
the moved middle was read from the raisins' own spread, ring by ring outward, stopping where the rings together stood
highest above the dough: nearly every raisin was kept, in the slabs seen and in six never seen. But the knife now cut
wide, and what it took in with the raisins was dough: of 655 extra stars, 653 belong to no cluster at all. Three ways of
setting the width each mended one slab and spoiled another. The published lists weigh each star on its own against a
model of the dough; a knife keeps or drops a whole ring, and where the raisins thin into dough as thick as their edge,
no width gets both. The folds find the clusters and their raisins; where a cluster ends is not theirs to say.

And the drift's direction turned out to hold a shape of its own (HYC). The Hyades are near enough that their stars'
directions of drift are not parallel: traced across the sky they meet at one point, where the cluster is heading. That
point comes from directions alone, with no distance in them, and it lies 0.15° from where the cluster heads once every
star has been placed in space by its parallax first. Then one measured speed for each star, how fast it comes toward us,
turns the shape into distances, Gaia's to 0.7% in the median and 2% star by star. The folds keep the shape with no
scale; one measured speed is the bridge to how far.

The same point can be found by folds alone (CPV). Each star is asked one thing at each step: is the guess on this side
of your path or that? The guess moves toward the side most stars point to, and the step shrinks when it turns back. It
ends 0.03° from the point the careful fit finds, with nothing squared and nothing added up. It is also steadier: when a
tenth of the stars are strangers from the same patch of sky, whose paths all crowd about that patch, the folds' point
moves less than a degree while the careful fit's moves seventeen. At a quarter strangers, both are carried off.

Folds read how two signals go together too (OBC). Radio telescopes have long kept only each sample's sign and recovered
the signals' likeness by a rule that needs π. Folding instead, asking only whether one value is more than so many times
the other, and moving the "so many" until half the answers say yes, lands on the same likeness for LIGO's signal to six
parts in ten thousand, with no π. The price is that the folds need both values side by side, where the telescope kept
only the signs.

And there is a limit (KNV). Where many old measurements of one quantity, now known far better, missed it together, the
middle of them missed with them. The fold's steadiness is against stray values, not against values that lean the same
way.

In one place the paint has the stage's form (ZBW). A particle that lives a moment has no one mass: its masses spread
about a centre in exactly that form, the Breit–Wigner. The spread is the particle's, not the stage's, and says nothing
of why the stage is the Cauchy (R1695). Folding the Z boson's masses from real collisions, one question an event, is it
more than the guess or less, lands on its peak 0.007 GeV from where the careful fit puts it. Both sit 0.43 GeV low,
together, from how that year's detector measured. The folds' spread is the particle's own width blurred by the
detector; parting the two takes the blur declared, and the fit left to find both alone mistakes one for the other.

And the folds are arithmetic (GPD). A slope that is a fraction b/a folds by squaring the whole number a + bi: the
question is only which of a and b is bigger, and the fold multiplies. So the place a prime sits among 256 slots, or
4,096, comes from whole-number sums alone. The primes that are sums of two squares spread over the slots as Hecke proved
a century ago, and more evenly than raisins dropped at random would: at every width up to a thousand slots their counts
vary less than chance allows, by the amount Rudnick and Waxman's conjecture says, a little less still at these sizes,
the difference shrinking as the primes grow. That little extra belongs to the conjecture's own count, not to how the
primes were tallied, and the primes that are not sums of two squares, standing on the axis, fill exactly the gap the
others leave beside it. Nor is the evenness the grid's. Every whole-number direction together is more even still, but
pick the same number of them at random and the order is gone, as even as raisins dropped by chance; the primes, picked
by being prime, keep it. How fine the slots must be before the primes are no more even than chance was not found:
at 16,384 slots they are still about a fifth more even, even where the slots are far finer than the conjecture's
switch, and where this series guessed the switch would sit, the slot as narrow as the gap beside the axis, it does not.
Finer still, the answer is a floor: as long as a slot holds a prime or two to compare, the primes stay a fixed step more
even than chance, and only when a slot is so thin it holds one prime or none does the difference vanish, as it must,
having nothing left to count. The step shrinks slowly as the primes grow, about as fast as primes thin out among the
whole-number points, a hint that the primes keep a share of the grid's own order. The hint was wrong. Pick the grid's
points at random, at exactly the primes' rate, and they are nearly as uneven as raisins; and no way of picking points
one at a time, from any grid at all, can be as even as the primes are. The primes keep apart from one another in
direction because they are prime. The slots are fair because of the stage; the extra evenness is the arithmetic's own.
And it is the smallest arithmetic that does it. Strike out of the grid every point whose sum of squares is even, then
every one divisible by 5, then by the primes up to a hundred, and pick at random among what is left: the evenness comes
back, nearly all of it, before a single larger prime is asked about. A prime is a number that passes every small test,
and each small test, drawn on the grid, is a pattern of where points may stand.

Folds read the sky too (AUG). Cosmic rays of the highest energies arrive a little more from one side, and the usual
way to see it sums a trigonometric function of every arrival. Folding asks each arrival two questions only, east or
west of one line on the sky, east or west of a line a quarter round, and the shares that answer yes carry the same
lean. On the Auger Observatory's open tenth of its data the two ways agree, and the folds pay exactly what a coin toss
in place of a measurement is known to pay: a fifth to a quarter more variance, 8/π² of the efficiency. The tenth is too
small to show the lean itself plainly; the full data does.

And the same arrivals read how fast the highest energies thin out (CRS). The usual way takes the logarithm of every
energy and averages. Folding asks each arrival one question: above the middle of its window or below, the middle where
"so many times the bottom" and "so many times short of the top" are the same. The share above gives the steepness, and
it matches the usual answer, and finds both places where the steepness changes, the ankle and the bend above it. Here
the folds pay a little more than before, about a third more scatter, a price worked out before looking; the
logarithms' average settles, so it is the better tool on a clean slope.

And more questions an arrival close the gap (CRS, again). Ask each arrival not one above-or-below question but two,
three, more, each halving its window again, still with no logarithm anywhere. One question holds about three quarters
of what the logarithms hold; two questions, 93 parts in a hundred; three, 98; six, all of it. The first question
carries the most, and each further one less, by a curve worked out before the arrivals were looked at. The word of
questions grows toward the whole, which is how few reads can stand in for many numbers.

Then the questions were fixed and taken to arrivals they had never met (CRS, blind). Auger's second, denser array
catches showers a hundred times fainter; with the questions frozen and the guesses written before a single arrival was
read, the steepness above the faint end came out 3.30 against the published 3.31, and the curve of how much each extra
question holds came out as drawn beforehand. The one guess that failed was where the slope bends at the faint end:
the window chosen straddled the bend, and one steepness over a bend is mostly the steeper part's. Narrower windows
show the bend, but they were looked at afterwards, so they prove nothing yet.

And the folds reach into the air itself (XTL). A cosmic ray striking the atmosphere makes a shower that grows to a
peak and fades; the deepest showers come from protons that went far before their first collision, and how quickly
the deep ones thin out tells how large a target the air is to a proton. Folding asks each of the deepest showers one
question, deeper than a mark or not, and moves the mark until half say deeper; the mark gives the thinning, 49.6
against the usual average's 47.9. The fold pays about half here, as a middle is known to cost on such a tail. And a
guess failed: how much the fold's answer would scatter was itself too uncertain, from so few showers, to be pinned as
tightly as was written.

And the same question was put to the planets (EXM). A planet's mass is published again and again, each time with
an error its authors quote; the latest is held back, and the earlier ones are asked for it two ways, by their middle
value and by their average weighted by the quoted errors. Here the quoted errors mostly hold, and the weighted average
is ahead, by what honest errors would give it. But one planet in twelve is missed by more than three of its errors,
and for those the middle is nearer, seven times in ten: a single solution gone astray, which the middle simply sets
aside. Among the particles the misses had leaned together, and the middle could not help.

And to the small galaxies that circle ours (DSV). How fast a dwarf galaxy's stars move about their middle tells how
much it weighs, and it is often read from a few stars, among which stand some of our own Galaxy's, seen through it. The
usual average adds every star in, and a tenth of strangers puts the answer some seventy per cent too high; the middle
half of the stars, the quartiles, is off by a tenth. Where only one star in fifty is a stranger, the usual average is
nearer again. The line between them is how many strangers there are, and it fell where it had been worked out to.

And the dial was taken to a second lattice (EIS). The Gaussian numbers sit on a square grid; the Eisenstein numbers
sit on a grid of triangles, like a honeycomb, where every direction's angle needs the square root of three. Still the
dial's questions are only "which side of the middle?" and "square it and turn it back", whole numbers all the way,
and every prime to a hundred million got its word exactly. The primes spread there by the honeycomb's own measure, one
over its norm, as on the square grid by the square's, and they hold themselves apart from chance by the same amount.

And to a ring where the primes come in two kinds (CLS). In the numbers a + b√−5, some primes are points of the
grid and some are not: no single number makes them, and they can only be reached through a go-between. Put through
the go-between they land on the same plane, and the dial reads them as it reads the rest, whole numbers all the way;
squared once, the second kind becomes the first. And their middle falls where the honeycomb's and the square's did,
at the grid's own corner, though here nothing about the grid's symmetry puts it there: no point of the grid ever lands
on it.

And to a field with no plane at all (RQF). In the numbers a + b√2 nothing turns: a prime's place is how much larger
it is than its mirror image, counted up to a fixed stretch. The dial asks the same two questions there, "which side
of the middle?" and "square it and stretch it back", whole numbers all the way, and every prime to a hundred million
got its word exactly. But what the primes fill here is not the turn's spread: it is the scale's, even in the
logarithm, the series' other law. The two kinds of field are the series' two laws, under one dial.

And to a field that has both (CUB). In the numbers a + b∛2 + c∛4 a prime has a size against its mirror images and a
direction among them at once. The dial asks its two questions of each, whole numbers all the way, and writes each
prime a word in two halves, every one exact to a hundred million. One half fills the scale's spread, the other the
turn's, and neither tells you anything about the other: the series' two laws, which the earlier fields showed one at
a time, are here the two halves of one word.

And back to the sky, one star at a time (GCP). In every globular cluster far enough from the Milky Way's disc, each
star's parallax was read as the series reads it, a range that runs out to "no upper bound" when the parallax cannot give
one, and set beside the published distances that use a guess about where stars usually are to stay finite. Against
distances measured before Gaia, the plain range held the truth about two times in three for all but the brightest stars,
missing on both sides alike; the faintest stars' range held it a little more often than the run allowed, a band drawn
too narrow. The published range, for the faintest, held it once in fifteen, and almost always fell short, toward its
guess.

And then in the disc, blind (OCB): six clusters ten to thirteen thousand light-years away, picked by a
rule written before a star was fetched. The plain range held the truth about two times in three again. The published
range did better here, three times in four, because its guess about where stars usually are happened to be right for
these clusters. Put beside the halo, the lesson is the guess's: right, it helps; wrong, it misleads; and one star
cannot say which. The plain range does the same in both places.

And to the constants no one agrees on (CCV): the pull of gravity's constant G, the proton's size, how long a free
neutron lives. Each has been measured again and again, and the measurements disagree by more than their quoted errors
allow. With no later value to trust, each measurement was guessed from those before it, two ways. The plain way lines
the earlier values up and takes the stretch from the lowest to the highest, or nearer in as there are more; it asks
nothing of the errors. The usual way weights each by its quoted error. The plain stretch caught the next measurement
about five times in six, as often as it said it would; the weighted one about one time in three, and for G one time in
ten, even widened by the usual remedy. The plain stretch is several times wider: it is honest by not pretending to
know. And it missed where a new method moved everything, the proton measured in muonic hydrogen, which no lining up of
the past could see coming.

And to two mirrors facing each other (FPK). Light let in between two mirrors goes back and forth, and only some
colours get through, in sharp lines evenly spaced. How sharp the lines are, against how far apart, is how many slots
the pair of mirrors holds; how bright the lines are, against the dark between them, says the same number another way.
For perfect mirrors, perfectly set, the two ways agree exactly, and the shape of each line is the same lean the whole
series has been reading, laid round a circle. On a real pair, measured at eight spacings, they did not agree, and the
number fell as the mirrors moved apart. The paper that made the measurements says why: its mirrors were set at a
slight angle on purpose, a wedge, and the light was gathered through a wide fibre that takes many paths at once. Light
walking off along the wedge is many sets of lines blurred together, not one. So the two ways of counting part, and
where they part is where the clean picture stops for that thing.

And back to the primes, in a field where a prime has two sizes and no direction (TRC). Before starting, Claude said
the dial's whole-number questions could not cover that ground: its questions draw straight cuts at the wrong slant,
and no patchwork of them, it said, could tile the space. Working it out showed the opposite. Two rectangles, cut where
the field's own units fall, tile it exactly, and the dial, squaring and stepping back by a unit, wrote every prime
ideal to a hundred million as a word of two halves, every one exact. Both halves come out even and independent, as
Hecke proved. The second size costs about nine questions a step, and never any more precision.

Where does forgetting cost? Landauer said letting a bit go costs at least kT ln 2, and Bennett showed that reading and
keeping cost nothing in principle: only throwing the record away does. The cycle splits the same way. The read keeps
nothing. The write keeps its bit, and with the bit the handover can be run backwards exactly. Only dropping the bit is
many-to-one. How much that costs depends on how much the bit says that the next state does not already say, and that is
where the Cauchy comes in. Under it, the next state says nothing about any of the bits before it, so a record of n passes
is n whole bits that nothing else remembers, and erasing it costs n kT ln 2 whatever trick is used. Under any other law
the record overlaps the state a little, and the most that can ever be saved is the law's lean, a fixed amount, once: a
thirtieth of a bit for Bayes–Laplace, however long the record. This is a placement, not a measurement: the series has
no heat and no bath, and nothing in the cycle as written ever throws a record away.

Is the Cauchy simply the most uncertain law? The textbooks say so, with a condition attached: the most entropy on the
line once a certain average is fixed. That condition turns out to be the angle in disguise. Entropy depends on how
the line is measured, and the fixed average is exactly the price of moving from angles to slopes, so the textbook
statement is the even angle again, the DHV's. Measured in slopes with no condition, Bayes–Laplace is more uncertain than
the Cauchy. There is a second statement that needs no ruler at all. The handover folds two slopes into one, so a pass
can never yield more than a bit; the Cauchy is the one law, among those the handover leaves as they are, under which
every pass yields a whole bit. Same law, two ways of saying "most uncertain", one per vantage. The second joins the two
the series already had, the law the handover keeps and the law it carries every other law to, as a third way of
stating the premise. None of them says why the stage is the Cauchy; each says it in a new form.

Fences for this section: K is the slots a write keeps one of (R1679), its layouts free to every thing (R1669), and what sets it for a given thing is physics, the write's side; how a
thing's faces sum into a word, a synthesis, depends on how the play correlates them (WRI's third prediction, killed:
the turn's faces summed in time order drifted from the binomial's bits, and kept them exactly when shuffled); and
"has" is the word for what a reader holds, the "know" in the quotation is Tom's.

## 8. Fences

- **A random qubit's ratio is not Cauchy.** For a state drawn evenly over the sphere, t = tan(θ/2) = |β/α| has the
  density 2t/(1 + t²)², the plane's form (R1564). The stage's 1/(1 + t²) is the one-dimensional cut about an orientation
  (R1626), the heat at a slope; it is not the spread of random states, and nothing here says it is.
- **The weight is a premise** (§4). The cycle closes under the Cauchy; that it must be the Cauchy is the even turn's, not
  the cycle's.
- **The words.** The read is a ring of K places on a continuous map, and the continuum is the relation space's and the
  map's (R1707); never say "read continuously"; the bit is the record, never a continuous bit (R1644); the read is one
  act and leaves a write, it does not run or take time (R1620).
- **What has since been run** (OBP run 1, 14 December 2026, `plans/obp-plan.md`; predictions written first, none
  killed). One bit a pass: on both branches T′(s) = 2(1 + T(s)²)/(1 + s²), a rational identity, so the stretch along
  any orbit telescopes to ln 2 a pass (exact in fractions; 10⁷ orbit points within 3·10⁻⁶; LIGO 0.229% under, KiDS
  0.016% over). The rivals lean by exactly their relative entropy to the Cauchy (Bayes–Laplace 0.0323 bits,
  Jeffreys 0.543, a log-normal matched in quartiles 0.0409), and each pass spends it (Bayes–Laplace about sixteenfold a
  pass; Jeffreys, singular at the fixed points, about half). What a pass forgets, H(b₁ | T(s)), is
  1 − [KL before − KL after]/ln 2: one bit under the Cauchy exactly, 0.972, 0.764 and 0.977 bits under the rivals,
  within 3·10⁻⁵ (LIGO) and 1.1·10⁻⁴ (KiDS) of a bit on the data. Every identity is classical (the exponent of the
  angle doubling, the chain rule of relative entropy); the coboundary on slopes is a short derivation. Landauer's
  kT ln 2 for each forgotten bit stays a reading; no heat was measured.
- **And on readings that are not Cauchy** (FDD and FDC runs 1, 14 December 2026, `plans/fdd-plan.md`,
  `plans/fdc-plan.md`; predictions written first). Whitened LIGO strain read as a ratio of totals of d squared samples
  has, for normal noise, the law F(d, d), and from it alone the lean at each depth, its spending and what a pass forgets
  were predicted. On one segment all held (to 6.7% at worst), d = 3 leaning least as predicted; on the other the order
  held and the sizes missed by 7 to 10%, two kills. The misses were then traced: the first segment's small one to H1's
  loudness changing in stretches, the second's to the noise's own law (it survives shuffling within 16 ms and whole;
  kurtosis 3.24), not to any dependence. The cycle's quantities follow the law the readings have. F(d, d), Imhof's
  formula and permutation tests are classical; the bookkeeping on them is OBP's.
- **And on burst directions** (GRC run 1, 15 December 2026, `plans/grc-plan.md`; predictions and their bands written
  first). On GBM's 4,441 and BATSE's 1,637 bursts every prediction held. A direction from two horizontal parts,
  |tan RA|, carries the Cauchy and leans by nothing on both instruments; one part against two, |tan δ|, leans as its
  law under each sky gives (0.169 bits against 0.170 on BATSE, 0.187 against 0.184 on GBM), each pass spending it. The
  laws are classical, the isotropy and exposure BXP's and EXP's; the bookkeeping now holds on three kinds of reading.

---

**Sources and demos.** The rulings: R1643–R1649, R1652 (`../serial-parallel-nowhere.md`). The runs: CBU runs 1, 2, 3
and 5; CNS run 1; BIT run 1; OBP, FDD, FDC and GRC runs 1 (`../reads-and-writes-runs.md`).
Classical: J. von Neumann, *Mathematische Grundlagen der
Quantenmechanik* (1932); R. Shaw, "Strange attractors, chaotic behavior, and information flow", *Z. Naturforsch.* 36a
(1981), and its critique, *Z. Naturforsch.* 41a (1986), doi:10.1515/zna-1986-0607; G. Boole (1857), on the map
x − 1/x; G. Letac, "Which functions preserve Cauchy laws?", *Proc. AMS* 67 (1977); PTEP 2016, 021A01; arXiv:1908.04006;
H. Chin, P. Jung and G. Markowsky (2019), on the Cauchy as the law the doubling keeps; R. Landauer, *IBM J. Res. Dev.* 5
(1961); J. A. Wheeler, "Information, physics, quantum: the search for links" (1989); J. A. Barandes, arXiv:2309.03085
and arXiv:2507.21192; A. N. Whitehead, *Process and Reality* (1929); the quantum shifts, arXiv:1110.5122,
arXiv:2309.04520, arXiv:2405.14936, arXiv:quant-ph/9908040; lecture notes on the Bernoulli shift's entropy (Bristol,
Caltech). Demos: `one-read.html` (one turn, one read), `writer-readers.html`, `sweep-zero.html`.

*Note, 20 December 2026 (R1698; Tom: "proceed with your recommendation", then "yes" to bringing the essays in line): a
stock-take sorted every run on the cycle by what could show the hypothesis false
(`../../plans/stock-take-3-dec-2026.md`). What this essay gathers is the cycle's structure and its classical pieces,
identities of the construction and reproductions. None of it could have failed because the hypothesis was wrong. The
read–write cycle stands as a complete π-free reformulation, adequate wherever it has been taken, that as stated
predicts nothing of its own: its tick and K are free numbers, and its weight is a premise. The cycle it describes is
that reformulation; the search it reports found the pieces stated and the assembly not. Runs on it wait for a claim
that commits to a number the classical account does not give: the tick tied to something the cycle names, or a thing's
K named before its data.*

*Note, 20 December 2026 (R1701, R1702; Tom: "nothing  picks a point, they are just facing and  their capacity forces a
selected point.", then "it's still unclear the order, it all seems to come to together as a package", then "update the
papers and essays"): where this essay takes a point and picks another, read it as the outcome, never an act. Nothing
picks: a thing faces, which gives the relation space its orientation, and the read's finite capacity forces a selected
point, since K slots need edges and the first is the corner; which slot is kept is the play's. The thumb is the
gap from the pivot to that point, and the read's unit (R1757, R1822). The capacity, the thumb and the density map come as one package, each implying
the others, none first; the cycle repeating makes the map the Cauchy, still a premise (R1686). No number changes
(R1698); *Reads and Writes* §3 has the account.*
