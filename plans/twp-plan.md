# TWP: the two-body terms by pivots' reads in slopes

*Plan and predictions written 14 December 2026, before any script was written (Claude; Tom: "what's next", then "yes,
then proceed"). TWB reached the two-body 1PN acceleration (Einstein–Infeld–Hoffmann, in Kidder 1995's form) and the
periastron advance by summing three paints over the sphere held whole, the write route: the momentum paint ρvʲ (giving
U_j), the kinetic and mutual paint ρ(3v²/2 − U) (in ψ), and the arrival term ½∂²X/∂t², X = ∫ρ|y − x′|dV. PSL reached
the static first order by two pivots' reads, each its hemisphere in gnomonic slopes, and left the two-body terms open
(the physics paper's gravity paragraph). Here the same paints are read by two pivots; under R1651 the result is two
routes reaching one answer, and what the moving play brings (the delay along each ray) is named as the play's geometry
met on the stage. Every piece of physics is TWB's, put in, not derived: the 1PN harmonic-gauge metric, the paints, the
point-mass regularization. Known beforehand: PSL's machinery and its result that the inside paint of a ball reads 1/D;
TWB's Lagrangian step; TWB's double-pulsar values (Kramer et al. 2021, arXiv:2112.06795; mass ratio from Kramer et al.
2006). Nothing above the "Runs" line is edited after the run.*

## The two routes

Units G = c = 1. Each body is a uniform ball, mass m, radius b, centre at distance D from the field point y, moving
rigidly with velocity v; the point limit is b → 0 with m held.

- **The write route** (TWB) sums each paint over the sphere held whole by the Green's function 1/|y − x′| and, for the
  arrival, expands the retarded sum ∫ρ(t − |y − x′|, x′)/|y − x′| dV in the delay.
- **The read route** reads from y along each ray u, A_k(u) = ∫ P(y + r u) r^k dr, and lays the rays on two pivots'
  hemispheres in gnomonic slopes, weight ds₁ds₂/(1 + |s|²)^{3/2}, the plane's total 2π declared (TWO_PI kept as a symbol
  until the end). k = 1 for a paint read as a potential (the ray's r² dr dΩ over 1/r); the retarded paint along a ray,
  P(t − r), expanded in the ray's own delay r, gives the reads k = 1, 2, 3 with coefficients 1, −∂_t, ½∂²_t: the delay is
  a length along the ray, the play's.

## Predictions

- **P0, a ray's read of a ball is a polynomial.** For the ball's inside paint the ray's reads A₁, A₂, A₃ are polynomials
  in the chord's ends r₁,₂ = Dc ± h, h = √(b² − D²(1 − c²)): A₁ = 2ρDch, A₂ = 2ρh(3D²c² + h²)/3, A₃ = 2ρDch(D²c² + h²);
  no arctangent (PSL's outside paint carried one, L1). Exact, by differentiation.
- **P1, the pivot facing the ball.** With the pivot on the ball's line the polar-slope weight q dq/(1 + q²)^{3/2} is
  exactly −dc (c = 1/√(1 + q²)), so each hemisphere's read is a rational integral in c, exact (sympy), times TWO_PI and the
  ball's ρ = 3m/(4πb³) (its own declared total): S₁ = m/D, S₂ = m, S₃ = m(D + b²/(5D)); the far pivot reads 0. With π = π
  the ledger leaves no π.
- **P2, the paints.** A rigid ball's momentum paint ρvʲ reads vʲ S₁ = m vʲ/D (U_j); its kinetic paint (3/2)ρv² reads
  (3/2)v² m/D; the mutual paint ρU_other is taken in the point limit, m U_other(x_ball)/D (TWB's regularization, put in);
  the arrival term reads S₁ − ∂_t S₂ + ½∂²_t S₃, its middle term the rate of the mass, zero.
- **P3, the pivot tilted so the ball straddles the border.** At D/b = 2 with the pivot turned so the plane between the
  two hemispheres cuts the ball, each hemisphere reads a share of S₁, S₂ and S₃ (numerical, mpmath, 30 digits), and the two
  shares sum to m/D, m and m(D + b²/(5D)) to 10⁻²⁵. Each hemisphere's share of S₂ (the mass) moves as the ball moves, so
  the arrival's middle term is not zero in either hemisphere alone: its rate (a finite difference along a motion of the
  ball) is nonzero in each and the two cancel to 10⁻²⁰. The mass's constancy is a total, had only from both pivots.
- **P4, what the ball brings.** In the point limit the reads are TWB's: U = m/D, U_j = m vʲ/D, X = mD. The ball's finite
  size enters only X, by m b²/(5D), whose ½∂²_t is a term of relative size (b/D)² in ψ: for the double pulsar
  (b ≈ 12 km, D ≈ 9·10⁵ km) about 2·10⁻¹⁰ of the 1PN part, effaced.
- **P5, the acceleration and the advance.** With the read potentials (point limit) in TWB's Lagrangian and its
  Euler–Lagrange step, the relative acceleration minus Kidder 1995 Eq. (2.2a) is exactly zero, and the periastron advance
  is 6πM/p, a share 3M/p of a turn (the η terms cancelling). The Lagrangian step is TWB's unchanged: the routes part in
  how the potentials are had, not in the dynamics.
- **P6, the double pulsar.** With TWB's sourced masses (Shapiro range and mass ratio, no ω̇ used), ω̇ = 16.918 ± 0.039°
  yr⁻¹ against the measured 16.899323(13), within 2σ (TWB's number, reached here by the read's potentials).
- **P7, what this does not reach.** Stated, not tested: the metric, the paints and the regularization are general
  relativity's, put in; the 1.5PN and higher terms of the delay's expansion, the spins and strong fields are not reached;
  the mutual paint's finite-size read is not done.
- Kill **KTP**: P0, P1 or P5 fails in exact arithmetic; P3's sums miss to 10⁻²⁵, or a hemisphere's mass share does not
  move, or the two rates fail to cancel to 10⁻²⁰; P6 lies beyond 2σ.

## What a hold would mean

If P0–P6 hold, the two-body terms TWB reached by the sphere held whole come out of two pivots' reads in slopes: the
moving play's delay is a length along each ray, its expansion the ray's own moments, and the one term that needs a total
(the mass's rate) is had from both pivots together, as the mass itself is. Two routes, one answer (R1651), checked on the
double pulsar. The physics stays put in.

## Runs

(Results below this line.)

**Run 1** (14 Dec 2026; Tom: "yes, then proceed"; `runs/twp/twp.py` → `run1.txt`, sympy exact for P0–P2, P4, P5,
mpmath at 40 digits for P3, under three minutes). **Not killed: P0–P6 hold.** Two outputs before it were faults in the
check, kept: `run1_first.txt` printed P1 false because sympy left polar_lift(D² − b²) in S₂, never reducing
D/√(b² + D² − b²) to 1 (the direct c-integral at D = 3, b = 1 gave the expected 2/3); `run1_second.txt` removed the
wrapper and still left √(D² − b²)·√(1/(D² − b²)), sympy not knowing D > b. The integral is now taken with D = b + g,
g > 0. The prediction unchanged.
- **P0 holds.** A ray's reads of the ball, A₁, A₂, A₃, are the plan's polynomials in the chord's ends; no arctangent.
- **P1 holds.** The polar-slope weight is exactly −dc. The pivot facing the ball reads, per unit ρ, 2b³/(3D), 2b³/3 and
  2b³(5D² + b²)/(15D); times TWO_PI and ρ, with TWO_PI = 2π: m/D, m and m(D + b²/(5D)), no π. The far pivot reads 0.
- **P2 holds.** U_j = m vʲ/D, the kinetic paint (3/2)m v²/D, S₂ = m constant.
- **P3 holds.** At D/b = 2, the pivot 71.6° off the centre's line (the border plane cutting the ball): near and far
  shares of S₁ 0.45260 and 0.04740 (sum 1/2), of S₂ 0.91110 and 0.08890 (sum 1), of S₃ 1.92831 and 0.17169 (sum 2.1),
  each sum to 10⁻⁴⁰. The mass shares move as the ball moves along the pivot's line at unit speed, at +0.4499804 and
  −0.4499804, cancelling to 1.3·10⁻²⁸: the arrival's middle term is zero only from both pivots.
- **P4 holds.** The point limit gives U = m/D and X = mD; the ball's own term m b²/(5D), (b/a)² = 1.9·10⁻¹⁰ for the
  double pulsar (b = 12 km assumed, a = 8.79·10⁸ m).
- **P5 holds.** The read's potentials in TWB's Lagrangian: the relative acceleration minus Kidder's Eq. (2.2a) exactly
  zero; the advance 6π(m₁ + m₂)/p, a share 3M/p of a turn.
- **P6 holds.** The double pulsar, M = 2.5914 ± 0.0089 from the Shapiro range and mass ratio: 3M/p = 1.315634·10⁻⁵ of
  a turn an orbit, ω̇ = 16.9183 ± 0.0389° yr⁻¹ against the measured 16.899323, +0.49σ (TWB's number).

*(Added 27 December 2026.) The arrival term read here is the harmonic coordinates'. In the standard post-Newtonian ones
there is none and the motion is the same (the note at the end of `plans/twb-plan.md`). No figure and no verdict here
changes.*
