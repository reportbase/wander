# SCR inputs: superconducting rings, one entry per ring

Inputs only. What was observed is in `answers.md` and is not hinted at here. Papers were read as arXiv PDFs (24 Dec 2026).
"Quoted" text is the paper's. "Inferred" marks anything worked out here. 1 Phi0 = 20.678 G um^2; the field of one quantum
is worked from pi R^2 with the listed R.

## Compact table

| ID | paper | R (um) | w (nm) | d (nm) | xi(0) (nm) | where xi came from | Tc (K) | 1 Phi0 (G) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | Petkovic 2016 | 0.288 | 65 (80 nominal) | 90 | 214(2); 205(15) from transport | fit of current curves; mean free path | 1.32 | 79.36 |
| B | Petkovic 2016 | 0.406 | 48 (65) | 90 | 202(2); 205(15) | same | 1.32 | 39.93 |
| C | Petkovic 2016 | 0.538 | 65 (80) | 90 | 208(2); 205(15) | same | 1.32 | 22.74 |
| D | Petkovic 2016 | 0.780 | 51 (65) | 90 | 190(3); 205(15) | same | 1.32 | 10.82 |
| E | Petkovic 2020 | 0.5468 | 64 | 90 | 210.6 | fit of the whole I(B) | 1.32 | 22.01 |
| F | Bluhm 2007 | 2 | 180 | 60 | about 165 to 170 at 0.25 K (table below) | fit of small-amplitude curves | 1.25 | 1.646 |
| G | Bluhm 2006 | 1.2 | 120 | 40 (total film) | about 70 | fit of current curves | about 1.53 | 4.571 |
| H | Bert 2011, ring b | 1.97 | 90 | 40 nominal, less in effect | about 80 (sample) | fit of current curves | 1.555 | 1.696 |
| I | Polshyn 2018, ring 1 | 1.40 | 212 | 45 Al on 5 Ti | 108 | Tc against perpendicular field | 1.163 | 3.358 |
| J | Vodolazov 2003 | 1.0 +- 0.1 | 250 +- 50 | not given | 180 | mean free path | about 1.25 | 6.58 |
| K | Kirtley 2003 (another kind: wide, high-Tc) | 20 inner, 40 outer | 20,000 | 300 | 3.2 | assumed | 32.5 | effective area, below |

All are aluminium but K. xi(0) in A to H is the two-fluid form's prefactor, xi(T) = xi(0) sqrt((1 + t^2)/(1 - t^2)), t = T/Tc.
In I it is the Ginzburg-Landau one, xi(T) = xi(0)/sqrt(1 - t). These two agree near Tc (both go as 1/sqrt(1 - t)) and differ at low t.

## A, B, C, D
- Paper: I. Petkovic, A. Lollo, L. I. Glazman, J. G. E. Harris, 2016, Nature Communications 7, 13551, arXiv 1601.02643.
  Full text and supplement opened.
- Cantilever torque magnetometry on arrays of nominally identical rings, not single rings: 1680 (A), 990 (B), 550 (C), 242 (D).
  Spread of radius within an array 2.0, 2.1, 1.5, 1.9 nm (A, B, C, D).
- Material: evaporated aluminium. d = 90 nm.
- R, w (fitted / nominal), xi0, lambda0, Pearl lambda_P0, critical field Bc3,0 (Supplementary Table I):
  - A: 288 nm, 65/80 nm, 214(2) nm, 97(1) nm, 104(2) nm, 0.0796(6) T
  - B: 406 nm, 48/65 nm, 202(2) nm, 95(1) nm, 100(2) nm, 0.1107(7) T
  - C: 538 nm, 65/80 nm, 208(2) nm, 95(1) nm, 101(2) nm, 0.0830(6) T
  - D: 780 nm, 51/65 nm, 190(3) nm, 98(1) nm, 107(2) nm, 0.1131(7) T
