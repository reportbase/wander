# The pull and the carried sum: gravity as the present and the past in partnership

*The thirty-eighth of a series of essays on what can be known from where one stands. Draft, 4 December 2026. It follows
essay 37 (the mean and the median) into gravity, after Tom's remark "Gravity may be this partnership" (SPN R1444), using
the read–write cycle of RWC (`plans/rwc-plan.md`), MVM's moving mass (`plans/mvm-plan.md`), GRV and FCL on the pull, and
R1632 (a pull is a read of a payload). Nothing here is new physics: Newton's laws, symplectic integration and the speed of gravity are
classical, and the sorting is the series'. The whole essay is Claude's reading, not ruled.*

Newton drew it as a cannon on a mountain. Fire the ball gently and it falls near the foot. Fire it harder and it lands
farther round the curve of the Earth. Fire it hard enough and it falls all the way round and never lands: it is in orbit.
At every moment the ball is doing two things. It is going on the way it was already going, and it is being pulled toward
the Earth from where it is now. The orbit is nothing but those two, taken together, over and over.

Essay 37 found a partnership between two vantages: what one moment can compute, and what a history can carry. The
present read and the kept record. This essay asks whether gravity is that partnership, and finds that its shape is, with
one change of play and one change of statistic.

---

## 1. Two halves of every moment

Split the cannonball's motion the way RWC split it, into a read and a write, and repeat.

- **The read.** The pull of everything else is read at the ball's place, from where everything else is *now*: each
  source's amount over its distance squared, along the line to it. Nothing in the pull remembers. Put the Earth where
  it is, and the pull is fixed, whatever the Earth or the ball did before.
- **The write.** The ball puts itself down a step on, along its velocity.

What the ball carries from one moment to the next is its velocity and its place. And here is the whole point: the
velocity is the running sum of every pull read at its place (its starting velocity plus each pull times its step), and
the place is the running sum of its velocities. The ball does not keep its history. It keeps the sum of its history, in
a fixed handful of numbers, however long it has been falling.

That is exactly what essay 37 called what a history can carry. A running mean needs only a total and a count; the ball
needs only its velocity, which is a running total of pulls. The past enters nowhere else.

So each moment has a present half (the pull, from now, with no memory) and a historical half (the velocity, the past
summed). Newton's first two laws say the same thing in his words. The first: a body goes on as it was going, the past
carried. The second: a force changes that, and the force is the present's.

## 2. The record is a resource, not a command

Essay 37's other phrase fits as well. The carried velocity is the record, and the record does not decide where the ball
goes next. The present pull does. A ball with a great deal of velocity carried keeps going a long way before the pulls
bend it; a ball with little falls almost at once. Either way the record is used, not obeyed: each new read adds its bit,
and the sum departs from what it would have been without it.

Nothing erases the record. A pull does not wipe the velocity; it adds to it. The record changes only by being added to,
step by step, which is the essay 37 statement put into physics: the record changes only if a write changes it.

## 3. The cycle keeps what it should, exactly

RWC made this cycle exact on the computer (Hamiltonian splitting, the way a symplectic integrator steps an orbit; Ruth
1983). Three things it found are worth having here.

- **What the cycle keeps, it keeps exactly.** Total momentum and total angular momentum come out the same at every step,
  at every step size, not approximately. The reason is the partnership itself: every pull is taken from the present
  places, so each pair's pulls are equal and opposite, and the carried sums trade them without loss.
- **The orbit is the cycle's limit.** With a finite step, the energy wobbles in a band and the orbit's long axis creeps
  round a little each turn, both shrinking as the step squared. Newton's closed ellipse is what the read-and-carry alternation becomes as the step goes to nothing.
- **There is no first term.** Read then carry, and carry then read, are one cycle seen a step apart; nothing inside the
  motion says which came first.

For a single oscillator the cycle is a turn in exact fractions: each step turns its state by an angle whose cosine is
1 − (ωh)²/2, rational whenever (ωh)² is. The limit's smooth turn is the completed account of it (R807).

## 4. Where the picture changes: a summed payload, and a sum

Two things in gravity are not as they were in essay 37, and they matter.

**The present half is a read whose payload is a sum.** A look has a face: it looks out one way, holds one hemisphere, and is unmoved by scaling the world. A pull's payload has none. It sums every direction at the place, both hemispheres at once, and carries an amount (the sources' masses), so scaling the world moves it (R1183, R1435). It is a read of a payload (R1632; Tom: "why call it take, its just a read of a payload", then "yes.   read is the stage to various plays,"): the read is the stage, now and nothing kept, the same for a look and a pull; what differs is the play laid on it, here a sum whose faces cancel.

