# Rings of fluid: inputs only

Collected 24 December 2026. For every case, what was seen: see answers.md (same labels). Where a paper's title tells an outcome it is shortened here and given whole in answers.md.
"Not given" means I did not find it in what I opened. Items marked [my reading] are my own inference or arithmetic, not the paper's words.
m = whole number of waves (or vortices, cells) round the ring.

## A. Heated rotating annulus, wide gap (laboratory)
- Source: Th. von Larcher and C. Egbers, Nonlin. Processes Geophys. 12, 1033-1041 (2005), SRef-ID 1607-7946/npg/2005-12-1033. DOI 10.5194/npg-12-1033-2005 [my reading, from the URL pattern]. https://npg.copernicus.org/articles/12/1033/2005/npg-12-1033-2005.pdf
- Opened: full text.
- Apparatus: inner radius 45 mm, outer 120 mm, gap 75 mm, depth 135 mm; free surface, flat bottom; cooled inside, heated outside; de-ionised water, viscosity 1.004e-6 m2/s at 20 C, Prandtl number 7.
- Settings: temperature difference 7.5 K (+/-0.2 K), mean 23 C, held; rotation 0.10 to 1.78 rad/s (motor accuracy 0.1%), taken both upward and downward. Taylor number Ta 0.76e6 to 221e6; thermal Rossby number 0.16 to 41.47.
- Rate / wait: rate of change between points not given. Spin-up under 30 min for steady flows, up to 40 min for complex ones.
- Measuring time: up to 3 h a point, in part 4 h in complex regimes; thermography at most 2 h a point.
- State of flow as reported: steady, vacillating, and irregular, by setting. Not deliberately disturbed.
- What was seen: see answers.

## B. Heated rotating annulus, narrow gap (laboratory)
- Source: as A. Opened: full text.
- Apparatus: inner radius 95 mm, outer 120 mm, gap 25 mm, depth 135 mm; fluid as A.
- Settings: temperature difference about 6.7 K (+/-0.1 K), not exactly constant during the runs (details in answers); rotation 1.47 to 3.56 rad/s; Ta 0.62e6 to 3.64e6; thermal Rossby number 1.68 to 0.25.
- Sweep: up in three overlapping runs (Ta 6.17e5-1.26e6; 1.02e6-1.97e6; 1.89e6-3.22e6), down in five (3.64e6-3.03e6; 3.12e6-2.21e6; 2.29e6-1.39e6; 1.39e6-7.56e5; 8.83e5-6.17e5).
- Rate / wait: not given as a rate. The plotted logs span very roughly 3500-4000 min (up) and 3000 min (down) [my reading of Fig. 3].
- Observation by eye and camera only. Not deliberately disturbed.
- What was seen: see answers.

## C. Heated rotating annulus, benchmark series (laboratory)
- Source: M. Vincze and others, "Benchmarking in a rotating annulus" (Meteorol. Z.), arXiv:1403.2715, https://arxiv.org/abs/1403.2715
- Opened: full text (arXiv).
- Apparatus: inner radius 4.5 cm, outer 12 cm, depth 13.5 cm; free surface; water, 1.004e-6 m2/s, Prandtl number 7 (the wide-gap tank of A).
- Settings: temperature difference 8 +/-0.5 K, held; rotation 2.26 to 20.91 rpm, 17 points.
- Sweeps:
  - C1, slow up and slow down: steps of about 1 rpm, each made as 0.1 rpm every 2 min (about 20 min a step), 10 min wait, then 40-80 min measured. Pauses between days; one hold of 4 h 40 min at 9.1 rpm.
  - C2, an earlier (2011) series: each run begun from rest, brought to its final rate in about 20 s, then held 6 to 12 h.
- Disturbance: in C1, after recording, the top layer (about 1 cm deep) was stirred by hand, irregularly. Strength not given otherwise.
- What was seen: see answers.

## D. The same benchmark, NUMERICAL (direct and other simulations; not laboratory)
- Source: as C. Opened: full text.
- Geometry and fluid as C. One code (cylFloit): rotation 0-20 rpm in 1 rpm steps up and down, each run begun from the last state of the one before, the change made over 1200 s, then 1800 s (up) or 1200 s (down); and a set begun from rest with a 20 s spin-up. Another code (HiFlow3): the initial state of selected points randomly perturbed. A third (LESOCC2): sequences from preceding states.
- Size of the perturbation: not noted by me.
- What was seen: see answers.

