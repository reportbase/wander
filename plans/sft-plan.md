# SFT: the kept slot off an edge, and the read against the pivot, on a measured play

*Plan, predictions and kills written 19 December 2026, before the run's scripts (`runs/sft/sft.py`,
`runs/sft/sft_data.py`) and before any figure file of the papers below was opened (Claude; Tom: "what's next", then, to
"Shall I look for a measured spread of estimates and write the plan for the median test?", "yes"). The code was checked
free first (no `plans/sft-plan.md`, no `runs/sft/`, no SFT in SPN). Nothing above the "Runs" line is edited after a
run. It is a test under R1696: it puts the cycle's write off an edge, and the read as the pivot is moved from home to
the horizon, through a measured play, and measures what is kept and what the pivot costs.*

*What was asked for and what was found, said first.* HND left its second half unmeasured: with one read a digit the
leftover's median falls as 1/L while its mean square stays at 1, and the paper it read draws deviations only. The
search was for a measured spread of repeated estimates made with one read a digit over many slots. None was found. Six
e-prints were read as text (below); each draws deviations, single runs, or averages of several reads a digit. So the
median, the 90% point and the 1/π tail stay unmeasured, and this plan does not test them. What was found is narrower
and is what this plan tests: the kept slot's shares off an edge at L = 4, measured with the pivot moved by the digit
kept, and the read's shares at sixteen settings of that pivot, right and wrong.

*Declared beforehand, so the predictions are read fairly.*
- The paper used. Martín-López, Laing, Lawson, Alvarez, Zhou and O'Brien (2012), "Experimental realisation of Shor's
  quantum factoring algorithm using qubit recycling", *Nature Photonics* 6, 773, arXiv 1111.4147 (its source: one TeX
  file and three PDF figures; the e-print's sha256 17e5262074d98eab2d0439ec70c427db250ce743da7363df5894c5b9bdf11f0f).
- Read: its TeX, so the scheme and every number it states. Seen: the order of 4 modulo 21, which is 3, found to two
  bits by one control photon used twice, the first control measurement "the least significant digit in the final
  output", its outcome fed to the "iterated (semi-classical) Fourier transform" as the identity or the gate R = |H⟩⟨H|
  − i|V⟩⟨V|; post-selection in place of feed-forward; the work register a qutrit; the ideal shares of the outputs 00,
  01, 10, 11, "3/8, 1/4, 1/8 and 1/4", and the measured "fidelity of 99 ± 4%" with them (one less half the summed
  differences); the first read "uniform with fidelity 99 ± 5%"; Figs. 3c and 3d, "16 probability distributions for the
  correct phase setting (i.e. 0)" and "15 incorrect settings", the first digit projected on 0; the ideal there, "two
  sinusoidal curves of full visibility … each bisected by a flat line", the full curves heralded by the work qutrit's
  state 2 and the flat lines by its states 0 and 1 together; "for the 8 probability distributions between … 0 and π …
  an average fidelity … of 91.6 ± 0.6%"; Fig. 3e, the distributions integrated over 0 to π, "near uniform"; error bars
  from "Poissonian counting statistics"; "Data were corrected for the measured difference in total coupling efficiency
  between the work register detectors".
- So the predictions on panels a and b (M1, M2) are not blind to the stated fidelities, and those on panels c, d and e
  (M3 to M5) are blind to the points and not to the ideal the paper states, which is the same arithmetic.
