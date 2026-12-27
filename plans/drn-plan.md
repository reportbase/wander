# DRN: a drone's attitude in rational charts, on measured flights

*Plan and predictions written 10 December 2026, before any measured value was read (Claude; Tom: "What about drones?", then
"Yes", to this run). Only the dataset's web page and the names of the files inside its archives were looked at. Nothing above
the "Runs" line is edited after the run.*

## The claim

A drone's attitude is the package (R1617–R1619) in three dimensions. The angle chart (Euler angles, or the axis–angle the
quaternion exponential uses) calls sin and cos at every step. The rational charts need no trigonometry:
- the **Cayley step** R ← R·(I − A)⁻¹(I + A), A = [a×], is the 3D tangent addition, exactly orthogonal in exact arithmetic;
- the **modified Rodrigues parameters** σ = axis · tan(θ/4) have polynomial kinematics, σ̇ = ¼[(1 − σ²)I + 2[σ×] + 2σσᵀ]ω,
  and switch to the shadow set σ → −σ/|σ|² when |σ| passes 1, the exchange s ↔ 1/s with its corner at a half turn.

This is a reproduction (R1598). Spacecraft attitude practice already uses both (Cayley 1846; Rodrigues 1840; MRPs: Wiener
1962, Marandi and Modi 1987, Schaub and Junkins). What the run checks is the SHV's claim in measured flight: the rational
charts give the same attitude as the angle chart, with no transcendental call, to well within what the sensor can tell.

## Data

UZH-FPV Drone Racing Dataset (Delmerico, Cieslewski, Rebecq, Faessler and Scaramuzza 2019, ICRA), the v3 text files,
Snapdragon flight board, every sequence with public ground truth: indoor_forward 3, 5, 6, 7, 9, 10; indoor_45 2, 4, 9, 12,
13, 14; outdoor_forward 1, 3, 5; outdoor_45 1 (16 sequences). Licence CC BY-NC-SA 3.0 (non-commercial use, research
included). Only `imu.txt` (gyro and accelerometer) and `groundtruth.txt` (motion-capture or laser-tracker pose) are taken
from each archive, by range requests, so the images are never downloaded; sha256 of each file recorded below; the data are
not committed.

## Method (fixed before the data are read)

Each sequence's gyro samples, from the first ground-truth time to the last, are integrated four ways from the identity, each
sample's rate held over the interval to the next:
1. **exp**: the quaternion exponential, q ← q ⊗ (cos(|ω|Δt/2), sin(|ω|Δt/2)·ω/|ω|), renormalized each step (the angle chart's
   step; 3 transcendental calls a step: a square root, a sine, a cosine);
2. **cay**: the Cayley step with a = ωΔt/2 (no transcendental call, no root, no renormalization);
3. **mrp**: the MRP kinematics by one RK4 step per sample, with the shadow switch at |σ| > 1 (no transcendental call);
4. **cay-q**: Cayley in quaternion form, q ← q ⊗ (1, a)/… held as an unnormalized pair, normalized only when read (one root
   when read, none a step).

Ground truth gives the relative rotation from its first sample, ΔR_gt(t) = R_gt(0)ᵀR_gt(t). Its frame may differ from the
IMU's by a fixed rotation C, which is not estimated: the comparison uses the rotation angle of the relative rotation,
|θ(t)|, which C does not change (a conjugation leaves the angle).

## Predictions

- **P1, the charts agree.** On every sequence the largest angle between the cay and exp attitudes, over the whole flight, is
  below 1 × 10⁻³ rad, and likewise mrp against exp. (The Cayley step turns by 2·arctan(|ω|Δt/2) where exp turns by
  |ω|Δt; the difference is third order, about (|ω|Δt)³/12 a step.)
- **P2, the chart is invisible next to the sensor.** On every sequence the gyro-only error against ground truth at the end,
  ||θ_int(T)| − |θ_gt(T)||, is at least 10 times the cay–exp difference of P1 for that sequence.
- **P3, orthogonality without renormalizing.** The Cayley-integrated matrix, never renormalized, keeps ||RᵀR − I|| (largest
  entry) below 1 × 10⁻¹² over every sequence.
- **P4, the exchange fires and nothing jumps.** In at least 12 of the 16 sequences the relative rotation from the start passes a
  half turn, so the MRP shadow switch fires at least once; at every switch the attitude it holds is continuous (the rotation
  before and after the switch differs by below 1 × 10⁻⁹ rad beyond what the step itself turns).
- **P5, transcendental calls.** Counted by instrumenting the four integrators: exp 3 a step; cay 0; mrp 0; cay-q 0 a step.
- **P6, the angle chart's corner is not reached.** Euler ZYX pitch of the ground truth, relative to the start, stays below 60°
  in absolute value on every sequence, so gimbal lock is not exercised here and is recorded as untested.
