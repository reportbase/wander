# BRS: why the browse rests

24 December 2026. Tom: "record the leftover, then test why the browse rests". The code was checked free first: no
`plans/brs-plan.md`, no `runs/brs/`, no "BRS" in SPN or `docs/files.md`. Held with R1809, not ruled; nothing in the
paper rests on it.

## The question

On `browse-cycle.html`, with the stream not changing and the writes not written, the browse comes to rest at the
stream's finest grain within 1,981 to 1,991 acts of 2,000, at every K (KSW run 1). With a write taking a quarter of the
next read, it keeps moving (KSW run 4); with a write taking only its own slot, it rests again past K = 16 (KSW runs 1 to
3). Why it rests has not been asked.

## The argument, written before the script

The browse is a cycle that reads the thing again: each act reads the stream about the kept slot's middle (§5). Two held
notes bear on it (`plans/written-levels.md`):
- **correlated parts:** when successive acts are alike to within a slot, each writes the same error, the coherent case;
- **a cycle's own leftover:** read again at the write's own K about the kept middle, the leftover lies in a slot by home
  (0.60 to 1.00 of the time) and the next read cannot tell more; at a fixed K the leftover hops across home.

So the reading to test: the browse rests when its acts are alike, each act holding the same paint in its slots and
keeping the same slot, or the two slots by home in turn (the leftover hopping across home), so it writes the same
write again. Writing the write into the stream makes successive reads unlike, and the browse moves while they are. A
write that takes only its own slot takes the slot's mean and leaves the structure inside it, so the next, finer read
can be alike again; this is why it fails past K = 16.

## Measured, per run

The page's own code, headless, as in KSW: K = 8, 16, 32, 64, 128; the five streams of KSW; three writes: not written,
its own slot (`slot`), a quarter of the next read (`quarter`); 2,000 acts from the start, the stream not changing. Per
act: whether the thumb is at the floor (at rest); the slot kept, j; the correlation of the read's K held shares with the
last act's (alike). Per run:
- **rest:** acts at the floor;
- **repeat:** of the acts at rest, the share whose slot kept is the one kept one act before (period 1) or two acts
  before (period 2), each counted, and either;
- **alike:** of the acts at rest, and of the acts not at rest, the mean correlation of the read with the last read.

## Predictions

- **B1.** Not written, every K: of the acts at rest, at least 90% keep the slot kept one or two acts before.
- **B2.** Of those repeats, period 2 (the slots by home in turn) is more common than period 1, in at least 20 of the 25
  unwritten runs.
- **B3.** Not written, every K: the reads at rest are alike, mean correlation with the last read at least 0.9.
- **B4.** Quarter, K = 16 to 128: of the acts not at rest, the mean correlation with the last read is at most 0.5, and at
  most 30% of them keep the slot kept one or two acts before.
- **B5.** Over all 75 runs, rest rises with repeat: Spearman's rank correlation of acts at rest with the share of all acts
  that repeat (period 1 or 2) at least 0.8.
- **B6.** Slot, K = 32 to 128, the runs that rest (at least 1,000 acts at rest): of the acts at rest at least 80% repeat,
  as not written.

## Kills

Each prediction is killed if its number misses. If B1 or B3 is killed, the browse does not rest by repeating itself, and
the reading is wrong. If B2 alone is killed, the rest repeats but not as the leftover hopping across home. If B4 is
killed, the quarter does not free the browse by making the reads unlike. If B6 is killed, the slot write does not fail
by leaving the reads alike.

## Runs

### Run 1 (24 Dec 2026)

`node runs/brs/brs.mjs > runs/brs/run1.txt` (34 s; per-run numbers in `run1.json`; no page errors). Every prediction was
killed; three of them only narrowly.

