# SWB: a byte from a measured swing

*Plan, sizing, predictions and kills written 25 December 2026, before either recording was opened for it (Claude; Tom:
"Plan the pendulum run"). Not run. Running it would be an exception to R1698, for this one test, and is Tom's to give.
The code was checked free first (no `plans/swb-plan.md`, no `runs/swb/`, no SWB in SPN). Nothing above "Runs" is edited
after a run.*

**In short.** `swing-byte.html` gets all 256 bytes right from a swing whose pace is steady and known. A real swing's pace
drifts as it dies down. *How many of the eight bits outlast that?* By a pendulum made with the losses of a measured one,
I expect **3 of the 8 while it swings past 90 degrees, 4 from 90 down to 45, 5 to 20, 6 to 8, and 7 below that.** So the
byte should not survive whole at any width. There is a recording of a free swing that nobody here has opened, and the
test is on that one.

## The question

Home stays at the middle of the path. A read asks which of four places right round the swing is in (K = 2), and keeps
it. The wait to the next read is set by the place kept, so that the middle of what is left comes to home. Eight reads
name one of 512 places right round, which is one of 256 from home to what lies across. The wait needs a pace. *With no
better pace than the swing's own last crossing, how many of the eight bits are right, and is it the drift that takes the
rest?*

## The recordings

Both are from Kaheman, Fasel, Bramburger, Strom, Kutz and Brunton 2022, *The Experimental Multi-Arm Pendulum on a Cart*
(Zenodo 6633719, DOI 10.5281/zenodo.6633719), CC BY 4.0, inside `MultiArm-Pendulum.zip` (288,440,869 bytes, md5
b7ef285267d3ebb7f31370ad1df55b99). Only the archive's list of names and two of its notes were read for this plan.

| | File in the zip | Place in it (first byte, length packed) | Standing |
| --- | --- | --- | --- |
| **A, the test** | `Datas/SinglePendulum/SingleDataFreeSwing_1_Dt_0_0001.mat`, one arm swinging free, a sample each 0.1 ms, "with the pendulum cart mounted" | 168523561, 2190798 | Never opened here. It decides. |
| **B, beside it** | `ParameterEstimation/SinglePendulum/SinglePendulumArm_RawData_1.mat`, the same kind of swing, a sample each 1 ms, sha256 a036ac5b… | 271944229, 1183555 | Read by PDM run 2, for its period and width. |

A is read at every tenth sample, so that both are read at 1 ms. Its sha256 goes under "Runs" before it is used. Neither
file is committed.

## Known beforehand

- **From PDM run 2, on B:** 190 crossings from 135 degrees to 2, a small swing's crossing 392.3 ms, the width down 1.5% a
  crossing at the median, and the period by width as the exact law has it to about a tenth of a percent. The made
  pendulum was given losses that bring out PDM's printed count of crossings in each 15 degrees. So for B the predictions
  lean on that recording, and only A is a test.
- **On a steady swing** (`plans/swing-byte.md`): all 256 right by waits set by the place kept, and 16 of the 256 at best
  by waits set beforehand, by any choice of waits. That bound is the paper's (§5, claim C5.24).
- **Classical:** halving with a clock that drifts, and following a thing by its last step and the last correction, which
  is an alpha–beta tracker with both gains 1. *No prediction here differs from what the usual account gives.*
- *Draw's labs* have nothing on a pendulum or on telling a phase in bits.

## The four ways it is read

1. **Kept.** Each wait set by the place kept, the pace being the last whole crossing's before the byte began.
2. **Beforehand,** the control. Eight reads, each a crossing and 1/32 after the last, whatever was kept. The same pace.
3. **Kept, put right for the width.** As the first, with the last crossing's time multiplied by how much the exact law
   says a crossing changes with the width. This is where amounts come in: the width in degrees of both crossings. It
   takes the pace of the crossing the byte begins in as known, and leaves the drift after that.
4. **Home goes on, no clock.** One read a crossing. Home takes its last step again, goes to the middle of the place kept,
   and the next places are half as wide as that correction (R1863, `plans/home-goes-on.md`). It is given the first
   crossing and nothing after. What it leaves is a K and not a byte, so it is scored by how often K is 256 or more and
   by how far off home was before the read. It is there to show what following does with the same swing. It is not
   offered as the better write: a swing goes round evenly, which is the kind of thing it suits (R1863), and K is this
   swing's at one read a crossing (R1810).

**What counts as right.** Where the swing was, as a share of its crossing, is told afterward from the times it passed the
middle on either side, from the recording held whole. That is the dual vantage's route, and it is the referee. On the made
pendulum those times are had to 0.03 ms above 8 degrees and 0.2 ms below, a quarter of a place at most. The middle is half
way between the tops, since the encoder's zero need not be straight down. *Bits held* is the largest b for which the first b bits are right at least half
the time. The *miss* is the middle one of the gaps from the place named to the place it was, in places of 512. Twenty-four
starts are drawn at random in every crossing.

## Sized on a made pendulum

`runs/swb/swb.py`, output `runs/swb/sim.txt`: a pull as the sine of the angle, a bearing's rub, and losses with the rate
and its square, each varied by about 30%, read to the encoder's step. Forty made, 97 s each. The middle one, and the
least and most in brackets:

| Width of the swing | Kept: bits held | Kept: miss | Beforehand: bits held | Beforehand: miss | Put right for the width: miss |
| --- | --- | --- | --- | --- | --- |
| 90 to 150 degrees | 3 (2 to 3) | 29 (24 to 35) | 2 (1 to 2) | 29 | 21 |
| 45 to 90 | 4 (3 to 4) | 12 (8 to 15) | 3 (3 to 4) | 10 | 8.5 |
| 20 to 45 | 5 (5 to 6) | 4.5 (2.7 to 6.3) | 4 | 4.7 | 3.5 |
| 8 to 20 | 6 (6 to 7) | 1.9 (1.3 to 2.5) | 4 | 4.0 | 1.4 |
| 2 to 8 | 7 (6 to 8) | 0.8 (0.3 to 1.7) | 4 (4 to 5) | 3.9 | 0.8 |

- **It is the drift and not the width.** Six pendulums that never die down hold all 8 bits at 149 degrees, with a miss of
  a quarter of a place, which is the least there can be.
- **Why it costs so much.** Each crossing is a little shorter than the last. By the eighth read some seven crossings have
  gone by, and the clock is off by about 28 times what one crossing changes by, since the shortfalls add up.
- **While the swing is wide the keeping hardly pays.** It holds a bit more, and the miss is as large with waits set
  beforehand. Below 20 degrees it holds two bits more or three, and the miss is half or less.
- **Put right for the width** it does about a quarter better and no more, since the swing goes on dying during the byte.
- **Home going on, with no clock, loses less.** It is asked again at every crossing, so only one crossing's change is
  against it. It was off by 6 of 512 past 90 degrees, 1.0 from 90 to 45, and 0.3 or less from 45 to 8, with 256 places
  or more at 79 reads in a hundred, then at all of them. It never lost the swing.
- **With the angle shaken** by one of the encoder's steps the predictions below all stand (20 of 20). Shaken by four,
  B3 and B5 are killed in 10 and in all of the 11 made ones they could be judged on. So they can fail.

## Predictions, on A

- **B1. The numbers.** By the first way the miss is between 6 and 18 places of 512 from 90 to 45 degrees, 2 and 8 from 45
  to 20, and 0.9 and 3.2 from 20 to 8. That is 4, 5 and 6 bits held or one off.
- **B2. The drift is what binds.** The miss from 90 to 45 degrees is at least 3 times the miss from 20 to 8. The made ones
  had 4.9 to 7.6.
- **B3. Keeping pays, where the swing is small.** From 20 to 8 degrees the first way holds more bits than the second, with
  the first six right at least half the time, and by the second less than half.
- **B4. The width tells part of the drift.** The third way's miss is less than 0.9 of the first's, from 90 to 45 degrees and
  from 45 to 20. The made ones had 0.68 to 0.80.
- **B5. With no clock the swing is not lost,** and in each of the three widths from 90 down to 8 K is 256 or more at half
  the reads or more.

## Kills and voids

Each is killed if what it says is not so; `swb.py` prints which. What a kill would mean:

- **B1:** the arm dies down otherwise than B's, or something else takes bits.
- **B2:** the timing or the encoder binds, and not the drift. The account above is then wrong.
- **B3:** the claim that matters. What was kept did not make the byte on a real swing, even where the drift is least.
- **B4:** the law of the width does not help, though it met B's crossings.
- **B5:** following fails on a real swing.

*Void:* a prediction for a width with fewer than six crossings in it. B1, if a small swing's crossing on A is over 1% off
B's 392.3 ms, since it is then another arm or a cart that moved. The whole run on A, if A is B's swing over again, or if the
arm did not swing alone. B is then all there is, and says how well the made pendulum was made.

The bands of B1 are the made ones' least and most, a quarter or so wider (R1668). B2 and B4 are lines well outside them.

