# Reading each other: where the back-and-forth closes, and where it does not

*The thirtieth of a series of essays on what can be known from where one stands. Draft, 17 November 2026. It works
through MUT (`plans/mut-plan.md`, `runs/mut/`): seven predictions committed before any run, six not killed in run 1, the
seventh killed by my code and not killed in run 2. It adds three checks I made while writing (`runs/mut/mut3-checks.py`),
worked by hand first and then checked by a seeded simulation. They are checks, not committed tests, and are marked as
such. The essay is an iteration, not a result: it asks how easily the idea is
handled, and finds that it is not handled easily.*

Two people walk toward each other down a narrow corridor. Each steps aside to let the other pass, both to the same
side. Each sees this, and steps back. They mirror each other again, and for a few seconds they dance, until one of them
stops, or laughs, or says "you go".

Everyone has done this. It is two readers reading each other. Each reads where the other is, and each writes its own
next step from that read. Then each reads the other's write and writes again. Nothing in the rule says when to stop.

In the series' words the two walkers are two standpoints, and what goes on between them goes on between any two things.
No thing reads; a thing is a write (R1679). At each thing's place there is a read, what is read there is the writes of
others, and the thing's own next state is written after it (R1065). There is no write without a read first (R1317,
R1435), and at a thing without life the read has no look, no aim and nothing kept: it is a read of a payload (R1088,
R1632). Below, "A reads B" is short for the read of B at A's place, and a thing's readings are the readings at its
place. Tom took the next step: "every reader / writer is reading and writing each other based on their geometric heat".
Then he named the worry: "this quickly creates infinite computation complexity. but observers don't walk infinity, they
are rational. geometric laws collapse infinite complexity into a inevitable single conclusion." And then the doubt that
this essay follows: "i doubt it is so easily handled."

The order: two readings and two corners (§1), the endless exchange (§2), where it closes (§3), what closed it (§4),
strides, not shares (§5), together or in turn (§6), a scatter on the readings (§7), many things (§8), where there is no
law (§9), laws between systems (§10), facings round a loop and among many (§11), what it leaves (§12), what is
classical and what is ours (§13), and what is still open (§14).

---

## 1. Two readings, two corners

Keep it as small as it can be. There are two things, A and B, a distance d apart. Each has a breadth, H_A and H_B,
which are sizes and so in no read. Each holds out a thumb of its own, t_A and t_B, as a slope.

A reads B as a slope against its own thumb,

  s_A = (H_B/d)/t_A,

which is v over h, with h being A's thumb. B reads A the same way, s_B = (H_A/d)/t_B. Scale the whole world by any
factor, every length together, and neither reading moves. These are reads.

Two things follow at once.

**Each reads the other in its own thumb.** The ratio s_A/s_B = (H_B/H_A)·(t_B/t_A). This is the denominator paradox
(*Each Sees the Other Smaller*): there is one line between them, the same line seen from its two ends, and two readings
on it, each in a private unit.

**Each has its own corner.** A reads 1 at d_A = H_B/t_A, and B reads 1 at d_B = H_A/t_B. These are where each would
like the other to be: at its crosshair, its finest grain, its hottest point. Unless d_A = d_B, the two corners are in
different places, and the two things cannot both have what they want.

## 2. The endless exchange

Give each thing a write. It moves to bring the other toward its own corner, by a fixed share of the gap. A moves; that
changes d; B reads the new d and moves; that changes d again; A reads it. The corridor dance.

Followed one step at a time, this never ends. Each read is of the other's last write, and each write makes a new read
necessary. With N things all reading each other it is worse: every write changes every other thing's read. A record
of the whole exchange grows without bound, which is essay 16's and §6 of *Reads and Writes*'s "a record the size of
what it records" (R1050).

Tom's claim is that this is the problem of the dual hemispherical vantage (DHV), not the things'. At each thing there
is one read and one write a step. None of them walks the infinity. And where there is a law, the infinity is not walked
at all: one expression covers every length of the exchange at once (R864, R871).

## 3. Where it closes

MUT put that to the test in the smallest case, in exact fractions. Work in levels: x = ln d, a = ln d_A, b = ln d_B.
Then A's reading is s_A = e^(a − x). A's write moves x by a share α of A's gap, α(a − x), and B's by β(b − x).

