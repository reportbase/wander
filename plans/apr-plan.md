# APR: the read–write cycle at K = 4, its pivot and its aperture

*Plan, predictions and kills written 19 December 2026, before any script on the data below and after the band
(`runs/apr/band.py`, simulated streams only, R1668) (Claude; Tom: "is this helpful to the read write thesis", of QRT, then
"what do you prefer", then "yes", to planning the true K = 4 cycle instead). Nothing above the "Runs" line is edited
after a run.*

## The question

BTL ran the cycle at K = 2 on a stream of arriving amounts. One read (near or far of the corner) gave one bit, and one
write moved the pivot one fixed step. The pivot settled on the stream's median, and after a jump of the scale it
crept back at one step a cycle: the slew limit, ten decades in about 490 cycles. QRT, planned and set aside, added two
more loops for the spread. That was BTL three times over, not the cycle.

APR runs the cycle itself at K = 4. Each act is one read, one write and the handover:
- **The read.** It lays four slots about the pivot H. Their edges are H/E, H and H·E, with E = (√2 + 1)^β. At β = 1
  these are the stage's equal-heat edges, H(√2 − 1), H, H(√2 + 1), roots only. The arriving amount x is read by two
  comparisons (log₂ K reads at K = 2, BYS's second route). The first is x > H, the side. The second is x > H·E or
  x > H/E, near or far.
- **The write.** It keeps one slot of the four: two bits.
- **The handover.** The next read is laid from the kept slot. The pivot moves one step toward the kept side, a step
  measured in the layout's own unit (δβ in ln). The aperture opens a notch when the kept slot is far and closes one when
  it is near (β = ρ^z, z a counter).

The cycle's state is the pivot and the aperture. The question is whether that state, and nothing added to it, holds
what the stream is like:
- where it lies (the pivot, at the median);
- how wide it is (the inner edges, at the median plus and minus the stream's median absolute deviation of ln x);
- what the record of kept slots carries that the layout does not.

It is measured against the double vantage's running referees, on measured streams whose scale and spread jump.

R1696: the stream goes through the read's machinery (equal-heat slots, two bits, the next read laid from the write)
and the run measures what is held, kept and paid against the double vantage's route. One stream is not Cauchy paint:
LIGO's whitened amplitudes, close to half-normal. On it the cycle keeps the stage's constants unchanged (R1695). Each
tracker is judged against its own target from the stream's own full scan, never against the stage's.

**A reproduction under R1598.** The machinery is known in pieces:
- The cycle on ln x is Jayant's adaptive quantizer with a one-word memory (1973): a two-bit quantizer whose step is
  multiplied up after an outer level and down after an inner one, as in adaptive delta modulation and ADPCM.
- Steps that grow when the sign keeps telling the same story are Kesten's accelerated stochastic approximation (1958)
  and the PEST staircase (Taylor and Creelman 1967).
- The median absolute deviation is a classical spread (Hampel 1974).
- The double vantage's pair of referees, a running mean and a running mean deviation, is Jacobson's round-trip
  estimator (1988).

What the run adds to the series is the cycle stated as the thesis states it: the stage's K = 4 slots, a two-bit write,
the next read laid from it. It is run scale-free on measured streams against fair referees, with every band sized by
simulation before the data are read.

## Known beforehand

- **At rest, both bits are even.** The pivot rests where the side bit is even, at the median. The aperture rests where
  the near/far bit is even, so the inner edges lie at the median ± the median absolute deviation of ln x.
  - On the stage's own paint, that deviation is ln(√2 + 1), so the cycle rests at β = 1: the equal-heat slots, each
    kept a quarter of the time.
  - On paint spread by a power γ about the median, it rests at β = γ.
  - On skewed paint, each bit stays even but the four slots are not: the record carries the skew that the layout,
    symmetric about the pivot, does not.
- **The wander** (small steps, classical approximation).
  - *The aperture.* The near/far bit's probability falls with ln β at rate D = 2a·f_Y(a). Under the stage,
    a = ln(√2 + 1) and f_Y(a) = 1/(π√2), so D = 0.3968. The notch is ρ = e^{δ_z}, and Var(ln β) = δ_z/(4D).
    Matched to BTL's time constant τ = π/(2δ) = 30.86 (δ_z = 1/(2Dτ) = 0.0409), the relative spread error is
    √(1/(8D²τ)) = 0.160. That is the median absolute deviation's own efficiency, as BTL's 1-bit loop met the median's.
    The band's simulation gives 0.163.
  - *The pivot.* Its steps are δβ in ln, so its wander is β√(πδ/4). Measured in the aperture's units, it is the same
    at every spread.
  - *Scale-free.* Both errors, in the layout's own units, should not depend on γ. This is the contrast with QRT, whose
    fixed step made the relative error grow as 1/√γ on narrow spreads.
- **The double vantage's referees** are constant-gain means of ln x and of |ln x − μ| at the same τ (g = 0.0324). Their
  relative errors are flat in γ too, at 0.119 on the stage's paint. The cycle should pay √(0.794/0.407) ≈ 1.40 for
  reading the deviation by a sign instead of a size: the median absolute deviation against the mean absolute deviation,
  under the stage. The band's simulation gives 1.36.
- **After a jump of scale,** BTL's fixed step slews linearly in decades. In the cycle, every far read opens the
  aperture, so the pivot's step grows geometrically while the paint lies off to one side. The scale's slew is then
  logarithmic in decades, as the log filter's is, and the aperture closes again once the pivot is back.
- **BTL's data matched these simulations.** Its run 1 (killed by its hand-derived jump predictions) measured the 1-bit
  loop at 262 and 491 cycles for five and ten decades on LIGO and the log filter at 118 and 133. The band below
  simulates 264, 489, 114 and 137 for the same trackers.

## Design

**Data.** Three streams, as QRT planned them, cached outside the repository (BIT_CACHE):
- *LIGO slopes:* BIT run 1's 2,080,768 slopes |L/H|, whitened as FWD and IQR-scaled. They are read by
  `runs/bit/bit.py`'s `ligo()`, taken unchanged by name as BTL did; sha256 as FWD run 2.
- *KiDS slopes:* BIT run 1's 597,661 slopes |e₂/e₁| from KiDS-450 G9, read by its `kids()`; sha256 as ISO run 2.
- *LIGO |H|:* the absolute values of the same whitened, IQR-scaled H1 series that `ligo()` builds, from the same files,
  hashes and lines, with exact zeros dropped.

Each stream is shuffled once by a seeded permutation (seed 20261213, BTL's). Each tracker's target comes from the full
scan of the whole shuffled stream:
- m, its median;
- D₀, the median of |ln s − ln m|;
- M₀, the mean of ln s;
- A₀, the mean of |ln s − M₀|.

The cycle and the referees are `runs/apr/cycle.py`, the same lines the band ran. Matching is BTL's: δ = 0.0509,
g = 0.0324, and δ_z = 0.0409 at the same τ. The cycle starts at H = m and z = 0, the stage's equal-heat layout. The
tables T[z] = exp(δβ_z) and E[z] = (√2 + 1)^{β_z} cover z from −150 to 150 and are made once, before the stream.

- **Track A, the spread jumping.**
  - *Stream:* the first 108,000 samples of the shuffled stream, in 36 segments of 3,000 cycles. Each segment carries
    x = m(s/m)^γ, the median kept and every log spread times γ, with γ running 1, 4, 1, 16, 1, ¼ six times.
  - *Steady error, per γ,* the RMS over cycles 1,000 to 3,000 of each segment:
    - the cycle's relative spread error, ln(β ln(√2 + 1)/(γD₀));
    - the double vantage's relative spread error, ln(a/(γA₀));
    - their ratio;
    - the ratio of their location errors (ln H − ln m against μ − ln m − γ(M₀ − ln m)).
  - *The record:* the shares of the four kept slots over cycles 1,000 to 3,000, per γ.
  - *Recovery:* per jump kind, the median over its six jumps of the first cycle whose relative spread error is under
    0.25.
- **Track B, the scale jumping** (BTL's Track 2):
  - *Stream:* x = V\*s, with ln V\* stepping ±1, ±5 and ±10 decades, `[+1, −1, +5, −5, +10, −10] × 6`, 3,000 cycles
    apart, 111,000 cycles in all.
  - *Trackers:* the cycle, BTL's fixed-step 1-bit loop and the log filter. The pivot and the 1-bit loop are scored
    against ln(V\*m), the log filter against ln V\* + M₀.
  - *Scores:* the steady RMS over cycles 1,000 to 3,000 after each jump, and the median recovery to |e| < 0.2 at each
    size.
- **Counts.** What each tracker does a cycle, from its lines, and the range of the aperture's counter over both tracks.
- **Reported, no prediction:** both tracks on LIGO's slopes in time order. Whitened samples are close to, but not
  exactly, independent.

**The band** (R1668). `python3 runs/apr/band.py` was run on 19 December 2026, before any data were read. Its outputs,
`runs/apr/band.txt` and `band.json`, are hashed with the scripts in `runs/apr/band-sha256.txt`, and a second run
reproduced all four hashes. It runs the same cycle and referees on simulated streams: half-Cauchy (|z₁/z₂|) for the two
slope streams and half-normal (|z|) for |H|, 200 replicates of each track. Each band below is the simulation's 0.5% to
99.5% points across replicates, widened for the data's departure from the model:
- by 10% at each end (×0.9 below, ×1.1 above) for errors and their ratios;
- by 20% for recoveries;
- by 0.01 for slot shares.

Medians are in brackets.

## Predictions

On the three streams, shuffled (LIGO slopes; KiDS slopes; LIGO amplitudes):

- **P1 (the spread, held at every width).** Track A, the cycle's steady relative spread error:

  | γ | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | 0.140 to 0.187 (0.163) | 0.139 to 0.186 (0.162) | 0.140 to 0.188 (0.163) |
  | 4 | 0.135 to 0.192 (0.162) | 0.136 to 0.192 (0.162) | 0.133 to 0.195 (0.163) |
  | 16 | 0.132 to 0.193 (0.162) | 0.133 to 0.195 (0.163) | 0.135 to 0.193 (0.163) |
  | ¼ | 0.134 to 0.195 (0.162) | 0.133 to 0.198 (0.162) | 0.136 to 0.195 (0.163) |

- **P2 (the double vantage's, flat too).** Track A, the referees' steady relative spread error:

  | γ | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | 0.102 to 0.137 (0.119) | 0.102 to 0.139 (0.120) | 0.109 to 0.148 (0.128) |
  | 4 | 0.099 to 0.145 (0.120) | 0.101 to 0.145 (0.120) | 0.104 to 0.155 (0.128) |
  | 16 | 0.096 to 0.146 (0.119) | 0.099 to 0.143 (0.120) | 0.104 to 0.154 (0.127) |
  | ¼ | 0.099 to 0.144 (0.119) | 0.099 to 0.146 (0.119) | 0.101 to 0.154 (0.128) |

- **P3 (the price of a sign, the same at every width).** The ratio of the two:

  | γ | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | 1.16 to 1.58 (1.36) | 1.16 to 1.58 (1.36) | 1.07 to 1.48 (1.27) |
  | 4 | 1.10 to 1.65 (1.35) | 1.10 to 1.64 (1.36) | 1.03 to 1.56 (1.27) |
  | 16 | 1.10 to 1.63 (1.35) | 1.08 to 1.63 (1.36) | 1.03 to 1.58 (1.28) |
  | ¼ | 1.11 to 1.68 (1.36) | 1.10 to 1.65 (1.36) | 1.05 to 1.58 (1.28) |

- **P4 (the location, tied at every width).** The cycle's steady location error over the log filter's:

  | γ | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | 0.87 to 1.17 (1.02) | 0.88 to 1.18 (1.02) | 0.88 to 1.19 (1.03) |
  | 4 | 0.85 to 1.22 (1.02) | 0.84 to 1.22 (1.02) | 0.86 to 1.26 (1.03) |
  | 16 | 0.86 to 1.21 (1.03) | 0.84 to 1.21 (1.02) | 0.86 to 1.24 (1.03) |
  | ¼ | 0.84 to 1.21 (1.02) | 0.83 to 1.22 (1.02) | 0.84 to 1.25 (1.03) |

- **P5 (the spread's recovery).** Track A, median recovery in cycles, the cycle against the double vantage:

  | jump | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | to 4 | 33 to 94 (57); 21 to 74 (38) | 30 to 98 (56); 20 to 67 (37) | 31 to 85 (54); 20 to 74 (40) |
  | 1 from 4 | 29 to 80 (49); 46 to 97 (68) | 31 to 85 (48); 46 to 95 (68) | 26 to 74 (45); 47 to 112 (72) |
  | to 16 | 66 to 136 (97); 26 to 82 (44) | 67 to 142 (96); 25 to 86 (46) | 62 to 138 (94); 24 to 86 (47) |
  | 1 from 16 | 58 to 124 (82); 87 to 158 (120) | 58 to 118 (83); 87 to 160 (120) | 56 to 113 (80); 89 to 173 (127) |
  | to ¼ | 30 to 83 (50); 45 to 99 (68) | 32 to 82 (50); 43 to 96 (69) | 28 to 67 (46); 50 to 110 (72) |
  | 1 from ¼ | 32 to 103 (56); 17 to 70 (38) | 32 to 98 (58); 15 to 72 (39) | 33 to 100 (54); 19 to 78 (39) |

- **P6 (the record).** Track A, the shares of the four kept slots (far low, near low, near high, far high), at every γ:
  - on both slope streams, each slot from 0.231 to 0.268 (0.250);
  - on the amplitudes, 0.270 to 0.307 (0.288), 0.197 to 0.233 (0.215), 0.266 to 0.304 (0.285) and 0.193 to 0.230
    (0.212).

  On even paint the record is even. On the amplitudes' skewed paint it is not: it holds what the layout does not.
- **P7 (the steady location, BTL's tie again).** Track B, steady RMS:

  | tracker | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | the cycle | 0.179 to 0.232 (0.205) | 0.178 to 0.234 (0.206) | 0.127 to 0.167 (0.146) |
  | the 1-bit loop | 0.175 to 0.229 (0.202) | 0.175 to 0.230 (0.202) | 0.151 to 0.197 (0.174) |
  | the log filter | 0.175 to 0.229 (0.201) | 0.173 to 0.229 (0.202) | 0.124 to 0.163 (0.142) |

- **P8 (the slew lifted).** Track B, median recovery in cycles at 1, 5 and 10 decades:

  | decades | LIGO slopes | KiDS slopes | LIGO amplitudes |
  | --- | --- | --- | --- |
  | 1 | cycle 36 to 92 (56); 1-bit 53 to 118 (79); log 42 to 97 (66) | cycle 36 to 87 (56); 1-bit 53 to 118 (80); log 44 to 97 (67) | cycle 38 to 84 (57); 1-bit 45 to 94 (64); log 48 to 104 (69) |
  | 5 | cycle 56 to 112 (77); 1-bit 199 to 338 (264); log 82 to 166 (114) | cycle 56 to 107 (76); 1-bit 200 to 350 (263); log 82 to 156 (114) | cycle 60 to 110 (82); 1-bit 188 to 312 (247); log 86 to 160 (119) |
  | 10 | cycle 67 to 119 (90); 1-bit 382 to 608 (489); log 99 to 185 (137) | cycle 67 to 118 (90); 1-bit 379 to 608 (490); log 98 to 181 (136) | cycle 74 to 124 (96); 1-bit 370 to 582 (473); log 103 to 184 (139) |

  So the cycle recovers ten decades in about a fifth of the 1-bit loop's time, and faster than the log filter.
- **P9 (the counts).**
  - *The cycle:* two comparisons a cycle, two table entries looked up by the aperture's counter, one multiplication or
    division of the pivot and two to lay the outer edges. No transcendental call and no root a cycle. The tables'
    903 calls (three of 301 entries) are made once, before the stream.
  - *The counter:* the aperture's z stays within −70 to 95 on every stream and track, a counter of 8 bits.
  - *The double vantage:* one ln a cycle, and an absolute value.

**Kill KAP.** The run's claim is that the K = 4 cycle's own state holds the stream's spread as well as its location, at
every width, and lifts BTL's slew limit. It is killed if P1 fails at any γ, or P8 fails for the cycle at five or ten
decades, on any of the three streams. P2 to P7, the rest of P8 and P9 are each killed alone if outside their bands, and
recorded so.

## What it would show

**If P1, P4 and P8 hold.** One read in the stage's four slots, a two-bit write and the next read laid from it hold
where a measured stream lies and how wide it is, with no float in the state:
- at every width, on Cauchy paint and on paint that is not;
- with the stage's constants;
- at a cost fixed by K;
- recovering from ten decades as fast as the double vantage's filter, where K = 2 crept.

The second bit is what does it: near or far sets the next read's aperture.

**If P3 holds,** the price of reading the spread by a sign is about a third more error than reading it by a size,
the same at every width.

**If P6 holds,** the record of kept slots is even on even paint and carries the skew of skewed paint: the layout holds
location and spread, the record what is left.

All of this is a reproduction of Jayant's adaptive quantizer and its relatives, read as the cycle, not a new result.

## Runs
