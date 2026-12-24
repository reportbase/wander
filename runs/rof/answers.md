# Rings of fluid: answers

Labels as in inputs.md. Quotations are exact except for line breaks, hyphenation and lost symbols; "read from figure" marks numbers I read off a plot, good to about the width of a symbol. [mine] marks inference, not the paper's.

## A. von Larcher and Egbers 2005, wide gap
Full title: "Experiments on transitions of baroclinic waves in a differentially heated rotating annulus".
- Limits from the ring's shape (Eq. 1, after Hide and Mason 1970): (pi/4)(b+a)/(b-a) <= m <= (3pi/4)(b+a)/(b-a), giving 1.7 to 5.2, so m = 2-5 (p. 1035, Table 1). Seen: up to m = 4.
- First waves at Ta = 6.33e6, m = 2 (Fig. 9). Then a mixed "2/3I" band to about 1.2e7, then 3, then 4.
- Up against down (Fig. 9, read from figure): 3 to 4 going up near Ta 1.2e8; 4 to 3 going down near 7e7. No difference at the first onset or at 2/3I to 3.
- "No hysteresis was found between m=2 and m=3 and only moderate hysteresis was observed between m=3 and m=4" (p. 1036).
- At fixed settings: in the 2/3I band, at Ta = 1.08e7, "a mode competition between m=2 and m=3"; "A breakdown of the wavy flow structure was observed several times, as shown in Fig. 7 at t=+600 s, and was found to be apparently non-periodic which must be subject to further analysis" (p. 1037). "The m=3 mode collapses and is replaced by a IV flow pattern of 2 and 3. The m=3 mode is then recovered and collapses again" (p. 1039).
- Times between collapses: not given as numbers. Distribution: not given.
- Rate comparison: none.
- Authors: "The complex vacillation involving two adjacent zonal wave numbers appears to preclude the possibility of hysteresis" (p. 1039). They mention chance fluctuations as a possible cause, not shown.

## B. Same paper, narrow gap
- Limits from Eq. 1: 6.8 to 20.3, so 7-20. Seen: 5 to 13 (so 5 and 6 lie below the quoted limit [mine]).
- First waves at Ta = 7.44e5.
- Up: 0, 5, 6, 7, 8, 9, 10, 11, 12. Down: 13 or 12, 12, 11, 10, 9, 7, 0. "mmin=5 for increasing Ta and mmin=7 for decreasing Ta. Furthermore, in case of decreasing Taylor numbers, no wavy flow of wave number 8 and 6 was observed" (p. 1037).
- Ranges held (Fig. 10, read from figure, Ta in units of 1e6): m=5 0.74-0.80; 6 0.81-0.91; 7 0.74-0.96; 8 0.96-1.26; 9 0.77-1.52; 10 0.94-1.56; 11 1.29-1.89; 12 1.35-3.6 (end of range); 13 2.3-3.6 (end of range).
  Up changes near 0.74 (0 to 5), 0.80 (5-6), 0.91 (6-7), 0.96 (7-8), 1.26 (8-9), 1.51 (9-10), 1.56 (10-11), 1.89 (11-12). Down changes near 2.3 (13-12), 1.35 (12-11), 1.29 (11-10), 0.94 (10-9), 0.77 (9-7), 0.74 (7-0).
- Counts above Ta about 1.95e6 were found indirectly (Fig. 10).
- "strong hysteresis in the steady wave regime, with up to five different azimuthal wave modes as potential steady and stable solutions" (abstract).
- The down path is not each count's own lower limit: the run "started at the higher wave number and followed therefore only the highest possible wave number" (p. 1038); "Wave numbers 6 and 8 existed probably to lower values of Taylor number than indicated".
- The onset itself did not depend on direction.
- Temperature difference moved with the state: 6.25-6.5 K with m = 5, about 6.17 K with 6, about 6.07 K with 7; about 0.15 K apart between up and down.
- Rate comparison: none. Changes by themselves at fixed settings: none reported.

