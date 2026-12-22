# What an array is

*The twelfth of a series of essays on what can be known from where one stands. Draft, 28 October 2026.*

```c
int a[10];
```

Every programmer knows what this is. Ten slots, numbered 0 to 9, side by side in memory. `sizeof(a) / sizeof(a[0])` is
10. The fourth element is `a[3]`, the last is `a[9]`, and `a[10]` is a mistake. Nothing could be plainer.

All of that is true, and all of it is true of one thing: the array as declared. The declaration holds the array's count. How many
slots there are is kept before anything is stored, and every index is an amount counted against that total.
That is how computer science meets an array, and it is the right way to meet it when you are the one who made it.

But an array can be met two other ways, and the earlier essays have been about those two ways all along. A read, which
does not hold the array and could never be given its size, does not have ten slots. It has a sweep. Where the sweep
runs out of anything to size it, there is a horizon. And from a standpoint, what programmers write as one
expression, `a[i]`, comes apart into two things that share only a place.

This essay takes the array apart in that order: the array as declared, an apple held in the hand, the read's sweep, the
horizon, the two numbers at the end of the sweep, an array laid on the quarter turn (and who can lay it), and then the array again, read
twice.

*Demos: `array-sweeps.html` (K places on the sweep, the index alone, the values on it, an array of known length);
`star-field.html` (N doubled, the read's view unmoved).*

---

## 1. Ten slots, as declared

Look at what the declaration already contains. There is a count, 10. There is an index, i, running from 0 to 9, an
amount: three slots past the first. There is a share, i/10, the fraction of the way through. And every slot is as wide
as every other, so the array has the same density everywhere: one element per step of the index.

Every one of these is counted against a held total. Apply the test of the first essay: scale the world, and see what moves. Grow the
array to twenty slots. The count changes. The share of the way through changes for every element: the old last
element, i/10 = 0.9 of the way, is now 9/20 = 0.45. A loop bound written as 10 is now wrong. Everything in the
programmer's array is scale-variant, because all of it is stated against a total that is held.

That is not a fault. It is what holding the array means. The declared array is where `sizeof` exists,
and programs are written there. The point of this essay is only that it is one way of three to meet an array, and that the other
two do not have `sizeof` at all.

---

## 2. An apple in the hand

Before the read, one more picture from the holding side, because it is the easiest place to feel what holding gives.

Pick up an apple. From where you stand you see part of its skin. Its rim, where your line of sight grazes it, is an
edge: past it is the back. Turn the apple in your hand and the back comes round. Turn it all the way and you have seen
every side.

That is holding a thing whole, and two things make it so. The hand holds the back: touch reaches what no
line of sight does, and holding a thing is holding both of its sides at once. And the turn is known: your hand did the
turning, and it knows the turn was whole. A known motion is an amount carried in, like a counted step. Together they
give the apple whole, its N, every side of it, and its size in hand-widths.

So everything we say about the apple is a sentence about a thing held. "I see half of it." Half of what? Of the whole apple,
which the hand can get. "This is the outside, that is the inside." Of a boundary the apple has. "The rim, and the back
behind it." An edge, with something known to be past it. Even from far off, where you see exactly half of the apple's
surface directions (the half whose normals face you, for any convex shape), the half is a share of a whole that holding
can supply.

An observer that does not hold the apple can watch it turn on its own. It sees every side go by. It does not know the turn
was whole. When the same face comes round again, that is a loop closing, evidence and not proof: a twin face would look
the same. Completeness is never a reading. The hand knows because the hand did the turning.

Keep the apple in mind as what holding gives, made tangible: a thing with an N you can get, with edges, halves, an
inside and an outside.

**Four things.** Put the apple beside three others: the universe, a human and a sheet of paper. They sort where V, the
other's breadth, stands.

- *The apple and the human each read the universe*, from home to a horizon. The universe has no
  far side to face; no size could be had, so its V is **unknowable** (the fourth section's horizon).
- *The apple and the human face each other as bounded things.* From a distance each one's paint stops at a finite slope
  in the other's look: its rim, one direction inside the read, not the horizon, and an end that can be walked to, reached
  at a point; the observer at a distance meets it by walking to the rim. So the other's V is **knowable**: the end exists and can be
  met. It is not known, for the far hemisphere stays turned away; each holds only the other's front.
- *The human holds the apple and turns it.* The turn makes the Cauchy: a uniform turn, read as the slope v/h against the
  line of sight, is the Cauchy whatever the apple's shape, which is only the paint. And the hand holds the back while the
  eye holds the front, so in the hand the apple's V is **known**. This is the holding above.
- *The human draws a circle on the paper.* This fourth is the comparison, classical geometry's circle. The view of both
  hemispheres is made, not seen: a mark holding both halves at once, the dual hemispherical vantage (DHV), from no standpoint and so with no facing,
  neither read nor write. A read, from a single hemispherical vantage, has the near reading s = v/h and the far reading
  1/s = h/v; the DHV, with no facing, has the number 1. The two readings multiply to 1 at every reading; that is
  arithmetic, not a way of making the DHV from reads. The apple reads and is read; only the human draws a representation.

The human is all four at the same time, not by turns: it reads the universe, faces the apple, and holds as a representation what it
holds in the hand or draws.

V is knowable, not known: no walk comes to the universe's horizon, a bounded thing's rim is reached at a point by
walking, and only a hand or a mark holds it whole.

---

## 3. The read's sweep

Now take the holding away. A read is not given `sizeof`. It cannot iterate the array from 0 to N − 1,
because it has no N − 1.

It cannot read the array from inside its own index either. To read it at all, the observer has to stand somewhere, off
the line of slots: at some place m along the array, and some distance γ out from it. That is one point,

  z = m + iγ,

a point of the upper half-plane. This is the degree of freedom a read adds: the declared array is one-dimensional,
and the standpoint is not on it.

From there every direction meets the array at some slot, and the directions are spread evenly, as a steady turn
spreads them. The direction whose slope from the foot is s lands at

  i = m + γ·s

(in θ, the angle of the dual hemispherical vantage, counted from the foot, s = tan θ).

Two things come with the standpoint, and only two.

**A density.** Equal steps of turn do not land on equal numbers of slots. They are thick near the foot and thin out
farther along: the share of the turn that lands on slots near i is

  γ / (π(γ² + (i − m)²)),

the Cauchy. Half the sweep lands within γ of the foot; that is the corner. The other half covers everything
past it, thinning as 1/i².

**A breadth.** γ, the read's own length, its H, the thumb held up. It sets where the corner falls on the array.

`sizeof` is not among them. The read's breadth is its own, never the array's.

So a read has the whole turn laid over the array, and not the array. Every direction from home to the horizon is there
at once, each with whatever lies along it (R1540, R1541). With the foot at slot 0 and γ = 1, half of the turn lies on
the first slot, and the other half on everything from there on. With γ = 10, half of it lies on the first ten slots.

Nothing in it is stepped through. An array has a length, and slots gone to one at a time; a read is one frame, the
heat map its layout and the paint landing in every slot at once, with no length and no index. The array is how a
writer lays the read down; the frame is what the read is.

---

## 4. The horizon

What happens at the far end of the sweep depends on whether there is an N to reach.

If there is one, and the read simply does not hold it, the paint stops. Past the last slot the directions meet
nothing. With the foot at 0 and γ = 1, an array of 10 slots fills the turn up to the share (the dual hemispherical vantage's formula)

  g = (2/π)·arctan(10/1) ≈ 0.937,

and the last 6% of the turn runs past the end. Where the paint stops can be seen, and that is a reading: the slope of the last direction painted,

  s = N/γ

(the DHV's tan(πg/2)).

It reads N/γ, never N. Double the array to 20 slots and the paint stops at 0.968 instead. Nothing else in the read's
view moves. A read has the array's length only as a ratio to its own breadth, as it has a mountain only in
thumbs.

Now take away even that. Suppose the size is not merely unheld but unknowable: there is no last slot to be found, and
no amount could ever be carried in to say how far the array goes. Then the paint does not stop at an edge. Whatever
slope v/h is named, there is a steeper one past it, and none of them is the end. The end is a **horizon**.

No slope is the horizon, so in slopes it is never reached. That is the chart's doing. As a pair it is [0 : 1], as
ordinary a place as home, and the last of a read's K slots ends on it, after K equal steps of the turn (R1630, R1736).
What is never had there is a size.

A horizon is not an edge. The apple's rim is an edge: the reading of its slant also runs without bound there, but past
it is the back, and the back can be got by turning the apple. A horizon has no back. It is not the far side of a thing.
It is what the read's geometry has where a size would be, and no size ever will be.

And so, at a horizon, there is no inside and no outside. Those words presuppose a boundary, and a boundary presupposes
N. There is no half of an amount: "half" would be half of a whole a read cannot have. Half of the heat is another
matter. It lies on each side of the corner with nothing totalled, because swapping near for far carries the one side
onto the other. There is no "toward" or "away", because those put a side on the standpoint. What remains is only the
reading's own structure, and the mathematics for it is standard:

- **The readings are the projective line.** A reading is a direction [h : v]. The sweep is the closed arc from
  home, [1 : 0], to [0 : 1].
- **Two ends.** The dilations x ↦ kx move every reading v/h and fix exactly two, 0 and ∞. When no scale is given,
  these two fixed points are what is left: the end where the size would be unbounded and the end where it would
  vanish. No scaling carries any other reading to either.
- **The reciprocal swaps them.** x ↦ 1/x exchanges 0 and ∞. It is an involution, and its one fixed point is x = 1, the
  corner.
- **Which end is "the horizon" is a choice of chart.** The chart v/h sends [0 : 1] to infinity; the chart h/v sends
  [1 : 0] there. Neither is a side.

For an array the two ends have plain meanings. The end at ∞ is an unknown length: always more slots past the last one
seen. The end at 0 is an unknown fineness: each slot itself an array, finer without end, the digits below the floor.
The reciprocal maps one to the other, and the Cauchy is unchanged under it, so from its readings alone a read cannot
tell an array of unknown length from an array of unknown depth. The declared array, with `sizeof` and the size of one
element held, has neither end. Its array has a first slot and a last.

---

## 5. The two numbers at the end of the sweep

A read has two readings of each direction. Facing V, the near reading s = v/h gives V in terms of H; facing away from
V, the far reading 1/s = h/v gives H in terms of V. They multiply to 1 at every reading, and they meet at 1 at the
corner, where s = 1/s = 1. The heat below the corner equals the heat above it.

The dual hemispherical vantage (DHV), in angles, compares the arc with its chord (these numbers carry π, the DHV's; the
fourteenth essay). Arc over chord, θ/sin θ, is 1 at the start, 1.1107 at the corner and π/2 at the end; chord over arc, sin θ/θ,
is 1, 0.9003 and 2/π. Their product is 1 at every θ, but they never meet at 1 at the corner. Neither is a facing or a
read: both need the angle and π.

Where π/2 and 2/π belong is the finished turn. The total of the heat, ∫₀^∞ ds/(1 + s²), is π/2, a completion: no count
of its parts gives it, and it is had by taking the sum as done (R1639). 2/π is the mean share, stated against that
whole. They belong to the turn taken entire, to the horizon, and are not rates along it.

So the DHV has three numbers for the one chord, one held and two measured:

| | how it has the chord | the DHV's number |
|---|---|---|
| a counted walk | walks it | 1, an amount, held |
| arc over chord | θ/sin θ, in angles | π/2, its value at the horizon |
| chord over arc | sin θ/θ, in angles | 2/π, its value at the horizon |

---

## 6. Laying an array on the quarter turn, and who can

There is a neat construction that seems to give a read its way into any array. It turns out to be the dual hemispherical vantage's
(the DHV's), and seeing why is the point of this section.

**The construction.** Take any array and lay it on the quarter turn: its first slot just past 0°, its last just short
of 90°. Slot k of N goes to the angle

  θ_k = (k + ½)·(π/2)/N.

Arrays of ten slots and of ten billion now span the same turn, each slot a direction [cos θ_k : sin θ_k] in place of
one index. Two formulas move between them. The tangent takes a slot to a ratio: for ten slots the boundaries fall at 0,
0.158, 0.325, 0.510, 0.727, 1, 1.376, 1.963, 3.078, 6.314 and ∞, the half-Cauchy's quantiles, the middle of the array at
the corner. The arctangent takes any ratio x back to its slot, k = ⌊N·(2/π)·arctan x⌋: x = ½ to slot 2, x = 1 to the
corner, x = 3 to slot 7, and everything from about 6.3 upward to slot 9, the last.

**Every step of it is the DHV's.** To lay the array N is needed: the step is 90°/N. To put the last slot just
short of 90° it must be known that the array ends, and where. To use the tangent and the arctangent the angle is needed as
a number that can be computed with, a turn measured from outside. And the floor, ⌊N·g⌋, needs `sizeof` again. All of this is
done holding the array whole, with both of its ends in hand. It is the declared array stepped off and drawn whole
on a quarter circle, and it works because everything the drawing uses is already held.

**What a read has instead.** A read does not lay out the array. What it has is K places of its own on the whole turn,
from home to the horizon. The first begins at home and the last ends on the horizon, and the edges between them follow
from K alone, with no N, no total and no π (R1630, R1700). All K are there at once: none is passed on the way to
another, and none waits to be filled (R1541). So the last slot is not where an N ends. With K = 10 it holds everything
past 6.3 thumbs, a thing at seven, a thing at a million, or a world with no end, and no size was needed to say so. The
arctangent is the DHV's formula for a slope's share of the turn. A read needs none: it has the whole, and nothing in
it is gone to.

So the construction is a faithful drawing of a read's slots, the same quantiles and the same corner, with the wrong
number under it: N, which is the array's, where a read has K. A read has the turn whole, the corner, and a last slot
that ends on the horizon, with no amount at its end.

**The read's situation, recreated in code.** A computer holds amounts, positions and counts. So a
program cannot be a read. What it can do is recreate a read's situation, by splitting itself in three and letting
only one part touch N.

- *The world* is the declared array, given as a generator rather than an array, so that nothing across the boundary can
  ask its length. It may have no end.
- *The read* has an array of its own: K slots, one per equal step of its turn, fixed before anything arrives. K is
  the read's own count, the one it does hold; laying its own K on its own sweep, home to horizon, is the construction above done
  honestly. Each slot keeps the first paint that reaches it, since a direction is painted by the first thing on its line.
  The read is handed a slot number and a paint, never a position.
- *The geometry* sits between them. It takes each element's position and the thumb's length H (a writer's name, R1633) and works out which slot its
  direction falls in, ⌊K·(2/π)·arctan(pos/H)⌋. This is where the arctangent lives. It is the DHV's part, done on the
  world's side of the boundary, and it is not the read computing anything.

Run with K = 32 and H = 10, on a world whose slots are numbered positions 0, 1, 2, …, and four things show:

- *The size is invisible.* A world of a million elements, of two million, and one without end give the read the same
  32 slots, identically painted. The geometry stops after 205 elements whatever the world holds, because everything from
  about 204 onward falls in the last slot, already painted by the first thing met there.
- *The scale is invisible.* Spread the world's positions seven times as far and take H seven times as large, and the
  read's slots are unchanged.
- *H is a zoom.* Change H alone, the size of the thumb, and different elements land in the slots; the slots themselves do
  not move.
- *The payload is not the slot.* Repaint every element and every slot keeps its place. Six of the 32 near home stay
  unpainted, because no element of a world laid in whole steps lies in their narrow cones: directions with nothing on
  them, as real as the painted ones.

And where the world does end, the paint stops. A world of 100 elements leaves the read's last painted slot at 29, which
reads N/H, the world's length in thumbs, as between 6.7 and 10.2 (the truth, 99/10, inside). The read has N/H to its
slot's width, never N. The script is `runs/arr/reader.mjs`.

**What the program does not have: the Cauchy itself.** The program's K slots are faithful to a read's. The whole tail
past the last finite edge is one slot in the program, and it is one slot in a read too, ending on the horizon. What a
machine does not have is what the slots are laid on, the continuous heat, with slopes that have no last. The
arithmetic shows it as soon as slopes are drawn as numbers. The largest double is about 1.8·10³⁰⁸, and past it there
is only the symbol +∞; `Math.atan(Infinity)` returns π/2, but no element ever sits there, and `Math.tan(Math.PI/2)`
returns about 1.6·10¹⁶, not infinity, because π/2 itself is not a double. A Cauchy drawn the usual way, tan(π(U − ½))
with U a uniform double, never exceeds about 2·10¹⁵, so a computer's "Cauchy" is truncated, and a truncated Cauchy has
a mean: its readings' sizes average about 23. The true Cauchy has none, because its slopes have no largest, and a
machine's draws must have one. So a program can hold a read's K slots, home to the horizon, and what paints them. It
cannot hold the heat under them, only a finite list of numbers drawn from it. That is what the geometry gives and no
computation can.

---

**A frame, not an index and not an iterator.** A programmer goes through an array in one of two ways, and a read is
neither. `a[30]` goes straight to slot 30; it needs the slots laid out in advance and counted from a fixed origin,
which is what a declared array holds. `next` needs no such layout, but it takes one element at a time and has to
remember where it has got to. A read is a frame: its own K slots, all filled at once, none looked up and none before
another (R1541). Order comes in only between reads. Move the standpoint along the array and read again, and the second
read comes after the first, joined to it by the step that was taken. To come back to exactly the standpoint left
behind, a count must have been kept or a mark left. The DHV's arctangent is the index operator, the function that
turns a slope straight into a slot; that is why this section gives it to the DHV and why it should be used with care.
It puts one place where the whole frame was.

## 7. The array, read twice

Back to `int a[10]`. Read from a standpoint, it splits in two: the index and the values.

**The index as directions.** Give the read a capacity K. Its places are K equal steps of the turn, and their middles
land at

  i = m + γ·tan((k + ½)·π/2K),  k = 0, 1, …, K − 1.

For K = 10, in units of γ from the foot, that is 0.079, 0.240, 0.414, 0.613, 0.854, 1.171, 1.632, 2.414, 4.165 and
12.71. Five of the ten fall inside the corner, whatever the array holds and however long it is. These are the
half-Cauchy's quantiles. They are where a read can look, laid before anything is stored, and the same for every array.
Far slots share a place; near slots each get several. That is not a fault of the read's resolution. It is what K
places laid evenly on the turn are. The places are the read's, K of them and no more, and what they are laid on is
continuous (R1707): a heat over directions, the Cauchy, hottest at the foot and cooling toward the horizon, which
these ten cut into equal shares. The heat is given; the paint is met.

**The values as payload.** In the classical polar picture of the dual hemispherical vantage (DHV), lay the slots round a circle instead, one per equal step of turn, and stand at its
centre. Now the directions are given, one per slot, and what each slot holds arrives along its direction as an amount:
a radius, an amount in a unit no reading fixes. Held together, the radii make a shape, and holding them as a shape is
the DHV's: a read has a vantage, not a shape. Multiply every value by the same factor and that shape, divided by the
radii's geometric mean, does not change. The overall size is the one term no reading
reaches.

**`a[i]` holds both as one.** In code, `a[i]` is one expression, the place and what is at the place. From a standpoint
they are two things that meet. Euclid's III.20 says where: the ray from home at θ and the radius from the centre at 2θ
end at the same point of the circle. The direction is the ray; the payload is what the radius finds; they share that
point and nothing else. Change what is stored and no direction moves. That is the third essay's theorem, met in the most
ordinary data structure there is. The papers' first intuition for the Cauchy came from arrays, and this is why.

**The floor is a counted index.** `Math.floor(N·x)` turns a share into a slot, and it needs N. A read's slots need
only K, and the heat they are laid on is continuous. What the floor throws away, the fraction below the slot, is not
noise: its binary digits are the direction halved again and again, toward the end at 0 of section 4. The eighth essay
gives it its full room.

---

## 8. Scale the world

Put the array through the test once more, now with all three in view.

| change | the array as declared | the index, as directions | the values, round a centre |
|---|---|---|---|
| double every slot's width and the standpoint's distance together | every length doubles | nothing moves | the radii move, the shape does not |
| double every stored value | every value doubles | nothing moves | the shape does not move |
| double N, the standpoint where it was | the count doubles, every share i/N halves | the paint stops later, at N/γ doubled | twice the slots round the circle, each its own direction |
| take N away entirely | the array has no size; nothing can be declared | the sweep is open to the horizon | the shape is unchanged |

The first two rows are the scale test proper: they scale the world, and only the declared array's numbers move. The third row
changes the world, so the read's reading changes too, but only as a ratio, N/γ. The last row is the one the declared array
cannot follow. With no N there is no array to declare. A read loses nothing: it never had N.

---

## 9. What computer science can make real

Section 6 ended on a limit: a program can hold a read's K slots but not the Cauchy they are laid on, whose slopes have
no last, while a machine's numbers do. That is where computer science can step in, not by simulating the infinity but
by representing it, so that the program never has to reach it. The pieces already exist. What the geometry adds is
which of them to use, and why.

**Keep the pair, not the ratio.** A computer cannot hold v/h at the horizon. It can hold the direction [h : v] as two
finite numbers, and then the horizon is [0 : 1]: exact, finite and ordinary. The infinity belonged to one chart, the one
that divides v by h, and the pair has not chosen that chart. Homogeneous coordinates, `atan2(v, h)` in place of
`atan(v/h)`, and the signed infinities of IEEE 754 are all this one move. A direction kept as a pair never overflows,
because it was never an amount.

**Compute with order, not sums.** Medians, quartiles, ranks and comparisons are exact and finite on directions, and none
of them needs to know how far the tail goes. Means are the operations that need the true infinity, and they are the ones
a truncated Cauchy gets wrong. A program that keeps to order on its directions is therefore faithful to the true Cauchy
even though it cannot draw from its tail: the median of its readings is the true median, the quartiles the true
quartiles. The third essay's theorem, that order survives every change of what arrives and sums do not, becomes a rule
for code.

**Make readings and amounts a type boundary.** Give a direction a type with no length, no unit and no addition, and an
amount a type that carries its unit. Then a function from a direction to an amount can be written only where an amount
is passed in, which is the cost of an amount stated as a signature. The three-part split of section 6, world, geometry and
read, stops being a convention and becomes an interface the compiler checks: no code on the read's side can ask for
`sizeof`, because the type it holds has none.

**Hold the world lazily.** A generator, a stream or a cursor is how a program already holds a list it cannot measure.
Put one on the world's side and K slots of the read's own on the other, and the read's situation is running, as
`runs/arr/reader.mjs` shows: a world of a million and a world without end give the read the same slots.

**What "computers can't hold infinity" means, operationally.** Everyone knows a machine cannot represent the
infinities of reality. The Cauchy says precisely what that costs. First, everything a machine does to a number is
monotone: rounding, overflow, cutting a tail at the largest value. None of them ever reverses an order. So by the third
essay's theorem, every answer built from order (a median, a quartile, a rank) comes out on the machine as the true answer
rounded, and every answer built from sums does not. Second, the Cauchy puts its infinity in the chart, not in the turn.
Draw a uniform turn and read it two ways (`runs/arr/infinity.mjs`): as an angle, its mean over ten million draws is
0.78565 against the true π/4 = 0.78540, and its median 0.78555; as a slope v/h, its median is 1.0003 against the true 1,
and its mean wanders, 1.78, 3.68, 14.3, 13.0 at eleven, a thousand, a hundred thousand and ten million draws, settling on
nothing. Cap the values at 10, at 1,000 or at 65,504, as a smaller machine would, and the median does not move while the
mean drops to 2.10, 5.07 and 7.74. Rounded to single precision, the median of the rounded values is exactly the rounded
median. And the largest slope a double can draw this way is about 3.5·10¹⁵, so the machine's Cauchy is truncated and
has a mean, about 22.8, where the true one has none. So the precise statement is this: a machine is faithful to an
infinite reality where the infinity is a horizon, a direction it keeps as a pair or an angle, and its operations keep
to order; it is unfaithful exactly where the infinity sits in a sum of amounts. The Cauchy has both kinds in one law,
and shows the difference in ten draws rather than in ten to the three hundred.

**Steer by rate and place.** The dial of the computer-science companion scrolls a list without end: one control sets a
rate, another a place, and any place up to N is reached in about ln(2N) of the rate's time, the end never drawn. It is the
horizon made into a control.

None of this simulates the Cauchy. Together it does something better: it represents directions so that the horizon is a
finite point, and computes only with operations the true Cauchy also supports. A program built that way never meets the
edge that truncation exposes, because it never asks a question whose answer lies past it. That is how the geometry's
abstract gifts, given free in the world, become operational in a machine.

---

## 10. What it comes to

An array, as programmers know it, is a declared object. Its size is held, its index is an amount, its shares are shares
of a known total, and every one of those moves when the world is scaled. That is exactly right for whoever made it.

Read from where one stands, the same array is something else. A read adds one degree of freedom, its standpoint off
the line, and gets exactly two things: a density, the Cauchy laid over the slots by its turn, and a breadth, its own
H, the thumb. It has the whole turn laid over the array at once, not the array. The dual hemispherical vantage (DHV)
can lay any array on the quarter turn and move between slots and ratios by tangent and arctangent, but that drawing
needs N; a read has the turn and its own K slots on it, home to the horizon. Where an N exists it reads N only as N/H.
Where none does, or none could, the sweep is open to a horizon, which is no slope and which the last of the K slots
ends on. At a horizon there is no inside, no outside and no half of any amount, only the two ends 0 and ∞ of the
projective line, the reciprocal that swaps them, and the corner it fixes, with half the heat on each side. The near
and far readings, s and 1/s, multiply to 1 and meet at 1 at the corner; π/2 and 2/π, the DHV's arc over chord and
chord over arc, are what the finished turn gives, and the DHV's.

Holding is how a thing read becomes a thing known whole: the hand holds the back and knows the turn. What cannot be
held (a street, the sky, a list too long to iterate) can still be read, from where one stands, and a program can hold
such a read faithfully: keep directions as pairs, compute with their order, and let the type system keep the declared
N on the world's side. And `a[i]`, the most ordinary expression in programming, is the place where an address meets a
payload, two things that share a point and nothing else. A declaration puts them down as one. A read, from a
standpoint, never could.

---

## Sources

- Euclid (c. 300 BC). *Elements*, Book III, Proposition 20. Translated by T. L. Heath (1908), *The Thirteen Books of
  Euclid's Elements*. Cambridge University Press.
- Gauss, C. F. (1828). *Disquisitiones generales circa superficies curvas*. Göttingen. (The map from a surface's points
  to its normal directions.)
- Koenderink, J. J. (1984). What does the occluding contour tell us about solid shape? *Perception* 13(3), 321–330. (The
  rim as the edge of what is seen.)

The geometry is set out with proofs in *Observation from Somewhere* (archived since 30 October and kept for its proofs; the current account is *Reads and Writes*, rewritten 10 November on R788 with read and write): the reading and the scale test in §9, the one number
the dual hemispherical vantage adds and V, which no read ever has, in §3.8, the corner in §4 ("Why the corner sits at
45°"), the readings as the projective line in §4, the array
picture in §7.3, and what the floor discards in §8. For programmers, the computer-science companion's §6 ("The array")
§3 ("Division by zero"), §5 (index statistics and value statistics), §7 ("What Math.floor throws
away") and §11 ("A dial: scrolling without end").
