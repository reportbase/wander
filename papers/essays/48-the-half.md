# The half: what Thomas's precession taught

*The forty-eighth of a series of essays on what can be known from where one stands. Draft, 19 December 2026 (Tom:
"write an essay on what thp taught"). It tells what THP found in its two runs (`plans/thp-plan.md`; the runs file §77):
a known number of physics, Thomas's ½, reached by two routes, with what each route pays set side by side. It can be read
alone. It is written in R1690 to R1696's terms: one relation space, h and v; geometry its completion; the vantages
parting at V = H; and a test counted only where it puts the two routes through the read's machinery. The physics is
classical and named where it comes from; the reading is the series' own.*

## A frame that turns without being turned

Take something moving fast, and change its velocity a little, sideways, with no twist at all: a pure push across its
path. Then push it again, a little more round, and again. Each push on its own is straight. Yet after a run of them the
thing's own frame of reference has turned against the frame it started in, though nothing ever turned it. In 1926
Llewellyn Thomas worked out how much: for each unit by which the velocity's direction turns, the frame turns back by
γ − 1, where γ is the usual factor of relativity, 1 at rest and growing without limit toward the speed of light. At
small speeds γ − 1 is half the square of the speed (in units of light's): the half.

That half mattered. Two years before, the electron had been given a spin and a magnetic moment twice what the simple
picture gave it, and with that factor of two the fine structure of hydrogen came out twice too large. Thomas's turning
frame takes back exactly half of the spin–orbit term, and the lines fall where they are measured. The ½ is not a
convention; it is in hydrogen's spectrum, and in every storage ring that measures the muon's magnetic moment.

THP asked how that number is reached, and what reaching it costs, by each of the two vantages the series keeps apart.

## Why the boost, and what it is not

The play here is the boost: velocities composed in relativity. The series has ruled (R1692) that a boost's anchored
pair, an event's time and place, is not a relation space. Relation space is h and v, composed by the turn, and the
boost's law, (s + t)/(1 + st), has the opposite sign; CRV found its curvature −1 against the turn's +1. So THP says
nothing about relation space itself. What it does is put the read's machinery, pairs composed in fractions, to work on
a play that has its own law, and set it against the double vantage's machinery, angles and their functions, on the same
play. Under R1696 that is what a test here may do: measure what each route holds, keeps, loses and pays.

## The single vantage's route: the leftover is a pair

A velocity is held as a half-slope: a point z inside the unit disk, its distance from the centre what relativity calls
tanh of half the rapidity. Its speed is 2|z|/(1 + |z|²) and its γ is (1 + |z|²)/(1 − |z|²): both fractions whenever z
is. A boost by p is held as four entries, 1, p, the conjugate of p, and 1, a two-by-two array with no root in it; the
root that would normalize it is left out, since a pair is read by its ratio.

Two boosts composed are two such arrays multiplied. What comes out is not a boost. It is a boost and a turn, and the
turn sits in the corner entry as the pair 1 + q p̄. That pair is the leftover: two numbers, both fractions, whose ratio
is the slope of half the turn. Nothing in the arithmetic named an angle, a root or π. Run 1 composed 500 random pairs of
boosts this way, and the leftover was exactly 1 + q p̄ in all 500; checked against the double vantage's formula, worked
through rapidities, hyperbolic tangents and arctangents at sixty digits, the two agreed to 4.6·10⁻⁵⁹. The identity is
Ungar's gyration, known; here it is read as a pair kept.

Thomas's step is a special case. Hold the velocity at half-slope a, turn its direction by a small rational turn of
slope t, and compose the boost to the new velocity with the boost back from the old. The leftover's slope, divided by
the velocity turn's slope, is

(1 − γ) / (1 + γt²),

exactly, at every speed, every step and every direction the velocity points in. Run 1 checked it in 180 cases and run 2
in ten more, all exact. As t goes to nothing the ratio goes to 1 − γ, Thomas's rate; and (γ − 1)/β² = γ²/(γ + 1)
exactly, which is ½ at rest. The half is reached without leaving the fractions.

## The double vantage's route: the same number at the end of a series

The double vantage speaks in angles: the velocity's direction turns by an angle δ, the frame by an angle Ω, and Thomas's
rate is the ratio Ω/δ. That ratio is not (1 − γ)/(1 + γt²). It is that ratio passed through two arctangents, and it
reaches 1 − γ only in the limit of an infinitely small step. At a finite step it is off, and the amount it is off is the
arctangents' series:

(Ω/δ)/(1 − γ) = 1 − γ(γ + 1)/3 · t² + γ(γ + 1)(9γ² + 4)/45 · t⁴ − γ(γ + 1)(135γ⁴ + 72γ² + 44)/945 · t⁶ + …

Run 2 checked the first three terms at speeds up to γ ≈ 99.5, the last of them computed before the run and new to the
series; each held. Their pattern is the lesson: the k-th term grows as γ to the power k + 1. The faster the motion, the
more the angle route has to carry to say at a finite step what the slope route says in one fraction. The slope route's
own expansion is only the geometric series in γt², every coefficient an integer polynomial in γ; the angle route's carry
the arctangents' thirds and fifths besides.

Both routes give the same number. That is the expected baseline (R1615): one turn, two charts, every chart-free number
shared. Where they part is what each needs to state it. The slope route states the rate at any step as one rational
function; the angle route states it as a limit, or as a series it must sum.

## The orbit: where π comes in

An electron circling a nucleus turns its velocity through a whole turn each orbit, and the frame precesses by 2π(γ − 1)
an orbit. The single vantage cannot compose that number. Rational turns never close a circle, except by quarter turns
(Niven): however many small rational steps the velocity takes, it never comes back exactly to where it began. The whole
orbit is a total, and a total is declared, with π (R1607, R1639). So the single vantage gives the rate, exactly, per
step; the double vantage declares the orbit, and π enters there and nowhere before. That is the line the series draws
everywhere, falling here in physics: the read's operations close without π, and π is paid once, at a declared whole.

## The cycle: exact, or small

Run 1 ran Thomas's step as a cycle: a thousand steps, each a pure boost in the moving frame's own terms, each step's
leftover kept and the next laid on it. Three ways of keeping were set side by side.

In fractions the frame's turn was kept exactly: after a thousand steps it was the step's pair raised to the thousandth
power, to 10⁻⁶¹, and the half-slope was still exactly ½, a speed of four fifths of light's. The price was the record:
12.55 bits more every step, 12,551 bits by the end, without bound. In floating point, kept as pairs with no function
call, or as angles summed with five calls a step, the size stayed fixed and the drift was tiny, about 10⁻¹⁷ of a radian
a step, under 2·10⁻¹⁴ in all against a total turn of −13.33.

That is the read–write trade in a small case. To keep the leftover exactly is to keep a record that grows with every
write. To keep a fixed size is to lose a little each time. A write that kept one of K slots, the cycle's own way, would
hold the size fixed at log₂ K bits and pay in resolution; THP did not test that, and it is the obvious next question.

## What the kill taught

Run 1 killed one prediction. I had banded the series' t² term with a fixed width, 10⁻⁶, and at high speed the next
term, growing as γ³, pushed past it: at a = 9/10 the gap was 1.8·10⁻⁵. The coefficient was right, and a diagnosis
written after the run showed the gap falling exactly a hundredfold for each tenfold smaller step. The kill stands, as
killed runs do. Run 2, with its own predictions, banded each term by twice the next and held everywhere, the gap sitting
at half the band because the gap is the next term.

It is the same mistake CRV's C5 made: a fixed band on a quantity whose next term grows. A band on a series term should
scale with the term after it. The two kills taught that more plainly than any success would have.

## What it is, and what it is not

What THP shows is a reproduction (R1598): Thomas's ½ (Thomas 1926, 1927), reached by the single vantage's route, with
Ungar's gyration as the composition and the arctangents' series as the gap. None of the numbers is new except the t⁶
coefficient, a classical series written out one term further, and none was expected to be.

What is the series' own is the reading. A composition kept as a pair is exact at every finite step; the same
composition stated in angles reaches the number only through a limit or a series, and its burden grows with the speed.
The whole turn of an orbit is a declared total, the one place π is paid. And keeping a leftover exactly is a record that
grows, where keeping it small is a drift: the two prices of the cycle.

It is not about relation space: the boost is a play, not h and v. It tested no measured data: hydrogen and the muon are
where the ½ is measured, cited, not reproduced here. And in run 2 the angle route was handed the exact leftover and only
turned it into angles; the comparison of composing by each route was run 1's.
