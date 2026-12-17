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

### Run 1 (17 December 2026): none killed; the price of a bit measured, the dipole too faint in a tenth of the data

`runs/aug/aug.py`, output `runs/aug/run1.txt`. The file's sha256 checked as above. 24,319 rows, 24,285 distinct events,
22,727 with θ < 60°: 5,864 between 4 and 8 EeV (median 5.08 EeV), 2,453 at 8 EeV and above (median 11.65 EeV).

| | 4–8 EeV | ≥ 8 EeV |
| --- | --- | --- |
| Rayleigh r, phase, p | 0.0273, 128.7°, 0.34 | 0.0572, 143.7°, 0.13 |
| bits r, phase, p | 0.0235, 145.2°, 0.52 | 0.0557, 127.5°, 0.21 |
| difference in r (bootstrap σ) | −0.0038 (0.39 σ) | −0.0015 (0.10 σ) |
| difference in phase (bootstrap σ) | +16.6° (0.51 σ) | −16.2° (0.67 σ) |
| variance ratio Rayleigh / bits, a and b | 0.832, 0.806 | 0.810, 0.795 |
| K = 8, 16, 64 slots: r | 0.026, 0.029, 0.028 | 0.046, 0.049, 0.057 |

- **A1 holds** in both bins: the two routes give one answer, within a fraction of the noise of their difference. The
  phase was not tested: neither amplitude reached 2 of its σ in either bin (above 8 EeV, 2.0 σ for Rayleigh, 1.7 for the
  bits). Its phase differences are reported only.
- **A2 holds**: 0.810 and 0.795, about 8/π² = 0.811. The bit route reads the dipole with the median's efficiency, as
  predicted: a reproduction of the classical sign test's price, on cosmic rays.
- **A3 holds**, but the band was nearly empty: with 2,453 events σ = 0.029, so 3σ took in zero amplitude and any phase
  within 104°. The amplitude (0.057) sits 0.35 σ from Auger's 0.047; the phase (144°) 44° from 100°, 1.3 σ_φ.
- **A4 holds**: 0.027 below the bound 0.060. Read on its own, that amplitude is 1.5 σ, chance (p = 0.34).

What the run shows: on measured directions, the two bits an event (the half-planes as intervals of the written angle,
no trigonometric call, π once at the declared share-to-amplitude step) recover Rayleigh's harmonic within noise, and pay
the price in variance that classical statistics names (8/π², the median's efficiency, Pitman's for the sign test). The
sky's dipole itself is not established by a tenth of the data: above 8 EeV it stands at 2.0 σ (p = 0.13), where Auger's
full sample stands at 5.2 σ. A3 and A4 held because their bands were wide, not because they were tested hard; the
prediction should have sized the bands from the open sample's count before writing them, and did not (the count was not
computed). A reproduction, and a weak one on the sky; strong on the price. No new rule.
