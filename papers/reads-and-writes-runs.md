## 84. The read's balance on the solar wind (SWN run 1)

`plans/swn-plan.md`, `runs/swn/swn_common.py`, `band1.py` (`band1.txt`), `swn1.py` (`run1.txt`; `run1-first.txt` the first
output); SPN "SWN run 1". NASA OMNI2 hourly solar-wind proton density, 2017 and 2018 for the bands (2,000 years of 27-day
rotations, R1668), 2019 the test, read only after the plan and bands were merged.

- Run 1 (19 Dec 2026, Tom: "yes"): **nothing killed; P1 to P6 held.** 2019: 8,705 valid hours, median 5.40, mean 6.35 cm⁻³.
- The read's balance (hours above the thumb held when they arrive, less those below, over all hours). The sign rule with
  a fixed factor: +0.00023 (1 + 2⁻²) and +0.00149 (1 + 2⁻⁴), a count exactly (in fractions the last thumb is the start
  times (1 + 2⁻ᵉ)ᵏ, k = 2 and 14). The carried mean: −0.0509 at rate 2⁻², −0.1341 at 2⁻⁴ (43.3% of hours above it). The
  carried mean of the log: +0.0074 and −0.0053. KSC's log gear +0.0054; the last day's median +0.0178.
- The gears made no transcendental call; the log means make a log and an exp an hour; the day's median holds 24 numbers.
- The next day (reported): at rate 2⁻⁴ the sign rule follows the next 24 hours better than either carried mean
  (imbalance 0.315 against 0.330 and 0.333), at 2⁻² about level (0.319 against 0.314 and 0.316): speed, not the vantage.
- In fractions the fixed gear's thumb returns exactly to a measured value (the density is given to 0.1 and the thumb
  starts on one): 61 ties at 1 + 2⁻², 19 at 1 + 2⁻⁴, where the float64 thumb, off by rounding, moves; at 1 + 2⁻⁴ the two
  gears part on 675 hours and their counts are 14 and 13. The first output folded that comparison into P1's verdict, a
  condition not in the plan, and printed KILLED; it is reported, not killed on (R1644's ties at edges, met again).




## 83. The kept slot off an edge, and the read against the pivot (SFT run 1)

`plans/sft-plan.md`, `runs/sft/bands.py` (`bands.txt`), `sft.py` (`run1.txt`), `sft_data.py` (`run1-data.txt`); SPN "SFT run 1". The exact
part in the rationals with √3 and the Gaussian rationals; the figure's bars and points from the e-print's own file (Martín-López, Laing,
Lawson, Alvarez, Zhou and O'Brien 2012, arXiv 1111.4147). Predictions X1 to X5, M1 to M5 and S1 and the bands, from simulated whole samples
(R1668), written and merged before the scripts and before the figure was opened.

- Run 1 (19 Dec 2026, Tom: "yes"): **nothing killed; X1 to X5, M1, M2, M3 (a) and (b), M4 and M5 held; M3 (c) held and tested nothing; the
  paper's stated 91.6% was not reproduced from the figure.**
- What was looked for and not found. A measured spread of repeated estimates with one read a digit, for HND's median: six e-prints read as
  text, none draws one. The median, the 90% point and the tail stay unmeasured.
- The play. The order 3 of 4 modulo 21, found to two bits by one control photon used twice: the paint at 0, 1/3 or 2/3 of a turn, mixed
  evenly; four slots; the first read through the turn doubled, the second with the pivot moved a quarter turn if the first digit was 1 (the
  semiclassical Fourier transform of Griffiths and Niu); then the pivot set wrong on purpose at sixteen places.
- Exact. At a third of a turn the slots are kept in 1/16, 3/8 + (3/16)√3, 3/16, 3/8 − (3/16)√3 (0.0625, 0.6998, 0.1875, 0.0502), the product
  of the heats along the orbits from √3, 2 − √3, −1/√3, −(2 + √3), each ending at √3; mixed over the paints 3/8, 1/4, 1/8, 1/4, and the same
  from the circuit's amplitudes. The first digit is 0 in exactly 1/2.
- Exact, the pivot off by a half-slope f (200 rational f): the four shares after a first digit 0 are (1/2)/(1 + f²), 1/4, (1/2)f²/(1 + f²),
  1/4: the heat where the pair arrives whole, a half each where it does not. 00 and 10 are 1/4 ± (1/8)(1 − f²)/(1 + f²); with the other
  branch's pivot off, 01 and 11 are 1/4 ± (1/8)·2f/(1 + f²). The two digits are 0.0944 bits short of two.
- The figure. Every bar, point and error bar is written as coordinates. Sizes from the bars: 121 counts (panel a), 61 (b), 395 a setting (c
  and d).
- Panel a: 0.3860, 0.2432, 0.1241, 0.2468 against 3/8, 1/4, 1/8, 1/4; every difference under 0.011, the bands 0.115 to 0.135. Panel b:
  0.5101 and 0.4899.
- Panels c and d, the whole pair: level 0.2513, size 0.2465 (contrast 0.986), rms 0.0251 about the heat's shape (band 0.0504; 0.0376 at n =
  400); the zero's leftover slope 0.059 (limit 0.1989). The corner: fitted size 0.0074 (band 0.0406), rms 0.0091; its levels 0.011 either
  side of 1/4.
- Panel e: 0.2573, 0.2264, 0.2528, 0.2636; 00 and 10 differ by 0.0044.
- Monz et al. 2016 (arXiv 1507.08852), reported: eight slots, paints on edges; on the orbit's slots 0.9744, 0.9655, 0.9689, 0.9011, 0.9722;
  the overlaps from the bars equal the stated ones to the third place.
- Faults. The plan assumed sixteenths; the figure's axis has fourteenths (the plan's bands judge; bands at fourteenths beside them; no
  verdict differs). The points' own period is nearer a fifteenth (rms 0.0133 against 0.0251; the first and sixteenth points equal), and at a
  fifteenth the zero's leftover slope is 0.212, past the limit: M3 (b) holds by the figure's axis, the plan's rule. Panel d is panel c taken
  from 1/2, so M3 (c) is the figure's construction. The stated 91.6% is 0.977 from the figure by the paper's own measure. The scripts were
  executed more than once (164 slopes, then 200; reported rows added); no verdict moved. `npm test` not run.

