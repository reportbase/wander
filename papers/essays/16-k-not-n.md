# K, not N: reading and writing for computer science

*The sixteenth of a series of essays on what can be known from where one stands. Draft, 2 November 2026. It brings forward
the archived computer-science companion, "Addresses Given, Payloads Met … for computer science" (27 October), in the
vocabulary of* Reads and Writes*.*

```c
x = mem[a];      /* read  */
mem[a] = y;      /* write */
```

These two lines are the oldest interface in computing. A read takes an address and returns what is stored there, and
changes nothing. A write puts a value at an address, and the next read sees it. Everything else, files, databases,
caches, the network, is built on top of them.

The essays have been using the same two words for something older. A *read* is what an observer has from where it
stands: directions, ratios, the light arriving along each, nothing that changes when the world is scaled. A *write*
is a thing in the world with a size and a mass, that other reads can meet: a stone, a stride, a mark on a tree, a metre
bar. What an observer calls it, "0.7 m", is the observer's bookkeeping about it. The two pairs of words were not chosen to match, and yet
they do match, closely enough that it is worth asking how far. The answer is that computing already keeps the split this
series is about, the address apart from what is found there, and that it keeps it in a world already laid
out. This essay asks what changes when nobody has laid the world out yet.

Computer science has two letters for the difference, and they carry the essay. N is how many items there are. K is how
many are held. A world laid out has N. A read never does, and has only K. The Cauchy is what goes between them.

The order: the two words (§1), the two letters (§2), two types that must never be silently cast into each other (§3), a
direction kept as a pair (§4), the corner as a register (§5), index statistics and value statistics (§6), the array
(§7), what the floor throws away (§8), two layouts of addresses (§9), the cull (§10), what the dual hemispherical vantage adds (§11), what
comes free (§12), and what a machine can and cannot hold (§13).

*Demos: `array-sweeps.html` (K places on the sweep, an array of known length beside them); `star-field.html` and
`star-field-3d.html` (N doubled, the read's view unmoved); `star-dial.html` and `wedge-browse.html` (2⁵³ − 1 items held
at a fixed count); `depth.html` (the floor's remainder as the half-plane); `zoom.html` (H as a zoom); `fpv.html` (depth laid
by the turn, against log depth and the standard buffer).*

---

## 1. Read and write, twice

Start with the likeness, because it is real.

A computer's read takes an address and returns the value stored at it. The address is fixed before anything is stored;
storing a value moves no address. That is the split between address and payload that the third essay drew from a hand
held up to a stained-glass window: the fingers are there before any light reaches them, and changing the window changes
the colours and moves no finger. Hardware has had the split since the first stored-program machine.

A computer's write stores at an address a value that came from somewhere else: from input, from a computation over
other values, from a constant in the source. A size stated in a unit in this series likewise needs an amount carried in from outside.
No collection of readings, from any number of standpoints, fixes a size; one amount brought in fixes every size the
readings link to it (§11).

Then the two pairs part, in five places.

- **Who lays out the addresses.** A computer's address space exists before the first read: a known size, addresses
  counted from 0 to N − 1, an end, and an error past it. Someone laid that out, and laying out a space of known size
  takes a count held. An array whose `sizeof` is known is a declared thing (essay 12). Nobody lays out a read's
  places. It has its directions and their heat, given by its turn and uniform by the turn's own measure, and its K
  places on them, from home to the horizon, the last one ending there. There is no N among them, and no end to fall
  off.
- **What a read returns.** A computer's read returns an amount: a byte, an integer, a float, in whatever unit the
  program agreed. A read here returns a direction and the paint arriving along it, with every amount along that
  direction already gone. Nothing in it would change if the world were k times as large.
- **What a write changes.** A computer's write changes the memory. A write here is a thing made in the world that other reads can
  meet, as moving the furniture is; a statement of amounts ("the room is 15 metres wide") is the observer's bookkeeping
  and changes nothing.
- **What stays the same.** A computer's read is repeatable: read one address twice with no write between and the value
  is the same. A read here has a stronger sameness, across worlds: scale the world and no reading moves.
- **Where caching falls.** In a computer, keeping a value read, in a cache or a variable, is a write into another place.
  Here a length kept in a unit, or an entry in a table of known size, is an amount, the observer's bookkeeping, and
  needed a unit or a count carried in; a direction kept as a
  direction stays a read.

So the computing words are a laid-out frame applied to both acts. Memory is a world laid out, and a computer's read is
an address looked up in it. The read of this series comes before any such layout. It is what an observer has when no one
has laid out the memory, and when no one could, because the world it reads has no size anyone holds.

### Why reads never race

The first thing a programmer thinks of, seeing *read* and *write* together, is a race. Bernstein's conditions (1966)
say when two operations may run together: neither writes what the other reads, and they do not write the same place.
Reads with reads are always safe (the concurrent-read side of CREW); a race needs a write meeting a read or another
write on one location. Most of the machinery of concurrency, locks, versions, copy-on-write, persistent structures, MVCC
(multiversion concurrency control), exists to keep that meeting from happening, or to make it harmless.

The split this series turns on is that condition, given rather than built. A read adds nothing, so reads of one geometry
agree in whatever order they are taken, or all at once. A write changes the payload, being a thing among the things met, and the second test of the third
essay says a change of payload moves no address. So a write never moves what a read stands on, and never runs into one.

The failures in computing are exactly where that breaks: places whose addresses move with their contents. A vector
that reallocates invalidates every pointer into it; a hash table that rehashes moves every entry; a compacting
collector moves objects under their references. Each is repaired by rebuilding the separation by hand: stable handles,
indirection tables, copies kept for the readers, versions that leave the old addresses standing. A read's directions
need none of it. They and their heat are the turn's, given before anything arrives, and nothing written can move them.

A read is also one frame, not a loop (R1541, R1542). Its heat map is a fixed layout and the paint lands in every slot
at once, as a graphics pass writes every pixel of a frame in the same step: nothing in it comes first, so there is no
order inside a read to race. In digital-logic terms it is combinational, not sequential: what it holds depends only on
what arrives now, with no stored state and no clock, and its fineness is K whatever N. State and order begin where a
write latches the frame. Two cautions keep this honest. The frame is synchronous in what arrives, not in the world's
events: what lands together left its sources at different times. And the frame, the latch and the bus describe how a
standpoint works, as an operation; they claim nothing about what the world computes.

### The projection is the dereference

In memory, an address and the value it reaches are the same kind of thing: a pattern of bits, an integer in a layout of
N slots. Untyped, nothing tells a pointer from a number, and the machine needs a separate step, the dereference
(`*p`, a load), to go from the one to the other. Typed languages, tagged machines and capability hardware such as CHERI
keep the two apart again, by type or in the hardware; the separation is built.

For a read it is not built, because the two were never one kind. Where memory has an address, a read has a
direction [h : v], a share of the thumb with no length in it; what reaches it is paint, an arrival with no direction to add to. There is nothing to do
arithmetic between them, and no step from one to the other: pointing is the dereference. Looking along a direction is
already to be met by whatever arrives along it, and which thing that is (the first met) is the world's, the payload's.
So there is no indirection to pay for, in cycles or misses; that cost belongs to a machine, which holds both acts in one
memory, not to the geometry, which is given before anything arrives.

### Heat, not addresses

The words in this essay are the programmer's, and a programmer's addresses are discrete: places counted in a layout,
from an origin, so many of them. A read has no such layout. What it has is a heat over its directions, the Cauchy:
continuous, hottest along the look and cooling toward the horizon, with nothing counted in it (*Reads and Writes* §3,
"Where the heat comes from"); and on that heat K places, equal in heat, each meeting whatever shows up there (R1707).
The map is continuous and the read on it is discrete. Where this essay says "the read's addresses" or "K addresses",
it uses the word as a metaphor, the one that connects the Cauchy to computing: those K places, with the heat under
them. The heat is given; the paint is met.