When both read at the same moment and then both write, the whole endless exchange is one line:

  x′ = x + α(a − x) + β(b − x).

That is a contraction toward one point, and its limit is in closed form.

- **With equal shares** the walk ends at x* = (a + b)/2, that is d* = √(d_A·d_B), the geometric mean of the two
  corners. It does so from every start, and the distance from it shrinks by exactly |1 − 2α| every round. That was
  checked in fractions for four shares over forty rounds, with not one round off (M1). At a share of ½ it lands in one
  round.
- **At d*, s_A·s_B = 1.** A reads √(d_A/d_B), B reads its reciprocal, and their product is 1 exactly (M2b). Neither
  thing reaches its own corner. Together they reach the pair's, which is the corner of s × (1/s) = 1.
- **Scaling the world** by e^−7, e^(5/3) or e^40 moved every x by the same amount at every round and no reading at any
  round (M3).
- **With unequal shares** the end is a weighted geometric mean, d_A^(α/(α+β))·d_B^(β/(α+β)), again in closed form. The
  product of the readings is 1 there only when the shares are equal (M4): the one who moves less gets nearer its own
  corner.
- **Five, eight and twelve things on a line**, each wanting each neighbour at its own corner, ended on the one solution
  of a single linear system, solved once in fractions, to 10⁻⁵⁰. That held for shares below a bound read off the
  system itself; above it they diverged (M5).

So far Tom's claim stands as he made it. Infinitely many rounds, one expression, one conclusion, and the conclusion has
the series' own shape: the corner.

The next sections are where I doubt it.

## 4. What closed it

The collapse was not the geometry's alone. It was the geometry's readings plus a write rule that I chose: step a fixed
share of the gap in levels.

The geometry gave the readings, the corners and the scale test. It did not give the rule. Change the rule and the
conclusion changes:
- step a share of the gap in amounts instead of levels, and the same pair ends at the arithmetic mean of the corners,
  not the geometric;
- step by turns instead of together, and it does not end at a point at all (§6).

Each rule is a law, and each law collapses its own infinity. But they collapse it to different places.

By R1065 what is written at a thing is the thing's own, and so is the rule it is written by. So the "single conclusion"
is the geometry's only once that rule is fixed, and what fixes it is not in any read. That is the first place the idea
is harder than it looked.

## 5. Strides, not shares

There is a worse problem with the rule I chose. A share of the gap in levels means multiplying the distance by a
factor: d becomes d·s^α. To do that a walker would need to know d. It does not. It has its reading s and nothing in
amounts (R654: there is no V in a read).

What a walker actually has is a stride, a thing of its own with a size: a write, and its own write. So try the nearest honest
rule. Each steps S·ln s: a stride's worth, scaled by how far its reading is from 1 in levels. Then

  d′ = d + S·ln s_A + S·ln s_B,

which needs no knowledge of d. It rests where ln s_A + ln s_B = 0, at s_A·s_B = 1 again, at the same geometric mean.
So far, good.

But the rest point is now stable only when the stride is short against the distance where they meet. Near it, each
round multiplies the error by 1 − 2S/d*, so the walk settles only while S < d*. I worked that by hand and checked it
(`runs/mut/mut3-checks.py`, d* = 4.4817):
- strides of 0.5, 2, 4 and 4.4 all settle on 4.4817;
- at 4.6, just past d*, the pair never settles and swings between 3.01 and 6.66;
- at 5 it swings between 1.98 and 10.17;
- at 15 the first step carries them through each other to a negative distance, which is nonsense: the rule has walked
  off the edge of its own meaning.

This is the corridor dance exactly: steps too large for the room they are taken in.

So whether there is a single conclusion depends on a stride measured against a distance. That is a comparison of two
amounts, which no read holds and which neither walker can make. A thing that takes small steps settles without knowing
why; one that takes large steps never does, and cannot tell from its reads which it is.

## 6. Together or in turn

