# HOV: the handover's guarantee, proved exactly

19 Dec 2026. Tom: "we're trying to find a geometric truth, something the math guarantees", then "yes, prove it exactly",
after `browse-cycle.html` showed the write by two routes (reportbase/wander#1413).

## The question

`browse-cycle.html` takes the write by two routes.

- **Route A** holds the stream in K equal-heat slots and lets the K − 1 beams of the tree tip at once.
- **Route B** reads at K = 2 log₂ K times, splitting the face at home each time. Between reads, the handover moves every
  kept place s to h(s) = ½(s − 1/s).

In floating point the two routes kept the same slot in 12,000 writes, and the moved middles stood within 3·10⁻¹⁵ of the
face's own middles. HOV asks whether this is guaranteed:

1. for every K = 2ⁿ;
2. for every paint;
3. exactly, from the page's own construction of the face (its root recursion), with no angle.

It also asks whether it fails for another face that keeps the exchange.

The question explores the read–write hypothesis (R1696): it is about how K is held and how the write is reached, not
about how any stream falls.

## The page's construction

The face's positive half, 0 to ∞, is K/2 slots.
- Edges and middles are E[m], m = 0 … K: E[0] = 0, E[K/2] = 1 (the corner), E[K] = ∞.
- They are built level by level. The heat-middle of (a, b) is mid(a, b) = (a·r_b + b·r_a)/(r_a + r_b), and of (a, ∞) it
  is a + r_a, where r = √(1 + t²).
- The negative half is the mirror, −E.
- Slot j of the two-sided face (0 at the left horizon, K − 1 at the right) is `slotSlopes(j)` in the page.

Tangent addition is s ⊕ t = (s + t)/(1 − st) on the projective line (∞ included: s ⊕ ∞ = −1/s, and 1 ⊕ 1 = ∞).

## Known beforehand

- **CBU.** CBU reads BIT run 1's slots bit by bit with B₂ = ½(s − 1/s), with no table, root or call (CBU plan, Part C,
  on LIGO and KiDS slopes). It also records that the Cauchy is the one law this map keeps: uniqueness over all densities
  is classical (Chin, Jung and Markowsky 2019, Lemma 6; Umeno 1998, the Cauchy ergodic under ½(x − 1/x); Aaronson 1978).
  It notes that both the Cauchy's and the chord's bisections are reciprocally closed on every interval.
- **BIT's B5.** The laid edges, with roots.
- **The DHV's account.** In the angle's chart this is classical. With s = tan θ, h(s) = tan(2θ − π/2), so the handover
  doubles the angle. Doubling carries the dyadic arcs onto dyadic arcs; that is the binary expansion of the angle, the
  doubling map's symbolic dynamics.
- **What HOV adds.** No number is new. HOV adds the guarantee proved in the read's own terms (tangent addition and the
  page's root recursion, with no angle, no trigonometric call and no π), stated as the page's two routes. Under R1598 it
  is a reproduction; the assembly is ours.

## The argument, written before the script

- **H1. The middle is half the sum.** The page's middle c = mid(a, b) satisfies c ⊕ c = a ⊕ b, and c lies between a and
  b. Likewise c = a + r_a satisfies c ⊕ c = a ⊕ ∞.
- **H2. The handover in the group.**
  - h(x) = (x ⊕ x) ⊕ ∞.
  - ⊕ is commutative and associative.
  - x ⊕ 0 = x, and ∞ ⊕ ∞ = 0.
- **H3. The lemma.** For a < b on one side of home, h(mid(a, b)) = mid(h(a), h(b)). Proof:
  - h(c) ⊕ h(c) = (c ⊕ c) ⊕ (c ⊕ c) ⊕ (∞ ⊕ ∞) = (a ⊕ b) ⊕ (a ⊕ b), and h(a) ⊕ h(b) = (a ⊕ a ⊕ ∞) ⊕ (b ⊕ b ⊕ ∞), the
    same, by H1 and H2.
  - The equation x ⊕ x = y has two roots, x and −1/x, and only one lies between h(a) and h(b).
  - h is strictly increasing on each side of home (h′ = ½(1 + 1/s²) > 0), so h(c) is the root between them.
