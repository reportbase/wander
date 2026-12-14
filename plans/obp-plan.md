# OBP: the read–write cycle, one bit a pass

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "write the RWC plan",
after essay 42, which left three things to it: one bit a pass, the rivals' lean, and where Landauer's cost falls). No
probe of any number below was made; what was known beforehand is declared. Nothing above the "Runs" line is edited
after a run.*

*Renamed 14 December 2026, after run 1: this plan was written and run as "RWC", a handle already taken by the 29 November
plan "gravity as a read–write cycle" (`plans/rwc-plan.md`, runs in `runs/rwc/`), whose plan file it had overwritten.
That plan is restored and this one moved here under OBP (one bit a pass). Tom's words quoted above keep "RWC". No
prediction or kill changed; the run was repeated under the new name with the same output.*

## The question

Essay 42 and R1643–R1649 describe one read–write cycle. The read holds the pair {0, 1} and its relation space whole,
the Cauchy heat over it, the corner its median, nothing kept. The write keeps one end, and the read's corner becomes the
next read's other end. On slopes the handover is the doubling, in two branches split at the corner (the tie named, s = 1
goes up, CBU run 3):

- bit 0 (s < 1): T(s) = 2s/(1 − s²), which keeps home and sends the corner to the horizon;
- bit 1 (s ≥ 1): T(s) = ½(s − 1/s), which keeps the horizon and sends the corner home.

CNS showed the cycle runs back exactly with the kept bits. CBU showed the half-Cauchy is the one law the doubling keeps.
Three things the essay said were still to be shown:

