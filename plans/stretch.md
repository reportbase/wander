# Does anything in the world do the handover's stretch?

*Working note, 24 December 2026 (Tom: "yes, look into the stretch"). Exact mathematics, a simulation, and papers read;
no run on data. Ruled the same day, R1832. Script and output: `runs/stretch/`. A second Claude, briefed to
break the first draft, found several faults; "Put right", at the end.*

**The question.** The handover lays a kept place over the whole again by relating a ratio with itself, K times. No
move does that to a place, so where it is used it is put in (R1831). One kick does one act of it, and a row of kicks
does not repeat it (`plans/kick-keeper.md`). Does anything do it from one read to the next?

## In short

1. **A place cannot be stretched by a move, but a turn can be gone through again.** From a known start, a turn made K
   times is K times as far. That *is* the handover, and no place was stretched. The next read has only to wait K times
   as many goes.
2. **So there the handover is not put in as a stretch.** Three other things are: the start, that the goes are alike,
   and the waits. For a place that is only held, it stays put in.
3. **The stretch itself is done, every cycle, by machines we have built.** Unbuilt, one case is known, in the theory of
   how space shrinks toward a beginning. It is uneven and has not been observed. The search was thin.
4. **A kept place saves both reads and goes.** At K = 2, sixteen bits take 15 reads of one go if each kept place sets
   the next home. With homes set beforehand they take 16,384 goes at least.

## 1. The turn gone through again

Say something turns by t at each go, alike every time, and begins at home. After K goes it stands at t ⊕ t ⊕ … ⊕ t,
K of them. That is the K-fold step exactly (8,000 cases, in fractions).

So read it from that one home after 1, K, K², … goes, each time from a fresh start. The first read leaves which of 2K
places, right round, and each later one log₂ K bits more. The places written one after another are the digits of the
turn (exact). Every read is at full worth, and nothing was asked to stretch a place.

What differs from R1831 is *what is read*. There it is a place, and it is held. Here it is a turn, and there is
something that can go through it again. The two look alike since, with a home named, a place of a pair can be written as
the turn that would bring home to it. But a place written so is not a turn that anything makes.

With sharp reads the kept place then sets nothing: the next read is of the same turn gone through K times as often,
whatever was kept. The kept place tells only which of K it was. So this is a row of reads that stand alone, and it goes
deep since each waits longer than the last.

*It has been measured.* Higgins and others (2007) send a photon again and again through one plate that turns it by an
unknown amount (§15, HND). The plate stands still; it is the photon that goes through again. There the most goes come
first, halved from read to read, and the digits kept do move the next home. That is because a photon's one answer is
not a sharp read. HND had already called the goes doubled the handover. That they need no stretch was not said.

## 2. A thing met by its like

A ratio is related with itself if a thing meets one just like it. From (a, b) and (a, b) comes (a² − b², 2ab), the
handover; from two not alike comes s ⊕ t (4,000 cases, exact). Whatever answers to a *product* of two swings can give
this, and whatever answers to the square of one swing holds a swing at twice the rate, twice as far on.

Machines have been built on that to do it every cycle. In Kuznetsov's (2005) two oscillators, one at twice the other's
rate, are woken in turn. The first drives the second by its square, "Squared value x² contains the second harmonic",
and the second wakes the first through a product with a steady signal. So once a cycle how far on the first one stands
is doubled. That is the handover at K = 2, near enough: the paper has it from computing, with small distortions, and
the logarithm of its stretch within about 2% and 4% of ln 2 at two settings. A circuit was made, in "qualitative
agreement" (2006, abstract only). Others need no beat from outside (Kuznetsov and Pikovsky 2007, a search's summary
only).

So the stretch can be had in the world. Its price is that the thing has to meet itself, and that what was there before
dies away, passed on to something else (R1748). None of it needs the record: the machine runs on whatever is kept.

## 3. One case that nobody built

Close to a beginning, space of one simple kind is thought to shrink by turns. Each turn is told by three shares p₁, p₂,
p₃, whose sum is 1 and whose squares sum to 1, so they lie on a ring (Kasner; Belinskii, Khalatnikov and Lifshitz;
Misner's Mixmaster; from memory and a search's summaries). The rule from one turn to the next takes the ring twice
round itself, the other way about (computed: −2.0000). So it is two to one, act after act, with a bit dropped each
time, and nobody made it.