## 82. The handover's route to a write, on a measured play (HND run 1)

`plans/hnd-plan.md`, `runs/hnd/kit.py`, `bands.py` (`bands.txt`), `hnd.py` (`run1.txt`), `hnd_data.py` (`run1-data.txt`); SPN "HND run 1".
The exact part in whole numbers and fractions, a slope held as a pair; the figure's points from the e-print's own file (Higgins, Berry,
Bartlett, Wiseman and Pryde 2007, arXiv 0709.2996). Predictions X1 to X5, M1 to M5 and S1 and the bands, simulated from whole samples of
1,000 estimates (R1668), written and merged before the scripts and before the figure was opened.

- Run 1 (19 Dec 2026, Tom: "yes"): **nothing killed; X1 to X5, M1 to M5 and S1 held; two of M1's six points are not drawn and were not
  testable.**
- The model. A photon, a pair on two ways, is read at K = 2 after p passes through an unknown turn and a feedback: the first outcome has the
  heat 1/(1 + a²) at the half-slope a of the stretched turn. The passes doubled is a ↦ a ⊕ a, §5's handover on the focused slot, the paint
  moved; the feedback is a ⊖ f, the pivot moved. Stages p = 2^K, …, 1, M reads a stage, N = M(2^(K+1) − 1) passes; M = 1 is Kitaev's
  algorithm. The slots are L = 2^(K+1), even in the writer's turn, the play's layout.
- Exact. On an edge, the pivot moved by the digits kept: 18,434 reads over L = 2 to 1024, every one at home or at the horizon, the digits
  last first, a bit a read. No pivot moved: 1.5 bits of 2, 1.9496 of 3, 2.3931 of 4, 3.2786 of 6; first digit first with the best pivot at
  each read holds the same.
- Off an edge the chance of the edge's slot is the product of the heats along the handover's orbit, equal as fractions to U²(1 + u²)/(L²u²(1
  + U²)) in 3,200 of 3,200; the chances sum to 1 within 3.3·10⁻⁵⁹. The sharpness is (L − 1)/L = N/(N + 1) as a fraction for L to 1024, so
  V_H = (2N + 1)/N², the pair (N, √(2N + 1)) on N + 1.
- The leftover half-slope u. The nearest edge kept in 0.7737; the median 0.2705 of a slot's width (L·u = 0.8498), the 90% point 0.8485; the
  mean of |u| 0.6366, 0.4244, 0.2668, 0.1609, 0.0540, 0.01695, 0.005099 at L = 2 to 1024; the mean of u² 1 at every L and the mean of u²/(1
  + u²) 1/(2L), both exactly; L·P(|u| > 1) = 0.31831 = 1/π at L = 1024; the record holds K + 1 − 1.2185 bits at L = 1024.
- The rebuilt scheme, not blind: every record enumerated gives (2N + 1)/N² at M = 1 and 2/N at M = 2 within 2.3·10⁻¹¹; M = 6 at N = 3,066,
  200,000 estimates, 1.559π/N against the paper's 1.56.
- The figure. Fig. 4's file writes every mark as coordinates; it draws the deviation times √N from N = 5, so sixteen points, each on its N
  within 0.1%. Deviations: M = 1 at N = 7, 15, 31, 63: 0.5516, 0.3653, 0.2610, 0.2210; M = 6 at N = 6 to 378: 0.4863, 0.2091, 0.1090,
  0.0540, 0.0269, 0.0153 (0.93 to 1.84 times π/N); standard: 0.5160, 0.2744, 0.1651, 0.1153, 0.0812, 0.0551. All sixteen in their bands and
  in the sharper bands.
- The slopes on logarithms: −0.845 (M = 6), −0.535 (standard), −0.422 (M = 1, four points, against the four-point band of `bands.txt`); M =
  6 steeper by 0.310. The point at N = 378 is 1/√4266 against the stated 4,333.
- Reported only. The points lie within 7% of the simulated medians at the typical contrasts (the last M = 6 point 9% over). The paper's own
  lines, drawn in the file, against the rebuilt scheme: within 0.5% (M = 6), 0.05% (M = 1 and the limit), 0.4% (standard).
- Reported only, simulated. One read a digit: the median stays at 0.54π/N while the deviation grows to 10.1π/N at N = 511, 0.996 of the
  capped squared slope beyond the 90% point. Six reads a digit: the deviation 1.57π/N and the median 1.01π/N at N = 3,066. Bits a read
  anywhere, one read a digit: 0.652, 0.800, 0.878 at L = 8, 64, 1024; QND's 0.176.
- Both parts were executed twice (a doubled percent sign; two error bars matched to axis ticks, reported only); no verdict moved. The median
  and the 90% point were not measured: the paper draws deviations only. `npm test` not run.

## 81. What a later read of the record does to the pair (ERA run 1)

`plans/era-plan.md`, `runs/era/era.py` (`run1.txt`), `era_data.py` (`run1-data.txt`); SPN "ERA run 1". Fractions throughout the exact part;
the figures' points from the e-prints' own files (Schwindt, Kwiat and Englert 1999, quant-ph/9908072; Ma et al. 2013, arXiv 1206.6578).
Predictions X1 to X5, M1 to M4 and S1 to S3 written first and merged before the scripts and before any figure file was opened; the bands by
judgment, declared, since the papers give no counts.

