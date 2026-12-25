# Can home run away when an answer only leans?

*25 December 2026 (Claude; Tom, asked whether to work out whether home can still run away when an answer only leans:
"Work out the lean"). Exact mathematics and streams made for it, so no predictions were written. The sentences offered
are on the first page since the same day (Tom: "Add the sentences"). `runs/leaning-clause/check.py`, twelve seconds.*

**The answer.** Not if the lean has a width of its own, the same however narrow the places are. It can if the lean
goes with the places, the place next door being kept as often at every width, and the places are as wide as home's
last step. Places narrow enough beside the step mend that, unless answers go very far wrong.

## The argument

*A wrong answer is a right one about another point.* Let e_n be the gap from the thing to the place kept at read n, 0
where it is the right one. The kept place is then the right one for the point y_n = x_n + e_n. Home follows y, whose
moves are m + e_(n+1) − e_n. R1862's bound asks nothing of the moves, so home's steps are, root mean square, at most
C(√M + 2ε), ε being the root mean square of e, and C = 3/(1 − F/2), or 1/(1 − F) for F under 1. That is 6 by the whole
step and 2 by the half.

*A lean of its own width* has an ε that the places do not change, so that is a bound. *A lean that goes with the
places* has e no more than λw, say, by the root mean square, and w is at most F times the step before. So ε is at most
λF times home's own steps, and the bound says something only if 2CλF is under 1.

*Said straight.* The next step is at most the move, what the last read left and what this one leaves. Let what a read
leaves be at most ε + κw, root mean square, wherever in its place the thing is. Then home's steps are at most (√M +
2ε)/(1 − 2κF), if κ is under 1/(2F). For a certain answer κ is ½, and this is the argument of "Half the last step".
For F = ½ what a read leaves has to be under one whole place.

*Next door.* With the place on either side kept with the chance p/2 each, and the thing v of the way through its
place, the mean square left is (v − ½)² + p, in places. So κ² = ¼ + p, and by the half home cannot run away for p
under ¾. The right place is kept more often than either next door for p under ⅔.

## What was computed

The largest p, and the widest bell q in places, at which a still thing's mean square step still shrinks:

| Places, in home's last steps | next door, p | any part up to it, at worst | a bell, q places wide | the bell, proved up to |
| --- | --- | --- | --- | --- |
| ½ | always | always | 1.38 | 0.94 |
| ¾ | 0.85 | 0.78 | 0.90 | 0.58 |
| 1 | 0.50 | 0.38 | 0.65 | nothing |
| 1¼ | 0.28 | 0.19 | 0.49 | nothing |

Past the 0.50 at the whole step home still closes in nearly always, up to p = 0.80, by the mean of the log and not of
the square. Then its steps have no bound in moves, and only the ring stops them.

On the ring, with moves of 0.001 and K whole: at the whole step and p = 0.4 home's steps are 2.6 moves, at p = 0.6
they were 17 and 28 in two runs, and by a bell one place wide about 300. By the half those are 1.2, 1.2 and 1.5. One
answer in ten anywhere on the ring gives about 800 at every part. A lean that falls as the inverse square, counted in
places, gives about 90, 16 and 6 to 10 at the whole step, the half and a quarter.

## What this offers the first page (added)

The first clause says a place is kept "for certain or only more often than another". With the third clause that is not
enough to keep home from running away. A sentence for the paragraph on answers that lean:

> Home still cannot run away if the lean has a width of its own. If the lean goes with the places, so that the place
> next door is kept as often however narrow they are, it can, and the places have then to be narrower than the step.

## Not claimed

Which kind of lean a thing in the world has: that is the thing's, and nothing was looked for. That this picks the
half: how narrow is narrow enough hangs on the lean. That it is new: signal coding knows wrong digits in a width that
follows the last value (its "channel errors"), from memory, and its proofs were not looked up. The thresholds are for
leans alike on both sides. Three members were not worked. No new number (R1698).
