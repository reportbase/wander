# Arrays and the circle

*The tenth of a series of essays on what can be known from where one stands. Draft, 28 October 2026.*

Every programmer has stored a closed curve as an array: N points, x[k] and y[k], one after another round the shape, the
last joined back to the first. It is the most ordinary data structure there is. It also makes, in a form anyone who has
written a loop already knows, the split these essays have been about from the start. The index says where. The values
say what. And the index is laid before any value is stored.

This essay is about arrays on a circle: what the index is, what the values are, how a finite array is turned back into a
continuous curve, and what that turning-back assumes. Its main source is a set of papers written in the draw project
under the name the Tangent Bridge, which prove a reconstruction theorem for arrays laid evenly round a circle and then
show that the whole of it can be run in slopes, with no angles at all. Those papers were written in an older
vocabulary, and parts of their framing have not been ruled on. This essay keeps to what they prove and what the
geometry of the earlier essays already holds, and it says where the two meet.

The short version is this. The places of an array laid evenly round the circle are the Cauchy's quantiles. With two
places, the kernel that fills in between them is the Cauchy's own curve. And everything the kernel does with more
places is that curve raised to a power.

*Demo: `array-sweeps.html` (K places on the sweep, an index alone, the values on it, a constant array, an array
of known length).*

---

## 1. An array on a circle

Store a closed curve as N samples at the places

  θ_k = (k + ½)·2π/N,  k = 0, 1, …, N − 1.

Each place sits at the middle of one of N equal arcs, so no place sits on a seam between two arcs, and no two arrays
laid end to end ever claim the same element.

The array is a representation, and whoever builds it chooses its indexing. The world has no indices of its own. The
point of the picture is not that a read is an array. It is that an array shows, in a form a programmer already
handles, that addresses and payloads can be held apart. An index is counted, so its addresses are counted places; the
read's side of the same split is a direction and its heat, continuous and with nothing counted in it, and the paint that
arrives along it. Why the read's heat follows the uniform turn is the second essay's result, not the array's.

**The index is the address.** The places are fixed by the index before any value is stored, at equal steps of turn.
Read each place as its slope, the reading v/h of the second essay (in the dual hemispherical vantage's angle, the half-angle
s_k = tan(θ_k/2)). For even N
those slopes are exactly the N evenly spaced quantiles of the standard Cauchy. At N = 8, for instance, they are

  ±0.199, ±0.668, ±1.497, ±5.027,

which are the Cauchy's quantiles at 1/16, 3/16, … , 15/16. Half of them lie within the corner, |s| ≤ 1. For odd N one
place lands on the horizon itself, the direction [0 : 1], a place like any other, and the share within the corner is
then not exactly a half.

A finite array samples the continuous law at N quantiles. The law itself is the continuous turn's.

**The stored values are the payload.** Change them and no place moves. The places' ranks, their median and their corner
are untouched by anything stored. That is the third essay's main theorem, met in a data structure: change what arrives,
and the places stand.

**Places compose without angles.** The offset from one place to another is the tangent subtraction of their slopes,
(s₁ − s₂)/(1 + s₁s₂), which is a turn composed.

---

## 2. One array per facing, and who joins them

A circle has four facings, the four quadrants, and it can be stored as four arrays on one lattice instead of one array
round the whole.
- Each array has its places at θ_k = (k + ½)·(π/2)/N, read as tan θ_k: the N evenly spaced quantiles of the
  half-Cauchy, the law of one sweep, home to horizon.
- Within an array, its middle is the corner, and reading it backwards is the reciprocal: tan θ_k · tan θ_(N−1−k) = 1.
- A closed curve stored as 4N samples over the full turn is these four arrays laid end to end. A sphere is eight arrays,
  one per octant, each two-dimensional, uniform in azimuth and in height, the fifth essay's wedge (described from the dual
  hemispherical vantage, DHV for short; a read has the horizon's heat map).

**The arrays are read; the DHV joins them.** A reading carries no sign, and turns composed by tangent
addition repeat after a half turn. So from a standpoint every facing is the same array, and a read is within one.
To join two arrays, their values must meet at the shared end in one unit, and that needs each array's size, its length
in amounts. A read holds each array only up to its own factor, the size no reading fixes, so it cannot tell whether
two ends meet. The DHV holds the sizes, and which facing each array is, and so it joins the four into the closed
circle or the eight into the sphere.

