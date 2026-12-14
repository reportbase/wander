# GWR: gravitational radiation by the read route, the binary pulsars' decay

*Plan and predictions written 14 December 2026, before any script was written or any value read (Claude; Tom: "what's
next", then "yes, write the plan for the radiation run"). Under R1651 the result is two routes reaching one answer: the
write geometry (the sphere held whole, angles, the true anomaly) and the read geometry (pivots' hemispheres in slopes,
the half-slope chart) reaching the same radiated power and the same decay of a binary's period, against the two binary
pulsars. The physics paper lists radiation as not reached by GEQ, TNS, SHF, PRH, TWB or PSL. Every piece of physics is
textbook and put in, not derived: the quadrupole formula and its transverse-traceless projection (Einstein 1918; Landau
and Lifshitz 1975 §110; Maggiore 2008, ch. 3), the flux's normalization 1/(8π) from the waves' stress-energy (Isaacson
1968), the eccentric orbit's average (Peters and Mathews 1963; Peters 1964). Known beforehand from earlier runs: the
hemisphere's weight in slopes (SHF Y1), PSL's two pivots, and TCK's sources for the pulsars (Weisberg and Huang 2016,
arXiv:1606.02744; Kramer et al. 2021, arXiv:2112.06795), whose values are read in the run, not before. Nothing above the
"Runs" line is edited after the run.*

## The two routes

Units G = c = 1. Q_ij is a source's traceless mass quadrupole, Q⃛ its third time derivative. Along a direction n the
waves carry dP/dΩ = (1/8π)⟨Q⃛ᵀᵀ_ij Q⃛ᵀᵀ_ij⟩, with Q⃛ᵀᵀ = Λ(n)Q⃛ the transverse-traceless part:
Q⃛ᵀᵀ·Q⃛ᵀᵀ = Q⃛_ijQ⃛_ij − 2Q⃛_ikQ⃛_jk n_in_j + ½(Q⃛_ijn_in_j)².

- **The write route** totals it over the sphere held whole with the isotropic integrals ∫n_in_j dΩ = (4π/3)δ_ij and
  ∫n_in_jn_kn_l dΩ = (4π/15)(δδ + δδ + δδ), giving P = (1/5)⟨Q⃛_ijQ⃛_ij⟩; for a binary on a Kepler orbit it averages
  over the true anomaly φ, an angle, and writes the period P_b = 2π√(a³/M).
- **The read route** reads the same pattern through two pivots, each its hemisphere in its own gnomonic slopes,
  n = (s₁, s₂, 1)/√(1 + |s|²), weight ds₁ds₂/(1 + |s|²)^{3/2}, the plane's total 2π declared; and it follows the orbit
  in the half-slope of the true anomaly, t = tan(φ/2), cos φ = (1 − t²)/(1 + t²), dφ = 2dt/(1 + t²), the conic
  rational in t (the stage's chart, not an angle).

## Predictions

- **W1, the pattern on the stage.** For any traceless symmetric Q⃛ (five free components, symbolic), each pivot's read of
  dP/dΩ in its slopes is exactly half of (1/5)Q⃛_ijQ⃛_ij, at any orientation of the pivot: the pattern is even in n, so
  opposite hemispheres read alike (unlike PSL, where the split moved with the pivot). The two pivots' reads sum to
  (1/5)Q⃛_ijQ⃛_ij. The slope moments it needs are rational multiples of the plane's declared 2π; with the flux's 1/(8π)
  that leaves 1/5, no π. Exact (sympy), at the pivot along z and tilted by slope 1/2.
- **W2, the circular binary.** For masses m₁, m₂ (M = m₁ + m₂, μ = m₁m₂/M) on a circle of radius a, with the pivot on
  the orbit's normal, the pattern in the polar slope q is dP/dΩ = (μ²a⁴ω⁶/2π)(1 + 6c² + c⁴) with c = 1/√(1 + q²) (the known
  (1 + 6cos²ι + cos⁴ι) shape), rational in q², and the two pivots' reads total (32/5)μ²M³/a⁵, ω² = M/a³. Exact.
- **W3, the eccentric orbit in the half-slope.** The power along a Kepler orbit, r = p/(1 + e cos φ), averaged over one
  orbit (∫P dt / P_b, dt = r²dφ/√(Mp)), written in t: the integrand is rational in t, its total over t ∈ ℝ a completion
  that names π once, and Kepler's period P_b = 2π√(a³/M) cancels it: ⟨P⟩ = (32/5)μ²M³/a⁵ · f(e), f(e) = (1 + 73e²/24 +
  37e⁴/96)/(1 − e²)^{7/2} (Peters and Mathews), exactly (sympy). The write route reaches the same through the angle φ.
- **W4, π's ledger.** ⟨P⟩ in terms of a, M, μ and e holds no π (W1–W3). The period's decay written in the measured P_b,
  Ṗ_b = −(192π/5)(μ/M)(2πM/P_b)^{5/3} f(e), keeps π^{8/3}: it comes from the orbit's own full turn (Kepler's 2π, the
  play's), the measured period counting turns where the rotation's rate needs the turn's total. Checked by `has(pi)` at
  each step.