## What is put in

The pace of the last crossing, and for the third way the widths and the law. The first crossing, for the fourth, and the
swing's rate at the middle, by which an angle is turned into a share of a crossing. That what is kept sets the wait. Sharp
reads. That a crossing is one time round, in even parts of its time, which is the clock's way of cutting it and the
swing's play, not the stage's (R1636).

## What it cannot show

That anything in the world keeps places so, or that the read is what the paper says. The bits are bookkeeping about a
recording and no writes (R1746), and the referee holds the whole recording, which no read has. It would show whether the
mechanism does on a real thing what it does on a made one, and what the drift costs. There is no number of the series'
own in it (R1698).

## What I would do

Run it, if the exception is given. It takes a minute or two once A is fetched, about 2 MB. The likely result is that all five
stand, since the made pendulum already carries what is known of the real one. The use of it is a plain sentence that can
then be said of a measured swing: *the byte outlasts the drift to 6 bits or so when the swing is small, and to 3 when it is
wide.* `extract.py`, which takes the angle out of the file, could not be tried beforehand. Mending it decides nothing, and
any mend is written under "Runs".

## Runs

### Run 1 (25 December 2026; Tom: "stop the no run rule.  proceed."; output `runs/swb/run1.txt`)

**In short.** *The test recording could not decide anything. On the other, the one PDM had read, all five predictions
stand.* So this is a good match to a recording the made pendulum was partly set by, and no test yet on one it was not.

**The rule.** R1698's stop on new runs was lifted the same day (R1864), so this needed no exception.

**The files.** A: sha256 5e6272350a91fb9fb99b6949bc49e3e63e21af977cc1f777310f5d8e9b0fc7e7. B: a036ac5b…, the same as
PDM run 2's. Both came whole.

**A is only the tail of a swing.** Its own clock runs from 60 s to 83 s, and the arm is never more than 3.8 degrees
from straight down. It has 10 crossings, from 3.5 degrees to 0.6. Every prediction is about widths of 8 degrees and
more, so all five are void, by the plan's own rule. No byte could be scored either, since eight reads need more
crossings ahead of them than it has. I had taken from its name and note that it was a whole swing, and should have
asked for its length.

**B, from 142 degrees down, 197 crossings:**

| Width of the swing | Kept: bits held | Kept: miss | Made: miss | Beforehand: bits held | Put right for the width: miss | Home goes on: 256 places or more |
| --- | --- | --- | --- | --- | --- | --- |
| 90 to 150 degrees | 3 | 28 | 29 (24 to 35) | 2 | 20 | at no read |
| 45 to 90 | 4 | 10.9 | 12 (8 to 15) | 3 | 8.0 | 0.76 of reads |
| 20 to 45 | 5 | 4.8 | 4.5 (2.7 to 6.3) | 4 | 3.6 | all |
| 8 to 20 | 6 | 2.2 | 1.9 (1.3 to 2.5) | 4 | 1.8 | all |
| 2 to 8 | **6** | **2.3** | 0.8 (0.3 to 1.7) | 4 | 2.3 | 0.77 |

- **B1 stands:** 10.9, 4.8 and 2.2, each inside its band.
- **B2 stands:** the miss from 90 to 45 degrees is 5.1 times the miss from 20 to 8. The line was 3.
- **B3 stands:** 6 bits against 4 from 20 to 8 degrees, with the first six right 0.59 of the time against 0.25.
- **B4 stands:** put right for the width the miss is 0.74 and 0.75 of what it was.
- **B5 stands:** the swing was never lost, with 256 places or more at 0.76, all and all of the reads.

**One expectation was wrong.** Below 8 degrees I had said 7 bits, and it holds 6. There the drift is not what costs.
The time of a crossing is uneven by 1.1 ms, one place and a half of 512, where on wider swings it is 0.2 to 0.4 ms and
on the made pendulum's small ones 0.1 to 0.5. So the byte is best at 8 to 20 degrees and gets no better as the drift
goes.

**What it says.** On this pendulum, with no better clock than its own last crossing, eight reads keep 3 bits of a byte
when the swing is wide and 6 when it is small. Keeping sets that apart from reading at times fixed beforehand by one
bit on a wide swing and by two on a small one. It is the drift that takes the rest above 8 degrees, and the unevenness
of the crossings below. Every number is what the usual account of a drifting clock gives, and none is the series' own.

**Mends.** *The angle:* the plan's rule for finding it, by the encoder's steps, found none, since both files give it
smoothed. It is taken by name in A (`Theta1`) and as the first signal in B, as the archive's note says. *The middle:*
it was taken from tops over 5 degrees, and A has none, so where there are none all tops are used. B's output is the
same to the last figure with and without.

**What is left.** A free swing from wide to small that nobody here has opened. This archive has no other with one arm
and a still cart. The predictions and the script can go to another as they are, its length asked first.

### Run 2, planned (25 December 2026; Tom: "yes, find another swing"; written and pushed before the thirty swings were opened)

**The data.** Enze Xu and others' Damped Pendulum Dataset (William & Mary; `github.com/EnzeXu/Damped_Pendulum_Dataset` at
cbf8267, Apache 2.0; their paper, *Identifying Invariant Physical Dynamics Across Multiple Environments*, TMLR 2026).
A rod pendulum of five lengths, 0.236 to 0.607 m, in still air, with a small paper baffle and with a large one, three
trials of each, 45 swings. Each is a minute, read 100 times a second in steps of 0.18 degrees. The raw files are taken, over
the minute the authors keep.

**Why this one.** The archives were searched for a free swing of one arm from wide to small. No other was found that is
measured, open and long enough. It is a different pendulum, a different sensor and different people, and it has what
the first had not: the same width at three rates of dying down. **What it cannot do:** it starts at 44 degrees at most, so the wider
half of run 1's table is not tested. Under 8 degrees one step of its sensor is 3.7 places of 512 or more, so nothing is said there.

**What has been opened.** The first trials alone, and of them only the widths of the swings, the clock and the sensor's
step. The second and third trials, thirty swings, have not been opened. (sha256 of the thirty files end to end, by length, then
damping, the second trials first: e46bd9efe6f3c555e4e3a8f0131a373b962f3de76eab7eea8df5b3b6e7b095ec. Of the fifteen first trials: ad3f198ce081088004439edf207e4315b79ad4179a599f7e7637a767501d99a0.)

**What is the same and what is not.** The reads are run 1's, out of `swb.py`, untouched. B1 to B5 cannot go over with
their numbers, which were set for the other arm's losses, so Q1 to Q5 take their place. A crossing is found by a line through 9
readings, 80 ms, where run 1 had 17 of 1 ms. `runs/swb/run2.py`, `runs/swb/run2-sim.txt`.

**Sized** on 24 whole samples of thirty made swings. Their losses are fitted to the first trials' widths and varied by a
seventh, each is let go from 16 to 44 degrees, and the sensor is made with its own steps. The miss of the kept byte, in places of 512:

| Width | Still air | Small baffle | Large baffle |
| --- | --- | --- | --- |
| 20 to 45 degrees | 1.4 (1.2 to 1.8) | 3.4 (2.8 to 3.9) | 4.7 (4.2 to 5.1) |
| 8 to 20 | 1.3 (0.8 to 3.3) | 1.7 (1.4 to 2.0) | 2.0 (1.8 to 2.1) |

**The predictions**, over the thirty swings together:
- **Q1, the miss.** From 20 to 45 degrees: 0.9 to 2.2 in still air, 2.2 to 4.7 with the small baffle, 3.3 to 6.2 with the
  large. From 8 to 20: 0.6 to 4.0, 1.1 to 2.4 and 1.4 to 2.6. Those are the made runs, a fifth wider. *Killed, each by itself,
  outside its band.*
- **Q2, it is the dying down that costs.** At the same width, 20 to 45 degrees, the miss goes up from still air to the small
  baffle to the large, and the last is at least twice the first. *Killed if not.*
- **Q3, keeping pays.** The kept byte holds more bits than waits set beforehand in every one of the six. *Killed if in any it
  does not.*
- **Q4, and only the dying down is put right by the width.** Put right for the width, the miss is under 0.9 of what it was with
  the large baffle from 20 to 45 degrees, and over 0.85 of it in still air from 8 to 20, where there is little to put right.
  *Killed if either fails.*
- **Q5, home going on.** None of the thirty is lost, and K is 256 or more at half the reads or more in five of the six. With
  the large baffle from 20 to 45 degrees the made runs fall on both sides of a half, so nothing is said there. *Killed
  if one is lost, or if any of the five is under a half.*
- **Void:** a cell with under 144 bytes, six crossings' worth.

**What kind of run it is (R1864).** A measure of what a record keeps and loses on a real thing. Q2 and Q3 are the ones that ask
something of the mechanism: that keeping the place makes the byte, and that what it loses is lost to the pace changing. The usual
account of a clock that drifts gives the same numbers, so if all of it stands it is no evidence for the series over that account.

