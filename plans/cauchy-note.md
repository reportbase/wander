# The Cauchy note: from a finite K to the Cauchy, in standard terms

*24 December 2026 (Tom: "yes, write the note for a specialist"). `papers/cauchy-note.pdf`, two pages, for a probabilist
to check. It asks whether the chain's step from a finite K to the Cauchy is known, since "new" rests on a thin search
(`plans/assembly-claims.md`). It uses none of the series' words and rests on nothing left open on the first page: it is
about one ratio.*

## What it says

- **The step.** A linear step g whose every orbit has 2K places, with the horizon half way round from home, is a turn by
  a part of π/2K up to one scale; that the exchange of a and b keeps the places sets the scale to 1.
- **(a) Many K.** The K places alike at infinitely many K leave only the Cauchy.
- **(b) One K, repeated.** At one K of 2 or more, a law unchanged by two steps, a turn of π/K, and by the K-fold handover
  is the Cauchy, with no density assumed. For K = 2: X, −1/X and 2X/(1 − X²) alike in law.
- **(c) One K and a third.** With a third member, the turns by π/2K in (a, b) and in (b, c) are enough for one K of
  2 or more.
- **What it does not say.** One K by itself does not give the law: R1819's and the first page's K places are said of every
  read, and a third is possible. That the step is linear is put in for a pair alone
  (R1686); with a third possible and K places on every read it comes out (R1819, R1830).

## What was found in writing it

- **The paper leaves out a condition.** §5 "Only the Cauchy" and C5.3 (R1649) say the Cauchy is the one law the handover
  leaves unchanged. That holds among laws with a density. Without one the handover alone also keeps all the weight at
  home, and laws like the one below. Put right in the paper on 25 December (Tom: "yes").
- **What puts it right.** With the turn by π/K beside the handover no density is needed, and at K = 2 that turn is the
  change of names, b/a to −a/b. So for a pair the change of names and the handover at K = 2 leave only the Cauchy. The
  reader saw that half the step was enough.
- **K equal shares and the handover are not enough.** The digits of the turn can lean on each other: each fair, the first
  two independent, and the law still not the Cauchy (the note's example at K = 2). It is the step that rules this out.
- **Two older papers stand nearer than any cited so far.** Arnold 1979: among laws with a density, 2X/(1 − X²) like X is
  enough by itself (from a search's summary of the abstract). Williams 1969: a characterization by, I
  believe, one turn that is not a rational part of π; the page came back empty and no source opened states it. If so, the small result "the only law
  unchanged by one fixed rational slope" (`plans/assembly-claims.md`) is a case of Williams's, by Niven.

## Checks

`runs/cauchy-note/check.py`, output beside it: cases only, no proof. A second Claude, briefed to break the note,
found no step wrong in the Proposition or in (a), (b) and (c). It sharpened (b), and its corrections to the wording of the
hypotheses are in. No mathematician has read it. That reader also holds (b) to be folklore for x ↦ Kx modulo 1, from
memory and with no reference, so expect "known" for an answer there.
Ten web searches (24 December), read as summaries, found the pieces and not the statements; two papers were read whole
through an agent (Okamura 2020; Chin, Jung and Markowsky 2019).

## Who to send it to

In `plans/to-do.md`. Sending it is Tom's.