**The present half is a sum, not a median.** Essay 37's present half was the median, a statistic one moment can hold
without any past. The pull is not an order statistic; it is a sum over amounts, the first moment of what is around
(GRV, R1187). So in gravity both halves are sums: the present read's payload sums the present, the velocity sums the past. What divides
them is not the statistic but the tense. The present sum needs no record because everything it adds is there now. The
past sum needs a record because what it adds is gone.

That is a sharper statement of the partnership than essay 37 could give, because it takes the statistics out of it.
What the partnership is, underneath, is **a sum over now and a sum over then**, and gravity is the plainest case where
both are sums and the only difference is when.

Nor is the carried velocity the DHV, the view held whole from no standpoint. A pull's payload spans both hemispheres but is no vantage (R1240), and the velocity is a body's own record, held at its place. The partnership here is a present read and a carried sum, two parts of one body's motion, not two vantages. Where the DHV does come in is the payload's geometry (R1641; Tom: "but look at what the dhv, it gives mass the geometry, by accounting for both hemispheres."). The sum spans both hemispheres, which no read holds; the DHV's one sphere holds both and gives the summed mass a centre, a size and a place. It is the vantage of mass as the SHV is the read's (R1642), a vantage on the payload and never the payload.

**Two apples.** Let go of a light apple and a heavy one together and they fall together (Galileo's result, checked
since by Newton's pendulums and Eötvös's balance). Seen as the partnership, this has a plain reason. The pull at a
place has three roles in it, not two. The stage is the weight per direction from the place, the same at every place and
for every source; laid on a plane it is the Cauchy, and in space it falls as the inverse square. The play is the amount
of mass met along each direction. The occupant is the apple, and it enters neither: its mass multiplies the pull and
its resistance alike and cancels. Its record is mass-free too, since what it carries is velocity, a sum of pulls per
unit mass. Classical writes the stage and the play as one field and then adds that the test body does not matter. The
number comes out right; fused, it does not say which part answers which question: the inverse square is the stage's
(which is why light dims the same way), how much pull is the play's, and the apple's mass drops out because the apple
is neither. So a pull, read at a place, has both marks of a stage: an even weight per direction, and an independence
from whatever stands in it. That is the stage showing in a pull, the same results with each part in its place. It does
not support the weight, which is a premise no data settle (R1695), and it is not a test that could have failed, since
classical physics already has both facts and equal fall is a premise here, not a conclusion (SPN R1446; Claude's
reading, not ruled).

## 5. The present is not quite now