- Run 1 (19 Dec 2026, Tom: "Write ERA plan"): **killed: X1, on a sign in the plan's sentence on the second half, and M1d; X2 to X5, M1a to
  M1c, M2, M3, M4 and S1 to S3 held.**
- The model. A pair on two ways in equal parts is met by a third party whose two states stand either side of their midline at the half-slope
  tφ: h = (1 − tφ²)/(1 + tφ²), D = 2tφ/(1 + tφ²). The third party is read later at K = 2 at a pivot at slope τ from the midline: c = (1 −
  τ²)/(1 + τ²), w = 2τ/(1 + τ²). A writer's plate at θ gives tφ = tan θ, turned once.
- Exact, in fractions. The first half has contrast (1 − t²)/(1 + t²) and lean 2t/(1 + t²), t = tφ·τ, on the arc, 400 of 400. The second half
  as the plan worded it (τ for 1/τ, the contrast's sign turned) is not equal in 386 of 386; it is the first half at the pivot −1/τ, the
  lean's sign turned, 386 of 386. The shares (1 ± c·h)/2, the halves h ⊞ c and h ⊟ c, the signed sum h: 400 of 400. K = D·w, E = max(|c|,
  h), E² + K² = 1 − h²w² or 1 − D²c²; on the arc only at τ = 0, τ = 1, h = 0 or h = 1. A third party of purity s: V_u = s·h, K = s·D·w, the
  halves V_u ⊞ c and V_u ⊟ c, full contrast at the midline for every s; 400 of 400. A record met again at G: the halves h ⊞ (G·c), h ⊟
  (G·c), K unchanged, E = max(G·|c|, h), nothing given back once G ≤ h; 400 of 400 for one meeting, 240 of 240 for n = 1 to 6 separate
  meetings with G = gⁿ.
- Schwindt, Kwiat and Englert (1999), points from the e-print's Illustrator files as coordinates, every predicted contrast times the stated
  0.98, a point's distance the least within 1° of its setting. Fig. 2: V against 0.98·h, rms 0.0041 (0.0186 at the stated settings); K at
  the corner pivot against D, 0.0007 (0.0055); K at τ = tφ against D², 0.0175 (0.0343, which would not have held).
- M1d killed: K(τ = tφ) − K(corner)² = +0.040, −0.032, −0.031, −0.052, −0.041, −0.018, −0.000; rms 0.0344 against 0.030. Under the square at
  five of seven settings, past the points' own bars at three. After the verdict: a pivot 1.8° to 3.6° off the stated basis would account for
  it; not established.
- Fig. 3: s = 0, K under 0.052 and V under 0.042; s = 0.65, V against 0.98·s·h rms 0.0097, K against s·D rms 0.0169; V² + K² against purity,
  nine points, none outside its band, every point past s = 0.3 under s².
- Fig. 4, one half's contrast as the pivot is moved, 80 points: rms 0.0052 (pure, plate 45°), 0.0123 (pure, plate 10°), 0.0080 (mixed, plate
  45°), 0.0051 (a third pure, plate 22.5°); the settings of no contrast read at −15.67 and +60.70 against −15.68 and +60.68. The chart's
  origin and sense were fixed from the figure with the points in view; panel (a)'s points stand 0.71° off its own ticks and hold with or
  without that shift.
- Ma et al. (2013), Fig. 4, ten points from the PDF's paths: (I/0.97)² + (V/0.95)² from 0.971 to 1.070, each within one of its own bars of
  the arc; I² + V² from 0.895 to 0.994.
- Stated numbers, not blind: the model's mean V² + K² 0.9802 against 0.976 ± 0.017; V = 0.044 under the 0.063 the arc leaves at K = 0.998;
  Ma's two ends within their bars.
- Reported only: at h = 0.6 one read holds 0, 0.159, 0.433, 0.531 bits at τ = 0, 1/4, 1/2, 1; the shortfall at τ = tφ is −h²D², −0.25 at
  most; for DCH's photons a record met again gives nothing back after 0.6 to 13 meetings at d/λ = 0.06 and under 3 at 0.13 and 0.16, by h.