Run 1 had a second warning, and I had predicted it, not hoped it away. If the two take turns, A reading and writing,
then B reading A's write and writing, they never meet. They end on a two-cycle. With shares of ½ it runs between
(2a + b)/3, just after A's step, and (a + 2b)/3, just after B's, and stays there for ever. Its midpoint is the
geometric mean, but no write is ever made there (M7). Taking turns is a law too, and it collapses to a pair of places,
not a place.

"At the same moment" is itself the next difficulty. Two things apart cannot read each other at the same moment. Each
reads what arrives, and what arrives left the other a while ago. Simultaneity far off is a convention (R1049). So try
the plainest version: both read the distance as it was one round earlier. I worked out that the walk then settles only
while the share is below ½, against 1 when nothing is late. The check agrees (`mut3-checks.py`):
- at shares of 0.25 and 0.45 it settles on 1.5;
- at exactly 0.5 it cycles for ever;
- at 0.55 it reaches 10⁴² in 2,000 rounds.

Being late by one round halves the room for a write.

POL met this already. Pool balls whose reads of each other came late, at the speed c, came right only when the late
image was carried forward, and the error followed the lateness in ticks. Reading each other is where timing enters, and
timing is not in a read.

## 7. A scatter laid on the readings

Tom's sentence had "based on their geometric heat" in it, and run 1 had every reading exact. The heat itself is the
stage: how a read weighs the ways two things can stand, all at once. It is not a law of how readings scatter, and
nothing about a scatter can be read off it (R1695, R1699). But the same function can be put to a second use, as a
paint, and that makes a test worth doing. Suppose each reading is a Cauchy draw about the true one, with some
half-width, here written g in levels.

So scatter each reading. I worked out where the walk goes. Because sums of Cauchy variables are Cauchy and their widths
add, the walk does not settle at all. It wanders for ever about the geometric mean, as a Cauchy of half-width g·(α +
β)/(1 − |1 − α − β|). For any shares adding to 1 or less, that half-width is exactly g: one draw's own, no matter how
many rounds. The check (`mut3-checks.py`, g = 0.05, 200,000 pairs over 400 rounds) found:
- a median of 1.500 every time;
- a half-width of 0.0501, 0.0500 and 0.0500 for shares of 0.1, 0.25 and 0.5 each;
- 0.1167 at 0.7 each, against the worked 0.11667.

This is the series' oldest Cauchy fact turning up again: averaging Cauchy draws gains nothing (ADR). The exchange does
not narrow where the pair stands. It leaves it exactly as wide as one draw. That is the chosen paint's doing and not
the read's: with a normal scatter and shares of ½, the pair would be narrower than one draw by a factor of √2.

So is this still "one conclusion"? In one sense yes. The whole endless exchange is again one expression: a Cauchy about
√(d_A·d_B) with one draw's width. In another sense no. It is a law of where the pair wanders, not a place where it
stops. The law collapses the infinity into a distribution, and the distribution has no mean. Under this paint the
conclusion is inevitable as a spread, never as a point.

## 8. Many things

With many things on a line, M5 settled, but in a way I had not predicted. The gaps between neighbours settle: each
thing's neighbours end where the one linear solve puts them. But the line as a whole does not settle. At the gaps'
fixed point every thing still moves by the same amount every round: −1.283α, 1.630α and 0.538α for the three chains.
It stands still only if the corners wanted from each side happen to balance. The law fixed the shape and left the place
free: "steps, never positions" (R842), arriving without being asked. That drift is partly my set-up's: things at the
ends have one neighbour, and the steps were in amounts.

On a plane or in space there is a further reason to doubt the easy collapse, and I have not tested it. There, readings
carried round a loop come back turned. Two turns about two axes do not commute and leave a leftover (HOL, BRL, TWG). Three
things reading each other round a triangle are such a loop. Whether their exchange settles, cycles or turns for ever was
open when this section was written; §11 has the answer.

## 9. Where there is no law

Everything above had a law, linear near its rest point, and that is what let one expression cover every round. Not
every exchange has one. Balls of unequal mass colliding on a ring (TWK runs 17 and 19b) leave every free path by the
first unequal contact. After that the state to keep spreads, and no expression in T gives it. Generic chaos (CXB)
spends the start's digits at the rule's own rate. In those cases nothing collapses. The exchange is reached one step at
a time.

