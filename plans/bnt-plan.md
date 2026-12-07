# BNT: Born's weight as the read's share, on a Bell test's counts

*Plan written 28 November 2026, before any data was fetched or looked at. SPN R1291. Tom: "Merge, then run the test that
can fail", of `plans/born-reread.md`'s second offer.*

## What is tested

`plans/born-reread.md` sorted Born's rule:
- the ray is a read;
- the weight of each outcome is the read's share, rational in the slope (here the half-slope t = tan(φ/2) of the Bloch
  angle φ between the two analysers);
- each click is a write, and a frequency is a count tending to the share.

The draft it re-read took the Cauchy's own share (an arctangent, linear in the angle) for Born's number. For a
singlet-like pair, the two rules give different correlations between the two sides' outcomes:
- **Born:** the read's share gives E(φ) = −v·(1 − t²)/(1 + t²) = −v·cos φ, with one visibility v for every setting.
- **The draft:** a share linear in the angle gives E(φ) = −v·(1 − 2φ/π), the shape of Bell's local model (TPR).

At φ = 0, 90° and 180° the two agree, so tomography in H/D/R bases cannot tell them apart (checked before choosing data:
the Innsbruck tomography set, Zenodo 10927445, uses only those). They part at 45° and 135°, where Born gives ±1/√2 and
the linear share ±½. A Bell test with CHSH settings (analysers 0°/45° on one side and 22.5°/67.5° on the other, Bloch
angles 45° and 135°) is the case.

## Data

Weihs et al. 1998 (PRL 81, 5039), Innsbruck, long distance, polarisation-entangled photons. Coincidence counts per
setting pair and outcome, as summarised in Gill et al., *Optimal statistical analyses of Bell experiments*
(arXiv:2209.00702). The raw time tags are on Zenodo 7185335 (1.1 GB) and are not used in this run: their coincidence
windowing is a known analysis choice of its own. The source, licence and sha256 are to be recorded below once fetched.
If the paper gives no counts per outcome, the run stops and says so.

## Predictions (fixed now)

**P1 (one visibility).** The four CHSH correlations E(a, b), each from its four coincidence counts, take the form
±v/√2 with one v fitted from all four.
- Killed if χ² on 3 degrees of freedom (binomial errors) has p < 0.001.
- Killed if the fitted v is above 1 by more than 3 standard errors.

**P2 (not the linear share).** With v ≤ 1, the linear share bounds |S| by 2. Prediction: |S| > 2 by at least 5
standard errors.
- Killed otherwise.
- If P2 holds, the draft's rule is killed for every v.

