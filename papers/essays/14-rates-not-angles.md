# Rates, not angles

*The fourteenth of a series of essays on what can be known from where one stands. Draft, 30 October 2026.*

A carpenter calls a roof "six in twelve": it rises six for every twelve it runs. A road sign says "10%": the road climbs
ten for every hundred it goes. A wheelchair ramp is built to "one in twelve". None of them says an angle. Nobody on the
site needs to know that six in twelve is 26.57°, and if someone asks, the number has to be looked up, or computed by a
function that sums an infinite series. The pitch itself is had at once, with a level and a tape.

The pitch is the reading the earlier essays have called v/h, a direction held as a ratio. The degrees are something
else, a share of the whole turn, and to give one you have to hold the whole turn first. This essay is about the
difference, and its claim fits in one line:

> The dual hemispherical vantage (DHV) has angles; a read has sweeps.

The DHV, informally a blueprint, is classical geometry's view from no standpoint, the whole turn held; it is set beside the read for
comparison, and is not something a read or a write makes.

Three things follow. A rate is always a rate *of* something *per* something: the per is the sweep's, a direction, and the
of is what arrives there, the payload. A hand swept from horizontal to vertical is one facing (in the DHV's drawing, a quarter turn), in two halves: facing V, the near reading s = v/h; facing
away from V, the far reading 1/s. They multiply to 1 at every reading and meet at 1 at the corner. Measured from the
DHV, in angles, against the straight line it holds, the same sweep comes out at π/2 (arc over chord) or 2/π
(chord over arc), and never at 1, the DHV's own rate,
the angle. And the tangent and arctangent,
which convert between a direction and an angle, are the DHV's tools: they need the completed turn. A read runs the
sweep and never needs them.

Put together, this is the Cauchy's framing: it is the sweep over the something. The sweep lays the per, and the Cauchy is
the law of that per, the read's sweep rate counted in readings; the payload is what lies over it. The DHV's rate is
1, its account of the read's sweep π/2 or 2/π (the sweep's total and its inverse, had with the vertical, R1591), and the corner is where the three come together.

**The DHV is transcendental; a read is not.** π is not a read's number. It is the total of a completed half turn (a line's period; 2π an oriented turn's), and
every number with π in it, π/2 and 2/π among them, is the DHV's: the read's sweep as measured with the
whole turn held. A read has one length, the thumb (written H), and has every far thing as a ratio of it, one in two, one in four.
Counting thumbs, two thumbs, four, half a thumb, is a count, and a count is a description laid over things with a size, steps walked
or thumbs laid end to end, each a write; it is not in a read. What one length counted makes is rational. On its readings a read composes by tangent addition, turns
them over and orders them, and that keeps a rational reading rational. An irrational number needs two variables
combined (√2 is the diagonal of h and v), and that is the DHV's; a transcendental one, π, needs the whole turn, and that
is the DHV's again (the sixth section). So a read is taken with the Cauchy and not with the circle: the readings from
home to a horizon never reached, their corner at 1, their spread 1/(1 + s²) up to its total. The total, π/2, and the
normalizing 2/π are the DHV's count of the turn. The sphere on which the read is drawn, every direction about a
point at radius H, one thumb, is likewise the DHV's picture of the read, not anything a read holds.

None of this corrects trigonometry. It says where trigonometry sits.

*Demos: `facing.html` (the facing turns twice as fast as the sweep); `one-read.html` (arc over chord and chord over arc,
their product 1 at every θ); `paths.html` (the turn and its projection, π/2 and 2/π at the horizon); `mountain.html`
("the two vantages" on the thumb's circle); `sweep-zero.html` (a turn counted by itself, and a new zero composed by
tangent addition); `slide-rule.html` (the circular rule: a turn from a new zero against tangent subtraction).*

---

## 1. The of and the per

A rate has two places. Light per square metre, cars per hour, rise per run: there is the thing counted, and the thing it
is counted against. The first is what the rate is *of*; the second is what it is *per*.

For a read the two places are filled from opposite sides. The per is the sweep's. Turned from the standpoint, one
length gives a read its directions in order, one after the next, before anything arrives (the third essay). The of is
the payload: the light, the colour, whatever arrives along each direction. So a rate is always payload per
direction, and the third essay's split between the two is a fraction, the direction underneath and the payload on top: the
per is read, and is geometry; the of is met, the world's things and marks, and is physics.

The two places behave differently when the world is scaled. Scale everything by k and every direction stays where it was,
since a direction has no size. So the per never moves. The of may or may not: a payload compared with another payload
arriving along a neighbouring direction is a ratio and stays put; a payload stated in an agreed unit moves with k, and is an
amount (the first essay). The geometry fixes the per, completely and in advance. What fills the of is the world's.

---

## 2. The hand's two rates

Hold out a hand at arm's length, level, and raise it until it points straight up: a sweep from horizontal to vertical.
How fast does it go?

The dual hemispherical vantage (DHV) has a ready answer. Holding the whole quarter circle at once, it measures the turn by its angle: so much arc
for so much radius, step for step. In the DHV's measure the arc is drawn at rate 1, and the straight line from the
hand's first place to its last, the chord, is a length it holds whole. That 1 is the DHV's rate. It is what an angle
is: arc per radius, read against the completed turn.

A read has no such measure. It has its readings, from its standpoint, in the two halves of one facing. Facing V it has the near
reading s = v/h, V in terms of H. Facing away from V it has the far reading 1/s = h/v, H in terms of V. Together they are the heat map of a single
hemispherical vantage, home to horizon. They multiply to 1 at every reading, s × 1/s = 1, and they meet at 1 at the corner, where s and
1/s are equal.

The DHV, holding the chord and the whole quarter turn, measures the same sweep from horizontal to vertical in
angles, against the straight line it holds, and gets two numbers:

- **π/2, arc over chord.** The DHV draws π/2 of arc over the sweep for the chord's 1. Over it the running value θ/sin θ goes
  from 1 at the start through 1.1107 at the corner.
