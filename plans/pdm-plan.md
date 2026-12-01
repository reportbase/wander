# PDM: the large swing's period ratio against measured pendulums

*1 December 2026. PND (R1367, R1368) found the large swing's period ratio R = T/T₀ = (2/π)·K(k²), k = sin(θ₀/2), on one
length turned. R is a reading: scaling L, g or both moves none of it. Every test in the completions thread so far
(WOS to TPS) was exact arithmetic. This is the first to meet measurement. Claude proposed it, and Tom said "pendulum".*

## How the data were met, said first

The first open table found was Oliveira, Pinto, Oliveira and de Souza 2024. Claude read it in full before writing anything
here, and ran a rough check in its head against the exact curve. So that table cannot test a prediction. Here it is
recorded as **dataset A, post hoc**:

- **Source:** "Solução Teórica para o Período do Pêndulo Simples Não-Linear e Aferição Experimental Utilizando o Arduino",
  *Revista Brasileira de Física* 4(3), e202411040301, Zenodo 14197568 (DOI 10.5281/zenodo.14197568).
- **Licence:** the record says CC BY 4.0; the PDF says CC BY-ND 4.0. The PDF is not committed, only its nine numbers.
- **Set-up:** ℓ = 1.0 m; θ₀ from 10° to 90°, read on a transparent protractor in front of the string; 30 timings a
  release; first full oscillation only; means and population standard deviations given (their Table 1).

The rough check already suggested a finding: at the widest swings, the measured periods sit below the exact curve,
nearer the paper's own three-term series. That finding is a hypothesis about dataset A, not a result.

The test is **dataset B**, a second table that Claude does not read until these predictions are committed. A separate
agent finds it and saves it to a file, reporting only its source, licence, size, amplitude range and stated errors. If
no dataset B is found, PDM reports dataset A as post hoc and nothing more.

## Known beforehand

- R = 1/AGM(1, cos(θ₀/2)) exactly; R = 1 + k²/4 + 9k⁴/64 + … (PND). At 90°, R = 1.18034…; the first correction alone
  gives 1.125, the three-term series 1.16016.
- Air drag and amplitude decay lower a timed period at large release, since the swing timed is narrower than the release.
  A rigid rod or a large bob makes a physical pendulum. Its ratio is the same function of θ₀ (the same equation of
  motion with a different T₀), so it tests R alike.
- An angle read wrongly by δ moves R by about (dR/dθ₀)·δ. At 90° that is about 0.0024 a degree, close to 0.5 ms a degree
  for a 2 s period, far above the timing scatter of a good set-up.

## The fit, fixed before dataset B is read

For each amplitude i: the measured mean period Tᵢ, its standard error sᵢ (the stated σ over √n, or the stated error of
the mean), and the angle error δθ (as stated; ±1° for a protractor read by eye where none is stated). The error used is
σᵢ² = sᵢ² + (T₀·R′(θᵢ)·δθ)².

- **Model E (elliptic):** Tᵢ = T₀·R(θᵢ), one free number T₀. No L, no g.
- **Model Q (first correction):** Tᵢ = T₀·(1 + kᵢ²/4).
- **Model C (constant):** Tᵢ = T₀.
- **Model E+δ:** E with a common angle offset, θ_true = θ_read − δ, δ free.

## Predictions (for dataset B)

- **P1 (the shape).** Model E fits with χ²/dof ≤ 2. *Killed* if χ²/dof > 2 and the misfit grows with θ₀.
- **P2 (the elliptic, not its first term).** If dataset B reaches θ₀ ≥ 60°, model E beats Q by Δχ² ≥ 9 and beats C by
  more. *Killed* if Q fits as well as E (Δχ² < 4). *Void* if B stops below 60°.
- **P3 (no hidden offset).** Under model E+δ, |δ| is within twice the stated angle error. *Killed* otherwise. A δ that
  is needed would say the readings, not R, carry the departure.
- **P4 (the reading).** T₀ is the only fitted number. Where the paper gives L and g, T₀ = 2π√(L/g) within their stated
  errors. This is a check of the paper, not of R, and nothing is killed by it.

P1–P3 rest on the paper's stated errors. Where they are too small to hold the angle reading, P1 can be killed by the
apparatus rather than by R. The plan says so now so that a kill is read rightly.

For dataset A the same four fits are run and reported as post hoc, with no verdicts.

## Runs

### Run 1 (1 December; `runs/pdm/pdm.py`; outputs `runs/pdm/pdm-A.txt`, `pdm-B-letter.txt`, `pdm-B-posthoc.txt`)

**Dataset B.** E. F. de Oliveira and C. G. Rodrigues, "Simple pendulum: period dependent on amplitude of oscillation",
*Cuadernos de Educación y Desarrollo* 15(12), 17662–17685 (2023), Table 2, doi:10.55905/cuadv15n12-137, CC BY-NC 4.0.
The PDF has sha256 79c2b75c04fe8c0c76a84aff7cce6d1343f724ad63e00d7f34929a0b4aba0b30 and is not committed. Its 19 rows
are in `runs/pdm/datasetB.json`. A fresh agent found it and saved it, and Claude read none of its values until the
predictions above were committed. About a dozen other candidates were rejected: they stopped at 30° or below, gave one or
two amplitudes, showed the data only in figures, or were paywalled.

