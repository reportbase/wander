# ZBW: the Z boson's peak, read by votes and fitted

*Plan, predictions and kills written 17 December 2026, before the run's script and before any mass in the data was
looked at (Claude; Tom: "yes, plan and run the Z boson test", after "why do many tests about stars"). The code was
checked free first (no `plans/zbw-plan.md`, no `runs/zbw/`, no ZBW in SPN). Before writing, only the file's size and its
branch names were read. Nothing above the "Runs" line is edited after a run.*

## The question

Everywhere else in the series the Cauchy has been the stage: the weight of a turn, laid on the data as a framing. In
particle physics it is in nature's own numbers. A short-lived particle's mass is not one value but spread about its
centre by its lifetime: the Breit–Wigner, 1/((m − M)² + (Γ/2)²), a Cauchy with centre M and half-width Γ/2 (Breit and
Wigner 1936). Its mean does not exist and its median is its centre. So the read's estimate, the median, and its spread,
the quartiles at M ± Γ/2, are the line's own parameters.

The test: find the Z boson's peak in real CMS collisions two ways, and score both against the PDG.
- **The read (votes):**
  - a pivot m moved by one bit an event, M_event > m or not, until the votes balance: the median;
  - two more pivots at the quartiles, giving the half-width b = (q₃ − q₁)/2.
  - The window is the pivot's own: events within ±10 GeV of m, moved until m is the median of its own window. No
    answer is put in.
- **The fit (the standard route):** the Breit–Wigner convolved with a Gaussian for the detector's resolution σ (the
  Voigt profile), normalized over the same window, fitted by maximum likelihood:
  - (a) with Γ fixed at the PDG's, M and σ free (the usual practice);
  - (b) with M, Γ and σ all free (reported).

What the detector does to the stage is named here, first.
- **Resolution:** CMS measured muon pairs at the Z in 2010 with a mass resolution of roughly 1 to 2 GeV, comparable to
  Γ/2 = 1.25 GeV. So the measured line is the stage blurred by a Gaussian, and its quartile half-width b is wider than
  Γ/2.
- **Radiation:** a muon that radiates a photon carries away less, which gives a tail on the low side.
- **Scale:** the momentum scale of 2010's calibration was good to a few tenths of a percent, about 0.2 to 0.4 GeV at
  the Z, and it moves both routes alike.

The read cannot separate Γ from σ without declaring the Gaussian. That is the DHV's step, and it is named as such.

## Known beforehand

- PDG 2026 (through its Python package): M_Z = 91.1879 ± 0.0020 GeV, Γ_Z = 2.4955 ± 0.0023 GeV.
- The Breit–Wigner is a Cauchy (classical). Its median is M and its quartiles are M ± Γ/2. Its mean does not exist,
  which is why a line's centre is fitted, never averaged.
- The Voigt profile (Voigt 1912) is the line shape every spectroscopy and every collider fit uses when resolution and
  width are comparable.
- `papers/`: no earlier run used a resonance. The Cauchy as the stage (R1560) is the series' reading; here it is the
  physics, met directly.

## Data

