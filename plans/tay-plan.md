# TAY: Taylor's Trinity yield, read in levels

*Plan, predictions and kills written 11 December 2026, before the table was fetched or any fit made (Claude; Tom: "what
about explosions", then "yes" to the three plans). Nothing above the "Runs" line is edited after the run.*

## The question

A strong point blast in air follows the Sedov–Taylor law, R = S(γ)·(E t²/ρ)^{1/5}: no length of its own, each instant
the last scaled up, the zoom (R226: another H is a zoom). In 1950 G. I. Taylor read the Trinity test's energy from
Mack's photographs of the fireball, radius against time. The run reproduces his estimate from his own table and asks
what a single standpoint has from the photographs alone, before any amount is carried in.

## Known beforehand

- Taylor 1950, Proc. R. Soc. A 201, 159–174 and 175–186 (I: theory; II: the 1945 explosion, Table 1: radius against
  time from Mack's photographs, LA-1027, 1947). S(1.4) = 1.033. Taylor's estimate about 17 kt (γ = 1.4).
- Sedov 1946; von Neumann 1941 (the same law, independently).
- The accepted yield: about 21 kt, revised to about 25 kt in 2021 (Selby et al. 2021, *Nuclear Technology*); the source
  is to be cited from the paper at run time.
- The law holds while the shock is strong; it fails late, as the overpressure falls toward the ambient.

## Keep the case

From one camera a radius arrives as a slope, R/d. The ratios R(t₂)/R(t₁) and t₂/t₁ need no distance, no unit and no
density: the exponent is had in levels. The energy needs amounts carried in: the radius in metres (the camera's
distance, the bridge Mack's scale supplies) and the air's density ρ. Name both where used.

## Data

Taylor 1950 II, Table 1, typed from the paper (or a reproduction checked against it, each value compared); the source,
its licence (a published table, quoted for scholarship) and the sha256 of the typed file recorded below "Runs".

## Predictions

- **T1 (ratios only).** The least-squares slope of ln R against ln t over the frames up to 15 ms is 0.40 ± 0.02.
  *Kill:* outside.
- **T2 (the zoom).** Rescaling R by any factor (metres, pixels, slopes R/d) changes no exponent and no ratio, exactly;
  only the energy moves, as the fifth power of the factor. Exact, a reading of R1613's one factor (V*/H): a wrong camera
  distance by a factor k costs the energy k⁵. *Kill:* not applicable (exact); recorded.
- **T3 (amounts carried in).** With ρ = 1.25 kg/m³ and S = 1.033, E = ρR⁵/(S⁵t²) per frame; the median over the frames
  to 15 ms is within 30% of 21 kt (1 kt = 4.184·10¹² J), and within 10% of Taylor's own figure. *Kill:* outside either.
- **T4 (median against mean).** The per-frame energies' median and mean differ by less than 5% (the frames' scatter is
  light-tailed); the late frames (> 15 ms), where the law is failing, pull the mean more than the median.
  *Kill:* median and mean over the early frames differ by more than 5%.

## What it would show

A reproduction of Taylor 1950 with the split named: the exponent, the scale-free part, is the read's in ratios; the
yield needs two amounts carried in, and a wrong one costs one factor, its fifth power. No new physics claimed.

## Runs

### Run 1, 11 December 2026 (Tom: "proceed")

Data: Taylor 1950 II, Table 1, 25 rows, from a course file (phys.uconn.edu, `trinity-test.data`, citing the paper)
checked row by row against a scan of the paper (homepage.physics.uiowa.edu, `Taylor50b.pdf`): every row agrees. Typed as
`runs/tay/taylor1950-table1.tsv`, sha256 `6ac9a6e3d8aaf999c353f2bac56d246cf9ece749cb73ec9a1c6d833a979e621a`; a published
table quoted for scholarship. From the scan: Taylor's K(1.4) = 0.856 (S = K^(−1/5) = 1.032), E = 7.14·10²⁰ erg, 16,800
tons at his 4.25·10⁹ J a ton (23,700 tons on his second estimate). Accepted yield: 21 kt (DOE); 24.8 ± 2 kt (Selby et
al. 2021, *Nuclear Technology* 207, arXiv 2103.06258). Script `runs/tay/tay.py`, output `runs/tay/run1.txt`.

- **T1: killed.** The slope of ln R on ln t over the 21 frames to 15 ms is 0.4260, outside 0.40 ± 0.02 (all 25 frames:
  0.4058). After the run, not a prediction: the first frame (0.10 ms, 11.1 m) carries it; without it the slope is
  0.3956. Taylor drew the 2/5 line and fitted only its height, so his table never claimed a fitted slope.
- **T2: holds (exact).** The slope is 0.426002906427 with R in metres, thirds of a metre or kilometres alike; only the
  energy moves, as k⁵.
- **T3: holds.** With ρ = 1.25 kg/m³ and S = 1.033 the median per-frame energy to 15 ms is 18.12 kt: −13.7% against
  21 kt, −26.9% against 24.8 kt, +7.8% against Taylor's 16.8 (+6.2% in his tons).
- **T4: holds as its kill reads; its second clause fails.** Median and mean over the early frames differ by 4.75%
  (under 5%). The late frames were predicted to pull the mean more than the median; they pulled the median more
  (median 18.12 → 17.36 kt, mean 17.26 → 16.83). The early mean is pulled down by the first frame's 4.28 kt.

So: Taylor's yield reproduced from his table, the exponent the read's in ratios and the yield needing two amounts; the
slope prediction killed by the first frame.
