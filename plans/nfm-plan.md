# NFM: the noise hypothesis on a measured system

*Plan, 29 December 2026 (Tom: "plan a measured test of the noise hypothesis"). Written, committed and merged before
any search for the system or any look at its data. The code was checked free first (no `plans/nfm-plan.md`, no
`runs/nfm/`, no NFM in SPN, `docs/files.md`, the paper or the plans). An internal document (R1203). Nothing here is a
ruling, and no R number is taken.*

## Why a measured system

C4.47, the noise hypothesis (R1945), says K is the first count at which the fisheye next to home is no more than the
system's noise: K ≈ π/√(8σ) = 1.11/√σ for a noise σ given as a share, and K ≈ (π³/(32σ))^⅓ = 0.99/σ^⅓ as an amount.

NFC run 4 failed it on the q-state clock model (`plans/nfc-plan.md`). There the q places passed for continuous at
q·s* ≈ 3.7 to 4.0, one over the spread s*, and the hypothesis gave 3 to 6 times too few. That was a simulation, no
evidence about the world. The paper now says "No measured system has been tried". This plan is for one.

## What a system must have

All four are needed, and each is checked before any number is taken from the system.

1. **Even places on a ring.** q equal places that a thing's direction or phase is held to, with q ≥ 5, so that there is
   heat or noise at which the places pass for continuous while the direction is still held. The places may be handed
   (by a crystal) or found.
2. **A measured washing out.** A measured point at which the q-fold places stop mattering: a crossover or transition
   heat, or a measured q-fold order parameter falling away while the direction stays ordered.
3. **A measured spread.** The spread of the direction at that point, measured directly. That means a distribution of
   the angle or phase, or a root-mean-square deviation of it, from scattering, imaging or local probes, at or near the
   washing out. It must not be inferred from the clock law or from a fitted model, which would make the test circular.
4. **Sources that can be read.** The numbers have to come from published measured values or open data, read by this
   session. A source behind a login goes in `plans/to-do.md` for Tom, and is not guessed at.

**Which spread.** It is declared before any data are read. It is the root-mean-square deviation of the direction, in
radians, between neighbouring units where it is measured that way, as in NFC, and otherwise about the local mean. The
source's own definition is quoted and converted to this form. If it cannot be converted without a model, the system
fails criterion 3.

## Run 1: find the system (a search, no data scored)

- **Candidates to try first**, named here so they are not picked by their numbers:
  - the hexagonal manganites (RMnO₃), whose trimerization angle is held to 6 places and is reported to wash out into a
    continuous U(1)-like state near the ordering heat;
  - colloids or other particles on a substrate patterned with q-fold places, imaged directly;
  - two-dimensional magnets or adsorbed layers with a measured q-fold anisotropy, q ≥ 5;
  - any other measured realization of a q-state clock model with q ≥ 5 that the search turns up.
- **The search.** Web searches with sources read whole where they can be reached, by the web-fetch agent, and
  otherwise only from summaries, which is said.
- **The record.** Each candidate is listed in the results against the four criteria, met or not and why, with the
  source and the page or figure for each number.
- **The choice.** The first candidate that meets all four, in the order above, is chosen. A later one is used as a
  second system only if it also meets all four. If none does, run 1 says so, the plan stops there, and nothing is
  scored.
- **A ban.** No number from a candidate's washing out and spread together is written down until it has been chosen. A
  number read along the way to check a criterion is recorded as read, and the order kept.

## Run 2: score it (measured)

`runs/nfm/score.py`, written and committed after run 1 chose the system and before its two numbers are entered. Its
inputs, `runs/nfm/inputs.md`, are each number with its source, page or figure, units and conversion.

For each chosen system with q places, washing out where the measured spread is s*:

- the hypothesis's count under the σ declared, K_h = π/√(8s*), and as an amount, K_a = (π³/(32s*))^⅓;
- the clock law's product, q·s*.

Where the source gives a range or an error, the scoring is done at both ends.

## Predictions

- **M1, on the hypothesis.** K_h is under half of q, and so is K_a, at both ends of the measured range.
- **M2, the clock law, a reproduction.** q·s* is between 2.5 and 6.

**What would fail the hypothesis.** M1 holding: on a measured system the q places pass for continuous at a count more
than twice the one the hypothesis gives, under the σ declared and as an amount.

**What would save it.** K_h within a factor of 1.5 of q, at either end of the range, under the σ declared.

**The other way.** K_h more than 1.5 times q, at both ends, also fails it, by too many places.

**Between the two.** K_h between half of q and two thirds of q is "not told". Run 2 is also not told if the measured
spread's range runs across that band.

**Not told for run 1.** No candidate meets all four criteria.

## What it would and would not say

- **If M1 holds:** the hypothesis, as said, fails on one measured system, with what was measured named. The paper's §4
  sentence "No measured system has been tried" would change, and that wording goes to Tom.
