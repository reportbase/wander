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

## Run 4 plan: the handover's route and a gear in heat (written 19 December 2026, before any script)

Tom, offered a fourth run after reading the other sessions' work: "yes, plan ksc run 4". HOV proved that a slot of K
equal-heat slots is had by log₂ K one-bit reads with the handover h(s) = ½(s − 1/s) between them, the same slot as a K
read for every paint; UNQ showed that the handover's signs spell the Cauchy's heat fraction, A(s) = Σ b_k 2⁻ᵏ with b_k the
sign of h^(k−1)(s), with no π, and that only the Cauchy keeps the two routes together. Runs 2 and 3 found the fixed
thumb's slot by an arctangent and paid two transcendental calls a step; that was the route chosen, not the read's cost.
Run 4 takes HOV's route on KSC's play, and then lets a gear move in heat instead of in the slope.

**Known beforehand** (cited, not claimed): HOV run 1 and UNQ runs 1 and 2 (`plans/hov-plan.md`, `plans/unq-plan.md`); the
doubling map's binary digits and its invariant law (classical); CBU run 3 (the table-free reader reads 3 to 4 bits
deeper in float64 than the arctangent); KSC run 3's numbers (Y1, Y3, Y4).

**The facing's address.** For u = |s_n|/H > 0 (H = 1/128) the facing's heat address is a(u) = 2A(u) − 1, its bits the
signs of h(u), h(h(u)), …; slot j at K = 2^m is the first m bits. A point with a finite facing address a (L bits) is
reached by L inverse handovers from 0, y ↦ y ± √(y² + 1), the sign the bit: square roots only.

**Arm R: the route.** Run 3's two plays (smooth and rough, N = 1,000), the fixed thumb, K = 2^m for m = 1 to 20:
- the slot read by the handover's signs, exact (mpmath at L + 80 bits, confirmed at 64 bits more), and by float64;
- the kept middle, address (j + ½)/K, by m + 1 inverse handovers (roots only).

**Arm G: a gear in heat.** The thumb is a facing address a (dyadic), its point T(a) by inverse handovers; the read is one
bit, a(u) ≥ a, from the first L bits of u's address (L the length of a): no call and no root in the read; the kept step
is H·T(a), paid in L roots. Gears as run 3's, moving a instead of the slope: halving (a from [0, 1]), re-opening (a from
½, its move d from ¼, halved on a flip, doubled after three moves the same way), and floored. The floor is set twice: at
2⁻²⁴ (run 3's number) and at 2⁻¹⁸ (about run 3's floor in size at the corner, where du ≈ π·da: 1.2·10⁻⁵ against
7.6·10⁻⁶ in u). Halving runs on run 2's constant step; re-opening and the floors on run 3's two plays.

Every number below was worked out before the run from full-precision values (the run 3 lesson), by the same arithmetic on
the steps (`/tmp` scratch, not committed); the run checks that the frame, carried step by step, keeps them, and the
content is in the comparisons with runs 2 and 3. E = |kept turn| − |whole turn| as before.

## Run 4 predictions

- **R1. The slot needs no call.** On both plays, at every K = 2 to 2²⁰ and every step, the slot from the handover's signs
  equals the arctangent's: 20,000 of 20,000 a play; no transcendental call and no root in the read.
- **R2. Float64 reads it.** The float64 handover chain agrees with the exact signs for its first 42 to 63 bits on the
  smooth play (median 55) and 53 to 54 on the rough (median 53.5), so float64 misreads no slot to K = 2²⁰.
- **R3. The middle needs only roots.** The kept middle by m + 1 inverse handovers equals tan((j + ½)π/2K) within 10⁻³⁵
  relative (worked out: 3.5·10⁻³⁸), so every Y1 error of run 3 is reproduced to 10⁻³⁰; 230,000 square roots a play
  (m + 1 a step, summed over m), no transcendental call.
- **R4. Halving in heat, the constant step.** E = 0.002293768066 at N = 1, −0.007103302224 at N = 10, and
  −0.007116084781 at N = 60, 100, 200, …, 1,000 (to 10⁻¹²): bounded, as run 2's slope halving, but 37% larger
  (−0.0051797). The address gains a bit a step (1,000 bits at N = 1,000) and the write pays that many roots each act,
  500,500 by N = 1,000.
- **R5. Re-opening in heat.** Smooth: E at N = 100, 200, …, 1,000 = −0.007676, −0.01068, −0.01417, −0.01801, −0.02214,
  −0.02655, −0.03171, −0.03851, −0.04628, −0.05606, address at most 13 bits, 10,467 roots (run 3's slope gear: −0.05876,
  18 bits). Rough: −0.005201, 1.061, 1.061, 2.128, 2.128, 3.194, 3.194, 4.261, 4.261, 5.327, address 184 bits, 111,362
  roots: stranded by the jump as run 3's slope gear was (5.328, 202 bits).
- **R6. Floored in heat.** Smooth at both floors: as R5 (the floor never reached). Rough, floor 2⁻²⁴: −0.005201, 0.5922,
  −0.01742, 0.5800, −0.02964, 0.5678, −0.04185, 0.5556, −0.05407, 0.5433, address at most 24 bits, 19,937 roots. Rough,
  floor 2⁻¹⁸: −0.005206, 0.4003, −0.01743, 0.3881, −0.02965, 0.3758, −0.04187, 0.3636, −0.05410, 0.3514, address at most
  18 bits, 17,303 roots. Against run 3's slope gear (lag 0.4079, drift 6·10⁻⁶ a pair of blocks): each pair of jumps
  leaves 0.0122 rad behind in heat at either floor, a drift the slope gear does not have; the lag itself is 0.59 rad at
  2⁻²⁴ and 0.40 at 2⁻¹⁸. Its cause is not worked out: at the floor alone, on the constant step, the heat gear's error moves
  by 10⁻⁶ (2⁻²⁴) and 1.4·10⁻⁵ (2⁻¹⁸) per 200 steps, far less.
- **R7. The frame carries it.** Every frame carried step by step agrees with its summed kept steps to 10⁻³⁰ rad, and no
  read is a tie (u = T(a) only at u = 1, a = ½, which no step meets).

## Run 4 kills

