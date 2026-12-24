# QND: one write by many reads, on a measured play

*Plan, predictions and kills written 19 December 2026, before the run's scripts and before any number of the paper
below was read (Claude; Tom: "explore the read write hypothesis", then "other sessions are working on the hypothesis.
avail yourself of their recent work", then "yes, write the QND plan and run it"). The code was checked free first (no
`plans/qnd-plan.md`, no `runs/qnd/`, no QND in SPN). Nothing above the "Runs" line is edited after a run. It is a
test under R1696: it puts a measured stream of reads through the cycle's two routes to one write and measures what is
kept, what a read holds and what is paid.*

*Declared beforehand, so the predictions are read fairly.*
- The paper is Guerlin, Bernu, Deléglise, Sayrin, Gleyzes, Kuhr, Brune, Raimond and Haroche (2007), "Progressive
  field-state collapse and quantum non-demolition photon counting", *Nature* 448, 889, arXiv 0707.3880. Its e-print
  was downloaded (a PDF of 7 pages, 483,375 bytes). Its title and authors were read, and the list of its embedded
  pictures (four bitmaps at 150 dpi). Nothing else of it was read: no text, no caption, no picture.
- From memory of the paper, not checked: a few photons are held in a superconducting cavity; atoms cross it one at
  a time; each photon turns an atom's pair by an eighth of a turn, so the numbers 0 to 7 stand as eight even
  directions; each atom is detected in one of two states after a pulse whose phase takes four values; about 110
  atoms are detected in about 26 ms; the cavity keeps a photon about 0.13 s; the field starts coherent with a mean
  near 3.8; the photon number found over some 2,000 sequences follows Poisson's law with a mean near 3.46; later
  the number falls in steps of one. The two means and the two times were set beside each other in the head: 3.82
  to 3.46 is a decay of 13 ms at 0.13 s, half of 26 ms. So M1's mean is not blind.
- Arithmetic done by machine in the session that proposed the plan (scratch, not recorded as a run): X4's three
  values (0.4496, 0.2553, 0.0933 bits) and the reads' overlaps for slots one to four apart (0.9239, 0.7711, 0.5946, 0
  at full contrast); one simulation of 20,000 sequences of 120 reads at contrast 0.8 on Poisson paint of mean 3.5
  with no writes by the stream (the kept slots within 0.006 of the paint; 97.9% of records above 0.9).
- `runs/qnd/bands.py` was written and run before this plan, at the remembered numbers (R1668: bands are sized from
  simulated whole samples before the data are read). It simulates the model below and reads no measured value. Its
  outputs at contrasts 1, 0.8, 0.7 and 0.6 were seen and are quoted under "Bands". Its first execution at contrast 1
  took a logarithm of nothing and is void; a clip was added.

## The question

The central hypothesis (*Reads and Writes* §15, R1320) says what happens in the world is reads and writes in turn.
Three tests so far: TCK (a write that adds, on a tick), ZNO (a write that keeps, on a tick; no tick found), DCH (a
write lands at a meeting, in a share 1 − h). DCH measured half of a write: what a pair loses at each meeting. It
never measured which slot was kept.

Other sessions have since said what a whole write is (*Reads and Writes* §5, 19 December):
- **One write, two routes** (HOV, UNQ). A write of K slots can be held whole, or read at K = 2 several times, a
  bit a read, the reads handed over. The routes keep the same slot for every paint.
- **The cycle closed, with no ledger** (`browse-cycle.html`). The write is written into the stream. The next read
  holds a stream that carries it. There is no record apart from the stream.
- **Reads are synthesized into a write, from moved pivots** (R1664, R1665; BYS).

A measured play does this. A field of a few photons stands in one of K = 8 slots. Atoms cross it one at a time. Each
atom is a third party of DCH's kind: it leaves at a slope set by the slot, and it is then read at K = 2 at a pivot.
One atom holds less than a bit. Many are synthesized into one slot of eight. QND asks four things of the hypothesis
there.

1. **Do the two routes keep one slot on a measured play?** Route A is the field read whole, once: slot n with the
   paint's weight (Born's). Route B is the sequence of K = 2 reads. The sequences should keep each slot as often as
   the paint weights it.
