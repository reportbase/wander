# Below the slot: what the K-slot cycle taught

*The fiftieth of a series of essays on what can be known from where one stands. Draft, 19 December 2026 (Tom: "write an
essay on what ksc taught"). It tells what KSC found in its first run (`plans/ksc-plan.md`; the runs file §78): Thomas's
step, known exactly, kept through the read–write cycle in four ways, and what each way keeps, loses and pays. It can be
read alone; essay 48 tells where the step comes from. It is written in R1690 to R1696's terms. What a fixed rounding does
to a constant step is classical; the reading is the series' own.*

## A clock that only shows the hour

Take a clock with only an hour hand, and a rule: each minute, look at where the hand points, move it on by one minute's
worth, and then set it back to the nearest hour mark. A minute is a twelfth of a degree of the hand's turn, far less than
half an hour's mark. So each minute the hand is moved a little and set straight back. The clock never moves. Every
minute is real; none of them is kept.

That is what KSC found, on a play from physics instead of a clock.

## The play and the four keepings

The play is THP's: a velocity at half-slope ½, which is four fifths of the speed of light (essay 48: a half-slope w is
a speed 2w/(1 + w²)), turned a little each step, and each step leaving the moving frame turned back by Thomas's small
step, a half-turn slope of −40/6001 (Ω₁ ≈ −0.0133 rad in the writer's angle). After a thousand steps the frame has
turned back by two whole turns and a leftover slope of 0.40 (13.33 rad). THP had already shown that the step can be
held exactly as a pair of fractions. KSC asked how the run of steps can be kept, four ways.

**The exact record**: every step multiplied in, in fractions. Nothing lost; but the record grows by about fifteen bits a
step, 15,288 bits after a thousand, and does not stop growing.

**Floats**: the same, in fixed-size numbers. 128 bits, and a leftover slope of about 5·10⁻¹⁵ by the end.

**The K-slot write**: the cycle's own way. The frame's turn is kept only as one of K slots, equal in heat, which here
means K equal arcs of the whole turn (laid in the writer's angle and read back by an arctangent; the single
vantage reads the same slots by the handover's signs, with no call, as the fourth run showed). Each step, the kept slot's middle is composed with the step and read back into a
slot, and only that slot is kept: log₂ K bits, the same at every step.

**The count**: keep only how many steps there have been, and the one step pair. The frame is then the step raised to
the count, worked out when it is wanted.

## Nothing kept below the slot

For K from 2 to 128 the slot never moved. Thomas's step is smaller than half of every such slot, so each act composed
the step onto the kept slot's middle, read the result back, and found it in the same slot. After a thousand steps the
frame was kept at no turn at all, and the whole of it was lost: two whole turns and a
leftover slope of 0.40. That is the clock with only an hour hand.

It is worth saying plainly what this is about the cycle. The thesis says a write keeps one slot and the handover lays
the kept slot over the whole sweep again, the next act on the same stage (R1653). KSC shows what that leaves out: the
part of the play that falls inside the slot. A cycle that carries nothing but the slot has no memory below the slot.
Small steps repeated are not added up; they are rounded away, every time.

## Above it, a straight line

At K = 256 the slot first moves, one slot a step. But one slot's step has a half-turn slope of 0.0123 and Thomas's step
0.0067, so it overshoots by 84%, and after a thousand steps it is two whole turns and a slope of 0.80 off: almost as far
as standing still, the other way. As K grows the slot fits the step better, and the leftover slope falls: 0.15 at
K = 8,192, 0.0022 at 65,536, 0.00077 at about a million.
But at every K it grows in a straight line with the number of steps. The step is the same every time, so its rounding
is the same every time, and the errors never cancel. Every K predicted held exactly: the slot moved by the nearest whole
number of slots to the step each step (Ω₁K/2π in the writer's angle), at every K from 2 to 2²⁰.

## Binary digits of a turn

One thing was not predicted. The error does not fall with every doubling of K. It sits flat from K = 512 to 2,048, again
from 16,384 to 32,768, again from 65,536 to 524,288. Written in binary as a fraction of a turn, Thomas's step is
0.000000001000101100001…, and the flat stretches fall exactly on its zeros.

So the K-slot write keeps the step as binary digits: log₂ K of them, the step rounded to that many places of a turn.
Doubling K buys the next digit; where that digit is 0, the step was already as well kept as it could be, and the doubling
buys nothing. The cycle's slots and the number system are the same thing here, as R1649 says: K slots are log₂ K bits,
and on a turn the bits are the step's binary expansion, cut off.

## The cheapest exact keeping was a count

The count kept the frame exactly in 29 bits: ten for the number of steps, nineteen for the one step pair, 6001 − 40i.
Raising the pair to the thousandth power gave exactly the exact record's frame; in floats, by repeated squaring, it came
within a leftover slope of 1.5·10⁻¹⁵. Against 15,288 bits for the record that kept each step, it is five hundred times smaller.

It is cheap because the play is simple: the step never changes, so the steps need not be kept, only counted. And the
count is not the K side's way. It is the record of writes counted, R1607's third way to the whole, the N side. On this
play the whole is kept best by counting writes, not by keeping the slot each write leaves.

## The K a play demands

How large must K be for the slot to move at all? Large enough that the step reaches past the middle of home's slot: 236
at half-slope ½ (π/|Ω₁| in the writer's angle), so 256; at half-slope ¼, 0.47 of the speed of light, 1,178, so 2,048;
at half-slope 1/10, 0.20 of it, 7,776, so 8,192. All three came out as written. Thomas's turn is of second order in the
speed, so the K it needs just to register grows as 1/(β²t): small effects need large K. This is R1659's link to physics
in a concrete case: the K a write needs is set by the play, by the size of what it must keep against the size of a
slot.

## What it means, and what is next

KSC does not count against the read–write cycle; it marks where its plainest form stops. A cycle of K fixed slots, each
act laid on the last kept slot, is a poor way to add up a small step repeated. Something has to carry more than the slot:
a count, a growing record, or a layout that puts the slots where the step is.

The series has a tool for the last of these, and KSC did not use it. The thumb places the read and K only sets how fine
it is (R1661). Here the slots were laid evenly round the whole turn, as if the thumb were the whole turn. Set the thumb
at the step's own size, and the step lands near the corner, where the slots are finest; the dead band may close at small
K. That is the next run, and it tests the cycle on its own terms. A second run would let the step vary, to see whether
rounding then cancels.

## What it is, and what it is not

What KSC shows is quantization, known: a fixed rounding of a constant step does not average out, and a step smaller than
half a quantum is lost. The numbers are new only because the play is Thomas's. The reading is the series' own: what the
cycle's write keeps of a play, that it keeps the step's turn as log₂ K binary digits, that the whole is kept most cheaply
by a count on the N side, and that the K needed is set by the play.

It is not about relation space: the play is the boost. It used no measured stream. And it tried one layout only, equal
slots round the whole turn with home at a slot's middle, a choice made before the run and recorded. Two small things in
the plan were wrong and are owned: home's place was not fixed in it, and it put the count at 36 bits, counting the step
pair's second part as 13 bits where it is 6.

*Dated note, 19 December 2026 (Tom: "why arctangent that make me uncomfortable", then "yes, correct the records and
restate the errors as slopes"; R1697): the errors here are leftover slopes, the half-turn slope of the whole frame's pair
against the kept frame's, with whole turns counted; for small errors the slope is about half the angle. The runs measured
them in radians, through the arctangent, which is the writer's translation, and the first three runs laid or read their
slots through it as well; `runs/ksc/slopes.txt` gives each in both.*

*Note, 20 December 2026 (R1698; Tom: "proceed with your recommendation", then "yes" to bringing the essays in line): a
stock-take sorted every run on the cycle by what could show the hypothesis false
(`../../plans/stock-take-3-dec-2026.md`). What KSC's first run found is identities of the slots and a known step kept,
a reproduction. None of it could have failed because the hypothesis was wrong. The read–write cycle stands as a
complete π-free reformulation, adequate wherever it has been taken, that as stated predicts nothing of its own: its
tick and K are free numbers, and its weight is a premise. What it says the write keeps or loses is true of the
construction, not evidence about the world. Runs on it wait for a claim that commits to a number the classical account
does not give: the tick tied to something the cycle names, or a thing's K named before its data.*