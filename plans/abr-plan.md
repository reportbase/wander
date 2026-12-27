# ABR: Brewster on an absorbing material, where the exchange breaks

*Plan written 5 December 2026, before any code. SPN R1490. Tom: "Yes", to the absorbing-material Brewster test after BLS
(R1487, R1488), framed as the twin of CNB's air-drag ratio β.*

## What is tested

BLS found Brewster's angle to be the exchange: on a lossless material the p-reflection vanishes exactly when the incident
and refracted slopes multiply to 1, t₁·t₂ = 1, at tan θ_B = n, in fractions with no angle and no π. A real material
absorbs: its index is n + ik. The question is how the exchange gives way.

The framing is CNB's. There, air entered a cannonball's flight only through one ratio of two writes, β = v₀²/(gL), and
moved the best slope off the corner by an amount set by β. Here the material's loss enters only through κ = k/n, the
loss over the index, a ratio unmoved by scaling (wavelength, every length). κ is the extra write that breaks t₁·t₂ = 1.

## Derived by hand before any code

Incidence from vacuum, angle θ from the normal, c = cos θ, s = sin θ, w = √(n² − s²) (the branch with Im w ≥ 0 when n is
complex), r_p = (n²c − w)/(n²c + w) (Born and Wolf's sign).

At a real n and its Brewster angle (tan θ = n): c = 1/√(1 + n²), w = n²c, so r_p = 0 and the denominator is 2n²c. Its
derivative in n there is (2nc − n/w)/(2n²c) = (n² − 1)/(2n³). Give n a small imaginary part, n ↦ n + ik. Near θ_B,
r_p ≈ A·(θ − θ_B) + i·k·(n² − 1)/(2n³) with A real, so |r_p|² is least at θ − θ_B of order k² and there equals
(k(n² − 1)/(2n³))². In κ = k/n:

  R_p,min ≈ ((n² − 1)/(2n²))²·κ²,

and against the s-wave there, R_s = ((n² − 1)/(n² + 1))²,

  R_p,min / R_s ≈ ((n² + 1)/(2n²))²·κ².

So the floor R_p reaches is second order in the loss, and the angle of least R_p moves only at second order.

## Method

Exact where the claim is exact (sympy), mpmath at 50 digits elsewhere. n in {3/2, 2, 7/2, 4} (glass to silicon's real
part), κ from 10⁻⁴ to 1 in decades and at 0.3. The minimum over θ found by solving dR_p/dθ = 0 (findroot from θ_B).
Stage 2 (measured data) only after stage 1, and only if a material is found with n, k and an angle-resolved
p-reflectance measured independently (see below).

## Predictions (fixed now)

### Stage 1, exact
- **A1 (one write).** R_p(θ) depends on the material only through n and κ: scaling n's and k's units together (both are
  ratios already) and every length moves nothing; written in t₁ = tan θ, n and κ, R_p is algebraic with no angle.
- **A2 (no zero).** For every κ > 0 and every θ in (0°, 90°), R_p > 0: r_p = 0 would need tan²θ = n² with n² not real.
- **A3 (the floor).** R_p,min / [((n² − 1)/(2n²))²·κ²] → 1 as κ → 0 at each n, its departure from 1 falling at least as
  fast as κ.
- **A4 (the shift is second order).** (tan θ_pB − n)/κ² tends to a finite limit at each n as κ → 0. Its sign and size
  are not predicted.
- **A5 (against R_s).** R_p,min / R_s(θ_pB) → ((n² + 1)/(2n²))²·κ² likewise.
- **A6 (the exchange broken at first order).** At θ_pB the slope product t₁·t₂ (t₂ the complex refracted slope
  t₁/√(n² + (n² − 1)t₁²)) departs from 1 by an amount proportional to κ: |t₁t₂ − 1|/κ tends to a finite non-zero limit.
  So the floor R_p,min is the square of the exchange's breaking.
- **A7 (where the law stops).** The leading form of A3 is within 10% of R_p,min for every κ ≤ 0.1 at all four n, and
  more than 10% off at κ = 1 for at least one n (a metal-like loss, where k is the index's size).

Kill conditions: each by its own number. A3's "at least as fast as κ" is killed if the departure at κ = 10⁻⁴ is more
than 10⁻³ at any n.

### Stage 2, measured (planned, not designed)
Wanted: one material (a semiconductor such as silicon or GaAs in an absorbing band, or a metal) with n and k measured by
one method and p-reflectance against angle measured by another, with stated errors. The prediction would be the depth and
place of the minimum from n and k alone. If only n, k tables exist (refractiveindex.info, Palik) and the reflectance has
to be read off a figure, that is said, and the test is weaker; if no such pair is found, stage 2 is not run.

Known beforehand, and classical: the pseudo-Brewster angle and the non-zero minimum of R_p on absorbing media (Humphreys-
Owen 1961; Azzam and Bashara's *Ellipsometry and Polarized Light*, 1977), and that the minimum is second order in the
loss. The closed leading form above was derived here and not looked up first; it may well be in print. What is ours is
only the sorting: κ the one extra write, the floor the square of the exchange's breaking.

## Runs

### Run 1 (5 Dec 2026; `runs/abr/abr.py`, output `runs/abr/run1.txt`, stage 1, exact and 50 digits): nothing killed

- **A1 not killed.** r_p written in t₁ = tan θ, n and κ has no angle in it (sympy).
- **A2 not killed.** n² has imaginary part 2κn², so tan²θ = n² has no real solution for κ > 0; R_p,min > 0 at all 24
  (n, κ).
- **A3 not killed.** R_p,min over ((n² − 1)/(2n²))²·κ² departs from 1 by 5·10⁻⁸, 1·10⁻⁸, 2·10⁻⁹ and 3·10⁻⁹ at κ = 10⁻⁴
  (n = 1.5, 2, 3.5, 4), falling as κ², faster than the plan required.
- **A4 not killed.** (tan θ_pB − n)/κ² tends to 0.08333, 0.5, 1.46429 and 1.75. Post hoc these are (n² − 2)/(2n) to every
  digit printed: the angle of least R_p moves outward for n > √2 and would move inward below it.
- **A5 not killed.** R_p,min/R_s over ((n² + 1)/(2n²))²·κ² tends to 1 at every n.
- **A6 not killed.** |t₁t₂ − 1|/κ tends to 1.44444, 1.25, 1.08163 and 1.0625: post hoc (n² + 1)/n². With A3 this gives, to
  leading order, |r_p,min| = ½·|r_s(θ_B)|·|t₁t₂ − 1|, since (n² − 1)/(n² + 1) is the lossless r_s at Brewster (BLS): the
  floor is half the s-amplitude times the exchange's breaking.
- **A7 not killed.** The leading law is within 4.9% for κ ≤ 0.1 at all four n (worst 1.048 at n = 1.5), and off by 72%,
  4%, 23% and 25% at κ = 1: more than 10% at three of four n.

**What stands.** On an absorbing material the exchange t₁·t₂ = 1 is broken at first order in κ = k/n, with coefficient
(n² + 1)/n², and the p-reflection's floor is its square: R_p,min ≈ ((n² − 1)/(2n²))²κ², equivalently |r_p,min| ≈
½·|r_s|·|t₁t₂ − 1|. The angle moves only at second order, by (n² − 2)/(2n)·κ² in the slope. All of it depends on the
material through n and κ alone; the leading law holds to 5% up to κ = 0.1 and fails at metal-like losses. As with CNB's β,
one ratio of two writes moves the best point off the corner. Classical in substance (the pseudo-Brewster angle); the two
closed forms (n² − 2)/(2n) and (n² + 1)/n² were found after the run and not looked up. Stage 2, measured data, not yet run.

### Note (5 Dec 2026, after run 1): prior work, searched once

A fresh agent's search (five web searches, snippets mostly; Azzam's full texts returned 403) did not find either closed
coefficient, (n² − 1)/(2n²) for the floor or (n² − 2)/(2n) for the slope's shift, nor the sign change at n = √2, nor
the slope product's (n² + 1)/n². Seen: Azzam 1983 (JOSA 73, 959; the exact minimum condition), Kim and Vedam 1986 (JOSA
A; the exact pseudo-Brewster angle), Humphreys-Owen 1961 (an exact analysis), arXiv:1904.10075 (opened; a k² correction
for a film on an absorbing substrate, its coefficient the film's). Unread and likely to settle it: Azzam's
dielectric–conductor approximations, Azzam and Bashara, Lekner's *Theory of Reflection*. So the two coefficients are
"found after the run, not found in print in one shallow search", not new.

## Stage 2, designed (5 Dec 2026, after run 1, before any data was looked for; Tom: "Go")

### What can fail

Stage 1's forms are consequences of Fresnel's equations, so on their own they cannot fail. What can fail is the step from
a material's tabulated n and k to a measurement made another way on that material: if the dip's depth and place, worked
out from n and k alone, miss the measured ones, either the tables, the Fresnel model of a real surface (oxide, roughness,
anisotropy) or the leading forms fail there. The test uses the depth of the dip as a *read* of the loss: to leading order
the dip's floor gives κ = k/n with no other number than n.

### Quantities

Ellipsometric data give ρ = r_p/r_s = tan Ψ·e^(iΔ) at each angle; reflectance data give R_p(θ) (and R_s). From stage 1,
to leading order in κ:

- the slope of least R_p: tan θ_pB ≈ n + ((n² − 2)/(2n))·κ²;
- the floor: R_p,min ≈ ((n² − 1)/(2n²))²·κ², and against R_s there, |r_p/r_s|_min ≈ ((n² + 1)/(2n²))·κ;
- so from a measured floor alone, κ̂ = |r_p/r_s|_min · 2n²/(n² + 1) (or κ̂ = √R_p,min · 2n²/(n² − 1)), n from the
  dip's place (tan θ_min).

Note: tan Ψ's own minimum is not R_p's (R_s also changes with θ); each quantity is compared with the same quantity worked
out exactly from n, k, never mixed.

### Data wanted, in order of preference

1. Angle-resolved ellipsometry (Ψ, Δ at several angles about the principal angle) of a bare absorbing surface, with n, k for
   the same material and wavelength from an independent source (another group's tables).
2. Angle-resolved p-reflectance R_p(θ) of such a surface, likewise.
3. Either of the above read from a published figure: said so, and the test called weaker.

Materials with κ between about 0.01 and 0.3 (where stage 1's leading law holds to 5% and the dip is measurable): GaAs,
germanium or silicon in their absorbing visible bands, or similar. If no measured pair is found, stage 2 is not run.

### Predictions (fixed now, for whatever data is found)

- **B1 (the place).** The measured angle of least R_p (or of least |r_p/r_s|, or where Δ crosses 90°, whichever the data
  give) lies within its stated error, or within 0.5° where none is stated, of the angle worked out exactly from the
  tabulated n and k.
- **B2 (the depth).** The measured floor (R_p,min, or tan Ψ_min) agrees with the one worked out exactly from n and k
  within its stated error, or within 30% where none is stated.
- **B3 (the loss read from the dip).** κ̂ from the measured floor by the leading form agrees with the tabulated κ within
  30% (larger than the leading form's own error at these κ, which run 1 put under 5%).
- **B4 (the leading forms against exact).** At the data's n and κ the leading forms of the place and depth agree with
  the exact ones within 5% of the depth and 0.1° of the place (a check that the leading forms apply; not data).

Kill conditions: each by its own number. If the surface is known to carry an oxide or film that the source models, the
bare-surface prediction is still made first and reported; a model with the film is a second run with its own prediction.

### Data found, and run 2's details (fixed before any number was computed from them)

- **Measurement.** Solcore's example file `examples/data/ge_ellipsometry_data.dat` (github.com/qpv-research-group/solcore5,
  BSD-style licence, Imperial College; sha256 ec61128262d97b2643a4fc39141eae665d1ca712e504c836e3c0c46cea1c2723, not
  committed): a Sylarus Ge wafer, J. A. Woollam VASE, 6 Jan 2017, 300–1700 nm, at 75°, 77° and 79°, columns λ, θ, Ψ, Δ,
  σΨ, σΔ. Solcore's own example models it with a 4.4 nm GeO₂ native oxide. Only the header and the first 16 rows at 75°
  had been seen.
- **Tables** (refractiveindex.info database, CC0): Nunley et al. 2016 (*J. Vac. Sci. Technol. B* 34, 061205; sha256
  66dccd2b…5997), the primary, covering the whole range; Aspnes and Studna 1983 (sha256 66faa488…6bf) and Jellison 1992
  (sha256 64bf6410…89b) as checks where they reach (to 827 and 840 nm). All three are bulk Ge with the oxide modelled
  away by their authors, so this run is the bare-surface prediction the plan asks for first.
- **Measured quantities, per wavelength.** ρ = tan Ψ·e^(iΔ) at the three angles. The place: where Δ crosses 90° (linear in
  θ between the two angles bracketing it). The depth: tan Ψ's least value, from the parabola through the three points,
  used only where its vertex lies inside [75°, 79°]; its vertex is also a second place.
- **Predicted quantities.** The same, from Fresnel with the table's n + ik on a bare surface: exact, θ continuous (the
  plan's letter); and, reported beside it, the same three-angle processing applied to the predicted ρ (so the processing's
  own error is seen).
- **Scored wavelengths.** Those where the table's κ = k/n is in [0.01, 0.3] and the measured crossing lies inside
  [75°, 79°].
- **Aggregate rule** (added now, since the plan's kill conditions were per number): B1–B3 are each killed if they fail at
  more than a tenth of the scored wavelengths; the worst case is reported either way. B3's n is the table's n at the
  measured place's slope, taken as tan θ_Δ90 (the plan's "n from the dip's place").

### Run 2 (5 Dec 2026; `runs/abr/abr2.py`, output `runs/abr/run2.txt`, Nunley's table): the place holds, the depth does not

- **B1 not killed.** At all 160 scored wavelengths (665–1530 nm, κ from 0.013 to 0.13) the measured crossing of
  Re ρ = 0 lies within 0.5° of the exact one from Nunley's n + ik: median −0.05°, worst −0.19°. tan Ψ's vertex likewise
  (152 with a vertex inside the range): median −0.13°, worst +0.28°. With Aspnes's and Jellison's tables, where they
  reach, the crossing is off by −0.21° and −0.17° (median), also inside 0.5°.
- **B2 killed.** The measured floor tan Ψ_min is above the bare surface's exact |ρ|_min at every scored wavelength, by a
  median factor 2.9 (worst 5.0).
- **B3 killed**, with B2: κ̂ read from the floor is 2.9 times the table's κ (median).
- **B4 not killed** (no data): over the scored range the leading forms are within 0.008° of the exact place and 0.3% of
  the exact depth.
- **Killed partly by my set-up.** The three-angle parabola cannot follow the dip's sharp V: put through the same
  processing, the bare prediction's own floor comes out up to 89% too high. Post hoc (`runs/abr/abr2-posthoc.py`,
  `run2-posthoc.txt`), measured against the prediction processed the same way: still 1.85 to 3.24 times (median 2.57,
  145 wavelengths), lowest near 800 nm and highest near 1200 nm. So the gap is real, not the processing's.
- Outside the scored range: from 550 to 650 nm the predicted crossing lies past 79°, outside the measured angles, and no
  crossing is measured there either; past 1550 nm (κ under 0.006) the measured floor rises to 0.03–0.09 where the bare
  prediction goes to zero (the wafer becoming transparent; a back-surface reflection is the likely cause, untested).

**What stands so far.** From tabulated n and k alone, the place of the absorbing Brewster dip on a real Ge wafer is
predicted to a fifth of a degree across a factor of ten in κ. Its depth is not: the real surface's floor is two to three
times the bare surface's, so κ cannot be read from the dip's depth on this surface without a model of what lies on it.

### Run 3, predicted before computing: the native oxide

Bulk tables leave out the oxide every Ge surface in air carries (Solcore's own example puts 4.4 nm of GeO₂ on this wafer;
that number was fitted to these data, so it is not used here). A transparent film of index n_f and thickness d on the
substrate adds to r_p near Brewster a term of first order in d/λ, in quadrature with the loss's, so it can raise the
floor and barely move the place. Model: a single GeO₂ layer, n_f = 1.60 (constant over 700–1500 nm; no loss), on
Nunley's Ge; d fitted at each scored wavelength so that the three-angle floor of the model equals the measured one.

- **C1 (one film).** The fitted d is the same at every scored wavelength within ±30% of its median (at ≥ 90% of them).
- **C2 (a native oxide).** The median d lies in [0.5, 5] nm.
- **C3 (both, with one d).** With the median d, the place stays within 0.5° and the three-angle floor matches the measured
  within 30%, each at ≥ 90% of the scored wavelengths.

Kill conditions as written. If C1 fails, the film is not the floor's cause (or not its only cause); candidates then are
roughness, depolarization or the back surface, each a further run with its own prediction.

### Run 3 (5 Dec 2026; `runs/abr/abr3.py`, output `runs/abr/run3.txt`): one native oxide, nothing killed

- **C1 not killed.** A GeO₂ layer fitted to the floor at each of the 152 scored wavelengths comes out 4.17 to 4.70 nm,
  every one within 9% of the median (the test allowed 30%); from 705 to 1300 nm it stays between 4.52 and 4.59 nm, falling
  only near the band edge (4.30 nm at 1525 nm).
- **C2 not killed.** Median d = 4.56 nm, a native oxide. Solcore's example, fitted to the same data with a Sellmeier
  GeO₂ and another Ge table, put 4.4 nm; that number was not used, and the two agree within 4%.
- **C3 not killed.** With that one d, the place is within 0.5° and the three-angle floor within 30% of the measured at
  all 152 wavelengths.

**What stands.** On a real Ge wafer the absorbing Brewster dip *places* the material: its angle follows from the
tabulated n and k alone, to a fifth of a degree across a factor of ten in κ, the film barely moving it. Its *depth* does
not read the loss alone: it carries a second term, a film's thickness against the wavelength, d/λ, which adds to the
loss's in quadrature and here is the larger of the two. One film of 4.56 nm accounts for it at every wavelength, so the
loss can be read from the dip only once that film is known (or the dip's depth read at two wavelengths, the loss's κ(λ)
and the film's d/λ changing differently). Claude's reading, not ruled: in BLS's terms the place is the exchange t₁t₂ = 1
broken only by the material's ratio κ, a read of the material; the depth also holds d/λ, a length against the light's,
what lies on the surface, a write. Classical in substance (ellipsometry fits exactly this film); what is new here is only
the test's order: the place and the floor predicted from independent tables before the data were computed, the film
predicted to be one thickness before it was fitted.

### Correction (5 Dec 2026, after run 3; SPN R1502; Tom: "Yes, fix it and merge")

Run 3's "What stands" called the film's d/λ "a write" set against κ "a read". That is wrong by the scale test: scale the
world, film and light together, and d/λ does not move; it is a ratio of two lengths, as CNB's β is. κ does not move
either. What tells the place from the depth is not read against write but which ratios each depends on: the place on
the material's n and κ alone, the depth on those and on d/λ, what lies on the surface. Said so, this is R1315's lesson
(DEN) measured in optics: a feature's *where* reads one thing, untouched by the rest in view; its *how much* reads
everything in view at once, and names one part only once the others are taken out. Modest support for the sorting's
use; not a test of the framing, which no outcome here could have gone against (R1229).

*27 December 2026: "a feature's where reads one thing, untouched by the rest in view" holds of this dip's place, by its
own run, and is no lesson of the gravity curve's: there a neighbour moves the width as it moves the height (R1920,
refining R1315). What the two have alike is that one body, or one part of the loss, is named only once the others are
taken out.*

*27 December 2026, from the cold reading of the physics paper (`plans/physics-cold-8.md`,
`runs/physics-cold/eighth-ge.py`; R1923). Three things above do not hold. The film's part and the loss's do not add in
quadrature: near the dip both are in one phase, and together they are 0.996 to 1.000 of their sum. The place is not
untouched by what lies near: the film moves it 0.06° in the middle case and 0.24° at most, more than the loss does, so
the note of this date above, on "a feature's where", is wrong of this dip. And κ over the 160 scored wavelengths runs
from 0.011 to 0.103, not 0.013 to 0.13; with κ left out the place is met as well or better, so B1 tests n and not κ. No
verdict changes.*
