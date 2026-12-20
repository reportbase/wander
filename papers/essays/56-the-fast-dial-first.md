# The fast dial first: what the handover's route taught

*The fifty-sixth of a series of essays on what can be known from where one stands. Draft, 19 December 2026 (Tom: "yes",
to "Shall I write the essay on what SFT and HND taught?"). It tells what two tests found, HND in one run and SFT in one
run (`plans/hnd-plan.md`, `plans/sft-plan.md`; the runs file §82 and §83): the second of the two ways reads are
synthesized into a write, the paint moved, put through measured plays. It can be read alone, though essays 53 (the
draught) and 55 (the two piles) are behind it. It is written in R1695's and R1697's terms: the Cauchy is the stage,
what a measured play lays on it is paint, and a direction is held as a slope, an angle only where a writer set one. The
physics is quantum phase estimation and is named where it comes from. So is the remark about the wings.*

## A meter with dials

A water meter has a row of dials. Each is geared to the next, so that one turns twice while its neighbour turns once.
The slowest dial goes round once for the whole of what the meter can count. The fastest goes round once for the
smallest amount it tells apart.

Suppose each dial can be asked one question, once: is the pointer nearer the top or the bottom? And suppose the answer
is not sure. With the pointer straight up the answer is "top", always. Straight down, "bottom", always. Anywhere
between, the answer is drawn by chance, more often "top" the nearer the pointer is to the top.

Which dial should be asked first?

The fastest. If the amount is a whole number of the smallest steps, the fastest dial points straight up or straight
down, and its answer is sure: it is the last digit. The next dial then points a quarter of the way round, or not, by
that digit. Turn its face back by a quarter if the digit was 1, and its pointer too stands straight up or straight
down. Ask it. Then the next, its face turned back by the two digits now known. Every answer is sure, and the digits
come last first.

Asked in the other order, slowest first, almost no dial points squarely and almost every answer is a coin with a lean.

HND and SFT are that meter. A dial is a turn stretched: a photon sent through an unknown turn some number of times. The
question is a read at two slots. Turning the face back is the pivot moved. The meter is too simple in two places, and
both are marked below.

## Two ways to a write

*Reads and Writes* names two ways reads are synthesized into a write (§4, R1664, R1665). In one the pivot is moved
between reads. In the other the paint is moved: the kept slot is laid over the whole sweep again, the handover, and
read again. §5 shows in exact arithmetic that the two keep the same slot.

QND measured the first way alone. A cavity's photon number was written by 110 reads at four pivots, and each read held
0.176 of a bit. The paper QND read names the other way in passing: a turn halved from read to read, "each atom
providing a bit".

Higgins, Berry, Bartlett, Wiseman and Pryde (2007) took that way. A photon, a pair on two ways, is sent p times through
an unknown turn and read. Then p is halved, and halved again, down to 1, with a feedback set by what the earlier reads
gave. With one read at each p it is Kitaev's algorithm (1995). HND asked what a read holds on this route, what the
pivot adds, and what the write costs.

## One dial, one question

The read has two slots. Let a be the half-slope of the turn the photon carries, counted from the pivot. The first slot
is kept in

  1/(1 + a²)

of the reads, and the second in a²/(1 + a²). That is the heat at the half-slope. At a = 0, home, the first slot is
sure. At the horizon the second is. At a = 1 it is a coin.

Sending the photon through twice doubles the turn. On half-slopes that is a ↦ a ⊕ a, with s ⊕ t = (s + t)/(1 − st): the
handover of §5, on the focused slot. A feedback f moves the pivot: a ↦ a ⊖ f. So both of §4's ways stand in one scheme,
each with its own part. The paint moved stretches the turn. The pivot moved chooses where the stretched turn is read
from.

There is no angle in this. The experiment sets its plates in degrees, a writer's angle, turned to a slope once.

Here is the first place the meter is too simple. A meter's pointer can be read as finely as one likes. This read is one
question, answered by chance in proportion to the heat, and the photon is spent in the asking. A second question needs
a second photon and the turn stretched afresh.

## The fast dial first

Let the write have L slots, even in the writer's turn, and let the paint stand exactly on an edge between two of them:
slot m of L. The most stretched read, p = L/2, is at home when m is even and at the horizon when m is odd. It is sure,
and it holds m's last digit. Move the pivot by that digit, halve p, and the next read is again at home or at the
horizon.

HND checked this in whole numbers for every edge of every L from 2 to 1024: 18,434 reads, every one at home or at the
horizon, every m recovered, the digits last first. K + 1 reads hold K + 1 bits.

Without the pivot moved the same reads hold less, in any order: 1.5 bits of 2 at four slots, 1.95 of 3, 2.39 of 4, 3.28
of 6. First digit first, with the best pivot chosen at each read from 2L, holds the same four numbers. Only last digit
first puts every read where a share is sure.

