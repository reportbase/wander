# GSC: the sky about a star, against the 2D Cauchy

*Plan, predictions and kills written 11 December 2026, before any count was made from the stars (Claude; Tom: "1", to
"the sky as a test of the 2D Cauchy", offered after `sky-browse.html`). Nothing above the "Runs" line is edited after
the run.*

## The question

From a focus on the sky, every other direction in the hemisphere ahead is a pair of slopes on the tangent plane,
ξ = (v·e)/(v·f), η = (v·n)/(v·f), s = |(ξ, η)|. If directions were even on the sphere, the pairs would follow the 2D
Cauchy, density (1/2π)(1 + s²)^(−3/2): the stage, the flashlight of `flashlight.html` and `sky-browse.html`. Its shares
are fixed: the near square |ξ|, |η| < 1 holds 1/3; either slope alone is the 1D Cauchy, |ξ| with quartiles tan(π/8),
tan(3π/8) and median 1, the corner; the disc s < 1 holds 1 − 1/√2. The stars are not even: the Milky Way's disc
gathers them to a band. The run asks two things on measured stars: whether the stage comes back when the foci are
taken evenly over the sky, whatever the paint, and how one focus's sky departs from it, by the sign and size the disc
gives.

## Known beforehand

- Exact: a direction uniform on the hemisphere, laid gnomonically, has density cos³θ/(2π) per unit of the plane,
  cos θ = 1/√(1 + s²), the 2D Cauchy (the summary of the flashlight's 1/3 for the near square, against crossed dials'
  1/4, `docs/files.md` under `flashlight.html`); each one-axis view is the 1D Cauchy.
- Exact, and the reason for C1: for any fixed set of stars, a focus drawn uniformly on the sphere puts each star's
  angular distance uniform in cos θ, and a frame turned uniformly about the focus puts its position angle uniform. So,
  pooled over uniform foci with uniform frame turns, every share above is the stage's in expectation whatever the sky.
  The paint averages out over foci (the stage is the group's, Jaynes's transformation group, R243); one focus keeps it.
  C1 checks the code and the sampling on measured stars, not a property of the sky.
- Classical star counts (Bahcall and Soneira 1980; the Galactic latitude gradient of bright stars): stars to a fixed
  magnitude are denser toward the Galactic plane, by a factor of order a few between plane and pole for bright limits. I
  have not counted this file by latitude.
- Draw's HZT lab (a uniform turn gives the Cauchy whatever the figure) is the one-axis form of C0.

## Keep the case

ξ, η and s are slopes (unit relations' ratios); shares are counts over counts. No amount and no unit; the catalogue's
right ascension and declination are the writer's angles, turned to directions once. No bridge to amounts is crossed.

## Data and set-up

`res/sky-stars.bin` as committed (sha256 `d7f6e8f88b02ad4486b77d17abe70f5467d2abf23a66d8a57418f1527b47bd5a`, written by
`runs/sky/fetch.py` from Gaia DR3; ESA/Gaia/DPAC, CC BY-SA 3.0 IGO). Only its whole-sky layer is used, the 177,426 rows
with G < 9 (the deeper layers are cones about Alcyone and not even in depth); places as stored (10⁻⁵ degree).

- **Foci.** 4,000 directions uniform on the sphere (numpy `default_rng(1)`: z uniform in [−1, 1], azimuth uniform),
  each with its frame (e east, n north) turned by a uniform angle about the focus (the same generator). The stars ahead
  (v·f > 0) are counted; a star within 10⁻⁹ of the focus is dropped (none expected).
- **The even sky.** 177,426 directions uniform on the sphere (`default_rng(2)`), read from the same foci and frames.
- **Galactic latitude** of a focus from the standard ICRS-to-Galactic rotation (the Hipparcos matrix, ESA 1997).
- **Shares per focus:** Q, the near square's share (|ξ| < 1 and |η| < 1) of the stars ahead; D, the disc's
  (s < 1); and the stars ahead's |ξ| pooled for quartiles.
- **Pooled:** each share summed over foci (counts over counts); quartiles of |ξ| over all pairs (a fixed 1 in 50 of
  them, every 50th, if memory asks).

## Predictions

- **C0 (the code, on the even sky).** Pooled Q within 0.5% of 1/3, D within 0.5% of 1 − 1/√2 = 0.292893, the |ξ|
  quartiles within 0.5% of 0.414214 and 2.414214 and the median within 0.5% of 1. The per-focus spread of Q within
  1.5 times the binomial one (√(Q(1 − Q)/n) with each focus's n), averaged over foci. (Kill here means the script is
  wrong: the run stops and is fixed as a new run.)
- **C1 (over even foci the stage returns, whatever the paint).** Gaia: pooled Q, D and the |ξ| quartiles and median
  within 1% of the stage's.
- **C2 (one focus is not the average).** Gaia: the per-focus standard deviation of Q is at least 5 times the even sky's.
- **C3 (the disc's sign).** Gaia, foci at |b| < 10° against foci at |b| > 60°: mean D above 0.292893 in the first and
  below it in the second, each by at least 3 of its standard errors (the spread over those foci over √count); the same
  for Q against 1/3.
- **C4 (the size, said now).** The ratio of mean D at |b| < 10° to mean D at |b| > 60° lies between 1.2 and 3.

C1 is a check of the averaging (a kill would point at the sampling or the foci, not the sky). C2 to C4 are the paint on
the stage: a kill of C3 would say the disc does not set where the near field's stars come from at this depth; C4 is a
guess at a size from star counts I have not made, and a kill of it alone says only the guess was wrong.

## What would not be shown

That the sky is isotropic (it is not, and C2 to C4 say how much); any amount (a distance, a density in a unit); anything
of the deeper layers. The run is a reproduction: the 2D Cauchy as the even sky's law and the Galactic latitude gradient
of star counts are both known; what is checked is the stage on measured stars, and the paint's departure read per focus.

## Runs
