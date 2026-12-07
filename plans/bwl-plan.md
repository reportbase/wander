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

**How it was read.** From the vectors, as the set-up says. Fig. 1(c)'s S axis from its ticks labelled 0, π/2 and π
(66.381 pt per sr, largest residual 10⁻⁵ sr); its ⟨X⟩, ⟨Y⟩ axis from five ticks labelled 1.0 to −1.0, every tick
labelled and 0.5 apart, so each of ⟨X⟩ and ⟨Y⟩ carries 0.25 and each phase 0.31 to 0.39 rad. Each of the 36 red markers
has a blue one at the same S. The scan's S runs from 0 to 3.431 sr; a point is drawn at π/4's designed S, 1.8403 sr, and
none at π/6's, 0.8418. Fig. 2's polar angle from the ticks labelled 0, π/6 and π/3 on (c)'s right (an unlabelled tick
between reads π/4), the radius from 0.80, 0.90 and 1.00, the azimuth from 0, π and 2π, the time from 0 to 30 under (d);
the 61 rings of each series sit at 0, 0.5, …, 30 ns to within 0.17 ns; (b)'s legend rings were set aside, one of each
colour above the legend's short red line. The checks: the paper's lines in (c), read back, have amplitude 0.7201 (the
paper's r = 0.72) and phase 2.0007 S − 0.0023 rad; (e)'s red lines are ±2.0000 S; (e)'s C₊₋ points are the phase from
(c)'s pairs at the same S to 10⁻⁴ rad (30 matched), so the authors' plotted phase is the arctangent of these pairs as
read here; and the measured loops' solid angles, integrated over the measured azimuth, are 0.7878 and 1.7165 sr, the
paper's 0.788 and 1.72. Markers and ticks were drawn back over a render of each figure and checked by eye. **The first
execution stopped** at Fig. 2's time axis, before any number of Fig. 2 was read: the label 10 was cut in two by too
small a gap between its glyphs; the gap was widened, nothing else changed.

**Counted, by half a tick.**
- **B5, not killed.** At θ₀ = π/6 the nearer point drawn is at S = 0.8750 (its neighbours 0.7772 and 0.8750 about the
  designed 0.8418): |γ| = 1.810 ± 0.347 rad, so |γ|/8π = 0.0720 ± 0.0138, against v²_m = 0.06281 ± 0.00066, +0.67
  combined errors. At π/4, at the designed S: |γ| = 3.871 ± 0.336 rad, 0.1540 ± 0.0134 against v²_m = 0.13367 ± 0.00110,
  +1.52. The line between π/6's neighbours at the designed S (reported) gives 0.0703, +0.54.
- **B4, killed.** v²_m = 0.06281 ± 0.00066 against the designed 0.06699 (−6.4 errors, ratio 0.938) and 0.13367 ± 0.00110
  against 0.14645 (−11.6, ratio 0.913). The loops as run are smaller than designed.
- **B1, not killed.** One line through all 36 pairs, |γ| against 2S: slope 1.030 ± 0.026 (+1.2 errors from 1), intercept
  +0.038 ± 0.086 rad (+0.4); the line's own χ² 1.6 on 34.
- **B2, not killed.** χ² 6.9 on 36, p = 1.
- **The errors decide it.** Half a tick gives each phase 0.31 to 0.39 rad; the points scatter 0.15 rad (r.m.s.) about
  the paper's own line and 0.22 of their errors about their own (√(χ²/dof)). B5, B1 and B2 pass on errors two to five
  times the data's scatter.

**Reported, not counted** (the comparisons on the scatter and by thirds were added after the counted results were seen).
- **B5 on the points' own scatter** about the paper's line (0.1518 rad, 0.0060 in the share): +1.52 at π/6 and +3.31 at
  π/4 against v²_m; against the designed v², +0.83 and +1.25. On B1's line through every pair, its errors scaled by its
  own scatter, the share at the two designed S is 0.07049 ± 0.00052 and 0.15233 ± 0.00056: +9.2 and +15.1 errors against
  v²_m, +6.7 and +10.6 against the designed v². With those errors B1's slope, 1.030 ± 0.006, is 5.4 from 1.
- **The ratios.** |γ|/8π over v²_m, 1.147 and 1.152; over the designed v², 1.075 and 1.052; |γ| over the measured S_m,
  2.30 and 2.26 (the echo gives 2). A free line through (e)'s C₊₋ points is 2.055 S + 0.053 (the paper:
  k = 2.04 ± 0.02), through the origin 2.080; C₋₊'s, 2.106 S + 0.007 (k′ = 2.06 ± 0.02).
- **The loop's other readings.** With the radius kept, the mean of (1 − r·h)/2 is 0.0689 and 0.1434 (the radius falls to
  0.958 and 0.931 over the turn); weighted by the measured azimuth's steps, 0.0627 and 0.1333; the azimuth runs 6.287
  and 6.437 rad over the turn (a full turn is 6.283).
- **Over the turn.** The share by thirds (0 to 10, 10.5 to 20, 20.5 to 30 ns), each ± 0.001: 0.0611, 0.0599 and 0.0676
  at π/6 (designed 0.0670); 0.1335, 0.1263 and 0.1412 at π/4 (designed 0.1464). It is 9% under the design in the first
  third, before decay has had much time (10 ns against T₁ = 270 ns), deepest in the middle and nearest in the last: not
  a drift that grows through the turn.

**The authors' account** (their text; not checked here). The pairs "are consistent with the theoretical prediction of
⟨x⟩ = r cos γ and ⟨y⟩ = r sin γ with γ = −2S", and "r = 0.72 is an adjusted fitting parameter due to dissipation"; the
phase is "estimated using arctan[⟨y⟩/⟨x⟩]", and from Fig. 1(e) "the linear relation, γ = −kS (k = 2.04 ± 0.02), is
extracted, in good agreement with the theoretical prediction of γ = −2S". Of Fig. 2: "the polar angles of both qubit
vectors vary weakly with time (around the given value of θ0)", and "Our experiment confirms that the |s↑(t)⟩ state
follows the same direction of B_rot,0(t2) and takes a circular path along the latitude of π/2 − θ0 in the northern
hemisphere". The solid angles integrated from the measured paths, 0.788 and 1.72, "are roughly close to their
theoretical values of S = 2π(1 − cos θ0) in an ideal adiabatic scenario, also consistent with the measurement of the
Berry phase in Fig. 1". No error is given for the tomography.

**What run 2 says.** On the one experiment found whose loop is measured apart from the phase it leaves, the registered
test does not kill the reading: at both tilts the phase per state per turn, over a full turn, is within 0.7 and 1.5
combined errors of the measured loop's share (B5), and the phase against the designed solid angle passes B1 and B2. The
pass is weak: the errors that decide it are half a tick of the figure's axis, two to five times the data's own scatter.
On that scatter (reported, not counted) the phase sits 12–15% above the measured loop's share at both tilts (3.3 errors
at π/4's point; 9 and 15 on the line through every pair) and nearer the designed share (5–8% over it at the two points,
4–5% on the line). The measured loops are 6% and 9% inside the design (B4, killed): the state tomographed through the
turn did not go round the designed cone, while the echo's phase lies nearer the designed share. The offset in the
measured loop is there from the first third of the turn and is not a drift that grows with it, so decay during the turn,
the one named way an amount reaches the measured direction, does not account for it as read; the paper gives no error
for its tomography. So on this experiment the loop's leftover and the click share are not shown to be one number: the
registered errors cannot part them, and the data's own scatter parts them by 12–15%, the phase following the designed
loop more closely than the measured one. A test that could settle it needs a measured loop whose own errors are stated,
or a phase read with errors near its scatter.

### Run 3 plan: a loop set by a rotation stage (7 December 2026; written before any figure of run 3 was opened)

