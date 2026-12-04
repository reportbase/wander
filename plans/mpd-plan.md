# MPD: the pool engine against measured shots

4 Dec 2026. Tom: "ok, lets return to the pool engine. whats next", then "proceed" to testing the engine against published
measurements before changing what it is built on. `pool-engine.js` has so far been checked against formulas (the textbook
spin results), against itself scaled (PEX X1) and against other engines (pooltool's Han cushion to 10⁻¹⁵, PTA, MJA), never
against a shot someone measured. This plan does that, with the engine as it stands: **no constant of the engine is changed
for this test**, before or after.

## What was found, and what was read before these predictions

A search (4 Dec) found three open sources with measured numbers (PDFs, not committed; sha256 below):

- **Mathavan, Jackson and Parkin 2014**, "Numerical simulations of the frictional collisions of solid balls on a rough
  surface", *Sports Engineering*, doi:10.1007/s12283-014-0158-y (copy at drdavepoolinfo.com/physics_articles/
  Mathavan_Sports_2014.pdf; sha256 8f8705ef…a154e3). Tables 1 and 2: five snooker shots, the cue ball rolling into an object
  ball at rest (sidespin taken as zero), tracked by an overhead camera at 45 frames a second, 0.25 mm on the table; given
  the cue ball's speed V₀ and the cut angle θ, each ball's speed at the end of its slipping phase and each ball's exit
  angle. Their stated velocity accuracy 0.011 m/s (0.5–1%). Their cut angle equals their measured object-ball exit angle
  in every row, so the object ball's angle is not a measurement independent of the input and is not tested here; the line
  of centres is therefore known only to about the throw (a degree or two).
- **Mathavan, Jackson and Parkin 2009**, "Application of high-speed imaging to determine the dynamics of billiards",
  *Am. J. Phys.* 77(9), 788 (copy at drdavepoolinfo.com/physics_articles/ajp_09_hsv_article.pdf; sha256 bc3dd86c…59). A
  rolling ball sent square into a snooker cushion, 0.28–3.5 m/s: the rebound speed immediately after the impact against
  the incident speed, given as their fit y = −0.0877x² + 1.131x − 0.0953 (m/s), a straight line's slope 0.818 over the
  range, about 0.910 at low speed. The points themselves are only in a figure.
- **Alciatore**, "Throw – Part II: results", *Billiards Digest* Sept 2006, and TP B.3 (Colenso's calibration, six throw
  angles at cuts 30° and 45°). The 2006 data are a plot with speeds named slow, medium, fast and no units; the engine's
  throw is Alciatore's fit (TP A.14) to measured ball–ball friction, so his throw data are not independent of it. Neither is
  tested here.

I read these sources, numbers included, before writing what follows; the engine has not been run on any of these shots.
What keeps the test honest is that the engine's constants are fixed (above) and every bound is written here first.

## The set-up

