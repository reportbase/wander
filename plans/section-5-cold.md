# Section 5's passages on the write, read cold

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
