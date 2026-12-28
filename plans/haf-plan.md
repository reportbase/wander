# HAF: Haff's law on the pool engine's own tick

*Plan, predictions and kills written 11 December 2026, before any script (Claude; Tom: "yes, do the Haff run", to Claude's
offer after "the pool engine does seem general purpose": test the engine on a known result of physics, a gas of inelastic
discs cooling as Haff 1983 says). Nothing above the "Runs" line is edited after the run.*

## The question

The pool engine has carried every table game, the Gas, Gravity and Charge labs, and Demolition. That shows it runs; it does
not show its contact keeps physics honest over many contacts. A cooling granular gas is the textbook test: smooth discs,
restitution e, no cloth, no friction, no gravity. Every number lost is lost in contacts, so the gas's temperature tells
whether the engine's contact (`meet`, `respond`: contact read at h + v = 1, the line of centres held as a pair, the moment
of contact found back inside the tick) and its fixed-step tick (`own`, `pairs`, the grid above 40 balls) lose what a
collision law says, no more and no less, over some hundred thousand contacts.

## Known beforehand

- Haff 1983 (J. Fluid Mech. 134, 401): a homogeneous gas of inelastic grains cools as T(t) = T₀/(1 + t/τ)².
- In d dimensions, with molecular chaos, a contact of normal closing speed g_n loses (m/4)(1 − e²)g_n², and the
  per-particle contact rate is Enskog's ω. Worked here for d = 2 (discs of diameter σ = 2R, centres' number density n,
  T = m⟨v²⟩/2 per disc): ω₀ = 2√π σ n g(σ) √(T/m), and dT/dt = −(1 − e²)(ω/2)T, so 1/τ = (1 − e²)ω₀/4, the general
  (1 − e²)ω₀/(2d). Per contact per disc, c: d ln T / dc = −(1 − e²)/2, the general (1 − e²)/d, with no σ, n or g(σ).
- g(σ) for hard discs: Henderson 1975 (Mol. Phys. 30, 971), g = (1 − 7φ/16)/(1 − φ)².
- The velocity distribution's departure from Gaussian, a₂ (van Noije and Ernst 1998, Granular Matter 1, 57): in d = 2 about
  −0.027 at e = 0.9 and −0.019 at e = 0.95; it moves the rate by (1 + 3a₂/16) and the per-contact loss by well under 1%.
- The homogeneous state is unstable to shear and clusters past a box of some tens of mean free paths at e near 0.9
  (Goldhirsch and Zanetti 1993); walls damp it.
- MRB (`plans/mrb-plan.md`, runs 1–2, physics paper §10): 500 smooth spheres in 3D, event-driven, contact at h + v = 1:
  −d ln T per contact per marble (1 − e²)/3 to 0.8% wherever the gas stayed even, the clock drifting near the instability.
  That was MRB's own integrator, not the pool engine's fixed tick; this run asks the same of the engine every game uses.

## Set-up

