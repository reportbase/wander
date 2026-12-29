# How much of the record a moving stream needs

*25 December 2026. Tom: "maybe its not so much not knowing N but that A and B are continuous streams" (R1843); then, of
what to do next, "yes, work out how much record a moving stream needs". Ruled the same day (R1845). Script:
`runs/moving-record/check.py`.*

## The question

The first page puts in, with the keeping of a place, one of two things: the whole record, or a stretch (R1836). That
was worked out for a thing that holds still. A stream goes on changing. How much of the record can a cycle then use?

All lengths here are in slots of the read, so a slot is 1. The thing moves by m slots between one read and the next. The
ring is a pair's, and homes go on by moves alone, with nothing stretched.

## What was found

**1. The whole record is worth one step.** Say the thing moves at most m slots between reads, m no more than a half.
Kept whole, the record tells it to within 2m just after a read, and no choice of homes does better. The same is had
with nothing kept but where home is: at each read home goes one step, of size m, toward the side the kept place is on.

Why. Before a read the thing is known to a width W. The edge at home cuts that in half, and the thing then moves up to
m either way, so W goes to W/2 + 2m. That settles at 4m, where home goes from one middle to the next by exactly m.

**2. A thing that wanders gives the same.** Let its moves be at random, with spread m and none preferred. Then one step
of m keeps home as near as the whole record does, 1.260 m against 1.259 m, give or take 0.002 (m = 1/16, normal moves).
The mean distance by a step of s is exactly m · (s/m + m/s)/2, whatever the law of the moves, which is least at s = m.
The proof is a line: the distance squared changes by −2s times the distance, plus s² + m², and on the whole does not
change. So a step twice too large and one twice too small cost the same, a quarter more.

**3. How far back the record reaches.** Homes set by the last few kept places alone come up to the whole record after
about log₂(1/m) places and a few more: 12 at m = 1/64, 8 to 12 at 1/16, 3 or 4 at 1/4. Older places add nothing seen.

**4. The last kept place alone.** With home put at the middle of the last kept place, the step is half a slot. That
needs no step chosen and no record. It tells the thing to within 1/2 + m, against 2m. So it is within twice the best
once the thing moves a sixth of a slot between reads.

**5. Where a cycle gains nothing** (at the widest; on the mean it gains still, 0.197 of a slot against 0.289 for even
moves up to half a slot, `runs/moving-record/average.py`, found later the same day). From half a slot between reads on, no rule for homes does better than leaving home
where it is and keeping nothing: a slot, either way. So what a cycle gains, it gains from the thing's being slow against
the slots. Of a thing that holds still it gains without end, and of a moving one down to 2m and no further.

**6. The stretch runs out.** Each handover stretches the thing's moves by K as well. After about log(K/2m)/log K of
them one move is half the ring, and the place kept no longer says where the thing is at the next read: 6 handovers at
K = 2 and m = 1/64. To go on, the cycle has to come back out, which is one thing more. By a move it goes on as it is.

## What it means for the first page

"The record or the stretch" is the price of a thing that holds still. There the step has to halve at every act, so
something must hold which act it is, or the whole record. For a moving stream the step stays the same size. So home by
itself is enough, and the write's clause could be one sentence: *something keeps one place of the K, and home goes one
step toward it.*

It is not free. The size of the step is one number, the stream's own m. The whole record needs that number too, to say
how far its old places have gone out of date, so nothing is put in that was not there. If no step is chosen, half a slot
is the one the read itself has, and it does within a factor of two for a thing that moves a sixth of a slot or more.

## Limits

- The start is slower by fixed steps. From the first kept place home goes m at a time, up to 1/(2m) reads, where the
  record takes about log₂(1/m).
- A thing that goes one way by more than a step a read is lost by fixed steps, until its kept place is no longer the
  one next to home.
- Point 1 is exact, and point 2's mean distance is. The comparison with the whole record in 2, and 3, are computed, on
  streams made for it. They are no evidence about the world.
- That something in the world makes such a step is not shown. R1833's home, drawn smoothly toward the thing, is another
  case: it has no jump and keeps no one place of the K at each act.
- Reads are sharp here. A read that errs, as one photon does, is not looked at.
- Three members are not looked at.

## Known beforehand

One bit an act and a fixed step is the up-and-down method (Dixon and Mood 1948) and delta modulation. The series ran it
as BTL (runs 1 to 3), where it held as close as a filter with the same memory on two measured sets. RTM found the pivot
moved holding deeper than the handover on a moving stream (§4), which point 6 says again. One web search found no
statement that one fixed step equals the whole record; that is thin, and it may well be known. No new number is claimed
(R1698).

## Ruled, 25 December 2026 (R1845)

> Of a thing that moves between reads the whole record is not needed. Home goes one step toward the kept place at each
> read, the step as large as the thing's own move, and that tells it as closely as the whole record would. The record
> or the stretch is the price of a thing that holds still, where the step has to halve at every act. The step's size is
> the stream's, and is put in. Where the thing moves half a slot or more between reads, a cycle gains nothing over
> reads that stand alone.

## As it stood in *Reads and Writes* §5 until 29 December 2026

*Kept here word for word when §5 was shortened (Tom: "Apply and go on"; `plans/section-5-cuts.md`, C). The paper now
gives the result and points here for the figures.*

*No one step is best both ways.* Let a thing move evenly by up to m either way, so that σ is 0.577 m. Just after a read
a step of m leaves home 0.577 m from it (root mean square) and never more than m, as the middle of all the record allows
does. A step of σ leaves it 0.394 m, as the record's best guess does, but now and then far more than m, and no bound is
had (computed, `runs/section-5-cold/check.py`, `third.py`).

*With no step chosen.* Put home at the middle of the last kept place, and the step is half a slot. That tells the thing
to 1/2 + m, within twice the best once m is a sixth of a slot or more. From half a slot on, no rule for homes narrows
the widest the thing can be out, half a slot either way, below what leaving home where it is gives. On the mean a cycle
still gains there: for a thing that moves up to half a slot either way, evenly, the distance after a read is 0.197 of a
slot by the record's best guess and by one step of σ alike, and 0.289 by reads that stand alone (root mean square,
computed, `runs/moving-record/average.py`). So what a cycle gains is most from what is slow against the slots: without
end from a thing that holds still, and down to 2m, at the widest, from one that moves.
