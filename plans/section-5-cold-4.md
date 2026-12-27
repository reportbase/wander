# Section 5, read cold a fourth time

27 December 2026 (Tom: "Read section 5 cold"). *Reads and Writes* as it stood at a3dfce5f, after §5 was cut the same day
from 1,241 lines to 1,085: some passages went to §15a, §15 and §10, and four on how wide the next places are became
one (`plans/section-5-cuts.md`). The first three reads are in `plans/section-5-cold.md`. A Claude that had not seen
the work read the first page and then §5 straight through. I read it too, and neither saw the other's list first. Each
point below was then checked in the paper, in the rulings, or by calculation (`runs/section-5-cold/fourth.py`, its
parts named in brackets). Line numbers are the paper's as it stood. Two points are for Tom to settle, each with a
wording drafted. The other 35 are repairs. Nothing in the paper was changed by the reading.

**In short.** The cut left no broken pointer, and the joined passage, "K from home's last step", holds. Nearly every
figure worked again came out as printed. Most of the faults are a condition that a sentence has lost. Several are
in sentences called exact.

## What was done

The same day (Tom, asked whether to make the 35 repairs and record both wordings: "yes"). T1's wording is recorded as
R1896 and T2's as R1897, and both stand in the paper, in "What the next read is" and "The orientation is carried,
never made". The 35 repairs are made, and with them the first page's write, one line of §15a and one of the Closing,
fifteen claim rows and a new one (C5.81), the rules of R1744, R1770, R1831, R1836 and R1880, and essay 64.

Where a repair went another way than its row says. Row 5: only two thumbs were tried on that record, its median and
one 18.7 times off, so the passage says how many terms each took, four and twenty-four, and not that one is fastest.
Row 26: the second sentence claimed too much as well. Many laws are left as they are by the eighth turn, and it is of
the four tried that the Cauchy alone goes to itself, so it says that. Row 30: what is halved is a beam's length, not
the ratio's own. Row 33: the four places nearest home hold for every K, by a line of arithmetic, and the check tries K
from 2 to 399 (`fourth.py`, part 12). Row 35: that only a record holds the times round stays, in a line each, in the
conjecture and where it is used, and one of the four went.

The rest of this page is as it was written before that, and its line numbers are the old ones.

## For Tom to settle (2)

**T1. How the next read is taken: two ways, or three** (R1831, R1836; 2238, 2250, 2267). "What the next read is" says
that what is kept can set the next read "in two ways". By a move, home goes to "the middle of what all the kept places
leave together, with the same K". By the handover, the last place is laid over the whole. The first page's own write
is neither. Its home goes to the middle of the *last* kept place alone, and its K is free, the next places being no
wider than the step home has just taken (R1854, R1862, R1882). The two were ruled before that write was. So a reader
who comes from the first page meets "never more than one" bit a further read here, against "about a bit and a half"
there, and is told that one of the two ways has to be put in. Nothing that is put in would change. Drafted:

> What is kept sets the next read, and it can do so in three ways. One of them has to be put in. *With K held, by a
> move:* home goes to the middle of what all the kept places leave together, and each further read of a pair leaves
> one bit. That takes the whole record, or home's last step in its place. *With K free, by a move:* home goes to the
> middle of the last kept place, and the next places are no wider than the step it has just taken. That is the first
> page's write, and home and its last step are all it keeps. *By the handover:* the last kept place is laid over the
> whole again, which is a stretch and no move, and each read leaves log₂ K bits.

It would refine R1831 and R1836, and the rows C5.22 and C5.32.

**T2. "Orientation" is said of two things** (R1744, R1770, R1880; 2843, 2845, 3112, 3119 to 3126). In "The pair" and
"The ends and infinity" the orientation is the direction faced, and it gives home. In "The orientation is carried" it
is one bit, which way round the ring runs from home, and nothing in a cycle changes it. But every write moves home. So
in the first sense a cycle changes the orientation at every act, and in the second never. The exchange is caught
between them: it "moves no home" at 2845, and at 3122 it "turns it round", where "to say which is home is to say which
way round". Both sentences are right, one of the exchange as a new way of writing the ends and the other of it as a
move of the places. Drafted:

