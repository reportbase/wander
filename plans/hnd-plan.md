# HND: the handover's route to a write, on a measured play

*Plan, predictions and kills written 19 December 2026, before the run's scripts (`runs/hnd/hnd.py`,
`runs/hnd/hnd_data.py`) and before any measured point of the paper below was read (Claude; Tom: "what's next", then,
to the proposal of this test, "yes"). The code was checked free first (no `plans/hnd-plan.md`, no `runs/hnd/`, no HND
in SPN; HOV, the handover's guarantee, is another test). Nothing above the "Runs" line is edited after a run. It is a
test under R1696: it puts the cycle's second route to a write, the paint moved, through a measured play, and measures
what each read holds, what the pivot moved adds to it and what the write costs, against the double vantage's own
measure of the same record.*

*Declared beforehand, so the predictions are read fairly.*
- One paper is used. Higgins, Berry, Bartlett, Wiseman and Pryde (2007), "Entanglement-free Heisenberg-limited phase
  estimation", *Nature* 450, 393, arXiv 0709.2996 (its source: one TeX file and four PDF figures; the e-print's
  sha256 d4124cedc34e63f57fa5f433d662d8c58d2b146ef2240f408848f755141ecfab).
- Read: the whole TeX, so the authors' scheme, their theory and every number they state. Seen: the stages p = 2^K,
  2^(K−1), …, 1 with M photons a stage and N = M(2^(K+1) − 1) passes; the feedback random for the first photon and
  after it chosen "to minimize the expected phase variance after the next detection"; M = 1 Kitaev's algorithm;
  M = 1 and M = 6 measured for K = 0 to 5, with a "standard" scheme of N single passes at the M = 6 series' N (6,
  18, 42, 90, 186, 378); 1,000 estimates a point; the error measure, Holevo's variance; the exact variances
  2/N + 1/N² (M = 1) and 2/N (M = 2); the limit tan(π/(N + 2)); M = 6's 1.56π/N at large N, from the authors'
  simulation; the limit's scaling reached for M ≥ 4; the contrasts, "all above 98.1% and typically above 99.6%" to
  16 passes and "95.4%" at 32, "leading to higher than expected standard deviations for the N = 378 case"; at
  N = 378 "4,333 resources would be required using standard techniques" and a "variance more than 10 dB below the
  standard quantum limit"; small phase shifts of the wave plates that grew with the passes, "easily modelled"; and
  the authors' own remark that with M = 1 a confidence interval narrows as 2^(−K) while the standard deviation does
  not, because of the "broad wings" of the estimate's spread.
- No figure file was opened. Of Fig. 4, the results, only its kind was looked at: one page of drawn paths, no
  picture inside it.
- So the predictions on stated numbers (X5, S1) are not blind, and the predictions on the figure's points (M1 to
  M5) are blind to the points and not to the authors' theory, which is the same arithmetic.
- From memory, before the TeX was read, the scheme was recalled with M changing from stage to stage. That is a later
  paper of the same group (2009, from memory and not checked). It is not used.
- A second candidate, Peaudecerf et al. (2014), *Physical Review Letters* 112, 080401, the same route taken on
  QND's own cavity, was found by title only. No e-print of it was found, so it is not used.
- The scheme was rebuilt before this plan, as `runs/hnd/kit.py`: one read, the feedback rule, a stage's halving, the
  estimate, Holevo's variance, and an enumeration of every record. The feedback rule is the authors' sentence put
  as: the pivot that makes the expected sharpness of the stage's turn the greatest. A first simulator was too slow
  and was stopped; the second holds the record only at multiples of the stage's passes. It was checked against the
  two exact variances the paper states (worst difference 10⁻¹⁰), so those two are not predictions.
- `runs/hnd/bands.py` was written and run before this plan and reads no measured value. Its output,
  `runs/hnd/bands.txt`, is the source of every band below (R1668) and is committed with the plan.
- Arithmetic done by machine before this plan (scratch, floating point, not recorded as a run): the numbers under
  "Worked out before the run" and "Sizes"; the first form of each is what stands there, and none was changed to fit
  another.
