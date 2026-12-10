# TNS: a tensor paint, and whether summed reads reach linearized general relativity

*Plan and predictions written 10 December 2026, before the script was written or run (Claude; Tom: "Interesting result.
What would Einstein say about this", then "Yes, make the correction, and run the tensor test"). The correction: GEQ's G5
listed light bending at twice the Newtonian angle among what a linear sum cannot give. Linearized general relativity is
linear and gives it; what blocked it in GEQ was the scalar paint (mass alone), as in Nordström's scalar theory (1912–13),
not the linearity. This run tests that. Every piece is textbook: linearized gravity in harmonic gauge (Einstein 1916;
e.g. Misner, Thorne and Wheeler 1973, ch. 18; Carroll 2004, ch. 7), the PPN parameter γ (Eddington 1922; Will 2014),
and the Cassini measurement of γ (Bertotti, Iess and Tortora 2003). Nothing above the "Runs" line is edited after the run.*

## The step

GEQ's reads carried a scalar paint, the mass met along a ray. Let each smallest thing's paint be the whole source,
energy and momentum, T_μν, read along each ray. Summed over directions and weighted by distance (∫ dΩ ∫ T r dr, the
same change of variables as GEQ, r² dr dΩ = dV), each component gives ∫ T_μν(x′)/|x − x′| dV. In linearized general
relativity (signature −+++, G = c = 1, harmonic gauge) the trace-reversed perturbation is exactly that sum times 4:
h̄_μν = 4 ∫ T_μν/|x − x′| dV. So the question is what each paint gives for light.

## Predictions

- **X1, the tensor paint gives the linearized metric.** For a static mass (T_00 = ρ, the rest 0) the summed reads give
  h̄_00 = 4M/r and h̄_0i = h̄_ij = 0 outside; trace-reversed, h_00 = 2M/r and h_ij = 2M/r δ_ij, the Schwarzschild metric's
  weak-field form (isotropic coordinates): g_00 = −(1 − 2M/r), g_ij = (1 + 2γM/r)δ_ij with γ = 1. Exactly (sympy), from a
  uniform ball's summed reads by the GEQ change of variables.
- **X2, light bent by the full angle.** A ray at impact parameter b along z: the deflection ½∫ ∂_b(h_00 + h_zz) dz is
  4M/b exactly, (1 + γ)·2M/b with γ = 1: twice the Newtonian 2M/b. The integral is rational in b and holds no π.
- **X3, the scalar paints.** (a) Mass alone, carried only into g_00 (the Newtonian limit, h_ij = 0): γ = 0, deflection
  2M/b, half. (b) Mass alone as Nordström's conformally flat metric, g_μν = (1 − 2M/r)·η_μν to first order: γ = −1,
  deflection 0, light not bent at all. Both exactly.
- **X4, against the measurement.** The Cassini radio link (Bertotti, Iess and Tortora 2003, *Nature* 425, 374) measured
  γ − 1 = (2.1 ± 2.3) × 10⁻⁵ from the Shapiro delay. Prediction: the tensor paint (γ = 1) lies within 1σ; the scalar
  paints (γ = 0, −1) lie about 4 × 10⁴ and 9 × 10⁴ σ away. The Shapiro delay itself, from the same metric, is
  (1 + γ)·2M·ln(4 r₁ r₂/b²) for a ray grazing at b between distances r₁, r₂ ≫ b (checked exactly to that order).
- **X5, what stays out of reach.** Stated, not tested: the perihelion advance needs g_00 to second order in M (the
  nonlinearity, PPN β), which a linear sum cannot give; strong fields likewise; equal fall stays a premise.
- Kill **KX**: X1–X3 fail in exact arithmetic, or X4's tensor value lies outside 1σ of Cassini.

## Runs

(Results below this line.)

**Run 1** (10 Dec 2026; `runs/tns/tns.py` → `tns.txt`, sympy, about 1 s). Not killed.
- **X1 holds.** The distance-weighted read of a uniform ball, summed over directions, is M/D exactly outside; h̄_00 = 4M/r
  trace-reversed gives h_00 = h_11 = h_22 = h_33 = 2M/r; γ = 1.
- **X2 holds.** Deflection 4M/b, no π.
- **X3 holds.** Mass into g_00 alone: 2M/b (γ = 0). Nordström: 0 (γ = −1).
- **X4 holds.** Against Cassini: γ = 1 at −0.91σ; γ = 0 at −43 479σ; γ = −1 at −86 957σ. The one-way Shapiro integral is
  M(1 + γ)(asinh(Z₁/b) + asinh(Z₂/b)), which tends to (1 + γ)M ln(4Z₁Z₂/b²); the plan's (1 + γ)·2M·ln(4r₁r₂/b²) is the
  round trip, twice that, as radar measures it (the plan did not say which; recorded here).
- **X5 stated.** A reproduction of linearized general relativity; the nonlinear part stays out of reach.
