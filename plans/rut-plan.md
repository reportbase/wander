# RUT: Rutherford scattering in half-slopes

*Plan, derivation and predictions written 9 December 2026, before Geiger and Marsden's tables were opened (Claude; Tom: "I'm
looking for a messy dhv proof that  dramatically simplifies with shv", then "Yes, proceed", to this one). Claude has met the
1913 paper and Rutherford's law in training, so the law's agreement with the counts is known in outline. The predictions are
the law's own, from the derivation below, not from recalled numbers. Nothing above the "Runs" line is edited after the run.*

## The claim

Rutherford's law is a reproduction (R1598): a known DHV result reached by SHV arithmetic. Two steps are the messy ones in the
usual route, and both become one line in half-slopes.

**The usual route.** Solve the orbit equation for an inverse-square repulsion, u'' + u = −k/(m v² b²), with u = 1/r. Read the
hyperbola's asymptotes to get b = (d/2)·cot(θ/2), where d = 2k/(m v²) is the head-on closest approach and k = zZe²/(4πε₀).
Then dσ = 2πb|db| and dΩ = 2π sinθ dθ, and half-angle identities give dσ/dΩ = (d/4)²/sin⁴(θ/2).

**In half-slopes.** Let s = tan(θ/2) be the deflection's half-slope, the read; b and d are amounts.
1. *The hodograph.* By the force law and the conserved angular momentum L = m v b, the velocity changes by k/L for every unit
   the position direction turns: the velocity runs on a circle of radius R = k/(m v b). This is Hamilton's hodograph (1847).
2. *The supplement is the exchange.* While the particle is deflected by θ, its position direction turns from −v_in to v_out,
   the supplement of θ. Its half-slope is 1/s, the exchange (R1609).
3. *One cancellation.* The velocity change Δv is a chord of the hodograph circle. A chord of a circle of radius R for a turn
   of half-slope t has length 2R·t/√(1 + t²), a pair's arithmetic with no angle. Seen from the hodograph, with t = 1/s, it is
   2R/√(1 + s²). Seen from the two velocities, both of size v, with t = s, it is 2v·s/√(1 + s²). The √(1 + s²) cancels:
   **s = R/v = (d/2)/b**, that is **s · b = d/2**. No orbit is solved and no angle is used.
4. *The corner.* s = 1, the 90° deflection, comes at exactly b = d/2: the deflection and the position's turn are equal there,
   the exchange's fixed point.
5. *The count.* A beam even in area (target density n, foil thickness t_f) deflects past s every particle with b < (d/2)/s,
   so the share is **N(>s) = n t_f · π(d/2)²/s²**. Between two half-slopes the ratio N(>s₁)/N(>s₂) = (s₂/s₁)² needs no π;
   π enters only with the beam's area, a declared total. Per unit of solid angle, with sinθ = 2s/(1 + s²) and
   dθ = 2 ds/(1 + s²), this is (d/4)²·(1 + s²)²/s⁴, which is the same thing as (d/4)²/sin⁴(θ/2). It is an identity, not a
   prediction.

The bridge from relation to amount: s is a read; d is an amount through k and the particle's kinetic energy. The law's shape
in s needs neither, only the product s·b.

What this does not claim: the scattered law is not the Cauchy and not the stage. The beam is even in area, not in turn
(R1560). The hodograph circle is the DHV's object, drawn with V = H in velocity space. What the SHV adds is that the chord
can be counted in half-slopes and the supplement is the exchange; it needs no angle and no orbit.

## Known beforehand

- Rutherford (1911, Phil. Mag. 21, 669): the law.
- Geiger and Marsden (1913, Phil. Mag. 25, 604): "The laws of deflexion of α particles through large angles". Counts by
  scintillation at angles from 5° to 150°, for silver and gold foils, at fixed detector area. The paper reports the counts
  and their quotient by 1/sin⁴(φ/2).
