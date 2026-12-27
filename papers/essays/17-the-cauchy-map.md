# The Cauchy map: heat given, paint met

*The seventeenth of a series of essays on what can be known from where one stands. Draft, 5 November 2026. It gathers the
rulings of 5 November (R700–R707) on the read as a hemisphere, the Cauchy as a heat map, near and far as an overlay, and
addresses as a word for counts, and follows* Reads and Writes *§3, "Where the heat comes
from".*

Take any photograph with a wide lens and look at its corners. They are darker than the middle, even of a white wall evenly
lit. Photographers call it natural vignetting and give it a law: the light falls off as the fourth power of the cosine of
the angle off the lens's axis. At 30° off the axis the corner gets 0.56 of the middle's light; at 45°, a quarter, two stops.
No lens maker put it there and none can take it out entirely. It is geometry.

Three of those four cosines are the subject of this essay. They are not about light at all. They are about how the
directions from one point spread over a flat surface held in front of it, and they are there before a single photon
arrives. A camera's sensor is a flat screen; the directions it collects are spread evenly over the half of the sky in
front of it; and directions spread evenly by angle land on a flat screen crowded at the middle and thinning toward the
edge, as cos³ of the angle off the middle. The fourth cosine is the light's own: the aperture seen at a slant. Take the
light away and the three remain, a map of where the looking is.

That map is the Cauchy. This essay is about reading it as a map.

The order: the map (§1), where it comes from (§2), what it is not (§3), the same map as a random walk (§4), stepping back
(§5), moving the map (§6), the second map, in distance (§7), a middle and no centre of mass (§8), addresses as a
word for counts (§9), who saw which piece (§10), and what it changes (§11).

## 1. A map of where the looking is

Stand anywhere and look. Everything in front of you, out to the edge of what you can see, is a hemisphere of directions:
straight ahead in its middle, the horizon of the look its rim on every side. Nothing about that hemisphere favours
one direction over another. The turn that carries the look from one direction to the next treats them all alike; measured
by itself it is uniform (essay 2).

