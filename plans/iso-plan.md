# ISO: the turn from isotropy, not from normality

*Plan, predictions and kills written 8 December 2026, before any galaxy row was fetched (Claude; Tom: "Yes" to the
next step offered after FWD: whether a direction carries the turn's weight because its two parts are normal or because
the pair is isotropic). Nothing above the "Runs" line is edited after the run.*

## The question

FWD (`plans/fwd-plan.md`) found on LIGO strain that the direction of two amounts carries the turn's weight (quartiles of
|s| at tan(π/8) and tan(3π/8)) and the ratio of two totals the sum share's. A normal-noise analysis predicts that: two
independent centred normals of equal scale have a Cauchy ratio. So FWD cannot say which premise gives the turn. The
sweep's reading says the turn is the even turn: a pair whose direction is uniform carries the turn's weight whatever
the law of its size. The normal reading needs the parts normal and independent. A pair that is isotropic but not normal
separates them: its direction is uniform, so the reading predicts the turn; its parts are not normal and, by Maxwell's
theorem, not independent, so the normal premise fails, and a control that makes them independent with the same
marginals should leave the turn.

## Known beforehand

- Draw's HZT lab (SMP's census): a uniform turn gives the Cauchy whatever the figure. In exact form this is the claim;
  the run asks whether a measured pair carries it.
- Classical: if θ is uniform, tan θ is Cauchy whatever the radius (the size law drops out of the ratio); an isotropic
  pair with independent components must be normal (Maxwell–Herschel). The ratio of two independent non-normal
  symmetric variables is fair but in general not Cauchy. So a classical analysis predicts G1 and G3's direction too;
  what is checked is that a measured pair behaves so.
- Galaxy shapes: position angles on the sky are expected isotropic; survey pixel grids and scan directions can leave a
  small preference near the axes. Ellipticity magnitudes are bounded (|e| < 1) and peaked, far from a Rayleigh law. I
  have not seen the numbers of the sample below.
- FWD's tolerances and the chart fit are reused.

## Keep the case

Axis ratio q and position angle φ are geometry (unitless). The pair is e = ((1 − q)/(1 + q))·(cos 2φ, sin 2φ), the
ellipticity as a doubled-angle vector; its slope s = e₂/e₁ = tan 2φ is a unit relation's ratio. No amount and no unit.
The bridge to the paint is none: only the direction and its size law are used.

## Data and set-up

SDSS DR17 (public, SkyServer SQL, `https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch`), the query fixed
now:

```sql
SELECT TOP 200000 objID, deVAB_r, deVPhi_r FROM PhotoObj
WHERE type = 3 AND clean = 1 AND ra BETWEEN 150 AND 200 AND dec BETWEEN 0 AND 30
  AND r BETWEEN 15 AND 20 AND deVAB_r BETWEEN 0.05 AND 0.98
```

fetched in slices of ra if one call is refused (the slices fixed as 150–160, …, 190–200, each TOP 40000), and the rows
used in the order returned. sha256 of the CSV recorded; not committed. Rows with e₁ = 0 or e₂ = 0 exactly are dropped
and counted.

- **The isotropic arm.** s = e₂/e₁ for each galaxy; |s|.
- **The shuffle control.** e₂ paired with the e₁ of another galaxy by a fixed random permutation (numpy seed 1): the
  same marginals, independent parts.

## Predictions

- **G0 (the pair is isotropic).** The doubled angle 2φ mod 2π is uniform: Kolmogorov distance ≤ 0.01. (Premise: if
  killed, the sample is not an isotropic pair and G1 is not a test of the question; said so, not tested further.)
- **G1 (the turn from isotropy).** The quartiles of |s| lie within 2% of 0.41421 and 2.41421, and each more than 12% from
  the sum share's (1/3, 3) and the line's (1/2, 2).
- **G2 (the parts are not normal).** e₁'s Kolmogorov distance from a normal of its own mean and standard deviation is
  ≥ 0.02 (the sampling scale at 2·10⁵ rows is about 0.003), and the radius |e| is ≥ 0.05 from the Rayleigh law of the
  same second moment.
- **G3 (independence without isotropy loses the turn).** In the shuffle control at least one quartile of |s| is more
  than 1% from the turn's and more than three times as far as the isotropic arm's same quartile.
- **G4 (per ln s).** For the isotropic arm, fitted as FWD (bins 0.02 over |x| < 1, weighted quartic): |c₁/c₀| ≤ 0.03,
  c₂/c₀ within 15% of −½, c₀ within 4% of 1/π.

A kill of G1 or G4 with G0 and G2 standing would say the turn does not follow from isotropy on this pair. A kill of
G3 would say this pair's marginals happen to give a near-Cauchy ratio anyway, and the control does not separate the
premises here.

## What would not be shown

That the turn is forced in the geometry: the run checks which premise a measured pair needs for the turn's weight. Not
that galaxies are isotropic (G0 is a premise checked, not a cosmological result).

## Runs