### Run 2 (25 December 2026; `runs/swb/run2.txt`, and after the fact `runs/swb/run2-after.txt`)

**In short.** *Killed: Q2, Q3, Q5 and four of Q1's six. Stand: Q4 and two of Q1's six.* The byte kept less than the
made swings said, and least in still air, where it should have kept most. The fault is where the reads take home to
be, and it is in how I set the pace.

**The thirty swings.** They start at 21 to 56 degrees. All six cells had enough bytes, so nothing is void.

| Width, and how it dies down | Kept: miss | Its band | Kept: bits | Beforehand: miss | Beforehand: bits | Home goes on: 256 places or more |
| --- | --- | --- | --- | --- | --- | --- |
| 20 to 45, still air | **7.2** | 0.9 to 2.2 | 4 | 6.0 | 4 | **0.32** |
| 20 to 45, small baffle | 4.2 | 2.2 to 4.7 | 5 | 4.8 | 4 | 0.56 |
| 20 to 45, large baffle | 5.6 | 3.3 to 6.2 | 5 | 5.5 | 4 | 0.40 (nothing said) |
| 8 to 20, still air | **5.7** | 0.6 to 4.0 | 5 | 5.1 | 4 | **0.23** |
| 8 to 20, small baffle | **3.6** | 1.1 to 2.4 | 5 | 4.4 | 4 | 0.61 |
| 8 to 20, large baffle | **4.7** | 1.4 to 2.6 | 5 | 5.0 | 4 | **0.47** |

- **Q1:** the two baffles from 20 to 45 degrees stand; the other four are killed, all on the high side.
- **Q2 is killed:** the miss with the large baffle is 0.78 of that in still air, where at least twice was said.
- **Q3 is killed:** in still air from 20 to 45 degrees the kept byte holds 4 bits and so do waits set beforehand,
  which miss by less. In the other five it holds one more.
- **Q4 stands:** put right for the width the miss is 0.85 of what it was with the large baffle, and 1.02 in still air.
- **Q5 is killed:** none of the thirty is lost, but in still air at both widths, and with the large baffle from 8 to
  20, K is 256 or more at under half the reads.

**Why, looked at after the fact; it changes no verdict.** The crossings go long, short, long, short, by a place or two
of 512, where the made ones hardly do. That is what a middle set a little to one side gives. The middle was taken half
way between the tops. The middle the crossings go by, with as long on one side as on the other, is off that by 0.18
degrees in still air, 0.40 at most, and by 0.02 with the baffles. Why the two part, and in still air, is not known.
The set gives nothing to tell the arm from its sensor.

The pace was the last single crossing. With the middle off, a long crossing gives the pace for a short one, and each
wait after carries the fault on. Timed by the last there-and-back, two crossings halved, the long and the short
cancel, with no better middle. The same thirty swings,
started at other moments, so the first column is a little off the table above:

| Miss (bits held) | As planned | Middle put right | Timed there and back | Made, there and back |
| --- | --- | --- | --- | --- |
| 20 to 45, still air | 7.1 (4) | 2.8 (5) | 2.2 (6) | 1.2 (6) |
| 20 to 45, small baffle | 4.1 (5) | 3.6 (5) | 3.9 (5) | 3.5 (5) |
| 20 to 45, large baffle | 5.5 (5) | 5.3 (5) | 5.2 (5) | 5.3 (5) |
| 8 to 20, still air | 5.7 (5) | 2.0 (6) | 0.9 (7) | 0.7 (7) |
| 8 to 20, small baffle | 3.6 (5) | 2.4 (6) | 1.5 (6) | 1.3 (6) |
| 8 to 20, large baffle | 4.7 (5) | 3.0 (5) | 2.1 (6) | 1.5 (6) |

So timed, still air is the best and the large baffle the worst at both widths, as Q2 had it. Run 1's swing had some of
the same: below 8 degrees its miss goes from 2.2 to 1.4 timed there and back, though on wider swings it goes up a
little, 2.2 to 2.5 from 8 to 20 degrees and 28 to 32 past 90, since a there-and-back is older news of a pace that is
changing. So run 1's "unevenness of the crossings" was partly this.

**What it says.** Keeping the place does not pay by itself. It pays if the pace it goes by is right, since every wait
after is reckoned from it, and a fault in where home is comes back at each. Waits set beforehand reckon by the same
pace and are hurt less, having less to lose. A there-and-back needs no knowledge of where the middle is, which a
single crossing does.

**What it does not say.** The last table was made knowing the answer, on swings already read, so it is an account of a
failure and no prediction met. It would need swings nobody here has opened, and this set has none left: the first
trials' crossings were looked at too in finding the fault. The usual account of a drifting clock gives all of it, and
there is no number of the series' own.

**What is left.** The there-and-back rule, said beforehand and put to another pendulum. And a free swing from past 90
degrees that nobody here has opened, which was not found.


### Run 3, planned (25 December 2026; Tom, asked whether to plan a test of the there-and-back timing, starting with finding the pendulum: "yes"; written and pushed before the thirteen swings were fetched. Not run.)

**In short.** Run 2 failed since each wait was timed from one crossing, and a middle a little off makes the crossings long and
short by turns. *Does timing by a there-and-back put that right on swings nobody here has seen?* The test is on
swings seen by a camera, where the middle is set by an app's guess and is off by up to a degree.

**The data.** Marco de Souza, Juciane Maia and Lilian de Andrade's Pendulum Tracker recordings (Universidade Federal de
Rondônia; Zenodo 15569631, CC BY 4.0; arXiv 2506.07301). A weight on a string, 23.5 to 69 cm, watched by a camera about 29
times a second. Thirteen swings of about a minute are the test: the twelve named *quarto*, and the one of 45.8 cm.
None has been fetched. Their md5s are the archive's, in `runs/swb/run3.py`, which will not run on anything else.

**Why this one.** The app takes its zero from the first three seconds, and nobody puts it right. That is the reader run 2 was
about, one that does not know where the middle is. And a weight on a string hardly dies down in a minute, so there is
almost no drift to hide the effect. **What it cannot do:** the camera's angle is rough, by about half a degree, so no byte
here can be whole, and the swings are narrow, 22 degrees or so at the most. How a wide swing does is still not tested.

**What has been opened.** The two named *sala*, 22 seconds each, for the clock, the noise and how fast a swing dies down. They
have the pattern: long and short by 12 and by 6 places of 512, with the middle off by about 0.9 and 0.2 degrees. The paper was
read too, and it prints the widths of the 45.8 cm swing (15 degrees) and of a 31.2 cm one (6 degrees). That last is left
out, since nothing is said under 8 degrees.

**Looked at and passed over.** An arm let go from about 80 degrees, with two sensors on it (Mendeley zn5mpn79v3, 21
recordings): it would have given the wide swing. Its first recordings show samples dropped one at a time, 11 places of 512 each,
and its pace changes by 3 places or so a crossing while it is wide. A reference pendulum (figshare 28271405) and Schmidt and
Lipson's (2009) are too short for this: some 700 readings, by the file's size, and 555.

**The reads** are run 1's, untouched, with home at the app's own zero. What differs is the pace: by the last crossing, by the
last there-and-back (two crossings halved), by the last three crossings shared out, and by the last five there-and-backs.
Waits set beforehand go by the last five there-and-backs too.

**Sized** on 24 whole samples of thirteen made swings, with noise and clock cut from the two opened. The miss, in places of
512, middle one and least and most:

| | Made | The app's zero made right | The two opened |
| --- | --- | --- | --- |
| Kept, by one crossing | 22 (15 to 31) | 11 | 26 |
| Kept, there and back | 7.0 (5.5 to 8.1) | 6.3 | 4.2 |
| Kept, by three crossings | 10 (7 to 15) | 5.2 | 10.5 |
| Kept, by five there-and-backs | 4.5 (3.2 to 6.0) | 3.1 | 3.2 |
| Beforehand, by five there-and-backs | 5.5 (4.8 to 6.3) | 4.6 | 4.7 |

The two opened helped to set the made ones, so their column is no evidence.

**The predictions**, over the thirteen together:
- **S1, there and back is better.** Its miss is at most half that by one crossing, and in five swings of six it is the
  less. *Made: 0.26 to 0.42.*
- **S2, and it is the cancelling that does it.** Three crossings are a longer timing than two, but odd, so the long and the
  short do not cancel. Timed by three the miss is the greater. *Made: 1.05 to 1.79 times.*
- **S3, keeping pays once the pace is right.** By five there-and-backs the kept byte misses less than waits set beforehand
  by the same pace, and has its first five bits right more often. *Made: 0.67 to 0.96 of the miss.*
- **S4, no middle has to be known.** Put home half way between the tops instead. The miss by one crossing falls to 0.8 of what it was
  or less, and there and back it stays between 0.6 and 1.15. *Made: 0.36 to 0.67, and 0.78 to 0.99.*
- **S5, the number.** There and back the miss is 3 to 11 places. *Made: 5.5 to 8.1, widened to take in the two opened.*

