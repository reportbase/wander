# QPM: the turn on quasars' proper motions, a pair that is noise alone

*Plan, predictions and kills written 13 December 2026, before any proper motion was fetched (Claude; Tom: "yes, write
the QPM plan", to the next step offered after HMD run 2: the turn's own weight where the framing predicts it, on a pair
of zero-centred parts). Nothing was looked at beyond the papers named below. Nothing above the "Runs" line is edited
after the run.*

## The question

FWD and ISO asked whether a direction from two parts carries the turn's weight on measured data. FWD found it on LIGO's
two detectors and on KiDS shapes. ISO found it follows isotropy, not normality, and asked for a pair that is isotropic by
construction or by correction (ISO run 1, "What it says"). The quasars' proper motions are such a pair. A quasar's true
motion on the sky is essentially zero, so its two measured components, μ_α* and μ_δ, are noise alone: two parts centred
on zero, with errors σ_α, σ_δ and a correlation ρ that Gaia publishes for every source. Whitened by those three numbers
the pair is isotropic by correction, and the slope it gives should carry the turn's weight, with its median at the corner.

The test needs only the ratio σ_α/σ_δ and ρ, not the errors' size. A common factor on both errors cancels in the slope.
HMD found the quoted errors in H₀ wrong in size (Student's t, ν ≈ 2); the slope here asks nothing of their size, only of
their shape and the pair's isotropy. If the joint error is elliptical, heavy tails included, the slope is the Cauchy
exactly (ISO's point).

## Known beforehand

- A ratio of two zero-centred normals is a Cauchy (Geary 1930; Fieller 1932; Marsaglia 1965 and 2006). For X, Y with
  standard deviations σ_x, σ_y and correlation ρ, X/Y is a Cauchy at location ρσ_x/σ_y with scale σ_x√(1 − ρ²)/σ_y. More
  generally the ratio of any spherically symmetric pair is a Cauchy (the angle uniform). So a hold is a reproduction
  (R1598).
- The draw labs (CLAUDE.md, "check draw's labs"): HZT, a uniform turn gives the Cauchy whatever the figure.
- FWD (`plans/fwd-plan.md`): the three fair weights and their quartiles of |s|. The turn: tan(π/8) = 0.41421 and tan(3π/8)
  = 2.41421. The sum share: 1/3 and 3. The line: 1/2 and 2. Each puts the median at 1.
- ISO (`plans/iso-plan.md`): run 1's pair was not isotropic enough to ask, its excess on the instrument's axes; run 2
  used PSF-corrected KiDS shapes.
- Gaia Collaboration, Klioner et al. 2022 (A&A 667, A148), Gaia-CRF3: 1,614,173 sources in `gaiadr3.agn_cross_id`. The
  quasars' motions are consistent with zero apart from the secular aberration, a dipole of about 5 μas/yr from the Solar
  System's acceleration in the Galaxy, and systematic patterns of order 10–20 μas/yr on large scales. Typical errors are
  0.1–1 mas/yr, so these offsets are about 1–5% of a typical σ at the bright end and less at the faint end.
- Lindegren et al. 2021 (A&A 649, A2): Gaia DR3's formal errors are somewhat underestimated, by a factor depending on
  magnitude, and its astrometric errors have a pattern set by the scanning law, which depends on ecliptic latitude.

## Data

Gaia DR3 from the ESA Gaia archive's TAP service, the one SPX used: `gaiadr3.agn_cross_id` joined to `gaiadr3.gaia_source`
on `source_id`, taking `pmra`, `pmdec`, `pmra_error`, `pmdec_error`, `pmra_pmdec_corr`, `phot_g_mean_mag`, `ruwe`,
`astrometric_params_solved`, `ra`, `dec`, `ecl_lat`. Kept: rows with a proper motion (five- or six-parameter solutions)
and `ruwe` < 1.4. Licence: Gaia data, ESA/Gaia/DPAC, CC BY-SA 3.0 IGO. The query's text, row count and sha256 are recorded
at the run. Not committed.

## The statistic

For each source, u = μ_α*/σ_α and v = μ_δ/σ_δ, and with ρ its published correlation:

r = (u/v − ρ)/√(1 − ρ²).

If the pair's joint error is elliptical with those σ's and that ρ, r is a standard Cauchy: signed quartiles −1 and +1,
median 0; |r| has quartiles 0.41421 and 2.41421 and median 1, the corner. r₀ = u/v (ρ ignored) is reported beside it.

## Predictions

- **Q1 (the turn).** Over all kept sources, the median |r| lies within 1% of 1, and the quartiles of |r| within 2% of
  0.41421 and 2.41421.
- **Q2 (the turn, not another fair weight).** Each quartile of |r| is more than 12% from the sum share's (1/3, 3) and from
  the line's (1/2, 2).
- **Q3 (the correlation matters).** The Kolmogorov–Smirnov distance from the standard Cauchy is smaller for r than for r₀
  by at least a factor 2.
- **Q4 (the same at every error size).** In bins of G magnitude (edges 16, 17, 18, 19, 20, 20.5, 21), every bin with at
  least 10,000 sources has median |r| within 1.5% of 1. At the bright end the systematic offsets are the largest share of
  σ; this checks that they do not move the corner.
- **Q5 (the same across the scanning law).** In the bands |β| < 30°, 30–60° and > 60° of ecliptic latitude, median |r|
  lies within 1.5% of 1 and the quartiles of |r| within 3% of the turn's.

**Kill KQ:** Q1 with the median off 1 by more than 1% or a quartile off by more than 2%; Q2 with a quartile within 12% of
another fair weight's; Q3 with the factor under 2; Q4 with any qualifying bin off by more than 1.5%; Q5 with any band off
its limits.

## What it would and would not show

Not killed: a pair made of noise alone, whitened by its own published errors, gives the turn's weight with its median at
the corner, on 1.6 million sources, at every error size and across the scanning law. That is the cleanest real-data case
yet of FWD's and ISO's claim: the turn from an isotropic pair, independent of the errors' size. It is a reproduction of the
ratio's Cauchy (R1598), kind N in §13's table: the same number in both vantages, the SHV reaching it with no angle.

Killed in Q1 or Q5 while Q3 stands: the pair is not isotropic after correction, so Gaia's errors have a structure that σ
and ρ do not carry (the scanning law, as ISO run 1's instrument axes). Killed in Q4 at the bright end only: the systematic
offsets move the corner where they are a large share of σ. Either way it is about Gaia's errors, not about the turn. It
does not test any quasar's physics or the secular aberration.

## Runs

(Results below this line.)
