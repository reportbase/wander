# RTD: a real-time decision, the beam levelled

*Plan, predictions and kills written 15 December 2026, before any script touches data (Claude; Tom: "Write the real
time decision plan.", after R1654, "The balance beam metaphore is good candidate for the mechanism of how the next act of
the play is determined", and R1655). The predictions come from the closed forms below and from `runs/rtd/model.py`
(output `runs/rtd/model.txt`): the turn's weight alone, half-Cauchy slopes drawn, no data. Nothing above the "Runs" line
is edited after a run.*

## The question

R1654 names the balance beam as a candidate mechanism for how the next act is set:
- the read is the tilt, the bit of a K = 2 read, which side of level the paint fell;
- the write moves the pivot toward level, steered by that bit, as a steelyard is levelled, with no quotient formed;
- how far the pivot moves is the mechanism's one choice: halve to lock, a fixed move to follow, a gear for both.

This run puts the three choices side by side as decisions made in real time, on measured streams, against the
record-keeping route (the full-memory median and the carried log mean), and asks three things:
1. **Does one register lock as well as full memory?** The beam keeps a pivot and a step and nothing else. The
   full-memory median keeps every reading so far. *The Balance* §37.2 found them indistinguishable on a simulated Cauchy
   stream; it is a retired bench (R1654), so this is that claim's first run on measured data.
2. **How soon does it decide?** From a cold start five decades off, how many cycles until the pivot is within 0.2 of
   level in ln (about 20% in the scale)?
3. **What does each choice cost when the level moves?** After jumps of one, five and ten decades: the lock cannot
   follow, the fixed move follows slowly, the gear follows fast and pays in steady error.

A reproduction under R1598. The pieces are classical:
- the sign rule settling on the median (Robbins and Monro 1951; the up-and-down method, Dixon and Mood 1948);
- a step shrunk as the sign changes (Kesten 1958). LOCK is its dyadic form;
- a step halved at a reversal and doubled after repeats (PEST, Taylor and Creelman 1967; adaptive delta modulation),
  which is BTL run 3's gear (`plans/btl3-plan.md`). GEAR here is that rule with P = 2, m = 3 and a floor;
- the median's efficiency on the hyperbolic secant law, 8/π² of the Cramér–Rao bound.

What is the series' own is the reading: the three rules are the beam's one choice, the tilt is the cycle's bit, and the
decision is the write.

**The bridge.** As in BTL: the slopes are measured, and the scale is injected. Each cycle's arriving amount is
x_n = V\*_n · s_n, with s_n a measured slope and V\*_n a known schedule. The run holds V\* (R1613), so each rule's error
e_n = ln H_n − ln(V\*_n · m) can be scored, m being the stream's own median slope.

**Bits and calls.** Steps are ln 2 / 2^j, so each move multiplies the pivot by 2^(±2^−j). The multipliers come from a
table built once by repeated square roots (√2, ⁴√2, …; j up to 40, so 40 roots in all). A cycle is then one comparison
(is x above H?) and one multiplication, with no transcendental call and no root. The pivot's exponent is kept exactly as
an integer count of 2^−40 doublings, and the float pivot is checked against it at the end.

## Known beforehand

For half-Cauchy slopes, Y = ln s has the hyperbolic secant law, density 1/(π cosh y), with f(0) = 1/π and Var Y = π²/4
(R1643).
- **The full-memory median** of n readings: variance π²/(4n) in ln, RMS (π/2)/√n (0.157, 0.0497 and 0.0157 at n = 100,
  1000 and 10,000).
- **The log mean**: the same variance, (π²/4)/n. Both sit at 8/π² of the Cramér–Rao bound (BTL plan).
- **A fixed step δ**: steady RMS √(πδ/4), 0.1845 at δ = ln 2/16 (BTL run 1 L5, held within 2%).
- **The model** (`runs/rtd/model.txt`; 2,000 blocks of 10,000; 40 streams of 111,000; seed 20261215):

| rule | RMS at n = 1000 | RMS at 10,000 | over the median at 10,000 | median decide time | steady RMS after jumps | recovery at 1, 5, 10 decades |
| --- | --- | --- | --- | --- | --- | --- |
| MEDIAN (full memory) | 0.0492 | 0.0162 | 1 | 6 | — | — |
| LOGMEAN (carried) | 0.0493 | 0.0163 | 1.006 | — | — | — |
| LOCK | 0.0521 | 0.0170 | 1.049 | 21 | none recovers | none within 3,000 cycles |
| GEAR | 0.1268 | 0.1241 | 7.66 | 30 | 0.1275 | 96, 37, 53 (single jumps 5–95%: 19–234, 29–176, 46–220) |
| FIX (δ = ln 2/16) | 0.1853 | 0.1850 | 11.4 | 310 | 0.1860 | 93, 310, 574 |

**Why LOCK nearly matches full memory.** Its step halves each time the count of flips doubles. Near level a flip comes
about every other cycle, so the step goes as about 2 ln 2/n. That is near the optimal sign-rule gain π/(2n) (BTL plan),
which reaches the median's own variance. Once locked, the step is too small to follow a move: after 3,000 cycles it is
near ln 2/2048, and ten decades would take about 50,000 cycles.

**Why the gear's one-decade recovery is slower than its ten-decade one.** At rest its step sits near the floor
(ln 2/64). A small jump grows the step more slowly, because the run of same-side bits that doubles it starts from
closer to level.

## The rules

| rule | step | memory kept in the write |
| --- | --- | --- |
| FIX | ln 2/16, always | none |
| LOCK | ln 2 / 2^⌊log₂(1 + flips)⌋, from ln 2 | the flip count |
| GEAR | from ln 2/16: halved on a flip (floor ln 2/64), doubled after 3 repeats in a row (cap ln 2) | the step and a repeat count |
| MEDIAN | none: the median of every x so far | every reading |
| LOGMEAN | none: the mean of ln x so far | a sum and a count; one ln a cycle |

A flip is a bit different from the last one. A tie (x = H exactly) reads as above, as the cycle's tie goes up (VCY).

## The data

**BIT run 1's slopes**, loaded by BIT's own loaders, taken by name from `runs/bit/bit.py` as BTL did:
- **LIGO** 1258000000: s = |L1/H1|, sample by sample on whitened strain, 2,080,768 slopes. One detector against the other.
- **KiDS-450 G9**: s = |e₂/e₁|, 597,661 slopes. A galaxy's two ellipticity components.

These are two tippings that are not weights (R1655). Both streams are shuffled with a fixed seed. In time order the run
is reported, not predicted.

**P1, the stationary part.**
- Blocks of 10,000: 208 for LIGO, 59 for KiDS.
- Each block has its own scale V\* = 10^u, with u uniform in [−5, 5], to show the run is scale-free. Its start H₀ is
  V\*·10^(±5), the sign alternating by block.

**P2, the jumps**, as BTL's track 2:
- one shuffled stream of 111,000 per dataset;
- after 3,000 cycles to settle, jumps of [+1, −1, +5, −5, +10, −10] decades, six times each, 3,000 cycles apart.

## Predictions

The bands come from the model at the data's own sizes: the 1st to 99th percentile over 40 replicates (`model.txt`,
"Bands for the data").

