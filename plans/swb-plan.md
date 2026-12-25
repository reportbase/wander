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
