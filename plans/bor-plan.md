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
