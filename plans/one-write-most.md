# One write for a K that has a most

*Plan, 27 December 2026 (Tom, of the picks in `plans/open-cells.md`: "proceed"). Made-up moves, never evidence about
the world. Script: `runs/one-write-most/check.py`. Kind: a measure of what is kept or lost (R1864). Written and
committed before the script was run; the quick trial in `plans/open-cells.md` had been seen, so what it showed is no
prediction here.*

**The question.** With K at a most, the narrowest place is w = π/K, and the write's third clause fails for a thing
that moves little: home goes to and fro by w/2 for ever. A home that steps by shares (R1852) goes under that, but
gets lost for longer the longer the thing has rested. Is there one rule that does as the first page's write where the
places can be kept as narrow as home's step, and closes in where they cannot?

**The rule.** The first page's write, at its first count, up to the most. One thing is added. Where home's last step
was no more than w and the kept place is one of the two beside home, home does not go to that place's middle. It goes
toward it by its last step made larger by a share if the side is the same as the last, and smaller by a share if it has
turned (1.33 and 0.7, R1852's), and never past the middle. What is kept: home, its last step, the last side.

**What should follow by hand.** After a read home is never farther off than one narrowest place or half the place kept,
whichever is more, however long the thing has rested. And next places are the same by either rule, so the one
rule is the write with a most, with home knocked by no more than w/2 a read: it cannot run away if that does not.

**What would count against it.** r is the root mean square move.

1. At r of w/10 and less, by a bell's moves, a mean square miss over 1.3 r², at any most tried (2, 4, 64).
2. At r of 2w and more, a mean square miss over 1.05 of the first page's write's, on any law of move tried.
3. Between, a miss over 1.15 of the better of the two rules by themselves.
4. After any rest, a miss of more than one narrowest place by a steady move under w.
5. Steps that go on growing, for any of 300 laws of move.

## What came out

27 December 2026, `runs/one-write-most/check.txt`, 17 seconds. Four of the five held and the third did not.

| | Result |
| --- | --- |
| 1 | Held: 1.076 to 1.081 r² at w/100 and w/10, at a most of 2, 4, 64 and 1,024. |
| 2 | Held: the same to three places from 2w on, on five laws; for a thing that rests nine reads in ten, a little better at 2w and 4w. |
| 3 | **Failed.** Held for a bell's moves (1.09 at w/2) and for the thing that mostly rests, where it beats both. A steady move of w/2: 0.509 against 0.402, 1.27. A strict to and fro: 0.394 against 0.274 at w/2, and 0.243 against 0.122 at w, twice. |
| 4 | Held: 1.000 w at the most after rests of 40, 160 and 640 reads, where the step by shares alone is off by 2.9, 8.5 and 9.7. Going to the middle is never off by more than w/2. |
| 5 | Held: over 300 laws the steps' root mean square is at most 1.15 of the moves' and w together, no larger late than early. |

**By hand.** The rule steps by shares only where the thing is within w of home on the side it goes toward, and by no
more than w/2, so after it the miss is at most w. Elsewhere home goes to the middle, and the miss is at most half the
place. Either way a step in that case is no more than w/2, so the next places are w wide by both rules. The one rule
is then the write with a most, the thing having moved up to w/2 more than it did.

**Not claimed.** That 1.33 and 0.7 are the best shares, or that no rule does better between. That anything in the
world has a most to its K or goes so. Whether the rule was stated before was not looked up; a coder that goes from
places to a growing step is an ordinary thought. No new number (R1698).

## The wording on the first page

(Put in the same day; Tom: "yes, put them on the first page".)

In "Where K is not free to grow", after "the loss stops at the quantization loss of that most": "Home goes under that
if it steps by shares, and not to the middle, once its step is down to the narrowest place and the place kept is
beside it. The two shares are then put in (§5, "One write under a most")." In the table's row, the open cell: "What in
the world goes from the one way to the other. One rule does (§5, "One write under a most")."