Even there no thing walks an infinity. At each there is one read and one write a step, locally, and each carries its
own state. Only the dual hemispherical vantage, trying to hold every thing at once, has the growing record (R1050). So
the infinity was never the things' problem. But "inevitable" belongs only to the cases with a law.

## 10. Laws between systems

Tom then put it as systems: "each system reads and writes. systems interact with each other with reads and writes";
"the combinitorial complexity is massive, but there are laws that collapse that complexity." He guessed a law "somethihng
like Oelher's identity", Euler's. MRL (`plans/mrl-plan.md`) looked for laws that hold among the readings exactly, whatever the
rule, with predictions written first and checked in exact fractions.

Three held as predicted:

- **The product is shared.** For any two systems i and j, s_ij·s_ji = H_i·H_j/(t_i·t_j·d_ij²). Neither's breadth or thumb
  appears alone. This is the denominator paradox's product, now between any pair of N.
- **The ratio is owned.** s_ij/s_ji = q_j/q_i, with q = H·t, each system's own amount, kept about its own breadth (it moves by k when the world is
  scaled). Round every loop of 3, 4 or 5 systems, in the plane and in space, the ratios multiply to exactly 1. There is no
  arbitrage: the ratios come from one number per system, a potential.
- **Euler's −1 is where a fair exchange rests.** With w(s) = (1 + is)/(1 − is), w(s_A)·w(s_B) = −1 exactly when
  s_A·s_B = 1, and nowhere else. Every exchange rule that is odd and strictly increasing (x/2, tanh, x³/3, arctan) has one
  rest point, there. A fixed stride rests on the whole stretch between the two corners, so it has no single conclusion.

One pair of mutual readings gives three things, and pool shows all three. On a table another ball is read at each
ball's place as v = r_B/d, and the other's reading, h = r_A/d, is told there, radii over the distance between centres,
in one unit and so with no bridge (POL). Their product r_A·r_B/d² is shared, the same from either side. Their ratio
v/h = r_B/r_A is the sizes, owned, told once and never changed by play. And their sum decides contact: the balls touch
at h + v = 1, the ℓ₁ cut of the pair's two shares, equal balls at the corner. All three are unmoved when the world is
scaled. Every contact in a game played this way, each ball in its own size, falls on h + v = 1 to rounding, and the
game is the referee's (POL runs 1, 9; POR).

The contact's sum sits beside the circle's squares, h² + v² = 1, and the two are one "fill the 1" for two ways the parts
stand (R1325). In a contact the radii lie end to end on the line of centres, and lengths on one line add; in the circle
h and v are one thumb's legs, square to each other, and their squares add. They agree at the ends and part at the corner,
(½, ½) for two equal balls against (1/√2, 1/√2). The sum joins two readers' readings; the squares are one read's shares.
And the sum stays a sum in every dimension: does a contact in space need a third leg? Deciding whether two balls touch
does not, since the line of centres is always one line (R1326); the engine that finds d from three coordinates is using
the frame. Where the contact points does, two slopes in space, and so does what crosses it, the sliding in the plane
square to the line, where friction, throw and spin act.

The program that plays the table was then audited for where each kind of mathematics sits (ENG, `plans/eng-plan.md`).
The three things above use no angle: contact, the push along the line of centres and the mass ratio call no
trigonometric function at all. Trigonometry comes in once a shot, where a person aims, and the cut in degrees is only
written down for the text. How long a ball slides and whether it bounces are set by the cloth and the balls, which are the writes; the numbers the program holds for them are amounts carried in. What is left
from no standpoint is the bookkeeping that holds the balls together: the world frame, the shared tick, the integrator,
and two jobs I had not predicted, the stop and the order in which pairs are written. Those two came off. Run with no look
over all balls, the game was the same to the bit; with every pair resolved from the tick's start and added together, it
no longer depended on how the balls were numbered, and every challenge was still solved. Where contacts chain within one
tick, as on a break, the fixed step had been choosing the order, not the balls.