- **B1 killed.** Not written, the acts at rest kept the slot kept one or two acts before at least 90% of the time in 11
  of 25 runs. At K = 8 every run hopped between two slots in turn (period 2 in 0.998 to 0.999 of the acts at rest,
  period 1 in none); at K = 16, three of five did, and two kept no slot of one or two acts before (0.001). From K = 32
  the repeats were mixed, period 1 and period 2 each 0.25 to 0.81, and one run at 64 none.
- **B2 killed.** Period 2 led period 1 in 11 of 25 unwritten runs: every one at K = 8, few at 64 and 128.
- **B3 killed, by one run.** The unwritten reads at rest were alike, the mean correlation with the last read 0.92 to
  0.999 in 24 of 25 runs (median 0.990), and 0.802 in the 25th (K = 64, stream 2).
- **B4 killed, by one run.** Quarter, K = 16 to 128: of the acts not at rest the reads were unlike, the mean correlation
  0.17 to 0.44, and at most 0.32 repeated, against 0.3 predicted (K = 16, stream 4).
- **B5 killed.** Spearman 0.481 over the 75 runs, against 0.8.
- **B6 killed, clearly.** The slot write at K = 32 to 128 rested in 8 runs (927 to 1,981 acts at the floor, all at 64
  and 128), with the reads unlike (median correlation 0.36) and 4% to 9% of the acts at rest repeating. It is not alike,
  and the plan's account of why it fails is wrong.

**What it shows.** "At rest", the thumb at the floor, is two things. The unwritten browse is still: its reads are alike
act after act, and at K = 8 it keeps the two slots by home in turn, the leftover hopping across home as the held note
has it. That half of the reading stands, though not as the numbers predicted beyond K = 8. The slot-written browse at K
= 64 and 128 sits at the floor with its reads unlike and its slots varied: it is held at the finest scale while it
wanders, not repeating itself. So what holds the thumb down there is not the coherent case, and the reading does not say
what it is. A count of acts at the floor does not tell a still browse from one pinned in scale; a test of rest needs
both.

**Not tested.** Why the slot-written browse is pinned in scale. A candidate, to be predicted before a run: the thumb
walks in its logarithm, each kept slot by home zooming in by what its mirror out toward the horizon zooms out (the
middles pair to 1), so whether the browse falls to the floor is which way the kept slots lean, inward or outward, and
the floor is a wall it is held at.


### Run 2: predictions (24 Dec 2026, Tom: "plan BRS run 2, which way the kept slots lean"; written and committed before the run)

**The argument.** The thumb walks in its logarithm: keeping slot j multiplies it by |mid_j|, the slot's middle in heat,
and the middles pair to 1 under the exchange (mid_i · mid_(K/2−1−i) = 1), so a slot inside the corners zooms in by
exactly what its mirror outside them zooms out. A kept slot leans inward when |mid| < 1. The floor (a millionth of a
thumb) is a wall: an inward slot kept there moves the pivot and not the thumb. So a browse is held at the floor when
its kept slots lean inward, whether it is still (run 1, unwritten) or wandering (run 1, the slot write at 64 and 128).
Why they lean inward, the candidate: the tip's second beam on each side weighs the paint inside the corner against the
paint outside it, out to the horizon, where the stream's sines average toward nothing; so a moment brighter than that
keeps the inner slots and zooms in, and a darker one zooms out. The paint about the pivot, the mean of the two slots by
home, stands in for the inner pan.

**Measured, per run** (run 1's 75: K 8 to 128, KSW's five streams, not written, own slot, quarter; 2,000 acts):
- acts at the floor, and run 1's stillness (the read's correlation with the last) kept beside it;
- **inward:** the share of all acts keeping a slot with |mid| < 1;
- **sign rule:** of the acts keeping an inward slot, the share with the paint about the pivot above zero; of those
  keeping an outward slot, the share with it below zero;
- **bright at the floor:** of the acts at the floor, the share with the paint about the pivot above zero.

