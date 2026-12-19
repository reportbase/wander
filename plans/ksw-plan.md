# KSW: how many slots a closed cycle needs

19 December 2026. Tom asked: "yes, plan and run the K sweep", after the cycle was closed on `browse-cycle.html`. The
code was checked free first: there is no `plans/ksw-plan.md`, no `runs/ksw/`, and no "KSW" in SPN.

## The question

`browse-cycle.html` now runs the read–write cycle closed:
- the read holds the stream in K equal-heat slots;
- the balance tips, by either route, and that is the write;
- the kept slot's middle becomes the pivot;
- the write takes the paint in the span it kept, and the stream grows back over about 40 acts (`GROW`).

Nothing outside changes. The question is how many slots a closed cycle needs to keep going by itself, rather than coming
to rest at the stream's finest grain, a millionth of a thumb.

This test explores the read–write hypothesis (R1696). It puts the cycle's own machinery to work on paint that is not
Cauchy (the page's sines), and measures what the write does to where the next read can go.

## Known beforehand

Measured on 19 December, with the page's own stream and 2,000 acts. "At rest" means the acts whose thumb sits at the
floor, 10⁻⁶.

| K | The writes | Acts at rest |
| --- | --- | --- |
| 16 | not written | 1,989 |
| 16 | written | 462 |
| 32 | written | 631 |
| 4 | written | 1,970 |

So resting does not fall steadily with K: from 16 to 32 it rose. These four numbers are not predictions here.

## The argument, written before the script

- **A1. What K = 4 holds.** At K = 4 the slots are home to the corner on each side, (0, 1) and (−1, 0), and the corner
  to the horizon, (1, ∞) and (−∞, −1). The paint's mean out to the horizon is the stream's level, 0, so the two far
  slots always hold 0.
  - The root beam therefore weighs only the two near slots against each other.
  - Each half's beam then weighs a near slot against 0.
  - So the write at K = 4 sees nothing of the stream past one thumb. Once it has taken the near paint, every pan holds
    the level.
- **A2. What K = 8 adds.** K = 8 is the first K with a finite slot past the corner, from 1 to 1 + √2 thumbs on each
  side. With the near paint taken, that slot still holds the stream between one and 2.4 thumbs out. The beam can tip
  toward it, and its middle, 1.50 thumbs, gives the next read a thumb 1.50 times larger. So from K = 8 on, the closed
  cycle has somewhere to go once it has taken what lies near.
- **A3. Without the writes,** nothing is taken. The balance is drawn in to a bright moment and holds it at the finest
  grain, whatever K: the near slots keep their paint, and the beams keep tipping toward it.

## Predictions

The runs use K = 4, 8, 16, 32, 64 and 128, five streams each, and 2,000 acts from the start (pivot 0, thumb 1).
- **Stream 0** is the page's own.
- **Streams 1 to 4** set each scale's phase by the page's rule with a seed added:
  ph = frac(|sin(12.9898 m + 1.7 + 7.31 · seed)| · 43758.5453) · 2π.
- The stream does not change and does not flow.

The predictions:
- **S1.** Without the writes, at least 90% of acts rest at the floor, at every K and in every stream.
- **S2.** With the writes, K = 4 still rests at the floor in at least 90% of acts, in every stream (A1).
- **S3.** With the writes, at every K ≥ 8, the share of acts at rest is at most half its share without the writes, in
  every stream.
- **S4.** With the writes, K = 8 rests in at most 50% of acts, in every stream. It is the first K with a finite slot
  past the corner (A2).
- **S5.** In every write, the two routes keep the same slot. After every write, the kept span's mean is within 10⁻¹² of
  the level.

No order is predicted among the K ≥ 8; it is reported as measured.

## Kills

- **KSA** S1 fails.
- **KSB** S2 fails.
- **KSC** S3 fails.
- **KSD** S4 fails.
- **KSE** S5 fails.

KSB or KSD would mean A1 or A2 is not why K = 4 stays and K = 8 goes. KSA would mean the unwritten cycle can move by
itself after all. Each kill is recorded as it falls.

## Runs

### Run 1 (19 Dec 2026)

The script is `runs/ksw/ksw.mjs`, which runs `browse-cycle.html`'s own code headless. Its output is `runs/ksw/run1.txt`,
with every row in `run1.json`; the sha256 values are in `runs/ksw/run1-sha256.txt`. There were 60 runs of 2,000 acts,
and the whole took 19 s. **S1, S2, S4 and S5 held. S3 was killed (KSC).**

Acts at rest at the floor, of 2,000, without the writes | with them:

| K | stream 0 | stream 1 | stream 2 | stream 3 | stream 4 |
| --- | --- | --- | --- | --- | --- |
| 4 | 1,981 \| 1,970 | 1,969 \| 1,967 | 1,957 \| 1,957 | 1,969 \| 1,967 | 1,985 \| 1,983 |
| 8 | 1,985 \| 929 | 1,979 \| 876 | 1,971 \| 971 | 1,983 \| 866 | 1,985 \| 811 |
| 16 | 1,989 \| 462 | 1,987 \| 555 | 1,980 \| 337 | 1,988 \| 556 | 1,991 \| 633 |
| 32 | 1,991 \| 631 | 1,983 \| 742 | 1,976 \| 830 | 1,991 \| 677 | 1,995 \| 732 |
| 64 | 1,989 \| 1,057 | 1,987 \| 927 | 1,992 \| 1,981 | 1,984 \| 952 | 1,994 \| 1,021 |
| 128 | 1,991 \| 1,484 | 1,994 \| 1,676 | 1,991 \| 1,650 | 1,991 \| 1,615 | 1,993 \| 1,381 |

- **S1 held.** Without the writes, every K and every stream rested in 1,957 to 1,995 acts.
- **S2 held.** With the writes, K = 4 still rested in 1,957 to 1,983 acts: it sees nothing past one thumb (A1).
- **S4 held.** With the writes, K = 8 rested in 811 to 971 acts, every stream under half. It is the first K freed (A2).
- **S5 held.** The routes kept the same slot in all 120,000 writes. The kept span's mean after a write was at most
  4.4·10⁻¹⁶.
- **S3 killed (KSC).**
  - At K = 128 the writes left 1,381 to 1,676 acts at rest, more than half the unwritten count in every stream.
  - At K = 64 they did in stream 2, at 1,981.
  - K = 8, 16 and 32 held S3 in every stream.

**What the run shows.** Resting does not fall with K. It is least at K = 16, with 337 to 633 acts, and rises on both
sides: K = 8 gives 811 to 971, K = 32 gives 631 to 830, K = 64 is about a thousand (one stream 1,981), and K = 128 gives
1,381 to 1,676. So the closed cycle needs K = 8 to move at all, moves most freely near K = 16, and comes to rest more
again as K grows.

**A look after the run, not a result.** On stream 0 at K = 16 to 128, an act at the floor:
- moves the pivot about half a thumb (0.46 to 0.50 on average);
- returns within two millionths of a recent pivot within ten acts, every time;
- picks slots spread over the face, not the near pair.

So at large K the browse stays at the floor, wandering locally, its takes growing back. One candidate is the floor's
clamp. A pick inside the corner asks for a thumb below 10⁻⁶ and is held at the floor, so the old pivot no longer lands
on the next read's corner: there the cycle is not quite the cycle. Why that should bind harder as K grows is not shown.
The cause is open, and it is not claimed; a run 2 would need its own prediction.

### Run 2: predictions (19 Dec 2026, Tom: "yes, plan and run KSW run 2"; written and committed before the run)

Run 2 asks whether the floor's clamp is why the closed cycle comes to rest again at large K.

**The argument, from the geometry alone.**
- **B1. Unclamped.** In a handover the kept slot's middle (slope `mid`, in thumbs) becomes the next pivot, and the old
  pivot its picked point, so the next thumb is H·|mid|. The mark the write left (the kept span) then lies about the next
  pivot. In the next read's slopes it runs from E[2i]/mid − 1 to E[2i+2]/mid − 1, for a pick of slot i from home.
  - For the slot next to home this is −1 to about 1: the mark covers half the next read's heat, whatever K (0.503 at
    K = 16, 0.500 at K = 128).
  - The write darkens the near field it keeps, and the next pick is pushed out.
