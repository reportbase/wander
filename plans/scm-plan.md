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

## Run 1, 24 December 2026

`runs/scm/scm.py`, output `runs/scm/scm.txt`, 17 s, 200 sets of streams a setting. The plan was committed first
(9ca9131). **All eight held**, each measured against its number in `predict.txt`.

- *S1.* K came to 11.29, 36.24, 107.95 and 358.1; the last three within 0.4%, the first 1.4% high.
- *S2.* 54.18, 52.67 and 57.76, within 0.2%.
- *S3.* With a and b five times noisier, 54.68 (0.9% high); with the thumb taken anew, 38.38.
- *S4.* 54.2, 67.5, 139.9 and 532.5, within 0.8%.
- *S5.* 54.2, 33.5, 19.9 and 11.1, within 0.4%. The misses were 0.500, 0.333, 0.200 and 0.113, the last above the 1/(1
  + r) the plan gave, 0.100. A guess at why, not checked: K cannot go below 2, so some falls are cut short.
- *S6.* 587 acts from 2 and 3,150 from ten times too fine.
- *S7.* 0.214, 0.466, 0.866 and 1.494 bits short; at twice and four times the K, 0.053 and 0.006. All within 0.02.
- *S8.* 36.28 before and 356.1 after, 0.9% low, near the end of a climb one at a time; the jump in b and d left K at
  54.2.
- *Controls.* C1: the same K at every act. C2: 54.18 and 54.19. C3: with K also setting the thumb's step, 101 of 200
  sets were past three times where K should rest, one at 4,802. C4: up by one at every act.

**What it says.** Tom's reading stands on these streams, with its one condition named. Sizes drop out exactly; the
jitter sets K, and K sets J; and nothing given to the mechanism is a number, so long as a hold and a miss count the
same. Put a weight there and K moves by up to five times, so that is where a free number would sit. The tools have to
be kept apart: the thumb set by the streams alone, K by the write alone. While a thumb is far from level c and d sit
in the same end slot, every write holds, and K grows; and where K also sets the thumb's step, a finer K makes the
thumb slower still.

**"Optimized" is not quite the word.** K comes to rest where holds and misses balance, and a finer K would keep a
little more, up to 0.22 bits. So K is found and not made best. Where it rests, the slot's own spread is 0.60 of one
reading's jitter: the read is about as fine as the streams are steady.

**What is not shown.** That anything in the world counts a hold and a miss the same, or reads a write again. For a
thing written in levels it would give the whole's criterion (R1809) with no number chosen, but half of the whole's
writes would then miss, and whether a thing holds together so is not known. That levels case was not run. The rule is
classical, a staircase (Dixon and Mood 1948; Levitt 1971), cited from memory; whether the closed assembly has been put
together before was not searched. No new number (R1698), and no ruling.

*Corrected the same day.* The plan likens counting a hold and a miss the same to the thumb's 1, "neither is
preferred". That was wrong. The thumb's 1 is geometry's, and a hold or a miss is a test, which geometry does not make
(Tom: "geometry can't do any tests or logic itself. as the cautchy stage and k slots are two fundamentaly different
things. one is continuous and one is discrete. if k is too small, we get distortion. distortion is a subjective thing,
that geometry can't evaluate alone."). In the run the script makes the test, in physics' place. The numbers stand; the
likeness does not.

**Ruled, R1810** (24 December 2026; Tom: "yes. it probably very different for different physical systems. each one
finds that point itself, probably."). Geometry makes no test, so whether K is too small is physics' to say. Held, not
ruled: that the K at which a thing holds differs widely between systems and each finds its own. OWJ, run the same day
by another session, puts another test on another disturbance and finds another law (K about as one over the root of
the drift, where here it goes as one over the jitter).

*Reworded the same day* (Tom: "yes, reword the ruling"). What R1810 holds is now that the K at which a thing holds
differs widely between systems, that some systems find their own K and others are handed it, and that the point may be
a band that depends on the past (`plans/own-k.md`).