**P3 (the share has no other side's setting in it).** Each side's single-outcome share, taken from coincidences, does not
depend on the other side's setting.
- For each side and each of its settings, the two values (one per setting of the other side) agree within binomial
  error. Killed if any of the four comparisons has p < 0.001.

**P4 (no Cauchy in the counts).** P4 is untested on summary counts and is stated for the raw run only. Per-block
frequencies at one setting pair scatter binomially (dispersion index within [0.7, 1.5]), with no heavy tail.

## What it can and cannot show

- **Born's rule.** These are standard quantum results (S = 2.73 ± 0.02 is the published value, known before this plan).
  A P1–P3 pass therefore confirms Born's rule as the bridge, not the framing apart from quantum mechanics.
- **What can fail.** The rational share (cos φ in one visibility) against the draft's linear share. P2 kills one of them.
- **Not tested:** why no local assignment of writes gives P2. That is Bell's result, and the framing adds nothing to it.

## Runs

**Data, fetched after the predictions above were committed.** Gill, *Optimal statistical analyses of
Bell experiments* (arXiv:2209.00702v3, Entropy version of 28 March 2023, CC BY 4.0), Appendix E: the raw counts of
Weihs et al. 1998 per setting pair and outcome, 14,573 coincidences in all. The PDF's sha256 is
bf820b1ebbc71ca97b3f916c25206ee56bd2af41db7a451769087f837aded72b; it is not committed. The counts are typed into
`runs/bnt/bnt.py`. The paper's own figure, S = 2.73, was known beforehand (stated above).

### Run 1 (28 Nov, `runs/bnt/bnt.py`, output in `runs/bnt/run1.txt`)

**P1 killed.**
- One visibility does not fit the four correlations. E = +0.614, +0.708, +0.696 and −0.709 (sd 0.011–0.013).
  v = 0.965 ± 0.009, but χ² = 40.1 on 3, p = 10⁻⁸.
- Setting (1, 1) alone sits at v = 0.87; the other three are 0.98–1.00.
- v is not above 1.

**P2 not killed.**
- S = 2.728 ± 0.024, 29.8 standard deviations past 2.
- The linear share fitted alone needs u = 1.365 ± 0.012, 30 standard deviations above its ceiling of 1. The draft's
  Cauchy share is killed for every visibility.
- Born at the fitted v gives 2√2·v = 2.729.

**P3 killed.** Each side's share, taken from coincidences, moves with the other side's setting: Alice's by z = +4.1 and
−7.9 (p 4·10⁻⁵, 4·10⁻¹⁵), Bob's by +2.8 and +2.0.

**P4 untested** (summary counts only, as the plan said).

### What the kills are

- **P1 is my set-up.** "One visibility" assumed the four analyser settings sat exactly 45° and 135° apart on the Bloch
  sphere, and that alignment and contrast were alike at every setting pair. Neither holds in a real apparatus: (1, 1) is
  off. With the setting angles free, Born fits any four correlations, so P1 had no edge against the draft that P2 does
  not have. It was a test of the apparatus, not of the share.
- **P3 is my set-up.** Shares taken from coincidences are selected by both sides detecting. Only about 1 pair in 400
  gave two detections (Gill §5.5), so the selection can depend on both settings. This is the detection loophole
  and the fair-sampling assumption, and the Weihs data's coincidence marginals are known to vary in this way. A clean P3
  needs singles counted per setting, or an experiment with no such selection.

**Post hoc, not a prediction.** The same script's arithmetic on Zhang et al. 2022 (Munich, event-ready, atoms; Gill
Appendix F, 1,649 trials), which has no coincidence selection:
- S = 2.578 ± 0.075, 7.7 standard deviations past 2.
- Every marginal is independent of the other side's setting: z = −1.3, +1.2, −0.4, +0.9.
- The four v's (0.94, 0.99, 0.85, 0.87, sd about 0.05) sit within a few sd of one mean.
This fits the reading of P3's kill as the Weihs selection's. It was seen after the run and is not counted.

**What stands.**
- The test that can fail is P2, and the draft's share failed it twice, at 30 σ and (post hoc) 7.7 σ.
- Born's weight, the read's share 1/(1 + t²) with t the half-slope, gives correlations of the form cos φ. That form is
  what reaches |S| > 2, and the data reach it.
- As the plan said, this confirms Born's rule as the bridge. It is quantum mechanics passing, not the framing apart from
  it.

*Correction (28 Nov):* the paper above the Runs line is cited as "Gill et al."; its sole author is Richard D. Gill.

### Run 2, predictions (28 Nov 2026; committed before any statistic of the raw data was computed)

Tom: "1 2 3", the first being BNT on raw counts. The data are Weihs's raw time tags, Zenodo 7185335 (CC BY 4.0, cite
Weihs et al. 1998). Alice.zip sha256 e491063c2b366f6f3eb0d2c1a5cecc0535e36f9f0f2c1f5bdc52b6b96f25251b, Bob.zip
21b3011aa25f07f9498fca50f9bc6e67e7fbdf37a6295ca6b0b4cbf965018b8d (not committed).

**What I looked at before writing this.** Only the record's description, the file list and the `_H.txt` headers, which
hold parameters, not outcomes:
- `scanblue` (remote, both sides switching between their two settings) holds 71 files at Alice's modulator biases −100
  to +100 in steps of 5, some biases twice. Bob's bias is 0 throughout.
- `longtime` holds one 5-minute run, about 1.8 M detections a side.
- The format, as stated: `_V` times in big-endian doubles, `_C` big-endian int16 codes, detector in bit 0, switch in
  bit 1.

