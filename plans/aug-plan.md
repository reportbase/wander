# AUG: the cosmic-ray dipole, read a bit at a time

Tom, 17 December 2026: "plan and run the Auger dipole test". Back to physics after the GPD line (CLAUDE.md: wander is
for physics moving forward).

## The question

The Pierre Auger Observatory found a dipole in the arrival directions of cosmic rays above 8 EeV (Science 357 (2017)
1266, arXiv:1709.07321; 32,187 events, 2004 to 2016). In right ascension, the classical first harmonic (Rayleigh) has
amplitude r = 4.7 (+0.8 −0.7) % and phase 100° ± 10°. Between 4 and 8 EeV the amplitude was 0.5 (+0.6 −0.2) %,
consistent with none. The Rayleigh analysis sums cos α and sin α over the events: an angle and two trigonometric calls
per event, with π built in. That is the DHV's route.

The SHV's route reads each event by a bit. Which side of a meridian does it arrive on: is cos(α − ψ) positive? That is
a sign test against a plane, and it needs no trigonometric call: the half-plane is an interval of the written angle α.
For a sky 1 + r cos(α − φ), the share on the positive side is ½ + (r/π) cos(φ − ψ). So two bits per event, against the
axes ψ = 0° and 90°, give u = (n₊ − n₋)/N ≈ (2r/π) cos φ and v ≈ (2r/π) sin φ, and r_bit = (π/2)√(u² + v²), with the
phase the pair (u, v) itself. π enters once, at the declared conversion from a share to an amplitude (R1639). Each
event gives one bit per axis, a K = 2 read (R1644, R1660); the dipole is a synthesis of N such reads (R1667).

What is known before the run:
- The bit route costs efficiency. Per component, its variance is (π²/4)/N against Rayleigh's 2/N, a ratio 8/π² =
  0.811: the median's classical efficiency (R1650's 8/π²). So the bit route's noise is 11 % wider for the same events.
  This is classical (a sign test against a mean, for a smooth density).
- Both routes read the same written angles. The RA in the file is a writer's angle (Auger's reconstruction), used as
  written (R1604).

## The data

- Pierre Auger Collaboration, Auger Open Data, March 2024 release, DOI 10.5281/zenodo.4487612 (current
  10.5281/zenodo.10488964). Licence CC BY-SA 4.0. 10 % of the Auger data, collected to 31 December 2020.
- File: `dataSummarySD1500.csv` from https://opendata.auger.org/releases/3/summary/ (Zenodo refused this network,
  403), 7,356,522 bytes, sha256 b5abfe82e8a280c1ce571e5d38c85ebc8393e2ba76054e4734e39ebe9d451e1b, 24,320 lines with
  the header. Kept outside the repo (`/tmp/auger/data`).
- Before these predictions only the header and the first two rows were read. No count, energy or direction of the
  sample was computed.

## Route

- Events of the SD1500 array, zenith angle `sd_theta` < 60° (vertical, as Auger's analysis), each event counted once
  (by `id`). Two energy bins on `sd_energy` (EeV): 4 to 8, and 8 and above.
- The DHV route: Rayleigh's a = (2/N)Σ cos α, b = (2/N)Σ sin α, r = √(a² + b²), phase atan2(b, a), the chance
  probability exp(−N r²/4). No exposure weights: the published analysis weights for the array's growth and the weather,
  a correction below a part in a hundred of the amplitude for a full-efficiency array; this is a simplification, named.
- The SHV route: the two bits per event as above, from comparisons of α with the half-planes' edges only; r_bit and the
  phase from (u, v); the chance probability from u and v under no dipole (each normal with variance 1/N).
- The noise: 2,000 bootstrap resamples of the events, for each route and for their difference.
- Reported beside them: the first harmonic from K equal slots in RA (K = 4, 8, 16, 64), the counts per slot, with the
  slot's mean cos and sin taken at its centre and the classical correction for the slot's width.

## Predictions (written 17 December 2026, before any of the sample's numbers were computed)

- **A1 (two routes, one answer).** In both energy bins, the bit route's amplitude and phase lie within 2 bootstrap
  standard deviations of their difference from Rayleigh's. (The phase only where the amplitude is above 2 of its own σ.)
- **A2 (the price of a bit).** Over the 2,000 resamples, the variance of Rayleigh's components over the bit route's
  lies in [0.76, 0.86] for both components above 8 EeV (8/π² = 0.811).
- **A3 (the dipole is there).** Above 8 EeV, Rayleigh's amplitude lies within 3σ of 0.047 and its phase within 3σ_φ of
  100°, with σ = √(2/N) and σ_φ = σ/0.047 (radians), N the bin's count.
- **A4 (none below).** Between 4 and 8 EeV, Rayleigh's amplitude is below 0.005 + 3σ.

## Kills

- **KA1:** a bit-route amplitude, or a phase where it is tested, more than 2 bootstrap σ of the difference from
  Rayleigh's.
- **KA2:** a variance ratio outside [0.76, 0.86].
- **KA3:** the amplitude or the phase above 8 EeV outside its band.
- **KA4:** the amplitude between 4 and 8 EeV above its bound.

## Reported, not predicted

The counts per bin; both routes' amplitudes, phases and chance probabilities; the bootstrap intervals; the K-slot
harmonics.

## Runs