- The exact part was executed twice and the measured part four times (a count's denominator; a PDF rectangle not taken for a path); no
  verdict moved. X5 and X2's signed sum were not measured. `npm test` not run.

## 80. One write by many reads, on a measured play (QND run 1)

`plans/qnd-plan.md`, `runs/qnd/qnd.py` (`run1.txt`), `bands.py` (`run1-bands-model.txt`, `run1-bands-paper.txt`), `qnd_data.py`
(`run1-data.txt`); SPN "QND run 1". mpmath at 40 digits and enumeration for the reads, seeded numpy for the sequences; the paper's stated
numbers from its e-print's text and the eight peaks of its Fig. 3 from the picture, a bitmap (Guerlin et al. 2007, arXiv 0707.3880).
Predictions X1 to X5 and M1 to M4 written first and merged before the run's scripts and before any number of the paper was read; the bands
from simulated whole samples at the paper's numbers before the picture was opened.

- Run 1 (19 Dec 2026, Tom: "yes, write the QND plan and run it"): **nothing killed; X1 to X5, M1a, M1b and M2 held; M3 and M4 not
  testable.**
- The model. A field of a few photons stands in one of K = 8 slots. An atom's pair leaves it at a half-slope a from the pivot set by the
  slot, and is read at K = 2 with chance 1/(1 + a²), the heat, at full contrast. The record is the product of the reads' likelihoods from a
  flat start; the kept slot is the one it ranks first.
- Exact, all held. Two slots at half-slopes a and b from the pivot give records of overlap (1 + |a||b|)/√((1 + a²)(1 + b²)), the h of the
  slopes' sizes subtracted by tangent addition (600 pairs to 3.2·10⁻⁴⁰): the pair's own h on one side of the pivot, 1 for a slot and its
  mirror image, never under the pair's own. One pivot leaves five classes of eight slots and at most 2.247 of log₂ 5 = 2.322 bits at 64
  reads; four pivots an eighth of a turn apart tell all 28 pairs apart, neighbours at 0.92388 at every pivot. From a flat start 100,000
  sequences of 200 reads keep each slot within 1.88 standard errors of the paint. One read holds 0.4496, 0.2553 and 0.0933 bits at
  contrasts 1, 0.8 and 0.5; bits/c² tends to 1/(4 ln 2) (off by 3·10⁻⁵ at c = 1/64); a cycle of four holds 1.399 against 1.798 if bits
  added. The kept slot is wrong in 1.9·10⁻⁵ of sequences at 120 reads and c = 1, falling 0.0834 a read against −ln ρ = 0.0792.
- A fault in the plan: X3's averaged share is true of a record started from the paint, not from a flat start. The script tests it so; the
  plan's words stand.
- The paper's numbers: A = 0.907, B = 0.674, a photon's turn 0.233π, pivots at −0.464π, −0.229π, −0.015π, 0.261π in random order, 110 atoms
  in 0.0256 s, T_c = 0.130 s, n_t = 0.05, n₀ = 3.82, 2,000 sequences.
- M1a held, not blind: the paper's fitted mean 3.46 ± 0.04 against n₀·exp(−T_seq/2T_c) = 3.4614.
- M1b held: the eight peaks read from the picture (0.0433, 0.0892, 0.1417, 0.1583, 0.1450, 0.0983, 0.0583, 0.0317) against the simulated
  shares of sequences whose mean number ends within 0.1 of a whole number (0.0364, 0.0894, 0.1491, 0.1634, 0.1420, 0.1000, 0.0571, 0.0318):
  8 of 8 inside the central 98% for 2,000 sequences, and 8 of 8 to the letter of the plan. With the record built as the paper prints it (A
  + B cos, A − B cos): 4 of 8, reported as a variant.
- M2 held, weakly: the simulated reads at which the first slot first holds 0.9 run 22, 49, 104 at 1%, 50%, 99%; the paper says "after ~50
  atoms" of two sequences.
- M3 (the same slot read again) and M4 (the stream's own writes) not testable: the paper draws histories, chosen as rare, and states no
  number.
- Reported only, chosen on reading the text: in a peak 0.769 simulated against the paper's 0.77; Poisson fitted to the peaks 3.398 (3.256
  to 3.570) against 3.46; the peak at 0 over the law 0.011 (0.001 to 0.020) against 0.019 ± 0.006. At the paper's numbers a read holds
  0.1757 bits, 3 bits need 17.1 reads at least and 110 were used; the record holds 1.14 bits at 10 reads, 2.35 at 50 and 2.74 at 110. The
  stream writes during the reading in 0.515 of sequences. Poisson at 3.82 puts 0.0411 at 8 or more, the paper says 3.5%.
- The paper names the handover's route itself (a photon's turn halved from read to read, "each atom providing a bit") and did not take it.
- The picture's reader failed three times before it gave a reading; its rule was settled with the simulated peaks in view. `npm test` not
  run.
- A reproduction (R1598): repeated measurement (Brune et al. 1990), the overlaps (Fuchs and Caves 1995), the rate (Chernoff 1952). The
  reading, the experiment as one route of a write by two and DCH's loss beside the record's gain, is ours and was not searched for.

## 79. When a write lands, and how much of one (DCH run 1)

`plans/dch-plan.md`, `runs/dch/dch.py` (`run1.txt`), `dch_data.py` (`run1-data.txt`); SPN "DCH run 1". Fractions and mpmath at 40 digits
for the meeting, seeded numpy for the kicks; two papers' points recovered from their e-prints' figure files, which are drawings (Kokorowski
et al. 2001, arXiv quant-ph/0009044; Hornberger et al. 2003, quant-ph/0303093). Predictions X1 to X4, K1 to K3, H1, H2 written first and
merged before any script or plotted point.

- Run 1 (19 Dec 2026, Tom: "yes, write the DCH plan and run it"): **K2, K3 and H2 killed; X1 to X4, K1 and H1 held.**
- Exact, all held. A pair met by a third party left at slope s keeps h = 1/√(1 + s²) of its contrast, exact in fractions at twelve
  Pythagorean slopes, with C² + D² = 1 and the same reduced state as a whole write landing with chance 1 − h. Corner: 0.70711 kept, 0.39912
  bits in the record; at s = 1/1024, 1.4426949 bits for each unit of contrast lost (1/ln 2 less 1.15·10⁻⁷). Products to 8·10⁻⁴¹ on the
  joint state built to ten meetings; bits do not add (0.5204 against 0.7121 at 64 meetings of s = 1/8). The photon's overlap g by
  quadrature to 1.5·10⁻³⁷; first zero d/λ = 0.43667; 10⁶ kicks give e^(ix)g(x) within 1.13 standard errors and the variance 0.39977 k₀²;
  Cauchy kicks give e^(−γd) and trade number for separation to 6·10⁻⁴².
- K1 held (Kokorowski Fig. 4, nothing fitted): the power of d is 1.891 ± 0.095 and 1.991 ± 0.112; κ′ = 2.388 and 1.770 k₀, 5.55% and 5.38%
  under 2.5287 and 1.8711.
- K2 killed on its envelope (Fig. 3): 5 of 8 points inside at d/λ = 0.06 (10 of 10 at 0.13, 6 of 7 at 0.16), the three past seven photons
  below it. Its ratios held: 4.047 and 7.264.