This is a difference from §5 worth setting down. There a slope is read by its sign, and a sign is sure everywhere. So
§5's digits come first digit first and no pivot need move. A share is sure only at home and at the horizon. Reading by
shares, the order turns round, and the pivot moved is what makes each read a bit.

The name for this order is older than HND's plan gave it. Reading the digits last first, each read's pivot set by the
digits kept, is the semiclassical Fourier transform of Griffiths and Niu (1996). HND cited Kitaev for it. SFT's plan
gives the nearer name.

## Between two marks

The paint is rarely on an edge. Let it stand a leftover half-slope u from one. Then no dial points squarely. The first
read is at u doubled K times, the next at u doubled K − 1 times, and so on down to u itself. The chance that this
edge's slot is the one kept is the product of the heats along that orbit:

  Π 1/(1 + u_j²),  u_0 = u,  u_(j+1) = u_j ⊕ u_j.

It has a closed form, U²(1 + u²)/(L²u²(1 + U²)) with U the orbit's last. HND found the two equal as fractions in 3,200
cases of 3,200, and the chances over all L slots sum to 1. In the writer's chart this is Fejér's kernel (1904), and
nothing about it is new. What the series has is the way of saying it: the chance of a slot is the heat, multiplied
along the handover.

Over paint laid evenly in the turn, the nearest edge's slot is kept in 0.7737 of the records. The record of K + 1 reads
holds K + 1 − 1.22 bits about the slot: a bit a read, less a fixed 1.22. At 1,024 slots that is 0.88 of a bit a read,
where QND's reads held 0.176.

## The middle and the mean

How far off is the slot kept? HND worked the leftover half-slope's whole spread, and it parts in two.

Its median falls as 1/L: 0.27 of a slot's width at every L past the smallest. Double the slots and the middle of the
misses halves. That is the best scaling there is, and one read a digit has it from the first.

Its mean does not follow. The mean of |u| falls only as (ln L)/L. The mean of u² does not fall at all: it is 1,
exactly, at every L from 2 to 1024, by whole-number division. The tail is an inverse square, and at large L the chance
of a leftover past the corner is 1/(πL).

The double vantage's measure of a phase estimate is Holevo's variance (1984), which caps the slope: it is the mean of
u²/(1 + u²), near enough. That mean is exactly 1/(2L). With N = L − 1 the number of passes, the sharpness is N/(N + 1)
and the variance (2N + 1)/N², the paper's 2/N + 1/N². As a pair it is (N, √(2N + 1)) on the hypotenuse N + 1, the
deviation a leftover slope. It falls as 1/N, no faster than N single reads would give.

So one read a digit has the limit's median and not its mean. Simulated at 511 passes, the median leftover is 0.54π/N
while the deviation is 10.1π/N, and all but 0.4% of the capped squared slope lies beyond the 90% point. A few records
in a hundred carry the whole of the error.

The experiment's answer is to ask each dial several times. With six reads at each p the deviation settles at 1.56π/N.
The median, though, rises to 1.01π/N, nearly twice the single read's. The repeats buy the mean and cost the median.

The split is not mine. Higgins and his co-authors say it themselves: with one read a stage a confidence interval
narrows as 2^(−K) while the standard deviation does not, because of the estimate's "broad wings". I had read that
before the plan. What HND adds is the arithmetic of it in slopes, with the mean square that stays at 1 and the capped
mean at 1/(2L), both exact. I did not search for those two stated elsewhere.

## Sixteen points

The paper's Fig. 4 holds its measured deviations, and its file writes every mark as coordinates. HND took them from the
file, each against a band made beforehand from simulated whole samples of 1,000 estimates, running from full contrast
to the lowest contrast the paper states. Nothing was fitted.

Sixteen points are drawn, and all sixteen lie in their bands, and in the sharper bands that end at the paper's typical
contrasts. Six reads a digit give 0.93 to 1.84 times π/N from 6 passes to 378. The last point is 1/√4,266, against the
paper's stated 4,333 single reads for the same precision. On logarithms the three series fall with slopes −0.845 (six
reads a digit), −0.535 (single reads) and −0.422 (one read a digit), each in its band.

Nothing was killed. The plan had counted eighteen points; the figure's axis begins past two of them, and they were not
testable.

What the figure cannot give is the half of HND that mattered most. It draws deviations. The median, the 90% point and
the kept slot's share are not in it. That half stayed arithmetic.

## Looking for the spread

So the next test was to be the median, measured. I told Tom the first step was to find a paper that draws the spread of
repeated estimates made with one read a digit, and that if none did I would say so and not run it.