- Hamilton (1847, Proc. R. Irish Acad. 3, 344): the hodograph of an inverse-square orbit is a circle.
- The short "impulse" derivation of b = (d/2)cot(θ/2) (integrating the perpendicular force along the orbit, as in many
  textbooks, e.g. Goldstein's) is known. The chord form here is a re-reading of it, not a new result. Not known to Claude: a
  statement that the supplement is the half-slope exchange and the corner sits at b = d/2. A literature search is not part
  of this run, so no claim of newness is made (R1598).

## Exact part (no data)

`runs/rut/exact.py` (sympy and an integration in pairs):
- **E1.** Symbolically, the chord identity: 2R(1/s)/√(1 + 1/s²) = 2R/√(1 + s²) for s > 0, and solving
  2R/√(1 + s²) = 2v s/√(1 + s²) gives s = R/v. With R = k/(m v b) and d = 2k/(m v²): s·b = d/2 exactly.
- **E2.** Symbolically, from N(>s) = π(d/2)²/s² and the slope forms of sinθ and dθ: dσ/dΩ − (d/4)²/sin⁴(θ/2) simplifies to
  0 at s = tan(θ/2).
- **E3.** A Coulomb trajectory integrated in pairs (position and velocity as pairs; force k r/|r|³; no trig call), from
  x₀ = −10⁶ d, for b/d in {0.1, 0.25, 0.5, 1, 2, 5}. The outgoing half-slope is read from the pair as
  |v_in × v_out|/(v² + v_in·v_out). **Prediction:** s·b/(d/2) within 10⁻³ of 1 for every b (the start's finite distance is
  the leading error, of order d/x₀ times a logarithm). At b = d/2 the deflection's half-slope is 1 to the same tolerance.
  **Killed if** any misses.

## Data (to be read after this plan is committed)

Geiger and Marsden (1913), the table of counts against angle (gold and silver foils), from a scan or transcription of the
paper (public domain; source and sha256 recorded in the run). The counts were taken at fixed screen area, so the law's
per-solid-angle form applies.

## Predictions

The law, in half-slopes: at each angle φ (s = tan(φ/2)), the expected count is C·(1 + s²)²/s⁴, with one free scale C per
foil (the beam, foil and screen, amounts). C is fitted as the median of N·s⁴/(1 + s²)² over the angles 15° to 150°.

- **R1. The shape holds over the range.** For each foil, at every angle from 15° to 150°, N·s⁴/(1 + s²)² is within a
  factor 1.5 of that foil's median. **Killed if** any angle in that range misses. (Single-scattering conditions; the angles
  below 15° are reported and not judged: multiple scattering in the foil and the beam's own spread grow there.)
- **R2. The counts span what the law says.** For each foil, the ratio of the counts at the smallest and largest judged
  angles is within a factor 2 of the law's ratio, (1 + s₁²)²s₂⁴/((1 + s₂²)²s₁⁴), which is in the thousands. **Killed if**
  either misses.
- **R3. No trend left.** For each foil, the least-squares slope of ln(N·s⁴/(1 + s²)²) against ln s over the judged angles
  lies in [−0.3, 0.3] (the law gives 0; a wrong power of s, say 1/s³ or 1/s⁵ in the tail, gives about ±1). **Killed if**
  either misses.

If the paper also gives the counts against the α particles' range (velocity) or the foil's thickness, they are reported,
not judged: those test d's amount, not the shape in s.

## What it would and would not show

Not killed, it is Rutherford's law found by half-slope arithmetic and met on Geiger and Marsden's counts, a reproduction.
The simplification is the measured part of the claim: the orbit's solution and the trig identities are replaced by one
cancellation and the exchange. It does not show that scattering is a read or that the law is the stage's. It is a write
(the deflection, a turn of a particle's momentum by a pull), counted in the read's half-slopes.

## Runs

### Run 1 (9 December 2026, `runs/rut/exact.py` → `exact.txt`; `runs/rut/rut.py` → `rut.txt`)

**Exact.** E1: the chord identity holds symbolically, s = R/v, and s·b − d/2 = 0. E2: the per-solid-angle form in slopes,
d²(1 + s²)²/(16 s⁴), minus (d/4)²/sin⁴(θ/2) simplifies to 0. E3: Coulomb trajectories integrated in pairs from
x₀ = −10⁶ d give s·b/(d/2) = 0.9999995 at every b/d from 0.1 to 5 (the start's finite distance, d/(2|x₀|), is the whole
difference), and the half-slope is 0.9999995 at b = d/2: the corner. Not killed.

**Data.** Geiger and Marsden (1913), Table II (p. 610), from the scan at grundpraktikum.physik.uni-saarland.de (PDF sha256
`246d868792bc62fbeeda882bc4c10df621829e5ad735039fe0f25b1dcafa4df9`). The text layer was too noisy to use, so the table was
transcribed by hand from the page image into `runs/rut/gm1913.csv`. Check: the quotients computed here agree with the
paper's columns IV and VI to their printed rounding. The table holds two series, which the plan did not foresee: 150° to
15° with a wide beam, and 30° to 5° with a narrow beam on another scale (the paper changed the diaphragm). The plan's
judged range, 15° to 150°, is the first series, with one scale per foil. The second series is reported, not judged.

| | prediction | silver | gold | |
|---|---|---|---|---|
| R1 | every angle 15°–150° within ×1.5 of the median quotient | 0.930 to **1.533** (15°) | 0.895 to 1.285 | **killed** (silver, 15°) |
| R2 | N(15°)/N(150°) within ×2 of the law's 2999 | 4748 (×1.58) | 3988 (×1.33) | not killed |
| R3 | slope of ln quotient on ln s in [−0.3, 0.3] | −0.126 | −0.093 | not killed |

R1 is killed by its letter. Silver's count at 15° is 1.533 times the median quotient, and 22.5° is 1.47. This is the
systematic the paper states in its next paragraph ("The deviations are somewhat systematic, the ratio increasing with
decreasing angle"), which it puts down to asymmetry in the apparatus. The second series shows the same rise for silver,
0.88 to 1.16 from 30° to 7.5°; gold's second series stays within 0.92–1.16 down to 5°. Across a factor of about 5000 in
count, the law in half-slopes holds to within about ±30% for gold and ±50% for silver. Fitted freely in the tail
(s < 0.3), the power of s is −3.97 for gold and −4.20 for silver, against the law's −4.

**Reading.** Rutherford's law, reached by one cancellation in half-slopes and the exchange, meets Geiger and Marsden's
counts as well as the DHV formula does, because it is the same formula: a reproduction (R1598). The measured part is the
simplification. The deflection's half-slope times the impact parameter is half the head-on distance; the corner (90°)
sits at b = d/2; the count past s goes as 1/s², a ratio with no π. The DHV's orbit equation, its asymptotes and the
cross-section's trig identities are not needed. The kill is the 1913 apparatus at small angles, the same as the paper's own
remark; nothing is refitted.

### Literature check (9 December 2026, after run 1; Tom: "1 2")

Searched: the hodograph route to Rutherford's relation, and the 90° case. Found: Núñez-Yépez, Guillaumin-España and
Gonzalez-Villanueva (1998, arXiv:physics/9809028, submitted to Rev. Mex. Fís.), "Newtonian approach for the Kepler-Coulomb
problem from the point of view of velocity space", §4.5. They draw the hodograph from the incoming velocity, and one right
triangle gives tan(ξ/2) = R_h/v. That is run 1's s = R/v, by a shorter route than the chord: the half-slope is the ratio of
two legs, the hodograph's radius to the speed, read with no angle. They cite earlier velocity-space treatments (their
ref. 4, "In velocity space the Kepler orbits are circular"). The 90° case, b = d/2, follows at once from the textbook
b = (d/2)cot(θ/2) (e.g. HyperPhysics). The sources read do not state it as a point of its own, and it is not claimed as
new. So run 1's derivation is a reproduction of a known hodograph derivation (R1598). Only the wording, "the supplement is
the exchange", may be ours, and it changes no number. Not found: a statement that the count past the half-slope s goes as
1/s² as the plain form of the law. It is one line from the known b(θ), and is not claimed either.

### Run 2: plan (9 December 2026, written before any flyby table was opened)

The same one line for an attractive inverse-square pull: a spacecraft's hyperbolic flyby of Earth. Under attraction the
position turns through π + δ, not π − δ. The half-slope of (π + δ)/2 is −1/s, the exchange with a sign. The chord
2R·|t|/√(1 + t²) is the same, so again **s·b = GM/v∞²**, with s = tan(δ/2), b the impact parameter and v∞ the
hyperbolic excess speed. The corner: δ = 90° at b = GM/v∞².

**Exact, added to `runs/rut/exact.py`:**
- **E4.** Symbolically, the chord for t = −1/s equals the chord for t = 1/s.
- **E5.** Attractive trajectories integrated in pairs (force −k r/|r|³), b/(GM/v∞²) in {0.5, 1, 2, 5}. Prediction:
  s·b·v∞²/GM within 10⁻³ of 1, and the half-slope 1 at b = GM/v∞². **Killed if** any misses.

**Data.** Anderson et al. (2008, Phys. Rev. Lett. 100, 091102), "Anomalous orbital-energy changes observed during
spacecraft flybys of Earth", Table I: for each flyby, the periapsis altitude h, the excess speed v∞ and the deflection δ,
from fits to tracking data. GM⊕ = 398600.4418 km³/s² (IERS). The impact parameter comes from the two conservation laws,
not from any angle: b = r_p·√(1 + 2GM/(r_p v∞²)), with r_p = R⊕ + h and R⊕ = 6371.0 km. The paper's altitude reference
(mean radius or equatorial, 6378.137 km) is not known now; it shifts r_p by under 0.1%.

What this tests, said now: δ in the table comes from the fitted hyperbola, so agreement checks that the published elements
obey the one-line law, to the table's rounding and the altitude convention. It is not a new measurement of gravity. The
flyby anomaly (mm/s in v∞) is far below what this can see.

**Predictions:**
- **F1.** For every flyby in the table, s_law = GM/(b·v∞²) agrees with tan(δ/2) within 0.5%. **Killed if** any misses.
- **F2.** The corner: every flyby with δ > 90° has b < GM/v∞², and every one with δ < 90° has b > GM/v∞². **Killed if**
  any is on the wrong side. (If none lies past 90°, F2 is reported as untested.)

A flyby whose table entry lacks h, v∞ or δ is reported, not judged.

### Run 2 (9 December 2026, `runs/rut/exact.py` → `exact.txt`; `runs/rut/flyby.py` → `flyby.txt`)

**Exact.** E4: |chord(−1/s)| − chord(1/s) = 0. E5: attractive trajectories in pairs give s·b·v∞²/GM = 1.000001 for every
b, and the half-slope is 1.000001 at b = GM/v∞². Not killed.

**Data, one change from the plan.** Anderson et al.'s PRL was not reachable. Its Table I is reproduced in Turyshev and Toth
(2010, Space Sci. Rev. 148, 169; arXiv:0907.4184), Table 1, "based on (Anderson et al. 2008)" (PDF sha256
`1aa4145214d47bc44e98241b7f893e3b73b3832a2beacb49c537e64122895480`), transcribed into `runs/rut/flybys.csv`. Five flybys
have h, v∞ and δ.

| flyby | δ | b (km) | GM/v∞² (km) | s_law against tan(δ/2), mean R⊕ | equatorial R⊕ (reported) | F1 | F2 |
|---|---|---|---|---|---|---|---|
| Galileo | 47.46° | 11,253 | 4,977 | **+0.62%** | +0.55% | **killed** | ok |
| NEAR | 66.92° | 12,842 | 8,492 | +0.06% | −0.002% | ok | ok |
| Cassini | 19.66° | 8,964 | 1,555 | +0.13% | +0.05% | ok | ok |
| Rosetta | 99.40° | 22,673 | 26,711 | −0.08% | −0.13% | ok | ok, past the corner |
| MESSENGER | 94.7° | 22,310 | 24,229 | +0.04% | −0.01% | ok | ok, past the corner |

F1 is killed by Galileo: its published elements miss the one-line law by 0.62% (0.55% with the equatorial radius), where
the other four agree within 0.13%. Matching the law would need δ = 47.73° rather than 47.46°, or a perigee about 65 km
higher than the 956 km listed. Anderson and Nieto (2009) give "960 km", which does not close it. Whether the row is a
transcription slip in the secondary table or a difference in Anderson et al.'s original cannot be told without the PRL, and
is not chased. F2 is not killed: the two flybys deflected past 90° (Rosetta, MESSENGER) have b < GM/v∞², and the three
before it have b > GM/v∞². The corner splits the flybys as the law says. That the equatorial radius brings three of the
five within 0.05% suggests it is the table's altitude reference; this is a reading, not a prediction.

**Reading.** For attraction the position turns through π + δ, the exchange with a sign, and the same chord gives
s·b = GM/v∞². Four of five published Earth flybys meet it within 0.13%, and all five sit on the corner's correct side. It
is a reproduction: the published δ comes from fitted hyperbolas, so this checks that the published elements obey the law,
not gravity anew. With the literature check above, run 1's derivation is a known hodograph derivation (Núñez-Yépez et al.
1998). What RUT adds is that one SHV line, s·b = d/2 or GM/v∞², with its corner, covers repulsion and attraction alike and
meets both the 1913 counts and the flyby tables.
