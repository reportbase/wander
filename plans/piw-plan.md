# PIW: the parallax index at work

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "Proceed", after PBY's "a natural next step is to give it work an index does: looking up a value's
neighbours, or merging two streams by address with no shared pass over the data"). The code was checked free first (no
`plans/piw-plan.md`, no `runs/piw/`, no PIW in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

PBY run 1: parallax carried on byte after byte gives each slope its exact equal-heat address, address order is slope
order, and on a Cauchy stream the slots fill to chance with every edge fixed from K alone. Here the index is given two
jobs an index has, on two streams that never see each other:

1. **Merge.** Two streams are addressed apart, each by its own reads, nothing passed between them. Merged by address and
   then within the slot, are they the merge of the two, and is the union still balanced? An index whose edges come from
   one stream's data (its quantiles) has to be sent to the other, or the two recomputed together; the stage's edges are
   the same for both beforehand.
2. **Look up.** Each value of one stream is a query on the other: its predecessor and successor there, and its nearest
   value. The query's address names its slot; the search is inside the slot, stepping to the slot before only when no
   value there lies at or below the query. How often must it step out?

**Expected from the stage.** On a Cauchy stream the slots fill as Poisson draws of mean λ = N/K about equal heat, and a
query is even in heat within its slot, so the chance that no value of its slot lies at or below it is
∫₀¹ e^(−λu) du = (1 − e^(−λ))/λ. At K = 2¹⁶ and LIGO's N = 2,080,768, λ = 31.75 and the share is 3.15%.

A reproduction: bucket merging and interpolation search with a known distribution (Knuth vol. 3, §5.2 and §6.2.1;
Peterson 1957; Perl, Itai and Avni 1978). The reading, an index of moved pivots shared by streams that never meet, is
ours.

## Known beforehand

- PBY run 1 (above). LIGO 1245000000's 16-bit shortfall is Miller's to the percent.
- BIT run 1: LIGO 1258000000's slots carry the turn's equal shares within 3·10⁻⁵ to 2.6·10⁻⁴ bits at K ≤ 64.

## Data

LIGO GPS 1245000000 (stream A; sha256 9cd4d190…09a4, 9bf16e37…4dcb) and 1258000000 (stream B; 1de4aa92…be45,
80c78cc6…35dc), H1 and L1, 512 s each from GWOSC, whitened and scaled as FDD, s = |L/H|. KiDS G9 (PBY's rows and
cuts), split into its even and odd rows as two streams, reported only.

## Predictions

- **P1 (merge with no shared pass).** A and B addressed apart at 24 bits; ordered by address and then value, their
  union is numpy's sort of A and B together, bit for bit.
- **P2 (the union balanced).** The union's 16-bit shortfall is within twice Miller's (K − 1)/(2N ln 2) for N = N_A + N_B.
- **P3 (look-up exact).** For every B value as a query on A, the predecessor, successor and nearest value found through
  A's 16-bit index equal bisection's on sorted A.
- **P4 (how often it steps out).** The share of B's queries whose predecessor in A lies outside their own slot is
  (1 − e^(−λ))/λ within 20%: between 2.52% and 3.78%.
- **Reported, not predicted:** the KiDS halves' merge, balance and step-out share against their λ; A's 16-bit quantile
  edges sent to B, and B's to A (their shortfall on the other stream); the rank of each query in A as the stage
  predicts it, N_A·φ(q), against its true rank (the error's RMS against √(N_A/6), the chance level for an exact Cauchy
  stream); the comparisons a look-up spends inside its slot against bisection's log₂ N_A.

## Kills

- **KPA:** the union by address differing anywhere from numpy's sort.
- **KPB:** the union's 16-bit shortfall above twice Miller's.
- **KPC:** any query whose predecessor, successor or nearest value differs from bisection's.
- **KPD:** the step-out share outside 2.52% to 3.78%.

## Runs

- **Run 1** (16 Dec 2026; `runs/piw/piw.py`, `runs/piw/run1.txt`). **None killed**: KPA, KPB, KPC, KPD not killed.
  - **P1 held.** LIGO 1245000000 and 1258000000 (2,080,768 slopes each), addressed apart at 24 bits with nothing
    passed between them, merged by address and then value: numpy's sort of the two together, bit for bit.
  - **P2 held.** The union's 16-bit shortfall is 1.01 times Miller's (1.1445·10⁻² against 1.1360·10⁻²); each stream
    alone 1.01.
  - **P3 held.** Every one of B's 2,080,768 queries on A found the same predecessor, successor and nearest value through
    A's 16-bit index as by bisection: 0 differing.
  - **P4 held.** 3.140% of the queries stepped out of their slot against (1 − e^(−λ))/λ = 3.150% at λ = 31.75 (ratio
    0.997).
  - **Reported.** Quantile edges taken from one LIGO stream and sent to the other fall 2.02 times Miller's short, both
    ways, where the stage's edges, the same for both and drawn from neither, fall 1.01: the data's edges carry their own
    sample's chance and add it to the other's. A look-up spent 5.50 comparisons inside its slot (after 16 reads for its
    address) against bisection's 20.99. The stage's rank N_A·φ(q) missed the true rank by 384 RMS (mean −166), under
    the 589 chance level of an exact Cauchy sample (FDD's scaling by each detector's interquartile range fixes the
    quartiles from the data, which narrows the error between them). KiDS's even and odd rows (298,831 and 298,830):
    the merge exact, the union 1.34 times Miller's (each half 1.22, the ties at 1), quantile edges sent across 2.23 and
    2.24, look-ups all exact, 21.33% stepping out against 21.70% at λ = 4.56 (0.983), rank error 174 RMS against 223.
  - **What it shows.** Two streams that never see each other are put in one order and searched with one index, because
    the index's edges are the stage's, fixed from K alone (K geometry): no edges are passed, nothing is recomputed, and
    the union is as even as chance allows. Edges taken from a stream's own data (N geometry) can be sent, but they carry
    that stream's chance and double the shortfall. The look-up steps out of its slot as often as Poisson slots about
    equal heat say, to the third digit on LIGO. A reproduction (bucket merging, interpolation search with a known
    distribution); the reading, one index of moved pivots for streams that never meet, is ours.
