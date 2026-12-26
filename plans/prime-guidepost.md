# The primes as a guidepost

23 December 2026. Tom: "maybe primes are a guidepost and we adapt to what it tells us"; "could be the reverse, what
relation space is needed to create the primes"; "maybe primrs can be used to help model the relation space for every
thing to click into place"; "Lay out the map".

A map of what the series' premises do with the arithmetic of the primes, from R1775 to R1799. It is a plan, not a
ruling: it records no new result and changes nothing in the paper. Each row names the ruling that holds it and the
check that runs it.

## The discipline

The primes are the one part of this account the series did not make and cannot tune. That is what makes them worth
testing against, and it holds only as long as they are tested against and not aimed at.

- **Forced by the premises:** the primes confirm it, and agreement is evidence.
- **Left open by the premises:** the primes may pick it, and the paper says that they did.
- **Not reached, or forbidden:** record the limit. Do not add machinery to get past it. The limit at 3 (R1789) and the
  half points at eight (R1793) were both kept as limits, and both turned out to say something.
- **Counted, not made:** the primes are already there in the whole numbers. A prime is a K-fold that does not factor.
  What a relation space decides is which primes it can count, and how (R1790). Do not say where primes are "made" or
  "created".
- **Classical, read in the series' terms:** every result below is classical. The reading is the series', and no new
  number is claimed (R1698).

## The map

| What | Premises | What the primes say | Ruling | Check |
|---|---|---|---|---|
| Whole numbers | put in, in saying a count K; between one whole K and the next no map keeps the composition | agree | R1879; §6a, "What the composition allows of K" | §6a (33,744 cases); `runs/read-alone/whole.py` |
| Thumb 1 | forced: naming a as b turns t into 1/t, and only 1 stays put | agree: fractions factor one way, four exact points | R1761, R1785, R1787 | `runs/prime-share/exact-points.py`, `thumbs.py` |
| Prime shares | forced: a prime share is one relation that is not two composed | agree: the Gaussian primes | R1775 | `runs/prime-share/check.py` |
| Which primes split | forced: the quarter turn is the horizon, and a prime splits where its ring holds it, 4 \| p − 1 | agree | R1776, R1777 | `no-share.py`, `horizon.py` |
| The nexus | forced: the eighth turn, of length 2 | agree: 2 ramifies, and is a square at 8k ± 1 | R1778, R1779, R1781 | `nexus.py`, `two.py`, `two-nexus.py` |
| The orientation at 2 | forced: it has nothing to hold there, since −1 = 1 | agree | R1782 | `orientation-two.py` |
| 3, and the sixth turn on the line | not reached: no relation is a sixth or twelfth turn | 3 is counted only at the prime | R1789 | `three.py` |
| Each prime q | forced on the stage: q's turns are the edges of its slots, the shares the q-fold sends home, laid at cost q − 1 | agree: √±q is q's turns summed, or q's edges multiplied; the p-fold keeping it is reciprocity | R1790 | `turns.py` |
| The half point at three parties | forced: renaming is a turn there, prefers no party, so has length 1 | agree: Hurwitz, one way to factor, 24 turns | R1791 | `runs/pair-three-parties/half-point.py` |
| 3, at three parties | forced: the renaming is the sixth turn | agree: both of 3's turns are held | R1791 | `half-point.py` |
| Composing sizes | forced by the classical theorem: 1, 2, 4, 8 parts | — | R1792 | `eight.py` |
| The half points at eight | forbidden: seven ways, cycled by renaming, so choosing one prefers a party | they ask for them: 240 turns, one way to factor | R1793 | `gap-eight.py` |
| Why three | forced: the one count where renaming is a turn and the turns are relations | — | R1794 | `why-three.py` |
| Two | forced: of two, three and four parties, the one count with a handover that keeps the stage | — | §3, "For n parties" | `plans/pair-three-parties.md` |
| Members packaged | forced: they add, n − 1 relations of two | nothing to say | R1795 | `runs/prime-share/packaging.py` |
| Reads one inside another | forced: they multiply; in order for any factoring, in no order only over parts that share no factor | agree: the Chinese remainder theorem, finest at prime powers | R1795 | `packaging.py` |
| Which K | not reached: whole and 2 or more, and nothing in the stage or the paint picks one | they price naming the edges, φ(K), not telling the slot | R1796 | `runs/which-k/check.py` |
| Primes at three parties | forced: every prime splits, odd p in p + 1 ways, 2 in one | agree: the ways are the shares at p; factoring one way in a chosen order | R1797 | `runs/pair-three-parties/primes.py` |
| The relation's sign | not reached by a read: (a, b) and (−a, −b) are one place | — | R1798 | `runs/unseen-sign/check.py` |
| Laws past the quadratic | reached where they commute: the turns, a prime's place on one ring | agree: Kronecker–Weber; the rest ask how a prime is a length, a² + 27b² for x³ − 2 | R1799 | `runs/prime-share/beyond.py` |

