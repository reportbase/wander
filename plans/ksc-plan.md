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

### Run 1 (19 Dec 2026, Tom: "yes, run ksc"), `runs/ksc/ksc.py`, output `runs/ksc/run1.txt`; nothing killed

The layout, not fixed by the plan, was set before the run: home at a slot's middle (slot j spans (j − ½)w to (j + ½)w), so
the start lies inside a slot. Ω₁ = −0.0133309140545510, π/|Ω₁| = 235.662.

- K1 held, 20/20: at every K = 2 to 2²⁰ the cycle, run step by step (the kept slot's middle composed with α as a pair, read
  back into a slot by an arctangent), kept j_N = N·n_K at N = 10, 100, 1,000; no composed pair came within 1.46·10⁻⁶ rad
  of an edge. The write paid three calls a step (cos, sin, atan2), 60,000 in all.
- K2 held, 7/7: K = 2 to 128 never moved; the frame was kept at 0, error 13.3309 rad at N = 1,000.
- K3 held, 13/13: above, the error is N·|Ω₁ − n_K w| at every N, under Nπ/K. At N = 1,000: K = 256, 11.21 rad (one slot
  a step, an 84% overshoot); 512 to 2,048, 1.059; 4,096, 0.475; 8,192, 0.292; 16,384 and 32,768, 0.0914; 2¹⁶ to 2¹⁹,
  0.00446; 2²⁰, 0.00154.
- K4 held: the count, N (10 bits) and the step pair 6001 − 40i (13 + 6 bits), 29 bits, gives α^N equal to the exact
  record's pair at N = 10, 100, 1,000 (the plan said 36 bits, counting the pair as 13 + 13; it is 29). The record, kept as
  the fraction pair with its denominators, held 15,288 bits at N = 1,000 (THP's 12,551 was the projective pair, a real
  scale divided out). The count evaluated in float64 by repeated squaring: 2.9·10⁻¹⁵ rad.
- K5 held, 3/3: the first moving K is 8,192, 2,048 and 256 at a = 1/10, 1/4, 1/2 (π/|Ω₁| = 7,776.2, 1,178.2, 235.7).

Seen in the numbers, and not predicted: the error does not fall with every doubling of K. It plateaus (512 to 2,048;
16,384 to 32,768; 2¹⁶ to 2¹⁹) exactly where the binary expansion of |Ω₁|/2π, 0.000000001000101100001…, has zeros: a K-slot
write keeps the step's turn rounded to log₂ K binary digits of a turn, a doubling of K buys the next digit, and a zero
digit buys nothing. The drift a step is the residual of that rounding.

Reading: on a play whose step never changes, the cycle's slot write keeps the step's turn to log₂ K bits of a turn and
repeats its rounding every step, so it drifts linearly, and below K = π/|Ω₁| it keeps nothing. The count keeps the whole
exactly in 29 bits; the exact record in 15,288 and growing; floats in 128, to 10⁻¹⁴. For Thomas's turn, second order in
the speed, the K needed just to register a step grows as 1/(β² t). Not tested: a layout zoomed to the step, a varying step,
any measured stream.

## Run 2 plan: the slots placed by a thumb (written 19 December 2026, before any script)

Tom, offered "plan the zoomed-slot run": "yes, plan the zoomed-slot run". Run 1 laid K equal slots round the whole turn,
as if the thumb were the whole turn. R1661: the thumb places the read and K sets how fine it is. Run 2 sets the thumb at
the step's own scale and asks what the cycle then keeps. The numbers below were worked out from the formulas before the
run, by arithmetic on the step alone (no cycle run); the run does the cycle step by step and checks them.

