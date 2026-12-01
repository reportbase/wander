# WOS: the ways of synthesis written as reads and kept writes

*1 December 2026. *Reads and Writes* §9 (R1346, R1348) lists the ways a sweep is synthesized into larger shapes and
says the read–write cycle is perhaps the form of most of them. It also gives its own test: "write each way out as reads
and kept writes and look for any part that is neither, the total in 'facings joined' the candidate". After RLY (R1356)
Tom said "yes" to running that test. Exact rational arithmetic throughout; predictions committed before any code.*

## What counts

Three parts are allowed. Anything else a way needs is "a part that is neither".
- **A read:** a pivot and a point picked give the slope s = v/h, a fraction of their coordinates. Reads compose by
  s ⊕ a = (s + a)/(1 − sa).
- **A kept write:** a finite record with no direction: a point's coordinates, a slope, a number; kept and read again.
- **A count:** a whole number of repeated steps.

Excluded, and counted if a way needs them: angles, trigonometric calls, π, square roots of non-squares, and limits.
The script keeps a tally of each. A way passes if it reaches its product exactly with every tally at zero.

## Known beforehand

- PTB (R1342): one pivot sees what is star-shaped from it; a U octagon is placed whole from four pivots.
- PYT, PYK (R1057–R1058): rational half-slopes compose exactly. Only the slopes 0, ±1 and the horizon close under
  repeated composition (Niven).
- BLD (R1009): composed reads of half-slope 1/m pass the horizon at a count N with 2N/m → π, never on it.
- WLK, ONE (R866, R878): a size in strides is a count plus a remainder read.
- CFH, PTB: silhouettes give the visual hull, the convex hull for a convex target.
- RLY (R1356): the relay is a finite cycle.

## Predictions

- **W1 (a new trace), finite.** Read s = 1/2 and keep it; read a = 1/3 from where the trace ended; compose. Gives 1
  exactly. Tallies zero.
- **W2 (a new pivot), finite.** Pivots (0, 0) and (1, 0). Each reads one slope to the point (3, 7), and the two slopes
  are kept. The point comes back exactly as (3, 7) from the two slopes and the step, a count of 1. Tallies zero.
- **W3 (more pivots), finite.**
  - A U octagon with corners (0, 0), (3, 0), (3, 3), (2, 3), (2, 1), (1, 1), (1, 3), (0, 3), read from four pivots
    outside it: (−2, −2), (5, −2), (6/5, 8) and (9/5, 8). The pivots were chosen by reasoning, before any code, so
    that each corner should be seen from two of them.
  - A corner is hidden when some piece of the segment from the pivot to it, between its crossings with the
    octagon's edges, has its midpoint strictly inside the octagon.
  - Each pivot sees a corner unless an edge blocks it (a rational test). Every corner seen from two pivots is placed
    exactly by W2's crossing.
  - Prediction: from the four pivots every corner is placed exactly. From any one pivot at least one corner is hidden.
  - Tallies zero.
- **W4 (silhouettes).**
  - (a) Finite target: the U's convex hull is the intersection of the half-planes along its hull edges, read as slopes.
    It comes back exactly from as many looks as the hull has edges. Tallies zero.
  - (b) A curved target, the unit circle: take n tangent looks at rational points of the circle, from half-slopes
    k/n′ evenly in [0, 1) over the four facings. The hull's area is rational for every n and greater than π, and falls
    toward π as n grows.
  - Prediction for (b): no finite n gives the area exactly. The area minus π is above 0 at n = 4, 8, …, 256, and the
    shortfall is the limit that a curved target needs.
- **W5 (a count of steps), finite.** A thing of breadth 3 read from a stride of 7/10: whole strides counted, plus the
  remainder read as a fraction of a stride. Gives 3 exactly: 4 strides and 2/7 of one. Tallies zero.
- **W6 (facings joined).**
  - (a) The join itself, finite: the quarter turn on half-slopes, t ↦ (t + 1)/(1 − t), the read t ⊕ 1. Applied four
    times it returns every t exactly (t = 0, 1/3, 2/5, −7/2). Four kept writes, tallies zero.
  - (b) The total, not finite: for half-slopes a = 1/2, 1/3, 2/3, 3/4, 1/5, no count n ≤ 200 of composed reads returns
    to 0 (Niven). Reads of half-slope 1/m pass the horizon at the count N given by BLD; 2N/m sits strictly above π for
    m = 2, 10, 100, 1000; and at no m is it equal to π.
  - Prediction: the join is a cycle; its total is a part that is neither, a limit.
