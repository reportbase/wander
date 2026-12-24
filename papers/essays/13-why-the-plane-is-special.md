# Why the plane is special

*The thirteenth of a series of essays on what can be known from where one stands. Draft, 29 October 2026.*

In October 1843 William Rowan Hamilton was walking along the Royal Canal in Dublin. For years he had tried to do with
triples of numbers what complex numbers do with pairs: add them, multiply them, divide them, and have multiplication
stand for turning, as multiplying by e^(iθ) turns the plane. Every morning, so the story goes, his sons asked whether he
could multiply triples yet, and every morning he said he could only add and subtract them. On the walk he saw how to do
it with four numbers, not three, at the price of the order: in his new numbers ij is not ji. He cut the rule into the
stone of Broome Bridge.

Hamilton's quaternions are how computers turn things in three dimensions today. But the price he paid is the subject of
this essay. Turning in the plane is a kind of multiplication that does not care about order, and that one fact holds
together a great deal of what the earlier essays found. In space it fails, and when it fails several things that were
one thing in the plane come apart.

The read of these essays is taken mostly in the plane: one other party, across and up, the relation space from one to the
other. The fifth essay added a second party and found that most of what mattered survived. This essay asks the sharper
question. Of everything a read has in the plane, what is a fact about reads, and what is a fact about the plane?

*Demos: `plane-sphere.html` (the four parts as one curve in the plane and three on the sphere, walkers released at the
standpoint, and a book turned two ways); `thumb-sphere.html` (the sphere and the Cauchy from one pick, inverses in the thumb's ball); `central-reader.html` (step 5, a standpoint off the centre of a circle: its uniform turn lands unevenly, and the
landing, doubled less the uniform, is harmonic measure); `one-read.html` (the landing point ½e^(2iθ) and the Cayley
disc); `boost-sky.html` (a sky seen under a boost: the spherical Cauchy); `wedge.html` (step 7, position, then sweep);
`sphere-cube.html` (step 7, altitude and azimuth).*

---

## 1. One law, four parts

Start with what the plane gives. An observer stands somewhere off a line, at a foot m along it and a height γ above it.
Write that standpoint as one complex number, z = m + iγ. Turn uniformly and read where each direction meets the line,
and the readings are a Cauchy law with foot m and height γ (the third essay, section 6). In the plane this one law is
four different things at once.

**It is the uniform turn carried by a Möbius map.** A Möbius map of the line, x ↦ (ax + b)/(cx + d), moves the standpoint z
to (az + b)/(cz + d) and carries a Cauchy law to the Cauchy law of the new standpoint. Nothing else changes. Every change
of chart the observer can make, a new zero, a new H (a thumb of another size), the reciprocal, is such a map, and so the
family of Cauchy laws is closed under all of them. The third essay called this "once a Cauchy, always a Cauchy".

**It is harmonic measure.** Release a random walker at the standpoint and let it wander until it first touches the line.
Where it lands is a Cauchy law with the same foot and height. Mathematicians call this the harmonic measure of the line
from z, because it solves the problem of heat or voltage on the half-plane: hold the line at a temperature that varies
along it, and the temperature at z is the average of the line's temperatures over this law. So the law a read's turn
lays down is also the law of where a blind random path would end up. Nothing about the turn mentions walkers; it is a
coincidence, and the plane is where it happens.

**Its averages are the powers of one point.** Carry the line onto a circle, the bounded chart of the dual hemispherical vantage, with the Cayley
map W = (X − i)/(X + i). The standpoint z goes to a point w = (z − i)/(z + i) inside the circle, and the averages of the
law become the powers of w: the average of W is w, of W² is w², and so on. A law with no mean on the line has one on the
circle, and the mean is the standpoint itself, carried across. The second essay's Euler section said this in Euler's
notation: the Fourier transform of the Cauchy is e^(izt), the exponential of the standpoint. It is one residue, at the
one pole above the line, and that pole is the standpoint; at t = 0 the same residue is the total. Among the familiar
kernels only the Cauchy's transform is one pure phasor (essay 2 §9; the OPL run): a characterization that uniqueness of
the Fourier transform already gives, the reading of the pole as the standpoint ours.

