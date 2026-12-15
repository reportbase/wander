# GRC: the read–write cycle on gamma-ray burst directions

*Plan, predictions and kills written 14 December 2026, before any burst is read (Claude; Tom: "yes, write the plan for
gamma-ray bursts"). The code GRC was checked free first: no `plans/grc-plan.md`, no `runs/grc/`, not in SPN. The
model's numbers come from `runs/grc/model.py` (output `runs/grc/model.txt`), which reads the two skies' exposure and
no burst. Nothing above the "Runs" line is edited after a run.*

## The question

OBP showed the cycle's bookkeeping: under the Cauchy every pass of the handover is one fair bit and forgets a whole bit.
Under any other law the bits lean by that law's relative entropy to the Cauchy, and the passes spend the lean. FDD and FDC
checked that bookkeeping on LIGO strain: there the lean followed how the reading was taken, and the misses were the
noise's. So far the evidence is LIGO and KiDS. GRC asks the same of a different kind of measured reading, the arrival
direction of a gamma-ray burst. These readings are not ratios of noise. Their laws come from the geometry of directions
and the instrument's exposure, and both are fixed before any burst is opened.

## The readings

Each burst's direction is a unit vector (x, y, z) in equatorial coordinates (RA α, declination δ). Three slopes are
read from it, each a ratio of two parts of the one direction:

- **A = |y/x| = |tan α|.** Two horizontal parts. For RA spread evenly, A is the Cauchy whatever the declinations, and
  both instruments' exposure depends on declination alone, averaged in RA over years of orbits. **The control: lean 0.**
- **B = |z/x|.** A vertical part over a horizontal one. For an even sky it is the Cauchy (a ratio of two components of
  an isotropic vector, classical); the exposure's excess toward the poles makes it lean slightly.
- **C = |z|/√(x² + y²) = |tan δ|.** The vertical part over the whole horizontal part, one square against two. For an
  even sky its density is (1 + s²)^(−3/2) (CDF s/√(1 + s²)), not the Cauchy, the sphere's own law for a split of one
  part against two. **The reading predicted to lean.**

The exchange s ↔ 1/s maps each reading to its mirror with every digit flipped, so the mirrors carry the same numbers and
are not read.

## Keep the case

Everything read is a unit relation: a ratio of two components of one direction. The exposure T(δ) is a writer's amount
(the time a direction is watched), used only as a relative weight on directions, normalised over the sphere, so no unit
enters. No bridge to amounts is needed or made.

## The skies (fixed before any burst)

- **Even:** the uniform law on directions.
- **BATSE:** the 4B catalogue's published exposure T(δ) (`4br_grossc.exposure`, sha256 c87c344f…, as BXP run 1, where
  the 1,637 bursts' 8 declination bands fit it with χ² 0.71 on 7 df).
- **GBM:** no exposure is published. EXP's geometric model (limb 68.9°, the 25.6° orbit, GBM's SAA) predicts a
  quadrupole ⟨sin²δ − 1/3⟩ of +0.0279; EXP run 1 measured +0.0138 on the 4,441 bursts, about half. The reference
  takes EXP's model's shape with its departure from even scaled to that measured +0.0138: one number from an earlier
  run on the same bursts, named. The model's full strength and the even sky are reported beside it.

Under a sky with declination density ∝ cos δ · T(δ) and RA even: C's CDF is G(arctan s), G(u) = P(|δ| ≤ u); B's is
(2/π)∫₀^{π/2} G(arctan(s cos a)) da; A's is (2/π) arctan s. Each reading's lean D_m, its lean after n passes D_6(n) and
what a pass forgets H_1 follow by OBP's cycle (the masses between the undo recursion's edges, depth 12).

## The model's numbers (`runs/grc/model.txt`)

The exact leans of C (bits; D_1, D_2, D_4, D_6 | D_6(1), D_6(2) | H_1):

