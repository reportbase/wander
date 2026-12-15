# VCY: where the vantages part on the read–write cycle

*Plan, predictions and kills written 15 December 2026, before any script of the run (Claude; Tom: "yes, update the
papers then write the plan", the plan offered as "map where the vantages part on the cycle"). The code VCY was checked
free first: no `plans/vcy-plan.md`, no `runs/vcy/`, not in SPN. One probe: the conjugacy below was checked on five
slopes in float64 before writing. Nothing above the "Runs" line is edited after a run.*

## The question

OBP, FDD, FDC and GRC reproduced the cycle's bookkeeping on slopes (the SHV's route):
- one bit a pass;
- a law's lean, and the passes spending it;
- what a pass forgets.

With the numbers reproduced, the standing task is to map where the vantages part (R1606, R1612): by what each needs, and
where the SHV needs less or wins, at the size measured (R1625, R1627). The physics paper's §13 table has rows for a
read's capacity and its slots bit by bit (BIT, CBU), but none for the cycle's own bookkeeping. VCY asks for each of its
five quantities what the read's route and the carried route each need. It also asks whether they give one answer on
measured data, two routes and one answer (R1615, R1651).

## The two routes

**The read's (SHV).** A slope s ≥ 0. Each pass:
- reads a bit, s ≥ 1 (the tie named: s = 1 goes up);
- hands over, by 2s/(1 − s²) below the corner and ½(s − 1/s) at and above it.

All of it is rational: no root, no transcendental call, no π (OBP, CBU).

**The carried (DHV).** The same reading as an angle φ = arctan s on [0, π/2). The cycle is the angle doubling
φ ↦ 2φ mod π/2, and its bits are the binary digits of u = φ/(π/2). The two are conjugate: with s = tan φ,
2s/(1 − s²) = tan 2φ, and ½(s − 1/s) = −cot 2φ = tan(2φ − π/2). So the DHV's cycle is the doubling map on [0, 1), the
shift on binary digits (classical). The probe checked the conjugacy on five slopes.

## The five quantities, what each route needs (the prediction, set down before the run)

| Quantity | SHV route | DHV route |
| --- | --- | --- |
| A reading's bits | rational maps; no call, no root, no π | one arctangent a reading and a division by π/2; then the shift on u's digits |
| The stretch, one bit a pass | T′(s) = 2(1 + T²)/(1 + s²) varies from point to point; ln 2 is its mean under the Cauchy and its limit along any orbit (the coboundary telescopes); exact per pass only on average | the doubling's derivative is 2 everywhere; ln 2 a pass exactly, pointwise, because the angle chart flattens the weight; paid as a transcendental in the coordinate at every point (R1619) |
| A law's lean at depth m, from data | counts in the 2^m slots the rational digits fix, D_m = m − H(counts); the slots' equality is the exchange's and the doubling's, no π, no total | the same counts, the slots equal angle slots of width π/2^(m+1), an arctangent a point |
| A law's lean at depth m, from its law | the law's CDF at the slot edges, laid from the corner by the undo recursion: a square root an edge a level, no π, no transcendental call | the CDF at tan(jπ/2^(m+1)): π and a tangent at every edge |
| What a pass forgets | under the Cauchy, h(a)/T′(a) = ½h(y): a rational identity says each preimage carries half | under the even angle, each preimage's Jacobian is ½: flat, nothing to prove; the evenness is the chart's |

The reading of the table: the DHV gets one bit a pass and the forgetting for nothing pointwise, because the angle chart
flattens the weight. It pays a transcendental at every point, for every reading. The SHV keeps every step rational and
gets the same two facts as identities that hold under the heat, on average or in the limit. This is the cycle's case of
R1619, π in the coordinate at every point against π at a declared total, and of CBU's slots. Named as a reading.

## Predictions

On the readings already measured, every route's number is computed both ways:
- LIGO segment 1245000000, FDD's arms d = 0 to 4 (cached, sha256 as FDD; about 4.7 million slopes);
- GRC's GBM and BATSE readings A, B, C (sha256 as GRC; about 18,000 slopes).

The SHV's digits come from the tie-named float64 cycle to depth 12, as in FDD and GRC. The DHV's come from
u = arctan(s)/(π/2) in float64 (numpy), bit k = ⌊2^k u⌋ mod 2.

- **V1, one answer on the bits.** Fewer than 10 readings in all have any digit to depth 12 that differs between the
  routes. CBU run 3 found the rational reader 3 to 4 bits deeper than the arctangent, both reaching 38 or more bits, so
  at depth 12 a disagreement needs a reading within about 2⁻³⁸ of an edge. Ties at s = 1 go up on both routes
  (arctan(1)/(π/2) is 0.5 in float64); a disagreement there would count.
- **V2, one answer on the bookkeeping.** For every arm, D̂_m (m = 1 to 8), D̂_6(n) (n = 0 to 4) and Ĥ_1 are identical
  between the routes (the same counts) wherever V1 finds no differing reading. Where an arm has k differing readings,
  each estimate agrees within 2k·log₂(N)/N bits, the most k moved samples can change a plug-in entropy.
- **V3, the cost counted.** Per reading:
  - the SHV's digits make 0 transcendental calls, 0 roots and use no π;
  - the DHV's make 1 arctangent and use π once (the division).

  Counted by wrapping numpy's functions, as BIT and CBU did, over every reading of V1.
