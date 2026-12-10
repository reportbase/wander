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
