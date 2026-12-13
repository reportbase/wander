# BTL run 2: K slots a cycle, closed into a loop

*Plan, predictions and kills written 13 December 2026, before any script of the test (Claude; Tom: "yes", to BTL run 2
with K = 4, 8 and 16 and run 1's two fixes). Run 1's plan, `plans/btl-plan.md`, stays as it is; this is a new run with
its own predictions (a fix is a new run). The predictions' own arithmetic is in `runs/btl2/predict.py`, output
`predict.txt`: the turn's weight alone, no data and no simulation. Nothing above the "Runs" line is edited after a run.*

## The question

BTL run 1 closed R1645's cycle with K = 2: one bit a cycle, the pivot stepped by one ratio. It tied the log-domain
filter at rest (1.013, 0.993 of its RMS at equal τ) and lost after every jump, slew-limited (491 cycles against 133 at
ten decades), because one bit cannot read how far off the hold is. KAL measured what K slots keep of a read: the Fisher
share sinc²(π/2K). This run asks what K buys in the loop: a reader of K Cauchy slots, its write one of K ratios from a
table fixed beforehand, its state still a count. Two tables, because the two costs pull apart:
- the **score table**, each slot's step the turn's score averaged over the slot, q_j = E[tanh Y | slot j]: the most
  efficient at rest, its steps bounded by 1;
- the **log table**, each slot's step the slot's mean log-ratio, q_j = E[Y | slot j]: a quantized log filter, its outer
  steps growing with K (3.32 at K = 16), so it reads more of how far off it is.

And run 1's two fixes, each with its own prediction: recovery times from the integrated mean drift (L7), and the
rational score's gain started at 2/(n + 10) (L4).

A reproduction under R1598, of known kinds: quantized stochastic approximation and the conditional-mean quantized score
(locally optimum quantization, Kassam 1977); the log table is a quantized log-domain filter.

## Known beforehand

- **Run 1.** On these data the turn's weight held to a few percent (FWD, ISO, BIT): the fixed-step wander within 2%, the
  equal-τ tie within 1.3%. Its after-the-run diagnostics (the approach integrals; the rational score at 2/(n + 10), 0.905
  and 0.849 of the log mean) were made on run 1's shuffle; this run uses a fresh one (below), so they are not reused.
- **The K-slot loop** (`predict.txt`; Y = ln s, density 1/(π cosh y), slots at the Cauchy edges y_j = ln tan(jπ/2K), equal
  shares 1/K at the target). With error e and gain γ, e ← e + γ·q(slot of Y − e). For small γ: drift slope b = −d/de
  E[q(Y − e)] at 0, step variance v = Σ P_j q_j², time constant τ = 1/(γb), steady variance γv/(2b) = v/(2b²τ). For the
  score table b = v = I_K, the Fisher information the K slots keep, and 2I_K = sinc²(π/2K) exactly (0.81057, 0.94964,
  0.98721, 0.99679 at K = 2, 4, 8, 16): KAL's share is the loop's efficiency. At K = 2 both tables are run 1's 1-bit loop.
- **At run 1's τ = 30.843** (the log filter's steady RMS 0.200, its recovery τ·ln(Δ/σ) to σ = 0.2: 75, 125, 146 cycles at
  1, 5, 10 decades), from `predict.txt`:

  | reader | steady RMS | over log filter | outer step a cycle | recovery 1, 5, 10 decades |
  | --- | --- | --- | --- | --- |
  | 1-bit (K = 2) | 0.2000 | 1.000 | 0.0509 | 87, 271, 497 |
  | score K = 4 | 0.1848 | 0.924 | 0.0615 | 82, 235, 422 |
  | score K = 8 | 0.1812 | 0.906 | 0.0640 | 82, 229, 409 |
  | score K = 16 | 0.1804 | 0.902 | 0.0646 | 82, 228, 406 |
  | log K = 4 | 0.1878 | 0.939 | 0.0661 | 80, 222, 397 |
  | log K = 8 | 0.1914 | 0.957 | 0.0863 | 77, 187, 320 |
  | log K = 16 | 0.1951 | 0.976 | 0.1080 | 76, 165, 272 |
  | rational score | 0.1801 | 0.900 | 0.0649 | 82, 227, 405 |
  | log filter | 0.2000 | 1 | unbounded | 75, 125, 146 |

  The recoveries integrate the mean drift from Δ to σ (run 1's diagnosed approach, now predicted). As K → ∞ the score
  table becomes the rational score and the log table the log filter; at finite K the log table's outer slot caps its
  step, so no K-slot reader recovers ten decades as fast as the log filter.
- **Costs.** The edges tan(jπ/2K) are laid from the corner by half-angle steps with no transcendental call (BIT's lay, a
  square root a step at layout only); the K multipliers exp(γq_j) are computed once, as run 1's α was. Per cycle: one
  division x/H and about log₂ K comparisons to find the slot, one multiplication: no transcendental call, no square root.
  The state is K/2 signed counts, one for each mirrored pair of steps (H = H₀·∏ m_j^(k_j)); the float hold is kept beside
  it by one multiplication a cycle, as run 1's.

## Design

Data: BIT run 1's slopes by its loaders (LIGO 2,080,768; KiDS 597,661; hashes as run 1), each shuffled by a fresh seeded
permutation, **seed 20261214** (run 1 used 20261213), so no diagnostic of run 1 is reused. Medians m as run 1.

- **Track 1, the L4 fix.** Blocks of n = 1000 as run 1 (V\* log-uniform over 10⁻⁵ … 10⁵, H₀ = V\*·m): the log mean (A2)
  and the rational score with gain η_n = 2/(n + 10), held rational as run 1's (A4′). Scored: RMS of e at n = 1000; the
  count of blocks with |e| > 0.3.
- **Track 2, the K-slot loop.** Run 1's schedule ([+1, −1, +5, −5, +10, −10] decades × 6, 3,000 cycles apart, 111,000
  cycles), all at τ = 30.843: the 1-bit loop; the score table at K = 4, 8, 16; the log table at K = 4, 8, 16; the
  rational score; the log filter. Scored as run 1: steady RMS over cycles 1,000–3,000 after each jump; median recovery to
  |e| < 0.2 over the 12 jumps of each size. LIGO in time order reported, no prediction.
