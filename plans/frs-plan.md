# FRS: the facings' residue in a pull

*10 December 2026. After R1623 (a pull's facings cancel; faceless is a sum come out even) Claude offered to bound any
residue the cancellation leaves against measurements of whether gravity acts the same in every direction and on every
orientation of a body. Tom: "Yes, write the residue test plan". Predictions below are written before any paper with a
measured bound is opened and before any script is written.*

## The question

R1621 and R1623 say the smallest discrete thing has a face and its take is laid on the stage through it, and that a
composite's take is faceless because its parts' faces cancel. Exact arithmetic says when they cancel (SML, RAD, QFC);
it cannot say whether the faces are there. Where cancellation might be incomplete, measurement can. Two places:

1. **A body whose faces are lined up.** If the smallest faced things are the known spin-½ particles and their take of a
   pull goes through the spin face, then a spin-polarized body's faces do not cancel, and its pull depends on which way
   its spins point relative to the source. Experiments with polarized matter measure exactly that.
2. **A body of many faces pointing anyhow.** If each smallest thing leaves a small residue ε that does not cancel (a face
   cut off at its hemisphere never cancels in a finite set, RAD), N such faces pointing at random leave a net residue of
   order ε/√N in a fixed direction in the body, and a body turning relative to the source would feel a pull that varies
   with its orientation. Equivalence-principle experiments measure that.

## Models

- **Model A, the spin face carries the pull.** A spin-½ particle of mass m with spin direction n, at gravitational
  potential Φ (a fraction of c²) from a source in direction e, has the energy U(n) = −mc²Φ(1 + n·e): its face weight
  (1 + n·e)/2, normalized so the unpolarized mean is Newton's −mc²Φ. Its orientation-dependent part is ∓mc²Φ, a spin flip
  costing 2mc²Φ.
- **Model B, a random residue per face.** Each of a body's N smallest things contributes ε of its own share of the pull
  along a direction fixed in it, the directions random; the net is a fractional force ε/√N along a body-fixed direction.
- **Model C, exact cancellation.** Faces cancel exactly in every body of unpolarized matter (spin-½ in any balanced set,
  SML P5), and the spin face does not carry the pull. No residue; nothing to measure.

## Predictions

- **R1, Model A is excluded, by far.** Its sizes, worked out now: Φ_sun at the Earth's orbit is 9.87 × 10⁻⁹ and Φ_earth
  at its surface 6.96 × 10⁻¹⁰, so an electron's orientation-dependent energy is 5.0 × 10⁻³ eV toward the Sun and
  3.6 × 10⁻⁴ eV toward the Earth's centre; a nucleon's (the unpaired one in a nucleus whose spin is one nucleon's)
  0.65 eV toward the Earth's centre. Prediction: the published bounds on an electron spin's energy depending on its
  direction to the Sun (spin-polarized torsion pendulum, Heckel et al. 2008, *Physical Review D* 78, 092006) and on a
  nuclear spin's energy depending on its direction to the Earth's centre (Venema et al. 1992, *Physical Review Letters*
  68, 135) are smaller than these by more than 10 orders of magnitude each. So if the smallest faced things of R1621 are
  real, their face in a pull is not the spin face of electrons or nucleons.
- **R2, Model B's ε is bounded below 1.** Against MICROSCOPE's Eötvös parameter (Touboul et al. 2022, *Physical Review
  Letters* 129, 121102): a body-fixed residue turns with the satellite relative to the Earth and shows at the frequency
  the experiment measures. With test masses of 0.3 to 0.4 kg (N ≈ 2.4 × 10²⁶ nucleons, 1/√N ≈ 6.4 × 10⁻¹⁴) and |η| of a
  few × 10⁻¹⁵, the bound is ε ≲ |η|√N, a few × 10⁻², and the Eöt-Wash rotating torsion balance (Schlamminger et al. 2008,
  *Physical Review Letters* 100, 041101) gives a bound of the same order. Prediction: ε < 0.1 from each. This is a bound,
  not a test the reading could fail: Model B has no amplitude of its own.
- **R3, Model C, stated.** Exact cancellation predicts no residue, consistent with any null result; it is what is left
  standing if R1 holds and R2 bounds ε below 1.
- Kill **KF**: R1 killed if either bound is within 10 orders of magnitude of Model A's energy (Model A then not excluded
  by far, or not excluded at all); R2 killed if the bound on ε from either experiment is 0.1 or more.

## Method

Each bound is read from the paper's abstract or its stated result, with the experiment's own definition of the coupling
converted to an energy for one particle's spin flip (R1) or a fractional differential acceleration (R2), the conversion
written out in the script. Sources, their identifiers and what was read are recorded under the run. No data files: the
numbers are the papers' published limits.

## Runs

(Results below this line.)

**Run 1** (10 Dec 2026; Tom: "Orientation, go ahead with all of it"; `runs/frs/frs.py` → `frs.txt`, plain arithmetic on
published values, under a second). **Killed: R1 holds, R2 killed.** The plan named no confidence level; the run uses 2σ
(|mean| + 2σ) throughout and reports 1σ where it changes a verdict.

Sources read (after the plan was committed):
- Heckel et al. 2008, arXiv:0808.2673 (the *Physical Review D* 78, 092006 paper), read on ar5iv: Sec. VII.C, "We find
  that βsun=(−0.62±1.30)×10−22 eV", with V_N = −5.04 × 10⁻³ eV "the Newtonian potential energy of a laboratory electron
  in the field of the sun" and η̃ ≡ ([m_g]_t − [m_g]_a)/(½([m_g]_t + [m_g]_a)) = 2β_sun/V_N; Eq. (53), toward the galactic
  centre, η̃ = (+0.2 ± 1.1) × 10⁻²¹; abstract, "≈10²³ polarized electrons".
- Venema et al. 1992, *Physical Review Letters* 68, 135, abstract (OSTI 5084860): "the spin-dependent component of
  gravitational energy is less than 2.2×10⁻²¹ eV".
- Touboul et al. 2022, *Physical Review Letters* 129, 121102 (arXiv:2209.15487): η(Ti, Pt) = [−1.5 ± 2.3 (stat)
  ± 1.5 (syst)] × 10⁻¹⁵. The test masses' dimensions as published (SUEP inner PtRh10: radii 30.801 and 39.390 mm, length
  43.330 mm; outer TA6V: 60.802, 69.401, 79.831 mm), masses from those with nominal densities (19.99, 4.43 g/cm³).