2. **What does a read hold, and what does a write cost?** Each read is a partial write. The cost of a write of
   eight slots in reads follows from the overlaps, as DCH's products.
3. **Is the pivot moved?** A K = 2 read holds the size of a slope from its pivot and not its side. One pivot cannot
   tell a slot from its mirror image. The play must move the pivot (R1665).
4. **Is the write in the stream?** Read again, the stream gives the same slot, until the stream itself writes (a
   photon lost).

Everything here is the theory of repeated measurement (Brune, Haroche, Lefevre, Raimond and Zagury 1990; Bauer and
Bernard 2011, of this experiment; Fuchs and Caves 1994 for the overlaps; Chernoff 1952 for the rate). The run is a
reproduction (R1598). The series' own part is the reading: the experiment as route B of one write, the pivot's side
as what a read lacks, and DCH's loss beside the record's gain.

## Letters and the model

- **Slots.** n = 0 to K − 1, K = 8. The stream is the photon number; its slot is the number folded on K (n and
  n + K turn the atom alike).
- **A read.** An atom's pair leaves the field turned by the slot. Seen from a pivot, slot n stands at a half-slope
  a (the pair's amplitude ratio, R1626). The K = 2 read gives its first outcome with chance 1/(1 + a²), the heat at
  that slope (R1558), at full contrast. With contrast c under 1 the chance is p₀ + c·(1/(1 + a²) − ½), p₀ and c
  the paper's stated values (p₀ = ½ if it states none).
- **In the writer's chart** (angles, V = H declared, marked as the writer's): slot n stands at the turn nΦ₀, Φ₀
  the turn a photon gives; pivot j at the turn φ_j; a = tan(½(nΦ₀ − φ_j)); the chance is p₀ + ½c·cos(nΦ₀ − φ_j).
- **Pivots.** The paper's, cycled in the paper's order. From memory: four, an eighth of a turn apart.
- **Paint.** The weights w_n of the slots at the start: Poisson's at the paper's stated mean n̄₀, folded on K.
- **The stream's own writes.** A photon is lost at the rate n(1 + n_th)/T_c and gained at (n + 1)·n_th/T_c, T_c the
  cavity's time and n_th the thermal number, both the paper's (n_th = 0 if it states none). The R reads are spread
  evenly over the sequence's time T_seq.
- **The record.** The product of the reads' likelihoods for each slot, from a flat start. The kept slot is the one
  the record ranks first after R reads.
- **Overlap of two records.** For two slots with chances p and q at one read: √(pq) + √((1 − p)(1 − q)). Over a
  cycle of pivots the overlap a read is the geometric mean; call the neighbours' value ρ.
- h is a unit relation here (an overlap), as in DCH.

## Worked out before the run

