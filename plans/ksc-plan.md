# KSC: the K-slot cycle on Thomas's step

*Plan, predictions and kills written 19 December 2026, before any script (Claude; Tom, offered "plan the K-slot Thomas
cycle": "yes, plan the K-slot Thomas cycle"). The code was checked free first (no `plans/ksc-plan.md`, no `runs/ksc/`, no
KSC in SPN; KTC was taken). Nothing below has been computed by a script; the predictions follow from THP's identities by
arithmetic stated here, and the run checks them by doing the cycle step by step.*

## The question

THP run 1 kept Thomas's leftover through a cycle of 1,000 steps in two ways. Fractions kept it exactly and paid 12.55
bits a step without bound; floats kept a fixed size and drifted about 10⁻¹⁷ rad a step. The cycle's own way is neither:
each act leaves a write that keeps one of K slots, log₂ K bits, and the next act is laid on the slot kept (R1653, R1664).
KSC asks what that keeps and what it loses, on a play whose step is known exactly, against the exact record, the floats,
and the record of writes counted (R1607, R1667: a count is the third way to the whole).

Under R1696 this puts the cycle through the read's machinery and measures what is kept, lost and paid. The play is the
boost (not a relation space, R1692); the frame's turn is a turn, held as a pair. A reproduction of nothing in particular:
what a fixed-size write does to a constant increment is classical quantization (a fixed rounding of a constant step does
not average out; Widrow and Kollár, *Quantization Noise*, 2008, for the general case). What is the series' own is the
reading: what the cycle's write can and cannot keep of a play's step, and the K that the play's step demands.

## The setting (from THP)

Speed a = 1/2 (γ = 5/3), velocity turned each step by the rational turn of slope t = 1/100. Each step's leftover is the
pair α = 1 − a²(1 + it)²/(1 + t²) ∝ 6001 − 40i (THP run 1), the same at every step; its angle Ω₁ = 2·arg α ≈ −0.0133309
rad. The exact frame after N steps is α^N, angle NΩ₁ (THP P5).

## The writes compared

- **E, the exact record** (THP run 1): the frame's pair kept in fractions. Error 0; size 12.55 bits a step.
- **F, floats** (THP run 1): the pair in float64, rescaled. Fixed 128 bits; drift ~10⁻¹⁷ rad a step.
- **S_K, the K-slot write.** The frame's turn is held as one of K slots, equal in heat on the slope of the frame's
  half-turn pair, which is K equal arcs of the turn Ω (slot width w = 2π/K). Each step: the kept slot's middle, as a pair,
  is composed with α; the result is read into its slot; that slot is kept. Only the slot index j survives a step
  (log₂ K bits). K = 2^m, m = 1 to 20. The slot middles for K > 4 are not rational pairs: the write pays π or a root at
  its inner edges (R1657), so S_K's arithmetic is done in mpmath at 40 digits and its calls counted; the run also repeats
  it in slot-index arithmetic alone, as a check.
- **C, the count.** The number of steps N is kept (log₂ N bits) beside the one step pair α (two integers, 13 bits each);
  the frame is the declared composition α^N, evaluated only when wanted.

## Worked out before the run

Since every step's increment is the same Ω₁ and the kept state is a slot middle, each step moves the slot by the same
integer n_K = the integer nearest Ω₁/w = Ω₁K/(2π) (no ties: Ω₁/π is irrational, Lindemann's theorem on its arctangent
not needed, only that no half-integer is hit, which the run checks). So after N steps the kept slot is j_N = N·n_K
(counted without wrapping), and the error in the frame's turn is

E_K(N) = N·|Ω₁ − n_K·w|, at most N·w/2 = Nπ/K,

growing linearly in N: a fixed rounding of a constant step does not cancel. Below K* = π/|Ω₁| = 235.66, n_K = 0: the slot
never moves, and the frame never turns at all, whatever N (a dead band). The first K = 2^m to move is 256, and it moves
one slot a step, w = 0.02454, overshooting the step by 84%.

## Predictions

- **K1. The cycle is the formula.** For every K = 2^m, m = 1 to 20, the cycle run step by step (pairs composed and read
  into slots in mpmath) keeps j_N = N·n_K at N = 10, 100, 1,000, and its slot-index repeat agrees; no step's composed pair
  falls within 10⁻²⁰ of a slot edge.
- **K2. The dead band.** n_K = 0 for K ≤ 128: the frame turn kept is exactly 0 at every N, error |NΩ₁| = 13.331 rad at
  N = 1,000.
- **K3. Linear drift above it.** For K ≥ 256, E_K(1000) = 1000·|Ω₁ − n_K w| to 10⁻³⁰ relative, every one at most 1000π/K;
  at K = 256, 11.21 rad (overshoot); E_K(N)/N the same at N = 10, 100, 1,000 to 10⁻³⁰ relative.
- **K4. The count is exact.** C's α^N equals E's frame pair exactly at N = 10, 100, 1,000, kept in 10 + 26 = 36 bits at
  N = 1,000 against E's 12,551; its evaluation costs E's growth transiently (12.55 bits a step) or, in float64 by repeated
  squaring, an error under 10⁻¹² rad at N = 1,000.
- **K5. The K the play demands.** At a ∈ {1/10, 1/4, 1/2}, t = 1/100, the smallest power of 2 at which S_K's slot moves
  at all is the first above π/|Ω₁|: 8,192, 2,048 and 256 (π/|Ω₁| = 7,776.2, 1,178.2, 235.7). At small speed Ω₁ ≈ −β²δ/2
  with δ ≈ 2t, so the K needed grows as 1/(β² t): Thomas's turn, being of second order in the speed, needs a write of
  about 2 log₂(1/β) + log₂(1/t) bits a step just to register.

## Kills

- K1: any step's slot different from N·n_K, or a composed pair within 10⁻²⁰ of an edge.
- K2: any K ≤ 128 whose slot moves.
- K3: any E_K outside its formula by more than 10⁻³⁰ relative, or above Nπ/K.
- K4: C's α^N not E's pair exactly; or the float evaluation's error at or above 10⁻¹² rad.
- K5: any threshold K different from the stated one.

## What it would show

If nothing is killed: a write that keeps one of K slots, laid on the last write each step, cannot carry a turn smaller
than half a slot: on this play it holds nothing at all until K passes π/|Ω₁|, and above that it drifts linearly, the
rounding of one constant step repeated. The exact record carries the turn but grows without bound; the floats carry it
at a fixed size by being a very large K (2⁵² and more), drifting slowly. The count keeps the whole exactly in a few bits,
because the play's step is the same every time: the record of writes is the cheapest exact keeping here, and it is the
double vantage's kind (the whole, by a count). So on a constant play the cycle's slot write is the worst keeping of the
four, and the K a play demands is set by the size of its step against the slot: for Thomas's turn, a second-order effect,
it is large. What KSC does not test: a slot layout zoomed to the step (the thumb set at the step's own scale, R1661),
which would put the slots where the step is; a step that varies, where rounding might cancel; and any measured stream.
Those are the next questions if this holds.

## Runs
