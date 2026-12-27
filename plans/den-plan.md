# DEN: the mass a measured gravity curve carries, and the density it needs a size for

29 Nov 2026. Tom: "1. Density is of great interest to me. The fact that observation and gravity have the same stage is
interesting. I've never heard that before. Same stage different play." The first item was a measured, evenly spaced profile over
a body known independently. The one open set the searches have found is still Stray et al. 2022 (`plans/fcl-plan.md`,
runs 13–14; *Nature* 602, 590–594, doi:10.1038/s41586-021-04315-3, CC BY 4.0, Source Data Fig. 3, sheet Figure3a: 17
stations 0.5 m apart, a gradient in E with its errors). FCL read only its depth, from the zero crossings, which needs no
density and no G. This run reads the curve's other number, its height, and asks what that gives.

## The stage and the play here

On a level line the pull of a line mass λ at depth D is 2Gλ·D/(x² + D²): the read's own Cauchy curve, width D, total
2πGλ (GRV, R1300). The sensor pair (lower 0.5 m up, upper 1.5 m) measures (g(D₁) − g(D₂))/b with D₂ = D₁ + b, b = 1 m,
so the fitted model of FCL run 14, A·(D₁/(u² + D₁²) − D₂/(u² + D₂²))/b + c, has **A = 2Gλ**. The width gives the depth
with no amount; the height, once the depth is read, gives **λ = A/(2G), the missing mass per metre**, with G carried in
(an amount). No density comes out of the curve: ρ = λ/area needs the cross-section, a size carried in from the plans
(R1197: the Cauchy fixes the heat, never the payload). That is the sorting to be tested: the curve reads the depth and
the mass per length; the density is the plans' area divided into it.

## The independent numbers (read before the fit, from the authors' code archive)

`Physics_tunnel_model.nb` (sha256 `9c80648f…de59b70`, `plans/fcl-plan.md` run 13), "AgreedModelParameters", built from the
building plans and checked by ground-penetrating radar: the tunnel centred 0.53 m along the line and 1.5 m down, **2.05 m
by 2.02 m outside, density contrast −1,800 kg/m³**, so **λ_plans = −1,800 × 2.05 × 2.02 = −7,454 kg/m**. The model treats
the whole outside box as missing soil; the concrete lining is not a separate body in it. (Were the lining 0.2 m of concrete
at 2,300 kg/m³, the deficit would be about −4,080 kg/m; that is my reading of a tunnel, not the authors', and is reported
beside the result only.) Not looked at before writing this: any fitted amplitude.

Sign: the spreadsheet's gradient sign convention is not stated where I read it, so the sign of A is fixed by the authors'
site model (Fig. 3a's model column, which includes the −1,800 deficit): the data's λ is taken with the sign that makes
its curve agree with the model column's.

## Predictions (committed before the fit)

- **M0 (the stations are fine enough: ACS).** Stations s = 0.5 m apart over a body at D₁ ≈ 1.6–2.1 m, u = D₁/s ≥ 3.2:
  the discreteness ripple of an even row read on the ground, 1/sinh(2πu) (ACS D1), is below 10⁻⁸ of the signal, far under
  the 20–30 E errors on about 150 E. Exact; says the even stations add nothing measurable here.
- **M1 (a box read as a line, no noise).** The sensor-pair fit to the tunnel alone (the 2.05 × 2.02 m box at −1,800 kg/m³,
  its gradient computed exactly as in FCL run 14, now at its true amplitude) gives |λ| within 20% of 7,454 kg/m. (The box
  reads 6% deep, run 14; a deeper reading needs a larger height, so I expect |λ| read a little high.)
- **M2 (the data against the plans).** The data's |λ| lies within 2 errors of 7,454 kg/m and within 35% of it. Restated as
  a density with the plans' outside area (4.141 m²): |λ|/4.141 within 2 errors of 1,800 kg/m³.
- **M3 (the data against the authors' site model, by the same rule).** The data's λ lies within 2 errors of the λ the same
  fit reads from the model column (the tunnel, the walls, the ground together; run 14 read its depth 14% shallower than the
  tunnel alone).
- **M4 (scale).** All gradient values × 7 move λ by × 7 (to 10⁻⁶ relative) and D₁ by under 10⁻⁶ m; every length × k with the
  density kept (stations, sensor heights, the box) gives D₁ × k and λ × k², so λ over the scaled area reads the same density
  (k = 3, on the tunnel alone, to 10⁻⁶).
- **M5 (the lining).** The data cannot tell the plans' −7,454 from a lined tunnel's −4,080: the two lie within 2 of the
  data's errors of each other. (If it can, that says the curve's height carries the lining, which the depth never did.)

Kill: any clause outside its bound. M1–M3 can fail on data; M0 and M4 are checks of the arithmetic and the sorting; M5 is
a statement about the data's power.

## Runs

(below this line, written after the run)

### Run 1 (`runs/den/den.py`, output `runs/den/den-run1.txt`), 29 November: M2 and M5 killed; the mass is the site's, as the depth was

Data as FCL run 13 (Source Data Fig. 3, `41586_2021_4315_MOESM4_ESM.xlsx`, sha256 `d17b73b6…94aadc`, not committed). The
sensor-pair fit of FCL run 14, its errors from the fit's Jacobian on the stated errors (unscaled), G = 6.674·10⁻¹¹:

| curve | D₁ | A (E m²) | λ = A/2G | χ² |
| --- | --- | --- | --- | --- |
| the data | 1.639 ± 0.388 m | −504 ± 191 | **−3,778 ± 1,434 kg/m** | 23.8 |
| the authors' site model (Fig. 3a's model column) | 1.821 ± 0.441 m | −584 ± 238 | −4,377 ± 1,785 kg/m | 5.6 |
| the tunnel alone (2.05 × 2.02 m at −1,800) | 2.114 ± 0.378 m | −1,074 ± 340 | −8,042 ± 2,549 kg/m | 0.06 |

