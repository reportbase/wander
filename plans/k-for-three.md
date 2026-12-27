# What would K be for three members at once?

27 December 2026 (Tom: "Explore K for three"). `plans/nexus-facts.md` left it open: a plate tells how three members
stand all at once, a read tells one relation, and what a K for the whole triangle would be, places on the plate and not
on a line, had not been looked at. The mathematics is classical and exact but for the decimals named. Nothing here is
evidence about the world, and there is no new number (R1698). `runs/k-for-three/check.py` (output `check.txt`) works all
of it.

## The answer

**There is none, in the sense K has for a pair. K belongs to a read.** For a pair, any whole number of places will do,
all alike, as many as you like. For three members at once there are only nine counts of places that are all alike, and
none is over sixty.

What there is instead:

| How three members are told | Places alike | How fine it goes |
| --- | --- | --- |
| all three at once | yes | nine counts only: 3, 4, 6, 10, 12, 15, 24, 30, 60 |
| one number about one of them, b/a about c | yes | any K, and c is not told |
| one number about a = b = c, which way the three lean | yes, a, b and c too | any K, and how far they are from equal is not told |
| one read to each pair, kept together | only at K = 1 and K = 2 | any K |

So fineness and places alike cannot both be had for three at once. This is why a read has one relation and takes three
members pair by pair: it is only there that K can be whatever it needs to be.

## Places alike, all three at once

"Alike" is meant as in the paper (R1824, R1826): some move of the whole takes reads to reads, the set of places to
itself, and any place to any other. For a pair such a set is a ring of places, and there is one for every whole number.
For three the moves that keep a set are one of the finite families of turns, and they are few (Klein 1884). Either every
place in the set touches one and the same place, which is then preferred, or the count is one of the nine.

Three of the nine are told by a, b and c themselves:

- **3**: which of the three is greatest.
- **4**: which side of nought each stands on. It is what reads at K = 1 leave, one to each pair.
- **24**: their order, and their sides. It is what reads at K = 2 leave, one to each pair, each edge being where two
  members are equal or one is nought. Within the triangle with none negative it is the six orders.

The **sixty** are cut by the golden ratio. a, b and c can still be renamed round, a to b to c, but no two of them can be
swapped. And a, b and c are only one of five sets of three members in it, none before the others. Of its fifteen edges
only a = 0, b = 0 and c = 0 have to do with a pair. The other twelve mix all three, so no reads of a, b and c two at a
time give them, at any K.

## Why it stops

**A place is no small copy of the whole.** On a pair's read every place is like every other place, longer or shorter,
and like the whole laid open. With three members the corners of a place settle its weight. A three-cornered place whose
corners add to 180 degrees and x more has x/360 of the whole (Girard 1629). One of the 24 has corners of 45, 60 and 90.
Nothing smaller has those corners, and nothing larger. So a place cannot be cut into places like itself, and there is no
going on.

On a flat triangle there is. It can be cut into n² alike, for every n, each a small copy. But that is the even weight
laid on the shares, which the steps do not keep. It is the chord's mistake again, with one member more (§2). Cut the
triangle at its three nexuses, and by its real weight the middle piece is 1.62 times a corner one.

## The handover is a pair's too

The paper had this already, and this plan first missed it: §5, "With three members the cycle is still a pair's", has
that only for two members does a handover leave the stage as it was. What is added here is a reason, and what becomes of
the three. The handover lays the kept place over the whole again. With three at once there is nothing to lay over: the
kept place is not the whole's shape. And handed over pair by pair the three come apart. The relations of three members,
b/a, c/b and a/c, multiply to 1. For a, b and c of 1, 2 and 3 they are 2, 3/2 and 1/3. Handed over at K = 2 they are
3/4, 5/12 and −4/3, which multiply to −5/12. Those are not the relations of any three members. So a cycle by the
handover holds three members as pairs, each with a record of its own. Taken by a move (R1836), home goes to another
place and the three stay three.

## One read to each pair, kept together

This is how three members are told as finely as one likes, and it is a record of reads, never one read (R1764, R1872).

- At K there are 3K² − 3K + 1 places in the triangle with none negative, less one for each place where three edges meet.
  Three meet where their slopes multiply to 1 (Ceva). That is 3K − 5 times for an even K and never for an odd one, tried
  from K = 2 to 60 and not proved.
- At K = 2 that is the six orders. **Past K = 2 the places are never alike** (exact: too many for the nine counts, and
  more than can touch one place). At K = 3 the largest is 7.8 times the smallest, at K = 16 over a thousand times.
- They leave less than three reads' worth. At K = 2 it is 2.58 bits and not 3, at K = 16 8.96 and not 12: the third read
  is mostly told by the other two.

**What each misses** (computed), the quantization loss carried to three, the share of what a shift of home would show:

| | places | misses |
| --- | --- | --- |
| all alike, the four | 4 | 0.595 |
| all alike, the twenty-four | 24 | 0.155 |
| all alike, the sixty | 60 | 0.071 |
| a read to each pair, K = 3 | 76 | 0.069 |
| a read to each pair, K = 8 | 600 | 0.010 |
| a read to each pair, K = 16 | 2,712 | 0.0025 |

