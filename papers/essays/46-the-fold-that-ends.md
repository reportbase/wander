# The fold that ends: what Euclid's subtraction taught

*The forty-sixth of a series of essays on what can be known from where one stands. Draft, 18 December 2026 (Tom:
"write an essay on what euc taught"). It tells what EUC found in its one run (`plans/euc-plan.md`; the runs file §75):
Euclid's subtraction, the oldest algorithm on two whole numbers, read as a fold on the relation space and set beside
the doubling of essay 42. It can be read alone, though essays 42 and 44 are behind it. The mathematics is classical
and is named where it comes from; the reading is the series' own.*

## A sheet of paper

Take a sheet of paper 7 wide and 3 tall and cut off the largest square that fits, 3 by 3. What is left is 4 by 3. Cut
again: 1 by 3 is left, now taller than wide. Cut a 1 by 1 square from its end and 1 by 2 is left; cut once more and
what is left is itself a square, 1 by 1. Four cuts, and the sheet has ended.

Nothing in this used the sheet's size. A sheet 70 by 30 goes the same way and ends in a square 10 by 10. What the cuts
follow is the sheet's shape, how its two sides stand to each other, the share s = b/a of essay 43. A square is the
corner, s = 1, where neither side is the longer. And each cut asks one thing before it is made: which side is the
longer? Wide, wide, tall, tall. Write 0 for wide and 1 for tall and the 7 by 3 sheet leaves the word 0011.

This is Euclid's algorithm in its first form (*Elements* VII.1–2): take the smaller of two counts from the larger, and
again, until the two are equal. On the counts a cut is (a, b) to (a − b, b) or to (a, b − a). On the share it is

- s/(1 − s) when the sheet is wider than tall (s below the corner),
- s − 1 when it is taller than wide (s above it).

A sheet of ordinary writing paper, whose sides stand as 1 to √2, never ends. Its cuts go wide, tall, tall, wide and
then the leftover has the shape the sheet began with, so the word 0110 repeats without end. That is the old proof
that √2 is no fraction, and it is not part of the run; the run was about the sheets that do end.

## Two folds

Essay 42 opened on a baker folding dough. Its fold is the doubling: the share composed with itself, 2s/(1 − s²) below
the corner and ½(s − 1/s) above. Each pass asks which side of the corner the share lies on, keeps that as a bit, and
lays the kept side over the whole relation space again, home to the horizon. The series calls it the handover, and
most of what *Reads and Writes* says about information is said about it: one fair bit a pass, the Cauchy the one law
it keeps with a whole bit, every other law carried toward the Cauchy pass by pass (CBU, OBP).

The paper cut is a fold of the same kind. It too is a rational map with no root and no π. It too commutes with the
exchange (turn the sheet a quarter round, and every cut is the same cut with wide and tall swapped). It too lays each
side of the corner over the whole: the shares below 1 are sent onto all shares, and so are the shares above. And it
keeps the same bit, which side of the corner.

So there are two folds on one relation space, each π-free, each writing one bit a pass. *Reads and Writes* had a gap
between them that I had not seen until I read its two halves together. In its account of information the doubling is
fair. In its account of number the doubling never ends on a fraction: started from a rational share other than home
and the corner it neither returns nor reaches the corner, and its denominators double in length at every pass (from
3/7 the twelfth has 9,950 binary digits; CHS). The fractions, the points essay 44 counted, had no cycle of their own.
The paper cut is that cycle. EUC asked what it keeps and what it lacks, set beside the doubling. Nine predictions were
written and merged before any script existed, each with what would kill it.

## It ends, and the record is the fraction

Every fraction b/a in lowest terms with a + b at most 1,000 was put through the fold in whole numbers: 304,191 of
them. Every one reached the corner. The number of passes was the sum of the fraction's partial quotients less one
(7/3 is 2 and a third, 2 + 3 − 1 = 4). And the kept bits, read backward from the corner through the two inverse cuts,
gave the fraction back exactly, every time. The record is the fraction. This is its path in the Stern–Brocot tree
(Stern 1858; Brocot 1861), and nothing about it is new.

Turning the sheet turns every bit over: the word of a/b is the word of b/a with 0 and 1 swapped, as the exchange
requires. The longest word below 1,000 belongs to 1/999, a sheet so thin that 998 squares come off its end one after
another, all wide.

That last sheet is the first sign of the price. Near home the fold hardly moves a share: s/(1 − s) is almost s when s
is small. The doubling at least doubles it. So a share near an end stays near it for a long time, pass after pass
writing the same bit.

## A chart in which every fraction is simple

