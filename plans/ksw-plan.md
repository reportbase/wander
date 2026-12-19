# KSW: how many slots a closed cycle needs

19 December 2026. Tom asked: "yes, plan and run the K sweep", after the cycle was closed on `browse-cycle.html`. The
code was checked free first: there is no `plans/ksw-plan.md`, no `runs/ksw/`, and no "KSW" in SPN.

## The question

`browse-cycle.html` now runs the read–write cycle closed:
- the read holds the stream in K equal-heat slots;
- the balance tips, by either route, and that is the write;
- the kept slot's middle becomes the pivot;
- the write takes the paint in the span it kept, and the stream grows back over about 40 acts (`GROW`).

Nothing outside changes. The question is how many slots a closed cycle needs to keep going by itself, rather than coming
to rest at the stream's finest grain, a millionth of a thumb.

This test explores the read–write hypothesis (R1696). It puts the cycle's own machinery to work on paint that is not
Cauchy (the page's sines), and measures what the write does to where the next read can go.

## Known beforehand

Measured on 19 December, with the page's own stream and 2,000 acts. "At rest" means the acts whose thumb sits at the
floor, 10⁻⁶.

| K | The writes | Acts at rest |
| --- | --- | --- |
| 16 | not written | 1,989 |
| 16 | written | 462 |
| 32 | written | 631 |
| 4 | written | 1,970 |

So resting does not fall steadily with K: from 16 to 32 it rose. These four numbers are not predictions here.

## The argument, written before the script

- **A1. What K = 4 holds.** At K = 4 the slots are home to the corner on each side, (0, 1) and (−1, 0), and the corner
  to the horizon, (1, ∞) and (−∞, −1). The paint's mean out to the horizon is the stream's level, 0, so the two far
  slots always hold 0.
  - The root beam therefore weighs only the two near slots against each other.
  - Each half's beam then weighs a near slot against 0.
  - So the write at K = 4 sees nothing of the stream past one thumb. Once it has taken the near paint, every pan holds
    the level.
- **A2. What K = 8 adds.** K = 8 is the first K with a finite slot past the corner, from 1 to 1 + √2 thumbs on each
  side. With the near paint taken, that slot still holds the stream between one and 2.4 thumbs out. The beam can tip
  toward it, and its middle, 1.50 thumbs, gives the next read a thumb 1.50 times larger. So from K = 8 on, the closed
  cycle has somewhere to go once it has taken what lies near.
- **A3. Without the writes,** nothing is taken. The balance is drawn in to a bright moment and holds it at the finest
  grain, whatever K: the near slots keep their paint, and the beams keep tipping toward it.

## Predictions

The runs use K = 4, 8, 16, 32, 64 and 128, five streams each, and 2,000 acts from the start (pivot 0, thumb 1).
- **Stream 0** is the page's own.
- **Streams 1 to 4** set each scale's phase by the page's rule with a seed added:
  ph = frac(|sin(12.9898 m + 1.7 + 7.31 · seed)| · 43758.5453) · 2π.
- The stream does not change and does not flow.

The predictions:
- **S1.** Without the writes, at least 90% of acts rest at the floor, at every K and in every stream.
- **S2.** With the writes, K = 4 still rests at the floor in at least 90% of acts, in every stream (A1).
- **S3.** With the writes, at every K ≥ 8, the share of acts at rest is at most half its share without the writes, in
  every stream.
- **S4.** With the writes, K = 8 rests in at most 50% of acts, in every stream. It is the first K with a finite slot
  past the corner (A2).
- **S5.** In every write, the two routes keep the same slot. After every write, the kept span's mean is within 10⁻¹² of
  the level.

No order is predicted among the K ≥ 8; it is reported as measured.

## Kills

- **KSA** S1 fails.
- **KSB** S2 fails.
- **KSC** S3 fails.
- **KSD** S4 fails.
- **KSE** S5 fails.

KSB or KSD would mean A1 or A2 is not why K = 4 stays and K = 8 goes. KSA would mean the unwritten cycle can move by
itself after all. Each kill is recorded as it falls.

## Runs