`uproot-Zmumu.root` from `scikit-hep-testdata` 0.6.9 (PyPI; the Scikit-HEP project's test files, BSD-3), sha256
`8290ddc1…ad64`. Its tree `events` has 2,304 dimuon events with each muon's E, px, py, pz, pT, η, φ and charge, the
muon type and the pair's mass `M`. The package describes it as CMS Z→μμ candidates from the experiment's 2010 public
data. CERN's open data portal did not answer on the day (504), so it could not be checked against CERN's own record.
That is named here, and the run says so.

The mass used is the file's `M`, checked against M² = (E₁ + E₂)² − |p₁ + p₂|² from the four-vectors. The events used are
all of them, of every muon type: no cut but the window.

## Predictions

The statistical scale: about 2,000 events in the window and a measured half-width near 2 GeV give the median an error
near 0.07 GeV. The tolerances below are set by the systematics named above, not by statistics.

- **Z1 (the median is the mass).** The votes' median lies within 0.5 GeV of the PDG's M_Z.
- **Z2 (the fit is the mass).** Fit (a)'s M lies within 0.5 GeV of the PDG's M_Z.
- **Z3 (the two routes agree).** The median and fit (a)'s M lie within 0.3 GeV of each other. Both see the same scale.
  The radiative tail pulls the median a little low, where the fit's line shape does not model it either.
- **Z4 (the stage blurred).** The quartile half-width b lies above Γ/2 = 1.248 GeV and below 2.5 GeV.
- **Z5 (the stage inside the blur).** Fit (a)'s σ, put with the PDG's Γ into the Voigt profile, gives a quartile
  half-width within 10% of the measured b. The read's spread is then the Breit–Wigner's own width blurred by the declared
  resolution, and no more.

**Reported, not predicted:**
- the events in the window;
- the steps and bits of the votes;
- fit (b)'s M, Γ and σ, with the likelihood's errors;
- the median and b with bootstrap errors (1,000 resamples, seed 1);
- the same read with half-windows of ±5 and ±15 GeV;
- the share of events below 81 GeV (the radiative tail).

## Kills

- **KZ1:** the median more than 0.5 GeV from M_Z.
- **KZ2:** fit (a)'s M more than 0.5 GeV from M_Z.
- **KZ3:** the median and fit (a)'s M more than 0.3 GeV apart.
- **KZ4:** b at or below 1.248 GeV, or at or above 2.5 GeV.
- **KZ5:** the Voigt quartile half-width from fit (a)'s σ and the PDG's Γ more than 10% from b.

A reproduction: the Z's mass from CMS dimuons (CMS 2010 and since). What is the series' own is the reading: the
resonance as the stage itself, its centre found by one bit an event, its width the stage's half-width blurred by a
declared Gaussian.

## Runs

### Run 1 (17 December 2026): none killed

`runs/zbw/zbw.py`, output `runs/zbw/run1.txt`; one second. The file's sha256 matched. Its `M` agrees with the
four-vectors' mass to 3·10⁻⁸ GeV. Of the 2,304 events, 1,775 lie in the self-centred ±10 GeV window. The window settled
in four moves; the last pass took 92 bit-steps for the three pivots.

| | value (GeV) | PDG 2026 | verdict |
| --- | --- | --- | --- |
| the votes' median | 90.758 ± 0.060 | 91.188 | Z1 held (0.430 off) |
| fit (a), Γ fixed: M | 90.765 ± 0.068 | 91.188 | Z2 held (0.423 off) |
| median − fit (a) M | 0.0075 | | Z3 held |
| quartile half-width b | 1.698 ± 0.057 | Γ/2 = 1.248 | Z4 held |
| Voigt b from fit (a)'s σ = 1.585 and the PDG's Γ | 1.719 | | Z5 held (1.2% from b) |

- **The two routes agree to 7.5 MeV**, a tenth of either's statistical error. Both stand 0.43 GeV below the PDG, the
  same offset. That is the detector's momentum scale in this sample (0.47%), which no estimator of the peak can remove.
  It sits inside the 0.5 GeV the plan allowed, but nearer its edge than expected.
- **The read's spread is the stage blurred, and no more.** The Breit–Wigner's own half-width, blurred by the Gaussian
  the fit declares (σ = 1.59 GeV), gives 1.719 GeV; the votes' quartiles give 1.698.
- **Fit (b), all free, cannot separate the width from the blur:** Γ 3.77 ± 0.35, σ 0.66 ± 0.42. The likelihood trades
  one for the other along the tail. Γ comes out 1.3 GeV too wide where the radiative tail and the background, neither
  modelled, are taken for width. This was named as the DHV's step before the run. Here it fails without the PDG's Γ put
  in.
- **The window.** ±5 GeV: median 90.779, b 1.394. ±15 GeV: median 90.665, b 1.824. The median moves 0.11 GeV low as the
  low-side tail enters; 21.6% of all events lie below 81 GeV.

A reproduction: the Z's mass and the line's width from CMS dimuons, the votes' median and the Voigt fit one answer. What
the run adds to the series:
- the Cauchy met as nature's line shape, not as a framing;
- its centre found by bits with no fit and no model;
- its width needing a declared Gaussian (the DHV's step) to be split from the resolution.

Not checked: the file against CERN's own record (the portal gave 504), and the sample's momentum-scale correction.