- draw's labs were searched for an earlier answer (binary digits, angle doubling, Fejér, phase estimation): none.
  Here HOV, UNQ, BYS and CBU hold the handover in exact arithmetic, on a slope read by its sign; QND put the other
  route, the pivot moved, through a measured play. None reads the handover's route through a share.
- Assumed, and said so where it bears: the record is kept at full contrast whatever the reads' contrast (the paper's
  theory "assumes 100% visibility"; what the authors' processor did is not stated); the wave plates' phase shifts
  are left out.

## The question

*Reads and Writes* §4 names two ways reads are synthesized into a write, the pivot moved and the paint moved, and §5
shows them keep one slot (HOV, BYS). QND measured the first alone: a cavity's photon number written by 110 reads at
four pivots, 0.176 bits a read. The paper it read names the second, a turn halved from read to read, "each atom
providing a bit". Higgins et al. take it: one photon reads a turn stretched p times, p halved from stage to stage,
the pivot moved by what the earlier stages kept.

1. What does a read hold on the handover's route, and how many reads does a write of L slots cost?
2. What does the pivot moved add? On a slope read by its sign (§5) the digits come first digit first, with no pivot
   moved. Here a read is a share, not a sign.
3. What is left over when a slot is kept, and how do the read's measure of it (the median) and the double vantage's
   (a mean, Holevo's) fall as the reads double?
4. Do the measured deviations lie where the rebuilt scheme puts them?

## Letters and the model

- **The play.** A photon is a pair on two ways (DCH, ERA). One way is turned by φ each pass, the play's own number,
  unknown, a writer's angle. After p passes and a feedback Φ on the other way the pair is read at K = 2, which of
  two detectors.
- **The read.** With a the half-slope of the turn pφ − Φ (the writer's a = tan((pφ − Φ)/2)), the first outcome has
  the heat 1/(1 + a²) and the second a²/(1 + a²): the stage's shares at slope a. With contrast q they are
  (1 ± q·(1 − a²)/(1 + a²))/2. A read is certain only at home, a = 0, and at the horizon.
- **The paint moved.** A pass more turns the paint by tangent addition; p doubled is a ↦ a ⊕ a = 2a/(1 − a²), the
  handover on the focused slot (§5).
- **The pivot moved.** The feedback of half-slope f takes a to a ⊖ f = (a − f)/(1 + af), tangent addition again
  (R1595).
- **The cost.** N, the passes: M reads at each of p = 2^K, …, 2, 1 is N = M(2^(K+1) − 1). With M = 1 the reads are
  K + 1 and N = L − 1, L = 2^(K+1).
- **The slots.** L slots even in the writer's turn, edge m at the turn 2πm/L. They are the play's layout, not the
  stage's (R1695).
- **What is left over.** u, the half-slope of the turn from the slot kept to the paint. The sharpness S is the mean
  of (1 − u²)/(1 + u²). Holevo's variance is V_H = S⁻² − 1 = (1 − S²)/S²: the square of the slope of the pair
  (S, √(1 − S²)), so the deviation √V_H is a leftover slope (R1697).

## Worked out before the run

- **X1, last digit first, and the pivot moved is what makes a read a bit.** With the paint on an edge m and one read
  a stage, the first read (p = L/2) is at home when m is even and at the horizon when it is odd: certain, and it
  holds m's last digit. With the pivot moved by the digits kept, each later read is again at home or at the
  horizon. So K + 1 reads hold K + 1 bits, a bit a read, the digits last first. With no pivot moved the same reads,
  in any order, hold fewer: 1.5 bits of 2 (L = 4), 1.9496 of 3, 2.3931 of 4, 3.2786 of 6. In §5 a slope is read by
  its sign, certain everywhere, and the digits come first digit first with no pivot moved; a share is certain only
  at home and at the horizon, and the pivot moved is what brings each read there.
- **X2, off an edge: the product of the heats along the handover's orbit.** With the paint a leftover half-slope u
  from an edge, the chance that this edge's slot is kept is Π 1/(1 + u_j²) over j = 0 to K, u_0 = u and
  u_(j+1) = u_j ⊕ u_j. In closed form it is U²(1 + u²)/(L²u²(1 + U²)), U = u_(K+1). Over the L slots the chances
  sum to 1. (In the writer's chart this is Fejér's kernel, classical.)
- **X3, the sharpness is N/(N + 1).** Over paint even in the writer's turn, S = (L − 1)/L exactly. So V_H =
  (2N + 1)/N², the paper's 2/N + 1/N²: the pair (N, √(2N + 1)) on the hypotenuse N + 1.
- **X4, the median and the mean part.** The leftover half-slope has the weight U²/(πLu²(1 + U²)) du: flat near
  home, an inverse-square tail between 1/L and L, cut off past L.
  - The nearest edge is kept in 0.7737 of the records, and one within a slot and a half in 0.9311.
  - The median of |u| falls as 1/L: 0.2705 of a slot's width (L·u → 0.8498).
  - The mean of |u| falls as (ln L)/L: 0.6366, 0.4244, 0.2668, 0.1609, 0.0540, 0.01695, 0.005099 at L = 2, 4, 8,
    16, 64, 256, 1024.
  - The mean of u² does not fall: it is 1 exactly, at every L.
  - The double vantage's measure caps the slope: the mean of u²/(1 + u²) is 1/(2L) exactly, which is X3. It falls
    as 1/L, the scaling of N single reads, where the median's square falls as 1/L².
  - The tail: x·L·P(|u| > x) → 1/π for 1/L ≪ x ≪ L.
  - The record of K + 1 reads holds K + 1 − 1.2199 bits about the slot at large L (1.957 of 3 at L = 8, 4.803 of 6,
    8.782 of 10): a bit a read, less a fixed 1.22.
- **X5, the rebuilt scheme** (not blind). Enumerated over every record it gives (2N + 1)/N² for M = 1 and 2/N for
  M = 2. Simulated at M = 6 its deviation is 0.93, 1.23, 1.39, 1.48, 1.49, 1.54 times π/N at N = 6 to 378, on the
  way to the paper's 1.56.

## Predictions and kills

The exact part, `runs/hnd/hnd.py`. Slot numbers and turns in integers, heats along an orbit in fractions with a
slope held as a pair (so the horizon is a pair like any other), sums over slots and over the paint by 40-digit
arithmetic where a slot's edge is not a fraction; the writer's trigonometry only there, marked.

- **X1.** For L = 2 to 1024 and every edge m: with the pivot moved, every read's heat is 0 or 1 and the digits kept
  are m's, last first. *Kill:* any read between, any m not recovered. With no pivot moved: the four numbers above.
  *Kill:* any differs by more than 0.0002.
- **X2.** For 400 rational u and K + 1 = 1 to 8: the product equals the closed form. *Kill:* any not equal as
  fractions. For 20 offsets and L to 256: the chances sum to 1. *Kill:* off by more than 10⁻³⁰.
- **X3.** For K + 1 = 1 to 10: the product of the heats, multiplied out as a polynomial in fractions, has the
  sharpness (L − 1)/L. *Kill:* any not equal.
- **X4.** For L = 2 to 1024: the mean of u² is 1, by whole-number polynomial division, and the mean of u²/(1 + u²)
  is 1/(2L). *Kill:* any not equal. By quadrature: the nearest edge's share 0.77631, 0.77374, 0.77370 at L = 8, 64,
  1024 and the median 0.27012, 0.27049, 0.27049 slot widths (*kill:* any off by more than 0.00002); the seven means
  of |u| (*kill:* any off by more than 1 part in 1,000); x·L·P(|u| > x) at x = 1, L = 1024 within 0.001 of 1/π; the
  bits short of K + 1, 1.0433, 1.1974, 1.2185 at L = 8, 64, 1024 (*kill:* any off by more than 0.0002).
- **X5** (not blind). `kit.exact` gives (2N + 1)/N² for M = 1, K = 0 to 5, and 2/N for M = 2, K = 0 to 4. *Kill:*
  any off by more than 10⁻⁸. At M = 6 and K = 8 (N = 3,066), 200,000 simulated estimates: √V_H·N/π between 1.50
  and 1.62. *Kill:* outside.

The measured part, `runs/hnd/hnd_data.py`, reads Fig. 4's file. Its points are taken as the file writes them: a
marker's place is the middle of its drawn path, an axis is fixed by its tick marks and their labels, and a point's
series by the figure's own key or caption. A point is matched to its N; if the eighteen points (or however many the
figure draws) cannot be matched to the stated N within 2% on the logarithmic axis, the reading has failed and the
measured part is "not testable", neither held nor killed. The quantity drawn is taken as the figure labels it; if it
is not Holevo's standard deviation it is turned to it by the label's own relation, recorded. One part in 100 is
added to each band's ends for the reading.

Each point's band is from the 1% point of simulated samples of 1,000 estimates at full contrast to the 99% point at
the lowest stated contrast (0.981 to 16 passes, 0.954 at 32), from `runs/hnd/bands.txt`, tabled under "Sizes".

- **M1, one read a digit** (the M = 1 series, N = 1, 3, 7, 15, 31, 63): each point in its band. *Kill:* two or more
  outside.
- **M2, six reads a digit** (the M = 6 series, N = 6, 18, 42, 90, 186, 378): each point in its band. *Kill:* two or
  more outside.
- **M3, N single reads** (the standard series, the same N): each point in its band. *Kill:* two or more outside.
- **M4, the slopes.** The slope of ln √V_H on ln N across each series' points, inside its simulated band (under
  "Sizes"), and M = 6's steeper than the standard series' by more than 0.15. *Kill:* a slope outside its band; the
  difference under 0.15.
