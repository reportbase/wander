# BWL: Born's weight and the loop, on published Berry phases

7 December 2026. Tom: "1 2 3", to Claude's three offers after "what did you learn that needs more attention"; this is
the second: "A test plan for item 2 on the Berry-phase data." A plan only: nothing run, and no number read from the
figures named below.

## The reading under test (Claude's, not ruled)

Item 2 of that answer: a measurement's two outcomes carry both other plays' signs at once. A qubit with Bloch vector r,
measured along n, passes with P(n) = (1 + r·n)/2.
- P(n) + P(−n) = 1, as a read's two halves add to all there is.
- P(n) − P(−n) = r·n, as a pull's opposite facings subtract to its part along the facing (FCL run 6, S1).
- Three analysers, six outcomes, fix the state, as six facings fix a pull (S5); unpolarized light, r = 0, every
  analyser passing half, is S2's shell, every facing equal to its opposite.

These are Born's rule written out: identities, a reading, not testable as such.

What can meet data is the DHV's side. A loop of field directions, held whole, leaves a spin ½ a phase. Per full turn it
is the share of the sphere the loop's cap encloses (Archimedes), which is the share of an even spread of states inside
it (PFL, P3). Round a cone that share is v² = s²/(1 + s²), s the half-slope of the tilt: Born's block weight at the
tilt, and the faced share of PFL. In the experiments the tilt is a ratio the experimenters set, t = Ω/Δ (the drive's
Rabi frequency over its detuning), unitless and so geometric (R231); then h = 1/√(1 + t²) and v² = (1 − h)/2. So one
number is met twice: as a click share at one slope, the SHV's, and as the loop's leftover, the DHV's.

## Known beforehand

- **HOL run 2** (9 Nov): Leek et al. 2007's qubit, 192 points read from its figure; the phase is twice the cone's solid
  angle, slope 1.013 ± 0.003 with the paper's own scatter (reported), nothing killed by the plan's tick errors. One
  experiment counted. Tomita and Chiao 1986 and Bitter and Dubbers 1987: abstracts only.
- **Berry 1984**: round a loop enclosing the solid angle Θ an eigenstate's phase is ±Θ/2; round a cone Θ = 2π(1 − h)
  = 4π·v². So each state's phase per loop is a full turn times v², and the two states' relative phase a full turn times
  2v². The physics is established, and HOL found it at 1%. What is new here is only the reading (the phase per turn as
  the block weight, the share) and two more experiments.
- **PFL** (7 Dec): an even spread of complex qubit states has the share v² within half-slope s; the Bloch height is
  h² − v² in the state's own s.

## Sources (found 7 Dec; text read, no number read)

- **Zhang, Nusran, Slezak and Dutt 2014** (an NV centre in diamond; arXiv:1410.2791v2, source sha256
  `5025b6cf083965c816793e8e1b9e84422775ea33c4b58098cd3006fb020da0d9`). The effective field is (Ω cos Φ, Ω sin Φ, Δ). The
  phase is read by spin-echo interferometry and state tomography as ⟨S_x⟩ = A·cos(2πN(1 − h)) and
  ⟨S_y⟩ = −A·sin(2πN(1 − h)), with h = Δ/√(Ω² + Δ²). Fig. 3(a) has them against Ω at Δ = 10 MHz; Fig. 3(c)'s lines
  have slope ±2, ±3 in Θ, for N = 2, 3 circuits. The text says the raw points deviate systematically from the nominal
  prediction. Fig. 3(c) absorbs that in one fitted parameter, Ω_eff, which the authors put down to the path's
  distortion in Berry-phase runs, not to calibration. Fig. 4(b) has N scans at a fixed solid angle near 0.8 rad with
  different detunings.
