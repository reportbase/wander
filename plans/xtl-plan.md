# XTL: the deep tail of shower depth, read by one bit an event

*Plan, predictions and kills written 17 December 2026, before the run's script and before any shower depth was read
(Claude; Tom: "plan and run the shower-depth tail test"). The code was checked free first (no `plans/xtl-plan.md`, no
`runs/xtl/`, no XTL in SPN; XMT, the first choice, was taken). Nothing above the "Runs" line is edited after a run.*

## The question

A cosmic ray's air shower grows to a maximum at a depth Xmax (g/cm² of air crossed) and fades. How deep it peaks
depends on where the primary first interacted: for protons, the depth of that first interaction is exponential with
mean λ = m_air/σ_p-air, and it shows in the deepest showers, the tail of the Xmax distribution, which falls as
exp(−Xmax/Λ_η). The Pierre Auger Collaboration (PRL 109 (2012) 062002) measured Λ_η = 55.8 ± 2.3 (stat) ± 1.6 (sys)
g/cm² from the deepest 20 % of hybrid events between 10¹⁸ and 10^18.5 eV, and from it, through air-shower simulations,
σ_p-air = 505 ± 22 (stat) mb at √s = 57 TeV.

The tail past its start X₀ is an exponential with no upper edge. Two routes to Λ:
- **The DHV's: the likelihood**, Λ = mean(Xmax − X₀) over the tail: a sum over every event, a mean.
- **The SHV's: one bit an event at the moved pivot.** The pivot is moved until half the tail lies beyond it (the votes,
  as in ZBW: one comparison an event a step), so it stands at the tail's median m, and Λ = m/ln 2, one logarithm, a
  constant. No sum, no mean; the median is the read's (R1605).

Known before the run, from the formulas: for an exponential the median's information is (ln 2)² e^{−ln 2}/(1 − e^{−ln 2}) =
(ln 2)² = 0.480 of the likelihood's (classical; the best single cut, at 1.594 Λ, would hold 0.648). So the bit pays
about half here: on a clean exponential the mean is the efficient route, and this test does not predict the read
doing better. It predicts the same Λ by the read's route at a named price, on a physical quantity no run has read.

## The data

As CRS: Auger Open Data release 3, `dataSummarySD1500.csv`, sha256
b5abfe82e8a280c1ce571e5d38c85ebc8393e2ba76054e4734e39ebe9d451e1b, outside the repo. Hybrid events carry the
fluorescence reconstruction: `fd_xmax`, `fd_dxmax`, `fd_calEnergy` (EeV), and `fd_hdXmaxEye`, the flag of an eye
selected for the Xmax analysis. Read before these predictions: the flags (3,057 events with such an eye, 34 of them in
more than one row) and the energies (2,256 between 10^17.8 and 10^18.5 eV). No depth has been read.

## Route

- Events with `fd_hdXmaxEye` = 1 and a depth; one row an event (the first); `fd_calEnergy` in [1, 3.162) EeV, Auger's
  bin. The flag is taken as the open data's Xmax selection; whether it carries every fiducial cut of the 2012 analysis
  is not known here, named as the main simplification.
- X₀ is the depth past which 20 % of the bin's events lie (η = 0.2, as Auger), shared by both routes. The tail is the
  events beyond X₀.
- The likelihood: Λ = mean(Xmax − X₀). The bit: the pivot moved by halving steps on the bits (beyond or not), 40 steps
  from [0, 500] g/cm², then Λ = pivot/ln 2.
- The noise as CRS run 3: ten independent bootstraps of 1,000 (seeds 0 to 9), each resampling the whole bin and finding
  X₀ again; σ from all 10,000; the variance ratio the mean of the ten, its standard error their spread over √10,
  floor 0.01.
