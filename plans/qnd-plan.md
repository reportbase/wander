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
