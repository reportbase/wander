# MBY: the moving byte

*Plan, predictions and kills written 24 December 2026, before the run's script (Claude; Tom: "let's explore how bytes
are built up with read and write cycle", then "plan the moving byte"). The code was checked free first (no
`plans/mby-plan.md`, no `runs/mby/`, no MBY in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

BYS and PBY built a byte from eight reads of a value that held still: each read at K = 2 about the slot the bits so far
had kept, by the handover (the kept half laid over the whole, the doubling of the equal-heat share) or by parallax, the
byte exact on LIGO and KiDS (R1660, R1664, R1665). In a cycle each read is an act, and the stream moves between acts. So:
how is a byte built, and how long does it get, when the stream moves while its bits are read?

**The cycle.** It holds n bits, a kept slot of width 2⁻ⁿ of the equal-heat share u (the read's own coordinate, where
the handover is u ↦ 2u). Each act the stream moves by a Gaussian step of spread σ in u, and the cycle reads it again one
bit finer about the kept slot's middle: its own count, which tells exactly whether the stream is still in the kept slot
(`runs/written-levels/leftover.py`). After a hold it may add a bit, a read at K = 2 inside the kept slot, which half the
stream is in. After a miss it drops its finest bit. Its depth moves by its own count with its own J as the criterion,
as OWJ's K did: a credit d rises by J(2ⁿ)/(1 − J(2ⁿ)) after a hold and falls by 1 after a miss, and the cycle holds
rint(d) bits, one bit added or dropped an act. Nothing is chosen: not 8, not a criterion.

**The depth, from the law.** Held in a fixed slot of width w, a stream moving by steps of spread σ leaves it, once
settled, at the rate (π²/2)(σ/w)² an act (the first eigenvalue of diffusion in an interval; classical). With w = 2⁻ⁿ
and the criterion J(2ⁿ) ≈ π²/(12·4ⁿ) the two meet where 4²ⁿ = 1/(6σ²): **K = 2ⁿ = (6σ²)^(−1/4), n* = −¼ log₂ 6 − ½ log₂ σ.**
Half a bit deeper for every halving of σ, as OWJ's slope −1/2. Unlike OWJ, whose slots were laid afresh each act about
the kept middle, a byte's slots are fixed: the bits are an address, and a slot is kept until the stream leaves it.

| σ (share per act) | n* (bits) | K |
| --- | --- | --- |
| 10⁻² | 2.68 | 6.4 |
| 10⁻³ | 4.34 | 20.2 |
| 10⁻⁴ | 6.00 | 63.9 |
| 10⁻⁵ | 7.66 | 202 |
| 6.23 × 10⁻⁶ | 8.00 | 256 |
| 10⁻⁶ | 9.32 | 639 |

So the cycle holds a whole byte only where the stream moves less than about 6 × 10⁻⁶ of the share an act.

**Where the law is loose.** It is the settled rate. After a miss the stream lies by the edge it crossed, and the bits
re-added then lie close to an edge, so the first acts after a miss miss more often than the settled rate (OWJ run 1's
bursts). That lowers the depth: a miss rate up to twice the settled rate lowers K by 2^(1/4), a quarter bit. So the
depth found is expected at n* or up to a quarter bit below, and the threshold is half a bit below to a quarter above.

**Coarse bits outlast fine ones.** A bit is dropped only when the stream leaves its slot. Brownian motion takes four
times as long, on average, to leave a slot twice as wide, and the dyadic tree looks the same at every level, so away
from the settled depth each bit lives about four times as long as the next finer one. At σ = 10⁻³ the first three bits
live about 41,700, 10,400 and 2,600 acts from a uniform start (w²/6σ²); with the stream's place at writing not uniform
the absolute values move, the ratio of four is what the scaling gives.

## Measured

`runs/mby/mby.py`: the six drifts, five seeds each, all thirty runs side by side; 4,000,000 acts, the last 2,000,000
settled (the slowest, σ = 10⁻⁶, climbs to its depth in about 660,000 acts by the credit rule, Σ 1/J(2ᵏ), and settles
over about as many again: worked first). The depth starts at 0, the whole, which never misses. For every bit position
the act it was written and the act it was dropped are kept.

## Predictions

