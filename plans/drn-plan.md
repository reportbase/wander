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
