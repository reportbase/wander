# SCM: does the mechanism calibrate itself, with nothing left to set?

*Plan written 24 December 2026, before the run's script. Tom: "what is interesting to me is that with k and j
dynamically optimized by physics, there is no free parameter, it's a closed mechanism, with clean separation of tools.
just pass in streams of unknown sizes and it calibrates itself."; "yes, write up the run". The code was checked free
first: no `plans/scm-plan.md`, no `runs/scm/`, no SCM in SPN or `docs/files.md`. Nothing here is a ruling.*

**What this can show.** The streams are made by us, their sizes and jitter known. A run shows what follows from the
premises and is no evidence about the world.

## The mechanism, closed

Four streams go in, a, b, c and d, and nobody says how large they are or how much they jitter. Three tools, and each
does one thing:

- **The thumb** goes to where a and b are level (R1755). It is had by which way they tip, and no size is known.
- **The read** counts c and d's share in that thumb, in K even slots (R1759).
- **K** is found by the write (R1809). A write is read again: in the same slot it holds, and K goes up by one; in
  another it misses, and K goes down by one. K starts at 2.

J is no fourth tool. It is what a read of K slots misses of the whole (R1804), so it comes with K.

*What is put in.* The linear rule and a finite capacity, as ever. That a write is read again. One at a time, which
sets how fast K gets there and not where it stops. And **that a hold and a miss count the same**. That last is the
one place where a number could be put in: R1809 leaves the whole's criterion, how often a write may miss, as chosen.
Counting the two the same is a choice with no number in it, "neither is preferred" as in the thumb's 1 (R1761). S5
measures what hangs on it.

## Seen beforehand, and not counted

A probe on 24 December ran the mechanism before this plan. It showed that K does not depend on sizes or on where it
starts, that it goes as one over the jitter, and that K runs away in some sets if it also sets the size of the
thumb's steps. The first number worked out for K (76 at a jitter of 0.01) was wrong by √2 against the probe's 107:
the thumb's own jitter had been counted in both readings, which share one thumb. So these are controls here:

- **C1.** a and b both 100,000 times larger, or c and d: the same K at every act (99.9% of acts, for rounding).
- **C2.** Started at 2 and at ten times too fine: the same mean K, within 2%.
- **C3.** *The tools not kept apart.* The thumb moved a slot at a time, so that K sets its step: some of 200 sets run
  away, K past three times where it should rest. The count is reported.
- **C4.** No jitter: K goes up by one at every act.

## Predictions, worked out first

`runs/scm/predict.py`, output `predict.txt`, has the arithmetic: the chance of a miss at each K, and from it the mean
the count rests at. Each stream's jitter is a spread in its logarithm; the sizes are drawn over 24 powers of ten.

- **S1. K at four jitters.** 11.14, 36.27, 108.06 and 359.4 at jitters of 0.1, 0.03, 0.01 and 0.003: K times the
  jitter is 1.08. Kill: any of the last three more than 2% off, or the first more than 5%.
- **S2. The jitter's law hardly matters.** At 0.02, 54.21 for normal, 52.72 for even and 57.84 for peaked (Laplace).
  Kill: any more than 2% off.
- **S3. The thumb's own jitter drops out where both readings share it, and costs √2 where they do not.** With a and b
  five times noisier and the thumb held for both readings, K stays within 3% of 54.21; with the thumb taken anew for
  the second reading, all four streams alike, 38.44. Kill: the first more than 3% off, or the second more than 2%.
- **S4. K is finer for a share far from level.** With d/c at 1, 2, 5 and 20 times b/a: 54.2, 67.5, 139.5 and 536.4.
  Kill: any more than 3% off.
- **S5. The weighing is the one thing that moves K.** With r fewer slots after a miss for one more after a hold, K is
  54.2, 33.5, 19.8 and 11.1 at r of 1, 2, 4 and 9, the misses 1/(1 + r). Kill: any K more than 5% off.
- **S6. It gets there one at a time.** At 0.005 the mean K comes to within a tenth in 577 acts from 2 and in 3,155
  from ten times too fine. Kill: either more than 10% off.
- **S7. Counting the two the same is not what keeps the most bits.** The bits a write and its second reading have in
  common are 0.222 short of the most any K holds, at a jitter of 0.005; 0.471, 0.867 and 1.512 short at r of 2, 4 and
  9; and 0.064 and 0.019 short at two and four times the K of r = 1. So a finer K always keeps a little more, and
  bits alone would never stop K. Kill: any more than 0.03 off.
- **S8. A change is followed.** Jitter down tenfold halfway, from 0.03 to 0.003: K goes from 36.3 to 359.4, within
  3%, and a thousandfold jump in b and d leaves the mean K within 2%. Kill: either fails.

S7 bears on Tom's word "optimized". If it holds, K at rest is a balance of holds and misses and not a best K by bits.