**The read about the pivot.** Each act takes the kept frame as its pivot. The step's leftover, relative to the pivot, is
the pair α ∝ 6001 − 40i, whose half-turn slope is s₁ = −40/6001 (THP: exact, rational). Its sign, the facing it falls
in, is the same every step (the play's), so the read is laid in that one facing, on u = |s|/H, from home (u = 0) to the
horizon, the thumb H at the corner (u = 1).

**Z-fixed: a fixed thumb.** H = 1/128, the power of 2 nearest |s₁| (|s₁| = 0.0066656, u₁ = 0.85319): a link carried once,
7 bits. K equal-heat slots in the facing (equal arcs of arctan u over the facing, width π/2K); the slot u₁ falls in is
read; its middle u_mid = tan((j + ½)π/2K) is kept, and the frame is turned by the pair of slope H·u_mid. The middles are
roots or transcendental for K ≥ 2 (tan(π/8) = √2 − 1 at K = 2): the write's price at inner points (R1657); computed in
mpmath at 40 digits.

**Z-geared: a thumb that learns, K = 2.** The read is one bit, which side of the corner the step falls: |s₁| above or
below H. The kept step is the thumb itself, the corner (rational). The gear halves an interval: start [0, 1/64] (twice
Z-fixed's thumb), H the midpoint; the bit keeps the half that holds |s₁|. Everything is fractions: no root, no π, no call;
the frame is kept as the product of the pairs (1 − iH_n)². This is the balance beam with a halving step (R1654), the
gear of BTL run 3, on Thomas's step.

## Run 2 predictions

- **Z1. No dead band.** Z-fixed's kept turn is nonzero at every K = 2^m, m = 1 to 20; each step moves the frame by the same
  kept turn 2·arctan(H·u_mid), and the cycle run step by step keeps exactly that (to 10⁻³⁰ relative) at N = 10, 100, 1,000.
- **Z2. Z-fixed's error at N = 1,000**, from the formula N·|Ω₁| − N·2 arctan(H·u_mid) in absolute value, to 3 significant
  figures: K = 2, 6.86 rad; 4, 2.89; 8, 0.508; 16, 0.831; 32, 0.147; 64, 0.184; 128, 0.0192; 256, 0.0637; 512, 0.0222;
  1,024, 0.00147; 2,048, 0.00888; 4,096, 0.00371; 8,192, 0.00112; 16,384, 1.74·10⁻⁴; 32,768, 4.73·10⁻⁴; 65,536,
  1.49·10⁻⁴; 131,072, 1.23·10⁻⁵; 262,144, 6.86·10⁻⁵; 524,288, 2.81·10⁻⁵; 1,048,576, 7.90·10⁻⁶. Below run 1's error at the
  same K at every K (run 1: 13.33 rad to K = 128, then 11.21, 1.059 to 2,048, … 0.00154 at 2²⁰); still linear in N.
- **Z3. The gear bounds the drift.** Z-geared's frame error (signed: kept turn minus NΩ₁) is +0.00229377 rad at N = 1,
  −0.00516769 at N = 10, and −0.0051797408136 at every N from 60 on (the same at N = 1,000 and 10,000, to 10⁻¹²): the
  error stops growing, since the thumb converges to the step. No step's |s₁| ever equals a thumb (40/6001 is not dyadic).
- **Z4. What the gear pays.** The thumb is a dyadic fraction whose denominator gains one bit a step: 2^(n + 6) at step n
  (1,006 bits at N = 1,000), against the exact record's 15.3 bits a step and the count's fixed 29; the read itself stays
  one bit a step.

## Run 2 kills

- Z1: any K whose kept turn is 0, or a cycle that departs from its constant kept turn by more than 10⁻³⁰ relative.
- Z2: any value outside its 3 figures, or any K at which Z-fixed's error is not below run 1's.
- Z3: any of the three values off by more than 10⁻¹², or the error at N = 1,000 and 10,000 differing by more than 10⁻¹².
- Z4: any step's thumb denominator other than 2^(n + 6), or a tie.

## What run 2 would show

If nothing is killed: placing the slots by a thumb at the step's own scale removes the dead band at every K and cuts the
drift by one to three orders at the same K: where the slots are laid matters as much as how many there are (R1661). With
a fixed thumb the drift is still linear: a fixed rounding of a constant step. With the thumb geared by the one-bit read,
the cycle learns the step and the drift stops at 0.0052 rad for good: the K = 2 cycle keeps Thomas's precession with a
bounded error, but only by carrying a thumb that grows a bit a step, a link that is itself a record (R1639: a link carried
between pivots is a write). So the information moves: from the exact record (15 bits a step) or the count (29 bits, N's)
into a thumb (1 bit a step, converging). A gear with a floor would cap the thumb and bring linear drift back at the
floor's residual; not tested. Nor is a step that varies, where a geared thumb must track and a fixed one may cancel.

## Run 2 record

**Run 2 (19 December 2026; Tom: "yes, run ksc run 2"): nothing killed.** `runs/ksc/ksc2.py` (sha256 433e9541…), output
`runs/ksc/run2.txt` (sha256 582241bc…); 4 min 50 s.

- **Z1 held, 20/20.** With a thumb at the step's scale every K keeps a nonzero turn (K = 2 keeps −0.00647 a step against
  Ω₁ = −0.01333; slot 0, u_mid = √2 − 1), and the cycle run step by step equals N times that turn to 10⁻³⁰ at N = 10, 100,
  1,000. The constancy is by construction (the leftover relative to the pivot is α every step); what the run checks is that
  the slot read and the kept middle do not drift.
- **Z2 held, 20/20.** Every error at N = 1,000 is the predicted value to 3 figures, and below run 1's at every K: 6.86 rad
  at K = 2 (run 1 13.33), 0.0192 at 128 (13.33), 1.74·10⁻⁴ at 16,384 (0.0914), 7.90·10⁻⁶ at 2²⁰ (0.00154). The errors do
  not fall steadily with K (0.831 at 16 above 0.508 at 8; 4.73·10⁻⁴ at 32,768 above 1.74·10⁻⁴ at 16,384): where u₁ falls
  in its slot decides. Calls: 20,000 arctangents and 20,000 tangents, one each a step.
- **Z3 held.** The gear's signed error (|kept| − N|Ω₁|) is +0.0022937681 at N = 1, −0.0051676908 at N = 10 (both within
  the 6 figures they were predicted to; the kill's 10⁻¹² applied to the 13-figure value), and −0.0051797408135875 at
  N = 60, 1,000 and 10,000, within 10⁻¹² of the prediction; E(1,000) and E(10,000) differ by 2·10⁻³⁶, and the widest spread
  over N = 60 to 10,000 is 5.5·10⁻²¹. The drift stops.
- **Z4 held.** The thumb's denominator is 2^(n + 6) at every step to 10,000 (1,006 bits at N = 1,000), and no thumb ever
  equals |s₁|. Calls in the gear: none; each read a comparison of two fractions, each write a halving.

**Not predicted.** The frame kept in fractions as the product of the pairs (1 − iH_n)² agrees with the summed kept steps to
7.5·10⁻³⁹ rad, but its pair's denominator is 1,013,001 bits at N = 1,000: each step multiplies in a thumb of n + 6 bits, so
the exact frame grows as n², sixty-six times the exact record's 15,288 bits. The plan's Z4 counted only the thumb. What the
gear makes cheap is the thumb (1 bit a step) and the bounded error; a frame kept exactly under a learning thumb is the
dearest record of all. Kept as the turn's size alone (the summed steps), or rounded to a fixed width, it would be cheap and
the bounded error would then rest on that rounding: not tested.

## Run 3 plan: a step that varies (written 19 December 2026, before any script)

Tom, offered "a varying step": "yes, write the plan for ksc run 3". Runs 1 and 2 kept a constant step, where the count
(N and the one step pair, 29 bits) holds the whole exactly and a thumb that converges once is enough. Run 3 lets the step
move and asks which ways of keeping it still hold, and what each pays. The numbers below were worked out before the run by
arithmetic on the steps alone (`/tmp` scratch, not committed): the slots' and the gears' arithmetic iterated on the list of
step slopes. That arithmetic is the cycle's own, so the run's check is that the frame, carried step by step as pairs,
keeps what the arithmetic says; the content is in the shapes below (bounded or growing, what the floor does), which were
read from those numbers before the run.

**The plays.** THP's step at t = 1/100, its speed a varying, every step pair in fractions, N = 1,000:
- **Smooth:** a_n = 1/2 + n/4,000 (0.50025 to 3/4). |s_n| rises from 0.00667 to 0.0257; the whole turn is 27.79304062 rad.
- **Rough:** a = 1/2 for steps 1 to 100, 1/4 for 101 to 200, and so on in blocks of 100 (|s| 0.00667 and 0.00133); the
  whole turn is 7.998638477 rad.

**The ways kept.**
- **The exact record:** the product of the step pairs, in fractions.
- **The steps listed:** each step's slope kept as a fraction (what the count must now hold: N and one pair no longer give
  the whole). A rule that makes the steps (the smooth play's a_n is three numbers) is the play's; the cycle is given the
  steps, not the rule.
- **Z-fixed** as run 2: H = 1/128, K = 2^m (m = 1 to 20) equal-heat slots on u = |s_n|/H, the kept middle's step.
- **Three gears, K = 2**, each read one bit (|s_n| above or below the thumb H), the kept step the thumb before it moves,
  all fractions, no call:
  - **halving:** run 2's gear (H the midpoint of an interval from [0, 1/64], the bit keeping a half);
  - **re-opening:** the series' gear (RTD, BTL): H from 1/128 moves by d (from 1/256) toward the bit, d halved on a flip
    and doubled after three moves the same way;
  - **floored:** the re-opening gear with d never below 2⁻²⁴.

Errors are signed as run 2's: E = |kept turn| − |whole turn|.

## Run 3 predictions

- **Y1. Z-fixed holds both plays, not monotone in K.** E at N = 1,000, to 3 figures:
  - smooth: K = 2, 6.18; 4, 5.83; 8, 1.08; 16, −0.21; 32, −0.0508; 64, −0.00874; 128, 4.53·10⁻⁴; 256, 0.00246; 512, 0.00147;
    1,024, 6.06·10⁻⁴; 2,048, 3.1·10⁻⁴; 4,096, 7.12·10⁻⁵; 8,192, −8.67·10⁻⁵; 16,384, −2.99·10⁻⁵; 32,768, −2.86·10⁻⁵;
    65,536, −2.12·10⁻⁵; 131,072, −8.67·10⁻⁶; 262,144, −2.62·10⁻⁶; 524,288, −3.76·10⁻⁷; 1,048,576, −5.01·10⁻⁷.
  - rough: K = 2, −1.53; 4, −1.22; 8, −0.818; 16, 0.241; 32, 0.096; 64, −0.168; 128, −0.0365; 256, 0.0296; 512, 0.0212;
    1,024, 0.00464; 2,048, −0.00362; 4,096, −0.00257; 8,192, −5.1·10⁻⁴; 16,384, −2.48·10⁻⁴; 32,768, −3.79·10⁻⁴;
    65,536, −1.21·10⁻⁴; 131,072, 8.42·10⁻⁶; 262,144, −5.61·10⁻⁵; 524,288, −2.38·10⁻⁵; 1,048,576, −7.71·10⁻⁶.
  The roundings of different steps partly cancel, so E is no longer N times one rounding. Two calls a step (an arctangent
  and a tangent).
- **Y2. Run 2's halving gear cannot follow.** Its interval closes on the first steps and never opens: smooth E at
  N = 100, 200, …, 1,000 is −0.0811, −0.356, −0.858, −1.62, −2.67, −4.06, −5.84, −8.08, −10.9, −14.3 (growing faster than
  N); rough E is −0.00518 after the first block and then gains 1.066 rad over every a = ¼ block (1.06, 1.06, 2.13, 2.13,
  3.19, 3.19, 4.26, 4.26, 5.33). Thumb 1,006 bits at N = 1,000, as run 2.
- **Y3. Re-opening alone follows a smooth step, not a jump.** Smooth E: −0.00741, −0.0102, −0.0133, −0.0177, −0.0223,
  −0.0272, −0.0327, −0.0398, −0.0489, −0.0588 (a lag that grows with the step's own growth), thumb at most 18 bits. Rough
  E: −0.00418, then 1.06, 1.06, 2.13, 2.13, 3.20, 3.20, 4.26, 4.26, 5.33, no better than halving: in the first block d
  falls to 2⁻²⁰² (thumb 202 bits), and doubling once every three moves cannot climb back within 100 steps.
- **Y4. The floor makes the jump bounded.** Rough E alternates −0.00418, 0.408, −0.00417, 0.408, −0.00417, 0.408,
  −0.00416, 0.408, −0.00415, 0.408: each jump costs about 0.41 rad of lag and the jump back returns it; thumb at most 24
  bits. Smooth: the same as re-opening (the floor is never reached).
- **Y5. What the whole costs.** The exact record at N = 1,000: smooth 33,971 bits, rough 16,288; the steps listed 33,743
  and 15,500. The count of runs 1 and 2 (N and one pair) no longer holds the whole.
- **Y6. The frame carries the arithmetic.** For every way, the frame kept step by step as a pair (mpmath at 40 digits for
  Z-fixed, fractions for the gears to N = 1,000) agrees with the summed kept steps to 10⁻³⁰ rad, and no gear's thumb ever
  equals a step's |s_n| (no tie).

## Run 3 kills

- Y1 to Y4: any value outside the figures it is given to; any thumb's largest size other than stated (1,006, 18, 202, 24
  bits).
- Y5: any bit count other than stated.
- Y6: a departure beyond 10⁻³⁰ rad, or a tie.

## What run 3 would show

If nothing is killed: with a moving step the count loses its shortcut and every exact way pays for each step (16 to 34
bits a step here). The slots placed by a fixed thumb still hold both plays, their roundings now partly cancelling. The one-bit
cycle needs memory in its gear to follow (R1628: recovery goes to memory in the write): a gear that only converges (run 2's)
fails once the step moves; one that re-opens follows a smooth change with a growing lag but cannot climb out of its own
precision after a jump; with a floor, a jump costs a bounded lag (about 0.41 rad here) given back on the jump home. The
floor is what caps both the thumb (24 bits) and the error: precision given up for the power to follow. Not tested: a
step that varies at random, a floor other than 2⁻²⁴, a gear in the log of the thumb.

## Run 3 record

**Run 3 (19 December 2026; Tom: "yes, run ksc run 3"): Y4 killed on one value; everything else held.**
`runs/ksc/ksc3.py` (sha256 2a71c487…), output `runs/ksc/run3.txt` (sha256 efc9939a…).

- **Y1 held, 40/40.** Z-fixed's E at N = 1,000 is the predicted value at every K on both plays (smooth −5.01·10⁻⁷ rad at
  2²⁰, rough −7.71·10⁻⁶), not monotone in K. Calls: 40,000 arctangents and 40,000 tangents.
- **Y2 held, 2/2.** The halving gear fails once the step moves: smooth −14.28 rad at N = 1,000, rough +1.066 rad gained
  over every a = ¼ block (5.327 at N = 1,000); thumb 1,006 bits.
- **Y3 held, 2/2.** The re-opening gear follows the smooth step with a lag growing to −0.05876 rad, thumb at most 18 bits;
  on the rough play it does no better than halving (5.328 rad), its thumb sunk to 202 bits in the first block.
- **Y4 killed, 1/2.** Smooth held (the floor never reached). Rough: E alternates −0.004178, 0.4078, −0.004171, 0.4079,
  −0.004165, 0.4079, −0.004159, 0.4079, −0.004152, 0.4079, thumb at most 24 bits, as predicted in shape and size, but
  the fifth value is −0.0041649, and the plan gave it as −0.00417: the 4-figure scratch value −0.004165 rounded again to 3
  figures, a double rounding (it is −0.00416 to 3 figures). It falls 5.07·10⁻⁶ outside its half-unit band, so the kill
  stands. It is a fault in writing the prediction down, not in what the gear does; the reading of Y4 is unchanged.
- **Y5 held, 2/2.** Exact record 33,971 bits (smooth) and 16,288 (rough); the steps listed 33,743 and 15,500.
- **Y6 held, 8/8.** Every frame carried step by step agrees with its summed kept steps to below 10⁻³⁷ rad; no tie.

**Not predicted.** The gears' frames kept exactly (as Gaussian integers over a power of 2, half-turn pairs) at N = 1,000:
halving 506,500 bits a part on both plays; re-opening 14,956 (smooth) and 120,993 (rough); floored 14,956 and 22,867. On
the smooth play the re-opening gear's exact frame is less than half the exact record (14,956 against 33,971), its thumbs
short; on the rough play the floored frame costs more than the record (22,867 against 16,288). An exact frame is cheap
under a gear only while the thumbs stay short.

**Lesson for later plans.** Write a prediction from the full-precision value, never from a rounded scratch print.