A copy of `pool-engine.js`'s text, run in a separate context; nothing in `pool-engine.js` is changed. On the copy: a square
table 120 R a side with no pockets (`withTable`-style `setTable({ pockets: 'none' })`); the cloth's drag, grip and spin wear
0; the grip between balls 0 (`muB = 0`, smooth discs); the cushion met at the equator (`RATIO.cushH = 1`, so Han's contact is
square) with restitution 1 and no friction, so the walls take nothing; ball restitution `E_BALL = e`. The page's top
(R = 0.45, a tick 1/240 of the time unit the page counts in seconds, `FRAME/SUB`). N = 443 discs placed at random without
overlap: area fraction φ = 0.0999 of the centres' room (118 R a side), n = 0.15711, g(σ) = 1.18045. Velocities drawn
Gaussian (Marsaglia's polar pairs), 4 units a second each way, the mean taken off. Then ω₀ = 2.3669 a second and the mean
free path 2.12 units (4.7 R; the box about 25 of them); a disc moves about 0.05 R a tick. Four seeds for each e. The engine's
own tick runs: `own(B, h)` then `pairs(B, log)` each tick, contacts counted where `meet` logs one.

τ predicted: e = 0.9, 8.895 s; e = 0.95, 17.33 s. Each run lasts 4τ of its own e.

## Predictions

- **H1 (control, nothing lost).** e = 1, four seeds, 8.895 s each: |T(end)/T₀ − 1| < 1e-9.
- **H2 (Enskog's rate).** In the e = 1 runs, contacts per disc per second (two per logged contact, over N and the time)
  within 5% of ω₀ = 2.3669.
- **H3 (Haff's law per contact, a reproduction).** For e = 0.9 and 0.95, pooled over the seeds, the least-squares slope of
  ln T against contacts per disc c, over the whole run, is −(1 − e²)/2 within 1% (−0.095 and −0.04875).
- **H4 (Haff's law by the clock, a reproduction).** For e = 0.9 and 0.95, pooled, √(T₀/T) at t = τ, 2τ and 4τ is 2, 3 and 5,
  each within 5%.
- **H5 (the exponent).** The slope of ln T against ln(1 + t/τ) over [τ, 4τ], pooled, is −2 within 0.1.

Kill: any of H1–H5 outside its bound. A fault in a check (not in the engine) is corrected with the first output kept as
`run1_first.txt`; the predictions stay as written.

## Runs

### Run 1 (11 December 2026; `runs/haf/haf.mjs`, `runs/haf/run1.txt`)

Each seed took 1 to 6 seconds.

- **H1 holds.** With e = 1, the worst |T(end)/T₀ − 1| over four seeds was 3.6e−15 (4,456 to 4,677 contacts each). The
  contact and the square, frictionless walls lose nothing to rounding.
- **H2 holds.** 2.3067 contacts per disc per second against Enskog's 2.3669 (Henderson's g), −2.54%.
- **H3 killed.** Per contact, pooled: −0.09343 against −0.09500 at e = 0.9 (−1.65%); −0.04812 against −0.04875 at e = 0.95
  (−1.30%). Seed slopes −0.0918 to −0.0948 and −0.0473 to −0.0487.
- **H4 holds.** √(T₀/T) at τ, 2τ, 4τ: 1.973, 2.899, 4.777 (−1.4%, −3.4%, −4.5%) at e = 0.9; 1.961, 2.903, 4.809 (−1.9%,
  −3.2%, −3.8%) at e = 0.95.
- **H5 holds.** −1.935 and −1.950.
- Reading, not a verdict: τ fitted through the origin is 5.1% and 5.0% longer than predicted. That is about the sum of the
  contact rate's −2.5% (H2), the per-contact shortfall (H3) and a₂'s −0.5% on the rate.

What H3's kill says. The plan named a₂'s correction to the per-contact slope ((1 + 3a₂/16)/(1 − a₂/16), MRB's form: 0.9933
at e = 0.9, 0.9954 at e = 0.95) but left it out of H3's number. The plan also set a 1% bound without estimating the noise:
the four seeds' spread puts the pooled slope's standard error at 0.72% and 0.70%. Against the corrected values (−0.09436,
−0.04852), run 1 is 0.99% and 0.82% low, about 1.2 standard errors from each. Both faults are the plan's. The kill stands
as written.

### Run 2: predictions (written 11 December 2026, after run 1, before run 2)

The same set-up, run length and code, on sixteen new seeds per e (101–116), so a pooled slope's standard error is about
0.36%. The bound is chosen after seeing run 1. Run 1 already sits 0.8–1.0% below the corrected value, so this bound is a
hard one, not a safe one.

- **H6 (per contact, a₂ included).** The pooled slope of ln T against c is −(1 − e²)/2 · (1 + 3a₂/16)/(1 − a₂/16), with a₂
  from van Noije and Ernst: −0.09436 at e = 0.9 and −0.04852 at e = 0.95, each within 1%.
- **H7 (a₂ itself).** In 2D a Gaussian has ⟨v⁴⟩ = 2⟨v²⟩², so a₂ = ⟨v⁴⟩/(2⟨v²⟩²) − 1. Read over [2τ, 4τ], averaged over
  the snapshots and the seeds, a₂ is negative and within 0.015 of −0.027 (e = 0.9) and −0.019 (e = 0.95).
- Reading: the share of logged contacts with no moment of contact found inside the tick (an overlap carried over and
  pushed apart), where a contact might be counted that a collision law would not count.

### Run 2 (11 December 2026; `runs/haf/haf2.mjs`, `runs/haf/run2.txt`)

- **H6: holds at e = 0.95 and is killed at e = 0.9.** Pooled over sixteen seeds: −0.04817 against −0.04852 (−0.73%) at
  e = 0.95, and −0.09333 against −0.09436 (−1.09%) at e = 0.9. The standard errors of the seeds' mean slopes are 0.30% and
  0.29%, so both shortfalls are real (2.4 and 3.7 standard errors). Against the plain (1 − e²)/2 they are −1.19% and −1.75%.
- **H7 holds.** a₂ over [2τ, 4τ] was −0.0334 ± 0.0064 at e = 0.9 (theory −0.027) and −0.0133 ± 0.0051 at e = 0.95 (theory
  −0.019). The sign and size are van Noije and Ernst's.
- Reading: of 119,699 and 232,603 contacts logged, none was an overlap carried over. Every contact was found at its own
  moment inside the tick (h + v = 1 exactly), so nothing was counted that a collision law would not count.
- Checked after the run, not part of a verdict (`runs/haf/haf2-read.mjs`, `run2-read.txt`): the slope by thirds of c,
  against the corrected value, was −0.60%, −1.75%, −0.76% at e = 0.9 and −0.30%, −0.79%, −1.27% at e = 0.95. The first third
  is nearest in both, but the thirds are noisy and not monotonic at e = 0.9. That is consistent with velocity correlations
  building up as the gas cools (each contact losing less, as MRB found near the shear instability), but it does not show
  them.

### What HAF shows

The engine's contact keeps physics honest. Elastic, it loses nothing over 18,000 contacts (3.6e−15), and every contact is
met at its exact moment within the fixed tick. Inelastic, the gas cools as Haff's law says. By the clock it is within 5% at
4τ (the exponent −1.94 and −1.95 against −2), the clock running slow by Enskog's contact rate (−2.5%) plus the per-contact
shortfall. Per contact it is within 0.7–1.1% of (1 − e²)/2 with a₂'s correction, and a₂ itself is reproduced. That
reproduces Haff 1983 in two dimensions on the engine every table game uses, a fixed-tick integrator rather than MRB's
event-driven one. A small shortfall per contact (0.7% at e = 0.95, 1.1% at e = 0.9, growing as e falls) remains beyond
molecular chaos with a₂. The cause was not found: correlations between colliding discs are the known candidate and the
reading leans that way without showing it. Run 2's bound was chosen after run 1, so its one pass (e = 0.95) is weak
evidence on its own.

### Run 3: predictions (written 11 December 2026, after run 2, before run 3; Tom: "proceed")

Where does run 2's shortfall at e = 0.9 (−1.09% per contact beyond a₂) come from? Here is the bookkeeping. The walls take
nothing, so −d ln T/dc is exactly (1 − e²)/2 · ⟨g_n²⟩/(4T/m), with ⟨g_n²⟩ taken over contacts. The shortfall is therefore
contacts closing more gently than molecular chaos with a₂ says. Goldhirsch and Zanetti's shear modes are the known cause
that depends on the box: in a larger box, longer and slower-damped flows grow, neighbours move alike, and contacts close
more gently. The same set-up and e = 0.9 at three box sides, with φ held at 0.1 of the centres' room: 60 R (N = 107, 64
seeds), 120 R (N = 443, 16 seeds, seeds 201–216) and 240 R (N = 1,803, 4 seeds), each to 4τ. The total contacts are about
equal, so each pooled slope has a standard error near 0.3%.

- **H8 (box size).** The shortfall d (pooled slope over the corrected −0.09436, minus 1) at 240 R is more negative than at
  60 R by more than 0.6 points. Kill: 0.6 or less.
- **H9 (the flow).** At 4τ, cut the box into cells 20 R a side, and take the share of the discs' kinetic energy carried by
  the cells' mean motions. Compare it with the same share after the velocities are shuffled among the discs (which keeps
  the cells' counts and the speeds and removes any flow). At 240 R the ratio, pooled over seeds, is at least 1.5; at 60 R
  under 1.2.
- Reading: ⟨g_n²⟩ at contacts over 4T, from the closing speeds logged at each contact, set beside the slope's ratio (the
  bookkeeping, to be equal within noise).

### Run 3 (11 December 2026; `runs/haf/haf3.mjs`, `runs/haf/run3.txt`)

| box | N | seeds | contacts | d per contact (beyond a₂) | ⟨g_n²⟩/4T at contacts | flow share, own / shuffled |
| --- | --- | --- | --- | --- | --- | --- |
| 60 R | 107 | 64 | 113,056 | −1.00% ± 0.32 | 0.9840 | 1.065 |
| 120 R | 443 | 16 | 119,594 | −1.74% ± 0.25 | 0.9753 | 1.137 |
| 240 R | 1,803 | 4 | 121,591 | −1.64% ± 0.25 | 0.9784 | 1.330 |

- **H8 holds, barely.** d(60 R) − d(240 R) = 0.65 points against a bound of 0.6, about 1.6 combined standard errors.
- **H9 killed.** The flow ratio at 240 R is 1.33, under 1.5 (60 R 1.065, under 1.2 as predicted).
- Reading: the bookkeeping holds. ⟨g_n²⟩/4T at contacts and the slope over (1 − e²)/2 agree to 0.1% in every box
  (0.9840 and 0.9834, 0.9753 and 0.9760, 0.9784 and 0.9770), so the shortfall is contacts closing more gently.
- Reading: the 120 R box on seeds 201–216 gives −1.74%, against run 2's −1.09% on seeds 101–116, with the same code and
  set-up. That is 1.8 combined standard errors apart, so the seeds' mean slope understates the spread between seed sets
  somewhat. Runs 2 and 3 together put the 120 R box near −1.4%.

What run 3 says. The flow grows with the box, as Goldhirsch and Zanetti's shear modes do, but the shortfall does not
follow it: 120 R and 240 R agree within noise, while 240 R has twice the excess flow. About 1% is present even in the
60 R box, where the flow is near its shuffled baseline. So the box's long flows are not the main cause. What is left is
either the gas's own short-range correlations or the engine's fixed tick.

### Run 4: predictions (written 11 December 2026, after run 3, before run 4)

The tick against the gas. The same set-up, box 120 R and e = 0.9, on 32 new seeds (301–332), once at the engine's four
substeps a frame and once at eight (`SUB = 8`, the tick halved), each seed's start the same in both. If the shortfall is
the gas's, it does not depend on the tick. If the fixed tick makes it (several contacts of one disc met in one tick, each
in turn), halving the tick shrinks it.

