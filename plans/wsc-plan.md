# WSC: the write's rule against the standard coder, on recorded streams

*Plan, sizing, predictions and kills written 25 December 2026, before any of the data were opened (Claude; Tom: "Write
the test plan"). Not run. It is an exception to R1698, asked for as one, and the exception is for this test alone. The
code was checked free first (no `plans/wsc-plan.md`, no `runs/wsc/`, no WSC in SPN). Nothing above "Runs" is edited
after a run.*

**In short.** Tom had an idea that the work will be empirically persuasive, and this was offered as the test that could
be done now and could fail. *Sizing it on made-up streams has mostly answered it. With the same bits a read, the first
page's rule for the write mostly keeps farther from a moving thing than the standard coder does, by about half a bit,
and always farther than a width taken by the mean of many steps, by about one.* So I expect the rule to lose, and
running it would not persuade anybody that it is useful. It would measure how much it loses by on real streams.

## The question

The rule of the first page (R1857): something keeps the place of the K that the thing is in, home goes to its middle,
and the next read's places are half as wide as home's last step. Read as a coder, each read leaves a number of bits and
a gap from home to the thing. *With the same bits a read, does it keep nearer to a recorded stream than the coder
engineers use?*

## Known beforehand

- **The two are one machine.** The standard coder (IMA/DVI ADPCM, sixteen places, four bits) also cuts the ground into
  even places from home, home an edge, keeps one, and puts home at its middle. Its next width is the last width times a
  number read from a table by the place kept: 1.1⁻¹ for the four nearest places and 1.1², 1.1⁴, 1.1⁶, 1.1⁸ for the four
  beyond (FFmpeg's `adpcm.c` and CPython's `audioop.c`, both opened; the tables for two, three and five bits are the
  Flash format's, as FFmpeg has them). The write's rule has ½(i + ½) there for the i-th place, i from 0: ¼, ¾, 1¼, 1¾, …
  So the write's rule is one member of a classical family, Jayant's (1973, not opened), and the test is only of its
  multipliers against others.
- **A width by the mean of many steps** is the paper's too (R1856, which has places as wide as the step's running root
  mean square). It is likely known in signal coding.
- *Draw's labs* were searched for quantizers and adaptive steps, and nothing there answers this.

## Worked first

**Why the rule should lose.** The rule's width follows one step, and one step is a poor measure of how far the thing
moves. Sometimes it is short by chance, and the next places are then far finer than is needed and cost bits. Let the
places be narrow beside the moves. The bits a read are then less by log₂ of the width, taken on the mean, and the loss
goes by the width's mean square. So against one width held, the price in bits a read is

> ½ log₂ (the steps' mean square) − (the mean of log₂ of the step)

or more, where how the thing moves does not change with time. It is 0 for moves all of one size, 0.65 where they are
even up to a most, 0.92 for a bell, 1.33 for moves that fall off alike with distance, and without end for a thing that
rests. The ratio ½ does not come into it. A mean of ten steps hardly varies, and pays almost none of it. (Jensen's
inequality; the bits of a fine quantizer are classical.)

**On made-up streams** (`runs/wsc/size.py`, twelve seconds; `size.txt`). Every rule is run by the same machine
(`machine.py`) and its bits counted by the same code. How much nearer (+) or farther (−) the rule at ½ keeps than each
other at the same bits, in bits a read, by the root mean square gap just after a read, the least and most of three
streams. Four kinds more are in `size.txt`, and for two of them, moves that fall off alike with distance and sizes that
drift, the standard's curve stops short of the rule's bits and does not say which is nearer:

| The thing | the standard coder | the mean of ten steps | one width, told and held |
| --- | --- | --- | --- |
| a bell's moves | −0.41 to −0.39 | −1.24 to −1.23 | −1.29 to −1.28 |
| moves told in part by the last | −0.76 to −0.75 | −0.88 to −0.86 | −0.90 to −0.87 |
| slow swings | −0.61 | −0.27 to −0.26 | −0.15 to −0.14 |
| shaken about one place | −0.52 to −0.49 | −1.17 to −1.16 | −1.22 |
| the size of its moves changes at once, up to a thousand times | −0.28 to −0.15 | −1.25 to −1.24 | −2.79 to −2.53 |
| quiet, then sudden bursts | +1.86 to +3.23 | −0.69 to −0.64 | −4.43 to −3.01 |
| rests 99 reads in 100, then jumps | +3.9 | −2.6 or worse | −12.5 or worse |

- *It beats the standard coder where a thing jumps far.* The standard has eight places a side at four bits, and a width
  that can only about double at a read, so it is left behind. The rule has all its places there. So has the mean of ten
  steps, which does better still.
- *It beats every other in one way.* A thing that holds still is told by it without end, a bit and a half a read. For
  the thing that rests 99 in 100 the mean of the gap's log is 17 doublings finer than by the mean of ten steps, for half
  a bit a read more. No recorded stream can show that, since a record stops at its own last figure.
- *The ratio 1* (R1854) does no better against the mean of steps, and about the same against the standard. A cleverer
  code, which keeps the shares apart by the last place kept, changes one sign against the standard, for sizes that
  drift, and none against the mean.
- *The mean of ten steps beats the standard* at the same bits for nearly all of the made-up streams, slow swings apart.

## What would be measured

**Each stream is a relation of two amounts alike in kind and unit,** so that no size has to be put in. The thing is b/a,
its place on the ring where (a, b) and (−a, −b) are one relation. The run holds the place as a part of the whole round,
the writer's figure, and checks a thousand reads by the slopes alone (R1697).

| Stream | a and b | Source | Span |
| --- | --- | --- | --- |
| two rivers above where they join | flow of the Potomac at Shepherdstown and the Shenandoah at Millville, ft³/s | USGS 01618000, 01636500, 15 minutes | 2024 |
| the wind from the sun | the field's By and Bz, nT | NASA OMNI, 5 minutes | 2024 |
| the field in the ground | H and Z at San Juan, nT | USGS SJG, 1 minute | May 2024 |
| the ground, shaken | the two level channels at Incheon, counts | IU.INCN.00 BH1, BH2, 20 a second | 6 Feb 2023, 01:20 to 02:20 UTC, after the great shock in Turkey |
| the ground, quiet | the same | the same | 5 Feb 2023, 01:20 to 02:20 UTC |
| the air at two harbours | pressure at Neah Bay and Westport, hPa | NOAA 9443090, 9441102, 6 minutes | 2024 |

All six are free to use, and their sources were asked only whether the stations and files are there. OMNI was used
before (SWN), for the wind's speed in other years; no earlier run names the rest. Each file's sha256 goes under "Runs"
before it is used. A read with a missing or fill value is left out, and the next is taken from the last good one. The
mean over the hour is taken out of each of the two seismic channels, whose zero is the instrument's.

**The rules**, by `machine.py` as it is now: the write at ½; the standard at two, three, four and five bits, with the
least and greatest widths of its published table left out, so that it is not hurt by a gain nobody set; the mean of ten
steps at eleven ratios; and one width held, at ten widths chosen on the stream itself, which nothing could know
beforehand. The first 256 reads are not scored.

**The score** is the root mean square gap just after a read, the record's own last figure put in as q²/12, set against
the other rule's at the same counted bits, straight between its points. It is given in bits a read. Where a curve ends
short of the write's bits its nearest end is used, and marked. The mean log gap and the ratio 1 are given beside it and
decide nothing.

## Predictions

- **W1, the claim on trial.** *With the same bits the write's rule keeps nearer than the standard coder on at least five
  of the six.* **I expect this to fail:** nearer on the shaken ground and on whichever stream mostly repeats its own
  figures, farther on the rest.
- **W2.** The rule keeps farther than the mean of ten steps on all six.
- **W3.** It keeps farther than the one width held on all six, and on the two rivers, the wind from the sun and the
  quiet ground by at least 0.1.

## Kills

- **W1** is killed if the rule is nearer on four or fewer. The paper may then not say or hint that the rule is a better
  coder, on any account.
- **W2** is killed if the rule is nearer than the mean on any. The price worked above is then not what decides.
- **W3** is killed if the rule is nearer than the held width on any, or by less than 0.1 on one of the four.
- *If W1 stands,* the most that may be said is that the rule was the better coder on these streams. It would be no
  evidence for the read, the stage or the world-of-cycles hypothesis, since the standard coder is the same machine with
  another table.

The bands are from three made-up streams of 30,000 reads a kind, whose spread was 0.06 or less but for bursts, sudden
changes, drifting sizes and long rests, where it was up to 1.4 (R1668). So W1 and W2 go by sign, and W3 by a line well
under all the made-up streams.

## What it cannot show

That anything in the world keeps places so, or that the read is what the paper says. Both coders come from the same
classical family. Six streams are few, and were chosen by me for being different, not drawn at random. The code that
counts bits is one of many.

## What I would do

**Not run it to persuade.** The sizing says the claim on trial is false, and the reason is worked and does not hang on
the streams. A loss on real data would add how much. It takes a minute or two once the data are fetched, if that is
wanted for its own sake.

**One thing it showed about the paper, since added to it** (25 Dec 2026, Tom: "Add it to the paper"). The first page's
table and §5 "Half the last step" had the mean of many steps the better for a moving thing only *where few places are kept*. At the same ratio of ½ the
two leave the same loss for a bell's moves, and the mean of ten steps does it with 3.1 bits a read where half the last
step takes 4.3, with every place there. So for a thing that moves the mean is the better by bits, whatever places there
are. Half the last step is the better for a thing that holds still, and for having one rule for both. That is what R1857
claims, and it stands. Counted as the paper counts a read's bits, given every place before it, the bell's figures are
3.1 and 3.8 (`runs/one-rule/samebits.py`). One fixed code, as here, charges half the last step more. A strict to and
fro, not among the streams here, goes the other way.

**What would persuade** is still what R1698 and R1805 say: a number written first that the usual account does not give,
or something found in the world that does the write.

## Runs

None.