**The corner needs no size; the horizon stands where one would be.** The corner is v = h, the one place the exchange
of the two parties leaves unmoved. It is there before any size is given and before any heat is laid, and under the
turn's heat it is the median of the readings (R1718). Give the two parties sizes and it is still there: two equal
amounts are the same corner, found in amounts only up to V*/H, the other's true size over the thumb (R1677). What a
size changes is the far end. With an array's size known, the array ends at an amount, the other party's whole, the
mountain in the distance, and the ruler is the number line. Without it the far end is no amount at all, only a
direction, [0 : 1], where the chart v/h runs out: the horizon. This is the array's way of saying what the first essay
said about the missing V. A read has the corner either way; what it lacks is a size, and where the size would be it
has the horizon.

**The read's arrays and the DHV's.** The first essay's two sides give four kinds of array, two each.
- **The DHV's circle** is a constant array of known length, every entry the radius. Its one value needs no storing, so the
  array is the equation h² + v² = 1.
- **The DHV's shape** is an ordinary array of known length, a breadth in amounts at every index, which the DHV joins into
  the closed shape.
- **The paint on the read's places** gives the values without the length: an amount at each given index, known only up to one common factor.
  The values can be ranked and averaged against each other, and cannot be sized.
- **The read's places** give the index alone, laid before any value arrives and with no length: its places the Cauchy's
  quantiles, its middle the corner, its last place running to the horizon, K places for any N. The Cauchy takes a v and
  an h, nothing else, and is not the inside of a circle's alone: it works on a straight line too, the lighthouse's shore.

With nothing related there is no array: a length H, the thumb, but no index and no relation to store.

The DHV's arrays are the circle and the shape, with the length known. The read's are the payload on the index and the index
itself, with the length missing. That one number is a count of the whole.

**Laid on the sweep.** Take K = 8 places on the sweep, home to horizon. A direction's share of the turn is g = (2/π)·arctan(v/h),
so its index is k = ⌊8g⌋, with the horizon kept in the last place. No length enters. The places' boundaries are tan(kπ/16):
0, 0.199, 0.414, 0.668, 1, 1.497, 2.414, 5.027 and the horizon.

| reading v/h | 0.1 | 0.5 | 1 | 2 | 3 | 10 | 1000 | horizon |
|---|---|---|---|---|---|---|---|---|
| share of the turn g | 0.064 | 0.295 | 0.500 | 0.705 | 0.795 | 0.937 | 0.999 | 1 |
| index k | 0 | 2 | 4 | 5 | 6 | 7 | 7 | 7 |

The corner is the boundary between places 3 and 4, found with no length. A reading and its reciprocal go to places k
and 7 − k: 2 to place 5, ½ to place 2. Scaling the world by 10⁻³, 7 or 10⁶ leaves a reading of 3 in place 6. The
DHV, from the circle's centre, meets the same point at twice the angle (Euclid III.20, in angles), indexes it by
⌊K·φ/π⌋ over its half turn and lands on the same place, place for place. One index serves both.

Against that, a count index places an amount x on [0, X] at ⌊N·x/X⌋, which needs X. With N = 8 and X = 100, the amounts 10, 50
and 99 go to places 0, 4 and 7. Read from home at a distance laid by H, ⌊8·(2/π)·arctan(x/H)⌋, they go to places 4, 6 and 7
with H = 10, and to 1, 4 and 5 with H = 50. H moves them, as a zoom, the size of the thumb, and X never enters. Both are counted
indices: the count index of a world known to its end, the turn index a counted bookkeeping of what the read's
turn holds. The count index needs the size; the turn index needs only the zoom.

---

## 3. From an array back to a curve

An array holds N numbers. A curve is continuous. Going from the array back to a curve, at places the array never
stored, is reconstruction, and it is where the payload is asked to do something the places alone cannot.

The classical way, for samples laid evenly round a circle, is trigonometric interpolation. Each stored value is spread
over the whole circle by a kernel that is 1 at its own place and 0 at every other place. For the even-N lattice of
section 1 the kernel is

  K_N(φ) = sin(Nφ/2) / (N·tan(φ/2)),

and the curve is F(θ) = Σ_k c_k·K_N(θ − θ_k), each stored value c_k carried by a copy of the kernel centred on its place.

The Tangent Bridge papers state what this does as five properties, and the first four are classical results restated.
- **Exact round trip.** Store a curve's values, reconstruct, sample again at the places: the same numbers come back,
  exactly. The kernel is the identity at the nodes.
