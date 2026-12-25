# BYT: a measured stream that holds a byte

*Plan, predictions and kills written 25 December 2026, before the run's script (Claude; Tom: "yes", to planning the
search for a measured stream that holds a byte). The code was checked free first (no `plans/byt-plan.md`, no
`runs/byt/`, no BYT in SPN or `docs/files.md`). Nothing above the "Runs" line is edited after a run.*

## The question

The chain left one item open from MBY on: whether any measured stream holds a byte. The cycle holds the depth its
stream's own first passages give (MBM, NTS), so the search can be made on the streams alone, before any cycle, and the
cycle run only to check.

## Worked first

**What a byte needs.** By the settled law n* = −¼ log₂ 6 − ½ log₂ σ, a depth of 8 needs a step per act of σ = 2^(−2(8 +
0.646)) = 6.2 × 10⁻⁶ of the stage or less, held for the cycle to settle, about 4⁸ = 65,536 acts. In a share read against
a median, u = (2/π) atan(x/median), a step of a fraction f of the amount is a step of f/π in u, so the amount must move
by less than 2 × 10⁻⁵ of itself per act.

**Every stream in the Jena file, measured from its own first passages** (MBM's n_m, from about 4,000 evenly spaced
starts, slot widths in half bits, a scratch run carried into the script): each column read against its median at 10
minutes, and the wind's direction round the ring. The deepest: pressure 6.24; potential temperature 5.17; air density
5.03; the rest 3.25 or less (humidity's pair 3.0 to 3.3, temperature 2.66, wind 1.65 to 2.10). Pressure moves 5.3 × 10⁻⁵
of the stage per act, eight times too much.

**One relation goes deeper.** The potential temperature is computed by the station from the temperature and the
pressure, Tpot = T_K (1000/p)^κ with κ = R/c_p ≈ 0.286. So the share of Tpot against T_K cancels the temperature
exactly, as NTS run 1's shared part cancelled, and keeps only the pressure's movement, times κ: a step a quarter as
large, ½ log₂(1/0.286) = 0.90 bits deeper than the pressure. Measured, n_m = 7.35, 1.11 deeper. It is a made relation,
the formula read back, and the cycle on it reads the pressure scaled.

So no stream here holds a byte. The search's answer, worked from the law, is that a byte needs a stream sampled finely
enough against its own movement: at a step of 6 × 10⁻⁶, which this file's 10-minute rows do not give.

## Measured

`runs/byt/byt.py`: the four deepest, pressure, potential temperature and air density each against its median and the
share Tpot/T_K, at 10 minutes; n_m from each stream's own first passages as above; RTM's moved-pivot cycle of NTS run 2,
the first tenth burned.

## Predictions

- **Y1 (each held to its law).** Each cycle's mean depth lies in [n_m − 0.5, n_m + 0.25].
- **Y2 (no byte).** No cycle's mean depth reaches 8; the deepest n_m + 0.25 is 7.60.
- **Y3 (the relation cancels the temperature).** The cycle on Tpot/T_K holds deeper than the cycle on the pressure, by
  the laws' gap to within 0.75 bits (the two bands together), and the gap is positive.

## Kills

Y1: the law from first passages does not set the depth on these streams; Y2: a stream holds a byte though its law says
it cannot, the law wrong at depth; Y3: the share of a made relation does not hold its formula's scaling.

## What it cannot show

One station's file; the relation Tpot/T_K is the station's formula, not two things in the world; a byte held on some
other stream is not searched for here. That a ratio cancels a common factor is classical.

## Runs
