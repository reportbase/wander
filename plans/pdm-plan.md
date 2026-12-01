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
