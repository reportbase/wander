# What a count cannot finish: three completions, and what decides between them

*The thirty-sixth of a series of essays on what can be known from where one stands. Draft, 1 December 2026. It gathers
eight tests run on that one day, WOS, CPL, ARC, SEC, PND, DEG, RPT and RGZ, and their places in *Reads and Writes* §9
(R1359 to R1374). Nothing here is new mathematics or new physics: every identity is classical, and the sorting is the
series'.*

A gardener who wants an oval flower bed pushes two pegs into the lawn, drops a loop of string over them, and walks a
stick round inside the loop, keeping it taut. The stick draws an ellipse. Ask the gardener how much ground the bed
covers and there is a short answer: π times the long half-width times the short one. Ask how much edging to buy for the
rim and there is no such answer. Every handbook gives an approximation (Ramanujan's is famous), or a series to be summed
as far as patience allows. The bed's area closes and its rim does not, though the same string drew both.

This essay is about why. It follows eight tests run on one day. Each took a target, wrote out exactly what reaching it
takes in reads, kept writes and counts, and tallied everything else the target asked for. The answer comes in steps:
- what reads and counts reach with nothing left over;
- the two completions everyone knows, π and the logarithm;
- a third kind that length needs;
- where that third kind comes from;
- what decides between the three;
- what a walk of slopes reaches;
- and what one read, by itself, holds.

---

## 1. What a count finishes

*Reads and Writes* §9 lists the ways a sweep is made into larger shapes (R1346): facings joined, a new trace from the same
pivot, a new pivot, more pivots, silhouettes, a count of steps. Each adds one thing the sweep lacks. The question R1348
left open was whether any of them needs more than reads and kept writes.

WOS (`plans/wos-plan.md`) wrote each one out in exact fractions and tallied every angle, trigonometric call, π, square
root and limit it used:
- **A new trace** composes slopes: ½ ⊕ ⅓ = (½ + ⅓)/(1 − ⅙) = 1.
- **A new pivot** places a point from two slopes and one step between them.
- **More pivots** place a U-shaped octagon whole and exactly from four. Each of its corners is hidden from some single
  pivot.
- **Silhouettes** give a polygon's hull from as many looks as it has edges.
- **A count** writes 3 as four strides of 7/10 and two sevenths of one more.
- **Four facings joined** by t ↦ (t + 1)/(1 − t), done four times, return every t to itself.

Every tally was zero. Each way, aimed at a finite target, is a finite cycle of reads and kept writes, and nothing else.

Something else appeared only where the target needed it. One case was the round's total. No rational half-slope but 0
and 1 comes back to its start within 200 composed reads (Niven's theorem in the read's terms). Reads of half-slope 1/m
pass the horizon at counts N with 2N/m above π: 4, 16/5, 79/25, 1571/500. The other case was a curved outline's hull. Tangent
looks at rational points of the circle give a rational area above π at every count, 0.858 above at four looks and
1.8·10⁻⁴ at 256. The two are one number: the curved hull tends to the round's area, π, the total that the joined
facings need.

So the split is by target, not by way. Silhouettes finish a polygon; for a curve they only approach. Whichever way asks
for the round's total meets it only as a limit.

## 2. Two completions

That raised a narrower question: is π the only thing a count cannot finish? CPL (`plans/cpl-plan.md`) tried three more
curved targets, again in exact fractions with every tally zero:
- **The ellipse's area.** The tangent hull from the same rational points is exactly ab times the circle's, so its limit
  is π again. That is the gardener's easy answer: the bed is a stretched disc, and its area is π stretched.
- **A parabolic segment.** Archimedes' exhaustion is short by exactly 4/3·4⁻ᵏ after k steps, and the tangent hull is over
  by exactly 2/(3n²). Yet Simpson's rule on three reads gives the 4/3 exactly. A law stands in for the limit (R864): the
  target's total is a fraction, and one finite rule reaches it.
- **The area under xy = 1 from 1 to 2.** Rational chords bracket it from above and rational tangents from below at every
  count, and no finite rule reaches it. It is ln 2. It is also the same, exactly, on [a, 2a] for every a: a reading,
  unmoved by scaling, just as the turn's share is.

So there are at least two completions, values no fraction is:
- π for the turn;
- the logarithm for the scale.

These are the totals of the read's two charts, the direction and the distance (§5's "π with the direction, e with the
distance"). A curve whose total is a fraction needs neither.

## 3. Length reaches further

ARC (`plans/arc-plan.md`) asked the same of length, and length turned out to reach further than area.

A segment between rational points has length √(a fraction), so a polygon's perimeter needs roots where its area did not.
The circle is the exception. A tangent polygon at its rational points has each side twice the tangent of a rational
half-gap, and the sides compose by tangent subtraction. The perimeter is a fraction with no root at all, above 2π at
every count.

Past the circle:
- **The parabola's arc.** The chords need a root each. Their limit is √5 + ½·ln(2 + √5), a root and the scale's
  logarithm, which an integer-relation search found exactly.
- **The ellipse's rim and the arc of xy = 1.** The rim with half-widths 2 and 1 is 9.68844822…; the hyperbola's arc from
  1 to 2 is 1.13209039…. Both need a root for nearly every side. Neither limit was related to any π, logarithm or root
  in the bases searched (300 digits, coefficients up to 10¹²).

That is the gardener's edging. Length needs at least three kinds of completion: the turn's, the scale's, and the
elliptic. That these lengths are not elementary is classical (Liouville; Schneider 1937). Here it is bounded by a search,
not proved.

## 4. Where the elliptic comes from

The two curves that needed the third kind have something in common.

The ellipse is the one-length circle drawn with two lengths, V = cH with c ≠ 1. The one-length circle is what a read's
single thumb traces when turned (R533); a second length is a write's or a drawing's, never the read's. The hyperbola is
the circle's own rule with the boost's sign, PYK's κ = −1.

SEC (`plans/sec-plan.md`) put this to the numbers:
- **One length (c = 1):** the perimeter is 2π, the turn's alone.
- **Two lengths (c = ½, ⅓, ⅔, 9/10):** the perimeter is related to no π, root or logarithm in the basis searched.
- **The step between is smooth.** (P − π(1 + c))/(1 − c)² tends to π/8, so the departure from the turn's π(1 + c) is
  second order.
- **The elliptic is still a completion of fractions.** It is π(1 + c) times the Gauss–Kummer series, every term a
  fraction in h = ((1 − c)/(1 + c))², and no finite count of its terms closes it.

So the first answer was that the elliptic enters with a second length.

That answer did not survive the next test. A pendulum on a large swing is one length turned, with no second length
drawn anywhere. The ratio of its period to the small swing's is (2/π)·K(k²), where k is half the chord its start spans
in pendulum lengths. (The DHV writes k = sin(θ₀/2) from the starting angle; the read has only the chord.) PND
(`plans/pnd-plan.md`) found:
- **It is a reading.** Scaling the length, the pull or both moves the ratio not at all, and the start alone sets it.
- **It is not elementary.** At the rational starts k = 3/5, 5/13, 8/17 it is related to nothing in the basis searched.
  At a quarter-turn start it is lemniscatic, ½·Γ(¼)²/π^(3/2).
- **It is a count of means completed.** It equals 1/AGM(1, k′), Gauss's mean of two lengths taken again and again: one
  arithmetic mean a fraction, then roots at every step, the gap squaring and never closing.
- **The departure is second order again,** ¼·k².

SEC's sentence held only of the curve. The elliptic appears on one length once the turn is held against something
else, here the swing against the clock's tick.

## 5. What decides: the degree under the root

So neither "a second length" nor "ticks held against the turn" is the cut. DEG (`plans/deg-plan.md`) showed this with
counterexamples on both sides:
- **Ticks, yet π.** A steady turn held against ticks gives π. So does Kepler's period, which runs one orbit against the
  clock: 125π/32 at eccentricity 3/5.
- **Two lengths, yet π.** The ellipse's area, the gardener's easy answer, is π/4 for half-widths 1 and ¼.
- **One length, yet elliptic.** The lemniscate is one length with its turn doubled, and it is elliptic.

What sorted all eleven cases tried was older and plainer: the degree of the polynomial under the square root, counted
after any reduction a symmetry allows. Mathematicians call that the genus of the curve y² = P.

| Degree under the root | Completion | Cases |
| --- | --- | --- |
| nothing, or a quadratic | elementary: π, roots, logarithms | the steady turn, Kepler, the ellipse's area, the parabola's arc |
| a cubic or a quartic | the elliptic, at the modulus the roots set | the ellipse's rim, the lemniscate, the large swing, Duffing's oscillator, the cubic oscillator, the sextic oscillator after u = x² |
| a quintic | past the elliptic | a quintic oscillator, neither elementary nor lemniscatic |

Each elliptic case met its Legendre form at the modulus its roots set, to 10⁻³²⁰, and none related to anything
elementary.

A second length, a swing's uneven rate and a doubled turn are all ways the degree rises. The degree is what decides.
The gardener's area has a quadratic under its root, the rim a quartic. The same string drew both, but they are not the
same kind of question.

## 6. What a walk of slopes reaches

The read has one root, √(1 + s²), the distance along a slope s in thumbs, and a quadratic sits under it. RPT
(`plans/rpt-plan.md`) asked whether that is why the half-slope works so well: every rational slope through one rational
point of a conic meets it again at a rational point.

The search used heights up to 1,000:
- **Genus 0** (the circle, the unit hyperbola, y² = 1 + 4x²). Each of 1,959 rational slopes gave a point, but for the
  poles, and the points up to height N grew as N. The walk fills the curve.
- **Genus 1, two curves.** On the lemniscate's quartic y² = 1 − x⁴, and on y² = x³ − x, the walk found only x = 0 and ±1.
- **Genus 1, a third.** On y² = x³ − 2 it found only P = (3, 5) and 2P: one slope in 1,959 (the tangent) led anywhere at
  all. Beyond the search's reach, the digits of nP grow as about 0.59·n². The points form a finitely generated group
  (Mordell), not a fill.
- **Genus 2.** On y² = x⁵ − x + 1 it found the same five points at every height (finitely many, Faltings).

So the half-slope fills exactly the curves whose completions are elementary, DEG's degree two or less. The elliptic and
beyond are reached by no walk of slopes, only by a completion.

## 7. What one read holds

The last test turned the question back on one read. RGZ (`plans/rgz-plan.md`) asked whether a single read, with nothing
added, is genus 0.

A read's heat on a flat screen square to the look is (1/2π)·(1 + r²)^(−3/2), r in thumbs from the crosshair. A region's
share of it is the share of the read's directions that pass through the region. For the read's own figures the shares
are exact and elementary:
- **A disc about the look** of r thumbs: 1 − 1/√(1 + r²), so 1 − 1/√2 at one thumb.
- **A round cone of directions** of half-slope t: 1 − 1/√(1 + t²), wherever it points. Aimed off the look, it lands on
  the screen as an ellipse, and the share does not change. At t = ½ it was 1 − 2/√5 about (1, 0) and about (3/2, 1)
  alike, to 10⁻⁹¹.
- **Any figure with straight edges:** a sum of arctangents of fractions and roots. The square about the look is
  exactly ⅓; a triangle gives Van Oosterom and Strackee's single arctangent.

Then a circle drawn on the screen itself, off the look: centre half a thumb out, radius one thumb. Its share is
0.26055312…, and at 400 digits it is related to no π, root or logarithm in the basis.

The reason is the degree again. The circle's edge, seen at each heading from the crosshair, sits at a distance with a
root of its own, √(a² − c²·…). That root is nested inside the heat's √(1 + ρ²), and the degree under the root reaches
four.

The cone and the screen's circle look alike: both are round. The cone is round in the read's terms, equal every way
about its own axis of directions. The screen's circle is round in the screen's units, a length measured along the flat
chart. That is a second length drawn on the read's chart, and the elliptic comes with it, just as it came with the
gardener's second peg.

So one read holds genus 0. Its own figures give shares a walk of slopes could reach, finished by at most the turn's
completion. Everything past that, the third kind and beyond, needs something added to the read: a second length, a
clock, a doubled turn, a circle drawn in someone else's units. Linking the test to the read this way is Claude's reading.

## 8. The kills

All eight tests were written with predictions first. Where a prediction failed, it failed by the tester:
- **WOS runs 1–2:** my code. The tally counted the logarithm calls made while printing and comparing with π. Run 3 killed
  nothing.
- **ARC run 1:** my code and my search bound. At 80 digits the integer-relation search found chance relations.
- **PND runs 1–3:**
  - my basis (ln(4/5) is 2·ln 2 − ln 5, so the logarithms were not independent);
  - my quadrature (tanh-sinh stalls at about half the digits on an inverse square root at an end, until u = w² is
    substituted);
  - my precision and a loop.
  Run 4 killed nothing.
- **DEG run 1:**
  - my check (the search returns relations in their smallest whole numbers);
  - a reduction factor (Byrd and Friedman's 259.00 gives 2gK over the whole interval);
  - an oscillator's energy, set above its barrier.
  Run 2 killed nothing.
- **RGZ run 1:** my set-up. Fourteen numbers at 200 digits admit chance relations near 10¹⁴, and one turned up. At 400
  digits there was none.
- **CPL, SEC and RPT** killed nothing.

The one prediction killed on its merits was mine, and it was useful: SEC's "never on one length", which the pendulum
undid.

One lesson runs through the kills. An integer-relation search on n numbers at D digits will find chance relations near
10^(D/n). A "relation found" has to be checked again at twice the digits before it means anything, and "nothing found"
is a bound on the coefficients, not a proof.

## 9. What it does not say

It does not say that any of these values is new. The ellipse's rim, the pendulum's period, the lemniscate and the solid
angle of a tilted disc (Paxton 1959) are all in the handbooks. That they are not elementary is in Liouville, Abel and
Schneider. The genus as the thing that decides is nineteenth-century mathematics. The rational points of curves are
Diophantus, Mordell and Faltings.

It does not prove anything about the values it could not relate. Every "related to nothing" here is bounded by a basis
and a coefficient size.

It does not say the world is genus 0, or that anything natural avoids the elliptic. Pendulums swing wide, and planets'
orbits have rims. It says which acts bring which completions.

It does not take the read–write cycle, the series' central hypothesis, any further than a hypothesis.

## 10. What it changes

It gives one account in place of several facts:
- **What reads and kept writes finish:** whatever has a fraction for its total. Each way of synthesis is then a finite
  cycle.
- **What they approach without finishing:** the totals of the read's two charts, π for the turn and the logarithm for
  the scale.
- **What lies past both:** the elliptic and its kin.
- **What decides between them:** the degree under the root. A read alone has a quadratic there and so stays at genus 0,
  where a walk of slopes fills the curve.

The gardener's two questions come apart cleanly. The bed's area is a stretched disc, with a quadratic under its root,
and π finishes it. The rim's length has a quartic under its root; no count of strides, chords or terms of a series
finishes it, and the handbook's approximations are counts stopped short.

The series has said from the start that π is the DHV's, met by reads and counts only as a limit (R807–R809, R913). The
day's tests add that π is the first of several such completions, and that a read meets the others only when something
is put beside it.

---

## Sources

*Reads and Writes* (`papers/readers-and-writers.md`) §9:
- "The test R1348 asked for" (WOS, R1359–R1360);
- "Is the completion π, or only a limit?" (CPL, R1361–R1362);
- "And for length" (ARC, R1363–R1364);
- "Where the elliptic comes from" (SEC, R1365–R1366);
- "The swing, where it enters on one length" (PND, R1367–R1368);
- "What decides: the degree under the root" (DEG, R1369–R1370);
- "What a walk of slopes reaches" (RPT, R1371–R1372);
- "What one read holds" (RGZ, R1373–R1374).

Plans and runs: `plans/wos-plan.md`, `cpl-plan.md`, `arc-plan.md`, `sec-plan.md`, `pnd-plan.md`, `deg-plan.md`,
`rpt-plan.md`, `rgz-plan.md`, with their scripts and outputs in `runs/wos/` to `runs/rgz/`.

Classical: Archimedes (exhaustion of the parabola); Simpson; Saint-Vincent (the hyperbola's area); Huygens and Legendre
(the pendulum and the elliptic integrals); Gauss (the arithmetic–geometric mean) and Kummer (the series); Ivory; Abel and
Jacobi; Liouville; Lindemann; Niven; Schneider (1937); Byrd and Friedman (the reductions); Diophantus, Mordell, Néron–Tate
and Faltings (rational points); Van Oosterom and Strackee (1983) and Paxton (1959) (solid angles); Ramanujan's
approximation to the ellipse's perimeter.

Earlier essays:
- 2, *One length turned* (the read's one root);
- 15, *What only a writer holds* (π and e as completions);
- 21, *Omega* (the sweep's total);
- 28, *Two statements of one theorem*;
- 34, *The Tangent Bridge, in brief* (the half-slope lattice);
- 35, *The needle and the pencil* (the ways of synthesis).

*Demos:*
- `three-kinds.html`: one rule for turns, boosts and strides;
- `pinhole.html`: the heat on a flat screen;
- `two-points.html`: the pivot and the trace;
- `simplify.html`: where one standpoint's form stops.