**Why.** Run 2's last line: "A test that could settle it needs a measured loop whose own errors are stated, or a phase
read with errors near its scatter." Asked "whats next", Claude offered the Pancharatnam–Berry phase of light, whose loop
on the polarization sphere is set by the angles of wave plates, and Tom said "go". On such a loop the geometry is a
stage's angle, read apart from the phase, and the phase is a fringe's shift.

**Sources (found 7 Dec; text read, no figure opened).**
- **Ericsson, Achilles, Barreiro, Branning, Peters and Kwiat 2005** (single photons from down-conversion, and a laser;
  *Physical Review Letters* 94, 050401; arXiv:quant-ph/0412216v1, source sha256
  `2e1186f69785f28c80053e60de2e47705946e07ce826702913dae56804896ff1`). A Mach–Zehnder interferometer with two half-wave
  plates in one arm, the first at θ₁ on a motorized stage that sets it "to within 0.01°", the second fixed at θ₂ = 0
  (the paper's footnote). A circular polarization goes from R to L and back along two great circles, a lune enclosing
  Ω = 4θ₁, and R and L take opposite phases of Ω/2. The plates meet circular states square to their axes, and the paper
  calls the evolution parallel transport, so no dynamical phase enters. The input is a mixture of R and L of purity r,
  made by decohering quartz or by tracing out one photon of an entangled pair; r is measured from the H and V counts
  before the last quarter-wave plate. The phase γ and the visibility v are fitted to fringes scanned by a piezo, each
  setting against a reference taken before and after it. Fig. 3 has γ and v against θ₁ for each method ((a), (b) the
  quartz; (c), (d) the entangled pairs; (e), (f) the laser), with bars from the fits, which the text says agree with the
  standard error of four repeats, and theory curves from the measured r with bands for its uncertainty. The text names
  r = 0.81 (quartz) and r = 0.04, 0.38 and 0.57 (entangled; the 0.04 series displayed flipped in sign), and the
  visibilities at θ₁ = 0 that scale the curves (95% for (b), 98% for (d), 93% for the laser).
- **Set aside.** Ortíz et al. 2014 (seven plates, single photons; arXiv:1510.03802v1, sha256
  `762bed3a02cb1692d65de4cd522c1bdb31639686f849fd4d3da97365fde32a0d`): the loops are circles about a set axis, run as
  open arcs (40° to 320°, no full turn), and the phase is computed from a fringe's extremes through the theory's own
  formula (their Eqs. 10a, 10b), so it is not measured apart from the loop; by the authors' account the loops as run
  were off the set ones by up to 7°. Loredo et al. 2009 (arXiv:1510.03799v1, sha256
  `4e7ea2ad22857f264debdc95f05051568f7b486a3248001f3313ba062ec96c0a`): the total phase of open paths through the plates,
  its dynamical part not removed. Ferrer-Garcia et al. 2023 (arXiv:2211.08519v1, sha256
  `d1f8ee3a7b014a8dc787f0ec219b0135c52a70de44c42f3a579b35bc23cf9512`): a sequence of weak, postselected measurements
  along directions on a cone, its subject a topological transition with the measurement's strength; no state is carried
  round the loop. Found and not read: Kanseri and Gupta 2020 (arXiv:2007.08114), Kobayashi et al. 2011
  (arXiv:0907.2289), Martin et al. 2012 (arXiv:1110.0416), and neutron polarimetry (Hasegawa et al. 2002, Klepp et al.
  2005).

**What the reading says here.** The lune's share of the sphere is σ = Ω/4π = θ₁/π, and each circular state's phase over
a full turn is ±σ: the share, as in runs 1 and 2, on a loop set by a stage's angle. A mixture with click shares P₊ and
P₋ along the R–L axis (P₊ + P₋ = 1, P₊ − P₋ = r) gives a fringe holding both states' phase factors, each weighted by its
share (Sjöqvist et al. 2000): its in-phase part is the shares' sum times the pure loop's in-phase part, its quadrature
their difference times the pure loop's quadrature. In slopes, the fringe's slope is r times the pure loop's slope T, and
its visibility over v₀ (its value at θ₁ = 0) is √((1 + r²T²)/(1 + T²)); the writer's forms are γ = −arctan(r tan 2θ₁)
and v = v₀√(cos² 2θ₁ + r² sin² 2θ₁). At the hemisphere, θ₁ = 45° and σ = 1/4, T has no end: the phase is a quarter turn
for every r, and the visibility over v₀ is r, the shares' difference alone. So the reading's first part, the sum and the
difference of a measurement's two outcomes (identities, not testable as such), shows in data through the fringe: the sum
alone where the loop is empty, the difference alone at the hemisphere. The physics is Sjöqvist et al.'s, and the authors
test it; what is new is only the reading.

**Rules fixed before any figure is opened.**
- **Counted.** Every series of Fig. 3 whose r the text or the figure states: the phases in (a), (c) and (e) and the
  visibilities in (b), (d) and (f). A series with no stated r is reported, not counted. The insets (the paper's "typical
  data") are not read.
- **The loop.** σ = θ₁/π, θ₁ from the figure's own axis. No fitted parameter enters.
- **The prediction.** The formula above, with r as stated and v₀ as the caption states. Its sign for each series is
  taken from the theory curve the figure draws for it, read before any point is compared (the paper displays one series
  flipped). Its error, where the figure draws a band for r's uncertainty, is half the band's width at that θ₁; where no
  band can be read, none, and that said. The authors' curves are read back as a check of the axes and of r.
- **The phase.** As plotted, relative to θ₁ = 0 by the paper's references before and after. A measured phase is taken on
  the turn nearest its prediction (the difference in (−π, π]) for the χ² and for the line.
- **Errors.** The figure's bars, combined in quadrature with the prediction's; a point drawn without a bar takes half
  the smallest tick (HOL's rule).
- **Reading the figure.** As runs 1 and 2 where the file is a vector drawing; otherwise HOL run 2's raster method. The
  files and their hashes recorded.

**Predictions.**
- **B6 (the share on a loop set by a stage, at every purity).** Over every counted phase point, χ² of
  (γ − predicted)/σ_c has p > 0.001, and one straight line of measured against predicted through them all has slope 1
  and intercept 0 within 3 combined standard errors. Killed if either fails.
- **B7 (both outcomes in one fringe).** Over every counted visibility point, χ² of (v − predicted)/σ_c has p > 0.001;
  killed if not. And where a point is drawn within 0.5° of θ₁ = 45°, v/v₀ equals the measured r within 3 combined
  errors: the shares' difference met twice, once in H and V counts and once as the fringe's visibility at the
  hemisphere. Killed if it fails; untested, said plainly, if no point is drawn there.
- **B4 and B5 untested.** The loop is a lune, not a cone: its share is linear in the stage's angle, and v², Born's block
  weight at a tilt, has no part in it.

Said beforehand: the text's own numbers. Against the same theory with the measured r, the authors give weighted reduced
χ² of 0.98 and 1.14 for the phases (quartz, entangled pairs) and 1.36 and 0.94 for the visibilities, and say the r
retrodicted from the fringes agrees with the r measured. So B6 and B7 are expected to pass on the photon series if the
figure is read as drawn; the laser's series have no χ² in the text. A pass would repeat the authors' comparison under
rules fixed beforehand and in the share's terms; it is not evidence beyond theirs. The plates' design wavelength is not
stated: a plate not half-wave at 670 nm would bend the lune off its great circles, a way the loop as run could part from
the loop as set (Ortíz et al. name the same for theirs).

**Bridges named.** σ = θ₁/π is a stage's angle over a half turn and r a ratio of counts: unitless, geometric (R231). The
phase is read through the piezo's calibration, a voltage turned into a path length (amounts), fitted from dynamical
fringes, and its offset is removed by the references before and after each setting: the one named way an amount reaches
the phase.

What a pass would show: on an experiment whose loop is set by a stage to 0.01° and whose phase errors match its scatter
(run 2 had neither), the phase each circular state takes is a full turn times the share the loop encloses, and a
mixture's fringe holds the click shares' sum and difference at once, in its two quadratures. It would not test the
cone's share (B4, B5), which stands where HOL and runs 1 and 2 left it. A kill would say the fringe is not the
share-weighted pair as read here, and would be weighed against the authors' χ² before any reading is drawn.

### Run 3 (7 December 2026; `runs/bwl/bwl3.py`, output `runs/bwl/bwl-run3.txt`)

**Set-up, written after the figure was opened and before any number was read or compared.**
- **Fig. 3 is a vector drawing**: `EricssonFig3.ps` in the arXiv source (sha256
  `f30ed37e2c1c340cf403e98ce3d8776ff5c7b9fa43f28141ce3cc113529925b2`), dvips's composition of six gnuplot 4.0 panels,
  turned into PDF by Ghostscript 10.02.1 and read with `pdfplumber` 0.11.10; it holds no raster. Every element is drawn
  twice, once in its series' line type and once solid. Each open marker is gnuplot's own procedure, which ends with a
  zero-length stroke at the data point, and that stroke is the point (the bold circles of (f) included). Each error bar
  is a vertical line between two caps, centred on its point, and is read as half the line's length. Each theory band is
  two curves of 100 points in its series' line type, the curves at r − δr and r + δr by the caption's account, with
  dotted curves between them; its half-width at a point is half the distance between the two edges at that θ₁,
  interpolated along them. The labels are text (Helvetica, the degree signs in Symbol), each tick a short line on its
  frame.
- **Series**, identified by marker and line type from the legends, which state r. (a) and (b): ∇ 1.00 ± 0.01,
  ○ 0.81 ± 0.01, △ 0.61 ± 0.01, □ 0.42 ± 0.01, ◇ 0.23 ± 0.02, ⬠ 0.03 ± 0.01 (the legend is in (a)). (c) and (d):
  △ 0.57 ± 0.03, □ 0.38 ± 0.02, ⬠ 0.04 ± 0.01. (e): ∇ 1.00 ± 0.01, ○ 0.80 ± 0.01, △ 0.61 ± 0.01, □ 0.38 ± 0.01,
  ◇ 0.23 ± 0.01. (f): ∇ 1.00, ○ 0.89, a bold ○ 0.76, △ 0.58, □ 0.35, ◇ 0.06, ⬠ 0.02, with no ± stated and bands drawn.
  The laser's phases (e) and visibilities (f) are different sets of purities. Every series states its r, so all are
  counted: 14 phase series (seven markers each in (a) and (c), ten in (e)) and 16 visibility series (seven markers
  each). The legends' own markers are set aside, and the insets of (a) and (c) are not read.
- **Axes from their own ticks.** θ₁ from the ticks labelled 0° to 90° under (b) and (d), which (a) and (c) share, and 0°
  to 45° under (f), which (e) shares; the phases from the ticks labelled 0° to 180° on (a)'s left and 0° to −180° on
  (c)'s and (e)'s; the visibilities from those labelled 0 to 1. Each label's centre is matched to its nearest tick, and
  every axis is checked against a straight line through its labelled ticks.
- **v₀.** The caption gives 93% "for (e)"; (e) holds phases, so it is read as the laser's visibilities, (f). The curves
  drawn at θ₁ = 0 are read back as a check of each v₀.
- **The sign.** Each phase panel's curves run one way, (a)'s up to 180° and (c)'s and (e)'s down, and the prediction
  takes its panel's sign, as the rule says; the r = 0.04 series, drawn flipped by the paper's account, is compared as
  drawn.
- **The hemisphere.** (b), (d) and (f) each have a marker on the 45° tick for every series, so B7's second part has 16
  comparisons of v/v₀ with r. The prediction's error there, by the rule, is the band's half-width over v₀; the
  legend's ± is reported beside it.

**How it was read.** From the vectors, as the set-up says. The reader was built in steps (frames, insets, markers,
legends, bars, bands, axes), each checked against the counts the set-up fixed, before the comparisons were written. Each
inset was set aside as the bounding box of its hairline frame and its smaller lettering. Of the 246 markers outside them
(225 points and 21 legend keys), 245 meet a zero-length stroke within 0.0009 pt of the point their outline gives; the
246th is (f)'s legend key for r = 0.76, a half-filled circle with a bold outline (gnuplot's C3), which ends in no stroke
of its own, while its seven data points carry the errorbar plot's. The legends read as the set-up records them, each
row's key marker and key line giving its series a marker and a line type, and every series has 7 points (10 in (e)): 225
in all. Every point has its bar in its own line type, the errorbar plot's solid copy of the same length and both caps.
Where two series' points lie within one of gnuplot's units (0.023 pt: at θ₁ = 0 in (b), (e) and (f), at 15° in (d), at
45° in (e)), each bar goes to its series by its line type, and a solid series' by giving back the solid copies the other
series' bars account for. The axes from their labelled ticks: largest residual 0.018° on the phases, 8.6·10⁻⁵ on the
visibilities, 0.005° on θ₁ in (e) and (f), whose last column stands at 44.985°, 0.02 pt short of the 45° tick. The bars
run from 0.99° to 49° on the phases and from 0.005 to 0.040 on the visibilities. The signs from the curves: (a) up, (c)
and (e) down, (c)'s r = 0.04 included. The points, bars and band widths read were drawn back over a render of the figure
and checked by eye. **The first execution of the whole script stopped** at (a)'s θ₁ axis, before any comparison: its
tick filter took the ticks of all three upper panels; it was confined to the panel, nothing else changed.

**The authors' curves, read back** (the check). Each of the 60 edges fits the formula to 0.045° r.m.s. on the phases and
1.7·10⁻⁴ on the visibilities, and every band's edges sit at r ± δr as its legend states, but for two series: the
quartz's r = 0.23 ± 0.02 is drawn ± 0.01, in (a) and in (b), and (e)'s r = 0.38 ± 0.01 is drawn at 0.34 ± 0.01 (edges
0.330 and 0.350). (f)'s bands, no ± stated, are ± 0.01. The visibility curves start at 0.9535, 0.9821 and 0.9330, the
caption's 95%, 98% and 93% unrounded ("normalized to the average visibility when θ₁ = 0"). So the axes read true, and
the theory curves are the formula as the prediction uses it, at the r each is drawn for.

**Counted, by the figure's bars and bands.**
- **B6, killed.** χ² of (γ − predicted)/σ_c over the 113 phase points is 194.4, p = 3.0·10⁻⁶. The line of measured
  against predicted through them all passes: slope 1.0065 ± 0.0025 (+2.6 errors from 1), intercept −0.18° ± 0.15°
  (−1.2), its own χ² 182.2 on 111. The largest departures: (e)'s r = 0.38 at 45°, −96.8° ± 1.0° against −89.9° (−6.95
  errors); (e)'s r = 0.23 at 40°, −44.8° ± 1.0° against −52.5° ± 1.2° (+4.9); (c)'s r = 0.04 at 60° and 75°,
  −190.0° ± 4.0° and −188.0° ± 2.5° against −176.0° ± 1.0° and −178.7° ± 0.3° (−3.4 and −3.7).
- **B7, killed.** χ² of (v − predicted)/σ_c over the 112 visibility points is 167.2, p = 5.6·10⁻⁴. The largest
  departures are (b)'s, spread over its settings: r = 1.00 at 75°, 0.976 ± 0.006 against 0.950 (+4.0), and r = 0.23 at
  30° and 75° (+3.8 and −3.6). **The hemisphere part passes:** at θ₁ = 45°, σ = 1/4, v/v₀ equals the measured r for all
  16 series within 3 combined errors, the largest 2.58 ((b)'s r = 0.03: 0.077 ± 0.018).

**Reported, not counted** (the χ² by panel and by series, the line on its own scatter, the quarter turn and the sum were
in the script before it ran; the comparisons under other choices, the largest departures by panel and the hemisphere's
χ² were added after the counted results were seen).
- **By panel, against the authors' χ².** χ² read here, per point, then the authors' weighted reduced χ²: (a) quartz
  phases 49.5 on 42, 1.18 (p = 0.20; theirs 0.98); (c) entangled phases 39.5 on 21, 1.88 (p = 0.009; 1.14); (b) quartz
  visibilities 130.0 on 42, 3.10 (p = 6·10⁻¹¹; 1.36); (d) entangled visibilities 22.5 on 21, 1.07 (p = 0.37; 0.94). With
  the bars alone, 1.21, 1.95, 3.55 and 1.17. Larger in all four, the quartz visibilities by 2.3 times. The laser's, for
  which the text gives none: (e) phases 105.4 on 50, 2.11 (p = 8·10⁻⁶); (f) visibilities 14.8 on 49, 0.30 (p = 1).
- **By series.** The largest: (e)'s r = 0.38, 50.6 on 10, and r = 0.23, 31.9 on 10; (c)'s r = 0.04, 30.8 on 7; (b)'s
  r = 0.23, 36.6 on 7, and every (b) series but r = 0.81 (11.4) at 17 or more on 7.
- **By source.** The photons alone pass B6's χ² (89.0 on 63, p = 0.017) and fail B7's (152.5 on 63, p = 2·10⁻⁹); the
  laser alone fails B6's (105.4 on 50) and passes B7's (14.8 on 49, p = 1).
- **Other choices.** With v₀ as the curves draw it, B7's χ² is 165.4 (p = 7.8·10⁻⁴). With the legend's ± for the
  prediction's error in place of the band, B6's is 194.5 (p = 3.0·10⁻⁶) and B7's 163.5 (p = 0.0011), on the passing side
  of the line by a hair, so that B7 would pass whole; the difference is the quartz's r = 0.23 in (b), its band drawn at
  half the legend's ±, and the rule takes the band as drawn. (e)'s r = 0.38 against 0.34, the r its curves are drawn
  for, gives 67.7 on 10, worse than 50.6 against 0.38. Without the θ₁ = 0 points, each a reference set against itself,
  B6's χ² is 175.9 on 99 (p = 3.2·10⁻⁶). The hemisphere's 16 comparisons have χ² 18.1 on 16.
- **The line on its own scatter** (√(χ²/dof) = 1.28): slope 1.0065 ± 0.0032 (+2.0), intercept ± 0.19° (−0.9).
- **The quarter turn at the hemisphere.** The 14 phases at θ₁ = 45° stand a quarter turn from zero within 3 errors for
  every r from 0.03 to 1.00 but (e)'s 0.38 (−96.8° ± 1.0°); their χ² is 67.5 on 14, 48 of it that point's.
- **The sum alone at σ = 1/2** (θ₁ = 90°, the photons' nine series): v/v₀ from 0.980 to 1.051, mean 1.005. At σ = 0 it
  is no test: v₀ is the average of those very points.

**The authors' account** (their text; not checked here). "Fig. 3's error bars arise from the fitting program's
uncertainty estimate of the phase and visibility from the raw fringes. This error is consistent with the standard error
obtained from repeating measurements four times to calculate the spread in the geometric phase and visibility." "For the
geometric phases (visibilities), we obtain average values of 0.98 (1.36) and 1.14 (0.94) for the decoherer and entangled
state preparations, respectively, indicating an excellent fit. Also, the values of r retrodicted from our fringe data
agree with our direct measurements of r within uncertainty." Of the laser, the data "clearly fits the theoretical
prediction". Each setting's phase is "the average of the two calculations", against the reference before it and the one
after. The r = 0.04 series "is displayed flipped about the horizontal". How the reduced χ² was weighted or averaged is
not stated, nor the diode laser's wavelength, nor the plates' design wavelength.

**What run 3 says.** On the experiment chosen because its loop is set by a stage to 0.01° and its phases carry stated
errors, both of which run 2 lacked, the registered test kills B6 and B7: read exactly from the figure's vectors, the
phases (χ² 194 on 113) and the visibilities (167 on 112) scatter about the prediction more than their bars and the bands
for r allow. The prediction is Sjöqvist et al.'s formula, which the reading restates in its own terms (the share θ₁/π, a
fringe slope r times the pure loop's) and does not change, so the kill falls on that formula's comparison with these
data at these errors, which the physics and the reading share; the reading offers no other prediction here. Weighed
against the authors' χ², as the plan asked: their figure, read here, gives 1.07 to 3.10 per point for the four sets they
scored (1.17 to 3.55 on the bars alone), against their 0.94 to 1.36, larger in each, the quartz visibilities most. The
difference is not in the reading of the figure, whose axes and 60 theory curves read back to the formula; the authors do
not say how theirs was weighted or averaged, so where their figures and these part is not known. The excess sits in a
few places: the laser's phases where the phase moves most with the stage's setting (small r, at and just before the
hemisphere), (c)'s r = 0.04 past it, and the quartz visibilities in every series but one. At the hemisphere the pair's
phase is a quarter turn whatever r is, so (e)'s r = 0.38 at −96.8° ± 1.0° is met by no r: there the loop as run or the
phase's reference moved, not the purity. What holds: one line through all 113 phases has slope 1.0065 ± 0.0025 and
intercept −0.18° ± 0.15°, so on average the phases are the pair's, neither scaled nor offset, at every purity; and at
the hemisphere the visibility over v₀ is the measured r for all 16 series within 3 errors, the click shares' difference
met twice, once in H and V counts and once in the fringe. Point by point the share-weighted pair is not met within the
stated errors; whether the errors stated are too small or the loop as run parted from the lune (a plate not half-wave at
the light used would bend it, and neither the laser's wavelength nor the plates' design is stated; a reading, not
tested), the figure cannot say. The cone's share (B4, B5) stands where HOL and runs 1 and 2 left it.

### Run 4 plan: the same pair on nuclear spins (7 December 2026; written before any figure of run 4 was opened)

**Why.** Run 3 killed B6 and B7 point by point and could not say why: "whether the errors stated are too small or the
loop as run parted from the lune …, the figure cannot say." Asked "whats next", Claude offered the same prediction on
another kind of apparatus, nuclear spins turned by radio-frequency pulses, and a test at the point run 3 says no purity
can move, the quarter turn at the hemisphere; Tom said "go". Looked at after run 3's record, and not counted: with the
loop taken from the laser's own pure point at the same setting (−92.43° ± 0.99° at 44.985°, where the loop as set gives
−90°), the four mixed points of (e)'s last column stand 0.2 to 2.3 combined errors from the pair, among them the
r = 0.38 point that run 3 found 7 errors off. So here the pair is put both on the loop as set (B6) and on the loop as
each series' own pure point measures it (B8), which parts the two causes.

**Sources (found 7 Dec; text read, no figure opened).**
- **Du, Zou, Shi, Kwek, Pan, Oh, Ekert, Oi and Ericsson 2003** (NMR; *Physical Review Letters* 91, 100403;
  arXiv:quant-ph/0305054v1, source sha256 `3dbe18ba9cc76cb1d0c397b144d05a7b70037e321a9065d7cb287cd3f78b018a`). In
  ¹³C-labelled chloroform the ¹³C nucleus is the auxiliary qubit, the phase's reference, and the ¹H nucleus is carried
  round a loop of two geodesics, ABC and CDA, whose planes are inclined to the x,y-plane at θ = Ω/4, made of selective
  pulses and waits of 1/2J (J = 214.5 Hz); its eigenstates take e^{∓iΩ/2} and, the path following geodesics, no
  dynamical phase. The purity is set by a selective pulse's angle and a field gradient, r = cos(nπ/12) for n = 0 to 11,
  so r runs from 1 through 0 to −0.97. The phase γ is read by the spectrometer's phase-sensitive detector against the
  auxiliary's initial phase. Fig. 3 plots γ against r for three solid angles, named only in the figure, with the curves
  γ = −arctan(r tan(Ω/2)); no visibility is plotted and no error is given ("The small errors are due to inhomogeneity of
  magnetic field and imperfect pulses").
- **Ghosh and Kumar** (NMR; arXiv:quant-ph/0509139v1, September 2005, sha256
  `cdc76b91bd60d2768a1ecd1ceec2e494a83694c2fb8535e30e41fe5629a9aec3`; no journal reference given there). In ¹³CHCl₃ the
  ¹H nucleus is the interferometer's path and the ¹³C nucleus the carried spin; r = cos α, set by a pulse on the carbon
  and a gradient; the loop is two transition-selective π pulses whose phases differ by π + φ, a lune of Ω = 2φ, with a
  spin echo to remove the dynamical phase. Fig. 6 plots the fringe's shift, fitted as ν cos(χ − φ̃) to ten settings of
  the phase shifter χ from −90° to 0°, against r for Ω = 60°, 90° and 120°, six values of r from 0 to 1 each; Fig. 7 the
  visibility against r for Ω = 120°, 180° and 360°, nine values of r from 0 to 1 each (α = 89° in place of 90° at 180°),
  recorded with χ set to the shift the formula predicts (0° at 360°, −90° at 180°). Not every α is stated, and no error
  is given.
- **Du, Shi, Zhu, Vedral, Peng and Suter 2007** (NMR; arXiv:0710.5804v1, sha256
  `aa917d79f2489d59507f42aefb80f3bd1f180fc34f1b9d71e79b7b8cc37b5608`; no journal reference given). In ¹³C-labelled
  alanine three nuclei are a probe, the system and an ancilla that purifies the system's mixture of shares p₁ and p₂
  (r = p₂ − p₁, set by a rotation). The authors' account is a system turned once about a field tilted θ_s from z, a
  cone, and the ancilla turned about z to cancel the dynamical phase (Sjöqvist's case); but the system's full turn is
  taken as the unit operator, and "in the experiment, we only implemented a conditional rotation U_a on the ancilla", so
  no loop is run: the phase factors are the ancilla's, a turn about z of a full turn times cos θ_s by the field the
  authors give it, weighted by the shares, and the phase is read as the argument of the probe's ⟨σ₋⟩. Fig. 4 plots
  Sjöqvist's phase (red circles) and Uhlmann's (blue squares) against r from 0 to 1 at θ_s = π/6 and π/4, and against
  θ_s from 0 to π/2 at r = 1/3 and 2/3, 13 equidistant values each, with curves: "Variability in the experimental points
  (estimated by repetition) was about ±3°", the deviations put to the fields' inhomogeneity, the pulses' calibration
  "and unidentified systematic errors".
- **Set aside.** Klepp et al. 2005 (neutron polarimetry; *Physics Letters A* 342, 48; arXiv:quant-ph/0505209v1, sha256
  `dc94801bafc6f6dff52ba4ff66778f697ac90c40a27b57b5502c5748ad4b485b`): its mixtures are weighted sums of two measured
  runs, the beam "at no time of the experiment in one of the mixed states", and the phase is computed from the
  intensity's extremes through the mixed-state formula. Klepp et al. 2008 (arXiv:0809.0572v1, sha256
  `16e93c2cb54c3a85bec4941e234aefe1687b633606f1212e6b977ada920eb670`): real mixtures, made by noise in a coil, their
  purity measured, but the phase is again computed from the extremes through Larsson and Sjöqvist's formula, which takes
  r as input; as with Ortíz et al. in run 3, the phase is not measured apart from the formula, and its nonadditivity
  (Fig. 4) follows the same way. Uhlmann's phase in Du et al. 2007 turns the ancilla about an axis set by the shares and
  is not the pair.

**What the reading says here.** As in run 3: a mixture with click shares P₊ and P₋ along its axis (P₊ + P₋ = 1, P₊ −
P₋ = r) gives a fringe holding both states' phase factors, each weighted by its share (Sjöqvist et al. 2000). Its slope
is r times the pure loop's slope T, and its visibility over v₀ is √((1 + r²T²)/(1 + T²)). In Du et al. 2003 and Ghosh
and Kumar the loop is a lune of share σ = Ω/4π, each state's phase over a full turn ±σ, and T is the slope of a full
turn times σ (the writer's tan(Ω/2)). In Du et al. 2007 each state's phase over a full turn is ±(½ − v²), the ancilla's
turn: by the writer's cone of share v² = (1 − cos θ_s)/2 it is the cone's ∓v² moved by a half turn, the system's full
turn (a spinor's negative) being left out, and T is minus the cone's slope; the pair is laid on the turn as set. Where T
has no end, each phase over a full turn ±¼ (σ = 1/4: Ω = 180°, run 3's hemisphere; v² = 1/4: θ_s = π/3), the phase is a
quarter turn for every r, on r's side, and the visibility over v₀ is |r|, the shares' difference alone. Where the two
phase factors are one (σ = 1/2: Ω = 360°; v² = 0 or ½: θ_s = 0 or π/2), the phase is the same for every r and the
visibility is v₀, the shares' sum alone. The physics is Sjöqvist et al.'s, and the authors test it; what is new is only
the reading.

**Rules fixed before any figure is opened.**
- **Counted.** Du et al. 2003's Fig. 3 (the phases), Ghosh and Kumar's Fig. 6 (the shifts) and Fig. 7 (the
  visibilities), and the Sjöqvist phases (red circles) of Du et al. 2007's Fig. 4. Not read: Uhlmann's phases, the
  spectra beside Ghosh and Kumar's plots, their Fig. 5, and any inset.
- **The loop and the purity, as set.** Ω from the legends or captions; θ_s and r as the text sets them where it does (Du
  et al. 2003's cos(nπ/12); Du et al. 2007's k/12 and kπ/24, k = 0 to 12), otherwise as the figure places them (Ghosh
  and Kumar's r = cos α, not every α being stated). The points' places along the axis are read as a check, and any
  beyond the axis's reading error from its value as set is reported. No fitted parameter enters.
- **The prediction.** The pair, in the writer's form Φ = −arctan(r tan(Ω/2)), where for Du et al. 2007 Ω/2 stands for
  the ancilla's turn, a half turn times cos θ_s; and v = v₀√(cos²(Ω/2) + r² sin²(Ω/2)), with v₀ as the curves are drawn
  (1 if they follow the formula as printed). Its sign and branch for each series are taken from the curve the figure
  draws for it, read before any point is compared; the curves are read back as a check of the axes. A measured phase is
  taken on the turn nearest its prediction (the difference in (−π, π]).
- **Errors.** A figure's bars where drawn. Where none are: Du et al. 2007's stated ±3° for each point, and for the
  others half the smallest tick of the value's axis (HOL's rule), which may make a pass weak; the points' scatter about
  the prediction is reported beside it. The values as set carry no error, nor do places read along an axis.
- **Reading the figures.** As runs 1–3 where a file is a vector drawing; otherwise HOL run 2's raster method. The files
  and their hashes recorded.

**Predictions.**
- **B6 (again, on each source).** On each of Du et al. 2003, Ghosh and Kumar (the shifts) and Du et al. 2007, χ² of the
  differences over their errors has p > 0.001, and one straight line of measured against predicted through its phases
  has slope 1 and intercept 0 within 3 standard errors. Killed on a source if either fails there.
- **B7 (again).** Over Ghosh and Kumar's visibilities, χ² of the differences over their errors has p > 0.001; and at
  Ω = 180° each v/v₀ equals r within 3 errors. Killed if either fails. The visibilities were recorded with the phase
  shifter at the predicted shift, so at 180° a pass supports the quarter turn and v = r together, and a miss could be
  either.
- **B8 (the pair alone, on the loop its own pure point measures).** In each counted phase series with a point at r = 1,
  that point's phase Φ₁ stands for the loop as run, and the others are predicted as the pair on it, Φ = arg(cos Φ₁ + i r
  sin Φ₁) in the writer's form, with Φ₁'s error carried into each prediction. On each source, χ² over those points (the
  pure points left out) has p > 0.001; killed on a source if not. A loop as run that differs from the loop as set moves
  the pure point and the rest with it; a pair that fails moves them apart.
- **B9 (the quarter turn no purity moves).** Wherever a counted phase series stands at a quarter turn as set (σ = 1/4:
  Ω = 180°; θ_s = π/3), each phase with r ≠ 0 stands a quarter turn from zero, on the side the figure's curve draws for
  its sign of r, within 3 combined errors. Killed if any fails; untested, said plainly, where no counted phase stands
  there. From the text, Du et al. 2007's two series against θ_s each have a point there (k = 8), and Du et al. 2003 has
  a series there if one of its three Ω is 180°.
- **B4 and B5 untested.** The loops of Du et al. 2003 and Ghosh and Kumar are lunes, whose share is linear in a pulse's
  angle or phase; Du et al. 2007 runs no loop; none measures a population along a cone's axis.
- **Reported, not counted.** B8's form put to the whole of run 3's figure (its data were seen in run 3, and the laser's
  last column was looked at this way before this plan); the phases where the two phase factors are one (Du et al. 2007
  at θ_s = 0 and π/2, and Du et al. 2003 at Ω = 360° if drawn); the χ² by series; Klepp et al. 2005's eight phases.

Said beforehand: the authors call the agreement "very good" (Du et al. 2003) and "excellent" (Du et al. 2007), and say
the visibility and the shift "agree with the theoretically expected results" (Ghosh and Kumar), so B6 to B9 are expected
to pass where the errors are half a tick, if the figures are read as drawn. Du et al. 2007 put their deviations to the
fields' inhomogeneity, the pulses' calibration and "unidentified systematic errors", beside a repeat variability of ±3°,
so there B6 and B8 may fail on the errors stated. A pass would repeat the authors' comparisons under rules fixed
beforehand and in the share's terms; it is not evidence beyond theirs, and on half a tick it is weak: Du et al. 2007's
±3° carries the weight. Klepp et al. 2005 gives its eight phases in the text, each within one of its errors (0.06 to
0.08 rad) of its prediction; they were read with the text, before this plan.

**Bridges named.** σ is a pulse's angle or phase over a turn, the ancilla's turn a pulse's angle over a turn, and r a
pulse's angle (cos α, cos(nπ/12)) or a rotation's split of the shares: unitless, geometric (R231). The phases are angles
read against a receiver's or a probe's reference by quadrature detection. Amounts reach the comparison through the free
evolutions timed by the couplings J (in Hz, measured; Du et al. 2003's loop is built of 1/2J waits), an error in which
bends the loop, and through the fields' inhomogeneity, which every source names: the named ways an amount reaches the
phase.

What a pass would show: on loops made of pulses (Du et al. 2003, Ghosh and Kumar) and on a turn of a purifying partner
(Du et al. 2007), a mixture's fringe holds both states' phase factors weighted by their shares (B6, B8), the visibility
at the hemisphere is the shares' difference (B7), and the quarter turn there is moved by no purity (B9); the pair would
then hold on a second kind of apparatus, and run 3's misses would belong to its apparatus or its figure. It would not
test the cone's share (B4, B5). A kill of B6 with B8 passing would put a miss in the loop as run; a kill of B8 or B9
would say that the pair, on the loop its own pure point measures, misses on a second kind of apparatus at the errors
stated or read.

### Run 4 (7 December 2026; `runs/bwl/bwl4.py`, output `runs/bwl/bwl-run4.txt`)

**Set-up, written after the figures were opened and before any number was read or compared.**
- **The four figures are vector drawings**, with no raster, each turned into PDF by Ghostscript 10.02.1 and read with
  `pdfplumber` 0.11.10: Du et al. 2003's Fig. 3, `Fig1.ps` in the arXiv source (titled `figure3.eps` inside; sha256
  `7d32a1ba63898191d4b937b958105cc47f79e331412cdc1a96d83fa42d45ab96`), drawn in CorelDRAW 9; Ghosh and Kumar's
  `fig6.eps` (sha256 `ecf122cbad12c9022518b9a75d47d30b1eb8d16ba524fce20a130a0fff58ec76`) and `fig7.eps` (sha256
  `98b9ada842826ba1e4e4b25bc3086bf57b279a1ac19d2b2e98d2a8d1e19dcd28`), each a page of three plots beside their spectra,
  from the Bruker Display Library; and Du et al. 2007's `4.eps` (sha256
  `166ede4d85fb9e2e460d7413145de7a9cc8f5c955df7ff29c722057f8887eb34`), from MATLAB.
- **Du et al. 2003.** One panel, drawn turned a quarter: the phase runs across, its ticks every 10° (labelled −180 to
  −90 every 30°), and r runs down, its ticks every 0.1 (labelled 0.0 to 1.0 every 0.2). The tick labels and the legend
  are outlines, not text, so each axis is set from its ticks, the labels' values read from the picture, and checked
  against a straight line through them. The legend: open circles Ω = 180, open squares 240, open diamonds 300 (degrees).
  Each marker is a white-filled shape with a stroked outline, its centre the point: 12 points a series and one key each
  in the legend. The theory curves are polylines whose 10 vertices stand at the points' own r, short of the two largest,
  straight between, so they are read back at their vertices only. No bars are drawn: each phase takes half the smallest
  tick, 5°.
  - **r as set does not match the figure.** The text sets r = cos(nπ/12) for n = 0 to 11, from 1 through 0 to −0.97; the
    figure's twelve points a series lie between r ≈ 0.13 and 1, none at or below 0, at places that look like cos(nπ/24),
    half the text's angles. The text's values cannot be given to these points (six of them are 0 or less), so the rules'
    fallback is taken: r as the figure places each point, the places compared with cos(nπ/24) and reported.
  - **The branch.** The 240 and 300 curves run from near −Ω/2 at the largest r toward −180° as r falls, and the 180
    curve stands at −90° for every r: the continuous branch through a half turn at r = 0, for 240 and 300 the caption's
    principal arctangent moved by a half turn. The prediction takes the drawn branch.
  - **B9 is tested on a whole series here**: Ω = 180 is the hemisphere, its 12 points with r from about 0.13 to 1.
- **Ghosh and Kumar.** Only the three plots on the left of each page are read. Each point is a stroke of no length with
  a round cap about 7.4 pt across, its place the point: six a panel in Fig. 6 and nine in Fig. 7. Each theory curve is
  drawn in pieces (one of 100 points, and one of 12 or a short line before it) and is read back where the points stand.
  The axes are text labels on ticks: Fig. 6's shifts every 10° with no ticks between, Fig. 7's visibilities every 0.1 in
  (a) and 0.2 in (b) and (c), r every 0.2; each label is matched to its nearest tick and each axis checked against a
  straight line through them. No bars: half a tick is 5° for the shifts, 0.05 for (a)'s visibilities and 0.1 for (b)'s
  and (c)'s. r as the figure places it (not every α is stated), the places compared with cos α at whole tens of degrees
  and, for Fig. 7(b)'s first, cos 89°, and reported. The shift curves fall from 0 at r = 0 (the principal branch); the
  visibility curves are the formula as printed, v₀ = 1: (a)'s from 0.5 at r = 0, (b)'s the line v = r, (c)'s the line
  v = 1. B7's second part has Fig. 7(b)'s nine points.
- **Du et al. 2007.** Four panels; the red circles (Sjöqvist's phase), 13 a panel, are read, and the blue squares
  (Uhlmann's) are not. Each circle is a stroked outline, its centre the point. The axes are text labels on ticks (θ_s in
  degrees every 30°, the phases every 50° above and 10° below, r every 0.5), each axis checked against a straight line
  through its labelled ticks. The settings are taken as set, θ_s = 7.5k° and r = k/12, the points' places compared with
  them and reported. The red curves are polylines of 13 vertices at the points' settings, read back at the vertices
  only. Errors ±3° as stated; no bars are drawn.
  - **The curves' branch is not the plan's reading of the authors' formula.** The red curves fall from 0 at θ_s = 0 to a
    half turn at π/2, and from 0 at r = 0 to the pure loop's phase at r = 1: the cone's own phase, ∓v² of a full turn,
    with the system's sign kept, not the half turn moved that the plan read from the authors' formula with the system's
    turn left out. By the rules the prediction takes the curves' branch, so the pair is laid on the cone's phase as
    drawn, Ω/2 = π(1 − cos θ_s) in the writer's form. How a turn of the ancilla alone carries the system's sign the text
    does not say.
  - The points at θ_s = 0 and π/2, where the two phase factors are one, stay in B6's χ² as counted phases of Fig. 4 and
    are also reported apart, as the plan says.
- **Counts.** B6 over 36 phases (Du et al. 2003), 18 shifts (Ghosh and Kumar) and 52 phases (Du et al. 2007). B7 over
  Ghosh and Kumar's 27 visibilities, its second part over 9. B8 anchored on each series' point at r = 1 (Du et al.
  2003's three series, the three panels of Ghosh and Kumar's Fig. 6, the two lower panels of Du et al. 2007's Fig. 4),
  over 33, 15 and 24 points. B9 over 14: Du et al. 2003's 12 at Ω = 180 and Du et al. 2007's two at θ_s = 60°.

**How it was read.** From the vectors, as the set-up says. The reader was built figure by figure (frames, markers,
curves, ticks and labels, legends), each step checked against the counts the set-up fixed; the reader was run alone, its
checks holding, before any comparison was run. Du et al. 2003: 36 points and three legend keys, each a stroked outline
with its white fill, 12 a series; the axes from their ticks, the labels' values read from the picture, largest residual
0.033° on the phase and 0.0003 on r. Ghosh and Kumar: 18 shifts and 27 visibilities, each a round-capped stroke of no
length; each label within 0.94 pt of its tick, largest residual 0.006° on the shifts, 1.2·10⁻⁴ on the visibilities and
8·10⁻⁵ on r. Du et al. 2007: 52 red circles, 13 a panel, and four red polylines of 13 vertices; largest residual 2·10⁻⁴°
on the phases, 0.02° on θ_s and 2·10⁻⁴ on r. The places, reported: Du et al. 2003's twelve a series stand at cos(nπ/24),
n = 0 to 11, within 0.0003; Ghosh and Kumar's at cos α within 0.0008, Fig. 6's at α = 0°, 10°, 30°, 50°, 70°, 90° and
Fig. 7's at 0° and 20° to 90° by tens; Du et al. 2007's at their settings within 0.03° and 0.0004. Half a tick: 5° on Du
et al. 2003's phases and Ghosh and Kumar's shifts, 0.05 on Fig. 7(a)'s visibilities and 0.1 on (b)'s and (c)'s.

Three things found in reading, the first two not as the set-up says.
- **Du et al. 2003's curves have 11 vertices**, at the points' r for n = 1 to 11 (0.131 to 0.992), short of the largest
  only, not 10 short of the two largest: the last segment, 5.3 pt long, was missed when the drawing was looked over.
  They are read back at their vertices, as the set-up says.
- **Fig. 7(b)'s first point stands at r = 0.001**, where cos 90° stands to the reading and where (a)'s and (c)'s first
  stand, not at cos 89° = 0.017, which the text says was applied there. r is taken as placed, as the set-up says; at
  0.017 the point would stand 0.31 errors from its prediction, not 0.47.
- **Du et al. 2007's two upper panels each draw the curve of the other title's r.** Read back at its own title's r, each
  upper curve misses the pair by 11.05° and 11.07° r.m.s. (largest 19.2°); at the other title's, by 0.074° and 0.055°
  (largest 0.16°). The picture agrees: the panel titled r = 1/3 has the gentler fall, which the pair draws for the
  larger r. This was found when the curves were read back, before the comparisons were run; to see it, the upper panels'
  vertices and points were printed beside the pair, so their 26 differences were seen before the counted run. The rules
  take r as set, and the text sets r = 1/3 and 2/3 with the titles saying which panel holds which; neither the rules nor
  the set-up was changed. The counted comparisons take r as titled, and the exchange is reported.

**The first executions stopped** at Du et al. 2003's curves (the count of 10 asserted, 11 found; the count put right),
at Du et al. 2007's tick labels (a window 25 pt left of each frame missed the longer labels; widened to 40, and a check
added that each label meets a tick of its own), and, once the comparisons had printed, at writing the points file (a
numpy truth value, written as a plain one). Nothing else changed.

**The authors' curves, read back** (the check). Du et al. 2003's three fit the pair with s = +1 to 0.013°, 0.022° and
0.019° r.m.s. (s = −1 misses by 180°, 95° and 43.5°), on the branch through a half turn at r = 0 that the set-up saw;
Ghosh and Kumar's shifts to 0.003° to 0.005° with s = +1, and their visibilities to 10⁻⁴ with v₀ = 1 at the points
within each curve's span ((b)'s starts at r = 0.01), (b)'s the line v = r and (c)'s v = 1; Du et al. 2007's lower two to
0.013° and 0.010° with s = +1, on the cone's own branch, Ω/2 = π(1 − cos θ_s), as the set-up took it, and the upper two
as above. So the axes read true, and every curve is the pair as the prediction uses it, Du et al. 2007's upper two at
the other title's r.

**Counted.**
- **B6, Du et al. 2003: not killed.** χ² 3.2 on 36 (p = 1.000) at 5°; the line, slope 0.9971 ± 0.0276 (−0.10) and
  intercept −1.13° ± 3.62° (−0.31). The largest difference 3.1° (Ω = 240°, r = 0.79: −129.2° against −126.1°).
- **B6, Ghosh and Kumar: not killed.** χ² 1.2 on 18 (p = 1.000) at 5°; slope 0.9927 ± 0.0614 (−0.12), intercept
  +0.38° ± 2.23° (+0.17). The largest 3.0° (Ω = 60°, r = 0: 3.0° against 0°).
- **B6, Du et al. 2007: killed.** χ² 386.9 on 52 (p = 1·10⁻⁵²) at ±3°. The line passes: slope 1.0002 ± 0.0078 (+0.03),
  intercept −0.74° ± 0.54° (−1.37). The lower panels, phase against r at θ_s = π/6 and π/4, give 1.9 and 5.4 on 13; the
  upper, phase against θ_s at r as titled, 200.9 and 178.8 on 13, the largest 26.0° (titled r = 1/3, θ_s = 52.5°: −69.1°
  against −43.1°, 8.65 errors).
- **B7: not killed.** χ² 8.9 on 27 (p = 1.000) at 0.05 and 0.1; by panel 1.9, 5.9 and 1.0 on 9. At Ω = 180° v/v₀ equals
  r within 3 errors at all nine points, the largest 1.24 errors (0.816 at r = 0.94); v at r = 1 is 0.880.
- **B8: not killed on any source.** Du et al. 2003, anchors −90.2°, −122.6° and −150.9° (the loop as set gives −90°,
  −120°, −150°): χ² 1.1 on 33. Ghosh and Kumar, anchors −30.4°, −43.4° and −58.0° (−30°, −45°, −60°): 0.9 on 15. Du et
  al. 2007's lower panels, anchors −24.1° and −52.7° (−24.1°, −52.7°): 5.0 on 24. The largest departures 3.7°, 3.3° and
  3.1°, each under one combined error. The upper panels have no point at r = 1, so B8 does not reach them.
- **B9: killed.** 14 phases. Du et al. 2003's twelve at Ω = 180°, r from 0.13 to 1, stand within 1.9° of −90° (0.39
  errors at most). Du et al. 2007's two at θ_s = 60°: −95.5° in the panel titled r = 1/3 (1.84 errors) and −107.8° in
  the one titled 2/3 (5.94 errors), which kills it. χ² 39.0 on 14.

**Reported, not counted** (the χ² by series, the line on its own scatter, the phases where the two phase factors are
one, the visibility at 360°, B8's form on run 3's figure and Klepp et al.'s eight were in the script before it ran; the
exchange and the settings measured twice were added after the upper panels' differences were seen and before the counted
run; the frames' edges, the tilt and Fig. 7(b) over its own pure point after the counted results were seen).
- **By series.** χ²: Du et al. 2003, 0.3, 2.5 and 0.3 on 12 (r.m.s. 0.81°, 2.30°, 0.83°); Ghosh and Kumar, 0.5, 0.3 and
  0.4 on 6 (1.40°, 1.04°, 1.35°); Du et al. 2007 as above, r.m.s. 11.79° and 11.12° in the upper panels, 1.14° and 1.93°
  in the lower.
- **The line on its own scatter.** Du et al. 2003, scale 0.26: slope 0.9971 ± 0.0073 (−0.40), intercept −1.13° ± 0.95°
  (−1.18). Ghosh and Kumar, scale 0.24: 0.9927 ± 0.0145 (−0.50), +0.38° ± 0.53° (+0.72). Du et al. 2007, scale 2.77:
  1.0002 ± 0.0216 (+0.01), −0.74° ± 1.49° (−0.49). So half a tick is about four times the scatter of Du et al. 2003's
  and Ghosh and Kumar's phases about the pair.
- **The upper panels with their r exchanged.** Titled r = 1/3, at r = 2/3: χ² 17.7 on 13 (p = 0.17), the largest 2.39
  errors. Titled 2/3, at 1/3: 80.1 on 13 (p = 1.1·10⁻¹¹), the largest at θ_s = 52.5° and 60°, −61.8° against −43.1° and
  −107.8° against −90.0° (6.2 and 5.9 errors). B6 over the source so: χ² 105.0 on 52 (p = 1.9·10⁻⁵), killed still; slope
  1.0088 ± 0.0078, intercept −0.36° ± 0.54°.
- **The settings measured twice.** Fig. 4 measures θ_s = 30° and 45° at r = 1/3 and 2/3 once in an upper panel and once
  in a lower. Below: −8.4°, −16.0°, −23.6° and −39.5°. Above, as titled: −15.1°, −3.8°, −38.5° and −24.1°, 1.6 to 3.6
  combined errors from those below. Exchanged: −3.8°, −15.1°, −24.1° and −38.5°, within 0.13 to 1.07. The measured
  points agree with the exchange and not with the titles.
- **The tilt.** At the r its curve follows, the pair passes through the two upper points beyond 3 errors at θ_s = 56.2°
  (set 52.5°) and 62.2° (set 60°): 3.7° and 2.2° past their settings, on the steep part of the curve, where the phase
  moves fastest with the tilt (at the quarter turn, 1/r times as fast as the pure loop's). A reading: no pure point
  stands at those tilts to measure the loop as run.
- **Where the two phase factors are one** (Du et al. 2007, θ_s = 0 and π/2). At 0, −3.1° and +2.9°, about one error each
  from 0. At π/2, −180.0° in both, on the frames' lower edge (each upper frame runs from +10° to −180°).
- **The visibility at Ω = 360°** (the shares' sum alone): 0.948 to 0.994, mean 0.970, against 1.
- **Fig. 7(b) over its own pure point.** With v at r = 1 (0.880) standing for v₀, as B8's anchor stands for the loop,
  v/v₀ is the measured r within 0.021 from r = 0.94 down to 0.34, and 0.037 and 0.054 above it at r = 0.17 and 0.001.
- **B8's form put to run 3's figure** (its points file; each column anchored on its own pure point, the anchor's bar
  carried in and the legend's ± for r). (a): χ² 36.0 on 35 (p = 0.42), against 42.3 on the loop as set. (e): 39.5 on 40
  (p = 0.49), against 92.6; the largest, r = 0.23 at 40°, 3.4 combined errors, and the r = 0.38 point at 44.985° that
  run 3 found 7 errors from the quarter turn stands 0.17 combined errors from the pair on its column's pure point. Run
  3's data were seen before this; it is no test.
- **Klepp et al. 2005**, the eight phases its text gives: χ² 1.99 on 8 against its predictions, each within one of its
  errors.

**The authors' account** (their text; not checked here). Du et al. 2003: "The experimental data and the theoretical
prediction are in a very good agreement. The small errors are due to inhomogeneity of magnetic field and imperfect
pulses." Ghosh and Kumar: "The experimental data matches the expected behavior (solid line)", and the visibility and the
shift "agree with the theoretically expected results". Du et al. 2007: "Clearly, the measured Sjöqvist and Uhlmann
phases are in excellent agreement with the theoretical expectation"; "Variability in the experimental points (estimated
by repetition) was about ±3°", the deviations put to the fields' inhomogeneity, the pulses' calibration "and
unidentified systematic errors". Which r each upper panel holds the text does not say beyond the titles: "two values of
r = 1/3 and 2/3 were chosen in the experiments".

**What run 4 says.** On a second kind of apparatus, nuclear spins turned by pulses, the pair passes wherever the purity
is varied at a fixed loop: Du et al. 2003's three lunes (36 phases) and Ghosh and Kumar's (18 shifts, 27 visibilities)
on errors of half a tick, on the loop as set (B6, B7) and on the loop each series' pure point measures (B8); Du et al.
2007's two cones, phase against r, at the stated ±3° on the loop as set and on its pure point (χ² 1.9 and 5.4 on 13, and
5.0 on 24). At the hemisphere Du et al. 2003's twelve phases stand at a quarter turn within 1.9° for every r from 0.13
to 1, and Ghosh and Kumar's visibility there is r within 1.24 errors at nine points: the shares' difference met in the
fringe. Half a tick is about four times the phases' scatter about the pair, so these passes are weak, as the plan said.
B6 is killed on Du et al. 2007, and B9 is killed, both by the upper panels, the phase against the tilt at a fixed r.
Their titles name each other's r: their own curves and the four settings the figure measures twice both say so. With the
titles exchanged (reported, not counted), B6 there still fails (χ² 105 on 52), on two points of the panel drawn for
r = 1/3, 6 errors below the pair at 52.5° and 60°, the second the quarter turn no purity moves (−107.8°). They stand
where the phase moves fastest with the tilt, and the pair would pass through them at tilts 2° to 4° past their settings.
By the plan's words, B9's kill says the pair misses on a second kind of apparatus at the errors stated; it does so at
one point, on the loop as set, where no pure point measures the loop as run, and B8's pass on Du et al. 2007 does not
reach the points B6 fails on. Whether the loop as run or the pair misses there, the figure cannot say. Put to run 3's
figure, B8's form (reported, its data seen) brings its two phase panels with a pure series, (a) and (e), to χ² 36.0 on
35 and 39.5 on 40 ((e)'s 92.6 on the loop as set); (c) has no pure series and is not reached. The cone's share (B4, B5)
is untested here, as the plan said.