- Schlamminger et al. 2008, *Physical Review Letters* 100, 041101 (arXiv:0712.0607): η(Be, Ti) = (0.3 ± 1.8) × 10⁻¹³; four
  Be and four Ti bodies of 4.84 g (the ar5iv text garbled the figure; worth a check against the PDF). *(Checked in the
  paper, 27 December 2026: η = (0.3 ± 1.8) × 10⁻¹³, as here.)*

Results:
- **R1 holds.** The paper's own V_N, 5.04 × 10⁻³ eV, is the plan's number. Model A puts β_sun at that size (η̃ = 2); the
  measured |β_sun| < 3.2 × 10⁻²² eV excludes it by 19.2 orders. A nuclear spin toward the Earth: Model A 0.65 eV, the
  limit 2.2 × 10⁻²¹ eV, 20.5 orders. The galactic centre: η̃ < 2.4 × 10⁻²¹ against Model A's 2, 20.9 orders. The spin face
  of electrons and nucleons does not carry the pull.
- **R2 killed.** MICROSCOPE's masses are 1641 g (PtRh) and 1244 g (TA6V), not the plan's 0.3–0.4 kg, which weakens the
  bound: ε < 0.144 at 2σ (0.088 at 1σ). The Eöt-Wash bodies are small: ε < 0.94 at 2σ (0.51 at 1σ). Neither is below 0.1
  at 2σ; the Eöt-Wash one is not at 1σ either. The prediction stays killed. What the run does show: a residue of order one
  per smallest thing (ε ≈ 1) is excluded by MICROSCOPE, about sevenfold at 2σ; ε of a tenth is not reached. Model B's
  projection onto the source direction is taken as 1 (a random body-fixed direction would lower the effective residue by
  about √3), so the bounds are rough to that factor.
- **R3 stands.** Exact cancellation, with the pull not carried by the spin face, is what is left.