## E. Heated rotating annulus, flat and sloping bottom (laboratory)
- Source: M. Vincze, U. Harlander, Th. von Larcher, C. Egbers, arXiv:1309.0321, https://arxiv.org/abs/1309.0321
- Opened: full text.
- Apparatus: tank of C (4.5 / 12 / 13.5 cm); water. E1 flat bottom; E2 conical bottom sloping at 35 degrees.
- Settings: rotation 0.13-0.83 rad/s; temperature difference 2.4-8.0 K (series near 2.5 K and near 7 K); Ta 0.124e7-4.90e7; thermal Rossby number 0.55-16.42.
- Rate / wait: Ta raised or lowered between points over 1000-2000 s; then 2000-4000 s measured at a point (every 10 s), of which 500-1000 s transient; at most 4 points in a session of about 6 h.
- State of flow as reported: weak waves, regular waves, vacillation, irregular, by setting. Not deliberately disturbed (E2 has topography, the same all round the ring).
- What was seen: see answers.

## F. Pumped rotating annulus with two ridges (laboratory; the authors add a model)
- Sources: E. R. Weeks and others, Science 278, 1598-1601 (1997), https://faculty.college.emory.edu/sites/weeks/papers/science97.pdf ; Y. Tian and others, J. Fluid Mech. 438, 129-157 (2001), https://faculty.college.emory.edu/sites/weeks/papers/jfm01.pdf . DOIs not noted.
- Opened: full text of both.
- Apparatus: inner radius 10.8 cm, outer 43.2 cm, depth 17.1 cm inside to 20.3 cm outside (sloping bottom, slope 0.1), rigid lid; water, 0.0090 cm2/s; same temperature throughout. A jet is driven by pumping through two rings of 120 holes (at 1.75 and 3.25 inner radii). Two ridges opposite each other, 1.5 cm high, each 72 degrees wide.
- Settings: rotation 2pi-6pi rad/s (mostly up to 3pi in 2001); pump flux 0-400 cm3/s; Ekman number 1e-4 to 1e-3. Rossby number 0.10-0.35 in the 1997 definition (2001 uses one five times smaller).
- Held case shown: rotation 3pi rad/s, flux 280 cm3/s, Rossby number 0.237 +/-0.005 (1997 definition; 0.0475 +/-0.001 in 2001), Ekman number 4.8e-4; a record of 6000 rotations is plotted.
- Several runs with different starting states at a setting. Run lengths in general: not given.
- Disturbance: noise in the pumping of order 1 cm3/s (2001, section 4); the flow's own fluctuations. No noise put in on purpose in the laboratory.
- State as reported: steady, fluctuating, and irregular, by setting.
- CAUTION: the two states followed here are flow patterns over ridges, and it is not clean that they differ by a whole number of waves (see answers).
- What was seen: see answers.

## G. Two-layer rotating annulus driven by its lid (laboratory)
- Sources: P. D. Williams, P. L. Read, T. W. N. Haine, Geophys. Res. Lett. 30(24), 2255 (2003), doi:10.1029/2003GL018498, https://www.met.reading.ac.uk/~williams/publications/GRL.pdf ; P. D. Williams, T. W. N. Haine, P. L. Read, J. Fluid Mech. 528, 1-22 (2005), doi:10.1017/S0022112004002873, https://www.met.reading.ac.uk/~williams/publications/JFM.pdf ; P. D. Williams, DPhil thesis, Oxford (2003), https://ora.ox.ac.uk/objects/uuid:5365c658-ab60-41e9-b07b-0f635909835e
- Opened: full texts (the thesis in the parts that bear on this).
- Apparatus: inner radius 6.25 cm, outer 12.50 cm, total depth 25 cm; two layers of 12.5 cm that do not mix, water (997 kg/m3, 1.27e-6 m2/s) over limonene with CFC-113 (1003 kg/m3, 1.08e-6 m2/s); no heating. The lid turns relative to the base.
- Settings: lid speed one of 16 values, 0.62-3.14 rad/s, held in a run; turntable speed swept 0 to 4.3 rad/s continuously over 3 h (4.0e-4 rad/s2; spin-up time about 1 min). Series: lid forward, sweep up; the same, sweep down over 3 h; lid backward; lid off centre.
- A pair of runs (thesis section 4.2), same lid speed 0.62 rad/s and same sweep up at 4e-4 rad/s2 from a starting value: G1 with fresh liquids, in which no short waves appear; G2 with liquids six weeks older, in which small short waves appear by themselves, about a tenth the size of the large ones. Liquid properties changed with age by an unknown amount.
- What was seen: see answers.

