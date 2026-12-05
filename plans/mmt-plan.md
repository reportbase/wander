# MMT: median-like or mean-like, predicted from a system's structure

4 Dec 2026, SPN R1461. Tom: "yes", to the test *Reads and Writes*' "Start here" names (R1438: "from a process's structure,
acting on what is present or on an accumulated record, predict beforehand whether it behaves median-like or mean-like, then
compare"), with three refinements from a Gemini review taken where Claude agrees (R863): a finite first moment, not
"bounded"; the two axes interlocked (a compressed history carries only a mean; an open vantage facing a horizon holds only
a median); and a test with teeth, on engineered systems whose behaviour is not fixed by their definitions, not on
conservation laws (momentum and mass are sums by definition, so "mean-like" could not fail there) and not on biology
(R261: the papers claim what a reader should do, not what readers do).

**Status: run 1 (5 Dec 2026).** The predictions above "Runs" are as written on 4 Dec.

## The claim under test

A system's own structure says which statistic it tracks, before any data:

- **Present, facing an open horizon** (its input a ratio or a direction with no natural size, read as it arrives): it can
  hold a median-like centre and no mean. A mean-like tracker fed such a signal does not settle.
- **A compressed record of writes** (fixed memory, a summary carried forward): it can carry only a mean-like centre. A
  median-like tracker given fixed memory K on a growing stream keeps an error floor set by K, not by the count.

## Cases

Each is simulated (seeded) or computed exactly; no hardware. Each has its structure named and its prediction written here
before its code exists.

1. **Crossing A: a running mean on an open ratio.** The input a stream of ratios v/h of two independent zero-centred
   normals (a Cauchy direction, the open horizon). Trackers: the running mean, the running median (exact, all kept), and an
   exponential moving average. *Prediction:* the running mean's spread about the true centre does not shrink with the count
   N (its interquartile range at N = 10⁴ within 20% of its value at N = 10); the median's shrinks as N^(−1/2) (slope −0.5 ±
   0.05 on a log–log fit, N from 10² to 10⁵); the moving average's spread stays at a floor set by its time constant, never
   below a single sample's scaled by that constant (classical: the Cauchy is stable; stated so the run can check its code).
2. **Crossing B: an online median with fixed memory K on a growing stream of finite-moment amounts.** The input normal or
   exponential amounts. Trackers: the running mean (sum and count), and an online median keeping K values (a reservoir of K,
   and the P² estimator, Jain and Chlamtac 1985). *Prediction:* the running mean's error falls as N^(−1/2); each
   fixed-memory median's error stops falling past N ≈ K² (a floor within a factor 3 of its value at N = K² from there to
   N = 100·K²) for K = 16, 64, 256. Killed if a fixed-K median keeps improving as N^(−1/2) past 10·K².
3. **An automatic gain control loop, two detectors.** A loop that holds an output level by dividing by a running estimate
   of its input's size; its detector either averages the input's magnitude (an RMS or mean-absolute detector, the usual
   design) or tracks the log of it and steers to its corner (a log detector). The input: a carrier whose amplitude is
   scaled by a heavy-tailed factor (a Cauchy ratio, an open horizon) or by a finite-moment one (lognormal with σ = 0.5).
   *Prediction, from structure:* with the heavy-tailed scaling the mean-absolute loop's gain does not settle (its spread over
   windows of 10³ samples does not fall as windows lengthen), the log loop's does (spread falling as window^(−1/2)); with
   the finite-moment scaling both settle. Killed if the mean-absolute loop settles under the heavy-tailed input, or the log
   loop does not.
4. **A phase-locked loop on a phase read as a direction.** A first-order loop locking to a carrier whose phase noise is a
   wrapped Cauchy (a direction with heavy tails) or a wrapped normal of the same median spread. Two phase detectors: the
   usual mixer (its output the sine of the error, a projection, mean-like in the error's sine) and a sign detector (a
   bang-bang detector, its lock point the median of the error). *Prediction:* under the wrapped Cauchy the sign detector's
   lock sits within 0.05 rad of the true phase and the mixer's is spread at least twice as wide over 100 seeded runs; under
   the wrapped normal the two within 30% of each other. Killed if the mixer is not at least twice as wide under the wrapped
   Cauchy.

## What would count, and what would not

The cases are built so the prediction comes from the structure (what the system holds, and whether its input faces an open
horizon), not from the statistic's definition. Cases 1 and 2 are classical (the Cauchy's stability; streaming quantiles'
memory) and are checks of the set-up and the code as much as tests; cases 3 and 4 are the ones that could surprise, since
engineers choose detectors for many reasons. Whatever comes out, nothing here is new physics or new statistics; the test
is of the sorting: whether "present facing a horizon" and "compressed record" pick the right statistic beforehand.

## Runs