Then the same program was asked to run with no angle at all, and to be held by a Tangent Bridge (PEB, `plans/peb-plan.md`).
With the aim kept as a half-slope it does run with no angle: every shot as before, to 10⁻¹², and no trigonometric call.
The bridge was harder. What a shot does across all aims breaks into pieces, one for each run of contacts, and a piece
should be smooth. On the program as it was, it was not: the fixed tick rounds every event to a whole step, and moving the
aim moves the step, so the rest places jumped inside pieces whose contacts never changed. Fixing one rounding showed the
next. Replacing the tick by events, each found at its own moment, removed them all, and the old program turns out to be
the new one's coarse version. Then the pieces' edges are the table's: smooth up to a cushion or a change of order, and a
square root at a graze, on the side where the two balls just touch. That root is the cut's, not the program's. So the
mutual reads were never the trouble; the shared clock, the one thing kept from no standpoint, was. A third of the pieces
still need more leaves than I allowed, and I do not yet know why.

So a collision sorts like this. Before it there are only the two reads, one at each ball. At it, h + v = 1 is the last
read, and what makes it a touch is that a new state is written at each ball. Which way the push goes is a read, along
the line of centres. How it is shared is a read too, the sizes cubed, but only because one material was assumed; a
second material would need the densities, which are amounts. How much speed comes back, the grip of the cloth and every
speed in a unit are amounts too, kept about the balls and the cloth, which are the writes. And when it all happens, for
every ball at once, is the dual hemispherical vantage's (the DHV's): one frame, one tick, one integrator. Where and
which way is read, how much is an amount about the writes, and when is the DHV's.

A cannonball is the other kind of case. In a vacuum its arc is all read, set by the launch slope alone, with gravity
writing only how far and how long; with air, the drag reaches the shape only as one ratio of amounts (CNB). But a real
flight is written by many things at once, all the way along it: the pull, the air, a wind that changes with height, the
ball's spin, and the arc is what they wrote. The ball does not read (R1679): it turns no look, aims at nothing and
keeps nothing. The pull at its place is a read of a payload (R1632), each source's share of the sky there times that
source's amount, the inverse square's form. The gunner reads from the cannon, and one read of the arc cannot sort which
did what. Pool is clean because so little is written between contacts; a flight is written the whole way.

So Tom's guess is right in this sense: the pair's corner of §3 is the reader's form of Euler's identity held between two
systems. It says where a rest can be. Whether the exchange gets there is still §5–§7's question.

The fourth law was the count, and my prediction was wrong. N systems make N(N − 1) readings. I predicted they carry
4N − 5 numbers in the plane and 5N − 8 in space: every breadth, thumb and position, less the scalings, translations and
turns. The exact rank was 4N − 7 and 5N − 11, two and three fewer. I had left out the inversions. An inversion multiplies
each squared distance by one factor per point, and each system's breadth and thumb can absorb its own factor, so no
reading changes. Mutual readings therefore fix the systems' places only up to the conformal (Möbius) maps, whose
invariants are the cross ratios of distances. A second run confirmed the count, and a slip in my factor for the
inversion's null direction (2 where it is 1) was recorded as killed by my arithmetic.

This is a collapse of the kind Tom meant. N(N − 1) readings, quadratic, are carried by a number of quantities that grows
linearly, and the laws that do it are exact. The group that is left over, the Möbius maps, is the same one that keeps the
Cauchy family (R359) and that SRB found behind the boost. All of it is classical (a cocycle, inversive geometry, rigidity
counts); the sorting into a shared product, an owned ratio and the Möbius freedom is ours.

## 11. Facings round a loop, and among many

Two plans took up the loop of three and the many (TLP and MNY, predictions first, exact at 50 digits or in fractions;
the scatter seeded).

**Each thing has its own facing**, a frame that directions are read in at its place. Between two things, the turn from
one's frame to the other's is read from the two mutual directions alone: in the plane ρ = −z_ij/z_ji, the distance
cancelling and so does every other thing. That turn is owned by neither reading; it is the pair's, read from both.

**In the plane the loop closes.** Round a triangle the three turns multiply to exactly 1, in three private frames, and
the three things' own readings of the angle each sees multiply to exactly −1: Euler's −1 is the triangle's angle sum
(Euclid I.32), read with no shared frame. Both rules I tried (each turning toward both neighbours, or toward its next
neighbour only) bring the frames to agree, at the rates 1 − 3α and √(1 − 3α + 3α²) a round. The six mutual bearings
carry 5 numbers in the plane and 11 in space: everything but one turn, the translations and one scale.