- **Counts.** Transcendental calls and square roots a cycle, instrumented as run 1, for every K-slot reader.

## Predictions

On both streams, shuffled:

- **M1 (the L4 fix).** A4′ over A2 between 0.85 and 0.95 (0.900 predicted), and no block with |e| > 0.3 (the first step
  is at most 2/11 of a bounded score).
- **M2 (rest).** Every Track 2 reader's steady RMS within 10% of its value in the table.
- **M3 (efficiency rises with K).** The score table's steady RMS falls with K: K = 4 above K = 8 above K = 16, and K = 16
  within 3% of the rational score's measured RMS.
- **M4 (recovery, the L7 fix).** Every reader's median recovery within 20% of its value in the table, at 1, 5 and 10
  decades.
- **M5 (what the log table buys).** The log table's ten-decade recovery falls with K (1-bit above K = 4 above K = 8 above
  K = 16), and every K-slot reader's ten-decade recovery stays above the log filter's.
- **M6 (the counts).** Every K-slot reader: no transcendental call and no square root a cycle.

**Kill KB2** if M2 or M4 fails on either stream (the loop's theory at finite K). M1, M3, M5 and M6 are each killed alone
if outside their bands, and recorded so.

## What it would show

If KB2 stands: the closed loop's behaviour at every K is the turn's weight's, rest and recovery both. The score table
turns KAL's Fisher share into the loop's efficiency, from the 1-bit tie (0.81) toward the rational score (0.997 at
K = 16), with recovery hardly changed; the log table spends K on reading how far off the hold is, cutting the ten-decade
recovery from 497 to about 272 cycles at K = 16 while staying within 3% of the log filter at rest, and still slower than
the filter, which reads the error unbounded. So K is spent either on efficiency or on slew, and a finite read does not
reach the unbounded filter's recovery: the DHV's route stays faster after a jump (R1627's one number, BTL), now at every
K measured. A reproduction; nothing new claimed.

## Runs

- **Run 1** (13 Dec 2026, Tom: "run btl2"; `runs/btl2/btl2.py`, output `runs/btl2/run1.txt`). Kill KB2 **not killed**;
  M1–M6 all hold on both streams.
  - M1: A4′/A2 0.899 (LIGO), 0.879 (KiDS); no block with |e| > 0.3 (worst 0.180, 0.124). Run 1's L4 fault was the
    first step at η = 2, as diagnosed.
  - M2: every steady RMS within 3.5% of the table (0.997 to 1.012 LIGO, 1.017 to 1.035 KiDS).
  - M3: score table 0.1850 > 0.1828 > 0.1815 (LIGO), 0.1878 > 0.1848 > 0.1841 (KiDS); K = 16 over the rational score
    0.999, 1.000.
  - M4: every recovery within 20%. At 5 and 10 decades within 4–16% (LIGO's log filter at ten decades 0.867, KiDS's at
    five 0.836); at one decade every reader came early, 0.81–0.97 of the table (KiDS's score K = 8 at 0.806, the
    nearest the band's edge). The integrated mean drift is a mean path; the first hit of |e| < 0.2 comes earlier when the
    remaining distance is a few σ, since the wander reaches the band before the mean does.
  - M5: the log table's ten-decade recovery 478 > 383 > 310 > 259 (LIGO), 478 > 390 > 324 > 269 (KiDS); the log filter
    127, 151.
  - M6: no transcendental call and no square root a cycle for every K-slot reader; the four lays 6 square roots in all
    and no call, edges off tan(jπ/2K) by at most 2·10⁻¹⁴. The K/2 counts give the hold to 4·10⁻¹² in ln.
  - LIGO in time order (no prediction): steady RMS 4–6% above the table for every reader alike (the stream's slow drift),
    recoveries within 14%.