- **M5, the sharper band.** At least four of each series' six points between the 1% point at full contrast and the
  99% point at the typical contrasts. *Kill:* a series with three or more outside.

A stated number, not blind:

- **S1.** "4,333 resources … using standard techniques" at N = 378, read as 1/V_H, puts the measured deviation there
  at 0.01519, which is 1.83π/N and 10.6 dB under 1/N. *Kill:* 0.01519 outside the sharper band at N = 378 (0.0118
  to 0.0196; it is inside, both numbers seen, so this is a check and not a prediction).

Reported only: the bits a read holds by each route (QND's 0.176 and 0.45 at full contrast against this route's);
√V_H·N/π for M = 1, 2, 3, 4, 6 as K grows, by simulation; the median and the 90% point of the leftover against the
deviation for M = 1 and M = 6; first digit first with the pivot moved, the bits held; the paper's limit
tan(π/(N + 2)) beside the first edge of the stage's (N + 2)/2 slots, tan(π/2K) at K = (N + 2)/2 (R1629), one form,
nothing measured.

## Sizes

The simulated deviations √V_H of 1,000 estimates (`runs/hnd/bands.txt`: 400 samples a point for the two series
with feedback, 200 for the standard one; seeds from 20261219; 17 minutes on four processes). "Typical" is contrast
0.996 to 16 passes and 0.954 at 32; "lowest" is 0.981 and 0.954. The band is from the 1% point at full contrast to
the 99% point at the lowest; the sharper band ends at the 99% point at the typical.