## H. Two-layer annulus, NUMERICAL MODEL with noise put in (quasi-geostrophic model; not laboratory, not direct simulation)
- Sources: as G (GRL 2003 section 4; thesis chapter 7), and P. D. Williams, T. W. N. Haine, P. L. Read, Nonlin. Processes Geophys. 11, 127-135 (2004), https://npg.copernicus.org/articles/11/127/2004/npg-11-127-2004.pdf
- Opened: full texts.
- Geometry as G. Setting: lid 0.23 rad/s, turntable 2.25 rad/s, chosen near a boundary in the model's own diagram; and settings well inside regions.
- H1: 30 runs at each of 21 fixed noise strengths, 0 to 2.0 s^-2 in steps of 0.1, each begun from flow without waves; within a set only the random numbers differ.
- H2: a flow with established waves, the noise raised slowly from 0 to 2.0 s^-2 (1e-6 s^-2 a time step), then lowered to 0.
- H3: 10 runs each at three settings well inside regions, noise up to 2.0 s^-2.
- Noise size in the flow: sub-millimetre at the interface, large waves several millimetres.
- What was seen: see answers.

## I. Annular electroconvection in a turning film (laboratory)
- Sources: Z. A. Daya, V. B. Deyirmenjian, S. W. Morris, arXiv:nlin/0111007 (the main one); arXiv:nlin/0102031 (Phys. Rev. E 64, 036212, 2001); with J. R. de Bruyn, arXiv:patt-sol/9710005 (Phys. Rev. Lett. 80, 964, 1998); arXiv:patt-sol/9806005 (Phys. Fluids 11, 3613, 1999).
- Opened: full texts (arXiv).
- Apparatus: a free film of liquid crystal (smectic A 8CB, doped) between two concentric electrodes; inner radius 3.60-5.26 mm, outer 5.57-11.25 mm, radius ratio 0.33-0.80; 25-85 molecular layers of 3.16 nm, about 0.1 micrometre; pressure 0.1-5 torr; 23 +/-1 C. Viscosity: not noted. A voltage across the film drives vortices round the ring; the inner electrode turns (up to 6pi rad/s).
- Settings: shear (Reynolds number Re) held; voltage stepped up, then down, in equal steps of eps = (V/Vc)^2 - 1, finer near onset. Main set: radius ratio 0.56, P = 76, Re 0.124-0.249. Others: radius ratio 0.47 with P = 15.3, Re 0.94, and P = 21.7, Re 0.58.
- Rate / wait: wait after each step variable, longer near onset, never over 18 s; at least 30 s after a change of shear; a whole run 30-120 min.
- Drift: electrical conductivity drifts, about 2% in a run in the main set, up to 10% elsewhere. Not deliberately disturbed.
- What was seen: see answers.

## J. Wavy vortices between cylinders, inner one turning (laboratory)
- Source: D. Coles, J. Fluid Mech. 21, 385-425 (1965), doi:10.1017/S0022112065000241, https://authors.library.caltech.edu/records/rnf9g-yrk45
- Opened: full text.
- Apparatus: precision glass cylinders, diameters 10.00 and 11.44 cm (outer/inner 1.144), length 20.09 cm (27.9 gaps); fluid between; silicone oil, 0.213 cm2/s at 21 C; outer cylinder at rest. Waves run round the ring on a stack of vortices, so a state has two counts, vortices up the axis and waves round.
- Settings: Reynolds number R (gap and inner surface speed) from first vortices to about 14 times that speed.
- Sweep: inner speed raised or lowered "slowly"; rate not given. Starting states were also made by sudden changes of speed or by first turning the outer cylinder. Observations were repeated, 3 or more times each.
- Holds: flows held at constant speed; how long not given.
- Disturbance: none on purpose; the author says noise was not varied.
- What was seen: see answers.