**It is the landing, doubled less the uniform.** Put an observer inside a circle, off its centre, and let it turn uniformly. Its
directions land on the circle unevenly: bunched on the near side, spread on the far side. Call the landing density L.
Then 2L less the uniform density is exactly the circle's harmonic measure from the observer's place. So the landing of a uniform
turn, doubled less the uniform, gives the law of where a walker from the same place lands (a classical identity of the
disc).
This is the demo `central-reader.html`, step 5.

Four parts, one law. EUL, the run behind this essay, checked each of them in the plane to forty digits: the Fourier
transform to 6·10⁻⁴², the powers to 10⁻⁴¹, harmonic measure against the Möbius image of the uniform to 2·10⁻³⁹.

---

## 2. Why the plane can do this

The reason is old, and it is the reason Hamilton could not multiply triples.

In the plane, the maps that keep angles (the conformal maps) are exactly the complex functions with a derivative, and
there are endlessly many of them. Any such map carries harmonic functions to harmonic functions: the heat problem on one
region is solved by mapping it onto another whose answer is known. Riemann's mapping theorem says almost any region can
be mapped onto a disc this way. So in the plane, harmonic measure and conformal maps are tied together, and every
conformal map that sends a disc to itself is a Möbius map. The Möbius maps carry the turn's law; they also carry the
walker's law; so the two are carried together, and if they agree at one standpoint (the centre, where both are uniform)
they agree at every standpoint.

That is the whole argument, and every step of it uses a fact of the plane: that angle-keeping maps are plentiful, that
they keep harmonic functions harmonic, and that turning is multiplication by a complex number of size one.

In space all three fail. Liouville proved in 1850 that in three or more dimensions the only maps that keep angles are
the Möbius maps (turns, scalings, translations and inversions in spheres). There is no stock of other conformal maps.
And Laplace's equation is no longer kept by them: an inversion in a sphere carries a harmonic function to a harmonic
function only after it is multiplied by a power of the distance. So harmonic measure and the Möbius maps are no longer
tied. Each has its own law, and the two laws differ.

---

## 3. What the run found in space

On the sphere, put the axis through the standpoint and let t be the cosine of a direction's angle to it. Two laws now
stand where one stood in the plane.

**Harmonic measure** from a point at distance r from the centre, inside the unit ball, is

> P_H = (1 − r²) / (4π (1 + r² − 2rt)^(3/2)).

**The spherical Cauchy** at concentration ρ, the Möbius image of the uniform law (Kato and McCullagh, 2020), is

> P_M = (1 − ρ²)² / (4π (1 + ρ² − 2ρt)²).

In the plane the two powers are the same, 1 and 1; on the sphere they are 3/2 and 2. EUL measured what that costs.

The charts part too. On the circle, projecting from one of its points (the stereographic chart) carries the even turn to
the Cauchy. On the sphere the same chart carries the even sky to (1/π)·dA/(1 + |z|²)², which is not the plane's
two-dimensional Cauchy: a quarter of the sky lies within |z| ≤ 1/√3 against 1 − √3/2 = 0.134 for that Cauchy within the
same radius. The two-dimensional Cauchy, 1/(2π(1 + r²)^(3/2)), is the other chart, half the sky from its centre onto a
flat screen (essays 5 and 17). One chart serves both on the circle; on the sphere they are two. And no law on the sphere
is unchanged by every Möbius map: the even one is unchanged by turns, and the boosts carry it within the spherical
Cauchy's family.

**Harmonic measure keeps the powers.** Its averages of the Legendre polynomials are r, r², r³, … to 2·10⁻⁴⁴: one
number, raised. So its mean direction (the average of t) is r, the standpoint's own distance from the centre. The
standpoint is still the mean.

**The spherical Cauchy keeps the Möbius maps.** A boost of rapidity 0.7 carried the law at ρ = tanh(0.2) onto the law at
tanh(0.55) to 7·10⁻⁴¹: rapidities add, as the plane's would. But its averages are not powers of one number, and its mean
is not ρ. In closed form, with ρ = tanh(η/2),

