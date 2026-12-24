# SCR answers: what was observed, ring by ring

Do not open before the numbers from `inputs.md` are written down. IDs as there.

**Mismatch** is |Phi/Phi0 - n| when the count n first moved. 0.5 means the ring moved at the balance between two counts (no
hysteresis). Where a sweep up and a sweep down are both shown, the hysteresis loop between n and n + 1 has full width
2 x mismatch - 1 quanta. Vector figures were read from the PDF's own coordinates; bitmap figures by eye.

## A, B, C, D (Petkovic 2016)
(a) Vanishing of hysteresis: no temperature is stated. The text says only "For low T and B the data are hysteretic ... At
sufficiently high T or B the hysteresis vanishes, indicating that only one superconducting state is available." Their
criterion, a theory statement and not a measurement, is one state for each flux when 2R < sqrt(3) xi(T), several when
2R > sqrt(3) xi(T). From the figures (my reading, low n):
- A: present at 993 mK (small), none visible at 1158 mK (Supp. Fig. 6e, f). So between 0.75 and 0.88 Tc.
- B: present at 1030 mK, no clear loop at 1251 mK (Supp. Fig. 6b, c). Between 0.78 and 0.95 Tc.
- C: a very small loop still at 1228 mK, 0.93 Tc (Fig. 1e).
- D: clear at 999 mK, not resolved from noise at 1254 mK (Supp. Fig. 5b, c). Above 0.76 Tc.

(b) Mismatch at small field. A, B, C read by eye from Fig. 1c-e and Supp. Fig. 6 (field of each vertical jump over the period);
up-jump at B_up/period = n + m, down-jump at n - m. Uncertainty about 0.02 (0.04 for C at 1228 mK).

| ring | T (mK) | up-jumps (quanta) | down-jumps (quanta) | mismatch |
| --- | --- | --- | --- | --- |
| A | 758 | 0.69, 1.69, 2.66 | 0.29, 1.30, 2.29 | 0.70 |
| A | 993 | 0.57, 1.54, 2.50 | 0.42, 1.41, 2.44 | 0.57 (0.53 by n = 2 to 3) |
| A | 1158 | no loop | | about 0.5 |
| B | 762 | 0.88, 1.85, 2.84 | 0.14, 1.13, 2.13 | 0.87 |
| B | 1030 | 0.74, 1.72, 2.70 | 0.33, 1.31, 2.31 | 0.70 |
| C | 758 | 1.14, 2.13, 3.11, 4.09 | 0.87, 1.86, 2.85, 3.84 | 1.14 |
| C | 1061 | 0.84, 1.83, 2.83, 3.80 | 1.19, 2.19, 3.20, 4.18 | 0.83 |
| C | 1228 | 2.55, 3.52, 4.55 | 2.47, 3.46, 4.46 | 0.53 to 0.54 |

Arithmetic, A at 758 mK: up-jump at 5.51 mT, period 7.94 mT, 5.51/7.94 = 0.69; down-jump 1 to 0 at 2.29 mT = 0.29, 1 - 0.29 = 0.71.

D: the jumps are too close to read as fields. Supp. Fig. 8d gives mismatch divided by the authors' own formula value, about
0.95 (+-0.07) at small n for all temperatures. With their xi (190 nm, Tc 1.32 K) the formula gives 1.73 (757 mK), 1.65 (811),
1.46 (917), 1.30 (999), 1.08 (1105), 0.92 (1169), 0.75 (1231), 0.67 (1254); times 0.95 the mismatch is about 1.65, 1.56, 1.39,
1.24, 1.02, 0.87, 0.71, 0.64. These lean on the authors' formula and are not independent readings.

The mismatch falls as the field grows, to about 0.4 to 0.6 of its small-field value near n/nmax = 0.85 (Supp. Fig. 8).

(c) Falls with temperature as above. Rate dependence: not reported. The jump's width is set by the spread of radii in the array; at
zero field no discernible change of width with temperature. The count always moved by one, "for all measured rings and all T down
to the lowest value T = 460 mK".