- **H10.** d(SUB = 8) − d(SUB = 4), pooled, is within ±0.5 points; and d at both ticks is below 0 by more than two
  standard errors. Kill: either fails.

### Run 4 (11 December 2026; `runs/haf/haf4.mjs`, `runs/haf/run4.txt`)

- **H10 holds.** On 32 seeds: d = −1.70% ± 0.32 at four substeps (238,514 contacts) and −1.38% ± 0.30 at eight (238,829).
  They differ by 0.32 points, inside ±0.5, and both are below zero by more than four standard errors.

What runs 3–4 say. The fixed tick does not make the shortfall: halving it moves d by a third of a point, within noise.
The box's long flows do not make it either (run 3). At e = 0.9 and φ = 0.1 the engine's gas loses about 1.0–1.7% less per
contact than molecular chaos with a₂ allows (runs 2–4 at 120 R: −1.09, −1.74, −1.70, −1.38). Its contacts close that much
more gently (the bookkeeping, run 3). It is the gas's own, met by a contact law that is exact at the moment of contact.
Short-range correlations between colliding discs, beyond Enskog's g(σ), are the candidate. The literature on how far
molecular-dynamics cooling departs from Enskog at this density was not searched, so the size is recorded, not compared.
For the engine, the question HAF asked is answered: it carries Haff's law, its contact exact and its tick not the cause.