- **Exact at the places.** The reconstructed curve passes through every stored value.
- **Bounded between.** Between the places the error is at most C·log N times how much the curve can change over one
  spacing, its modulus of continuity at π/N. The log N is the Lebesgue constant of an even lattice, which grows as
  (2/π)·ln N: 1.85 at N = 8, 2.73 at 32, 3.61 at 128, 4.49 at 512. That is Lebesgue's lemma with Jackson's estimate, and
  the growth is Erdős and Turán's. It is also as low as any choice of places allows: projected onto the chord by the
  cosine, the leaves are Chebyshev's nodes, and Erdős showed that no n nodes on an interval, however chosen, do better than
  (2/π)·ln n less a constant. The lattice was never optimized, and it lands within a constant of the best.
- **Convergence, with a price.** For curves smooth enough that their modulus beats the logarithm (every Hölder curve
  does), the reconstruction converges uniformly as N doubles. For some merely continuous curves it does not: since the
  Lebesgue constant grows without bound, the uniform boundedness principle produces curves whose reconstructions
  diverge. That is the trigonometric face of Faber's theorem, and it is a property of every interpolation of this rank,
  not of this lattice.
- **Nothing global.** Neither the sampling nor the reconstruction uses anything but the N stored values and the
  kernel: no norm of the curve, no integral, no N-dependent state beyond the lattice itself.

The papers add one more classical alternative. Replace the interpolating kernel with its positive sibling, Fejér's, and
the operator's norm becomes exactly 1 for every N, so the reconstruction converges for every continuous curve. The price
is exactness: Fejér's reconstruction no longer passes through the stored values, and it damps every mode, converging
only at first order even on curves the interpolating kernel reproduces exactly. The two kernels are the two horns of
one choice: exact at the places and able to ring, or never ringing and only approaching the places.

**A third kernel: the Cauchy's own.** The curve can be written another way, as circles on circles: its Fourier series, each
term a circle of fixed radius turning a whole number of times round the lap. These are epicycles, and they are the turns
of one standpoint at the centre. There is a positive kernel between the two above that keeps every one of those circles
and moves none: the circle's own Cauchy, the wrapped Cauchy (Poisson's kernel). Smoothing by it multiplies circle k by
rᵏ, r = e^(−γ), where γ is the height it is read from, so the broad form stays and the fine circles fade first, smoothly,
none ever reaching zero. That is level of detail by height, and it can be undone, since nothing was thrown away. Fejér's
kernel damps by a straight-line taper and stops at a last circle; the Cauchy's damps by a constant ratio and never stops.

The same kernel can also be stepped toward the detail. Put the standpoint at a point a inside the circle instead of at its
centre, and the term it reads is the Szegő kernel 1/(1 − āz), whose square on the circle is the wrapped Cauchy about a's
place. Built one after another, each from the remainder left by those before (the Takenaka–Malmquist terms, chosen greedily
as adaptive Fourier decomposition chooses them), these terms draw a curve with local detail in far fewer terms than
circles do. On a circle with one narrow dent, the best 85 epicycles reach a part in a thousand and eleven aimed terms do,
every one of them standing at the dent. On a broad shape with nothing local, the even circles win. Which standpoint to take
depends on where the detail is (EPI, `plans/epi-plan.md`; the demo *Circles and standpoints*).

**What reconstruction assumes.** The kernel fills in between the places, and filling in is a model of the payload: that
the curve has no detail finer than the lattice can carry, no wave of more than N/2 cycles round the circle. The places are
exact whatever the curve is. The values between them are exact only for curves that fit the model. The third essay's
split holds here too: the places need nothing, and everything about what lies between them is the payload's. The
eighth essay's `Math.floor` throws away where within a cell a place was; the kernel puts something back, but what it puts
back is a guess about the payload, not an address recovered.

---

## 4. The same kernel in slopes

