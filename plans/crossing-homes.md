# Do reads out of any two homes cross without a jump?

*27 December 2026 (Claude; Tom, asked whether to work out whether crossing without a jump holds from any two homes:
"yes, work out whether it holds from any two homes"). R1907 had it for reads out of a, b and c, and left the rest put
in. `runs/crossing-homes/check.py`, two seconds. Exact mathematics and an argument, so no predictions were written.
Ruled the same day, R1911, and in §2, "Why reads should cross without a jump".*

**The answer.** Yes. A place is told by two ratios, b : c and c : a, so two numbers tell every place, and two numbers
leave no room for near reads to pass each other by. Any two reads then cross in one place, and near reads near by,
whatever the homes. What it uses is that a, b and c are all the members. With a fourth it fails.

So how reads cross need not be put in by itself. It is the same as saying that there are three members and no more.
That is a swap, and no premise is saved.

## 1. How it goes

Take two homes p and q, and a read out of each, r and s, that cross at x, and x is neither home.

1. *Joining makes no jump, from any home.* From a, the read to a place is told by its b : c, which changes without a
   jump as the place does. Where no place is preferred a move takes a to p, reads to reads and without a jump, so the
   same holds from p, and from q.
2. *Tell each place near x by its two reads*, the one out of p and the one out of q. That is two numbers. No two
   places have the same two, since two reads share one place at most.
3. *Two numbers in and two numbers out leave no gap.* Places near x are told by two numbers already, b : c and c : a.
   Two numbers told by two numbers, without a jump and never twice the same, fill some room round where they start
   (classical: Brouwer 1912). So every read out of p near r crosses every read out of q near s, and near x.
4. *Reads near r and s that miss p and q cross too.* Near x, use the two numbers of step 2 for the places. A read near
   r goes from one side of s to the other, staying near r, and a read near s does the same across r. Two such must
   meet (classical). A near read could fail to go across only by turning back there, and then it would lie twice along
   r and cross some other read twice.

**And any two reads do cross.** Reads close, so the places hold their limits: a row of places never runs off to one
that is not there. Take the pairs of a read out of p and a read out of q, leaving out the read that joins p and q.
Those pairs that cross have room round them (step 3). They also leave no edge out: if pairs that cross draw near to a
pair, their crossings draw near to some place, and it is on both reads. The pairs are in one piece, so all of them
cross. For any two reads take p on the one and q on the other.

So from two homes to any two, and from near to all, with nothing put in for it.

## 2. What it uses, and what happens without it

| Left out | What then |
| --- | --- |
| Three members and no more | With a fourth, a place near x is told by three numbers and a pair of reads by more. Of 3,000 pairs of reads that cross, one moved by a thousandth, none still crosses (check B). |
| One read at most between two places | Rings of one size on a flat stage: two that touch come apart when one is nudged, about half the time (999 of 2,000, check C). |
| Reads that close | The flat stage. Near reads still cross near by, since steps 1 to 4 do not use it, but two reads can miss, the parallels. |
| No place preferred | Not needed, if joining is said to make no jump from every home. On a stage of bent reads, where places are not alike, 20,000 pairs of reads out of homes anywhere cross in one place each (check A). |

## 3. What it changes

R1844 went the other way: from how reads cross it got that two numbers tell a place, so that there is no fourth
member. This is the way back. The two are one statement, given the rest: *two numbers tell a place*, and *reads cross,
near ones near by*. Either can be put in.

The first says more plainly what it is about: how a, b and c stand is all there is to a place. That is the reason for
the clause, of the kind R1904, R1906 and R1907 give for the others: a relation is of its members and of nothing else.
What it does not say is why there is no fourth. No read is changed by one (R1844), and how many members there are is
the shape's and in no read (R1764, R1769), so no read could give the reason.

All of what is put in for the read then has a reason:

| Put in | The reason |
| --- | --- |
| The K places, alike | Nothing marks a place, a and b having no size (R1904) |
| A third is possible | With no size a ratio is told by crossing, and a pair has nothing to cross (R1906) |
| Any two places have one read between them | How b and c stand does not hang on a, and nothing marks a home (R1907) |
| Reads cross without a jump | How a, b and c stand is all there is to a place |

Still put in with no reason given: that what is read is a relation of a and b told by one number, without a gap
(R1837).

## Limits

- Argued. Step 3 rests on Brouwer's theorem, and step 4 and the crossing of all pairs are in short form. No
  mathematician has read it.
- That crossing comes by itself on a surface is classical in kind: Salzmann's planes on surfaces (1969) and Löwen's
  stable planes (1983) have it nearly so, from memory. Not searched for.
- The scripts show cases. They do not prove it.
- No new number (R1698).

## Ruled, 27 December 2026 (R1911; Tom, asked whether to record the crossing from any two homes as a ruling and add it to section 2: "yes")

*Reads out of any two homes cross in one place, and near reads near by. It need not be put in by itself: a place is
told by how a, b and c stand, which is two numbers, and with one read between any two places, joined without a jump,
two numbers leave near reads no room to pass each other by. Reads that close then all cross. It takes a, b and c to be
all the members, and with a fourth it fails. So how reads cross, and that there is no fourth, are one statement said
two ways. The reason for it is that how a, b and c stand is all there is to a place, and why there is no fourth is not
in any read. No premise is saved. Argued.*