Now hold a sheet of glass one thumb in front of you, square to the look, and mark where each direction crosses it. A
direction crosses it r thumbs from the middle, r its slope off the look (the DHV's tan α, α the angle off the look). The directions that were even on the hemisphere are
not even on the glass. Near the middle they crowd; out toward the edge of the glass they thin, and the rim of the
hemisphere never lands on the glass at all, however large it is.

Count them in a small patch of the glass and you have a number per patch: how much of the looking passes through there.
Lay those numbers over the glass and you have a heat map. It is hottest where the look points, cools steadily off it, and
reaches nothing at the rim: 0.35 of the peak one thumb off the middle, ⅛ at √3 thumbs, half the hemisphere inside
√3 thumbs (the DHV's 45° and 60°). That heat map is the two-dimensional Cauchy,

  1/(2π(1 + r²)^(3/2)) per unit of glass,

falling, in the dual hemispherical vantage's angle α off the look, as cos³α. (The dual hemispherical vantage, DHV for
short, is classical geometry's view from no standpoint; it is set beside the read for comparison.)

That is the map on the flat screen. Drawn on another chart the same looking makes another curve: the stereographic
chart of the whole sky gives (1/π)/(1 + |z|²)², which is not this one. The cos³ belongs to the screen square to the look.
That screen, put through the thing looked at one thumb out, has a partner: inverted in the ball of one thumb about the
eye it becomes the sphere whose diameter is the eye to that thing. Every point of the screen lands on the sphere (a
distance d on one ray, one thumb squared over d on the other), the thing looked at stays put, and the horizon comes back
to the eye. The screen is all far field and the sphere all near; one pick sets both (SPN R1510). The heat does not carry
over whole: per unit of the sphere's area it is the even law times √(1 + s²)/2 (essay 13 §5). The look reaches every
point of that sphere; it is held closed and even only by the dual hemispherical vantage (SPN R1511). The map stays the
single vantage's: open, its horizon never reached. The sphere that gives this map whole is a third one, the thumb's
sphere about the eye: projected from the eye onto the screen, its even area is the map exactly (SPN R1512; essay 2 §9).
But the map does not need that sphere: it comes with the pick. The sphere is inferred, and the inference takes π, the
same π that turns the map's heat into a probability (R1513; *Reads and Writes* §8, "One pick, three surfaces").

In the plane, with one thumb instead of two crossed, the same construction gives the familiar Cauchy, (2/π)/(1 + s²) per
unit of the reading s = v/h (falling as cos²θ, in the DHV's angle).

Three things are worth saying about this map at once.

It is continuous. There is no grain in it, no smallest cell, nothing counted. It is a weight over the readings, defined
at every reading.

It is given. Nothing has arrived yet. The map is the same in a desert and a cathedral, in fog and in sunlight, near a wall
or under the open sky. It belongs to the standpoint and the turn, not to the world (*Reads and Writes* §4, "Heat and
paint").

It moves with the look. Turn and the map turns with you: whatever you look at sits at its hottest point. A read's
fidelity is greatest wherever the look points, because the map is centred wherever the look points (R624).

What arrives along each direction is something else: the colour, the light, the paint. The world decides it, and it
changes when the world changes. The paint lands on the map; it does not move it. In a line: *the heat is given; the paint
is met.*

## 2. Where the heat comes from

The derivation is short and classical, and it is worth having in front of you, because everything else rests on it.

Start with the measure that treats every direction alike: uniform by angle in the plane, uniform by solid angle in space.
That is the turn's own measure, the one the hand sweeps with no clock and no ruler (essays 2 and 14). It has no heat: on
the hemisphere, by angle, every direction weighs the same.

The heat appears when the directions are read in a coordinate. The derivation belongs to the dual hemispherical vantage, in angles. In the plane, a
direction θ off home reads s = v/h = tan θ, and

  dθ = ds/(1 + s²) = cos²θ · ds.

So an even spread of θ, read in s, has weight proportional to 1/(1 + s²): over a quarter turn, (2/π)/(1 + s²), the
half-Cauchy, its median at the corner s = 1, its quartiles at √2 − 1 and √2 + 1.

In space, a small patch dA of the glass at r = tan α subtends a solid angle

  dΩ = cos³α · dA,

one cosine because the patch is tilted to the ray, two because it is sec α away and solid angle falls with distance
squared. So an even spread over the hemisphere, (1/2π) per unit of solid angle, read on the glass, has weight
(1/2π)·cos³α = 1/(2π(1 + r²)^(3/2)). With n thumbs square to the look, the same count gives cos^(n+1): one cosine more for
each thumb. What a read holds is the result, rational in its reading and with no angle in it: 1/(1 + s²) in the plane,
1/(2π(1 + r²)^(3/2)) on the glass.

The photographer's cos⁴ is this cos³ and one more for the aperture, which a ray reaching the corner of the frame sees
foreshortened. The three geometric cosines would be there for a pinhole with no light at all; they are where the looking
is.

A menu bar shows how little the heat asks for. The games page's bottom bar holds a game's tools on a ring that spins:
each tool at an equal turn, `angle + i·π/N`, put on the bar at `tan` of its turn. Nobody wrote a Cauchy there: no
density, no 1/(1 + s²), no γ; the code calls it a fisheye. Yet that is the derivation above, run: equal turns read in
s, so the share of the tools per unit of the bar is 1/(1 + s²), most at the middle, thinning to the ends, with no mean.
It is the lighthouse in a menu, the bar its shore. Cauchy without Cauchy: the heat came with the turn, given, not
computed, which is also why it is so easily taken for a design choice. (The bar's code is the dual vantage's, written in
angles and π, a ring that closes; essay 27 §5. R1265.)

The map is the read (R1540, R1541). Not one value on it, which is what an angle or an arctangent makes of it, but all
of it at once: a frame whose layout is the heat and whose slots the paint fills together, at one moment, from one
standpoint. How the heat looks depends on what it is counted per: per unit of slope it is highest at home, per unit of
ratio (ln s) it is hv, highest at the corner. What lands together was written at different times; the read is
synchronous in what arrives, not in the world's events.

## 3. What it is not

There is an easy way to get this backward, and it is worth getting it wrong once on purpose.

Suppose the world in front of you is a wall of tiles, evenly spaced: a Cartesian grid, the grid of the dual hemispherical vantage
(DHV), so many tiles a metre. Is the Cauchy the way that grid looks from where you stand?

No. Tiles on a wall d away sit at y = d·s, so in the reading s they are spaced evenly; on the glass they are flat. Counted
per direction they are not flat: they crowd toward the horizon, as 1 + s² in the plane and (1 + r²)^(3/2) on a wall in
space, because a small turn near the horizon sweeps across many tiles. Nothing about the tiles is hottest along the look.

The Cauchy is the other way round: the even turn laid on that flat grid,

  1/(1 + s²) per unit of s,  (1 + r²)^(−3/2) per unit of wall

(the DHV's dθ/ds and dΩ/dA = cos³α), the turn per unit of the DHV's grid. It is a rate, the *per* of essay 14: how much of the looking per tile. The tiles
are the DHV's; the turn is the read's; the Cauchy is how one sits on the other. It belongs neither to the wall alone
nor to the eye alone: it is the rate at which a turn consumes the world. It is not the layout of the world.

## 4. The same map, from a walker

Here is a second way to the same map, from somewhere that seems to have nothing to do with looking.

Stand at your point, d from a straight wall, and let a random walker start from where you stand: a step in a random
direction, then another, then another, in the plane. Sooner or later it hits the wall. Where? The landings pile up near the
foot of the perpendicular and thin out along the wall, and their law is

  (1/π) · d/(d² + y²),

the Cauchy again, with its scale the distance d. This is harmonic measure: the law of where a walker from a point first
meets a boundary (Kakutani 1944; Doyle and Snell 1984). It is also the Poisson kernel of the half-plane, the weight with
which a steady temperature on the wall is felt at your point.

That the walker and the look give the same map is not a coincidence, and it is not special to the plane. On a flat wall in
any number of dimensions, the half-space's Poisson kernel is

  Γ(n/2)/π^(n/2) · d/|x|^n,

and the even hemisphere carried onto the wall is (2/|S^(n−1)|) · d/|x|^n. The two constants are equal for every n; checked
for n = 2 to 5. In space it is (1/2π) · d/(d² + r²)^(3/2): the glass's heat of §2. In the language of measure theory, the Cauchy
is the Radon–Nikodym derivative of the turn's measure, carried onto the wall by the projection from home, against the
wall's own measure.

Two cautions keep this honest.

The walker's map is Laplace's: a steady state, with no time in it. It is not the heat equation, whose kernel is the
Gaussian, e^(−tk²) in frequency; mixing them up would bring the Gaussian back where it does not belong. The Gaussian
too keeps every frequency, its transform never zero; what differs is that it damps the fine ones by k² where the Cauchy
damps by |k|, and that it has a variance where the Cauchy has only a scale. The kernel that loses frequencies outright is
the floor's box blur, whose transform has zeros. The "heat" of the
heat map is a weight over the readings, not diffusion in time.

And on a sphere the two part. Seen from inside a ball, the walker's landings and the turn's directions carried through a
boost are different laws; in the run behind essay 13 the boosted sky never came within half a percent of the peak of any harmonic measure, and
at ρ = ½ the nearest was 3.84% off. The plane is special, and a
flat wall is the plane's gift in every dimension: there the look and the walk agree.

The look and the walk are two of several ways in. The map is the harmonic measure of the wall seen from a point off it,
and that point can be put there in different ways:
- a standpoint, with a uniform turn;
- a starting place, with a random walk;
- a pole a height off the line, as in a resonance whose response squared is this kernel, its transform that one pole's
  e^(izt), turned by the foot and damped by the height (essay 2 §9);
- a sum of such maps, whose points add.

All land on the same law, checked side by side at thirty digits (`plans/cauchy-routes.md`). They are told apart only by
what the height tracks, a distance or a decay rate or a sum, and by the wall's shape. Curve the wall into a ball, and from
halfway out to the rim the share landing within the corner of straight ahead (slope 1 off it) is 0.482 for the walker and 0.359 for the straight
turn. So the map is not the turn's alone. The turn is the read's way of seeing it, the one that makes the heat over its
directions.

## 5. Stepping back

What happens to the map as you step back from the wall?

Its scale grows with your distance: at d the Cauchy has half-width d. And stepping back composes. If the wall is seen
from d₁ and that view is seen again from d₂ further back, the result is the view from d₁ + d₂. In frequency each view
multiplies by e^(−d|k|), and the exponents add:

  e^(−d₁|k|) · e^(−d₂|k|) = e^(−(d₁ + d₂)|k|).

This is the Poisson semigroup, and it is the cleanest level of detail there is. Each factor is the one pole of essay 2 §9
read at its standpoint, e^(izk) with z = id: stepping back is moving the pole up, and the heights add because the phasors
multiply. Among the familiar kernels this is the Cauchy's alone. A Gaussian blur also keeps every pattern, but its
transform is no single phasor and it has no point off the wall to read from; two poles beat; a pole of higher order
multiplies the phasor by a polynomial (the OPL run, exact). Every pattern on the wall survives the
step back, damped and never destroyed: the fine ones fade first, the broad ones last, and none is ever zero (*Reads and
Writes* §4, "The payload is not lost"). A floor, a box blur, cuts some patterns to zero and they are gone; the Cauchy only
dims them.

It is also why a sum of Cauchys is a Cauchy: a relay of standpoints, each one height above the last, lands as one turn from
the total height (the SUM run). The heights add, and the map stays a map of directions. Nothing has to be reconciled,
because a heat map has no boundary: combining shapes means working out where their edges meet, combining heat maps means
adding heat. Two maps laid over each other add too, but their sum is a heat map and not one
Cauchy, with two peaks where the centres are more than 1.155 widths apart.

A wall need not be smooth either. If it is a row of posts one apart, the map laid over them sums exactly to the wrapped
Cauchy, sinh(2πd)/(cosh(2πd) − cos(2πy)), and the posts are left as a ripple of about 2e^(−2πd): from one post-spacing
back it is four parts in a thousand, from eight, three in 10²². Stepping back does not only dim the fine patterns; once
the ripple is too small to be told, the posts pass for a continuum (CDW, Poisson summation; essay 33 §16 carries it to a
row of rods). However many maps are stacked, each stepped back from the last, they are one map from the summed distance,
a magnification between them dividing what comes after it (CDW run 3, essay 33 §16).

And it is how the epicycles of essay 4 and the demo `epicycles.html` blur: seen from a height γ, circle k of an outline
shrinks by e^(−γ|k|), and no circle moves.

## 6. Moving the map

Move the standpoint and the map moves with it, as a family. A change of standpoint, or of the chart a reading is written
in, is a real Möbius map of the reading, and the Cauchy is carried into another Cauchy: its centre the foot of the new
standpoint, its width the new height, together the point m + iγ (McCullagh 1996). The map does not break; it slides and
stretches, and the new map is again a map of where some standpoint is looking.

**Two rotations.** A turn is not one motion for both vantages (Tom, R1595: "Seems to me dhv and shv have different definitions of rotation.  In shv, rotation is shifting off the density map."). For the dual hemispherical vantage a
rotation adds an angle, θ ↦ θ + a, a shift of the even measure along itself, and it needs V declared equal to H. For a
single vantage there is no angle: a turn is tangent addition, s ↦ (s + a)/(1 − s·a), a real Möbius map, and it leaves
the even map where it is. The map centred at home with width one thumb is the point i, and (i + a)/(1 − i·a) = i for
every a: a turn does not show on the stage, and what it moves is the paint across the map. A pick's sweep away from
home is carried as its point, centre and width together: a turn of a = 1 takes 1 + i to −1 + 2i, the map centred at 1
with width 1 to one centred at −1 with width 2. A plain shift, s ↦ s + c, is the other motion. It keeps the width and
moves only the centre, and on a line one thumb off it is the standpoint moved along the line, not turned: a new pivot,
parallax. So the map slides when the standpoint moves, as above, and stays put when it turns.

**Following a gradient.** A gradient is a rate a single vantage has exactly (Tom, R1597: "The first thing that comes to mind under this new framing is gradients."). The stage's
gradient is every standpoint's, the same map's slope; what tells one standpoint's map from another's is the paint's
gradient, and paint spread evenly has none. To find a source by its gradient is to step toward it, and a step is the
second motion above: the standpoint moved, parallax, a write. So finding is a reading, a step, a reading; the turn
alone, which leaves the map where it is, finds nothing.

Special relativity does this to the sky. An observer moving at speed sees every star's direction crowd forward,
aberration, a Möbius map of the directions; no law on the sky stays unchanged by a boost, and a sky even in its own frame becomes the spherical Cauchy, its heat
proportional to D², D the Doppler factor (Kato and McCullagh 2020). The familiar D⁴ brightening ahead is that D² of heat,
the directions crowding, times D² of payload, each photon's energy and rate. The heat moves; the paint is reweighted;
they multiply.

What breaks the family is an amount entering: an edge (the map cut off at a finite wall), a square, a sum of amounts. The
map's tails go last: they are the horizon, and only an edge or a power takes them.

**Whole maps meeting whole maps.** The map is not a path through the directions, home to the horizon; it is every
direction's heat at once. So what meets is whole maps, not points moved one at a time, and the mathematics already works
that way. A change of standpoint, above, carries one whole map into another. Composing two turns by tangent addition
does the same. And two quantities each spread by a Cauchy add to one spread by a Cauchy whose widths add, γ₁ + γ₂: two
whole maps make one whole map, told by two numbers, with nothing solved point by point. An equation is the dual
hemispherical vantage's statement of the same meeting once V is declared equal to H; it is not replaced. This is a way
to think about the universe, not new physics. Where it meets measurement is a spectral line: its shape is a Lorentzian,
a Cauchy, and a line widened by two Lorentzian causes, its natural width and collisions in the gas, should combine as
whole maps, the widths adding, while the Doppler spread, a Gaussian, does not and gives a Voigt profile. That is a test
proposed, to be planned with its predictions first; it has not been run.

## 7. The second map, in distance

The Cauchy map has a middle, the look, and no near or far. No length enters it. Near and far are a second map laid over
the first, and it takes one length, H, the thumb held out (*Reads and Writes* §5, §8).

Along every direction, the thumb marks one distance: the thing it is pointed at, one thumb's worth out. Nearer than that
is the near field, held in proportion; past it is the far field, read in ratios, a thing one in two, one in four, one in
eight. Read by ratio, per unit of ln(d/H), the weight of the distances is

  (1/π) · sech(ln(d/H)),

hottest at one thumb and cooling alike both ways: 0.8 of the peak at one in two and at two thumbs, 0.47 at one in four
and four, 0.25 at one in eight and eight. It never reaches zero, and it is the same law as the first map, the half-Cauchy,
read along distance instead of across directions.

Both bells are counts per unit of something, and change with it. Counted per direction the first map is flat; it is
1/(1 + s²) only per unit of the reading. Per unit of the thumb's lay (the share of the heat below d/H; the DHV's
(2/π)·arctan(d/H)), the second is flat too; it is sech only per
unit of ln(d/H). A representation that wraps the plane onto a sphere with one thumb on its equator shows why: the lay is the
latitude drawn evenly, sech(ln(d/H)) is the cosine of the latitude, and the logarithm is Mercator's chart of the same
sphere, which stretches it (`euler.html`). No chart gives the heat of itself; the lay drawn square, turn against lay, is
where the read is flat both ways, and the product below is a choice of counts, the one that puts the hot spot on the thing
looked at.

Multiply the two maps and the result is hottest at one point: on the look, one thumb out, the thing looked at. They meet
there only because the look points at it. Look at something else and both go with it.

That is why an observer should put what it looks at on the corner (R701). The corner is where its reading is finest relative
to its place, and the thing there is at parallax's corner too: a step of two thumbs places it with the least error,
ε·cosh(ln k) at its least, ε (essay 6). Whether observers do this is a question about observers. That they should is a
question about the map.

## 8. A middle and no centre of mass

A heat map has a hottest point. The Cauchy map has a middle, too: half its weight inside √3 thumbs of the look on the
hemisphere, half inside the corner s = 1 in the plane. These are medians, and they are the same however the readings are
written down, because a median commutes with every increasing change of chart.

What the map does not have is a centre of mass along the reading. Average the readings v/h over the sweep and the
average climbs without end, (2/π)·ln 10 for every tenfold further the readings run. This is usually told as a defect of
the Cauchy. Read as a map of directions it is what such a map should do: a direction has no length to add (essay 3). The
average belongs to the chart that took a direction for an amount; the map never had one.

The map hardly needs π either. Its heat at each slope, 1/(1 + s²), is rational; so is the ratio of the heat at any two
directions; and the corner is the middle because the heat below it equals the heat above. π enters at one place, the
constant 2/π that closes the heat to a total of 1, and that total is the completed sum: a count has shares,
k of K equal turns, and the fractions of Gregory's and Leibniz's series, 1 − 1/3 + 1/5 − … for the half below the
corner, never its limit π/4 (essay 2 §9).

The bell sits beside the map as its opposite. A Gaussian is a law of amounts, and says nothing about facing: it is entirely a distribution of
the dual hemispherical vantage (DHV). Its exact facts are sums: counted,
it is the binomial, counts of tosses, with the mean and the variance exact, where the map's exact facts are
its middle and its equal halves. In polar form the bell is a turn times a length; its π is all in the turn, the circle
whole, and its e all in the length. Divide two such amounts and the length goes, taking the e with it; what is left is
the turn, and that is the map.

The paint does. Light adds; colours average; the payload has every mean it ought to have. *What arrives can be averaged;
where it arrives cannot.*

Aim the look at a shape and the map is centred on the shape, but only because it was aimed there: the Cauchy is the
even turn about the look, and its middle is the corner, set by where one stands and where one looks, never by the
thing. The shape's own centre of gravity is another kind of middle, a mean, and so it belongs to the paint. Seen from
the unit sphere out to the thing, the shape is a density laid over the unchanged map (*Reads and Writes* §1): flat at
the sphere, the outline returned by the logarithm of the density, the size never. Aiming at the centroid does not make
the two middles one. The median of what arrives sits off the corner by the part of the shape the exchange of near and
far reverses, and only a shape alike near and far puts it on the corner. The map has a centre, a median, and no centre
of gravity; the thing has a centre of gravity, the density's.

## 9. Addresses, a word for counts
The essays used to call a read's directions its *addresses*. That word is discrete: an address is a place in a layout,
counted, one of so many, the thing a computer looks up in memory. The map has no such thing in it (R706). It is
continuous, and it is the same whatever is laid on it. The read on it is another matter: K places, each holding an
equal share of the heat and each meeting whatever shows up there, and no more than K (R1707). Along distance their
edges stand at H·tan(kπ/2K), half inside the thumb and half past it at every H; essays 8, 12 and 16 use them. K is the
capacity to read. It is not a count of anything out there, and the places need no numbers. Number them from home, as a
computer does, and they are addresses.

As a metaphor, the word still serves where it connects the Cauchy to computing (R707). A direction looked along is like an
address looked up: fixed before anything is stored there, unmoved by what is written there, reached in one step. The
difference is that memory's addresses and values are the same kind of thing, bits in a layout of N slots, while a
read's direction and its paint never were: pointing is already being met (essay 16, "The projection is the
dereference"). Keep the metaphor and remember the heat under the address.

## 10. Who saw which piece

None of the mathematics is new.

The density itself is Poisson's and Cauchy's (Stigler 1974). The cos³ and cos⁴ of a flat screen are the optics of every
camera. Harmonic measure as the walker's landing is Kakutani's (1944), told for networks by Doyle and Snell (1984). The
Möbius closure of the family is McCullagh's (1996), and its spherical form under a boost Kato and McCullagh's (2020). The
choice of the even turn as the measure that treats every direction alike is Jaynes's method of transformation groups
(1968). The Takenaka–Malmquist terms that stand off the centre toward the detail are Qian and Wang's adaptive Fourier
decomposition (2011).

What the essays add is a division of it. The density is a map of where a standpoint is looking: given before anything
arrives, centred wherever it looks, continuous, and not the law of anything measured. What lands on it is the world's,
met there. The map has a middle and no mean; near and far are a second map laid on it by a length; and the read is K
places on it, which a computer numbers and calls addresses.

**In physics.** A spectral line's Lorentzian is the Cauchy map in frequency: a phase turning at a steady rate and fading
is a standpoint z = m + iγ, the line's centre the rate, its half-width the fading: its shape the stage's, its centre and
width the play's amounts (R1560). A photograph's dark corners are the cos³ law of illumination and a lens's cos⁴. And
seeds are this essay's caution met in data: wind-dispersed seed kernels have fat tails but not the turn's shape (median
p 0.10 against the turn's ½), a mixture over wind speeds (*Reads and Writes in Physics*
(`../reads-and-writes-physics.md`), §4.3, §6.1, §11). The heat's own form is 1/(1 + s²) with no constant; the 1/π or 2/π
that makes a line's profile a probability is the DHV's total, which no read uses (§2; R1524). In quantum mechanics the
heat is given and the paint met as this essay has them: Born's weight at the slope between an analyser and a state is
the map at that slope, the same whatever arrives, and the state that arrives is met only as its density matrix.
Unpolarized light is even paint, the same in every slot, every analyser setting passing half: it adds nothing of the
world's, and a frame of it is the map's layout alone (§8.1, §8.4; R1557, R1558). The map is one stage under a look, a
pull and a measurement; the paint, coloured light, mass or the arriving state, is the play, different for each and never
the map's (R1560).

## 11. What it changes

It changes where to look for the Cauchy. If the Cauchy is a map of looking, then where it turns up, look for a
standpoint and a turn behind it: a lamp turning over a shore, a phase turning over a resonance, a walker leaving a point.
Find the turn, and the amounts are the paint. Where no turn can be found, the reading does not apply, and that is the test
that could fail. It has failed once: seeds falling from a plant, read as a straight flight from the release point, should
land as the hemisphere's Cauchy with a tail falling as the cube of the distance; on 35 measured wind-dispersed kernels the
tails fall about as the square, a mixture over wind speeds. A fat tail is not, by itself, a map of looking.

It changes how the Cauchy is read, and the series has found the usual reading wrong again and again. The law is taken
for a law of amounts: some quantity with a heavy tail, its missing mean a pathology to be managed. Wherever it was put
to the test it was the map of a turn, the amount carried by something else. LIGO's heavy tail was a t and one
transient; the Cauchy was in the direction between the two detectors. Canonical correlation's "shared variance" is the
square of a cosine of an angle between two planes of data. Fieller's puzzling interval for a ratio is an arc of
directions through infinity. The half-space's Poisson kernel, held as part of gravity's formula, is the stage a pull
shares with a look (essay 33). The wrapped Cauchy has sat in Kepler's equations for two centuries, set by the
eccentricity alone and never read as a map beside the orbit's time (essay 33, §13). And the series made the same mistake
itself once, reading the turn's 2/π as the payload's. In every case the classical numbers are right; what is wrong is
what the law is taken to be. The seeds above bound the finding: where no turn can be named, there is no map to read. Put
to thirty cases not looked at before, sorted blind: seventeen were a turn or a resonance, four stable sums, one a
mixture, and seven the Cauchy picked by a designer for its tail, where nothing makes it and the finding has nothing to
say; and in none of the thirty did the usual account name the angle or the phase the law is about (CMU).
(*Reads and Writes* §11, "The Cauchy is repeatedly misunderstood"; an assessment, to be revised as the evidence changes.)

*Erratum, 18 December 2026.* The Cauchy there was in the ratio of the two detectors, not a direction. LIGO's two detectors are two instruments, each had alone: buckets, not h and v (R1692). Their ratio carries the turn's numbers because the ratio of two independent channels of equal spread is a Cauchy, as the ratio of two normals is; it shows the law, not a direction. The direction read as h and v itself is a galaxy's shape, e₁ against e₂ (ISO), and ground motion, north against east (SMN); see the physics paper §9 and `plans/ligo-audit.md`.

It changes what to expect of an average. The map's middle is a median, and the median is the statistic that survives
every change of chart. Practice already takes the median of a Cauchy and never its mean; the map says why.

It changes what a camera's corners mean. The darkening at the edge of a photograph is not mostly a fault of the glass;
three of its four cosines are the map showing through.

And it changes the word. The map has no addresses in it. It is given whole wherever the look points; a read is K
places on it, and the world's paint lands in all of them at once. *The heat is given; the paint is met.*

**Demos.** `cauchy-map.html` (the look and the walker on one wall, in the plane and in space; stepping back; the
second map in distance), `read.html` (the read with no world: the hemisphere in front, the 3D Cauchy as a hill, painted by both maps),
`crosshairs.html` (the map in a field of things: the tunnel, equal area, the overlay's rings), `pinhole.html` with
`?sky=1` (a uniform sky on a flat screen, cos³α), `central-reader.html` (harmonic measure from a point inside a circle),
`plane-sphere.html` (the plane's one law and the sphere's three), `epicycles.html` (stepping back as the Poisson blur),
`boost-sky.html` (the map moved by a boost), `thumb-sphere.html` (the screen and its sphere, inverses in the thumb's
ball).

## Sources

- Tom, 25 November 2026: "We have found repeatedly that cauchy is misunderstood."; "This is an internal document so we
  didn't need to be careful, just accurate, our assessments can can be modified later."; "Yes" (to the finding in the
  essays). SPN R1203–R1204.
- Tom, 27 November 2026: "The ring is cauchy without cauchy" (of the games page's tool ring); "Add to 17 and merge".
  SPN R1265.
- Doyle, P. G. and Snell, J. L. (1984). *Random Walks and Electric Networks*. Carus Mathematical Monographs 22.
- Jaynes, E. T. (1968). Prior probabilities. *IEEE Transactions on Systems Science and Cybernetics* 4(3), 227–241.
- Kakutani, S. (1944). Two-dimensional Brownian motion and harmonic functions. *Proceedings of the Imperial Academy
  Tokyo* 20(10), 706–714. (Where a walker lands is harmonic measure.)
- Kato, S. and McCullagh, P. (2020). Some properties of a Cauchy family on the sphere derived from the Möbius
  transformations. *Bernoulli* 26(4), 3224–3248. (The spherical Cauchy.)
- McCullagh, P. (1996). Möbius transformation and Cauchy parameter estimation. *The Annals of Statistics* 24, 787–808.
- Qian, T. and Wang, Y.-B. (2011). Adaptive Fourier series, a variation of greedy algorithm. *Advances in Computational
  Mathematics* 34(3), 279–293.
- Stigler, S. M. (1974). Cauchy and the witch of Agnesi: an historical note on the Cauchy distribution. *Biometrika*
  61(2), 375–380.

The references are carried over from the essays before this one and *Reads and Writes*, where they were checked.

The account this essay follows is *Reads and Writes* (`../readers-and-writers.md`, rewritten 10 November on R788 with
read and write): §3 ("Why there is no mean", "Where the heat comes from"), §4 ("Heat and paint"), §5 ("The
crosshairs", "The overlay's heat in distance", "H is a zoom; K comes first", "Where the split falls") and §8 ("The read's
heat covers the hemisphere"). The rulings are SPN
R700–R707. The comparison of harmonic measure and the boosted sky on the sphere is EUL (`../../plans/eul-plan.md`), the
relay of standpoints SUM (`../../plans/sum-plan.md`), the aimed terms EPI (`../../plans/epi-plan.md`). The essays before
this one: 2 (the turn), 3 (heat and paint, no mean), 4 (near and far), 5 (the wedge and the heat map), 6 (parallax's
corner), 13 (where the plane's one law parts), 14 (rates, the per), 16 (addresses in computing).

*Note, 20 December 2026 (R1701, R1702; Tom: "nothing picks a point, they are just facing and their capacity forces a
selected point.", then "it's still unclear the order, it all seems to come to together as a package", then "update the
papers and essays"): where this essay takes a point and picks another, read it as the outcome, never an act. Nothing
picks: a thing faces, which gives the relation space its orientation, and the read's finite capacity forces a selected
point, since K slots need edges and the first is the corner; which slot is kept is the play's. The thumb is the
gap from the pivot to that point, and the read's unit (R1757, R1822). The capacity, the thumb and the density map come as one package, each implying
the others, none first; the cycle repeating makes the map the Cauchy, still a premise (R1686). No number changes
(R1698); *Reads and Writes* §3 has the account.*