**Coincidences.** For each file, the Alice − Bob time differences of nearby tags are histogrammed over ±2 µs in 0.5 ns
bins. The offset is the histogram's peak and the window is ±3 ns about it. This uses the count of pairs only, never
their outcomes. It is a choice of mine; Weihs used a few ns. Where the peak is under 5 times the median bin, the file
is dropped and counted.

**The two rules.** Born (the read's share) gives E = v·cos(κB + φ_ab) in Alice's bias B. The draft's linear share
gives E = v·T(κB + φ_ab), with T the triangle wave, ±1 at its peaks and linear in the phase between. For each, κ is
shared by all four setting pairs and v and φ_ab are per pair (9 free numbers). Errors are binomial,
√((1 − E²)/N).

- **Q1 (the read's share fits).** The cosine fits the 4 × 71 points with χ²/dof ≤ 3.
- **Q2 (the linear share does not).** The triangle's best χ² exceeds the cosine's by at least 100.
  - Q1 and Q2 are void, and said so, if the fitted κ·200 (the phase swept) is under π/2.
- **Q3 (the settings a quarter of the correlation's period apart).** Alice's two settings, 45° of polarisation apart,
  give fitted phases 90° ± 10° apart at each Bob setting. Bob's two settings likewise, at each Alice setting.
- **Q4 (binomial scatter).** In `longtime`, cut into 1 s blocks, each setting pair's share of like outcomes per block,
  standardised by its binomial error about the pair's whole-run share. The variance of the standardised values is in
  [0.7, 1.5], the excess kurtosis in [−1, 1], and no block lies past 5.
- **Q5 (scatter as 1/√N).** The standard deviation of that share over blocks of 0.25, 1 and 4 s falls with the
  blocks' mean count N with slope −0.5 ± 0.15 in log–log, the binomial law with no heavy tail.

Each prediction is killed by its own number. Known beforehand: run 1's summary (S = 2.73) and that the scans were taken
to show a sinusoid (their folder names). The bias-to-angle map is unknown to me. If it is not linear, Q1 fails for the
cosine as well as Q2 for the triangle, and that is to be said, not fixed.

### Run 2 (28 Nov 2026; `runs/bnt/weihs.py <dir> run`, output `runs/bnt/run2.txt`)

**The coincidences.**
- All 71 scan files gave a coincidence peak (offsets −6 to +15 ns), none dropped; 403,799 coincidences.
- Two departures from the plan, both found from counts alone, before any outcome statistic, and said here:
  - the peak test against the median bin was empty (the median is 0 at 0.5 ns), so the peak was set against the mean
    of bins more than 50 ns off;
  - in `longtime` the two clocks drift (the offset 10 → 27 ns over the run), so its offset was found per 10 s segment
    (29 segments, 34,580 coincidences).

**Q1 KILLED.** The cosine fits with χ²/dof = 80.2 (22,045 on 275).

**Q2 KILLED.** The triangle fits better, not worse: χ² 19,909, 2,136 below the cosine. Neither fits.

**Q3 KILLED.** The fitted phases of Alice's two settings are 173° and 177° apart, and Bob's 177° and 173°, not 90°.

**Q4 not killed.** On 1 s blocks the variance of the standardised shares is 1.096 and the excess kurtosis −0.07, with no
block past 3.91. The variance is 1.013 at 0.25 s and 1.319 at 4 s.

**Q5 not killed.** The slope is −0.453.

**Why Q1–Q3 died (post hoc, from the table of E against bias the same script's arithmetic gives).** The scan's
correlations swing between −0.92 and +0.33, not ±v:
- the curves are flat-topped near +0.3 for |B| ≥ 70 and round-bottomed at B = 0;
- Alice's two settings give mirror images (E₀ᵧ against E₁ᵧ), so the switch here moves the correlation by half its
  period, not a quarter.

The plan's own caveat applies. With the map from bias to angle unknown and not linear, and an offset no visibility
model holds, a fit of either rule in B tests the modulator, not the share. **The shape test between the cosine and the
linear share is not made by these data**, and Q1–Q3 are killed by my set-up: I assumed a linear map and a 45° switch.

A test free of the map would need two settings a quarter period apart at each bias. In the cosine they lie on the
circle E₀² + E₁² = v²; in the linear share, on the diamond |E₀| + |E₁| = v. Here the two settings are half a period
apart, so the circle and the diamond cannot be told apart. Not run.

**What stands.**
- Run 1's P2 stands: the measured S kills the linear share whatever the visibility.
- On the raw time tags the counts scatter as binomial at 0.25 and 1 s, with no heavy tail (kurtosis about 0, no block
  past 4σ). So nothing of a Cauchy is in the outcome frequencies, as the re-read said.
- At 4 s the variance is 1.32: a slow drift of the share (the source or the alignment), more than counting.

### Run 3, predictions (28 Nov 2026; committed before any outcome statistic of the new folders was computed)

Tom: "Merge than 1 2 3", the first being run 2's proposed test free of the map. A file of a scan holds all four setting
pairs at one bias, so each file gives, for one side's switch and the other side's setting held, a point
(E(s = 0), E(s = 1)). The bias need not be known: under either rule both coordinates are functions of one phase θ (the
bias's angle, through an unknown monotone map), so the points of a scan lie on one closed curve whatever the map:
- **Born (the read's share):** x = v₀ cos θ, y = v₁ cos(θ + δ), an ellipse centred at 0;
- **the linear share:** x = v₀ T(θ), y = v₁ T(θ + δ), a parallelogram centred at 0.

Each is fitted with v₀, v₁, δ free and θ free for every point (an orthogonal fit, binomial errors on both coordinates,
θ on a grid of 3,600 and refined), n − 3 degrees of freedom. A locus is **void** when the fitted |sin δ| < 0.5 under the
ellipse (the two settings nearly 0 or half a period apart, where ellipse and parallelogram both shrink to a line), or
when it has fewer than 10 points.

**What I looked at before writing this.** The headers (parameters only) and the switch bits, which are settings: the
folders `scanblue` (71 files, Alice's bias swept), `scanred` (102 files on both sides, Bob's swept, some with Alice's
bias moved), `sinered` (48), `sineblue` (44), `wignerscanalice` (27, Alice's swept); every one has both switches
working (about half the detections on each setting). Known beforehand: run 2's scanblue fit put both switches at about
175° (so its loci are likely void) and its correlations between −0.92 and +0.33.

Four loci a folder (each side's switch, at each of the other side's settings), up to 20 in all.
- **R1 (some are not void).** At least 4 loci are not void.
- **R2 (the ellipse fits).** On every non-void locus the ellipse's χ²/dof ≤ 3.
- **R3 (the parallelogram does not).** On every non-void locus the parallelogram's χ² exceeds the ellipse's by at least
  25, and summed over them by at least 200.
- **R4 (no offset).** Freeing a centre (c_x, c_y) for the ellipse moves it by under 0.05 in each coordinate on every
  non-void locus (Born's E is centred; a shifted centre is the source or the modulator, and is to be said).

If R1 fails the test is not made, and that is to be said. If the ellipse fails as well (R2), neither rule's shape fits
and the cause is to be sought in the apparatus (visibility changing with the bias), not fixed.

### Run 3 (28 Nov 2026; `runs/bnt/locus.py <dir>`, output `runs/bnt/run3.txt`; post hoc `runs/bnt/locus-posthoc.py`, `run3-posthoc.txt`)

292 files over the five folders, every one with a coincidence peak. Of the 20 loci 8 are void: scanblue's four
(|sin δ| 0.04–0.05, the settings half a period apart, as run 2 found), two of scanred's (0.45, 0.49) and two of
wignerscanalice's (0.17, 0.20).

| folder (files) | non-void loci | ellipse χ²/dof | parallelogram χ²/dof | parallelogram less ellipse |
| --- | --- | --- | --- | --- |
| scanred (102) | 2 | 12.1, 12.9 | 9.3, 10.0 | −279, −292 |
| sinered (48) | 4 | 45–53 | 20–29 | −734 to −1,393 |
| sineblue (44) | 4 | 63–76 | 34–38 | −1,112 to −1,652 |
| wignerscanalice (27) | 2 | 2.41, 2.21 | 2.92, 2.51 | +12, +7 |

Summed over the 12: ellipse 22,692, parallelogram 12,075.

- **R1 not killed**: 12 loci not void.
- **R2 KILLED**: the ellipse's χ²/dof is under 3 only on wignerscanalice's two.
- **R3 KILLED**: the parallelogram fits *better* on 10 of the 12, by 10,618 summed; where the ellipse wins (wignerscanalice)
  it is by 12 and 7, not 25.
- **R4 KILLED**: the freed centre moves past 0.05 on several loci (sinered up to 0.06, wignerscanalice 0.13–0.18, and one
  fit off to −4, a fit that failed).

**Why, post hoc (the four correlations of each sine-scan file, `run3-posthoc.txt`).** The premise "the points of a scan
lie on one closed curve" fails in these folders. The sine scans' headers say the red side was modulated "each with an
alternating offset on red", and in 7 of sinered's 48 files and 6 of sineblue's 44 all four correlations sit near zero
(the sum of the four |E| down to 0.43, against up to 2.76 in the others). Those points lie inside both curves. A thin
parallelogram (δ near 130° or 230°, as fitted) passes closer to the middle than an ellipse of the same three numbers, so
it wins by geometry. Both still miss by 20 to 76 times the counting error. Other faults of my set-up, seen in the table:
- the fits were not bounded at v ≤ 1, and on the near-void loci the ellipse ran to v of 7 to 8;
- the folders' files were taken as one sweep, where scanred mixes runs at two fixed biases on the other side.

So **Q1–Q3 of run 2 and R2–R4 here are killed by my set-up, and the shape test is still not made.** It needs a scan in
which one side's two settings stay a fixed rotation apart while the other side is swept, every file in one
configuration, and a visibility that holds across the sweep. None of these five folders was taken for that. **Run 1's P2
stands**: on the CHSH counts the linear share fails whatever the visibility, and that needs no map.

### Run 4, predictions (7 December 2026; committed before any point of the figures below was read)

Tom: "Yes", to digitising Dehlinger and Mitchell's scans after a search for public Bell data with one analyser stepped
finely (the search: the only raw-count scan, Tarrago Velez et al. 2020, Zenodo 4084706, sets its angle with a
retarder calibrated by arccos(2T − 1), which builds the cosine into the angle, so it cannot test the shape; the 2015
loophole-free tests, Munich and the Big Bell Test are CHSH settings only; Vento et al. 2025 has eight 22.5° steps of E
with no raw counts).

**Data.** Dehlinger and Mitchell, Am. J. Phys. 70, 903 (2002), arXiv:quant-ph/0205171 (source tarball, the figures as
EPS). Fig. 3: coincidences N(α, β) against β with α fixed at 0°, 45° (a) and 90°, 135° (b), polarizers turned by hand
on rotation mounts, so the angle map is mechanical, no cosine in it; error bars ±1σ. Fig. 6: the Bell-test scans, α =
0°, 90° (a) and 45°, 135° (b). Table I (15 s, τ = 25 ns, raw counts) at 16 setting pairs, for a check of the reading
where a figure's point and a table entry share a setting. Points read from the EPS vectors where the markers are
vectors, from the drawn axes otherwise; the method recorded with the run. The arXiv licence is the default; the numbers
read are facts and are not redistributed beyond what the test needs.

**What separates the shapes.** For a source of the form cos θ|HH⟩ + e^(iφ) sin θ|VV⟩ (their Eq. NModel, any θ, any
mixing in φ, plus an offset), the coincidences at a fixed α are a + b·cos(2β − δ) for some a, b, δ: a pure second
harmonic in β. The linear share (Bell's local model, the archived draft's rule) gives the triangle wave
a + b·tri(2β − δ), whose Fourier series in 2β has the odd harmonics with amplitudes 1, 1/9, 1/25, …

**Q1 (the cosine fits).** On each scan of Fig. 3 and Fig. 6 (up to eight scans), a + b·cos(2β − δ) fits with
p(χ²) > 0.001, errors the figure's bars (√N where none are drawn). Killed if any scan fails.
**Q2 (the triangle does not).** a + b·tri(2β − δ), same three parameters, fits worse on every scan, and the χ² summed
over the scans exceeds the cosine's by at least 25. Killed otherwise.
**Q3 (no third harmonic).** Adding c·cos(6β − 3δ) to the cosine (the triangle's first correction, in phase with the
fundamental), c/b over all scans together lies within 3σ of 0 and more than 3σ below 1/9. Killed if c/b is consistent
with 1/9 or inconsistent with 0.
**Q0 (the reading).** Where a figure's point shares a setting with Table I, it agrees within 10% or 2σ; if they disagree
the figures are a different run and Q0 is reported, not counted.

What a pass shows: the shape is the read's share, cosine in the doubled angle (Born's weight, R1290), on angles no
calibration has bent. Quantum mechanics passing again, no mechanism (R1290 stands).

### Run 4 (7 December 2026; `runs/bnt/shape.py`, output `runs/bnt/run4.txt`; points in `runs/bnt/dm-fig3.json`, `dm-fig6.json`)

**The reading.** The arXiv source (quant-ph/0205171, e-print tarball) carries the figures as Adobe Illustrator EPS, the
markers and error bars as vector paths. Marker centres and bar ends were read from the paths, the axes from the tick
marks (Fig. 3: β = (x − 37.032)/1.0678°, 50 counts per 17.4405 units; Fig. 6 from its own ticks). Every point comes out
an integer count to 0.024 and every bar √N to 0.008: the figures carry the raw counts exactly. Fig. 3: four scans of 19
points, β = 0° to 180° in 10° steps, counts per 10 s, α = 0°, 45° (a) and 90°, 135° (b). Fig. 6: four scans of 4 points.

- **Q0, not killed.** Fig. 6's sixteen points are Table I's sixteen coincidence counts exactly (α = 0°: 891, 869, 173,
  261; α = 90°: 170, 259, 969, 846; and so on).
- **Q1, not killed.** a + b·cos(2β − δ) fits every scan: Fig. 3 χ² 10.2, 21.2, 14.6, 12.7 on 16 degrees of freedom
  (p 0.85, 0.17, 0.56, 0.69); Fig. 6 p 0.16, 0.47, 0.040, 0.70 on 1.
- **Q2, killed in its letter by my set-up.** The triangle is worse on all four Fig. 3 scans (χ² 39.5, 47.9, 39.6, 26.5;
  p 9·10⁻⁴, 5·10⁻⁵, 9·10⁻⁴, 0.048), and the summed χ² exceeds the cosine's by 94.7. But on Fig. 6 the two tie exactly:
  its four settings are 45° apart in β, 90° apart in 2β, where cos and the triangle take the same values (1, 0, −1, 0),
  so "worse on every scan" could not hold there. The same blindness at quarter turns that made tomography useless in
  run 1's plan; I should have seen it for Fig. 6.
- **Q3, not killed.** Adding c·cos(6β − 3δ), on the four Fig. 3 scans (Fig. 6 has as many parameters as points):
  c/b = −0.006 ± 0.023, −0.032 ± 0.030, +0.013 ± 0.023, +0.039 ± 0.032, together +0.003 ± 0.013: 0.2σ from 0 and 8.3σ
  below the triangle's 1/9.

What it shows: on scans whose angles are turned mechanically, with no cosine in the angle map, the coincidences are a pure
second harmonic in the polarizer's angle, and the linear share's shape is excluded: its third harmonic at 8σ, its fit at
Δχ² = 95. The read's share (Born's weight as 1/(1 + t²), R1290), quantum mechanics passing on the shape as well as on
S; no mechanism. Post hoc: the shape test needs settings off the quarter-turn grid, which every CHSH test lacks.
