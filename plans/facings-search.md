# Any assembly of facings is one relation to a read: a search

*Written 23 December 2026 (Claude), on Tom's "why facings are a write concern, any assembly of facings resolves to a
single relation space", then, of the first of three checks, "a very new idea, let's sit with that. much human effort
has been spent trying to disentangle that", and "Search it". An internal working document (R1203). It records the
checks and one search. Ruled the same day as R1807 (Tom: "Add and record"), and written into *Reads and Writes* §2, §4
and §11; where this differs from the paper, the paper stands. Taken a step further on 24 December: a facing is
bookkeeping, the record's and never a read's (R1817).*

## The claim

A read is always home against one place across. Any assembly of facings, however many there are and however they are
packaged, is therefore one relation to a read: the same Cauchy, the same K even slots and the same J at every K. The
parts and their count are not hard to see in a read; they are not in it. Where they can be had is elsewhere:

- in a **record** of reads: m reads have min(m + 1, n) free directions, so the count of n facings is told by the first
  read the record already fixes, after at least n reads, and only as finely as the reads' J allows;
- in a **paint** whose parts are not Gaussian, and that fades as parts are added.

How the facings are packaged is told by no record: packaging is a change of which directions are named, so it sits in
the record's key (R1784). This refines R1764 (a read is one relation), R1762 and R1763 (packaging is a way of writing)
and R1804 (J).

## The checks

`runs/facings-write/check.py`, output in `check.txt`:

1. **One relation.** From a member or a package as home, toward a random place across, with 2, 3, 5 and 20 facings,
   the read's K = 8 slots are even to within 0.0015.
2. **J the same.** How well the thumb is told from K slots against exact reads is sinc²(π/2K) = 1 − J for 2, 5 and 20
   facings alike, within sampling noise (0.79 to 0.81 against 0.811 at K = 2).
3. **The count is the record's.** The record (1, r₁ … r₈) of reads from one home has exactly n free directions when
   exact. Lumped into K slots, the gap that marks n closes as K falls and n grows: 7.2, 2.7 and 1.4 at K = 64, 8 and 2
   for three facings, and 3.7, 1.5 and 1.4 for five. Fewer than n reads give full rank whatever n is.
4. **Where it stops.** A Gaussian paint with members unequal in size moves only the thumb (1.01, 0.76, 0.55 for 2, 3
   and 20) and leaves the slots even. A paint whose members are each even on [−1, 1] leans (0.100 at the ends, 0.166 in
   the middle, with two), less with more members.
5. **The count is degrees of freedom.** One read is the t with one degree of freedom, which is the Cauchy, whatever n.
   Home against every place across totalled, times √(n − 1), is the t with n − 1 degrees of freedom: the count shows
   in the total and in no single read. This is the t's own definition; it says R1772's "the number of facings shows in
   the reads together" in a classical word.

## The search

Nine web searches, read at snippet depth. No paper was opened, so the search is **thin**.

