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

### Run 2 (`runs/rwc/rwc2.py`, output `runs/rwc/rwc-run2.txt`), 29 November: C4′, C5′ not killed; C1′ and C3′ killed by their letter and my sign

- **C1′ KILLED by its bound**: at 3.25P the leapfrog falls as h² (3.998–4.000) and both one-sided cycles are first order,
  but K then D approaches 2 slowly (ratios 1.42, 1.65, 1.83, 1.92) and D then K from above (2.52, 2.29, 2.15, 2.08): only
  the last halving of D then K is within 5%. Order h holds asymptotically; my 5% from P/400 was too tight.
- **C3′ KILLED**, as written, by my sign: K then D's velocity is half a kick behind the position's moment, so it is
  synchronised by v + (h/2)·a, not v − (h/2)·a as I wrote (with my sign the precessions are off by 132% and have no power
  law). With the sign put right (post hoc): K then D started half a kick back gives the kick–drift–kick leapfrog's positions
  to 6.75·10⁻¹² relative after 10⁴ steps (rounding, just over my 10⁻¹²), its precession equal to that leapfrog's to
  1.3·10⁻¹¹ at every step, −3.902·10⁻³, −9.716·10⁻⁴, −2.424·10⁻⁴, −6.088·10⁻⁵, ratios 4.016, 4.009, 3.981. So run 1's
  scatter was the half-kick offset, and every one of these cycles closes turned by an angle in h².
- **C4′ not killed**: at 3.25P the gap between K then D and D then K falls as h (1.969, 1.992, 1.998); D then K from z is
  K applied to K then D from K⁻¹(z) exactly (relative 0 over 10⁴ steps: the same arithmetic in the same order), and the two
  precessions, each velocity synchronised, agree to 9·10⁻¹⁶.
- **C5′ not killed**: lengths × k, masses × k³ and velocities × k give every state × k to 0.9–1.7·10⁻¹³ at k = 3 and 10⁻³.

**What it says.** The read–write cycle is rigorous, and classical: it is Hamiltonian splitting, the way every symplectic
integrator steps an orbit (Ruth 1983; Hairer, Lubich and Wanner 2006, from memory). Sorted by reads and writes:

1. *Each finite cycle is a law of its own, not an approximation waiting for its limit.* A read changes only velocities,
   each along the lines to its sources, equal and opposite in pairs; a write moves each body along its own velocity. So
   every cycle, at every step, keeps momentum and angular momentum exactly (C2, to rounding). Those two conservation laws
   are the cycle's, before any limit.
2. *What the cycle does not keep is what the limit adds.* Energy is not kept by any finite cycle; it stays in a band that
   never drifts (10⁴ orbits) and shrinks as h² (C2). The orbit closes, but turned: a precession per orbit in h² (C3, C3′
   corrected). Newton's closed ellipse with fixed energy is the limit's, the completed account (R807, R1239), as e^(iπ) = −1
   is the limit of (1 + iπ/n)ⁿ (R900).
3. *A cycle of one turn needs no trigonometry.* For an oscillator the finite cycle is a turn with cos φ = 1 − (ωh)²/2, a
   fraction for a fractional (ωh)², short of the limit's angle ωh by (ωh)²/24 (C0).
4. *No first term can be seen inside the cycle.* Read-then-write and write-then-read differ step by step (by h), but one is
   the other seen one read later (C4′, exactly): their long-run laws are the same. That answers R1317's open question as
   far as a cycle can: from within it, where it began is not observable.
5. *The scale test passes.* The cycle commutes with scaling every length by k, every mass by k³ and every velocity by k,
   the tick kept (C5′); the directions read are unmoved.

It does not show that the world steps. A finite tick in nature would leave its own precession in h²; that bounds a tick,
it does not find one, and nothing here bears on measured precessions, whose causes are other physics.

## Run 3, planned (4 Dec 2026; SPN R1462, R1463): the cycle without the DHV's shared tick

R1462 noted that runs 1–2 step every body on one shared tick and read every place at the same moment: that tick is the
DHV's (as ENG and PEB found for the pool engine). Run 3 asks what the cycle keeps without it, in two ways, a take made
late and a clock per body. Predictions written here before any code; the plan's rule stands (kill = any clause outside its
bound). Two warnings from a Gemini review (taken, R863) are written in as predictions, not discovered afterwards; a second note
tightened them the same day, before any code.

