# PBY: parallax organizes bytes

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "Let's the put the parallax to work organizing bytes."). The code was checked free first (no
`plans/pby-plan.md`, no `runs/pby/`, no PBY in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

BYS run 1 made one byte from eight reads by parallax: each read from a moved pivot, its corner the equal-heat middle
of the slot the bits so far have kept, the corners from roots alone (R1665). Put to work, the same moves organize
data: carried on past eight reads, byte after byte, each slope gets an address of 8B bits, and the addresses are an
index of the whole stream (a radix tree of K = 256 a level), laid on the stage before any value arrives. The question
is whether that index does what an index must, on measured data:

1. **exact:** every address is the equal-heat slot ⌊2ⁿ·φ(s)⌋ (φ the heat's share from home), at n = 8, 16 and 24;
2. **ordered:** address order is slope order, so sorting by address and then within a slot sorts the stream;
3. **balanced:** the slots fill evenly, as equal heat on a Cauchy stream implies, with no pass over the data to set
   the edges.

The third is K geometry against N geometry (R1658, R1666) made operational: the parallax index is fixed from K alone,
the same whatever N; the rival that is balanced on any data, edges at the data's own quantiles, needs the whole stream
sorted first (N geometry); the rivals that need no whole but are not the stage's (equal steps in s or in ln s) are
reported beside it.

**How the deeper corners are had.** No table past the first byte (2²⁴ corners would be a table of 16 million). Each
slope carries its slot's two edges a and b and their roots r = √(1 + t²); the next corner is the middle,
(a·r_b + b·r_a)/(r_a + r_b), or a + r_a against the horizon, and one root more. So 8B roots a slope, 0 transcendental
calls; the first read's corner is exactly 1. This is the pivot moved read by read, the shift; the stretch (the
handover's doubling) is reported beside it in float64.

A reproduction: a radix tree / quantile index on the Cauchy CDF, bucket sort with a known distribution (the classical
"distribution counting" sort; Knuth vol. 3, §5.2), binary search on the equal-heat grid. The reading, an index made of
moved pivots, laid from K alone, is ours.

## Known beforehand

- BYS run 1: the first byte by parallax equals the exact handover byte on every LIGO (2,080,768) and KiDS (597,661)
  slope; corners within 2.78 ulps; KiDS's 553 ties at exactly 1 go to slot 128; byte entropy deficit LIGO 8.8·10⁻⁵,
  KiDS 6.7·10⁻⁴.
- The plug-in entropy of N draws from K equal slots falls short of log₂ K by about (K − 1)/(2N ln 2) (Miller 1955).
  For LIGO at K = 256 that is 8.84·10⁻⁵, which BYS's 8.8·10⁻⁵ matches: at one byte LIGO is Poisson about equal heat.
  At K = 65,536 it is 0.0227 bits for LIGO, 0.0791 for KiDS. KiDS leans at one byte (6.7·10⁻⁴ against 3.1·10⁻⁴).
- CBU run 6: float chains lose about half a bit a doubling.

## Data

BYS's: LIGO GPS 1245000000, H1 and L1, 512 s from GWOSC (sha256 9cd4d190…09a4 and 9bf16e37…4dcb), whitened and
scaled as FDD, s = |L/H|; KiDS-1000 G9 shear rows (600,000, sha256 91d89ea8…0020), FDD's cuts, s = |e2/e1|, ties kept.

## Predictions

- **P1 (the deep corners).** Every corner the recurrence reaches is within 16 ulps of tan(jπ/2ⁿ⁺¹) at 50 digits:
  all 65,535 corners at depth 16, and the corners met by 100,000 random slopes at depth 24.
- **P2 (exact addresses).** At n = 8, 16 and 24 bits the parallax address equals the 50-digit reference
  ⌊2ⁿ·(2/π)·arctan s⌋ on every slope farther than 10⁻¹³ (relative) from an edge of its level; slopes nearer are
  counted and reported (none expected but KiDS's ties at 1).
- **P3 (ordered).** Over the sorted stream the 24-bit address never decreases; sorting by address and then within each
  slot reproduces numpy's sort bit for bit.
- **P4 (balanced from K alone).** LIGO's plug-in entropy at n = 8 and n = 16 falls short of n bits by no more than
  twice Miller's (K − 1)/(2N ln 2).
- **Reported, not predicted:** KiDS's shortfalls; the largest and smallest slot loads against the mean; the rivals at
  K = 256 and 65,536 (equal steps in s up to the data's maximum; equal steps in ln s between its minimum and maximum,
  both needing a pass over the whole; the data's own quantiles, balanced by construction, needing the whole sorted);
  the float64 handover's addresses at 16 and 24 bits against the reference; the cost (roots a slope, seconds, against
  numpy's sort).

## Kills

- **KPA:** any corner checked more than 16 ulps from its 50-digit value.
- **KPB:** any slope farther than 10⁻¹³ from every edge of its level whose parallax address differs from the reference.
- **KPC:** any decrease of the address over the sorted stream, or the address-then-slot sort differing from numpy's.
- **KPD:** LIGO's shortfall at n = 8 or n = 16 above twice Miller's.

## Runs

- **Run 1** (16 Dec 2026; `runs/pby/pby.py`, `runs/pby/run1.txt`). **None killed**: KPA, KPB, KPC, KPD not killed.
  - **P1 held.** All 65,535 corners at depth 16, built by the recurrence (one root each, 0 calls), lie within 7.72 ulps
    of tan(jπ/2¹⁷); the 750,883 distinct corners met by 100,000 random LIGO slopes at depth 24 within 11.37.
  - **P2 held.** At 8, 16 and 24 bits the parallax address equals the reference on every LIGO and KiDS slope: 0
    differing. Within 10⁻¹³ of an edge: one LIGO slope at 24 bits (its address still right); KiDS's 553 ties at 1,
    which go up, as the reference sends them.
  - **P3 held.** The 24-bit address never decreases over the sorted stream, and sorting by address and then within the
    slot gives numpy's sort bit for bit, on both streams.
  - **P4 held.** LIGO's shortfall from n bits is Miller's to the percent: 8.78·10⁻⁵ against 8.84·10⁻⁵ at one byte
    (ratio 0.99), 0.02284 against 0.02272 at two (1.01). The slots fill as evenly as chance allows, with the edges
    fixed from K alone before any value was read.
  - **Reported.** KiDS leans: 2.19 times Miller's at one byte, 1.34 at two, its 553 ties all in slot 32,768 (60.6 times
    the mean); the data's own quantiles pile them the same way. The rivals at one byte on LIGO: equal steps in s, set
    by the maximum, fall 8.0 bits short (214 of 256 slots empty); equal steps in ln s, set by the minimum and maximum,
    2.1 bits (largest load 8.7 times the mean); KiDS alike (7.8 and 1.5). The data's quantiles are balanced, by
    construction, but need the whole stream sorted first. The float64 handover gave the reference's address at 8, 16
    and 24 bits on every slope. Cost: 24 reads a slope, 24 roots, 0 calls; 2.7 s for LIGO's 2 million slopes in numpy
    against 0.03 s for numpy's own sort: as a sort it is no faster here; what it gives is an index fixed beforehand.
  - **What it shows.** Parallax carried on byte after byte organizes a stream: each slope's address is its exact
    equal-heat slot, address order is slope order, and on a Cauchy stream the slots fill as evenly as chance allows,
    every edge fixed from K alone (K geometry). An index balanced on any data has to see the whole first (the quantiles,
    N geometry); an index set from a few totals of the stream (its extremes) fails on it, a stream with no scale. Where
    the paint leans from the stage (KiDS's ties) the loads show it. A reproduction (a radix tree on the Cauchy CDF,
    distribution counting); the reading, an index of moved pivots, is ours.
