# SHN: a shock through the nest

26 December 2026. Tom: "Do both" (put the chain right, then plan a shock through the nest). The code was checked free
first: no `plans/shn-plan.md`, no `runs/shn/`, no "SHN" in SPN. Held with R1809, not ruled; nothing in the paper rests
on it. Synthetic data on the series' own model: it shows what follows from the premises and is never evidence about the
world.

## The question

BYT runs 7 and 12 found that a storm takes the cycle down several levels at once, and that the cycle carries the storm
for as long as its climb back lasts. FKP found that in the levels demo's nest every level finds its own K from its own
count, and that one criterion moved by the whole's own count holds the whole at its share. This asks what a shock does
to such a nest: after every level's K is knocked to 2 at once, how long does each level take to come back, in what
order, and does the handed criterion carry the shock after the levels are back?

## The test

`nested-levels.html`'s found panel, carried to Python (`runs/shn/shn.py`). Part 1 checks the carrying: the page's
mulberry32 and act, run as its `found()`, give FKP run 1's printed values for 4·4 and 2⁴ in the handed mode, to the
digits printed. That is a check, not a prediction, and it was seen before this plan (the port matched on the first try;
the reference strings typed into the check were wrong and were replaced with run 1's own).

Part 2: the same act, vectorised over 400 seeds with numpy's generator. The whole's K 8, q = 0.2, the nests 4·4, 4³, 2⁴,
2⁶ and 2⁸, both modes ("each to its own limit", each level's criterion q; "the whole held", one criterion q_h moved by
the whole's count). Settled for 8,000 acts, then every level's log₂ K set to 1 (K = 2) at once, the criterion left
where it is, and followed for 6,000 acts. Measured on the seeds' mean at each act:

- **T90** of a level: acts after the shock until its mean log₂ K is within 0.15 (about 10% in K) of its settled value,
  the mean over the 2,000 acts before the shock.
- **Overshoot**: the parts' highest mean log₂ K above their settled value.
- **Back**: acts until the parts' mean log₂ K, or the criterion's mean log₂ q_h, stays within 0.15 of settled for 300
  acts.
- **The whole missed** in the windows 0–100, 100–300, 300–1,000, 1,000–3,000 and 3,000–6,000 acts after the shock.

## Worked first, from the composition law

A level's miss chance is the composition law with its cap: p = E[min(1, |S|·K_above/π)], S the sum of the m lumping
errors, each even over a place of width π/K. It depends on m and K/K_above alone. The whole's, with the errors of all
N_L lumpings at every level summed as a bell: p_w = E[min(1, |Z|·σ·K_top/π)]. A level's log₂ K moves up 0.25 p and down
0.25 (1 − p) q/(1 − q) an act, as the page has it; in the handed mode log₂ q_h moves down 0.1 p_w and up
0.025 (1 − p_w). Iterated on the means (`meanfield` in the script, printed as the "law" row beside each run), this
gives:

- **Each to its own limit: a level adds a fixed time, not a fixed factor.** In K, a level's climb is first order:
  dK/dt ∝ (K_above · const − K), the time constant 1/(0.0625 ln 2) ≈ 23 acts at q = 0.2. Each level aims at a target set
  by the level above, so the levels come back top first, each about 29 acts after the one above. T90 is 54 acts at the
  top (51 with fours), and at the parts 89 at depth 2, 122 at 3 (fours), 152 at 4, 209 at 6 and 267 at 8. Depth 8 over
  depth 4 is 1.76. This is not BYT's climb: there a level is won by credits of 1/W(n), and W about quadruples a level, so
  each level takes about four times the one before. The found staircase moves log₂ K at a steady rate.
- **The whole held: the criterion carries the shock.** The shock makes the whole miss often (0.33 to 0.66 over the first
  100 acts), and each miss pushes the criterion down. The law has it fall from 0.155–0.166 to 0.039 at depth 2, 0.019 at
  3, 0.017 at 4, 0.0066 at 6, and to its floor, 0.005, at 8. A small criterion takes a level down slowly and up as fast
  as ever, so the levels climb past where they settled: the parts' log₂ K overshoots by 1.92 at depth 2, 3.39 at 3, 4.14
  at 4, 6.68 at 6 and 7.95 at 8 (K 2⁸ times too fine at depth 8). Meanwhile the whole misses far less than q: 0.13,
  0.082, 0.074, 0.045, 0.042 over acts 100 to 300. The criterion climbs back at most 0.025 an act and is back after
  302, 367, 378, 448 and 474 acts; the parts after 359, 438, 461, 638 and 747, against 89, 122, 152, 209 and 267 with
  each level to its own limit (2.8 to 4.0 times as long).

## Predictions

- **S1 (a level adds a time).** With each level to its own limit, the parts' T90 at depth 8 over depth 4 is between 1.4
  and 2.5 (law 1.76; a climb that took four times as long a level would give about 16; the band a choice).
- **S2 (the law's times).** With each level to its own limit, every level's T90 is within 40% of the law's (the line a
  choice; FKP found the staircase a few percent above the law at each level).
- **S3 (the parts overshoot).** In the handed mode the parts' mean log₂ K rises more than 1 above settled at every nest,
  and at depth 8 more than twice as far as at depth 2 (law 1.92 to 7.95).
- **S4 (the whole held too well).** In the handed mode the whole misses under 0.15 over acts 100 to 300 at depth 3 and
  deeper, and under 0.2 at depth 2 (law 0.042 to 0.082, and 0.13).
- **S5 (the criterion carries it).** In the handed mode the parts come back more than twice as late as with each level to
  its own limit, at every nest (law 2.8 to 4.0), and the criterion comes back within 40% of the law's time (the line a
  choice).

## Kills

S1: a level costs a factor, not a time, as BYT's climb does. S2: the law's mean field does not give the found
staircase's times. S3 or S4: a criterion moved by the whole's count does not carry a shock past the levels' own return.
S5: the parts come back when their own limits do, the criterion no slower.

## What it cannot show

The series' own model; the staircase's steps, the criterion's steps and floor, the start, the shock (every level to 2 at
once, the criterion left) and the whole's K are put in; q is chosen. That a nest of cycles carries a shock in its
criterion says nothing of whether a thing does (R1809). First-order cascades, staircases and loops with a slow outer
setting overshooting are classical (control theory; Levitt 1971); what is asked is only what the found nest does.
