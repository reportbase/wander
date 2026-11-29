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

### Run 1 (`runs/rwc/rwc.py`, output `runs/rwc/rwc-run1.txt`), 29 November: C0, C2, C6 not killed; C1, C3, C4, C5 killed, each by me

- **C0 not killed** (sympy, exact): the leapfrog cycle is [[1 − (ωh)²/2, h − ω²h³/4], [−ω²h, 1 − (ωh)²/2]], determinant 1,
  trace 2 − (ωh)²; cos φ = 1 − (ωh)²/2 exactly (¾ at (ωh)² = ½, no trigonometry); φ/(ωh) − 1 = (ωh)²/24 + 3(ωh)⁴/640; at
  ωh = 2.1 the trace is −2.41, no longer a turn.
- **C1 KILLED by my reasoning**: the leapfrog falls as h² (ratios 3.998–4.000), but K then D and D then K also fall as h²
  at T = 3P (ratios 3.999–4.005), not h. The same argument I used for C3 applies here: the first-order term is a time
  derivative, a near-identity change of coordinates, and at whole periods the orbit is back at its start, so the change
  cancels. I chose a whole number of periods; the order-h error should show between them.
- **C2 not killed**: momentum and angular momentum kept to 1.2–7.3·10⁻¹⁵ of Σ m|x||v| for the binary and the figure eight,
  every cycle, both steps; the leapfrog's energy band 3.1586·10⁻⁴ in the first 100 orbits and the last 100 of 10⁴ alike
  (no drift), 7.9141·10⁻⁵ at P/400, ratio 3.991.
- **C3 KILLED** for K then D: the leapfrog's precession per orbit −3.873·10⁻³, −9.741·10⁻⁴, −2.439·10⁻⁴, −6.100·10⁻⁵
  (ratios 3.976, 3.994, 3.999); K then D's −3.877·10⁻³, −4.293·10⁻⁴, −1.687·10⁻⁵, −4.819·10⁻⁵, no power law. Suspected
  (post hoc, my measure): K then D's velocity is half a kick off the position's moment, an order-h offset in the
  Laplace–Runge–Lenz vector that varies with the orbit's phase, which drifts across 100 orbits and so enters the fitted slope.
- **C4 KILLED**: the gap between K then D and D then K at T = 3P falls as h³ (ratios 8.05, 8.00, 8.00), not h (whole
  periods again, my set-up); the conjugacy clause failed by my code: K then D's map is D∘K, so D then K's (K∘D) is
  K∘(D∘K)∘K⁻¹, and I applied the kicks the other way round (relative error 2.5).
- **C5 KILLED by my code**: lengths × k and masses × k³ make every pull × k, so velocities go × k too; I scaled the
  positions and left the velocities. The directions read were unchanged (10⁻¹⁶), and lengths × 3 with masses kept moved
  the run (13.7), as predicted.
- **C6 not killed**: the figure eight's leapfrog error at one period falls as h² (ratios 3.998–4.000).

### Run 2 predictions (written after run 1, before run 2)

- **C1′.** At T = 3.25P (not a whole period), K then D and D then K fall as h¹ (ratios per halving within 5% of 2, from
  P/400 to P/6400), the leapfrog as h² (within 5% of 4).
- **C3′.** K then D's positions are exactly the positions of the kick–drift–kick leapfrog (K(h/2) D(h) K(h/2)) started from
  the same place with its velocity half a kick back, to rounding (10⁻¹² relative over 10⁴ steps). So with the velocity
  synchronised (v − (h/2)·a), K then D's precession per orbit equals that leapfrog's to 10⁻⁹ relative and scales as h²
  (ratios within 3% of 4).
- **C4′.** At T = 3.25P the gap between K then D and D then K falls as h (ratios within 10% of 2). D then K from z equals
  K applied to K then D from K⁻¹(z), to 10⁻¹² relative over 10⁴ steps, and the two precessions (measured with
  synchronised velocities) agree to 10⁻⁹.
- **C5′.** Lengths × k, masses × k³ and velocities × k (the tick kept) give every state × k, to 10⁻¹² relative, at
  k = 3 and 10⁻³, for K then D and the leapfrog.