*Killed, each by itself, if it is not so.* `run3.py` prints which.

**They can fail.** With the app's zero made exactly right, S1, S2 and S4 are killed in all 24 samples, so they stand only if a
middle that is off is there and is cancelled. With twice the noise each of the five is killed in 2 to 5 of the 24.

**Void:** all five, if fewer than seven swings have six crossings or more over 8 degrees to begin a byte in. A swing the camera
loses is read over its longest stretch without a hole.

**What a kill would mean.** *S1 or S2:* the account given of run 2's failure is wrong, or is not what binds on another
pendulum. *S3* is the one that matters to the mechanism: with the pace right, what was kept still did not make the byte.
*S4:* the rule leans on the middle after all. *S5:* the camera is worse than the two opened show.

**What kind of run it is (R1864).** A measure of what a record keeps and loses on a real thing. The usual account of a
clock and an uneven beat gives every one of these numbers, so if all five stand it is no evidence for the series over that account,
and there is no number of the series' own. What would then be known is that run 2's fault was in the timing, and how to
time it.

**To run it:** fetch the thirteen, then `python3 -W ignore -I runs/swb/run3.py run DIR`. A minute.

**Run 3, run (the same day; Tom: "yes"; `runs/swb/run3.txt`; the script as it was pushed, the thirteen files by the archive's md5s). All five stand.**
Twelve of the thirteen swings had room, and seven were wanted. They go from 8 to 19 degrees at their widest. The miss, in places of 512:

| | The thirteen | Made, beforehand | Bits held |
| --- | --- | --- | --- |
| Kept, by one crossing | 28.1 | 15 to 31 | 3 |
| Kept, there and back | **5.5** | 5.5 to 8.1 | 4 |
| Kept, by three crossings | 12.8 | 7 to 15 | 3 |
| Kept, by five there-and-backs | 4.6 | 3.2 to 6.0 | 4 |
| Beforehand, by five there-and-backs | 5.6 | 4.8 to 6.3 | 4 |

- **S1 stands:** there and back the miss is 0.19 of that by one crossing, and it is the less in all twelve.
- **S2 stands:** by three crossings it is 2.3 times that by two. A longer timing does worse, so it is the cancelling that does it.
- **S3 stands:** by five there-and-backs the kept place misses by 0.82 of what waits set beforehand do, and has its first five bits right 0.42
  of the time against 0.33.
- **S4 stands, by a hair:** with home put half way between the tops the miss by one crossing falls to 0.77, where 0.8 was the most, and there and back it
  stays, at 0.81.
- **S5 stands:** 5.5, between 3 and 11.

**How firm** (`runs/swb/run3_after.py`, `runs/swb/run3-after.txt`; it changes no verdict). With the thirteen drawn afresh 300 times S1, S2 and S5 stand every
time, S3 in 280 and S4 in 141. So S4 is a toss-up. Half way between the tops was meant to be the middle, and in five of the thirteen it was farther off than the app's guess.

**What the total hides.** S3 is the thirteen together. One by one, keeping does better on seven swings and worse on six, and what sorts them is how far
home was from the line the crossings go by, as a part of how wide it swings to a side:

| Home was off by | Swings | Kept, miss (bits) | Beforehand, miss (bits) |
| --- | --- | --- | --- |
| up to a twentieth | 7 | 2.8 (5) | 4.4 (4) |
| more, to a fifth | 6 | 8.3 (3) | 7.4 (4) |

Two swings are on the wrong side of that line. One, off by 0.041, had only two crossings to begin in, and one, off by 0.052, still gained by keeping.
*The limit is home's and not the camera's.* A swing made perfect, its pace known exactly, gives it too (`runs/swb/home_off.py`): with eight reads
keeping stops paying when home is 4 to 5 hundredths of the width out. Run 5 below had found the same on the crane, at a twentieth.

**What it says.** Run 2's account of its own failure is borne out on a swing where the middle is wrong by itself, by other people with another
sensor. Timing by a there-and-back needs no middle. Keeping does: it beats waits set beforehand while home is within about a twentieth of the width, and loses
past that.

**What it does not say.** Anything of a wide swing, or of a whole byte. The usual account of a clock and an uneven beat gives all of it, as
said beforehand, and there is no number of the series' own (R1698).

### Run 4, planned (25 December 2026; Tom: "yes, run the crane test"; written and pushed before any swing of it was opened)

*Pushed as run 3 (commit 22c42f56) and, with the next, renumbered: another session's run 3, above, was merged while this one ran.*

**The question.** Run 2 left a rule found after the fact: a wait timed by the last there-and-back, two crossings halved, needs no
knowledge of where the middle is, and one timed by the last single crossing does. *Does it hold on swings it was not made from?*

**The data.** Ali AlSaibie, Mohammed Alfares and Khaled Alhazza (Kuwait University), *Experimental data: nonlinearity-compensating
shapers for a damped overhead crane* (Zenodo 23877854, version 1.0, CC BY 4.0; `DFOR_damped_crane_data.zip`, 4,495,778 bytes,
sha256 3ee9ecbe9c6fdb1ed6961677fa6988ef6321e43ed4043488b5a9df0323a52649). A pendulum hangs from the trolley of a gantry crane. The
trolley makes one move and stops, and the load is left swinging. 861 moves, two pendulums, 0.22 and 0.32 m.

**What has been opened.** The notes, the code, the list of moves, and the set's own results, which give how wide each cell was left
swinging. Of the recordings, the time column and the trolley's own speed and place. *No reading of the pendulum.*

**What that settled.**
- *Length.* 5.2 s are kept after the stop. That is 11 crossings of the short pendulum and 9 of the long. Two crossings to time a
  byte by and eight reads ask for up to 11, so a short one has room for one byte, begun in the third crossing, and a long one
  has none. **The 525 swings of the short pendulum decide, and the long is left out.**
- *The clock.* About 50 readings a second, 5 to 37 ms apart. The stamps go 3.4 ms to either side of an even beat, where 1 ms is a place of
  512. Whether the angle was read when it was stamped, or on the beat and stamped late, is not known, so both were made.
- *The trolley* creeps a third of a millimetre more in the first quarter second after the set's own cut (0.15 s after the
  move), a tenth of a degree at the load, and is still from then on. It is left in.

**A clock can fake the rule.** A there-and-back is two crossings averaged, so with a poor clock it does better than one
crossing even if the middle is right. On made swings, with the middle where the tops put it, its miss is anything from the same to
half, by the clock alone. So that comparison cannot decide it. What does is **the line put off on purpose**: the same swings read
again with home a fiftieth of the width to one side, then to the other, and a twentieth. No clock makes the single crossing bad there
and leaves the there-and-back alone.

**The reads** are run 1's, out of `swb.py`, untouched. A crossing is found by a line through five readings, by their stamps. The four
ways: the last crossing, the last there-and-back, the pace told afterward from the byte's own seven crossings (the floor: what is
left is the clock's and the line's), and waits set beforehand, by the there-and-back. `runs/swb/run4.py`; made swings in
`runs/swb/run4-sim.txt`: three worlds of clock and sensor, 8 whole samples each, on the set's own stamps and widths.

| Made, 8 to 20 degrees, the miss in places of 512 | One crossing | There and back | Set beforehand |
| --- | --- | --- | --- |
| The line where the tops put it | 2.3 to 8 | 2.1 to 4.1 | 3.9 to 5.0 |
| Off by 1/50 of the width | 17 to 22 | 2.5 to 4.2 | 4.1 to 5.1 |
| Off by 1/20 | 33 to 37 | 5.7 to 6.4 | 5.4 to 6.2 |

**The predictions.** Widths are those at the third crossing, 8 to 20 and 3 to 8 degrees; each must hold in both.
- **T1, the rule.** With the line off by 1/50, the there-and-back's miss is under 0.4 of the single crossing's. Also from 20 degrees
  up, if there are swings enough. *Made: 0.11 to 0.34.*
- **T2, it needs no middle.** Putting the line off by 1/50 adds less than 2 places to the there-and-back's miss, and 5 or more to the single
  crossing's.
- **T3, but only so far.** With the line off by 1/20 the there-and-back misses by 5 to 7.5 places too, and holds no more bits than
  waits set beforehand. A crossing is then so uneven that its parts are not where they are reckoned to be, whatever the pace. *This was
  not known before the made swings were run.*
- **T4, with the line where the tops put it,** the there-and-back misses by 1.7 to 5 places from 8 to 20 degrees and 1 to 6 from
  3 to 8, and by under 1.15 and 0.8 of the single crossing's.
- **T5, keeping pays when the pace is right.** With the tops' line and the there-and-back, the kept byte misses by less than 0.95 of
  waits set beforehand. Run 2 says so, after the fact.

*Killed, each if what it says is not so. Void with fewer than 12 swings in either width.* On the 24 whole samples made, all five stand
every time. With a clock looser by 12 ms they are nearly all killed, so they can fail.