- **X1, a read holds a slope's size and not its side.** At full contrast, two slots at half-slopes a and b from
  the pivot give records of overlap (1 + |a||b|)/√((1 + a²)(1 + b²)). That is 1/√(1 + t²) with
  t = (|a| − |b|)/(1 + |a||b|): the h of the two slopes' sizes, subtracted by tangent addition. So:
  - two slots on one side of the pivot are told apart at their own overlap h, the atom's two states' (DCH's h for
    the field's pair);
  - a slot and its mirror image in the pivot (b = −a) are not told apart at all;
  - no read tells two slots apart at less than their own h (Fuchs and Caves 1994).
- **X2, eight slots.** With one pivot the eight slots are five classes (slot 0, slot 4 and three mirrored pairs), so
  the record holds at most log₂ 5 = 2.32 bits however many reads. With the four remembered pivots every two slots
  are told apart; neighbours at their own h at every pivot, which in the writer's chart is cos(π/8) = 0.92388. The
  overlaps a read for slots one to four apart are 0.9239, 0.7711, 0.5946 and 0 (seen in scratch).
- **X3, two routes, one weight.** With no writes by the stream, the record's share for slot n, averaged over every
  record with its chance, is w_n at every R, for any paint, contrast and pivots. And the share of sequences that
  keep slot n tends to w_n when every two slots are told apart.
- **X4, the bits a read holds.** On flat paint, averaged over the pivot cycle, one read holds 0.4496, 0.2553 and
  0.0933 bits at c = 1, 0.8 and 0.5 (seen in scratch). As c falls, bits/c² tends to 1/(4 ln 2) = 0.36067: the level
  start, as DCH's. Bits do not add: a cycle of four reads holds less than four times one read's. A write of eight
  slots on flat paint is 3 bits, so it takes at least 6.7, 11.8 and 32.2 reads.
- **X5, the cost of a write.** The chance that the kept slot is not the stream's falls, late, by ρ a read: the
  neighbours' overlap, DCH's product. ρ = 0.9239 at c = 1.

## Predictions and kills

The exact part, `runs/qnd/qnd.py`, in 40 digits or exact enumeration:

- **X1.** The overlap formula holds for 200 pairs of slopes of each kind (same side, opposite sides, mirrored).
  *Kill:* any off by more than 10⁻³⁰; any read's overlap below the pair's own h by more than 10⁻³⁰.
- **X2.** One pivot: exactly five classes, mirrored pairs at overlap 1 to 10⁻³⁰, and the record's bits on flat paint
  under log₂ 5 at R = 4, 16 and 64. Four pivots: all 28 pairs at overlap under 1; neighbours at 0.92388 at each of
  the four pivots. *Kill:* any of these fails.
- **X3.** By enumeration of every record at R = 1 to 12, on three paints (flat; Poisson of mean 3.8 folded;
  weights in proportion 1 to 8), at c = 1, 0.8 and 0.5: the averaged share is w_n to 10⁻³⁰. By simulation, 10⁵
  sequences of 200 reads at c = 0.8 on the Poisson paint: each slot's kept share within 4 binomial standard errors
  of w_n. *Kill:* either fails.
- **X4.** The three values to 4 decimals; bits/c² within 0.1% of 0.36067 at c = 1/64; one cycle's bits under four
  times one read's at all three contrasts. *Kill:* any fails.
- **X5.** On flat paint, by enumeration over the counts at each pivot, the chance P(R) that the kept slot is wrong:
  ln(P(80)/P(120))/40 within 15% of −ln ρ at c = 1, and within 25% at c = 0.8. At c = 0.5 it is reported only (a
  write is not near done at 120 reads). *Kill:* outside the band at c = 1 or 0.8.

The measured part, `runs/qnd/qnd_data.py`. The paper's stated numbers are taken first: its layout, pivots, contrast,
R, n̄₀, T_c, T_seq, n_th and its count of sequences. `runs/qnd/bands.py` is run at those numbers, 400 samples of the
paper's count of sequences, before any measured value is taken, and its output is kept. A measured value is taken
from the paper's text where the text states it. Where only a picture has it, a script reads the bitmap and the
reading's precision is added to the band. A prediction whose quantity the paper does not report is recorded "not
testable", neither held nor killed.

- **M1, route B keeps route A's weights, read mid-stream.**
  - (a) The mean of the slots kept over the sequences (or the mean of the Poisson law the paper fits to them) is
    n̄₀·exp(−T_seq/2T_c): the paint as it stands at the middle of the reading. *Kill:* outside 4%. Not blind (above).
  - (b) Where the eight kept shares can be had: at least 7 of 8 inside the simulation's central 98% for a sample of
    the paper's size, widened by the reading's precision. *Kill:* fewer than 7.
- **M2, the reads a write costs.** The reads at which a sequence's record settles, as the paper reports them (a
  stated count, or the sequences it draws), against the simulated count of reads at which the first slot first
  holds 0.9 of the record (or the paper's own criterion, if it states one; the choice is recorded). Each reported
  count lies in the simulation's central 98%; a count the paper calls typical lies in its central 90%. *Kill:* any
  outside.
- **M3, the write is in the stream.** Where the paper reads the same field twice with separate atoms: the share
  of second records that name the first's slot lies in the simulation's central 98%, the stream's own writes
  included. *Kill:* outside.
- **M4, the stream's own writes.** Where the paper reports the mean number against time over many sequences, with a
  time fitted: within 10% of T_c as the paper has it by another measurement. Where it reports how long the stream
  stands at a number n: within 25% of T_c/(n(1 + n_th) + (n + 1)·n_th). *Kill:* outside.

Reported only: the bits a read holds at the paper's contrast, 3 over it, and ρ there; the share of sequences in
which the stream writes during the reading; how the record's bits grow with R.

## Bands

From `runs/qnd/bands.py` at the remembered numbers (K = 8, four pivots, R = 110, n̄₀ = 3.8, T_c = 0.13 s,
T_seq = 0.026 s, n_th = 0.05, 2,000 sequences, 100 samples), to show the sizes. The run's bands are the script's at
the paper's stated numbers.

| contrast | mean kept slot, central 98% | reads to 0.9: 1%, 5%, 50%, 95%, 99% | halves agree, central 98% |
| --- | --- | --- | --- |
| 1 | 3.153 to 3.342 | 8, 9, 16, 31, 43 | 0.657 to 0.705 |
| 0.8 | 3.144 to 3.336 | 19, 20, 31, 61, 81 | 0.591 to 0.640 |
| 0.7 | 3.134 to 3.330 | 23, 27, 43, 81, 99 | 0.538 to 0.581 |
| 0.6 | 3.137 to 3.338 | 30, 36, 59, 98, 108 | 0.472 to 0.523 |

At these numbers the stream writes during the reading in 0.52 of the sequences, and the folded Poisson at the middle
of the reading has mean slot 3.243 (the simulation's mean kept slot, 3.245 to 3.250).

## What it would show

If nothing is killed: on a measured play a write of eight slots is synthesized from K = 2 reads, each a partial
write, and the sequences keep each slot as often as one whole read would. A read holds a slope's size from its
pivot and not its side, so the play moves the pivot. The write costs reads at the rate of the neighbours' overlap,
the same h a pair loses at a meeting in DCH: the pair's loss and the record's gain are two sides of one event, and
the gain is never the faster. Read again, the stream gives the slot it was left in, until it writes by itself.

It would not show: the handover (the play here moves the pivot, not the paint); the Cauchy's slots (the eight
slots are even in the writer's turn, the play's layout); a tick; anything about a record never read (ERA, the
eraser, is the test planned for that); or a decay beyond the cavity's own (R1435).

## Runs

### Run 1 (19 Dec 2026, Tom: "yes, write the QND plan and run it"); nothing killed; M3 and M4 not testable

`runs/qnd/qnd.py` (`run1.txt`, 7 s, first and only execution), `runs/qnd/bands.py` at the paper's numbers
(`run1-bands-model.txt`, `run1-bands-paper.txt`, 43 s each), `runs/qnd/qnd_data.py` (`run1-data.txt`).

**Held:** X1, X2, X3, X4, X5, M1a, M1b, M2. **Not testable:** M3, M4. **Killed:** none.

**A fault in the plan, found before any script of the run was written.** X3's first clause, the record's share averaged
over every record, is true of a record started from the paint. The model's record starts flat, and its averaged share
at no reads is 1/K. The script tests the clause on the record started from the paint; the plan's words above are left
as written. The clause is then the statement that the chances sum to 1, and tests little. X3's second clause (the
sequences keep each slot as often as the paint weights it, from a flat start) is the one that carries weight.