This is not a claim that geometry proves anything new about concurrency. It is the other way: a principle computing
already holds, applied to geometry, says why the read's world has no races to manage. It does not make a computer
race-free, which does both acts in one memory (*Reads and Writes* sets the machine aside for that reason).

---

## 2. Two letters

The letters K and N are everywhere in computing: N for the size of the input, K for the size of what is kept (the
top K, a K-way merge, a sketch of K counters, a cache of K lines). Asymptotic analysis is mostly about how cost grows
with N, and the most valuable algorithms are the ones whose cost does not.

Read the two letters by the two acts:

- **N is a count of the whole.** To know N is to know the whole: how many there are, which is to know the size, V, and how much
  is in it. No read gives that. The first essay's test sorts it at once: double the world and N doubles.
- **K is a read's.** A read never has V, the mountain in the distance, and V was never in a reading, so it never has
  N. What it has is K, its capacity: K places on a continuous map, home to the horizon, and no more than K (R1707).
  The K places, the thumb they are laid about and the map come as one package, none first (R1702). The thumb is the
  corner of that layout; H is a writer's name for its length, and no length is held in the read. Nothing looked at
  changes K.

The Cauchy is the map from a world of N to a holding of K. Its heat spreads the read's K over a world of any size, and
counted as K addresses it puts them: in
proportion inside the corner, by thumbs past it, two, four, eight, and everything past the last address on the one address
at the horizon. Double N and the read's view does not change. Make N unbounded and it still does not. An infinite star
field browsed at N and at 2N stars, counted exactly at K addresses, gives views that differ by less than 10⁻⁷ at N = 2⁴⁰
(`star-field.html`), and by less as N grows.

So the Cauchy is a *cull*. Whatever N is, the read's work is K, O(K). For a fixed K it does not grow with N; there is no N in it to grow.

What the cull gives up is sameness. With N held, every item can be stated as 1/N of the whole, all alike, on the
number line of the dual hemispherical vantage (DHV), with no corner, and no item has an advantage over another, because
no standpoint is favoured: the DHV has none. A
read's K is spent unevenly: finest at the corner, coarser each time a thing is twice as far, and that unevenness is the
vantage. What is looked at gets the most. Knowing N buys equality; holding only K buys a standpoint, at a cost that does
not grow with the world.

---

## 3. Two types

Everything in the series is built from the *unit relation*: a number between 0 and 1 relating a part to its whole, like
the fraction of a day gone or the share of a road behind. A relation needs two, one for each party, and they are written
h and v, in lower case.