- Known beforehand and bearing on the kills: 91.6% is 0.084 from the ideal on average, where counting alone at the size
  the ± 0.6% implies (about 600 counts a setting) would leave about 0.03. So more than counting is in panels c and d.
  The plan lets it be in one place, the contrast q of the read on the whole pair (the play's, not predicted), and in
  the levels, which carry the authors' correction for the detectors (a calibration, reported and not judged). The
  shape, the flat lines and the two outcomes' complement are judged against counting alone, and may be killed by it.
- No figure file was opened. Of `Results03.pdf` only its kind was asked (`pdfinfo`, `pdfimages -list`): one page, no
  picture inside it. The same of the second paper's results figure.
- A second paper is reported and not judged. Monz, Nigg, Martinez, Brandl, Schindler, Rines, Wang, Chuang and Blatt
  (2016), "Realization of a scalable Shor algorithm", *Science* 351, 1068, arXiv 1507.08852 (sha256
  7b408b3e818b4972d79963856217b2f288d7b5e62bac3cc132dbd88224a124fb). Read: its captions and the passages on its
  results. Seen: 15 factored to three digits with the bases 2, 7, 8, 11, 13, periods 4, 4, 4, 2, 4, by "a semiclassical
  QFT combined with single-qubit readout, feed-forward and qubit recycling"; the squared statistical overlaps 0.968,
  0.964, 0.966, 0.901, 0.972. Its paints are on edges at L = 8, so it bears on HND's X1 and not on the spread.
- The four other e-prints read as text and not used: Higgins et al. (2009), arXiv 0809.3308 (sha256
  f1e504ac25e99544b7862426ef1c357675117f91c60aaf9f009cf8dd6d38b1ec), deviations scaled by √N again; Danilin et al.
  (2018), arXiv 1801.02230 (e40b89f3f3b22bbf82eed62650649089c7015ca507d8958c7b4314c1ea106eed), single runs' posteriors
  and resolution against time; Bonato et al. (2016), arXiv 1508.03983
  (38440f7aba404497361a9b1def3bb8c8768cc3f717d2ca0a2425089c18d6a0e1), densities averaged over 101 repetitions at five
  and seven reads a sensing time, and a variance against detuning; Córcoles et al. (2021), arXiv 2102.01682
  (4885d1190cffa2fb6c75b7891cd24738ef8537511280ae4c2de50796629caf98), a mean error a bit over 600 phases on noisy
  hardware, the estimate a weighted average of the two likeliest bitstrings. Searches by title for three more (Waldherr
  et al. 2012, Nusran et al. 2012, Chiaverini et al. 2005) returned nothing; they are from memory and were not read.
- The name. Reading the digits last first with the pivot moved by the digits kept is the semiclassical Fourier
  transform of Griffiths and Niu (1996), cited by both papers; HND named Kitaev's algorithm for it and not this, which
  is the nearer name.
- `runs/sft/bands.py` was written and run before this plan and reads no measured value. Its output,
  `runs/sft/bands.txt`, is the source of every band below (R1668) and is committed with the plan.
- Arithmetic done by hand and by machine before this plan (not recorded as a run): the numbers under "Worked out before
  the run".
- draw's labs were searched again (Fejér, phase estimation, Fourier transform): none. Here HND holds the product of the
  heats in fractions at rational leftovers; it measured no kept slot.
- Assumed, and said so where it bears: a panel's shares are counts over the panel's outcomes, n to a distribution, with
  the paper's Poisson bars; the sixteen settings are a sixteenth of a turn apart, checked against the figure's own
  axis.

## The question

HND worked out that off an edge the chance a slot is kept is the product of the heats along the handover's orbit, and
that the pivot moved by the digits kept is what brings each read home or to the horizon. Both were arithmetic.
Martín-López et al. measured the smallest case in which neither is trivial. The paint is at a third or two thirds of a
turn, or at none, the three mixed evenly (the order is 3); the slots are four, their edges at quarters, so two paints
of three are a third of a slot's width off an edge. A photon is sent through the turn doubled and read at K = 2, the
first digit; a second is sent through the turn as it is, with the pivot moved a quarter turn if the first digit was 1,
and read, the second digit. Then the pivot is set wrong on purpose, at sixteen places round the turn.

1. Off an edge, are the four slots kept in the shares the product of the heats gives?
2. As the pivot is moved from home to the horizon, is the read's share the heat at the pivot's half-slope where the
pair arrives whole, and the corner's half whatever the pivot where it does not?
3. What does a wrong pivot cost the write?

## Worked out before the run

- **X1, the kept slot off an edge.** With the paint a third of a turn and L = 4, the leftover half-slope from the
  nearest edge is u = 2 − √3, the orbit u, 1/√3, √3, and the four slots (0, 1, 2, 3) are kept in 1/16, 3(2 + √3)/16,
  3/16, 3(2 − √3)/16: 0.0625, 0.6998, 0.1875, 0.0502. At two thirds of a turn the same, mirrored. At no turn slot 0,
  certainly. Mixed evenly: 3/8, 1/4, 1/8, 1/4, the paper's ideal. The nearest slot is kept in 0.6998 of the records at
  these two paints.
- **X2, the first read is even, and what it leaves.** The first read's heats at the three paints are 1, 1/4, 1/4, so
  its digit is 0 in exactly half the records. Given the digit 0 the three paints stand as 2/3, 1/6, 1/6; given 1, as 0,
  1/2, 1/2.
- **X3, the second read against the pivot.** With the first digit 0 and the pivot off by a half-slope f, the digit 0 is
  read in 1/2 + (1/4)(1 − f²)/(1 + f²). It parts by where the work register is found. On the way the last step does not
  touch (half the records) the pair read is whole: the shares are the heat 1/(1 + f²) and f²/(1 + f²), full contrast.
  On the other two ways together (half the records) the pair is at the corner: a half each, whatever the pivot. So the
  four shares at a pivot are (1/2)/(1 + f²), 1/4, (1/2)f²/(1 + f²), 1/4.
- **X4, what a wrong pivot costs.** A pair arriving whole, as from a paint on an edge, has its slot kept in the heat
  1/(1 + f²) of the records: certainly at the right pivot, in half at f = 1, never at the horizon, where the slot two
  off is kept. With the first digit 0 and its pivot off by f, the outputs 00 and 10 are 1/4 ± (1/8)(1 − f²)/(1 + f²):
  3/8 and 1/8 at home, equal at f = 1, exchanged at the horizon. With the first digit 1 and its pivot off by f, the
  outputs 01 and 11 are 1/4 ± (1/8)·2f/(1 + f²). Over nine pivots even in the writer's turn from home to the horizon,
  00 and 10 are 1/4 each; over eight, the horizon left out, 17/64 and 15/64. The two digits at the right pivots are
  0.0944 bits short of two even bits.
- **X5, on edges** (HND's X1 at L = 8). Paints at quarters of a turn give the outputs 0, 2, 4, 6, a quarter each, every
  read at home or the horizon; paints at halves give 0 and 4.

## Predictions and kills

The exact part, `runs/sft/sft.py`. Slopes held as pairs in the rationals with √3 adjoined; the compiled circuit's
amplitudes in the Gaussian rationals; the sixteen pivots' pairs by composition from one pair got by roots. No
arctangent and no trigonometric call.

- **X1.** The product of the heats along the orbit, HND's closed form U²(1 + u²)/(L²u²(1 + U²)), and the circuit's
  amplitudes give the four numbers at each paint and 3/8, 1/4, 1/8, 1/4 mixed. *Kill:* any not equal exactly.
- **X2.** The first digit's share is 1/2 and the paints' weights are as stated. *Kill:* any not equal exactly.
- **X3.** For 200 rational f the circuit's four shares are (1/2)/(1 + f²), 1/4, (1/2)f²/(1 + f²), 1/4. *Kill:* any not
  equal as fractions.
- **X4.** For 200 rational f the circuit's outputs are as stated, in both branches. *Kill:* any not equal as fractions.
  The nine pivots' means of 00 and 10 are 1/4 and the eight pivots' 17/64 and 15/64 (*kill:* off by more than 10⁻¹²);
  the two digits are 0.0944 bits short of two (*kill:* off by more than 0.0001).
- **X5.** At L = 8 with paints at quarters and at halves every read's heat is 0 or 1 and the outputs are as stated.
  *Kill:* any other.

The measured part, `runs/sft/sft_data.py`, reads `Results03.pdf`. Its bars and points are taken as the file writes
them: a bar's height is its drawn path's top, a point its path's middle, an axis is fixed by its tick marks and their
labels, a series by the figure's own key, colour or caption. If a panel's marks cannot be matched to what the caption
says it holds, that panel is "not testable", neither held nor killed. The size n of a panel's distributions is taken
from its own error bars, the median over its bars of p(1 − p)/σ²; the band is `bands.txt`'s row at the largest tabled n
not above it. If a panel draws no bars, n is 112 for panel a, 50 for panel b and 600 for panels c and d, the sizes the
stated ± 4%, ± 5% and ± 0.6% imply. 0.005 is added to each band for the reading.

- **S1, the sizes** (a check of the reading, not a kill). The bars' n is within a factor 3 of 112, 50 and 600.
- **M1, panel a, the kept slot** (not blind to 99 ± 4%). The outputs 01 and 11 are each within the band of 1/4, and 00
  and 10 together within the band of 1/2, whatever the contrast. The output 00 is kept more than 10, by between "g low"
  and "g high". *Kill:* any outside. And one contrast serves both panels: 00 less 10 equals the fitted size of the
  whole-pair curves of panels c and d (M3) within √2 times the "|s|" band. *Kill:* outside.
- **M2, panel b, the first read** (not blind to 99 ± 5%). The digit 0 is within the band of 1/2. *Kill:* outside.
- **M3, panels c and d, the whole pair.** Each of the two series heralded by the untouched way is fitted by a level, a
  part along (1 − f²)/(1 + f²) and a part along 2f/(1 + f²), f the pivot's half-slope from the setting called correct.
  (a) The shape is the heat's: the rms about the fit is within "rms_f". (b) The zero is at the setting called correct:
  the leftover slope, the second part over the first, is under 0.1989, half a setting. (c) The two outcomes are
  complements: the two sizes differ by less than "k". *Kill:* any outside. The contrast q, four times the size, is
  reported; it is the play's.
- **M4, panels c and d, the corner.** Each of the two series heralded by the other two ways has no part that follows
  the pivot: its fitted size is within "amp_l", its rms within "rms_l". *Kill:* either outside. The four levels are
  reported against 1/4 with "lev_f" and "lev_l" and not judged (the authors' correction).
- **M5, panel e, the pivot averaged.** The two outcomes that are 00 and 10 differ by no more than 1/32 and √2 times the
  "|s|" band. *Kill:* outside. Reported: its other outcomes, which depend on how the first digit's other branch was put
  in, and panel e against the mean of panels c and d over the settings its caption names.
- **Reported, Monz et al.** The shares on and off the orbit's slots for the five bases, from
  `Paper_ShorResults_fixed.pdf`, with one check of the reading (S2): the share on the orbit's slots is no less than the
  stated overlap. No kill.

## Sizes

From `runs/sft/bands.txt` (4,000 whole samples a cell, seed 20261219, the widest over q = 0.5, 0.75 and 1; 99% points,
and for "g" the 0.5% point at q = 0.5 and the 99.5% point at q = 1).

| panel | n | bands |
| --- | --- | --- |
| a | 100 | \|d01\|, \|d11\| 0.1100; \|s\| 0.1300; g −0.0600 to 0.4200 |
| a | 200 | \|d01\|, \|d11\| 0.0800; \|s\| 0.0900; g 0.0000 to 0.3750 |
| b | 50 | 0.1800 |
| b | 100 | 0.1300 |
| c, d | 400 | rms_f 0.0326; rms_l 0.0328; k 0.0933; amp_l 0.0249; lev_f 0.0147; lev_l 0.0153 |
| c, d | 800 | rms_f 0.0229; rms_l 0.0232; k 0.0647; amp_l 0.0176; lev_f 0.0104; lev_l 0.0105 |

The file holds every n from 25 to 6,400.

## What it would show

If nothing is killed: HND's product of the heats is measured where it is smallest and not trivial, four slots with the
paint a third of a slot's width off an edge, and the read's share is the heat at the pivot's half-slope as the pivot is
moved from home to the horizon, on the half of the records where the pair arrives whole. The corner lines would show
the other half: there the read holds a half whatever the pivot, and the write gains nothing from moving it. A wrong
pivot then costs a slot by the heat itself: kept in 1/(1 + f²) of the records, in half of them at f = 1.

It would not show the median, the 90% point or the tail of HND's X4: no source found draws a spread of repeated
estimates, and four slots have no tail to speak of. It would not show anything about the stage: the slots are even in
the writer's turn, the play's layout (R1695). Every piece is known: Shor's order finding, the semiclassical Fourier
transform of Griffiths and Niu, the iterative order finding of Parker and Plenio and of Mosca and Ekert, Fejér's
kernel, and the authors' own ideal curves. It would be a reproduction (R1598). The series' part would be the statement
in slopes: the four shares as products of heats along the handover's orbit, the read against the pivot as the heat 1/(1
+ f²) from home to the horizon, and the corner as what a mixed play leaves of it.

A kill in M3 or M4 would say that the play's faults are not a contrast alone at the size counting allows; it would be
recorded as that, and the exact part would stand by itself.

## Runs

### Run 1 (19 Dec 2026; exact part `python3 runs/sft/sft.py`, output `runs/sft/run1.txt`, under a second; measured part
`python3 -I runs/sft/sft_data.py <Results03.pdf> <Paper_ShorResults_fixed.pdf>`, output `runs/sft/run1-data.txt`, a
minute; both executed more than once: see "Faults")

- **Nothing killed.** X1 to X5, M1, M2, M3 (a) and (b), M4 and M5 held. M3 (c) held and tested nothing (below). The
  paper's stated 91.6% for panels c and d was not reproduced from the figure.
- **X1 held.** At a third of a turn the leftover half-slopes from the four edges are √3, 2 − √3, −1/√3, −(2 + √3), each
  orbit ending at U = √3, and the slots are kept in 1/16, 3/8 + (3/16)√3, 3/16, 3/8 − (3/16)√3 (0.0625, 0.6998, 0.1875,
  0.0502): the product of the heats, HND's closed form and each other, equal in the rationals with √3. Mixed over the
  three paints, and by the compiled circuit's amplitudes in the Gaussian rationals: 3/8, 1/4, 1/8, 1/4.
- **X2 held.** The first read's heats are 1, 1/4, 1/4; the digit 0 in exactly 1/2; the paints given 0 stand as 2/3,
  1/6, 1/6 and given 1 as 0, 1/2, 1/2.
- **X3 held.** 200 rational f: the circuit's four shares are (1/2)/(1 + f²), 1/4, (1/2)f²/(1 + f²), 1/4 as fractions.
  The pair arrives whole on the work register's way "1", the one the last controlled step leaves alone.
- **X4 held.** 200 rational f in each branch: 00 and 10 are 1/4 ± (1/8)(1 − f²)/(1 + f²); 01 and 11 are 1/4 ±
  (1/8)·2f/(1 + f²). Nine pivots at sixteenths: 1/4 and 1/4; eight: 17/64 and 15/64, to 15 places. The two digits are
  0.0944 bits short of two. Added after the figure was read: its eight pivots, a fourteenth of a turn apart with home
  and the horizon both in, give 1/4 and 1/4.
- **X5 held.** Eight slots, paints at quarters and at halves: every read at home or the horizon; the outputs 0, 2, 4, 6
  and 0, 4.
- **The figure.** `Results03.pdf` (sha256 ec80dc10c1bb4d18015be8dcedcbd2215dd30ffc107800765c4e0474775bd7d4) writes
  every bar, point and error bar as coordinates; read with pdfplumber 0.11.10. The axes' ticks lie on their labels
  within 0.00003. In panels c and d the markers stand on whole points (a hundredth of a share); the error bars do not,
  so each point is given twice, by its marker (the plan's rule) and by its bar's middle. No verdict differs between the
  two.
- **S1.** The sizes from the bars: 121 (panel a), 61 (b), 395 (c and d), against the 112, 50 and 600 the stated
  uncertainties implied. Band rows n = 100, 50, 200.
- **M1 held** (not blind). Panel a: 0.3860, 0.2432, 0.1241, 0.2468 for 00, 01, 10, 11 (bars 0.052, 0.039, 0.019,
  0.039). 01 and 11 are 0.0068 and 0.0032 from 1/4 (band 0.115); 00 and 10 together 0.0101 from 1/2 (band 0.135); 00
  less 10 is 0.2619 (band −0.065 to 0.425), and 0.0155 from the whole-pair curves' size, 0.2465 (band 0.189). One less
  half the summed differences from the ideal is 0.989, the paper's 99%. The bands are wide: 121 counts.
- **M2 held** (not blind). Panel b: 0.5101 and 0.4899 (band 0.185 about 1/2).
- **M3 (a) held.** The whole-pair series fitted at the figure's own settings: level 0.2513, size 0.2465, rms 0.0251
  about the heat's shape (band 0.0504; 0.0515 simulated again at the figure's settings; 0.0376 at the next row, n =
  400). The contrast is 0.986 (0.981 by the bars' middles), the play's.
- **M3 (b) held, by the figure's axis.** The zero's leftover slope is 0.059 (0.062), under 0.1989. See the second
  fault.
- **M3 (c) held and is no test.** Panel d's two series are panel c's taken from 1/2, setting by setting, to the fourth
  place: the figure gives each herald's two outcomes a half between them. So the complement is the figure's
  construction, and panels c and d hold one whole-pair series and one corner series, not two of each.
- **M4 held.** The corner series: fitted size 0.0074 (band 0.0406; 0.0299 at the next row), rms 0.0091 (band 0.0517).
  Its level is 0.2607 in panel c and 0.2391 in panel d, 0.011 either side of 1/4 (reported; band 0.026).
- **M5 held.** Panel e: 0.2573, 0.2264, 0.2528, 0.2636; 00 and 10 differ by 0.0044 (limit 0.220). Reported: 01 and 11
  are 0.024 and 0.014 from 1/4; panels c and d averaged over the eight settings from home to the horizon give 0.2516
  and 0.2482 for 00 and 10.
- **Reported, Monz et al.** `Paper_ShorResults_fixed.pdf` (sha256
  d9025a7eb8d2d759fce047a519de07ce46bf6481167b10398285cd792d6c0596). The share on the orbit's slots: 0.9744, 0.9655,
  0.9689, 0.9011, 0.9722 for the bases 2, 7, 8, 11, 13; off them 0.026 to 0.099. The overlaps worked from the bars are
  0.968, 0.964, 0.966, 0.901, 0.972, the stated ones to the third place (S2 so). At base 11 (the orbit 0 and 4) the
  slots 2 and 6 hold 0.024 and 0.033, most of what is off.

**Faults.**
- The plan assumed the sixteen settings a sixteenth of a turn apart. On the figure's axis they are 0.0712 of a turn
  apart, a fourteenth, three before the setting called correct and twelve after. The fits use the figure's fourteenths;
  the plan's bands, simulated at sixteenths, judge, and bands simulated again at fourteenths (in `sft_data.py`, reading
  nothing measured but the spacing and the row) are given beside them. No verdict differs.
- The points' own period is nearer a fifteenth. The first and the sixteenth points are equal (0.3827 and 0.3827), and
  fitted at a fifteenth of a turn the rms falls to 0.0133 (0.0114), against 0.0251 at a fourteenth, 0.0295 at a
  sixteenth and 0.0908 at a twelfth. At a fifteenth the zero's leftover slope is 0.212, past the plan's 0.1989. The
  plan said the settings are those of the figure's axis, so M3 (b) stands held by that rule; which spacing the
  experiment used is not settled by the figure, and the paper's text does not say.
- The plan took the stated 91.6% as 0.084 from the ideal and expected more than counting in panels c and d. From the
  figure the eight settings from home to the horizon are 0.977 by the paper's own measure (0.976 on the whole-pair
  herald alone); no way tried gives 0.916. The expectation was not borne out: the shape's rms is inside counting's
  band.
- M3 (c) was written as a prediction and is the figure's construction.
- `sft.py` first ran X3 and X4 with 164 slopes, then with the 200 planned. `sft_data.py` was executed several times
  while its reported rows were added (the complement, the stated 91.6%, the other spacings) and its lines shortened. No
  verdict moved.
- The plan's bands for M5 were set as √2 times a band of panel a; they are far wider than the difference measured, and
  M5 says little.

**What it shows.** The kept slot off an edge is measured where it is smallest: four slots, the paint a third of a
slot's width off an edge, and the shares 0.386, 0.243, 0.124, 0.247 against the product of the heats' 3/8, 1/4, 1/8,
1/4, on 121 counts, so within a tenth and no closer. The read against the pivot is the sharper half: as the pivot is
moved round, the share where the pair arrives whole follows the heat's shape within counting on about 400 counts a
setting, at a contrast of 0.986, and where it does not the share holds at a half, its fitted size 0.007. The median,
the 90% point and the tail of HND's X4 are not measured here or anywhere found. `npm test` not run.