- **Y1 (the depth is found).** The mean number of bits held, over the settled acts and the five seeds, between n* − 0.5
  and n* + 0.25 at each of the six drifts.
- **Y2 (half a bit a halving).** The slope of the mean depth against log₂ σ, over the six drifts, within 0.05 of −0.5.
- **Y3 (the count is the address).** In every act of every run the cycle's own count, read one bit finer about the kept
  middle, agrees with whether the stream's equal-heat address at 2ⁿ is the kept slot.
- **Y4 (coarse bits outlast fine ones).** At σ = 10⁻³ the mean lifetime of bit 1 over bit 2, and of bit 2 over bit 3,
  each within 25% of 4 (some 500 drops of bit 1 in the five runs; bit 3 stands a bit and a third above the depth, where
  the scaling is least sure).

## Kills

Y1: the depth a moving byte is built to is not set by the stream's movement through the first-passage law. Y2: it does
not deepen by half a bit a halving. Y3: the cycle's count is not the address (a script error, or the reading is wrong).
Y4: coarse bits do not outlast fine ones by the slots' widths squared.

## What it cannot show

The series' own model, in the share's own coordinate, with a Gaussian movement; the closure on J a premise with no
number in it (OWJ, CFK); a measured stream does not move this way, and no stream here is measured. That a byte is eight
bits is a convention of machines, not the stage's; what the run gives is how deep the cycle can build against a given
movement. The pieces are classical (binary search on a quantile grid, BYS; first passage of diffusion out of an
interval; successive approximation under drift in converters), the assembly not searched.

## Runs

### Run 1 (24 Dec 2026)

`python3 -I runs/mby/mby.py | diff - runs/mby/run1.txt` (2 min 36 s). Y1, Y2 and Y3 held; **Y4 killed**.

- **Y1 held.** Mean bits held 2.59, 4.05, 5.67, 7.24, 7.69, 8.93 against 2.68, 4.34, 6.00, 7.66, 8.00, 9.32: 0.09 to
  0.42 of a bit below the law, inside the half bit allowed, on the side the bursts after a miss push it. The cycle
  missed 1.00 to 1.21 times its own J. At σ = 6.23 × 10⁻⁶ it held 7.69 bits, not quite a byte; seeds at the smallest
  drifts spread by up to a bit (8.32 to 9.44 at 10⁻⁶), their depth slow to settle.
- **Y2 held.** The slope of mean depth against log₂ σ, −0.480 against −0.5 (OWJ's Gaussian slope was −0.479).
- **Y3 held.** The cycle's own count agreed with the stream's address in all 120,000,000 acts.
- **Y4 killed.** At σ = 10⁻³ bit 1 lived 1,292 acts on average and bit 2 622, a ratio of 2.08, and bit 2 over bit 3
  1.12; the 41,700 acts for bit 1 from a uniform start were thirty times too long. At σ = 10⁻² the coarse ratio is 2.15.
  Seen after: a bit is dropped when the stream crosses its slot's edge, and rewritten at once on the far side, with the
  stream one step from the edge it just crossed. From a step σ inside a slot of width w the mean time out is about σw/σ²
  = w/σ, in proportion to the width, not its square: so near the top each bit lives about twice as long as the next
  finer, and most of a coarse bit's drops are the stream flapping across one edge. The plan took the stream's place at
  writing as uniform or the same at every scale; the step σ is a fixed scale, and the place is at the edge. Near the
  settled depth (bit 3 at σ = 10⁻³) the credit rule, not the edge, sets when bits go.

**What it shows.** A byte built against a moving stream is built to the depth the movement allows, found by the cycle's
own count at its own J with nothing chosen: K = (6σ²)^(−1/4) to within half a bit, half a bit deeper for each halving of
the movement, the count exactly the stream's address. A whole byte needs the stream to move less than about 6 × 10⁻⁶ of
the share an act (7.7 bits found there). Coarse bits do outlast fine ones, but by two a level, not four: a bit is lost
at its slot's edge and rewritten there, so its life goes as its width.

**What it is not.** The series' own model, a Gaussian movement in the share's coordinate; no measured stream; the
closure on J a premise. Eight bits a byte is a machine's convention. Classical pieces (binary search on quantiles; first
passage out of an interval; successive approximation under drift), the assembly not searched.