None did. Six papers were read as text. Higgins and others (2009) draw deviations scaled by √N again. Danilin and
others (2018) draw single runs. Bonato and others (2016) average 101 repetitions, at five and seven reads a sensing
time, where the wings are already gone. Córcoles and others (2021) give a mean error over 600 phases from a weighted
pair of bitstrings. Three more could not be found to read.

So the median, the 90% point and the 1/π tail are unmeasured, here and in everything found. SFT's plan says so in its
second paragraph, before any prediction.

What was found is narrower.

## Four slots and a third

Martín-López, Laing, Lawson, Alvarez, Zhou and O'Brien (2012) factor 21. The quantum part finds the order of 4 modulo
21, which is 3, to two bits, with one control photon used twice and the pivot moved by the first digit kept: Griffiths
and Niu's transform, by its name.

In the series' terms the paint stands at none, a third or two thirds of a turn, the three mixed evenly, and the slots
are four, their edges at quarters. A third of a turn is a third of a slot's width past an edge. It is the smallest case
in which the product of the heats is not trivial.

There the leftover half-slopes from the four edges are √3, 2 − √3, −1/√3 and −(2 + √3). Each orbit ends at √3. The four
slots are kept in

  1/16,  3/8 + (3/16)√3,  3/16,  3/8 − (3/16)√3,

which is 0.0625, 0.6998, 0.1875, 0.0502. The nearest slot is kept in seven records of ten. SFT has these exactly, in
the rationals with √3 adjoined, from the orbit, from the closed form and from each other.

Mixed over the three paints the outputs 00, 01, 10, 11 are 3/8, 1/4, 1/8, 1/4. That is the paper's own ideal, and the
compiled circuit's amplitudes, worked in the Gaussian rationals, give the same. The first digit alone is 0 in exactly
half the records.

Measured, from the paper's Fig. 3 taken as coordinates: 0.386, 0.243, 0.124, 0.247, and the first digit 0 in 0.510.
Every one is within 0.011 of its share.

That is less than it sounds. The figure's own error bars say about 121 counts. Bands simulated at that size are a tenth
wide. The four shares are where the product of the heats puts them, to within a tenth and no closer.

## The face turned wrong on purpose

The sharper half of SFT is what the experimenters did next. With the first digit 0, they set the second read's pivot at
sixteen places round the turn, one right and fifteen wrong.

Let the pivot be off by a half-slope f. SFT worked the circuit for 200 rational f, and the read parts in two.

On half the records the pair arrives whole, as it would from a paint on an edge. There the two slots are kept in 1/(1 +
f²) and f²/(1 + f²): the heat, at full contrast. The slot is kept surely at the right pivot, in half the records at f =
1, and never at the horizon.

On the other half the pair does not arrive whole. The work register has taken its turn's direction with it. There each
slot is kept in a half, whatever the pivot.

This is the second place the meter is too simple. A meter's dial always has a pointer. Here, on half the records, the
dial that is asked has none, and turning its face changes nothing.

Measured over the sixteen settings, at about 400 counts each, the whole-pair share follows the heat's shape with a
root-mean-square of 0.025 where counting alone allows 0.050. Its contrast is 0.986. The other share holds at a half:
the part of it that follows the pivot is 0.007, where counting allows 0.041.

So the read against the pivot is the heat, from home to the horizon, on a measured play. QND moved a pivot among four
places; this is sixteen, right round.

A second paper stands beside it and was not judged. Monz and others (2016) factor 15 to three digits with trapped ions.
Its orders are 2 and 4, so its paints are on edges of eight slots, where the arithmetic has every read at home or the
horizon. From its figure, 0.90 to 0.97 of the records are on the slots the orbit allows, and the overlaps worked from
the bars meet the five the paper states to the third place.

## What went wrong

Nothing was killed in either test. Four things went wrong all the same, and they are mine.

A prediction tested nothing. SFT's plan said the two outcomes of the whole-pair read would be complements, with a band
for how far they might differ. In the figure the second panel is the first taken from a half, setting by setting, to
the fourth place. The figure was drawn that way. The complement held because it was the figure's construction.

The plan assumed the wrong spacing. It took the sixteen settings to be a sixteenth of a turn apart. On the figure's
axis they are a fourteenth apart. The plan's bands had been simulated at sixteenths; bands made again at fourteenths
changed no verdict.

And the points do not quite agree with their own axis. The first and the sixteenth points are equal, 0.3827 and 0.3827,
as they would be a whole turn apart. Fitted at a fifteenth of a turn the root-mean-square falls to 0.013, half what it
is at a fourteenth. At a fifteenth, the curve's zero would stand half a setting from the pivot called correct, just
past the plan's limit. The plan said to take the settings from the figure's axis, so by its own rule the prediction
holds. The figure does not settle which spacing the experiment used, and the paper's text does not say.

