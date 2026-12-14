# BTL run 5: K in the read and memory in the write, matched

*Plan, predictions and kills written 14 December 2026, before any script touches data (Claude; Tom: "the unit rule was
written long before read-write cycle hypotheissi.", then "yes" to this run). Runs 1 to 4 (`plans/btl-plan.md` to
`plans/btl4-plan.md`) stay as they are. The calibration is `runs/btl5/predict.py`, output `predict.txt`: the turn's weight
alone (s = tan(πU/2), U uniform), no data. Nothing above the "Runs" line is edited after a run.*

## The question

Run 4 matched run 3's gearshift and the log filter on the write's memory, giving each the same gear, and found the geared
filter settling faster and overshooting a fifth to a tenth as far. The match followed *The Unit Rule*'s races, which priced
rules by their bill. Those races were written before the read–write cycle, and the cycle splits each step in two: the read,
one act, whose capacity is K (R1628: say where a read's K goes and what each allocation wins or costs), and the write, which
moves the pivot and keeps the record. By that split run 4 was not matched. Both had a gear in the write. In the read, the
gearshift had one bit (K = 2) and the filter a float and its logarithm, so it saw how far off it was and could scale the
gear's steps to the error.

This run matches both halves. The **geared slot reader** reads one of K slots a cycle, at the Cauchy's edges tan(jπ/2K)
(BIT's lay, no transcendental call), and moves the pivot by the slot's mean log-ratio Q_j times a geared gain:

  ln H ← ln H + min(γ₀·2^g, 1)·Q_j,

the gear g moved by run 3's non-overlapping m-match trigger on the side of the corner the slot lies. It is run 4's geared
filter with its read cut to K slots: the filter's residual ln x − L replaced by its slot's mean. The steps
exp(min(γ₀·2^g, 1)·Q_j) are laid once ((G + 1)·K of them), so a cycle is one division, a bisection among K − 1 edges and one
multiplication. γ₀ is tuned to steady RMS 0.200 at each K. m = 4, cap G = 8, K = 2, 4, 16 and 128. At K = 128 the read
holds 7 bits a cycle and the write the same gear as the geared filter's.

## Known beforehand

- **Runs 1 to 4** on BIT's LIGO and KiDS slopes. Run 2's log tables held their predicted recoveries within 20%. Run 4's
  geared filter (m = 4, γ₀ = 0.026005) crossed ten decades in 19 cycles on LIGO and 39 on KiDS, settled in 17 and 16.5,
  and overshot 0.63 and 0.57 in ln. Run 3's gearshift (m = 4) overshot 1.09 to 2.27 across runs and orders, a wide spread.
- **The slots' means.** Q_j = E[ln s | slot j] under the turn's weight (density 1/(π cosh y) in y = ln s). The outermost
  slot's mean is ln(2K/π) + 1 to four digits at K = 16 and 128 (3.3199, 5.4004), so the largest step the read can ask for
  grows as ln K, as run 2 found.
- **The calibration** (`predict.txt`; 20 synthetic replicates of run 1's schedule; seed 20261218). γ₀ = 0.031180,
  0.030199, 0.027161 and 0.026161 at K = 2, 4, 16, 128.

  | reader | steady RMS | 99th pct of \|e\| | first hit: 1, 5, 10 decades | settle: 1, 5, 10 | peak overshoot: 1, 5, 10 |
  | --- | --- | --- | --- | --- | --- |
  | gearshift m = 4 (run 3) | 0.2001 | 0.529 | 55, 27, 29 | 26, 28, 33 | 0.53, 1.37, 3.05 ± 1.59 |
  | log filter | 0.2018 | 0.525 | 70, 115, 138 | 32, 80, 102 | 0.51, 0.51, 0.52 |
  | geared filter m = 4 (run 4) | 0.2005 | 0.531 | 50, 30, 29 | 21, 19, 19 | 0.52, 0.60, 0.61 ± 0.08 |
  | geared slots K = 2 | 0.2001 | 0.528 | 55, 27, 38 | 27, 27, 38 | 0.52, 0.83, 1.12 ± 0.17 |
  | geared slots K = 4 | 0.2009 | 0.533 | 47, 28, 35 | 20, 22, 31 | 0.53, 0.94, 1.25 ± 0.23 |
  | geared slots K = 16 | 0.2005 | 0.530 | 49, 27, 30 | 19, 21, 25 | 0.52, 0.85, 0.85 ± 0.24 |
  | geared slots K = 128 | 0.2004 | 0.531 | 50, 28, 27 | 20, 19, 22 | 0.52, 0.62, 0.82 ± 0.17 |

  So on the turn's weight, with the same gear in the write and 7 bits in the read, the slot reader crosses five and ten
  decades as the geared filter does (first hit 0.93 and 0.94 of it, settle 1.01 and 1.15) and overshoots 0.82 against
  0.61, with no transcendental call a cycle. Even one bit with this gear (K = 2) overshoots 1.12 against the gearshift's
  3.05: most of the gearshift's overshoot is its step's cap (256 δ₀, about 9.3 in ln, against a gain capped at 1 times
  Q = 1.17), not its one bit. K then buys the settle down (38 to 22 cycles at ten decades) and the overshoot (1.12 to 0.82).
- **Draw's labs** (R342): searched in run 3's plan; nothing there answers this.

## Design

Data: BIT run 1's slopes by its loaders (LIGO 2,080,768; KiDS 597,661; hashes as run 1), each shuffled by a fresh seeded
permutation, **seed 20261218**; medians m as run 1. Run 1's schedule ([+1, −1, +5, −5, +10, −10] decades × 6, 3,000 cycles
apart, 111,000 cycles), V\* known to the run and never to a reader. Readers, all as frozen here: the geared slot readers at
K = 2, 4, 16, 128 (m = 4; γ₀ as above); the gearshift m = 4 (δ₀ = 0.03636); the log filter (τ = 30.843); the geared filter
m = 4 (γ₀ = 0.026005). Scored as runs 3 and 4. Counts: transcendental calls and square roots inside each geared slot
reader's run of 20,000 cycles, its steps laid before the count begins. LIGO in time order reported, no prediction.

## Predictions

On both streams, shuffled:

- **Q1 (rest).** Each geared slot reader's steady RMS within 10% of 0.200.
- **Q2 (matched, the gap closes).** Geared slots K = 128 against the geared filter: median first hit and median settle at
  five and ten decades each between 0.67 and 1.5 times the filter's (calibration 0.93 to 1.15), and its median peak
  overshoot at ten decades no more than 0.6 in ln above the filter's (calibration 0.21 above).
- **Q3 (the cap, not the bit).** Geared slots K = 2's median peak overshoot at ten decades below 1.6 in ln (calibration
  1.12).
- **Q4 (what K buys).** At ten decades, geared slots K = 128's median settle below 0.8 of K = 2's (calibration 0.58) and
  its median peak overshoot below K = 2's (0.82 against 1.12).
- **Q5 (tails).** Each geared slot reader's 99th percentile of |e| within 10% of the log filter's.
- **Q6 (the counts).** No transcendental call and no square root inside a geared slot reader's counted run.

**Kill KB5** if Q2 fails on either stream (with K and memory matched, the slot reader recovering as the geared filter
does). Q1, Q3, Q4, Q5 and Q6 are each killed alone if outside their bands, and recorded so.

## What it would show

If KB5 stands: run 4's difference was the read's capacity and the step's cap, not the route. With the same gear in the
write and 7 bits in the read, the SHV's slot reader recovers from ten decades as the DHV's geared filter does, with no
transcendental call a cycle. Recovery after a jump goes to memory in the write and capacity in the read, on either
route, and R1627 would carry no number favouring the DHV there. What remains is cost: the filter's float and logarithm
against 7 bits, a bisection and a multiplication. A reproduction of adaptive gain on a quantized read (Kesten 1958;
adaptive delta modulation); nothing new claimed.

If KB5 is killed: the filter's float read holds something 128 Cauchy slots do not, and run 4's reading stands.

## Runs

- **Run 1** (14 Dec 2026, Tom: "run btl 5"; `runs/btl5/btl5.py`, output `runs/btl5/run1.txt`). Kill KB5 **killed**, by Q2
  on KiDS: two of its five checks there. Q2 holds on LIGO. Q1, Q3, Q5 and Q6 hold on both streams; Q4 killed on KiDS.
  - Q1: steady RMS 0.989 to 1.027 of 0.200.
  - Q2, LIGO: geared slots K = 128 against the geared filter, first hit at five and ten decades 1.09 and 1.35 of it,
    settle 1.10 and 1.24; overshoot at ten decades 0.67 against 0.61. Holds. KiDS: first hit 0.57 and 1.17, settle 1.03
    and 1.28; overshoot 1.27 against 0.67. Killed twice: the five-decade first hit faster than the band (21.5 cycles
    against the geared filter's 38, its unsteady cell again, as in run 4) and the overshoot 0.601 above, the band 0.6. The
    twelve ten-decade overshoots behind those medians run 0.42 to 2.92 (K = 128) and 0.42 to 2.84 (the geared filter): the
    median of twelve resolves no difference of that size.
  - Q3: K = 2's overshoot at ten decades 1.29 (LIGO) and 0.88 (KiDS), against the gearshift's 1.21 and 2.97.
  - Q4: K = 128's settle at ten decades 0.56 and 0.61 of K = 2's on both; its overshoot below K = 2's on LIGO (0.67 against
    1.29), above on KiDS (1.27 against 0.88). Killed on KiDS.
  - Q5: 99th percentile 0.960 to 1.015 of the filter's.
  - Q6: no transcendental call and no square root in 20,000 cycles of any geared slot reader, its steps laid before.
  - LIGO in time order (no prediction): K = 128 ten decades 27.5 cycles, settle 21, overshoot 0.65; the geared filter 26.5,
    22, 0.64.
  - The reading, beside the kill: matched in the read and the write, the slot reader recovered at the geared filter's pace
    on both streams (settle 1.03 to 1.28 of it, first hit 0.57 to 1.35) with 7 bits and no transcendental call a cycle,
    and as far past the target on LIGO, shuffled and in time order (0.67 against 0.61; 0.65 against 0.64). On KiDS its
    median overshoot was 1.27 against 0.67, inside a per-jump spread of 0.4 to 2.9 for both. Run 4's gap in settle closed
    to within 28%; its gap in overshoot closed on LIGO and was not resolved on KiDS.
