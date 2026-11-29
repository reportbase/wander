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