**The exact part.**
- X1 held. 600 pairs of slopes: the overlap formula to 3.2·10⁻⁴⁰; no read's overlap below the pair's own h; on one side
  of the pivot the read's overlap is the pair's own h; a slot and its mirror image at overlap 1.
- X2 held. One pivot: five classes, {0}, {1, 7}, {2, 6}, {3, 5}, {4}; the record holds 1.045, 1.882 and 2.247 bits at
  4, 16 and 64 reads, under log₂ 5 = 2.322. Four pivots: all 28 pairs under 1; neighbours at 0.923879532511 at every
  pivot; slots one to four apart at 0.92388, 0.77110, 0.59460 and 0.
- X3 held. Enumeration at R = 1 to 12, three paints, three contrasts: to 7·10⁻⁴⁰ (see the fault above). Simulation,
  100,000 sequences of 200 reads at c = 0.8 from a flat start: the eight kept shares within 1.88 standard errors of the
  paint; the kept slot is the stream's in 0.9994.
- X4 held. One read holds 0.449562, 0.255280 and 0.093254 bits at c = 1, 0.8 and 0.5, so 3 bits need at least 6.67,
  11.75 and 32.17 reads. A cycle of four holds 1.3991, 0.8679 and 0.3504 bits, under four times one read's (1.7983,
  1.0211, 0.3730). At c = 1/64, bits/c² = 0.36068477 against 0.36067376, off by 3.05·10⁻⁵.