- **B2. Clamped.** At the floor the thumb is held, so the mark keeps the share it had as a slot: about 1/K of the next
  read's heat whatever slot was kept. It is 0.063 at K = 16 and 0.008 at K = 128 for the slot by home, against half
  unclamped.
  - The write then darkens less and less of what is read as K grows.
  - The browse goes on picking inner slots and stays at the floor.
- **B3. The confound.** The floor (10⁻⁶ thumbs) is also where the paint's finest scale is. Run 1 cannot tell which of
  the two holds the browse. Run 2 moves each in turn.

**The arms.** K = 8, 16, 32, 64 and 128 (and 4 in arm A), the five streams of run 1, 2,000 acts from the start, the
stream not changing, with and without the writes.
- **A.** The page as it is: run 1 again.
- **B.** The floor moved to 10⁻¹⁰, the paint unchanged.
  - The clamp no longer acts at the paint's finest scale.
  - The handover is run 1's arithmetic with that floor; nothing else changes.
- **C.** The floor kept at 10⁻⁶, the paint carried down to 10⁻¹⁰.
  - Its scales run from m = −20 to 12, each phase by run 1's rule.
  - The 25 scales of A and B keep their phases.

"At the bottom" means the thumb is at or below 10⁻⁶ after the act. In A and C that is at the floor.