## C. Vincze and others 2014, laboratory
- Dominant m (Fig. 6a, p. 10, read from figure):
  - slow up: 2 from about 3.2 to 6.2 rpm; 3 from about 7 to 16 rpm; 4 from about 17 rpm.
  - slow down: 4 from 20.9 to about 6.2 rpm; 3 at about 5.2 and 4.2 rpm; 2 at about 3.3 rpm.
  - from rest in 20 s (2011): 2 to about 5 rpm; 3 from about 5.4 to 16 rpm, except 4 at about 8.5 and at about 13 rpm; 4 at 20 rpm.
- "A broad rotation rate regime (ranging from 3.9 rpm < Omega < 17.1 rpm) exhibited different wave numbers in the 'spin-up' and 'spin-down' series, with m = 3 and m = 4 being the dominant modes, respectively" (p. 10).
- Onset near 3 rpm with m = 2, "unaffected by the initial conditions" (p. 10).
- Disturbed by stirring: "in all observed cases, the same wave pattern recovered within ca. 10 minutes of time" (p. 10).
- Held 6-12 h: the patterns "were observed - and remained stable - for extremely long times ranging from 6 to 12 hours after the onset of rotation" (p. 11). No change of m by itself reported.
- Rate: no test of the same up-and-down sweep at two rates. The nearest is the sudden start against slow up: 2 to 3 comes lower (about 5.2 against 6.2-7 rpm [mine, from the figure]), and two of the sudden starts landed on 4 where neighbours landed on 3.
- Authors: "even though the system was initiated 'from scratch' before each run, the flow occasionally converged to the states of the upper (spin-down) branch" and "the hysteretic regime indeed involves two distinct equilibrium states (bifurcation) and does not arise merely due to some slow transient phenomenon" (p. 11).