| sky | D_1 | D_2 | D_4 | D_6 | D_6(1) | D_6(2) | H_1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| even | 0.12757 | 0.18183 | 0.20631 | 0.20859 | 0.0397 | 0.00943 | 0.83099 |
| GBM, EXP's shape at the measured quadrupole | 0.10413 | 0.15654 | 0.18152 | 0.18391 | 0.0374 | 0.00877 | 0.85331 |
| GBM, EXP's full model | 0.08285 | 0.13372 | 0.15938 | 0.16190 | 0.0351 | 0.00813 | 0.87299 |
| BATSE 4B exposure | 0.08784 | 0.14084 | 0.16701 | 0.16948 | 0.0361 | 0.00828 | 0.86647 |

- A leans by nothing (below 10⁻²⁸) under every sky.
- B leans 0.0037 bits at D_6 under EXP's full model, 0.0008 at the measured quadrupole, 0.0028 under BATSE's exposure.
- C is sensitive to the sky: the exposure takes 0.02 to 0.05 bits off the even sky's lean. That is why the reference
  for each catalogue is its own sky.

**The estimator's spread, measured first.** The catalogues are small (N = 4,441 and 1,637), so `model.py` drew 400
seeded skies of N directions from each reference and read them exactly as the data will be read (tie-named float64
cycle, depth 12, plug-in entropy with Miller–Madow). The drawn means and standard deviations are the bands below. At
GBM's N, C's D_6 has sd 0.0083; at BATSE's, 0.0136. The deep depths carry the estimator's bias at these sizes: A's drawn
D_8 is +0.0037 at BATSE's N where the law's is 0. So only m = 1 to 6 are tested, against the drawn means, not the exact
leans. FDC's L3 set a bound below the sampling noise; these bands are the noise, measured.

## Predictions

Checks per reading: D̂_1 to D̂_6, D̂_6(0) to D̂_6(4), Ĥ_1, each within 3.5 drawn sd of the drawn mean under that
catalogue's reference sky. On the drawn skies themselves a reading passes every check 97.3 to 99.5% of the time
(`model.txt`). Across the six readings, about one run in ten would kill something by chance; that risk is accepted
and said.

- **G0, the control (A, both catalogues).** Every check within the band. A's law is the Cauchy whatever the sky.
- **G1, the predicted lean (C, BATSE, against the 4B exposure).** Every check within the band: D̂_6 near 0.1697
  (sd 0.0136), Ĥ_1 near 0.865 (sd 0.014), so a pass forgets about 0.13 bits short of a whole one.
