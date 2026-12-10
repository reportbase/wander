# PRH: Mercury's perihelion, and whether summed reads carry gravity's first nonlinear order

*Plan and predictions written 10 December 2026, before any script was written or any value read (Claude; Tom: "what's
next", then, of the perihelion, "Yes, write the perihelion plan"). TNS reached linearized general relativity with a
tensor paint (γ = 1) and stated what stays out of reach (TNS X5): the perihelion advance needs g_00 to second order in
M, PPN β, which a linear sum cannot give. This run asks what the sum needs to give it. Every piece is textbook: the PPN
metric and the perihelion formula (Eddington 1922; Robertson 1962; Will 2014, *Living Reviews in Relativity* 17, 4),
the field's own energy as a source of gravity (the relaxed Einstein equations in harmonic gauge; Landau and Lifshitz
1975 §96; Poisson and Will 2014, ch. 6–7), and the iteration of linear gravity with its own energy as source (Gupta 1954;
Kraichnan 1955; Feynman's lectures 1962–63; Deser 1970). Nothing above the "Runs" line is edited after the run.*

## The step

The sum of faced reads (GEQ, SHF, TNS) is one operator: a paint P, met along each ray and weighted by distance, summed
over directions, gives S[P](x) = ∫ P(x′)/|x − x′| dV (the change of variables r² dr dΩ = dV). TNS took P = T_μν and got
the linear metric. A pull carries energy; the second order is that energy read as paint in its turn, a pull on a pull.
The question is which paint, and whether the sum then gives β = 1.

Units G = c = 1. The PPN metric to the order needed: g_00 = −1 + 2U − 2βU², g_ij = (1 + 2γU)δ_ij, U = M/r outside a
static mass. For a test body on a bound orbit, the perihelion advances per orbit by Δϖ = ((2 + 2γ − β)/3)·6πM/p, with
p = a(1 − e²). With γ = 1 (TNS) the factor is (4 − β)/3, 1 at β = 1. The 2π in 6π is the orbit's full turn, a declared
total (R1603), named here.

## Predictions

- **P1, the operator on the pull's own energy.** For a mass M of radius R, the paint |∇U|² = M²/r′⁴ outside R, summed:
  S[|∇U|²](r) = 4πM²/(Rr) − 2πM²/r² for r > R, exactly (sympy, shell by shell). The 1/r part is the field's energy
  outside R and goes into the mass measured from afar (renormalization); the −2πM²/r² part is what reaches β.
- **P2, the pull's energy as mass paint gives the wrong β.** Take the paint to be ρ plus the Newtonian field energy,
  ε = −|∇U|²/(8π), carried into g_00 as mass is (g_00 = −1 + 2S[ρ + ε], the GEQ/TNS rule). By P1 the 1/r² part of
  2S[ε] is +M²/(2r²), so β = −1/4 exactly. Then (2 + 2γ − β)/3 = 17/12 with γ = 1: Mercury's advance 17/12 of the general
  relativistic value, about 60.9″ a century. Killed by Mercury (P5).
- **P3, what a mass paint would need.** With g_00 = −1 + 2S[ρ + kε], β = −k/4; β = 1 needs k = −4: a field energy of
  four times the Newtonian size and the opposite sign. No paint of the field's energy taken as mass, with the Newtonian
  sign, gives β = 1.
- **P4, the Einstein source gives β = 1.** Take the paint to be the relaxed Einstein equations' source in harmonic gauge
  (τ^{00}: the matter's (−g)T^{00} plus the Landau–Lifshitz pseudotensor and the harmonic-gauge term, which to this order
  is ρ plus a fixed multiple of |∇U|²), sum it with S as TNS did (h^{00} = 4S[τ^{00}]), and convert the gothic metric
  h^{αβ} to g_00 to second order (−g g^{αβ} = η^{αβ} − h^{αβ}). Prediction: g_00 = −1 + 2M/r − 2M²/r², β = 1, exactly
  (sympy). The coefficient of |∇U|² and the conversion are put in from general relativity, as the tensor was in TNS;
  the sum supplies the Green's function step and nothing more.
- **P5, against Mercury.** With Mercury's orbit (a, e and period from the Astronomical Almanac or JPL's planetary
  elements, read in the run) and GM_sun = 1.32712440018 × 10²⁰ m³ s⁻² (IAU 2015 Resolution B3 nominal), β = γ = 1 gives
  42.98 ± 0.01″ a century. The measured value, the anomaly left after the planets' pulls are taken out, is about 43″ a
  century; the run takes the current bound on β − 1 from Will 2014 (Table 4), read after this plan. Prediction: β = 1
  lies within that bound; P2's β = −1/4 lies outside it by more than 10⁴ of its widths.
