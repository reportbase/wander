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

## Run 3, predicted before any code (6 Dec 2026; SPN R1506; Tom: "Yes", to TCK's aimed takes against binary pulsars)

### Why

Run 1 let the aimed take pass (T4): aimed where the partner is carried to (RWC L3), its angular-momentum gain per orbit is
third order, (π/3)(v_rel/c)³ for equal masses, and on the planets, where μ/M is 10⁻⁶ to 10⁻³ and v/c 10⁻⁴, it is far under
any bound. But the scaling (4μ/M) was my guess, and the planets are the wrong place to look: the gain is largest for
**equal masses at high speed**, which is a binary pulsar. The double pulsar's masses are nearly equal (μ/M = 0.2496), its
v_rel/c about 2·10⁻³, and its orbital period's decay is measured to 6·10⁻⁵ of general relativity's prediction. GR's own
leading dissipation is fifth order ((v/c)⁵, the quadrupole); a third-order pump, if real, would be (v/c)⁻² times larger.

### Derived by hand before any code

- On a near circle the take's pull along the motion does work at the rate it torques: ΔE = ω·ΔL, so Δa/a = 2·ΔL/L and,
  P ∝ a^(3/2), ΔP/P = 3·ΔL/L per orbit, positive: the orbit is pumped outward, the period grows.
- Double pulsar (Kramer et al. 2021, read in run 1): m_A = 1.338185, m_B = 1.248868 M_☉, P_b = 0.10225156248 d =
  8834.535 s, e = 0.0878. With GM_☉ = 1.32712·10²⁰ m³/s², a = (GM P_b²/4π²)^(1/3) ≈ 8.78·10⁸ m, v_rel = 2πa/P_b ≈
  6.25·10⁵ m/s, v_rel/c ≈ 2.08·10⁻³. If the gain is (π/3)(v/c)³·(4μ/M): ΔL/L ≈ 9.4·10⁻⁹ an orbit, ΔP/P ≈ 2.8·10⁻⁸ an orbit,
  so Ṗ_b = ΔP per orbit / P_b ≈ +2.8·10⁻⁸ (seconds per second), against a measured −1.25·10⁻¹² that agrees with GR to
  6·10⁻⁵ (about 8·10⁻¹⁷ absolute, 1σ). The aimed take would be excluded by about 10⁸.
- A take aimed with the partner's acceleration too, x_j + v_j·τ + ½a_j·τ² (τ = t − t_r), leaves the next term, ⅙ȧ_jτ³:
  on a circle ȧ is along the motion, so the torque it leaves is fourth order in v/c at the least; whether its orbit
  average vanishes is not worked out here.

### Method

`runs/tck/tck4.mjs`: RWC run 3's late-take engine (shared leapfrog, history interpolated by cubics, retarded time by
iteration), with three aims: `carried` (L3's), `accel` (adding ½a·τ², a from the history's second derivative) and `now`
(the control). G = 1, M = 1. Circular starts as RWC's; eccentric starts from the exact Kepler orbit (its history before
t = 0 too), v/c given as √(GM/a)/c. The gain read per orbit from L and from the Kepler period of the energy,
P = 2π·(a)^(3/2), a = m₁m₂/(−2E) with G = M = 1 (so P = 2π at the start).

### Data wanted (read after this plan is committed)

- The double pulsar's Ṗ_b and its agreement with GR (Kramer et al. 2021, already in run 1's sources).
- The Hulse–Taylor pulsar B1913+16: P_b, e, both masses, Ṗ_b corrected and against GR, with errors (Weisberg and Huang
  2016 or later).

### Predictions (fixed now)

- **U1 (the mass scaling, my run 1 guess).** The carried aim's first-orbit ΔL/L at v/c = 0.01 is (π/3)(v/c)³·(4μ/M) within
  5% at masses 1 : 1, 1 : 3 and 1 : 10. Kill: off by more at either unequal ratio.
