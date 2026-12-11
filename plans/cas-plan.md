# CAS: the collisional cascade, median against mean, on the asteroid belt

*Plan, predictions and kills written 11 December 2026, before any data were fetched (Claude; Tom: "how about
destruction", then "yes" to the three plans). Nothing above the "Runs" line is edited after the run.*

## The question

Things broken leave sizes in a power law. Dohnanyi (1969) showed that a closed collisional cascade, everything breaking
everything else with self-similar outcomes, settles to n(m) dm ∝ m^(−11/6), so N(> m) ∝ m^(−5/6) and N(> D) ∝ D^(−5/2).
The cumulative exponent in mass, b = 5/6, is below 1: the mean mass is ruled by the largest bodies and does not settle
as more are counted; the median does (R1605, R1609: the carried mean fails under heavy tails, the read's median holds).
The run asks whether the main belt's measured sizes show the cascade's slope over a complete range, and whether the
mean and median then behave as b < 1 says.

## Known beforehand

- Dohnanyi 1969, JGR 74, 2531: q = 11/6. Tanaka, Inaba and Nakazawa 1996: the same exponent for any self-similar
  cascade. O'Brien and Greenberg 2003; Bottke et al. 2005: the real belt is wavy about it (strength scaling changes at
  about 0.2 km; slopes in D of about −2 to −3 over 5–100 km).
- Ceres holds about a third of the main belt's mass (Pitjeva 2018 and others); the four largest about half or more.
- Survey completeness: the main belt is complete to a few km in diameter in NEOWISE and in H to about 15–16; below,
  counts fall for the survey's reasons, not the belt's.

## Keep the case

D is an amount in km, m ∝ D³ an amount under the assumption of one bulk density (named: a reading; real densities vary
by a factor of about 3). Exponents and shares of counts are ratios; the mean and median mass are amounts.

## Data

JPL Small-Body Database query API (ssd-api.jpl.nasa.gov/sbdb_query.api), main-belt asteroids (class MBA) with a
diameter, the fields diameter, H and albedo; NASA data, public. Fetched once, its sha256, the count and the date recorded
below "Runs"; not committed if large (only the derived diameter list, if small).

## Predictions

- **K1 (completeness, fixed before fitting).** The fit range is D from 10 km to 100 km. *Kill:* none; the range is
  declared, not tuned.
- **K2 (the slope).** The cumulative slope d ln N(> D)/d ln D over 10–100 km lies in [−3.0, −2.0], Dohnanyi's −2.5
  within the waviness Bottke et al. report. *Kill:* outside.
- **K3 (b < 1).** With the fitted slope α, b = −α/3 < 1. *Kill:* b ≥ 1.
- **K4 (median against mean).** Taking the bodies above 10 km, bootstrap resamples (10,000): the mean mass's relative
  spread (sd/mean) exceeds 0.5, the median mass's is under 0.1. *Kill:* either fails.
- **K5 (the largest).** Under one bulk density, the largest body holds more than 25% of the summed D³ of all bodies in
  the file, and the largest four more than 45%. *Kill:* either fails (it would say the file or the density assumption
  misleads, recorded as such).

## What it would show

A reproduction of Dohnanyi's cascade slope on measured sizes, with R1605's split shown on rubble: a heavy tail made by
destruction, where the mean is the largest bodies' and the median is the belt's. No new physics claimed.

## Runs