**Told and not predicted.** How far the line the crossings go by lies from the tops', as a part of the width, for each swing and for
all together with its side. Run 2 found the two apart in still air and not why. The made ones give 0.1 to 0.9 hundredths a swing, from the
clock and sensor alone, and nothing that keeps to one side.

**What a stand would say.** That on a second pendulum, by other people with another sensor, a wait timed there and back stands a middle
that is a little wrong, and how wrong it may be. It is known to anyone who times a clock's pendulum by its full swing, and not by its tick against
its tock (from memory, not searched). No number of the series' own (R1698), and no evidence for the stage.

**Run 4, run (the same day; `runs/swb/run4.txt`). Void, by the rule above.** Only 31 of the 377 swings of 3 degrees or more could be
scored, 7, 13 and 10 to a width, and 12 were wanted in each. On those few, had it not been void, T4 would have been killed in both widths
(misses of 8.2 and 14.0 where 5 and 6 were the most), T1 too (0.40 and 0.61 where 0.4 was the line), and T2, T3 and T5 as well.

**Why so few.** The crane stops with the load just past the middle, so the first crossing comes 0.43 s after the cut and not anywhere from 0 to
0.47 as I had made it. That costs a crossing: nearly all have 10 and not 11. Waits set beforehand want the eleventh, and the
script dropped a swing if any one of the ways could not be read on it. Both were faults of the plan, and the swings were good.

**Looked at after the fact; it changes no verdict** (`runs/swb/run4_after.py`, `runs/swb/run4-after.txt`). The same swings by the three paces
alone, which want ten crossings: 315 of them, the miss in places of 512.

| Width, swings | The line | One crossing | There and back | Told afterward |
| --- | --- | --- | --- | --- |
| 20 and up, 39 | the tops' | 4.2 | 5.0 | 0.8 |
| | off by 1/50 | 19.7 | 4.4 | 2.4 |
| | off by 1/20 | 34.1 | 6.2 | 3.9 |
| 8 to 20, 147 | the tops' | 6.4 | 4.0 | 1.0 |
| | off by 1/50 | 19.0 | 4.0 | 2.3 |
| | off by 1/20 | 33.5 | 6.4 | 4.0 |
| 3 to 8, 129 | the tops' | 11.2 | 4.3 | 2.0 |
| | off by 1/50 | 18.0 | 4.7 | 2.9 |
| | off by 1/20 | 31.6 | 6.8 | 4.5 |

T1, T2 and T4 hold there as they are worded, and the first half of T3. That is what a second run is for, on swings not yet opened.

### Run 5, planned (25 December 2026; written and pushed before any swing of the long pendulum was opened)

**The data.** The same set's long pendulum, 0.32 m, 336 moves. *Its angles have not been read,* only its clock and the widths in the set's
own results. Same crane, same sensor and same people as run 4, so it is not a third witness. It is a set of swings nobody has seen.

**What is mended.** It has 8 or 9 crossings after the stop, so **six reads and not eight**: 128 places, a floor of 1 in the miss, still
counted in 512. A byte's first six bits, then, and no whole byte. Starts are in the first half of the third crossing. Each way is scored
on the swings it can be read on. Waits set beforehand want a ninth crossing, and go by a crossing and 1/24, which is to six reads what 1/32
is to eight. A swing is left out if one of its crossings is a third off the others, which is the finder's miss. `runs/swb/run5.py`; made
swings in `runs/swb/run5-sim.txt`, half of them stopped with the middle just passed.

**The predictions,** in both widths, 8 to 20 and 3 to 8 degrees:
- **U1, the rule.** With the line off by 1/50 the there-and-back's miss is under 0.45 of the single crossing's. *Made: 0.15 to 0.27.*
- **U2, it needs no middle.** That adds less than 2.5 places to the there-and-back's miss and 4 or more to the single crossing's.
- **U3, but only so far.** With the line off by 1/20 the there-and-back misses by 4 to 7.5. *Made: 6.1 to 7.0.*
- **U4, with the tops' line** it misses by 0.8 to 4.5 places from 8 to 20 degrees and 0.8 to 5 from 3 to 8, and by under 0.9 of the single
  crossing's. The last part leans on run 4's after-look, 0.62 and 0.39: with a clock whose stamps were right the made ones give about 1, and it
  would be killed.
- **U5, keeping pays when the pace is right.** From 3 to 8 degrees, where there is room, the kept place misses by less than 0.8 of waits set
  beforehand.

*Killed, each if what it says is not so; void with fewer than 12 swings in a width it needs.* The deciding one is U1, with U2.
With a clock looser by 12 ms U1, U3 and U4 are killed every time.

**Run 5, run (the same day; `runs/swb/run5.txt`). All five stand.** 106 of the 336 swings were 3 degrees wide or more, and 100 could be read. The
miss, in places of 512, and the bits held of six:

| Width, swings | The line | One crossing | There and back | Told afterward | Set beforehand |
| --- | --- | --- | --- | --- | --- |
| 8 to 20, 34 | the tops' | 4.2 (5) | **1.5 (6)** | 1.1 (6) | 5.5 (4) |
| | off by 1/50 | 18.4 (3) | **2.9 (5)** | 2.5 (4) | 5.5 (4) |
| | off by 1/20 | 33.3 (2) | **6.7 (3)** | 4.6 (4) | 6.2 (4) |
| 3 to 8, 66 | the tops' | 8.3 (4) | **3.4 (5)** | 1.4 (6) | 5.9 (4) |
| | off by 1/50 | 16.9 (3) | **4.1 (4)** | 2.8 (4) | 6.0 (4) |
| | off by 1/20 | 30.8 (2) | **7.3 (3)** | 4.7 (4) | 7.0 (4) |

- **U1 stands:** off by 1/50, the there-and-back's miss is 0.16 and 0.24 of the single crossing's. The line was 0.45.
- **U2 stands:** that added 1.4 and 0.7 places to the there-and-back's miss, and 14.2 and 8.6 to the single crossing's.
- **U3 stands, by little in the narrow swings:** 6.7 and 7.3, where 7.5 was the most.
- **U4 stands:** with the tops' line 1.5 and 3.4, which are 0.35 and 0.41 of the single crossing's.
- **U5 stands:** 0.63 of what waits set beforehand miss, on the 44 narrow swings with room for both. All 34 wider ones had room as it turned
  out, and there it is 0.27, which was not foretold.

**How many swings it is** (`runs/swb/run5_after.py`, `runs/swb/run5-after.txt`). The crane made each command three times or so, and the 100 come from 37
commands, 12 and 25 to a width. With one take of each command, drawn 60 times, U1 and U2 are void in 33 draws, the wider width falling under 12.
In the other 27 U1 stands every time and U2 in 26. With the commands drawn afresh 200 times, U1 and U4 are never killed, U2 and U5 once each, and U3
51 times, so U3 is a near thing.

**What it says.**
- *The rule holds.* On swings nobody here had seen, a wait timed by a there-and-back stands a middle a fiftieth of the width out, and one timed
  by a single crossing does not. Run 2's account of its own failure is borne out.
- *Keeping pays when the pace is right.* With the tops' middle and a there-and-back the kept place holds six bits of six on the wider
  swings and five on the narrow, and waits set beforehand hold four.
- *Home has still to be nearly right.* A fiftieth of the width out costs a bit. A twentieth costs two or three, and then the keeping holds less than waits set
  beforehand. So "needs no knowledge of the middle", as run 2 put it, is too much: *the pace* needs none, and the reads do.
- *With the tops' line* the there-and-back does better than any made sample had it (0.56 to 0.88 of the single crossing with that clock). So the crane's crossings are more uneven
  than its clock and sensor make them. A middle that is a little out would do that, and so might the creep of the trolley. Which it is
  was not looked for.

**What it does not say.** Anything of a whole byte: six reads, since the recordings are short. Anything of wide swings, with none here over 20 degrees.
It is the same crane as run 4, whose after-look told me what to expect, so it is new swings and not a new rig. The line was put off by me and not by a
rig that is wrong by itself, which is what run 3 asks. The usual account of a clock and an uneven beat gives all of it, and there is no number of the series' own
(R1698).

**What is left.** A free swing from past 90 degrees that nobody here has opened. (Run 3 was run after this, and is above.)

### Run 3 with home put right (25 December 2026; after the fact, no verdict changes by it; `runs/swb/run3_even.py`, `runs/swb/run3-even.txt`)

Two sessions ran run 3 at the same time from the merged script, and `run3.txt` came out the same to the last digit. The account above is the
first one merged. This is the one thing the second had that it does not.

*Is it home that sets the limit, on these very swings?* Read the thirteen again with home on the line where a crossing one way takes as long as one the
other. Keeping then misses less than waits set beforehand in all twelve that have room, 2.3 against 4.3 places of 512. The five of them that
had lost from the app's zero all win. So what cost them was home and not the camera, as the perfect swing had said. The even line is known only from the
whole swing, so this is a floor and no way of reading.

