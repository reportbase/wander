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