- **2/π, chord over arc.** The reciprocal, sin θ/θ, goes through 0.9003 at the corner, and reaches 2/π only at the
  horizon, approached and never arrived at.

Neither is 1. Both start at 1, at zero, before any sweeping has happened, and part from it at once. Once the hand is
moving, the DHV's account of it is π/2 or 2/π, never its own 1. The two numbers, multiplied, are 1, at every point of the
sweep and not only at its ends; but neither alone has it, and they do not meet at 1 at the corner. The second essay put
this as two measures each set against the DHV's 1 through the arc, one too long and one too short. In rates it is
plainer: the DHV has the angle, a read has the sweep. That the DHV's two numbers multiply to 1 is
arithmetic, the 1 being also the DHV's number, and not a way of making the angle from sweeps.

None of these rates changes when the world is scaled, and none of them is a rate of anything that arrives. They are the
per, measured against the DHV's straight line: the spacing the sweep gives its directions. They are the frame's own
rates, empty until a payload fills them.

They are also the DHV's numbers, not the read's. Each has π in it, and π is the count of a completed turn. They are
how the DHV, holding the chord and the whole quarter turn, measures the read's sweep. The read's own hold on the same
sweep is the Cauchy: its readings, their order, the corner at 1. It never makes 2/π at all (the sixth section).

---

## 3. The corner, where the three meet

Where is the corner? The second essay found it three ways: the one ratio the reciprocal leaves alone, the halfway point
of the turn, the place where the facing stands square to the chord.

In rates it is where three things come together: the horizontal, the vertical and the 1 of the dual hemispherical vantage (DHV).

**The horizontal and the vertical meet.** As the hand rises, v fills and h empties. Early on v fills fast and h hardly moves; late, h
empties fast and v hardly moves. There is one place where v fills exactly as fast as h empties. That place is the corner.
It is where the two rates trade places, which is why v − h changes sign there at its steepest: the corner is a crossing,
not a turning point.

**Their ratio is the DHV's 1.** At the corner the reading is v/h = 1. At every other reading of the sweep the
reading differs from 1; here, and only here, it agrees with the DHV's rate.

**The DHV's 1 sits between its two numbers.** π/2 and 2/π are reciprocals, and 1 is their geometric mean,
√(π/2 · 2/π). On the logarithm they sit either side of it, ln(π/2) = 0.4516 above and ln(2/π) = −0.4516 below. So the
DHV's rate is the fixed point of the reciprocal that pairs them.

**The facing's two halves are s and 1/s.** Neither π/2 nor 2/π is a facing; π/2 and 2/π are the DHV's sums over the sweep, which is a heat map and is not walked (R1546). Facing V is the
near reading s; facing away from V is the far reading 1/s; their product is 1 at every reading. π/2 and 2/π are the
DHV's sums: the thumb's share h averaged over the DHV's quarter turn is 2/π, the heat 1/(1 + s²) totals π/2, and no read
uses, computes or tends to either, since a read has no V and nothing placed against V (R1524); with V
known, by a write, π and limits are appropriate (R1525). Where the two
sit is the two points of one turn, a point picked one thumb from the point taken and turned about it from home to horizon:
the pick the sweep's centre, the pivot pointing; π/2 the sweep's total and 2/π the law's height at the pivot, both had only
with the vertical (R1110, R1591; essay 26 §7). Face V and
face away from V at the same time and no facing is left: the non-facing,
discrete value of 1 thumb. The 1 between them is also the
DHV's number, the DHV having no standpoint and being neither read nor write (the second essay, §7). The reason is one line: each step of the arc gains v at the rate h,
so the shares, summed over the steps of arc, are all of v; a mean of 2/π over a length of π/2 is 1. Any path from the
one end to the other gives the 1 (the chord 1/√2 over √2); only the split is the turn's. And the 1 never needed π: the
two rates are reciprocals, so with any fraction held for π/2 the product is still exactly 1 (11/7 × 7/11). A read has
the exchange, s × (1/s) = 1; a count has fractions; π itself is held only by the DHV, whole at its limit
(the second essay, §7, "What is free, and what π costs"). The half turn is had the same way with no e or π: the corner is
the quarter turn, i, and two corners are i × i = −1 (the second essay, §9).

One thing does not happen there. The DHV's running rates are not 1 at the corner: arc over chord is 1.1107 and
chord over arc 0.9003. They are 1 only at zero, before any sweeping. The corner is not where the DHV's measures
agree with its 1. It is where the horizontal and vertical balance, where s and 1/s meet at 1, and the DHV's 1
sits between its two numbers.

No 45° was used. "45°" is the DHV's name for the corner, the corner given as an eighth of the whole turn. A read
finds it by the sweep alone.

---

## 4. Twice as fast, from the dual hemispherical vantage

The second essay named one point of the DHV's circle twice. Measured in the DHV's angle, a radius turned about the
circle's centre moves its end one step of arc for each step of turn, and a ray turned about a point of the circle moves
its end two steps of arc for each step of turn (Euclid III.20: the angle at the centre is double the angle at the circumference). Those are the only two places
where the rate is the same wherever the ray points. Anywhere else a step of turn carries the end by 2t/(t + t′) steps of
arc, t and t′ the distances ahead and behind, which changes as the ray turns.

So the inscribed angle theorem, read this way, is a statement about rates: the radius turns twice as fast as the ray.
Both are the DHV's, in angles, and neither is a read.
The square of the second essay, the radius's end point ½(h + iv)², is that twice-as-fast turn written as a point.

A standpoint off the centre and off the circle has no uniform rate, and this is where the circle's own law comes from. Turned
uniformly, its end lands unevenly; twice its rate less the rate from the centre, (2·dθ/dφ − 1)/2π, is the circle's harmonic
measure from that standpoint, the wrapped Cauchy (the thirteenth essay, "One law, four parts"). It is a
combination of two rates, and needs nothing else.

---

## 5. The Cauchy is a speed