**In the paper** (25 December 2026; Tom: "yes, add the passage to section 5"): *Reads and Writes* §5 "A swing read so", C5.58 and
C5.59, from runs 1, 3 and 5. Its crane figures are for the swings that could be read both ways (34 and 44), so the narrower ones miss by 3.7 and 7.4
and not run 5's 3.4 and 7.3, which are over all 66.

### The reader's own middle (25 December 2026; Tom, asked whether to work out if a reader can put its own middle right from the long and short crossings: "yes, work it out"; written and pushed before any recording was scored this way)

**In short.** *Can it?* Yes, and with no size and no angle. Home off the middle makes the crossings long and short by turns. Their sum gives the
pace, which is the there-and-back rule. **Their difference gives home.** On a made swing that keeps going, one try puts it right exactly.

**Two ways to use the difference.** L is the long crossing and S the short.
- *Put the waits right.* Home stays where it is. Take each crossing to last as long as the same one did last time round, long for the long side and
  short for the short, and aim the wait by that.
- *Put home right.* A quarter of L − S after the thing goes into its long side, home goes to where the thing stands.

**Why the second is exact.** With nothing lost, a thing falls from its top just as it rose to it. So its stay on the long side is the same either way from
the top, and the place a quarter of the difference in from one end is passed again a quarter of the difference before the other. Between the two is
L − (L − S)/2, which is half the round. The two sides then last the same. That asks nothing of how wide it swings, nor that the pull be alike on the two sides.
On a lopsided swing home comes to where the crossings are even, which is not half way between the tops, and it is the even place the reads want.

**Made swings** (`runs/swb/own_home.py`, `runs/swb/own_home.txt`). Let go from 5, 60 and 150 degrees with home off by up to half the width, home is right to five
places after one move. The miss, in places of 512, eight reads, with the clock exact:

| Home off by | Kept, pace alone | Kept, waits or home put right | Beforehand, pace alone |
| --- | --- | --- | --- |
| 0 | 0.3 | 0.3 | 4.0 |
| 0.05 | 5.9 | 0.3 | 5.3 |
| 0.20 | 17.5 | 0.3 | 11.3 |

A home that is off costs the reads almost nothing by itself: 0.003 of a bit a read at a tenth of the width, if the reader knows the long and the short. What it
costs is in taking the two to be the same.

**What is put in.** The times the thing passes home, as in every run here. A clock. That little is lost in a round. And two or three crossings kept, so
this is no single read's.

**What it cannot do.** The dying down is another fault and stays. A poor clock blurs the difference as it does the pace, though the difference is used about once
in a byte and the pace at every wait. If the thing never passes home, there is nothing to go by.

**On measured swings, the predictions.** The camera's thirteen and the crane were opened for runs 3 and 5, and the other session has shown what the thirteen give with home
exactly even, so this is a check of the working and *no test*. What is had for each byte comes before it: the last five there-and-backs for the waits, the first ten crossings for home, moved once.
`runs/swb/own_home_seen.py`; sizes from twelve made samples in `runs/swb/own-home-sim.txt`.
- **W1, the waits.** By five there-and-backs the kept byte misses by 3.4 or less on the thirteen, where it was 4.6. *Made: 2.7 to 3.9.*
- **W2, home.** Put right once it does as well, 3.4 or less. *Made: 2.8 to 3.9.* And home is then within a fiftieth of the width in at least 10 of the 13.
- **W3, keeping pays everywhere.** Either way it beats waits set beforehand, put right alike, in at least 11 of the 12 with room. It was 7 of 13.
- **W4, the crane.** With the line put off by a twentieth and only two crossings to go by, the miss falls to 2.5 or less from 8 to 20 degrees and 4.5 or less from 3 to 8. It
  was 6.7 and 7.3.

*The one swing not opened* is the archive's 31.2 cm, left out of run 3 since it swings about 6 degrees where nothing was said under 8. Its file is five times as long as the others. Crossings down to 4 degrees are
taken.
- **W5.** If home is off by 0.06 of its width or more, the kept byte misses less with the waits put right than by the pace alone, and less with home put right, and with the waits put right it beats
  waits set beforehand. *Made, 54 such swings: all, all, and 51.* If home is off by less, or fewer than six crossings can be begun in, it is void.

*Each is killed if it is not so.*

**What kind it is (R1864).** An account worked out, with a check. It is a clockmaker's: a clock whose beat is uneven is put in beat by making tick and tock the same, by ear.
Nothing here is claimed as new.

**On measured swings (the same day; `runs/swb/own-home-seen.txt`, `runs/swb/own-home-long.txt`). Putting the waits right stands everywhere. Putting home right once is
killed in part. The unopened swing is void by a hair.** The miss, in places of 512, and the bits held:

| The thirteen, by five there-and-backs | Kept | Beforehand | Keeping wins on |
| --- | --- | --- | --- |
| Pace alone | 4.6 (4) | 5.6 (4) | 7 of 12 |
| The waits put right | **2.1 (5)** | 4.6 (4) | **12 of 12** |
| Home put right once | 3.1 (5) | 4.9 (4) | 8 of 12 |

- **W1 stands:** 2.1, where 3.4 was the most.
- **W2 is killed.** The miss is 3.1, within what was said, but home came within a fiftieth of the width on 4 of the 13, and 10 were wanted.
- **W3 stands for the waits, 12 of 12, and is killed for home, 8.** It was said of either way, so as said it is killed.
- **W4 stands.** With the crane's line put off by a twentieth and two crossings to go by, 1.8 and 3.6, where they had been 6.7 and 7.3. That is all but what the tops' line gives, 1.5 and 3.2.
- **W5 is void.** On the 31.2 cm swing home was off by 0.059 of the width, and 0.06 was wanted. What it gave: by the pace alone 6.9, with the waits put right 2.8, with
  home put right 3.4, and waits set beforehand, put right, 5.2. All three would have stood. By the rule it counts for nothing.

*One mend at the run:* the crane part stopped on a name not set for a swing too short to read. No scoring changed. The run above over the thirteen counts keeping's wins on the twelve with room, where run 3's
account counts all thirteen.

**Why home put right once does worse than was said** (`runs/swb/own_home_after.py`, `runs/swb/own-home-after.txt`; after the fact, no verdict changes by it). *The middle does not hold still.* Told
ten crossings at a time, it goes from 1.4 degrees to 0.3 along one swing, and from −1.0 to +0.4 along another, most of it in the first forty crossings. Whether the thing or the camera's reckoning of it moves is not known. The made
swings had a middle that stayed. So a home put right at the start is soon out of date, and the last few crossings are not. Put right afresh before every byte, from the ten crossings before it, home does as
well as the waits: 2.4 against 4.4, and keeping wins on 12 of 12.

**What it says.** The limit runs 3 and 5 found, home within a twentieth of the width, is not the reads'. It is the limit of a reader that takes both sides of home to last
alike. One that knows how long each lasts may stand anywhere the thing passes. It has to keep looking, though, since what was even a minute ago may not be now.

**What it does not say.** Nothing here was a swing unseen and counted. The thirteen and the crane had been read before, and the one new swing is void. The rule is an old one of clocks, and there is no number of the series' own.

**What is left.** The waits put right, said beforehand, on swings nobody has opened.

*The paper* (the same day; Tom: "yes, make the correction to section 5"). §5 "A swing read so" and C5.59, merged while this was worked out, said that the pace asks for no
middle and the reads do. They now say that the reads ask only for how long each side of home lasts, and that the limit is of a reader that takes the two alike.

### Run 6, planned (25 December 2026; Tom: "yes, look for new recordings and plan the test"; written and pushed before the second deck was fetched. Not run.)

**The question.** A reader whose home is off the middle can set its waits by how long each side of home lasted the last time round. On swings opened before, that took the limit of a twentieth
away. *Does it on swings nobody here has seen?*

**The data.** Guillermo Martínez-López and others' free-vibration tests of a bridge deck (University of Genoa wind tunnel; Zenodo 20377039, CC BY 4.0). A length of deck, 1.7 m of it, hangs on springs across the
tunnel. It is pulled by a string or twisted by hand, let go, and left to swing for 15 seconds while lasers read it 2,000 times a second. Each way of letting go is done five times at each speed
of the fan. There are two decks of different shape on the same springs. **The second deck is the test:** sixty swings, 30 bounces and 30 twists, at the six lowest speeds that both have. It has not
been fetched. Its md5 is the archive's, in `runs/swb/run6.py`, which will not run on anything else.

**Why this one.** The lasers read next to nought where the deck rests with the wind at its lowest, and more wind lifts and turns it. So home is off by itself, by a line nobody chose afterward, and by more the harder it blows. At the two calmest
speeds it is off by a twentieth or so at most, and there it can be put off on purpose by as much as is wanted. It is no pendulum: a thing on springs, passing home some three times a second in a bounce and five in a twist. **What it cannot do:** it is no wide swing. Its twists are 1 to 4 degrees, and a thing on
springs keeps its pace at any width, so how a wide swing does is still not tested. And in wind it dies down fast, 7 to 30 hundredths of its width at every crossing.

