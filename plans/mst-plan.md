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

### Run 1 (4 Dec 2026, `runs/mst/mst.py 1000`, output `runs/mst/mst-run1.txt`)

M3 and M6 not killed; M1, M2, M4, M5 killed, each by my set-up or my bound, not by what the methods do.

- **M3 not killed.** Adams–Bashforth 2, 3, 4 keep momentum to 5·10⁻¹⁵ – 9·10⁻¹⁴ in every case.
- **M6 not killed.** Leapfrog's energy band 4.00 (A) and 4.05 (B) times smaller at P/400 than at P/200.
- **M1 killed by my bound.** Leapfrog's angular momentum drifts to 1.4·10⁻¹¹ – 6.4·10⁻¹¹ over 200,000–400,000 steps, past
  my 10⁻¹¹; momentum stays at ≤ 5·10⁻¹⁴. The law is algebraic (each kick sums central pair forces, each drift leaves
  x × v unchanged), so what grows is the doubles' rounding, accumulated; the bound took no account of the step count.
- **M2 killed by my measure.** Störmer's two-place form: angular momentum off by 4·10⁻⁷ – 5·10⁻⁶, momentum 5·10⁻¹⁰ –
  2·10⁻⁹. Its velocity and kept angular momentum are difference quotients of positions, (x_{n+1} − x_n)/h, which lose
  about log₁₀(|x|/(h|v|)) digits, and the two-term recurrence carries the positions' rounding forward undamped (the
  reason Störmer's method is run in summed form). The identity is exact; doubles do not keep it at these magnitudes.
- **M4 and M5 killed by my set-up.** A steady linear drift gives a late max over an early max of almost exactly 10
  (the last tenth's end over the first tenth's end), so my "≥ 10×" sat on its own boundary: AB4's energy 9.2× (A, P/200),
  10.5×, 11.7×, 12.1×; AB2's 3.0–7.6×. Where the coarse step broke the orbit (A, P/200, AB3: the energy off 808 times
  at once, a body sent off), the error is large early and does not grow. The size is not in doubt: Adams–Bashforth loses
  angular momentum by 2·10⁻⁵ (AB4, B, P/400) to 0.81 (AB3, A, P/400), five to ten orders past leapfrog at the same step,
  and its energy drifts where leapfrog's band holds (late/early 1.00–1.01).

Post hoc reading, not a verdict: the prediction's substance (a record of earlier pulls keeps momentum and loses angular
momentum and the band) shows; my thresholds did not test it. Run 2 tests it with thresholds that can tell drift from a
band, at new step sizes so the numbers are not those already seen.

## Run 2: predictions (committed before the run)

Same systems and methods; h = P/300 and P/600; 1000 P. "Early" the max over the first 10%, "mid" over 45–55%, "late"
over the last 10%. A run is *broken* when its energy error passes 0.5 anywhere (the orbit destroyed); broken runs are
reported and excluded from N4′ and N5′, and N4′ and N5′ are killed if more than two of the twelve Adams–Bashforth runs
are broken.

- **N1′.** Rounding, not the method: leapfrog in 40-digit arithmetic (mpmath), system A, h = P/200, 20 P, keeps angular
  momentum and momentum to ≤ 10⁻³⁵; Störmer's two-place form likewise to ≤ 10⁻³⁰.
- **N3′.** Adams–Bashforth keeps momentum to ≤ 10⁻¹² in all twelve runs (doubles).
- **N4′.** In every unbroken Adams–Bashforth run, angular momentum's late error is ≥ 3 × its early error, and ≥ 10⁴ ×
  leapfrog's late error at the same step and system.
- **N5′.** In every unbroken Adams–Bashforth run the energy's late error is ≥ 3 × its early error; for leapfrog late ≤ 1.1
  × early in all four runs.
- **N6′.** Leapfrog's energy band at P/600 is between 3.5 and 4.5 times smaller than at P/300, in both systems.