| series | N | median, full | median, typical | band | sharper band ends |
| --- | --- | --- | --- | --- | --- |
| M = 1 | 1 | 1.7268 | 1.7467 | 1.5859 to 1.9685 | 1.9283 |
| | 3 | 0.8829 | 0.8914 | 0.8011 to 1.0254 | 0.9883 |
| | 7 | 0.5535 | 0.5677 | 0.4985 to 0.6973 | 0.6463 |
| | 15 | 0.3745 | 0.3916 | 0.3148 to 0.5292 | 0.4477 |
| | 31 | 0.2564 | 0.2796 | 0.1990 to 0.4431 | 0.3503 |
| | 63 | 0.1776 | 0.2219 | 0.1314 to 0.3992 | 0.2785 |
| M = 6 | 6 | 0.4815 | 0.4888 | 0.4540 to 0.5415 | 0.5199 |
| | 18 | 0.2148 | 0.2170 | 0.1991 to 0.2518 | 0.2422 |
| | 42 | 0.1028 | 0.1046 | 0.0952 to 0.1477 | 0.1265 |
| | 90 | 0.0508 | 0.0517 | 0.0472 to 0.0908 | 0.0715 |
| | 186 | 0.0254 | 0.0261 | 0.0236 to 0.0735 | 0.0382 |
| | 378 | 0.0127 | 0.0140 | 0.0118 to 0.0663 | 0.0196 |
| standard | 6 | 0.5330 | 0.5388 | 0.4959 to 0.6051 | 0.5821 |
| | 18 | 0.2719 | 0.2731 | 0.2575 to 0.3002 | 0.2874 |
| | 42 | 0.1684 | 0.1706 | 0.1584 to 0.1920 | 0.1808 |
| | 90 | 0.1115 | 0.1137 | 0.1064 to 0.1288 | 0.1196 |
| | 186 | 0.0761 | 0.0785 | 0.0726 to 0.0919 | 0.0824 |
| | 378 | 0.0527 | 0.0549 | 0.0503 to 0.0652 | 0.0577 |