- **U2 (it pumps the period).** On the circle, at 1 : 1 and 1 : 3, the first orbit's ΔP/P is 3·ΔL/L within 5%, positive,
  and the gain is secular (ΔP/P per orbit in orbits 9–10 within 20% of orbit 1's, at v/c = 0.01).
- **U3 (the double pulsar excludes the carried aim).** With its own masses, e and v/c (eccentric start, the gain measured
  at v/c = 0.01, 0.02, 0.04 and carried down as (v/c)³), the predicted Ṗ_b exceeds the 3σ allowed excess over GR by at
  least 10⁴. Kill: by less.
- **U4 (the Hulse–Taylor pulsar too, eccentric).** Likewise at its e ≈ 0.6: exceeds its 3σ allowance by at least 10³.
  The eccentricity's effect on the coefficient is not predicted beyond this. Kill: by less.
- **U5 (aiming by acceleration buys at least one order).** The `accel` aim's first-orbit ΔL/L scales at least as (v/c)⁴
  (per doubling of v/c from 0.02 to 0.08, at least 14), at 1 : 1 on the circle; its sign and whether it is fifth order not
  predicted. Kill: per doubling under 14.
- **U6 (and the pulsars on it).** Carried down from the measured coefficient and order, the `accel` aim's Ṗ_b for the
  double pulsar is stated against the 3σ allowance; no verdict predicted (it may sit near GR's own fifth-order size).

### What it can and cannot say

If U3 holds, the take–write cycle cannot aim its takes only where the partner is carried at constant velocity: the
double pulsar wants the pull's direction right to beyond third order, as general relativity's field gives it (the
cancellation of aberration by velocity terms to high order, Carlip 2000; and no dipole radiation for gravity, so no
third-order loss). Classical: this is the known argument that gravity's apparent speed must far exceed light's unless
the velocity terms are there, carried one order further. No new physics (R1229); it says what an aim must hold.

### Run 3 (6 Dec 2026; `node runs/tck/tck4.mjs` → `run3.txt` and `tck4-out.json`, then `python3 runs/tck/tck4-bounds.py` → `run3-bounds.txt`): the binary pulsars exclude both aims

**Sources** (read after the plan was committed; not committed):
- Double pulsar: Kramer et al. 2021 (arXiv:2112.06795, as run 1): P_b = 0.1022515592973(10) d, intrinsic
  Ṗ_b = −1.247752(79)·10⁻¹² (their eq. 42), GR −1.247827·10⁻¹² (eq. 47), ratio 0.999963(63) (eq. 48). Run 1's record
  wrote P_b as 0.10225156248 d, a slip in the eighth digit; it changes no bound.
- Hulse–Taylor: Weisberg and Huang 2016 (arXiv:1606.02744, sha256 5461a5ed…e0c1): P_b = 0.322997448918(3) d,
  e = 0.6171340(4), masses 1.438 and 1.390 M_☉, Ṗ_b corrected for the Galaxy −(2.398 ± 0.004)·10⁻¹², ratio to GR
  0.9983(16). The run used e = 0.6171334 and the masses from memory before the paper was opened; they agree to the
  digits that matter.
- Allowance on any extra Ṗ_b: three times the stated error, 2.4·10⁻¹⁶ (double pulsar), 1.2·10⁻¹⁴ (Hulse–Taylor).

**Verdicts:**
- **U1 not killed.** The carried aim's first-orbit ΔL/L at v/c = 0.01 is (π/3)(v/c)³·(4μ/M) to 0.02% at 1 : 1, 1 : 3 and
  1 : 10: run 1's guessed mass scaling is right.
- **U2 not killed.** ΔP/P = 3·ΔL/L to four figures at 1 : 1 and 1 : 3, positive; orbits 9–10 within 0.01% of orbit 1.
  So the carried aim lengthens the period by π(4μ/M)(v/c)³ every orbit.
- **U3 not killed.** At the double pulsar's own masses and e, the coefficient is 3.137 (ΔP/P per orbit over (v/c)³; per
  doubling of v/c 7.995, 7.980), and at its v/c = √(GM/a)/c = 2.085·10⁻³ the carried aim gives Ṗ_b = +2.84·10⁻⁸:
  1.2·10⁸ times the allowance, and 2.3·10⁴ times the whole measured decay, of the wrong sign.
- **U4 not killed.** Hulse–Taylor (e = 0.617, v/c = 1.46·10⁻³): +9.8·10⁻⁹, 8.2·10⁵ times its allowance.
- **U5 killed by my reasoning.** The aim with the acceleration is still third order (per doubling 7.998, 7.994, 7.976, on
  the circle at 1 : 1), half the size and of the other sign: ΔL/L = −(π/6)(v/c)³, the period shortening by
  (π/2)(4μ/M)(v/c)³ an orbit. My plan expected the leftover ⅙ȧτ³ to be fourth order; it is not. On a circle every
  derivative of the place is ωᵏ·r, and τ ≈ r/c, so the term a Taylor aim leaves out, (ωτ)ⁿ⁺¹r/(n + 1)!, is (v/c)ⁿ⁺¹ in
  units of r: the velocity aim's leftover is radial and second order (no torque until third), the acceleration aim's is
  tangential and third order, a torque at once. Adding one more term of the history's series does not buy an order of
  the torque.
- **U6 (stated, no verdict predicted).** The acceleration aim on the pulsars: Ṗ_b = −1.42·10⁻⁸ (double pulsar), 6.0·10⁷
  times the allowance; −4.9·10⁻⁹ (Hulse–Taylor), 4.1·10⁵ times. Excluded as well.
- Controls: the instantaneous take ('now') changes the period by under 3·10⁻¹⁴ an orbit at both e (the leapfrog's
  rounding); the acceleration aim at 0.04 with h halved gives the same ΔL/L to five figures.

**Post hoc, not predicted.** With v/c read as √(GM/a)/c, the coefficient hardly depends on the eccentricity: 3.137 at
e = 0.088 and 3.140 at 0.617, each π·(4μ/M) to 0.1% (4μ/M = 0.9985 and 0.9997). Why the orbit average comes out
independent of e was not worked out.

**What stands.** Run 1 let the aimed take pass on the planets, where it is tiny; on the binary pulsars, the place it is
largest, it fails by eight and six orders of magnitude, and so does an aim that adds the partner's acceleration. A
take built by extending the partner's written history forward, term by term, leaves a third-order torque whatever the
number of terms; the measured decay of the double pulsar's orbit is fifth order (GR's quadrupole) and matches GR to
6·10⁻⁵, so any third-order pump must be under 10⁻⁸ of what these aims give. Claude's reading, not ruled: for the
take–write cycle to stand, its take must point at the partner's present place to well beyond what a reconstruction
from the record supplies; the present take ('now', run 1's and RWC's instantaneous pull) is the one that passes, as it
must, since it is Newton's. That is R1438's "the read is present, the record historical" met in a pull: a take
assembled from writes already made fails. Classical in substance: Laplace's argument and Carlip 2000's cancellation, in
which general relativity's field supplies the present direction to high order; and the absence of dipole (third-order)
radiation in gravity, which the double pulsar measures. No new physics (R1229).