- K3 killed on its fits (Fig. 2): σ_n²/n̄ = 0.729, 0.120, 0.288, 0.420 at n̄ = 0.9, 1.4, 1.8, 2.6 (the band 0.4 to 2.5), and 19 of 26
  points within 0.05 at n̄ = 0.9. Its floor held: 0.2893. A whole write for every photon: rms 0.32 to 0.47 nearer than 0.3λ, the fitted
  form 0.017 to 0.033.
- H1 held (Hornberger Fig. 2): p₀ = 0.810 ± 0.029·10⁻⁶ mbar (15.4% under 0.9575), V₀ = 0.388, the p² term 0.147 of the line's (allowed
  under 0.15; 0.200 unweighted).
- H2 killed (Fig. 3): measured p₀ over the bare formula's 0.50 to 0.86 on nine gases, 6 of 9 within 30%; the paper's own plotted theory is
  0.80 to 0.85 of the formula.
- One fault in the script, found after the first execution and corrected: the d = 0 point counted in three of Fig. 2's series (20 of 27 for
  19 of 26, and so on); no verdict changed. Choices made on seeing the figures, and what was seen in numbers before the script was written,
  are in the plan's Runs.

## 78. Thomas's step kept in K slots (KSC runs 1 to 4)

`plans/ksc-plan.md`, `runs/ksc/ksc.py` (`run1.txt`), `ksc2.py` (`run2.txt`), `ksc3.py` (`run3.txt`), `ksc4.py` (`run4.txt`); SPN "KSC run 1" to "KSC run 4". mpmath at 40 digits for the slot write (its middles
and edges pay π), fractions for the record and the count. Predictions K1 to K5 written first and merged before any script.

- Run 1 (19 Dec 2026, Tom: "yes, run ksc"): **nothing killed.** THP's cycle (a = ½, t = 1/100, 1,000 steps) kept in one of
  K equal-heat slots of the frame's turn, each step composed onto the kept slot's middle and read back, K = 2 to 2²⁰: the
  slot moves n_K = round(Ω₁K/2π) a step exactly (20/20); K ≤ 128 never moves, the whole 13.33 rad lost (7/7); above, the
  error is N·|Ω₁ − n_K w|, linear in N (11.21 rad at K = 256, 0.0045 at 2¹⁶, 0.0015 at 2²⁰). The count (N and the step pair,
  29 bits) gives the exact α^N; the record held 15,288 bits. The first K to move is 256, 2,048, 8,192 at a = ½, ¼, 1/10.
  Not predicted: the error plateaus where |Ω₁|/2π's binary digits are 0; the slot write keeps log₂ K digits of the step.
- Run 2 (19 Dec 2026, Tom: "yes, run ksc run 2"): **nothing killed** (`ksc2.py`, `run2.txt`). The read laid about the
  kept frame in the step's facing, thumb at the step's scale. Fixed thumb H = 1/128, K = 2 to 2²⁰: no dead band at any K,
  each error at N = 1,000 as predicted to 3 figures and below run 1's at every K (6.86 rad at K = 2, 0.0192 at 128,
  7.9·10⁻⁶ at 2²⁰), still linear in N. Geared thumb, K = 2, one bit a step and no call: the error stops at
  −0.0051797408136 rad from N = 60 to 10,000 (spread 5.5·10⁻²¹); the thumb's denominator 2^(n + 6), 1,006 bits at
  N = 1,000. Not predicted: the frame kept in fractions under the learning thumb is 1,013,001 bits at N = 1,000, growing as n².
- Run 3 (19 Dec 2026, Tom: "yes, run ksc run 3"): **Y4 killed on one value**, a double rounding in writing it down
  (−0.0041649 predicted as −0.00417); all else held (`ksc3.py`, `run3.txt`). The step's speed varying, smooth (a from ½ to
  ¾) and rough (½ and ¼ in blocks of 100), N = 1,000: the count loses its shortcut (exact record 33,971 and 16,288 bits,
  the steps listed 33,743 and 15,500); fixed-thumb slots hold both plays (−5·10⁻⁷ and −7.7·10⁻⁶ rad at K = 2²⁰); run 2's
  halving gear fails (−14.3 rad, and 1.07 rad a block); a re-opening gear follows the smooth step (lag −0.059 rad, thumb
  ≤ 18 bits) but not a jump (thumb sunk to 202 bits); with a floor of 2⁻²⁴ a jump costs a lag of 0.41 rad, returned on
  the jump back, thumb ≤ 24 bits. Not predicted: under the re-opening gear the exact frame on the smooth play is 14,956
  bits, under half the exact record.