Both folds send each side of the corner onto the whole, the right way round. Two such maps are one map in two charts,
as the tent map, Boole's map and the logistic map were in CHS. The doubling's chart is the turn's share, (2/π)·arctan s
in the double vantage's writing: in it the fold is plain doubling, and the kept bits are the binary digits of the
turn. Euclid's fold has a chart too, and it is a famous one: Minkowski's question-mark function (1904), taken on the
chord. Read the kept word of a fraction as a binary number, with a final 1 for the corner, and the number is
?(b/(a + b)). For the 7 by 3 sheet, 0.00111 in binary is 7/32, and ?(3/10) is 7/32. The run checked this on all 27,397
fractions with a + b at most 300, computing Minkowski's function apart from the fold, by its own series, in fractions.
There was no exception.

The two charts disagree about which numbers are simple. In the turn's chart a rational share has a rational place
only at home and at the corner (Niven): every other fraction's binary word runs on forever, which is the doubling
never ending, said again. In Minkowski's chart every fraction has a finite binary word, and the shares with square
roots, like the writing paper's, have repeating ones. One chart was made for the turn, the other for the count.

## What it keeps has no total

A fold keeps a law when the heat it gathers into each place, from the two places it folds onto it, is the heat that
was there. For Euclid's fold the check is four lines of algebra, done on paper before the run: it keeps ds/s. The run
confirmed it in fractions at two hundred rational points, and found that the neighbouring candidates, ds and ds/s², are
kept at none of them.

ds/s is the fourth paint of essay 44: how the fractions fall when they are sized by the product, even in ln s from one
end to the other. And it has no total. Its heat piles up without limit toward home and toward the horizon. That is
classical (the Farey map's kept measure; Parry 1962), and Thaler (1983) says what follows from it: a law that does
have a total, passed through such a fold, drains toward the ends.

The run measured the draining. Start with Bayes–Laplace's law, even on the chord. A third of its heat lies between ½ and 2,
the middle half of the relation space. After one pass of Euclid's fold 0.3000 does, after two 0.2786 (both worked by
hand beforehand), and after twenty, 0.185. Start from the Cauchy instead, with 0.410 in the middle, and after twenty
passes 0.187 is left. The two starts end within 0.003 of each other: the fold forgets where it began, and what it
forgets it toward is not a law. Under the doubling the same Bayes–Laplace start is within a hundred-millionth of the
Cauchy's 0.409666 by the twelfth pass, and stays.

## Fair bits, where there is no heat

A fold with two full sides can always write fair bits under some law: the law that gives each of its 2ⁿ slots, the
pieces the corner's preimages cut, the same share. For the doubling that law is the Cauchy, which has a heat, a
density at every share. For Euclid's fold it is Minkowski's law, and Minkowski's law has no density: it sits entirely
on a set that any law with a heat gives nothing to (Salem 1943). The run cannot show a statement like that, only what
it looks like from finitely many passes, and it looks like this.

Under a law with a heat, the n-th bit of Euclid's fold holds less at every pass. Under Bayes–Laplace the first holds a
whole bit (the exchange alone makes it fair), the second 0.918, the third 0.865, and the twenty-fourth 0.596. Under
the Cauchy: 1, 0.976, 0.919, down to 0.602. Twenty-four passes hold 16.97 bits under Bayes–Laplace, 7.03 short, and
the shortfall is still growing by 0.4 a pass. Under the doubling the same law falls short by 0.0323 bits in all, the
lean OBP measured, spent in the first few passes and never again.

The slots show why. After n passes the widest of Euclid's slots are the two at the ends, the sheets from which n
squares come off the same side; the narrowest are the two whose cuts alternate, wide, tall, wide, tall, between ratios
of neighbouring Fibonacci numbers. Their heats under the Cauchy are (2/π)·arctan(1/n) and (2/π)·arctan(1/F₂ₙ), exactly,
at every n from 2 to 24. At n = 24 that is 0.0265 against 1.3·10⁻¹⁰: two hundred million to one. Under the doubling
every slot holds the same.

So the record is long. Naming one fraction among those with a + b at most 30,000 takes 28.0 bits; there are 273,571,773
of them. Euclid's word for one is 72.6 bits on average, and the ratio grows with the size, as (6/π²)·ln²N against
2 log₂N (Yao and Knuth 1975). The word has only 8.2 runs on average, which is why continued fractions are written as
run lengths and not as bits. The fold ends on every fraction, and pays for it in passes.

## The factor 2