- **D1, one register locks as full memory does.** LOCK's RMS over MEDIAN's at n = 10,000 lies within 1.023–1.090 on
  LIGO and within 0.944–1.112 on KiDS. *The Balance* §37.2's claim, on measured data.
- **D2, the full-memory median is the referee it should be.** MEDIAN's RMS at n = 10,000, over (π/2)/100, lies within
  0.867–1.094 (LIGO) and 0.850–1.145 (KiDS). LOGMEAN's is within 5% of MEDIAN's on both.
- **D3, the decision comes fast with a lock or a gear, slowly with a fixed move.** The median over blocks of the first
  cycle with |e| < 0.2, from five decades off, lies within:

  | rule | LIGO | KiDS |
  | --- | --- | --- |
  | LOCK | 21–25 | 21–26 |
  | GEAR | 27–31 | 26–34 |
  | FIX | 307–312 | 304–316 |

  Reported, no prediction: MEDIAN, which reads the amounts and so has no start (model median 6).
- **D4, locking and following trade.**
  - LOCK recovers from none of the 36 jumps within 3,000 cycles.
  - FIX's median recovery over each size's 12 jumps lies within 79–106, 297–332 and 558–593 cycles (1, 5, 10 decades),
    and its steady RMS within 5% of 0.1845.
  - GEAR's median recovery lies within 39–181, 32–120 and 48–120, and its steady RMS within 10% of 0.1275.
  - Reported, no prediction: MEDIAN with all its history, which must outweigh the old level's readings before it
    recovers.
- **D5, the cost.**
  - Per cycle, FIX, LOCK and GEAR make 0 transcendental calls and 0 square roots: one comparison and one multiplication.
  - The table costs 40 square roots, once.
  - LOGMEAN makes 1 logarithm a cycle. MEDIAN keeps n readings and inserts each with about log₂ n comparisons.
  - Each beam's float pivot agrees with its exact exponent count to 10⁻⁹ in ln H at the end.

**Kills.**
- **KRA:** D1 or D2 fails. One register does not lock as full memory does on measured streams, or the referee is not
  what the law says.
- **KRB:** D3 or D4 fails. The beam's choices do not trade as the law predicts.
- **KRC:** D5 fails. The costs are not as stated.