- **W7 (the verdict).** Every way's product for a finite target (W1, W2, W3, W4(a), W5, W6(a)) is written as reads,
  kept writes and counts, with zero of anything else. The parts that are neither appear only where the target needs a
  completion: the round's total (W6(b)) and a curved outline's hull (W4(b)).
  - So the cycle is the form of every way, and what it cannot reach is a completion, whichever way asks for it.
  - This would correct one line of R1348: its sorting puts silhouettes among the ways "reached in finitely many steps",
    but for a curved target they are not.
  - *Killed* if any finite-target product needs a part that is neither, or if a completion is reached exactly by a
    finite cycle.

W1, W2, W5 and W6(a) are identities, so a kill there would be my code. What can fail is W3's visibility claim, W4(b)'s
direction, W6(b)'s Niven range and the verdict's sorting.

## Runs

### Run 1 (1 December; `runs/wos/wos.py`, output `runs/wos/wos-run1.txt`)

W1, W2, W3 and W5 not killed. W4 and W6 killed, and so W7, by my code: the tally counted 24 `log` calls, and they were
not in the constructions. They came from mpmath turning each rational area or count into a float to compare it with π.
That comparison is the check, not the way, and I had put it inside the tallied section. Everything else came out as
predicted:
- **W1:** ½ ⊕ ⅓ = 1.
- **W2:** (3, 7) back exactly.
- **W3:** every corner seen by two or three pivots and placed exactly; 5, 5, 2 and 2 corners hidden from each single
  pivot.
- **W4(a):** the hull back exactly from four looks.
- **W4(b):** hull areas 4, 10/3, 3.18759 …, 3.14177 at n = 4 … 256, all rational, above π by 0.858 down to 1.8·10⁻⁴,
  falling about fourfold a doubling.
- **W5:** 4 strides and 2/7 of one.
- **W6(a):** four quarter turns return every t.
- **W6(b):** no return within 200 counts for half-slopes ½, ⅓, ⅔, ¾, ⅕ (½ returns at 4); 2N/m = 4, 16/5, 79/25 and
  1571/500, all above π.

## Run 2: predictions (committed before the run)

The same predictions W1–W7, with the tally switched off while a result is compared with π (the comparisons are checks,
not parts of a way). Nothing else changes.

### Run 2 (1 December; `runs/wos/wos2.py`, output `runs/wos/wos-run2.txt`)

W4, W6 and W7 killed again by my code. The tally still counted 22 `log` calls. Post hoc: `mp.nstr`, which I called in
the printed lines outside the excluded section, makes 2 `log` calls each, and a float made from a fraction makes none.
The constructions' numbers are unchanged from run 1.

## Run 3: predictions (committed before the run)

The same predictions W1–W7. The tally is now taken only across each way's construction statements: a snapshot before
and after the lines that build the product, with every comparison and print outside it.

### Run 3 (1 December; `runs/wos/wos3.py`, output `runs/wos/wos-run3.txt`)

Nothing killed. Every tally is zero.

- **W1–W3, W4(a), W5 and W6(a)** come out as in run 1, every product exact from reads, kept writes and counts alone.
- **W4(b):** the hull of a curved outline, read by n tangent looks, has a rational area above π at every n, by 0.858 at
  n = 4 down to 1.8·10⁻⁴ at n = 256, about fourfold a doubling.
- **W6(b):** the round's total is never met by a finite cycle. No half-slope but 0 and 1 returns within 200 counts, and
  2N/m stays above π.
- **W7 not killed.** Every way's product for a finite target is a read–write cycle with nothing else in it. The parts
  that are neither (a limit, π) appear only where the target needs a completion, whichever way asks for it.

Post hoc, not predicted: the two completions are one number. The curved hull's area tends to the unit circle's, π, the
same total that facings joined need. So what no finite cycle reaches is the round's total, met by two ways.

What this corrects in R1348's text: silhouettes are not wholly among the ways "reached in finitely many steps". For a
polygon they are; for a curved outline they reach it only as a limit, and that limit is π. The split is by the target
(finite, or needing the round's total), not by the way. A reading, not ruled. Since R1360 it is in *Reads and Writes* §9.