- Kills: **K1** P1 fails on any sequence; **K2** P2 fails on any sequence; **K3** P3 fails; **K4** P4's count or continuity
  fails; **K5** P5's counts differ; **K6** P6 fails (then the singularity is met, and the run reports what each chart did
  there).

## Runs

(Results below this line.)

### Run 1 (10 December 2026)

`runs/drn/drn.py` → `runs/drn/drn.txt` (Python, float64; 12 s for all 16 flights). Data: the 32 files' sha256 in
`runs/drn/sha256.txt`, fetched by `runs/drn/rz.py` (range requests into each archive). The integrators' conventions were
checked first on a synthetic constant rate, no data (cay–exp 4.8 × 10⁻⁶ rad and mrp–exp 6.5 × 10⁻¹⁵ rad over 8 rad of turn).

Sixteen flights, 9,648 to 42,848 gyro steps each (500 Hz), 17.6 to 85.7 s.

- **P1 holds.** cay against exp: largest 8.9 × 10⁻⁵ rad (indoor_forward_7), smallest 1.8 × 10⁻⁶. mrp against exp:
  largest 1.4 × 10⁻¹¹ rad; RK4 is exact to fourth order on a held rate, so the MRPs track the exponential far closer than
  the single Cayley step does. cay-q against cay: below 2.4 × 10⁻¹⁴ rad everywhere (the same step in two forms).
- **P2 holds, by three orders or more.** The gyro-only error against ground truth at the end, in the rotation angle from
  the start, is 1.2 × 10⁻² to 1.8 × 10⁻¹ rad; its ratio to the cay–exp difference is 1,380 to 43,305 (predicted at least 10).
  The chart cannot be seen next to the sensor. (The angle compared is a lower bound on the full error, chosen because the
  ground truth's frame is not the IMU's and the angle needs no frame.)
- **P3 holds.** The Cayley matrix, never renormalized, keeps RᵀR − I below 6.6 × 10⁻¹⁴ in every entry on every flight.
- **P4 holds.** Every flight's rotation from its start passes a half turn (largest relative rotation 179.5°–180.0°), and the
  MRP shadow switch fired in all 16 (1 to 17 times, 88 in all); the largest jump at a switch is 5.4 × 10⁻¹⁶ rad, float
  rounding.
- **P5 is killed.** Calls a step: cay 0, mrp 0, cay-q 0, as predicted; exp 4, not 3: two square roots (|ω| and the
  renormalization), a sine and a cosine. The plan named the renormalization in the method and then counted its root out of
  the total. The prediction stays killed as written; the count of the rational charts, the point of P5, was right.
- **P6 is killed.** Ground truth's Euler ZYX pitch, relative to the start, reaches 65.2° (indoor_forward_7; 65.1° on
  indoor_forward_6, 54.1° outdoor_forward_5); the plan predicted below 60°. It does not reach 90°, so gimbal lock is still
  not met on these flights and remains untested; the plan's "report what each chart did there" has nothing to report.

**What this shows, plainly (R1203).** On sixteen measured racing-drone flights, the rational charts (the Cayley step, the
MRPs with their shadow switch, the Cayley quaternion pair) give the same attitude as the quaternion exponential to
between 10⁻¹¹ and 10⁻⁴ rad, while the gyro itself is wrong by 10⁻² to 10⁻¹ rad: the chart is a thousand to forty thousand
times below what the sensor can tell. They do it with no square root, sine or cosine a step, against four for the
exponential; the Cayley matrix stays orthogonal to 10⁻¹³ without ever being renormalized; and the exchange (the MRP
shadow set, s ↔ 1/s at the half turn) fires on every flight with nothing jumping. A reproduction (R1598): spacecraft and
some flight software already use these charts (Rodrigues 1840, Cayley 1846; MRPs, Wiener 1962, Marandi and Modi 1987;
Schaub and Junkins). What the series adds is the reading: the drone's attitude is the package in three dimensions, the
shadow switch is the exchange and its surface the corner.

## Run 2: gimbal lock placed where the flights go (plan, written 10 December 2026 before run 2's script)

Tom: "Proceed", to the open item of run 1: gimbal lock was not reached (pitch at most 65.2°). Known beforehand, from run 1:
each flight's largest ground-truth pitch from its start (14°–65°; 11 of 16 reach 30°), and the IMU files, already read.

**Idea.** An angle chart's singular set is the chart's, not the turn's: for Euler ZYX it is pitch ±90°, wherever the
reference frame puts it. Turning the reference frame about its y axis by a fixed offset of +60° or −60° (a chart choice,
the attitude read as R_off·R) puts the singularity 30° of pitch from the start, where these flights go. The rational charts
integrate body rates and never see the reference frame, so the offset cannot touch them; the angle chart integrates its own
three angles through 1/cos(pitch) and tan(pitch), and meets its corner.

