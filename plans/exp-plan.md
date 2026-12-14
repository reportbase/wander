# EXP: GBM's sky exposure from the orbit, against the bursts' declination bands

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "1 2", the second:
the exposure test offered after HPX). No probe: the exposure has not been computed, and the bursts' counts used here
are those CBU run 7 already published. GBM Data Tools (astro-gdt-fermi) was installed and its SAA polygon printed.
Nothing above the "Runs" line is edited after a run.*

## The question

CBU run 7 put the 4,441 Fermi GBM bursts into its plane word. Its rings about the celestial poles are declination
bands: ring j of a face holds 1 − |sin δ| from j/4 to (j + 1)/4. Under an even sky each band holds an eighth of the
bursts. The counts were 595, 593, 544, 510 (north, pole to equator) and 591, 535, 530, 543 (south): χ² 13.8 on 7 df,
p = 0.055, an excess toward the poles of a few per cent, left untested as the instrument's exposure.

The premise behind it is the even turn on directions: an arriving direction, with nothing preferred, carries the stage's
even weight (on the sphere, the uniform law; through a face, the 2D Cauchy). Whether the bursts' sky is even is old news
in the DHV literature (BATSE: Briggs et al. 1996; GBM: Paciesas et al. 2012, von Kienlin et al. 2020, "no obvious
anisotropy"). But no GBM exposure map is published (Narayana Bhat et al. 2016: "sensitivity sky maps are not maintained
for GBM"; Mondal, Pandey and Mondal 2025 likewise), and a GBM quadrupole of about 3σ was found in 2025 and only suspected
to be exposure. This run builds the exposure from the orbit's geometry and asks whether it accounts for the bands, so
that what is left is the even sky the premise asks for. It is a premise test on measured data, and a reproduction of
the BATSE-era method (Briggs et al. 1996) on GBM.

## Keep the case

Directions only: sin δ is a unit relation (z of a unit vector); the bands are shares of the sphere. The exposure T(δ) is
a writer's amount (time a direction is watched), used only as a relative weight, normalised over the sphere, so no unit
enters. The orbit's numbers (altitude 565 km, Earth's radius 6371 km, inclination 25.6°) enter only through two angles:
the Earth's limb seen from the spacecraft, and the orbit's tilt. The bridge is named: a direction's expected share of
bursts is its area times T(δ)/⟨T⟩.

## The exposure model (the writer's, named; fixed before any count)

- **The orbit.** Circular, inclination i = 25.6°, altitude 565 km (Meegan et al. 2009). Over the mission the node
  precesses (about 53 days) and the Earth turns under the orbit, so in time the spacecraft's geographic longitude and
  its orbital node are spread evenly and independently, and its latitude follows the inclined orbit (sin lat = sin i ·
  sin u, u the argument of latitude, uniform in time).
- **Earth blocking.** A direction is blocked when it lies within the limb angle ρ of the nadir (the direction to the
  Earth's centre, at declination −lat). ρ = arcsin(R/(R + h)) = 66.7° for the solid Earth; with the atmosphere taken to
  100 km, 68.9°. The main model uses 68.9°, the first reported beside it.
- **The SAA.** GBM's detectors are off inside GBM's own SAA polygon (astro-gdt-fermi, `GbmSaa`, 13 vertices, latitude
  2° to −30°, longitude −94.3° to 33.9°). Time there watches nothing.
- **Left out, named.** Detector response with angle, trigger thresholds, data gaps, the bursts' own localization errors
  (a few degrees, small against bands 15° to 41° wide in δ), and the 2 % of time in other off states.
- **Computed** by sampling 10⁷ times evenly (u, node, geographic longitude), a seeded generator, with T(δ) in 400 bands
  of sin δ, and its band shares for the 8 rings integrated from it.

## Predictions

- **M1.** The model's shape, from geometry alone (BATSE, in a similar orbit, had the equator about 20 % below the poles
  and the south pole about 15 % below the north, Briggs et al. 1996):
  - the pole-to-equator ratio of T, ((T(+90°) + T(−90°))/2)/T(0°), between 1.10 and 1.35;
  - the south-to-north polar ratio T(−90°)/T(+90°) between 0.80 and 0.97 (the SAA lies under the southern sky);
  - the fraction of time in the SAA between 0.10 and 0.20.
- **M2.** The model's 8 band shares put more bursts toward both poles than the even eighth, and fewer in the south's
  polar band than in the north's.
- **D1.** The 8 counts against the model's expectation: χ² on 7 df with p > 0.05, and χ² below the even sky's 13.8.
- **D2.** The moments of the 4,441 bursts, ⟨sin δ⟩ and ⟨sin²δ − 1/3⟩, each within 2σ of the model's expectation
  (σ from the model's own variance over √N).
- **D3 (reported, not a kill).** The same, with the solid Earth's limb (66.7°) and with no SAA, to show which part of
  the model carries the fit.
- **Kills.** KEXM if M1 or M2 fails (the geometry does not give the shape BATSE's orbit gave); KEXD if D1 or D2 fails
  (the exposure does not account for the bands: either the model misses a large effect or the sky is not even at this
  size).

## Data

- **Fermi GBM bursts**, as CBU run 7 and HPX: HEASARC's TAP service, `fermigbrst` (name, ra, dec), frozen to names up to
  GRB261213999, its sha256 checked against e1212f14640e2724a0267637ca426fd91d0c2cb4ebc6d136a93827a4d93e7546. Not
  committed.
- **GBM's SAA polygon**, from astro-gdt-fermi's `GbmSaa`, its version and vertices printed in the output.

## What it would and would not show

It would show whether the bursts' declination bands are the even sky seen through GBM's watch, so that the even weight
on arriving directions survives on these data once the instrument is named. It would not show the 2025 quadrupole
explained in full (that statistic is in galactic coordinates and over all multipoles; only declination is modelled
here), nor test anything of the read beyond its premise. A fit would be a reproduction (BATSE's method, an isotropic
sky); a failure would name an effect left out or a sky not even at this size, and either would be recorded as found.

## Runs
