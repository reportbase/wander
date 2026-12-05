# TCK: how fine the take–write tick must be, from measured orbits

*Plan written 5 December 2026, before any code and before any measured value was looked up. SPN R1503. Tom: "Go", to
turning the central hypothesis's one handle into a number from measured data.*

## What is asked

*Reads and Writes*' central hypothesis puts gravity as a take–write cycle with Newton its limit (R1318–R1320, R1484), and
names one handle: a finite tick would leave its own traces, so measured orbits bound it. RWC found the traces in exact
and simulated arithmetic:

1. **The tick.** A take–write cycle with tick h (leapfrog; K then D and D then K are conjugate to it, RWC C3′, C4) keeps
   momentum and angular momentum exactly, but its orbit closes turned: the periapsis moves by a fixed angle per orbit
   in (h/P)², P the orbital period (RWC C3: −3.873·10⁻³ rad at e = 0.5, h = P/200).
2. **Late takes.** Taking the partner's retarded place pumps the orbit: angular momentum gains ΔL/L = 4π(μ/M)(v_rel/c)
   per orbit, first order in v/c (RWC run 3, L1); taking it where the partner is carried to leaves a third-order gain
   (L3: 1.309·10⁻⁷ at v_rel/c = 0.005 for equal masses, i.e. about (π/3)(v_rel/c)³).

Neither is a prediction of the hypothesis, which fixes no h and no aim. This run asks what measured orbits allow:
the largest tick, and whether each way of aiming a late take survives.

## Derived before any code

**The tick's precession.** Per orbit δϖ = C(e)·(2πh/P)², C(e) a number fixed by the eccentricity. From RWC's
e = 0.5 value C(0.5) ≈ −3.873·10⁻³ / (2π/200)² ≈ −3.92. C(e) at other e is computed in this run from the leapfrog itself
(the closed form is not derived here). Against a measured anomalous periapsis rate σ (rad per unit time, the bound
on any precession beyond what is already modelled), the tick is bounded by

  (2πh/P)² ≤ σ·P / |C(e)|,  so  h/P ≤ (1/2π)·√(σP/|C(e)|).

Two readings of h: a tick that is a fixed share of each pair's period (h/P the same everywhere; the scale test's form,
RWC C5, where the rate follows the masses), bounded best by the system measured most finely per orbit; and a tick
fixed in seconds, bounded best by the shortest well-measured orbit.

**Late takes on the Sun and a planet.** μ/M ≈ m_p/M_☉. ΔL/L per orbit = 4π(m_p/M_☉)(v/c), and with L ∝ √a on a
near-circle, Δa/a = 2ΔL/L per orbit. Earth: m/M ≈ 3.0·10⁻⁶, v/c ≈ 1.0·10⁻⁴, so Δa/a ≈ 7.5·10⁻⁹ a year, about 1.1 km a
year at 1 au. This is Laplace's old argument (1805) put in the cycle's terms; classical.

## Data wanted (to be read after this plan is committed)

- **Mercury.** A published bound or fitted value for an anomalous perihelion rate beyond GR, from a planetary ephemeris
  (INPOP or EPM), with its stated error.
- **A fast binary.** The double pulsar PSR J0737−3039A/B: the measured periastron advance and its agreement with GR's
  prediction from the masses fixed by the other post-Keplerian parameters, with errors; giving σ for a 2.45-hour orbit.
- **The semimajor axes.** A published bound on a secular change of planetary semimajor axes (or of the astronomical
  unit) from ephemerides.

Each value's source and, where a file is downloaded, its sha256 go in the run's record.

## Predictions (fixed now)