**Method.** For offsets 0, +60° and −60°: integrate the ZYX Euler kinematics (φ̇ = p + (q sin φ + r cos φ) tan θ,
θ̇ = q cos φ − r sin φ, ψ̇ = (q sin φ + r cos φ)/cos θ) by RK4 from the angles of R_off, the rate held over each step,
and compare with R_off·R_exp (run 1's quaternion exponential). Cayley is compared the same way, as R_off·R_cay. The closest
approach to the singularity is the ground truth's own: the largest |pitch| of R_off·ΔR_gt over the flight.

**Predictions.**
- **Q1.** With no offset (pitch ≤ 65.2°), Euler-RK4 agrees with exp to below 1 × 10⁻⁶ rad on every flight.
- **Q2.** With an offset, every flight whose ground truth comes within 1° of pitch ±90° shows an Euler-RK4 error against exp
  above 1 × 10⁻³ rad; every flight that stays more than 5° away keeps it below 1 × 10⁻⁵ rad.
- **Q3.** Cayley's error against exp is unchanged by the offset, the same to 1 × 10⁻¹² rad at 0, +60° and −60° on every
  flight.
- **Q4.** At least 6 of the 16 flights come within 1° of the singularity under one of the two offsets.
- **Q5.** Euler-RK4 makes at least 12 transcendental calls a step (four rate evaluations, each a sine and cosine of roll and
  a tangent or cosine of pitch); Cayley 0.
- Kills: **L1**–**L5**, one for each.

### Run 2 (10 December 2026)

`runs/drn/gimbal.py` → `runs/drn/gimbal.txt` (34 s). Offsets 0, +60°, −60° on all 16 flights.

- **Q1 holds.** With no offset, Euler-RK4 agrees with exp to 1.5 × 10⁻¹⁰ rad at worst.
- **Q2 is killed.** Seven flight-offsets came within 1° of pitch ±90° (closest 89.92°, indoor_forward_7 at +60°; 89.84°,
  outdoor_forward_1 at −60°). Their Euler-RK4 errors were 1.6 × 10⁻¹⁰ to 2.5 × 10⁻⁵ rad, not above 1 × 10⁻³. The far side of
  Q2 holds: the fifteen flight-offsets more than 5° away stayed below 2.0 × 10⁻¹⁰. The corner is felt but not fatal: on
  indoor_forward_7 the error rose from 1.5 × 10⁻¹⁰ (no offset) to 2.5 × 10⁻⁵ (+60°), about 170,000 times, and on
  outdoor_45_1 at −60° (85.7°, between the two bands) to 2.7 × 10⁻⁵, yet RK4 at 500 Hz carried every flight through without
  failing. The prediction took the singularity's 1/cos(pitch) for a blow-up at these step sizes; it is a growth.
- **Q3 holds.** Cayley's error against exp is the same at every offset to 4 × 10⁻¹⁷ rad: it never sees the reference frame.
- **Q4 is killed.** Five flights, not six, came within 1° under one of the offsets (indoor_forward_7, indoor_45_9,
  indoor_45_14, outdoor_forward_1, outdoor_forward_3).
- **Q5 holds.** Euler-RK4 makes 16 transcendental calls a step (a sine and cosine of roll, a tangent and cosine of pitch, four
  times); Cayley none.

**What run 2 shows, plainly.** The angle chart's corner is where its reference frame puts it, and flights that pass near it
cost the Euler angles up to five orders of magnitude of their own accuracy, at sixteen transcendental calls a step. The
rational charts have no such place: their results are unchanged by the reference frame to 4 × 10⁻¹⁷, and their one
singular surface (the half turn) is met by the exchange, which run 1 saw fire 88 times with nothing jumping. What the run
does not show is the textbook failure: at 500 Hz with RK4 the Euler integration got through every near pass, its worst error
(2.7 × 10⁻⁵ rad) still below the single Cayley step's own third-order difference (8.9 × 10⁻⁵ on indoor_forward_7) and far
below the gyro's error. Against the MRPs, which are RK4 too (1.4 × 10⁻¹¹ at worst in run 1, unchanged by any offset for the
same reason as Cayley), the Euler angles near the corner are about a million times worse. Two predictions killed (Q2, Q4),
kept as killed.

*27 December 2026 (`plans/physics-cold-8.md`): two figures above are off. The shortest flight has 8,798 steps and not
9,648. And the Euler angles lost up to six orders on a flight whose ground truth came within a degree of the corner, and
nearly eight on one that came no nearer than 85.7°, not "up to five"; by the MRPs they were 3,000 to 2 million times
worse over the seven near cases. The Cayley steps' result being the same at every offset is by construction, the script
multiplying by the frame afterward. No verdict changes.*
