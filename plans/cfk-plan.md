# CFK: a cycle finding its own K

24 December 2026. Tom: "back to the cycle"; "plan the cycle finding its own K". The code was checked free first: no
`plans/cfk-plan.md`, no `runs/cfk/`, no "CFK" in SPN or `docs/files.md`. Held with R1809, not ruled; nothing in the
paper rests on it.

## The question

A cycle that reads the thing again, one bit finer than it wrote and about the kept slot's middle, tells exactly
whether its last write held (`plans/written-levels.md`, "A cycle's own leftover"; `runs/written-levels/leftover.py`).
So a cycle can count its own misses with nothing outside comparing. Can it find the K its writes need from that count
alone? Tom, of aggregates (R1804): "aggregatsions must discover a J that is small enough that makes larger
aggregations even possible."

## The argument, written before the script

The thing is a composed whole, as in snapped headings: m parts, each turn kept at the parts' K and composed, the whole
kept at the whole's K, Kw. Each act a new whole is written and read again at 2Kw about the kept middle; the leftover
lying in a slot by home is a hold, else a miss. The cycle moves its K by its own count: after a miss one step finer,
after a hold a quarter step coarser (a step a quarter of a bit, a factor 2^(1/4)). Such a staircase settles where
misses are a fifth of the acts, the rule's ratio 1/(1 + 4), and that criterion is the rule's, set by the steps, not
the world's: the up-and-down method is classical (Levitt 1971, a transformed staircase in psychophysics; Robbins and
Monro 1951 for stochastic approximation), not searched further.

Where it settles follows from the held chain (R1804, `plans/written-levels.md`): composed parts carry m·J, the whole's
error a sum of m lumpings of width w_p, so its spread is √m · w_p/√12; for a spread small against the whole's slot w_w
a write misses with chance about √(2/π) · √m · (w_p/w_w)/√12 = 0.230 √m · Kw/Kp. A fifth missed gives
Kp ≈ 1.15 √m · Kw, the held 1.16; a tenth gives about 2.3 √m · Kw: the constant goes as 0.23 over the miss rate, the √m
not. Turned round, with the parts' K fixed by the thing and the whole's K the one moved (coarser after a miss, finer
after a hold), the cycle finds Kw ≈ Kp / (1.16 √m): K flows up, the whole's K found from the parts'.

## Measured

Python, numpy, floats (K moves through whole numbers that share no common multiple). Turns even within a third of a half
turn either way, as `snap-path.html`. 4,000 acts a setting, five seeds; the K found is the geometric mean of the K used
over the last 2,000 acts, then the mean of the five. Each act the cycle's own count (the leftover by home at 2Kw) is
also set against the true slot.

## Predictions

- **F1.** Parts' K moved, a fifth: for m = 4, 16, 64, 256 and Kw = 8 and 16, the K found is within 10% of 1.16 √m · Kw.
- **F2.** The K found grows as √m: the slope of log K against log m (m = 4 to 256) lies between 0.45 and 0.55, at each Kw.
- **F3.** Parts' K moved, a tenth (a ninth of a step coarser after a hold): the K found over √m · Kw is within 15% of 2.3,
  every m and Kw of F1.
- **F4.** The whole's K moved, the parts' fixed at 64, a fifth: for m = 4, 16, 64, the Kw found is within 15% of
  64 / (1.16 √m).
- **F5.** In every act of every setting the cycle's own count agrees with the true slot (an identity, by
  `leftover.py`; a check of the script, not of the argument).

## Kills

F1 or F2 killed: the cycle does not find the held rule's K from its own count. F3 killed: the constant does not go as
0.23 over the miss rate (the linear law fails). F4 killed: K does not flow up when the whole's K is the one found.

## Runs
