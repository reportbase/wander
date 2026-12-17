# OBC: the one-bit correlator, and the same correlation by sweeps

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "plan and run the one-bit correlator", after "each sweep and parallax results in a bit, we should be able
to use this set up to do interesting things"). The code was checked free first (no `plans/obc-plan.md`, no `runs/obc/`,
no OBC in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

Radio astronomy has measured spectra with one-bit correlators since Weinreb (1963):
- each sample of the signal is kept only as its sign;
- the signs at two times are multiplied and averaged, r = ⟨sgn x · sgn y⟩;
- the true correlation comes back by Van Vleck's arcsine law, ρ = sin(πr/2).

That law is the angle chart. Sheppard (1899): two directions at angle θ (cos θ = ρ) disagree in sign with chance θ/π.
So the share of disagreeing signs, q = (1 − r)/2, is the angle as a share of a half turn, and going back to ρ is
ρ = cos(πq). It pays π and a transcendental at every reading.

The series' setup gives a second route, made only of bits:
- **A sweep:** one comparison against a pivot, one bit: is x/y above m? This is asked as (x − m·y)·y > 0, with no
  division.
- **Parallax:** the pivot moved by the bits until the share above it is the one wanted.

For two jointly normal (or, more widely, elliptically symmetric) values, the ratio x/y is Cauchy: centred at ρσₓ/σᵧ,
with half-width √(1 − ρ²)·σₓ/σᵧ (Geary 1930; Marsaglia 1965). That is the stage itself, its pivot moved to the
regression slope. So three pivots levelled by bits give:
- the median a;
- the quartiles a ± b;
- the correlation ρ = a/√(a² + b²).

This route has no π, no trigonometric call, and one root, which is only to give ρ its sign and size (ρ² = a²/(a² + b²) is
rational).

The question is whether both routes recover a real signal's correlation, and at what cost.

## Known beforehand

- `papers/physics.md`, Table: the turn's share below a direction, (2/π)θ, is the arcsine law and sign correlators. The
  sign statistic is an angle's share of a half turn, so its way back pays π at that total (R1639: π at a declared total).
  This is a reading, stated before the run: from signs alone there is no rational way back. The sweep route does not
  use signs alone. It needs both values at the comparator, which a one-bit sampler throws away. That is its price, named
  here.
- ISO: the turn goes with isotropy, not normality. Sheppard's law and the Cauchy ratio both hold for any elliptically
  symmetric pair, so the two routes rest on one premise.
- LGO: each LIGO channel's law departs detectably from normal (KS 0.0076 and 0.0061, the sampling scale 0.00094). Both
  routes may be biased by that departure. The test measures how much.