- **P6, what this does not reach.** Stated, not tested: the moving and many-body terms at the same order (PPN ξ, ζ, α's;
  the Einstein–Infeld–Hoffmann equations), the binary pulsars' radiation reaction, and strong fields. The sum is linear
  at each step; nonlinearity enters only through the paint, as an iteration.
- Kill **KP**: P1 or P4 fails in exact arithmetic; P2's β is not −1/4; P5's β = γ = 1 value differs from 42.98″ a
  century by more than 0.05″, or β = 1 lies outside the measured bound.

## What a hold would mean

If P1–P5 hold, the SHV road reproduces the perihelion: the read sum carries gravity's first nonlinear order once the
field's own energy is read as paint with the source general relativity gives, and the advance comes out 42.98″ a century.
It would be a reproduction (R1598), with the same limit as TNS made explicit: the nonlinearity is in the paint, put in,
not derived from the faces. P2 would add a named failure: the field's energy read as mass, the simplest guess, gives
Mercury 17/12 of its advance.

## Runs

(Results below this line.)

**Run 1** (10 Dec 2026; Tom: "Yes, run it"; `runs/prh/prh.py` → `prh.txt`, sympy for P1–P4, a few seconds). **Not
killed: P1–P5 hold.**
- P1: S[|∇U|²] = 4πM²/(Rr) − 2πM²/r² for r > R, exactly.
- P2: the Newtonian field energy as mass paint gives β = −1/4 exactly; the perihelion factor 17/12; Mercury 60.89″ a
  century.
- P3: β(k) = −k/4; β = 1 needs k = −4. The first output (`prh_first.txt`) printed this check false: k was declared
  positive, so no k was found. A fault in the check, not the claim; k made real, the prediction unchanged.
- P4: from the first-order field (h^{00} = 4U, TNS), the Landau–Lifshitz and harmonic-gauge terms give τ^{00} =
  −(7/8π)|∇U|² and τ^{kk} = −(1/8π)|∇U|² outside the mass; summed, h^{00} = 4S[ρ + τ^{00}], converted through
  −g = −det 𝔤: g_00 = −1 + 2M/r − 2M²/r² (the 1/r term renormalized), β = 1. Schwarzschild in harmonic coordinates,
  −(r − M)/(r + M), gives the same β = 1.
- P5: values read after the plan: JPL's approximate elements (Standish, Table 1, 1800–2050), a = 0.38709927 au,
  e = 0.20563593; JPL's physical parameters, sidereal period 0.2408467 yr (taken as Julian years, 87.969 d; Claude's
  conversion). With β = γ = 1: 42.9806″ a century. Will 2014 §4.2: "β−1=(−4.1±7.8)×10⁻⁵" (Mercury, Cassini γ
  adopted); Table 4, β − 1 < 8 × 10⁻⁵ from the perihelion shift. β = 1 lies 0.53σ from it; β = −1/4 lies 16,025σ
  away, 15,625 times the table's limit. Will's Eq. (65) adds the Sun's quadrupole, 3 × 10⁻⁴ J₂/10⁻⁷ of the 42.98″
  a century; not part of β.

What it shows: the read sum, iterated with the field's own energy as paint, gives Mercury's 42.98″ a century: a
reproduction (R1598) of the first post-Newtonian order of the static field. The coefficient −7/(8π) and the conversion
from the gothic metric are general relativity's, put in, as the tensor was in TNS; the sum supplies the Green's function
at each step and nothing more. The simplest guess, the field's energy read as mass, fails by 15,000 widths of the bound:
a pull's paint at second order is not its energy taken as mass. P6 (moving and many-body terms, radiation, strong fields)
was not tested.