- Reported, not predicted: η = 0.1 and 0.3; the bin split at 10^18.25 eV; Λ from the best single cut at 1.594 Λ (the
  likelihood's Λ put in, so not a prediction); the depths' resolution (median `fd_dxmax`).

## Predictions (written 17 December 2026, before any depth was read)

- **X1 (one answer).** The bit's Λ lies within 2 bootstrap σ of its difference from the likelihood's.
- **X2 (the price).** The variance ratio, likelihood over bit, lies within 3 standard errors of 0.480.
- **X3 (Auger's Λ_η).** The likelihood's Λ lies within 3σ + 6 g/cm² of 55.8 (σ its bootstrap σ; 6 g/cm² named for the
  selection not reproduced and Auger's systematic 1.6).
- **X4 (an exponential tail).** The tail's counts in eight slots of width m/2 beyond X₀ and a ninth for the rest,
  against the exponential with the likelihood's Λ, give χ² with probability above 0.01 (8 degrees of freedom).

Kills: **KX1** difference beyond 2σ; **KX2** ratio outside its band; **KX3** Λ outside its band; **KX4** χ² probability
at or below 0.01.

## Runs

### Run 1 (17 December 2026): X1, X3, X4 hold; X2 killed

`runs/xtl/xtl.py`, output `runs/xtl/run1.txt`; after the run `runs/xtl/after1.py`, `after1.txt`. 3,057 events with an
Xmax eye; 1,355 between 1 and 3.162 EeV; the depths' median uncertainty 14.8 g/cm². X₀ = 786.4 g/cm² (η = 0.2); 271
tail events, their median 34.4 g/cm² beyond X₀.

- **X1 holds**: the bit gives Λ = 49.57 ± 4.02, the likelihood 47.87 ± 2.93 g/cm², 0.56σ of their difference apart.
- **X2 killed**: the variance ratio is 0.530 (ten bootstraps 0.504 to 0.551, se 0.010) against 0.480, 5.0 se.
- **X3 holds**, by the named allowance: 47.87 against Auger's 55.8, 7.9 apart in a band of 14.8. Without the 6 g/cm²
  it would be 2.7σ low.
- **X4 holds**: the tail is exponential, χ² 5.92 on 8 degrees of freedom, p = 0.66.

What killed X2, read after (`after1.py`): not the shared X₀ (held fixed, the ratio is still 0.534 ± 0.009), and not
the formula (simulated exponential tails of 271 give 0.478, the tail's sd 48.1 equal to its mean 47.9 as an
exponential's is). It is the band. The bootstrap's ratio is itself a statistic of the one sample, and for the median of
271 events it varies from sample to sample far more than resampling the one sample shows: over 100 simulated
exponential samples of 271, each bootstrapped, the ratio has mean 0.522 and sd 0.207, and 37 % of them are at 0.530 or
above. The ten bootstraps measured only the resampling's own noise (0.010), twenty times too small. This is the sixth
band set without the draws' real spread (GPD runs 1, 2, 5, 7; CRS run 2) and a sharper form of the lesson: a bootstrap
of a median on a few hundred events does not measure the median's variance to better than about 40 %, a classical
property of the median's bootstrap (it is a lattice statistic; Hall and Martin 1988). CRS's windows held thousands, and
the bit there is a share, not a median.

Reported: the bit's Λ moves more than the likelihood's with η and with the energy split (η = 0.1: 46.9 and 39.0;
η = 0.3: 51.2 and 55.1; 1 to 1.78 EeV: 48.8 and 54.0; 1.78 to 3.16: 46.4 and 38.5), its tails of 94 to 407 events
holding about half the information. The best single cut, at 1.594 Λ with the likelihood's Λ put in, gives 44.1.

What the run shows: on a quantity of particle physics, the depth of the deepest showers, which carries the
proton–air cross-section, one comparison an event at a pivot moved to the tail's median gives the likelihood's Λ_η
within noise, the tail is exponential, and the price is about half the information, as an exponential's median is known
to cost. The open data's Λ is 47.9 ± 2.9 against Auger's 55.8 ± 2.3 ± 1.6: lower by 2.7σ of this sample, which the
selection's unknowns (whether the flag carries every fiducial cut of 2012, which matter most for the deepest showers)
were allowed for and may explain; not looked into. A reproduction of the route, not of the cross-section. No new rule;
the band lesson is recorded again.
