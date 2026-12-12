# PQU: the slope of a polarization, Stokes U over Q, on NVSS

*Plan, predictions and kills written 12 December 2026, before any catalogue row was fetched (Claude; Tom: "yes, write
the plan", to the first of three candidates offered for a seam in the physics paper §13). The only things tried before
this was committed: a simulation of standard Cauchy draws to set G5's bands (`runs/pqu/presim.py`), and whether the catalogue's description answers (CDS returned its "page unavailable" page for the ReadMe and
VizieR's ASU, a TAP query's connection was dropped, and the Harvard mirror returned the same page; so not even the column
names have been read). Nothing above the "Runs" line is edited after the run.*

## The question

FWD (`plans/fwd-plan.md`) found that a direction taken from two amounts carries the turn's weight (LIGO's strain), and
ISO (`plans/iso-plan.md`, runs 2–3) that on an isotropic pair which is not normal (KiDS shear) the weight goes with the
isotropy: the quartiles of |s| at tan(π/8) and tan(3π/8), and a shuffle that keeps the marginals but makes the parts
independent leaves them (by 4.6% and 5.8% on G9). ISO's margin was modest because KiDS's parts are nearly normal.

Linear polarization is a third system, and a different kind of physics: the electromagnetic field's own pair. A source's
polarized emission is the pair (Q, U) of Stokes parameters, a doubled-angle vector, Q = P·cos 2ψ, U = P·sin 2ψ, with
P = √(Q² + U²) the polarized intensity and ψ the polarization position angle. Its slope s = U/Q = tan 2ψ is the read's:
a direction of two amounts. Over a population of sources whose angles on the sky are even, the doubled angle is uniform,
and the reading predicts the turn's weight on s whatever the law of P. P's law over a catalogue is far from Rayleigh (a
mixture of noise-dominated sources and real detections across a wide range of fractions), so the shuffle should leave the
turn by more than on KiDS: the separation of the two premises is expected to be sharper here.

It is also the cleanest place where the read's no-mean shows on measured data: the slope s has a median at the corner,
|U| = |Q|, and no mean; a catalogue's running mean of U/Q does not settle, its median does (R1609, R1461).

The Rician bias of the polarized fraction (P overestimated where it is near the noise; Wardle and Kronberg 1974, Simmons
and Stewart 1985, Plaszczynski et al. 2014) is the kind-Q seam offered with this candidate; a prediction for it needs a
model of the population's true fractions, so it is left for a run 2 with its own plan.

## Known beforehand

- Draw's HZT lab (SMP's census): a uniform turn gives the Cauchy whatever the figure.
- Classical: if 2ψ is uniform, tan 2ψ is a standard Cauchy whatever the radius; the ratio of two independent centred
  normals of equal scale is a standard Cauchy (Geary 1930); an isotropic pair with independent components must be normal
  (Maxwell–Herschel). So the turn's quartiles follow exactly from G0; what is checked is that a measured catalogue's pair
  is isotropic, and that the shuffle separates the premises.
- FWD (LIGO) and ISO (KiDS, all five patches) as above; ISO run 1 (SDSS model shapes) failed its premise on an
  instrumental elongation, so the premise here can fail the same way.
- Radio polarization: a source's angle is measured on the sky (east of north); the instrument's own polarization leakage
  (a fraction of a percent of I for the VLA) can leave a preferred angle in sources whose true polarization is below it.
  Faraday rotation by the Galaxy turns each angle by RM·λ², which scrambles angles further across the sky but cannot make
  an isotropic population anisotropic. I have not seen the catalogue's numbers.

## Keep the case

ψ is geometry (an angle the writer measures on the sky); the pair (cos 2ψ, sin 2ψ) and its slope s = tan 2ψ are unit
relations' ratios. Q, U and P are amounts (flux densities, mJy); only their ratio and the law of P's size are used. The
bridge to amounts: none needed for G0–G4; P enters only through the shuffle (G3), as the size law that the ratio drops.

## Data and set-up

The NRAO VLA Sky Survey catalogue (Condon et al. 1998, AJ 115, 1693), VizieR VIII/65, public, CDS terms (free for
research use, cited). Fetched after this plan is committed, by VizieR's ASU (TSV) or TAP, from CDS or a mirror (the
Harvard mirror `vizier.cfa.harvard.edu`); sha256 of the fetched bytes recorded here; not committed.