- **H4. The theorem.** For K = 2ⁿ, n ≥ 2, and 0 ≤ m ≤ K:
  - h(E_K[m]) = E_{K/2}[m − K/2] when m ≥ K/2;
  - h(E_K[m]) = −E_{K/2}[K/2 − m] when m < K/2;
  - the negative half maps likewise.

  So the handover lays each half of the K face, edge onto edge and middle onto middle, over the whole face of K/2 slots.
  The proof is by induction on the levels of the recursion. The ends and the corner go first: h(0⁺) = −∞, h(1) = 0,
  h(∞) = ∞; and h(−∞) = −∞, h(−1) = 0, h(0⁻) = ∞. Then H3 applies at each level.

  **The consequence.** Paint anywhere in slot j of the K face stays, after each handover, inside the slot of the smaller
  face that the bits so far select. The log₂ K reads at K = 2 therefore spell j for every paint, so route B and route A
  keep the same slot whatever the stream.

## Predictions

- **P1.** Run as exact symbolic identities (sympy, with r_a² = 1 + a² and r_b² = 1 + b² imposed), H1's two equations,
  H2's identities and H3's step reduce to 0. The special cases with ∞ are checked one by one.
- **P2.** The page's recursion run in exact algebraic arithmetic for K = 4, 8, 16 and 32 gives h(E_K[m]) equal to H4's
  target for every m.
  - Each difference is shown to be zero as an algebraic number: its minimal polynomial is x.
  - E_{K/2} is built by its own recursion, not taken from E_K.
- **P3.** The same check in mpmath at 300 digits for K = 4 to 1024 gives a largest relative deviation of at most
  10⁻²⁸⁰. The page's own float64 recursion gives at most 10⁻¹³.
- **P4. Another face fails.** The chord's face keeps the exchange: equal shares of h = 1/(1 + s), so its edges are
  j/(K/2 − j) and all rational. It agrees with the Cauchy's at home, the corner and the horizon, so at K = 4 its edges
  map correctly. It breaks at the first inner edge:
  - **Edges.** At K = 8 the chord's edge 1/3 should go home after two handovers. h(1/3) = −4/3 and h(−4/3) = −7/24,
    exactly.
  - **Middles.** At K = 4 the chord's middle 1/3 goes to −4/3, not to the K = 2 face's middle −1.
  - **Paint anywhere in a slot.** Since the chord's edges are not carried onto edges, some paint inside a chord slot is
    read by route B as another slot. The first such paint lies between 1/3 and √2 − 1 at K = 8.
- **P5. Paint at the chord's middles only.** Route B's cuts are the Cauchy's edges (the preimages of home under h),
  whatever face is laid. So route A and route B agree on the chord's face exactly when every chord middle lies inside the
  Cauchy slot of its own index.
  - Near home, slot 1's chord middle, 3/(K − 3), falls below the Cauchy's first edge once K(π − 3) > 3π, at K ≈ 66.6.
  - **Predicted:** the routes agree on the chord's middles for K = 4 to 64 and first disagree at K = 128, at slot 1 and
    its mirrors.
  - Shown by interval arithmetic: a strict inequality between a rational and an algebraic number, its bounds certified.

## Kills

- **KHA.** Any identity of P1 does not reduce to 0, or the lemma's betweenness fails.
- **KHB.** Any exact difference of P2 is not zero, or P3's deviations exceed their bounds.
- **KHC.** The chord's numbers of P4 differ from −4/3 and −7/24, or the chord's edges are carried correctly at K = 8.
- **KHD.** P5's first disagreement is at another K or another slot.

KHA or KHB would mean the guarantee is not what the page shows. KHC or KHD would mean the counterexample is not where the
argument puts it. Every kill is recorded as it falls.

## Runs

### Run 1 (19 Dec 2026; Tom: "yes, prove it exactly")

The script is `runs/hov/hov.py` and its output `runs/hov/run1.txt`; sha256 in `runs/hov/run1-sha256.txt`. It used sympy
1.14.0, mpmath 1.3.0 and python-flint 0.9.0 and took 57 s. **P1 to P4 held. P5 was killed (KHD).**