Now the step that gives the papers their name. Write the kernel not in the angle φ but in the slope s = tan(φ/2), the
reading v/h at half the angle (classically, Euclid's inscribed angle). It becomes

  K_N = Im[(1 + is)^N] / (N·s·(1 + s²)^⌊N/2⌋).

That is a rational function of s: no sine, no tangent, no angle anywhere, only powers of 1 + is. The papers check it to
10⁻¹⁵ at every N tested, even and odd; the check here agrees, to 6·10⁻¹⁶ at N = 8.

Why it works is one line. For s = tan t,

  1 + is = 1 + i·tan t = (cos t + i sin t)/cos t = e^(it)/cos t.

The slope s and the direction e^(it) are one complex number read two ways: its argument is the angle, and its modulus,
sec t, is algebraic in s. Raising it to the N-th power turns it N times, by de Moivre. The cos^N t that would overflow any
register appears in both the numerator and the normalization and cancels. What is left is the kernel. Its zeros are where
a direction raised to the N-th power lands on the real axis, which happens exactly at the other places: the roots of unity,
wearing the tangent's normalization.

**With two places, the Cauchy.** At N = 2 the formula gives

  K_2 = Im[(1 + is)²]/(2s(1 + s²)) = 2s/(2s(1 + s²)) = 1/(1 + s²).

That is the Cauchy's curve, π times its density. It is also h², the piece of the chord that, in the second essay, the
crossing for slope s cut off beneath it, since h = 1/√(1 + s²) on the one-length circle. With two places, at opposite ends of a diameter, each stored
value is carried round the circle with weight h² from its own end and v² from the other's, and the two add to one. The
higher kernels follow from it:

  K_4 = (1 − s²)/(1 + s²)²,  K_8 = (1 − 7s² + 7s⁴ − s⁶)/(1 + s²)⁴,

each the Cauchy's curve raised to a power, times a polynomial in s that puts its zeros at the other places.

**The leaves built without angles.** The places themselves can be built with no angle either. Halving a turn in slopes
is s ↦ s/(1 + √(1 + s²)), one square root. Adding two turns is tangent addition, rational. So the whole lattice at
N = 2^(d+1) is built by bisection and tangent addition from the corner, s = 1, and the papers rerun the round trip with
every kernel value computed only as the rational function above of these constructed slopes, with no trigonometric call
anywhere, exact to 10⁻¹⁶ at N up to 64; the algebraic paper carries the lattice alone to N = 2048, within 3·10⁻¹⁵ of the
tangent construction, with every trigonometric function replaced by a counter that stays at zero. That it can be done at
all rests on one fact: halving a turn needs one square root and nothing more. On these essays' rulings that square root
is where the dual hemispherical vantage (DHV) comes in: halving a length is the read's, halving a turn takes two lengths combined, the
hypotenuse √(1 + s²) (the fifteenth essay, and *Reads and Writes* §9). So the lattice is the DHV's, and what a
read holds are its leaves, each one a ratio.

**Two charts, one circle.** So the reconstruction theorem is proved in one coordinate and run in another. The proof uses
the angle: Fourier modes, the Lebesgue constant, Jackson's estimate, the language classical approximation theory already
speaks. The operation uses the slope: ratios, the reciprocal, tangent addition, halving, the Cauchy's curve. They are the
same closed line, the third essay's projective line of directions, read through s = tan(φ/2). The angle chart needs the
whole circle at once, every period and every closed identity defined on a finished turn, and the proof is right to use
it. The slope chart is the chart of one reading at a time, and the operation, which reads one point, never needs more.
Trigonometry is the DHV's tool here, not anything in a read: the DHV has the count of the leaves and both
hemispheres of the turn and describes a read that has neither. The proof's one square root, √(1 + s²), belongs with
it, since it is the halving of a turn, which lays the lattice; the read's kernel at the leaves is rational.

**Three things the construction shows.** *The arithmetic has its own craft.* The textbook half-angle, (√(1 + s²) − 1)/s,
is the same number as s/(1 + √(1 + s²)), but it subtracts nearly equal numbers once s is small: built that way the
lattice drifts to 1.6·10⁻⁹ by N = 2048, and built the second way it holds 10⁻¹³. Ratio arithmetic is not self-executing;
its leaks are visible as arithmetic instead of sealed inside a named function. *The places it reaches are Gauss's.*
tan(π/2N) is constructible by square roots exactly when 2N is a power of two times distinct Fermat primes, so halving
from the corner reaches N = 2^m, and with the seeds 1/√3 and tan(π/10) also 3·2^m and 5·2^m; at N = 33 or 72 it stops.
The halving that the levels use is the one radix under which every place stays reachable. *The corner seeds the lattice
and holds no leaf of it.* The lattice has a leaf at s = 1 only when N leaves a remainder of 2 on division by 4, and
among N = 2^(d+1) only N = 2 does. At every finer depth the corner, the reciprocal's fixed point, is where the
construction starts and a place the reconstruction passes through, never one of the places held. *And on the circle the
corner is the point no fraction reaches.* The circle's equation needs no π, 1/(1 + s²) + s²/(1 + s²) = 1 at every
slope, and its exact points in fractions are the Pythagorean triples, as near together as one likes; but at the corner
h = v = 1/√2. The corner is exact in squares, ½ and ½, and as a construction, the diagonal; it is the one landmark that
is not a count (essay 2 §9).

---

## 5. The nesting, the pyramid and the fast transform

**The arcs nest.** The map θ ↦ 2θ, each angle taken twice, carries the lattice at depth d two to one onto the
lattice at depth d − 1: twice an odd multiple of π/N is an odd multiple of π/(N/2). So refining from one depth to the
next replaces each coarser place by two, one either side of it and a quarter of the coarser step away. The two depths
share no place. Each coarser arc is cut in half, and a finer place sits at the middle of each
half. This is the eighth essay's hyperbolic plane again, read on a circle: each halving one step down, every step the
same.

**The cosines of the same places are Chebyshev's nodes.** Read the places by their cosine instead of their tangent and they
are the Chebyshev nodes of the first kind on an interval, crowded at its ends; the map θ ↦ 2θ becomes Chebyshev's relation
T₂(x) = 2x² − 1. The same equal angles read three ways: by the tangent, the Cauchy's quantiles, spread out to the horizon;
by the cosine, Chebyshev's nodes, crowded at the ends of a chord; by the angle itself, evenly. The eighth essay met Boyd's
rational Chebyshev points, which are the first of these used to solve problems on the whole line.

**The fast Fourier transform is that map.** Because N = 2^(d+1), the transform from stored values to modes is a radix-2
discrete Fourier transform, and its Cooley–Tukey factorization runs in N·log N steps. One stage of it pairs element j with
element j + N/2; those two places are exactly the two that θ ↦ 2θ sends to one place at the next depth. So one stage of the
transform is one application of θ ↦ 2θ, and the d + 1 stages are the d + 1 depths of the lattice, peeled one at a time. Its
twiddle factors, which look transcendental, are the places' own slopes through the Cayley transform:

  e^(−2it) = (1 − i·tan t)/(1 + i·tan t),

a rational function of the slope. The papers run a whole radix-2 transform with twiddles built that way, no trigonometric
call, against a standard library: agreement to 10⁻¹⁵ at N = 8 and 10⁻¹² at N = 1024, the drift ordinary accumulation over
the stages.

The map θ ↦ 2θ that nests the arcs, the pyramid of depths, and the fast transform of the values are one recursion.

---

## 6. A text format for it

The draw project carries the picture into a file format, TVF, the Tangent Vector Format. A TVF file is text: a header line,
`#meta` lines, and then one row per signal, each the stored values at the lattice's places. A closed curve is one row of x
and one of y. A decoder evaluates the kernel at whatever positions it is asked for, so rendering at any resolution is the
kernel evaluated there, with no intermediate grid. Because the round trip is exact at the places, a decoder that does not
return the stored values there has a bug, not a trade-off; and since in slopes the kernel's identities are polynomial ones,
a decoder can be checked against exact rational arithmetic.

The format's own specification is frank about where it works. Smooth content is its native domain. Real photographs come
out competitive, not better: within a couple of decibels of the usual resampling filters. Hard edges keep the Gibbs
overshoot that the error bound allows. Chirps near the lattice's limit fail badly and must be detected and handed to
something else. That frankness is the payload's side of section 3: the places are exact for any content, and the filling in
is exactly as good as the content's fit to the model.

The other projects read the same files. Mini golf in the games project lays its moving paths and its lakes as TVF curves,
and the 3D studio's bodies, written as series round a sphere, are their relatives in three dimensions.

---

## 7. Where the papers' framing and these essays part

The Tangent Bridge papers were written before several of these essays' rulings, and some of their claims go further than
these essays do. Three are worth naming, so that a reader of both is not misled.
- **"Forced" and "unique".** The papers call the tangent map, the halving and the Cauchy "forced", and the Cauchy "the
  unique Möbius-invariant distribution". The essays claim less. The Cauchy is the law of the uniform turn read as v/h, and
  the measure invariant under turns; the family is carried onto itself by Möbius maps, but it is a family, and which member
  is the turn's is set by the standpoint. Which reading of "unique" the papers mean is still awaiting a ruling, and these
  essays do not borrow the stronger words.
- **The observer and the spectator.** The papers speak of a bounded observer and a spectator. In these essays those are the
  read and the dual hemispherical vantage (DHV), and the point is the same one: a read holds a finite count of places and never the completed
  grid; the DHV is the completed grid and the theorems about it. The papers' K, the leaves actually drawn, and N,
  the completed grid, are the fourth essay's K and N.
- **2/π.** The papers read the Lebesgue constant's 2/π as the chord over the arc. The essays have kept that number to what
  it was found to be: a ratio of two sums over the turn, the uniform turn's mean of a projection, taken by whoever adds the
  projections. The algebraic paper shows where its π sits: the sum of |sin| over the turn, written in the slope, is
  2∫₀^∞ s(1 + s²)^(−3/2) ds = 2, algebraic, and the π is the turn's own total, dividing it. The 2 is in the slope's
  arithmetic; the π is the DHV's count of the whole turn.

None of this touches the mathematics. The kernel identities, the round trip, the slope form, the nesting and the transform
are exact, and checked.

---

## 8. What it comes to

**A point is the geometric index.** (Tom, R1596: "Yes, points seem the geometric version of an index.") The series began from arrays because it began from points:
an array is points with an index on each, and a point is an index drawn. That habit made the sweep a walk from home to
the horizon, one index after the next, and a pick one point on it; neither is so (R1584, R1590). The
array stays, in another place. The heat map is the stage, given whole; the array is laid on it, its index an address,
a slot in the layout, placed where the heat is; the payload is what fills the slots. What goes is taking the index,
or the point, for the read. The map is the read; the slots are where a count meets it.

**Reading and writing.** An array on a circle is the clearest small instance of the whole split. Its index is the
address, laid before anything is stored, the Cauchy's quantiles. Its values are the payload, and storing them moves no
place. The index is a count laid on the read's heat, which counts nothing: *the heat is given; the paint is met.* Its
length is what the finished array has and a read lacks. The corner is there with a length or without one; the lack
shows at the far end, where a read has the horizon and the finished array its last amount. The four kinds of array,
the constant, the known-length, the values without the length and the index alone, are the dual hemispherical
vantage's two and the one read, counted two ways. Joining arrays into a closed circle is the DHV's; reading within one
is a read's.

**The Cauchy.** With two places on a circle, the kernel that carries each stored value round the circle is the Cauchy's
own curve, 1/(1 + s²), which is also the foot h². Every finer kernel is that curve raised to a power. So the Cauchy is not
only the law of where an array's places fall; it is the shape of the weights by which the places share the circle. The
whole reconstruction runs in slopes, with no angle, because the slope is the reading and the reading is all a read has.

Back to the array of N points. Its index was laid before any point was stored, at the Cauchy's quantiles. Its values can be
anything. The kernel that turns it back into a curve is exact at the places and a model between them. And the whole of it,
places, kernel, depths and transform, can be run on ratios alone, with no angle and no unit, because a ratio is what an
index on a circle already was.

*Since (26 November 2026).* The series tested the bridge itself: on the hemisphere in front of the look, the read alone
holds exactly what is rational in its slopes, and the one square root is the line past which the back hemisphere is
needed; behind the calendar's dial, a window rebuilt as its own bridge holds ratio content at the same cost from ten to
a trillion thumbs out, with no N and no angle; and the one step the bridge's papers left open is now proved, by the
completed circle's tools. Essay 34 gathers them.

---

## Sources

The Tangent Bridge papers in the draw project (`reportbase/draw`, `papers/`): *The Tangent Bridge Theorem* (the classical
presentation, `tb_classical.md`), its algebraic presentation (`tb_algebra.md`), *The Tangent Bridge in the Spectral
Court* (`tb_spectral.md`, §§17–22: the slope kernel as a rotation raised to the depth, aliasing, the fast transform as the
cascade, Fejér's cure), and *TVF — The Tangent Vector Format* (`tvf.md`). The classical results they restate are
Lebesgue's lemma, Jackson's estimate, Erdős and Turán's bound on the Lebesgue constant, Faber's theorem, Fejér's
summation and the Cooley–Tukey factorization, as presented there. The aimed terms are Takenaka's (1925) and Malmquist's (1926), chosen as in
Qian and Wang's adaptive Fourier decomposition (2011); Poisson's kernel and Abel's summation are classical.

The array picture, its four facings, the read's and the dual hemispherical vantage's arrays and the worked example with K = 8 are set out in
*Observation from Somewhere* (archived since 30 October and kept for its proofs; the current account is *Reads and Writes*, rewritten on 10
November with read and write, R788), §7.3 ("In the picture of an array", "Laid on the sweeps"), and for programmers in the
computer-science companion, §6 ("The array").