- Run 4 (19 Dec 2026, Tom: "yes, run ksc run 4"): **nothing killed** (`ksc4.py`, `run4.txt`). HOV's route on KSC's play:
  the fixed thumb's slot from the handover's signs equals the arctangent's at every K to 2²⁰ and every step (20,000 of
  20,000 a play), no call and no root in the read; float64 agrees for 42 to 63 bits, no misread; the middles by inverse
  handovers (square roots only, 230,000 a play) reproduce run 3's errors to 10⁻³⁰. Gears moved in heat: halving bounded at
  −0.007116 rad (slope's −0.005180), a root per address bit each act (500,500); re-opening −0.05606 on the smooth play
  (slope's −0.05876), stranded on the rough; floored, a jump's lag 0.59 rad (2⁻²⁴) or 0.40 (2⁻¹⁸) and 0.0122 rad left
  each pair of jumps, cause not worked out.

- Restated as slopes (19 Dec 2026, Tom: "yes, correct the records and restate the errors as slopes"; R1697): `runs/ksc/slopes.py`, `slopes.txt`. The radians above are the writer's translation of a leftover slope with whole turns counted, the whole's pair against the kept frame's; every recorded value matched. Runs 1 to 3's slot writes went through the arctangent and tangent (the angle route); run 4's handover gives the same slots with no call. Headlines: run 1's dead band two whole turns and σ = −0.402, K = 256 two turns and −0.803, 2²⁰ 0.00077; run 2 fixed K = 2 one turn and −0.296, geared −0.00259; run 3 smooth halving two turns and −1.155, reopening −0.0294, rough floored 0.207; run 4 halving −0.00356, floors 0.279 and 0.178.

- Run 5 (19 Dec 2026, Tom: "yes, run ksc run 5"; `ksc5.py`, `run5.txt`): **V2 killed (8/20), the rest held.** Runs 1 to 3
  carried again act by act with every transcendental call trapped (none made; roots only in writes). Run 1's whole-turn
  slots read by the handover on pairs moved n_K each act and matched the angle route's at every act and K; the fixed
  thumb on three plays and the gears gave every predicted (p, σ); float64 read every slot. V2: every σ right, the whole
  turns off by ±2 for K ≥ 2⁹: the kept middle held as a slope has no sign, so the step between middles turned a half turn
  as the kept frame passed the vertical. Fixed on one sheet in run 6, predictions unchanged.

- Run 6 (19 Dec 2026, Tom: "yes, run ksc run 6"; `ksc6.py`, `run6.txt`): **nothing killed.** Run 5 with the kept step taken
  as the short one: V1 to V8 all held, every (p, σ) as predicted and every translation on runs 1 to 3's radians, no
  transcendental call, float64 every slot.

- Run 7 (19 Dec 2026, Tom: "yes"; `ksc7.py`, `run7.txt`, bands `band7.py`, `band7.txt` committed first, R1668): **nothing
  killed.** A step drawn at random, 40 test seeds a play. IID: the re-opening and floored gears' lower medians −0.595,
  −0.590, −0.557 (the median kept, the mean's excess lost; theory −0.55); the walk: −0.0063 to −0.0094; fixed K = 2²⁰
  −2.1·10⁻⁶ and −1.3·10⁻⁶ on both; halving off on both. No transcendental call, no root in a read.
- Run 8 (19 Dec 2026, Tom: "yes"; `ksc8.py`, `run8.txt`, predicted values `pred8.py`, `pred8.txt` committed first):
  **nothing killed.** Run 3's rough play zoomed by 2⁻¹² to 1, the leftover over acts 101 to 1,000 as σ/z. Floors as
  ratios of the thumb (H·2⁻¹⁷, H·2⁻¹¹) keep σ/z within 10⁻³ across every zoom (0.04874, −0.02904) and grow the thumb to
  about 6,000 bits; floors as amounts move with z (2⁻²⁴: 0.050 to 0.209; 2⁻¹⁸: 3.70 at 2⁻¹², its floor above the step);
  the gear in the log of the thumb leaves the least (log7, −4.6·10⁻⁵ to −0.0066) in 80 to 191 bits but is not zoom-free.
  No call, no root, no tie; every value as predicted to 2·10⁻⁹.
- Run 9 (19 Dec 2026, Tom: "yes"; `ksc9.py`, `run9.txt`, predicted values `pred9.py`, `pred9.txt` committed first):
  **nothing killed.** Run 8's gears from 64 starts across an octave, z = 1. Floors whose moves undo each other (2⁻²⁴,
  2⁻¹⁸, log11, log7) repeat with the play's period exactly from every start and keep it (the leftover ranging 0.024 to
  0.051 over the starts), 19 to 209 bits; the ratio floors never repeat, 5,839 to 6,485 bits, and range 0.0054 and 0.019;
  reopen forgets, a whole turn off; for the gears with no amount a zoom is exactly a move of the start (z = 3/4, 5/7).
  Run 8's "same at every zoom" for the ratio floors was its power-of-two zooms' (`plans/ksc-plan.md`, "Run 8's reading
  corrected").

## 77. Thomas's ½ by the two routes (THP runs 1 and 2)

`plans/thp-plan.md`, `runs/thp/thp.py` (`run1.txt`), `thp-diag.py` (`run1-diag.txt`, written after the run); SPN "THP run
1". Fractions for the single vantage's route, mpmath at 60 digits for the double vantage's and the referee. Predictions P1
to P6 written first and merged before any script.

- Run 1 (19 Dec 2026, Tom: "yes"): **killed: P4, on its band.** Boosts held as projective pairs [[1, p], [p̄, 1]] at rational
  half-slopes: two compose to a turn whose pair is 1 + q p̄ (500/500 exact; TWG's formula by rapidities and angles to
  4.6·10⁻⁵⁹). Thomas's step is exact in slopes, tan(Ω/2)/t = (1 − γ)/(1 + γt²) (180/180), and (γ − 1)/β² = γ²/(γ + 1) → ½.
  The angle ratio's t² term, −γ(1 + γ)/3, is right (the gap falls 100-fold per tenfold t), but at a = 4/5 and 9/10 the next
  term passed the fixed 10⁻⁶ band. The cycle of 1,000 frame steps keeps α^N exactly at 12.55 bits a step; float pairs (no
  call) and float angles (five calls a step) both end within 2·10⁻¹⁴ rad of Ω₁₀₀₀ = −13.33.
- Run 2 (19 Dec 2026, Tom: "yes"; `thp2.py`, `run2.txt`): **nothing killed.** P4's series again with the band scaled to the
  next term, at speeds and steps not used in run 1 (γ to 99.5): the t² term c₂ = −γ(γ + 1)/3 and the t⁴ term
  c₄ = γ(γ + 1)(9γ² + 4)/45 each within half their band (10/10), the new t⁶ term c₆ = −γ(γ + 1)(135γ⁴ + 72γ² + 44)/945
  within 7.7·10⁻⁷ relative (5/5); the slope route's (1 − γ)/(1 + γt²) exact at the fresh inputs. Run 1's kill was the band's.

## 76. The tick on a write that keeps (ZNO runs 1 and 2)

`plans/zno-plan.md`, `runs/zno/zno.py` (`run1.txt`), `zno_data.py` (`run1-data.txt`), `zno2.py` (`run2.txt`); SPN "ZNO
runs 1 and 2". Integers and fractions for the pair and the leapfrog, mpmath at 40 digits for the decay; the two
papers' points recovered from their e-prints' figures, which are drawings. Predictions Z1 to Z5 and D1 to D3 written
first and merged before any script.

- Run 1 (18 Dec 2026, Tom: "yes, write the ZNO plan and run it"): **killed: Z3, two clauses of Z4, D2.** A cycle whose
  write keeps a slot, set beside one whose write adds an amount (TCK's), on the smallest cases and then on a decay.
  - Z1 held: a turning pair composed 1,024 times in integers with no write loses 0.708073 of home (the writer's cos²
    to 6·10⁻⁴²); with home kept each tick it loses 9.7609·10⁻⁴, and 1.9990, 1.9981, 1.9961, 1.9923 times the last as
    the tick doubles.
  - Z2 held: the leapfrog's invariant exact in fractions; error by 4.0000 a halving; θ_h/h − 1 = h²/24 to 3·10⁻⁵.
  - Z3 killed: by quadrature the Cauchy map's rate was off by 0.0078 at h = 0.001 (exact to 10⁻¹⁶ at the other five
    ticks). The script's quadrature (run 2).
  - Z4, a Cauchy map with a threshold E^p and a cutoff Λ, four sets. Held: the pole and the fall down the axis
    against plain quadrature (to 6·10⁻⁸); short ticks, rate/(h·ΔE²) = 0.99993 to 0.99997; the plateau
    Γ − ln|Z|²/h within 0.15% at 1, 3, 10 lifetimes; the crossover t_L = 37.63, 55.20, 24.88, 49.99 (predicted 38,
    55.5, 25, 50) and the power law past it (size to 1.5·10⁻⁴, slope within 0.015); the window's lower edge, 1.003 times
    100·ln|Z|² (3.53, 0.347, 0.0346 lifetimes at E₀ = 10, 100, 1,000); the window widening with E₀. **Killed:**
    ln|Z|² positive on every set (it is −0.01249 at p = 3/2, where the rate is above Γ on the whole plateau and
    4.75 Γ at h = 0.0015); the window's upper edge within 3 of t_L (the last tick at which every phase is within 1%
    is 3.3 to 5.9 under it; the last at which any phase is, 1.7 to 1.9 over).
  - Z5 held: no state of 1,000 seeded spectra reaches its horizon sooner than (π/2)/E; the pair in equal parts
    reaches it there to 3·10⁻⁴¹.
  - D1 held: Wang et al. (2021), Fig. 3, superposition states at 960 s: contrast 0.8158 (0.7642 to 0.8708). Keeping
    writes on that pair: mean interval at least 4,715 s at a steady chance, 5,211 s at a fixed interval (3,570 s and
    4,072 s from the bar's low end); 9.4·10⁴ times TCK's 0.05 s.
  - D2 killed (Fischer, Gutiérrez-Medina and Raizen 2001, Figs. 3 to 5; P_int = P_free(h)ⁿ, nothing fitted). The
    side held: above the uninterrupted curve at 1 μs (6 of 6), below at 5 μs (15 of 15; 11 of 12 at 50 and 60 μs
    interruptions). The band killed: 1 μs within 9.1%; 5 μs, Fig. 4, 17 of 20 inside, the last three 18 to 28% above
    the formula; Fig. 5 at 50 and 60 μs, 9 and 8 of 17 inside, the rest up to 56% above; the 10 to 30 μs
    interruptions, incomplete by the paper's account, far out. The sign by the late rate killed: at 1 μs the rate at
    the tick (0.0587 per μs) is above the late rate (0.040) and the series still lies above the curve, whose late
    line meets t = 0 at ln P = −0.22.
- Run 2 (18 Dec 2026): **Z3 held.** The first half period integrated in pieces, the rest unchanged: e^(−h) to twenty
  figures at all six ticks, the largest |rate/Γ − 1| 1.5·10⁻³⁸. Run 1's Z3 stays killed.
- A reproduction (Misra and Sudarshan 1977; Itano et al. 1990; Fock and Krylov 1947; Khalfin 1957; Paley and Wiener
  1934; Kofman and Kurizki 2000; Margolus and Levitin 1998). The reading: a write that adds goes to the continuous
  law as the tick shrinks and a write that keeps goes to nothing happening; on a decay the keeping cycle's rate is set
  by its tick, and the exponential is the stream whose rate no tick changes. No tick is found, and whether a decay
  is written stays open (R1435).

## 75. The fold that ends on a fraction (EUC run 1)

`plans/euc-plan.md`, `runs/euc/euc.py`, `run1.txt`; SPN "EUC run 1". Integers and fractions for the identities, numpy
for the slots, mpmath at 40 digits. Predictions E0 to E9 written first and merged before the script.

- Run 1 (18 Dec 2026, Tom: "yes, write the EUC plan and run it"): **nothing killed.** Euclid's subtraction as a fold
  with the exchange, s/(1 − s) below the corner and s − 1 above, set beside the doubling. It ends on every fraction
  with a + b ≤ 1,000 (304,191), the kept bits written back the fraction; the word as a binary number is Minkowski's
  ?(b/(a + b)) (27,397 fractions). It keeps ds/s and, of ds/s^p, nothing else; with a factor λ on it,
  ds/((s + c)(1 + cs)), c = λ − 1, the sum's paint at λ = 2; the square's fold keeps the line's law (200 rational
  points each, exact). A law with a total drains to the ends under it: the heat between ½ and 2 falls from 1/3 to
  0.185 in twenty passes from Bayes–Laplace and from 0.410 to 0.187 from the Cauchy. Its n-th bit holds 0.918, 0.865,
  … 0.596 (n = 24) under Bayes–Laplace and 0.976, 0.919, … 0.602 under the Cauchy, the shortfall 7.03 and 6.61 bits
  of 24 and rising, against the doubling's 0.0323; its slots' heats run 2·10⁸ to 1 at n = 24 (end slot against the
  alternating word, a₁a₂ + b₁b₂ = n against F₂ₙ). Mean word 58.535 and 72.632 bits over the fractions with
  a + b ≤ 10⁴ and 3·10⁴ (predicted 58.51 and 72.60), against 24.9 and 28.0 to name one. Along the family the total is
  2 ln(1/c)/(1 − c²) and a pass's entropy times ln(1/c) tends to π²/6 (within 1.6·10⁻¹¹ at c = 2⁻⁴⁰).
- E0: BIT's limit 0.0310378 bits is (4G/π − ln π)/ln 2, G Catalan's constant, to 10⁻⁴⁰.
- A reproduction (Euclid; Stern 1858; Brocot 1861; Minkowski 1904; Denjoy 1938; Salem 1943; Daniels and Parry 1962;
  Thaler 1983; Yao and Knuth 1975; Giampieri and Isola 2005). The reading: Euclid's fold works on the counts and ends at
  their common unit; a heat, a total and a whole bit a pass come together only for the doubling of the two.

## 74. The curve found without V (CRV runs 2 to 4)

`plans/crv-plan.md` (Run 2), `runs/crv/crv2.py`, `run2.txt`; SPN "CRV run 2". Fractions only in the evidence; sympy for
the corner's derivation; mpmath at 40 digits as referee.

- Run 2 (18 Dec 2026, Tom: "yes, run crv run 2"): **C0 to C4 and C6 held; C5 killed on one halving-factor band.** Each
  corner's turn under the turn's metric kept as a slope (a pair), a triangle's three composed by tangent addition; at
  doubled points (1 + s² + t² a square) every number a fraction. Flat corners close to a half turn exactly; the turn
  leaves a positive leftover, the boost a negative one; a full turn about a point closes with no 2π; 8 to 128 triangles
  compose, by tangent addition of their leftovers, to the patch's leftover exactly. Leftover over (vertex weight × plain
  area) → 1 (turn) and −1 (boost), within 1.6·10⁻⁵ to 7.3·10⁻⁴ at d = 1/256; at (1/5, 1/7) under the turn the halving
  factor came 4.395, 4.197, 4.098, the first outside the predicted 4 ± 0.25 (a large next-order term near home). The
  leftover equals the tangent of run 1's 2D Cauchy area to 10⁻⁴¹. Off the doubled points a corner costs one root, never π.
