# BXP: BATSE's bursts against BATSE's published sky exposure

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "run the BATSE
exposure test"). Declared before the plan: the exposure table was fetched and read (below), and its own footer prints
the 4B bursts' moments, ⟨sin δ⟩ = 0.018 and ⟨sin²δ⟩ − 1/3 = 0.024, so those two numbers were seen. No burst position was
fetched; neither the bands nor the fit against the exposure has been computed. Nothing above the "Runs" line is edited
after a run.*

## The question

EXP run 1 left the premise open on GBM. The 4,441 bursts lean toward the poles by about 3σ in the quadrupole. My
exposure model, built from the orbit, predicts twice that lean (KEXD killed). GBM publishes no exposure map. BATSE, in a
similar orbit, does: its team measured T(δ), the share of time a burst at declination δ was detectable, net of Earth
blocking, SAA passages, trigger-disabled time and readouts (4B catalog, Paciesas et al. 1999; the table
`4br_grossc.exposure`). With a measured instrument, the premise test is clean: are the bursts' directions the even sky
seen through the exposure? A yes reproduces the BATSE team's isotropy result (Briggs et al. 1996; Paciesas et al. 1999)
and Mondal, Pandey and Mondal's 2025 finding that the exposure removes BATSE's quadrupole (3.72σ to 0.28σ, on the
current 2,702-burst catalog, Hakkila's T(δ)). The second question is EXP's: does my geometric model also overshoot at
BATSE's orbit? The published curve can answer that directly.

## Keep the case

Directions only: sin δ is a unit relation; the bands are shares of the sphere. T(δ) is a writer's amount used only as a
relative weight. The bridge: a direction's expected share is its area times T(δ)/⟨T⟩.

## Data

- **Exposure**: https://gammaray.nsstc.nasa.gov/batse/grb/catalog/4b/tables/4br_grossc.exposure, 7,236 bytes, sha256
  c87c344f74781c4370f281dc539deb155267ef108a2460f867312517df4916ed; the "4B" column, 37 values at δ = −90° to +90° in
  steps of 5°, quoted uncertainty about 4 %, 4B ending 29 August 1996. From it, before any burst count: the 4B
  pole-to-equator ratio ((T(+90°) + T(−90°))/2)/T(0°) = 1.227 and south-to-north 0.870. T is taken between the points
  by linear interpolation in δ.
- **Bursts**: HEASARC TAP, `batse4b` (the 4B catalog the table was made for), all 1,637 rows (ra, dec); the sha256 of the
  sorted (trigger, ra, dec) list recorded. Not committed. Position errors (mean 4.4°) are left out, named.

## Predictions

- **B1.** The 8 declination bands of CBU run 7 and EXP (rings of 1 − |sin δ| in quarters, north and south) against the
  published exposure: χ² on 7 df with p > 0.05, and below the even sky's χ².
- **B2.** ⟨sin δ⟩ and ⟨sin²δ − 1/3⟩ each within 2σ of the exposure's expectation (σ from the exposure's own variance
  over √N). Against the even sky the quadrupole is already known to sit about 3.3σ high (0.024 with σ ≈ 0.0074).
- **B3.** EXP's geometric model at BATSE's orbit (inclination 28.5°, altitude 450 km, the limb with 100 km of
  atmosphere, arcsin(6471/6821) = 71.6°; no SAA, since BATSE's own polygon is not in hand) gives a pole-to-equator ratio
  above the measured 1.227, between 1.28 and 1.45. That is, geometry alone overshoots at BATSE too, as it did at GBM.
  The no-SAA ratio is set against the measured one averaged over the two poles, where the SAA's lean largely cancels.
- **Kills.** KBXE if B1 or B2 fails: the premise, with a measured exposure, does not hold on these bursts. KBXM if B3
  fails: my model's overshoot is not general, and EXP's diagnosis would need revising.

## What it would and would not show

B1 and B2 holding would show the bursts' directions as the even sky seen through a measured instrument: the premise that
an arriving direction carries the even weight, on the data the burst-isotropy result was first made on. It would be a
reproduction (BATSE's own isotropy tests). B3 holding would say EXP's GBM failure was my model's, not the sky's, and
would leave GBM's question to an instrument model better than geometry. Neither tests the read beyond its premise.

## Runs