(d) Compared with the Ginzburg-Landau limit of stability with a finite-length correction,
(R/(sqrt(3) xi)) sqrt(1 + xi^2/(2 R^2)): "agrees well with the measured switching locations over the full range of T, B, and R". The
long-wire limit without the correction, R/(sqrt(3) xi), falls short (dotted lines). Worst for D at low temperature, laid to its
self-inductance. For the rows above the formula gives A 0.686, 0.578; B 0.917, 0.703; C 1.136, 0.804, 0.572.

## E (Petkovic 2020)
(a) "This particular phase slip disappears at T ~ 1.1 K" (0.83 Tc). That is the n = 12 to 13 step near 300 G, where the critical field is
close, not the small-field value. Hysteresis was still there at 1.07 K.

(b) Fig. 4(a) plots half the distance between the up- and down-jump fields, <B>. Mismatch = 0.5 + <B>/22.01 G.

| T (K) | <B> (G, +-0.2) | mismatch |
| --- | --- | --- |
| 0.475 | 17.25 | 1.28 |
| 0.525 | 16.4 | 1.25 |
| 0.60 | 14.5 | 1.16 |
| 0.70 | 12.1 | 1.05 |
| 0.80 | 9.5 | 0.93 |
| 0.90 | 6.5 | 0.80 |
| 1.00 | 3.25 | 0.65 |
| 1.05 | 2.3 | 0.60 |
| 1.07 | 1.55 | 0.57 |

At 0.70 K Fig. 2(b), (c) shows the peaks at 292.0 and 318.0 G, <B> = 13.0 and mismatch 1.09, against 12.1 in Fig. 4(a). The paper does
not explain the difference; take 1.05 to 1.09. The loop's middle is 305 G = 13.9 quanta by R = 546.8 nm, not 12.5, so the mismatch
is from the loop's own middle and not from n by the nominal area.

(c) Spread of the jump field: 65 mG at 0.475 K, falling to about 20 to 35 mG from 0.7 to 1.07 K; "the histograms get broader as the
temperature is lowered". One count at a time throughout. Dependence on ramp rate: not reported.

(d) Compared with thermally activated phase slips (LAMH) with no free parameter left. Mean field "roughly" reproduced; measured spreads
"systematically smaller than the prediction"; the exponent needs a factor eta of about 1.2 to 1.6 at 0.8 K rising to 2 to 6 near 1.07 K.

## F (Bluhm 2007)
(a) Not reported. The loop was still there at the highest temperature shown, 1.10 K (0.88 Tc), mismatch 1.9.

(b) Mean mismatch phi_t and mean step <dn> over all transitions, from the vector inset of Fig. 2(a) (reading error 0.02; the
scatter of single transitions is at most 0.05):

| T (K) | 0.23 | 0.30 | 0.40 | 0.50 | 0.60 | 0.70 | 0.80 | 0.90 | 0.96 | 1.00 | 1.05 | 1.10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mismatch | 6.60 | 6.39 | 6.00 | 5.53 | 5.03 | 4.49 | 3.92 | 3.31 | 2.91 | 2.64 | 2.29 | 1.92 |
| <dn> | 6 | 6 | 5 | 5 | 4 | 3 | 3 | 2 | 1.3 | 1 | 1 | 1 |

Other rings of R = 2 um on the same chip (w 70 to 140 nm), mismatch at 0.23, 0.60, 1.00 K: from 4.85, 3.87, 2.41 (w = 70 nm, lowest)
to 6.23, 4.86, 2.81 (w = 70 nm, highest). One ring of R = 1 um (width not given): 3.03, 2.41, 1.51, and 1.20 at 1.10 K.

(c) "The results show no significant dependence on sweep frequency from 0.6 to 9.6 Hz." With the sensor touching the sample the mismatch
flattened below 0.35 K, by 0.1 at 0.2 K. The step grows from 1 near 1 K to 6 below 0.38 K. "Below T ~ 0.5 Tc, the ring decays into the
ground state over an increasing range of flux bias points."

