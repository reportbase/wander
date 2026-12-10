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