- X5 held. c = 1: the kept slot is wrong in 0.01649, 5.304·10⁻⁴ and 1.884·10⁻⁵ at 40, 80 and 120 reads;
  ln(P(80)/P(120))/40 = 0.08344, 5.4% over −ln ρ = 0.07917 (band 15%). c = 0.8: 0.1236, 0.0294, 0.00765; 0.03367, 13.7%
  over 0.02962 (band 25%). c = 0.5, reported only: 0.3737, 0.2092, 0.1240; 32.6% over 0.00985.

**The paper's stated numbers** (its text, read in the e-print's PDF, sha256 7b21238c783fcadfc18efd5e5e31b16803357ff2364b302df5532c2369f4a8f4):
- the chance of the first outcome is [A + B cos(nΦ − φ)]/2 with A = 0.907 ± 0.004, B = 0.674 ± 0.004, Φ/π = 0.233 ±
  0.004;
- four pivots, φ/π = −0.464, −0.229, −0.015, +0.261, used "in random order";
- 110 atoms a sequence, 2.33·10⁻⁴ s apart (0.0256 s; the paper rounds to 0.026 s); T_c = 0.130 s; n_t = 0.05; n₀ = 3.82
  ± 0.04; 2,000 sequences; the record starts flat.

**Choices made on reading the paper's text, before any picture was opened.**
- `bands.py` was given the paper's turn a photon (0.233 of a half-turn, so n and n + 8 are not one slot: the stream's
  own number sets the chance, and the record ranks slots 0 to 7), pivots in random order, and p₀ = A/2.
- The paper's histogram is of the record's mean number ⟨n⟩ at the end, in bins of 0.2, and not of the slot ranked
  first. `bands.py` was given that statistic: the share of sequences whose ⟨n⟩ ends within 0.1 of a whole number. M1b
  is evaluated like for like on it, and to the letter of the plan as well.
- The paper prints its record's factors as A + B cos for one outcome and A − B cos for the other, which do not sum to a
  chance. `bands.py` was run both ways. The verdicts are the plan's model's (the chance and one less the chance); the
  other is reported as a variant.
- M2's criterion is the plan's 0.9; the paper states none.

**Seen before the measured predictions were evaluated.** The text cannot be read in halves: with the numbers above,
these were read before `bands.py` ran at them: the fitted mean 3.46 ± 0.04 and the paper's own account of it (decay
over half the reading); the 0.77 in the peaks and the 23% outside; the excess 0.019 ± 0.006 at 0; "after ~50 atoms".
The picture of Fig. 3 was opened after both band files were written, and the simulated peaks had been seen before
the bars were read.

**The picture's reading.** Fig. 3 is a 414 by 285 bitmap (sha256 of the extracted picture
2a330017b2b58760d20a284cdfbd4194fea4af4bba0dcc144aa218111ff02662). `qnd_data.py` failed three times before it gave a
reading: it missed the ticks under the axis, then took an error bar's cap and then the fitted curve (drawn in blue
over some tops) for a bar's top. The rule it ends on, a bar's top is the first row with three black pixels across the
bar, was settled with the pixels and the simulated peaks in view. The three ticks at 0.15, 0.10 and 0.05 are 60 rows
apart exactly, so a row is 0.00083; 0.002 was added to each band. A reading by a rougher rule had differed by up to
0.003 at one bar (0.0552 against 0.0583 at 6), inside the band either way.

**The measured part.**
- M1a held, not blind. The paper's fitted mean is 3.46 ± 0.04; n̄₀·exp(−T_seq/2T_c) = 3.82·exp(−0.0256/0.260) = 3.4614,
  off by 0.04%. The plan declared the memory, and the paper says the same of its own number.
- M1b held. The eight peaks read from the picture are 0.0433, 0.0892, 0.1417, 0.1583, 0.1450, 0.0983, 0.0583, 0.0317
  (sum 0.766). Simulated: 0.0364, 0.0894, 0.1491, 0.1634, 0.1420, 0.1000, 0.0571, 0.0318. 8 of 8 inside the central 98%
  for 2,000 sequences. To the letter of the plan (the peaks made to sum to 1, against the shares of the slot ranked
  first): 8 of 8. The variant record: 4 of 8.