**Predictions.**
- **W0.** Arm A gives run 1's counts exactly, in all 60 runs.
- **W1.** In arm B without the writes, at least 90% of acts are at the bottom, at every K and in every stream. The dive
  goes on past the old floor.
- **W2.** In arm B with the writes, at every K from 16 to 128 and in every stream, the acts at the bottom are at most half
  arm B's unwritten count. This is S3 again, without the clamp at the paint's finest scale.
- **W3.** In arm C with the writes, K = 128 is at the bottom in more than half its unwritten count, in at least four
  streams of five. Paint below the floor does not free it while the clamp stays.
- **W4.** In arm B, at most 1% of acts in any run have a thumb so small beside the pivot that float blurs the slots:
  H·E[2] < 10⁻⁹·|p|.

**Kills.**
- **KSF** W0 fails. Something broke; run 2 is void.
- **KSG** W1 fails.
- **KSH** W2 fails. The clamp is not the cause, or not the whole of it.
- **KSI** W3 fails. The paint's finest scale, not the clamp, holds the browse.
- **KSJ** W4 fails. Arm B is void; its floor must be raised.

**Reported as measured, not predicted:**
- the half-decades visited;
- the share of acts clamped;
- the newest mark's share of the next read's heat, over clamped acts against unclamped ones (the writer's measure,
  (arctan b − arctan a)/π, taken by the script and never by the page).

### Run 2 (19 Dec 2026)

The script is `runs/ksw/ksw2.mjs`. Its output is `runs/ksw/run2.txt`, with every row in `run2.json`; the sha256 values
are in `runs/ksw/run2-sha256.txt`. There were 160 runs of 2,000 acts, and the whole took 64 s. **W0 and W3 held. W4
was killed (KSJ), so arm B is void, and with it W1 and W2.** The clamp question stays open.

- **W0 held.** Arm A gave run 1's counts and half-decades exactly, in all 60 runs.
- **W4 killed (KSJ).** In arm B the thumb fell so far below the pivot's own float that the slots blurred:
  - every one of the 50 runs had 1,765 to 1,993 float-thin acts;
  - the kept span's mean after a write was off the level by up to 0.555, where arms A and C were within 4.4·10⁻¹⁶.

  As the plan says, arm B is void. Its W1 (held) and W2 (killed) are not evidence either way. A floor of 10⁻¹⁰
  thumbs is below what a pivot of the size these browses reach can resolve.