A known risk, named and not widened for: KiDS's 553 exact ties at s = 1 put mass at the median, which a sign rule reads
and a mean does not (BTL run 1, L3, KiDS 0.898). It could move LOCK on KiDS low in D1.

## What it would and would not show

**It would show**, at the size measured, that the beam's one choice decides how a next act is set in real time:
- **a lock** matches the full record's estimate with one register and decides in about twenty cycles, but cannot follow
  a move;
- **a fixed move** follows a move, slowly;
- **a gear** decides and follows fast and pays a steadier error;
- **all three** make no transcendental call and keep no record, on two measured tippings that are not weights.

Where it holds, the next act is set by one bit and a small state, not by a total. That is R1654's candidate mechanism,
measured as a decision.

**It would not show** that the next act *is* so set: R1654 stays a candidate and a picture. Nor would it show anything
new about the rules, which are classical (Robbins–Monro, Kesten, PEST). The gear's recoveries overlap BTL run 3's, which
had its own predictions; this run sets the gear beside the lock and the full record as one choice, it does not replace
BTL.

## Data

- **LIGO** H1 and L1 1258000000 (GWOSC, CC BY 4.0; sha256 as BIT run 1, H1 `1de4aa92…`, L1 `80c78cc6…`).
- **KiDS-450 G9** rows 0–599,999 (sha256 `91d89ea8…`).

Both are cached at `/tmp/bit-cache`. Nothing large is committed.

## Runs

### Run 1 (15 December 2026; Tom: "Run rtd"; `runs/rtd/rtd.py`, `runs/rtd/run1.txt`)

KRA killed (D2, on KiDS's log mean), KRB killed (D4, three recoveries just outside their bands), KRC not killed. D1, D3
and D5 held.

- **D1 held.** LOCK over MEDIAN's RMS at n = 10,000: 1.030 on LIGO (band 1.023–1.090), 1.056 on KiDS (0.944–1.112). One
  register held within 3% and 6% of the full record on measured data, both tippings.
- **D2 failed on KiDS.** MEDIAN over (π/2)/100: 1.010 (LIGO) and 0.978 (KiDS), both in band; LOGMEAN over MEDIAN 0.982
  on LIGO, but 1.068 on KiDS, past the 5% allowed. The carried log mean is the worse estimator on KiDS's 59 blocks; the
  band was too narrow for 59 blocks or KiDS's log spread, not tested here.
- **D3 held**, two at an edge. Median decide times from five decades off: LOCK 21 and 24, GEAR 31 and 26, FIX 310 and
  316 (LIGO, KiDS). MEDIAN, reported: 6 on both.
- **D4 failed.** LOCK recovered from none of the 36 jumps on either dataset, as predicted. FIX: LIGO 90, 302, 556 (the
  10-decade median 2 below 558), KiDS 107, 313, 561 (the 1-decade median 1 above 106); steady RMS 0.1853 and 0.1830,
  both within 5% of 0.1845. GEAR: LIGO 36, 38, 71 (the 1-decade median 3 below 39), KiDS 175, 78, 56, all in band;
  steady RMS 0.1219 and 0.1187, both within 10% of 0.1275. Every miss is the beam doing as expected, by a few cycles,
  against bands drawn from a model's 5–95% range of medians; the kill stands. MEDIAN with all history, reported: |e| at
  the end of each 3,000-cycle window had median 1.57 and was never below 0.2.
- **D5 held.** Inside the beams' loops (6,240,000 beam-cycles on LIGO, 1,770,000 on KiDS, and P2's): no ln, exp, root,
  arctangent, tangent or power, counted by wrapping numpy's and math's. The table cost 40 square roots, once. The float
  pivot agreed with its exact count of 2^−40 doublings within 1.1·10⁻¹³ in ln H (P1) and 5.9·10⁻¹³ (P2, against the
  scored error).
- **Time order, reported:** LOCK over MEDIAN 1.029 (LIGO) and 1.183 (KiDS); LIGO's MEDIAN 1.70 times the shuffled law's
  RMS (the stream not stationary at 10,000 cycles, as FDC found); decide times as shuffled within a few cycles.

What it shows, at the size measured: the beam's one choice sets what a real-time decision costs. A lock (one register,
no call) matched the full record within 3 to 6% and decided in about 22 cycles but never followed a jump; a fixed move
followed at a pace set by the jump's size; a gear followed in tens to hundreds of cycles and paid a steady error seven
to eight times the lock's. The kills are bands drawn too narrow, not a different behaviour; a re-run with wider bands
would be a new run with its own prediction.

### Run 2: the prediction (15 December 2026; Tom: "Rtd 2"; written before run 2's data were read)

