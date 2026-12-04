# MST: keeping the sum against keeping a record (essay 38 §6)

4 Dec 2026. Tom: "Proceed with the test" (SPN R1445), of essay 38 §6's test.

## The question

Essay 38 reads gravity as a present take (the pull, from present places, nothing kept) and a carried sum (the velocity,
the running sum of pulls). Its §6 proposes a test: an integrator that keeps a richer record of the past than the sum, a
linear multistep method such as Adams–Bashforth (the pulls of several earlier steps), should still keep total momentum
(a linear invariant, the pulls of each step summing to zero) but lose what the take-and-carry cycle keeps exactly:
total angular momentum, and the energy's bounded band.

A control is needed, because the record's size is not the point. Störmer's method keeps a record of two places,
x_{n+1} − 2x_n + x_{n−1} = h²·a(x_n), and is the leapfrog cycle written without a velocity. Exactly,
Σ m x_n × x_{n+1} − Σ m x_{n−1} × x_n = Σ m x_n × (x_{n+1} + x_{n−1}) = Σ m x_n × h²a(x_n) = 0 for central pair forces,
so it keeps angular momentum exactly. If it does, then what keeps the exact laws is a record equivalent to the sum
(two places are a place and a velocity in other coordinates), not a small record as such. That refines §6's wording
("keeping only the sum") before any run; the run checks it.

All classical: symplectic against multistep integrators (Hairer, Lubich and Wanner 2006, from memory), Störmer–Verlet.
The sorting by take and carried sum is the series'. Claude's reading, not ruled.

## Set-up

Floating point (doubles), G = 1, plain Python.

- **System A.** Two bodies, masses 1 and 0.3, eccentricity 0.5, semi-major axis 1, the pair given a common velocity
  (0.2, 0.1) so that total momentum is not zero. Period P.
- **System B.** Three bodies, hierarchical: an inner pair (1 and 0.5, a = 1, e = 0.3) and a third body of mass 0.2 on a
  wide orbit (a = 8, e = 0.1) about the pair's centre, inclined 20°, so angular momentum is a full vector. P its inner period.
- **Methods.** KDK leapfrog (the take-and-carry cycle); Störmer two-place form (started from the leapfrog's first step,
  angular momentum read as Σ m x_n × (x_{n+1} − x_n)/h, the leapfrog's own kept form); Adams–Bashforth of 2, 3 and 4 steps
  on the first-order system (x, v)' = (v, a(x)), started by RK4 steps of h/10.
- **Steps.** h = P/200 and P/400, run for 1000 P.
- **Measures**, as relative errors against the start: total momentum |ΔP|/(Σm·|v|_rms-scale), here |ΔP|/Σ m|v_i(0)|;
  angular momentum |ΔL|/|L(0)| (L about the origin); energy |ΔE/E(0)|. "Early" is the max over the first 10% of the run,
  "late" over the last 10%.

## Predictions (committed before any run)

- **M1.** Leapfrog keeps momentum and angular momentum: max relative error over the whole run ≤ 10⁻¹¹ in both systems
  at both steps.
- **M2.** Störmer's two-place form keeps both to ≤ 10⁻¹¹ as well (the record of two places, kept exactly).
- **M3.** Adams–Bashforth 2, 3, 4 keep momentum to ≤ 10⁻¹¹ (a linear invariant).
- **M4.** Adams–Bashforth 2, 3, 4 lose angular momentum: in every case the late error is ≥ 10⁻⁸ and ≥ 10 × the early error
  (secular, not a band).
- **M5.** Energy: leapfrog's late max is ≤ 2 × its early max (a band); each Adams–Bashforth's late max is ≥ 10 × its
  early max (a drift).
- **M6.** Halving h shrinks leapfrog's energy band by a factor between 3 and 5 (h²), in both systems.

A kill of M2 would refute the control's reading (that a record equivalent to the sum keeps the laws); a kill of M4 or
M5 would refute §6's prediction.

## Runs
