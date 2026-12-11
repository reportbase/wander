# BOR: the Boris pusher read as pairs

*Plan, predictions and kills written 11 December 2026, before any script (Claude; Tom: "what other physics engi!nes
could we rewrite like pool", then "yes" to writing the three plans BOR, TAY and CAS). Nothing above the "Runs" line is
edited after the run.*

## The question

The pool engine is SHV in code (R1604): a direction is a pair, a turn is tangent addition, an angle appears only where a
writer writes one. The standard integrator for a charged particle in a magnetic field, Boris's (1970), turns the
velocity by a half-slope, t = (q/m)·B·Δt/2, with s = 2t/(1 + t²), and never calls a trigonometric function. The run asks
whether Boris's step is already the read's arithmetic, tangent addition on pairs, exactly, and what that costs and wins
at the size measured.

## Known beforehand

- Boris 1970 (Proc. Fourth Conf. Num. Sim. Plasmas): v⁻ = v + (q/m)EΔt/2; v′ = v⁻ + v⁻ × t; v⁺ = v⁻ + v′ × s;
  v_new = v⁺ + (q/m)EΔt/2. The rotation from v⁻ to v⁺ is by the angle 2·arctan|t| about B.
- That the rotation is a Cayley transform, and its half-angle reading, is in print (Birdsall and Langdon, *Plasma
  Physics via Computer Simulation*; Qin et al. 2013, PoP 20, 084503, volume preservation; Zenitani and Umeda 2018, PoP
  25, 112110). Expected found; what may not be stated is the step as pairs composed by tangent addition, the SHV's.
- Classical: the true gyration turns ωΔt = 2|t| a step; Boris turns 2·arctan|t|, so each gyration lags by
  2π(1 − arctan(t)/t), about (2π/3)t² of its phase to lowest order (Birdsall and Langdon).
- The pool engine's audit (ENG, PEB) and RWC's rational turn, cos φ = 1 − (ωh)²/2.

## Keep the case

t, s and the velocity's slope σ = v_y/v_x are ratios; Δt, q/m and B enter only as the one product t, the engine's one
top (R1449). No amount is read; no bridge crossed except where E × B drift is compared with E/B, an amount carried in.

## Predictions

- **B1 (exact).** With B along z and E = 0, the velocity's slope after one Boris step is σ ⊕ (t ⊕ t), where
  a ⊕ b = (a + b)/(1 − ab), the turn by the half-slope t taken twice. Checked in rational arithmetic (Python Fraction)
  on 1000 random rational (vₓ, v_y, t), every one equal. *Kill:* any inequality.
- **B2 (exact).** |v⁺|² = |v⁻|² exactly in rational arithmetic for every rational t and v (3D, B in a random rational
  direction). *Kill:* any inequality.
- **B3 (float).** Over whole gyrations the phase lag per gyration is 2π − N·2·arctan(t) with N = π/t steps; it equals
  2π(1 − arctan(t)/t) and, for t ≤ 0.05, (2π/3)t² to within 2% of itself. *Kill:* off by more.
- **B4 (float).** With E ⊥ B, the guiding centre drifts at E × B/B² to within 10⁻⁹ relative, averaged over whole
  gyrations, at t = 0.1 (known for Boris). *Kill:* off by more.
- **B5 (float).** The step's Jacobian in (x, v) has determinant 1 to 10⁻¹² (Qin et al. 2013). *Kill:* off by more.
- **B6 (search).** Literature checked for the step stated as pairs turned by tangent addition. Prediction: the
  half-angle and Cayley readings found; the pairs-and-tangent-addition statement not found. Recorded either way, with
  R1619's rule (claim the assembly only).

## What it would show

If B1–B2 hold, a standard method of plasma physics is the read's turn in code, written in 1970: a reproduction, the
Boris step, with the SHV's reading named. It is not a claim that the SHV is preferred in plasma physics (R1627).

## Runs

### Run 1, 11 December 2026 (Tom: "proceed")

`runs/bor/bor.py`, output `runs/bor/run1.txt`; the first output, with two faulty checks, kept as `run1_first.txt`.

- **B1: killed as written.** The slope after one step equals σ ⊕ (t ⊕ t) in 13 of 963 cases (coincidences) and
  σ ⊕ (−t ⊕ −t) in 963 of 963. The prediction wrote the turn's sense wrongly: Boris's v × t turns a positive charge
  clockwise about B, the Lorentz force's sense, so the half-slope enters as −t. The −t form is found, not predicted;
  the claim that the step is tangent addition by its half-slope taken twice stands with that sign.
- **B2: holds.** |v⁺|² = |v⁻|² exactly in 1000 of 1000 cases, 3D.
- **B3: holds.** Phase lag per gyration 2π(1 − arctan t/t) against (2π/3)t²: ratio 0.99850 (t = 0.05), 0.99976,
  0.99994, 0.99999 (t = 0.005); within 2%.
- **B4: holds (check corrected).** The first check fitted a line through a gyrating path and read 6.2·10⁻⁹, the
  leftover gyration's, not a drift averaged over whole gyrations as B4 asks. Corrected, prediction unchanged: the drift
  E × B/B² is the step's exact fixed point in fractions, 1000 of 1000 random rational fields and steps.
- **B5: holds (check corrected).** The first check's central differences in float read det 1 − 2.2·10⁻¹¹, their own
  error. Corrected: the step is affine for fixed fields, its matrix had exactly in fractions; det = 1 exactly, 200 of
  200 (3D, random rational B, E, Δt).
- **B6: holds.** Found: the half angle α = arctan t (Zenitani and Umeda 2018, arXiv 1809.04378; Zenitani 2025, arXiv
  2505.02270, its tan τ/τ = 1 + τ²/3 + …), the rotation by 2 arctan T with its cosine and sine computed from T, no
  trigonometry (JACoW WEP5134), the Boris step as the first term of a tan(θ/2) series (arXiv 2108.02426). Not found
  (two searches): the step stated as slopes composed by tangent addition.

So: a reproduction of the Boris step by the read's arithmetic, exact, with the sign corrected after the run.