The exact deviations at M = 1, √(2N + 1)/N: 1.7321, 0.8819, 0.5533, 0.3712, 0.2560, 0.1789. The wings show in the
bands: a point of 1,000 estimates at M = 1 and N = 63 lies anywhere from 0.131 to 0.230 at full contrast, and a
contrast of 0.981 kept as 1 nearly doubles the median there (0.334). So the bands are wide at the top, and the
sharper band is the tighter claim.

The slope of ln √V_H on ln N across a series' six points, the 1% point at full contrast to the 99% point at the
lowest: M = 1, −0.611 to −0.364; M = 6, −0.909 to −0.584; standard, −0.577 to −0.511. The medians at full contrast
are −0.548, −0.883 and −0.556, and at the typical −0.502, −0.867 and −0.549.

## What it would show

If nothing is killed: the handover's route holds on a measured play. A read holds a bit, where the pivot moved alone
held 0.176 (QND), and the two ways are not rivals there: the paint moved stretches the turn, and the pivot moved is
what brings each stretched read home or to the horizon, where a share is certain. One read a digit keeps the nearest
slot three times in four and a slot whose leftover has a median falling as 1/L; its mean square does not fall at
all, and the double vantage's capped mean falls only as 1/L. So the limit's scaling is the median's from the first,
and the repeats at each digit (M ≥ 4) are what the mean costs. The measured deviations would then lie where that
arithmetic puts them, at the stated contrasts.

It would not show anything about the stage: the slots are even in the writer's turn, the play's layout, and the
record's law is the play's (R1695). Every piece is known: Kitaev's algorithm and the quantum phase estimation of
Cleve, Ekert, Macchiavello and Mosca, Fejér's kernel, Holevo's variance, the limit of Berry and Wiseman, and the
authors' own remark on the wings and the confidence interval. It would be a reproduction (R1598). The series' part
would be the statement in slopes: the chance of a slot as the product of the heats along the handover's orbit, the
pair (N, √(2N + 1)), the mean square that stays at 1, and the two ways of §4 named in one measured scheme. The
median and the 90% point cannot be had from the paper, which draws deviations only, so that part is exact
mathematics and not measured.

## Runs

### Run 1 (19 Dec 2026; exact part `python3 runs/hnd/hnd.py`, output `runs/hnd/run1.txt`, 14 minutes,
executed twice; measured part `python3 -I runs/hnd/hnd_data.py <0709.2996's files>`, output `runs/hnd/run1-data.txt`, 3
minutes, executed twice: see "Faults")