> mean of t = coth η − η / sinh² η,

0.1331 at ρ = 0.1, 0.6320 at 0.5, 0.9727 at 0.9, every one above ρ. In the plane the mean would be ρ, algebraic in ρ. On
the sphere the rapidity η itself, a logarithm, appears.

**No harmonic measure is a spherical Cauchy.** For each ρ from 0.1 to 0.9, the run looked for the r whose harmonic
measure comes nearest. The least gap never fell below half a percent of the peak (0.0055 at ρ = 0.1, 0.067 at 0.8). And
a boost carries harmonic measure onto no harmonic measure at all: from r = 0.3, a boost of 0.5 lands at least 2% of the
peak from the nearest one.

**The doubled landing has no counterpart.** Inside a ball, a uniform turn from off the centre lands on the
sphere with density L = (1 − rt)/(4π(1 + r² − 2rt)^(3/2)). In the plane, 2L less the uniform was harmonic measure
exactly. In space no a·L + b/(4π), for any constants a and b, comes within 2.6% (at r = 0.3) or 5.8% (at r = 0.7) of it.
The best a is 1.52 or 1.66, not 2.

So in space there are three laws where the plane had one: the landing of a uniform turn from an off-centre point, the
landing of a walker, and the Möbius image of the uniform. In the plane they are tied by an identity and a coincidence.
In space each goes its own way.

---

## 4. Turns that do not take turns

The other thing that stops at the plane is composition, and it is the thing Hamilton ran into.