**On a sphere the loop comes back turned, by the area.** The turns round the triangle add to its spherical excess, the
same in every frame, changing sign with the loop's order (Girard, Gauss–Bonnet). Then the two rules part. The mutual rule
stops with every edge left disagreeing by S/3: no drift, no agreement. The one-way rule never stops: at rest every frame
turns α·S/3 a round, for ever. Scaling the whole world moves nothing, since the excess is area/R², the triangle against
the sphere's radius. So the leftover needs a size, the radius of curvature, which no read gives; in the plane there is
none, and none is left. (T5 was killed by my code: my tangent was right only on a unit sphere. Run 2's T5′ was not.)

**Among many, facings split in two.** The edge turns between N things are a part made of each thing's own facing, which
an exchange of turns can remove, and a part made of the loops' leftovers, E − N + 1 of them, which no exchange touches
(a classical decomposition of edge data). On a sphere each leftover is its loop's excess; in the plane every one is zero.
A mutual rule on any graph keeps every leftover, removes the rest, and stops, at the rate the graph's Laplacian sets. A
one-way ring cannot stop: its frames turn α·S/N a round for ever.

**The scatter grows with the many.** With §7's Cauchy scatter laid on every reading, a chain's gaps stay Cauchy,
centred where the noiseless chain rests, their half-width γ·Σ_k |row of M^k·B|, the stable law passed through the
linear rule. The pair keeps exactly one draw's width (for shares adding to 1 or less). A chain does not: its gaps are
2.7 to 12.6 draws wide, narrowest at the ends, widest in the middle, wider as the chain grows. Each gap is spread by
every draw in the chain, passed along it. (B1 was killed by my tolerance: I asked the medians for 0.02γ against a
sampling error of up to 0.06γ. Run 2's B1′, at four standard errors, was not.)

The theorem underneath is Gauss–Bonnet, and it sorts the same way. As usually stated it holds the region whole, its
curvature added up over the area equal to what the boundary falls short of straight, a total from no standpoint (the
dual hemispherical vantage's). The same fact from inside the loop is smaller: each edge's turn is two
reads, composed in order round the loop by the slope rule (s + a)/(1 − sa), and the only question is whether the loop
comes home. That composing needs no angle and no π (HLX found a loop's leftover rational in its half-slope squared), but
it does need the edges taken in order, so a loop is reads held together across standpoints, or one standpoint's looks
kept. Essay 13 §4 has it for a direction carried round a loop.

So the loop that §8 doubted does what curvature lets it. Where no size enters, the exchange of facings settles, as the
pair's did. Where one does, the loop keeps a leftover that belongs to no thing: a mutual exchange stops short of
agreeing, and a one-way exchange turns for ever. Among many, each thing's own facing is the part a rule can settle; the
leftovers and the scatter are not, and the scatter grows with the number reading each other. The sorting (R1071): the
turn on an edge is two reads, each facing its thing's own write, a loop's leftover the world's curvature, which a read
meets and a size sets.

## 12. What it leaves

The doubt was right. Taken together:

- **The readings and the corners are the geometry's.** So is the shape of the answer when there is one: the pair's
  corner, s_A·s_B = 1, at the geometric mean. Every rule above that came to rest at all came to rest there or at a
  weighted version of it.
- **Whether there is an answer is not the geometry's.** It depends on how each thing writes (shares or strides, in
  levels or amounts), on timing (together, in turn, late), and on the size of a step against a distance. None of those
  is in a read, and by R1065 each belongs to the thing.
- **When there is an answer and the readings scatter, the answer scatters too.** With readings drawn from a Cauchy, a
  paint chosen for the test, the exchange collapses to a law of where the pair wanders, as wide as one draw, never
  narrower.
- **When there is no law, there is no collapse,** only steps, each finite.

So I would restate Tom's sentence. Geometric laws collapse the infinite exchange into a single conclusion where the
writes are small, timely and in proportion. The conclusion is then the corner, or, where the readings scatter, a spread
about it. Otherwise the exchange cycles, drifts or wanders, and no read tells which case it is.

## 13. What is classical and what is ours

All of the mathematics is classical:
- a linear fixed-point iteration, its rate and its stability bound;
- a delayed iteration's characteristic roots;
- the stability of a nonlinear map at its rest point;
- the Cauchy's widths adding under linear combination;
- the geometric mean of two corners, which is the denominator paradox's and parallax's;
- a cocycle with a potential, Möbius composition, and the conformal group's cross ratios.

None of it is a new result. But, as Tom put it, "Classical gives the tools, not the full explanation of what they mean,
or how they combine." Each tool above is proved and used in its own field. What is ours is what they mean here and how
they combine: the sorting.
- the readings and the corner as the geometry's;
- the rule, the stride and the timing as each thing's own;
- the scatter, a paint, as what makes the conclusion a distribution;
- the infinity as the dual hemispherical vantage's;
- the shared product, the owned ratio and the Möbius freedom as one account of many systems reading each other, with
  Euler's −1 as the place a fair exchange rests.

## 14. What is still open

- **Loops.** Answered in §11 (TLP): in the plane the loop closes and the exchange settles; on a sphere it comes back
  turned by the excess, a mutual rule stopping short and a one-way rule turning for ever. Left: moving things, where the
  loop is the Thomas–Wigner turn (TWG), under an exchange.
- **Which rule.** Is there a reason, from the geometry, for one write rule over another? Or is the rule always the
  things' own?
- **Steps from reads alone.** Can a thing keep its steps short against a distance it cannot read, for example by
  stepping in proportion to how fast its reading changes, which is τ, the time to contact (essay 6 §2)? Lee's τ̇ ≥ −½
  says something like that already for one thing approaching another.
- **The scatter in the many.** Answered in §11 (MNY): a chain does not keep one draw's width; its gaps are 2.7 to 12.6
  draws wide and widen with N. Left: whether a rule can be chosen that keeps one draw's width among many, and at what
  cost.

Each of these should be a plan with its predictions first, before anything here is carried into *Reads and Writes*.

---

## Sources

- Tom, 17 November 2026: "each observer reads / writes. than reads / writes. etc. so every reader / writer is reading
  and writing each other based on their geometric heat."; "this quickly creates infinite computation complexity. but
  observers don't walk infinity, they are rational. geometric laws collapse infinite complexity into a inevitable single
  conclusion."; "We should explore this somehow with H V and h v."; "each system reads and writes. systems interact with
  each other with reads and writes."; "the combinitorial complexity is massive, but there are laws that collapse that
  complexity."; "Classical gives the tools, not the full explanation of what they mean, or how they combine."; "All of this is classical, it just iteration over the
  same core ideas to organize them."; "lets iterate this in an essay first. i doubt it is so easily handled."
- `plans/mut-plan.md`; `runs/mut/mut.py`, `mut2.py` (outputs `mut-run1.txt`, `mut-run2.txt`); `runs/mut/mut3-checks.py`
  (output `mut3-checks.txt`), checks made while writing, not committed predictions. `plans/mrl-plan.md`;
  `runs/mrl/mrl.py`, `mrl2.py` (outputs `mrl-run1.txt`, `mrl-run2.txt`). `plans/tlp-plan.md`; `runs/tlp/tlp.py`,
  `tlp2.py` (outputs `tlp-run1.txt`, `tlp-run2.txt`). `plans/mny-plan.md`; `runs/mny/mny.py`, `mny2.py` (outputs
  `mny-run1.txt`, `mny-run2.txt`).
- *Each Sees the Other Smaller* (`papers/denominator-paradox.md`); *Reads and Writes* §1 "Whose writes", §6 "A record the
  size of what it records". Essay 6 §2 (motion from reads), essay 16 (K, not N), essay 22 §10–§11 (TWK runs 15–19),
  essay 21 §9 (chaos).
- POL (`plans/pol-plan.md`, runs 3–4: reading late), ADR (`plans/adr-plan.md`: averaging gains nothing), HOL, BRL, TWG
  (loops that come back turned), TWK runs 17 and 19b, CXB.
- SPN rulings cited: R654, R842, R864, R871, R1049, R1050, R1065, R1068, R1070, R1071, R1072, R1073, R1075.