- Run 3 (18 Dec 2026, Tom: "run crv3"): **nothing killed.** Run 2's triangles carried to d = 1/4096: the halving
  factors within 4 ± 0.05 in all four cases (turn and boost, two centres), |R ∓ 1| 6·10⁻⁸ to 3·10⁻⁶; near home the
  factor's distance from 4 halves each halving (ratios 2.0018 to 2.0005), the d³ term behind run 2's kill. The rate d²
  holds; run 2's band was too tight.
- Run 4 (18 Dec 2026, Tom: "run crv run 4"): **E1, E2, E3, E5 held; E4 killed on a sign.** Read in half-slopes
  z = a + ib, the turn's metric needs no square and an edge's direction at A toward B is (B − A)(1 + A·B̄), the
  composition (z − A)/(1 + Āz) in two dimensions: every corner and leftover a fraction at any rational point, the
  leftover the same fraction as the slope route on all 44 run 2 and 3 triangles, and → weight × area at rate d with
  chord areas (edges bow). Killed: on 200 large random triangles the slope L had the law's sign for 176 (turn) and 163
  (boost); exactly where the corners miss by more than a quarter turn the slope flips, while the pair (Re W, Im W) keeps
  it (one turn triangle past a half turn). The root of runs 2 and 3 was the chart's, not the route's.