### Run 1: how the plan's words are read (written 5 Dec, before any output; Tom: "1", to "run MMT")

`runs/mmt/mmt.py`, seeded, numpy and numba. Where the plan left a choice open:

- A spread is an interquartile range over seeds (or windows); "settles" is a log–log slope of the spread near −½.
- Case 1: 400 seeds, N = 10 … 10⁵. The moving average has time constants 10, 100 and 1,000, read after 20 of them. "A
  floor set by its time constant" is taken to mean the three floors differ by more than 20%; "never below a single
  sample's scaled by that constant" as never below 2/τ (2 is one standard Cauchy draw's interquartile range).
- Case 2: the reservoir at count N is a uniform K-subset of the first N (what reservoir sampling holds on an iid stream),
  its median's root-mean-square error at N = K/4·K … 100·K², 200 seeds (60 for K = 256). P² keeps five markers, not K, so
  it is run once as fixed memory 5, N to 10⁶, 100 seeds. The kill ("a fixed-K median keeps improving as N^(−½) past
  10·K²") is read as a slope of −0.45 or steeper.
- Case 3: each loop's settled gain over a window of W samples, 1/mean|x| for the mean-absolute detector and
  1/exp(mean ln|x|) for the log detector, 200 windows each at W = 10³, 10⁴, 10⁵. "Does not fall" is a slope of the
  log-gain's spread shallower than −0.25; "falls as window^(−½)" a slope within 0.1 of −0.5.
- Case 4: true phase 0, wrapped Cauchy γ = 0.5, the wrapped normal's σ set so its median |error| equals the wrapped
  Cauchy's; loop gain μ = 0.01, 20,000 steps, the lock point the loop's mean over the second half; 100 runs. "Sits within
  0.05 rad" is read as every run's lock within 0.05; "spread" as the standard deviation over runs.

### Run 1: results (5 Dec)

Outputs in `runs/mmt/run1-c14.txt`, `run1-c2.txt`, `run1-c3.txt`, `mmt-out.json`. Cases 1, 3 and 4 run in seconds, case 2
in about twelve minutes.

- **Case 1, not killed in its letter; its moving-average clause false in substance.** The running mean's spread stayed
  flat (IQR 2.18 at N = 10, 1.86 at 10⁴, 1.96 at 10⁵); the running median's fell with slope −0.479 (10² to 10⁵). The
  moving average's floor was 2.06, 1.67 and 1.81 at τ = 10, 100 and 1,000, so my 20% test for "set by its time constant"
  passed (ratio 1.23). That is sampling noise: a moving average of standard Cauchy draws is exactly a Cauchy of scale equal
  to the sum of its weights, 1 − (1 − 1/τ)^(20τ), within 10⁻⁸ of 1 at every τ here, so its IQR is 2 whatever τ is. The
  plan's clause was wrong and my measure let noise pass it.
- **Case 2, killed.** The running mean fell as N^(−½) (slopes −0.495 to −0.507); the reservoir's median floored past K²
  for K = 16, 64, 256 on both streams (slopes past K² between −0.024 and +0.021). The reservoir's floor is its
  construction: on an iid stream a reservoir is K iid draws, so its median's error is the K-sample median's, never mind N.
  P², five numbers of fixed memory, did not floor: its error fell from 0.139 at N = 10² to 0.00119 at 10⁶ (normal, slope
  −0.518) and from 0.107 to 0.00102 (exponential, −0.490). A compressed record carried a median, narrowing as N^(−½).
- **Case 3, not killed.** Under the Cauchy-scaled amplitude the mean-absolute loop's log-gain spread fell only from 0.468
  to 0.329 over windows of 10³ to 10⁵ (slope −0.077); the log loop's fell as −0.498. Under the lognormal both settled
  (−0.524, −0.543).
- **Case 4, killed.** Under the wrapped Cauchy the sign detector held every lock within 0.0213 rad, but the mixer's
  spread was only 1.12 times the sign detector's (sd 0.0093 against 0.0083), not twice; under the wrapped normal the ratio
  was 0.80, within 30%.

**Post hoc.**

- Case 4's kill is my set-up, by the plan's own rule: a phase is a direction on a closed circle, so it faces no open
  horizon (on a circle the horizon closes and a mean returns, HZT's H5). The mixer acts on sin e, which is bounded, so a
  wrapped Cauchy's wild errors arrive bounded and the mixer is not ruined. The structure rule, applied properly, predicted
  no large gap; I wrote the case as if a heavy tail alone were an open horizon. Untested: a detector acting on the
  unbounded chart (tan e) would be the open-horizon case.
- Case 2's kill is substantive, and it reaches the paper. *Reads and Writes*' "Start here" says "a compressed history of
  writes can carry only a mean". P² is Robbins and Monro's kind of tracker (stochastic approximation; the papers' archived
  OFS §7.6 named "a median in two registers"), and it carries a median in five numbers whose error falls as N^(−½) on a
  stationary stream. What stays true: an exact median of a history needs memory growing with it (Munro and Paterson), and a
  running mean is exact in two numbers whatever the order of the stream. Untested candidate for the corrected line: a
  compressed record carries the mean exactly and in any order; it carries a median only approximately, and only while the
  stream holds still (P²'s markers, adjusted by counts, follow the order the values came in). A run with a drifting or
  adversarially ordered stream would test it.
- So of the plan's two interlocked axes, the present-facing-a-horizon half held where it applied (cases 1 and 3), and the
  compressed-record half failed (case 2).

### Run 2 predictions (5 Dec, written before any code ran; Tom: "Yes", to testing run 1's candidate line)

Run 1's candidate for the corrected line: a compressed record carries the mean exactly and in any order; it carries a
median only approximately, and only while the stream holds still. Run 2 puts fixed-memory medians on streams that do
not hold still. The target is the record's own median (the exact median of every value so far), so the question is what
a fixed memory carries of the history, not of a moving present.

Streams, N = 10⁶ values each, 50 seeds, checked at N = 10², 10³, 10⁴, 10⁵, 10⁶:
(a) iid standard normal (run 1's control); (b) a slow drift, standard normal plus a line rising 4 over the stream;
(c) two blocks, the first half N(−2, 1), the second N(+2, 1); (d) the same iid normal values presented in ascending order.

Trackers: the running mean (sum and count, against the record's exact mean); P² (five numbers); a reservoir of K = 256
values (a uniform K-subset of all values so far, drawn by reservoir sampling as the stream arrives).

- **M1.** The running mean equals the record's mean to 10⁻⁹ (relative to the stream's spread) on every stream and seed.
- **M2.** P²'s error against the record's median falls as N^(−½) on (a) (slope within 0.1 of −0.5), and does not on (b),
  (c), (d): at N = 10⁶ its root-mean-square error is at least 0.05 on each, and its slope from 10⁴ to 10⁶ shallower than
  −0.25. Killed if P² narrows like N^(−½) (slope −0.4 or steeper) on any of (b), (c), (d).
- **M3.** The reservoir's error against the record's median has the same floor on all four streams, near the K-sample
  median's error for the record's own spread (within a factor 2 of 1.2533·σ_record/√K at the record's median density,
  read off the record), and does not narrow past N = 10⁴. Killed if its error on (b), (c) or (d) differs from (a)'s,
  scaled by the record's density, by more than a factor 2.

If M2 and M3 hold, the corrected line is: a fixed memory carries the mean exactly in any order; a median it carries
either narrowing only on a stream that holds still (a tracker like P²), or in any order but only to a floor set by the
memory (a reservoir, which needs its own random draws).

### Run 2: results (5 Dec)

`runs/mmt/mmt2.py`, output `runs/mmt/run2.txt` and `mmt2-out.json`, fifteen seconds. Errors are root-mean-square over 50
seeds against the record's own median (or mean).

- **M1, not killed.** The running mean matched the record's mean to 1.4·10⁻¹⁶ (iid) and at most 8.4·10⁻¹⁴ (ascending), in
  the stream's spread.
- **M2, killed in its letter by two clauses; its kill condition not met, the substance holding.** On the iid stream P²'s
  error fell from 0.058 at N = 10² to 1.06·10⁻⁴ at 10⁶, slope −0.69: it narrowed faster than N^(−½), outside my
  ±0.1 band (it tracks the record's own median, which is itself an N^(−½) estimate, so the two errors partly cancel; my
  band was the population's rate, the wrong one). On the drift its error fell to 0.0023 at 10⁴ and then grew, to 0.042 at
  10⁶ (slope +0.63 from 10⁴), under my 0.05 floor. On the blocks it rose to 0.181 at 10⁶ (+0.93), on the ascending stream
  stayed near 0.1 throughout (0.061 to 0.114). On no stream that did not hold still did P² narrow (the kill was slope
  −0.4 or steeper; the steepest was +0.055).
- **M3, not killed.** The reservoir's error over the K-sample median's expected error (1/(2f√K), f the record's density at
  its median) was 1.03, 1.14, 0.78 and 0.90 at N = 10⁶ on the four streams, and no stream narrowed past 10⁴. Its error
  grows with N on the three that do not hold still only because their records spread out (on the blocks 0.45, expected
  0.58).
- The first checkpoint (N = 10², under K) is left out of the verdicts: the reservoir then holds every value.

**The corrected line**, now in *Reads and Writes*' "Start here" and §1 and in essay 37: a fixed memory carries the mean
exactly, in two numbers and in any order; a median it carries only approximately, narrowing with the count (P²) only while
the stream holds still, or in any order (a reservoir, with its own random draws) only to a floor set by the memory.