- **What it never says.** A crystal hands its q, so a measured clock system tests the hypothesis's number and not that
  physical space finds K. Never say from it that a material finds or sets K (R1809, R1958), nor that this is a
  prediction of the series' own (R1805).
- **If it saves the hypothesis:** the two systems, the made and the measured, disagree. The measured one would be
  checked again, and the clock model's account of it asked about, before anything is written.

## Results

### Run 1: the search (29 December 2026; Tom: "start run 1")

**Not told: no candidate meets all four criteria, so nothing is scored and the plan stops here.** No washing out and
spread were written down together. Two numbers were read to check criterion 2, and they are recorded as read.

**How it was searched.** Six web searches, for the four kinds of candidate in the plan's order, then arXiv's own
search. Three papers were read whole: arXiv 1707.09649 and arXiv 2511.16065, downloaded each into its own directory
and read as text, and the arXiv search pages. Every other source is from search summaries only, and is marked so. The
network refused nature.com's login page, osti.gov, ethz.ch, PubMed and Europe PMC; arxiv.org, osti.gov and
nature.com were allowed during the run, but the Nature article still asks for a login.

Files read, by sha256 (not committed):

- `1ba238f1ee72ab6c4fbb63b2adfba3448c99243e0f4faf3b9f3b530bf681857b`, arXiv 1707.09649 (12 pages)
- `ad587a9df4ad16f8acc6c5289c412758ac70cad7bad981b0fa3cf3e95ed0360b`, arXiv 2511.16065