- **T1 (the tick's sign and order, exact arithmetic).** C(e) is negative (the periapsis regresses) for every e in
  [0.05, 0.9], the precession per orbit scaling as (h/P)² (ratio per halving of h within 2% of 4 at h ≤ P/400). C(0.5)
  within 2% of −3.92. Kill: a positive C(e) anywhere in the range, or a scaling off by more than the bound.
- **T2 (the tick is coarse in seconds and fine as a share).** From Mercury's σ, the bound on h/P is below 10⁻⁴ and the
  bound on h above 1 s; from the double pulsar, the bound on h is below 1 s. (Claude's rough numbers before the data:
  Mercury σ near 1 mas a year gives h/P ≲ 3·10⁻⁶, h ≲ 25 s; the double pulsar at 10⁻⁴ of its 16.9° a year gives
  h ≲ 0.1 s.) Kill: either inequality the other way for the measured σ.
- **T3 (naive late takes are excluded by measured orbits).** The secular drift of 2 above exceeds the measured bound on
  planetary semimajor-axis changes by at least a factor 10³ for Earth. Kill: the measured bound is looser than the
  drift.
- **T4 (aimed late takes survive).** The third-order gain, (π/3)(v/c)³·(4μ/M)-scaled as RWC's L3 shape suggests, is
  below the measured bound for every planet with a bound. Kill: it exceeds one. (The mass scaling of L3 was not
  measured in RWC beyond equal masses; T4 uses the equal-mass coefficient times (4μ/M), my guess, stated as such.)

## What the run can and cannot say

It bounds the tick; it does not find one. A finite tick hidden under these bounds is untouched, and none of this is
evidence that the world steps (RWC's caution stands). T3 and T4 restate Laplace and the known cancellation in GR's
aberration in the cycle's terms; their point here is only which way of taking the hypothesis's late takes measured
orbits leave standing. No new physics is claimed (R1229).

## Runs

### Run 1 (5 Dec 2026; `runs/tck/tck1.py` → `run1-T1.txt`, `runs/tck/tck2.py` → `run1-T2-T4.txt`)

**Sources** (read after the plan was committed; not committed):
- Mercury: the supplementary perihelion rates from INPOP10a (Fienga et al. 2011), 0.4 ± 0.6 mas/cy, and INPOP15a
  (Fienga et al. 2016), 0.0 ± 2.1 mas/cy, as tabulated in Iorio, arXiv:1612.03783 Table 1 (sha256 4a40d17b…397c).
  Per century, not per year: my rough number in T2 was a hundred times too loose.
- Double pulsar: Kramer et al. 2021, *Phys. Rev. X* 11, 041050 (arXiv:2112.06795, sha256 9d1b5b4d…c6a4):
  ω̇ = 16.899323(13)° a year, P_b = 0.10225156248 d, e = 0.0877775, and the s–Ṗ_b–k test, k_obs/k_GR = 1.000015(26):
  any extra periastron advance is under 2.6·10⁻⁵ of ω̇ (1σ), with the masses fixed by the other parameters.
- Semimajor axes: the largest reported secular change of the astronomical unit, dAU/dt ≈ 15 ± 4 m/cy (Krasinsky and
  Brumberg 2004) to about 20 m/cy (Pitjeva and Standish), itself disputed, taken as an envelope: |ȧ|/a ≤ 1.3·10⁻¹² a
  year for the inner planets. A dedicated Mars-ranging bound would be tighter; none was looked up.

**Verdicts:**
- **T1 not killed in substance, killed in one clause by my bound.** C(e) < 0 at all nine e from 0.05 to 0.9: the
  periapsis regresses. C(0.5) = −3.954, 0.9% from −3.92. The scaling per halving of h is 3.987–3.999 for e ≤ 0.617,
  3.967 at 0.7 (within 2%), but 3.83 at e = 0.9 even at P/1600 → P/3200: the clause fails there. My bound: at high e the
  step should be measured against the periapsis passage, about (1 − e)^(3/2)·P, not P. C(e): −1.583 (0.05), −1.611
  (0.088), −1.807 (0.2056), −2.131 (0.3), −3.954 (0.5), −13.26 (0.7), about −270 (0.9). Post hoc, unchecked: C(e) → −π/2 as
  e → 0 (1.583 at 0.05).
- **T2 not killed.** The tick, from each 1σ rate:
  - Mercury (INPOP10a): h/P ≤ 3.1·10⁻⁷, h ≤ 2.4 s (INPOP15a: 5.9·10⁻⁷, 4.5 s);
  - double pulsar: h/P ≤ 5.8·10⁻⁶, h ≤ 0.051 s.
  As a share of the orbit Mercury binds best; in seconds the double pulsar does.
- **T3 not killed.** Late takes from the partner's retarded place drive the semimajor axis out by 1.1 km a year for Earth,
  5.7·10³ times the envelope (Venus 8.7·10³, Mercury 2.0·10³, Mars 2.6·10²). Scored first over all four planets by my
  code; the plan's letter is Earth, rescored before this record, the all-planet number kept beside it.
- **T4 not killed.** Takes aimed where the partner is carried to (RWC L3) drift 10⁻¹⁷ a year or less, at most 4·10⁻⁵ of the
  envelope. The mass scaling (4μ/M) is my guess from RWC's equal masses.

**What stands.** Measured orbits leave the take–write cycle two conditions. Its tick, if it has one, is under
3·10⁻⁷ of Mercury's orbit and under a twentieth of a second in the double pulsar: well below anything a leapfrog
integrator is run at, and no trace of it is seen. Its takes cannot be of where the partner was: Laplace's argument,
restated, excludes that by two to four orders of magnitude; takes aimed at where the partner is carried, as GR's
aberration and velocity terms combine to give, pass by four to six orders. Neither condition is evidence for the
hypothesis, and neither finds a tick; they say what form it must take to stand. Classical throughout: the leapfrog's
precession, Laplace (1805), and the known cancellation (Carlip 2000) in other words.

### Run 2, predicted before computing (5 Dec 2026; SPN R1505; Tom: "1 then 2"): C(e) in closed form

**Derived by hand.** Kick–drift–kick with H = p²/2 + V(q) is the time-h map of a modified Hamiltonian
H̃ = H + h²·W + O(h⁴), W = −(1/24)·pᵀ∇²V p + (1/12)·|∇V|² (the oscillator's cos φ = 1 − (ωh)²/2 fixes the two
coefficients' sum at 1/24, RWC C0; their split is the standard one for Strang splitting). For V = −1/r (GM = 1, a = 1):
pᵀ∇²V p = (p² − 3ṙ²)/r³ and |∇V|² = 1/r⁴; with the energy, W = −G²/(8r⁵) + 1/(4r⁴) − 1/(12r³), G the angular momentum.
The orbit's time averages ⟨r⁻³⟩ = G⁻³, ⟨r⁻⁴⟩ = (1 + e²/2)·G⁻⁵, ⟨r⁻⁵⟩ = (1 + 3e²/2)·G⁻⁷ with e² = 1 − G² give

  ⟨W⟩ = 1/(16G⁵) − 1/(48G³),

and the periapsis moves at dϖ/dt = h²·∂⟨W⟩/∂G (Delaunay, a held), so per orbit (P = 2π, 2πh/P = h)

  C(e) = (π/8)·(1/G⁴ − 5/G⁶),  G² = 1 − e²;  C → −π/2 as e → 0, C(½) = −3.9563.

Drift–kick–drift has W = (1/12)·pᵀ∇²V p − (1/24)·|∇V|²; averaged it gives the same ⟨W⟩, so the same C(e).
**Not blind:** run 1's nine values (and the guess −π/2 at e → 0) were seen before this derivation. What is new is below.
Probably classical (the error Hamiltonian of symplectic integrators on Kepler problems; Kinoshita, Yoshida and Nakai 1991;
Saha and Tremaine 1992), not looked up.

- **D1 (run 1, seen).** At h = P/800 the formula is within 0.5% of run 1's C(e) for every e ≤ 0.7.
- **D2 (the high-e limit, unseen).** At e = 0.9 the measured C(e) approaches −275.42 as h shrinks: at h = P/12800 within
  1%, and the gap to the formula falling about fourfold per halving of h (a ratio between 3 and 5 from P/6400 to P/12800).
- **D3 (drift–kick–drift, unseen).** DKD's C(e) equals the formula within 0.5% at e = 0.2056, 0.5, 0.7 (h = P/800).
- **D4 (the bound restated).** With the formula, Mercury's tick bound is h/P ≤ (1/2π)·√(σP/|C(e)|) unchanged to the
  quoted digits (3.1·10⁻⁷), the pulsar's likewise (5.8·10⁻⁶).

Kill: each by its own number.

### Run 2 (5 Dec 2026; `runs/tck/tck3.py` → `run2.txt`; post hoc `tck3-posthoc.py` → `run2-posthoc.txt`)

- **D1 not killed** (not blind): run 1's eight values for e ≤ 0.7 within 0.28% of C(e) = (π/8)(1/G⁴ − 5/G⁶); within
  0.015% for e ≤ 0.3, the gap growing with e as the step's higher orders do.
- **D2 killed in its ratio clause by my measure.** At e = 0.9 the measured C comes within 0.64% of −275.39 at P/12800
  (the 1% clause holds), but the gap did not shrink from P/6400 to P/12800 (ratio 0.83, not 3–5): only 12 orbits were
  fitted there, too few for a precession per orbit of 6·10⁻⁵ rad against the orbit's own wobble. Post hoc with 120 orbits
  each, the gaps are 1.405%, 0.352%, 0.092% at P/3200, P/6400, P/12800: ratios 3.99 and 3.83, the formula approached
  as h².
- **D3 not killed.** Drift–kick–drift gives the same C(e) to 0.10% at e = 0.2056, 0.5 and 0.7.
- **D4 not killed.** The bounds are unchanged: Mercury h/P ≤ 3.13·10⁻⁷ (2.38 s), the double pulsar 5.81·10⁻⁶
  (0.0513 s).

**What stands.** The take–write tick's leftover has a closed form: the periapsis regresses by
(π/8)(1/(1 − e²)² − 5/(1 − e²)³)·(2πh/P)² each orbit, −(π/2)(2πh/P)² on a near circle, both orderings alike. It is
the average over one Kepler orbit of the cycle's error Hamiltonian, ⟨W⟩ = 1/(16G⁵) − 1/(48G³), in exact fractions
of the angular momentum; no angle enters until P = 2π is written. TCK's bounds now rest on a formula, not a table. Likely
classical, not looked up.