- **W5, against the pulsars.** With masses, e and P_b read from Weisberg and Huang 2016 (B1913+16) and Kramer et al. 2021
  (the double pulsar), T☉ = GM☉/c³ = 4.925490947 μs (IAU 2015 nominal): the read route's Ṗ_b equals each paper's stated
  general-relativity value to 10⁻³ relative (B1913+16, masses to four figures) and 10⁻⁴ (the double pulsar). The
  measured, Galaxy-corrected Ṗ_b over the read route's value lies within 2σ of 1 for both.
- **W6, what this does not reach.** Stated, not tested: the flux's 1/(8π) and the quadrupole source are general
  relativity's, put in; no face is shown to radiate; higher post-Newtonian corrections, the spins, the merger and strong
  fields are not reached.
- Kill **KGW**: W1, W2 or W3 fails in exact arithmetic; W1's split is not exactly half at the tilted pivot; W4's ⟨P⟩
  carries π or its Ṗ_b in P_b does not; W5's value misses a paper's GR value past its tolerance, or a measured ratio lies
  beyond 2σ.

## What a hold would mean

If W1–W5 hold, the radiated power and both pulsars' decay come out by the read route: the pattern read by two pivots in
slopes, the orbit followed in the half-slope chart, π named only at declared totals (the plane's, the orbit's) and
cancelling in the power, against the write route's sphere and true anomaly: two routes, one answer (R1651), on measured
data. The physics stays put in; the routes differ in geometry, not in the formula for the source.

## Runs

(Results below this line.)

**Run 1** (14 Dec 2026; Tom: "yes"; `runs/gwr/gwr.py` → `run1.txt`, sympy exact for W1–W4, mpmath for W5, under two
minutes). **Not killed: W1–W5 hold.** The first output (`run1_first.txt`) printed W3 false: sympy wrote (1 − e²)^{3/2}
as √(−1/(e⁶ − 3e⁴ + 3e² − 1)) and did not close avgP − target to zero; the ratio with u = 1 − e² is 1, and exactly 1
at e = 1/10, 1/2, 617/1000, 9/10. A fault in the check; the prediction unchanged.
- **W1 holds.** One pivot's read, along z and tilted by slope 1/2, is (2·PLANE/(5·EIGHT_PI))Q⃛_ijQ⃛_ij,
  exactly (1/10)Q⃛_ijQ⃛_ij with the plane's 2π and the flux's 8π; the opposite pivot reads the same; the sum (1/5)Q⃛_ijQ⃛_ij,
  no π.
- **W2 holds.** ⟨Q⃛ᵀᵀ·Q⃛ᵀᵀ⟩ = 4μ²a⁴ω⁶(1 + 6c² + c⁴); the two pivots total (128·PLANE/(5·EIGHT_PI))μ²a⁴ω⁶ =
  (32/5)μ²M³/a⁵.
- **W3 holds.** The integrand rational in t; its total 2πM^{5/2}μ²(96 + 292e² + 37e⁴)/(15p^{7/2}), naming π once;
  divided by Kepler's period, (32/5)μ²M³/a⁵ · f(e), no π.
- **W4 holds.** ⟨P⟩ in a, M, μ, e: no π. Ṗ_b in P_b equals −(192π/5)η(2πM/P_b)^{5/3}f(e), its π^{8/3} the orbit's turn.
- **W5 holds.** Values read in the run: Weisberg and Huang 2016 (sha256 matching TCK's), e = 0.6171340, P_b =
  0.322997448918 d, masses 1.438 and 1.390, Ṗ_b,GR = −2.40263(5) × 10⁻¹², intrinsic −2.398(4) × 10⁻¹²; Kramer et al.
  2021 (arXiv:2112.06795, sha256 9d1b5b4d…c6a4), P_b = 0.1022515592973 d, e_T = 0.087777023, m_A = 1.338185, m_B =
  1.248868, the quadrupole value −1.247810 × 10⁻¹² (their eq. 45; with 3.5PN −1.247827, eq. 47), ṖbGW = −1.247782(79)
  × 10⁻¹² (eq. 44). The read route: B1913+16 −2.4021019 × 10⁻¹², 2.2 × 10⁻⁴ from theirs, measured/read 0.998292
  (−1.03σ); the double pulsar −1.2478104 × 10⁻¹², 3.0 × 10⁻⁷ from theirs, measured/read 0.99997726 (−0.36σ).
- **W6 stated.** The flux and the source are put in; no higher order, spin, merger or strong field.

What it shows: gravitational radiation, which no earlier gravity run reached, comes out by the read route: the flux
read by two pivots in slopes (each exactly half), the orbit in the half-slope chart, and both binary pulsars' decay as
measured. Two routes, one answer (R1651), on measured data. The π^{8/3} in Ṗ_b is the play's, the orbit's turn.

