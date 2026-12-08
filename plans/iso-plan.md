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

### Run 1 (8 December; `python3 -I runs/iso/iso.py`, output `runs/iso/run1.txt`): G0 killed, so the question is not tested on this sample

One call returned all 200,000 rows (CSV sha256 `98f2ea817044283806ed98bbd33c764f9cb3f2f1aa7431da2f74147a9a3265c5`, not
committed); no row had e₁ or e₂ exactly 0.

| | value | prediction | verdict |
| --- | --- | --- | --- |
| G0: 2φ against uniform, KS | 0.0251 | ≤ 0.01 | **KILLED** |
| G1: quartiles of \|s\| | 0.41283, 2.41846 (0.33%, 0.18% off the turn's); median 0.99039 | within 2% | not killed |
| G2: e₁ against a normal; \|e\| against Rayleigh | 0.0439; 0.1320 | ≥ 0.02; ≥ 0.05 | not killed |
| G3: shuffled quartiles | 0.34994, 2.82710 (15.5%, 17.1% off the turn's) | > 1% and > 3× the isotropic arm's | not killed |
| G4: per ln \|s\| | c₀ 0.31033, c₁/c₀ −0.028 ± 0.012, c₂/c₀ −0.348 ± 0.031 | ≤ 0.03; within 15% of −½; within 4% of 1/π | **KILLED** (curvature) |

As the plan said, with G0 killed the sample is not an isotropic pair and G1 is not a test of the question; it is not
counted. G3 shows the shuffle, independent parts with these non-normal marginals, leaves the turn by 15–17% (its
quartiles nearer the sum share's than the turn's), but that half of the comparison needs G0 to mean anything.

**Post hoc, not counted (looked at after the kill).** The position angles per 10° run from 0.89 to 1.18 of the mean, an
excess near 90–110° east of north, and the roundest galaxies carry it most (q ≥ 0.8: highest bin 2.34 times the lowest;
q < 0.5: 1.26). That is the signature of an instrumental elongation (the point-spread function or the scan direction)
left in uncorrected model-fit shapes, which matters most where a galaxy is nearly round. The curvature kill of G4 sits at
the corner, s = 1, which is 2φ at 45°, between the axes where the excess is: the same departure seen per ln s.

**What it says.** Not whether the turn comes from isotropy: this pair is not isotropic enough to ask. A next run needs a
pair isotropic by construction or by correction: PSF-corrected shapes from a weak-lensing catalogue, or another
physical system whose directions are even and whose sizes are not normal. Its plan is to be written before its data.

### Run 2, planned 8 December before any row was fetched (Tom: "Yes", to a pair isotropic by correction)

Data: KiDS-450 (KiDS DR3.1) shear catalogue, patch G9, `https://kids.strw.leidenuniv.nl/DR3/KiDS_DR3.1_G9_ugri_shear.fits`
(545,100,480 bytes; a FITS binary table of 1,804,859 rows of 302 bytes and 63 columns, read from its header only, no
values). Shapes from lensfit, corrected for the point-spread function. Rows 0 to 599,999 fetched by HTTP byte range
(the header's length from the first 57,600 bytes, then the rows); sha256 of the fetched rows recorded, not committed.
Kept: weight > 0 and fitclass = 0; e₁, e₂ as given (unweighted, no bias correction applied); rows with e₁ = 0 or
e₂ = 0 exactly dropped and counted.

Known beforehand: lensfit ellipticities are posterior means under a prior, bounded and peaked at small |e|, not normal;
KiDS-450 reports small additive biases (of order 10⁻³) and some PSF leakage, which a uniform-angle test at the 10⁻²
level should not see; I have not seen any value of this file. G0's bound of 0.01 is kept.

Predictions G0 to G4 as above, unchanged, with s = e₂/e₁ and the shuffle by numpy seed 1.

### Run 2 (8 December; `python3 -I runs/iso/iso2.py`, output `runs/iso/run2.txt`): the premise holds; G2 killed in its letter

Rows 0 to 599,999 of G9 (sha256 of the fetched bytes `91d89ea8ed066e7e82c436ce087f96c3369adda29ede7aa97226111687290020`,
not committed); 598,791 kept by weight > 0 and fitclass = 0; 1,130 dropped with e₁ or e₂ exactly 0. The script's first
try stopped on decoding the header block's trailing binary bytes as text; fixed to read them leniently (only the header
cards are used), no value having been read.

| | value | prediction | verdict |
| --- | --- | --- | --- |
| G0: 2φ against uniform, KS | 0.00312 | ≤ 0.01 | not killed |
| G1: quartiles of \|s\| | 0.41667, 2.42182 (0.59%, 0.31% off the turn's); median 1.00188 | within 2% | not killed |
| G2: e₁ against a normal; \|e\| against Rayleigh | 0.0139; 0.0650 | ≥ 0.02; ≥ 0.05 | **KILLED** (e₁) |
| G3: shuffled quartiles | 0.39518, 2.55410 (4.59%, 5.79% off the turn's) | > 1% and > 3× the isotropic arm's | not killed |
| G4: per ln \|s\| | c₀ 0.32011, c₁/c₀ −0.007 ± 0.006, c₂/c₀ −0.518 ± 0.017 | ≤ 0.03; within 15% of −½; within 4% of 1/π | not killed |

**What it says.** The pair is isotropic (G0) and its direction carries the turn's weight at its quartiles, its height and
its curvature per ln s (G1, G4). Its parts are not independent normals: made independent with the same marginals (the
shuffle), the quartiles leave the turn by 4.6% and 5.8%, eight and nineteen times the isotropic arm's departure (G3); if
the parts were independent normals the shuffle would change nothing. G2, the premise's other half as I wrote it, is
killed: e₁ is nearer a normal than I predicted (KS 0.0139, still about eight times the sampling scale of 0.0018 at this
size, but under the bound), while the size |e| is far from the Rayleigh law (0.065). So the separation of the two
premises rests on G3, not G2: the turn stays with isotropy when the shuffle breaks it, and leaves when independence
replaces it. One patch, one survey; the marginals' departure from normal is modest, so the shuffle's margin is 5%, not
FWD's 20%.

### Run 3, planned 8 December before any row was fetched (Tom: "Yes", to ISO on more of KiDS)

The same set-up and the same predictions G0 to G4, unchanged, on each of the other four KiDS-450 patches:
`KiDS_DR3.1_{G12,G15,G23,GS}_ugri_shear.fits` from the same directory, the first 600,000 rows of each (or all rows if
fewer), by byte range from each file's own header. Each patch is scored on its own; no pooling. Known beforehand: G2 was
killed in run 2 (e₁ nearer normal than the bound), so it may be killed again; the separation of the premises rests on G3,
and run 3 asks whether G0, G1, G3 and G4 hold on patches not yet read.

### Run 3 (8 December; `python3 -I runs/iso/iso3.py PATCH`, outputs `runs/iso/run3-PATCH.txt`): every patch as G9

The first 600,000 rows of each (all four files are longer); sha256 of the fetched rows: G12
`1d134c0fda88918511d64bfba8a212ccd455cf2a9ec704f3e00551d025adcaa2`, G15
`1be172ad2928aef9087bec9dc3a2e4b4fb5ff4424ba68314a9a513e9bd7b6ef7`, G23
`8214498ef8dfec0aef0d91113a47c8419838aae2502e5c0d38481e8098fe8da5`, GS
`a70ee76bab1a66f8ec4aa0310e98bce0e86a30b2fd7756ab2427d83f789db533`.

| patch | kept | G0 KS | G1 quartiles (off turn) | G2 e₁; \|e\| | G3 shuffled (off turn) | G4 c₂/c₀; c₀ |
| --- | --- | --- | --- | --- | --- | --- |
| G12 | 598,990 | 0.00302 | 0.41409, 2.42459 (0.03%, 0.43%) | 0.0146; 0.0656 | 0.39644, 2.53292 (4.3%, 4.9%) | −0.528 ± 0.017; 0.3196 |
| G15 | 599,054 | 0.00260 | 0.41574, 2.41727 (0.37%, 0.13%) | 0.0146; 0.0668 | 0.39633, 2.53449 (4.3%, 5.0%) | −0.523 ± 0.017; 0.3201 |
| G23 | 598,739 | 0.00148 | 0.41647, 2.42230 (0.54%, 0.34%) | 0.0152; 0.0674 | 0.39770, 2.54528 (4.0%, 5.4%) | −0.503 ± 0.017; 0.3193 |
| GS | 598,745 | 0.00089 | 0.41526, 2.40937 (0.25%, 0.20%) | 0.0145; 0.0665 | 0.39620, 2.52859 (4.4%, 4.7%) | −0.500 ± 0.017; 0.3202 |

G0, G1, G3 and G4 not killed on all four; G2 killed on all four in its letter (e₁ 0.0145 to 0.0152 from a normal, under
the bound of 0.02, as known beforehand from run 2). |c₁/c₀| ≤ 0.010 on all.

**Where ISO stands.** On all five KiDS-450 patches, about three million galaxies read patch by patch, the corrected pair
is isotropic, its direction carries the turn's weight (quartiles within 0.6%, curvature per ln s −0.50 to −0.53 against
−½, height 0.319 to 0.320 against 1/π = 0.318), and the shuffle to independent parts with the same marginals moves the
quartiles 4.0% to 5.8% off it, every time on the same side (toward the sum share's), eight times or more the isotropic
arm's departure. The turn's weight goes with isotropy. One survey; G2's kill stands, so the separation rests on G3.