The engine at its page top (pool balls: R = 0.028575 m, G = 9.81 m/s², the page's units and seconds), a table with no
pockets, the balls far from every rail. A speed in m/s is carried in as an engine speed by its top: v = v_m/s · √(G·R)/√(9.81
· 0.028575). Snooker balls are smaller (26.25 mm) and their cloth and cushions differ; the engine is a pool engine, and the
test asks how far it carries. Its ratios that matter here: ball restitution 0.96, the balls' grip Alciatore's fit, cloth
slide 0.195 of G, Han's cushion e 0.85, μ 0.2, nose at 1.27 R.

- **Shots (Table 1–2).** The cue ball rolling (spin V₀/R, no side) at V₀ toward an object ball at rest, the line of centres
  turned θ from the cue ball's path. Each ball's speed is read at the end of its slip (the first substep it rolls), and the
  cue ball's direction then, as the angle from its incoming path.
- **Cushion.** A ball rolling square into a straight rail at x = 0.28, 0.5, 1, 1.5, 2, 2.5, 3, 3.5 m/s; the rebound speed
  read just after the rail's impulse (before the cloth acts).

## Predictions

- **S1 (object ball's speed).** At the end of its slip, within 5% of the measured on all five shots. (The object ball's speed
  is set mostly by V₀·cos θ and the restitution; snooker balls' e is not the engine's.)
- **S2 (cue ball's speed).** Within 10% of the measured on all five (their own model was within 11%).
- **S3 (cue ball's exit angle).** Within 3° of the measured on all five (the thirty-degree rule for a rolling ball near a
  half-ball hit; measured 28.0°–36.0°).
- **C1 (cushion, the ratio).** The engine's rebound over incident speed is the same at every speed (Han's model is linear in
  the motion; to 10⁻⁶ relative), and lies in [0.80, 0.95].
- **C2 (cushion, against the measured curve).** The engine's rebound within 0.05 m/s·(incident in m/s) of the measured fit,
  that is its ratio within 0.05 of the fit's ratio, at every one of the eight speeds. I expect this to fail at the fast end
  (the fit's ratio falls from 0.95 at 1 m/s to 0.80 at 3.5 m/s, which a linear model cannot follow); written as a bound,
  not as a hope.

Kill: any clause outside its bound. Not tested: the object ball's exit angle (an input, above), the throw data, the cloth's
deceleration and sliding grip (snooker cloth's constants, not a law the engine claims; reported only).

## Runs

(below this line, written after the run)

### Run 1 (`runs/mpd/mpd.mjs`, outputs `runs/mpd/mpd-run1.txt`, `mpd-out.json`), 4 Dec 2026: S1, C1 not killed; S2, S3 killed by shot 1; C2 killed

| Shot | V₀ (m/s) | cut | object ball: measured, engine | cue ball: measured, engine | cue ball's angle: measured, engine |
| --- | --- | --- | --- | --- | --- |
| 1 | 1.539 | 33.83° | 0.836, 0.868 (+3.8%) | 0.816, 0.911 (+11.6%) | 35.96°, 32.96° (−3.00°) |
| 2 | 1.032 | 26.36° | 0.629, 0.613 (−2.5%) | 0.520, 0.505 (−3.0%) | 33.20°, 34.23° (+1.03°) |
| 3 | 1.364 | 40.52° | 0.700, 0.702 (+0.2%) | 0.925, 0.911 (−1.5%) | 30.50°, 30.93° (+0.43°) |
| 4 | 1.731 | 46.5° | 0.787, 0.815 (+3.6%) | 1.275, 1.280 (+0.4%) | 27.97°, 28.07° (+0.10°) |
| 5 | 0.942 | 18.05° | 0.581, 0.589 (+1.3%) | 0.365, 0.364 (−0.2%) | 29.86°, 31.67° (+1.81°) |

- **S1 not killed.** The object ball's speed within 3.8% on all five.
- **S2 killed** by shot 1 (+11.6%); the other four within 3.0%.
- **S3 killed** by shot 1 (−3.0001°, past 3° in the fourth digit); the other four within 1.8°.
- **C1 not killed.** The engine's rebound ratio 0.8113 at every speed (to rounding).
- **C2 killed.** The measured fit's ratio rises from 0.77 at 0.28 m/s (the fit's intercept, −0.095 m/s, pulls its low end down;
  the paper gives the slow slope as about 0.910) to 0.95 at 1 m/s and falls to 0.80 at 3.5 m/s; the engine's flat 0.811 is
  within 0.05 only at 0.28, 3 and 3.5 m/s, 0.137 short at 1 m/s. Its ratio is close to the paper's straight-line mean
  (0.818), which says nothing about the shape.

Post hoc (Claude's reading, not ruled). On shot 1 the engine and the paper's own model agree with each other (cue ball
0.911 and 0.914 m/s, 32.96° and 31.93°) and both miss the measurement by the same way (+11% and +11%, −3° and −4°), as on no
other shot; an unmeasured side spin on the cue ball, which the paper says it could not measure, or a measurement fault,
would do it, and neither is shown. Set beside the paper's model shot by shot, the engine is as close on the four others (its
largest miss 3.0% and 1.8°, theirs 4.8% and 0.75°). The engine's object ball leaves 0.9°–1.3° short of the line of centres
(its throw); the paper took its cut angle from the object ball's direction, so the line of centres was in fact about that
much wider, unknown here. The cushion is the one place the engine is wrong in shape: Han's model with fixed e and μ gives a
rebound in proportion to the incident speed, where a real (snooker) cushion's ratio rises to about 0.95 near 1 m/s and falls
at speed, which the paper reads as the cushion deforming. A pool cushion's own measurements would be the fair test; none
were found open. Nothing in the engine was changed.
