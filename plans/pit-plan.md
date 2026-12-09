# PIT: where does π enter?

9 December 2026. Tom: "It's not a small reformulation,  it's the pi free version of geometry."; "Shv does require a
reimagine of the cauchy.  I think that's why we are different"; "yes, record it and proceed" (R1600). DIF found that
the SHV changes no number; R1600 states what it is instead: the π-free geometry carried into physics by the Cauchy
reimagined as the stage, π entering only where a total or a V is declared. This run tests that claim on the results DIF
classed S (the textbook's number by construction), the ones where a π-free claim has something to say. Desk work on
exact statements, no data. A reproduction (R1598): each result is known; what is tested is where π enters it.

## Known beforehand: the π-free geometry already in print

Wildberger, *Divine Proportions: Rational Trigonometry to Universal Geometry* (2005; from memory, not checked in this
run): quadrance (squared distance) and spread (for two lines, the squared sine of the angle between them, as a rational
function of their directions) replace distance and angle; the theorems (the triple quad formula, the spread law, the
cross law, the triple spread formula) are polynomial identities, valid over any field not of characteristic two, with no
angle, no transcendental function and no π. *Reads and Writes* §1 already sets it beside the read: his spread of two
lines is v²/(h² + v²) and his cross h²/(h² + v²), the read's two shares. What it does not have:
- **no even weight on directions.** Spreads do not add (three spreads meet by the triple spread formula, a polynomial,
  not a sum), so there is no measure on directions that a turn leaves unmoved, and so no answer to how an even spread
  lands on a line or a plane, which is where the physics in this paper starts (§1.1, "Why the Cauchy: two routes").
- **no standpoint.** Every line is held at once (the DHV's standpoint, R&W §1): no vantage, no heat, no horizon.
What the SHV adds (R1600): the even weight, as the Cauchy reimagined, the heat 1/(1 + s²) with no constant, read whole
from one place. Its form is π-free; its total over a half turn is π. That is the claim tested here: that the π the
physics needs comes in only through a total or a declared V, never through the geometry or the heat itself.

## Units and classes (fixed before any unit is classified)

The 39 units DIF classed S (`runs/dif/units.md`: U5–U17, U19, U20, U22–U39, U41, U42, U45–U48). For each, every π, 2π,
4π or π-valued quantity in the result as the unit states it (including π inside a named constant), and for each such π
one class:
- **T, a total.** π is the total of the even weight over a turn, half turn, sphere or hemisphere (a normalization, a
  whole solid angle 2π or 4π, Ω), or an area or count obtained by totalling it.
- **V, a declared V.** π enters with V = H, the unit circle, an angle, a period in radians, or a trigonometric function
  of an angle.
- **C, a convention.** π inside a constant's definition by convention (ħ = h/2π, ε₀, μ₀, Gaussian against SI units, a
  frequency in radians per second against cycles), removable by choosing the other convention.
- **O, otherwise.** π that is none of these: it enters through the geometry or the heat itself, or its source cannot
  be named.
A unit with no π at all is **N**.

## Predictions

- **P1.** No π is classed O. From R1600: the geometry and the heat are π-free, so π comes only from a total, a declared
  V or a convention. Killed if any π is classed O by the agents and stays O after my reading.
- **P2.** At least a third of the 39 units are N or hold only T-class π: the stage's own results (shapes, ratios,
  medians, quartiles) need no V. Killed if fewer than 13.

## Method

As DIF: two fresh agents, each given only `runs/dif/units.md`, the list of the 39 units (split U5–U27 and U28–U48), and
this section's classes verbatim, write `runs/pit/class-1.md` and `runs/pit/class-2.md`: for each unit, each π it
carries, its class and one line naming its source (which total, which V, which constant). I read every O against the
paper and its plan and record my reading beside it; the agents' classes are counted.

## What would follow

P1 not killed: R1600's claim holds on the paper's results: π enters physics here only as a total, a declared V or a
convention, each named. P1 killed: each O is a place where the geometry or the heat itself carries π, and R1600's
statement is to be narrowed there (for Tom).

## Results (9 December 2026; `runs/pit/class-1.md` (U5–U27), `runs/pit/class-2.md` (U28–U48))

| | U5–U27 (21) | U28–U48 (18) | all 39 |
| --- | --- | --- | --- |
| N, no π | 3 | 7 | 10 |
| every π a total (T) | 8 | 2 | 10 |
| any V | 5 | 9 | 14 |
| any C | 5 | 2 | 7 |
| any O | 1 (U9) | 0 | 1 |

(A unit can hold V and C both; the rows other than N and all-T overlap.)

**The O, read.** U9 (a Brownian walker from height h lands as the Cauchy of scale h; the passage times have no mean).
The landing's 1/π is the even weight's total (T). The agent's O is the √π of the first-passage (Lévy) law
h/√(4πDt³)·e^(−h²/4Dt), the Gaussian heat kernel's total over the line: not the even weight's, not an angle, not a
convention. What the unit states, that the passage times have no mean, needs only the law's t^(−3/2) tail, not its
constant; but the class is set by the π's source, and the Gaussian's total is none of T (the even weight's), V or C.
It stays O.

**Borderline, recorded.** The second agent classed two π as T that the letter of T would make O: U39's πL (the
hemisphere's projected solid angle, the total of the faced law 1/(1 + s²)², Lambert's) and U41's 1/π in ζ's law
1/(π(1 + |ζ|²)²) (the Fubini–Study measure, Born's weight's total). Like U9's, each is a total of a law laid on the
stage (a face, a Gaussian), not of the stage itself. Counted as the agent classed them; by the letter O would be 3.

- **P1 KILLED**, by U9, and by the letter by U39 and U41 too. π enters the paper's results only as a total, a declared V
  or a convention, but "a total" has to include the totals of the laws laid over the stage (the Gaussian of a
  diffusion; the faced law of Lambert and Born), not only the even weight's. R1600's "π enters only where a total or a
  V is declared" holds if the total may be any law's; it does not hold if it means the stage's alone.
- **P2 not killed.** 20 of the 39 units (13 needed) hold no π or only totals: the stage's own results need no V.
- Not predicted, seen: V is the most common source (14 units), and it is nearly always a period in radians (Poisson
  summation's 2π, Kepler's 4π², a phase 2πnd/λ, a rate per orbit) or an angle the result is stated in; C is ħ, the
  rationalized 4π of Gauss's law, an angular wavenumber, and the parsec.

**What it says.** No π in the paper's physics comes from the geometry or the heat itself: each is a total, a declared V
(mostly a period in radians) or a convention. The prediction was killed on its wording, which allowed only the stage's
own total: three π are totals of laws laid on the stage, the Gaussian's √π and the faced law's π. Whether R1600 is to
say "a total of any law laid on the stage" is for Tom.