It is not the paper's handover. Its stretch runs from 1 at three places to 3 at three others, and is 2 only on the
whole. So the even weight is not kept and K alike places are not laid on alike places. And it is a solution of
equations, not something seen.

## 4. The spread of a scene

Bounces off round things stretch too (Sinai 1970). One bounce of rays from a point a flight L away spreads them 1 +
2L/r times, r the roundness. To and fro between two round things, act after act, it settles at 1 + u + √(u(u + 2)), u
= L/r: twice where the flight is a quarter of the roundness, and 2.618 where it is a half. So it is what one length is
to another, seldom whole, and different as soon as the bounce is not head on. It is the play's, as `kick-keeper.md`
had it.

## 5. How deep any of them goes

The stage sets no end to it, and steadiness does. Let each go or act be off by about e.

- *Goes that all slip alike:* the digits are the turn's to about log₂ 1/e.
- *Goes that each slip by their own amount:* the slips partly cancel, and it is nearly twice that.
- *A machine that stretches, each act knocked:* its first place is told to a bit or so short of log₂ 1/e. The acts go
  on, and every later one still leaves a fair bit, but a bit of the knocks and not of the thing.

(Simulated, K = 2, e from a hundredth to 10⁻⁹.) The last is worth saying of any cycle that runs by itself: fair bits
without end do not show that it is still reading the thing it began with.

## 6. What a kept place saves

After g goes a read has 2Kg edges, right round, on the turn. So reads with homes set beforehand, each from a fresh
start, tell at most as many parts as 2K times all the goes together (3,000 lots, none over). Then n bits need at least
2ⁿ/2K goes, however they are shared out. For a place only held a read is one go, and that is R1831's log₂ 2nK again.

At K = 2, reads and goes for 2ⁿ parts alike:

| bits | each kept place sets the next home | waits doubled, one home | one go each, homes spread beforehand |
| --- | --- | --- | --- |
| 8 | 7 reads, 7 goes | 7 reads, 127 goes | 64, 64 |
| 16 | 15, 15 | 15, 32,767 | 16,384, 16,384 |
| 32 | 31, 31 | 31, about 2 × 10⁹ | about 10⁹, 10⁹ |

So waiting saves reads and not goes. Only a kept place that sets the next home saves both. It is not free: the home
has to be placed as finely as the thing is to be told, and nothing here says what in the world would place it. (If the
thing runs on between reads, and is read at every go, the goes are fewer: at least 11, 181 and 46,341.)

## What is put in

For the first way: a known start, that the goes are alike, which no record tells and which is declared (R1788), the
waits, and that a read leaves nothing changed or the thing starts afresh. For the machines: laws of motion and a like
to meet. For the counts: reads that tell a side sharply, which a quantum one does not (HND has its limit).

## What it does not say

- *That a thing in the world waits K times as long each time.* None was found. In the experiment people set it.
- *That the handover leaves the paper.* Its arithmetic stands, and so does R1831 for a place only held.
- *What keeps a place, or what makes the next read start from it* (R1713, R1831). Both are as open as before.

## Classical, and what is ours

All of it is known: finding a period by waiting longer, digits by a K-fold step, the second harmonic, the doubling map
and its fair bits, bounces that spread, the turns of shrinking space. Ours is the sort, a place stretched against a
turn gone through again. It was not searched for. The search for things that do the step was six web searches, read as
summaries, and one paper. No new number (R1698).

## Put right

The first draft sorted by whether the thing holds still or turns. In the experiment the plate holds still, so the sort
is whether anything can go through the turn again. It left out that the start must be known; had the photon's goes
doubled and not halved; counted the places once round for the goes and twice for the bound, which put its table out;
gave the bounce for one act as if it were for each; and said nothing unbuilt was known.

## Ruled, 24 December 2026 (R1832)

Tom, of the wording offered: "yes, record the ruling and add it to §5".

> No move stretches a place. But a turn that can be gone through again is, after K goes from a known start, the
> handover of that turn. There no stretch is put in. What is put in is the start, that the goes are alike, which is
> declared, and the waits; and with sharp reads the kept place tells which of K and sets nothing. For a place only
> held, the handover stays put in. A kept place that sets the next home saves both reads and goes: at K = 2, n bits
> take about n reads of one go, where homes set beforehand need at least 2ⁿ/4 goes.

It refines R1831. The paper has it in §5, "A turn gone through again".