The third essay read the Cauchy as the heat of a read's directions: turn uniformly, read each direction as v/h, and the
readings are spread as 2/(π(1 + s²)). Read in rates, that density is a speed.

Per step of turn, the reading s = v/h moves on by 1 + s². Near home, where s is small, it moves about one for one. At the
corner it moves two for one. Past the corner it moves faster and faster, without bound, as the ray goes to the horizon.
The density is the other way round, how much turn there is per unit of reading, 1/(1 + s²), scaled by 2/π so the whole
quarter is one. Where readings go by slowly the turn lingers on them; where they rush, the turn leaves few of them.

Both of the Cauchy's famous features come from this one speed:

- **The median is at the corner.** Half the turn's steps are taken before the corner and half after, since the corner is
  the turn's halfway point. The reading at that halfway point is 1.
- **There is no mean.** To average the readings is to weight each step of turn by the reading it reaches, and past the
  corner the readings outrun the steps without bound. Take the mean of the turn instead, or of the shares, and it exists.

That is the third essay's advice, "to average, average the angle", said in rates: average the sweep's own advance, never
the quantity that runs away from it.

Notice what this speed is a rate of. It is turn per reading: direction against direction, the per against itself, with no
payload anywhere in it. That is the main result of the third essay said in rates. The Cauchy is the spacing of the per,
and so it belongs to the directions, never to what arrives. Said as a heat, it is a continuous weight over the
directions, hottest where the turn lingers and cooling toward the horizon, with nothing counted in it: the turn per unit
of the dual hemispherical vantage's grid, dθ/ds = 1/(1 + s²), which is this essay's per. The heat is given; the paint is met.

---

## 6. The dual hemispherical vantage has angles, a read has sweeps

The tangent turns an angle into a rate: tan θ = v/h. The arctangent turns a rate into an angle. Both cross between two
sides.

On one side is the slope, v/h: a ratio, the thing a read holds, with no circle in it and no π. On the other side is
the angle, a share of the whole turn, and a share of the whole needs the whole: π, the total of a completed half turn.
Angles need π by definition. To evaluate the tangent or the arctangent is to cross from one side to the other, and that
crossing is where π lives.

A read never makes the crossing, and never needs to. What it does do is all on the slope side:

- **It composes.** A new zero composes with the old by tangent addition, s ⊕ t = (s + t)/(1 − st). That is the tangent's
  *addition law*, and a read runs it on readings, never on angles. It needs no π.
- **It orders and flips.** It tells which of two readings is nearer the horizon, and it reads 1/s for s.

So the two vantages turn differently (R1595). The dual hemispherical vantage turns by adding an angle, θ + a, a shift
along the even measure, which needs the angle and so V declared equal to H. A read turns by tangent addition on its
readings, and its even heat map comes out of every such turn unmoved (the map at home, the point i, is carried to i):
the turn moves the paint across the map, not the map. Sliding the map, s ↦ s + c, is not a turn at all but the pivot
moved, parallax (essay 17 §6).

*The Algebra of Discrete Observation*, a paper of this series' archive, put the pairing in four words: algebra kept,
evaluation declined. A read runs the tangent's algebra; it never evaluates the tangent. π is not missing from the
read's world. It is located, on the angle side, and a read does not go there. (That paper also gave its observer
the halving's square root and the constructible numbers; by the ladder below, the square root is already the DHV's,
and the read's own numbers are the rationals.)

The DHV does go there, and is right to. It holds the whole turn, so it can name any direction as a share of it, put a
degree on a protractor, lay an array of N slots evenly over the quarter turn and find a reading's slot by its arctangent
(the twelfth essay). That is construction from the completed turn, and it is the DHV's.

**One variable, two, and the whole turn.** The numbers sort into a ladder by what it takes to make them.

- *One variable makes rationals.* From the thumb alone (its length written H; R1633), adding, counting, taking the length twice or half and taking
  ratios of H to itself give rational multiples of H and nothing else: 1, 2, ½, ¾, the counts of thumbs 2ᵏ. A read's
  operations on its readings stay rational as well: the reciprocal, tangent addition (rational readings compose to a
  rational reading), the Cauchy's shape 1/(1 + s²), the corner at 1. This is the read.
- *Two variables make irrationals.* √2 first appears as the diagonal of a square, √(h² + v²) at h = v = 1: Pythagoras
  combines two independent lengths through their squares, and that needs two axes. It is where the Greeks met
  incommensurability, the side and the diagonal sharing no common measure, and on one line, from one unit, it never
  happens. Bisecting a direction is of this kind: the reading halfway to s is (√(1 + s²) − 1)/s, and √(1 + s²) is the
  Pythagorean length of [1 : s], two variables combined. So the angle's halving is the DHV's.
- *The whole turn makes transcendentals.* π needs the completed turn, beyond any finite combination of h, v and v₂
  (Lindemann, 1882); e, likewise, needs the completed scale (the fifteenth essay).

So the ladder runs: the read, rational; the DHV with several variables, irrational; the DHV with the whole turn,
transcendental. Viète's product of 1593 shows the last two rungs together:

> 2/π = √½ · √(½ + ½√½) · √(½ + ½√(½ + ½√½)) · …

Each factor is the cosine of a halved angle, a square root of two variables combined, and the product closes on a
transcendental only in the limit. It is the DHV's ladder from the corner to 2/π; a read has none of its rungs.
π is not a read's number, and neither is √2 made. And the DHV's 1, the angle, belongs to neither half of the facing: the near reading s and the far
reading 1/s are each a read with a vantage, and the DHV has none.

**What an angle needs.** The same ladder says what each step toward an angle takes. The slope s = v/h needs nothing:
it is the read. The shares h and v with h² + v² = 1 need the other party held at the thumb's one length, the one-length
circle; with them come cos and sin as the shares themselves, √(1 + s²) = 1/h, and the halving, t = v/(1 + h), rational
once the circle is held. The angle θ needs that circle and the turn completed as well, π: an arc over the radius, counted
against the whole. Neither step needs a true breadth or a unit, so neither is an amount in a unit; both are completed joins, the
circle first and π second, held from the DHV. So doubling a turn is the read's, (1 + is)/(1 − is), and
halving one the DHV's.

