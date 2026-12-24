# PBC: can a point stand between two counts?

*24 December 2026 (Tom: "yes, test the point between two counts"). R1812 on parts made by us. An internal document
(R1203). Nothing here is a ruling.*

## Why

ROF found quiet rings of fluid that go back and forth between two counts by themselves (`plans/rof-plan.md`). The
reading offered after the look was that the point stands between two whole counts, so the ring has none to rest at.
Here the point can be put where we like, so the reading can fail.

## What the law says, before any run

The ring is POB's: K moves by one when more than a share q of a block of n acts fails, up where the whole fails for
being read too coarsely, down where the parts fail for being read too finely. Where each failure's chance is just q
are the band's two ends. `runs/pbc/law.py` works the chances exactly, with four parts and a whole read in two slots,
so that K is small and one count is a large step.

Working it out already corrects the reading. "Between two counts" is two different things:

- **No whole count stands between the ends.** Below the lower end K goes up at nearly every block, and above the upper
end down. The count then has nowhere to rest, and goes back and forth like a clock. The more acts a block, the more
exactly.

- **Two whole counts stand between them.** Each holds. The ring goes from one to the other by chance, seldom, and more
seldom the more acts there are together.

- **One stands between them.** It rests there.

So R1812's last sentence, that a band whose ends stand less than one count apart is a point at any wait, may need a
word more: the ends can be that close with no whole count between them, and then there is no count to be the point.

## The predictions, written before the reads are drawn

Three settings: ends at 4.75 and 5.25, at 5.25 and 5.75 (as close together, moved by half a count), and at 4.5 and
6.5. Sixty-four rings each, half begun at 5 and half at 6. The bands are the middle 99% of 300 whole samples of the
same design drawn from the law (`runs/pbc/pbc.py bands`, `bands.txt`; R1668).

| | Prediction | Killed if |
| --- | --- | --- |
| P1 | One count between the ends: the ring rests on 5, 0.985 of the time at 10,000 acts, and its stays there lengthen with the acts, 2.3, 5.2 and 67 blocks at 400, 2,500 and 10,000 | under 0.97 at 10,000 acts, or the stays do not lengthen |
| P2 | None between: it never rests, half the time at each, and its stays shorten with the acts, 1.60, 1.15 and 1.01 blocks | either count has more than 0.52 at 10,000 acts, or the stays there pass 1.1 blocks |
| P3 | Two between: it goes by chance and without memory, whole stays at 5 at 1,600 acts spread 0.89 to 1.08 of their mean, and they lengthen, 6.2, 54 and about 1,200 blocks | the spread falls outside, or the stays do not lengthen |
| P4 | Clock and chance are told apart by the spread of the stays alone: under 0.15 with none between at 10,000 acts, over 0.85 with two at 1,600 | either fails |
| P5 | The law is right to its numbers: of the 54 numbers in `bands.txt`, at most 4 fall outside | 5 or more |

P1, P2 and P5 follow from the law, and only the drawing of the reads is on trial there. What the reading offered after
ROF is tried by P2 against P3: as it was put, a point between two counts and the ring going back and forth, it holds
of the first and is not needed for the second.

## Known beforehand

A thing pushed one way below a mark and the other way above it, by steps larger than the gap between, hunts back and
forth: known of thermostats and of controls that move by steps. Going by chance between two holding states is
Kramers's escape (1940). Neither is the series'. The reading of them in counts is not searched. Nothing here is
evidence about the world, water included, and there is no new number (R1698).

## Run 1, 24 December 2026: all five held

`runs/pbc/pbc.py`, `pbc.txt`; committed after the predictions (304cb81).

| | Outcome | |
| --- | --- | --- |
| P1 | Held | on 5 for 0.987 of the time at 10,000 acts; stays 2.35, 5.29, 69.8 blocks |
| P2 | Held | 0.499 and 0.501; stays 1.64, 1.15, 1.01 blocks |
| P3 | Held | spread over mean 0.99; stays 6.3, 54, 1,200 blocks |
| P4 | Held | 0.11 against 0.99 |
| P5 | Held | 2 of 54 outside, the shares at 5 and at 6 with none between at 2,500 acts, 0.499 and 0.501 where the bands end at 0.496 and 0.504 |

The two outside are one fact, the shares being more even than the law has them. The law's two chances are right to
four figures (`check.py`), but it takes the two failures as independent, and they go together by about 0.02, both
being read off the same last part. Whether that is the cause is not worked.

## What came of it

- **The reading holds, in one of two cases.** A ring whose ends stand close with no whole count between them has none
to rest at and goes back and forth, at nearly every block, and the more must fail together the more it is so. That is
the opposite of every other case in POB and here, where more acts together mean longer stays.

- **Going back and forth does not show it.** A ring with two counts that both hold does so too, by chance. The stays
tell which: even as a clock's, or spread as much as their mean.

- **Of the rings of fluid it says what to look at and no more.** No paper opened for ROF gives how even the stays are,
so which of the two those rings are is not known, nor that they are either.

- **R1812's last sentence needs a whole count between the ends.** As it stands it calls a point what, in one of two
cases, never rests. Wording for Tom to rule on: *A band whose ends stand less than one count apart is a point at any
wait if a whole count stands between them, and if none does the count goes back and forth.*

The rule that K moves by one a block is put in, and with it the clock's beat of one block. The streams are made by us
and are no evidence about the world. No new number (R1698).

**Ruled, 24 December 2026** (R1812; Tom: "yes, change the last sentence of R1812"): the wording above. Where this page
says R1812 lacks it, that was so when it was scored.