- **Berger, Pechal, Abdumalikov, Eichler, Steffen, Fedorov, Wallraff and Filipp 2013** (a transmon; arXiv:1302.3305v2,
  source sha256 `af14766b7e867782bdb28be49988345a070cbfbceab12925cb7f21d6bdf54722`). The phase is read by a Ramsey
  sequence with a spin echo (Leek's scheme) and state tomography, at Δ = −50 MHz, the solid angle set by the drive
  amplitude. Fig. 2(a) has histograms of Berry phases over 600 noise realizations at A = π/16, 3π/16, 8π/16 and 15π/16.
  For radial noise the mean equals the noiseless phase (the paper's own account). The text read does not fix which
  multiple of A the plotted phase is.
- **Wood et al. 2020** (an NV centre; arXiv:2005.05619v1, source sha256
  `adad09adfbae3e37b086836f6e3ec1f2f22883fba1369811dc9fb19a1c6a66f0`): Aharonov–Anandan phases with a dynamic phase
  alongside, frame-dependent by the paper's own account. Set aside, not counted.
- **Leek et al. 2007**: HOL's points, re-read in v² as an identity check; reported, not counted again.

The sources are not committed; their hashes are recorded so a run reads the same files.

## Rules fixed before any number is read

- **Counted points.** A point counts if the paper calls its run adiabatic (Zhang: the ramp "chosen to best maintain
  adiabaticity"; Berger: 1/τ and the noise bandwidth small against B). For Berger only the radial-noise means count.
- **The tilt** is the nominal drive the paper states (Ω/Δ), with no fitted parameter. Zhang's Ω_eff results are
  reported, not counted.
- **The phase** is read from the pair (⟨S_x⟩, ⟨S_y⟩), two differences of opposite outcomes: as the slope ⟨S_y⟩/⟨S_x⟩
  with its count of quarter turns (QSL's way), unwrapped by continuity in Ω.
- **Errors.** The figure's own error bars where drawn. Otherwise half the smallest tick, HOL's rule (which gave errors
  ten times the scatter there), kept so the runs compare; the paper's own scatter reported beside it.
- **Berger's multiple** of A is fixed from the figure's own theory marks or axis before the means are compared, as HOL
  settled Leek's text against its caption by the red lines. If it cannot be fixed, Berger is reported, not counted.
- **Reading the figures.** As HOL run 2: the raster's own ticks, markers found by template matching, an overlay checked
  by eye, label areas dropped; the files and their hashes recorded.

## Predictions

- **B1 (each counted experiment).** The phase per run against its predicted multiple of a full turn times v²: for
  Zhang, φ = 2πN·2v² (N circuits, the relative phase). A straight-line fit has slope 1 and intercept 0, each within 3
  combined standard errors. Killed if either fails on an experiment with three counted points or more.
- **B2 (all together).** χ² of (φ − predicted)/σ over every counted point, p > 0.001. Killed if not.
- **B3 (no amount).** Zhang's Fig. 4(b): at a fixed solid angle, a change of detuning, an amount, does not move the
  phase per circuit beyond 3 errors. Killed if it does.
- **B4 (the one number met twice).** Where a counted paper reports the population, measured along the cone's axis, of
  the state carried on the cone, it equals v² within its errors. Untested, said plainly, if no paper reports it; none of
  the texts read says it does.
- **Untested**, said plainly, if no experiment with three counted points can be read.

Said beforehand: Zhang's own text reports a systematic deviation from the nominal prediction. B1 may be killed on Zhang
for that reason; a kill would be recorded as killed, beside the authors' account of it.

**Bridges named.** The tilt Ω/Δ is a ratio of two frequencies the experimenters set: unitless, geometric. No amount
enters the comparison. The dynamical phase, energy times time, an amount, is cancelled by each experiment's echo.

What a pass would show: on more experiments than one, the loop's leftover per full turn is the block weight at the
tilt, the number a click share at that slope gives, so a measurement's DHV side (a loop held whole) and its SHV side
(one slope) meet at one number, PFL's faced share. It would not test the two outcomes' sum and difference, which are
identities. A kill on B1 or B2 would say the share does not hold on that experiment as read, and would be weighed
against the authors' account before any reading is drawn.

## Runs

(below, as they come out; nothing above this line edited after a run)

### Run 1 (7 December 2026; Tom: "run bwl"; `runs/bwl/bwl.py`, output `runs/bwl/bwl-run1.txt`)

**Set-up, written after the figures were opened and before any number was read or compared.**
- **Zhang's figures are vector drawings** (Mathematica's PDF): in `Fig3.pdf` (sha256
  `e091820b62dc9c33e00959f1191d4cdf0e8caaedcb4ef601f65f96b966a1d125`) and `Fig4-V3.pdf` (sha256
  `7e1670b020ec1d02aeb2fea93127a982972ab2544672aada8de571faf2f008d1`) each marker is a glyph, each error bar and tick a
  line segment, each tick label text. The points are read from those coordinates (`pdfplumber` 0.11.10): an error bar's
  midpoint is the point and its half-length the error, the x axis from its own major ticks and their labels (0 to 12.5
  MHz), the zero from the drawn axis line. There is no raster, so HOL's template matching does not arise; the figure's
  own error bars are used, as the error rule puts first. The ratio ⟨S_y⟩/⟨S_x⟩ needs no y scale, only the zero. One
  ⟨S_x⟩ bar (N = 2, the second point) runs past the frame's top and has lost its top cap; its full length is in the file,
  and each bar is checked against its marker glyph.
- **Counted:** Fig. 3(a), the N = 2 and N = 3 Ω scans at Δ = 10 MHz, 50 values of Ω each with ⟨S_x⟩ and ⟨S_y⟩. The main
  text verifies the adiabaticity parameter ≪ 0.1 for its evolution times, and the SI says "well within the adiabatic
  regime" (T ≥ 800 ns, T_a ≥ 350 ns). The dashed lines, the authors' prediction from the stated parameters, are read
  the same way as a check on the axes, not counted. Fig. 3(c), plotted against the solid angle corrected by Ω_eff,
  and the red Ω_eff fits are reported, not counted.
- **B3 untested.** Fig. 4(b) holds one N scan (one ⟨S_x⟩ and one ⟨S_y⟩ series, 100 points each) at one detuning
  (Δ = 10 MHz by the SI's Fig. S7); no second detuning is drawn. The SI adds that its x and y channels were taken on
  different days; no phase is read from it.
- **Berger reported, not counted.** Fig. 2(a) is a raster (`fig2.pdf`, sha256
  `1af6fe4979c5b7551752c716b8dfdd447eebcf5c77036dc0b9cc57e7b440b136`, holds one 1000 × 1488 PNG, sha256
  `98a32a8620195f41e6c858bca64d3af0e62e03871d8b8d4af1f13c0ccf477f99`) with Gaussian fits to the four radial-noise
  histograms and no mark of a predicted phase. The text says the noiseless phase "itself (not shown)" agrees with "the
  prediction for a transmon-type qubit" (Berger et al. 2012), which is not the two-level one. The axis (0, π, 2π) does
  not fix the multiple of A, so by the plan's rule Berger is reported, not counted; its four means are read from the
  raster as illustration.
- **B4 untested.** Neither paper reports the population of the carried state along the cone's axis.
- So one experiment is counted, and B1 and B2 are tried on its 100 points.

**How it was read.** From the vectors, as above. The x axes from their six labelled major ticks (19.1963 and 19.1332 pt
per MHz, largest residual 9 × 10⁻⁴ MHz); every bar's centre within 0.22 pt of its marker glyph once the glyph's own
offset (0.58 pt) is taken out; the one lost cap as noted. The check on the axes: the authors' dashed lines, read the
same way, are the prediction at the stated Δ to within 0.03 (N = 2) and 0.07 (N = 3) of their amplitude, and the
detuning that fits them best is 10.04 and 10.09 MHz, within 1% of the stated 10. The points were drawn back over a
render of the figure and checked by eye. Ω runs from 0.25 to 12.5 MHz, so the tilt t from 0.025 to 1.25, v² from
0.0002 to 0.19 and the predicted phase from 0 to 7.1 rad; the bars give 0.04 to 0.09 rad a point.

**Counted, by the figure's own error bars.** 100 points, 50 for each N.
- **B1, killed.** One line through all 100, measured phase against predicted: slope 1.2043 ± 0.0030, 68.5 errors from
  1; intercept +0.083 ± 0.009 rad, 9.0 errors from 0; the line's own χ² 1442 on 98. Each N alone: slope 1.207 ± 0.005
  (N = 2) and 1.197 ± 0.004 (N = 3).
- **B2, killed.** χ² 16,148 on 100, p = 0 to the double's precision.
- **B3 and B4 untested**, as the set-up says.
- **Not the reading's error.** Where the prediction passes 1 rad (71 points) the measured phase is 1.14 to 1.53 times
  it, median 1.26. The x axes fit their ticks to 0.001 MHz, and a 1% change of the detuning, all the dashes allow, moves
  v² by 1–2%. With the errors widened by the line's own scatter (√(χ²/dof) = 3.84; reported, not counted) the slope is
  still 17.9 errors from 1 and the intercept 2.3.

**Reported, not counted.**
- **One scale on Ω.** Fitted to the measured phases, Ω_eff/Ω = 1.192 (N = 2) and 1.194 (N = 3), leaving χ² 159 and
  392 on 49. The authors' red fits, read back, are the prediction with Ω scaled by 1.219 and 1.245 and constants of
  −0.09 and −0.16 rad, to a largest residual of 0.05 and 0.20 rad.
- **Fig. 3(c),** the paper's own comparison, against the solid angle corrected by Ω_eff: through the origin, slopes
  +2.947, +1.938, −2.010 and −3.060 for N = +3, +2, −2 and −3 (glyph centres; the drawn lines ±2, ±3), and N = 0 at
  −0.021π. With the tilt fitted the share holds to within 3%; that is the reading assumed and the tilt solved for, not
  a test.
- **Berger et al. 2013**, the four radial-noise means read from the raster: 0.61, 1.43, 3.54 and 6.29 rad at A = π/16,
  3π/16, 8π/16 and 15π/16; a line through them is 0.225 rad + 2.07·A, against the two-level echo's 2A. The paper
  compares its noiseless phase with a transmon-type prediction (Berger et al. 2012), not computed here, and states a
  discrepancy of 0.20 rad across all solid angles for the data of its Fig. 2(e, f).
- **Leek et al. 2007**, HOL run 2's 192 points re-read in v²: slope 1.0133 ± 0.0026, intercept +0.038 ± 0.010, HOL's
  own numbers, as an identity must give.

**The authors' account** (their text; not checked here). The prediction "differs from the measured values in a
systematic fashion that is at first puzzling"; the most significant deviation is "caused by single channel
nonlinearities in our microwave circuitry, which distorts the experimental field path from the ideal geometric circuit"
and changes the effective solid angle. "We verified that the deviations are not due to simple calibration errors in our
Rabi frequency"; their simulations, "taking into account experimentally measured errors, and no other free parameters,
show good agreement with the data and similar systematic deviation from the theory". The effective Rabi frequency "is
not due to a calibration error in our microwave amplitude, but appears only in Berry phase experiments due to the
distortion of the ideal Berry circuit". The SI calibrates the nonlinearity as an output a·i + b·i³ of the input i, with
a = 1.17 and b = −0.17; this run did not simulate it. They add that "a similar deviation from theory can be seen" in
Leek et al.'s data, "although it was not explicitly identified as due to these imperfections in that work".

**What run 1 says.** At the tilt the experimenters state, the loop's leftover on Zhang et al.'s NV centre is not a full
turn times 2Nv²: it runs a fifth above it, far outside the figure's own bars, and B1 and B2 are killed. That this might
happen, and why, was said beforehand; the kill stands as a kill. By the authors' account the stated tilt is not the loop
the spin went round: the circuitry bent the field's path, so its cap was not the stated one, a simulation of the
measured faults with no free parameter gives the same deviation, and one fitted Ω_eff, 1.19 to 1.25 times the stated Ω
as read here, brings the data onto the prediction. A fitted tilt is no test of the reading (the share is assumed and the
tilt solved for). So the run cannot say whether the share holds on this experiment. It says that the phase is not the
share at the tilt as stated, a ratio of two frequencies set at the source; with the authors' account, that the stated
tilt is not what the spin was carried round; and that a test needs a loop whose tilt is known apart from the phase. Leek
et al. (HOL run 2) stay the one experiment where it holds at the stated geometry, to about 1%; Zhang et al. say a
similar deviation can be seen there, and HOL's read finds one of about 1%, in the same direction (slope 1.013 ± 0.003
with the paper's own scatter). Berger et al. were not counted, B3 found one detuning, and B4, the one number met twice
as a click share, is in neither paper: that the loop's leftover and the click share are one number is untested on data.
What was killed is the plan's prediction at the tilt as stated; by the authors' account, not checked here, Berry's phase
on the bent path agrees with their data.

### Run 2 plan: a loop measured apart from its phase (7 December 2026; written before any figure of run 2 was opened)

**Why.** Tom, quoting run 1's last line: "A real test of the reading needs an experiment whose loop is known
independently of the phase it produces." Run 1 killed B1 and B2 at the tilt as stated, and the authors' account put the
fault in the loop: the field did not go round the stated cone. A phase set against a stated tilt cannot tell a wrong
loop from a wrong reading. The loop has to be known apart from the phase: set by geometry (a fibre's pitch, a crystal's
axes turned by a motor) or measured along the way by a means other than the phase.

**Sources (found 7 Dec; text read, no figure opened).**
- **Zhang, Wang, Xiang, Yao, Wu and Yin 2017** (a superconducting phase qubit; *Physical Review A* 95, 042345;
  arXiv:1704.00894v1, source sha256 `6b6a92512ae0b8c86fc080f047eb23b2b5c811f04e39dc46b260c0c806db2913`). A cone of
  designed tilt tan θ₀ = Ω₀/Δ₀ is run in 20 to 60 ns with a counter-diabatic field added (the "shortcut to
  adiabaticity", STA), which holds the state on the reference field's path without the slow run adiabaticity needs. The
  phase is read after a spin echo by state tomography: γ = ∓2S with S = 2π(1 − cos θ₀), so |γ| is a full turn times 4v²
  for the echo's two loops. Fig. 1(c) has ⟨x⟩ and ⟨y⟩ of the final state against S at T_rot = 30 ns (C₊₋); Fig. 1(e) the
  phase the authors extract, with C₋₊ beside it. Fig. 2 has the loop itself: the state carried on the cone, tomographed
  every 0.5 ns through one C₊ turn of 30 ns at θ₀ = π/6 and π/4, its radius, polar angle and azimuth against time in (b)
  to (d). So the loop is measured apart from the phase, on the same drive, in a run of its own without the first π/2
  pulse. The text gives its own numbers: γ = ∓kS with k = 2.04 ± 0.02 (C₊₋) and 2.06 ± 0.02 (C₋₊), and solid angles
  integrated from the measured paths of 0.788 and 1.72, "roughly close" to the designed values.
- **Set aside.** Jin et al. 2024 (a levitated nanodiamond spun at up to 20 MHz; arXiv:2309.05821v2, sha256
  `5088993a827782c83f212a2852ef9d3387729527500ef8b1588af20794df2605`): the tilt between the NV axis and the rotation
  axis is worked out from the same spectra that carry the shift, and drifts as the speed rises; the shift is the
  spinning frame's, ∓ω_r cos θ by the paper's account. Wood et al. 2020 (a single NV in a diamond spun at 200,000 rpm;
  arXiv:1908.08682v1, sha256 `afb5fe7ef74702508413d26be5e873542783f0870bb6f7e281e82efcbdd899b4`): the phase measured is
  the drive's own in the spinning frame, over an open 120° of turn, not a closed loop's leftover. Tomita and Chiao 1986
  (a coiled fibre, its cone set by the pitch over the length per turn, a ruler's ratio): still not reached as numbers
  (HOL run 2); a 2026 catalogue review (arXiv:2602.00655, sha256
  `4da1caf2e087f2db0ae981d2150450b7e295955f119a3045253efabeedd9e521`) cites it without its figure.

**Rules fixed before any figure is opened.**
- **The loop as measured.** From Fig. 2(c), the measured Bloch vector's polar angle through the C₊ turn (the writer's
  form; only its cosine, the height h, enters). The share of its cap is v²_m, the mean over the turn's points of
  (1 − h)/2: the turn is even in time, so this is the paper's own S_m = ∮(1 − h) dφ over 4π. The direction is counted,
  not the raw population: the radius, which decay shrinks (Fig. 2(b)), is left out, and (1 − r·h)/2 is reported, not
  counted. The φ-weighted mean, with φ from Fig. 2(d), is reported. Error: the standard error of the mean over the
  turn's points, or the figure's bars combined where drawn, whichever is larger.
- **The phase.** From the pair (⟨x⟩, ⟨y⟩) of Fig. 1(c), as in run 1: the slope with its quarter turns, unwrapped by
  continuity in S from S = 0. Fig. 1(e)'s plotted phase is read as a check, and C₋₊ from it reported. At θ₀ = π/6 and
  π/4 the phase is the point drawn at that S, or the straight line between its two neighbours if none is drawn within
  half a step, its error the larger of theirs. Errors as run 1: the figure's bars where drawn, else half the smallest
  tick; the scatter about the paper's own line reported beside.
- **Counted points.** The STA runs at T_rot = 30 ns. The counter-diabatic field is the paper's means of holding the
  state on the loop, and Fig. 2 is its check. No fitted parameter enters: the paper's r = 0.72 scales the pair's
  amplitude, and the slope of the pair does not use it.
- **Reading the figures.** As run 1 where the files are vector drawings (markers, bars, ticks and labels as drawn);
  otherwise HOL run 2's raster method (the figure's own ticks, markers by template matching, an overlay checked by eye).
  The files and their hashes recorded.

**Predictions.**
- **B5 (the loop measured; the one number met twice).** At θ₀ = π/6 and π/4, the phase per state per turn over a full
  turn, |γ|/8π, equals v²_m from the measured loop within 3 combined standard errors. Killed if either fails. Both sides
  are measured and no stated tilt enters. It is B4 met in full: v²_m is the carried state's click share along the cone's
  axis, so the loop's leftover and the click share are set against each other.
- **B4 (as written, against the design).** v²_m equals the designed v²(θ₀) within 3 errors, at each loop. A kill says
  the loop as run is not the loop as designed, not that the reading fails.
- **B1 and B2 again, on this experiment** (the designed tilt, run 1's rules). The phase from the pairs against a full
  turn times 4v²(θ₀): slope 1 and intercept 0 within 3 combined standard errors; χ² of (φ − predicted)/σ, p > 0.001.

Said beforehand: the text's own numbers put the measured loops' solid angles about 6.5% under the designed (0.788
against 0.842, 1.72 against 1.840) and the phase's slope 2% over it. If both hold as read, B5's two sides are about 9%
apart and the errors decide. Decay during the 30 ns turn (T₁ = 270 ns, and T₂ = 450 ns with an echo) acts on the
measured direction as well as on the radius; a kill on B5 would be weighed against that before any reading is drawn.

**Bridges named.** v²_m comes from the measured direction, a ratio of the state's own components, and the phase from the
slope of the pair: no amount enters the comparison. Decay is an amount, a rate times a time, and it is the one named way
an amount can reach the measured direction.

What a pass on B5 would show: on one experiment, the phase a loop leaves per turn is the click share of the state it
carries, both measured and the loop known apart from the phase, so one number is met twice. A kill would say they part
on this experiment as read, and would be weighed against the decay's reach into the measured direction.

### Run 2 (7 December 2026; `runs/bwl/bwl2.py`, output `runs/bwl/bwl-run2.txt`)

**Set-up, written after the figures were opened and before any number was read or compared.**
- **Both figures are vector drawings** (Adobe Illustrator 16 EPS, in the arXiv source): `fig1.eps` (sha256
  `790e8487bc22dae0b962d00b1fc5555f31660ad006ed38074fe3c06872f79990`) and `fig2.eps` (sha256
  `cb05b1e9dbaad33ba2f0e6b5782caf78a3a1ab0ffdaba55427b6609beabd4686`), turned into PDF by Ghostscript 10.02.1 (pdfwrite,
  the EPS's own crop) and read with `pdfplumber` 0.11.10. In Fig. 1 each marker is a stroked circle 7.1 pt across (36
  red ⟨X⟩ and 36 blue ⟨Y⟩ in (c), 60 black in (e)) and each tick a line segment, every tick one length; the labels of
  (c)'s two axes and of (e)'s solid angle are drawn as outlines, (e)'s phase labels (2π, 0, −2π) are text. In Fig. 2
  every mark is a filled outline (the strokes were outlined): each marker a ring, every ring's box the full marker of
  its panel, 61 dark grey (θ₀ = π/6) and 61 blue (θ₀ = π/4) in each of (b), (c) and (d) and one more of each in (b)'s
  legend; each tick a thin filled rectangle; the red lines filled bands; every tick label an outline (the axis titles
  and "ideal" are the only text). A marker's point is the centre of its circle's or its ring's box. The rasters
  (Fig. 1's two colour bars, a strip inside Fig. 2(a)) are not read.
- **No error bars are drawn** in either figure. So by the rules the share's error is the standard error of the mean over
  the turn's points, and each phase's error comes from half the smallest tick spacing on (c)'s axis, in each of ⟨X⟩ and
  ⟨Y⟩, carried into the phase as run 1 carried a bar; the scatter about the paper's own lines is reported beside it.
- **The phase at θ₀ = π/6 and π/4, as written.** The nearer of the two points either side of an S is always within half
  the step between them, so the rule as written always takes the nearer point drawn and never the line between the two.
  It is applied so; the line between the two, at the designed S, is reported beside it.
- **Panels read.** Fig. 1(c), the pairs at T_rot = 30 ns (C₊₋; ⟨X⟩ red and ⟨Y⟩ blue on one axis, so the phase needs only
  that axis's zero; each red marker paired with the blue one at its S), counted for the phase, for B5 and for B1 and B2.
  Fig. 1(e), the authors' phase (C₋₊ above zero, C₊₋ below), read as the check, C₋₊ reported. Fig. 2(c), the polar angle
  through the C₊ turn, counted for v²_m; (b), the radius, and (d), the azimuth, reported. Fig. 2(a)'s sphere, (b)'s
  legend and Fig. 1's maps (b) and (d) are not read.
- **Axes from their own ticks.** Fig. 1's S from the ticks labelled 0, π/2 and π under (c) and under (e); (c)'s ⟨X⟩, ⟨Y⟩
  axis from the ticks labelled −1.0 to 1.0 on its right; (e)'s phase from the ticks labelled −2π, 0 and 2π. Fig. 2's
  polar angle from the ticks labelled 0, π/6 and π/3 on (c)'s right. An outlined label is matched to its nearest tick
  and given its value by its order along the axis, and every axis is checked against a straight line through its
  labelled ticks. Fig. 2's time: the 61 markers of each series, in order along the axis, are the turn's points every
  0.5 ns from 0 to 30 ns, checked against the ticks labelled 0 to 30 under (d).