- **L, one bit a pass.** The cycle's stretching rate, the Lyapunov exponent, is ln 2 a pass under the Cauchy, so
  each pass makes one bit (the Kolmogorov–Sinai entropy of the shift, Shaw's rate).
- **V, the rivals lean, and the cycle drives them to the Cauchy.** Under another law on the ratio, the bits the
  cycle leaves are not fair, by a measurable amount. Because the doubling is exact, each pass moves any law towards the
  Cauchy.
- **E, what the cycle forgets.** Without the record the doubling is two-to-one. The information lost in one pass,
  H(b₁ | T(s)), is the most that letting the bit go can cost, in Landauer's units. Under the Cauchy it should be exactly
  one bit.

## What was worked out before the plan (derivations, not probes)

These were found while writing. They are exact algebra, to be checked in the run (L1, E1).

- **The coboundary.** On both branches, T′(s) = 2(1 + T(s)²)/(1 + s²).
  - Bit 0: T′ = 2(1 + s²)/(1 − s²)², and 1 + T² = ((1 + s²)/(1 − s²))².
  - Bit 1: T′ = (1 + s²)/(2s²), and 1 + T² = ((1 + s²)/(2s))².

  This is the derivative of the doubled turn divided by the heat. It holds without π, a root or a call. So along any
  orbit the stretching telescopes:

  (1/n) Σₖ ln T′(Tᵏs) = ln 2 + [ln(1 + (Tⁿs)²) − ln(1 + s²)]/n.

  For any law ν with E_ν ln(1 + s²) finite:

  E_ν ln T′ = ln 2 + E_{T#ν} ln(1 + s²) − E_ν ln(1 + s²).

  Under the Cauchy the last two terms are equal (invariance, each 2 ln 2), so the mean stretch is ln 2 exactly. That
  the exponent of a map conjugate to the angle doubling is ln 2 is classical. Its rational coboundary on slopes was
  not found stated, though it is a short derivation.
- **The pass halves the heat evenly.** A point y has two preimages under T, a₀ < 1 and a₁ ≥ 1. With the heat
  h(s) = 1/(1 + s²), each preimage's weight is h(a)/T′(a) = ½ h(y), exactly, by the same squares. So under the Cauchy
  the bit is fair given where the pass lands: H(b₁ | T(s)) = 1 bit. This is CBU's invariance, read as the forgetting.
- **The forgetting equals the drop in lean.** The pair (b₁, T(s)) determines s and is determined by it. Under the
  Cauchy, μ, the pair splits as a fair bit times μ. So for any law ν:

  KL(ν‖μ) = KL(T#ν‖μ) + ln 2 · (1 − H(b₁ | T(s)))

  and therefore

  H(b₁ | T(s)) = 1 − [KL(ν‖μ) − KL(T#ν‖μ)]/ln 2 bits.

  What one pass forgets falls short of a bit by exactly how much nearer the Cauchy the pass brings the law. This is
  the chain rule of relative entropy, a classical identity applied to the cycle.
- **The depth-m lean.** Lay the 2ᵐ slots of m bits (the Cauchy slots, edges the preimages of the corner). Then
  D_m = m − H_m, with H_m the entropy of the m-bit word under ν, is the relative entropy of ν's slot masses to the
  equal ones. It is non-decreasing in m and tends to KL(ν‖μ)/ln 2 (refinement; data processing). Under the Cauchy
  D_m = 0 at every m. The Tⁿ-pushed law's depth-m masses are ν's depth-(n + m) masses grouped by their last m digits
  (the shift), so V2 needs no transfer operator.

**Known beforehand.**
- From BIT run 1: LIGO's and KiDS's slots are within 3·10⁻⁵ to 2.6·10⁻⁴ bits of log₂ K for K = 2 to 64.
- From CBU run 1: the 553 exact KiDS ties at s = 1.
- From CNS: reversal with the kept bits.
- Draw's labs (R342): nothing on Lyapunov exponents, Boole's map, Landauer or relative entropy (searched 14 Dec 2026).

## The laws

The Cauchy, μ, has density (2/π)/(1 + s²) on s ≥ 0. Its π is the declared total, a writer's normalisation; the heat is
1/(1 + s²).

Three rivals. Each is symmetric under the exchange s ↔ 1/s, so the first bit is fair under all of them:

- **Bayes–Laplace**: the share s/(1 + s) uniform; density 1/(1 + s)², CDF s/(1 + s).
- **Jeffreys**: the share Beta(½, ½); density 1/(π√s(1 + s)), CDF (2/π) arctan √s. Singular at home and the horizon,
  which are the doubling's fixed points.
- **Log-normal**: ln s normal with mean 0, its σ matched to the Cauchy's quartiles: σ = asinh(1)/Φ⁻¹(¾) = 1.30673…
  (the half-Cauchy's quartiles are √2 ∓ 1). This is the Gaussian in log-odds; the Cauchy in log-odds is the hyperbolic
  secant (R1643).

## Data

LIGO and KiDS as in BIT run 1, using `runs/bit/bit.py`'s loaders, checked against its sha256s:
- LIGO: |L/H|, whitened and IQR-scaled.
- KiDS G9: |e₂/e₁|.

The cache is outside the repository, re-fetched if absent, and not committed.

## Part L: one bit a pass

- **L1.**
  - SymPy: T′(s) = 2(1 + T(s)²)/(1 + s²) on each branch, identically.
  - mpmath at 40 digits: ∫₀^∞ ln(1 + s²) dμ = 2 ln 2 and ∫₀^∞ ln T′(s) dμ = ln 2, the latter split at the corner, each
    to 10⁻³⁵.
  - On 10⁴ seeded rational slopes (numerators and denominators to 10⁶), three passes each, exactly in fractions: the
    product of the three T′ equals 8(1 + (T³s)²)/(1 + s²).
- **L2.** Along 10³ orbits of length n = 10⁴, built from fair seeded bit words by the write (each orbit point is the
  slope whose next 60 digits are the word's, written back from the corner with CNS's undo, in float64): the time mean
  of ln T′ equals the telescoped form ln 2 + [ln(1 + (Tⁿs)²) − ln(1 + s²)]/n to 10⁻⁹. Over all orbits it lies within
  4σ/√(10⁷) of ln 2, with σ the measured spread of ln T′. This is Birkhoff's theorem reproduced; the telescoping is the
  check.
- **L3, the data.** On LIGO and KiDS, ties included (s = 1 takes bit 1, where T′ = 1):
  - the sample mean of ln T′(s) equals ln 2 + mean ln(1 + T(s)²) − mean ln(1 + s²) to 10⁻¹⁰ relative;
  - the sample mean lies within 0.01 nats of ln 2, i.e. the data's stretch is 1 bit a pass within 1.5%.
- **L4, the rivals.**
  - For Bayes–Laplace and the log-normal, from 10⁶ seeded draws each pushed n passes in float64: |mean ln T′(Tⁿs) − ln 2|
    is within 4σ/√(10⁶) for every n from 6 to 10. The stretch reaches one bit a pass whatever the law; the law changes
    only the first passes.
  - For n = 0, the deviation equals the change in mean ln(1 + s²) across the pass, to 10⁻¹⁰ (the coboundary).
  - Jeffreys is left out of L4's bound: its singularities sit at the fixed points and fade only as 2^(−n/2). V2
    covers it.
- **Kill KRL:** any of L1 to L4 fails.

## Part V: the rivals lean, and the cycle drives them to the Cauchy

Slot masses come from the CDFs at the Cauchy slot edges. The edges come from the undo recursion from the corner,
π-free, and are cross-checked against tan(jπ/2^(m+1)) (a writer's check) to 10⁻¹² in float64 and 10⁻³⁰ in mpmath.

- **V1, the lean.** For each law, m = 1 to 16:
  - The Cauchy gives D_m = 0 to 10⁻²⁵ bits (mpmath) at every m.
  - Each rival gives D₁ = 0 (the exchange), and D_m strictly increasing for m = 2 to 16.
  - KL(ν‖μ)/ln 2 is computed by direct quadrature (mpmath, tanh-sinh, split at the corner, 30 digits). D₁₆ lies within
    1% of it for Bayes–Laplace and the log-normal, and within 5% for Jeffreys, whose singular end slots converge as
    2^(−m/2).
  - The three totals are reported, not predicted.
- **V2, the drive.** For each rival, D₁₀(Tⁿ#ν), the depth-10 lean after n passes (from ν's depth-(n + 10) masses,
  float64, n = 0 to 12), is:
  - strictly decreasing in n;
  - below 10⁻⁶ bits by n = 6 for Bayes–Laplace and the log-normal;
  - for Jeffreys, at n = 10 at most a tenth of its n = 0 value.

  The cycle forgets its input law; only the Cauchy has nothing to forget.
- **Kill KRV:** any of V1 or V2 fails.

## Part E: what one pass forgets

- **E1.** SymPy: h(a₀)/T′(a₀) = h(a₁)/T′(a₁) = ½ h(y) identically, with a₀ = (√(1 + y²) − 1)/y and a₁ = y + √(1 + y²).
  So H(b₁ | T(s)) = 1 bit under the Cauchy exactly.
- **E2.** For each rival, two routes to H(b₁ | T(s)):
  - computed directly, by quadrature over y of the binary entropy of the two preimages' weights;
  - computed through the identity, 1 − [KL(ν‖μ) − KL(T#ν‖μ)]/ln 2, the KL by quadrature.

  The two agree to 10⁻²⁰ (mpmath). Each rival's H falls below 1 − 10⁻³ bits: the next state carries part of the bit,
  so the pass forgets less than a bit.
- **E3, the data.** H(b₁ | digits 2 to m + 1) = H_{m+1} − H_m(T#), from the word counts at m = 6:
  - For LIGO, and for KiDS with its 553 ties at s = 1 set aside (named in CBU run 1), it is at least 1 − 10⁻³ bits.
  - KiDS with the ties is reported, not predicted.
- **Kill KRE:** any of E1 to E3 fails.

## Keep the case

- Every s here is a unit relation's ratio, no breadth.
- Logarithms, entropies and relative entropies are a writer's measures of the cycle, not operations of the read (R1644:
  the read's operations stay rational). The coboundary and the even halving are the rational facts underneath.
- kT ln 2 is an amount (a temperature in kelvin, Boltzmann's constant). Nothing here is measured in joules.
- E's bridge to Landauer is a reading, named as one: the most that letting a bit go in a pass can cost is
  kT ln 2 · H(b₁ | T(s)), which is one full kT ln 2 only when the law is the Cauchy. The information identity is what E
  tests; no thermodynamics is tested.

## What it would and would not show

It would show the cycle's bookkeeping in one place:
- the stretch a pass is ln 2, by a rational coboundary on slopes (L);
- any other law leans by exactly its relative entropy to the Cauchy, and the cycle spends that lean pass by pass until
  none is left (V);
- what a pass forgets is a whole bit only under the Cauchy, and otherwise falls short by exactly the lean the pass
  removes (E).

Under the Cauchy every pass is already one fair bit, nothing to forget but the bit itself. Under any other law the
first passes are spent arriving at the Cauchy.

It would not show:
- that the cycle forces the Cauchy: the weight stays a premise (R1645). The drive (V2) says the cycle carries any law
  towards it, which moves the premise again (R1649), not removes it;
- anything new in the mathematics: the exponent, Birkhoff, exactness, the chain rule of relative entropy and Landauer
  are classical, and the coboundary on slopes is a short derivation. What is the series' own is reading them as the
  read–write cycle's (R1650), new only as far as searched (essay 42's search);
- anything about time or heat in the world: the arrow here is the record's (the bits kept or let go), and E's cost is
  a reading.

## Runs

### Run 1 (14 December 2026; Tom: "run rwc"; `python3 runs/obp/obp.py`, output `runs/obp/run1.txt`): KRL, KRV and KRE not killed

Forty seconds. Every prediction held.

- **L1: held.** SymPy closes the coboundary on both branches to 0. Under the Cauchy, ∫ ln(1 + s²) dμ = 2 ln 2 (to the
  working precision) and ∫ ln T′ dμ = 0.92970 below the corner + (−0.23655) above = ln 2, off by 1.3·10⁻⁵¹. On 10⁴
  rational slopes, three passes in fractions: the product of T′ equals 8(1 + (T³s)²)/(1 + s²) on every one.
- **L2: held.** 10³ orbits of 10⁴ passes from fair words: each orbit's time mean of ln T′ matches the telescoped form
  to 8.5·10⁻¹⁴. Over all 10⁷ points the mean is ln 2 + 2.7·10⁻⁶ (σ 1.647; the bound 2.1·10⁻³). The orbit means lie
  between 0.69219 and 0.69440.
- **L3: held.** LIGO, 2,080,768 slopes, no ties: mean ln T′ = 0.691557, 0.00159 nats under ln 2 (−0.229%). KiDS,
  597,661 slopes, 553 at s = 1: 0.693256, 0.00011 over (+0.016%). The coboundary form matches each to 3·10⁻¹⁶
  relative.
- **L4: held.** At n = 0 the deviation equals the change in mean ln(1 + s²) to 10⁻¹⁶ (Bayes–Laplace −0.1202,
  log-normal −0.0081). Bayes–Laplace's deviation falls −0.047, −0.013, −0.0025 over passes 1 to 3. The log-normal's
  first rises (+0.056 at n = 1), then falls to +0.0045 by n = 4. From n = 6 to 10 both lie within the bound
  (about 0.0066), the largest 0.0037. Past n ≈ 4 the Monte Carlo cannot resolve the remaining drift.
- **V1: held.** The edges from the undo recursion match tan(jπ/2¹⁷) to 1.8·10⁻³⁷ (mpmath) and 6.9·10⁻¹⁶ (float64).
  The Cauchy's D_m is at most 8·10⁻⁴² bits for m = 1 to 16. The rivals' D₁ is 0. Each rival's D_m rises strictly
  from m = 2 to 16, to D₁₆ against KL(ν‖μ)/ln 2:

  | Rival | D₁₆ | KL/ln 2 | D₁₆ short by |
  | --- | --- | --- | --- |
  | Bayes–Laplace | 0.0322861 | 0.0322861 | 1.4·10⁻⁷ % |
  | Jeffreys | 0.540318 | 0.543107 | 0.51% |
  | log-normal | 0.0408508 | 0.0408508 | 8·10⁻⁶ % |

  Each KL splits exactly in half at the corner (the exchange). The log-normal's D₂ is 9·10⁻⁸², zero by construction:
  its quartiles were matched to the Cauchy's, and the quartiles are the depth-2 edges. So its lean starts at m = 3. The
  check took "strictly increasing for m = 2 to 16" as D₂ < D₃ < … < D₁₆. Read as also requiring D₁ < D₂, the
  log-normal would fail that one step, by construction.
- **V2: held.** D₁₀ after n passes, n = 0 to 12, strictly decreasing for all three:
  - Bayes–Laplace: 3.2·10⁻², 4.0·10⁻³, 3.3·10⁻⁴, …, 3.5·10⁻¹⁶. After the first pass each pass divides it by about 16
    (the density's Fourier coefficients falling as 1/k², squared). D(6) = 5.8·10⁻⁹.
  - Log-normal: faster than any power, with a shoulder at n = 7–8. D(6) = 1.3·10⁻⁸. Its last values (8·10⁻¹⁹,
    2·10⁻²²) are near the float64 floor of this method (about 10⁻²³) and are trusted for their order only.
  - Jeffreys: about half a pass (0.52 to 0.0003). D(10)/D(0) = 0.0023. A halving a pass is what the singular part, fading as
    2^(−n/2), gives when squared.
- **E1: held.** With y = (t − 1/t)/2, the preimages are a₀ = (t − 1)/(t + 1) and a₁ = t, and both weights minus h(y)/2
  close to 0. The plan's root forms agree at 200 random y to 3·10⁻⁴¹.
- **E2: held.** H(b₁ | T(s)), directly against through the identity:

  | Rival | H directly (bits) | identity diff | KL before → after (nats) |
  | --- | --- | --- | --- |
  | Bayes–Laplace | 0.97168665 | 0 at 25 digits | 0.02238 → 0.00275 |
  | Jeffreys | 0.76441348 | 2·10⁻²¹ (its pushed total 1 − 7·10⁻²³, the quadrature at the singularities) | 0.37645 → 0.21316 |
  | log-normal | 0.97727910 | 0 at 25 digits | 0.02832 → 0.01257 |

  Each falls short of a bit by 0.028, 0.236 and 0.023.
- **E3: held.** H(b₁ | digits 2 to 7):
  - LIGO: 0.999974 bits (short by 2.6·10⁻⁵);
  - KiDS without its 553 ties: 0.999886 (short by 1.1·10⁻⁴);
  - KiDS with the ties (reported, not predicted): 0.999865.

  The plug-in bias at these N, 64/(2N ln 2), is 2·10⁻⁵ (LIGO) and 8·10⁻⁵ (KiDS), most of each shortfall.

**What it shows.**
- The cycle's bookkeeping closes. The stretch is ln 2 a pass by a rational identity on slopes, on any orbit and on
  both datasets within a quarter of a percent.
- A rival law's lean is its relative entropy to the Cauchy. Each pass spends it, and what a pass forgets is short of a
  bit by exactly the lean that pass spends.
- The data forget a whole bit a pass to within the estimator's bias.

Every identity is classical (the exponent of the angle doubling, Birkhoff, the chain rule of relative entropy). The
coboundary on slopes and the reading are the series'. The weight stays a premise (R1645). The drive, any law carried to
the Cauchy, moves it again (R1649). Landauer's kT ln 2 stays a reading.