## D. The same, NUMERICAL
- cylFloit (Fig. 6b, read from figure): up 3 from about 5-6 to 12 rpm, 4 from 13 rpm; down 4 to about 6 rpm, 3 at 5 rpm; from rest, back and forth between 3 and 4 over about 7.5-13 rpm from one setting to the next, 4 above.
- "the cylFloit spin-up series exhibited switches from m = 2 to m = 3 and from m = 3 to m = 4 at lower rotation rates"; "The spin-down series, on the other hand, precisely reproduced the laboratory results" (p. 10).
- Randomly perturbed starts (HiFlow3): a different m came out at two of the points tried (#2 and #3).
- Change by itself at fixed settings: none noted by me.

## E. Vincze, Harlander, von Larcher, Egbers (arXiv:1309.0321)
Full title: "An experimental study of regime transitions in a differentially heated baroclinic annulus with flat and sloping bottom topographies".
- Flat: m = 2 at Ta 4.59e6, m = 3 at 5.78e6. Weak waves and wave-free flow both found over one range, which the authors call multiple equilibria.
- Switching by itself, flat: "two given regular wave modes of different wave numbers (typically m = 2 and m = 3) were alternating, replacing each other on a typical timescale of ~10 revolutions" (section 4.1, p. 5).
- One flat run began at m = 4 and settled to m = 3 after about 500 s.
- Sloping: no steady single waves; mixtures of counts (2,3,5), (3,2,1). At Ta 2.23e7, m = 4 first, giving way to 3 by about 700 s.
- Distribution of times: not given. Rate comparison: none. Up against down of m: not separated out in my reading.

## F. Weeks and others 1997; Tian and others 2001
Full titles: "Transitions Between Blocked and Zonal Flows in a Rotating Annulus with Topography" (1997); "Experimental and numerical studies of an eastward jet over topography" (2001).
- Two states: "zonal" (fast jet, small wave of count 2) at high Rossby number and "blocked" (large wave, strong count 4 in the 1997 paper) at low.
- CAUTION [mine]: this is a switch of pattern under two ridges, not a clean change of m; 2001 has count 2 leading in both.
- Between: "spontaneous transitions occurred between distinct zonal and blocked flows (Fig. 5A) for fixed experimental conditions" (1997, p. 1600). "Multiple stable equilibria were not observed" (1997, Fig. 4 caption).
- Times: "Such transitions occur at irregular intervals and do not appear predictable"; "each flow regime usually persists for at least a few hundred annulus rotations, and sometimes thousands, before it switches to the other regime" (2001, text by Fig. 7). In the plotted record (2001 Fig. 8a, p. 141, read from figure): zonal 0-750, blocked 750-1850, zonal 1850-3230, blocked 3230-4300, zonal 4300 to the end at 6000 rotations. Changing over takes several rotations.
- Distribution: not given.
- On settings: share of time blocked falls as Rossby number rises, drawn as a straight line (1997, Fig. 5B, Ekman number 7.2e-4).
- On disturbance: in the authors' model both states last for ever and "even when the noise was fairly strong, however, no transitions were observed" (2001, p. 152). They suggest what the model leaves out (motion in three dimensions).
- 1997 p. 1601 conjectures "two basins of attraction ... connected by heteroclinic orbits" and says of the heated annulus: "Similar switches between flow regimes - characterized there by distinct wavenumbers - have been observed in the thermally driven annulus, even in the absence of topography", citing Hide and Mason 1975 and Frueh and Read 1997 (not opened).

## G. Williams, Read and Haine, laboratory
- Large waves m = 1, 2, 3.
- Up against down (3 h each): the diagram of flow types is almost the same, apart from a wave-free region at one end. "Sensitivity to direction of approach is a manifestation of intransitivity and is a consequence of hysteresis in the system" (thesis 4.6, p. 95). Settings of changes of m each way: not given; changes of m "are not studied here" (JFM p. 7).
- Same sweep with and without small waves (thesis 4.2, pp. 77-78): both from m = 2; 2 to 3 at 2.7 rad/s with short waves, at 3.4 rad/s without, "suggesting that the short waves play a role in encouraging transitions".
- "the large-scale flow was found to exhibit a reluctance to undergo wavenumber transitions when the flow was devoid of IGWs, but more readily underwent such transitions when IGWs were present" (GRL, para. 16).
- The authors' own doubt: "the observation could be due to the direct impact of the changing fluid properties upon the large-scale, balanced dynamics, rather than to the impact of the short waves" (thesis p. 78). One pair of runs.
- Rate comparison: none. Waiting times: none.

## H. The same group's model with noise, NUMERICAL
- H1 (thesis Fig. 7.2, p. 174; NPG Fig. 4): at the setting near the boundary the share of runs ending at m = 2 falls about linearly as noise rises to about 1.0 s^-2, then stays near 10% up to 2.0; the rest end at m = 1. At 1.7 all 30 ended at m = 1 (thesis Fig. 7.4 caption).
- H2: an established m = 2 stayed until noise reached 1.1 s^-2 (about 0.3 mm at the interface), then went to m = 1 in about 100 s; it did not go back when the noise went to zero. Never seen without noise.
- H3: "100% equilibration to the given wavenumber, irrespective of noise amplitude up to 2.0 s^-2" (thesis p. 174).
- Authors: small waves matter in "finite width strips adjacent to transition curves" (thesis p. 174); they draw two wells and speak of stochastic resonance.
- Distribution of waiting times: not given (one crossing under a slow ramp).

## I. Daya, Deyirmenjian and Morris
Full title of the main one: "Sequential bifurcations in sheared annular electroconvection".
- Counts 6, 7, 8 (radius ratio 0.56, P = 76). From Fig. 4 of nlin/0111007 (p. 4), read from figure:
  - Re 0.124: 8 only.
  - Re 0.142: starts at 7; 7 to 8 going up at eps about 0.26; 8 to 7 going down at about -0.05.
  - Re 0.160: 7 to 8 up at about 0.48; 8 to 7 down at about -0.03.
  - Re 0.214: starts at 6; 6 to 7 up at about 0.07; going down 7 goes straight to no flow, near -0.12.
  - Re 0.231: 6 to 7 up at about 0.11; 7 to 6 down at about -0.09; flow ends near -0.16.
  - Re 0.249: 6 to 7 up at about 0.16; 7 to 6 down at about -0.09; flow ends near -0.18.
- Radius ratio 0.47, P = 15.3, Re 0.94: change of m up at about 0.22, down at about 0.12; flow ends near -0.1.
- "as many as three possible distinct states, one being conduction" (p. 4). "The number of traveling vortices observed depends hysteretically on" the voltage and the shear (patt-sol/9710005, abstract).
- Rate comparison: none. Changes by themselves at fixed settings: none reported.
- Limits: "Mode transitions m -> m +/- n with n > 1 are unlikely except at large" radius ratio (ref. 13).

## J. Coles 1965
Full title: "Transition in circular Couette flow". A state is written vortices/waves.
- Waves 3 to 7 round the ring (some states with 8 thought likely but not found, p. 410).
- 74 changes found (p. 405), "the critical Reynolds number being repeatable in most cases within 2 or 3 %".
- With 22 vortices throughout (Table 1, pp. 406-407, and Fig. 7, p. 404):
  - speed rising: 4 to 5 waves at R = 201; 5 to 6 at 407; 6 to 5 at 759; 5 to 4 at 969.
  - speed falling: 4 to 5 at 679; 5 to 6 at 482; 5 to 4 at 170; 6 to 4 at 163.
  - So loops at 679-969 (4 or 5), 482-759 (5 or 6), and at the low end 163/170 to 201 and 407.
- "the flow pattern was observed to change abruptly, discontinuously, and irreversibly from one state to another at certain well defined and repeatable critical speeds" (p. 404).
- How many steady at one setting: "sometimes 20 or more in number, among which the one actually observed is determined by the whole previous history of the experiment" (p. 409; both counts together). Table 1 lists the number state by state; it falls to 8 above R = 1609.
- Held: "The solid points denote states which are definitely stable, in the sense that the flow is permanent as long as the speed is held constant"; the others "can be observed, if at all, only momentarily" (pp. 409-410).
- Rate: no slow sweep at two rates. A fast change does differ: "By changing the speed of the inner cylinder sufficiently rapidly, the state can be made to jump to right or left across the gap between R = 407 and R = 482 in the curve for five waves" (p. 408 footnote), that is, 5 waves carried over a range where a slow sweep would turn them to 6 [mine].
- Disturbance: "No attempt has been made so far to modify or control the form of these hysteresis loops, e.g. by changing the noise level in the environment" (p. 405).
- Chance: a skilled operator can "usually - but not always - produce on demand a specified flow at a specified permissible speed" (p. 416). Authors suggest treating the outcome by probabilities.

## K. Frueh and Nielsen 2003
Full title: "Time-dependence in a barotropically unstable shear layer".
- K1, rising strength, one sweep (Fig. 4 caption, p. 294), -Rossby number (-Reynolds number) at each change: 0 to 7 at 0.071 (38); 7 to 6 at 0.088 (47); 6 to 5 at 0.115 (62); 5 to 4 at 0.177 (95); 4 to an oscillating 3 at 0.292 (157); a turbulent band 0.312-0.34 (168-183); oscillating 3 again to 0.44 (236); then two unequal vortices.
- "The location of the transitions between different vortex numbers depended on the direction of the change of the experimental conditions. This hysteresis resulted in the coexistence of up to three possible vortex states for any given pair of parameter values. Which of the possible states was observed depended on the initial conditions but, once the flow had reached one of the states, it remained in that state for the duration of the experiment" (pp. 294-295). Values on the way down: not given.
- "All vortex flows with four or more vortices were steady" (p. 295).
- "all other vortex flows showed the tendency to become noisy near mode transitions which may indicate that the basin of attraction of the respective attractor is becoming increasingly 'shallow' as the system approaches the limits of its stable extent" (p. 295).
- K2: two vortices throughout, with counts 1 and 2 rising and falling in turn (Fig. 6, p. 296), no change of count reported in the steps.
- Rate comparison: none.

## L. Rodda, Harlander and Vincze
- Main counts (Table 1, p. 4): 3 K irregular; 3.1 and 3.8 K irregular to 3; 4.5 to 6.3 K "4-3"; 7.1 K "5-4".
- "Run C9 ... has a regular flow regime with a regularly shaped baroclinic wave m = 5. All the other experiments, with smaller Delta T, exhibit more irregular patterns with wavenumbers m <= 4, which spontaneously transition to other m over time" (p. 5). (The table's "5-4" for C9 sits oddly with this [mine].)
- 4.5 K: "for most of the time in a state with m = 3 showing sporadic transitions to m = 4" (p. 5). In Fig. 4a (p. 6, read from figure, axis "Time" with no unit, probably rotations [mine]): 4 at the start to about 100; 3 mainly to about 1200; 4 about 1250-1400; mixed to about 1750; 3 about 1750-2600; mixed, with 4 about 2850-3000; then 3 and mixed to 3350.
- 3 K: no leading count, "a broad spectrum of excited wavenumbers".
- Same setting, two counts pictured: 3 and 4 at 5.2 K (Fig. 3b, c).
- Waiting times and distribution: not given. Dependence: more irregular as temperature difference falls. Rate: no sweep.

## M. Risch and Read 2015
Full title: "A laboratory study of global-scale wave interactions in baroclinic flow with topography II: vacillations and low-frequency variability".
- Counts 3 (standing on the bottom's three waves), 3 drifting, 4 drifting; 2 and 4 in the slow regime near the wave-free side.
- "Hysteresis was observed in association with a number of the flow transitions ... and made it difficult to define boundaries of some flow regimes precisely" (section 3.2). Vacillation between standing and drifting 3 was found down to Theta 0.155 when approached from another direction (B7 down, D2 down); B7 up and D2 up kept a steady standing 3 over the whole range.
- D3: a steady 4 "clearly dominates throughout almost the entire scan" (first 3 h measured), changing to a standing 3 at the end; made to test whether the band of 4 was only an effect of a "(relatively fast) decrease in the forcing parameter". It was taken to be a real regime.
- Not irregular switching: it "does not simply involve intermittent irregular switching between a stationary wave-3 and a drifting wave-3 ... there was an underlying temporal periodicity" (section on discussion, p. 23). Periods 30-60 rotations near one boundary, about 100-180 near the other (abstract); "no two vacillation cycles are the same".
- Warning in the paper: continuous sweeping "can lead in some cases to behavior that is induced directly by the parameter variations" (section 2).
- Settings of each change of m both ways: in their Paper I, not opened.

## N. Buzyna, Pfeffer and Kung 1978 - SECONDARY ONLY
Full title: "Cyclic variation of the imposed temperature contrast in a thermally driven rotating annulus of fluid" (from the bibliographic record).
- Search-result quotations, not checked against the paper: "changes from one state to another sporadically and cannot be predicted solely as a function of season"; of Snyder and Youtz 1969: changes between 2 and 3 "tended to take place near the mean value of the imposed temperature contrast in the slow-cycling limit", with "weak hysteresis properties".
- Settings of change at each period: not seen. This is the only true test of several rates I found, and I could not read it.

## Across the cases (what the material does not hold)
- No case opened gives a distribution of times between changes of m.
- No case opened sweeps the same path up and down at two or more rates.
- Deliberate disturbance: C (stirring), D and H (numerical). G compares small waves present and absent.