- M2 held, a weak test. Simulated reads at which the first slot first holds 0.9: 1% 22, 5% 29, 25% 39, 50% 49, 75% 64,
  95% 90, 99% 104; reached within 110 reads in 0.972 of sequences. The paper says of its two drawn sequences that after
  about 50 atoms each record is a main peak with a small satellite. That is two sequences, and the paper's words are
  not a count at 0.9.
- M3 not testable. The paper reads the field again with later atoms (a window of 110 slid an atom at a time) and draws
  six histories; it states no share of second records that name the first's slot.
- M4 not testable. No fitted time and no measured dwell is reported, and the histories drawn were chosen as rare ("We
  have selected them"). The paper states the dwell's formula, T_c/[n + n_t(2n + 1)], which is the plan's.

**Reported only.**
- Chosen on reading the text, not predictions of the plan: the share of sequences in a peak, simulated 0.769 (central
  98% 0.750 to 0.791), the paper 0.77, the picture's sum 0.766; Poisson's law fitted to the peaks, simulated 3.398
  (3.256 to 3.570), the paper 3.46 ± 0.04; the peak at 0 over the fitted law, simulated 0.011 (0.001 to 0.020), the
  paper 0.019 ± 0.006.
- Poisson's law at 3.82 puts 0.0411 at 8 or more; the paper says 3.5%.
- At the paper's numbers one read holds 0.1757 bits, so 3 bits need at least 17.1 reads; the paper's 110 is 6.4 times
  that. The neighbours' overlap a read is 0.9818 to 0.9832.
- The record's bits on simulated sequences (3 less what is left open, the stream writing as it does): 0.585, 1.140,
  1.672, 1.984, 2.347, 2.614 and 2.737 at 4, 10, 20, 30, 50, 80 and 110 reads. Ten reads would give 1.76 if bits added.
- The stream writes during the reading in 0.515 of the sequences. The slot ranked first is the stream's at the end in
  0.675 and at the start in 0.642. The two halves of the reads name one slot in 0.539, and in 0.711 where the stream
  did not write.
- The paper names the other route itself: a turn a photon of a half-turn, then a quarter, then an eighth, the pivot set
  by the last result, "expresses n in binary code, each atom providing a bit", and the atoms needed are then the
  fewest. That is the handover's route (log₂ K reads, the turn doubled between them). The experiment did not take it,
  and nothing here tests it.

**What the run shows.**
- On a measured play a write of eight slots was synthesized from K = 2 reads at moved pivots, each holding 0.18 bits,
  and the sequences kept each slot as often as the paint weights it, the paint as it stood mid-reading: all eight peaks
  inside the bands, and the share that settled 0.769 against the paper's 0.77 (reported only).
- A read holds a slope's size from its pivot and not its side. One pivot keeps five classes of eight slots however many
  reads; the play moves the pivot.
- No read tells two slots apart faster than the pair of them loses its relation: the read's overlap is never under the
  pair's own h. DCH's loss and the record's gain are two sides of one meeting, and the loss is never the slower.
- Bits do not add, and a write costs reads at the neighbours' overlap: 110 reads where 17 would do if every bit were
  new.
- The stream wrote by itself in half the sequences while it was being read. The record keeps the paint of the middle of
  the reading.

**What it does not show.**
- That the write is in the stream (M3) or how the stream's own writes come (M4): the paper draws histories and states
  no number for either.
- The handover's route on a measured play: the paper names it and did not take it.
- The Cauchy's slots: the eight slots are even in the writer's turn, the play's layout.
- A sharp cost in reads: M2 rests on two sequences and the paper's words.
- That the paper's record is the model's. The record as the paper prints it does not reproduce its peaks here (4 of 8);
  the printed formula may have been read too literally.
- A tick, a record never read (ERA), or a decay beyond the cavity's own (R1435).
- The points of Fig. 3 are read from a small bitmap by a rule settled in view of the answer. The references are from
  memory but for the paper. `npm test` was not run.

*Note, 24 December 2026: where this plan cites Fuchs and Caves 1994 for the overlaps, the result is in Fuchs and Caves
1995 (arXiv:quant-ph/9604001, equation 7); the 1994 paper bounds the information (`plans/references-check.md`). No
prediction or number changes.*