Set-up. Two bodies, G = 1, total mass 1, separation 1 on a circle (and e = 0.5 where said), leapfrog, h = P/2000 unless
said. A late take: body i takes body j's pull from j's written place at the retarded time t_r with
|x_i(t) − x_j(t_r)| = c·(t − t_r), found on j's kept history (the history is writes, kept) by fixed-point iteration t_r ← t − |x_i(t) − x_j(t_r)|/c, a
contraction by v/c, in place of bisection (amended before any code, for speed), j's place between written steps by a cubic through four. v/c from 0.005 to
0.04, v the bodies' speed in the centre-of-mass frame. Per-body clocks: body i kicks itself only at its own ticks h_i,
taking j's latest written place; drifts as before.

- **L1 (late takes pump the orbit: Laplace).** Taking the pull from the partner's retarded place gives a component along
  each body's motion, of size about v/c of the pull, so energy and angular momentum grow secularly and the orbit spirals
  out. On the circle, to first order (retarded time a/c, the partner's lag v_j·a/c along its motion), the angular
  momentum's relative gain per orbit is ΔL/L = 4π·(μ/M)·(v_rel/c), v_rel the relative speed, μ = m₁m₂/M: π·v_rel/c for
  equal masses (2π·v/c in each body's own speed v = v_rel/2), (3π/4)·v_rel/c for masses 1 : 3. Worked out by hand before
  the run (the two tangential pulls' torques summed over a period; the same formula a Gemini note gave, checked). Bounds:
  the first orbit's gain within 10% of the formula for v/c ≤ 0.02 at both mass ratios, positive, linear (the gain per
  doubling of v/c within 20% of 2), and secular (the gain ΔL per orbit, in absolute terms, in orbits 91–100 within 30% of that in
  orbits 1–10 at v_rel/c = 0.005: as the orbit grows the torque falls as a^(−3/2) and the period rises as a^(3/2), so the
  absolute gain per orbit stays put while the relative one falls with v_rel; amended before any code, the relative form
  would have been killed by the orbit's own growth). v/c below means v_rel/c. Kill: no secular growth, the wrong sign, or any bound missed.
- **L2 (the third law breaks with mass, and with drift).** In the centre-of-mass frame (total momentum zero at the start):
  equal masses keep total momentum to rounding (10⁻¹² of Σ m|v|; the half turn about the centre of mass carries each late
  pull onto the other's negative). Masses 1 : 3: the two tangential pulls differ by (Gm₁m₂/a²)·|v₁ + v₂|/c (as vectors; the plan first wrote |v₂ − v₁| meaning the
  difference of the speeds, corrected after the run, the numbers unchanged), a net force
  turning with the orbit, so total momentum oscillates at first order in v/c (its amplitude per doubling within 20% of 2)
  and does not grow (its largest size in orbits 91–100 at most its largest in orbits 1–10; the amplitude falls as 1/a as
the orbit widens; amended before any code from a "mean" form the widening would have broken). Equal masses with the
  pair given a drift of 0.1·v_rel in a fixed direction: momentum not kept, the symmetry gone. Kill: momentum kept at
  1 : 3 or under the drift, or broken at 1 : 1 in the centre-of-mass frame.
- **L3 (aim at where the partner is carried to).** Taking the pull toward the partner's retarded place carried forward by
  its retarded velocity, x_j(t_r) + v_j(t_r)·(t − t_r) (the first-order content of a moving source's field, as MVM found for
  a charge and for linearized gravity), cancels L1's first-order gain: what is left is the acceleration's ½a·(t − t_r)²,
  radial at the retarded time, so the tangential part and the torque are third order. Bounds: the gain per orbit at
  v/c = 0.01 at most a hundredth of L1's, and scaling as (v/c)³ (per doubling within 25% of 8). Kill: less than a
  hundredfold drop, or a scaling slower than (v/c)². (General relativity's own cancellation, Carlip 2000, is the classical
  neighbour: there the velocity terms come from the field's equations, here from the take's aim.)
- **A1 (the shared tick, the control).** Per-body clocks with h₁ = h₂: runs 1–2's leapfrog exactly (bitwise), momentum and
  angular momentum kept to rounding.
- **A2 (unpaired clocks).** h₂ = 2h₁ and h₂ = √2·h₁, each kick taken alone: total momentum and angular momentum not kept,
  their errors of order h (the error at fixed T falls by 2 within 20% per halving of h₁), nonzero for both ratios.
- **A3 (paired, event by event).** The same unequal clocks; at each tick of either body one impulse is computed, the pull at
  that moment times the time since the pair's last impulse (never a body's own h, so nothing is counted twice), and given to
  both bodies equal and opposite, the body not ticking having drifted to that moment. Momentum kept to rounding, and angular
  momentum too, since the impulse lies along the line between the two places it was computed at. Kill: either not kept at
  10⁻¹². Said before the run: with two bodies this is a variable-step shared tick, the union of the two clocks, since a
  drift splits exactly; the pairing brings the DHV's referee back at the pair's level, and A3 shows that, not a cycle free
  of it.
- **A4 (the pairing keeps the laws, not the energy band).** A3's sequence is symplectic Euler with variable steps, each step
  symplectic. h₂ = 2h₁: the merged steps repeat every 2h₁, so the energy error stays in a band (its spread over orbits 91–100
  within 50% of that over orbits 1–10). h₂ = √2·h₁: the merged steps never repeat, and the energy error drifts (a straight
  line fitted to it over 100 orbits more than three of its own standard errors from flat, the energy read once an orbit at
  the same phase, when the line between the bodies passes its starting direction, so the fit's errors are not the
  in-orbit wiggle). Clock 2 starts at t₀ = 0.3·h₁ in both (a note, 4 Dec, taken: started together, every tick of the
  2h₁ clock falls on one of the h₁ clock's and the merged steps are plain h₁; offset, they run 0.3h₁, 0.7h₁, h₁, repeating). Kill: a drift at 2, or a band at
  √2. This one is a guess: whether an aperiodic sequence of symplectic steps drifts is not settled here by any argument.

What would count: L1 and L2 are classical (Laplace's argument that gravity's speed must far exceed light's unless the
velocity terms are there; the late action's failure of the third law, momentum held in a field); L3 restates MVM inside
the cycle; A1–A3 are the bookkeeping of multiple time stepping. A Gemini note (4 Dec, taken where checked, R863) pinned L1's factor, the
centre-of-mass condition in L2, the double count and the collapse in A3, A4, and L3's third order; its reading, that the
momentum L2 loses must be carried by writes in the medium between the bodies as a field carries it classically, is kept
here as a reading to look at after the run, not ruled. The test is whether the cycle's exact laws (run 2's C2)
belong to the shared tick and the present take, and which piece of the DHV's referee each one needs. Nothing here is new
physics. Not yet run.

### Run 3 (4 Dec 2026; SPN R1464; Tom: "merge #691, offset the 2:1 clock in A4, and run RWC run 3")

`node runs/rwc/rwc3.mjs` (2 s; output `runs/rwc/rwc3-out.json`), post hoc `node runs/rwc/rwc3-posthoc.mjs`. Four amendments
were made before any code (above, marked): L1's secular test in absolute gain, L2's 1 : 3 bound on the largest size, A4's
offset clock and once-an-orbit fit, the retarded solve by iteration. Verdicts: L1, L2, L3, A2, A3 not killed; A1 killed by
my code; A4 killed.

- **L1, not killed.** First orbit against 4π(μ/M)(v_rel/c): 1 : 1 at 0.005, 0.01, 0.02, 0.04 ratio 1.0000, 1.0001, 1.0003,
  1.0012; 1 : 3 1.0000, 1.0000, 1.0001, 1.0005; per doubling 2.0001 to 2.0017. Secular: ΔL per orbit 3.92706·10⁻³ in orbits
  1–10 and 3.92700·10⁻³ in 91–100 (ratio 1.0000) while L grew ×2.571 (1,358,717 steps): the late take pumps the orbit out
  at a fixed angular momentum per orbit, Laplace's result.
- **L2, not killed.** Equal masses in the centre-of-mass frame: total momentum 0 exactly over 100 orbits (the two bodies'
  arithmetic is each other's negative, bit for bit). Masses 1 : 3: the largest |ΔP|/Σm|v| 2.48·10⁻³ in orbits 1–10, 1.16·10⁻³
  in 91–100 (the amplitude falling with the widening orbit); first-orbit amplitude per doubling of v/c 1.986, 1.973, 1.949,
  first order. Equal masses drifting at 0.1·v_rel: 4.66·10⁻³ in three orbits.
- **L3, not killed.** The carried aim's gain per orbit 1.309·10⁻⁷, 1.047·10⁻⁶, 8.371·10⁻⁶, 6.681·10⁻⁵ at 0.005 … 0.04, per
  doubling 7.999, 7.995, 7.981: third order; at 0.01 3.3·10⁻⁵ of L1's. Controls: the instantaneous pull −1.7·10⁻¹⁵; h
  halved at 0.005, 1.30896·10⁻⁷ against 1.30903·10⁻⁷. Post hoc, not predicted: the equal-mass gain is (π/3)(v_rel/c)³ to
  four figures (1.0470 at 0.01).
- **A1, killed by my code.** "Bitwise the same: false": the shared leapfrog took round(T/h) = 20000 steps and the clocks
  19999 ticks (n·h ≤ T in floating point). Post hoc at equal counts: bitwise the same, at 1 : 1 and 1 : 3. Momentum 0 and
  angular momentum 4.9·10⁻¹⁵ in the run as made.
- **A2, not killed.** Unpaired, over ten orbits, h₁ then h₁/2: h₂ = 2h₁ momentum 1.57·10⁻³ → 7.84·10⁻⁴ (×1.996), angular
  momentum 2.33·10⁻² → 1.20·10⁻² (×1.945); h₂ = √2h₁ 2.19·10⁻³ → 1.11·10⁻³ (×1.982), 5.23·10⁻² → 2.78·10⁻² (×1.881).
- **A3, not killed.** Paired on the merged clocks (306,000 and 348,250 events over 100 orbits): momentum 0 exactly,
  angular momentum 2.5·10⁻¹⁴ and 3.6·10⁻¹⁴. As said before the run, with two bodies this is a variable-step shared tick.
- **A4, killed.** The √2 clock, whose merged steps never repeat, kept a band like the 2 : 1 clock's (7.2067·10⁻⁷ in orbits
  1–10 and in 91–100; the once-an-orbit slope −0.37 standard errors): the guess was wrong, no drift in 100 orbits. The 2 : 1
  clause was also killed in its letter by my measure: its band held (ratio 1.0000), but its once-an-orbit energy drifts by
  1.6·10⁻¹⁵ an orbit, 8.9 standard errors, which is rounding (1.5·10⁻¹³ over 100 orbits against a band of 7.7·10⁻⁷); a
  slope measured against its own scatter at the rounding floor tests the arithmetic. Post hoc: the energy read once an orbit
  at one phase is the same to 10⁻¹³ in both (the band is the in-orbit wiggle).

What it says, Claude's reading, not ruled: the cycle's exact laws in runs 1–2 (momentum, angular momentum) belong to the
present take and the pairing. Take the pull late and both go at first order (angular momentum secularly, momentum with
unequal masses or a drift); aim the take where the partner is carried to and the loss falls to third order (the content
of a moving source's field, MVM, inside the cycle; Carlip 2000's cancellation is general relativity's own). Clocks per body
keep the laws only paired, and paired they are a shared tick again at the pair's level, with the energy band kept even on
a schedule that never repeats. Classical throughout (Laplace 1805, multiple time stepping); nothing here is new physics.

Post hoc 2 (4 Dec, after the run; a Gemini note on L2, checked, R863; `node runs/rwc/rwc3-posthoc2.mjs`). To first order in
v/c the net force on the pair is F₁₂ + F₂₁ = (Gm₁m₂/(r²c))·[3(r̂·(v₁ + v₂))r̂ − (v₁ + v₂)] (rederived here: each body's
pull toward the partner's place a delay r/c back, its direction lagging by −v_j·r/c and its strength changed by the
distance's lag). The three cases are its three values of v₁ + v₂: zero for equal masses in the centre-of-mass frame;
−2v₂ for 1 : 3, square to r̂ and turning with the orbit, so |ΔP| reaches 2|F_net|/ω, 2.500·10⁻³ of Σm|v| against the run's
2.482·10⁻³; 2V for a drift in the orbit's plane, whose orbit average is V·Gm₁m₂/(r²c), a steady push along the drift
(side by side a drag −2V, end on +4V), 5.06·10⁻³ over the run's three orbits against its largest 4.66·10⁻³ (the turning part
riding on it). Taken: the formula, checked against the run. Not taken as a result, kept as a reading: that the momentum
the pair loses must be held as writes in the space between, without a shared clock (classically it is the field's
momentum; R1316, R1317 bear on it; not ruled). The carried aim (L3's) on L2's two broken cases, three orbits: 1 : 3
1.25·10⁻⁵, 5.00·10⁻⁵, 2.00·10⁻⁴ at v/c = 0.005, 0.01, 0.02 (second order, against the late take's first order); the drift
1.18·10⁻⁷, 9.42·10⁻⁷, 7.53·10⁻⁶ (third order). The aim ahead removes L2's first-order breach as it removes L1's.

Post hoc 3 (4 Dec; a second Gemini note, checked, R863; no new run). The carried aim leaves each body misjudging its
partner by −½a_j·τ², radial (the centripetal pull), so each apparent distance is longer by ½a_j·τ² and each pull weaker.
With a_i = Gm_j/r² the two weakenings differ unless m₁ = m₂, a net radial force Gm₁m₂·|a₁ − a₂|·τ²/r³ turning with the orbit;
with r = 1, M = 1 and τ = r/c the largest |ΔP|/Σm|v| is ((m₂ − m₁)/M)·(v_rel/c)², 0.5·(0.005)² = 1.25·10⁻⁵ for 1 : 3,
against post hoc 2's 1.250·10⁻⁵. The ½ there is the mass difference, not a constant. For the drift (equal masses, the two
weakenings equal at second order) the run shows third order; the note's mechanism (the two delays differing by O(V/c)) is
plausible and not worked out here, and its match to (v/c)³ is in scale only. Not taken: that no direct body-to-body take
closes the momentum budget without a shared clock or a field. Only a linear carry was tested; classically a direct
interaction conserves momentum to first post-Newtonian order (the Darwin and Einstein–Infeld–Hoffmann Lagrangians, with
forces off the line between the bodies), and Wheeler–Feynman's direct action keeps it at every order with half-advanced
takes. A take that carries the acceleration too, or the EIH force, would test it; not planned.

A note after the run (4 Dec; a third Gemini note, checked, R863; nothing run). On A4, a reading kept, not tested: the
merged clocks' steps do not depend on where the bodies are, so each step is symplectic with its own shadow energy
(symplectic Euler: H + h·H₁ + …, first order, not leapfrog's h²), and on a schedule neither resonant with the orbit nor set
by the state the shifts between shadows average out instead of adding; a state-set step (shorter when the bodies are
closer) or a clock resonant with the orbit is the classical way to make a band drift. One √2 schedule over 100 orbits is
all A4 shows. On the direct-action counterexamples: Darwin's and EIH's forces are expansions at equal coordinate times
(radiation reaction takes energy at 2.5PN; linear momentum's recoil is 3.5PN, not 2.5PN as the note had it), and
Wheeler–Feynman needs advanced takes, so a strictly late take without a common time is the case run 3 touched, and only
with a velocity carry. On A3 with three bodies (the note's suggestion, not planned): pair clocks AB, BC, CA, each pair's
impulses equal and opposite on its own ticks, keep momentum and angular momentum exactly, but every impulse still needs
both bodies drifted to one moment, so the schedule is the pairs' and the time they drift in is still common.

### Run 4 predictions (4 Dec 2026, written before any code; Tom: "ok proceed", to the three-body energy-band run offered after run 3)

What is run, said plainly first: three bodies on the figure-eight (Chenciner and Montgomery 2000, Simó's values, G = m = 1,
period T₈ = 6.32591398), each pair with its own clock: AB ticks every h, BC every √2·h, CA every √3·h, started at 0, h/π
and h/e so that no two clocks ever tick together. At a pair's tick all three bodies are drifted to that moment, and the pair
alone takes an equal and opposite impulse, its pull now times the time since that pair's last tick (run 3's paired rule,
A3, carried to three). **The schedule is the pairs'; the time every body is drifted in is common.** So this tests whether
a cycle whose reads are kept by pairs on clocks that never meet keeps its laws and its energy band, not whether bodies can do
without a shared time (run 3 settled that they cannot, at first order).

- **T1 (the laws, algebra).** Momentum and angular momentum unchanged to rounding at every event over 100 periods:
  |ΔP|/Σm|v| and |ΔL|/Σm|x||v| (L₀ is 0 on the figure-eight) under 10⁻¹² at h = T₈/500, T₈/1000,
  T₈/2000. Each impulse is equal, opposite and along the line between the pair at one moment.
- **T2 (a band, not a drift).** The energy at each period's end (the first event past kT₈), fitted against k = 1 … 100:
  the slope within 3 of its standard errors of zero, and its size over 100 periods under a tenth of the band (the largest
  |E − E₀|/|E₀| over the run), at all three h.
- **T3 (first order).** The band halves with h: band(h)/band(h/2) in [1.6, 2.4] for both halvings (each pair's step is a
  kick of symplectic Euler, so the shadow energy is first order, as A4's).
- **T4 (the orbit kept).** After one period, each body's distance from a shared-tick leapfrog reference at h = T₈/64000,
  relative to the orbit's size, falls by a factor in [1.6, 2.4] per halving (first order), and the figure-eight survives
  100 periods at h = T₈/2000: the three bodies' largest distance from the origin stays under 1.5 (it starts 1.0).

Kill: any clause outside its bound. T1 is algebra and fails only by a slip; T2–T4 are numbers. Not predicted: the band's
size against the shared leapfrog's (reported, h² against h).

### Run 4 (`runs/rwc/rwc4.mjs`, outputs `runs/rwc/rwc4-run.txt`, `rwc4-out.json`), 4 Dec 2026: T1, T4 not killed; T2, T3 killed by the figure-eight breaking up at the two coarser steps

No two clocks ever ticked together (0 ties in 114,222, 228,444 and 456,890 events).

- **T1 not killed.** |ΔP|/Σm|v| at most 4.6·10⁻¹⁴, |ΔL|/Σm|x||v| at most 1.5·10⁻¹⁴, at all three steps, even where the
  orbit broke up: the laws are the pairing's, whatever the schedule.
- **T2 killed.** At h = T₈/500 and T₈/1000 the energy ran away (band 2.2·10³ and 2.95, slopes 13.6 and 7.1 standard errors
  from zero) and the bodies left the figure-eight (largest distance 22,938 and 46.8). At T₈/2000 it holds: band 4.55·10⁻³, the
  slope 0.8 standard errors from zero, 100 periods' drift 4.6·10⁻⁴, a tenth of the band.
- **T3 killed** (ratios 753 and 648), by the same breakup; not a test of first order there.
- **T4 not killed.** The one-period error against the fine leapfrog 0.0577, 0.0278, 0.0136 (ratios 2.08 and 2.04, first
  order); at T₈/2000 the largest distance 1.084 over 100 periods. The shared leapfrog's band, for comparison: 9.46·10⁻⁵,
  2.36·10⁻⁵, 5.90·10⁻⁶ (h²), 770 times smaller than the pair clocks' at T₈/2000.

Post hoc (`runs/rwc/rwc4-posthoc.mjs`, output `rwc4-posthoc.txt`; written after the run). The same rule with one shared tick
(symplectic Euler) holds the figure-eight at every step (band 2.83·10⁻³ at T₈/500, halving with h); three clocks at one
step h but offset (never together) hold it too, band five times the shared one's (1.39·10⁻² at T₈/500); the run's unequal
clocks with their mean step matched to h still break up at T₈/500 (band 12.6, distance 48.6) and hold from T₈/1000. So
what breaks the orbit is the clocks' unequal steps, not their never meeting and not first order alone: once fine enough
(T₈/2000 to T₈/4000, ratio 2.02) the band halves with h and does not drift, A4's result carried to three bodies. Why
unequal steps cost stability is not worked out here (a reading, not tested: the figure-eight needs its three pairs treated
alike, and a pair kicked less often takes longer impulses through the close passes).

Read plainly: pair clocks that never meet keep momentum and angular momentum exactly with three bodies, and keep a first-
order energy band once the steps are fine; but the time every impulse is taken in is common (each needs all bodies drifted to
its moment), and unequal clocks lose the orbit at steps a shared tick survives. Nothing here is new or bears on bodies doing
without a shared time; classical (multirate symplectic splitting).
