# RWC: gravity as a read–write cycle, and its limit

29 Nov 2026. Tom: "I think gravity is just this read write read write at the limit."; then "Yes, let's see if we can make
this read write cycle rigorous not intuition." (SPN R1318).

## The cycle, defined

Bodies i with masses m_i (amounts carried in, as is G), each with a written state (x_i, v_i).

- **Read (K, a kick).** Each body takes the pull at its own place from the others' current writes,
  a_i = Σ_j G m_j (x_j − x_i)/|x_j − x_i|³: a fixed weight per direction (the unit vector to each source) times that
  source's amount over the distance squared. It changes nothing but the velocity: v_i ← v_i + h·a_i.
- **Write (D, a drift).** Each body puts itself down a step on: x_i ← x_i + h·v_i.

The finite cycles: read then write (K then D, symplectic Euler), write then read (D then K), and the half-step
alternation D(h/2) K(h) D(h/2) (leapfrog, a read between two half writes). The claim to make rigorous: Newton's continuous
motion is the limit h → 0 of these cycles, and each finite cycle is a complete law of its own, with what it keeps exactly,
what it leaves over, and no preferred first term. All classical (symplectic integration: Ruth 1983, Hairer, Lubich and
Wanner 2006, from memory); the sorting by reads and writes is ours.

## Predictions (committed before any run)

- **C0 (one oscillator, exact).** For x″ = −ω²x the leapfrog cycle is a matrix of determinant 1 and trace 2 − (ωh)², so,
  for ωh < 2, an exact turn by φ with cos φ = 1 − (ωh)²/2: rational whenever (ωh)² is, no trigonometry in the cycle; the
  limit's turn ωh is the writer's (φ = 2·arcsin(ωh/2) its completed form). The phase per step falls short of the limit's by
  φ/(ωh) − 1 = (ωh)²/24 + O((ωh)⁴). Past ωh = 2 the cycle stops being a turn (|trace| > 2). Checked in sympy, exactly.
- **C1 (the limit).** Two bodies, eccentricity 0.5, one period P. At fixed time T = 3P the position error against the
  exact Kepler solution falls with h as h¹ for K then D and D then K, and h² for the leapfrog: the ratios per halving of h
  (from P/400 to P/6400) within 5% of 2 and 4.
- **C2 (what every finite cycle keeps exactly).** Total momentum and total angular momentum are kept by every cycle, at
  every h, for two and three bodies, to rounding (10⁻¹² of the bodies' own scale Σ m|x||v| in float64 over 10⁴ steps): a read
  changes each velocity along the line to its sources, pairwise equal and opposite; a write moves each body along its own
  velocity. Energy is not kept: its error stays in a band with no drift over 10⁴ orbits (leapfrog, h = P/200), the band's
  width scaling as h² (the band at P/200 over the band at P/400 within 10% of 4; no drift: the band in the last 100
  orbits within a factor 1.5 of the first 100).
- **C3 (the leftover).** A finite cycle's orbit closes not on itself but turned: the Laplace–Runge–Lenz vector precesses
  by a fixed angle per orbit. For the leapfrog that angle scales as h² (ratio per halving within 3% of 4). For K then D it
  also scales as h², not h: the cycle's first-order term is (h/2)·p·∇V = −(h/2)·dT/dt·m-weighted, a time derivative, which
  averages to zero over an orbit (my reasoning; it could fail).
- **C4 (order matters, and does not).** K then D and D then K are different finite cycles: at fixed T their positions differ
  by order h (halving h halves the gap, within 10%). But they are conjugate, D∘K = K⁻¹∘(K∘D)∘K: the D-then-K run from a
  state z is the K-then-D run from K(z), with one read taken off the end, to rounding (10⁻¹² relative over 10⁴ steps), so
  their precession per orbit agrees to 10⁻⁹ relative. Within the cycle no first term is observable: starting with the read
  or with the write is one cycle seen from a different step.
- **C5 (the scale test).** Every length × k and every mass × k³ (G and the tick kept) maps every finite cycle onto itself:
  each state × (k, k), to 10⁻¹² relative, at k = 3 and 10⁻³; the directions read (the unit vectors to the sources) do not
  change at all. A length × k with masses kept moves the cycle (the tick would have to go as k^(3/2)).
- **C6 (three bodies).** The figure-eight orbit (Chenciner and Montgomery 2000, Simó's initial values): the leapfrog
  cycle's error at T = one period, against a reference integration at relative tolerance 10⁻¹³, falls as h² (ratio per
  halving within 5% of 4, from T/500 to T/8000); C2's momentum and angular momentum exact.

Kill: any clause outside its bound. C0, C2, C4 and C5 are statements of the algebra, and can fail only by a slip; C1, C3
and C6 are numbers.

## Runs

(below this line, written after the run)
