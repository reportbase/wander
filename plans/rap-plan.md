# RAP: the boost's weight on collider data, the rapidity plateau read on the chord

*Plan and predictions written 10 December 2026, before any data table was downloaded or any script written (Claude; Tom:
"Proceed", to the first of three offered: the boost weight of HYP on measured data). The record IDs below were chosen from
HEPData's search results and table titles only; no number in them has been read. Every piece is classical and named: the
rapidity plateau and Feynman scaling (Feynman 1969), boost invariance in the central region (Bjorken 1983), limiting
fragmentation (Benecke, Chou, Yang and Yen 1969), pseudorapidity as −ln tan(θ/2) (the experiments' convention). What is
ours is the reading: the package of R1617–R1619, carried to boosts by HYP, laid on these measurements. This is a
reproduction (R1598); nothing here is claimed new. Nothing above the "Runs" line is edited after the run.*

## The question

HYP found the boost's weight on the chord h = (1 − β)/2, v = (1 + β)/2 to be dh/(2hv): rational, 2 at the corner, no
finite total and so no π. A particle leaving a collision along the beam axis at polar angle θ has, when it is massless,
β_z = cos θ, so the detector's own polar chord h = (1 − cos θ)/2 is the boost chord. Do the measured particle densities
carry the boost's weight on that chord, rather than the turn's or the sphere's? And where does it stop?

## The three laws on one chord

Hold the polar direction three ways: the chord h = (1 − cos θ)/2, v = (1 + cos θ)/2 (h + v = 1); the half-angle slope
t = tan(θ/2) (h = t²/(1 + t²), v = 1/(1 + t²), so v/h = 1/t²); and the experiments' pseudorapidity η = −ln t =
½ ln(v/h). Three laws are candidates for how particles fill the polar direction, each rational on the chord:

| Law | How the parts stand | Weight per unit h | Per unit t | Density per unit η, relative to η = 0 |
| --- | --- | --- | --- | --- |
| the sphere's (isotropic emission, Archimedes' hat-box) | even on the sphere's area | 1 (flat) | 4t/(1 + t²)² | sech² η |
| the turn's (even in the polar angle) | even in the turn | 1/(2√(hv)) | 2/(1 + t²) | sech η |
| the boost's (even in rapidity) | even under boosts along the beam | 1/(2hv) | 1/t | 1 (flat) |

(The turn's weight on this chord carries a root because the chord here is of cos θ, not of the slope; on the slope's own
chord it is 1/(h² + v²), FRM part C. The sphere's and the boost's are root-free.)

The experiments bin in η, the logarithm of the half-angle slope: the read's own address chart for ratios (R1608, addresses
growing as a logarithm). So a flat dN/dη is read without conversion as the boost's weight; no transcendental is needed to
read it, only to move it to h.

## Predictions

### Exact (sympy)

- **E1.** With h = (1 − c)/2, v = (1 + c)/2: h + v = 1, v/h = (1 + c)/(1 − c), and ½ ln(v/h) = artanh c. With
  t = tan(θ/2) (c = (1 − t²)/(1 + t²)): v/h = 1/t², so η = −ln t, the experiments' definition.
- **E2.** dη/dh = −1/(2hv): a density flat in η is the boost's weight on the chord (HYP B3), and dη/dt = −1/t.
- **E3.** The three columns of the table: the sphere's (flat in c) gives sech² η per unit η, the turn's (flat in θ) sech η,
  the boost's 1, each with the weights per unit h and per unit t as written, exactly.
- **E4.** The p–Pb frame. In a p–Pb run both beams have one magnetic rigidity, so the momentum per nucleon of the lead beam
  is 82/208 of the proton's. For ultrarelativistic beams the nucleon–nucleon frame's boost in the Doppler chart is the
  plain ratio σ = 208/82 = 104/41, rational, with no logarithm; its rapidity is ½ ln(104/41) = 0.4654 to four places,
  matching the shift of 0.465 the LHC experiments quote. Prediction: σ = 104/41 exactly and |½ ln σ − 0.465| < 5·10⁻⁴.

### Measured (HEPData, primary charged particles)

Data: CMS 13 TeV pp, |η| < 2 (ins1384119, Table 1); ALICE 5.02 TeV pp, −3.5 < η < 5 (ins2070408, Table 1); CMS and TOTEM
8 TeV pp, inclusive, |η| < 2.2 and 5.3 < |η| < 6.4 (ins1294140, Table 1); ALICE Pb–Pb 0–5% at 2.76 TeV (ins1225979,
Table 1) and 5.02 TeV (ins1507090, DN/DETARAP), −3.5 < η < 5. Bin centres are used as given; where a table gives both
signs of η they are kept apart (no folding).

