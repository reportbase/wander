# How one K stands to a vantage's reads in space

*Working note, 23 December 2026 (Tom: "yes, work on sharing K"). Exact mathematics, no data. The reading at the end is
ruled, R1780 (the same day). Script and output: `runs/sharing-k/`.*

**The question.** From one home a whole ring of places lies across, and home with each is a read (R1772). A single
vantage has one finite capacity, K (R1703). If every read of the ring held K slots at once, the vantage would hold
endlessly many, so one K cannot be had by all of them together. Is it divided among them, or had by one at a time?

**1. One read uses all of K, and already holds everything.** The K slots of the read of a against b, with c left free,
are K wedges round c's leg, each 1/K of the weight, together all of a, b and c. Nothing is over for another read to
hold. Another read is the same K cut round another leg.

**2. A ring of K is one read's.** On the read's ring each slot is the last one turned (R1706). In space every turn has
an axis (Euler 1776), so K joined places go round one leg, which is a pair's read. Two reads held at once are two
rings, not one.

**3. Dividing K is possible, and loses.** Give K₁ slots to the read toward b and K₁ to the read toward c. The K₁ × K₁
places are not even. Both shares are nearer than a thumb for 1/3 of the weight, not 1/4, because the two reads have
home in common. What is held falls short of the bits paid for:

| K₁ × K₁ | bits paid | bits held | lost |
| --- | --- | --- | --- |
| 2 × 2 | 2 | 1.9183 | 0.0817 |
| 4 × 4 | 4 | 3.8151 | 0.1849 |
| 16 × 16 | 8 | 7.7142 | 0.2858 |
| 256 × 256 | 16 | 15.6790 | 0.3210 |
| limit | | | (ln 8π − 3)/ln 2 = 0.3234 |

The slots also come out very unlike: at 256 × 256 the largest is 150 times an even one. (0.0817 and 0.286 were found
by CBU run 7.)

**4. Taking the reads in turn loses nothing.** One read an act, all of K each time. Keep a slot, lay it over the whole
again (the handover, §5), and read toward another place across. The handover about c's leg keeps c's share of the whole
and carries the even weight to the even weight, and each kept slot is carried over the whole evenly. So the next
place is even again and says nothing of the slot just kept, whichever place across comes next: log₂ K bits every act,
none shared between acts. Two million draws agree (three orders of taking them, K = 2 and 7; chi-squared 983 and 1,083
on 1,023, 371 on 342). Without the handover the same two bits lean, 0.3333 against 0.2501.

**5. In turn they place a direction; one alone never does.** Reading always toward b, c's share is never touched, and
the directions with one record stay about 90° wide after any number of acts. Taking b and c in turn, K = 2, they
narrow to about 52° after 4 acts, 22° after 8, 3.9° after 16 and 0.12° after 32 (medians of 200, the widest angle
from 34 of 406 sample directions, so somewhat under the true width).

**6. It needs no root.** Held as squares A = a², B = b², C = c², an act at K = 2 is A, B, C → (A − B)², 4AB, C(A + B),
the first two changed over when b was the greater, and the slot is which of A and B is greater. 300 directions with
whole-number parts, up to twelve acts each, gave the same bits in fractions as in floats.

**What is put in.** That the capacity is the vantage's and is what one act holds (R1703, R1541); the even weight; the
handover. The second read in turn is asked of the kept slot laid over the whole, not of the thing as it first arrived:
that is what removes the overlap. Which place lies across in a given act is not settled here (R1739).

**Classical.** The even weight kept by doubling (Ulam and von Neumann 1947, in the squares); that a turn has an axis
(Euler); the mutual information of a two-dimensional Cauchy. The reading was not searched for.

**The wording, ruled as R1780** (Tom: "yes, record the ruling"). "One act is one read, and that read has all of K. K
is not divided among a vantage's reads: they are taken in turn, an act each, and with the kept slot laid over the
whole between acts nothing is lost."