> A read's orientation says two things. One is the direction faced, which place is home, and a write moves that. The
> other is which way round the ring runs from there. That is one bit, and nothing in a cycle gives it or changes it:
> only a mirror turns it round. The exchange, taken as another way to write the two ends, moves no home. Taken as a
> move of the places it is a mirror.

It would refine R1744 and R1770, and C5.10 and C5.67.

## Repairs

### Said as exact or shown, and not so as it stands

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 1 | 2543, "A most to K" | "never over (r + 2√(r² + 3w²))/3, for moves of any size (exact)", for places half as wide as the step. The paper's half makes K the nearest whole number, which can give places wider than asked. With moves of 60 and 75 degrees turn about, once right round being 360, the width settles at 1.335 where the bound is 1.186 [7]. The script had places not made whole. | "with K the least whole number that is large enough, up to the most". |
| 2 | 2600 and 2618, "A lean and the next places" | "by the half never over twice", and "by the half home cannot run away for any p under ¾". The same condition is lost. With K the nearest whole number the first is 2⅔, as "It has to be one line" says, 2.10 being met, and the argument of the second reaches only p under 0.39 [7]. | The same words, in both. |
| 3 | 2291, "A thing that wanders", and 2573, "An answer that leans" | The mean distance is "exactly" σ(s/σ + σ/s)/2 "whatever the law of the moves", and the like for a lean. It needs each move not told by the ones before. Moves that lean the way of the last by a half give 1.34 σ at s = σ, and by a half the other way 0.88 σ, for 1 [1]. | Add "no move being told by the ones before", and "no way preferred" at 2291. |
| 4 | 2886, "Only the Cauchy" | "The two routes then agree for every paint exactly when each slot's middle lies in the Cauchy slot that holds its pair." That is so if what falls in a slot is handed on at the slot's middle, as the run had it, and the paper does not say so. By the chord's law at K = 8 a thing at 0.37 is in slot 5 held whole and in slot 4 by its own signs, though every middle passes [8]. | Say "each slot handed on by its middle" before the test. |
| 5 | 2926, "The cycle as a system" | The read's sum "tends to the Cauchy as \|c₁\|ⁿ". It goes as the largest \|c_k\|ⁿ. With half the ratios by home and half by the nexus \|c₁\| is 0.02 and \|c₂\| is 0.96, and the sum is far from even after ten [3]. The run's plan had the condition. "Fastest at the median" was found on one record. For an exponential law it is at 1.08 of the median, and for a lumpy one at 0.56. And "a writer's sum tends to the Gaussian" asks for a mean and a spread, which the Cauchy's own ratios do not have. | "as the largest \|c_k\|ⁿ, which was the first on the record tried"; "fastest near the median there"; "for a law with a mean and a spread". |
| 6 | 2421, "What is lost" | Home's steps are a little longer than the moves because "in the places nearest home the thing lies more toward home's side". By a bell's moves the lean is least there and grows outward, and the two places by home give under a fortieth of the extra [9]. The figures M/10 and M/46 stand. | "In each place the thing lies a little toward home's side, since places farther out are less likely". |
| 7 | 2842, "The ends and infinity", and 3123 | "A write's old nexus lands on one of the two", and becomes home "when the diffuse half is kept". Only by the handover, at K = 2 (R1882). By the first page's write it is no end of the next read. | "by the handover, at K = 2", in both. |
| 8 | 3131 and 3145, two reads of one paint | They "tell whether their orientations are the same or opposite", "exactly". Not of a paint the same in a mirror, which "What the world gives two reads" says a page on. With K odd, a thing in the middle place falls in the same slot either way. | Add "if the paint is not the same in a mirror". |
| 9 | 3163, "What the world gives two reads" | Wrong guesses go "by n·D alone". They go nearly so, by one way to measure nearer, which is not said: the squares over the two counts together give 0.19, 0.20 and 0.20 at spreads ½, 1 and 2. Plain squares give 0.23, 0.23 and 0.16 [10]. | "nearly by n·D alone", and say the measure. |
| 10 | 2919, "Its shape" | "The exchange is negation, the nexus has order 2, the K slots are Z/K." Not in the w just defined, where the exchange is w ↦ −1/w and the nexus has order 4 [4]. It is so on the pair's ring, where w and −w are one place. | "On the pair's ring, where w and −w are one place". |
| 11 | 3022, "What the rings write", and 3033, "The tie" | A ring is begun "at a place nothing is written on", and a prime is "a place no shorter ring of two places or more lands on". The first place is such a place in both, and a ring of one place begun there writes on all the rest. The 430 and the 6,416 are of a row begun past it [5]. | "past the first", in both. |
| 12 | 2649, "K nests" | "The record with places twice as wide, or three times, is read off this one." Twice as wide they are a read's places only where 2 divides K. At K = 3 there would be three right round, and none across from another. | "where 2 divides K, or 3". |
| 13 | 2224, the opening | "A home held in one of a row of like hollows goes on by one when the thing has gone a place." It does so at one setting (§15a, "What gives way"; the first page's table). | "at one setting". |
| 14 | 3208, "What the vantage has" | "Only the turn does that and is densest at its centre." With a thumb other than 1 a turn does both. §3 says that the peak leaves the thumb free. | Add "with neither name preferred". |
| 15 | 2831, "One pair, two uses" | "By this handover only the Cauchy gives the next read the same structure again." Among laws with a density. "With no density asked", below, gives three others. | Add the words. |
| 16 | 130, the first page | "K grows at every read." Not always at the second. From K = 8 with the farthest place kept, the next K is 2 [11]. | "at every read after the second". |

### Against another line, or a later ruling

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 17 | 2218, the guide to the passages | ""A turn gone through again" stretches with no move." The passage says the reverse: the handover of a turn is had by moves, "with no place stretched". | "has a turn's handover with no place stretched". |
| 18 | 2970, "A paint on the stage" | The size of the paint is counted, "and what is counted is crossings of the join". "What crosses the join" says next that N is the crossings and what is left over, "had by neither alone". | "crossings of the join and what is left over". |
| 19 | 2975, "What crosses the join" | A step across the join "is one whole turn". Turns are named by the relation's whole round (2948), and by that a crossing is a quarter turn, as the sign's two crossings say (2982). | "ends one time round the read's ring, a quarter turn". |
| 20 | 2902 and 2906, "With no density asked" | "The change of names, s ↦ −1/s." On the first page swapping the names turns s into 1/s. | "the change of names with its sign", here and in C5.31. |
| 21 | 3265, "The cycle closed" | "The world's state is its writes (R1607)", said flatly. It is provisional (R1713; §4, "The record"). | Add "provisionally". |
| 22 | 3244, and 2200 in the opening | The ring and the map are "derived together from one premise", and "follow from the single vantage". The chain just above puts in two things that the vantage does not give (R1830, R1850). | "from a vantage and the two things put in with it", in both. |
| 23 | 2828, "One pair, two uses" | "Written, the record keeps one end." A record keeps which place was kept, and the section says that a place's ends are not the next read. Then "the read is not "a continuous bit"" answers words that are nowhere in the paper now. | "the record keeps one of the two, 0 or 1", and cut the other. |
| 24 | 2485, "The width by many steps" | A strict to and fro "goes the other way". By the table that is so of how far home is off, 0.032 against 0.024, and not of the loss, 0.013 against 0.020. | Say by which. |

### Hard for a new reader

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 25 | 2237, "What the next read is" | "It is the second kind of R1670" points to a ruling for what the words are. | "It is a stretch between two picked points, which has no horizon (R1670)". |
| 26 | 2836, "The read's frame needs no angle" | "BIT's slots" and "carries Bayes–Laplace's uniform prior to the posit's Pareto" say nothing to a reader. The second is right: the law by which a *share* is as likely anywhere goes, by the eighth turn, to the posit's law of "What no range costs" [11]. | Say each in the section's words, or cut the second. |
| 27 | 2864, "One write, two routes" | "A fair beam, K − 1 beams in a tree." Beams are §5a's, further on. | "a balance that rests level (§5a)". |
| 28 | 2915 to 2922, "Checked" and "Its shape" | "Unchanged by adding a ratio to 5·10⁻³⁸" reads as adding to that number. "A word of face, ring and bearing" is not said anywhere near. | "unchanged, to 5·10⁻³⁸, by adding a ratio"; point to §10, or cut. |
| 29 | 3007, "A second ratio" | "With K slots for two, the crossings in K steps on the one are …" The joint of the sentence is lost. | "With K places in place of two, the crossings in K steps on the one ring are the place among K on the other". |
| 30 | 3039, "The tie" | "Halving the link", and "a balance's tips", are said nowhere in the section. | "Halving the ratio's own length, as a balance tried by halves does (§5a), and halving by the handover". |
| 31 | 3055, "What a row takes" | "Had from throttles (§6a)." §6a says K-folds. "Throttled" is §3's word for something else. | "had from K-folds". |
| 32 | 3204, "What the vantage has" | "On the first page it is not put in, and comes of no member being preferred." "It" is that there is no size, two sentences back. | "That there is no size is not put in on the first page". |
| 33 | 2688, 2430 and 2459 | "A tick's two declarations" are said only in §11. "About a bit and a half (exact …)" does not say what is exact: it is the four places. "p a part of a place" does not say of what. | A pointer; the brackets after "nearest home"; "p how far a move goes past a whole number of places". |
| 34 | 2195 to 2232, the opening | The order of the section and the guide to the write's passages are parted by "A bit and its relation space imply each other". What was found in the world is said at 2201 and again at 2221. And "there is no new number" is not to be "said again in each", and is, at 2822 and 3084. | Put the bit after the two guides; keep the longer account of the world; cut the two. |
| 35 | Told more than once; and 2897 | That times round are had only as a record is not shown: 2986, 3078, 3224, 3236. The chord's 1 and 2: 2845, 2953. What is put in with the vantage: 3208 and 3237. At 2897, "UNQ's first run put the criterion at K … and was killed" is the run's history (R1235). | Keep one of each and point to it; cut the last. |

## Seen on the way, outside the section

- The claims page. C5.52, C5.56, C5.57 and C5.72 have rows 2, 1, 12 and 4's faults and go with them. C5.31 names "Only
  the Cauchy" for its place, and stands in "With no density asked". "The cycle as a system" has no row.
- The first page says that home's steps are "never more than twice the moves" by the half, and gives K its condition
  only for the loss, a sentence later. It wants the condition in both.

## Set aside

- The reader held that the 11/480 of "Home can be farther off than the loss" hangs on which way a thing on an edge is
  kept, 7/288 being the other. It is on the edge only if home stood exactly on it before the jump. Off by a hair to
  either side, the nearer place is kept, and it is 11/480 [2].

## Read and found to stand

Worked again by the reader or by me: the middles, α and the 4K places of "What the next read is"; every width and step
of "How much of the record is enough" and "One rule for the step", with 1.26, 1.47, 1.66 and 1.44 σ, 0.577 and 0.394
m, 0.197 and 0.289, 0.13 and 0.18 of a bit; the product of cos², 8/π², 2 and 9/4, and 1.04; the argument for six and
two, 1¼, 1.6 and 2⅔; M/12, M/48, M/10, M/46, M/108, M/72 and M/24; M/15 and 11/480; the table of widths; an eighth of
the step's square and a thirtieth; 0.44 of a bit; 0.50 and 0.80, 1.5 and 1.1 leans; 12, 4 and 2 times; the bits of an
amount and of eight places; 1.12 √r; 6 bits, 16,384 and 32,767; every price in "What no range costs"; the handover's
two maps, the two routes and the band, K = 32 and 1024; one weight fraction in the same slot by both layings; what the
handover alone leaves unchanged; the sieve's counts; the row of 1/2, and √3; D at three spreads; 0.18169, 0.55730 and
the t^(n − 2) rule. Every passage pointed to by name is there.

## Not checked

The six leans, and the 6 and 63 moves after a rest. The papers cited were not opened again. `npm test` was not run,
since no page is touched.