**Predictions.**
- **C1.** Over the 75 runs, acts at the floor rise with inward: Spearman's rank correlation at least 0.8.
- **C2.** Every run: the sign rule holds in at least 80% of the inward acts and at least 80% of the outward acts.
- **C3.** Not written, every run: at the floor the paint about the pivot is above zero in at least 90% of the acts (it
  rests on a bright moment).
- **C4.** The slot write at K = 64 and 128, the runs with at least 1,000 acts at the floor: the paint about the pivot is
  above zero in at least 70% of the acts at the floor (pinned because it keeps finding bright paint by home that the
  slot's mark does not cover).

**Kills.** C1 killed: the lean does not set the rest. C2 killed: the lean is not set by the paint about the pivot
against the far field. C3 or C4 killed: the browse is not held at the floor by a bright moment.

### Run 2 (24 Dec 2026)

`node runs/brs/brs2.mjs > runs/brs/run2.txt` (36 s; per run `run2.json`; no page errors). Three of four held.

- **C1 held.** Over the 75 runs, acts at the floor rise with the share of kept slots leaning inward: Spearman 0.980.
  Unwritten, inward 0.997 to 1.000; the slot write pinned at 64 and 128, 0.67 to 0.997; the quarter where it moves, 0.47
  to 0.64.
- **C2 killed, by its second half.** Inward acts came with the paint about the pivot above zero 0.745 to 1.000 of the
  time (0.86 and up from K = 16, every unwritten run 0.998 and up). Outward acts did not come with it below zero: in the
  written runs 0.000 to 0.308 of them, the quarter at K = 8 nearly none (0.000 to 0.004). The browse zooms out while the
  paint by home is still bright.
- **C3 held.** Not written, the paint about the pivot is above zero at the floor in every act of every run (1.000).
- **C4 held.** The slot write pinned at 64 and 128 (8 runs, 927 to 1,981 acts at the floor): above zero at the floor
  0.996 to 1.000.

**What it shows.** Why the browse rests: it keeps the slots inside the corners, and the floor holds a browse whose kept
slots lean that way (C1). It keeps them where the paint by home is bright, and every browse held at the floor, the still
one and the one that wanders, is held there on bright paint (C3, C4). The still browse never leaves because nothing
changes: once on a bright moment the inner pans stay the heavier. What frees a written browse is not the paint by home
going dark (C2's second half): it stays bright, and the outer pan outweighs it. So the argument's far field, the sines
averaging toward nothing out to the horizon, was wrong short of the horizon: the outer slots hold the stream at larger
scales, which has paint of its own, and only the last slot, out to the horizon, holds nothing. The write dims the pans
by home without darkening them, and a dimmed near pan loses to the far one.

**Not tested.** How much a write dims the pans by home against the far pan, by K and by the share it takes, and whether
that is what sets the quarter as best (KSW run 4). To be predicted before a run.


### Run 3: predictions (24 Dec 2026, Tom: "plan BRS run 3, how much a write dims the pans"; written and committed before the run)

**The argument.** Run 2: a written browse zooms out with the paint by home still bright; the write dims the pans inside
the corners and the outer pans outweigh them. The tip's second beam on each side weighs the slots inside the corner
(the inner pan) against those outside it (the outer pan). A mark of share f of the next read covers its slopes from
−tan(πf/2) to tan(πf/2) about the next pivot (KSW run 4's mark), so up to f = 1/2 it lies inside the corners and dims
the inner pans; only past them would it reach the outer. So a write frees the next act by dimming the inner pans until
the outer win: it flips the next kept slot from inward to outward. A wider mark dims more, so flips should rise with
f through 1/2. Yet KSW run 4 found 1/4 better than 1/2 at every K. The argument does not say why; the guess to test:
the half's flips do not stay out, the browse coming back to the floor sooner after each.

**Measured** (KSW run 4's set: K 8 to 128, shares f = 1/64, 1/32, 1/16, 1/8, 1/4, 1/2, KSW's five streams, 2,000 acts,
the mark about the next pivot). Each act, the next read is taken twice, with the last write's mark and without it:
- **flip:** the share of acts whose next kept slot is inward without the mark and outward with it;
- **dim:** the mark's take from the inner pans and from the outer pans of the next read (both sides summed), and the
  outer's take against the inner's;
- **excursion:** the mean length, in acts, of a stay above the floor that begins on leaving it;
- acts at the floor, as in KSW run 4.

**Predictions.**
- **D1.** At every K, flip rises with f from 1/64 to 1/2 (the median over the five streams, each share above the last).
- **D2.** Over the 150 runs, acts at the floor fall as flip rises: Spearman's rank correlation at most −0.7.
- **D3.** At every K from 16 to 128, the median excursion is shorter at f = 1/2 than at f = 1/4.
- **D4.** At every share up to 1/2, the outer pans' take is at most a fifth of the inner pans' (mean over acts, every
  run).

**Kills.** D1 killed: a wider mark does not flip more. D2 killed: flips do not set the rest. D3 killed: the half's
loss is not that its excursions are short. D4 killed: a mark inside the corners dims the outer pans too (through the
reads' own spans, which run out toward the horizon).

### Run 3 (24 Dec 2026)

`node runs/brs/brs3.mjs > runs/brs/run3.txt` (92 s; per run `run3.json`; no page errors). The acts at the floor
reproduce KSW run 4 to the act (K = 16, f = 1/4: 520, 477, 753, 469, 282). Three of four held.

- **D1 killed, at K = 8 and 16.** Flips rose with the share from K = 32 up (at 128: 0.115, 0.210, 0.260, 0.303, 0.356,
  0.511). At K = 8 the half flipped less than the quarter (0.181 against 0.283), and at 16 the quarter a hair less than
  an eighth (0.296 against 0.303).
- **D2 held.** Acts at the floor fall as flips rise: Spearman −0.927 over 150 runs.
- **D3 held.** From K = 16 the half's excursions above the floor are shorter than the quarter's: 5.7 against 7.9 acts at
  16, 8.4 against 31.6 at 32, 17.9 against 67.5 at 64, 11.9 against 34.4 at 128. At 32 to 128 the half leaves the floor
  more often (95 to 164 excursions against 21 to 54) and comes back sooner.
- **D4 held, by construction.** The mark took nothing from the outer pans in any run (0.000): up to f = 1/2 it lies
  inside the corners, and the outer slots begin at them. So it was no test.

**What it shows.** A write frees the browse by flipping the next act: it dims the inner pans of the next read, never the
outer, until the outer outweigh them and the kept slot leans outward (D2, D4). How much it dims is not how wide it is: a
mark takes its span's mean, and a wider span's mean is smaller, the stream's bright and dark parts cancelling in it, so
at K = 8 the half takes 0.33 from the inner pans against the quarter's 1.59, and flips less (D1's kill). And the quarter
is best not because it flips most (from K = 32 the half flips more) but because its flips stay out: a browse freed by a
quarter stays above the floor four times as long (D3). Why the half's excursions are short is not tested.

**The answer so far, runs 1 to 3.** The browse rests because it keeps the slots inside the corners on bright paint by
home, and the floor holds it (run 2). Unwritten it is still, its reads alike, at K = 8 the two slots by home in turn
(run 1). A write frees it by dimming the next read's inner pans until the outer win (run 3), by the mean of the span it
takes, and the quarter is best because its excursions last. Nothing here is the stage's: the far pans' paint, the mark's
mean and the excursions are the stream's and the play's (R1699), and the browse is not a search (§5).


### Run 4: predictions (24 Dec 2026, Tom: "plan BRS run 4, why the half's excursions are short"; written and committed before the run)

**The argument.** An excursion begins when a write flips the next act and the browse keeps a slot outside the corners,
multiplying the thumb by its middle, |mid| > 1. Which outer slot it keeps sets how far up it goes: just past the corner
the thumb grows by little, near the horizon by much. The half's mark covers the next read out to its corners, so what
is left bright by home lies just across them; the deeper beams then keep a slot just past the corner, the step out is
small, and a browse a small step above the floor is back on bright paint soon. The quarter's mark leaves the band from
√2 − 1 thumbs out to the corners bright; a flip under it happens only when the outer pans outweigh that band too, and
the slot kept can lie further out. So: the half's excursions are short because they are shallow.

**Measured** (run 3's set: K 8 to 128, the six shares, KSW's five streams, 2,000 acts). Per excursion, an act leaving
the floor until the act back at it:
- **first step:** the slot kept on leaving, counted outward from the corner (1 the first slot past it), and the
  thumb's growth on that act, log₁₀ |mid|;
- **height:** the highest the thumb reaches above the floor, in decades;
- **length:** acts above the floor, as in run 3.

**Predictions.**
- **E1.** At every K from 16 to 128, the median first step is smaller at f = 1/2 than at f = 1/4 (log₁₀ |mid|, the median
  over all of a share's excursions in the five streams).
- **E2.** At every K from 16 to 128, the median height is lower at f = 1/2 than at f = 1/4.
- **E3.** At every K from 16 to 128, at f = 1/2, at least half of the excursions leave by the first slot past the corner;
  at f = 1/4, fewer than a third.
- **E4.** At every K from 16 to 128, over the excursions of all six shares, length rises with height: Spearman's rank
  correlation at least 0.6.

**Kills.** E1 or E3 killed: the half does not leave by a smaller step. E2 killed: its excursions are not shallower. E4
killed: how long an excursion lasts is not how high it goes.

### Run 4 (24 Dec 2026)

`node runs/brs/brs4.mjs > runs/brs/run4.txt` (54 s; per excursion `run4.json`; no page errors; the floor counts run 3's
to the act). Excursions are pooled over the five streams, so the mean lengths here are not run 3's medians of per-stream
means. One of four held, and the argument is wrong.

- **E1 killed.** The half leaves the floor by a larger step, not a smaller: median log₁₀ |mid| 0.446, 0.481, 0.463 at K
  = 32, 64, 128 against the quarter's 0.325, 0.298, 0.312 (at 16 both 0.272).
- **E2 killed.** The half's excursions go as high or higher: median height 0.358, 0.829, 0.846, 0.955 decades at K = 16
  to 128 against 0.272, 0.829, 0.779, 0.835.
- **E3 killed.** At K = 16 to 128 the half leaves by the first slot past the corner 0.10 to 0.22 of the time, the
  quarter 0.10 to 0.35; the half's median first slot lies further out (5, 10, 19 at 32, 64, 128 against 4, 7, 14). Only
  at K = 8, where the first slot past the corner is the only one short of the horizon's, do both leave by it (0.98,
  1.00).
- **E4 held.** Length rises with height: Spearman 0.984, 0.816, 0.814, 0.788, 0.837 at K = 8 to 128.

**Seen after, not predicted.** Most excursions of either share are short, a median of 1 to 4 acts at every K. What the
quarter has is a tail of long ones: from K = 16 to 128 its excursions longer than 20 acts hold 0.57, 0.81, 0.79, 0.66 of
its time above the floor against the half's 0.41, 0.53, 0.68, 0.57, and its longest run 255, 491, 797, 616 acts against
54, 106, 735, 386. The half leaves more often (649 to 978 excursions against 312 to 916) and further, and comes back.

**What it shows.** The half's excursions are not short because they are shallow: they leave by a larger step and reach
as high. Their difference from the quarter's is in the tail, the rare excursion that goes on for hundreds of acts, which
the quarter has more of. Why is not tested. A candidate, to be predicted before a run: a long excursion needs each next
read to find the outer pans heavier, and the half, darkening every read out to its corners, also darkens the paint that
a browse coming down would land on, so it falls back to bright paint by home less, but it also leaves less of the far
bright paint that would carry it further out.