**P1 held.** All 15 checks hold.
- H1: the page's middle satisfies mid ⊕ mid = a ⊕ b. The far middle a + r_a satisfies (a + r_a) ⊕ (a + r_a) = −1/a.
  Betweenness holds, with mid − a = r_a(b − a)/(r_a + r_b).
- H2: on pairs (p, q), including ∞ = (1, 0), ⊕ is commutative and associative, x ⊕ 0 = x, ∞ ⊕ ∞ = 0, and h is the pair
  (p² − q², 2pq).
- H3 holds in the group form. The run also checked the lemma directly, in the three cases the recursion meets:
  - inner: h(mid(a, b)) = mid(h(a), h(b));
  - far: h(a + r_a) = h(a) + r_{h(a)}, which equals a;
  - near: h(mid(0, b)) = h(b) − r_{h(b)}.

  The direct check uses r_{h(x)} = (x² + 1)/(2x), which is rational: the handover's image needs no new root. The direct
  form closes a step the plan's argument left open. The plan chose between the doubling's two roots x and −1/x by
  betweenness, without showing that only one lies between. The direct identities need no choice. h′(s) =
  (s² + 1)/(2s²) > 0.

**P2 held.** The page's recursion was run in exact arithmetic in Q[y]/(P), where P is the minimal polynomial of
2cos(π/2K). The K/2 face was built by its own recursion. Every handed-over edge and middle equals the K/2 face's
exactly:

| K | equal exactly |
| --- | --- |
| 4 | 2 of 2 |
| 8 | 6 of 6 |
| 16 | 14 of 14 |
| 32 | 30 of 30 |
| 64 | 62 of 62 (beyond the prediction) |
| 128 | 126 of 126 (beyond the prediction) |
| 256 | 254 of 254 (beyond the prediction, 53 s) |

Each square root was found from the closed-form hint sec(jθ) and then checked: its square equals 1 + t² exactly in the
ring, and its value at y₀ is positive in a certified 64 + 8K-bit ball. The hint is the double vantage's; the check uses
none of it.

**P3 held.** The largest relative deviation over K = 4 … 1024 was 6.5·10⁻³⁰¹ in mpmath at 300 digits and 8.6·10⁻¹⁶ in
float64 as the page computes it.

**P4 held.** On the chord's face, h(1/3) = −4/3 and h(−4/3) = −7/24, exactly. Its K = 8 edge 1/3 is not carried home.
Its K = 4 middle 1/3 goes to −4/3, not −1. At K = 8, paint at s = 2/5 lies in the chord's slot 5, and route B reads it
as slot 4.

**P5 killed (KHD).** Route B on the chord's middles reads every middle as its own slot at K = 4, 8 and 16. At K = 32 it
misreads 16 of the 32: slots 2–5 and 10–13, which are slots 2 to 5 from home on each side, and their mirrors from the
horizon, slots 18–21 and 26–29. The prediction was K = 128 at slot 1. The estimate looked only at slot 1, whose margin
at K = 32 is 3/29 = 0.1034 against the Cauchy's first edge, 0.0985. Slot 2's middle, 5/27 = 0.185, is already below
the Cauchy's second edge, 0.199. The kill stands as recorded. The counterexample itself stands, and comes earlier than
predicted: past K = 16, route B misreads the chord's middles, and from K = 128 on only 12 of the K are read as their own
slot. No new run was made.

**What run 1 shows.**
- On the Cauchy's face the two routes of `browse-cycle.html` keep the same slot for every K = 2ⁿ and every paint.
  - The general proof is P1's identities with the induction of H4.
  - The page's own recursion confirms it exactly for K up to 256.
- The proof uses tangent addition, the page's root recursion and the rational handover; no angle, trigonometric call or
  π enters it.
- On another face that keeps the exchange (the chord's), the routes part at the first inner edge.
- Under R1598 this is a reproduction: in the angle's chart it is the doubling map's binary digits. The assembly is ours:
  the guarantee stated in the read's own terms, as the page's two routes.