- **W3 held.** With the paint carried down to 10⁻¹⁰ and the floor kept at 10⁻⁶, K = 128 with the writes was still at the
  bottom in 1,299 to 1,617 acts against 1,991 to 1,994 without, more than half in all five streams.
  - The counts barely moved from arm A's at any K: K = 16 gave 458 to 715 against 337 to 633, and K = 64 gave 869 to
    1,855 against 927 to 1,981.
  - The paint's finest scale is not what holds the large-K browse at the floor.

**Measured, not predicted: how much of the next read a write darkens.** The newest mark's mean share of the next read's
heat, with the writes, in arm A:

| K | clamped acts | free acts |
| --- | --- | --- |
| 4 | 0.294 | 0.554 |
| 8 | 0.174 to 0.182 | 0.279 to 0.282 |
| 16 | 0.095 to 0.101 | 0.149 to 0.156 |
| 32 | 0.047 to 0.048 | 0.076 to 0.081 |
| 64 | 0.019 to 0.024 | 0.037 to 0.058 |
| 128 | 0.011 | 0.018 to 0.020 |

Arm C gave the same to the third place.

B2 held as arithmetic: a clamped act's mark covers about 1.4/K to 1.6/K of the next read. The free acts did not show
B1's half, though. Their mean is only about 1.6 times the clamped one, about 2/K to 2.4/K, because a pick next to home
is rare. A free write too darkens a share of the next read that falls as 1/K.

**A look after the run, not a result.** A write keeps one slot of K, and the mark it leaves covers about one slot's share
of what the next read holds, clamped or not. As K grows, a write darkens less of the read, and the bright-seeking pick
finds the near field still bright. The clamp shrinks the share by about a third more, but the fall with K is there
without it.

This would explain the rise past K = 16 without the clamp. Why K = 16 rather than K = 8 is where the browse moves most
freely is not explained. That is not shown; a run 3 would need its own prediction. Two ways to test it:
- a floor float can resolve, relative to the pivot;
- a write whose mark spans more than its slot.

### Run 3: predictions (19 Dec 2026, Tom: "yes, plan and run KSW run 3"; written and committed before the run)

Run 3 asks whether a write's darkened share of the next read is what sets the resting. Run 2 measured that a write's mark
covers about 1/K of the next read, clamped or not.

**The hypothesis.** The browse rests where a write leaves the near field of the next read bright, so the bright-seeking
pick goes on keeping inner slots. Give the write a mark whose share of what is read does not fall with K, and the rise
past K = 16 goes.

**The arms.** K = 8 to 128 (and 4 in arm A), the five streams of runs 1 and 2, 2,000 acts from the start, the stream not
changing, the floor at 10⁻⁶ as on the page. The unwritten runs are run 1's, unchanged in every arm.
- **A.** The page as it is: the mark is the kept slot.
- **N, the near field.** The mark is the next read's near field: from its pivot less its thumb to its pivot plus its
  thumb, [p₁ − H₁, p₁ + H₁].
  - That is half the next read's heat, at every K and clamped or not.
  - Its level is taken as the page takes a mark's: the paint's mean over the span when written, fading by e^(−1/GROW)
    an act.
