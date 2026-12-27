# Section 5's passages on the write, read cold

The fourth read, of the whole section after the cut of 27 December 2026, has a page of its own:
`plans/section-5-cold-4.md`.

25 December 2026 (Tom: "yes, read section 5 cold"). A Claude that had not seen the work read the first page and §5
from its start through "The handover" of *Reads and Writes*, and worked the numbers again. The points below were then
checked in the paper, by `runs/section-5-cold/check.py`, or by a search. All the repairs below were made the same day
(Tom: "yes, fix them all"), and where a row speaks of the first page it is of the page before R1854.

**What holds.** The algebra: every figure in "What the next read is", "The loss is the steps still to come", "A turn gone
through again", "A home that is drawn", "A ridge", "What no range costs" and "The handover" came out again. So did the width
rule, the step (s + m)/2, the grain's and the layer's numbers.

## The main one: m is two sizes

In "One rule for the step" and on the first page m is the *most* a thing can move between reads. In "A thing that wanders",
"What could fit the step", "A grain of dust" and "An answer that leans" it is the *spread* of its moves, the root mean square.
No one step is best in both ways. For a thing that moves evenly by up to 1 either way, just after a read:

| Home's step | Off, root mean square | Off, at the widest |
| --- | --- | --- |
| The most it can move, 1 | 0.577 | 1 |
| The spread of its moves, 0.577 | 0.394, as the whole record does | 3 seen, and no bound |

So the rule on the first page does as well as the whole record *at the widest*, and not on the mean. "Home and its last step
tell the thing as closely as the whole record would" says more than is so. With m at half a slot the rule's step gains
nothing on the mean, 0.289 as reads that stand alone give, and the 0.197 in the paper is the other step's, by which home
is now and then more than a slot out. R1845 and its short lines have the two senses told apart in part already.

## The rest