- **Nothing killed.** X1 to X5, M1 to M5 and S1 held. Two of M1's six points are not drawn in the figure and were not
  testable.
- **X1 held.** L = 2 to 1024, every edge, the pivot moved by the digits kept: 18,434 reads, every one at home or at the
  horizon, every edge recovered, the digits last first. No pivot moved: 1.50000 bits of 2, 1.94956 of 3, 2.39311 of 4,
  3.27862 of 6 (worst difference from the plan 0.00004). Reported: first digit first with the pivot moved, each pivot
  the best of 2L (edges and middles), holds the same four numbers to four places. The order is what the pivot needs:
  only last digit first puts every read at home or at the horizon.
- **X2 held.** 400 rational leftovers, K + 1 = 1 to 8: 3,200 products of heats, each equal as a fraction to U²(1 +
  u²)/(L²u²(1 + U²)); 43 reads stood at the horizon, a pair like any other. The chances over the L slots, 20 offsets
  each, L = 2 to 256, at 60 digits: within 3.3·10⁻⁵⁹ of 1.
- **X3 held.** K + 1 = 1 to 10: the sharpness is (L − 1)/L as a fraction, and V_H = (2N + 1)/N²: 3, 7/9, 15/49, 31/225,
  63/961, 127/3969, …, 2047/1046529.
- **X4 held.** L = 2 to 1024: the mean of u² is 1 and the mean of u²/(1 + u²) is 1/(2L), in whole numbers and
  fractions. By 24-point Gauss–Legendre quadrature in floating point: the nearest edge kept in 0.77631, 0.77374,
  0.77370 at L = 8, 64, 1024; within a slot and a half 0.93910, 0.93121, 0.93109; the median 0.27012, 0.27049, 0.27049
  slot widths (L·u = 0.8518, 0.8498, 0.8498); the 90% point 0.7917, 0.8472, 0.8485 slot widths; the means of |u|
  0.63662, 0.42441, 0.26677, 0.16089, 0.054006, 0.016949, 0.0050991; L·P(|u| > 1) = 0.31831 at L = 1024; the bits short
  of K + 1, 1.0433, 1.1974, 1.2185. Worst differences from the plan: 0.000005 (shares and medians), 0.00001 bits, 1
  part in 9,000 (the means).
- **X5 held** (not blind). Every record enumerated: M = 1, K = 0 to 5 and M = 2, K = 0 to 4 within 2.3·10⁻¹¹ of (2N +
  1)/N² and 2/N. M = 6, K = 8, N = 3,066, 200,000 estimates: √V_H·N/π = 1.559.
- **The figure.** `fig4-results.pdf` (sha256 40a848ca10767209abfb889820073ec8bf2af044b5095b7de2b9aa5a71327463) writes
  every mark as coordinates. It draws "Standard Deviation × N^(1/2)" on logarithmic axes, turned to the deviation by
  that label. The upright axis: ten labelled ticks, 461.97 units a decade, the worst tick 0.05% of a value off the
  line. The level axis: 10 and 100 labelled, 16 small ticks each on a whole multiple within 0.13%. It begins at N = 5,
  so the M = 1 series' N = 1 and 3 are not drawn: sixteen points, each matched to its N within 0.1%.
- **M1 held**, four of four drawn. The deviations at N = 7, 15, 31, 63: 0.5516, 0.3653, 0.2610, 0.2210, in the bands
  0.499 to 0.697, 0.315 to 0.529, 0.199 to 0.443, 0.131 to 0.399. N = 1 and 3: not testable.
- **M2 held**, six of six. At N = 6 to 378: 0.4863, 0.2091, 0.1090, 0.0540, 0.0269, 0.0153, which is 0.93, 1.20, 1.46,
  1.55, 1.59, 1.84 times π/N.
- **M3 held**, six of six. At N = 6 to 378: 0.5160, 0.2744, 0.1651, 0.1153, 0.0812, 0.0551.
- **M4 held.** The slopes of ln deviation on ln N: −0.845 (M = 6; band −0.909 to −0.584), −0.535 (standard; −0.577 to
  −0.511), −0.422 (M = 1, four points; band −0.643 to −0.182). M = 6 is steeper than the standard series by 0.310. The
  plan tabled only the six-point bands; M = 1's four points are judged against the four-point band, which `bands.txt`
  held when the plan was merged.