- **G2, the predicted lean (C, GBM, against EXP's shape at the measured quadrupole).** Every check within the band: D̂_6
  near 0.1839 (sd 0.0083), Ĥ_1 near 0.853 (sd 0.0087).
- **G3, the small lean (B, both).** Every check within the band of its sky (GBM at the measured quadrupole; BATSE's
  exposure).
- **Reported, not predicted:**
  - C and B against the even sky and against EXP's full model;
  - D̂_7 and D̂_8;
  - whether BATSE's C sits nearer its exposure's lean (0.1695) than the even sky's (0.2086). The gap is 2.9 sd, so
    noise alone would misplace it about one time in fourteen;
  - each reading's quartiles.

**Kills.**
- **KGA:** G0 fails on either catalogue. The directions' RA is not even, or the instrument is not what was assumed.
- **KGC:** G1 or G2 fails. The cycle's lean, spending or forgetting is not the one the direction's geometry and its
  sky give. A failure on GBM alone is said as such: its reference carries a borrowed moment.
- **KGB:** G3 fails.

## What it would and would not show

**It would show** the cycle's bookkeeping on a third kind of measured reading, directions on the sky, each with a law
fixed by geometry and exposure before the data:
- a reading at the Cauchy leans by nothing;
- a split of one part against two leans by its law's relative entropy, about 0.17 to 0.18 bits;
- each pass spends that lean as the law gives;
- what a pass forgets falls short of a bit by the lean it spends.

The control A also tests the premise in its plainest form: a direction from two parts, with nothing preferred, carries
the Cauchy.

**It would not show** anything new about the bursts. Their isotropy is old (Briggs et al. 1996; von Kienlin et al.
2020), and EXP and BXP have already shown how the declination bands follow the exposure. The laws of A, B and C are
classical (ratios of isotropic components). What GRC adds is the cycle's three quantities on them, predicted from how
each reading is taken. The weight stays a premise (R1645): A's Cauchy is the even sky's, not the cycle's.

## Data

- **GBM:** the Fermi GBM Burst Catalog (`fermigbrst`, HEASARC TAP), frozen to triggers named up to GRB261213999:
  4,441 bursts. sha256 of the sorted (name, ra, dec) list
  e1212f14640e2724a0267637ca426fd91d0c2cb4ebc6d136a93827a4d93e7546 (as CBU run 7 and EXP run 1).
- **BATSE:** the 4B catalogue (`batse4b`, HEASARC TAP): 1,637 bursts with positions. sha256 of the sorted
  (trigger, ra, dec) list 82d5e117d83b8365775db59ef3f560af14bd28ab8b4431136718e2718e44a4f1 (as BXP run 1).
- **Exposure:** BATSE's 4B table from gammaray.nsstc.nasa.gov (sha256 c87c344f…).
- Public NASA data; nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "proceed"; `python3 runs/grc/grc.py` from `runs/grc`, output `runs/grc/run1.txt`)

**KGA, KGC and KGB not killed: G0 to G3 all hold.** Both catalogues as the plan (sha256 e1212f14… and 82d5e117…).
Largest |z| at any checked point: 1.76 (GBM's B, H_1).

- **G0, the control, held on both.** |tan RA| leans by nothing within the estimator's spread: |z| ≤ 1.09 on GBM and
  ≤ 0.82 on BATSE at every check; Ĥ_1 0.99944 and 0.99753 against the drawn 0.99981 and 0.99942.
- **G1, BATSE's |tan δ|, held.** D̂_6 0.1690 against the 4B exposure's drawn 0.1697 (z −0.05), Ĥ_1 0.8776 against
  0.8648 (z +0.92): a pass forgets about 0.12 bits short of a whole one, as the sky's law gives. Reported: D̂_6 lies
  nearer the exposure's lean than the even sky's (0.1695 against 0.2086), z −2.64 from the even sky.
- **G2, GBM's |tan δ|, held.** D̂_6 0.1873 against 0.1839 at the measured quadrupole (z +0.41), Ĥ_1 0.8503 against
  0.8531 (z −0.31). Reported: z −2.39 from the even sky and +3.26 from EXP's full model, so the bursts' declinations
  lie between the two, where EXP run 1's quadrupole put them.
- **G3, |z/x|, held on both** (|z| ≤ 1.76). Its lean is small (GBM 0.0036 at D_6, BATSE 0.0039), the spread about
  half as large; reported against the even sky, GBM's sits at z +2.19 at D_6.
- **Ties.** One GBM burst at RA 45° and one at |δ| = 45° (each 1 of 4,441), read by float64's tan(π/4), one ulp
  below 1, so as bit 0; two BATSE bursts at RA 0° or 180° give |tan RA| = 0 and are left out of A (1,635 used).
- **What it says.** On a third kind of measured reading the cycle's lean, its spending and what a pass forgets follow
  the law each reading's geometry and its sky give, predicted before the bursts were read. The direction from two
  horizontal parts carries the Cauchy, lean nothing, as the premise says of a direction taken with nothing
  preferred; the split of one part against two leans by its law's relative entropy, 0.17 to 0.19 bits, and the
  instruments' exposure moves it as their exposure says. Nothing new about the bursts: their isotropy and exposure are
  BXP's and EXP's, the laws classical.
- `model.py` is imported by `grc.py` and rewrites `model.txt`; only its timing lines changed, and they were restored.
