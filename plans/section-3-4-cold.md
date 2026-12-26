# Sections 3 and 4, read cold

26 December 2026. *Reads and Writes* as it stood after R1880. A Claude that had not seen the work read the first page and then
sections 3 and 4 straight through. I read them too, though I had written part of them. Each point below was then checked in
the paper, in the rulings or by a short calculation (`runs/section-3-4-cold/check.py`). Line numbers are the paper's before the
repairs. All 29 repairs were made the same day (Tom: "yes, make the repairs and draft the four wordings"). The four at the head
of the list have a wording each at the end, and were ruled the same day (R1881 to R1884; Tom: "yes").

## Settled by Tom (4)

| | Where | The two things said | What I would say |
| --- | --- | --- | --- |
| T1 | §3 "What a read is", 1172 to 1177; "The read is a ring of K pointers", 1191 | A read *holds* the density map; it *is* the density map (R1540); it is a ring of K places "and no more", the map being something else (R1707, R1872). | The later one. A read is K places laid on the map, all at once. By them it holds the whole. It is not the map. |
| T2 | §3 "Nothing picks a point", 1292 | A write moves home to the picked point, which is the nexus (R1822). On the first page home goes to the middle of the place that was kept. At K = 2 the nexus is an end of that place, not its middle. | The first page's. The thumb is the read's unit and says nothing of where home goes next. |
| T3 | §4 "What K is", 1846, against "What makes a K found", 1908, and "Point and band", 1946 | K is the first count whose fisheye is below the threshold, so each threshold gives one K (R1876). A found K can also rest at any of several counts, by its past: up to five in the turning ring of fluid (R1811, R1812). | The threshold gives the least K whose places pass for continuous. Where a thing can keep any of several, its past says which. |
| T4 | §4 "A thing is a write", 1603, against the first page, 109 to 112 | A thing *is* a write (R1679). A thing *stands at a place* on the read, and a write is kept of where it is (R1847). Section 4 uses both. | Say once that the word has two senses, and which is meant where. |

## Older wording that a later ruling has changed (7)

| | Where | The words | Repair |
| --- | --- | --- | --- |
| 1 | §4 "Which K a read uses", 1732 | "The premises force K to be a whole number" | That there is a whole count K is put in (R1879). |
| 2 | §4 "What K's routes give", 1768 | "one of the two ways the cycle could predict a number" | The one way. The other was the tick (R1877). I missed this when I took the tick out. |
| 3 | §3 "A still paint and a moved one", 1572 | "This ties the tick to nothing" | "This gives no tick" (R1877). |
| 4 | §4 "Which K a read uses", 1734 | "Nor does the paint pick one" | Nor do *the bits a paint leaves in the kept slot* pick one. How K is found is the paint's (R1874). |
| 5 | §3 "Nothing picks a point", 1286 | slots "cannot leave a continuous paint unheld, so a slot is kept each act" | Whatever arrives is in some slot. That one is *kept* is the write's, and put in (R1847). |
| 6 | §4 "What the mathematics says of a write", 1700 | "Five things were not put in … The remainder is the next read" | Only by the handover, which is put in (R1831). |
| 7 | §3 "Capacity, thumb and map", 1305 | "without the map … the nexus no exchange to fix it" | Take it out. The nexus is there with no density laid (R1752). And equal shares need *a* map, not this one, as the passage says two lines on. |

## Numbers (2)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 8 | §4 "What K's routes give", 1765; the rule for R1802; `runs/which-k/criteria.py` | "1.65√n by a two-way choice right three times in four." Worked out from the exact chances at n = 256 and 1,024, that K is right 91 times in 100. The script took a step of the ratio's logarithm for a step of the turn, which is half as long. | 3.29√n. What rests on it, that every criterion gives √n, stands. |
| 9 | §4 "The loss in an aggregate", 1813 and 1818; "The loss and the count of facings", 1829 | Three figures are said loosely. "Half the time from two parts on" is a third to a half for a few parts and 0.83 at 64. The 2,154 is at n = 2²⁰, and is 2,070 at 10⁶. The 3.4 and 8.25 are the most needed, not the same for all. | Say so in each. |

## Said more widely than it holds, or against another passage (12)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 10 | §4 "What the mathematics says of a write", 1694 | A read "holds the remainder … r the place among K", and what is written is the quotient. Everywhere else the place among K is what is *kept*. For a kept slot the quotient is the slot. | "q the times round, r what is left over; for a kept slot q is which of the K, and r the ratio handed on." Section 5's "What crosses the join" needs the same. |
| 11 | §3 "The read by itself", 1200 | Densest at the centre and read evenly are "one fact seen two ways". The table under it shows two buckets read evenly with no peak. | For the Cauchy they are one fact. For other laws they come apart. |
| 12 | §3 "A renaming in place of the peak", 1222 | The renaming and the peak are "one condition". The peak leaves one number free, which the renaming fixes. | "The renaming, and the peak with neither name preferred." |
| 13 | §3 "Capacity, thumb and map", 1308; the first page's row "One K only" | A pair has the Cauchy "by the cycle repeating with the handover". "What α is" says every law between has a handover of its own. | "By section 5's handover, which is the turn's own." |
| 14 | §3 "Throttled to K", 1187 | The Cauchy is "the law under which finitely many even slots reach both ends". Any law cut into K equal shares does that. | Reaching the horizon is the join's. How the weight is shared is the Cauchy's. |
| 15 | §3 "Equal slots carry the most", 1500 | The classical result is for equal shares of the *paint*. The stage's slots do so only as far as the paint falls like the stage. For the paper's own leaning paint they carry 0.811 of a bit at K = 2. | Say so. |
| 16 | §3 "A far field never outruns the read", 1382 | A read's addresses "grow" with the far side. The slots follow from K alone, whatever is out there. | Say it of the bits needed, or of a list kept in doublings. |
| 17 | §3 "Recalibrating", 1556 | Slots land on slots only when the step taken K times "is home". K steps come to what lies across. | "Is home or the horizon." |
| 18 | §3 "The write's unit", 1577 | For a paint that moves, the passes "follow it". The first page says the handover soon runs out. | They follow it for a few passes, and then say nothing of where it is. |
| 19 | §4 "K's settings", 1726 | Without a last K the slots become "the continuous angle, the dual vantage's". The first page says the relation space itself. | The first page's words. |
| 20 | §4 "A thing is a write", 1603 | "The smallest thing is the smallest write, one bit." A write can be kept in part (R1750). | "The smallest slot kept whole is one bit." |
| 21 | §3, the table, the wave's last cell, 1259 | "No", past the last place more than the names change. A quarter turn takes this wave to itself. What is missing is a step to take it by. | "At K = 2 and 4 only." The repair first offered, that there is no step to take it, was wrong: a turn by one K-th of the way keeps the wave at K = 2 and 4 (`runs/read-alone/breaks.py`). |