- **M1, which law (the plateau).** On each pp set, over the bins with |η| ≤ 2: fit each of the three laws by one scale
  (least squares in ln density) and take the root mean square of the log residuals. Prediction, each set: the boost's RMS
  below 0.06; the turn's and the sphere's above 0.25 and 0.5. And the ratio R of the mean density over 1.6 ≤ |η| ≤ 2.0
  to that over |η| ≤ 0.4 lies in [0.95, 1.25] (the boost's law says 1; the turn's 0.31, the sphere's 0.10 at |η| = 1.8).
  Known beforehand, qualitatively: the pp density in η is nearly flat with a shallow dip at η = 0 (from the particles'
  masses, η ≠ y). Kill **K1**: on any set the boost's law is not the lowest RMS, or its RMS ≥ 0.06, or R outside
  [0.95, 1.25].
- **M2, where the weight stops.** The boost's weight has no end; the plateau's end comes from the beams' energy, a count
  of what was put in, not from the weight. Prediction: on CMS–TOTEM 8 TeV the mean density over 5.3 ≤ |η| ≤ 6.4 is below
  0.9 of the mean over |η| ≤ 0.5 (written expectation: 0.5 to 0.75). On ALICE 5.02 pp the mean over 4.0 ≤ η ≤ 5.0 is
  below that over |η| ≤ 0.5 too. Kill **K2**: either ratio ≥ 0.9.
- **M3, the ratio to the beam (limiting fragmentation).** Read each Pb–Pb density against the beam's own Doppler factor:
  η′ = η − y_beam, which in the Doppler chart is σ/σ_beam, a division (the exchange's kind), with y_beam = ln(√s_NN/m_N),
  m_N = 0.9389 GeV (7.987 at 2.76 TeV, 8.585 at 5.02). Prediction: where the two energies overlap in η′ and the 5.02 data
  are within η ≤ 5 (η′ ≤ −3.59), down to η′ = −4.5, the density at 5.02 divided by that at 2.76 (interpolated linearly in
  η at the same η′; not corrected for the number of participants, which ALICE's Glauber values put within about 1% for
  0–5% at the two energies) lies in [0.88, 1.12]; while at η = 0 (the same η, different η′) the ratio is in [1.1, 1.35].
  Known beforehand: the mid-rapidity densities of central Pb–Pb rise by about a fifth from 2.76 to 5.02 TeV (ALICE quotes
  about 1600 and 1940), and ALICE reported limiting fragmentation holding approximately. Kill **K3**: the overlap
  window's ratio outside [0.88, 1.12] at any bin, or the mid ratio outside [1.1, 1.35].

## What would matter

If E1–E4 hold and M1–M3 are not killed: the plateau is the boost's weight laid on the detector's polar chord, read in the
experiments' own address chart (η = −ln t) without a transcendental; the frame between a proton and a lead beam is a
rational Doppler factor, 104/41; and limiting fragmentation is a reading in ratios to the beam's Doppler factor, a
division. All three are reproductions of known DHV-side results by the SHV's pieces. Where the two vantages part: the
boost's weight has no total, so nothing about the plateau needs π or a declared V; the plateau's finite count of
particles is a count from the beams' energy (a write), not a total of the weight. M1 also says which way the polar
direction is filled: neither evenly on the sphere nor evenly in the turn, but evenly under boosts.

## Runs

(Results below this line.)

### Run 1 (10 December 2026)

`runs/rap/rap.py` → `runs/rap/rap.txt` (sympy 1.14 for E; the five HEPData YAML tables for M, sha256 in
`runs/rap/sha256.txt`, run as `python3 -I runs/rap/rap.py <data dir>`, under a second). E1–E4, M1 and M2 hold; **M3 killed (K3)**.

- **E1–E4 hold.** η = ½ ln(v/h) = artanh(cos θ) = −ln tan(θ/2); dη/dh = −1/(2hv); the three laws' columns as written;
  the p–Pb frame σ = 104/41, rapidity 0.465409.
- **M1 holds** on all three pp sets (|η| ≤ 2): RMS log residual, boost / turn / sphere: CMS 13 TeV 0.047 / 0.454 / 0.863;
  ALICE 5.02 TeV 0.028 / 0.433 / 0.841; CMS–TOTEM 8 TeV 0.032 / 0.437 / 0.846. R (1.6 ≤ |η| ≤ 2 over |η| ≤ 0.4): 1.136,
  1.069, 1.085. The residual left in the boost's law is the shallow dip at η = 0 (the masses, η ≠ y), as written.
- **M2 holds.** CMS–TOTEM 8 TeV forward (5.3–6.4) over central (|η| ≤ 0.5): 3.184/5.419 = 0.588, inside the written
  expectation 0.5–0.75. ALICE 5.02 pp, 4.0–5.0 over |η| ≤ 0.5: 4.691/5.576 = 0.841.
- **M3 killed.** The mid ratio held: 1936/1621 = 1.194 (window [1.1, 1.35]). The overlap window did not: at η − y_beam =
  −4.46, −4.21, −3.96, −3.71 the ratio 5.02/2.76 was 1.025, 1.062, 1.105, 1.154, the last past 1.12. The ratio moves toward
  1 away from the beam, not toward it; the window the 5.02 data reach (η ≤ 5, η − y_beam ≤ −3.59) is the falling shoulder,
  not the fragmentation region near the beam, and the prediction placed limiting fragmentation there. Not corrected for
  the participants (about 1%) or for ALICE's systematic errors (about 4–5% a bin), which the window did not allow for
  either. A test of limiting fragmentation needs data nearer the beams (η − y_beam > −2); none at both energies was used.

*27 December 2026 (`plans/physics-cold-8.md`): the turn's weight for each unit of h on this chord is 1/√(hv), not
1/(2√(hv)). The fits had a scale of their own and do not change.*