The set-up: L = 0.5 m; release angles from 1° to 90°, read on a protractor fixed to the frame; one complete oscillation
timed by hand on a phone stopwatch. **No error is stated** for time, angle or length, and the number of timings is not
given. The plan did not foresee a table with no timing error. Under its rule (the stated error, the angle term added at
±1°) the only error left is the angle's, and that error vanishes at small swings.

- **P1 killed in its letter, by the apparatus.** Model E gives χ²/dof = 25.9, and the misfit grows with θ₀: the pulls
  run −5 to −8 past 60°. The weights are almost all the angle term, so this verdict is about the timing the table does
  not report, not about R. The plan said beforehand that this could happen.
- **P2 killed.** Model Q fits better than E (Δχ² = Q − E = −19.1 under the plan's rule; −3.3 post hoc, below). Both
  far exceed C (Δχ² of order 10², or larger).
- **P3 killed.** Model E+δ needs δ = +4.3° (±0.3°) under the plan's rule and +6.8° (±1.8°) post hoc, against twice the
  ±1° assumed for an angle read by eye.
- **P4 not tested.** g is not given.

**Post hoc on B** (not a prediction). One timing error common to every row, set from the scatter so that E has
χ²/dof = 1, comes out at 0.013 s. Its fits:

| Model | χ² on 18 dof |
| --- | --- |
| E (exact) | 18.0 |
| Q (first correction) | 14.7 |
| three-term series | 7.2 |
| C (constant) | 480 |
| E with an angle offset of 6.8° | 3.5 on 17 dof |

The wide swings are shorter than the exact curve gives for the angles as read. An angle read too high, or an amplitude
lost before the swing was timed, makes them agree.

**Dataset A, post hoc** (read before the plan, so no verdicts):

| Model | χ² on 8 dof |
| --- | --- |
| E (exact) | 22.7 (χ²/dof 2.8) |
| three-term series | 4.5 |
| Q (first correction) | 157 |
| C (constant) | 6,566 |
| E with an angle offset of 2.8° (±0.8°) | 9.6 on 7 dof |

P4's comparison is circular for A: the paper's g came from its own 10° period through the small-swing formula. The fitted
T₀ (2.0028 s) differs from 2π√(L/g) (2.0085 s) by 0.3%.

**What the run says.** The two tables agree with each other and not with R as read. In both, the periods follow R's
shape with an amplitude a few degrees below the one written down. The other way to see it: the series cut short, which
falls below R at wide swings, fits each table better than R itself. That is the apparatus. The angle is read by eye at
release and the bob loses amplitude during the oscillation timed: the paper behind dataset A reports the decay itself,
which is why it times only the first swing. Neither table tests R, because the one number R depends on, θ₀, is the
number these set-ups measure worst. The kills are the tables' error budgets and the plan's error rule, which did not
foresee a table with no timing error. R stands as PND left it: exact on paper, and untested by measurement.

A fair test needs the amplitude measured by the same instrument as the period, for example a video track of the swing
timed, its own amplitude read from the track, and many swings. That is run 2, if a dataset or a recording can be found;
Zenodo 22760051 (Echiburu, video of a pendulum, CC BY 4.0) is one place to look.

Classical (the large-swing period, Huygens and Legendre; teaching-lab large-amplitude pendulums since at least Hall and
Shea 1977). R as a reading is the series' framing. Not in any paper.

### Run 2 planned (1 December; Tom: "Video"): the amplitude read by the same instrument as the period

Run 1 showed that tables of periods against an angle read by eye do not test R. Run 2 takes a tracked swing instead: a
recorded time series of the bob's place, the pivot found from the track, and the angle and the timing both read from it.
A decaying swing then gives the whole curve in one recording, each half-swing paired with its own amplitude. These
predictions are committed before any recording is chosen or read.

**The method, fixed now.**
- **The pivot and the angle:** the pivot is the centre of the circle fitted to the track, and the angle is the bob's
  direction from it. Where the source gives angles, they are used as given.
- **The turning points:** each one is the time and angle of a turning point, found by a parabola through the three
  samples nearest the extreme.
- **Each half-swing:** paired with the mean of its two bounding amplitudes; its duration is the difference of the two
  turning times.
- **The fits:** models E, Q, C and E+δ as above, the one free scale T₀/2, every half-swing weighted alike.
- **The noise floor:** the scatter of the half-swing durations among swings whose amplitudes are within 1° of each other.
  Where there are too few such swings, half the root mean square of successive differences of the durations is used
  instead.

**Predictions.**
- **P5 (the shape).** E's residuals have an RMS no larger than 1.5 times the noise floor.
- **P6 (the elliptic, not its first term).** If the swing reaches 60° or more, Q's residual RMS is at least twice E's,
  and C's larger still. *Void* below 60°.
- **P7 (no offset).** Under E+δ, |δ| ≤ 1°: the angle is now read from the track, not by eye.
- **P8 (no lag from the decay).** The ratio's error from pairing a half-swing with its mean amplitude is below the noise
  floor wherever the amplitude decays by less than 2% a half-swing. This is checked by also pairing each half-swing with
  its starting amplitude and comparing the two fits.

*Killed* as written. *Void* if no tracked swing reaching 45° can be found, which would be reported as such.

**A check on the script, before any recording was read** (`runs/pdm/pdm2.py`). The script was run on a simulated
swing: L = 0.5 m, a start of 100°, light damping, sampled at 120 a second, 1 mm of noise on each coordinate. It
recovered T₀/2 = 0.7092 s against 0.7095 s, δ = −0.3°, and the exact curve to 0.1–0.2% in every 15° band. Two things
came out of the check:
- **An implementation detail:** the turning points are found one to a swing, between crossings of the rest line (with
  2° of hysteresis). This settles how the extreme is located; the plan did not say.
- **A weakness in P6:** with the true law built in, P6 was *killed*. Q's RMS was 1.78 times E's, not 2, because timing
  one turning point from three noisy samples leaves a floor of 9.5 ms. A recording that is noisy at its turning points
  can kill P6 even when R is exactly right. The predictions stand as written, and a kill of P6 will be read against this.

### Run 2 (1 December; `runs/pdm/extract_kaheman.py`, `runs/pdm/pdm2.py`, output `runs/pdm/pdm-run2.txt`)

**The recording.** A fresh agent found it after the predictions above were committed, and checked only the first extreme
to confirm the 45° threshold.
- **Source:** Kaheman, Fasel, Bramburger, Strom, Kutz and Brunton 2022, *The Experimental Multi-Arm Pendulum on a Cart*
  (Zenodo 6633719, DOI 10.5281/zenodo.6633719; arXiv:2205.06231), CC BY 4.0.
- **File:** `SinglePendulumArm_RawData_1.mat`, sha256 a036ac5b7c21a4e282b2e44c6db45f3053bf0a57fad28689180da85bbdfaf221,
  taken out of the record's zip and not committed.
- **What it holds:** the first aluminium arm of their pendulum swinging alone on a fixed cart, a physical pendulum. Its
  angle was read by an optical encoder of 10,000 counts a turn, 1,000 times a second, for 97 s. The encoder's angle is
  used as given, with straight down as zero. No pivot fit was needed.

**The result.** 190 half-swings, from 135° (the first, cut-off swing from 149° is dropped by the method) down to 2°.
The noise floor, from 306 pairs of half-swings within 1° of each other, is 2.09 ms. The script ran unchanged from the
simulated check.

| Model | One free scale | RMS of the residuals | RMS / floor |
| --- | --- | --- | --- |
| E (exact) | T₀/2 = 0.39234 s | 1.61 ms | 0.77 |
| Q (first correction) | 0.40054 s | 18.74 ms | 8.97 |
| C (constant) | 0.41771 s | 38.14 ms | 18.26 |
| three-term series (post hoc reference) | 0.39635 s | 11.32 ms | 5.42 |
| E with an angle offset | δ = −0.28° | 1.59 ms | |

By 15° band, measured over fitted for E: 0.9984 (under 15°), then 1.0000, 1.0005, 1.0006, 1.0004, 1.0005, 1.0005, 1.0003,
1.0008, and 1.0015 for the one half-swing past 135°. At 135° R is 1.52, so the period there is half as long again as the
small swing's, and the curve meets it to 0.1%.

- **P5 not killed.** E's RMS is 0.77 of the floor.
- **P6 not killed.** Q's RMS is 11.7 times E's and C's larger still. The simulated check had warned that noise could
  kill P6; this recording's encoder times its turning points far more finely.
- **P7 not killed.** δ = −0.28°: with the angle read by the same instrument as the period, no offset is needed.
- **P8 not killed.** Pairing each half-swing with its starting amplitude instead of the mean of its two raises the RMS by
  0.40 ms, under the floor. The decay per half-swing is 1.5% at the median. It reaches 12% at the smallest swings,
  where the bearing's friction dominates, so P8's condition of under 2% does not hold there.

**What the run says.** R stands on measurement. Read by one instrument for both the angle and the time, a real
pendulum's period follows (2/π)·K(k²) over 2° to 135° to about a tenth of a percent, with one free scale and no length
or gravity entering. The first correction and the three-term series are clearly ruled out at wide swings. Run 1's
departures were the apparatus: an angle read by eye. Two small departures remain:
- below 15° the measured over fitted ratio is 0.998, where friction takes up to 12% of the amplitude in a half-swing;
- above 120° the ratio is 1.0008 to 1.0015, a hint of drag or of the arm's own shape.
Neither is tested here.

Classical (the large-swing period, Legendre; a physical pendulum obeys the same function of the amplitude). R as a reading,
the shape with no length or gravity in it, is the series' framing. This is the first test in the completions thread to
meet measurement. Since R1383 it is in *Reads and Writes* §9.