## Words, order and pointers (8)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 22 | §3 "The read by itself", 1213 | The two buckets' density is "the same all along the chord and has no centre". On the chord the Cauchy is not densest at home either, but at the nexus. The passage changes chart without saying so. | Say "per unit of s" throughout. |
| 23 | §4 "Two distortions", 1800 | It counts two, the loss and the count's. Section 3's fisheye is not among them, and a reader asks where it went. The formula given is also the part over 1, and the 3.4 beside it is the whole. | One sentence on the fisheye. Give one figure or the other. |
| 24 | Both | One letter for two things: c for the overlap and the third member; s for a jitter and the ratio; A for a constant and an amount; N for a distance in thumbs (1578) and the count that is never read. | New letters. |
| 25 | §4, 1846 | "What K is" comes after seven passages about K. | Put it first of them. |
| 26 | §4, 1877 to 1901 | The runs on wind, humidity and the Earth's field stand among the core ideas. | Move them to section 15, and leave a line. |
| 27 | §3 "Capacity, thumb and map" and "The Cauchy is the read's mechanism" | Two passages side by side each give a list of what comes together, and the lists differ. | Make one of them. |
| 28 | §3, 1339, 1425, 1435, 1581 | "That edge" reads as the join and means the nexus. "The first" reads as the first of three things and means K's being the first count. "The next passage" is the one after next. A web page is named as if it were a text. | Name each. |
| 29 | Part I | The opening says "no number the classical account lacks" once for all of Part I, and these two sections say it four times more. | Three are out. The fourth is what "What K's routes give" answers, so it stays. |

## What holds

Worked out again and right: the fisheye's and the loss's figures and the thresholds' K (4, 12, 36); the cross-ratios and how
finely four edges must be placed; the squeeze's 8, 16 and 79 steps, and the argument that an even pull is the only one that
hides; the least a fine read misses; the leaning paints' bits; the slots that whole parts can reach; the entropy and
one-spread constants, 2.07 and 3.14; the levels' roots; and every other cell of the table. Every passage pointed to by name
in the two sections is there.

Not checked: the figures from measured data, and the citations.

## Four wordings

Drafted for Tom, and ruled as they stand here the same day (Tom, asked whether to record them and put them in the paper: "yes").
T1 is R1881, T2 is R1882, T3 is R1883 and T4 is R1884. Each says what the passage says now, and what it changes.

**T1. What a read is.** *"A read lays K places from home to the horizon, all at once, and by them it holds the whole. The density
map is the weight they share. A read is laid on the map, and is not the map."*
It keeps R1707 and R1872, and the first page's two senses of "read" (the line of places, and the act that lays K slots along it).
It changes R1540's "the read is the density map". Still so from R1540 and R1541: all at once, never a sequence, never one value
or point. In the paper it takes one sentence out of §3 "What a read is".

**T2. Where home goes.** *"After a write, home goes to the middle of the place that was kept. The thumb is the read's unit, and
does not say where home goes. Only by the handover, which is put in, does the old nexus become an end of the next read."*
It keeps R1847 and the first page. It changes the clause of R1822 by which the gap a write leaves between the old pivot and the
new is the thumb: that gap is home's step. The last sentence is there because the handover does it: the far half kept, the old
nexus is the next read's home, and the near half kept, its horizon (§5, "One pair, two uses"). In the paper it is one sentence of
§3 "Nothing picks a point".

**T3. One K or several.** *"Each threshold gives one K, the least whose places pass for continuous. A thing may keep a larger one.
What holds it there is not the threshold, and where it could keep any of several, its past says which."*
It keeps Tom's definition (R1876) and R1812. It changes nothing in either, and says how they stand. Not shown: that each of the
counts a ring of fluid can keep is past its threshold. In the paper it is two sentences at the end of §4 "What K is".

**T4. The two senses of "thing".** *"'Thing' is said in two senses. A thing stands at a place on the read, holds still or moves,
and a write is kept of where it is. And a thing with a size is itself a write, since its size is what no read holds. Where
nothing is said, the first is meant."*
It keeps R1679, R1746 and R1847, and names the two senses, as the first page does for "read" and "place". In the paper it goes at
the head of §4 "A thing is a write", and the first page's paragraph on words used in two senses gets a line.