There is one more thing the word "now" hides. Nothing reaches a place instantly. Light from a moving mass arrives from
where the mass was when the light left: a look points at the retarded place (MVM, exactly, with aberration's form).

The pull, though, does not point where the look does. For a mass moving steadily, linearized gravity's pull points at
the mass's present place, to first order in its speed (MVM; the classical result on the speed of gravity is that the
moving source's field is aimed at where the source is projected to be now, Carlip 2000). The look takes the past
place; the pull takes, in effect, the present one, because the source's own steady motion is carried in the field. The
field, too, carries a sum of its past.

So the partnership turns up twice: in the body, whose velocity carries its past pulls, and in the field, whose pull
carries its source's steady motion. In both, what arrives from the past is used to give the present.

## 6. A test that could fail

The claim can be put as a test. In the read-and-carry cycle, everything a body needs at the next step should be the
present positions of all bodies plus its own running sums (velocity and place): nothing else from the past.

That is true by construction of the simple cycle (leapfrog keeps only x and v), so on its own it is not much of a test.
What makes it one is the contrast with integrators that do keep more of the past. A multistep method such as
Adams–Bashforth uses the pulls of several earlier steps, not just their sum. The prediction is that such a method, which
keeps a richer record than the partnership allows, gives up part of what the partnership keeps. Not momentum: every
linear method keeps a linear invariant, and the pulls of each step sum to zero, so momentum survives any such record.
But angular momentum, a quadratic invariant, is not kept exactly at a finite step the way the read-and-carry cycle keeps it, and the energy drifts instead of staying in a band. That is classical knowledge about integrators (symplectic against multistep), but read this way it
says that keeping only the sum is not just economical; it is what keeps the exact laws.

It has been run (MST, `plans/mst-plan.md`, predictions committed first), on two bodies and on three, for a thousand
orbits. Adams–Bashforth of two, three and four steps kept momentum to rounding in every run. In every run that kept its
orbit, it lost angular momentum and drifted in energy, both growing about linearly in time, five to ten orders of
magnitude past leapfrog at the same step. Leapfrog's energy stayed in its band, and in 40-digit arithmetic both of its
laws held to the arithmetic's last digits. Two of my committed predictions were killed, both in their letter by clauses I
set badly (a bound on the drift's growth that a linear drift sits on, then too few runs allowed to break at the coarser
step). Neither kill was against what the methods did.

The run also refined the claim. The control was Störmer's method, which keeps a record of two places and no velocity at
all. It kept both laws exactly, because two places are a place and a velocity written another way. So it is not that a
body must keep little. What keeps the exact laws is a record equivalent to its present place and its carried sum. A
record of the pulls themselves, step by step, does not keep them.

## 7. Reads all the way down

Every part of a body is a body too, and so on down. Tom put the thought this way: "it is interesting, and probably is
what gravity is, something like reads all the way down." It is not settled here and nothing below has been tested as
a whole. It is a way to think about gravity, set down so that it can be checked a piece at a time. Each step names what
already stands behind it and what does not.

**One orientation.** Take any point and give it an orientation. What arrives over its one hemisphere is laid on the stage: the
even weight per direction, the paint the mass met along each direction. That is a read, and it has the read's corner.

**Every orientation at one place, summed.** Now take every orientation at that same point and add their reads. Let a face weight
its hemisphere as a flat receiver does, by Lambert's cosine (the physics paper §6.1). Added over every orientation, the
cosines come to the same total in every direction, π, whichever direction it is: the faces cancel each other out, and
with them the corner. What is left is a plain count over the whole sky, both hemispheres, with no face: exactly a read of a summed payload (§4; the physics paper §6.1, "a payload summed with no face keeps the falloff and loses the corner"). So it is not a different kind of thing from a read: it is every read at a place, its payloads summed (R1632). The sum has no face, holds both hemispheres and carries an amount; each read in it keeps its face. And the summing has a price. Its constant, π, is a total over every
orientation, and a total is declared (R1607). The reads close without π; the sum of them does not.

**Every part of a body, summed.** A body's pull on something outside it is the sum of its parts' pulls, the pull of the
others on each part the sum of the reads at its place. So a body's pull is reads summed over orientations and then over
parts: sums of sums. Nothing new appears at any level, because the pull adds (superposition) and the order of the sums
does not matter. That is the whole of "all the way down" in arithmetic: the linearity of the pull lets the same step
repeat at every scale. Newton's shell theorem is the first place it shows: a round body pulls from outside as if its
mass sat at its centre, the sum of its parts' pulls collapsing to one.

**Where it stops.** The descent can end in one of two ways, the two ways a total can be had (R1607). If there are
finitely many smallest parts, the sum is a count: a read at each smallest part's place, its thumb fixed by how the part
stands (its reach to its nearest neighbour), and the body's pull is their finite sum, with no declaration. If instead
the parts go on without end, the sum becomes an integral over a density, and a density needs a declared whole.
Classical gravity takes the second road: mass as a continuous density, the field from Poisson's equation. Which road
nature takes is physics, not geometry. At the smallest scale physics already says what arrives there is met only as a
state (ρ), on the same stage (Born's weight is the heat at one slope; R1557, R1558). The descent's last step would be
there.

**What it does not make cheap.** A read's fineness is K whatever N: it holds a few addresses however much is out there
(R1575). A sum over parts has no such cull. Distance alone culls a pull round a bounded cluster, and over a sheet only
the part of it square to the sheet, never through evenly filled space (R1576, R1908). So reads all the way down does not
make gravity cheap to sum; every part still counts.

**Where the facelessness comes from.** Tom turned the descent the other way up: "Each discrete thing concists of
discrete things.  That's were the no facing comes from.." A composite sums its parts' faces until they cancel, so the
facelessness is the composite's payload. How things add up into larger ones is not known (R1671), so what follows is a
reading. The smallest thing is the smallest write, one bit, and like any thing it does not read (R1679). It has a face,
and what arrives at its place is laid on the stage through that face (R1621). The one smallest faced thing known
exactly, spin-½, has such a face: its weight along a direction at half-slope t from its orientation is 1/(1 + t²)
(Born's probability of finding it along that direction when measured there), and its orientations summed are the
unpolarized state, faceless (SML). Its face reaches the whole sphere through the half-angle, so even two opposite
orientations cancel it exactly, where a face cut off at its hemisphere needs every orientation.

Tom put the point in a child's terms: "Facings are just the direction something is  faced, you can't face all directions
at one.  A child knows that.  Thats why gravity is thought this be weird, it does not have a facing, but it actually
does, it's just that the facings cancel each other out." And of the two ways of holding it: "Shv is all about the face,
dhv regards it as secondary." The classical road starts from the whole sphere, where the faces have already been summed
away, so a pull with no face looks like the natural case and a look like the special one. The single standpoint starts
from the face and has to show how faces sum to nothing; having done it, it can say where the facelessness comes from,
and it would notice if the sum did not quite come out even (R1623). Tom then gave the direction faced its own word,
orientation ("Orientation, go ahead with all of it"), keeping "facing" for the quarter turn the earlier papers use it
for (R1624); what cancels is the parts' orientations.

**Whether the faces are the spins.** The obvious candidate for a smallest faced thing is a spinning particle, and that
candidate can be tested: if the pull went through a spin's face, an electron spinning toward the Sun would weigh twice
its share and one spinning away nothing. A torsion pendulum holding about 10²³ lined-up electrons has looked for any
difference at all, and found none to about one part in 10²¹; mercury's nuclear spins say the same of the Earth's pull
(FRS). So if the smallest things are faced, their face in a pull is not the spin. I also guessed how small a leftover per
thing the equivalence-principle satellite MICROSCOPE would allow, and guessed too small: its bound is about a seventh of
one per thing, not a tenth.

**What the faces are is open.** The face-sum, as tested, is a way of computing: a set of faces that cancels gives the
same pull as the whole-sphere sum, exactly, so the runs show the idea is consistent with gravity, not that gravity is
made of faced reads. The spin is ruled out as the face, and nothing else has been named or tested. Whether anything
physical supplies the faces, or the face-sum is only a way to compute, would need a plan of its own; until then this
stays a way to think about gravity (R1184).

**A toy world.** Tom asked for a toy to show the idea could work (TOY, `plans/toy-plan.md`; a simulation, so it shows
the idea hangs together, not that nature is built this way). In it reads are taken only at the smallest things: each
has a face, the read at its place is laid through that face at a few thousand addresses, drawn where the face looks,
and all that arrives is how far a ray runs through a ball. Nothing computes a pull. Twenty thousand of them in faced
pairs, summed, give Newton's pull on a ball, pointed at it and falling as the inverse square (slope −1.98) at the size
Newton gives. Inside a hollow shell their sum is zero, the shell theorem, though each one alone feels the shell along
its face. The price came out too: a far ball falls between addresses, so the sum's noise grows with distance; I
predicted it would grow as the distance itself and it grew more slowly (as its 0.8 power over the range run), a killed
prediction.

**Newton's equations, and where it stops.** Summing faced reads gives Newton's law exactly, because a sliver of volume
seen from a point grows as the square of its distance while its pull falls as the same square: the two cancel, and the
inverse square needs no putting in. From the same sum come Gauss's law (the flux through any closed surface is 4π times
the mass inside) and Poisson's equation, and the 4π is the total over every orientation, the one place π enters (GEQ). What
does not come out of mass alone is light's bend in full: read as mass only, the sum bends a grazing ray by half of what
the Sun is measured to do, or, in Nordström's scalar form, not at all. Let each read carry the whole source, energy and
momentum, and the same sum gives Einstein's field to first order: the ray is bent by twice the Newtonian angle, and the
Cassini spacecraft's radio link agrees to within one standard error, where the two scalar readings miss by tens of
thousands (TNS). Einstein's gravity does not simply add, since its own energy gravitates; a sum reaches that by summing
again, the pull's energy read as paint in its turn. Read the way general relativity gives it, that second sum puts
Mercury's perihelion where it is measured, 42.98″ a century; read as plain mass, it would put it at 61″, which the
planetary ephemerides rule out (PRH). The source of the second sum is put in, not found by the reads, and the strong
fields are still out of reach. (I first wrote that the sum gave none of general relativity; the factor of 2 is the part I
had wrong.)

**One hemisphere at a time.** Those sums still took every direction around a point at once, the sphere held whole. Done
with the read through each face holding only its own half, in its own slopes, the field comes out the same: a ball read
through one half pulls by Newton's law, and a ball straddling the boundary is read half by each of two opposite faces,
their sideways parts cancelling. π never appears in the pull, the field or the bend, only where a total over every
direction is declared. A body crossing the field at speed β feels it in proportion to 1 + β² under Einstein's field and
1 − β² under the scalar one; light, at β = 1, is the corner, and Einstein's doubling is 1 + s² with s = 1 (SHF). That
last is a reading of a known formula, not a new result, and the run leaves open why the paint is a tensor at all.

**The quadratic face.** A face can be sharper than a spin's. The next one up, the square of it, needs more faces around
it before they cancel: a pair cancels the plain face, but the square needs at least the four corners of a tetrahedron,
the fourth power the twelve of an icosahedron, and the sixth power is not cancelled by any of the regular solids (QFC).
So the sharper the smallest faces, the more of them a thing must hold before its faces cancel. And the square is
already where Einstein's gravity is: what bends light past a moving mass is the mass's own motion dotted with light's
direction, taken twice, so a mass running along the ray bends it less, by √((1 − v)/(1 + v)), the boost's own ratio.
Whether the smallest things' faces are that square is not shown; the run only finds the square where the tensor puts
it.

**What the four runs add up to.** Every number came out as Einstein and Newton have it, and none came out different. That
is the result: a road from one standpoint, reading half the directions at a time, with no π except where a total is
declared, reaches the whole of linear gravity, light's doubled bend and the Cassini measurement included. It needs less
to get there; it does not get anything else. Summed again with the pull's own energy as paint, it reaches Mercury's
perihelion too (PRH), with that paint put in from Einstein. Where it stops, the classical road stops too: neither says why
gravity's paint is a tensor, or why its second-order paint is what it is.

**What the check found.** The second step has been run in exact arithmetic (RAD, `plans/rad-plan.md`, predictions
committed first; nothing killed). Lambert's cosine summed over every orientation is π in every direction, to thirty digits off
the axis. A disc summed that way takes (1 − cos α)/2 of the sky, the payload summed with no face: its falloff kept (the inverse
square), its corner gone (no half at one distance, no pairing of near and far). In the half-slope chart the whole sum is
rational until the last step, ½, and π enters only as the full turn round the axis: each read closes without π, and the
total over every orientation does not. One thing more came out of it. Summed over a counted set of orientations instead
of every orientation, the faces do not cancel: six orientations leave a spread of √3 between directions, twelve 1.18, twenty 1.10, falling
and never gone, though each has the whole sphere's average. Only the whole sphere of orientations, declared, makes the sum
faceless. So if the descent ends in a count, the sum keeps a trace of its faces. The third step is superposition, which
classical gravity already has; the fourth, where the descent stops, is a question for measurement, and nothing here
answers it.

## 8. What this does not say

It does not say gravity is a read. Gravity is a play on the read: a pull is a read of a payload whose faces cancel, a sum with an amount (R1632). Section 7's reads all the way down keeps that: every read at a place summed, each read faced, the sum no longer.

The partnership is a way of sorting Newton's laws, the splitting, the conservation laws and the speed of gravity, the
series' own, and Claude's reading here, not a ruling.

It does not say every force sorts this way. The clean split into a pull from present places and a carried velocity is the
separable case. A force that depends on velocity (a magnetic one) or relativistic gravity needs other splittings (Boris's
for the first), so the cycle is shown for Newtonian gravity, not for every force (R1435).

And it does not say gravity is the partnership in essay 37's exact terms. Gravity has no median in it. What survives is
the deeper part: a present that keeps nothing, a past kept only as a sum, and an orbit made of the two.

## 9. Where it leads

Essay 37 was offered as the way in to the series' separate hypothesis, that what happens in the world is reads and
writes in turn. Gravity was already the hypothesis's best exact case (RWC). Seen through the partnership it is also the
clearest picture of it: what is there now is read at a body's place, the body puts itself down a step on, it carries
only the sum of what was read, and the read comes again. Newton's cannonball falls round the Earth that way, a present
pull and a carried sum, for as long as nothing else writes on it.

---

**Sources and demos.** *Reads and Writes* §7 (RWC, "Gravity as read, write, read, write, at the limit"; R1632; R1345), §1 "Why the read, deeper: the present and the past; the mean and the median" (R1438–R1443); essay 33 (*One stage,
three plays*), essay 37 (*The mean and the median*). Newton, *A Treatise of the System of the World* (1728), the cannon
on the mountain; *Principia* (1687), Laws I and II. Ruth, R. D. (1983), "A canonical integration technique", *IEEE
Transactions on Nuclear Science* 30, 2669–2671 (from memory, to check). Carlip, S. (2000), "Aberration and the speed of gravity", *Physics
Letters A* 267, 81–87 (from memory, to check). Plans: `plans/rwc-plan.md`, `plans/mvm-plan.md`, `plans/grv-plan.md`,
`plans/fcl-plan.md`. Demos: `look-pull.html` (a look and a pull), `gravity-ring.html`, `pool.html` (a cycle played from
inside).