All three A come out negative, the deficit's sign; the data's values are referenced to the station at 0 m, which the
constant carries.

- **M0 not killed**: u = D₁/s ≥ 3.28, the discreteness ripple 1/sinh(2πu) = 2.3·10⁻⁹. The even stations add nothing here.
- **M1 not killed**: the box read as a line gives −8,042 kg/m against its true −7,454, 7.9% high (it reads 6% deep, so a
  little more height is needed, as expected).
- **M2 KILLED**: the data give −3,778 ± 1,434 kg/m against the plans' −7,454, 2.56 errors and 49% short. With the outside
  area, a density of 912 ± 346 kg/m³ against 1,800.
- **M3 not killed**: the authors' own site model read by the same rule gives −4,377, 0.42 errors from the data.
- **M4 not killed**: values × 7 give A × 7.0000001 with D₁ moved 1.5·10⁻⁸ m; lengths × 3 at one density give D₁ × 3 and λ × 9,
  the same density read (1,942 kg/m³ both).
- **M5 KILLED by its letter**: the plans' −7,454 and a lined tunnel's −4,077 are 3,374 kg/m apart, more than the 2,867 of two
  errors, so the data do tell them apart, and sit at the lined value (0.21 errors from it). But M3 says why not to read
  that as the lining: the authors' model has no lining and reads −4,377 too. What lowers the height is the site's other
  bodies (the walls and the ground), and the data cannot tell those from a lining.

Post hoc, reported: with D₁ held at the plans' 2.0 m the fit is poor (χ² 75.5) and λ falls to −343 ± 670; the mass and the
depth are read together and are strongly tied.

**What it says.** On the one open measured curve over a body known from its plans, the curve's width and height give the
two things the sorting says they give: the depth with no amount, and the missing mass per metre with G carried in. No
density comes out of the curve; one comes out only when the plans' area is divided in. Both readings agree with the
authors' own model of the site read the same way (depth within half an error, mass within half an error). Against the
tunnel alone they part, and they part unequally: the site's other bodies move the depth read 14% (2.11 → 1.82 m) but the
mass read 46% (−8,042 → −4,377). The width is the stage's and barely notices the neighbours; the height is the paint's
and takes up everything else in view. The measured mass is the site's, not the tunnel's, and the density read from it
with the tunnel's area alone (912 kg/m³) is half the soil's for that reason, as far as these 17 stations can say.

*27 December 2026, from the physics paper's cold reading (`plans/physics-cold-7.md`, `runs/physics-cold/seventh.py`,
part 3; R1920): the line told after the fact, "with D₁ held at the plans' 2.0 m the fit is poor (χ² 75.5) and λ falls
to −343 ± 670", came of a search that had stuck at a wrong place along the road. The best fit there is −5,130 ± 680
kg/m at χ² 24.9, 31% short. With the mass held at −7,454 and the depth left free the fit is worse by 4.5 in χ², 2.1
errors where the straight-line error has 2.6. The lined −4,077 of M5 puts the wall inside the void of 2.05 m by 2.02 m;
the article has the tunnel 2 m by 2 m inside its wall, which makes it about −6,300. And "the width barely notices the
neighbours" does not hold in general, nor is the measured mass the site's. The verdicts stand.*