### Searched (11 December 2026, after run 4; Tom: "yes, do the search then the equation of state")

The departure from molecular chaos in a cooling gas has been measured before, and the shortfall here is that departure.

- Nakanishi 2003 (Phys. Rev. E 67, 010301(R); arXiv cond-mat/0208477): 2D hard discs, event-driven, N = 250,000, area
  fraction 0.196. Per collision (τ = 2N_coll/N, our c), at e = 0.9 the fitted rate was 0.093 against (1 − e²)/2 = 0.095,
  about 2.1% less loss, from a fit to the early region with no a₂ correction. The cause given is velocity correlations:
  shuffling velocities between pairs restores the stationary form.
- Kawahara and Nakanishi 2004 (J. Phys. Soc. Jpn. 73, 68; arXiv cond-mat/0309130): 3D hard spheres, volume fraction 0.209,
  e = 0.8–0.95, N up to 10⁶. The per-collision decay rate is "slightly but distinctively smaller than that expected from
  the independent collision assumption". The comparison includes a₂ (their eqs. 21–22, the same factor as H6), and the
  deviation is "much larger" than a non-Gaussian distribution allows. They put it to velocity correlations, even early in
  the homogeneous state, growing with density. Their percentage was not read: the full text was reached only in part.

Against the plain (1 − e²)/2, the engine's gas at e = 0.9 and area fraction 0.1 loses per contact 1.75% (run 2), 2.40%
(run 3, 120 R), 2.36% and 2.04% (run 4) less. Nakanishi's 2D value is 2.1% at twice the density. The sign, the size and the
cause agree. That makes HAF's shortfall a reproduction of the known failure of molecular chaos in the homogeneous cooling
state, not a fault of the engine and not a new result. What is not checked: the density dependence. Nakanishi's is one
fit at one density, and the engine's at 0.1 is about as large, where Kawahara and Nakanishi say it grows with density.

*Note, 28 December 2026* (`plans/physics-cold-12.md`): that "the cause" agrees goes past the runs. They have the sign
and the size; no run shuffled the colliding pairs, which is how Nakanishi showed the cause. The contact rate's 2.5%
under Enskog is mostly the walls': in a room 59 diameters wide about 2.2% of the discs' circles of contact lie past a
wall.
