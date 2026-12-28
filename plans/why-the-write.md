# What is put in for the write, and which parts have a reason

*28 December 2026 (Claude; Tom, asked whether to go through what is put in for the write and list which parts have a
reason: "yes, go through the write"). Exact mathematics and things made for it, so no predictions were written.
`runs/why-the-write/check.py`, four seconds. Ruled the same day, R1929, and in §5, "Why the parts of the write".*

**The answer.** Given a thing to be told, two parts are held with no reason for them: that something is kept at each
read, and that the next read is a read of what was kept. Together they are what a cycle is. Every other part has a
reason. Three of the reasons were not in the paper: why home goes to the middle, why home moves at all, and why it
stays between reads. The first of these corrects what one might expect: the middle is not the home that leaves the
most bits.

## The parts

| Part | Its reason | Where |
| --- | --- | --- |
| A thing stands at a place on the read | none; held. It is what there is to be told | first page |
| At each read something is kept | none; held. Without it there are reads and no cycle | §4, R1746 |
| What is kept is a place of the K, and not an amount | a place put back at every act outlasts small knocks, and an amount takes in every one | R1867 |
| One place, and the one it is in | the K places hold the whole and do not overlap. That it is kept for certain is not asked | R1848 |
| The next read is a read of what was kept | none; held | R1900 |
| Home moves | so that the step is never nothing | here, 2 |
| Home goes to the middle | it needs no number, and it is the nearest home can be sure of being | here, 1 |
| Home stays until the next read | nothing has been kept in between, and any other rule needs a count | here, 3 |
| The next places are no wider than the step | two places, the fewest a read has, within what was kept | R1900 |
| K can change | it follows from the last. K is a whole number, 2 or more, as any read's is | first page |
| All the places are there to be kept | the read's: it holds the whole | first page |
| The line of the next read | not put in: the write holds on any | R1910 |
| When the next read comes | left to physics | R1866 |
| The read leaves the thing where it was | not put in: see 4 | here, 4 |

## 1. Why the middle

- **It needs no number.** Change the two ends of a place over and only two points stay where they were: its middle,
  and the point across from that (exact; check A). The two have the same edges, so a read from either has the same
  places, and only the middle is in the place that was kept. Any other home is a part of the way along, and which part
  has to be put in. The two ends can be told apart, one being nearer the old home, so another rule is possible.
  Nothing in the read picks its number.
- **It is the nearest home can be sure of being.** A still thing may be anywhere in the place. From the middle it is
  half a place off at most, and from any other home it can be more (exact; check B).
- **It is where the third clause means what it says.** With home a part f of the way along from the near end of a
  place beside it, the step is f of a place, and the thing can be 1 − f of one away. So for f under a half a still
  thing can be farther off than the step. For f over a half one side of home holds less of the place than the other,
  so which side is no longer an even question. Only at the middle is neither so (exact).

*It is not the home that leaves the most bits.* With f under a half K grows faster, and for f from a quarter to two
fifths home is nearer a moving thing too (check C):

| f | still thing, K after 24 reads, in doublings | moving thing, how far off, over the move |
| --- | --- | --- |
| 1/10 | 38 | 0.36 |
| 1/4 | 30 | 0.28 |
| 1/3 | 28 | 0.26 |
| 1/2, the middle | 23 | 0.32 |
| 2/3 | 13 | 0.62 |
| 9/10 | 4 | 11.6 |

That is a larger K at work, as with places narrower than the step. So this is no reason for the middle, and it should
not be given as one.

## 2. Why home moves at all

A thing that holds still does not need it. Leave home where it was and double K, and every kept place is half the last
and inside it, a bit a read, the same as by the first page's write (exact; check D).

What moving gives is the *step*. Home is an edge of its own read, never inside a place. So the middle of any place is
half a place from home or more, and the step is never nothing (exact). The next places are no wider than the step, so
there is always a finite K that will do. If home stays, one could take instead the gap between the middles of the last
two places kept. That gap can be nothing: the same K twice gives it, and so does K = 3 and then 9 with the thing at a
middle. Then no finite K is large enough. This leans on K being finite (R1926).

So moving home is what lets one rule say how wide the next places are, for a thing that holds still and one that does
not. It is a reason, and no proof that there is no other rule.

## 3. Why home stays until the next read

What moves home is a write, and between two reads nothing has been kept. If home went on by itself, how far would have
to be said: by its last step, or by that and the change in it, and so on. Each is one more count put in, and staying
is the one that puts in none. It still favours a thing that holds still, and which way of going on suits a thing is
the thing's (R1863). So this is a reason why staying is the plain case, and none why a thing should suit it.

## 4. Something that looks put in and is not

Does a read leave the thing where it was? The page never says. It need not. Only how home and the thing stand counts,
so the thing knocked one way and home knocked the other leave one record (exact; check E; R1867 has it). A read that
knocks the thing is a move of the thing's, and the page allows any moves. If the knock goes with the place kept,
"moves not told by the ones before" fails, and the figures for a moving thing are not for that case. That home cannot
run away still holds.

## Limits

- The reasons are argued, and those marked exact are exact of what they say. None is a proof that a write must be so.
- "It needs no number" is a reason of the plain kind: it says what would have to be added, not that nothing adds it.
- The table by f is of things made for it, beside a sharp answer and along one line.
- That the middle is the nearest one can be sure of being is classical. No source was looked up. No new number
  (R1698).

## Ruled, 28 December 2026 (R1929; Tom, asked whether to record it as a ruling and add the reasons to section 5: "yes, record the ruling and add it to section 5")

> Of what is put in for the write two things are held with no reason: that something is kept at each read, and that
> the next read is a read of what was kept. The rest has reasons. Home goes to the middle because that names no
> number, and it is the nearest home can be sure of being; it is not the home that leaves the most bits. Home moves
> because it is an edge of its own read, so its step is never nothing and a finite K always serves. It stays until the
> next read because nothing is kept in between. Say "argued"; never that a write must be so, nor that the middle is
> best.