- Normal state: mean free path only. "Transport measurements of Al wires that were co-deposited with the rings studied here give
  le = 35 +- 5 nm [1]; this corresponds to xi0 = 205 +- 15 nm" (by xi0 = 0.855 sqrt(1.6 um x le)). Resistivity and resistance
  per length: MISSING.
- xi0: fitted to the smooth current branches, "very accurately set by the rings' critical field Bc3". The transport value
  205(15) nm is independent of any fluxoid data; use it if independence matters.
- Laws used: xi(T) as above; lambda_P(T) = lambda_P0/(1 - t^4).
- Tc: fits give 1.316(1), 1.391(4) (from lambda_P) and 1.318(2) K; 1.32 K used here.
- Self-inductance 0.5 to 2.3 pH, smallest to largest ring.
- Temperatures measured (mK), Supplementary Fig. 2:
  - A: 405, 473, 554, 617, 758, 861, 921, 993, 1037, 1073, 1115, 1158, 1204, 1241
  - B: 406, 542, 660, 762, 826, 876, 926, 969, 1030, 1077, 1133, 1171, 1215, 1230, 1251
  - C: 412, 471, 547, 628, 695, 758, 812, 861, 908, 956, 1002, 1061, 1109, 1158, 1204, 1205, 1228, 1255
  - D: 406, 469, 589, 673, 757, 811, 917, 999, 1105, 1169, 1231, 1254
- Best worked at low n (small field): A 758, 993, 1158 mK; B 762, 1030, 1251 mK; C 758, 1061, 1228 mK; D 757 to 1254 mK.
- Sweep rate: MISSING (not stated). The later paper by the same group (E) used 13 mG/s; that this holds here is a guess.

## E
- Paper: I. Petkovic, A. Lollo, J. G. E. Harris, 2020, Physical Review Letters, "Phase-slip statistics of a single isolated
  flux-biased superconducting ring", arXiv 1910.12296. Full text and supplement opened.
- One aluminium ring, cantilever torque magnetometry. R = 546.8 nm, w = 64 nm (fitted), d = 90 nm.
- Normal state: "the ring's resistance ~ 10 Ohm (based on a measurement of the mean free path of an aluminum wire on the same
  chip)". Inferred: 10 Ohm / (2 pi x 0.5468 um) = 2.9 Ohm/um. Mean free path of this chip: not given.
- xi0 = 210.6 nm, lambda0 about 110 nm, Bc3,0 = 894.6 G. FITTED to the whole measured I(B) record, fluxoid changes included,
  so not wholly independent. The sister value from transport, 205(15) nm (A to D), is.
