# TWB: two moving bodies, and whether summed reads carry the Einstein–Infeld–Hoffmann equations

*Plan and predictions written 10 December 2026, before any script was written or any value read (Claude; Tom: "good
results for shv", then "proceed", to Claude's offer of the moving bodies at the same order). PRH reached the first
post-Newtonian order of the static field: the read sum, iterated with general relativity's source as paint, gives β = 1
and Mercury's 42.98″ a century. It stated what it did not reach (PRH P6): the moving and many-body terms at the same
order. This run asks for them. Every piece is textbook: the first post-Newtonian metric of moving point masses and the
two-body equations of motion (Einstein, Infeld and Hoffmann 1938; Landau and Lifshitz 1975 §106; Damour and Deruelle 1985;
Kidder 1995, *Phys. Rev. D* 52, 821, Eq. (2.2); Poisson and Will 2014, ch. 9), the periastron advance of a binary
(Robertson 1938; Damour and Deruelle 1985), and the double pulsar's timing (Kramer et al. 2006, *Science* 314, 97;
Kramer et al. 2021, *Phys. Rev. X* 11, 041050). Nothing above the "Runs" line is edited after the run.*

## The step

PRH summed a static paint. Moving bodies add three things to the paint, and each is a sum of reads in its own right:
- **the momentum paint.** τ^{0j} = ρv^j (TNS had it), summed: h^{0j} = 4S[ρv^j], the vector potential U_j, the
  gravitomagnetic g_0j = −4U_j.
- **the kinetic and mutual paint.** At this order τ^{00} carries ρ(1 + 3v²/2 − U) besides PRH's field energy: the
  bodies' motion and their place in each other's pull, read as paint.