## The pattern

- **The line counts what its turns allow.** It has exact eighth turns and no others. So it counts −1, 2 and −2 by
  itself (R1779, R1790), 3 only halfway (R1789), and every other prime at the price of laying its slots (R1790).
- **Each size of party has its own relation to the nexus.** At two, the nexus is a relation (length 2) and renaming is a
  mirror. At three, renaming is the nexus, a turn of length 1 (R1791). At seven, renaming is no relation, and the
  primes' clean order would prefer a party (R1793).
- **Two and three are special for different reasons.** Two alone keeps the stage under the handover. Three alone has
  the nexus as a turn (R1794). The series' stage is the pair's, and its nexus at three is the renaming.
- **Where the premises stop, the primes still have something to say.** That is where the limits are: 3 on the line,
  the half points at eight.

## What the primes changed (R1800)

23 December 2026. Tom: "What the primes changed"; "Add and record".

No premise. Over R1775 to R1799 no premise was added, withdrawn or moved; each result came out of something already put
in (the half point from no party preferred, the four exact points from the thumb at 1, the turns from relating).

- **Seen to hold:** three parties have the nexus as a turn, the renaming at length 1 (R1791, R1794); the slot is told
  with no angle at every K, not only at 2ⁿ (R1795, R1796); the sign is the record's (R1798).
- **Limits, kept:** 3 on the line (R1789); the half points at eight (R1793); which K (R1796); a read telling a
  three-party turn apart (R1797); the laws that do not commute (R1799).
- **Left as they were:** the stage, the linear rule, the thumb at 1, the handover, the pair.
- **What the agreement is:** about the mathematics, not the world (R1652). The primes are counted, not made (R1790),
  and give the series no origin of its own and no new number (R1698).

All twenty checks rerun and the same (`runs/prime-guidepost/reproduce.sh`, about 2.5 minutes).

## Open, roughly in order of promise

1. **Packaging.** Answered (R1795): members packaged add, and the primes say nothing of them; reads one inside another
   multiply, and split in no order exactly over parts that share no factor, finest at K's prime powers, one way.
2. **Which K a read uses.** Answered as a limit (R1796): nothing in the premises or the primes picks it; φ(K) prices
   naming the edges, and the slot is told by signs at every K. K is the thing's, told where two routes agree.
3. **The laws beyond the quadratic.** Answered as a limit (R1799): the turns count every law that commutes, each
   told by a prime's remainder on one ring; a law that does not commute, x³ − 2's, is told by no ring and asks how a
   prime is a length, a² + 27b². Past that is the Langlands program, open classically.
4. **The three-party primes.** Answered (R1797): every prime splits, each odd prime p in p + 1 ways, one for each
   share at p; a split prime is a turn of the directions over p; a length factors one way once the order of its
   primes is chosen. That a read tells such a turn apart is not shown.
5. **A sign the reads don't see.** Answered (R1798): no read tells it; it is the record's, two crossings of the join
   on the line, and at three parties told by a record of the directions in steps under a half turn. Spin stays out of
   the paper (R1794).

## Wording

- "Counted", not "made" or "created" (R1790).
- Do not say this explains why space has three dimensions (R1794).
- The six-point stage and the sixth turn on the line are not the series' own (R1787, R1789).
- At eight, say "forbid", from "no party preferred" (R1793).
- Say the primes showed what the premises hold, never that they added, forced or moved one (R1800).