**What has been opened.** The first deck, whole (`1_RigidDeck_SectionA.zip`, sha256 e6a3326e61024563db8d40f1b58fe9bb5640963277a3a1e5261d15823ba67a73): its widths, losses, resting places and crossings, and its bytes too. It set how the runs are read and
helped to size what is said, so it is no evidence.

**The reads** are the ones of "The reader's own middle", untouched.
- *In the calm*, eight reads, waits by the last five there-and-backs. Home is put off the middle by 0, 1/20, 1/10 and 1/5 of the width, to either side. The first deck showed why five: a round there differs from the next by up to ten places, and by one round alone keeping did no
  better than waits set beforehand.
- *In the wind*, six reads, waits by the last there-and-back alone, since there is room for no more. Home is the lasers' own nought.

**Sized** on 24 whole samples of sixty made swings, a thing on a spring pushed about at random, its losses, its wind and its resting place fitted to the first deck, the resting place then varied by half. The miss, in places of 512:

| | Kept, both sides alike | Kept, by the long and the short | Beforehand, alike | Beforehand, by the long and the short | The first deck, the same four |
| --- | --- | --- | --- | --- | --- |
| Calm, not off | 7.6 | 7.2 | 7.9 | 7.6 | 5.7, 4.3, 5.9, 5.6 |
| Calm, off by 1/20 | 8.2 | 7.3 | 8.8 | 8.3 | 7.1, 4.8, 6.7, 5.8 |
| Calm, off by 1/10 | 10.5 | 7.3 | 10.8 | 8.6 | 10.2, 5.3, 9.1, 6.4 |
| Calm, off by 1/5 | 19.0 | 8.1 | 15.2 | 8.7 | 19.7, 6.6, 14.6, 6.8 |
| Wind, off by 0.05 to 0.15 | 9.4 | 8.5 | 9.5 | 9.3 | 10.7, 8.7, 11.3, 9.9 |
| Wind, off by 0.15 to 0.3 | 20.1 | 11.8 | 16.9 | 12.7 | 21.5, 12.2, 17.5, 12.8 |
| Wind, off by 0.3 to 0.6 | 30.5 | 15.7 | 24.9 | 16.1 | 28.5, 15.5, 24.2, 13.2 |

**The predictions**, over the second deck's sixty:
- **V1, the limit is there.** With both sides taken alike, home off by a fifth, the kept byte in the calm misses by at least 1.8 times what it does with home not off, and by more than waits set beforehand. *Made: 2.1 to 2.8 times, and 1.18 to 1.32 of the other's.*
- **V2, and it goes.** By the long and the short, a home off by a fifth misses by at most 1.7 times what one not off does, and by at most 0.6 of what it does with both sides taken alike. *Made: 0.98 to 1.22, and 0.40 to 0.48. The first deck: 1.52 and 0.34.*
- **V3, keeping pays with home off.** By the long and the short, over the three homes put off, the kept byte misses by less than waits set beforehand. *Made: 0.82 to 0.95 of it.*
- **V4, where the wind puts home.** With home off by 0.15 to 0.6 of the width, going by the long and the short misses by at most 0.8 of what taking them alike does. *Made: 0.47 to 0.64.*
- **V5, what the rule cannot do.** The width falls while the byte is read and the resting place does not, so what was long is longer the next time round. In the wind the miss by the long and the short is therefore at least
  1.2 times as great with home off by 0.3 to 0.6 as with it off by 0.05 to 0.15. *Made: 1.32 to 2.65.*

*Killed, each by itself, if it is not so.* `run6.py` prints which. **V2 is the one the paper's sentence hangs on**, that the reads ask for no middle, only for how long each side lasts. If it is killed, that sentence comes out.

**Nothing is said** of whether keeping beats waits set beforehand in the wind. With one round to go by the made ones fall on both sides.

**They can fail.** Let the resting place itself wander, by a seventh of the width or so in two rounds, and V1 and V2 are killed in all 24 samples, V4 and V5 in about ten. With rounds twice as uneven V1 is killed in 18 and V2 in 13. V3 is the weak one: it stands in
19 and 24 of the 24 even so. `runs/swb/run6-sim.txt`.

**Void:** V1 to V3 with under 12 calm swings read, V4 with under 8 swings in its part, V5 with under 4 in either of its. A byte is read only where the deck passes home all through it, with every round
as long as the deck's own to a fifth, and where it still has a quarter of its first width.

**What kind of run it is (R1864).** A measure of what the reads need, with a kill the hypothesis could fail. The usual account of a clock and an uneven beat gives all of it, so if it stands it is no evidence for the
series over that account, and there is no number of the series' own (R1698).

**Looked at and passed over.** The Damped Pendulum set of run 2: all of it has been opened. A phone on a pendulum let go at 15 and 30 degrees (Mendeley bmr7n5w7ks) and a ship model rolling (Mendeley 2stvkyngj9), both CC BY 4.0 and neither opened: their files
come only through a browser. A 7 mg mirror on a silica fibre (Zenodo 21769964): read ten times a second, under four to a swing, and it loses next to nothing, so it would only say the arithmetic again. Eight string pendulums filmed for five swings each (Zenodo 22760051): too short.
No free swing from past 90 degrees was found.

### Four readers (25 December 2026; Tom: "write an essay on what the pendulum runs taught"; a look and no test, on swings all read before; `runs/swb/both_sides.py`, `runs/swb/both-sides.txt`)

*What was asked.* Run 2's thirty rods and run 1's wide arm had never been read with the two sides of home kept apart. And can the dying down be allowed for from
the crossings alone? The reader has its last few crossings and nothing else. The miss, in places of 512, and the bits held, eight reads:

| Swings | By the last crossing | The last two, halved | The last two, apart | The last four: apart, each round to change as the last did | Waits set beforehand, by the two halved |
| --- | --- | --- | --- | --- | --- |
| The thirty, 20 to 45, still air | 7.0 (4) | 2.2 (6) | 2.4 (6) | 1.9 (6) | 4.1 (4) |
| small baffle | 4.0 (5) | 3.8 (5) | 3.8 (5) | 2.9 (5) | 4.6 (4) |
| large baffle | 5.3 (5) | 5.1 (5) | 5.1 (5) | 3.9 (5) | 5.1 (4) |
| 8 to 20, still air | 5.7 (5) | 0.9 (7) | 0.8 (7) | 1.8 (6) | 4.0 (4) |
| small baffle | 3.6 (5) | 1.6 (6) | 1.6 (6) | 2.6 (6) | 4.1 (4) |
| large baffle | 4.8 (5) | 2.1 (6) | 2.1 (6) | 4.0 (5) | 4.1 (4) |
| The wide arm, 90 to 150 | 26.6 (3) | 30.8 (3) | 30.7 (3) | **13.8 (4)** | 31.5 (2) |
| 45 to 90 | 11.4 (4) | 12.6 (4) | 12.7 (4) | **2.5 (6)** | 10.7 (3) |
| 20 to 45 | 4.9 (5) | 5.3 (5) | 5.4 (5) | **0.6 (7)** | 4.6 (4) |
| 8 to 20 | 1.8 (6) | 2.4 (6) | 2.4 (6) | 1.0 (7) | 4.0 (4) |
| 2 to 8 | 2.3 (6) | 1.4 (6) | 1.4 (6) | 1.8 (6) | 3.9 (4) |
| The thirteen strings | 27.8 (3) | 5.5 (4) | 3.4 (5) | 8.7 (4) | 6.2 (4) |

*Expected, written in the script before each part was run.* Of the two kept apart: best where home is off and little is lost. Half wrong, since on the thirty and at the wide arm's
end it only matches the two halved. Of the change taken to go on: a help where the swing dies down fast, most past 45 degrees, and a small cost in still air. It
helped there, but most from 45 to 20, and in still air it cost the narrow swings and helped the wider.

- *Keeping pays on the thirty after all.* By the two halved it beats waits set beforehand on 30 of 30, and by the last crossing on 11.
- *The dying down can mostly be had from four crossings,* with no width in degrees. It needs crossing times that are less rough than the change is large, so it is worse on the strings.
- *No whole byte.* All eight bits are right 0.44 of the time at best, the wide arm from 45 to 20.
- *Each reader takes something to be the same next time,* every crossing, every round, each side, or how the round changes, and no place kept says which will be.

**What is left.** Run 1's arm has been read many times here, so its last column is no finding. Said beforehand, it would go to a swing from past 90 degrees that nobody has opened.

**In the paper** (the same day; Tom: "yes, add the four-crossing result to section 5"): *Reads and Writes* §5 "A swing read so", *The dying down*, C5.64, marked as after
the fact. The paper gives one thing the table above leaves out. Waits set beforehand that allow for the change in the same way miss by 12.9, 4.4, 3.9, 4.1 and 4.0
on the wide arm, widest first, where the kept miss by 13.8, 2.5, 0.6, 1.0 and 1.8. So past 90 degrees the change helps both alike, and it is below 90 that keeping pays.