Run 1's kills stand. Run 2 asks whether they were bands drawn too narrow or a real departure from the law, with new
bands set by one stated rule and on slopes run 1 did not see. Its script is `runs/rtd/rtd2.py`, run 1's with these
changes only; its bands are `runs/rtd/model2.py` and `model2.txt`.

- **The rule for every band:** the 0.5th to 99.5th percentile over 1,000 replicates of the exact law at the data's own
  sizes (run 1 used the 1st to 99th over 40, nearly the extremes, and a round 5% for the log mean). With about thirty
  banded numbers, one falling out by sampling alone has a chance of about a quarter even if the law were exact; a single
  narrow miss is read with that said.
- **The data:** LIGO segment 1245000000 (FDD's hashes, H1 `9cd4d190…`, L1 `9bf16e37…`), loaded by BIT's loader with only
  the segment and hashes changed; KiDS G9 as in run 1, reshuffled with seed 20261217 and new scales. LIGO is fresh; KiDS
  repeats run 1's slopes in a new order, so it tests whether run 1's KiDS misses were the draw.
- **D1:** LOCK/MEDIAN at n = 10,000 within 0.988–1.111 (LIGO), 0.944–1.190 (KiDS).
- **D2:** MEDIAN over (π/2)/100 within 0.868–1.122 and 0.764–1.221; LOGMEAN/MEDIAN within 0.893–1.134 and 0.797–1.289.
- **D3:** median decide times: LOCK 21–24 and 20–26, GEAR 26–31 and 26–39, FIX 306–314 and 302–320 (LIGO, KiDS).
- **D4:** LOCK recovers from none of the 36 jumps. FIX's median recovery 76–114, 294–331, 558–594 (1, 5, 10 decades),
  steady RMS 0.1789–0.1940. GEAR's 31–172, 32–131, 48–142, steady RMS 0.1182–0.1376. Both datasets.
- **D5:** as run 1: no transcendental call or root a cycle, 40 roots once, the float pivot within 10⁻⁹ of its count.
- **Kills:** KRA, KRB, KRC as run 1. Named before the run: run 1's LIGO FIX 10-decade median (556) lies below the new
  band's floor too (558; the floor of a ten-decade climb at ln 2/16 a step is 532 cycles with no wrong bit), so if
  1245000000 does the same, that is a departure from the law in how often the far tail reads the wrong side, not a band
  drawn too narrow.

### Run 2 (15 December 2026; Tom: "Rtd 2"; `runs/rtd/rtd2.py`, `runs/rtd/run2.txt`)

KRB killed (D4, by one number), KRA and KRC not killed. D1, D2, D3 and D5 held on both datasets; D4 held on KiDS and
failed on LIGO 1245000000 by FIX's steady RMS alone.

- **D1 held.** LOCK/MEDIAN 1.038 (LIGO 1245000000) and 1.091 (KiDS, reshuffled).
- **D2 held.** MEDIAN over (π/2)/100 1.000 and 0.906; LOGMEAN/MEDIAN 0.974 and 1.098. Run 1's KiDS log mean (1.068) is
  inside the new band: its kill was the round 5%, narrower than the model's own spread (±11% at 208 blocks, ±25% at 59).
- **D3 held**, three at an edge: LOCK 21 and 26, GEAR 31 and 26, FIX 308 and 312.
- **D4 failed on LIGO, by one number.** LOCK followed none of 36 jumps on either. FIX's recoveries were in band on both
  (LIGO 91, 311, 569; KiDS 96, 306, 562), and its steady RMS 0.1852 on KiDS; on LIGO it was 0.1776, below the floor
  0.1789. GEAR in band on both (recoveries 56, 36, 54 and 83, 60, 63; steady 0.1199, 0.1280). The miss is 0.7% past a
  99% band, one of about thirty banded numbers; by chance alone one such miss was about a quarter likely. The kill
  stands. The named risk did not come: the 10-decade recovery on fresh LIGO was 569, inside the band, so run 1's 556 was
  the draw, not the far tail.
- **D5 held.** No call or root inside the loops; the float pivot within 4.7·10⁻¹³ of its count.
- **Time order, reported:** LIGO 1245000000's MEDIAN 2.27 times the shuffled law's RMS at 10,000 (the slow changes of
  loudness FDC named), LOCK/MEDIAN 1.005; KiDS as run 1.

What run 2 shows: run 1's kills were bands set too narrow. With bands set by a stated rule, the beams behave as the
exact law says on fresh LIGO and on KiDS reshuffled, to one number in about thirty, which falls 0.7% outside. The trade
stands as run 1 read it: the lock matches the record (4% and 9% here) and decides in 21 to 26 cycles but never follows;
the fixed step follows at a pace set by the jump; the gear follows in tens of cycles and pays a steady error about eight
times the lock's.
