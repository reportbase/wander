# CLK: the clock, the bridge between the continuous and the discrete

*Plan written 5 December 2026, before any code. SPN R1497. Tom: "Let's talk about the clock. It better described as the
bridge between the continuous and the discrete"; "Examples are a drawn shape, a geometric law, an equation, or something
specific to that system"; "The cauchy heat trail is also an example"; then, of a Gemini brief, "Yes, proceed in that
order. If you agree with Gemini points". The checks below are the brief's that Claude agrees with, fixed where it was
wrong (R863), and the heat trail added.*

## What is tested

A clock is something continuous whose returns are counted: a continuous part (a turn, a law, a phase) and a count laid
over it (ticks, a write). Five kinds were named: a drawn dial, a geometric law, an equation, the system's own cycle, and
the Cauchy heat trail. The checks below each take one kind and ask, exactly where they can, what the continuous part
gives, what the count gives, and where the two meet. Classical in every part; the sorting is the reading.

Known beforehand: R645 (K a count read continuously), R649 (a read holds no time), R1289 (a cycle is a known count),
ORB (Kepler's clock rational in the half-slope; dM/ds = (2/(1 + s²))·(r/a)), RLY (a relay never closes), RWC runs 1–4
(the take–write cycle; the shared tick; a clock per pair), LCK (a clock per ball), RGC and HOL (turns of space by
half-slopes; loop holonomy), Bondi's k-calculus (1964), Preto and Tremaine 1999 and Mikkola and Tanikawa 1999 (the
logarithmic Hamiltonian's exact Kepler orbit).

## Predictions (fixed now)

### H. The heat trail (exact: Gaussian integers, fractions; mpmath only to check against the DHV's arctan)
A sweep stepped by one rational slope a, composed by tangent addition, kept as a pair [q : p] by (q + ip)(1 + ia).
- **H1 (equal ticks in heat).** Every step passes the same heat: (2/π)(atan s_(n+1) − atan s_n) = (2/π)·atan a to 40
  digits, for a = 1/2, 1/3, 2/7, 3/4, every n ≤ 1000, the pair carried past the horizon (q through 0) without loss.
- **H2 (no last tick, no landing).** For rational a in (0, 1), the trail lands exactly on the corner (p = q) or the
  horizon (q = 0) for no n ≤ 10⁴; for a = 1 it lands on the corner at n = 1 and the horizon at n = 2 (Niven).
- **H3 (the count is the crossing).** The number of steps before the trail first passes the horizon is
  ⌈(π/2)/atan a⌉, read off the pair's sign change alone: a count the trail gives with no total held.
- **H4 (bunching).** The gap in slope between ticks grows as (1 + s²)·atan a for small a: the ratio of the gap to
  (1 + s_n²)·a tends to 1 as a → 0 (within 1% at a = 1/100 for s ≤ 10).

### B. Two clocks and a signal (Bondi's k-calculus, exact fractions)
A sends at t₁, B receives at τ_B = k·t₁ by B's clock and returns, A receives at t₂ = k·τ_B; t₁ and k rational.
- **B1 (the corner and the mean).** τ_B = √(t₁t₂) exactly (the geometric mean, the corner), and A's radar time
  (t₁ + t₂)/2 (the arithmetic mean, the DHV's coordinate) is γ·τ_B with γ = (k + 1/k)/2.
- **B2 (rational speed).** β = (k² − 1)/(k² + 1) and 1/γ² = 4k²/(1 + k²)², with no root and no trigonometric call.
- **B3 (the exchange).** k ↦ 1/k sends β ↦ −β and keeps γ; k = 1 alone gives equal means (rest, the corner).
- **B4 (composition and the twins).** Three clocks: k₁₃ = k₁₂·k₂₃. Out with k and back with 1/k, each leg T on the
  traveller's clock: the stay-at-home counts T(k + 1/k) ≥ 2T, equal only at k = 1.
The square root in B1 is rational only when t₁t₂ is a square; the plan uses t₁ and k rational so it is.

### L. The orbit's own clock (float64; Kepler, e = 0.88, μ = a = 1, 1000 orbits, equal mean steps an orbit)
- **L1 (fixed tick).** Leapfrog at a fixed step, 400 an orbit: the energy stays in a band (no secular growth from 100
  to 1000 orbits by more than a factor 2), the pericentre precesses by a nonzero amount each orbit.
- **L2 (a clock set naively by the orbit).** Leapfrog with each step set from the current place, Δt ∝ r^(3/2), same mean
  count: the energy drifts secularly (|ΔE| at 1000 orbits over |ΔE| at 100 orbits more than 5).
- **L3 (the orbit's own clock, symmetric).** The logarithmic-Hamiltonian leapfrog, same mean count: the orbit's shape
  exact to rounding (relative energy error under 10⁻¹² and pericentre turned under 10⁻¹⁰ rad over 1000 orbits); only
  the time it keeps drifts.

### J. Subdividing a Cauchy (seeded; the relay as a law)
A transition C(0, γ) made of n chained steps each C(0, γ/n), n = 10, 100, 1000, 10⁴, 10⁵ endpoints each.
- **J1.** The endpoint is C(0, γ) at every n (KS p > 0.01).
- **J2 (pure jump).** The median of the largest single step tends to 2γ/(π·ln 2) = 0.91845γ; derived beforehand:
  0.94714γ at n = 10, 0.92160γ at 100, 0.91877γ at 1000, 0.91848γ at 10⁴; each within 2% of the sample. The Gaussian
  with the same endpoint has its largest step falling as √(2 ln n / n).

### G. Turns of space (exact where stated; seeded elsewhere)
Half-slope g = n̂·tan(θ/2), composed g ⊕ a = (g + a + a × g)/(1 − a·g) (RGC's order).
- **G1 (Haar exactly).** For 1,000 seeded rational a, g with a·g ≠ 1: |g ⊕ a|²-identity
  1 + |g ⊕ a|² = (1 + |g|²)(1 + |a|²)/(1 − a·g)², and the Jacobian of g ↦ g ⊕ a has determinant
  (1 + |a|²)²/(1 − a·g)⁴, so the density (1 + |g|²)⁻² is carried onto itself exactly (in fractions).
- **G2 (the 3D Cauchy, sampled with no trigonometry).** g = (z₁, z₂, z₃)/z₀ from four standard normals (10⁶): each
  component's law the 1D Cauchy and each pair's the 2D (KS p > 0.01); P(|g| ≤ 1) = ½ − 1/π = 0.18169 (within 3
  standard errors), completing the ladder ½ (line), 1 − 1/√2 = 0.29289 (plane), 0.18169 (turns of space); median |g|
  = 2.26444 (θ* − sin θ* = π/2), within 1%; the running mean of |g| never settles (grows by more than 20% from 10⁵ to
  10⁶ samples).
- **G3 (closure only in the plane, and at Haar).** Compose two independent draws, each γ·g with g from G2. In the plane
  (scalar half-slopes) the result is C(0, 2γ/(1 + γ²)) at γ = 0.05, 0.5, 1 (KS p > 0.01). In space: at γ = 1 the result
  is again the Haar law (p > 0.01); at γ = 0.5 it is no scaled 3D Cauchy: the KS statistic of |g| against the best
  scaled one (scale fitted by the median) exceeds 0.01 with p < 10⁻¹⁰ at 5·10⁵ samples.
- **G4 (a loop of picks comes back turned).** Picks u₀ = (0, 0, 1), u₁ = (4/5, 0, 3/5), u₂ = (2/3, 2/3, 1/3),
  u₃ = (0, 3/5, 4/5), joined by the least turns g_k = (u_k × u_(k+1))/(1 + u_k·u_(k+1)), back to u₀. In fractions: each
  step has no roll about the point it leaves (g_k·u_k = 0, and about where it lands); the loop composes to a turn about
  u₀ alone, rational, of half-slope tan(Ω/2) with Ω the polygon's solid angle (Van Oosterom–Strackee, the sign by the
  loop's sense). The brief's 6/17 is checked, not assumed.

Kill conditions: each by its own number above. Several H, B and G1 checks are identities and cannot fail as
arithmetic; they are listed to be shown exactly, and so marked in the record.

## Runs

### Run 1 (5 Dec 2026; `runs/clk/clk.py`, output `runs/clk/run1.txt`; post hoc `runs/clk/clk1-posthoc-g3.py`)

- **H1–H3 not killed.** Every step of the trail passes the same heat, to 10⁻⁶⁰ (a = 1/2, 1/3, 2/7, 3/4, 1). For rational
  a in (0, 1) the trail never lands on the corner or the horizon in 10⁴ steps; a = 1 lands on the corner at 1, 5, 9 and
  the horizon at 2, 6, 10. The first crossing of the horizon, read off the pair's sign alone, is ⌈(π/2)/atan a⌉ every
  time (4, 5, 6, 3, 2). H1 is an identity, shown exactly.
- **H4 killed by my bound.** At a = 1/100 the gap over (1 + s²)·a departs from 1 by up to 9.9% for s ≤ 10, not 1%: the
  exact gap is a(1 + s²)/(1 − as), and at s = 10 the factor 1/(1 − as) is 1.11. The bunching is (1 + s²) to first order
  in a only where as is small; my band ignored the second factor.
- **B1–B4 not killed** (identities, shown exactly at six k): τ_B = √(t₁t₂), the geometric mean, the corner; the radar
  time (t₁ + t₂)/2, the arithmetic mean, is γ·τ_B; β and 1/γ² rational; k ↦ 1/k flips β and keeps γ, equal means only at
  k = 1; k₁₃ = k₁₂·k₂₃ gives velocity addition; the twins' T(k + 1/k) ≥ 2T.
- **L1 not killed.** The fixed tick keeps the energy in a band (the same largest error, 0.31, to 100 and to 1000 orbits;
  at e = 0.88 and 400 steps an orbit the pericentre passage is coarse) and turns the pericentre 1.37·10⁻³ rad an orbit.
  *(Added 27 December 2026: that figure is wrong. The script took the pericentre's last angle, which is known only to a
  whole turn, and divided it by the 1,000 orbits. Followed all the way the pericentre turned −23.77 rad, −2.4·10⁻² rad
  an orbit, backward (`runs/physics-cold/fourth.py`, part 13). The verdict stands, since what was foretold was a nonzero
  turn every orbit. L2's angle did not pass a whole turn and is right.)*
- **L2 not killed.** A step set from the current place (Δt ∝ r^(3/2), 376 an orbit) drifts: the largest energy error
  grows 10.9 times from 100 to 1000 orbits.
- **L3 killed narrowly by my bound.** The orbit's own clock (the logarithmic Hamiltonian) keeps the shape: the pericentre
  turns 1.2·10⁻¹⁴ rad in 1000 orbits. Its relative energy error reached 1.02·10⁻¹², over my 10⁻¹² (rounding,
  growing 3.5 times from 100 to 1000 orbits as a random walk would). The time it keeps drifts by 0.113 in 6283: the
  clock that keeps the orbit exact is not the one that counts seconds.
- **J1, J2 not killed.** The endpoint of n chained C(0, γ/n) steps is C(0, γ) (KS p 0.51, 0.33, 0.88, 0.57); the median
  largest step is 0.950, 0.915, 0.915, 0.920 γ against 0.947, 0.922, 0.919, 0.918 predicted (within 0.8%), while a
  Gaussian with the same endpoint has its largest step at 0.68, 0.30, 0.12, 0.04.
- **G1 not killed** (an identity, shown symbolically and at 1000 rational points): the half-slope density (1 + |g|²)⁻²
  is carried onto itself by every turn; it is the Haar measure, and in half-slopes it is the 3D Cauchy.
- **G2 not killed.** Each component C(0, 1) (KS p 0.45), each pair's radius the 2D Cauchy's (p 0.13); P(|g| ≤ 1) =
  0.18143 against ½ − 1/π = 0.18169 (−0.7 se); median |g| 2.268 against 2.264 (+0.2%); the running mean 21.5 at 10⁵
  and 30.5 at 10⁶ (+42%). The ladder of the share within one thumb: ½, 0.293, 0.182.
- **G3 killed in its letter by my test.** In the plane the composed law is C(0, 2γ/(1 + γ²)) at all three γ (KS p
  0.20, 0.30, 0.56). In space at γ = 1 the Haar law comes back (p 0.44); at γ = 0.5 the composed |g| fits a scaled 3D
  Cauchy of scale 0.826 (KS D 0.0017, p 0.12), not the hard rejection predicted. Post hoc, exactly, by the turn's
  characters (composition multiplies c_ℓ): the family is not closed. Matching ℓ = 1 sets the scale 0.8245; ℓ = 2 then
  differs by 11% (0.00664 against 0.00591), ℓ = 6 by a factor 2; at γ = 0.05 by 0.2–0.8%. The departure lives in fine
  angular detail that the radial KS at 5·10⁵ cannot see. The substance holds (only the plane's Cauchy, and the uniform
  Haar law, compose within the family); the prediction named the wrong test. The brief's "hard kill at γ = 0.5" was
  wrong in the same way.
- **G4 not killed.** Each least turn has no roll about the point it leaves or lands on; the four compose to (0, 0,
  6/17), a turn about u₀ alone, R(loop)·u₀ = u₀ exactly; Van Oosterom–Strackee's two triangles give 1/5 and 1/7, joined
  by tangent addition to 6/17: the loop's turn is the solid angle it encloses, in fractions. The brief's 6/17 confirmed.

**What stands.** Each kind of clock was checked where it can be. The heat trail ticks in equal heat with no total
held: it never lands on the corner or the horizon unless a = 1, and the count of steps to the horizon is read off a
sign. Two clocks exchanging a signal read the corner as the geometric mean of their counts and the DHV's time as the
arithmetic mean, their ratio γ. A Kepler orbit stepped by its own clock keeps its shape to rounding while a clock set
naively by the same orbit drifts, and the orbit's clock is not the seconds' clock. A Cauchy subdivided keeps its
endpoint and its jumps: a law. Turns of space have the 3D Cauchy as their uniform law, half-slopes take it onto itself
exactly, and a loop of least turns comes back turned by its solid angle, rational. Classical throughout (Bondi 1964;
Mikkola and Tanikawa 1999; Preto and Tremaine 1999; Lévy; Haar; Rodrigues and Gibbs; Van Oosterom and Strackee 1983);
the sorting is the reading. Three kills by my bounds or tests (H4, L3, G3), none against a substance.