In the plane, a reading taken from one zero and a reading taken from the next combine by tangent addition,
(s₁ + s₂)/(1 − s₁s₂), which looks awkward and blows up when the two turns reach the vertical. Written as e^(iα)·e^(iβ) =
e^(i(α + β)), it is plain addition of angles (the second essay's Euler section). That works because turns of the plane
commute: a turn by α and then by β ends where β and then α ends.

Turns of space do not. Hold a book flat, turn it a quarter about the vertical and then a quarter about the line pointing
at you; then start again and do the two turns in the other order. The book ends in two different positions, 120° of turn apart. With no
fixed order there is no single angle to add, and no logarithm turns combining two turns of space into a sum. Frobenius
showed in 1878 that the only number systems with division in which multiplication does not care about order are the
real and the complex numbers. The quaternions keep division and give up the order; nothing keeps both past two
dimensions.

For a read with two other parties this has a plain meaning. The fifth essay's two sweeps, altitude (every way the thumb's party and the
mountain relate) and azimuth (every way it and a third party relate), are each the turn of a plane. Each on its own still composes by
adding angles, still has its corner at 45°, still lays a half-Cauchy over its sweep, home to horizon. What fails is putting them
together: a sweep in altitude then a sweep in azimuth is not the same motion as the two in the other order, and the wedge's
demo makes the point by its own design. `wedge.html` step 7 places the wedge first and sweeps second ("position, then
sweep"), because the other order would give another wedge. `euler.html`'s "in space" sets the two side by side: on the
logarithm's plane a turn and a scaling, in either order, land on one point; on the sphere a thing with a small frame on it,
turned a quarter about one thumb and a quarter about another, lands 120° away from the same two in the other order.

The leftover has a size. Carry a direction round a closed loop on a sphere, keeping it as straight as the surface allows,
and it comes back turned, by exactly the solid angle the loop encloses (Gauss and Bonnet). In the plane it comes back
unturned, whatever the loop: the plane's turns commute, and there is nothing left over. The quarter turns of the book are
that leftover in its largest form. For small turns it is the area itself: a turn α about one axis, β about another and
both back leaves a turn of about α·β about the third (1.741° for 10° and 10°, against α·β = 1.745°). Physics meets it as Berry's geometric phase (1984): a spin carried slowly round a loop
of field directions comes back with a phase of half the loop's solid angle, set by the directions visited and by nothing
else, not the field's strength, not the speed, not the size of the apparatus (the third essay, section 10). It is a
quantity of directions alone in the strict sense, heat and not paint, and it exists only because space, unlike the plane, does not let its turns be
taken in either order. Boosts have the same leftover with the opposite sign. A small loop of boosts along two axes leaves
a turn of the same size, ε²·sin φ, about the opposite axis: the Thomas–Wigner rotation, the area of the loop in the
hyperbolic space of velocities (curvature −1 where the sphere's is +1). It too is inferred from the sky's directions alone, as the turn of the map they fix
(the TWG run, exact); inferred, it is the map's coordinate and not a read, which is a matter of sorting, not of whether it can be measured. The two leftovers agree only to leading order. At the next order the loop of turns falls short by
ε²/12 of its size whatever the angle between the axes, while the loop of boosts runs over by (1/3 + cos φ/4)·ε², which
depends on the angle (TWG run 3, the coefficients predicted before the run). The sphere and the space of velocities share
the first term of their curvature's signature and part after it.

None of these leftovers needs π to be stated. Build each loop from rational half-slopes (a turn by its half-slope t, so its
cosine and sine are (1 − t²)/(1 + t²) and 2t/(1 + t²); a boost by its half-rapidity a, so β = 2a/(1 + a²)) along axes with
rational components, and compute the loop's own map in fractions: the leftover's half-slope squared comes out a fraction,
and equal to its law, in every case tried (two turns about axes 2/3 apart by their cosine, half-slopes 2 and ¾: the
leftover's cos(Θ/2) = 17/25; two boosts of half-rapidity 1/5 and 2/3 at cos φ = 2/3: tan²(Θ/2) = 20/2401). The angle in the
classical statement is a name for that half-slope (the HLX run, exact; the rational forms of rotations and boosts are
classical). What the plane lacks and space has is the leftover, not a transcendental number: a loop that does not close
closes its own accounts in fractions.
 This holds on a textbook's list too: there the rapidity, the Doppler factor and
aberration, laws among directions, are notation (NTX).

The loop that leaves this turn is a loop of two turns. A loop of a turn and the thumb scaled, the first test's own
motion, comes home with nothing left in space as in the plane, because scaling by one factor commutes with every turn; a
scaling in two unequal lengths, a stretch, leaves a squeeze instead of a turn, and the squeeze grows with each loop (the BRL run, exact; the
eighteenth essay, section 9).

**Gauss–Bonnet, from no standpoint and from one.** The theorem behind the leftover is usually stated whole: the
curvature added up over a region equals what its boundary falls short of being straight, so a spherical triangle's angles
add to π plus its area over the radius squared (Girard 1629, then Gauss and Bonnet), and over a closed surface the total
is 2π times its Euler characteristic, 4π for the sphere. That statement holds the region at once, from no standpoint: it
is the dual hemispherical vantage's, and its total a completion. From one standpoint the same fact is
smaller. Each turn along the loop is read where it is taken, two directions and no size; the turns are composed in order
by the slope rule (s + a)/(1 − sa), whose 1 − sa is where the curvature sits; and the question is only whether the loop
comes home. Taken in fractions it does not need π to answer (the HLX run above): the angle sum's π is a name. What is left
over belongs to no one turn and no one frame along the way, and though it is unmoved when the whole world is scaled, it is
the loop's size against the world's radius of curvature, which no direction gives; a read meets it, a size sets it, and
the plane, with no such radius, leaves nothing. With observers in place of a carried direction, the thirtieth essay
(section 11) has the same leftover kept by every exchange of turns (the TLP and MNY runs). On a surface made of flat
triangles the same holds at every corner (RGH, R1533): each triangle's corner is a half-slope, Area/(s(s − c)), an exact
fraction when the sides and the area are whole; the corners round a vertex multiplied as 1 + i·t give the deficit as a
pair and a count of quarter turns, and over a closed surface the product is a positive number after 2χ quarter turns,
Gauss–Bonnet as a count and a sign with no π (a 13–14–15 disphenoid, a square double pyramid). In space the same
holds on an edge, one root a hinge, the edge's own length (RG3, R1534).

---

## 5. What survives in space

It would be wrong to read this as "the plane's read does not extend". Most of what the earlier essays found is not a
plane coincidence at all. Sorting it is the point of this essay.

**The split survives.** A point of space is still an amount times a direction, r·u, with u a unit vector. Scaling the
world still moves the amount and not the direction. The first test of the series, scale the world, asks the same
question in any number of dimensions: which part moved. The logarithm ln r survives as the real part of the
logarithm's plane; only its imaginary part, which in the plane was one angle that added, becomes a direction on a
sphere that does not.

**The corners survive.** Each pair of parties has its corner, where the two shares are equal, and the reciprocal that swaps
them leaves it in place: a mirror plane in place of a mirror line. The corner in distance, d = H, one thumb away, is a
mirror in the logarithm of distance whatever the number of directions. The fifth essay's results, every pair at its corner
and the near field in all readings a third (1/(n + 1) with n other parties), are statements about uniform directions from
home. At home, at the centre of the directions, all three of space's laws are the same law: the uniform one. Nothing in the
fifth essay assumed a standpoint off the centre, so nothing there depends on the plane. The split and the corners need
only the exchange of two shares, never two turns taken in order, which is why they survive what the turns lose.

**The Cauchy wedge survives.** The two-dimensional Cauchy of the wedge's readings, (v/h, v₂/h), is the uniform law on the
octant seen through a flat screen: the dual hemispherical vantage's description of the read's heat map (classical
geometry's view from no standpoint, here for comparison), cut to a quarter of its screen. It is
the image of the uniform directions, with no standpoint moved. It holds in every dimension, and the fifth essay's numbers
stand.

**What depends on the plane** is everything that moves the standpoint off the centre:
- that the mean, in the bounded chart, is the standpoint (in space it is for harmonic measure, not for the Möbius law);
- that the uniform turn's law and the walker's law agree (in space they do not);
- that the landing, doubled less the uniform, is either of them (in space it is neither);
- that turns compose by adding (in space only within one sweep).

The boundary decides it, not the dimension alone. From a height above a *flat* wall, in any number of dimensions, the
uniform turn and the walker land alike: the hemisphere's landing is the half-space's Poisson kernel in three, four and
five dimensions alike, checked at thirty digits. What breaks the agreement is a boundary that curves back round the
standpoint. Inside a ball, from halfway out, the share landing within 45° of straight ahead is 0.482 for the walker and
0.359 for the straight turn. The Cauchy has other routes besides these two: a pole off the line, a sum, a Möbius map. All
reach the same measure on a flat boundary, and only what their height tracks tells them apart (`plans/cauchy-routes.md`).

**The sphere and the Cauchy, from one pick** (SPN R1508–R1510; SCI). Take a point and pick another one thumb along the
look. That pick fixes two surfaces with nothing else chosen: the one sphere through both points round about the look (its
diameter the thumb) and the one plane through the pick square to the look, where the read's two-dimensional Cauchy lies.
Inversion in the ball of one thumb about the point carries either onto the other: the pick stays, the point and the
horizon trade places, and on every ray the two distances multiply to one thumb squared. In one sweep the sphere's point is
1/conj of the line's, σ = 1/conj(1 + is), and the even turn lands evenly round the sphere's circle: there sphere and
Cauchy are one measure in two charts. In space the points still invert exactly (σ = 1/q̄), but the measure does not
follow: the read's law is the sphere's even law times √(1 + s²)/2. That factor is this essay's subject seen once more:
what the plane gives whole, space keeps for points and loses for the measure. The thumb's corner, s = 1, is the sphere's
equator and the plane's one-thumb circle; the sphere swaps s and 1/s by a mirror, the plane by r ↔ 1/r. The pieces are
classical (inversion, Riemann's sphere); that one pick from a standpoint sets both is the reading.

Which vantage holds which (SPN R1511): the Cauchy is the single hemispherical vantage's, open to a horizon it never
reaches. The sphere held whole, closed and even, is the dual hemispherical vantage's synthesis. The sphere *about* the
standpoint, every direction front and back, belongs there outright: no read holds its back half. The sphere *through* the
standpoint is different: one read reaches all of it, each direction in front landing once, as the Cauchy's inversion. What
the read lacks there is the closing (the horizon coming back to the standpoint) and an even measure (the √(1 + s²)/2).

There is a third sphere, between those two: the thumb's sphere about the standpoint, the thumb on every direction, inferred with π (R1512, R1513).
It does carry the measure. Its even area, projected from the standpoint onto the screen, is the read's Cauchy exactly; its
equation divided by x² is the read's law. So of the two spheres that touch the screen at the pick, the thumb's is the one
that matches the Cauchy measure for measure; the one through the standpoint matches it point for point.

What a read can find of a sphere without inferring it whole is its bend, and the count of reads says how much (R1514). One
read gives a direction, two give a distance (parallax), three give a curvature: three reads in a loop, each carried to the
next, come back turned by the triangle's excess, its half-slope a fraction (Van Oosterom–Strackee's), exactly the plane's
missing leftover seen in section 4. Curvature is local and needs no π; added up over the whole it is 4π, and that total is
the sphere inferred. (*Reads and Writes* §8, "One pick, three surfaces, and where π enters".)

**The chord in space** (OCT run 1). One more thing the plane does that space does not: on the line the chord, h + v = 1,
carries the even weight with no root, dh/(h² + v²). Its counterpart in space, the triangle h + v + v₂ = 1, carries it as
dh dv/(h² + v² + v₂²)^(3/2), with a root, and so does the sum in every odd number of dimensions; in every even number the
root goes. What survives in space is the half-slope chart, 4 dt₁ dt₂/(1 + t²)², rational, the hemisphere a disk and its
rim the median, on which the octant's total is a rational 1 times the line's. Computed to the last digit a float holds,
that total took 12 to 13 points a side on the root-free charts, 23 on the triangle, and 7 in the sphere's own angles,
which call a sine at every point: in space the read's road saves calls and the angles save points.

---

## 6. Which law a statement means

This gives the corpus a rule. A statement about a read's standpoint in three dimensions has to say which law it
means.

The boosted sky is the clearest case. A uniform sky seen by an observer moving through it is the spherical Cauchy,
with ρ = tanh(η/2) (the seventh essay, section 7). In the plane the same law would also be harmonic measure and would
have mean ρ. On the sphere it is the Möbius law alone: its directions bunch toward the way of travel by a law that the
observer's boosts carry, but its mean cosine is coth η − η/sinh² η, not ρ, and no random walker from any point lands
that way. The sky is a Möbius fact, not a heat fact.

An observer standing off the centre of a room, turning evenly, is the other case. Its directions land on the walls by the
landing law L, the plain geometry of a turn from a point. That is neither the Möbius law nor harmonic measure. In the
plane it would have been half of each, plus the uniform; in space it is its own law.

And a walker, or heat, or anything that diffuses from a point, lands by harmonic measure, and keeps the property that
the plane's Cauchy had of having the standpoint for its mean.

None of these is new mathematics. The three-dimensional Poisson kernel is classical, its Legendre series is the
generating function of the polynomials, Kato and McCullagh set out the spherical Cauchy's family, and Liouville's
theorem is a hundred and seventy-five years old. What the corpus did not have, until the audit that went with this
essay, was a check that each of its own three-dimensional claims means the right one. Every claim about harmonic
measure in the corpus turned out to be in the plane; every three-dimensional claim about the Cauchy was either made
from the centre, where the laws agree, or about the boosted sky, where the Möbius law is the right one. None was wrong.

**In physics.** A moving sky has this essay's two orders with curvature −1 for +1. Two boosts along different axes,
joined, leave the Thomas–Wigner rotation, the velocity triangle's area, fixed by three stars' directions before and after and
absent from any single boost. A small loop of boosts leaves ε²·sin φ, the same leftover as the loop of turns about the
opposite axis; at the next order they part, the turn loop's correction −ε²/12 at every angle, the boost loop's (1/3 +
cos φ/4)·ε², depending on it. Berry's geometric phase is a loop on the sphere of states coming home turned by half its
solid angle, the half because a state's point sits at twice its angle (*Reads and Writes in Physics*
(`../reads-and-writes-physics.md`), §5.3, §8.4).

---

## 7. What it comes to

In the plane, the read's Cauchy wears four hats: the uniform turn under every change of chart, where a walker
lands, the law whose averages are the powers of the standpoint, and the landing doubled less the uniform. It wears them
because the plane has endless angle-keeping maps, because those maps keep heat as heat, and because turning is
multiplication that does not care about order. Euler's formula, z = r·e^(iθ), is the notation of all three, the
notation of the dual hemispherical vantage for the read's turn (the second essay).

In space the hats come off. Liouville leaves only the Möbius maps; the heat problem stops being kept by them; turns
stop commuting. Harmonic measure keeps the powers and the mean. The spherical Cauchy keeps the Möbius maps and the
boosted sky. The doubled landing is neither, and sweeps in altitude and azimuth compose only in order.

What does not come off is what the series has built on: the split of a point into a direction and an amount, the test
that asks which of them moved, each pair's corner, the corner in distance, and the uniform law from home, with the
fifth essay's thirds. Those are facts about a standpoint and its directions, and they hold in any number of
dimensions. The coincidences are facts about the plane.

So the plane is special, but not in the way that would undo anything. It is special because in it one law does four
jobs. A read in space is the same read; a statement about it only has to say which job it means.

---

## Sources

- Kakutani, S. (1944). Two-dimensional Brownian motion and harmonic functions. *Proceedings of the Imperial Academy
  Tokyo* 20(10), 706–714. (Where a walker lands is harmonic measure.)
- McCullagh, P. (1996). Möbius transformation and Cauchy parameter estimation. *The Annals of Statistics* 24, 787–808.
  (The Cauchy's standpoint carried by Möbius maps; on the circle, its moments the powers of one point.)
- Kato, S. and McCullagh, P. (2020). Some properties of a Cauchy family on the sphere derived from the Möbius
  transformations. *Bernoulli* 26(4), 3224–3248. (The spherical Cauchy.)
- Doyle, P. G. and Snell, J. L. (1984). *Random Walks and Electric Networks*. Carus Mathematical Monographs 22.
  Mathematical Association of America, Washington.
- Thomas, L. H. (1926). The motion of the spinning electron. *Nature* 117, 514.
- Wigner, E. (1939). On unitary representations of the inhomogeneous Lorentz group. *Annals of Mathematics* 40(1),
  149–204.

Named as history in the text and not cited in *Observation from Somewhere*: Hamilton's quaternions (1843), Liouville's
theorem on conformal maps in space (1850), Frobenius's theorem on division algebras (1878), Riemann's mapping theorem.

The computations are in `../../plans/eul-plan.md` and `../../runs/eul/eul.py` (run 1, forty digits). The geometry is in
*Observation from Somewhere* (archived since 30 October and kept for its proofs; the current account is *Reads and Writes*, rewritten 10 November on R788 with read and write): Appendix A, "Polar form and the complex logarithm" (the notation, its limit in three
dimensions, the four parts and how they split) and "Cauchy's functional equation, twice"; Proposition 5(e) and "More
parties" for the wedge; §11 for the boosted sky.

*Note, 20 December 2026 (R1701, R1702; Tom: "nothing picks a point, they are just facing and their capacity forces a
selected point.", then "it's still unclear the order, it all seems to come to together as a package", then "update the
papers and essays"): where this essay takes a point and picks another, read it as the outcome, never an act. Nothing
picks: a thing faces, which gives the relation space its orientation, and the read's finite capacity forces a selected
point, since K slots need edges and the first is the corner; which slot is kept is the play's. The thumb is the
gap from the pivot to that point, and the read's unit (R1757, R1822). The capacity, the thumb and the density map come as one package, each implying
the others, none first; the cycle repeating makes the map the Cauchy, still a premise (R1686). No number changes
(R1698); *Reads and Writes* §3 has the account.*