- FDD, PBY, ENS: the loaders, and the cached segment GPS 1243394048 (ENS run 3's first, both detectors observing).

## Data and the signal

H1 at GPS 1243394048, 512 s at 4096 Hz from GWOSC (CC BY 4.0), read from the cache `/tmp/bit-cache`. It is fetched and
whitened by FDD's `fetch` and `white` (taken by name). It is then band-passed 40 to 400 Hz (a 4th-order Butterworth, run
forward and back by scipy's `filtfilt`) so that its autocorrelation runs through a range of values, as an
autocorrelation spectrometer's lags do. The two values compared at lag k are x = u(t + k) and y = u(t), for k = 1 to 32
samples (0.24 ms to 7.8 ms). The data's sha256 is recorded.

- **The full-resolution correlation (the reference):** Pearson's ρ_k of x and y in float64.
- **Arm V (Van Vleck):** r_k from the signs alone; ρ_V = sin(π r_k / 2).
- **Arm S (sweeps):** the quartiles of x/y found by bisection on the pivot m. Each step counts the bits
  (x − m·y)·y < 0 and keeps the half where the share crosses ¼, ½ or ¾, over 60 steps, so the pivot is exact to float64.
  Then a = median and b = (upper − lower)/2, giving ρ_S = a/√(a² + b²).

## Predictions

- **O1.** At every lag from 1 to 32, |ρ_V − ρ_k| ≤ 0.01.
- **O2.** At every lag from 1 to 32, |ρ_S − ρ_k| ≤ 0.01.
- **O3.** At every lag, |ρ_S − ρ_V| ≤ 0.01: the two routes give one number.

The tolerance: the series has about 2 million samples. Its band (360 Hz at 4096 Hz) leaves an effective count of about
a sixth of that, and so a sampling error near 0.003 for either route. 0.01 is about three times that, leaving room for
the departure from normal that LGO found.

**Reported, not predicted:**
- each arm's error at every lag, and the root-mean-square over lags;
- the range of ρ_k covered;
- the calls each route makes: V one sine a lag; S no transcendental call, one root a lag, and 60 × 3 passes of bits;
- the bits each needs: V one a sample from each end; S both values at the comparator, so no one-bit sampler.

## Kills

- **KO1:** any lag with |ρ_V − ρ_k| > 0.01.
- **KO2:** any lag with |ρ_S − ρ_k| > 0.01.
- **KO3:** any lag with |ρ_S − ρ_V| > 0.01.

A reproduction: Van Vleck's law and the Cauchy ratio of correlated normals are both classical. The series' reading is
the correlation as a pivot found by sweeps and parallax: the stage's centre moved to the regression slope, with no π.

## Runs

- **Run 1** (16 Dec 2026; `runs/obc/obc.py`, `runs/obc/run1.txt`). **None killed**: KO1, KO2, KO3 not killed.
  - **The signal.** H1 at GPS 1243394048 (sha256 19873958…a5b), 2,080,768 samples, whitened and band-passed 40 to
    400 Hz. Its correlation at lags 1 to 32 runs from −0.330 to 0.935, through zero and back, as an autocorrelation
    spectrometer's lags do.
  - **O1 held.** Van Vleck's arcsine law on the signs alone is within 0.00377 of the full-resolution ρ at every lag
    (root-mean-square 0.00194).
  - **O2 held.** The sweeps' route is within 0.00369 at every lag (root-mean-square 0.00192). It uses three pivots
    levelled on comparison bits, (x − m·y)·y < 0, with no division, no π and no trigonometric call, and ρ =
    a/√(a² + b²) from the Cauchy's centre and half-width.
  - **O3 held, with room.** The two routes differ by at most 0.00059. That is six times closer than either comes to
    Pearson's ρ.
  - **Reported.** The two routes' errors against Pearson's ρ rise and fall together with the lag: both are below it near
    lags 4 to 8 and above it near lags 11 to 14 and 21 to 24, by as much as 0.004. They share their departure because
    both read the pair's direction alone. Pearson's ρ weighs each pair by its size as well. Where the signal's law
    departs from elliptical (LGO), a direction read and a size-weighted sum part by that much; between the two direction
    reads there is almost nothing left. The calls: V one sine a lag, with π in it; S no transcendental call and no π, one
    root a lag, and 3 × (60 + a few) passes of bits.
  - **What it shows.** A correlation can be read from bits by sweeps and parallax: the pivot moved by comparison bits
    until it stands at the ratio's quartiles, the stage's centre landing on the regression slope. It gives the same
    number as the one-bit correlator radio astronomy uses, to 6·10⁻⁴, with no π where Van Vleck's law pays it at every
    lag. The price is named: the comparator needs both values, which a one-bit sampler has thrown away. From signs alone
    the way back is the angle's share of a half turn and pays π at that total (Sheppard 1899), and no rational route
    from the signs alone exists. A reproduction: Van Vleck's law (Van Vleck and Middleton 1966; Weinreb 1963) and the
    Cauchy ratio of correlated normals (Geary 1930; Marsaglia 1965). The reading, the correlation as a pivot set by
    sweeps, is the series'.