- Tc = 1.32 K, taken by the authors from the arrays (main text says 1.3 K).
- Transition studied: between n = 12 and n = 13, field near 300 G (so the field in the wire's width matters: finite-width effect).
- Temperatures: 475, 525, 600, 700, 800, 900, 1000, 1050, 1070, 1080 mK.
- Field ramp: 13 mG/s = 5.9e-4 Phi0/s. Several hundred events at each temperature.

## F
- Paper: H. Bluhm, N. C. Koshnick, M. E. Huber, K. A. Moler, 2007, "Multiple fluxoid transitions in mesoscopic superconducting
  rings", arXiv 0709.1175 (journal reference not found in the PDF). Full text opened.
- One aluminium ring of thirteen, read by itself by scanning SQUID. R = 2 um, w = 180 nm, d = 60 nm. Tc = 1.25 K.
- Normal state: mean free path, itself inferred from xi: "Using xi0 = 1.6 um for pure bulk Al [13] and xi(0) = 140 to 180 nm
  depending on w, obtained as described below, we infer a mean free path of le = 1.4 xi(0)^2/xi0 = 17 to 28 nm." No resistance: MISSING.
- xi(T) and lambda(T): fitted to the bending of the current branches in a separate smaller-amplitude run, not to the transitions.
  Read from the vector figure 1(f), (g) (this ring; reading error about 0.005 um and 0.5 um^-2):

  | T (K) | 0.25 | 0.30 | 0.40 | 0.50 | 0.60 | 0.70 | 0.80 | 0.90 | 0.95 | 1.00 | 1.05 | 1.10 | 1.15 | 1.20 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | xi (um) | 0.167 | 0.170 | 0.178 | 0.195 | 0.216 | 0.247 | 0.282 | 0.337 | 0.370 | 0.419 | 0.479 | 0.614 | 0.770 | 1.066 |
  | 1/lambda^2 (um^-2) | 73.8 | 73.4 | 72.8 | 71.0 | 67.9 | 62.6 | 55.4 | 46.2 | 40.9 | 35.0 | 28.8 | 22.1 | 14.7 | 6.7 |

- Temperatures: 0.23 to 1.10 K in 10 mK steps.
- Field: flux swept as a sine at 0.6 Hz; amplitude not stated, about 11 Phi0 from the figure's axis (inferred), so a peak rate of
  about 40 Phi0/s. 40 sweeps at each temperature.

## G
- Paper: H. Bluhm, N. C. Koshnick, M. E. Huber, K. A. Moler, 2006, Physical Review Letters 97, 237002, arXiv cond-mat/0608287.
  Full text opened.
- One aluminium ring, scanning SQUID. R = 1.2 um, w = 120 nm, d = 40 nm total. The film is dirty and layered (oxidised part way);
  the authors find rings of w <= 120 nm to act as one superconductor. The superconducting thickness is less than 40 nm, amount not given.
- Normal state: "Using xi0 = 1.6 um for pure bulk Al [13] and xi_GL(0) ~ 70 nm for our rings, as derived below, we infer a mean free
  path of le = 1.4 xi_GL(0)^2/xi0 = 4 nm." Inferred from xi, not measured. No resistance: MISSING.
- xi_GL(0) about 70 nm (figure 2(b)'s curve starts near 73 nm): FITTED to the ring's current curves, for some temperatures in one
  fit with the fluxoid behaviour, so not wholly independent.
- Penetration depth: lambda(0)^-2 about 5.3 um^-2, lambda(0) about 0.43 um (read from figure 2(a) inset, representative
  120 nm ring); lambda(T)^-2 = lambda(0)^-2 (1 - t^4).
- Tc about 1.53 K (inferred: the 120 nm curve reaches zero there in figure 2(a)).
- Temperatures: 1.00, 1.40, 1.47, 1.50 K.
- Field: flux varied as a sine "at a few Hz", amplitude about 3.4 Phi0 (figure axis; inferred); exact frequency MISSING.

## H
- Paper: J. A. Bert, N. C. Koshnick, H. Bluhm, K. A. Moler, 2011, Physical Review B 84, 134523, arXiv 1008.4821. Full text opened.
- One aluminium ring (sample I, ring b), scanning SQUID, the same film as G. R = 1.97 um, w = 90 nm, d = 40 nm nominal.
  Fitted superconducting cross-section wd = 583 nm^2 (95% range 492 to 1177), against 3600 nominal.
- Normal state: le = 8.5 nm (4.4 to 10.4), fitted to the ring's susceptibility near Tc, not from a resistance. The text's example for
  this film is le = 4 nm. Resistance: MISSING.
- xi(0) about 80 nm and lambda(0) about 800 nm for the sample: "we used Ginzburg Landau models to fit a zero temperature penetration
  depth ... and coherence length". Fitted to the current curves.
- Tc = 1.555 K (1.550 to 1.556); figure caption 1.56 K.
- Temperatures: 1.200, 1.350, 1.450, 1.480 K.
- Field: flux varied "by several flux quanta at a few Hertz"; amplitude 4.8 Phi0 (figure axis; inferred). Exact frequency MISSING.

## I
- Paper: H. Polshyn, T. R. Naibert, R. Budakian, 2018, Physical Review B 97, 184501, "Imaging phase slip dynamics in micron-size
  superconducting rings", arXiv 1703.08184. Full text opened.
- One aluminium ring of uniform width (their ring 1), read by a magnetic tip on a cantilever. R = 1.40 um, w = 212 nm,
  45 nm Al on 5 nm Ti. (Their ring 2 has a constriction and is left out.)
- Normal state: MISSING (no resistance, no mean free path).
- xi(0) = 108 nm, from the fall of Tc in a perpendicular field, xi(0) = sqrt(3) Phi0/(pi w Bck(0)). INDEPENDENT of the fluxoid data.
  xi(T) = xi(0)/sqrt(1 - T/Tc).
- Penetration depth: lambda(T) = 164/sqrt(1 - T/Tc) nm (their text; derived from the ring's own dynamical signal by a model, so not independent).
- Tc = 1.163 K.
- Temperatures: field sweeps at 0.92, 1.01, 1.12 K; tip scans in the last 30 mK or so below Tc.
- Time: field-sweep rate MISSING. In the tip scans the flux is shaken at the cantilever's 7675 Hz by 6.3 mPhi0.
  The tip puts an uneven field of up to about 2.5 mT on the ring.

## J
- Paper: D. Y. Vodolazov, F. M. Peeters, S. V. Dubonos, A. K. Geim, 2003, Physical Review B 67, 054506, arXiv cond-mat/0209262.
  Full text opened.
- One aluminium ring, ballistic Hall magnetometry, the one without the artificial defect. R = 1.0 +- 0.1 um, w = 0.25 +- 0.05 um.
  Thickness: MISSING.
- Normal state and xi: "The superconducting coherence length was xi(T = 0) ~ 0.18 um. The latter was calculated from the electron mean
  free path l ~ 25 nm of macroscopic Al films evaporated simultaneously with the Al rings." INDEPENDENT of the fluxoid data.
- Penetration depth: MISSING. Tc about 1.25 K. Temperature: about 0.4 K only. Sweep rate: MISSING.

## K (another kind; use only if the law covers wide two-dimensional rings)
- Paper: J. R. Kirtley, C. C. Tsuei, V. G. Kogan, J. R. Clem, H. Raffy, Z. Z. Li, 2003, Physical Review B 68, 214505,
  arXiv cond-mat/0302415 (earlier account of the same ring: cond-mat/0103474). Both opened.
- One ring of underdoped Bi2Sr2CaCu2O8+d, scanning SQUID. Inner diameter 40 um, outer 80 um, d = 300 nm. Wider than its Pearl
  length only at low temperature; far wider than xi always, so it is not a one-dimensional wire.
- Effective area 2895 um^2 (measured), 2719 (calculated).
- Normal state: "these films have large normal-state resistivities rho ~ 1200 uOhm-cm". Inferred: rho/(W d) = 2.0 Ohm/um.
- xi: ASSUMED from the literature, 3.2/sqrt(1 - t) nm. Not measured.
- Penetration depth: 1 um at 6 K (Pearl length 7 um), 2.8 um at 30 K (Pearl length 54 um); the Pearl length about 240 um at 31.6 K.
- Tc = 32.5 +- 0.2 K (this ring).
- Temperatures: 30.0, 30.4, 30.9, 31.3 K (swept field), 31.4 and 31.6 K (field held or stepped, signal recorded over time).
- Sweep: 200 Phi0/s (stated for the 30.9 K data).

## Missing, in one place
- Measured resistance of a ring: none. Nearest are E (about 10 Ohm, from a mean free path) and K (resistivity).
- Mean free path measured apart from xi: A to D and J only.
- xi independent of the ring's own fluxoid curves: A to D (transport value), I, J.
- Sweep rate: missing for A to D, I, J; only "a few Hz" for G and H.
- Thickness: J missing; G and H uncertain (oxidised).
- Not used: Zhang and Price, Phys. Rev. B 55, 3128 (1997), not found on arXiv and not opened.