| Where | What is wrong | Repair |
| --- | --- | --- |
| First page, the step | A leaning answer is allowed by the first clause, and the third clause's step fails for it on a thing that holds still, as §5 says further on. | Say the third clause is for a sharp answer, and point to the paragraph on leaning. |
| "Or the thing gives the size" | "That is the best such a home can do" is so if only home leans. If both do, as two alike would, a hop 0.41 as long does better by a sixth. The plan says so, and the paper dropped it. | Say it. |
| "A grain of dust" | "A grain between the planets is met by two streams." In sunlight that is not what mostly charges it: light knocks electrons out, and grains there stand at about +5 volts (a review of Cassini's dust instrument, arXiv 1802.04772, and others, as a search gave them). The grain described is one in a plasma out of strong light. | Say that. The step and the leaning stand. |
| "A layer that breaks" | In a long piece the pull can be level over most of its length, and flaws choose the break. The plan says so, and the paper leaves it out. So the clean halving is of pieces short enough, or a drag strong enough, for the pull to peak at the middle. | Add the plan's sentence. |
| The passage that opens the search | "The next four passages ask one thing … They find it done once." Passages have come in between since, and the one that finds it is the sixth. | Name them. |
| First page's table, "A place kept, and the next read not taken from it" | It leaves open what in the world makes a next read start from what was kept. The grain and the layer do. | Point to them, and leave open what does it in general. |
| "What could fit the step" | The step told is 1.26 off *before* a read, and 0.77 *after* one. The same step has both numbers in two paragraphs, unmarked. | Say which. The pushed piece's 0.32 is after; before, it is 1.05. |
| "A grain of dust" | "Stays within 18 steps." 18 is the root mean square, and it is farther out about 31 times in 100. | "Stands about 18 steps off." |
| "One rule for the step" | A fixed step "may take 512 to come up with the thing" if it holds still. One going the same way by m a read is never caught. And "within 3m" is a width, so home is within 1.5m. | Say both. |
| "One pair, two uses" | "Only under the Cauchy is the next read's structure the same again" is so of this handover. Two buckets have a handover of their own that keeps them. | Add "by this handover". |
| Throughout | s is home's step and also b/a. g is a count of goes and also a lean. | A line where the step comes in. |
| "What no range costs" | The handover "only takes fewer reads" for K above 2. At 2 the two take as many. | Say it. |
| Order | The grain's rule for a leaning answer is used in "What could fit the step" before it is worked out. | Give the formula where it is first used. |

Two of these are about the world and both were stated too widely, the grain's and the layer's. None changes a ruling's
main claim. Of the rulings, R1845, R1847 and the first page need the words "at the widest" where the whole record is spoken of.

## Read cold a second time

The same day, after nine more passages from two sessions (Tom: "Read section 5 cold"). Another Claude new to the work
read the first page and §5 from its start to "A layer that breaks". Its findings were checked before anything was
changed, and all the repairs are made.

| Where | What was wrong | Repair |
| --- | --- | --- |
| "Half the last step", why the loss is f²M/12 | It was called exact for a thing spread evenly over its place, and the reason it is not quite met was put down to the spread. The spread over all places together can be even and the loss still be more: in the places nearest home the thing lies toward home's side. | Say "whichever place was kept", and give what comes out instead for a width that does not change and moves wide against it: f²M/(12 − 2f²), M/10 at 1 and M/46 at ½ (exact; `runs/section-5-cold/second.py` meets it to four places). |
| "K from home's last step", 0.086 to 0.145 | 0.145 was the rounding of the widths in one script. With nothing rounded but K that law gives 0.109. | 0.086 to 0.122. |
| "A step that grows" against "Home as a wall" | The grain of dust was given the kept push in one and not in the other. | What it keeps is its steps and not a push. |
| "Home as a wall", 2.6 and 2.4 σ | The same case had 2.4 σ in the passage before. The contacts were set twice as far apart in the second script. | Run again as close as the first: 2.4 with all kept and 2.2 with one part in 100 lost. The conclusion stands. |
| "It cannot run away" | Its two conditions are lifted by "A part that is not fixed", and nothing said so. The bound for any ratio under 2 was argued twice, the first time loosely. | Point to it, and keep the one argument. |
| "All the places have to be there" | "The first grows without end" read as if the mean of ten did not grow. | Both grow, to about 190 M and 10 M. |
| s, d and T | s was a place's width once, d the step in three passages and the distance in the rest, T a ratio and a count of reads. | s the step, d the distance, w a width, T a count of reads, t the ratio. |
| "Marks of its own making" | "The ratio 1 at K = 2" contradicts a K that doubles; sand's 0.625 was never said; an "after a read" and a "before a read" of one case stood side by side unjoined. | Reworded, each. |
| Order | The rule and the search in the world took turns, and the grain and the layer were used 150 lines before they were told. | The rule first, then the world: the ripples, the marks, the growing step and the wall now follow the layer. The opening of §5 says which passage asks what. |

## Read cold a third time

26 December 2026 (Tom: "read section 5 cold"), after R1854 to R1880 had put new passages into §5 from more than one
session. Another Claude new to the work read the first page (lines 36 to 230) and every line of §5 (2036 to 3236), and
worked the numbers again with scripts of its own. All of it is repaired since ("What was done", below). "Checked" says what this session
confirmed against the paper and the scripts before listing it; "the reader's" marks a point taken on the reader's work
alone.

| Where | What is wrong | Repair offered | Checked |
| --- | --- | --- | --- |
| "What the vantage has" | "The capacity gives the rest … so the map the ring lies evenly on is the Cauchy", by the turn being "densest at its centre". R1878 (the same day) says never that the K places make the map: it comes with them. The chain just below was put right by R1878 and this passage was not. | Say the Cauchy comes with the ring and its steps, as "The map" does, and give "densest at its centre" as §3's picture. | Read against "The map" and R1878 |
| "How much of the record is enough", "One rule for the step" | "The whole record" is two estimates. In "One rule" home stands at the middle of all the record tells (exact), which leaves 0.577 m for even moves; in "No one step is best both ways" "a step of σ leaves it 0.394 m, as the whole record does", which is the record's best guess by mean square. `runs/section-5-cold/check.py` computes the two steps, not the record. | Say which use of the record each figure is: the middle of what it allows, or its best guess. | The check script read; the reader's simulation 0.580 m and 0.399 m |
| "The width by many steps" against "Half the last step", *Why* | "A width that hardly changes mends what broke the band of a twelfth to a ninth, since a thing spread evenly over its place then stays so (exact)". *Why* gives M/10, not M/12, for places that do not change, and the table's own row for the mean of 10 steps gives 0.099 to 0.113. The evenness held is over all places together, not within the place kept. | Say the width gives only the evenness over all places, and that the loss is then about M/10. | Both passages and the table read |
| "When the thing has gone a place" | Home "goes that one place", to an edge, and "its step is one of the K steps". The first page's clause 2 has home go to the middle of the place, its step "not one of the K". The passage names only the kept clause as changed. | Say clause 2 is changed too, here and in the first page's row. | Both read |
| "What could fit the step" | "Closes in without end, but by 0.13 of a bit a read on the mean": `runs/fit-step/check.py` measures it between reads 10 and 40. Further on it is about 0.18. | Say "over reads 10 to 40", or give 0.18. | The script read; the reader's j.py run again here: 0.182, 0.181 |
| "The join"; the chain's "The ring (shown)" | Stepping on from a place comes back to it, but that shows each orbit closes, not that one ring goes through all K places. | Add that every place is reached from home, or say "each orbit is a ring". | Read |
| "Two writes, two questions" | 0.63, 0.14, 0.04 after 10, 100, 1,000 reads, "falling as one over the root": 4.5 times from 10 to 100. | "Falling, in the end, as one over the root". | Arithmetic |
| "What the world gives two reads" | "D is about 1.9μ²" for a lognormal paint, with no spread given; D depends on it (the reader: 1.93μ² at spread 1, 7.5μ² at ½, 0.45μ² at 2). | Give the spread, 1. | Read; the figures the reader's |
| First page, "Nor can home run away" | "The worst found was about three times (computed)" points to §5, where no such figure is. | Put it in §5 or drop it. | grep |
| "With three members the cycle is still a pair's" | t² to 1 is given for three members, and the rule after it gives t^(n − 2), t at n = 3; t² is for turns of three members, directions of four. | Say which. | The reader's |
| "The cycle closed, with no ledger" | Slopes ±(√2 − 1) for K = 8's two slots by home hold with slots laid on both sides of home, which "The same on both sides of home" limits to the passages before. | Say the page lays them on both sides. | The reader's; tan(π/8), tan(π/16) |
| "How much a write takes" | "Freed" is not defined, and the K = 8 statements do not square. | Define it by a count of acts. | The reader's |
| "From the single vantage", the premise; "What the vantage has" | "No size" is put in there; the first page gets it from no member being preferred. | Say which. | The reader's |
| The first conjecture | Used for times round held only as a record (the chain, "What a row takes"); stated as the join connecting reads and writes. | Point to "A second ratio", where the two are tied. | The reader's |
| Smaller | Two angle measures in "The loss is the steps still to come" and "Ring and circle"; why K never leaves 2 from 1.6 (round(4/f)); "in four alike, exactly" in "What the next read is"; "a strict to and fro" undefined, its column mixing two measures; "never over six times … and by the half never over twice that"; 1.09 to 1.24 M explained only two passages on; "the fortieth" doubling's interval; the continuum given a "last" and "next"; the opening guide's order; "an eighth of the step's square" with no pointer to §3; s, σ, r, e, w, q each for two or more things. | One line each. | The reader's |

**What held** (the reader worked them again): the loss as the steps still to come (8/π², π²/(12K²)); M/12 to M/9 and
f²M/(12 − 2f²); after a jump, M/15 and 11/480; the part that is not fixed (6, 2, 1¼, 1.6); a most to K; the width by
many steps' bits; bell moves at 1.257σ and 0.766σ; uniform moves at 0.577 m and 0.394 m; a still thing at 1.52 bits by
the half; the leaning answers; when the thing has gone a place, 4 and 2 times; what keeping a place is for; the springs;
2 − 1/ln 2; only the Cauchy, the band; what no range costs; the sieve; the handover's identities; a turn gone through
again; a home that is drawn; what a row takes; the octant; and every pointer it checked. Its scripts:
`/tmp/claude-0/s/356135799370/scratchpad/cold5/` (not kept).

### What was done

The same day (Tom, asked whether to make them: "yes, make the section 5 repairs"), by the session that had made §3 and
§4's. Every row was looked at again first, and the figures marked the reader's were worked by a script of this
repository's, `runs/section-5-cold/third.py` (`third.txt`). All the rows are repaired. Four are not quite as offered:

- *"The width by many steps".* The sentence was right and the row was not. "Spread evenly over its place" means two
  things in two passages. Evenly over all the places together is enough for the band of a twelfth to a ninth, and a
  width that does not change keeps that (exact). Evenly in each place by itself is what *Why* asks for its M/12, and a
  fixed width does not give that: next to home a thing that rests nine reads in ten lies a quarter of a place toward
  home on the mean. So M/10 is inside the band, and the paper now says which is which. The three laws tried gave
  0.0999, 0.0992 and 0.1097 of M.
- *"How much a write takes".* The two statements on K = 8 are of two marks, and both stand. Run 4's six shares lie
  evenly about the pivot, and none frees K = 8 (KSR). Run 1's write takes its own slot, to one side of the pivot, 0.24
  of the next read, and did (811 to 971 acts, against 1,957 to 1,995). *Freed* is defined by run 4's Y3: at most half
  the acts at rest that there are with no writes. And its own slot's share falls as 1/K and is not 1/K.
- *A strict to and fro.* Its column in the table now gives both measures at every width, worked again: the loss, and
  home off after a read. The mean of 10 steps gives 0.27 of M, and a third is what a longer mean comes near.
- *The first page's "about three times"* is in §5 now, as 3.1, with 1.9 by the half, from `runs/any-part/check.py`.

The reader's figures all came out as it had them: the record 0.577 and 0.393 m (it had 0.580 and 0.399); 0.13 of a bit
over reads 10 to 40 and 0.18 after; D over μ² 7.50, 1.93 and 0.45 at spreads ½, 1 and 2. Nothing in the paper that
was called exact was found wrong. No ruling is changed, no premise is moved, and there is no new number (R1698).