(d) Compared with sqrt(R^2/xi^2 + 1/2)/sqrt(3) (Ginzburg-Landau stability): the measured value "varies significantly between nominally
identical rings, and is up to 30 % smaller than the measured value of R/sqrt(3) xi(T), with the largest deviation for the smallest w",
laid mostly to imperfections. For F itself with the listed xi the formula gives 6.9 at 0.25 K, 5.4 at 0.6 K, 2.8 at 1.0 K, 1.9 at 1.1 K (my
arithmetic), against 6.55, 5.03, 2.64, 1.92 seen. The step sizes were not explained: time-dependent theory fits only with an unphysical parameter.

## G (Bluhm 2006)
(a) Between 1.47 K (loop) and 1.50 K (none), 0.96 to 0.98 Tc. Fig. 1 caption: "(a) no transitions, (b),(c) hysteretic and (d) thermal
equilibrium".

(b) From the vector curves of Fig. 1 (middle of each averaged jump, up and down sweeps together):

| T (K) | up-jumps | down-jumps | mismatch |
| --- | --- | --- | --- |
| 1.00 | none within +-3.4 | none | more than 3.4 |
| 1.40 | -0.34, 0.66, 1.66, 2.66 | 0.31, -0.69, -1.69, -2.69 | 1.68 +- 0.02 (spread 1.56 to 1.77) |
| 1.47 | -0.25, 0.75, 1.75, 2.74 | 0.23, -0.78, -1.78 | 0.76 +- 0.02 (spread about +-0.1) |
| 1.50 | -0.51, 0.50, 1.49 | 0.48, -0.53, -1.52 | 0.50 (no loop) |

Arithmetic at 1.40 K: the up sweep leaves the branch n = -2 at -0.34, 2 - 0.34 = 1.66; the down sweep leaves n = +2 at 0.31, 1.69.

(c) "phi_t increases very weakly with increasing field sweep frequency, as expected for thermally activated behavior." No numbers.

(d) Ginzburg-Landau current with a thermally activated jump rate, "excellent fits", but the transition point was a free parameter.

## H (Bert 2011, ring b)
(a) Between 1.450 K (loop) and about 1.470 K, the lowest temperature plotted as equilibrium in Fig. 4(b); none at 1.480 K. So
0.93 to 0.945 Tc. Fig. 3: "The curves evolve from non-hysteretic with no fluxoids at low temperatures, through a hysteretic regime, to
non-hysteretic with a change in fluxoid number at every applied flux quantum near Tc." "Phase slips onset at ~ 1.3 K", meaning the first
ones seen within the swept range.

(b) From the vector curves of Fig. 3, with the drawn flux divided by the measured spacing of the jumps (1.03):

| T (K) | mismatch |
| --- | --- |
| 1.200 | no jump within +-4.8, so more than 4.7 |
| 1.350 | 3.25 to 3.35 |
| 1.450 | 1.17 +- 0.03 |
| 1.480 | 0.51 (no loop) |

Arithmetic at 1.450 K: first up-jump -2.93, first down-jump 2.89, from n = -4 and +4: (8 - 5.82/1.031)/2 = 1.18.

(c) As above with temperature. Rate dependence: not reported.

(d) Loss of hysteresis taken as a barrier of about 20 kT at 100 Hz; the susceptibility near Tc fitted by the von Oppen-Riedel model, good
for this ring. The loop's own width was not compared with a number.

## I (Polshyn 2018, ring 1)
(a) "Below 1.135 K, the fluxoid states are metastable and the peaks due to the dynamical effect vanish." 1.135 K = 0.976 Tc, for a
flux shaken by 6 mPhi0 at 7675 Hz. Above it transitions sit at n + 1/2. In the slow field sweep a small loop was left at 1.12 K, 0.963 Tc.

(b) From the vector curves of Fig. 9 (tip 600 nm above the ring; period 0.339 mT):

| T (K) | up-jumps, fraction | down-jumps, fraction | mismatch |
| --- | --- | --- | --- |
| 0.92 | 0.50 | 0.22 | 2.14 +- 0.1 |
| 1.01 | 0.96 | 0.76 | 1.60 +- 0.1 |
| 1.12 | 0.82 | 0.47 | 0.68 +- 0.06 |

Arithmetic: 2 x mismatch = (up - down) + a whole number; the whole number from where the long branch crosses zero (0.92 K: first up-jump
-7.50, zero -9.76, 2.26; first down-jump 7.26, zero 9.32, 2.06; so 2.14 and not 1.64 or 2.64).