| # | Asked for | Found |
| --- | --- | --- |
| 1 | ICA's identifiability and Gaussian sources | Comon 1994, through papers citing it: independent sources are recovered up to order and sign if at most one is Gaussian; a Gaussian vector turned by any rotation has the same law, so with several Gaussian sources only the non-Gaussian ones can be had. |
| 2 | Disentangled representations | Locatello et al. 2019 (ICML): unsupervised learning of disentangled representations is impossible without inductive biases on both the models and the data, a theorem; 12,000 models trained. |
| 3 | Factor analysis's rotation | Loadings are unique only up to an orthogonal transformation (rotational indeterminacy), fixed only by m(m − 1)/2 constraints put in; factor scores have a second indeterminacy (Elffers, Bethlehem and Gill 1978). |
| 4 | The ratio of two components of a spherically symmetric vector | Cauchy in any dimension: a 1975 *Communications in Statistics* paper (ratios to the last component multivariate Cauchy under spherical symmetry); Cacoullos 2014 (*J. Multivariate Analysis* 128), with a t of n − 1 degrees of freedom from the angle; Pillai 2016 (arXiv 1602.08181). The arithmetic of check 1 is classical. |
| 5 | Counting sources by the rank of a covariance | Array processing: the number of sources is the rank of the received signals' covariance, and the sources must be fewer than the sensors; too few snapshots make the rank test fail. Check 3's "at least n reads", classical. |
| 6 | Telling a system's dimension from one observed variable | Possible in principle from a time series of it (Börner et al. 2023, *Chaos*; delay embedding), limited by noise and precision; one observation at one time does not fix it (observability needs a full-rank matrix of many measurements). A record, again. |
| 7 | A projection's law not depending on the dimension | Only the general rotation-invariance fact (every direction has the same marginal); no statement that a read is blind to the dimension. |
| 8 | The count of latent factors from pairwise data | Pairwise information caps what can be told; it is easy to overcount factors when they are not identified; counting rules for when the number can be had. |
| 9 | The central limit and the count of components | ICA rests on sums of non-Gaussian parts being more Gaussian than the parts; no theorem that aggregation erases the count, only the working intuition. Check 4's direction, classical as intuition. |

## What was found

Every piece is found, and the fields agree on the wall:

- **The arithmetic** of a read's blindness is classical: under a law that prefers no direction, the ratio of two
  perpendicular projections is the Cauchy in any dimension (search 4).
- **The wall** is known from the outside, as an indeterminacy of methods that try to get the parts back from the mix:
  factor analysis's rotation (search 3), Gaussian sources in ICA (search 1), and, in general, Locatello's theorem that
  disentangling needs biases put in (search 2).
- **The two ways round it** are known too: more measurements than parts, the count told by rank (search 5, check 3),
  or a record over time (search 6); and parts that are not Gaussian (search 1, check 4).

What was not found is the wall placed in the read. In the fields searched the indeterminacy belongs to a method or a
model: the mix is given, and the question is what an analysis can recover. Here it belongs to what a read is: home
against one place across, so no read holds the parts at all, and the ways round it are sorted by kind, the count to a
record of reads and the parts to the world's paint. Nor was the count found said as the degrees of freedom of the
totalled read against one for every single read. On this thin search that framing is new as a framing (R1806); its
arithmetic is classical; it gives no number (R1698).

What this asks of the claim, if it goes into the paper: the arithmetic is to be cited as classical (search 4), and the
wall as known from the outside (searches 1 to 3), never offered as the series' discovery. What the series adds is only
where the wall stands and the sorting of what gets round it.

## For a deeper search

- Open Comon 1994, Locatello et al. 2019 and Cacoullos 2014; check the t statement against Cacoullos. (Done in part, 24
  December 2026, `plans/references-check.md`: Locatello et al. opened, its Theorem 1 as cited. Of Cacoullos 2014 the
  abstract only, which has the Cauchy and the t with n − 1 both; its title was wrong in the paper. Comon not opened, its
  Theorem 11 as later papers give it.)
- Search the philosophy of mind's combination problem and the unity of the observer (how many parts make one
  experience), and the physics of subsystems and observables (what one two-outcome measurement says of the dimension
  of the space it is made in).
- Search measurement theory for an observable's blindness to the dimension, and Kant's and Leibniz's arguments on
  wholes and parts, which the series already touches (R1771).

## R1808: J and the count

Ruled the same day (Tom: "J and aggregates"; "Add and record"; `runs/facings-write/aggregate.py`). A record of reads
from one home fixes a further read with its reads only a few times finer, whatever n, since a further read is a mix of
them with weights whose squares sum to 1: no J piles up. What costs is telling the count: one facing among n is 1/n of a
read, so K must grow as √n, n·J level, the level the comparer's criterion. Not searched; the pieces are classical. A
deeper search would look for quantization in subspace detection and model-order selection with quantized data.
