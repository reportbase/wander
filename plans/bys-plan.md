# BYS: a byte as a synthesis of reads, by parallax and by the handover

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were read for it
(Claude; Tom: "Can we show how to create a bytes as a synthesis of reads, similar to parallax", then "Yes , both", the
run and a page). The code was checked free first (no `plans/bys-plan.md`, no `runs/bys/`, no BYS in SPN). Nothing above
the "Runs" line is edited after a run.*

## The question

R1660: one sweep writes one bit; a byte is a synthesis of eight sweeps. How is the synthesis made? Two routes, both
eight reads at a corner, each writing which side:

- **Parallax: the pivot moves.** Read 1 at the corner s = 1. Each later read is made from a new pivot, whose corner is
  the equal-heat middle of the slot the bits so far have kept. The new corners are fixed by the stage alone, the same
  for every value: 255 of them for a byte, a table. Each is had from its two neighbours by roots only, no call:
  with r = √(1 + t²), the middle of (a, b) is (a·r_b + b·r_a)/(r_a + r_b), and of (a, ∞) it is a + r_a. One root per
  new corner.
- **The handover: the paint moves.** The corner stays at s = 1. After each read the write's handover lays the kept half
  over the whole sweep again: s′ = 2s/(1 − s²) if s < 1, s′ = ½(s − 1/s) if s ≥ 1 (the doubling map on slopes, R1649,
  CNS). Rational, no root, no call, exact in integers.

Both must name the same K = 256 equal-heat slot as the direct read, ⌊256·φ(s)⌋ with φ the heat's share from home. That
the handover does so on LIGO and KiDS is known beforehand (CBU run 5, D1: every byte exact). What is new here is the
parallax route, its table of corners from roots, and its bit-for-bit agreement with the handover: two routes of
synthesis, one byte. This is a reproduction (binary search on a quantile grid, against the Bernoulli shift's digits;
Rényi 1957), and the reading, a byte as a synthesis of moved pivots like parallax, is ours.

## Known beforehand

- CBU run 5: the 8-cycle handover byte equals the 50-digit reference on every LIGO (2,080,768) and KiDS (597,661)
  slope; no slope within 10⁻¹⁴ of a K = 256 edge; KiDS's 553 slopes at exactly 1.0 go to slot 128. Deficits from 8
  bits: LIGO 1.02·10⁻⁴, KiDS 6.74·10⁻⁴.
- A scratch check this session (not committed): on 3,000 random rationals the handover, the parallax route (with
  `math.tan` for the corners) and the direct slot agreed every time; on 20,000 Cauchy draws all 256 slots were used.
- Draw's labs (R342): nothing on bytes by moved pivots (CBU 5's search, "byte", "radix", repeated for "parallax"
  against bytes: none).

## Data

BIT run 1's slopes, as CBU run 5 and DGT read them: LIGO GPS 1245000000, H1 and L1, 512 s from GWOSC (sha256
9cd4d190…09a4 and 9bf16e37…4dcb), whitened and scaled as FDD, s = |L/H|; KiDS-1000 G9 shear rows (600,000 rows,
sha256 91d89ea8…0020), FDD's cuts, s = |e2/e1|, the exact ties at 1 kept (CBU kept them; here they test the tie).

## Predictions

- **P1 (the corners).** The 255 corners built by the root recurrence agree with tan(jπ/512) at 50 digits to within
  4 ulps each; 255 square roots, 0 transcendental calls.
- **P2 (two routes, one byte).** On every LIGO and KiDS slope the parallax byte equals the handover byte computed
  exactly in integers (and so the direct slot), apart from any slope within 10⁻¹⁴ (relative) of a corner, each such
  reported; none is expected (CBU run 5).
- **P3 (the bits are the same bits).** Read by read, the eight bits agree, not only the byte: the parallax route's
  j-th comparison equals the handover's j-th side of 1, for every slope and every j.
- **Reported, not predicted:** the handover done in float64 instead of integers (its mismatches with the exact byte,
  CBU run 6's half a bit lost a doubling); each route's cost (roots, calls, operations per value); the byte's entropy
  (known beforehand).

## Kills

- **KPA:** any corner more than 4 ulps from the 50-digit value.
- **KPB:** any slope farther than 10⁻¹⁴ from every corner whose parallax byte differs from the exact handover byte.
- **KPC:** any such slope whose j-th bits differ for some j while the bytes agree (impossible if KPB holds; checked
  directly).

## Runs

- **Run 1** (16 Dec 2026; `runs/bys/bys.py`, `runs/bys/run1.txt`). **None killed**: KPA, KPB, KPC not killed.
  - **P1 held.** The 255 corners built by roots lie within 2.78 ulps of tan(jπ/512) at 50 digits; 255 square roots, 0
    transcendental calls, once for every value.
  - **P2 held.** LIGO 1245000000 (2,080,768 slopes) and KiDS G9 (597,661, the 553 ties at exactly 1 kept): the parallax
    byte equals the exact integer handover's on every slope, 0 differing. No LIGO slope within 10⁻¹⁴ of a corner; KiDS's
    553 within it are its ties at the corner itself, all to slot 128 by both routes.
  - **P3 held.** Read by read the eight bits agree on every slope: 0 bits differing.
  - **Reported.** The handover in float64 gave the same bytes as in integers on every slope (no doubling chain lost a
    bit inside eight reads here). Byte entropy: LIGO 7.999912 (deficit 8.8·10⁻⁵), KiDS 7.999326 (6.7·10⁻⁴), CBU run 5's;
    every slot used; each read's share of ones within 0.0014 of ½. Cost: parallax 0.4 s for LIGO's 2 million slopes
    (eight comparisons each against the table), the exact integer handover 195 s (eight rational maps each, integers
    growing to thousands of bits), 0 roots, 0 calls.
  - **What it shows.** A byte is a synthesis of eight one-bit reads, made two ways: the pivot moved (parallax, a table
    of corners from roots, fixed by the stage) or the paint moved (the handover, rational). Two routes, one byte, bit
    for bit, on measured data. A reproduction: binary search on the equal-heat grid against the doubling map's digits
    (Rényi 1957; CBU run 5's handover byte); the reading, the byte as a parallax-like synthesis, is ours.