- R1: any slot that differs; any read using a transcendental call or a root.
- R2: any float64 misread to K = 2²⁰, or the agreeing bits' least, median or largest other than stated.
- R3: a middle off by more than 10⁻³⁵ relative, an error off run 3's Y1 value by more than 10⁻³⁰, or another root count.
- R4 to R6: any value outside half a unit of its last digit (R4's to 10⁻¹²), or another address size or root count.
- R7: a departure beyond 10⁻³⁰ rad, or a tie.

## What run 4 would show

If nothing is killed: KSC's read needs no call at all. The slot is the handover's signs (HOV's route, on a physics play),
exact in fractions or in float64 to K = 2²⁰, and the kept middle needs only square roots: the price R1657 names for an
inner point. So the "two calls a step" recorded in runs 2 and 3 was the arctangent route's, not the cycle's. A gear moved
in heat, though, does no better than one moved in the slope, and mostly worse: on the constant step it settles 37%
further off and pays a root for every bit of its address each act; it follows the smooth step about as well with a
shorter address; at the same floor it lags more after a jump, and it leaves a small drift behind each pair of jumps. The
stage's equal-heat layout is where the read is free; a gear's thumb is a write, and the slope's dyadic write is the
cheaper one. Where to read and where to write need not share a chart. Not tested: the heat gear's drift's cause, floors
chosen from the play's scale, a gear in the log of the thumb.

## Run 4 record

**Run 4 (19 December 2026; Tom: "yes, run ksc run 4"): nothing killed.** `runs/ksc/ksc4.py`, output `runs/ksc/run4.txt`;
9 s. As in run 3, the numbers came from the cycle's own arithmetic before the run, so their holding mostly shows the frame
carries them; the content is in the comparisons.

- **R1 held, 2/2.** On both plays the slot read from the handover's signs equals the arctangent's at every K = 2 to 2²⁰
  and every step, 20,000 of 20,000 a play. The reads used no transcendental call and no root; every read was confirmed at
  64 more bits of precision. (The arctangent appears only as the writer's check.)
- **R2 held, 2/2.** Float64's handover chain agrees with the exact signs for its first 42 to 63 bits on the smooth play
  (median 55) and 53 to 54 on the rough (median 53.5); no float64 misread to K = 2²⁰.
- **R3 held, 2/2.** The kept middles by inverse handovers equal tan((j + ½)π/2K) to 3.5·10⁻³⁸ relative; run 3's Y1 errors
  are reproduced to 10⁻³⁰ at all 20 K; 230,000 square roots a play, no transcendental call.
- **R4 held.** Halving in heat on the constant step: E = 0.002293768066 at N = 1, −0.007103302224 at 10,
  −0.007116084781 from 60 to 1,000: bounded, 37% further off than run 2's slope halving; address 1,000 bits; 500,500 roots.
- **R5 held, 2/2.** Re-opening in heat: smooth −0.05606 rad at N = 1,000 (run 3's slope gear −0.05876), address at most 13
  bits; rough stranded at 5.327 rad, address 184 bits.
- **R6 held, 4/4.** Floored in heat: smooth as re-opening; rough lag 0.592 (2⁻²⁴) and 0.400 (2⁻¹⁸) after the first jump,
  0.0122 rad left behind each pair of jumps at either floor (0.5433 and 0.3514 at N = 1,000).
- **R7 held, 9/9.** Every frame against its summed kept steps below 5·10⁻³⁸ rad; no tie.

What stands: KSC's read needs no call. The slot is the handover's signs, the middle square roots; runs 2 and 3's two calls
a step were the arctangent route's. A gear moved in heat is no cheaper and mostly worse than one moved in the slope: the
read is free in equal heat, the thumb's write cheapest in the slope's dyadic numbers. The heat gear's drift over pairs of
jumps is measured, its cause still not worked out.


## Records corrected: the errors as slopes (R1697)

*19 December 2026; Tom: "why arctangent that make me uncomfortable", then "yes, correct the records and restate the errors as
slopes".* The records above stand as written; this section restates them. `runs/ksc/slopes.py` (sha256
63fa15ceea9f06a215f772a06ed22cc3889292a26203125947853c0af40aa9fc), output `runs/ksc/slopes.txt` (sha256
9e180c54d3ace50fa56c27191fd9db0bbf38b7bc89d08fd03a2e5d9f91f7839e).

- **The error as a slope.** The whole frame's pair and the kept frame's are carried step by step as pairs; their quotient
  Q = whole × conj(kept), rescaled by its larger part (no root), gives the leftover half-turn slope σ = Im Q / Re Q, and
  the whole turns p are counted as Q's first part passes through zero. Every radian E above is the writer's translation
  2pπ + 2 arctan σ, and each recorded value was matched.
- **Where the arctangent was the read's route.** Run 1 laid its slots as equal arcs of the turn and read the frame back
  by atan2; runs 2 and 3 found the slot by atan and the kept middle by tan. That is the double vantage's angle route put
  into the read. Run 4 showed the handover's signs give the same slot at every K and step and the middles need only
  square roots, so no number above changes; the route does. Run 4's arctangent was the writer's check only.
- **Withdrawn:** "two calls a step" as the cycle's cost (runs 2 and 3); it was the angle route's.
- **From now on** no KSC read or write uses an arctangent, and errors are given as (p, σ).

```
Run 1 (slots round the whole turn), N = 1,000
  K =       4 (n_K = 0): whole turns -2, leftover slope sigma = -0.402049   [writer's translation -13.3309 rad; recorded |E| 13.3309]
  K =     128 (n_K = 0): whole turns -2, leftover slope sigma = -0.402049   [writer's translation -13.3309 rad; recorded |E| 13.3309]
  K =     256 (n_K = -1): whole turns +2, leftover slope sigma = -0.803376   [writer's translation 11.2128 rad; recorded |E| 11.2128]
  K =     512 (n_K = -1): whole turns +0, leftover slope sigma = -0.585291   [writer's translation -1.05907 rad; recorded |E| 1.05907]
  K =   65536 (n_K = -139): whole turns +0, leftover slope sigma = -0.00222798   [writer's translation -0.00445596 rad; recorded |E| 0.00445596]
  K = 1048576 (n_K = -2225): whole turns +0, leftover slope sigma = 0.000768076   [writer's translation 0.00153615 rad; recorded |E| 0.00153615]

Run 2, Z-fixed (H = 1/128), N = 1,000
  K =       2: whole turns -1, leftover slope sigma = -0.296053   [writer's translation -6.85885 rad; recorded |E| 6.86]
  K =     128: whole turns +0, leftover slope sigma = -0.00961383   [writer's translation -0.0192271 rad; recorded |E| 0.0192]
  K =   16384: whole turns +0, leftover slope sigma = 8.70466e-5   [writer's translation 0.000174093 rad; recorded |E| 1.74e-4]
  K = 1048576: whole turns +0, leftover slope sigma = -3.95162e-6   [writer's translation -7.90325e-6 rad; recorded |E| 7.90e-6]

Run 2, Z-geared (halving), N = 1,000
  halving: whole turns +0, leftover slope sigma = -0.00258988   [writer's translation -0.00517974 rad; recorded -0.0051797408136]

Run 3, N = 1,000
  smooth, Z-fixed K = 2^20: whole turns +0, leftover slope sigma = -2.50319e-7   [writer's translation -5.00637e-7 rad; recorded -5.01e-7]
  rough, Z-fixed K = 2^20: whole turns +0, leftover slope sigma = -3.85398e-6   [writer's translation -7.70797e-6 rad; recorded -7.71e-6]
  smooth, halve: whole turns -2, leftover slope sigma = -1.15467   [writer's translation -14.2805 rad; recorded -14.28]
  rough, halve: whole turns +1, leftover slope sigma = -0.518128   [writer's translation 5.3271 rad; recorded 5.327]
  smooth, reopen: whole turns +0, leftover slope sigma = -0.0293893   [writer's translation -0.0587616 rad; recorded -0.05876]
  rough, reopen: whole turns +1, leftover slope sigma = -0.517493   [writer's translation 5.3281 rad; recorded 5.328]
  rough, floor: whole turns +0, leftover slope sigma = 0.206809   [writer's translation 0.407869 rad; recorded 0.4079]
    at N = 200 (after the first jump): whole turns +0, sigma = 0.206796  [recorded 0.4078]

Run 4, gears in heat, N = 1,000
  const, halve: whole turns +0, leftover slope sigma = -0.00355806   [writer's translation -0.00711608 rad; recorded -0.007116084781]
  smooth, reopen: whole turns +0, leftover slope sigma = -0.028038   [writer's translation -0.0560612 rad; recorded -0.05606]
  rough, floor24: whole turns +0, leftover slope sigma = 0.278561   [writer's translation 0.543348 rad; recorded 0.5433]
  rough, floor18: whole turns +0, leftover slope sigma = 0.177527   [writer's translation 0.351394 rad; recorded 0.3514]
```


## Run 5 plan: runs 1 to 3 again, with no arctangent (written 19 December 2026, before any script)

Tom, offered a rerun after the records were corrected (R1697): "yes". Runs 1 to 3 took the angle route in the read
(run 1's equal arcs read back by atan2; runs 2 and 3's slot by atan, the middle by tan). Run 5 carries the same cycles act
by act with no transcendental call anywhere in a read or a write, and gives every error as whole turns and a leftover
slope.

**Known beforehand** (cited, not claimed): run 4 (the facing's slot by the handover's signs equals the arctangent's at
every K to 2²⁰; middles by inverse handovers); HOV, UNQ; `runs/ksc/slopes.py` (the errors as slopes, worked out by a
shortcut: run 1's kept step taken as constant, n_K from the step's own address, not by carrying the cycle).

**The whole turn's slots, in pairs.** Run 1 keeps the frame's turn as one of K slots of the whole turn, home in a slot's
middle. A frame is a pair (x, y), its half-turn slope y/x over the whole line (the vertical (0, 1) included), so the whole
turn's K equal slots are the K equal-heat slots of the whole line, home (slope 0) at address ½. The handover acts on the
pair, (x, y) ↦ (2xy, y² − x²), rescaled by its larger part (no root, no division by zero); the address's bits are the
signs of xy along the chain. The kept frame is an integer J, slot J mod K about home with whole turns J div K counted;
its middle is the slope at address ½ + j/K (j taken in [−K/2, K/2)) by inverse handovers, roots only, the vertical at
j = −K/2. An act: the middle's pair times the step pair, its slot read by m handover signs, and J moved to the nearest
slot to J with that index (run 1's unwrap, now a count).

**Arm W (run 1 again).** a = ½, t = 1/100, N = 1,000, K = 2^m for m = 1 to 20, carried act by act. Then run 1's K5:
the first K at which the slot moves in 10 acts, at a = 1/10, ¼, ½.

**Arm F (runs 2 and 3's fixed thumb again).** H = 1/128, K = 2^m, m = 1 to 20, on run 2's constant step and run 3's
smooth and rough plays: the slot by m handover signs of u = |s|/H, the middle by inverse handovers (run 4's route), the
error carried as a leftover. Run 4 did the slots and middles on run 3's plays; here the const play is added and every
error is given as (p, σ).

**Arm G (the gears again).** Run 2's halving gear and run 3's halving, re-opening and floored gears, as written. Their
acts were already a comparison of fractions; only their errors were read by an arctangent. Each error as (p, σ).

**Arm D (float64).** Arms W and F carried again in float64 pairs (roots by `math.sqrt`, no other call).

**The instrument.** During every cycle mpmath's and math's atan, atan2, tan, sin, cos, exp, log, pi and their kin are
replaced by functions that stop the run; square roots are counted. The arctangent comes back only after every cycle,
for the writer's check: the slots against the angle route's and E = 2pπ + 2 arctan σ against the radians recorded in
`run1.txt` to `run3.txt`, labelled the writer's.

Every number below was worked out before the run, at 50 digits, by the shortcut of `slopes.py` (run 1's kept step
constant, n_K from the step's address; the fixed thumb's slot from the step's address): independent of the act-by-act
cycle the run will carry. (p, σ) below: whole turns, then σ to 6 figures (trailing zeros dropped: −0.43327 is −0.433270).

## Run 5 predictions

- **V1. Run 1's cycle with no call.** At every K the slot moves by n_K each act, exactly (J_n = n·n_K at every n to
  1,000), n_K = 0 for K ≤ 128, then −1, −1, −2, −4, −9, −17, −35, −70, −139, −278, −556, −1112, −2225 for K = 2⁸ to 2²⁰;
  each read's slot equals the angle route's (the writer's check). No transcendental call; no root in a read; at most m
  square roots in an act's write.
- **V2. Run 1's errors as slopes**, N = 1,000: K = 2^1: -2, -0.402049; K = 2^2: -2, -0.402049; K = 2^3: -2, -0.402049; K = 2^4: -2, -0.402049; K = 2^5: -2, -0.402049; K = 2^6: -2, -0.402049; K = 2^7: -2, -0.402049; K = 2^8: +2, -0.803376; K = 2^9: +0, -0.585291; K = 2^10: +0, -0.585291; K = 2^11: +0, -0.585291; K = 2^12: +0, 0.242023; K = 2^13: +0, -0.147086; K = 2^14: +0, 0.0457408; K = 2^15: +0, 0.0457408; K = 2^16: +0, -0.00222798; K = 2^17: +0, -0.00222798; K = 2^18: +0, -0.00222798; K = 2^19: +0, -0.00222798; K = 2^20: +0, 0.000768076. The writer's translation matches each |E| of `run1.txt` to its
  printed digits.
- **V3. Run 1's K5 by the handover.** The first moving K is 8,192, 2,048 and 256 at a = 1/10, ¼, ½.
- **V4. The fixed thumb, const play**, N = 1,000: 2^1: -1, -0.296053; 2^2: +0, -7.93024; 2^3: +0, -0.259598; 2^4: +0, 0.440901; 2^5: +0, 0.0736827; 2^6: +0, -0.0921717; 2^7: +0, -0.00961383; 2^8: +0, 0.0318696; 2^9: +0, 0.0110959; 2^10: +0, 0.000734175; 2^11: +0, -0.0044414; 2^12: +0, -0.00185402; 2^13: +0, -0.000560029; 2^14: +0, 8.70466e-5; 2^15: +0, -0.000236498; 2^16: +0, -7.47273e-5; 2^17: +0, 6.15924e-6; 2^18: +0, -3.42841e-5; 2^19: +0, -1.40625e-5; 2^20: +0, -3.95162e-6.
- **V5. The fixed thumb, smooth play**: 2^1: +1, -0.0540913; 2^2: +1, -0.228101; 2^3: +0, 0.602319; 2^4: +0, -0.105202; 2^5: +0, -0.0254215; 2^6: +0, -0.00437007; 2^7: +0, 0.000226719; 2^8: +0, 0.00122753; 2^9: +0, 0.000736773; 2^10: +0, 0.000302862; 2^11: +0, 0.000154801; 2^12: +0, 3.55792e-5; 2^13: +0, -4.33737e-5; 2^14: +0, -1.49673e-5; 2^15: +0, -1.42814e-5; 2^16: +0, -1.05839e-5; 2^17: +0, -4.33364e-6; 2^18: +0, -1.31075e-6; 2^19: +0, -1.88159e-7; 2^20: +0, -2.50319e-7.
- **V6. The fixed thumb, rough play**: 2^1: +0, -0.956728; 2^2: +0, -0.702302; 2^3: +0, -0.43327; 2^4: +0, 0.121064; 2^5: +0, 0.0480193; 2^6: +0, -0.0842244; 2^7: +0, -0.0182654; 2^8: +0, 0.0147995; 2^9: +0, 0.0105848; 2^10: +0, 0.00231954; 2^11: +0, -0.00181005; 2^12: +0, -0.0012872; 2^13: +0, -0.000254793; 2^14: +0, -0.00012396; 2^15: +0, -0.000189381; 2^16: +0, -6.0319e-5; 2^17: +0, 4.21248e-6; 2^18: +0, -2.80533e-5; 2^19: +0, -1.19204e-5; 2^20: +0, -3.85398e-6. In V4 to V6 every slot equals the arctangent's (the writer's
  check), no call, no root in a read, at most m + 1 roots for a new middle; each translation matches run 2's and run 3's
  recorded errors to their printed digits.
- **V7. The gears**, as in `slopes.txt`: run 2 halving 0, −0.00258988; run 3 smooth halving −2, −1.15467; rough halving
  +1, −0.518128; smooth re-opening 0, −0.0293893; rough re-opening +1, −0.517493; rough floored 0, 0.206809 (and 0,
  0.206796 at N = 200). No call, no root.
- **V8. Float64 reads the same slots** as the exact cycle in arms W and F at every act and every K to 2²⁰.

## Run 5 kills

- V1, V3, V6: any slot other than stated or than the angle route's; any transcendental call; a root in a read; more
  roots in a write than stated.
- V2, V4 to V7: any p other than stated, or σ outside half a unit of its sixth figure; a translation off a recorded value
  in its printed digits.
- V8: any float64 slot that differs.

## What run 5 would show

If nothing is killed: runs 1 to 3 stand as they were in every slot and every number, now reached with no arctangent in a
read or a write and every error read as whole turns and a leftover slope. The angle route's arctangent did no work the
handover's signs could not do, on the whole turn as on the facing. What it would not show: any new number. It is a
rerun to put the records on the read's own route (R1697).


## Run 5 record

**Run 5 (19 December 2026; Tom: "yes, run ksc run 5"): V2 killed (8/20); everything else held.** `runs/ksc/ksc5.py`
(sha256 530d7086…), output `runs/ksc/run5.txt` (652285a5…); 13 s.

- **No call.** Every transcendental function of mpmath and math was trapped while the cycles ran; none was called.
  778,777 square roots in all, every one in a write or a 64-bit confirmation; none in a read.
- **V1 held, 20/20.** Round the whole turn, carried act by act and read by the handover on pairs, the slot moved n_K
  each act at every act to 1,000 at every K (0 to K = 128, then −1 … −2225), each read's slot the angle route's
  (1,000/1,000 a K, the writer's check), no tie, at most m − 1 roots in a write (bound m).
- **V2 killed, 8/20.** Every leftover slope σ was as predicted at every K to its sixth figure; the whole turns were
  right for K = 2 to 2⁸ and off by ±2 for K = 2⁹ to 2²⁰ (+2 in place of 0 at 2⁹, 2¹⁰, 2¹¹, 2¹³, 2¹⁶ to 2¹⁹; −2 at 2¹², 2¹⁴,
  2¹⁵, 2²⁰). The cause was found after the run and lies in the script's bookkeeping, not in the read: the kept middle is
  held as a slope, (1, σ), which has no sign, so when the kept frame passes the vertical the step taken between two middles
  is a pair turned a half turn, and the leftover counts that as a passing. The kept frame makes about two whole turns in
  1,000 acts once it moves, hence ±2. With the kept step taken on one sheet (negated when its first part is negative: a
  step of a few slots is far less than a quarter turn of the pair), a scratch copy of the script gave V2 20/20, each
  translation on run 1's recorded radians; that copy is not the run. Why K = 2⁸ came out right all the same was not
  worked out.
- **V3 held, 3/3.** The first moving K by the handover: 8,192, 2,048, 256 at a = 1/10, ¼, ½.
- **V4 to V6 held, 60/60 on the errors and 80/80 on the slots.** The fixed thumb on the const, smooth and rough plays,
  K = 2 to 2²⁰: every (p, σ) as predicted, every translation on run 2's and run 3's recorded errors, every slot the
  arctangent's, no tie, at most m roots for a new middle.
- **V7 held, 8/8.** The gears' errors as predicted; no root and no call in them.
- **V8 held, 23/23.** Float64 read the same slot as the exact cycle at every act and every K, whole turn and fixed thumb.

What stands: runs 1 to 3's slots and leftover slopes are reached with no transcendental call in a read or a write, and
float64 suffices for every slot to K = 2²⁰. The kill is in the whole-turn count of the error, from a sign the script
dropped when it held a kept middle as a slope. A slope fixes a pair only up to a half turn; a count of whole turns needs
the kept pair carried with its sign, or each kept step taken as the short one.

## Run 6 plan: run 5 with the kept step on one sheet (written 19 December 2026, after run 5, before run 6)

Run 5's V2 was killed by the whole-turn count. Run 6 is run 5's script with one change: in arm W the kept step between
two middles is taken as the short one (the pair negated when its first part is negative). Nothing else changes; the
predictions are run 5's V1 to V8 as written, V2 included, and the kills the same.

## Run 6 record

**Run 6 (19 December 2026; Tom: "yes, run ksc run 6"): nothing killed.** `runs/ksc/ksc6.py` (sha256 fa7e9b23…), output
`runs/ksc/run6.txt` (a576ba9f…); 13 s. Run 5's script with the one change planned (the kept step taken as the short one).

- No transcendental call in any cycle (trapped); 778,777 square roots, none in a read.
- V1 20/20, V2 20/20, V3 3/3, V4 20/20, V5 20/20, V6 80/80, V7 8/8, V8 23/23. Every slot as the angle route's, every
  (p, σ) as predicted (run 1's from two whole turns and −0.402 in the dead band to 0 and 0.000768 at K = 2²⁰), every
  writer's translation on the radians recorded in runs 1 to 3; float64 read every slot.

What stands: KSC runs 1 to 3 are reached on the read's own route, no arctangent in a read or a write, the slots by the
handover's signs (on the whole turn through the pair handover (x, y) ↦ (2xy, y² − x²)), the middles by square roots,
every error whole turns and a leftover slope. A whole-turn count needs the kept pair's sign: a slope alone fixes a pair
only up to a half turn (run 5's kill).

## Run 7 plan: a step that varies at random (written 19 December 2026, before any test seed is run)

Tom, offered a run with a randomly varying step after essay 54: "Plan random step run". Runs 3 and 4 varied the step by a
rule, smoothly or in blocks of a hundred, so a gear could settle between changes. Run 7 asks what each keeper holds when
the step is drawn at random, with and without memory in the play.

**Known beforehand** (cited, not claimed): runs 1 to 6; R1605 (the median is the read's, the mean the double vantage's);
R1628 (recovery goes to memory in the write, capacity in the read); the sign rule as a median finder (stochastic
approximation, Robbins and Monro 1951; the sign gradient's fixed point is the median, classical); noisy bisection does
not converge to the target (classical).

**The plays.** N = 1,000, t = 1/100 as before; the speed a_n drawn each act:
- **IID**: a_n uniform on {24/64, …, 40/64}, each act independent (`random.Random(seed)`, `randint(24, 40)/64`).
- **WALK**: a_1 = ½, then a_n = a_{n−1} ± 1/256, each sign even (`random() < 0.5`), reflected at 3/8 and 5/8.

**The keepers** (each as in runs 2 to 6, no arctangent: slots by the handover's signs, middles by inverse handovers,
gears by comparing fractions): the fixed thumb H = 1/128 with K = 2, 2⁷ and 2²⁰ equal-heat slots of the facing; the gears
on the slope: halving, re-opening, floored at 2⁻²⁴ and at 2⁻¹⁸. The error at N = 1,000 as whole turns p and leftover
slope σ (R1697).

**The statistic.** For each play and keeper, over the 40 test seeds (1 to 40): the lower median of the 40 errors, ordered
as the unwound leftover is (by p, then σ, through the key p + g/2, g = σ/(1 + |σ|), monotone and rational; no angle).
Reported beside it, not killed on: the share of seeds with p = 0, and the bits of the exact record against the count's.

**The bands** (R1668), from `runs/ksc/band7.py` (sha256 cd72b494…), output `runs/ksc/band7.txt` (d87899ba…), committed with
this plan: 8,000 band seeds a play (100000 + i, none a test seed), 200 groups of 40, float64 vectorised, the same keepers,
no arctangent; each band is the least and greatest group lower median over the 200 groups. With 14 bands, each at about
the 1-in-200 edges, the chance that one test median falls outside its band by chance alone is about 13%; a single kill at
an edge is read with that in mind, and it stands.

## Run 7 predictions

From the theory first, then the bands.

- **Q1. With no memory in the play, a gear keeps the median and loses the mean.** A one-bit gear that can let out is a
  sign rule, and a sign rule settles where the step is above as often as below: at the median of |s|. The whole is a
  sum, and a sum needs the mean. On IID the step slopes' mean exceeds their median by 0.000507 an act (worked out from
  the 17 speeds), so the re-opening and floored gears drift linearly, the per-act gaps composed by tangent addition to a
  leftover slope of about −0.55 at N = 1,000 (p = 0), with seed-to-seed spread from the gear's own wander. Bands:
  re-opening (0, −2.109) to (0, 0.4156), centre (0, −0.5348); floored 2⁻²⁴ (0, −2.038) to (0, 0.4034), centre
  (0, −0.5356); floored 2⁻¹⁸ (0, −1.000) to (0, −0.01514), centre (0, −0.5382).
- **Q2. With memory in the play, the gear follows.** On WALK the step drifts slowly and the gear's median tracks it; the
  error falls about a hundredfold. Bands: re-opening (0, −0.02551) to (0, 0.01428); floored 2⁻²⁴ (0, −0.02284) to
  (0, 0.01416); floored 2⁻¹⁸ (0, −0.01323) to (0, 0.004524).
- **Q3. Fixed slots at large K keep each step, whatever the play.** They hold log₂ K bits of every step's size, the gear
  one; at K = 2²⁰ the error is three to five orders below every gear's on both plays. Bands: IID K = 2⁷ (0, 0.01151) to
  (0, 0.01348), K = 2²⁰ (0, −2.194·10⁻⁶) to (0, −1.956·10⁻⁶); WALK K = 2⁷ (0, 9.810·10⁻⁵) to (0, 0.002438), K = 2²⁰
  (0, −1.989·10⁻⁶) to (0, −1.100·10⁻⁶). At K = 2 one bit of a fixed thumb is too coarse for either play: IID (+1, −0.9373)
  to (+1, −0.6191); WALK (−1, 7.019) to (+1, −0.06377).
- **Q4. The halving gear follows neither.** Bisection on noisy bits freezes on whatever its first bits said: IID (0, −2.268)
  to (0, 1.234); WALK (−1, 9.151) to (0, 0.9017).
- **Q5. No call.** Every transcendental function trapped while the cycles run, as in runs 5 and 6; none called; no root in
  a read.

## Run 7 kills

- Q1 to Q4: a test lower median outside its band (14 bands).
- Q5: any transcendental call, or a root in a read.

## What run 7 would show

If nothing is killed: with a step drawn at random, the one-bit cycle keeps what a read keeps, the median, and the whole
that needs the mean drifts away from it at the gap between them; a gear's memory pays only where the play has memory of
its own; and to keep a step with no memory, the read must hold more of it each act, K slots of its size. The work splits
as before (essay 54), and the split now follows the play: memory in the write for a play with memory, capacity in the
read for a play without. What it would not show: anything about measured streams (the plays are drawn), or a new number.

## Run 7 record

**Run 7 (19 December 2026; Tom: "yes"): nothing killed.** `runs/ksc/ksc7.py`, output `runs/ksc/run7.txt`; 84 s. Each test
median against its band from `band7.txt`.

- **Q5 held.** No transcendental call while the cycles ran; 65,001 square roots, all in middles, none in a read; no tie at
  320 bits.
- **Q1 held, 3/3 (IID).** Re-opening (0, −0.5952), floored 2⁻²⁴ (0, −0.5904), floored 2⁻¹⁸ (0, −0.5567): the gears keep
  the median and drift by the mean's excess, as the theory's −0.55 said. The spread across seeds is wide (a quarter of
  the seeds lose or gain a half turn under the two looser gears; none under the 2⁻¹⁸ floor).
- **Q2 held, 3/3 (WALK).** Re-opening (0, −0.00631), floored 2⁻²⁴ (0, −0.00838), floored 2⁻¹⁸ (0, −0.00935): about
  seventy to a hundred times smaller than on IID, every seed with p = 0.
- **Q3 held, 6/6.** Fixed thumb, IID: K = 2 (+1, −0.7373), K = 2⁷ (0, 0.01248), K = 2²⁰ (0, −2.097·10⁻⁶); WALK: K = 2
  (+1, −3.377), K = 2⁷ (0, 0.001703), K = 2²⁰ (0, −1.284·10⁻⁶). At K = 2²⁰ the error is five orders below the gears' on IID
  and three on the walk.
- **Q4 held, 2/2.** Halving: IID (0, −0.4582), WALK (0, −1.981); between a third and a half of the seeds a half turn off.
- **Reported, not killed:** the exact record took 20,290 bits on IID and 23,293 on the walk (lower median over seeds); the
  draws themselves need about 4,088 bits (1,000 draws of 17 values) and 1,000 bits (one sign an act). The rule that makes
  them, a seed and a generator, is shorter still, but it is the play's.

What stands: with a step drawn at random the one-bit cycle keeps the median and the whole drifts from it by the mean's
excess (R1605), so a gear's memory pays only where the play has memory of its own; a play with none is kept only by
holding more of each step in the read, K slots of its size (R1628). Reproductions of classical behaviour (the sign rule's
median, noisy bisection's failure) by the single vantage's route, no new number.

## Run 8 plan: the floor in the thumb's own units, under a zoom (written 19 December 2026, before the exact run)

Tom, offered "a floor set from the play's own scale" from essay 54's open questions: "yes". Runs 3 and 7 floored the gear's
step at 2⁻²⁴ and 2⁻¹⁸, numbers in the slope's units: amounts. A read has no size (R1635); the thumb's size only sets the
zoom (R226), and the engine's rule is that a new constant is a ratio of its unit, never an amount (R1449). Run 8 asks
what a floor carried as an amount costs when the play is zoomed, and what a floor carried as a ratio of the thumb keeps
and pays.

**Known beforehand** (cited, not claimed): run 3 (a floor bounds the lag of a jump; with no floor the thumb sinks to
202 bits and does not climb back); run 7; R1449; R226, R1635; the step sizes adapted by multiplication on the sign's
agreement (Rprop, Riedmiller and Braun 1993, its bounds amounts); LBR runs 2 to 4 (another session's floor on a thumb,
in seconds).

**The play.** Run 3's rough play (Thomas's step at t = 1/100, a = ½ for acts 1 to 100, ¼ for 101 to 200, and so on,
N = 1,000), zoomed: each step pair (x, y) becomes (x, z·y), so every step slope is multiplied by z, for z = 2⁻¹², 2⁻⁸,
2⁻⁴ and 1. Its slopes are 40/6001·z and 8/6001·z (about 0.0067 z and 0.0013 z), in fractions.

**The keepers.** One-bit gears on the slope, each started at H = 1/128 (the gear's pick, the same at every zoom):
- **reopen**, run 3's: H moves by d toward the bit, d from 1/256, halved on a flip, doubled after three moves the same way;
- **floor24**, **floor18**: reopen with d never below 2⁻²⁴, 2⁻¹⁸ (amounts, runs 3 and 7);
- **rel17**, **rel11**: reopen with d never below H·2⁻¹⁷, H·2⁻¹¹ (ratios of the thumb; at z = 1 near the two amounts);
- **log11**, **log7**: the gear in the log of the thumb: H times (1 + d) on a bit up and divided by (1 + d) on a bit down,
  d from ½, halved on a flip, doubled after three the same way, never below 2⁻¹¹, 2⁻⁷.
Each gear only compares the step's slope with its thumb, both fractions, so its bits are exact and its thumb a fraction.

**The error.** The leftover over acts 101 to 1,000, after the first block, so the gear's start is left out: the whole's
pairs against the kept steps' (1, −H), as whole turns p and leftover slope σ (R1697), and σ/z, the leftover in the zoomed
play's own units. Also the whole run at z = 1 for reopen and floor24, which are run 6's V7 values. And the thumb's size in
bits at act 1,000 (the larger of its numerator's and denominator's).

**The predicted values**, from `runs/ksc/pred8.py` (sha256 feb0c416…), output `runs/ksc/pred8.txt` (sha256 08d7030e…),
committed with this plan: the gears' thumbs in fractions, the leftover composed in float64 from them, no arctangent.
The deterministic play needs no band (R1668 is for statistics of draws).

## Run 8 predictions

The theory first: a keeper that carries no amount once it has started runs the zoomed copy of itself after it has found the
play's scale, so its σ/z is the same at every zoom, up to how far composing slopes departs from adding them (at z = 1 the
steps are below 0.0067, a part in a thousand). A floor carried as an amount is a different ratio of the thumb at each
zoom, so its σ/z moves with z; zoomed far enough in, the floor stands above the step itself and the gear cannot settle.
What being scale-free costs is held in the thumb: a floor of H·2⁻ᵠ multiplies the thumb by 1 ± 2⁻ᵠ, products that do not
cancel, so its fraction grows each act; the log gear's up and down are exact inverses and cancel.

Values (p, σ/z) over acts 101 to 1,000, at z = 2⁻¹², 2⁻⁸, 2⁻⁴, 1:

| keeper | 2⁻¹² | 2⁻⁸ | 2⁻⁴ | 1 | thumb bits at act 1,000 |
| --- | --- | --- | --- | --- | --- |
| reopen | (0, 2.66619) | (0, 2.66628) | (0, 2.69114) | (+1, −0.514847) | 204, 200, 202, 202 |
| floor24 | (0, 0.0497549) | (0, 0.104153) | (0, 0.120744) | (0, 0.208989) | 24, 22, 25, 20 |
| floor18 | (0, 3.69844) | (0, −0.0466806) | (0, 0.0475578) | (0, 0.0898405) | 19, 19, 18, 19 |
| rel17 | (0, 0.0487405) | (0, 0.0487405) | (0, 0.0487407) | (0, 0.0487805) | 5,755, 5,853, 5,951, 6,049 |
| rel11 | (0, −0.0290440) | (0, −0.0290464) | (0, −0.0290488) | (0, −0.0290570) | 6,217, 6,279, 6,341, 6,403 |
| log11 | (0, 0.0304122) | (0, 0.0784579) | (0, 0.0784586) | (0, 0.0308403) | 174, 183, 183, 191 |
| log7 | (0, −4.63700·10⁻⁵) | (0, −0.00164666) | (0, −0.00164665) | (0, −0.00664103) | 84, 86, 86, 80 |

- **Z1. A floor in the thumb's units holds under the zoom.** rel17 and rel11: σ/z the same at 2⁻¹², 2⁻⁸ and 2⁻⁴ to
  2·10⁻⁴ of itself, and at z = 1 to 10⁻³ (composition's departure from adding). reopen, with no floor, is scale-free too
  (2⁻¹² and 2⁻⁸ agree to 4·10⁻⁵) but sunk: at z = 1 it is a whole turn off.
- **Z2. A floor as an amount does not.** floor24's σ/z moves fourfold across the zooms (0.0498 to 0.209); floor18's
  changes sign, and at 2⁻¹² its floor (2⁻¹⁸, 3.8·10⁻⁶) stands above both steps (1.6·10⁻⁶ and 3.3·10⁻⁷), so the gear cannot
  settle: 3.70, seventy-eight times its value at 2⁻⁴.
- **Z3. The gear in the log of the thumb is not zoom-free here.** log11 and log7 agree at 2⁻⁸ and 2⁻⁴ to 10⁻⁵ but not at
  2⁻¹² or 1 (log7 is thirty-five times smaller at 2⁻¹² than at 2⁻⁸): its thumb stays on the values its start and its
  factors reach, which do not zoom with the play. Read from the numbers, not explained here. log7 has the smallest
  leftover at every zoom.
- **Z4. What it costs.** The amount floors keep the thumb at 18 to 25 bits; the floors in the thumb's units let it grow
  about six bits an act (5,755 to 6,403 bits at act 1,000); the log gears keep it at 80 to 191 bits; reopen's is
  run 3's sunk 200 to 204. A float64 thumb with no floor parts from the exact gear's bits on 156 to 197 of the 1,000 acts
  (it cannot hold a sinking thumb); every floored gear's float64 bits are the exact ones at every act.
- **Z5. The whole run at z = 1** is run 6's: reopen (+1, −0.517493), floor24 (0, 0.206809).
- **Z6. No call.** No transcendental function called while the cycles run, no square root at all, no tie between a
  step and a thumb.

## Run 8 kills

- Z1 to Z3, Z5: p other than stated, or σ/z more than 10⁻⁵ of itself from pred8.txt's value (the table rounds; the
  test is against the file).
- Z4: a thumb's bits other than pred8.txt's.
- Z6: a call, a root, or a tie.

## What run 8 would show

If nothing is killed: a floor carried as an amount ties the gear to one zoom of the play, so a play zoomed in or out is
kept differently, and far enough in not at all; a floor carried as a ratio of the thumb keeps the same leftover in the
play's own units at every zoom, the read having no size (R1635) and the keeper then none either; but the scale-free floor
pays in the record, its thumb growing about six bits an act, where the amount floor holds it near twenty. The gear in the
log of the thumb pays little in record and leaves the least leftover, but does not zoom with the play. What it would not
show: a random play under a zoom, a floor other than these, or why the log gear's values depend on the zoom.

## Run 8 record

**Run 8 (19 December 2026; Tom: "yes"): nothing killed.** `runs/ksc/ksc8.py` (sha256 60bcaeb1…), output
`runs/ksc/run8.txt` (sha256 ec7afcee…); 3 s. Each value against `pred8.txt`.

- **Z6 held.** No transcendental call while the cycles ran, no square root, no tie between a step and a thumb.
- **Z1 held, 12/12.** rel17 σ/z 0.0487405, 0.0487405, 0.0487407, 0.0487805; rel11 −0.0290440, −0.0290464, −0.0290488,
  −0.0290570: spread over the four zooms 8.2·10⁻⁴ and 4.5·10⁻⁴, over the three zoomed in 3.2·10⁻⁶ and 1.6·10⁻⁴. reopen
  2.66619, 2.66628, 2.69114 and at z = 1 (+1, −0.514847): scale-free while zoomed in (spread 0.0094), sunk.
- **Z2 held, 8/8.** floor24 0.0498, 0.104, 0.121, 0.209 (a factor 4.2); floor18 3.70, −0.0467, 0.0476, 0.0898.
- **Z3 held, 8/8.** log11 0.0304, 0.0785, 0.0785, 0.0308; log7 −4.64·10⁻⁵, −0.00165, −0.00165, −0.00664.
- **Z4 held, 28/28.** Thumb bits at act 1,000 as predicted (amount floors 18 to 25, ratio floors 5,755 to 6,403, log gears
  80 to 191, reopen 200 to 204); the float64 gear with no floor parts from the exact one's bits on 156 to 197 acts, every
  floored gear on none.
- **Z5 held, 2/2.** At z = 1 the whole run is run 6's: reopen (+1, −0.5174929), floor24 (0, 0.2068095).
- Every value as predicted to 2·10⁻⁹ (the leftover at 256 bits against float64's).

What stands: a floor carried as a ratio of the thumb holds the leftover in the play's own units whatever the zoom, so the
keeper, like the read, has no size; a floor carried as an amount keeps one zoom of the play and, zoomed far enough in,
none. Being scale-free is paid in the record, the thumb's fraction growing about six bits an act where an amount floor
holds it near twenty. The gear in the log of the thumb leaves the least and holds few bits but keeps the zoom it started
at; why is open. Reproductions of scale covariance by the single vantage's route, no new number.


## Run 9 plan: what a gear keeps of its start (written 19 December 2026, before the exact run)

Tom, offered a run on why the gear in the log of the thumb keeps the zoom it started at: "yes". Run 8 found the log gears'
leftover different at zooms 2⁻¹² and 1 than at 2⁻⁸ and 2⁻⁴, and the ratio floors' the same at all four. Worked out before
this plan (scratch, not committed; the numbers are in `pred9.txt`), two things change that reading:
- For a gear with no amount in it (reopen, the ratio floors, the log gears) every operation scales with the thumb, so
  zooming the play by z is the same as moving the gear's start by 1/z: a zoom is a move of the start.
- Run 8's zooms were all powers of two. The gears that add move the thumb by halvings and doublings, and they come out
  the same from starts a power of two apart; from other starts they do not. Run 8's "the same at every zoom" for the
  ratio floors held for those zooms, and it does not say the gear forgets its start.

So run 9 asks the question directly: from starts across one octave, what does each gear keep of where it started, and what
does keeping it or losing it cost?

**Known beforehand** (cited, not claimed): runs 3 and 8; R1631 (take any point, pick another: nothing selects the pair,
and the thumb is any value); R1628; a quantized integrator driven by a periodic input settling into a periodic orbit whose
phase depends on its start (classical in sigma-delta modulation and in digital filters' limit cycles).

**The play.** Run 3's rough play at z = 1 (a = ½ for acts 1 to 100, ¼ for 101 to 200, and so on, N = 1,000), period 200.

**The keepers.** Run 8's seven gears (reopen; floor24, floor18; rel17, rel11; log11, log7), each from 64 starts
H0 = 2⁻⁷(1 + j/64), j = 0 to 63, with the first step d0 = H0/2 for the gears that add (run 8's 1/256 at j = 0) and ½ for
the log gears. Each gear only compares the step's slope with its thumb, both fractions.

**The measures.** For each gear and start: the leftover over acts 101 to 1,000 as (p, σ) (R1697); the act from which the
thumb repeats with the play's period exactly (the thumb at act n + 200 equal, as a fraction, to the thumb at act n for
every n from there to 800), or never; the thumb's bits at act 1,000. And for each gear, whether the gear on the play
zoomed by z = 3/4 and 5/7 from H0 = 2⁻⁷ is z times the gear on the play from H0/z, at every act.

**The predicted values**, from `runs/ksc/pred9.py` (sha256 85a2ecbe…), output `runs/ksc/pred9.txt` (sha256 051317e5…),
committed with this plan: the gears in fractions, the leftover composed in float64 from them, no arctangent.

## Run 9 predictions

The theory first. A gear at its floor moves the thumb by a fixed amount (H ± f) or a fixed factor (H(1 + d) and
H/(1 + d)); either way a move up and a move down undo each other exactly, so on a periodic play the thumb falls into a
cycle of the play's period and stays there, as fractions, and which cycle it falls into is set by where it started: it
keeps its start for ever, and its record stays bounded. A floor that is a ratio of the thumb added to it moves the thumb by
H(1 ± 2⁻ᵠ), and up then down gives H(1 − 2⁻²ᵠ), not H: it never repeats, and its record grows. Not repeating does not
mean forgetting: how much of the start each keeps is read from the numbers.

Values over the 64 starts (each start's value is in `pred9.txt`):

| keeper | σ over starts (p) | range | repeats with the play | from act, at latest | thumb bits |
| --- | --- | --- | --- | --- | --- |
| reopen | −0.514847, every start (p = +1) | 4·10⁻⁹ | never | | 190 to 215 |
| floor24 | 0.186802 to 0.236975 (0) | 0.0502 | 64 of 64 | 66 | 20 to 31 |
| floor18 | 0.0881104 to 0.139510 (0) | 0.0514 | 64 of 64 | 38 | 19 to 25 |
| rel17 | 0.0487788 to 0.0541317 (0) | 0.00535 | never | | 5,839 to 6,105 |
| rel11 | −0.0372807 to −0.0183148 (0) | 0.0190 | never | | 6,342 to 6,485 |
| log11 | 0.0304195 to 0.0798188 (0) | 0.0494 | 64 of 64 | 45 | 157 to 209 |
| log7 | −0.0116760 to 0.0125357 (0) | 0.0242 | 64 of 64 | 124 | 64 to 90 |

- **W1. A floor whose moves undo each other repeats exactly and keeps its start.** floor24, floor18, log11 and log7: the
  thumb repeats with the play's period from act 124 at the latest, for every start, as fractions; the leftover ranges over
  the starts by 0.024 to 0.051; the record stays at 19 to 209 bits.
- **W2. The ratio floors never repeat, pay for it in the record, and still keep part of the start.** rel17 and rel11:
  never periodic; 5,839 to 6,485 bits at act 1,000; the leftover still ranges over the starts by 0.0054 (rel17, a tenth of
  its size) and 0.019 (rel11, two thirds of its size). Run 8's sameness across zooms was the power-of-two zooms', not a
  forgotten start.
- **W3. Unfloored, the gear sinks and forgets.** reopen: the same leftover from every start to 4·10⁻⁹, a whole turn off
  (p = +1), never periodic, 190 to 215 bits.
- **W4. A zoom is a move of the start.** For reopen, rel17, rel11, log11 and log7, the gear on the zoomed play is z times
  the gear on the play from the start moved by 1/z, at every act, for z = 3/4 and 5/7. For the amount floors it is not:
  floor24 parts at act 26 (z = 3/4) and 27 (5/7), floor18 at 16 and 18.
- **W5. No call.** No transcendental function called while the cycles run, no square root, no tie.

## Run 9 kills

- W1 to W3: any start's p other than pred9.txt's, or its σ further than 10⁻⁵ of itself (or 10⁻¹² where |σ| < 10⁻⁷) from
  pred9.txt's; any start's periodic-from act or thumb bits other than pred9.txt's.
- W4: any identity holding or failing other than stated, or failing at another act.
- W5: a call, a root, or a tie.

## What run 9 would show

If nothing is killed: a one-bit gear on a periodic play keeps where it started in exactly the gears whose record stays
bounded, because the moves that undo each other are what make it both repeat and remember; a gear that never repeats
pays about six bits an act and still remembers part of its start; only the gear that sinks forgets it, at the price of
a whole turn. The thumb is any value (R1631) and a write that follows the play carries that pick forward as a phase. For
gears with no amount a zoom is only a move of the start, so run 8's question (why the log gear keeps its zoom) becomes
this one; and run 8's reading that the ratio floor keeps "the same leftover at every zoom" holds for zooms by powers of
two only. What it would not show: a play that is not periodic, or a gear that forgets its start without paying in record.

## Run 9 record

**Run 9 (19 December 2026; Tom: "yes"): nothing killed.** `runs/ksc/ksc9.py` (sha256 a977d7a8…), output `runs/ksc/run9.txt`
(sha256 6f9a6898…); 20 s. Each start's values against `pred9.txt`, the largest relative gap 3.5·10⁻⁹.

- **W5 held.** No transcendental call while the cycles ran, no square root, no tie.
- **W1 held, 4/4.** floor24, floor18, log11, log7 repeat with the play's period exactly, as fractions, from every one of
  the 64 starts (from act 66, 38, 45, 124 at the latest); the leftover ranges over the starts by 0.0502, 0.0514, 0.0494,
  0.0242; the thumb stays at 19 to 209 bits.
- **W2 held, 2/2.** rel17 and rel11 never repeat; 5,839 to 6,485 bits; the leftover still ranges over the starts by
  0.00535 (0.0488 to 0.0541) and 0.0190 (−0.0373 to −0.0183).
- **W3 held.** reopen: −0.514847 from every start to 4·10⁻⁹, a whole turn off, never repeating, 190 to 215 bits.
- **W4 held, 14/14.** For the five gears with no amount the gear on the play zoomed by 3/4 or 5/7 is, at every act, that
  factor times the gear on the play from the start moved the other way; the amount floors part at acts 26, 27 (2⁻²⁴) and
  16, 18 (2⁻¹⁸).

What stands: on a periodic play a one-bit gear whose moves up and down undo each other (a floor as an amount, or the gear
in the log of the thumb) falls into an exact cycle of the play's period and carries its start for ever as which cycle,
its record bounded; a floor as a ratio of the thumb never repeats, pays about six bits an act, and still keeps part of its
start; only the unfloored gear forgets its start, by sinking, a whole turn off. For a gear with no amount a zoom is a move
of the start, so the log gear's dependence on the zoom (run 8, Z3) is its dependence on the start. Reproductions of a
quantized loop's periodic orbits and their start-dependent phase (sigma-delta modulators, digital filters' limit cycles)
by the single vantage's route, no new number.

## Run 8's reading corrected (19 December 2026, after run 9)

Run 8's record says the ratio floors keep "the same leftover in the play's own units at every zoom", and its "What
stands" that such a keeper "like the read, has no size". Its numbers stand; the reading went past them. Run 8's zooms
were all powers of two, and the gears that add move by halvings and doublings, so starts a power of two apart come out
the same; from other starts the ratio floors' leftover varies by a tenth (rel17) to two thirds (rel11) of itself (run 9,
W2). What the ratio floor has, with every gear without an amount, is that a zoom is a move of its start (W4): it has no
size, and it does not forget where it started. The run 8 record is left as written, per the rules; this section and run 9
correct its reading.

