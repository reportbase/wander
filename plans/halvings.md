# J and the halvings

*J here is the quantization loss (R1851).*

*25 December 2026. Tom: "it would be pure poetry if the fish eye distortion is the bridge between the continuous and
the discrete"; "yes, write up J and the halvings once the check is back". Ruled the same day (R1853). Script:
`runs/halvings/check.py`.*

**In short.** J is the steps home has not yet taken. Each step is one bit, and what a read holds is the cosines of all
the steps still to come, squared and multiplied. So J ties the read to the write: the read misses exactly what further
writes would bring.

## One halving

A read of K keeps one place, π/K wide on a ring 2π round, and home goes to its middle. Read again at K = 2 and home
goes to the middle of one half or the other, a step of π/4K one way or the other. That is a read of 2K in all. And

> held at K = held at 2K × cos²(π/4K), held being 1 − J.

The number in the cosine is the step itself. This is exact, at every K, being only sin 2x = 2 sin x cos x.

## All of them

Go on halving. The steps are s, s/2, s/4 and so on, with s = π/4K, and

> 1 − J = cos²(s) × cos²(s/2) × cos²(s/4) × …

At K = 2 that is cos²(π/8) cos²(π/16) … = 8/π² = 0.811.

*Why a cosine for each.* Where the thing stands in its place is the sum of the steps, each one way or the other. If the
thing may be anywhere in the place, the sides are even and say nothing of each other: they are fair bits. A step of s
whose side is not told keeps the cosine of s. Bits that say nothing of each other multiply.

*For fine reads* J is the sum of the squares of the steps still to come, (4/3)s² = π²/12K². So the next halving takes
three quarters of J, and the next three quarters of what is left.

**Every bit is a whole bit, and each is worth a quarter of the last.** The bits go on without end, and what they bring
adds up to J, which is finite. That is how a K need be only so large.

## The discrete over the continuous

What is held can also be written as a fraction:

> 1 − J = (2K sin(π/2K))² / π².

| K | On top | Below |
| --- | --- | --- |
| 2 | 8 | π² = 9.8696 |
| 3 | 9 | the same |
| 4 | 32 − 16√2 = 9.3726 | the same |
| 6 | 72 − 36√3 = 9.6462 | the same |
| 16 | 9.8379 | the same |

The top is the count's. It is had by square roots from 8 or from 9, a root for each halving, and at K = 2 and 3 it is a
whole number. The bottom is the whole's total, squared, and the same for every K. So π comes in only because what is
held is set against the whole. No read pays it. The top reaches the bottom at no K.

A writer would draw it so: the K places laid straight are Archimedes' polygon of 2K sides, and the whole is the circle
round it. The paper has that polygon as the calibration already (§6a, "Archimedes' polygons are the calibration").
What is added here is that J is what the polygon falls short by, squared, and that each side left untold is a step.

## A thing that moves

A move is a factor of the same kind. A thing that goes m one way or the other between reads, untold which, leaves
cos²(m). So a step home has not taken and a move the thing has made cost alike, and can be set side by side. Halving on
is worth it while home's next step is not small against the thing's move. That is what `plans/j-write.md` found by
running it.

## Is J the bridge?

- **J is how wide the gap is.** On one side is a count, K. On the other is what has no gaps. K alone fixes J, and J
  alone fixes K.
- **The halvings go across it,** one bit each. The write is what takes them. A thing that holds still takes as many as
  it is given, and never gets to the end.
- **The last of it is never crossed.** All the steps together would give the whole, and that is a completion, with π in
  it, and no read.

So J measures the crossing, and the cycle makes it. "Bridge" is taken in the paper: it is an amount carried in from
outside (R1768). "The steps still to come" says it without that word.

Tom's conjecture that the join connects the discrete to the continuous (R1704, R1714) stands beside this and is not
settled by it. The join is why K places close into a ring at all. J is how far that ring is from the one without
places. That these are one thing is not shown.

The layer of rock (R1849) takes these very steps, each break at a piece's middle, until its pieces are too short to
break. It does so by its own law, so it shows a thing that halves, and is no support for the stage.

## Limits

- Sharp reads, a thing equally likely anywhere on the ring, and a thing that holds still, but for the one section.
- A halving is one way across. Cutting each place in three has a factor of its own, and any K is reached by its
  primes in turn (R1795).
- J is of a small shift of the nexus, in the first harmonic. For a pattern much finer than that a read misses more.
- No evidence about the world, and no new number (R1698).
- **The mathematics is known.** The product is Viète's (1593). That it says the binary digits are independent is Kac's,
  who opens his 1959 book with it (read of, not read). The share held is the known loss of a phase told in 2K
  places, sinc²(π/2K), in the building of antennas (TU Berlin's course notes, seen in a search's summary only). That J
  is the steps not taken is a reading. It was not found in two searches, which is thin (R1806).

## Ruled, 25 December 2026 (R1853)

> The quantization loss is the steps home has not yet taken. After a read of K, home at the middle of the place kept,
> each further halving is one bit and one step, and what the read holds, one less the loss, is the product of cos² of
> every step still to come. Each bit is a whole bit and brings about a quarter of what the last one did, so the loss
> is finite though the bits have no end. What is held is a number of the count's over the whole's total squared, so π
> comes in only with the whole. The loss is how wide the gap is between the discrete and the continuous, and the cycle
> is what goes across it. Say this of a sharp read and a thing that holds still. The mathematics is Viète's and Kac's;
> the reading is ours, on a thin search.