- **S, a sixteenth.** The mark is the slot of the K = 16 face (laid on the read that kept it) holding the kept slot's
  middle.
  - That is 1/16 of the kept-from read's heat at every K ≥ 16.
  - At K = 16 it is the kept slot, so S is the page there.
  - Where that sixteenth runs to the horizon, no mark is written, as the page writes none on an endless span.
  - Run for K = 16 to 128 (a K = 8 middle lies on a sixteenth's edge).

**Predictions.** "At the floor" is as in run 1.
- **W0.** Arm A gives run 1's counts exactly.
- **X1.** In arm N with the writes, at every K from 8 to 128 and in every stream, the acts at the floor are at most half
  the unwritten count.
- **X2.** In arm N, in every stream, K = 128's count with the writes is at most K = 16's plus 200. The rise past K = 16
  goes.
- **X3.** In arm S with the writes, at K = 64 and 128 and in every stream, the acts at the floor are at most half the
  unwritten count.
- **X4.** Arm S at K = 16 gives arm A's K = 16 counts exactly.

**Kills.**
- **KSK** W0 fails. Run 3 is void.
- **KSL** X1 fails.
- **KSM** X2 fails. The darkened share does not set the resting, or not alone.
- **KSN** X3 fails.
- **KSO** X4 fails. Arm S's code is wrong; arm S is void.

**Reported as measured, not predicted:**
- the half-decades visited;
- the acts clamped;
- the newest mark's mean share of the next read's heat (the writer's measure, (arctan b − arctan a)/π, taken by the
  script).

### Run 3 (19 Dec 2026)

The script is `runs/ksw/ksw3.mjs`. Its output is `runs/ksw/run3.txt`, with every row in `run3.json`; the sha256 values
are in `runs/ksw/run3-sha256.txt`. There were 105 runs of 2,000 acts, and the whole took 33 s. **W0, X2, X3 and X4
held. X1 was killed (KSL).** The routes kept the same slot in all 210,000 writes, and every mark's span was at the level
after its write to within 4.4·10⁻¹⁶.

Acts at the floor with the writes, of 2,000. Without the writes every row is 1,957 to 1,995, as in run 1. Each cell is
the range over the five streams; in brackets, the newest mark's mean share of the next read's heat.

| K | A, the kept slot | N, the near field | S, a sixteenth |
| --- | --- | --- | --- |
| 8 | 811 to 971 (0.24) | 1,050 to 1,623 (0.500) | – |
| 16 | 337 to 633 (0.14) | 713 to 1,511 (0.500) | 337 to 633 (0.14) |
| 32 | 631 to 830 (0.07) | 415 to 956 (0.500) | 503 to 793 (0.15) |
| 64 | 927 to 1,981 (0.03) | 40 to 1,338 (0.500) | 447 to 825 (0.16) |
| 128 | 1,381 to 1,676 (0.012) | 134 to 985 (0.500) | 388 to 700 (0.17 to 0.19) |

- **W0 held.** Arm A gave run 1's counts exactly.
- **X4 held.** Arm S at K = 16 gave arm A's counts exactly.
- **X3 held.** With a sixteenth's mark, K = 64 rested in 447 to 825 acts and K = 128 in 388 to 700, every stream under
  half its unwritten count. That is the K = 16 level, where the page's own mark left 927 to 1,981 and 1,381 to 1,676.
- **X2 held.** With the near-field mark, K = 128 rested in no more acts than K = 16 plus 200 in every stream; in four
  of five it rested less. The rise past K = 16 is gone. Under this mark, resting falls with K.
- **X1 killed (KSL).** The near-field mark is too much at small K:
  - K = 8 rested in 1,050 to 1,623 acts, more than half its unwritten count in four streams, and more than with the
    page's own mark in every stream;
  - K = 16 in stream 2 (1,511) and K = 64 in stream 2 (1,338) failed too.

**What the run shows.** The rise of resting past K = 16 is set by how much of the next read a write darkens, not by K
itself. A mark that keeps a fixed share holds every K from 16 to 128 at the K = 16 level. The page's mark is the kept
slot, whose share falls as about 1/K, and only it gives the rise.

But more darkening is not always better. Half the next read darkens too much at K = 8 and 16, where the page's own
smaller mark leaves the browse freer. Its effect is uneven across streams: from 40 to 1,338 at K = 64. The share that
frees the browse depends on K. A sixteenth's share (0.14 to 0.19 of the next read) did well at every K tried, and the
near field's half did well only at large K.

**Not claimed.** Why a darkening that is too large makes the browse rest more is not shown. One reading: a whole near
field taken leaves the pick with only the far slots, and their wide spans average the paint toward its coarse level.
Nor is the best share at each K measured; that would be a run of its own.

### Run 4: predictions (19 Dec 2026, Tom: "yes, plan and run KSW run 4"; written and committed before the run)

Run 4 asks which share of the next read a write should darken at each K.

**The mark.** The mark is symmetric about the next pivot: [p₁ − c·H₁, p₁ + c·H₁]. It covers a share f of the next
read's heat, with c = tan(πf/2). That is the writer's conversion, done once per run by the script and never by the page.
- The shares are f = 1/64, 1/32, 1/16, 1/8, 1/4 and 1/2; 1/2 is run 3's near field.
- The mark's level is taken as the page takes one: the paint's mean over the span when written, fading by e^(−1/GROW)
  an act.
- Everything else is runs 1 to 3's: K = 8, 16, 32, 64 and 128, the five streams, 2,000 acts, the floor at 10⁻⁶, the
  stream not changing. The unwritten counts are run 1's.

For each K and f, the score is the median over the five streams of the acts at the floor. **The best share** at a K is
the f with the least score; ties go to the smaller f.

**Known beforehand** (run 3, with marks shaped differently):
- At K = 8 the page's mark (share 0.24) left the browse freer than half.
- At K = 128 half (median 368) did better than a sixteenth's mark (share 0.17, median 480).
So the best share should rise with K.

**Predictions.**
- **Y1.** The best share at K = 128 is larger than the best share at K = 8.
- **Y2.** The best share does not fall from one K to the next, from K = 8 to 128.
- **Y3.** At every K, the best share's score is at most half the median unwritten count. Some share frees every K.
- **Y4.** At every K from 16 to 128, the best share's score is at most K = 16's best score plus 200. Chosen per K, the
  share takes away the rise past K = 16.
- **Y5.** The routes keep the same slot in every write, and every mark's span is at the level after its write to within
  10⁻¹².

**Kills.**
- **KSP** Y1 fails.
- **KSQ** Y2 fails.
- **KSR** Y3 fails.
- **KSS** Y4 fails.
- **KST** Y5 fails.

Every score is reported for every K and f, with each stream's range.

### Run 4 (19 Dec 2026)

The script is `runs/ksw/ksw4.mjs`. Its output is `runs/ksw/run4.txt`, with every row in `run4.json`; the sha256 values
are in `runs/ksw/run4-sha256.txt`. There were 150 runs of 2,000 acts, and the whole took 52 s. **Y2, Y4 and Y5 held. Y1
was killed (KSP) and Y3 was killed (KSR).** The routes kept the same slot in all 300,000 writes, and every mark's span was
at the level after its write to within 8.9·10⁻¹⁶. The measured share of each mark in the next read was f to the fourth
place at every K.

Acts at the floor, of 2,000: the median over the five streams, with the range after it.

| K | f = 1/64 | 1/32 | 1/16 | 1/8 | 1/4 | 1/2 | unwritten |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 1,985 (1,969–1,987) | 1,982 (1,967–1,988) | 1,963 (1,958–1,980) | 1,881 (1,590–1,915) | **1,226** (1,175–1,966) | 1,371 (1,050–1,623) | 1,983 |
| 16 | 1,985 (1,976–1,986) | 1,936 (1,902–1,958) | 1,539 (1,424–1,578) | 578 (413–717) | **477** (282–753) | 908 (713–1,511) | 1,988 |
| 32 | 1,881 (1,861–1,896) | 1,456 (1,441–1,562) | 697 (617–820) | 279 (258–824) | **128** (16–658) | 559 (415–956) | 1,991 |
| 64 | 1,600 (1,496–1,819) | 923 (893–1,389) | 514 (407–1,725) | 167 (117–963) | **56** (7–790) | 262 (40–1,338) | 1,989 |
| 128 | 1,483 (1,168–1,565) | 894 (729–920) | 480 (363–594) | 142 (91–948) | **108** (15–750) | 368 (134–985) | 1,991 |

- **Y1 killed (KSP).** The best share does not rise with K: it is a quarter at every K. Run 3's comparison, which
  suggested it, set marks of different shapes against each other: the page's kept slot lies to one side of the next
  pivot, while these marks lie symmetric about it.
- **Y2 held,** but only because the best share is the same at every K.
- **Y3 killed (KSR).** No share tried frees K = 8 below half its unwritten count; its best is 1,226 of 1,983.
  - Every K from 16 up is freed, the best scores 477, 128, 56 and 108.
- **Y4 held.** With the quarter, K = 32, 64 and 128 rest less than K = 16, not more. Chosen per K, the share takes away
  the rise past K = 16, and resting falls with K up to 64.
- **Y5 held.**

**What the run shows.** Among the six shares tried, the one that frees the closed cycle most is a quarter of the next
read's heat, at every K from 8 to 128. That quarter is the half of the near field nearest the next pivot: c = tan(π/8)
thumbs either side.
- With it, the browse rests least at K = 64 (median 56 of 2,000).
- The rise past K = 16 in runs 1 to 3 was the page's mark covering a share that falls as 1/K, not anything about large
  K.
- Either side of the quarter, resting grows: at an eighth or a half it is two to five times more from K = 16 up, and at
  1/64 the browse barely moves.
- K = 8 is the exception: no share tried frees it to half. It has one finite slot a side past the corner (A2), and that
  may be too few.

**Not claimed.**
- The best share is located only to the factor of two between the shares tried.
- The streams spread widely at the quarter (7 to 790 at K = 64), so a median of five places it, not a band.
- Why a quarter is not explained.

### Run 5: predictions (19 Dec 2026, Tom: "yes, plan and run KSW run 5"; written and committed before the run)

Run 5 asks whether a quarter is the best share, tried against neighbours closer than run 4's factor of two, on streams
none of runs 1 to 4 used.

**The marks.** As in run 4: [p₁ − c·H₁, p₁ + c·H₁] about the next pivot, covering a share f of the next read, with
c = tan(πf/2) (the writer's conversion, by the script).
- The shares are f = 1/6, 1/5, 1/4, 2/7 and 1/3.
- K = 16, 32, 64 and 128. K = 8 is left out, since no share frees it to half (run 4, KSR).
- 2,000 acts, the floor at 10⁻⁶, the stream not changing.

**The data.** Forty streams, seeds 5 to 44, by run 1's rule:
ph = frac(|sin(12.9898 m + 1.7 + 7.31 · seed)| · 43758.5453) · 2π.

**The statistic.** For a share f at a K, d(f) is the mean over the forty streams of (acts at the floor with f) less
(acts at the floor with a quarter), the same stream paired.

**The band (R1668).** The band is sized from simulated whole samples of the data's size, run before the forty are read.
- The samples are eight sets of forty fresh streams: seeds 1,000 to 1,319, set k being seeds 1,000 + 40k to 1,039 + 40k.
- For each K and f, the band b(K, f) is twice the standard deviation of d(f) across the eight sets.
- The bands are written into this plan and committed before seeds 5 to 44 are run.

**Predictions.**
- **Z1.** At every K, no share beats the quarter beyond its band: d(f) ≥ −b(K, f) for every f.
- **Z2.** At K = 64 and 128, the quarter beats 1/6 and 1/3 beyond their bands: d(1/6) > b and d(1/3) > b. This places
  the best share between 1/6 and 1/3.
- **Z3.** The routes keep the same slot in every write, and every mark's span is at the level after its write to within
  10⁻¹².

**Kills.**
- **KSU** Z1 fails. Some nearby share frees the browse more than a quarter.
- **KSV** Z2 fails.
- **KSX** Z3 fails.

**Reported as measured:**
- every d(f) with its band;
- the share with the least mean at each K;
- the mean and the range of acts at the floor.

### Run 5: the band (19 Dec 2026; written and committed before seeds 5 to 44 are run)

`node runs/ksw/ksw5.mjs band` ran eight sets of forty fresh streams (seeds 1,000 to 1,319) in 668 s. Its output is
`runs/ksw/run5-band.txt`, with every row in `run5-band.json`; the sha256 values are in `run5-band-sha256.txt`. The
routes kept the same slot in every write, and every span was at the level after its write to within 4.4·10⁻¹⁶.

For each K and neighbour share, the table gives the range of d(f) over the eight sets and then the band b(K, f), twice
the standard deviation of those eight values:

| K | 1/6 | 1/5 | 2/7 | 1/3 |
| --- | --- | --- | --- | --- |
| 16 | −22 to 58; b = 55.4 | −76 to 22; b = 57.1 | 117 to 236; b = 75.9 | 146 to 314; b = 113.0 |
| 32 | −47 to 32; b = 52.6 | −62 to 5; b = 49.5 | 41 to 117; b = 48.4 | 118 to 191; b = 52.4 |
| 64 | −90 to −7; b = 54.5 | −51 to 44; b = 60.2 | 16 to 55; b = 26.9 | 66 to 137; b = 52.1 |
| 128 | −60 to 1; b = 43.8 | −62 to 8; b = 44.6 | 15 to 63; b = 32.4 | 75 to 137; b = 39.1 |

What the band's own sets already show, before the test:
- Every share above a quarter (2/7, 1/3) rests more than the quarter in every set.
- At K = 64, 1/6 rests less than the quarter in all eight sets, and at K = 128 in seven of eight.

So Z2's 1/6 half is likely to fail. The predictions stand as written.

### Run 5 (19 Dec 2026)

`node runs/ksw/ksw5.mjs test` ran the forty test streams (seeds 5 to 44) in 78 s. Its output is `runs/ksw/run5.txt`,
with every row in `run5.json`; the sha256 values are in `run5-sha256.txt`. **Z1 and Z3 held. Z2 was killed (KSV).** The
routes kept the same slot in all 1,600,000 writes, and every span was at the level after its write to within
4.4·10⁻¹⁶.

Acts at the floor, of 2,000: the mean over the forty streams, with the range after it.

| K | 1/6 | 1/5 | 1/4 | 2/7 | 1/3 |
| --- | --- | --- | --- | --- | --- |
| 16 | 524 (360–702) | 500 (303–656) | 523 (163–952) | 714 (379–1,236) | 750 (411–1,529) |
| 32 | 223 (10–830) | 164 (12–628) | 193 (8–1,720) | 256 (26–1,465) | 361 (36–1,410) |
| 64 | 150 (0–1,732) | 106 (0–814) | 125 (0–816) | 185 (0–1,109) | 272 (8–1,498) |
| 128 | 105 (0–1,365) | 104 (0–1,154) | 128 (0–1,104) | 195 (0–1,976) | 215 (5–1,195) |

d(f), the paired mean of (acts with f) less (acts with a quarter), ± its band:

| K | d(1/6) | d(1/5) | d(2/7) | d(1/3) |
| --- | --- | --- | --- | --- |
| 16 | 1.0 ± 55.4 | −23.1 ± 57.1 | 190.2 ± 75.9 | 226.8 ± 113.0 |
| 32 | 29.9 ± 52.6 | −28.8 ± 49.5 | 63.0 ± 48.4 | 167.3 ± 52.4 |
| 64 | 24.9 ± 54.5 | −19.1 ± 60.2 | 59.6 ± 26.9 | 146.7 ± 52.1 |
| 128 | −23.5 ± 43.8 | −23.8 ± 44.6 | 67.3 ± 32.4 | 86.8 ± 39.1 |

- **Z1 held.** No share beats the quarter beyond its band, at any K.
- **Z2 killed (KSV).** The quarter beats 1/3 beyond its band at K = 64 and 128, as at every K. It does not beat 1/6:
  d(1/6) is 24.9 at K = 64 and −23.5 at K = 128, both within their bands. As the band's own sets foreshadowed, the
  best share is not placed between 1/6 and 1/3.
- **Z3 held.**

**What the run shows.**
- **Above a quarter.** The browse rests more at 2/7 and 1/3 than at a quarter, beyond the band at every K. The best
  share is not above a quarter.
- **Below it.** 1/6, 1/5 and 1/4 are not told apart. 1/5 has the least mean at every K, but always 19 to 29 acts below
  the quarter, within a band of 45 to 60. With forty streams the best share lies somewhere from about 1/6 to 1/4.
- **The steep side.** It is above: one step from 1/4 to 2/7 costs 60 to 190 acts at rest, and one step down to 1/5
  saves at most 29.
- **The page.** A quarter, √2 − 1 thumbs either side, the share the page writes, is as good as any share tried within
  the band. No nearby share frees the browse more (Z1).

**Not claimed.**
- An exact best share; the data place it only in a range.
- Why the side above a quarter is steep. A share of the next read past a quarter reaches out toward the corners, at ±1
  thumb, but no argument for why that should cost is shown.