**1. The hexagonal manganites.**
- **YMnO₃, by neutron total scattering** (Skjærvø et al., *Phys. Rev. X* 9, 031001, 2019; arXiv 1707.09649, read
  whole).
  - Criterion 1 is met: six places, Φ = nπ/3 (§I).
  - Criterion 2 is not met. Its Fig. 5 has the six places fixed at low heat, the local angle smeared between 800 K and
    T_C with each domain's mean angle held, and only near T_C the system disorders "between all possible angles Φ".
    So the places stop mattering where the long-range order goes too, not at a heat with the direction still held.
    The 800 K mark is the onset of fluctuations, not a washing out. (That the bulk, being three-dimensional, has no
    separate heat for this is my reading, not the paper's.)
  - Criterion 3 is not met. The paper infers the fluctuations of Φ from how its fits fail: "Instead, we propose that
    the system has large Φ order parameter fluctuations" (§III), and its Fig. 5 is a picture. It gives no measured
    spread of Φ, about the mean or between neighbours.
- **YMnO₃ films, by electron energy-loss spectroscopy** (ETH Zürich, from a summary only; the host was refused).
  The local angle is said to broaden to a continuum at T_C. The washing out is again at T_C, and no spread was seen.
  Not met.
- **ErMnO₃, by STEM** (Holtz et al. 2017, from summaries). Histograms of Q and Φ at room heat show the six domains,
  far from any washing out. Criterion 2 is not met.

**2. Colloids on a patterned substrate.** None found with q ≥ 5 places on a ring, a washing out and a measured spread.
The closest, colloids in circular traps going from three-fold to six-fold (arXiv 1809.04326, from a summary), have no
direction held to q places.

**3. Two-dimensional magnets and adsorbed layers.**
- **Monolayer NiPS₃, by transport** (Cheon et al. 2025, "Nature of 2D XY antiferromagnetism in a van der Waals
  monolayer", arXiv 2511.16065, read whole).
  - Criterion 1 is met: hexagonal anisotropy in the monolayer (Fig. 3).
  - Criterion 2 is met. There are two measured heats, T_C = 124 K from the peak of dG/dT and T* = 60 K where the
    magnetoresistance and the six-fold spin-flop set in (Fig. 4). These are the two numbers read along the way.
  - Criterion 3 is not met. Transport gives no spread of the spin direction, and any spread from the exchange would
    come from the clock law, which the plan bars.
  - Its data are open (Yareta, University of Geneva), but they are resistance data.
- **Monolayer NiPS₃, by optical second-harmonic micropolarimetry** (Gao et al., *Nature Materials* 25, 1361–1369,
  2026). The article asks for a login and no preprint was found on arXiv. From summaries only: a BKT phase that gives
  way, on cooling, to six-fold long-range order, the polarimetry pattern going six-fold. Whether it measures a spread
  of the direction is not known. Criterion 4 is not met for now; the article goes in `plans/to-do.md`.
- **CF₃Br on graphite** (Monte Carlo and X-ray work, from summaries): a six-state clock model on a triangular lattice.
  The summaries say the fluctuations of the middle phase would be far below what X-ray or neutron diffraction on such
  layers can see. Criterion 3 is not met.

**4. Others.** Every other q ≥ 5 clock result the searches turned up was simulation or theory.

**The lead closed** (the same day). Tom gave the article, read whole and not committed (sha256
`8d47f97034f271a094a7ace75cc1b01fe71ee8be806c0a7f7a21317453574081`); its supplementary information was not given. Gao et
al. measure the two heats in the monolayer by optical second harmonics: T_BKT ≈ 141 K from the scaling of the signal
(Fig. 3d), and T_N = 120 K from a kink in it and from the patterns turning two-fold below 120 K (Figs. 3d, 4b). These
are the two numbers read along the way. The article itself gives the transport heats as 124 K and 60 K, and puts the
difference down to the devices and their gating. Criterion 3 is still not met. The signal goes as the square of the
order parameter's size, and ρ measures only how two-fold the pattern is (equation (4)); neither is a spread of the spin
direction. Between the two heats the six lobes come from "spatial and temporal averaging over multiple fluctuating
domains", with no spread given. The six-fold anisotropy K₆ = 2 meV is a setting of their Monte Carlo, not a measurement,
and a spread from it would come from a model, which the plan bars. Tom then gave the article's other files, read and not
committed: its reporting summary (MOESM2, `0188bbf5…`) and the source data for Figs. 2, 3, 4 and Extended Data Fig. 1
(MOESM3 to MOESM6, `c9e4c8e6…`, `6128da5f…`, `ca841d55…`, `b64a4e0f…`). The source data hold the Raman spectra, the
signal against heat, its square root against 1 − T/T_N, the polar patterns at each heat with ρ, and the Monte Carlo's
structure factors. None of them is a spread of the spin direction. ρ and the polar patterns carry the spin direction
only through the fitted tensor model and averaged over domains in the spot, so a spread taken from them would need a
model, which the plan bars. Last, Tom gave the Supplementary Information (MOESM1, 41 pages, `2022247c…`), read whole as
text and not committed. Its Supplementary Notes 4 to 7 work out where the signal comes from and how its patterns follow
from symmetry. Supplementary Note 3 writes the model as the q-state clock model and gets K₆ only by matching the Monte
Carlo's contrast between the two phases. From that it puts "the true effective six-fold anisotropy in the material" in
"the hundreds of µeV range", and says the simulated sheet is about ten times smaller than the laser spot. No note
measures a spread of the spin direction, at T_N or anywhere. Every file of the article has now been read, and run 1
stays not told.

**A second search** (the same day; Tom: "search further"), for a system whose units' directions are seen one by one,
since only that gives the spread without a model, and for q ≥ 5 compounds not tried yet. Read from abstracts and search
summaries only; no candidate's washing out and spread were written down together.

- **Ions in a flat trap** (Podolsky, Shimshoni, Morigi and Fishman, PRX 6, 031025, 2016; arXiv 1511.08814, abstract):
  the crystal buckling into three planes maps onto the six-state clock model, with two heats and a middle phase. A
  proposal: the abstract discusses "experimental realizations" and no thermal measurement is reported. Criterion 2 is
  not met.
- **Nanomagnet arrays imaged one by one** (XMCD-PEEM on thermally active arrays; the artificial XY system of Leo et al.,
  Nature Communications 9, 2850, 2018, from summaries): the imaged arrays found are Ising-like, two directions each,
  and the XY array is square, four-fold, and read by muons. Criterion 1 is not met.
- **Tilted hexatic smectic films** (Dolganov and coworkers; Brock and coworkers, from summaries): the director takes
  discrete directions about 30° apart below the hexatic transition, and X-rays give the bond angles' Fourier
  coefficients. No washing out of q places at a lower heat was found. Criterion 2 is not met.
- **CoCl₂ in graphite** (stage 1, from summaries): two heats, about 9.9 K and 7.7 K, and a six-fold in-plane anisotropy
  of about 10 Oe, from susceptibility. No measured spread. Criterion 3 is not met.
- **BaNi₂V₂O₈** (summaries): a honeycomb XY magnet whose six-fold anisotropy is "anticipated", with ESR and NMR line
  widths near the BKT heat. No second heat and no spread were found. Criteria 2 and 3 are not met.
- **Others.** The search for macroscopic rotors, colloids and dusty plasmas held to q places turned up simulations
  only.

The one kind of system that would meet criterion 3 without a model, units seen one by one with q ≥ 5 places and both
heats measured, has not been built, as far as this search could tell. Run 1 stays not told.

**Closed** (the same day; Tom: "close"). The search ends here, not told, and run 2 is not run: no `runs/nfm/score.py`
was written, since no system was chosen. A later session that finds a system meeting all four criteria starts from
run 2 as planned, with its script committed before the two numbers are entered.

**What it says.** The hypothesis is untested on measured data. No measured system was found where both the q places'
washing out and the spread of the direction there are measured. Gao et al.'s polarimetry, the one lead left, measures
the two heats and no spread. The paper's "No measured system has been tried" still holds, so nothing in the paper
changes.

*30 December 2026.* The hypothesis this plan tested is retired (Tom: "retire our fisheye hypothesis if a better theory
is available"; `plans/nfc-plan.md`, "Retired"). Run 2 will not be run.
