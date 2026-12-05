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