- **V4, the stretch, both ways, exact.** On 10⁴ orbits from fair 60-bit words, computed in exact fractions (Python's
  `fractions`) for 30 passes:
  - the SHV's mean log-stretch differs from ln 2 by exactly [ln(1 + s₃₀²) − ln(1 + s₀²)]/30 on every orbit, an
    identity;
  - the DHV's per-pass log-stretch is ln 2 exactly at every pass.

  The SHV's error falls as 1/n with no π; the DHV's is zero with π paid in the chart.
- **V5, the edges' cost, exact.** The Cauchy's slot edges to depth 8 (255 of them) laid by the undo recursion:
  - exact as algebraic numbers in nested square roots, with no π; each edge matches tan(jπ/2⁹) to 10⁻³⁰ (mpmath, 40
    digits);
  - the DHV's edges each need π and a tangent.

  Counted: 254 square roots an edge set built level by level (one a new edge), against 255 tangents and π.

**Kills.**
- **KVA:** V1 or V2 fails. The two routes do not give one answer on the cycle's bits or bookkeeping at float64.
- **KVC:** V3, V4 or V5 fails. The costs are not as the table says.

## What it would and would not show

**It would show** where the vantages part on the cycle, at the size measured:
- the same bits and the same lean, spending and forgetting on 4.7 million measured slopes (two routes, one answer);
- the SHV with no transcendental call;
- the DHV with one arctangent a reading and π.

It would also show that the DHV's pointwise one-bit-a-pass and its flat forgetting are the angle chart's flattening,
paid at every point, where the SHV holds them as identities under the heat. Recorded as rows of §13 (kind N, needs), in
the physics paper, under R1612.

**It would not show** a different number. A difference would be new only under R1598's test, and none is predicted.
The conjugacy, the shift, the angle doubling's exponent and the coboundary are classical. The table is a reading of
where each route pays. The DHV's flattening is not called a flaw: it is what V = H and the angle buy (R1625, R1652).

## Data

- **LIGO** segment 1245000000 as FDD (GWOSC, CC BY 4.0; H1 9cd4d190…, L1 9bf16e37…), cached at `/tmp/bit-cache`.
- **GBM and BATSE** burst positions as GRC (HEASARC; e1212f14…, 82d5e117…).

Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "run vcy"; `python3 runs/vcy/vcy.py`, output `runs/vcy/run1.txt`, the first output `runs/vcy/run1_first.txt`)

**KVA and KVC not killed: V1 to V5 hold**, V5 after a fault in its check was fixed (below), V4 on fewer orbits and
passes than planned. 6,433,933 slopes in 11 arms (LIGO 1245000000 at d = 0 to 4, GBM and BATSE A, B, C), about 15 min.

- **V1, one answer on the bits, held.** 4 readings of 6,433,933 have a digit to depth 12 that differs between the
  routes; every LIGO arm is identical to the last digit.
  - GBM C, 2 readings, at digit 1: s = 0.9999999999999999, float64's tan(45°), one ulp below 1. The slopes read it
    as below the corner, bit 0; the angle route's arctangent rounds it to u = 0.5 exactly and reads bit 1. The tie
    GRC named, met from the other side.
  - BATSE A, 1 at digit 3 (s = 5.027339492125847); BATSE C, 1 at digit 2 (s = 2.4142135623730945, one ulp off
    1 + √2 = tan(3π/8), an edge). Both lie within an ulp of a slot edge, where the angle route's arctangent and π/2
    round differently from the slopes' rational steps.
- **V2, one answer on the bookkeeping, held.** Identical counts, so identical D̂_m, D̂_6(n) and Ĥ_1, in 8 arms; in
  the 3 with a differing reading the largest gap 3.3·10⁻⁴, 3.9·10⁻⁴ and 1.0·10⁻³, inside bounds of 1.1 to 1.3·10⁻².
- **V3, the cost, held.** The slopes' route made no numpy call; the angle route one arctangent a reading (1.0) and π
  once.
- **V4, the stretch, held where computed; the plan's size not reached.** T′(s) = 2(1 + T²)/(1 + s²) on every pass,
  and the product of the stretches 2ⁿ(1 + s_n²)/(1 + s₀²) exactly, on 837 orbits to 12 passes, against the planned
  10⁴ orbits and 30 passes: exact rationals about double their numerators each pass, so the script stopped a pass
  past 200,000 bits and an orbit past 900 s. A fault in the plan's check design (its size was not costed), not in the
  claim; the identity is algebraic and held on every pass computed.
- **V5, the edges, held after a fault in the check was fixed.** The 255 edges to depth 8 by the undo recursion, no π,
  within 9.11·10⁻³⁸ of tan(jπ/2⁹), with 254 square roots, one a new edge. The first output counted 494 and read
  KVC killed: its script rebuilt every old edge again at each level (lo + [1] + hi over the whole list), not the
  level-by-level build the plan named, so its count was of another build. Fixed in the script (each level's new
  edges from the last level's new edges, a root counted once per new edge made) and run again with the prediction
  unchanged; the first output is kept as `run1_first.txt`. Reported: two new edges share their parent's √(1 + x²),
  so 127 distinct roots would do.
- **What it says.** On the read–write cycle the two vantages give one answer: the same bits on 6.4 million measured
  slopes but for 4 readings within an ulp of an edge, the same lean, spending and forgetting. They part in what they
  pay: the slopes' route closes each step rationally, with no call and no π, and holds one bit a pass and ln 2 a
  pass as identities under the heat; the angle doubling gets both pointwise by paying an arctangent a reading and π,
  the chart's flattening. A seam of kind N in the physics paper's §13. Nothing new: the conjugacy and the doubling
  are classical; the table is a reading of where each route pays.