## K. Shear layer between turning discs in a rotating tank (laboratory)
- Source: W.-G. Frueh and A. H. Nielsen, Nonlin. Processes Geophys. 10, 289-302 (2003), https://npg.copernicus.org/articles/10/289/2003/npg-10-289-2003.pdf (reports laboratory data also from Frueh and Read, J. Fluid Mech. 383, 143-171, 1999, doi:10.1017/S0022112098003930, not opened).
- Opened: full text of the 2003 paper, laboratory part; its numerical part not used.
- Apparatus: cylindrical tank, radius 300 mm, depth 100 mm; discs of radius 150 mm in lid and base turn relative to the tank, making a ring-shaped shear layer at 150 mm (a closed ring in the flow, not between two walls). Water (1e-6 m2/s) or water-glycerol (1.66e-6 m2/s). No heating.
- Settings: tank 0-4 rad/s, discs -0.7 to 0.7 rad/s relative.
- K1: Ekman number 1e-4, Rossby number swept once from -0.06 to -0.75, over 8 h (logarithmic) by the caption, about 10 h (linear) by the text; the paper disagrees with itself.
- K2: Ekman number 7.3e-4, Reynolds number -167, -143, -120, -96, each held 12 min, changed over 3 min.
- Further scans both ways at other Ekman numbers; rates not given.
- State as reported: steady, oscillating, and noisy, by setting. Not deliberately disturbed.
- What was seen: see answers.

## L. Heated rotating annulus, shallow, long holds (laboratory)
- Source: C. Rodda, U. Harlander, M. Vincze, "Extreme events in a polar warming scenario - a laboratory perspective", arXiv:2108.11865, https://arxiv.org/abs/2108.11865
- Opened: full text (arXiv); used sections 2-3.
- Apparatus: inner radius 4.5 cm, outer 12 cm, depth 5 cm; free surface; de-ionised water, 1.004e-6 m2/s.
- Settings: rotation 8 rpm throughout (Ta 1.32e8); nine runs at fixed temperature difference 3, 3.1, 3.8, 4.5, 4.8, 5.2, 5.8, 6.3, 7.1 K (thermal Rossby number 0.019-0.046).
- Wait and hold: 2 h of heating before rotation, about 2 h of spin-up, then 7 h recorded (about 3000 rotations), one picture every 3.75 s.
- State as reported: from regular to irregular, by setting. Not deliberately disturbed.
- What was seen: see answers.

## M. Heated rotating annulus over a wavy bottom (laboratory)
- Source: S. H. Risch and P. L. Read, Geophys. Astrophys. Fluid Dyn. (2015), "... baroclinic flow with topography II ...", author's copy https://ora.ox.ac.uk/objects/uuid:67bfdeec-1191-43c1-8c39-8cc7b4fe0b4d . DOI not noted.
- Opened: full text, read in part.
- Apparatus: inner radius 2.5 cm, outer 8.0 cm, depth 14.0 cm; fluid and viscosity not noted; walls held to 0.02 K; rotation steady to 1 in 10^4. The bottom rises and falls three times round the ring, amplitude 1.1 cm (this disturbs the flow, always at the same places).
- Settings: rotation or temperature difference swept slowly up or down. The runs used in answers (Table A1):
  - B1, down: 1.80 rad/s held; temperature difference 14.47 to 1.86 K in 3 h 30 min (Theta 0.556 to 0.072).
  - B3, down: 2.33 rad/s held; 17.90 to 0.265 K in 3 h 30 min (Theta 0.416 to 0.023).
  - B7, down: 6.47 K held; 2.49 to 1.20 rad/s in 4 h (Theta 0.13 to 0.566). B7, up: 6.44 K held; 1.20 to 4.04 rad/s in 6 h (Theta 0.58 to 0.050).
  - D2, Theta held at 0.155: rotation 4.07 to 0.28 rad/s down, 0.61 to 3.91 rad/s up, 17 h each.
  - D3, Theta held near 0.12-0.127: rotation 3.14 to 1.47 rad/s, 4 h 30 min listed.
- State as reported: steady, slowly vacillating, irregular, by setting.
- What was seen: see answers.

## N. Heated rotating annulus, heating varied in a cycle (laboratory) - SECONDARY SOURCE ONLY
- Source: G. Buzyna, R. L. Pfeffer, R. Kung, J. Atmos. Sci. 35, 859-881 (1978), doi:10.1175/1520-0469(1978)035<0859:CVOTIT>2.0.CO;2 ; and the earlier Snyder and Youtz (1969).
- Opened: neither. Full text refused (HTTP 403). Only quotations shown in search results.
- Settings: temperature difference varied up and down in a cycle, at several periods. Dimensions, periods, range: not given in what I saw.
- What was seen: see answers. Do not lean on this case.