The wholes are written in upper case. A read has one, H, the thumb, a value chosen to start from rather than a
size measured; any H will do, and H only sets where the finest addresses fall. It has no other. The dual hemispherical
vantage (DHV, informally a blueprint: classical geometry's view from no standpoint, set beside the two acts for comparison), holding both
sides, also holds V, the other party's breadth, and V* is the other party's true size, an amount. The amounts are h·H and
v·V*, and so

  (v·V*)/(h·H) = (v/h)·(V*/H).

The ratio of unit relations, v/h, is not the ratio of amounts. The only way from one to the other is to multiply by a
breadth, and the breadth must be known.

In a program these are two types: a unitless ratio, and an amount in some unit. Most of the confusion this series has
had to untangle, in its own older papers as much as anywhere, is a silent cast from one to the other: a reading taken for
a measurement, v/h written where V*/H was meant. A type system would refuse the cast. A direction type with no length,
no unit and no addition; an amount type that carries its unit; and a conversion between them that takes a breadth as an
argument, so the breadth has to come from somewhere visible. Essay 12 asked for exactly this.

The first essay's test becomes a property test. Run the system on the world, and on the world with every length
multiplied by k. Whatever does not move is a reading. Whatever moves by k (or a power of k) is a write's size or an amount kept
about one, and an amount had to be carried in to state it. A record the test would not move cannot contain the world's size, however carefully it
was made.

---

## 4. A direction is a pair

A reading is a pair (h, v), both at least 0 and not both 0, taken up to a common factor: a direction, written [h : v].
Graphics programmers know this form already as homogeneous coordinates, kept for the same reason: a point at infinity is
an ordinary value in it.

**Division by zero.** A program that keeps a direction as one number, a slope v/h, has chosen a chart, and that chart
sends the horizon, [0 : 1], to infinity. Dividing by zero is the chart reaching its own end, not anything in the
direction. As a pair the horizon is as ordinary as home, [1 : 0]; the other chart, h/v, sends home to infinity instead.
A read divides nothing: the projection from home divides, and the reading is the ratio itself. Computing has met this
one remedy at a time, and every remedy keeps the pair:

- *Homogeneous coordinates.* A graphics pipeline carries [x : y : z : w] and divides by w last, after clipping. A point
  with w = 0 is a direction, held like any other.
- *`atan2(v, h)`.* It takes the pair, so the horizon is the end of the quarter turn and not a fault.
- *Floating point's infinities.* IEEE 754 gives 1/0 = +∞ and −1/0 = −∞, closing the line at two ends, and 0/0 = NaN,
  the one pair, [0 : 0], that names no direction. The 8087 also had a projective mode with one unsigned infinity, which
  closes the line as a circle of directions does; the 1985 standard kept only the two ends. Posits close it again with a
  single point at infinity (Gustafson and Yonemoto 2017).
- *Integers* have no infinity and trap: they are amounts and nothing else.

The rule is a representation's, not a numerical trick. Where a value is a direction, keep the pair and divide last, if
at all. Where it is an amount over an amount, a zero denominator is a real absence (a rate over no elapsed time, a mean of
no items), and no closure of the line repairs it. That zero belongs to sums of amounts (§11). The readings have only the
chart's.

**Comparing without dividing.** Of two directions [h₁ : v₁] and [h₂ : v₂], the first is farther from home exactly when

  D = v₁·h₂ − v₂·h₁

is positive: a cross product, exact in integers, zero when the two are one direction. The comparison is transitive with
no quotient (D(A, C)·h_B = D(A, B)·h_C + D(B, C)·h_A, Plücker's three-term relation), so a sort by D alone is a sort.
Comparing a reading with its own reciprocal gives D = v² − h², zero exactly at the corner. Sameness, order and the corner
need no division; only the size of D depends on scale.

**Composing.** Readings from two zeros compose as turns compose, by tangent addition,

  s ⊕ t = (s + t)/(1 − st),

and a full round composes to no turn, which is a check a program can run. Directions have no sum, only this composition.
Kept as complex numbers the composition loses its pole: (h₁ + iv₁)(h₂ + iv₂) is the composed direction, exact in Gaussian
integers. That works in the plane and only there; turns of space do not commute, and quaternions compose them in order
(essay 13).

Repeating one rational step t comes back to zero after finitely many steps only for t = 0, 1 and ∞ (Niven 1956). Every
other rational step never closes, and held exactly its register grows without end (§12). A step can be composed
forever; where it has got to cannot always be said in a fixed number of bits.

---

## 5. The corner is a register switch

Let x = v/h. The reciprocal x ↦ 1/x swaps (0, 1) with (1, ∞) point for point and fixes one point, x = 1, the *corner*.
Every sweep from home passes through it, and it depends on neither H nor V. That much is arithmetic.

Its use in computing is a fact about fixed-width storage. Suppose a program keeps x in two registers: x itself where
x ≤ a, and 1/x where x > a. Both registers stay within [0, 1] if and only if a = 1. A program that keeps a bounded register
must switch at the corner and nowhere else. Numerical code already does this when it pivots: past the corner h is the
smaller part, and dividing by the smaller part lets a small wobble swing the answer without bound, so a routine inverts
and divides by the larger.

A second reason routines switch there: the expansion 1/(1 + x²) = 1 − x² + x⁴ − … converges for x < 1 and diverges for
x > 1, and past the corner the expansion in 1/x converges instead. The function has no break at the corner; its series
do. This is one reason near and far seem to obey different mathematics, and why a library evaluates them by different
formulas.

---

## 6. Index statistics and value statistics

> **The Cauchy is not the payload; it is the heat of the directions the payload arrives along.**

Directions taken uniformly by turn from a standpoint, each read as v/h, follow the half-Cauchy on one quadrant,
density 2/(π(1 + x²)), its median at the corner. Whatever arrives along a direction, at whatever reach ℓ, its components
are ℓh and ℓv and its reading is v/h. So the law is the turn's, fixed before anything arrives, and the same whatever
arrives.

Now split statistics by what they need. An *index statistic* depends only on order: the ranks, the median, the quartiles.
It can be computed from a sort. A *value statistic* depends on sizes: the mean, any sum. It needs the values.

- **Index statistics ignore the payload.** For any strictly increasing map f, f(X) has the ranks of X, so every index
  statistic picks out the same element: median f(X) = f(median X). Conversely, ranks keep exactly what survives every
  such map, and nothing more.
- **Value statistics do not.** Among increasing maps, only an affine one commutes with the mean on every set. For any
  other there is a set where the mean of the images is not the image of the mean. (The word "increasing" matters: an
  additive function built on a Hamel basis commutes with every finite mean without being affine.)
- **So the Cauchy has a median and no mean**, and the missing mean costs nothing: a mean is a sum of sizes, a question
  about the payload, and the Cauchy is not the payload. Its quartiles are √2 − 1 and √2 + 1, a reciprocal pair.

In computing terms: order statistics are index statistics and sums are value statistics, and that is a theorem, not a
convention. Finding a Cauchy in data is, by itself, no evidence that anything in the world is spread that way. The test
for any Cauchy met in practice is to find the turn and find the amount: a spectral line is a strength, an amount whose
values add, times a profile laid by the uniform turn of a phase. Where no turn can be found, the fat tail is the
payload's: seed-dispersal kernels, tested against the turn a falling seed would make, turned out to be a mixture of
amounts.

The median needs less than the uniform turn. Any sweep from all of h to all of v that treats the two parties alike puts
its median at the corner; if its weight also stays above zero near the horizon, it has no mean. Only the uniform turn
gives the Cauchy's exact shape.

**A median in two registers.** An exact running median of n readings needs storage that grows with n (Munro and Paterson
1980). To a stated accuracy it needs two registers: move an estimate by the sign of each comparison,
`m += a_k * sign(x_k - m)`, with steps a_k falling more slowly than 1/k, and keep a running average of m (Robbins and Monro
1951; Polyak and Juditsky 1992). It reads only a comparison's sign. A running mean, against that, needs the count n,
which is an amount. Even online, the median is the read's and the mean needs a count.

**A closed type.** Every operation a read allows on a direction keeps the law in the Cauchy family and moves only its
one point m + iγ, the standpoint's foot and height:

| what is done to the direction | what the law does |
|---|---|
| starts again from a new zero (a turn) | a Möbius map: Cauchy to Cauchy |
| takes the reciprocal | Cauchy to Cauchy |
| zooms | Cauchy of another scale |
| relays through a standpoint between | a sum: Cauchy |
| averages n readings | the same Cauchy: nothing gained, nothing lost |

For a programmer the family is a closed type: every change of standpoint or chart (a real Möbius map) returns the same type, and the whole state of
a law is two numbers. Averaging gains nothing, as it should not, since it is an operation on amounts. (The table is about
the signed reading over two quadrants; the read's half-Cauchy on one quadrant is carried off its arc by a turn.)

**What breaks it.** Only operations that bring an amount in: squaring; cutting the line at an edge, as a flat screen of
finite width does; multiplying by an amount that varies; adding an amount, as thermal speeds add to a spectral line;
pooling standpoints without relaying them; counting the turn against a lopsided clock. Even then the tails go last: the
law is lost first near its centre and last at the horizon.

---

## 7. The array

Essay 12 took `int a[10]` apart. Here is the part of it a programmer can type.

First, what an index is here (R1596; Tom: "Yes, points seem the geometric version of an index."). A point is an index drawn, and the series began from arrays because
it began from points. The newer view keeps the array and changes what it is laid on: the density map is the stage,
given whole, and the array's K places are addresses in its layout, placed by the heat, so that K of them reach the
horizon. The index below is such an address. It is never the read, and the read indexes nothing (R1458); the code
lays the addresses, and the paint fills them.

**K places on the sweep.** The index of a direction (h, v), among K places, is its share of the turn times K:

```js
const turnIndex = (v, h, K) => Math.min(K - 1, Math.floor(K * (2 / Math.PI) * Math.atan2(v, h)));
```

`atan2` takes the horizon without dividing, and the clamp keeps it in the last place. No length enters. At K = 8 the
readings 0.1, 0.5, 1, 2, 3, 10, 1000 and the horizon go to places 0, 2, 4, 5, 6, 7, 7, 7. The boundaries are tan(kπ/16);
the places' middles are the half-Cauchy's eight evenly spaced quantiles, 0.099 to 10.15. The corner is the boundary
between places 3 and 4, found with no length; a reading and its reciprocal go to places k and K − 1 − k; scaling v and h
together moves no index.

The arctangent in that code belongs to the dual hemispherical vantage (DHV), and it should be said so: it takes π, and
it names one place by its share of the whole turn. K and the places are the read's. K is its capacity (R1703), and the
places follow from the map and K alone: a program can find which one a slope is in by comparing with the corner and
carrying the half kept over the whole again, with no table, no total and no π (R1700; §10, "Reading the slots without
a table"). That is the program's work, and it takes steps. In the read itself nothing is computed and nothing is
passed in order: the paint lands in all K places at once (R1541). A program recreates the read's situation by a
boundary: the world a generator with no length across, the read K slots of its own, and the geometry's arithmetic
between them (essay 12, §6).

Against it, an array of known length: `Math.floor(N * x / X)` needs the size X. With N = 8 and X = 100 the amounts 10,
50 and 99 go to places 0, 4 and 7. `turnIndex(x, H, 8)` needs only H, the zoom: places 4, 6 and 7 at H = 10, and 1, 4 and 5
at H = 50.

**The length sorts the operations.** Normalizing an index as i/N, indexing from the end, a percentile index p·N, a mean,
concatenation and a bounds check all use `length`. Comparing two elements, ranking, the median of what is present, the
ratio of two entries and the step to the next index do not. Whether an operation touches `length` is the scale test
applied to code: the first list needs the count, the second is reading.

**Four kinds of array.** What is known of the two breadths gives four kinds.
- *A constant array of known length*: every entry the radius. It needs no storing; it is the equation of the one-length
  circle.
- *An array of known length*: an amount at every index, which the DHV can join into a closed shape.
- *Values without the length*: amounts known only up to one common factor, like samples from a sensor of unknown gain.
  They can be ranked and their ratios taken, not sized.
- *The index alone*: allocated before any value arrives, with no length; its slots the Cauchy's quantiles, its middle the
  corner, its last slot running to the horizon. K slots for any N, as a hash ring's are.

The declared arrays have the length; the read's are the index, and the values on it without the length. That one
number is what a count of the whole supplies.

**The unknown factor.** A weight vector known only up to its normalizing constant Z is the third kind, and the
algorithms built for it use only ratios of entries. Metropolis's test compares p(x′)/p(x), so Z cancels and rescaling
every weight changes no step of the chain (Metropolis et al. 1953; Hastings 1970). Computing Z itself, a partition
function or an evidence, is the writing step, and it is the hard one. In logarithms the unknown factor is an added
constant: the payload without its size is the log-values less their mean, unchanged by the factor, while the mean moves
by exactly its logarithm.

**One array per facing.** A circle has four facings, the quadrants, and can be stored as four arrays on one lattice,
places at (k + ½)·(π/2)/K. Reading one backwards is the reciprocal. A sphere is eight, one per octant. A reading
carries no sign, so from a standpoint every facing is the same array, and a read stays within one. Joining two needs
their values to meet at the shared end in one unit, which needs each array's size, which no reading fixes. The DHV has
the sizes and the four joined into a closed circle; a read cannot tell whether two ends meet. Not knowing the size
shows at the far end, not at the corner, which is there with sizes or without them (R1718): the declared array ends at
an amount; the read's ends at a direction, [0 : 1], where the chart v/h runs out.

**Growth.** A dynamic array still holds its count, but every growth rewrites the one number, and what moves when it does is
exactly what divided by it. An index counted from the start survives an append. An index from the end moves, and so does
any position stated as i/N: a percentile, a scroll fraction, a progress bar. An index laid by turn never moves, because it
never used N. Growing capacity by a factor g puts the reallocations at capacities g, g², g³, …, and the copying over N
appends stays under gN/(g − 1): 2N at g = 2, 3N at g = 1.5. Any g above 1 gives a constant cost per element. The powers are
forced; their base is not.

A timestamp is the other side. An address made of slots, a fixed number to each digit whatever the digit holds, does not
move as the world grows: the radix was agreed beforehand, and it is an amount carried into every address. The price
is the slots held empty.

---

## 8. What the floor throws away

```js
const i = Math.floor(x / w);   // which cell
const f = x / w - i;           // where in the cell, in [0, 1)
```

Every programmer has kept `i` and dropped `f`. Essay 8 (§5) follows this all the way; here is the part that bears on K
and N.

The value stored in the cell is untouched by the floor. Nothing of the payload goes. What goes is where in the cell the
place was, and that is address. Written in binary, f = 0.b₁b₂b₃…, each digit answers one question, which half, then which
half of that half: the digits of f are the address carried finer, one halving a digit. `Math.floor(2 * x / w)` is the key
one halving finer. So the floor does not round one number. It takes an address that runs through every depth at once and
keeps one, discarding every finer depth in a single step.

Those digits are not a list to store beside the index; they are its other coordinate. Give the cell of depth j and index k
the point z = m + iγ, its middle m and its half-width γ, in the upper half-plane. Then:

- z ↦ 2z carries each depth onto the next, every step alike;
- every cell has hyperbolic area exactly 1, at every depth (Böröczky's binary tiling, 1974);
- each z is a Cauchy law C(m, γ), and from its own point it puts exactly half its weight in the cell: the cell is that
  law's interquartile range.

So the plane the floor's remainder lives in is the space of the address law's own parameters. A tree (a quadtree, a mipmap
chain) keeps the depths and loses the plane: two cells side by side across the middle of depth j are 2j steps apart in the
tree and a fixed hyperbolic distance apart in the plane. Add the sideways links, each cell joined to its neighbours at its
own depth, and the graph measures the plane: an array `cells[depth][index]` read with its neighbours is the address plane,
sampled.

And the floor imposes a depth where a read takes one off what it meets. The floor sets one depth for everything, chosen
by the store before anything is read. A read at height γ keeps each depth softly, multiplying a wave by e^(−kγ), never
zero and never a wall; the floor keeps every halving coarser than the cell whole and none finer. Where the floor is taken
of an amount, `Math.floor(x / w)`, the width w is an amount, and the scale test moves the key unless w moves with it: the
key is an amount. A floor taken of a share of the turn carries no amount and nothing moves it.

---

## 9. Two layouts of addresses

Inside the corner a read's readings can be laid in proportion. Past it the reciprocal gives h/v within [0, 1], but says
nothing about layout. Ask only that a lay not build in a scale a read cannot have: that the room between x and λx
depend on λ alone. Then the far lay is the logarithm, as many addresses over each stretch where the reading halves
(Cauchy's functional equation, Cauchy 1821). The ratio is what a read holds; the stretches counted are a count, and the smooth
1 + ln x is the dual hemispherical vantage's (the DHV's). The premise is assumed, not derived, and it is the only premise the logarithm needs.

**Floating point lays its numbers this way.** The exponent counts powers of two and the significand is a plain share
between one and the next; the subnormals lay one stretch in proportion from zero. Count of powers plus the share toward the
next is the logarithm laid straight between powers of two, never more than 0.086 of the way to the next from the smooth
curve. A float differs from a read in counting powers of two on both sides of 1 and in having a floor; a read has
proportion inside the corner and no floor.

**Why not proportion all the way out.** A layout that kept v/h in proportion past the corner would overflow (its range
runs to infinity), divide by the smaller part, have averages that never settle, have to crop as a flat camera does near
the corner, and find its expansions failing. Each of these is familiar from numerical work.

**Why halving.** If a stretch, from one thumb to two say, has only its two ends, their order and the reciprocal between
them, the only subdivision its symmetries preserve is the cut at the corner into two halves; applied again, binary
subdivision. Any other number of parts needs a measure carried in. Halving a count or a length is rational and the
read's. Halving a turn, or a stretch's ratio at its geometric middle, takes a square root, two lengths combined, and is
the DHV's. A calendar's uneven units (months, hours, minutes) match no single factor and cost a table: uniformity can be
free; variation has to be stored.

**Three boundaries.** The *corner*, v = h, between the two sides of a reading, which every read finds. The *end of its
range*, where its count of addresses runs out, as a float overflows when its exponent runs out; it can be reached.
The *horizon*, h = 0, the reading's own infinity, which no read reaches.

---

## 10. The cull

Now the K addresses can be laid along distance. The dual hemispherical vantage's (DHV's) account of where they fall,
with its tangent and its π, is

  d_k = H·tan(kπ/2K),  k = 1, …, K − 1,

the Cauchy's quantiles with its scale at H. The heat is the map's. The places are the read's, K of them laid from the
map and K alone (R1700); the tangent and its π are the DHV's way of writing down where they fall, and H is an amount,
put in to lay them along distance.

- Since tan(π/4) = 1, the middle boundary is d = H, one thumb away, whatever H is: half the addresses inside the corner and
  half past it, at every H. H moves the split; it never changes the count.
- The first address is about πH/2K wide: a small H, a small thumb, makes the near half fine, a large H carries the far half
  farther.
- The world's count enters nowhere. A world of N things, of 2N, or of infinitely many is held at the same K addresses,
  each holding its share. N enters only as that share, which is payload.

For a programmer this is the useful part. The addresses are a closed form in k, H and K: no table is built, nothing is
precomputed for N, and nothing is rebuilt when N changes. The last address runs to the horizon, so a finite K covers an
unbounded world. Tables fixed in advance (a sampling grid, a histogram's bins, a lookup of known range) must know the
range they cover and the resolution they need, and are rebuilt when either changes. The turn's addresses need neither;
what needs them is the payload or a count.

**A world made where the view reaches.** A program that recreates the read's view need not store a world at all. Make
each thing from its cell, at every scale, only when the view reaches that cell, and keep only what spans a quarter of one
address, π/8K; give each thing a key so that it is the same thing when made again. The view's work is then K whatever the
world holds, and there is no N anywhere to know. `crosshairs.html` draws its field that way, and lays its far field by
distance address, the bands one in 2, 4, 8 packing ever thinner under the horizon.

**Something to read, and K of it.** The read says nothing about N except that there is something to read; it only ever
holds K of it. A program that makes the world from its cells has not found N somewhere. It has passed the count to a rule,
a hash that would answer for any cell, and the view never asks the rule for a total. In the physical world nothing makes
the paint for the observer; it arrives, and whether it comes counted is not the read's question.

**A known N is a snapshot.** Knowing N means holding the list still (Tom: "Knowing N means that it is static not growing
or decreasing."). A count is of writes already made, so an index built on it is right as of the count and stale once the
list grows or shrinks: every place given as a share of the length moves. The sweep's places hold no length, so a list
being written moves no place already reached. Without N there is no index to build, only a sweep, and the calendar's dial
shows the sweep is enough: any record of an endless list in time logarithmic in its distance, the same handful held at
every place (essay 8 §1).

**Scales without end, at a fixed K.** Let the world have things at every scale 2^j, up and down, and give each scale the
Cauchy's share of the view, sech(k·ln 2) at k scales from the focus (1, 0.8, 0.47, 0.25, then about half each time). On a
ground that means a grain √cosh(k·ln 2) times the focus's at each scale, computed as (2^k + 2^−k)/2 with no trigonometry.
The shares add to a finite total, about π/ln 2 ≈ 4.53 times the focus scale's count. `thumbs-walk.html` measures it: with
every scale given the same share, 4,351 things held over nine scales and growing with every scale added; with the Cauchy's,
1,337 over nine and 1,340 over forty-one, and about 2,200 with forty more below. Shrunk by 2⁻²⁰, the view is the same view
within 4%. The readings take no more digits there, since the depth is in both terms of every slope and cancels; only the
eye's own position takes about six more digits, because a position in a unit is an amount. Culling by size on screen is
ordinary level of detail. The share law, and a world with no N anywhere, are the reads-and-writes part.

**H is a zoom, not an escape.** A point picked far off gives a very large H, a big thumb, and holds everything in proportion, with
no logarithm. The cost is detail: with K addresses spread over a very large H, everything at the observer's own scale falls
inside the first. With n addresses across the near field, a thing covering d to d + Δ spans nΔ/H of them inside the corner,
one halving of detail fewer each time H, the thumb, is made twice as big; past the corner, on the logarithmic lay, n·ln(1 +
Δ/d), whatever H is. The best H puts the thing read at the corner. The hyperbolic browser (Lamping, Rao and Pirolli 1995),
mipmaps (Williams 1983) and map tiles whose key gains a digit a halving all make this choice by design.

**The corner follows the focus.** On the turn's addresses a cell's width relative to its distance is (π/2K)(s + 1/s), least
at s = 1. The corner is the addresses' median, their finest relative grain and the reciprocal's fixed point, the roles a
focus wants; it is also where the expected travel to the next look is least, whenever the next look is as likely on either
side. So what is looked at is drawn at H, one thumb wide. Near and far are then nearer and farther than the focus, held
alike; their job is to show where to look next. The fewest addresses for a focus of size F at grain δ, with a field to X
whose cells stay within a factor ρ of each other, are ⌈F/δ⌉ + ⌈log_ρ(X/F)⌉: proportion on the focus, the logarithm past its
edge. At X/F = 64 and ρ = 2 the field costs six addresses, whatever K is. `fpv.html` lays a first-person view's depth this
way.

**Only the turn's cull composes.** Other paths from all of h to all of v, each swept uniformly along its own length, also
squeeze the line into K addresses with H at their median and a tail that sends the rest to the horizon: the line
|h| + |v| = 1 and the square's edges among them. They part when used again. Started from a new zero, or with two readings
added, only the turn's squeeze stays in its own family; the line's and the square's drift off it. Of the three ways to
cull, only one can be re-aimed and recombined.

**More points, fewer told apart.** Seen side-on, N points round a circle, read across the view to a resolution ε, are
told apart R(N) = (N/π)·arccos(εN/2π) of them. That peaks at about 1.12/ε points and falls to none at N = 2π/ε. Past the
peak, more points mean fewer told apart. The addresses never overflow; the resolution does.

**From far off, a thing is its total at its centroid.** A cluster read from far off arrives as its total at its centroid,
each finer order smaller by one more power of the reading, the corner of the pair (cluster radius, distance) the seam. This
is detail chosen by distance, and it is the cull's far field: a whole subtree held as one address.

**The dial.** Put the cull under a thumb. A held push adds to the hyperbolic angle ζ; the place is sinh ζ; the screen is
the turn gd ζ, which never leaves the quarter turn. Any place up to N is reached in about ln(2N)/rate: a list of 2⁵³
records in under twenty seconds at a rate of 2, a googol in about two minutes. The far end is the horizon, at the screen's
edge and never drawn, so the screen holds K whether the list has a thousand records or none at the end. Letting go makes
the place reached home again, so the control holds no growing number. Essay 8 (§1) sets it out; `star-dial.html` and
`wedge-browse.html` run it over 2⁵³ − 1 items made from their own addresses, never stored, every drawn total adding
exactly to the whole. Content made from the address is the payload as a function on the addresses, and here the function
is the program.

**A world made as needed.** A program needs the world anyway: the machine counts, so something has to hold or make the
world before any view of it exists, and the read decides only which part is looked at and how finely. Made as needed, each
thing from its cell when a read reaches it, the world splits the work three ways: a read from each standpoint, holding K
things whatever N is; a rule for everything nobody has touched, made on demand and never stored; and writes only where
something has been changed, the one part that grows, and it grows with what has been done, not with the world's size.
Without end there is no whole to hold, so the dual hemispherical vantage cannot be formed at all and nothing compares with
the read: the rule answers for any one place from no standpoint, a lookup and not a view, and showing the whole at once
would mean making all of it. A stored representation out to 10²⁶ units would be about 10⁵² cells; the read scans some 29,000 at
every distance (essay 22, §13; `sky-city.html`).

**A bar of tools.** The plainest case is a menu. The games page's bottom bar holds a game's tools on a ring. Each is read
by one slope, its count from the focus over a thumb H, and laid at x = s/(1 + |s|) of the half bar: fractions only, no
angle and no π. One thumb out is half the bar; past it the tools bunch toward the two ends, the horizon, shrinking with
the room they have. `ring.html` does the same with any array as the payload: numbers, words, emoji, your own list, from
eight items to 10¹⁵ or without end. About 27 are told apart whatever N is; doubling N, or adding items as you watch,
moves no slot near the focus and only thickens the strips at the ends; repainting the array, or multiplying every number
by a million, changes the paint under outlines that never move. Beside it, the writer's layout gives every item an equal
share of the width, 2W/N pixels: all of a hundred told apart, none past about a thousand, and an array without end gets
no width at all. The bar's first form laid equal turns by tan and kept the middle, the dual vantage's way, and put the
chips in the same places; nothing in what it showed said which form made it (essay 27 §5). The Cauchy was in it all
along, though no line of its code named one (essay 17 §2).

**What K holds, in bits** (R1644, BIT run 1, 13 December 2026; Tom: "tying the sweep to the bit seems to be an important insight."). K slots are a capacity, and it can be counted: one read of K slots leaves which slot was kept, log₂ K bits, one bit at K = 2, near or far; and log₂ K reads at K = 2, a bit each, leave the same slot (R1821, R1664). The Cauchy's slots each hold the same share of the turn, so a read of an even turn on them carries all log₂ K; and since that rests on the slots' being equal to one another, a ratio, the count needs no total and no π. The corner is the first bit: two slots, near and far, split at slope 1. Measured on LIGO's strain ratios and two thirds of a million KiDS galaxy shapes, with the slots set from K before any value was seen: within three hundred-thousandths of a bit of log₂ K on LIGO and three ten-thousandths on KiDS, for K from 2 to 64. Laid evenly on the chord instead, h = j/K, fractions with no root, a read keeps all but 0.03 bits, at every K; laid by doublings of slope it loses about a bit for each doubling of K past 16. That equal bins carry the most bits is old (the quantile quantizer); what it gives here is where a read's K goes, in a unit the field already uses. One prediction was killed: the slots laid from the corner by half-angle steps, with no π, were to count the same as numpy's tan to the twelfth place, and on KiDS 553 galaxies with slope exactly 1 fell on opposite sides of the two corners, the π-free one exactly 1 and numpy's one ulp short.

**Reading the slots without a table** (R1646, CBU run 1, 14 December 2026). Laying K slots means computing K − 1 edges beforehand, by tangents or by half-angle steps with a square root each, and then a search. There is a way with no table at all: compare with 1, the corner, and emit a bit; then carry the half you are in onto the whole line, by 2s/(1 − s²) below the corner and ½(s − 1/s) above it, and compare again. Each step is a comparison, a division and two multiplications, and the bits in order are the slot's index, because both carries keep order. Run on BIT's 2.68 million measured slopes at K from 2 to 64, every index matched the arctangent's, the only exceptions 553 slopes exactly 1, where which side a tie goes is a convention (the reader sends it up, BIT's count down, and that alone killed the first run's prediction of a match to twelve places). Named before a second run, half-open slots with a value on an edge going up, the reader and BIT's count agreed on every slot and every count. The price is depth, not width: each bit doubles the float's error, so 38 to 41 bits in, an index in a hundred thousand slips; one in four by 55, nine in ten by 60. That limit is not error piling up over the steps: it is the first few steps' rounding, which the doubling then carries exactly, so a model built from those roundings alone predicted the share wrong within 0.01 at every depth from 40 to 70, and the share right halves each bit thereafter (CBU run 3). Against the textbook route, `floor(atan(s) * (2/π) * 2^m)` in float64, the doubling goes 3 to 4 bits deeper with no transcendental call: the arctangent's one rounding is relative to its answer, the doubling's first roundings are scaled down by at most 1/π on an input that is exact. That is the obvious route against the obvious route; a careful arctangent would narrow it. Bisection codes for the reals are not new (Lindstrom 2019 builds number formats by bisecting from (−∞, ∞), with the posit as a case, and names the arctangent as an admissible code); the doubling as a table-free reader of equal Cauchy slots was not found in the searches made. A table pays memory and an arctangent pays a transcendental call a slope; the doubling pays sequence, the K slots read as log₂ K steps one after another.

**The slope arithmetic, end to end** (R1649, CBU runs 5 to 7 and CNS, 14 December 2026). Eight rounds of the same reader give a byte, and the slope it reads is a number you can compute with. As an abstract type it is the circle group with integer scaling: `zero = 0`, `neg(s) = 1/s`, `add` the tangent addition `t = (a + b) / (1 - a*b)` with `t = -1/t` when `a*b > 1`, `mul(k, s)` the k-fold map (the bit's own map doubles, the three-slot reader triples, and radices mix: 6, 12, 24 and 72 slots read exactly in either order). The digit map carries, `digits(add(a, b)) == digits(a) + digits(b) + carry` with `carry` 0 or 1, and doubling is a shift, `digits(mul(2, a)) == digits(a, m + 1) % 2**m`; the K slots are `Z/K` and a slot index is its element (K up to 32). All of it is fractions: in exact rational arithmetic, on 10⁴ cases each, every law held and the byte of every sum and product matched the 60-digit arctangent's. None of that depends on the data's law.

Reading is a shift register run one way: each doubling emits a bit. Writing keeps the bits, and with them the register runs back: `undo(y, bit)` is `y + r` or `(r − 1)/y` with `r = sqrt(1 + y*y)`, and on any `y` a doubling produced, `r` is a rational, an exact integer square root of numerator and denominator; 4,000 measured slopes went eight bits out and eight back, bit-exact. Off that image `half` and `div(k)` are not in the type without a root: each needs a root of degree k (the equation is irreducible over the rationals in y, checked for k up to 5) and a choice of branch, log₂ k bits the caller must supply, which is to say a write. There is no `mul(a, b)` at all: no continuous function multiplies two angles mod 1. In float64 a fold of n `add`s drifts by about 0.16 ulp·√n in the share: after 10⁴ adds every one of 10⁴ runs kept 37 bits and the median 49 (a forecast of 33 to 37 bits was too cautious and is recorded as killed).

The law decides only how much the bytes hold: Cauchy slopes give fair, independent bits and 8 bits a byte, and the Cauchy is the one law `add` leaves unchanged; Bayes–Laplace gives 7.968, Jeffreys 7.502, every bit fair alone, the loss all correlation. It is also the fixed point of `add` the way the Gaussian is of `+`: folding `add` over draws from any non-lattice input converges to it geometrically, at the rate of the input's first Fourier coefficient on the facing (one complex rational mean), so the number of folds needed is known before folding (24 for GBM durations in seconds, found 24). On LIGO and KiDS the eight-round reader matched a 50-digit reference on every byte, short of 8 bits by about the sampling bias.

Two slopes as two bytes make a poor key for a direction: each byte is fair, but the pair is not, the low-low quadrant holding a third of the keys and the bytes sharing 0.0817 bits at the first bit, 0.286 at four. The plane's own key is `(face, ring, bearing)`: `face` the sign of z, `ring` a comparison of q = ξ² + η² against a sorted table of rational edges, (2K·j − j²)/(K − j)², and `bearing` the quadrant and then the bit cycle on η/ξ. Every key is exactly equally likely (checked symbolically for 4 rings and 8 and 16 bearings), so it is an equal-area hash of directions, HEALPix's job, computed with comparisons and rational steps only: no `sqrt`, no `atan2`, no `acos`. On 4,441 Fermi GBM bursts every key matched a 50-digit reference, and the 64 buckets filled evenly (χ² p = 0.19).

It is the circle group's arithmetic carried through the Cayley map, old mathematics, with CORDIC (rotation by tangent addition) and posits (the projective line with the exchange built in) as its nearest engineering kin; as a table-free number system on slopes whose digits pass losslessly between read and write it was not found in the searches made.

---

## 11. What the dual hemispherical vantage adds

**Ratios suffice.** Everything done from a standpoint is done in ratios. Every reading is a ratio with no
unit in it; the index and its law are given before any value; near and far are laid by count; order statistics survive
every change of value; more standpoints bring back the figure up to its size; one step taken places everything in the
observer's own thumbs. A system that builds, places, compares, orders and checks from where it stands needs nothing more.

**Scale cannot be read.** Multiply every amount in a scene by λ and every ratio is unchanged, so no collection of
readings, from any number of standpoints, fixes the scale. Supply one amount L₀ from outside and every amount the
readings link to it is fixed. And two observers who share one closed loop, each counting in its own unit, recover from the
closure the ratio of their units, H_B/H_A = |S_A|/|S_B|, and nothing more: a shared fact buys one factor.

**What the DHV adds.** The dual hemispherical vantage (DHV) is the classical statement: the whole in amounts, seen from no standpoint. An
observer comes to what it holds only by things counted or a unit carried in, never by a read. It gives seven things the ratios do not:
the size; parts made apart that must meet out of view; sums, totals, means and budgets; the join of every facing; a
statement before the thing exists, to be built to; completeness stated; and a far field in proportion, common to observers
whose corners differ. In a program's terms: an index and its order statistics run on ratios; a schema with units, a sum,
or an interface between components built apart needs the amount. None is needed to work from a standpoint. Each becomes
needed when parts made apart must meet, amounts must add, or the whole must be stated in advance: the needs of an
intricate system of many parts. The DHV is a capability, not a condition.

**What the DHV costs.** Tom: "Dhv also has a scale problem, at some point the historical record of writes is as large
as the universe itself. It becomes the universe it records." A representation held is a record of writes (R1049), and a write
takes room, so a complete one holds N and every change since, where a read holds K. On `thumbs-walk.html` a stored
representation out to 10²⁶ units is about 10⁵² cells; the read scans some 29,000 at every distance. Carried through, the record
must record itself too, which no finite record in the world can, so the only complete record is the world: the map of a
mile to the mile. A program escapes only by a law. A seeded rule, or a motion given as a function of the tick, holds the
whole in a rule and a seed; state that reacts must be stepped and kept, and that part grows with the history. Compression
is the law; what has no law cannot be held in less than itself. (R1050.) The same holds for one thing: an apple is its
writes, a representation of it is only that, and a representation the size of the apple is the apple (R1095).

**Distance in the payload.** What arrives can carry cues to distance: an echo's delay, how faint a thing of a known kind
looks. Each becomes a distance only with an amount carried in, the signal's speed and a clock, or the thing's true
brightness. A range is an amount. Scale the world and the distance so stated moves.

**The best guess is the median.** An observer that must guess the other's size, the mountain's, knowing only V₋ ≤ V* ≤ V₊,
does best, on the logarithm, at √(V₋V₊), the corner of its bounds; holding a distribution, at its median, for every
increasing measure of error; knowing nothing either way, at H itself.

---

## 12. What comes free, and what was built

Once H is chosen, the size of the thumb, some structures follow with no further choice: a zoom; a split between near
and far; readings no change of size can move; and, given uniform directions, addresses for any number of things with no
table and no count. Two more need one premise: the logarithm past the corner (the premise of §9), and detail (a fixed K).
What hides what is not among them; that is the payload's, set by which surfaces are opaque.

Engineers have arrived at many of these by design. The geometry does not do their jobs better; it says where each comes
from, so that what a design adds can be named. Essay 8 goes through them; in brief:

- **The depth buffer** stores (f/(f − n))·(1 − n/d), the in-place lay with H at the near plane: setting the near plane is
  choosing H, and precision runs out far off because every address there was spent toward the horizon. Log depth is the
  logarithmic lay with its corner at the near plane.
- **The flat screen.** Equal pixels on a plane are not equal turns: they over-weight directions off the axis by sec³α,
  and along one line they put the median at half the edge, not at the corner. Laid by turn instead (the equi-angular
  cubemap), cell sizes vary by √2 across a face against about 5.2 for equal pixels.
- **Consistent hashing** puts keys and machines on a circle by angle (Karger et al. 1997): adding a machine moves about
  one key in n + 1, where `hash(key) % n` moves nearly all. That is the difference between K and N in one line:
  `% n` is a counted address, divided by the count, and moves when the count does; a place on the turn never used it.
  Order-maintenance labels from a fixed count M are the other side: one gap takes about log₂ M insertions before labels
  must be reassigned.
- **Fibonacci hashing** multiplies by ⌊2³²/φ⌋ = 2,654,435,769, a golden fraction of the turn (Knuth 1998): a step that never
  closes, whose multiples leave at most three sizes of gap at every count (Sós 1958).
- **Exact composition.** Readings composed by tangent addition can be held as Gaussian integers, the step v/h as h + iv.
  The register grows by ½·log₂ of the odd part of h² + v² bits a step, and not at all only at home, the corner and the
  horizon: the arithmetic face of steps that never close.
- **Boyd's rational Chebyshev points**, L·cot((2j − 1)π/2N), are the midpoints of N equal shares of the Cauchy of scale L:
  the read's addresses with L = H, and Boyd's rule for L, the scale of the feature to resolve, is the best H at the
  corner of what is read (Boyd 1982, 1987).
- **A Kalman filter** tracking a random walk settles with predicted and updated variances √(qr)·μ and √(qr)/μ, a
  reciprocal pair about √(qr) (Kalman 1960). The noises are the design's; the corner they meet about is the geometric
  mean's.

This is a claim about where the structures come from, not about how well any system performs. A design that departs from
the geometry may be right to, for reasons the geometry does not see. What comes free is the readings, never the amounts:
metres still cost one amount carried in.

---

## 13. What a machine can and cannot hold

Essays 12 and 15 asked this from two sides; here is the answer in this essay's terms.

A computer counts. Every number it holds is a fraction: a float is an integer times a power of two, `Math.PI` is
884279719003555/281474976710656. Doubles end near 1.8 × 10³⁰⁸. So a program cannot hold the Cauchy itself, which has its
infinity in the chart v/h. Drawn as tan((π/2)·U) from a uniform double U, the largest value is about 3.5 × 10¹⁵, so a
machine's Cauchy is truncated and has a mean, (1/π)·ln(1 + M²) ≈ 22.8 for that largest draw M. The true one has none.

What makes a program faithful anyway is that every machine operation on numbers is monotone: rounding, overflow and
truncation never swap the order of two values. By §6, order statistics then come out as the true ones rounded, and sums do
not. Over 11, 1,001, 100,001 and ten million draws the median of v/h is 1.21, 0.97, 1.002 and 1.0003, settling; the mean is
1.78, 3.68, 14.3 and 13.0, never settling. Capping 100,001 draws at 10, 10³ or 65,504, as a smaller machine would saturate,
moves their mean from 8.08 to 2.10, 5.07 or 7.74 and does not move their median (`runs/arr/infinity.mjs`).

So a program holds a read faithfully where it keeps the infinity as a horizon, a pair [0 : 1] or an angle, and keeps
its operations to order; it is unfaithful where the infinity sits inside a sum of amounts. The pieces are all in
computing already: homogeneous coordinates and `atan2` for the pair; sorts, selections and two-register medians for the
order; generators for a world with no length across; types to keep the counted N on the world's side; the dial for a
list without end. What the geometry adds is the reason they fit together.

---

**A pure function and its state.** The geometry is a pure function: tangent addition takes two slopes and returns a
third, the same every time, with no state behind it. That is why it needs no memory and why reads never race. State
enters only with keeping: which steps this observer took. And what is kept is kept in things, marks, pebbles, the
cells of a register, each with a size and each a write. A count of steps is a description laid over them, with no
unit; scale the world and it is unchanged. An amount in a unit is the observer's bookkeeping about writes, the thing measured and the unit's bearer. With the first write comes physics,
and everything a machine calls a measurement. A law needs no memory; a
history does. ("Law" in the geometric sense only, a relation among one read's directions: the sorting stays read and
write, with no third kind.)

**A frame, not an index and not an iterator.** One more contrast belongs in this list. Random access, `mem[a]`, needs
an address space laid out beforehand with a fixed origin: a counted one. An iterator needs no layout, but it takes one
element at a time and keeps where it has got to. The read of this essay is neither. It is the frame of §1: K places
from home to the horizon, all filled at once, none looked up and none before another (R1541, R1584). Order belongs to
reads taken one after another. Between two of them the pivot may have moved, and coming back to exactly where the
first was taken needs a count kept or a mark left, which is state the read itself does not carry. The arctangent,
which turns a slope straight into a slot number, is the index operator; used on the read's side it puts one place
where the whole frame was.

## 14. What it changes

Computing already reads and writes, and its read and write already keep the address apart from what is found there. That
is why the Cauchy maps onto computing so well: the split it lives on is the one memory is built on. What computing does
not usually mark is that its address space was laid out with an N, before the first read. The read of this
series comes before that layout.

Put in computing's own letters: a world laid out has N, and with N the dual hemispherical vantage (DHV) states every item as 1/N of a whole, all
alike, from no standpoint; a read has K,
spent unevenly, finest where it looks. The Cauchy is the cull between them, K addresses over any N at a cost constant in N,
and the only cull among its kind that can be re-aimed and recombined without leaving its family. From it come the corner
as the one place a bounded register can switch, order statistics as the statistics that survive, the logarithm as the
only far layout without a built-in scale, the floor's remainder as address and not data, and H as a zoom that never
changes the count.

Three habits follow for a program:
- **Keep the pair.** Where a value is a direction, store [h : v] and divide last; division by zero is then the chart's
  edge, not a fault.
- **Ask whether an operation touches N.** If it does, it rests on a count of the whole, and it will move when the world grows. If it
  does not, it is a reading, and nothing in the world can move it.
- **Run the scale test.** Multiply the world by k and see which outputs move. Those needed an amount carried in; the
  others never contained the world's size, and could not.

Counts and amounts, and the DHV set beside them, are not lesser for any of this. A representation, a schema, a sum, a known N: these are what let parts made
apart meet. But a program that reads a world it does not hold, a sky, a stream, a list with no end, is reading, and the
geometry of a read is K, not N.

*Since (26 November 2026).* The dial test made "K, not N" an operator. Behind a dial over a list with no end, a window of
K leaves rebuilt as a bridge of its own holds content that is the same in ratio to the same error from ten to a trillion
thumbs out, each read K terms, with no length of the list and no trigonometric call in it; a window cut from a larger
bridge instead keeps an error floor that more K does not remove. On a measured list, word frequency by rank, the tail
from rank 300 to 30,000 is held the same way, unchanged when the corpus is cut to a quarter. Essay 34, §9; the page
`dial-bridge.html`.

*Since (16 December 2026).* "K, not N" has since become the series' name for what it adds: Tom: "Separating k geometry
from n  geometry is what is new" (R1666). Computing knows memory fixed whatever N, a sketch or a quantile summary set by
its accuracy and not by its stream, for a task. What the series holds is the same split as two complete geometries of
one relation space: the K relation space, laid by the Cauchy from K alone with no total, and the N relation space, the whole counted or
declared, agreeing wherever a number needs no chart and no whole, parting where it does. Reads are the K relation space; writes
are slots kept, a byte one read of 256 slots or eight reads at K = 2 put together (BYS, R1821); the record of writes is N. The searches made for the papers found the
pieces, not the separation.

*Since (16 December 2026), later.* The separation was then put to computing's own jobs. An index of moved pivots, each
slot's middle in heat from its two edges by one root, gives every value an address to 24 bits with no table and no
transcendental call (PBY): exact on LIGO's and KiDS's 2.7 million slopes, address order the values' order (a bucket sort
that is numpy's, bit for bit), and on LIGO the buckets as even as a multinomial's chance with edges fixed before any
value arrived. Two streams indexed apart merge by address and answer each other's predecessor, successor and
nearest-value queries exactly, 3.140% of queries stepping out of their bucket against the 3.150% a Poisson load predicts
(PIW); quantile edges computed on one stream and shipped to the other double the imbalance, where the stage's edges,
computed from K alone, add none. On the sky the same index, over two gnomonic slopes, matches Hipparcos-2 to Gaia DR3
with the pairs of a k-d tree and the published best neighbour for 99.73% (XMT). As a sort it is no faster than numpy's;
what it buys is an index fixed before the data, the same for every stream, which never needs the whole. All of it is
classical (distribution counting, interpolation search, zone matching); the K–N reading is the series'.

*Since (16 December 2026), last.* The claim that the index needs no N was then put to a stream (ENS). Four and a half
hours of LIGO, 67 million slopes, went into the 16-bit index in the order they arrived. At every size from a million to
the whole it stayed exactly as even as chance allows, Miller's shortfall to the percent, with no edge moved and nothing
rebuilt, every slope taking the same 16 roots. An index whose edges were cut from the stream's first million stopped
improving at that sample's own luck and ended 61 times as uneven; one kept even by rebuilding re-sorts everything seen at
every doubling. The stream stayed on the stage's corner all the way, so it never pushed back; a stream that leans from
the stage is the harder test, still to run. This too is classical (bucket sort with a known distribution, a sample's
bias); the K–N reading is the series'.

The harder test was run the same day (ENS run 4). The same four and a half hours were read so that they lean from the
stage by a known amount: each value a ratio of two totals of squares, whose law and lean are written down before any value
is read. The fixed index then falls short by exactly that lean, at every size, and no amount of data takes it back.
That is the price of an index that never looks: a hash function chosen for the wrong distribution. Where the lean is
smaller than a sample's luck (0.032 bits against 0.045) the index that never looked still wins; where it is larger
(0.217) the sample's edges win by five times. Either way every value lands in its right slot, in order: the leaning
stream costs balance, never place. Also classical (a code fitted to the wrong law loses the relative entropy, Cover and
Thomas §5.4); what is measured is the crossing.

---

## Sources

- Bernstein, A. J. (1966). Analysis of programs for parallel processing. *IEEE Transactions on Electronic Computers*
  EC-15(5), 757–763.
- Böröczky, K. (1974). Gömbkitöltések állandó görbületű terekben I. *Matematikai Lapok* 25, 265–306. (The binary tiling.)
- Boyd, J. P. (1982). The optimization of convergence for Chebyshev polynomial methods in an unbounded domain. *Journal of
  Computational Physics* 45, 43–79; (1987). Spectral methods using rational basis functions on an infinite interval.
  *Journal of Computational Physics* 69, 112–142.
- Cauchy, A.-L. (1821). *Cours d'analyse*. Paris, ch. 5. (The functional equation.)
- Gustafson, J. L. and Yonemoto, I. T. (2017). Beating floating point at its own game: posit arithmetic. *Supercomputing
  Frontiers and Innovations* 4(2), 71–86.
- Hastings, W. K. (1970). Monte Carlo sampling methods using Markov chains and their applications. *Biometrika* 57(1),
  97–109.
- IEEE (1985). *IEEE Standard for Binary Floating-Point Arithmetic*, ANSI/IEEE Std 754-1985.
- Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering* 82(1),
  35–45.
- Karger, D. et al. (1997). Consistent hashing and random trees. *Proceedings of the 29th ACM Symposium on Theory of
  Computing*, 654–663.
- Knuth, D. E. (1998). *The Art of Computer Programming*, vol. 3, 2nd ed., §6.4. Addison-Wesley.
- Lamping, J., Rao, R. and Pirolli, P. (1995). A focus+context technique based on hyperbolic geometry for visualizing
  large hierarchies. *Proceedings of CHI '95*, 401–408.
- Metropolis, N. et al. (1953). Equation of state calculations by fast computing machines. *Journal of Chemical Physics*
  21(6), 1087–1092.
- Munro, J. I. and Paterson, M. S. (1980). Selection and sorting with limited storage. *Theoretical Computer Science*
  12(3), 315–323.
- Niven, I. (1956). *Irrational Numbers*. Mathematical Association of America.
- Polyak, B. T. and Juditsky, A. B. (1992). Acceleration of stochastic approximation by averaging. *SIAM Journal on
  Control and Optimization* 30(4), 838–855.
- Robbins, H. and Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics* 22(3), 400–407.
- Sós, V. T. (1958). On the distribution mod 1 of the sequence nα. *Ann. Univ. Sci. Budapest. Eötvös Sect. Math.* 1,
  127–134.
- Williams, L. (1983). Pyramidal parametrics. *Computer Graphics (SIGGRAPH '83)* 17(3), 1–11.

The references are carried over from the archived companion, where they were checked when it was written.

The account this essay follows is *Reads and Writes* (`../readers-and-writers.md`, rewritten 10 November on R788 with
read and write): §5 ("K and N"); its passages on
computing are now a note, `plans/rw-computing-note.md` (a machine is built to do both acts, R641). The proofs are in the archived *Observation from Somewhere* and its computer-science companion
(`../archive/ofs/observation-from-somewhere-cs.md`), kept for reference: the corner and the registers in §3, the
separation in §5, the array in §6, the floor in §7, the two layouts in §8, detail and the fixed count in §9, the
dual hemispherical vantage in §10, the dial in §11, what comes free in §12. Where the companion's wording differs from the later rulings
(it speaks of "the reader's circle", of π/2 and 2/π as the reader's own, and says the word *writer* has nothing to do with a
memory write, which R613 qualifies), the rulings stand. The essays before this one: 3 (address and payload), 4 (thumbs past the corner, H as a zoom, K), 8 (the dial, the
depth buffer, the floor), 12 (what an array is, what a machine holds), 13 (where the plane's conveniences stop), 15 (what
only a writer holds).