A stated number did not come back. The paper gives 91.6% for the eight settings from home to the horizon, by a measure
it defines. From the figure, by that measure, they are 97.7%. No way I tried gives 91.6. The plan had taken the stated
number as a warning that the panels held more than counting noise, and they do not.

HND's one fault of this kind is above: eighteen points counted where sixteen are drawn.

## What it taught

Reading by shares turns the order round. A sign is sure everywhere; a share is sure only at home and at the horizon. So
the digits are read last first, and the pivot moved is what brings each stretched read to where it is sure. On an edge,
K + 1 reads hold K + 1 bits. Without the pivot they hold 1.5 of 2.

The two ways are not rivals. In §5 they are two routes to one slot. In a measured scheme they are two parts of one
route: the paint moved stretches the turn, the pivot moved places the read.

Off an edge the chance of a slot is the heat multiplied along the handover's orbit. This is the lesson I would keep. It
is Fejér's kernel, a century old, and in slopes it is one line.

One read a digit has the limit's median and not its mean. The middle of the misses halves with every digit. The mean
square stays at 1. Asking each dial six times buys the mean and nearly doubles the median. Which of the two a scheme
should be judged by is the writer's choice, and the measured literature has made it: it draws deviations.

The read against the pivot is the heat, where there is a pair to read. Where the pair does not arrive whole the read is
the corner's half, and no pivot helps.

What it did not teach. The median itself: no measured spread was found, and four slots have no tail. Anything about the
stage: the slots in both tests are even in the writer's turn, which is the play's layout, and a count that falls on
them says how the play paints (R1695). And nothing here is new physics. Kitaev's algorithm, the phase estimation of
Cleve, Ekert, Macchiavello and Mosca, the semiclassical Fourier transform, the iterative order finding of Parker and
Plenio and of Mosca and Ekert, Fejér's kernel, Holevo's variance, Berry and Wiseman's limit, the remark on the wings:
each is someone's. Both tests are reproductions (R1598).

Owed, and said here so it is not lost. A measured spread of repeated estimates with one read a digit, if one exists:
three papers by title were not found to read. The settings' spacing in Martín-López's figure, which the authors could
say. The 91.6%. A search for the mean square that stays at 1 in the literature on Fejér's kernel, before it is called
anything. And a sharper test of the kept slot than 121 counts allow.

---

*Sources.* `plans/hnd-plan.md` and `plans/sft-plan.md` (the predictions, the bands and each run's record with its
faults); `runs/hnd/` and `runs/sft/`; `papers/reads-and-writes-runs.md` §82 and §83; *Reads and Writes* §4, §5 and §15,
"The handover's route, measured" and "The kept slot off an edge, measured"; the rulings R1598, R1650, R1664, R1665,
R1668, R1695 and R1697 in `papers/serial-parallel-nowhere.md`; essays 53 (the draught) and 55 (the two piles).
Classical: Fejér 1904; Holevo 1984; Kitaev 1995; Griffiths and Niu 1996; Cleve, Ekert, Macchiavello and Mosca 1998;
Mosca and Ekert 1999; Berry and Wiseman 2000; Parker and Plenio 2000. The measurements: Higgins, Berry, Bartlett,
Wiseman and Pryde 2007 (arXiv 0709.2996); Martín-López, Laing, Lawson, Alvarez, Zhou and O'Brien 2012 (arXiv
1111.4147); Monz, Nigg, Martinez, Brandl, Schindler, Rines, Wang, Chuang and Blatt 2016 (arXiv 1507.08852). Read and
not used: Higgins and others 2009 (arXiv 0809.3308); Bonato and others 2016 (arXiv 1508.03983); Danilin and others 2018
(arXiv 1801.02230); Córcoles and others 2021 (arXiv 2102.01682). Demos: `read-write.html` (the read–write cycle,
running), `byte-synthesis.html` (a byte from eight reads).

*Note, 20 December 2026 (R1698; Tom: "proceed with your recommendation", then "yes" to bringing the essays in line): a stock-take sorted every run on the cycle by what could show the hypothesis false (`../../plans/stock-take-3-dec-2026.md`). What HND and SFT found is the semiclassical Fourier transform and Shor's order finding on measured plays, reproductions. None of it could have failed because the hypothesis was wrong. The read–write cycle stands as a complete π-free reformulation, adequate wherever it has been taken, that as stated predicts nothing of its own: its tick and K are free numbers, and its weight is a premise. Where this essay says a run asked something of the hypothesis, read it as asking whether the reformulation reaches the known answer. Runs on it wait for a claim that commits to a number the classical account does not give: the tick tied to something the cycle names, or a thing's K named before its data.*
