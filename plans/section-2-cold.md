# Section 2, read cold

26 December 2026 (Tom, asked whether to read it cold next: "yes, read section 2 cold"). *Reads and Writes* as it stood
after R1886 (ef77ccdb). A Claude that had not seen the work read the first page and then §2, "The weight on a relation
space", straight through. I read them too, and neither saw the other's list first. Each point below was then checked in
the paper, in the rulings or by calculation (`runs/section-2-cold/check.py`, its parts named in brackets). Line numbers
are the paper's as it stood. Two points were for Tom to settle, with a wording drafted for each. The other 39 are
repairs. All of it is done since ("What was done", below).

## For Tom to settle (2), ruled as R1887 and R1888

**T1. "Where the weight comes from", 604 to 613 (R1686, and one clause of R1751).** The passage says that of the ways to
recombine a and b only relating, s ⊕ t = (s + t)/(1 − st), reaches every way of standing and leaves no ratio where it
was, and that "its one free number is a scale". There are two free numbers. Take (s + t + st)/(1 − st). It recombines a
and b, it can be repeated and run backwards, it leaves no ratio where it was with negative ones counted, and it prefers
neither name. Its weight is 1/(1 + s + s²), and that is not the Cauchy [1]. Section 3 has it right ("with two numbers
free", 1226), and so do the first page's row on α and §2's own line at 670. So the Cauchy needs one thing more than the
two premises named here. It is that all b is what lies across from all a, so that K steps change nothing but the names,
and the first page puts that in. R1686 calls relating "the one linear recombination" that does this, and R1751 lets
"reaches every way of standing" be said of the turn alone where negative shares are counted. Counting them is not
enough.

*A wording, if that is right:* "Relations that recombine a and b, and leave no ratio where it was, are the turn's kind
and not the turn alone. Two numbers are free in them. One is a scale, the thumb, and it is 1 because neither a nor b is
preferred. The other is α, twice how far a and b are the same stuff, and it is 0 because all b is what lies across from
all a. With both, the weight is the Cauchy." That the Cauchy is the weight of relations composed stands, and so does
that the linear rule is put in, or comes out where a third is possible.

**T2. "The stage is what is configured", 1145 (R1732, repeated in R1769).** "Whatever a configuration changes is the
stage, and *whatever stays the same under every configuration is the paint*." The second half would make the Cauchy
paint. A pair's law, its nexus and its thumb stay the same for every count of members and for every K, and they are the
stage's. Six lines on, MEM measures just that: "The read of a pair does not change with the number of members."

*A wording, if that is right:* "What a configuration changes is the stage's and never the paint's, and the paint is the
same under every configuration. It does not go the other way. A pair's law, its nexus and its thumb are the same under
every count and every K too, and they are the stage's. What is the stage's is what asks nothing of what is pointed at."
The last sentence is R1705's. That the paint does not care how many members there are stands, and so does that every
total is a configuration's.

## Said as exact or shown, and not so as it stands (18)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 1 | "What the composition leaves: a pair", 643 to 647; 664 (C2.10); §15, 6035 | A composition that reaches both ends, one whose total is proper and one that leaves a pair are called "one fact said four ways", and a pair is left "*exactly where* the weight's total is proper". Two buckets reach both ends, as line 673 says, and from home to the horizon their total is 1. Composed with themselves they are one to one and leave no pair [2]. | "It reaches every way of standing and leaves none where it was, negative ratios counted", and the total taken right round |
| 2 | "What each premise gives", 677 | "The pair, then, is not the Cauchy's alone; *the pair together with the fractions is*." The law of T1 has both: 1/2 and −5/4 land on 5/3, and its fractions stay fractions [1]. | "together with the fractions, and with the horizon composed with itself coming home" |
| 3 | The same, 663 to 670; §15, 6037 | The lemniscate's nexus is given as √(√2 − 1), "where relating's is the fraction 1", and "the nexus at a fraction" and "the K = 2 read exact" are put down to the first premise. One is a height and the other a ratio. As a height the turn's nexus is 1/√2, no fraction either. As a ratio the lemniscate's is 1, as line 705 has it, and so is that of every weight the exchange keeps [3]. The same goes for 1/2 with itself: as a height the turn's gives √3/2. | Say it all in the ratio. The nexus is 1 for both. 1/2 with itself is 4/3 by the turn and 4√41/15 by the lemniscate, which has no fraction whose double is one. So the first premise gives fractions that compose to fractions, and the prime ratios. |
| 4 | "Which pairs a third could join", 1049; `plans/swing-third.md` | "A pendulum *lies between*, by how wide it swings", between a pull in proportion and one that grows as the cube. A pendulum's pull grows more slowly than in proportion. By its angle the edge a quarter of the way goes from 0.414 up to 0.432 at 90 degrees each way, away from the cube's 0.365, and the older run's own figures go up too. It is the pendulum's rate that goes toward the cube, meets it at 90 degrees and goes past it [4]. | "A pendulum has the first only as its swing gets small. By its height it goes off the other way from the cube, and by its rate toward it, to meet it at 90 degrees each way and go past." |
| 5 | "Measured (MEM)", 1155 | "In directions the *members* are independent of one another." Their squares total 1, so they are not: for three, one part of a direction against another has a correlation of −0.45. What is independent is how a pair stands and the third member's part [7]. | "in directions how a pair stands is independent of the others' part, and in shares it is not" |
| 6 | "What the composition leaves: a pair", 639 | Read back on the ring, 1/2 and 3 land on one place, and "it is *the same pair* and the same bit". It is the same bit and another pair. With the signs kept 1/2 goes with −2, which read back is 1/2 itself [9]. | "It is another pair, a nexus apart and not a horizon apart, and the same bit" |
| 7 | "If some place were preferred", 924 (C2.21) | With K places on the read about c alone "the pair about it keeps its Cauchy". For every K it does. With one K it keeps that K's edges and no more [10], as R1824 and the first page say. | "for every K" |
| 8 | "The nexus is the stage's median", 532 (C2.5); §3, 1287; the first page, 212 | The nexus is the median "for *every weight the exchange keeps*". The exchange keeps scaling's weight 1/s, which has no half, being without end on both sides. | "every weight the exchange keeps whose whole is finite" |
| 9 | "What it rests on", 592 | "The weight *every other weight* is carried to, pass by pass." A weight that is all at home stays there. Section 5 has the condition (2861). | "every other weight that has a density" |
| 10 | The same, 589 | Jaynes's groups are "the measure a *group* of undetectable changes leaves unmoved, here the exchange and *the doubling*". The doubling takes two ratios to one, so it cannot be undone and is in no group. | "here the turns; the exchange and the doubling do the like for a pair, though the doubling is no group's, being two to one" |
| 11 | "What the composition leaves: a pair", 652 | Under a weight the exchange does not keep, "*the which leans*". It can be fair over all and lean only place by place, where the weight's median is still at the nexus [6]. | "the which leans, at some places if not over all" |
| 12 | "The total is a completion", 557 | The arc's route is "still 0.014 off at 40 points". It is 0.0215 off, which is 0.014 *of it* [5]. | "off by 1.4 parts in a hundred" |
| 13 | "Charts", 560 | Per unit of ln s the weight is "flat at the nexus", and "in log-odds it is the hyperbolic secant, Jeffreys's prior … at twice the scale". These are one chart, not two, since ln s is the log-odds of b's share; "flat" there means it is at its greatest, and four lines on it means even all along; and it is Jeffreys's that is twice as wide, not the Cauchy [5]. | "per unit of ln s, the log-odds of b's share, it is the hyperbolic secant, greatest at the nexus, and Jeffreys's prior is the same curve twice as wide" |
| 14 | The same, 565 | The angle's chart pays "a transcendental in the coordinate at *every point* but home". At every fraction but home, as the clause before says. The place whose angle is 1 has a coordinate of 1. | "at every fraction but home". R1619 has the same words. |
| 15 | "On shares the density is mild", 572 | Doublings of b/a take "each about half the room of the one before". From the nexus out they take 0.80, 0.67, 0.59, 0.55 [5]. | "each less than the one before, nearing half" |
| 16 | "More facings", 1090 (R1764) | The middle is "6.35 with twenty". That was one simulation's draw. It is 6.34 [12]. | 6.34 |
| 17 | "The shape, member by member", 1095 | One member "is one freedom", with a total of π/2, and "with n members … n − 1 freedoms", which gives none for one; the formula for the total gives 1. | "with n members, two or more" |
| 18 | "The total is a completion", 558 | "Whole, *a relation space* totals this one number." A pair's does, and three members' by the way the count falls out, but four total π²/8, as line 1102 says. | "a pair's relation space, whole," |

## Against a later ruling, or against another line (15)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 19 | "What it rests on", 600; the section's opening, 464 | The pair, the ends, the nexus and the exchange are had "needing *no premise*". The first page puts in relation a, relation b and every way they stand, told by one number. And the section "takes the rest as what follows" from the one relation, where the weight and the K places do not. | "needing no premise about a weight"; "begins from the one relation a read has, and then says what is put in to give it a weight" |
| 20 | "One relation", 477 against 460, 485 and 1139 | How many facings there are, how they are packaged and what they total "belong to kept reads". Eight lines on, no kept reads tell the packaging. And the count and the total are the shape's (R1769). | "how many there are is told by kept reads, and no read has it. The count and its total are the shape's, and the packaging is in the key" |
| 21 | "What is put in", 1162 | The list of what is put in leaves out that places alike weigh alike, and that the steps take what lies across along (R1850). Without them there is no weight, and this is the weight's section. | Add both |
| 22 | The same, 1163 | That each place on a read has one other across from it is said to "come out". It went into the K places, as lines 827 and 851 say, and R1830 has it so: "say the clause went into the K places". | "is said in the K places; that it changes without a jump, and is over all reads one read, comes out" |
| 23 | "What it rests on", 585 | "Where a third is possible the premise is *only* that places alike weigh alike." Beside it stands the clause on what the steps take along; the Cauchy needs both (R1850; 905). | "beside what the read puts in, the weight's own premise is that places alike weigh alike" |
| 24 | "One premise in place of two", 979 | One K is enough with a third, "where a pair by itself needs *any K*". It reads as "any one K will do", which is the opposite. | "needs every K, or the cycle repeating by the handover, which is the turn's own" |
| 25 | 584, 592, 1133 | "One bit's cycle", "come from the cycle (§5)" and "as the cycle goes inward, where a slot kept is laid out as a whole relation space" are all of the handover. The first page's cycle goes by a step of home, and stretches nothing (R1831). | "the handover", or "a cycle by the handover", in all three |
| 26 | "What the even count is for", 870 | The even count "is what lets a read leave a bit, *home or across*". On the first page the bit at K = 2 is which side of the nexus, and which of two places across from each other is the bit it leaves out of every count. | "leave a bit, at K = 2 the half next to home or the half next to what lies across" |
| 27 | "One relation", 474 and 483 | "Many reads, *from different homes*, may tell the number", and then a rule, min(m + 1, n) free directions, which is for reads from one home, as its script has it. "Free directions" is not said. | "from one home or from several"; "m of them from one home have min(m + 1, n) numbers free to differ" |
| 28 | "More facings", 1089 | The number "shows *only* when every place across from home is added up at once". Kept reads tell it too, with nothing added up (483; R1807). | "In a total, the number shows when" |
| 29 | "The nexus is the stage's median", 534 | "The nexus is *found by every read* (R1580)." A read of an odd K has no edge there, and no read names its edges (R1796). R1580 does not say it. | "and every read's thumb, laid from home, ends there (R1822)" |
| 30 | "A package that counts as one", 1129 and 1135 | A package counts as one from outside, "and *a read does it*, all that lies across from its home standing as one". A read has one place across, and never all of them (R1772). All together have their middle at 1.73 and not at 1. The words are R1764's, which is older. | Take the clause out, and "where no read has set a home" with it |
| 31 | "Counted by facings", 1105 | Eight facings are the sphere. Sixteen lines before, three were. There a facing is a member, and here it is a piece of π/2 (R1733); the difference is first said at 1172. | "In another count, of pieces laid side by side at π/2 each and not of members" |
| 32 | "The read on the twisted band", 1031 | Three members alike have α above −1 "since they stand less than *a third of the way round* from each other". Right round a read, as the paper counts it, is 180 degrees, and at α = 1 they already stand a third of that apart [8]. | "less than 120 degrees" |
| 33 | "On shares the density is mild", 569 | K slots of a read differ by at most 2 to 1, and the figures given are of a page's look, which holds half the whole and is the drawing's (R1813). No page is named, and 1.88 is with the look about 14 degrees off the join: centred on it, it is 1.59 [11]. | Give the read's own: 1.67 to 1 at K = 8, 1.82 at K = 16, nearing 2 |

## Hard for a new reader (6)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 34 | "The total is a completion", 553 | The total is where π comes into a relation space, "and the only place". The first page's loss, 1 − sinc²(π/2K), has a π in it. It is the same one: a place is the total over K. | Say so in a clause |
| 35 | "What it rests on", 587 | "The doubling w ↦ ±w² (k = 2)." w is first said in §5 (2876), and k is not K. | "the doubling, s to s ⊕ s" |
| 36 | The same, 596 | "The *last* is stated in a and b alone", after a clause on the tent. | "That a pass yields a whole bit is stated" |
| 37 | "What the two things put in do", 736 | "So does any move made of them, and a stretch, which takes reads to reads too, *is not one*." One what cannot be told. | "and no stretch is made of such steps, though a stretch takes reads to reads too" |
| 38 | "The read on the twisted band", 1023; "On shares", 575 | The three laws are "the turn's, the boost's and *the shift's* (§3)". Section 3 says "adding", and §2 at 605 calls the three relating, scaling and adding. And "*A relation space* draws both" does not say that it is a page. | "relating's, scaling's and adding's, or the turn, the boost and the shift"; "the page `relation-space.html`" |
| 39 | "More facings", 1091; "Measured (MEM)", 1159 | "What it is the number of is the shape held whole, the dual vantage's." And "this is the half of R1732 that is not true by definition", which asks the reader to know R1732. | "It counts the members of the shape held whole"; "That the paint is the same under every count is true by definition. That a pair's read is, is not, and this measured it" |

Where a claim row says the same it changes with the passage: C2.5, C2.10 and C2.21, and for T1 C2.8. The words also
stand in R1619, R1764 and R1769, which would get a note.

## Read and found to stand

The numbers were worked again and hold: 1 and 2 on the chord; the total by 20 and by 12 points, and Simpson's rule; −3
read back as 1/3; 4/3; the exact half that each of two ratios carries; 1.311029, 4√15/17 and the lemniscate's edges;
the two that miss by 0.111 and 0.139, and the counts 7,056, 3,862, 2,541 in 3,870 and 104 (in the recorded outputs);
the cosine (1 + cos(π/2K))/2; (−2, −2, 1); 1/(1 + s + s²) at 60 degrees with −2 across; α as 2 cos ℓ, 2 and 2 cosh
ℓ; the band's three laws; the ring of rings; the middles 1.73 and 2.26; 0.58 to 1.73 and 0.92 to 1.09; 53% and 23%; and
the four totals. Every section, plan and script named is there and holds what is said of it, but for "the shift".

That two buckets have no peak (673) was tried as a fault and stands: held at a place inside, their density rises to one
side and falls to the other.

*Not checked.* The sources themselves, among them Salzmann, Löwen, Bass, Parry, and Coleman and McGuinness, and every
"not found on a search". The passages marked "argued" were followed step by step where the K places, the one number and
the carrying are concerned, with no break found; that is not a proof, and the arguments for near places and for odd
counts were only read. `npm test` was not run, no page being changed.

## What was done

27 December 2026 (Tom: "yes, make the repairs and record both rulings"). The 39 repairs are made and T1 and T2 are
recorded as R1887 and R1888, in the wordings above. §2 names two things now where it had one: *relating* is the kind,
with its two numbers free, and *the turn* is the one rule at α = 0 and thumb 1. Among the claims C2.5, C2.8, C2.10,
C2.20 and C2.21 are changed and C2.34 is new. Essays 21, 40, 57, 59 and 60 had the same lines and are put right, and so
are the rules of R1619, R1686, R1732, R1751, R1764 and R1769, and four plans, each with a dated note. Two repairs came
out a little other than the table has them. The bit of 6 is told with the pair it had been taken for, 1/2 and −2. And
39's second half says "partly true by definition", as the section's last paragraph does. `runs/swing-third/check.py`
still prints its old heading, "between, by how wide it swings", over figures that are right.