So places alike never get under 0.071, which is between what a pair's read misses at K = 3 and at K = 4. Three reads at
K = 3 already miss less. A threshold finer than that (R1876) is met by no set of places alike, and three members under
it are told pair by pair or not at all. The three reads' loss falls as 1/K², as a pair's does.

Nor do places on the whole give every read its K places. The 24 cut the read from c through a = b = c at 54.7 and 90
degrees, one long place and one short. The K places are each read's own, laid from its home (R1830), and are not cut
from places the whole already has.

## What goes on to any count of members

K = 1 and K = 2 are more than the first two of a row. With a read to each pair, K = 1 cuts n members into 2^(n−1)
places, all alike, and K = 2 into 2^(n−1)·n!, all alike, for any n: a renaming and a change of sides take any order to
any other (counted to n = 6). They are the sides, and the orders with the sides.

That fits what the nexus facts found. A pair's nexus is *equal* and *half way* at one place, and with three members
*equal* goes on and *half way* stops. An edge at K = 2 is where two members are equal, and order asks for nothing else.
Every finer edge is a part of the way from home to what lies across, and that is a pair's. So:

- **with *equal*, for any count of members:** the median place, comparing, order, a balance, and reads at K = 1 and 2
  with their places alike;
- **with *half way*, for a pair:** the end of the thumb, a K that can be any whole number, the handover.

## About a = b = c

The third row of the first table was not expected. Stand where all three are equal, and ask only which way the three
lean from there. That is one number, √3(b − c)/(2a − b − c), so it is a pair's kind and can be cut at any K, and it
treats a, b and c alike: they stand a third of the ring apart. What it leaves out is how far from equal they are. (1.1,
1.2, 1.4) and (101, 201, 401) lean the same way.

It is in use. Of the red, green and blue of a point on a screen it is the *hue*, and what it leaves out is told apart as
saturation. Six sectors of hue are the six orders. It also answers a little of the second open item of
`plans/nexus-facts.md`: with three members, what lies across from the nexus is a whole ring of places, and the hue is
which of them.

## Where the twenty-four are met

A crystal with a cube's symmetry cannot tell its three axes apart, nor either end of one from the other. The ways a line
can lie in it fall into 24 alike triangles, and those who work on metals draw one of them, the standard triangle. They
are these 24. (Classical, from memory; no source was opened.)

## What this does not show

- *That no other sets of one shape are possible.* The nine counts are for places alike by a move of the whole set.
  Places of one shape laid without such a move were not gone into. For triangles Ueno and Agaoka (2002) list all of
  them, not opened.
- *That places must be alike.* Any number of places can have one weight each with their shapes unlike, as in CBU run 7
  and HEALPix. The paper's K asks for alike and not only for one weight (R1826), so these have no K in its sense.
- *What happens past three.* Only K = 1 and K = 2 were tried for more members.
- *That a K for three was ever missing.* Nothing in the paper needed one. It says a read has one relation, and this is a
  reason why it is as well that it has.
- *Anything new.* The finite turns, Girard, Ceva, hue and the crystal's triangle are all classical. Two short web
  searches (standard, 27 December 2026) for the reading, that a count of places free to be any whole number belongs to
  one relation and not to three, did not find it stated, and that is a thin search.

Added to the paper the same day (Tom: "Add K for three"): §2 "K is a read's, and not three members' at once", with claim
C2.41. No premise is moved and no ruling is recorded. `places-for-three.html` shows it (`plans/claim-demos.md`, section 23).

**The kinds of place**, counted for essay 71 the same day (Tom, asked whether to write it: "yes"; section 8 of the
check). Places are of one kind when a renaming of a, b and c with their sides takes one to the other. There are 24 such
ways, so never more than 24 places of a kind. A read to each pair leaves one kind at K = 1 and 2, five at 3 and 4,
thirteen at 5 and 6, twenty-five at 7 and 8: (K² + 1)/2 for an odd K, and as many for the even K after it. That follows
from the counts of places above, which hold at every K (below). A larger K gives more kinds of place and never more of
one. Two places at random are of one kind one time in four at K = 3 and one in twenty-five at K = 8. The largest place
was never over 3.2 times the even share at the K tried, up to 32, and what makes the largest so many times the smallest
is slivers, where three edges all but meet: their slopes multiply to 1.016 at K = 7 and to 1.0005 at K = 11, where the
largest is 1.5 million times the smallest.

**At every K** (the same day, for the paper; section 9 of the check). The counts above rested on where three edges meet
in one place, tried to K = 60. It holds at every K. The three slopes multiply to 1 exactly when four cosines add to
nothing, and Conway and Jones (1976, Theorem 7, read as Lángi, arXiv:1706.03036, gives it) list every way that cosines
of such angles can. Either they cancel two and two, and then one slope is 1 and the other two are s and 1/s, or all four
angles are multiples of π/30 or of π/42, and those were all tried and give nothing else.

**Searched for** (27 December 2026, two short web searches): the kinds were not found counted. The nearest are counts of
the places a *flat* triangle is cut into from its three corners, with the angles cut evenly (OEIS A277402, E. Beihl
2016, "3-Portolan numbers") or the sides (A092098, H. Pfoertner 2004). The first is the same as ours at every K to 40
but the multiples of ten, and the second leaves ours first at K = 15. Both pages were read, and neither counts places by
kind.