- **M5 held.** No point of the sixteen is outside the sharper band.
- **S1 held** (not blind). 1/√4333 = 0.01519 is in 0.0118 to 0.0196; the point drawn at N = 378 reads 0.01531, which is
  1/√4266 and 10.5 dB under 1/N.
- **Reported only, the points among the simulated samples.** Ratio to the median of samples of 1,000 at the typical
  contrasts: M = 1, 0.97, 0.93, 0.93, 1.00; M = 6, 0.99, 0.96, 1.04, 1.04, 1.03, 1.09; standard, 0.96, 1.00, 0.97,
  1.01, 1.04, 1.00. At full contrast the last M = 1 point is 1.24 and the last M = 6 point 1.21: the 32-pass contrast
  of 0.954 accounts for most of both.
- **Reported only, the authors' own lines.** The figure's file also draws the paper's four lines as coordinates, which
  the plan did not foresee. The M = 6 numerical line against the rebuilt scheme (200,000 estimates a point): 0.4828,
  0.2153, 0.1042, 0.0516, 0.0257, 0.0128 against 0.4847, 0.2152, 0.1043, 0.0514, 0.0256, 0.0128, within 0.5%. The M = 1
  line against √(2N + 1)/N and the limit's line against tan(π/(N + 2)): within 0.05%. The standard line against the
  rebuilt scheme's medians: within 0.4%. So the scheme rebuilt from the paper's words, feedback rule included, is the
  authors'.
- **Reported only, the median and the mean** (100,000 simulated estimates a row; a half-slope doubled, so in the
  deviation's units). One read a digit: √V_H·N/π = 0.55, 1.23, 2.53, 5.00, 10.13 at N = 1, 7, 31, 127, 511 while the
  median stays at 0.28, 0.48, 0.52, 0.54, 0.54 and the 90% point at 0.86 to 1.74; the share of the capped squared slope
  beyond the 90% point is 0.31, 0.76, 0.94, 0.98, 0.996. Two reads a digit: 13.0 at N = 1,022. Three: 3.70 at 1,533,
  still rising. Four: 0.79, 1.33, 1.48, 1.66, 1.56. Six: 0.92, 1.38, 1.52, 1.55, 1.57 at N = 6 to 3,066, the median at
  1.01 and the 90% point at 2.44, the share beyond it 0.49. So six reads a digit settle the deviation at 1.56π/N and
  nearly double the median that one read a digit has.
- **Reported only, the bits.** On an edge a read holds a bit. Anywhere, one read a digit: 0.652, 0.800, 0.878 of a bit
  a read at L = 8, 64, 1024. QND's reads, the pivot moved alone: 0.176 (0.45 at full contrast). The paper's limit
  tan(π/(N + 2)) and the first edge of the stage's (N + 2)/2 slots are one form (0.41421 at N = 6), nothing measured.
- **Not measured.** The median, the 90% point and the kept slot's share: the paper draws deviations only. The certainty
  of X1 on an edge is not separable in the figure. The record was assumed kept at full contrast; the points lying at
  the typical contrasts' medians is consistent with that and does not test it apart.
- **Faults.** The first execution of the exact part printed a doubled percent sign in two headings. The first execution
  of the measured part matched two of the standard series' error bars to axis ticks standing at the same N (a
  reported-only column). Both were put right and both parts executed again; no verdict and no number of a prediction
  moved. The plan said eighteen points; sixteen are drawn. The plan's "40-digit arithmetic" was 60 digits for X2's sum,
  and X4's quadrature is floating point. The plan's question says "one photon reads a turn"; a thing does not read
  (R1679): the photon is sent through the turn and read. The simulated rows' last digits depend on the seeds (20261219
  + 1000, + 2000, + 3000). `npm test` not run.