### Run 6, run (25 December 2026; Tom: "yes"; `runs/swb/run6.txt`)

The second deck was fetched after the plan was merged and its md5 is the archive's (sha256 b740a17acc63f55e54f55eb8596b71b1dcafbe555694ed35c2540061be26f7a1). The script ran as merged. Nothing is void.

**V2 is killed, by a hair. The other four stand.**

| | Asked | Found | |
| --- | --- | --- | --- |
| V1, both sides taken alike, home off by a fifth against not off | at least 1.8 | 4.84 | stands |
| the same, kept against set beforehand | over 1 | 1.34 | |
| V2, by the long and the short, home off by a fifth against not off | at most 1.7 | **1.75** | **killed** |
| the same, against both sides taken alike | at most 0.6 | 0.30 | |
| V3, by the long and the short, kept against set beforehand, the three homes put off | under 1 | 0.75 | stands |
| V4, in the wind, by the long and the short against alike | at most 0.8 | 0.62 | stands |
| V5, in the wind, home far off against near | at least 1.2 | 1.34 | stands |

The miss in the calm, in places of 512, over the twenty swings:

| Home put off by | Kept, both sides alike | Kept, by the long and the short | Beforehand, by the long and the short | Swings on which keeping wins, of 20 |
| --- | --- | --- | --- | --- |
| 0 | 4.0 | 3.4 | 5.1 | 18 |
| 1/20 | 6.5 | 3.4 | 5.3 | 19 |
| 1/10 | 9.9 | 4.1 | 6.2 | 19 |
| 1/5 | 19.5 | 5.9 | 6.3 | 10 |

*What it says.* Going by the long and the short takes away most of what a home that is off costs, and the limit moves from a twentieth of the width out past a tenth. It does not take the limit away. At a fifth
keeping has next to nothing left over waits set beforehand. So "the reads ask for no middle, only for how long each side lasts" is too strong, and the plan says it comes out.

**After the fact** (`run6_after.py`, `run6_after.txt`; both decks are opened by now, so none of this is a prediction met).
- *Why.* On a swing that loses nothing, home a fifth off costs nothing, 0.2 places of 512 against 0.3. Let it only die down, with nothing else wrong, and it costs more the faster it dies: 2.1 places at 1 hundredth of the width a crossing, 6.3 at 3.5,
  11.3 at 10. The width falls and home's distance off does not, so the long side is longer still the next time round. V5 said that of the wind, and the plan did not see that it holds in the calm too. The decks go the same way: the slowest to die down, the twist at the lowest speed, goes from 2.4 to 3.3, and the
  fastest, the bounce at the next, from 5.6 to 11.2.
- *How near it was.* With the twenty swings drawn again at random the ratio is between 1.55 and 1.96 nine times in ten, and over 1.7 in 57 of 100. So on which side of 1.7 it fell is chance. That it is over 1 is not. The first deck gives 1.28 to 1.81.
- *What was wrong with the sizing.* The made swings said 0.98 to 1.22. They were rougher than the deck, 7.2 places with home not off against its 3.4, and roughness hid what home costs. The first deck's 1.52 showed it, and the line was put past that and not asked about.
- *"Not off"* is half way between the last two tops. As a swing dies down that is itself a little off where it comes to rest, by half of what it loses in a crossing.

**Put to Tom, and not in the paper yet.** In §5 "A swing read so" the last sentence of *Home*, "So the reads ask for no middle, only for how long each side lasts", comes out, and this goes in:

> That is whole only for a swing that loses nothing. As one dies down, its long side is longer still the next time round. Said beforehand of a bridge deck let go on springs, the second of two (Martínez-López and others 2026), it was killed in part. With home off by a fifth the miss is 0.30 of
> what it is with the two sides taken alike, but it is still 1.75 times the miss with home not off, and 1.7 at most was foretold. So the limit moves out, from a twentieth of the width to past a tenth, and does not go.

C5.59 would follow. Whether a reader that also lets each round change as the last one did ("Four readers", above) does better is not said here: both decks are now opened, so they cannot test it.

*In the paper* (the same day; Tom: "yes, replace the sentence in section 5"): the sentence is replaced with the wording above, as it stands, and C5.59 and the state page follow.

### Run 7, planned (26 December 2026; Tom, asked whether to build the page that records their phone swinging: "yes"; written and pushed before any phone was swung. Not run.)

Kind: a measure of what the reads need, and no number of the series' own (R1698, R1864). It takes up what "Four readers" left: a wide swing nobody has opened. A phone is its own gyroscope. `phone-swing.html`
records it as it swings, reads bytes off it, and saves a file; `runs/swb/run7.py` reads the file.

**The recording.** The phone lies flat in two loops of string, one round each end, hung as the seat of a swing from two hooks or a bar, half a metre of string or more. It is drawn back 60 to 80 degrees, less if that is not safe, let go without a push, and left
alone for two or three minutes. Three times, on the same strings. Every swing in the file counts but one of fewer than twenty crossings, which is named and set aside. If one hit something, Tom says so before the file is opened. The strings go slack past
90 degrees, so the band over 90 of the wide arm cannot be had this way.

**Is a browser fine enough?** This was asked first (`run7.py gate`, `run7_made.txt`). By the browsers' own source, read that day, a timer sixty times a second hands over the last reading the sensor had, so a reading is late by up to one of the sensor's steps (Chromium's
`device_sensor_event_pump`, WebKit's `WebCoreMotionManager`), and the rate is rounded to a tenth of a degree a second (Chromium's `platform_sensor_util`; the W3C's *Device Orientation and Motion* asks it of all). Chrome on Android also gives the reading's own time, and the page takes that where it can. On eight made phones, the miss in places
of 512 by the last four crossings, the middle one of the eight:

| | 45 to 90 degrees | 20 to 45 | 8 to 20 |
| --- | --- | --- | --- |
| a perfect sensor | 4.2 | 0.7 | 0.3 |
| with the reading's own time | 4.8 | 1.1 | 1.0 |
| 200 readings a second under the timer | 5.2 | 1.6 | 1.3 |
| 50 or 100 | 5.7, 5.6 | 3.9, 3.4 | 3.2, 3.0 |
| 60, as many as the timer | 9.5 | 6.6 | 4.8 |

So it is fine enough over 45 degrees for all but perhaps the last, and below that the last four are lost in the roughness on most phones. The predictions keep to what that leaves.

**Predictions.** Each is a ratio of two misses, to be under 1, over all the swings together.

| | |
| --- | --- |
| G1 | From 45 to 90 degrees, with each wait set by the place kept, the last four crossings (each round changing as the last one did) miss less than the last crossing alone. |
| G2 | There too, waits set beforehand miss less by the last four than by the last two. |
| G3 | From 20 to 45 degrees, waits set by the place kept miss less than waits set beforehand, both by the last two crossings. |

A ratio of 1 or more kills it. Fewer than eight crossings in the band is a void. The rest is told and not judged: the bits held, the whole byte, the band from 8 to 20.

*Sized* (`run7.py sim`) on twenty who hang one up, on strings of half a metre to two, let go three times from 60 to 80 degrees, with the phone carried and turned over beforehand, held, twisting and swaying a little, and caught at the end. The five kinds of sensor are taken in turn.

| | As made | Pushed about by a draught |
| --- | --- | --- |
| G1 | 0.42 (0.12 to 1.09), stands in 17 of 18 | 1.41, killed in 18 of 18 |
| G2 | 0.56 (0.42 to 1.02), stands in 17 of 18 | 1.57, killed in 18 of 18 |
| G3 | 0.80 (0.69 to 1.03), stands in 18 of 20 | 1.07, killed in 20 of 20 |

On the roughest sensor alone (`run7_worst.py`) the three stand in 13 of 13, 13 of 13 and 12 of 14.

*What would kill it.* G1 and G2 fail where a crossing changes by chance about as much as it does by dying down: a draught, a push, strings that slip. Then the last round's change says nothing of the next one's. G3 fails there as well, since what is kept is carried from read to read by a pace that does not last.
So a kill says that the last four crossings are no way to allow for a wide swing's dying down in the world, or that keeping pays only on swings nothing disturbs.

*What it cannot show.* That the swing reads or writes, or anything of the stage. That a swing's change goes on as it did is the swing's own, put in. The bits are bookkeeping about a recording (R1746).

*What is put in.* Home half way between the tops, all along the recording, which also takes away what the sensor's nought is off by. The axis is the one it turns about most. The swing itself is the longest row of turns each 0.7 to 1.1 as far as the one before. A crossing is told by a cubic through the readings within a tenth of a crossing,
or 55 ms if that is more. The page does the same, and on three made recordings the two agree to 10⁻¹¹ ms.

*To run it:* `python3 -W ignore -I runs/swb/run7.py run FILE`. It prints the file's sha256. The recording is Tom's, and goes into the repository only if they say so.