The last finding is the one I had only guessed at when I proposed the run. Put a factor λ on Euclid's fold: λs/(1 − s)
below the corner and (s − 1)/λ above. It still commutes with the exchange. It keeps the law ds/((s + c)(1 + cs)), with
c = λ − 1, exactly, at every λ tried. At λ = 2 that law is ds/(1 + s)², Bayes–Laplace, the sum's paint; the fold is
the chord's fold, the doubling carried out on the chord, which *Reads and Writes* §2 already names as writing a whole
bit a pass. At λ = 1 it is ds/s and the fold is Euclid's.

So Euclid's fold is the chord's fold with its factor 2 taken out. Along the way from 2 to 1 the kept law's total grows
as 2 ln(1/c)/(1 − c²), without bound, and the bit a pass shrinks: 1, 0.972, 0.899, 0.803, 0.704 bits as c halves from
1 to 1/16, and in the end as π²/(6 ln(1/c)). Total times entropy tends to π²/3 (within 1.6 parts in 10¹¹ at
c = 2⁻⁴⁰). The factor 2 is what writes a bit; take it out and the fold writes nothing a pass, against a total that
has gone to infinity. The family, in a slightly different dress, is Giampieri and Isola's (2005).

That settled the question the run was proposed with. Each of essay 44's four paints is the kept law of a fold with
the exchange:

| How the pair is sized | Its paint | The fold that keeps it |
| --- | --- | --- |
| by length | ds/(1 + s²), the Cauchy | the composition, s with itself |
| by sum | ds/(1 + s)² | the chord's fold, Euclid's times 2 |
| by the larger | ds below the corner, ds/s² above | the doubling through that paint's own share, four pieces |
| by product | ds/s, no total | Euclid's fold |

## What it taught

The two folds do different things to different objects. Euclid's fold works on the counts. Each pass takes one whole
thing from another, and what it finds at the end is their common unit, the side of the last square. It is counting,
and a counted total is reached in finitely many steps (R1607): that is why it ends. It is a writer's arithmetic. The
doubling works on the relation. It never asks how many, and it never ends on a count, because there is nothing in it
that a count could end.

What each keeps follows. A heat, a total and a whole bit a pass come together only for the doubling of the two. Euclid's
fold has each of them alone and never together: a kept law with a heat but no total; fair bits but under a law with no
heat. An end on every fraction is Euclid's alone. The single vantage's cycle cannot be traded for the fold that
terminates without giving up the stage it is laid on.

It did not show that the Cauchy is forced. The chord's fold writes a whole bit a pass under Bayes–Laplace, and the
run confirmed its kept law exactly. What picks the Cauchy is still the premise the series names: that relations
compose, s ⊕ s (R1686). EUC places Euclid's fold beside the handover and moves no premise.

And it tied a loose end of essay 44. The product's paint, the one with no total that would not settle, is the kept
law of a fold after all, and the fold is the oldest algorithm there is.

Five things are owed in honesty. Nothing was killed, but several bands were wide: the middle heat after twenty passes
was banded 0.11 to 0.22, the twenty-fourth bit 0.40 to 0.75, because the asymptotes behind them are slow and I knew it.
They are slow: the n-th bit times ln n should tend to π²/(6 ln 2) = 2.37, and stood at 1.89 at n = 24. The record
lengths were not wholly blind: three sizes had been seen, the lower terms of the formula were fitted to them, and only
the two larger sizes tested it. Two claims are cited and not shown: that Euclid's fold keeps no other law with a heat,
and that Minkowski's law has none. Of the references, only two were checked by a search that day; the rest are as they
are usually cited. And whether the four paints as four folds, or Euclid's fold read as a writer's counting beside the
cycle's doubling, is stated anywhere was not searched.

One small thing fell out on the way. BIT had measured how far the chord's even steps fall short of the Cauchy's
equal-heat slots, 0.0310378 bits in the limit, and recorded the number alone. It is (4G/π − ln π)/ln 2, with G
Catalan's constant, to forty digits.

---

*Sources.* `plans/euc-plan.md` (predictions E0 to E9, what was seen beforehand, the run); `runs/euc/` (`euc.py`,
`run1.txt`); `papers/reads-and-writes-runs.md` §75; *Reads and Writes* §15, "The fold that ends on a fraction", with
§2, §3 and §11; `plans/information-theory.md`; the rulings R1598, R1607, R1618, R1686 and R1687 in
`papers/serial-parallel-nowhere.md`; essays 42 (the handover) and 44 (the four paints). Classical: Euclid, *Elements*
VII.1–2; Stern 1858; Brocot 1861; Minkowski 1904; Salem 1943; Parry 1962; Thaler 1983; Yao and Knuth 1975; Giampieri
and Isola 2005; Niven 1956. Demos: `ring.html` (a ring of slopes), `cauchy-map.html` (the Cauchy map),
`byte-synthesis.html` (a byte from eight reads, the handover at work).