(c) Relaxation rate at the half-quantum point, n = 3 to 4: 7.7e3 per second at 1.1372 K to 1.08e7 at 1.1445 K, nearly exponential in
temperature. The barrier drawn from it is 14 kT at 1.141 K. Field-sweep rate dependence: not reported.

(d) Compared with LAMH: "consistent with thermally activated behavior", but the barrier is 14 kT where theory gives 24.2 kT at 1.141 K; surface
roughness or the tip's field is suggested. The low-temperature loop was not compared with a number.

## J (Vodolazov 2003)
(a) Not reported (one temperature, about 0.4 K, a wide loop).

(b) First entry from n = 0 on the virgin curve, Fig. 6: 18.8 +- 0.3 G; the curve's zero sits at -1 to -2 G, so 19 to 21 G from balance. By the
nominal radius 6.58 G a quantum: 18.8/6.58 = 2.9, or 3.1 with the offset (2.3 to 3.9 over R = 0.9 to 1.1 um). By the ring's own spacing (jumps at
18.8, 34.5, 49.2 G, three counts each, 5.1 to 5.2 G a quantum, R about 1.12 um): 3.6 to 3.9. So 3.1 +- 0.8, the radius being the whole of the doubt.

(c) Steps of 3 near zero field, 2 at middling field, 1 near the critical field (185 G). Sweep rate and temperature: not reported.

(d) Ginzburg-Landau, first entry at (R/(sqrt(3) xi)) sqrt(1 + xi^2/(2 R^2)): they turn it round and get xi ~ 0.19 um at 0.4 K, "in agreement with" 0.18 um
from the mean free path. Counts of steps of 3, 2, 1: theory 6, 13, 22, seen 5, 21, 18. Critical field 223 G against 185 G.

## K (Kirtley 2003, BSCCO)
(a) Not stated as such. At 31.4 and 31.6 K (0.966, 0.972 Tc), with the field held, the count hops back and forth by itself at half-integer flux
(a few hops a second at 31.4 K, about 150 per second at 31.6 K, at Phi0/2). At 31.3 K under a 200 Phi0/s sweep it was still late.

(b) Fig. 5 plots the rate of N to N + 1 against flux. From the vector points, N = 0 to 1, flux where the rate is 1e2 and 1e3 per second:

| T (K) | at 1e2/s | at 1e3/s | likeliest mismatch at 200 Phi0/s |
| --- | --- | --- | --- |
| 30.0 | 2.88 | 3.04 | 3.1 |
| 30.4 | 2.36 | 2.54 | 2.6 |
| 30.9 | 1.76 | 1.96 | 2.0 |
| 31.3 | 1.10 | 1.31 | 1.4 |

The last column is worked here: the likeliest jump is where the rate equals the sweep rate times the slope of its logarithm, about 2e3 per second.
Reading error 0.05. The transitions are spaced 0.84 to 0.96 and not 1, so the mismatch drifts with N (30.0 K: 3.8 at N = -4, 2.5 at N = 3);
the authors' assignment of N was "made by following the transitions as they evolved with temperature".

(c) "both the fluxoid escape rates and the telegraph noise frequencies depend exponentially on temperature"; a decade of rate for each 0.17 to 0.24
quanta of flux. One count at a time near Tc.

(d) A vortex crossing the ring's width by thermal activation: energies within "approximately factors of 2" of those calculated from measurements
on the same ring; the predicted flux parts from the data at the lower temperatures.

## How sure
- Best numbers: F (vector plot of means), G, H at 1.45 K, E. Then A, B, C.
- D leans on the authors' formula. J has one point and a loose radius. K is another kind of ring.
- Rings opened and left out: Polshyn's ring 2 and Vodolazov's second ring (a constriction, a defect); Bluhm 2006's rings of w >= 190 nm (two
  coupled layers); Bert's ring e (R 1.82 um, w 850 nm, not a one-dimensional wire; loop at 1.965 K, none at 1.982 K, Tc 2.08 K); Pedersen 2001
  (steps of one and two seen, no threshold readable); Bourgeois 2005 and Ong 2007 (450,000 square loops read together).
