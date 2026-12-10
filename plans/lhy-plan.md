# LHY: the prior on the lighthouse's distance

*Plan and predictions written 10 December 2026, before any script was written (Claude; Tom: "test the prior on y").
Gull 1988 (pp. 59–61) gives the lighthouse's position (x₀, y) "a uniform prior probability ... as they are location
parameters". y is the Cauchy's scale, the pivot's distance from the line; the series' measure for a scale is dκ/κ (R243,
Jaynes's transformation group), so it would take y uniform in log y. This run asks what the choice changes. The pieces
are known: Jeffreys's priors; the right Haar measure of the location–scale group, dx₀ dy/y, whose credible intervals
have exact frequentist coverage in a location–scale family (Hora and Buehler 1966; Berger, *Statistical Decision Theory*,
§6.6); the Cauchy family closed under Möbius maps, whose invariant measure on (x₀, y) as a point of the upper half-plane
is the hyperbolic dx₀ dy/y² (McCullagh 1996), which is also Jeffreys's joint rule for the Cauchy (Fisher information
diag(1, 1)/(2y²)). Nothing above the "Runs" line is edited after the run. Exact mathematics and a numerical check of it;
no measured data.*

## The three priors

The likelihood of N flashes at x₁ … x_N is Π y/(π(y² + (x_i − x₀)²)). Three priors on (x₀, y), all uniform in x₀:
- **G**, Gull's: uniform in y (dx₀ dy).
- **S**, the series': uniform in log y (dx₀ dy/y), the right Haar measure, the read's dκ/κ.
- **H**, the hyperbolic: dx₀ dy/y², the Möbius-invariant and Jeffreys-joint measure.

## Predictions

- **P1, when each is proper** (exact, by the integrals' behaviour at y → 0 and y → ∞, the x₀ integral done first).
  S and H give a proper posterior from N = 2; G only from N = 3. At N = 2 Gull's posterior on (x₀, y) cannot be
  normalized: its contours open to large y (his Figure 4's N = 2 panel shows open contours). At N = 1 none is proper.
- **P2, coverage** (checked numerically on samples from the Cauchy at x₀ = 0, y = 1, which by invariance stands for
  every x₀ and y). The equal-tailed 95% credible interval for x₀ under S covers the true x₀ in 95% of samples at every
  N ≥ 2, within the sampling error: the right Haar property. Under G (N ≥ 3) it covers more than 95%, the prior pulling
  y up and the interval wide; under H less, pulling y down. The departures shrink as N grows.
- **P3, where it does not matter.** With y known (Gull's Case 1, his Figure 3) the prior on y plays no part: his
  bimodal posterior at N = 2 stands under all three.
- **P4, the middles.** Under all three the posterior median of x₀ lies within the sample's range and the three medians
  agree to within O(1/N) of the scale; the sample mean is not among them (Gull's point, unchanged).
- Kill **KL**: P1's thresholds are not as stated; or S's coverage differs from 0.95 by more than three standard errors
  at any N in {2, 3, 5, 10, 30}; or G's or H's departures are not in the predicted directions at N = 3.

## What a hold would mean

If P1–P4 hold, Gull's choice of a uniform prior on the distance offshore, the lighthouse's own scale, is the one of the
three that fails at two flashes and miscalibrates after; the scale's log-uniform measure, the series' dκ/κ for the
pivot's distance, is the one whose intervals mean what they say at every N. It is a reproduction of known results
(Jeffreys, Hora and Buehler) applied to the case that is the stage's picture, and it names a flaw in that worked example,
not in the Cauchy.

## Runs

(Results below this line.)

### Run 1 (10 December 2026): killed on P1 (H's threshold); P2–P4 hold

`runs/lhy/lhy.py`, output `runs/lhy/lhy.txt`; numpy and sympy, rng seed 20261210, 4000 samples a size. Two faults in
the check, neither in a prediction: sympy's general integral for N = 2 had not finished in 20 minutes, so the script
uses the closed form, the convolution of two Cauchys, ∫ over x₀ of the likelihood = 2πy/(4y² + d²) (d the flashes'
spacing), checked against quadrature at three (y, d) to 12 digits; and the first output (`runs/lhy/lhy_first.txt`)
took the x₀ grid's scale from the farthest flash, so at N = 30 one wild flash made the grid coarser than the posterior
and all three priors fell to about 0.90 together (the posterior median grew from N = 10 to 30, which gave it away). The
scale is now half the interquartile range, the grid three times finer.

- **P1: killed for H.** Exact. N = 1: none proper (as predicted). N = 2: S proper; G improper, the posterior going as 1/y
  at large y (his open contours, as predicted); H **improper**, going as 1/y at y → 0 (2π/(d²y)), against the
  prediction. N = 3: the x₀ integral goes as y² at 0 and y⁻² at ∞, so all three are proper. So only S is proper at
  two flashes; G and H both need three. KL fires.
- **P2: holds.** Coverage of the 95% equal-tailed interval for x₀ (se 0.0034):

  | N | G (uniform y) | S (dy/y) | H (dy/y²) |
  | --- | --- | --- | --- |
  | 2 | (improper) | 0.9495 (−0.1 se) | (improper) |
  | 3 | 0.9975 (+13.8) | 0.9487 (−0.4) | 0.8145 (−39.3) |
  | 5 | 0.9832 (+9.6) | 0.9457 (−1.2) | 0.8818 (−19.8) |
  | 10 | 0.9700 (+5.8) | 0.9523 (+0.7) | 0.9305 (−5.7) |
  | 30 | 0.9557 (+1.7) | 0.9487 (−0.4) | 0.9410 (−2.6) |

  S within 1.2 se at every N (the right Haar property, Hora and Buehler); G over and H under at N = 3, the departures
  shrinking. At N = 2 G and H give numbers only because the grid truncates an improper posterior; they are not results.
- **P3: holds** (exact): with y known the prior on y is a constant factor.
- **P4: holds.** Mean |posterior median| at N = 30 is 0.215 under all three; N·|median_S − median_G| is 8.2, 0.82, 0.41,
  0.21 at N = 3, 5, 10, 30, inside O(1/N) from N = 5 (at N = 3 G's median is pulled out by its wide y, 3.5 against
  S's 1.0). The sample mean's typical size stays about 1 at every N and its average 5 to 10: Gull's point.

What it means. Gull's uniform prior on the distance offshore fails at two flashes and over-covers after; the hyperbolic
(Möbius-invariant, Jeffreys's joint) also fails at two flashes, which was not predicted, and under-covers after; the
scale's log-uniform measure, the series' dκ/κ, is the one of the three proper at two flashes and calibrated at every N.
A reproduction of known results (Jeffreys; Hora and Buehler 1966; the right Haar prior's exact coverage), applied to the
stage's picture; it names a flaw in that worked example's prior, not in the Cauchy, and not a DHV flaw by itself (G is a
choice Gull made, R1625). Exact mathematics plus a simulation of it; no measured data.

