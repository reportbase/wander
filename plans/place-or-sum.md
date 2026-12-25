# What keeping a place gives that keeping a sum does not

*Working note, 25 December 2026 (Tom: "is it helpful to our thesis.", then "yes, work out place versus sum"). Exact
mathematics and sums worked by machine (`runs/place-or-sum/check.py`, 2 seconds). No data. Ruled the same day, R1867,
and in the paper at §5, "What keeping a place is for".*

**The question.** A comet keeps a sum: every push it gets is added on. Mercury keeps one end of two (`plans/loss.md`). The
paper's write keeps one place of the K. What does the write get from that?

## In short

1. **A kept place is not moved by small knocks, however many there are. A sum keeps every one of them.** If each knock is under
   half a place, the place never changes (exact).
2. **The quantization loss is paid once.** A sum loses nothing at the start and something at every knock.
3. **It has to be kept act by act.** Put back after every knock it holds; put back after every fifth it mostly does not.
4. **It is no help against one large knock,** nor if the places are too narrow: under about 3½ knocks wide, the sum is
   better.
5. **The place gives time, the row gives depth.** Going deeper comes from handing on from read to read. Keeping it comes from
   keeping places.

## 1. The two keepers

Both stand on the ring and both are knocked. The sum just stands where the knocks have put it. The place is put back to the
middle of its own place after each knock.

*Knocks all under half a place.* The middle moves by less than half, and goes back. So after any number of them it is where it was.
In 400 rings of 2 to 40 places, 200 knocks each, in fractions, none had changed. The sums ended 3.3 places off on the mean, and 16
at most.

*Knocks by a bell curve.* Now a large one comes now and then, and the place can slip. Bits still held of an even start, each
knock's spread a hundredth of a round:

| Knocks | 1 | 10 | 100 | 1,000 | 10,000 | a million | a billion |
| --- | --- | --- | --- | --- | --- | --- | --- |
| The sum | 4.60 | 2.94 | 1.27 | 0.03 | 0 | 0 | 0 |
| 2 places right round | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 4 places | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 8 places | 3 | 3 | 3 | 3 | 3 | 2.99 | 1.65 |
| 16 places | 3.98 | 3.85 | 3.18 | 1.55 | 0.10 | 0 | 0 |
| 32 places | 4.36 | 2.84 | 1.17 | 0.02 | 0 | 0 | 0 |

After one knock the sum holds the most. After ten it is already behind 16 places. After a thousand it holds nothing, and 8 places
have lost nothing to speak of.

## 2. What it costs

The place gives up the quantization loss, w²/12 in the plain terms of an even place w wide, and gives it up once. The sum gives up one
knock's worth at every knock. So:

- For a short wait the sum is better, till the knocks have added up to about what the place gave up at the start.
- For a longer one the place is better if it is wide enough. At **3.46 knocks wide** the two wander alike. Narrower, putting back does harm,
  up to a third more than the sum's. At 6 wide it wanders a tenth as fast, at 10 about 6 parts in 100,000.
- Waiting longer costs a place very little. Choose the best width for the wait, and count the bits given up against one knock's own
  spread:

| Knocks to be outlasted | Best width, in knocks | Bits given up by the place | By the sum |
| --- | --- | --- | --- |
| 100 | 7.7 | 1.3 | 3.3 |
| 10,000 | 9.9 | 1.6 | 6.6 |
| a billion | 13.9 | 2.0 | 14.9 |
| 10⁴⁰ | 27.7 | 3.0 | 66.4 |

(`plans/next-home.md` §3 had the first and last of the place's figures, near enough, from another model.) So how many places can be kept is set by the
knocks and hardly at all by the wait. That is the thing's and its surroundings', and not the read's (R1810).

*What the putting back costs.* It brings several beginnings to one end. A meeting that loses nothing cannot do that, so something is
passed on every time (`plans/keeping.md`). This is why a loss came into it with Mercury: nothing that loses nothing can keep a place.

## 3. It has to be act by act

Eight places, a thousand knocks, put back only after every so many:

| Put back after every | 1 | 2 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- |
| Bits held, of 3 | 3.00 | 2.95 | 0.95 | 0.09 | 0.01 |

Between one putting back and the next the place is a sum like any other. So it is not enough that there are places. Something has to
settle on one of them, again and again, before the knocks have added up to half a place.

## 4. Where it gives nothing

*One large knock.* If the knocks come by a law with much wider ends, the slips are nearly as many as before for any width. With half
the knocks within a hundredth of a round, but the ends as wide as that law's, the sum holds 0.48 of a bit after ten of them and 8
places hold 0.50. After a hundred both hold none.

*A knock and a move look alike.* A keeper that is not moved by a small knock is not moved by a small move of the thing either. So a
kept place by itself follows nothing. It is the next read, with home at the middle of the kept place and places narrower than
before, that tells them apart, if anything does. The write needs both halves.

## 5. The row gives depth, the place gives time

Take a byte and keep it in a row of eight, each the one before doubled round the ring, which is the handover. Keep the row as sums, or
as 4 places each. How often the byte comes back right to its own width, a hundredth of a round a knock:

| Knocks | 10 | 100 | 300 | 1,000 | a million |
| --- | --- | --- | --- | --- | --- |
| Eight sums | 1.00 | 0.89 | 0.26 | 0.02 | none but by luck |
| Eight places of 4 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

So a row of sums goes just as deep at first. Eight plain copies of one sum, by contrast, gain only a bit and a half over one. The
depth is the handing on's work, and a place adds nothing to it. What the place adds is that the depth is still there afterwards.

That sorts the two things the write does. *Moving home, or handing over, is what makes the next read tell something new. Keeping one place of
the K is what makes it stay told.*

## A limit found in recording it

All this is of a place that stays where it was kept, as in a record. The first page's write does not keep the record,
only home and its last step (R1847), and home is itself an amount. Nothing puts it back. But only the gap between home
and the thing is in that write. So a knock to home is just what a move of the thing's the other way would be, and the
next reads put it right as they would that (200 runs of 60 reads, in fractions, the same record and the same gap in
all). For that write, then, keeping one of the K tells which way home should go, and it is not what guards home
against knocks.

## What it does for the thesis

It gives a reason to keep places in a record. The paper has the write keep one of the K places and says what that
costs, the quantization loss. Now it can also say what the cost buys where the places stay kept: with small knocks, a
loss once in place of one at every act.

*It is a reason and not a proof.* It does not show that a write must keep a place, or that anything in the world does so because of
this. For one act, or against large knocks, a sum does as well or better. And how knocks come is paint: nothing here rests on the
stage's law.

## Classical

That a signal cut into steps and made fresh at each station does not gather noise, while one passed on as it stands
does, is the ground of all digital work: Goodall says it plainly of repeaters
([1948](https://calteches.library.caltech.edu/635/), read in part). (Put right the same day: this named Shannon's 1948
paper, from a search's summary. Searched, it says nothing of repeaters.) Cutting to a place of the K is that step. The
3.46 is worked here and not looked up; it is 3.4624, close to √12 and not equal to it. What is ours is only the
reading: which part of the write does which. No number of the series' own (R1698).

## Ruled, 25 December 2026 (R1867; Tom: "yes, record the ruling and add it to section 5")

*Keeping one place of the K costs the quantization loss once. Keeping an amount costs something at every knock.* So a kept place outlasts
any number of small knocks, if it is wide against them and is settled again at every act; one large knock undoes it. Moving home makes
the next read tell something new, and keeping a place makes it stay told.
