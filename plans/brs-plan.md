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