- A reproduction of Gauss–Bonnet, local and additive, by the single vantage's route.

## 73. The relation creates the curve (CRV run 1)

`plans/crv-plan.md`, `runs/crv/crv.py`, `run1.txt`; SPN "CRV run 1"; R1690, R1691. Exact in sympy, areas in mpmath at
40 digits and float64 Gauss–Legendre. Predictions written first, C6 added before the script.

- Run 1 (18 Dec 2026, Tom: "yes, add it and run crv"): **C1 to C6′ held.** In three parties each composition law's
  group, as rational maps on the slopes (turns and boosts by rational m), keeps one metric up to scale: curvature +1 for
  the turn (the 2D Cauchy's chart), −1 for the boost (Beltrami's), 0 for adding and scaling, exact identities; the
  octant under the turn has geodesic edges, right corners and an excess of half-slope 1 as a count, its area the number
  named π/2 at 40 digits (Gauss–Bonnet, two routes). Small triangles inside one facing (d = 1/4 to 1/128, two centres):
  excess over the 2D Cauchy's area 1 to 2·10⁻³³ at every size, the excess quartering per halving; the plain slope area
  off by the weight at the centre, (1 + s₀² + t₀²)^(3/2), to 10⁻⁵.
- A reproduction (Helmholtz 1868, Lie 1890, Beltrami 1868, Gauss 1828, Bonnet 1848). The reading (R1692): +1 is the one
  relation space's own curve, h and v, present in every piece; the boost's −1 and the flat laws belong to laws that are
  not relation spaces.