**Met, not made.** A read still meets irrational directions. A star can lie at v/h = √2, and the Cauchy's own
quartiles are √2 − 1 and √2 + 1. The turn hands every direction to the read, with its heat, the irrational ones
included; it does not make them. Constructing one, or naming it as a number, is the DHV's work.

---

**The arctangent eliminates the sweep.** Of the DHV's tools the arctangent is the one to avoid, and the reason is
this essay's subject. A rate is had at each reading of the sweep, where the read holds it. An angle is a position: a total of
the turn from a starting mark. The arctangent hands over that total as though the place could be gone to directly, a
third of the way to the horizon say, with nothing swept to get there. It cannot be: a direction is had only within its
sweep, with everything between it and home before it. A read has steps, never positions; every sweep resets, and
there is no dial for a position to sit on. So where a constant must be named, name the one sweep's, π/2 or 2/π, before
π, and keep the arctangent for the DHV's formulas.

**Run as code.** A first-person view can be built this way. Turning, projecting, picking and walking call no trigonometric
function: a turn is a half-slope p/q, its rotation the rational pair ((q² − p²)/(q² + p²), 2pq/(q² + p²)), and a heading is
a whole number of such steps. No π enters the loop either; what stays is the one square root, √(1 + s²). The read is
simpler here in the kinds of thing it needs, fractions and one square root with no angle and no transcendental number, and
that simplicity counts for its own sake. It buys exactness: a walk retraced comes back exactly, and scaling the world moves
no slope. It costs growing digits, turns in steps and slower arithmetic, and classical fixes reach the same ends another
way (`thumbs-walk.html`, `sky-city.html`; *Reads and Writes* §9 "Run as code").

The same holds across the laws *Reads and Writes* states. Of 125, 82 carry π or e; restated in slopes and shares, with
fractions and square roots only and checked exactly, 30 of them lose it: projections written as a cosine, a chart whose
relation survives without the angle, and the loops that come back turned. None of the limits loses it. Where π or e stays,
a limit is taken, a chart or a total is itself what is stated, or a whole turn is counted as a period (the PIE, NTN and HLX
runs; *Reads and Writes* §1 "Where π and e are content"; the twenty-third essay, section 8).
On 107 standard formulas the count is 18 (NTX): a textbook's laws mostly carry amounts. Laws that relate directions
and take no limit lose π or e about three times in five on either list (DVA, looked at afterwards).

**An angle is a completion, and a tower hides in it.** Two more differences between the angle and the rate came out of
a pool engine. First, a sine or an arctangent is had only as a limit, a series or an iteration cut off at some precision
with π inside it; a slope or a share is had in a fixed number of steps, fractions and at most one square root. The line
is finite against completed, not algorithm against none: a rate costs arithmetic too, but it finishes. The engine plays
its whole game, every contact, cushion and spin, with no trigonometric call; the angles are the dual hemispherical
vantage's way of writing the game down afterwards. ("The universe does not have a CPU," Tom put it: his reading, since
these essays say how a description is written, not what the world does.) Second, a system's constants, each stated
against the one above, cancel down a tower to one amount at the top (a/b · b/c = a/c); written in angles the same chain
is a sum of angles, each term reached through one transcendental function and read back through another, and the
cancellation happens out of sight. The cushion's contact, quoted with an angle and its sine and cosine, is in rates the
height of the cushion's nose over the ball's radius, s = h/R − 1, and √(1 − s²): one step down from the ball, in view.
The arctangent conflates the sweep to make it look like an index (Tom's words): it folds the sweep from home into one number, so a direction seems a slot gone to. It does that by being an integral, arctan s = ∫₀ˢ du/(1 + u²), the sweep's heat summed from home against its whole: a slope is a relation had where one stands, an angle a total over the fan from home, which is why it reads as an index. "Passed first" means order, not time: a direction is a place in the ordered fan anchored at home, every direction there at once. So the arctangent's index and the angle's hidden tower are one complaint: an angle stands where a sweep's steps should,
and the steps are where the geometry is easiest to see. Whether that matters is a preference; that it is a difference is
not (*Reads and Writes* §1, after "Collapsing the tower is such a law").

What the arctangent hides is what a read is (R1540). A read is the heat map itself, the heat at every reading of the
sweep at once: 1/(1 + s²) counted per slope, highest at home, and hv counted per ratio, highest at the corner, one
heat in two charts. Arctan takes that map and hands back one number, the heat added up from home to one reading, as
though the read were a point on a finished dial. As the read holds it, the map is unnormalized, with no total and no
π; making it a probability takes the sum π/2, the dual vantage's.

## 7. It has been done

This is not only a way of talking. The draw project's Tangent Bridge, the theorem behind its curve format, was proved in
the angle chart, where classical approximation theory already sits, and is executed in the slope chart with the count of
calls to sin, tan and arctan held at zero. Its reconstruction kernel is a rational function of the held slope; the round
trip, exactness at the leaves and the partition of unity were checked that way to machine precision for up to 1,024
leaves. Its fisheye, which the editor's layout computes with tan, was rebuilt from the corner, the halving and tangent
addition alone, value for value, the halving's one square root the only step past the rationals. The format's decoder evaluates no trigonometric function.

The one place a π showed up in its numbers was the worst-case growth of reconstruction error, (2/π)·ln N. Read in the
slope chart, its 2 is the read's, an algebraic integral, and its π is the normalization: "what share of the whole
turn", the whole turn being the thing a read declines. The π was the dual hemispherical vantage's (DHV's) count of the arc, not anything the
read computed. Put generally: trigonometry is the DHV's tool, not a read's activity. The DHV counts the places
read and holds both hemispheres of the turn, and with them describes a read that uses neither.

The DHV's tool rests on a declaration. To have an angle at all it must give the other party's breadth a number, and it
declares V equal to H; that declaration is what makes the unit circle the functions are defined on. A read declares
nothing of V. Its one declaration is its thumb as the median, which lays its near and far fields (the second essay, "Two
declarations, and the one case with none").

Computer science learned the same lesson by accident. `atan2(v, h)` keeps the pair, so it returns the horizon and the quadrant
without dividing; `atan(v / h)` divides first, loses which way the pair pointed, and has nothing left when both are zero. The safe call is the one that does not
cross to the angle before it has to.

---

## 8. The natural world

The claim that started this essay was that the sweep is how things work in the world, and trigonometry is not. Read
carefully, it is a claim about what a turning thing has to hand: a sweep, and what comes along it.

The second claim of this essay sorts the examples. A rate is of something, and the something decides whether it is a
reading. A wheel of diameter 1 rolls π along the road for each turn: road per turn. But road is an amount, so stated that
way it is an amount, the dual hemispherical vantage's (DHV's) angle carried onto the ground. A planet sweeps equal areas in equal times: area per
time, and a time is a clock carried in, so that too is an amount. The rates a read has are of what arrives per direction:
how much brighter one direction is than its neighbour, which directions are painted and which are dark, where along the
sweep the paint changes. Those are payload per direction, compared between directions, and they are unchanged when the world
is scaled. A sunflower following the light, an eye tracking an edge, a hand raised to point: each has its sweep and what
arrives along it.

The earlier essays' rule applies: this is a reading of known physics, not new physics, and nothing here says how nature
computes, or that it computes. What it says is that what a turning thing has is its sweep and what arrives along it, and
that the angle as a share of a whole turn, with π in it, is the record made from the DHV afterwards, once the whole turn is
in hand.

One caution keeps the claim exact. A rate must say what it is per. Per direction, against the sweep's own spacing, a rate
is a ratio of payloads and scale-free. Per second, it carries the clock's unit (radians per second, photons per second),
and moving between the two needs the clock carried in. That gives an amount. Motion says the same (the sixth essay, §2): the
time until a thing arrives, from its growing edge, comes out as a count of the observer's own ticks (a count, unmoved by
scaling or by any change of clock, laid over looks kept, and held by no single read, since a rate of change joins reads; so is ticks per tick),
and in seconds it is an amount, and a speed in metres a second carries two units in.

