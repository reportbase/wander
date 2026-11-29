# ACS: ACT with stations spaced evenly on the ground, and Dampney's window

29 Nov 2026. Tom: "What's next", then "1 2" (this, and a citation trace in `plans/act-literature.md`). After ACT runs
1–3 (`plans/act-plan.md`; R1302–R1307) and its search (R1306): a survey's stations are spaced evenly along the ground,
not at the read's equal-heat places. What becomes of ACT's parting law then, and does Dampney's empirical window for
equivalent sources (sources 2.5 to 6 station spacings deep; Dampney 1969, seen at snippet depth only) fall out of it?

## Set-up

As ACT: G = 1 in GAR's units, a point mass M at (m, −c) pulls 2π·M·C(x; m, c) on the ground; total mass 1 on the
segment [L₁, L₂] = [−3, 5] at depth c = 1, smeared (λ = 1/8) or as N equal masses at the midpoints of N pieces
(spacing s = 8/N). The reader stands at height d over x = 0; d = 4 here (higher than ACT's 1.5, so the poles of the
read's own kernel at ±id stay far from the axis and the masses' poles set the error). The read is the Poisson average
of the pull from height d, R_∞ (exact: the heights add). Stations sit at x_j = jΔ, every whole j, and the read is
R_Δ = Δ·Σ_j P_d(x_j)·g(x_j), P_d(x) = d/(π(x² + d²)). For a point mass the integrand is rational, so
Δ·Σ_j f(jΔ) = −π·Σ_poles r_p·cot(πp/Δ) exactly (r_p the residues). The smear's read is ∫λ·R_Δ(m) dm. E = R_Δ − R_∞.
mpmath, 60 digits.

## What I expect, worked out before the run

For a point mass, E_point(m) is led by its own pole m + ic: E_point ∝ r(m)·e^(2πi·m/Δ)·e^(−2πc/Δ) (the read's poles
at ±id add e^(−2πd/Δ), smaller by e^(−6π/Δ)). The row sums this over the midpoints m_j, the smear integrates it, and
the midpoint sum of e^(iωm) against its integral is exactly (ωs/2)/sin(ωs/2) for any ω. So with x = π·s/Δ (π times the
stations per mass spacing):

E_row/E_smear → x/sin x,

the trigonometric twin of ACT's x/sinh x. On the read's equal-heat places the aliasing is hyperbolic and never
resonates; on even stations it is a sine, and it resonates where a station falls on every mass's period (s/Δ = 1,
x = π). The row parts from the smear where |x/sin x − 1| = 1, at x* = 1.8955, s/Δ = 0.6034 stations per mass.

Dampney's window, in the same terms: equivalent sources one per station (s = Δ) at depth z, u = z/Δ. The pull of such a
row of equal sources, read on the ground, is the periodic Cauchy (CDW): its half-ripple over its mean is exactly
1/sinh(2πu). The equivalent-source matrix of N sources under N stations (periodic, N even) is circulant with
eigenvalues Σ_n e^(−z|k + 2πn/Δ|)/Δ; its condition number is exactly cosh(πu). So both of Dampney's concerns (too
shallow: the field between stations not represented; too deep: ill-conditioned) are one exponential, and
ripple·cond² = coth(πu)/2 → ½. At his bounds: u = 2.5, ripple 3.0·10⁻⁷, condition 1.29·10³; u = 6, ripple
8.6·10⁻¹⁷, condition 7.7·10⁷. My expectation: the discreteness law does not explain his lower bound (at a survey's
precision of 10⁻³ the ripple is passed at u = 1.21, about half his 2.5), and his upper bound sits where the condition
number reaches single precision's reach (about 10⁸).

## Predictions (committed before the run)

- **E0 (check).** The cot closed form for one point mass equals the station sum taken directly (mpmath nsum) to 10⁻²⁵,
  at three Δ and three m.
- **E1 (the law on even stations).** For N = 64 (s = 0.125), E_row/E_smear (both real; their ratio) within 5% of
  x/sin x for x = π·s/Δ at twelve points in [0.2, 2.5].
- **E2 (the parting point).** Stepping Δ down, the first s/Δ at which |E_row − E_smear| ≥ |E_smear| is within 3% of
  0.6034.
- **E3 (per mass).** N = 32 (s = 0.25) gives the same curve in x as N = 64 within 5% at the same twelve x.
- **E4 (resonance).** At s/Δ = 1 (x = π), |E_row/E_smear| > 20 for N = 64, while on ACT's equal-heat places no such
  resonance exists (x/sinh x is monotone; checked on the formula, not rerun).
- **D1 (ripple).** The row of equal sources at depth z, one per station spacing, read on the ground at its masses and
  midway: half-ripple over mean equal to 1/sinh(2πu) to 10⁻²⁵ at u = 0.5, 1, 2.5, 6.
- **D2 (condition).** The circulant matrix for N = 64 sources under 64 stations (periodic): condition number equal to
  cosh(πu) to 10⁻²⁰ relative at the same u (exact for even N).
- **D3 (the window, read).** Dampney's bounds are not points of the discreteness law at a survey's working precision:
  the ripple at u = 2.5 is below 10⁻⁶, and the 10⁻³ point is at u < 1.3. His upper bound's condition number is between
  10⁷ and 10⁹.

Kill: any clause outside its tolerance. E1–E4 are the test that can fail: if the ratio is not x/sin x, ACT's law does not
carry to a real survey's spacing in this twin form. D3 is a reading of a rule seen only at snippet depth (his own
criterion and its reasons unread); D1, D2 are exact.

## Runs

(below this line, written after the run)