- **the arrival.** A read sums what arrives, and what arrives left its source earlier: S taken on the retarded paint,
  expanded once in the delay, adds ½ ∂²/∂t² of the superpotential X = ∫ρ(x′)|x − x′| dV (Poisson and Will's ψ). The
  sum at a moment is not the sum on arrival; the difference is this term.

Units G = c = 1. Point masses m₁, m₂ at x₁, x₂; M = m₁ + m₂, η = m₁m₂/M², r = |x₁ − x₂|, n = (x₁ − x₂)/r, v = v₁ − v₂,
ṙ = n·v. The 1PN metric in harmonic gauge is g_00 = −1 + 2U + 2(ψ − U²), g_0j = −4U_j, g_jk = (1 + 2U)δ_jk, with
ψ = Σ m_a(3v_a²/2 − U_¬a(x_a))/|x − x_a| + ½ ∂_t²X. Each body moves on the geodesic of the metric with its own
infinite self-terms dropped: the point-mass regularization (Infeld's good δ-function, Hadamard's partie finie), put in,
named, as the coefficient −7/(8π) was in PRH. The orbit's full turn, the 2π in the periastron advance, is a declared total
(R1603), named.

## Predictions

- **P1, the summed paint gives EIH.** With all three paints (momentum, kinetic and mutual, arrival) summed by S and the
  geodesic of each body taken with its self-terms dropped, the relative acceleration a = a₁ − a₂ is, exactly (sympy,
  symbolic vectors in components):
  a = −(M/r²)n + (M/r²){ n[(4 + 2η)M/r − (1 + 3η)v² + (3/2)ηṙ²] + (4 − 2η)ṙ v }
  (Kidder 1995 Eq. (2.2a) at 1PN; Damour and Deruelle 1985). And the same sum gives the conserved 1PN energy
  E/μ = v²/2 − M/r + (3/8)(1 − 3η)v⁴ + (M/2r)[(3 + η)v² + ηṙ² + M/r], dE/dt = 0 along P1's acceleration, exactly.
- **P2, the periastron advance.** From P1, the orbit's periastron advances per orbit by Δω = 6πM/(a(1 − e²)), M the total
  mass, the η terms cancelling exactly; the test-body limit η → 0 is PRH's (4 − β)/3 = 1 with β = 1. Checked in sympy by
  the orbit-averaged Runge–Lenz rate (or Damour–Deruelle's quasi-Keplerian k), exact in M/p at first order.
- **P3, the momentum paint is needed.** Drop g_0j (sum ρ but not ρv^j): the acceleration differs from P1, the difference
  a term in the velocities of each body separately, not only v; it is not invariant under a uniform boost (a frame
  moving with the centre of mass and one moving past it give different relative motions), and on a circular orbit seen
  from a moving frame the separation is not kept. Prediction: the boost check fails in exact arithmetic. The summed
  momentum read is what makes the pair's motion the same from every uniformly moving vantage.
- **P4, the arrival is needed.** Drop ½∂_t²X (the sum taken at the moment, not on arrival): the acceleration differs from
  P1 by terms in ṙ² and v² carrying η, and Δω per orbit acquires an η dependence (the periastron advance of two equal
  masses different from a test body's at the same M and p). Prediction: the η coefficient of Δω, nonzero, computed in the
  run; the boost check also fails. The read on arrival, not at the moment, is what keeps the advance a function of M alone.
- **P5, against the double pulsar.** PSR J0737−3039A/B. Values read after this plan, from Kramer et al. 2021 (or 2006
  where 2021 does not give the quantity): the orbital period P_b, eccentricity e, the measured ω̇, the mass ratio
  R = m_A/m_B = x_B/x_A (from the two pulsars' projected semi-major axes, no theory of gravity beyond the centre of mass),
  and the Shapiro range r = T⊙m_B with shape s. Masses from R and r, with no use of ω̇: m_B = r/T⊙, m_A = R m_B. The
  1PN rate ω̇ = 3(P_b/2π)^{−5/3}(T⊙M)^{2/3}/(1 − e²), T⊙ = GM⊙/c³ = 4.925490947 μs (IAU 2015 nominal). Prediction: the
  predicted ω̇ agrees with the measured within 2σ of the uncertainty carried from r (a few per cent), and with the measured
  masses from the paper's own ω̇ and R solution within 10⁻⁴ of ω̇ (the 2PN and Lense–Thirring corrections, about 10⁻⁴ of
  ω̇, named, not computed). P4's η-dependent advance, at the double pulsar's η ≈ 0.2496, is predicted outside that range.
- **P6, what this does not reach.** Stated, not tested: 2PN and higher; the radiation reaction at 2.5PN (the double
  pulsar's Ṗ_b, which needs the waves, not the near-zone sum); the spins (Lense–Thirring, geodetic precession); strong
  fields and finite bodies (the effacement of internal structure, named, assumed). The regularization of the self-terms
  is put in; the sum supplies the Green's function at each step, the retardation's expansion and nothing more.
- Kill **KT**: P1's acceleration or the conservation of P1's energy fails in exact arithmetic; P2's η terms do not
  cancel; P3's or P4's boost check passes (then the dropped paint was not needed, and the claim is wrong); P5's predicted
  ω̇ lies outside 2σ of the measured value, or the full-mass value differs from it by more than 10⁻⁴ of ω̇.

## What a hold would mean

If P1–P5 hold, the read sum reproduces the Einstein–Infeld–Hoffmann equations and the binary periastron advance once
three paints are summed, the moving bodies' momentum, their motion and mutual pull, and the delay of arrival, with general
relativity's coefficients and the point-mass regularization put in: a reproduction (R1598), with PRH's limit, the
nonlinearity in the paint, not derived from the faces. P3 and P4 would name what each paint does: the momentum read keeps
the pair the same from every uniformly moving vantage; the read on arrival, not at the moment, keeps the advance a
function of the total mass alone. P4 is the SHV's own reading of retardation: a read sums arrivals, and a sum at the
moment is a DHV's completed picture of a world at one time, which the double pulsar would reject.

## Runs

(Results below this line.)

**Run 1** (10 Dec 2026; Tom: "proceed"; `runs/twb/twb.py` → `twb_symbolic.txt`, sympy, about ten minutes;
`twb_pulsar.py` → `twb_pulsar.txt`). **Not killed: P1–P5 hold.**
- P1: each body's test-body Lagrangian in the other's field (U, U_j, ψ each the read sum of its paint, ψ with
  ½∂²X/∂t²), Euler–Lagrange, self-terms dropped, Newtonian accelerations in the ε terms; set at x₂ = 0, x₁ = (R, 0, 0)
  after differentiating (rotation and translation covariance, so no square root is left). The relative acceleration
  minus Kidder 1995 Eq. (2.2a) is zero in all three components, exactly; dE/dt of the 1PN energy along it is zero at
  orders ε⁰ and ε¹, exactly.
- P2: by the Gauss perturbation equations over one Keplerian orbit, the periastron advances 6π(m₁ + m₂)/p, the η terms
  cancelling, exactly.
- The boost check (the centre-of-mass theorem: a G = Σ m_a x_a(1 + α v_a² + β m_other/r) with d²G/dt² = 0 at 1PN, the
  form a Lorentz-invariant theory's boost generator takes): the full paint gives α = ½, β = −½, the energy-weighted
  centroid. The first output (`twb_symbolic_first.txt`) found no G even for the full paint: it took d²G/dt² with the
  accelerations held constant, dropping the jerk in the ε terms. A fault in the check, not the claim; corrected (the
  Newtonian accelerations put in as functions of position before the second derivative), the predictions unchanged.
  Checked only within that family of G.
- P3: without the momentum paint (g_0j dropped) there is no such G; the acceleration differs from EIH by
  −(4η M/r²)[(ṙ² − v_⊥² + 2M/r) n + 2ṙ v_⊥] (v_⊥ the transverse velocity), and the advance is 1 − 8η/3 of 6πM/p.
- P4: summed at the moment (½∂²X/∂t² dropped) there is no such G; the acceleration differs by
  (η M/r²)[(v_⊥²/2) n + ṙ v_⊥], and the advance is 1 + η/6 of 6πM/p.
- P5: values read after the plan from Kramer et al. 2021, *Phys. Rev. X* 11, 041050, Table IV (arXiv:2112.06795v1, PDF
  sha256 9d1b5b4d…c6a4, not committed): P_b = 0.1022515592973 d, e_T = 0.087777023, ω̇ = 16.899323(13)° yr⁻¹, Shapiro
  range r = 6.162(21) μs; the mass ratio R = 1.0714(11), which that paper takes from Kramer et al. 2006. Masses with no
  ω̇: m_B = r/T⊙ = 1.2510, m_A = 1.3404, M = 2.5914 ± 0.0089. The 1PN ω̇ = 16.918 ± 0.039° yr⁻¹, +0.49σ from the
  measured. With the paper's own masses (M = 2.587053, from its solution, which uses ω̇) the 1PN value is 16.899370,
  2.8 × 10⁻⁶ of ω̇ above the measured; the paper gives the 2PN part as 4.39 × 10⁻⁴° yr⁻¹ (2.6 × 10⁻⁵) and the
  Lense–Thirring part of similar size and opposite sign, named, not computed. At η = 0.2497: P3's variant gives
  5.65° yr⁻¹ (865σ off), P4's 17.62° yr⁻¹ (17.8σ off).

What it shows: the read sum gives the Einstein–Infeld–Hoffmann two-body equations, their conserved energy, the centre of
mass a uniformly moving vantage needs, and the binary periastron advance 6πM/(a(1 − e²)) a function of the total mass
alone; the double pulsar's ω̇, predicted from masses got without it, agrees at 0.5σ. A reproduction (R1598). Three paints
are summed: momentum, motion and mutual pull, and the delay of arrival. Each is needed: without the momentum read the
advance at the double pulsar's η is a third of the measured; summed at the moment instead of on arrival, 4% too large,
17.8σ off. The coefficients (the 1PN metric's) and the point-mass regularization are put in from general relativity, as in
PRH. P6 (2PN, radiation reaction, spins, strong fields and finite bodies) was not tested.

*(Added 27 December 2026.) P4's verdict stands: what was foretold is that the harmonic form fails without ½∂²X/∂t², and
it does. What it was said to show does not follow. The term belongs to the coordinates: in the standard post-Newtonian
ones every sum is taken at one moment, the momentum's part of g_0j is −(7/2)V_j − ½W_j and not −4V_j, and the motion is
the same exactly (`runs/physics-cold/fifth.py`, part 19). So the double pulsar refuses the harmonic form with a term
left out, and does not say whether what is read is summed as it arrives or at one moment. The last lines of "What a hold
would mean" and of P4 are to be read so (`plans/physics-cold-5.md`, row 21).*