---

## 9. How the classical thinkers would describe it

Nothing here needs a new picture. Five old ones, each from a different century, already say most of it.

**The *Mechanica*** (Aristotle's school, around 300 BC) opens on the circle as "the origin of every marvel", and says why.
The radius that sweeps a circle has two motions at once, one along its way and one toward the centre, and the two are
never in a fixed ratio. If they were, the end would go straight. The changing ratio is what bends the path into a circle.
The same text holds that points farther out on the radius go faster, which led to the puzzle later called Aristotle's
wheel.

**Newton** (*Quadrature of Curves*, written 1691–92, printed 1704) treats quantities as made by motion, not built from
parts: "Lines are described, and thereby generated, not by the apposition of parts, but by the continued motion
of points … Angles by the Rotation of their Legs." His fluxions are the rates at which such quantities grow, and he
compares them one against another. A fluxion is never alone; it is always one flowing quantity against another.

**Archimedes** (*On the Sphere and Cylinder*, Book I) gives the sphere's numbers. A sphere's surface is four of its great
circles, so a hemisphere is exactly twice the flat disc under it. And slices of a sphere of equal height have equal
areas, the result that lets a globe be wrapped in its cylinder (the hat-box): a sweep up or down a sphere is even in
height.

**Ptolemy** and the astronomers after him kept two systems of coordinates on the sky. Altitude and azimuth are measured
from where the observer stands, against its own horizon and its own zenith. The equatorial coordinates are fixed to the
sky, the same for every observer, a frame that holds the whole sphere at once.

**The navigators** made it practical. Pedro Nunes (1537) showed that a ship holding one compass heading does not sail a
great circle: it sails a rhumb line, a spiral that runs into the pole. Edward Wright (1599) worked out the chart on which
such lines come out straight, the chart Mercator had drawn. So between two ports A and B there are three ways: straight
through the earth along the chord, which no ship can take; along the great circle, the shortest way on the surface, with
the heading changing all the time; and along the rhumb line, one heading held the whole way. And in plane sailing the
navigator never names an angle. It keeps two running counts, the difference of latitude (how far north or south) and the
departure (how far east or west), and reads its course as their ratio from a traverse table.

Three later thinkers come closer still, and the nearest of them is Poincaré.

**Leibniz**, against Newton's absolute space, held space to be "something merely relative", "an order of coexistences, as
time is an order of successions" (the correspondence with Clarke, 1715–16). Shift the whole world, he argued, and nothing
anyone could observe would differ, so the shift is no real difference. Earlier, in a letter to Huygens (1679), he had
asked for an *analysis situs*, a geometry of situation that would treat position directly, by relation, as algebra treats
magnitude.

**Klein** (the Erlangen programme, 1872) said what a geometry is: whatever a group of transformations leaves unchanged.
Change the group and you change the geometry.

**Poincaré** put both to work. In "The Relativity of Space" (*Science and Method*, 1908) he asks us to suppose that in one
night every dimension of the universe became a thousand times larger, our bodies and our rulers with it, and he answers
that nobody would notice: the world would be similar to itself, and what we measure, being ratios, would be unchanged. He
credits the thought to Delbœuf, and goes on to argue that even a deformation that is not a similarity would pass
unnoticed if every body and instrument were deformed with it. In *Science and Hypothesis* (1902) he separates the space an
observer has, "representative space", made of what is seen, touched and moved through, from "geometric space", which is
continuous, infinite, homogeneous and isotropic, the same for everyone. He builds geometry from the observer's own
movements: the object of geometry, he wrote, is the study of a particular group, the displacements an observer can make
and undo. And he held which geometry to use a matter of convention: one geometry cannot be more true than another, only
more convenient.

---

## 10. Our reading of them

Laid side by side, the five say what this essay says, each from one side.

**The dual hemispherical vantage (DHV) goes straight; a read has two motions.** From A to B the DHV has the chord, held whole as 1, the
way through the earth no navigator can sail. A read stays on the surface and has what the *Mechanica*'s radius has:
two motions at once, across and up-down, the navigator's departure and difference of latitude, the read's h and v.
That is the first line of this essay again. The DHV has angles; a read has sweeps.

**How the two motions mix is the rate.** The *Mechanica* saw that a circle is two motions in a ratio that keeps
changing; the navigator's course is that ratio, read from a table, with no angle named. Newton's fluxions are what the
ratio is made of: one flowing quantity against another. In this essay's words, a rate is of something per something,
and the read's sweep supplies the per. Along one great circle from horizontal to vertical, the mix runs at π/2 or 2/π
against the DHV's chord, never at 1.

**Holding the mix fixed is a rhumb line; letting it change is a great circle.** A rhumb line is one reading held: the
same ratio of across to up-down the whole way, a single v/h. A great circle lets the ratio turn. The corner has a
navigator's name too: the course where departure equals the difference of latitude, northeast, the one heading on which
the two motions go equally fast. And Wright's chart, the one that straightens every rhumb line, is the chart OFS
Proposition 5(g) shows keeps every bearing true only when the two directions are drawn at one length.

**A sphere adds altitude, and changes the numbers.** On a circle the DHV compares the read's arc with its chord, and
gets π/2 and 2/π. On a sphere it compares the hemisphere with the flat disc under it, and Archimedes gives the answer: 2 at
once, ½ one direction at a time (the mean of a direction's projection onto the axis, over the hemisphere by area). The
product is still 1, and the DHV's 1 is still their geometric mean, the corner between them. Archimedes' equal slices are
why the up-down sweep is the even one: a sweep uniform in height is uniform over the sphere, which is how the fifth essay's
wedge, the DHV's description of the read's heat map, is laid.

**Altitude and azimuth were always the read's.** Ptolemy's two systems are this series' two vantages. Altitude and
azimuth are measured from a standpoint, against one's own horizon: a read's sweeps. The equatorial frame is fixed to
the sky and holds all of it: the DHV's frame, from no standpoint.

**The closest is Poincaré.** His enlarged universe is this series' first test, scale the world, nearly word for word: a
reading is what survives it; what does not is a write's size or an amount kept about one. His representative space is the read's, and his geometric
space, the same for everyone, is the DHV's cube. His geometry from the observer's movements is the read's two sweeps
of one length; and his group of displacements is Klein's idea applied to an observer, the line that leads to Jaynes, on
whom the main paper builds. Leibniz is the root: space as relations, and a geometry of situation, which is what "situated"
means.

We part from Poincaré in three places. His test is wider than ours: he allows any deformation that every instrument
shares, where a reading survives only a similarity, since a stretch moves the sweep's corner off its median (the one
place the essays let c differ from 1). He takes the choice of Euclidean geometry for a convention; here the read's turn
selects it, the round measure being the only one every turn leaves unchanged, while the DHV's measure is the one left
open (the "two 1's" above). And nothing in him separates the direction from the payload, or the median a read can give
from the mean it cannot.

**What is ours.** Every piece above is classical: the two motions, the fluxions, the hemisphere's 2, the observer's
coordinates, the rhumb line. What this essay adds is the sorting. The straight chord and the angle are the DHV's; the
two motions and their mix are the read's; the mix is a rate, of a payload per direction; and the three numbers 1, π/2 and
2/π, or on a sphere 1, 2 and ½, are the DHV's rate and its account of the read's sweep. The read's own
numbers are the Cauchy's, and have no π in them.

**The DHV's cube, and its sphere of the read.** The picture settles into two shapes, both the DHV's. The DHV's
own is a cube: one number line on each axis, every point three amounts, every edge run at the DHV's rate, 1, nothing
round (the first essay's box). The sphere is how the DHV draws the read: its thumb (H, the length the DHV names), turned every way
from its standpoint, every direction with its heat, no distance on it, the sweeps measured at π/2 and 2/π on a circle and at
2 and ½ over a hemisphere. A read itself holds no sphere, nor a circle: it has a vantage, not a shape. The crossed thumbs are pointed at the mountain
and the read is taken with the Cauchy: its readings on one open line from home to a horizon, in space the two ratios v/h and v₂/h,
never closed, never totalled. From A = (1, 0) to B = (0, 1) there are then three ways, two the DHV's and one the
read's:

| way | whose | length |
|---|---|---|
| along the cube's edges, one axis and then the other | the DHV's number lines | 2 |
| straight across, the chord | the DHV's | √2 |
| round the sphere, the sweep | the read's, as the DHV measures it | π/2 |

The navigator's plane sailing, keeping the difference of latitude and the departure apart, is the cube's way; the great
circle is the sphere's.

**It explains the corner.** Put the sphere inside the cube, both about home, as
`sphere-cube.html` does. Every direction on the sphere lands on a point of the cube, and the read's corner, the direction
[1 : 1 : 1] (in the plane, 45°), lands exactly on a vertex of the cube, where all three of the DHV's number lines read 1.
The corner is the cube's corner seen from the sphere's centre: the one direction in which the read's sweep and the
DHV's equal amounts agree, which is where, in the third section, the horizontal, the vertical and the DHV's 1 met.
The classical ratios between the two shapes hold for both measures at once: a circle in its square takes π/4 of its area
and π/4 of its perimeter, a sphere in its cube π/6 of its volume and π/6 of its surface, and measured in its own
straight-edged norm the square's π is 4 where the circle's is π (Adler and Tanton).

**The cube outside the sphere, and inside it.** There are two placements, both the DHV's. Put the DHV's
unit cube with home at one vertex, its near vertices A, B (and C) on the axes and its far vertex at (1, 1, 1).

- *The cube outside the sphere.* Its circle is the unit circle about home, centred at home, radius 1: it passes
  through A and B, the sweep's two ends, and the cube's far corner stands outside it, at √2 in the plane and √3 in space.
- *The cube inside the sphere.* The sphere round the cube, centred at the cube's middle (in the plane the middle of the
  chord AB), passes through every vertex: home, A, B and the far corner. It is the circle on the chord, Thales' circle,
  which runs through home because the angle at home is square. Its centre belongs to the pair, and home is a point of
  it.

In both, the read's corner direction from home points at the cube's far corner. On the circle round the cube it lands
there exactly: a ray from home in direction d meets that circle at the distance d·(1, 1), which is 1 on each axis and √2
at 45°, so at 0° the ray lands on A, at 45° on the far corner (1, 1), at 90° on B. From the middle that is the radius's
half turn from A through the corner to B; from home the ray's quarter turn. So the cube outside the sphere touches it at
the sweep's ends, and the cube inside the sphere touches it at the corner as well: the circle about home holds the ends,
the circle on the chord holds the corner, and the DHV's cube is what both are drawn against.

**Two 1's, and the corner between them.** The table above gives A to B three lengths, and it is fair to ask which is the
DHV's 1. The answer is that a 1 needs a measure. On one number line there is only one way to measure, and so only one
1, the line's unit. Across two lines a rule is needed to combine them, and each rule has its own 1: the larger of the two
differences (the cube's own measure, by which A to B is 1), the two added (the diamond h + v = 1, by which it is 2), and
Pythagoras (the circle, √2).

| rule for combining h and v | A to B | everything at distance 1 |
|---|---|---|
| the larger of the two | 1 | the cube (in the plane, the square) |
| the two added | 2 | the diamond, the line h + v = 1 |
| Pythagoras | √2 | the circle |

All three agree on the axes: (1, 0) is at distance 1 by every rule, so the sweep's ends, A and B, have one 1 for everyone.
They part most at the corner: (1, 1) is 1, 2 and √2, and in n dimensions the triple corner is 1, n and √n.

The DHV cannot choose among them. Its symmetries are swapping its number lines and reversing their signs, and every
one of these rules is unchanged by both, so the DHV has an exact 1 along each axis and none in between. The read's
turn chooses exactly one: the only measure unchanged by every turn is Pythagoras (up to a scale), which is why the round 1
belongs to the turn. But measuring with it is the DHV's: the round length of a diagonal, √2, combines two variables,
and the circle's and sphere's totals, 2π and 4π, need the whole turn.

And the round 1 sits at the corner of the DHV's two. The cube's measure and the diamond's are dual to each other,
and the round one is its own dual; Hölder's inequality, here Cauchy and Schwarz, ties them together:

> (round)² ≤ (added) × (larger),

with equality exactly when every component that is not zero has the same size: on the axes, and on the corner's diagonal.
At the corner the round √2 is the geometric mean of the DHV's 1 and 2, as √n is of 1 and n. It is the third section's
pattern again, one step smaller: there the DHV's 1 is the geometric mean of its π/2 and 2/π; here the round √2
is the geometric mean of the DHV's two 1's.

So nothing has to be withdrawn, only named. The edge and the sum h + v = 1 are both the DHV's, the same 1 at A and B and
a factor of 2 apart at the corner. The DHV's 2/π, chord over arc, is measured against an edge, one axis filled from 0 to 1;
its π/2, arc over chord, against the chord taken as a diameter (both the DHV's measures, in angles, each with its π); and the chord's
own length, √2, is the DHV's too, two variables combined.

**Two sweeps, three axes.** The hand can be swept two ways, both out from the horizontal: horizontal to vertical, the
altitude, and horizontal to depth, the azimuth. From the DHV these
are three number lines, h, v and v₂, independent, a point three amounts: the cube, which is Descartes' grid, X, Y and Z.
For a read they are two sweeps of one length: the altitude, read as v/√(h² + v₂²), and the azimuth, read as
v₂/h (the DHV names their angles a and ψ, tan a and tan ψ those readings). Every direction is two numbers and no distance, and the two sweeps together reach all of them: the
sphere, in the horizon coordinates Ptolemy's astronomers used.

Going from the read's two to the DHV's three is the DHV's work, and it is where the trigonometry is:

> X = H·cos a·cos ψ, Y = H·sin a, Z = H·cos a·sin ψ.

It needs H and it needs the angles evaluated, which are the two things the sixth section gave the DHV. A read
has its two sweeps; the DHV turns them into X, Y and Z.

Each sweep has its own corner at 45°: for the azimuth the plane v₂ = h, for the altitude the cone v = √(h² + v₂²). The
cube's corner is a third place. The triple corner [1 : 1 : 1] lands on the cube's vertex (1, 1, 1) at azimuth 45° but
altitude atan(1/√2) ≈ 35.26°, inside the altitude's corner cone, not on it. The three axes meet there, and neither sweep's
own corner does. The observer reaches the DHV's cube by parallax: a second standpoint adds the second variable, the
crossings give extents, in the step's own length (by reading alone where the two standpoints are held at once), and
the step put down in an agreed unit gives them as amounts (the sixth essay,
"From one look to two, and to an amount"). The labels are not fixed; they name what the observer is doing. And a sweep even in azimuth and even in height, by Archimedes' equal slices, is even over the whole
sphere, which is why the DHV's numbers for the read's sweep there are 2 and ½.

**In physics.** Relativity's numbers are rates of this kind. β and 1/γ are the two shares of one circle in the unit E,
the clock's rate the rest share of its energy. γ and γβ are the parts of the Doppler factor k that k ↦ 1/k keeps and
reverses, so 1/γ = 2k/(1 + k²), the form of a launch's range, longest at 45°. And Lee's τ̇, a rate of a rate, is
scale-free: −½ under steady braking is stopping distance equal to distance (*Reads and Writes in Physics*
(`../reads-and-writes-physics.md`), §4). The form 2k/(1 + k²) is the heat counted per ratio, and quantum mechanics has
it too: at a pure pair of qubits' slope s it is their entanglement, 2s/(1 + s²), which sets their largest Bell value,
while counted per slope the heat is Born's weight; what is not Born's weight is the arctangent, the heat totalled from
home (§8.4; R1557).

---

## 11. What it comes to

**Five things called 1, kept apart.** This essay has used the number 1 for five different things, and they are worth
naming once. *The dual hemispherical vantage's (DHV's) rate*: the angle, arc per radius, against the completed turn. *The corner*: the reading
v/h = 1, the read's. *The edge*: one number line's unit, the cube's 1. *The sum*: h + v = 1, the diamond's 1. *The
product*: π/2 · 2/π = 1, the DHV's two measures of one sweep multiplied. The DHV's running rates are also 1 at
zero, before any sweeping; that is the start, not a sixth thing.

**The DHV has angles; a read has sweeps.** An angle is a share of the whole turn, measured at rate 1, arc per radius,
against a turn held complete. A sweep is what one length does from its standpoint. It is one facing, the heat map from home to horizon, in two halves, the near reading s facing V and the far
reading 1/s facing away from V, within a single hemispherical vantage; they multiply to 1 at every reading and meet at 1
at the corner. Measured from the DHV, in angles, the sweep comes at π/2, arc over chord, or 2/π, chord over arc.
Never 1. The 1 is the DHV's, and the DHV, held from no standpoint, is apart
from both halves of the facing.

**The DHV is transcendental; a read is not.** π, and every number with π in it, is the DHV's: the count of a
completed turn. A read holds one variable, H, the thumb, and one variable makes only rationals; the irrationals need
two variables combined (√2, the diagonal), and π the whole turn, both the DHV's. A read meets irrational directions;
it does not make them. It is taken with the Cauchy, its readings and their corner at 1; the sphere is the DHV's picture of
the read.

**A rate is of something, per something.** The per is the sweep's: the directions and their heat, given before anything arrives, their
spacing the frame's own rates. The of is the payload, met: the world's things. A rate lays what is met over a read.

**The corner is where two rates meet**, v filling as fast as h empties, and **the Cauchy is a speed**, turn per reading,
the per against itself with no payload in it: which is why it is the heat of the directions and not what arrives.

**Tangent and arctangent are the DHV's tools.** Evaluating either crosses between a direction and a share of the whole
turn, and the whole turn, with its π, is the DHV's. A read runs the tangent's addition law, and never evaluates. Trigonometry is the completion of the sweep, not its equipment, and where the completion is available,
as it is in nearly all of practice, it is a superb tool. It is the DHV's record of what a read does by turning.

The degree on a protractor and the pitch on a roof name the same direction. The carpenter's is the one a read has.

---

## Sources

- Euclid, *Elements*: Book III, proposition 20 (the angle at the centre is double the angle at the circumference).
- Viète, F. (1593). *Variorum de rebus mathematicis responsorum liber VIII*. Tours. (The product for 2/π.)
- Lindemann, F. (1882). Über die Zahl π. *Mathematische Annalen* 20, 213–225. (π is transcendental.)
- *Mechanica* (*Mechanical Problems*), Peripatetic, late fourth or early third century BC; translated by W. S. Hett,
  Loeb Classical Library (Aristotle, *Minor Works*). (The radius's two motions.)
- Newton, I. (1704). *Tractatus de quadratura curvarum*, appended to *Opticks*; its introduction translated by J. Harris
  (1710). (Quantities generated by motion; fluxions.)
- Archimedes, *On the Sphere and Cylinder*, Book I. (The sphere four great circles; a segment's surface.)
- Ptolemy, *Almagest*. (The observer's horizon against the sky's frame.)
- Nunes, P. (1537). *Tratado da sphera*. Lisbon. (The rhumb line is not a great circle.)
- Wright, E. (1599). *Certaine Errors in Navigation*. London. (The chart that straightens the rhumb lines.)
- Leibniz, G. W. (1679). Letter to Huygens, 8 September (the *analysis situs*); and the correspondence with Clarke
  (1715–16), third and fifth letters (space an order of coexistences; the world shifted).
- Klein, F. (1872). *Vergleichende Betrachtungen über neuere geometrische Forschungen* (the Erlangen programme).
- Poincaré, H. (1902). *La Science et l'hypothèse*, chapters III–V (representative and geometric space; geometry as the
  study of a group; convention). (1908). *Science et méthode*, Book II, chapter I, "La relativité de l'espace" (the
  universe a thousand times larger overnight, after Delbœuf).

The words of Leibniz, Poincaré and Newton above are given from memory, in the usual English renderings, and are to be
checked against the texts.

From this series' own record: *The Algebra of Discrete Observation* (`../archive/algebra-of-discrete-observation.md`;
its sections "Trigonometry is the completion, not the equipment", "Trigonometry is an abstraction layer; the observer
sits beneath it", and the fisheye without the tangent); in the draw repository, *The Tangent Bridge Theorem* in its
algebraic form (`papers/tb_algebra.md`: the two charts and their exchange rate, and §7.5, "The coefficient is algebraic;
its π is the normalization") and the format's specification (`papers/tvf.md`, "The kernel is rational, and the decoder
can be trig-free").

The geometry is in *Observation from Somewhere* (archived since 30 October and kept for its proofs; the current account is *Reads and Writes*, rewritten 10 November on R788 with read and write): §2, "Zero, and a new zero" (the turn met, not computed; tangent
addition); §4, "Why the corner sits at 45°", "Why there are two sweeps, and only two" and "Rates, not angles" (arc over
chord and chord over arc, the dual hemispherical vantage's 1, and payload per direction); §7.1 (the uniform turn and the Cauchy). The pool engine with no trigonometric call and one top is in `plans/eng-plan.md` and `plans/pex-plan.md` (`pool-engine.js`); the angle as a completion and the tower it hides, in *Reads and Writes* §1 (R1453, R1454).