- **Columns.** Read from the catalogue's own description at fetch. Needed: the polarized flux density P with its error,
  and the *polarization* position angle ψ (not the source's shape position angle, which the catalogue also carries). If
  the catalogue gives no polarization angle, the run stops and says so, and no other column is put in its place.
- **Rows.** Every row with a polarization angle and a polarized flux given, in the catalogue's order. Rows with
  2ψ exactly at 0, ±90° or 180° (s = 0 or s undefined) are dropped and counted.
- **The arm.** s = tan 2ψ for each row; |s|. Equivalently s = U/Q with Q = P·cos 2ψ, U = P·sin 2ψ (P cancels).
- **The shuffle control.** Q from one row paired with U from another by a fixed random permutation (numpy seed 1): the
  same marginals, independent parts; s′ = U_π(i)/Q_i.
- **Signal-to-noise bins.** P/σ_P < 3 and ≥ 3, each scored on its own as well as the whole (a selection on the radius
  keeps an isotropic pair isotropic).

## Predictions

- **G0 (the pair is isotropic).** The doubled angle 2ψ mod 2π is uniform: Kolmogorov distance ≤ 0.01 on the whole and in
  each bin. (Premise: if killed, the catalogue is not an isotropic pair and G1, G3 and G4 are not tests of the question;
  said so, not tested further in that sample.)
- **G1 (the turn from isotropy).** The quartiles of |s| lie within 2% of 0.41421 and 2.41421 and the median within 2% of
  1, and each quartile more than 12% from the sum share's (1/3, 3) and the line's (1/2, 2).
- **G2 (the size is not Rayleigh).** P's Kolmogorov distance from the Rayleigh law of its own second moment is ≥ 0.05
  (the sampling scale at 10⁵ rows is about 0.003).
- **G3 (independence without isotropy loses the turn).** In the shuffle control at least one quartile of |s′| is more than
  5% from the turn's and more than three times as far as the arm's same quartile (ISO's G9 margin was 4.6–5.8%; P's law is
  further from Rayleigh here, so a wider margin is predicted).
- **G4 (per ln s).** For the arm, fitted as FWD and ISO (bins 0.02 in x = ln|s| over |x| < 1, weighted quartic): |c₁/c₀| ≤
  0.03, c₂/c₀ within 15% of −½, c₀ within 4% of 1/π.
- **G5 (no mean, a median).** Over disjoint blocks of the arm in catalogue order, of a large size n_L = min(10,000,
  ⌊N/100⌋) rows (so at least 100 blocks) and a small size n_S = n_L/100: the interquartile range of the blocks' means of s
  changes by a factor between ½ and 2 from the small blocks to the large (a Cauchy's mean of n is a Cauchy of the same
  scale), while that of the blocks' medians shrinks by a factor between 7 and 15 (√100 = 10). The bands were set by
  simulating standard Cauchy draws at N = 5·10⁴, 10⁵ and 10⁶ (`runs/pqu/presim.py`, `presim.txt`): over 400 trials each,
  the means' ratio lay in [½, 2] and the medians' shrink in [7, 15] in at least 99.8% of trials.

A kill of G1 or G4 with G0 standing would say the turn does not follow from isotropy on this pair. A kill of G3 would say
this catalogue's marginals give a near-Cauchy ratio anyway, and the control does not separate the premises here. A kill of
G5 with G1 standing would say the blocks are not independent draws (catalogue order carries structure), not that the
slope has a mean.

## What would not be shown

That the turn is forced in the geometry, or anything about the radio sources' physics: the run checks that a measured
electromagnetic pair, isotropic over a population, carries the turn's weight, and that the premise is isotropy, not
normality. Every prediction is a known result (R1598): a reproduction on a third system, kind N in §13's table, with G5 the
read's median against the carried mean (kind Q) on measured data.

## Runs

### Run 1 (12 December 2026; Tom: "yes", to running PQU once the archive answered)

**Data.** CDS itself still answered "page unavailable"; its Harvard mirror served the catalogue. `nvss.dat.gz` from
`https://vizier.cfa.harvard.edu/ftp/cats/VIII/65/` (77,687,389 bytes, sha256
`360e2c7e3d734ce82cd21f03f44709bcf90fcede2e4427d5370e22e3429fe5d3`; its `ReadMe`, sha256
`7235bb67b68e98321ff2551eb912f2eff67db3a18a48266da6cd438f3f76b429`), kept outside the repository. **Columns**, from the
ReadMe: `polFlux` (bytes 136–141, mJy), `polPA` (143–147, degrees, [−90, 90], "the position angle (N through East) of
the 'E' vector of the linear polarization if the source was detected (1 sigma) in linear polarization"), `e_polFlux`
(149–153). So the polarization angle is there, apart from the shape's `PA`, and given only where P/σ_P ≥ 1: a selection
on the radius, as the plan allows. It is given to 0.1°.

**Script** `runs/pqu/pqu.py`, output `run1.txt`. Of 1,773,484 rows, 1,035,004 carry all three; 298 have polFlux = 0
(none negative); 2,315 dropped at 2ψ exactly 0, ±90° or 180°; N = 1,032,689 (918,984 below P/σ_P = 3, 113,705 at or
above). **A fault in the first execution, fixed before the verdicts below:** the arm was computed as U/Q from P·cos 2ψ
and P·sin 2ψ, which is 0/0 on the 298 rows with P = 0, and the NaNs killed G1 and G5 on the whole and the low bin. The
plan defines the arm as tan 2ψ (P cancels), so the script now takes s = tan 2ψ; the shuffle drops the 596 pairs where Q
or the paired U is exactly 0, counted. Nothing above the "Runs" line was changed.

| | the whole | P/σ_P < 3 | P/σ_P ≥ 3 |
| --- | --- | --- | --- |
| G0: KS of 2ψ | 0.00388 not killed | 0.00394 not killed | 0.00675 not killed |
| G1: \|s\| quartiles, median | 0.40403, 2.37891, 0.97927 (2.5%, 1.5%, 2.1% off) **killed** | 0.40809, 2.37891, 0.97927 (1.5%, 1.5%, 2.1%) **killed** | 0.38386, 2.50018, 0.98613 (7.3%, 3.6%, 1.4%) **killed** |
| G2: P vs Rayleigh, KS | 0.807 not killed | 0.454 not killed | 0.696 not killed |
| G3: shuffle quartiles | 0.32803, 2.94583 (20.8%, 22.0% off) not killed | 0.37842, 2.55944 (8.6%, 6.0%) not killed | 0.35806, 2.68976 (13.6%, 11.4%) not killed |
| G4: c₀, c₁/c₀, c₂/c₀ | 0.30885, −0.018, −0.561 not killed | 0.31108, −0.020, −0.575 not killed | 0.29039, −0.003, −0.445 **killed** (c₀ 8.8% under 1/π) |
| G5: means' IQR ratio, medians' shrink | 0.136, 6.47 **killed** | 0.133, 8.75 **killed** | 0.266, 9.30 **killed** |

In every sample each quartile of |s| stays 15–19% from the sum share's and the line's, so G1 dies on its 2% closeness
to the turn, not on its separation. The shuffle leaves the turn by more than on KiDS (G3: 21–22% on the whole, toward the
sum share's), as predicted.

**Post hoc** (`runs/pqu/posthoc.py`, output `posthoc1.txt`; written after `run1.txt` was read, not predictions):
- *Where G1 fails.* The share of |s| < 1 (2ψ within 45° of the Q axis) is 0.5056 on the whole, eleven sampling SDs over
  ½; folded mod 90°, ψ is 2–3% over even near 0° and 2% under near 45–60°. At P/σ_P ≥ 3 the pattern repeats every 45°
  (9% over at 0° and 90°, 5% over near 37–52°, 6–7% under between): an excess along the feeds' axes, the instrumental
  leakage named under "Known beforehand". G0's bound of 0.01 let through a departure that moves the quartiles of |s| by
  2%; the premise as written was too loose for G1's 2%, not met in its intent.
- *Why G5 fails.* polPA is given to 0.1°, so the largest |s| in the catalogue is tan 89.8° = 286.5: the rounding cuts the
  slope's tail, and a cut tail has a finite mean. Uniform ψ rounded to 0.1° with the same drops (40 trials) gives the
  means' IQR ratio 0.144 [0.115, 0.189] at N = 1,032,689 (measured 0.136) and 0.357 [0.257, 0.421] at N = 113,705
  (measured 0.266), and the medians' shrink 8.75 [6.86, 11.23] and 9.50 [8.22, 12.71] (measured 6.47 on the whole, under
  the simulated range, and 9.30). So the means settle here because of the catalogue's resolution, not because the
  direction has a mean; the presim drew unrounded Cauchy slopes, since the plan was written before the resolution could
  be read. A measured slope always has a resolution, so this is the resolution limit (physics, set by amounts), not the
  read's geometry: with the tail cut at |s| = 1/δ the mean exists, and it settles only for blocks large enough to reach
  the cut.

**Reading.** The premise holds to G0's bound, the size is far from Rayleigh, the shuffle separates the premises more
sharply than on KiDS, and per ln s the whole and the low bin carry the turn's curvature (−0.56, −0.57 against −½, 12–15%
off) and height (within 3%). But the quartiles miss the turn by 1.5–2.5% on the whole and 3.6–7.3% among the strong
detections, an instrumental preference for the feeds' axes, and the read's no-mean is not shown on this catalogue
because its 0.1° rounding gives the slope a mean. A run 2 would need a catalogue whose angles are corrected for leakage
and given finer than 0.1°, or a G0 bound matched to G1's 2% (a KS of order 0.001 at this size), with its own plan.
