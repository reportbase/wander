# POB: is a found K a point or a band?

*24 December 2026 (Tom: "yes, work on point or band"). The part of R1811 left open. An internal document (R1203).
Nothing here is a ruling. The streams are made by us and are no evidence about the world.*

## What is asked

TEK gave a point where K moves at every failure and a band where it moves only when failures pass a fifth of a block.
Turbulent flow between turning cylinders then showed that being shaken does not say which it will be: it is shaken
through and through and keeps 6 rolls or 8. So what does say?

## The reading, before the run

Point and band are not two kinds. A K in a band is not held for good. It moves when enough failures come together, and
that is only rare. How rare is told by two things: how likely one failure is, p, which the shaking sets, and how many
acts have to be taken together for a move, n. The chance of a move is about e^(−n D), with
D = q ln(q/p) + (1 − q) ln((1 − q)/(1 − p)), q the share of failures that moves K. (Classical: Chernoff 1952, Cramér
1938.) So after a wait of T blocks the band has worn in from both ends, to about where n D = ln T. What is left of it
turns on one number,

> ln T over n D₀,

D₀ being D where the two kinds of failure are equally common, the K where TEK's point stands. Well under 1, a band
that keeps its past. Well over 1, a point. So:

- the wait tells, and the same thing is a band to a short wait and a point to a long one;
- shaking tells only through D₀, and a large n outdoes it;
- n is how much has to go wrong together, so a thing whose count is held by many parts keeps its past, and a thing
  whose count is held by few forgets it.

It is one amount to another again, as a found K is.

## The run

TEK's parts and TEK's second rule. Four parts, a jitter s, the whole read in 8 slots, K moved by one when more than a
fifth of a block of n acts miss. Two pasts, one begun at each end of the band, run on for T blocks. What is left of the
band is the distance between them over the distance between its ends. Worked out first with the exact chances
(`runs/pob/predict.txt`), then drawn (`runs/pob/pob.py`).

| | Prediction | Killed if |
| --- | --- | --- |
| P1 | The two pasts stand where the walk says, in all fourteen settings | any is more than 5% off |
| P2 | The same shaking (.002), the same wait (1,000): n = 25 and 50 leave under a tenth of the band, n = 200 and 400 over four tenths | either fails |
| P3 | Shaken four times as much (.004), n = 1,000 keeps half the band; shaken a quarter as much (.001), n = 10 keeps a tenth | the more shaken is not left at least three times as much |
| P4 | At n = 100, waits of 100, 1,000 and 10,000 leave 0.59, 0.25 and 0.03 | any is off by more than 0.05 |
| P5 | ln T/(n D₀) over 2 leaves under 0.15, under 0.5 leaves over 0.4, for 4 parts and for 16 | any setting fails |

The short law is rough. Worked by hand it wears the band in too far (0.21 where the walk has 0.43 at n = 200), and it
nears the walk only as n and ln T grow together (0.36 against 0.90, 0.66, 0.46, 0.40). It says which way and about
when, and not how much.

## What is already known

This is a known law of physics in another dress. A small grain of a magnet keeps the way it was magnetised if its
volume is large and loses it if small, the time growing as e^(KV/kT) (Néel 1949), and whether it "keeps" depends on how
long one looks. No new number can come of it (R1698). What would be the series' is only the reading: that R1811's open
part is closed by the same kind of answer as the rest of it.
