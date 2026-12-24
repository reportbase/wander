# CFK: a cycle finding its own K

24 December 2026. Tom: "back to the cycle"; "plan the cycle finding its own K". The code was checked free first: no
`plans/cfk-plan.md`, no `runs/cfk/`, no "CFK" in SPN or `docs/files.md`. Held with R1809, not ruled; nothing in the
paper rests on it.

## The question

A cycle that reads the thing again, one bit finer than it wrote and about the kept slot's middle, tells exactly
whether its last write held (`plans/written-levels.md`, "A cycle's own leftover"; `runs/written-levels/leftover.py`).
So a cycle can count its own misses with nothing outside comparing. Can it find the K its writes need from that count
alone? Tom, of aggregates (R1804): "aggregatsions must discover a J that is small enough that makes larger
aggregations even possible."

## The argument, written before the script

The thing is a composed whole, as in snapped headings: m parts, each turn kept at the parts' K and composed, the whole
kept at the whole's K, Kw. Each act a new whole is written and read again at 2Kw about the kept middle; the leftover
lying in a slot by home is a hold, else a miss. The cycle moves its K by its own count: after a miss one step finer,
after a hold a quarter step coarser (a step a quarter of a bit, a factor 2^(1/4)). Such a staircase settles where
misses are a fifth of the acts, the rule's ratio 1/(1 + 4), and that criterion is the rule's, set by the steps, not
the world's: the up-and-down method is classical (Levitt 1971, a transformed staircase in psychophysics; Robbins and
Monro 1951 for stochastic approximation), not searched further.

Where it settles follows from the held chain (R1804, `plans/written-levels.md`): composed parts carry m·J, the whole's
error a sum of m lumpings of width w_p, so its spread is √m · w_p/√12; for a spread small against the whole's slot w_w
a write misses with chance about √(2/π) · √m · (w_p/w_w)/√12 = 0.230 √m · Kw/Kp. A fifth missed gives
Kp ≈ 1.15 √m · Kw, the held 1.16; a tenth gives about 2.3 √m · Kw: the constant goes as 0.23 over the miss rate, the √m
not. Turned round, with the parts' K fixed by the thing and the whole's K the one moved (coarser after a miss, finer
after a hold), the cycle finds Kw ≈ Kp / (1.16 √m): K flows up, the whole's K found from the parts'.

## Measured

Python, numpy, floats (K moves through whole numbers that share no common multiple). Turns even within a third of a half
turn either way, as `snap-path.html`. 4,000 acts a setting, five seeds; the K found is the geometric mean of the K used
over the last 2,000 acts, then the mean of the five. Each act the cycle's own count (the leftover by home at 2Kw) is
also set against the true slot.

## Predictions

- **F1.** Parts' K moved, a fifth: for m = 4, 16, 64, 256 and Kw = 8 and 16, the K found is within 10% of 1.16 √m · Kw.
- **F2.** The K found grows as √m: the slope of log K against log m (m = 4 to 256) lies between 0.45 and 0.55, at each Kw.
- **F3.** Parts' K moved, a tenth (a ninth of a step coarser after a hold): the K found over √m · Kw is within 15% of 2.3,
  every m and Kw of F1.
- **F4.** The whole's K moved, the parts' fixed at 64, a fifth: for m = 4, 16, 64, the Kw found is within 15% of
  64 / (1.16 √m).
- **F5.** In every act of every setting the cycle's own count agrees with the true slot (an identity, by
  `leftover.py`; a check of the script, not of the argument).

## Kills

F1 or F2 killed: the cycle does not find the held rule's K from its own count. F3 killed: the constant does not go as
0.23 over the miss rate (the linear law fails). F4 killed: K does not flow up when the whole's K is the one found.

## Runs

### Run 1 (24 Dec 2026)

`python3 -I runs/cfk/cfk.py | diff - runs/cfk/run1.txt` (a few seconds). All five held.

- **F1 held.** At a fifth the K found over √m · Kw was 1.245, 1.200, 1.216, 1.234 at Kw = 8 and 1.263, 1.230, 1.205,
  1.163 at Kw = 16 (m = 4, 16, 64, 256), within 9% of 1.16, every one above it.
- **F2 held.** The slope of log K against log m: 0.499 and 0.481 at a fifth, 0.510 and 0.491 at a tenth.
- **F3 held.** At a tenth the constant was 2.305 to 2.479, within 8% of 2.3: halving the miss rate doubled it, the √m
  unchanged.
- **F4 held.** The parts' K fixed at 64, the whole's K found was 26.1, 13.2, 6.5 for m = 4, 16, 64, against 27.6, 13.8,
  6.9: 0.94 to 0.96 of 64 / (1.16 √m).
- **F5 held.** The cycle's own count agreed with the true slot in all 380,000 acts.

**What it shows.** A cycle that reads the thing again one bit finer finds the K its writes need from its own count, with
nothing outside comparing: the parts' K about 1.2 √m times the whole's at a fifth missed, about 2.4 √m at a tenth, and,
with the parts' K fixed, the whole's K at about Kp / (1.2 √m), K flowing up. The √m is the composition's (R1804) and
comes out of every setting; the constant is the criterion's, set by the staircase's steps, going as about 0.23 over the
miss rate. The found constants run 4% to 9% above the linear law's 1.15 and 2.3, as a staircase settling on the K it
uses rather than the K that gives the rate exactly would (not checked). Classical as a method (Levitt 1971; Robbins and
Monro 1951); what is the series' is the count: the cycle's own next read is the comparer, so a cycle needs no comparer
outside it to find its K, but it needs a criterion, and the criterion is still chosen.


### Run 2: predictions (24 Dec 2026, Tom, of handing the criterion down a nest of cycles: "yes"; written and committed before the run)

**The question.** Run 1 found each K from the cycle's own count, at a criterion chosen. In a nest, can a level's
criterion be found from the level above, so that only the top's is chosen?

**The nest.** Three levels. The parts: m₁ turns, each kept at the parts' K₁, fixed (the thing's). The middles: each of
m₁ parts composed, kept at the middles' K₂. The whole: m₂ middles' kept values composed, kept at K₃ = 8, fixed, with
its criterion q₃ chosen (a fifth or a tenth): the top, the one. Two cycles, each moved by its own count only (the
leftover read one bit finer about the kept middle):
- **the middles' cycle** moves K₂ by the middles' own counts, finer after a hold and coarser after a miss (K flowing up
  from the parts' K₁), at its criterion q₂: a step coarser after a miss, q₂/(1 − q₂) of a step finer after a hold;
- **the whole's cycle** moves q₂ by the whole's own count: q₂ up after the whole misses, down after it holds, at q₃.

So q₂, the middles' criterion, is handed down: nothing sets it but the whole's count.

**The argument.** Run 1's law: a write of m parts at K_p kept at K_w misses with chance about 0.230 √m · K_w/K_p. The
middles' cycle settles where q₂ = 0.230 √m₁ · K₂/K₁. The whole composes m₂ middles each off by its own lumping at K₂
(width 1/K₂, spread 1/√12) and its parts' composed lumping (√m₁ at width 1/K₁), so

  q₃ = 0.230 √m₂ · K₃ · √(1/K₂² + m₁/K₁²) = A · √(c²/q₂² + c),  A = √(m₁m₂) · K₃/K₁,  c = 0.230² = 0.0529,

and the handed-down criterion is q₂ = c / √((q₃/A)² − c). Three things follow before any run:
- it depends on the nest only through A, the flat write's number: two nests with one A hand down one criterion;
- it rises as the top asks more: a finer whole needs finer middles, and finer middles miss more against their own
  slots (a = 0.069 at q₃ = 1/5, 0.162 at 1/10);
- it exists only when q₃ > A · 0.230, that is K₁ > 1.15 √(m₁m₂) · K₃: when the parts' K cannot hold the whole written
  flat, no criterion handed down can, and the middles' criterion climbs without settling.

| nest | K₁ | m₁ | m₂ | A | q₂ at q₃ = 1/5 | K₂ | q₂ at q₃ = 1/10 | K₂ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a | 256 | 16 | 4 | 0.25 | 0.069 | 19.2 | 0.162 | 45.0 |
| b | 256 | 4 | 16 | 0.25 | 0.069 | 38.4 | 0.162 | 90.0 |
| c | 256 | 4 | 4 | 0.125 | 0.033 | 18.6 | 0.069 | 38.4 |
| d | 64 | 16 | 16 | 2.0 | none | – | none | – |

**Measured.** Python, numpy, floats. 20,000 acts a setting, five seeds; settled values the means over the last
10,000 acts (q₂ and K₂ geometric), then over the seeds; q₂ held between 0.005 and 0.5.

**Predictions.**
- **G1.** Nests a, b, c at q₃ = 1/5 and 1/10: the whole's miss rate settles within 0.02 of q₃.
- **G2.** Nests a, b, c: the handed-down q₂ within 25% of the table's.
- **G3.** Nests a and b (one A, the parts split differently): their q₂ within 15% of each other, at each q₃.
- **G4.** Nests a, b, c: q₂ higher at q₃ = 1/10 than at 1/5.
- **G5.** Nest d: q₂ climbs to its cap (settled above 0.45) and the whole misses at least 0.3 of the time, at both q₃.

**Kills.** G1 killed: the nest does not hold its top. G2 or G3 killed: the criterion handed down is not the
composition law's. G4 killed: a finer top does not ask finer middles. G5 killed: the bound K₁ > 1.15 √(m₁m₂) · K₃ is
not the nest's.

### Run 2 (24 Dec 2026)

`python3 -I runs/cfk/cfk2.py | diff - runs/cfk/run2.txt` (44 s). All five held.

- **G1 held.** The whole missed 0.200 at q₃ = 1/5 and 0.100 at 1/10 in nests a, b and c.
- **G2 held.** The handed-down q₂ against the law's: 0.0717 against 0.0690 and 0.1777 against 0.1616 (a), 0.0703 and
  0.1783 (b), 0.0336 against 0.0334 and 0.0731 against 0.0690 (c): 0.5% to 10% above it, more where q₂ is larger and the
  linear law looser. The middles' K found: 20.5, 48.7 (a), 39.8, 97.8 (b), 19.6, 40.7 (c), against 19.2, 45.0, 38.4,
  90.0, 18.6, 38.4.
- **G3 held.** Nests a and b, one A with the parts split 16 by 4 and 4 by 16: q₂ 0.0717 and 0.0703 at 1/5, 0.1777 and
  0.1783 at 1/10, within 2%; their K₂ differ by two, as the law has it.
- **G4 held.** In every nest q₂ was higher at q₃ = 1/10 than at 1/5: a finer top asks finer middles, which miss more
  against their own slots.
- **G5 held.** Nest d, the parts' K too coarse to hold the whole flat (A = 2): q₂ climbed to its cap (0.490, 0.496) and
  the whole missed 0.484 and 0.481 at both q₃.

**What it shows.** In a nest of cycles, each moved by its own count, only the top's criterion is chosen: the middles'
criterion is found from the whole's count, and settles where the composition law puts it, q₂ = c / √((q₃/A)² − c), which
depends on the nest only through A = √(m₁m₂) · K₃/K₁, the number of the whole written flat. It rises as the top asks
more. And it exists only when the parts' K could hold the whole written flat, K₁ > 1.15 √(m₁m₂) · K₃: below that no
criterion handed down holds the whole, and the nest's middles climb without settling. That is K flows up seen from the
top: the parts' K bounds what any nest above them can hold, and the top's criterion is handed down only within that
bound.

**What it is not.** Handing the middles' criterion down is, in effect, the whole setting the middles' K through them,
the middles' own count turning the criterion into a K; the two are one free number seen two ways. The law is an error
budget, the levels' lumpings adding in quadrature, classical; nested loops of this kind are cascade control. The top's
criterion is still chosen: the nest moves the choice to the top and nowhere else.


### Run 3: predictions (24 Dec 2026, Tom: "plan the nest run"; written and committed before the run)

**The question.** Run 2 left one number chosen in the nest: the whole's criterion q₃. OWJ showed a cycle can take its
criterion from its own J and settle there (`plans/owj-plan.md`). Run 3 puts the two together: the whole's criterion is
J at the whole's own K, q₃ = J(K₃) = 1 − sinc²(π/2K₃), and the middles' criterion is handed down from the whole's count
as in run 2. Then nothing numeric is chosen in the nest; what is left is the thing's: its parts' K₁, its whole's K₃
(physics', R1801), and how many parts each level composes.

**The nest.** Run 2's, unchanged but for q₃: parts m₁ turns kept at K₁; middles kept at K₂, moved by the middles' own
counts at q₂; the whole composes m₂ middles and is kept at K₃; the whole's cycle moves q₂ by the whole's own count, at
q₃ = J(K₃). Every count is the cycle's own leftover read one bit finer.

**The argument.** Run 2's law with q₃ = J(K₃): q₂ = c / √((J(K₃)/A)² − c), A = √(m₁m₂) · K₃/K₁, c = 0.0529, and
K₂ = q₂ K₁/(0.230 √m₁). Three things follow:
- the handed-down criterion depends on the nest only through J(K₃)/A, about π²K₁/(12 √(m₁m₂) K₃³);
- it exists only when J(K₃) > 0.230 A, that is K₁ > 0.230 √(m₁m₂) K₃ / J(K₃), about 0.28 √(m₁m₂) K₃³: a whole read
  finer needs its parts finer as the cube of its K, where a chosen criterion needed them finer as its K;
- below that no criterion handed down holds the whole at its own J.

| nest | K₁ | m₁ | m₂ | K₃ | A | J(K₃) | J(K₃)/A | q₂ | K₂ | bound on K₁ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a | 1024 | 4 | 4 | 8 | 0.0313 | 0.01279 | 0.409 | 0.156 | 348 | 576 |
| b | 2048 | 16 | 4 | 8 | 0.0313 | 0.01279 | 0.409 | 0.156 | 348 | 1151 |
| c | 512 | 4 | 4 | 8 | 0.0625 | 0.01279 | 0.205 | none | – | 576 |
| d | 8192 | 4 | 4 | 16 | 0.0078 | 0.00321 | 0.411 | 0.156 | 2769 | 4588 |

**Measured.** Run 2's script with q₃ = J(K₃); 100,000 acts a nest (the whole misses about one act in eighty at K₃ = 8,
one in three hundred at 16), five seeds, settled over the last half (q₂ and K₂ geometric), then the mean of the five.

**Predictions.**
- **L1.** Nests a, b, d: the whole's miss rate within 15% of J(K₃) (0.01279 at K₃ = 8, 0.00321 at 16).
- **L2.** Nests a, b, d: the handed-down q₂ within 25% of the table's (0.156).
- **L3.** Nests a and b, one A with the parts split differently: q₂ within 15% of each other.
- **L4.** Nest d, a whole read twice as finely with parts eight times finer: q₂ within 15% of nest a's.
- **L5.** Nest c, the parts too coarse for the whole's own J: q₂ runs to its cap (settled above 0.45) and the whole
  misses at least three times J(K₃).

**Kills.** L1 killed: the nest does not hold its whole at the whole's own J. L2 or L3 killed: the handed-down criterion
is not run 2's law with q₃ = J(K₃). L4 killed: the criterion does not go by J(K₃)/A, and the cube bound does not stand.
L5 killed: the bound is not the nest's.

**What it cannot show.** Every check is on the series' own model. That q₃ = J(K₃) is a premise with no number in it,
as in OWJ. K₁, K₃ and the part counts are the thing's and put in. The pieces are classical (the staircase; an error
budget); with OWJ's search, a criterion read from J was not found, new only as an assembly, thin (R1806).

### Run 3 (24 Dec 2026)

`python3 -I runs/cfk/cfk3.py | diff - runs/cfk/run3.txt` (90 s). L1 to L4 held; **L5 killed as written**.

- **L1 held.** The whole missed 0.01280, 0.01282 and 0.00319 in nests a, b and d, against its own J of 0.01279, 0.01279
  and 0.00321 (0.99 to 1.00).
- **L2 held.** The handed-down q₂: 0.1683, 0.1655 and 0.1633 against 0.1563, 0.1563 and 0.1555 (1.05 to 1.08 above, as
  in run 2, where the linear law runs loose at a q₂ this large). The middles' K: 364.6, 362.5, 2,828.6 against 348.0,
  348.0, 2,768.7.
- **L3 held.** Nests a and b, one A with the parts split 4 by 4 and 16 by 4: q₂ 0.1683 and 0.1655, within 2%.
- **L4 held.** Nest d, a whole read twice as finely with parts eight times finer: q₂ 0.1633 against nest a's 0.1683,
  within 3%. The criterion goes by J(K₃)/A, and the parts' K needed grows as the cube of the whole's.
- **L5 killed as written.** Nest c: q₂ settled at 0.448 (the threshold 0.45), and the whole missed 0.01671, 1.31 times
  its J, not the three times written. The thresholds were not worked out from the law. At its cap the middles' K comes
  to the parts' (511.7 against 512), and the law then gives the whole 0.23 √m₂ K₃ √(1/K₂² + m₁/K₁²) = 0.0161, 1.26 times
  J(8), against 0.0167 found. So the nest did what the bound says, the criterion ran to its cap and the whole could not
  come down to its own J, but nest c stands only twice past the bound, not far past it as run 2's nest d did, and the
  kill as written was mis-set. Seen after; the bound is not counted as tested here.

**What it shows.** With the whole's criterion its own J and the middles' handed down from the whole's count, the nest
held its whole at its own J (0.99 to 1.00) with nothing numeric chosen: what is left is the thing's, its parts' K, its
whole's K and its part counts. The handed-down criterion settled where run 2's law puts it with q₃ = J(K₃), the same for
one J(K₃)/A, and a whole read twice as finely needed parts eight times finer to hand down the same criterion: under its
own J the parts' K a whole needs grows as the cube of the whole's K, about 0.28 √(m₁m₂) K₃³, where under a chosen
criterion it grew as K₃. The bound was not cleanly tested (L5).

**What it is not.** Every check is on the series' own model; q₃ = J(K₃) is a premise with no number in it; K₁, K₃ and
the counts are put in. The cube is the error budget with J's 1/K² put in for the criterion, classical arithmetic; the
closure is new only as an assembly, thin (R1806).


### Run 4: predictions (24 Dec 2026, Tom: "plan run 4"; written and committed before the run)

**The question.** Run 3 did not test the bound: its kill thresholds were not worked from the law, and its nest past the
bound ran into run 2's cap on the middles' criterion (0.5), a number of the script's, not the nest's. Run 4 tests the
bound with its thresholds worked from the law first, the cap raised out of the way.

**The bound, from the law.** However finely the middles are kept, the whole still carries its parts' composed lumping:
m₁m₂ parts at K₁ read at K₃ miss about 0.230 √(m₁m₂) K₃/K₁ = 0.230 A of the time (run 1's law), the **floor**. Finer
middles bring the whole down toward the floor and never below it. So the whole can be held at its own J exactly when the
floor lies below J(K₃): **K₁ > 0.230 √(m₁m₂) K₃ / J(K₃)**, 575.7 for m₁ = m₂ = 4 at K₃ = 8, and 4,587.6 at K₃ = 16,
eight times as much for a whole twice as fine. Past it the whole's cycle raises the middles' criterion until the middles
are as fine as they go, and the whole misses at the floor.

**Measured.** Run 3's nest (m₁ = m₂ = 4, the whole's criterion its own J, the middles' handed down), the cap on q₂ raised
from 0.5 to 0.95 and on K₂ left at 2¹⁶; 100,000 acts a nest, five seeds, the last half settled. Parts' K swept across the
bound: at K₃ = 8, K₁ = 400, 480, 520 (below) and 640, 720, 1024 (above); at K₃ = 16, K₁ = 4,000 (below) and 5,300 (above).

| K₃ | K₁ | side | J(K₃) | floor 0.230 A | floor / J | q₂ by run 2's law |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 400 | below | 0.01279 | 0.01840 | 1.44 | none |
| 8 | 480 | below | 0.01279 | 0.01533 | 1.20 | none |
| 8 | 520 | below | 0.01279 | 0.01415 | 1.11 | none |
| 8 | 640 | above | 0.01279 | 0.01150 | 0.90 | 0.47 |
| 8 | 720 | above | 0.01279 | 0.01022 | 0.80 | 0.31 |
| 8 | 1024 | above | 0.01279 | 0.00719 | 0.56 | 0.156 |
| 16 | 4000 | below | 0.00321 | 0.00368 | 1.15 | none |
| 16 | 5300 | above | 0.00321 | 0.00278 | 0.87 | 0.40 |

**Predictions.**
- **M1.** Above the bound (K₁ = 640, 720, 1024 at K₃ = 8; 5,300 at 16): the whole misses within 10% of J(K₃).
- **M2.** Below the bound (400, 480, 520 at K₃ = 8; 4,000 at 16): the whole misses within 15% of the floor, 0.230 A, and
  more than J(K₃).
- **M3.** Below the bound: q₂ settles above 0.85 (run to its cap of 0.95). Above it, below 0.75.
- **M4.** Above the bound at K₁ = 720 and 1024: q₂ within 25% of run 2's law (0.31, 0.156).
- **M5.** The bound goes as the cube of the whole's K: at K₃ = 16 the nest holds at K₁ = 5,300 and fails at 4,000, both
  within 16% of the bound, as at K₃ = 8 it holds at 640 and fails at 520, within 11%.

**Kills.** M1 killed: the nest does not hold its whole at its own J where the floor allows it. M2 killed: past the bound
the whole does not miss at its parts' floor. M3 killed: the middles' criterion does not run to its cap past the bound,
and the bound is not where the nest turns. M4 killed: run 2's law does not carry above the bound. M5 killed: the bound
does not grow as the cube of the whole's K.

**What it cannot show.** As run 3: every check on the series' own model, the closure a premise with no number in it, the
thing's Ks and counts put in. The floor is run 1's composition law, and its constant is good to about 5% at these rates,
so the bound is known to about that.

### Run 4 (24 Dec 2026)

`python3 -I runs/cfk/cfk4.py | diff - runs/cfk/run4.txt` (3 min 8 s). M1, M2, M4 and M5 held; **M3 killed as written**.

- **M1 held.** Above the bound the whole missed 1.01, 1.00, 1.00 times J(8) at K₁ = 640, 720, 1024, and 1.00 times J(16)
  at 5,300.
- **M2 held.** Below it the whole missed at its parts' floor: 1.01, 1.01, 1.02 times 0.230 A at K₁ = 400, 480, 520, and
  1.03 at 4,000 (K₃ = 16), each above J (1.13 to 1.45 times).
- **M3 killed as written.** Above the bound q₂ settled at 0.18 to 0.48, below 0.75 as written. Below it q₂ settled at
  0.87, 0.81, 0.76 and 0.81, above every value on the other side, but not above the 0.85 written. Again the threshold
  was not worked out. Past the bound the middles' criterion is a random walk pushed up only by the whole's excess over J
  and held under its cap, so it sits below the cap by about the walk's variance over twice its drift, 0.16 to 0.43 bits
  here, putting its settled value at about 0.85, 0.78, 0.70, 0.76 (seen after; found 0.87, 0.81, 0.76, 0.81).
- **M4 held.** Above the bound q₂ against run 2's law: 0.361 against 0.306 at K₁ = 720, 0.175 against 0.156 at 1024
  (1.12 to 1.18), and 0.485 against 0.473 at 640.
- **M5 held.** At K₃ = 16 the nest held at 5,300 and failed at 4,000, as at K₃ = 8 it held at 640 and failed at 520. The
  bound at K₃ = 16 is 7.97 times that at 8.

**What it shows.** The bound stands, worked from the law first and tested on both sides: a nest whose whole's criterion
is its own J holds its whole there exactly when its parts could hold it flat at that J, K₁ > 0.230 √(m₁m₂) K₃/J(K₃);
past it the middles are driven as fine as they go and the whole misses at its parts' floor, 1.01 to 1.03 times 0.230 A;
and the bound grows as the cube of the whole's K (7.97 for a doubling). So under its own J a whole is limited by its
parts alone, and how finely it can be held falls as the cube root of how finely its parts are kept: K₃ about (K₁
J-stretch)^(1/3), K flowing up.

**Twice now a threshold was guessed** (run 3's L5, run 4's M3), each time on a number the law does not give directly:
the whole at the cap, the staircase near its cap. Both were killed as written and are recorded so. A prediction's every
threshold is to be worked from the law or the staircase before it is written.


### Run 5: predictions (24 Dec 2026, Tom: "plan the closed nest"; written and committed before the run)

**The question.** Runs 3 and 4 held the whole at its own J with its K put in (K₃ = 8 or 16). Closing the nest means
the whole finds its K too, so that only the parts' K, the part counts and how the stream moves are put in, the thing's
and the world's. Two ways to close it, and the argument says only one is determined.

**Closed as handed (B).** The whole's K moves by its own count with its own J as the criterion (OWJ), and the middles'
criterion is handed down from the same count (runs 2 to 4). Each cycle settles where the whole's miss rate is J(K₃):
the K cycle by its rule, the handing-down cycle because its criterion is J(K₃). That is one condition on two numbers,
the whole's K and the middles' criterion. So the argument predicts a ridge, not a point: every (K₃, q₂) whose whole
misses J(K₃) is a resting place, and where the nest rests is left to where it started. **One count fixes one number**:
a level cannot both find its own K and set its middles' from one count.

**Closed level by level (A).** Every level moves its K by its own count with its own J as the criterion, the middles
included; nothing is handed down. Determined, and the laws give its K: a level of m parts read at K misses K·E|e|, e
the composed error (runs 1 and 4: 0.230√m K/K₁ is K·E|e| for m lumped parts, E|e| = √(2/π) times the spread), so own
J at each level gives K³ ≈ (π²/12)/(√(2/π) s), the cube root, and over two levels the whole's K grows only as the ninth
root of the parts'.

**Measured.** Run 4's nest (m₁ = m₂ = 4, fresh turns each act, the cap on q₂ 0.95), and between the write and the check
the stream moves by a Gaussian jitter of spread σ turns, fresh each act. Not OWJ's carried stream: each act stands
alone as in runs 1 to 4, so the whole has one law, miss = K₃·E|e| with e the nest's error and the jitter together
(spreads in quadrature). The whole's K cycle is OWJ's (step 0.25 in log₂ K, coarser after a miss, finer after a hold by
J/(1 − J)). Three conditions: K₁ = 2¹⁶ with no jitter; K₁ = 2¹⁶ with σ = 10⁻³; K₁ = 2²⁰ with no jitter. Two starts: K₃ = 2
with q₂ = 0.005, and K₃ = 64 with q₂ = 0.9 (A takes the same K₃). 100,000 acts, five seeds a start, the last half
settled (K geometric; the whole's misses against the mean of J at the K it read with).

**The numbers, from the laws.** The whole's ceiling is the K at which its floor, K·√(2/π)·√(s_p² + σ²), meets J(K),
s_p = √(m₁m₂/12)/K₁ the parts' spread (run 4's bound): the parts' ceiling, the jitter's, and where both act, below
both. For A: the middles' K₂ where K₂·√(2/π)·√(m₁/12)/K₁ = J(K₂), then the whole's K₃ with the middles' lumping added.

| condition | K₁ | σ | ceiling (parts, jitter) | A: K₂ | A: K₃ |
| --- | --- | --- | --- | --- | --- |
| 1 | 65,536 | 0 | 38.8 (38.8, –) | 48.9 | 4.41 |
| 2 | 65,536 | 10⁻³ | 10.1 (38.8, 10.1) | 48.9 | 4.41 |
| 3 | 1,048,576 | 0 | 97.8 (97.8, –) | 123.3 | 6.02 |

**Predictions.** Thresholds worked from the laws: the cube root takes a tenth of a linear law's error to about a
thirtieth, and A's K₃ near 4.4 sits between two whole Ks, so 10% for A; runs 3 and 4 held the whole at 0.99 to 1.01
times J and OWJ at 1.08 to 1.11, so 15% for the miss ratio; the ceiling is reached only with the middles' criterion at
its cap, so the whole's settled K at most 10% over it. The ridge and the levels are tested by comparison, no threshold.
- **N1 (A, its K from the laws).** Settled K₂ within 10% of 48.9, 48.9, 123.3 and K₃ within 10% of 4.41, 4.41, 6.02, both
  starts.
- **N2 (A, determined).** The two starts' five settled K₃ overlap in range, every condition.
- **N3 (B holds its whole at its own J).** The whole's misses within 15% of the mean J at its K, every condition and start.
- **N4 (B, the ceiling).** Settled K₃ at most 1.10 times the ceiling, every condition and start: at most 42.7, 11.1, 107.6;
  in condition 2 the jitter binds, the parts allowing 38.8.
- **N5 (B, one count fixes one number).** The two starts' five settled K₃ do not overlap in range, every condition.
- **N6 (a level held to its own J coarsens the whole).** B's settled K₃ above A's, every condition and start.

**Kills.** N1: own J level by level does not give K by the cube root at each level. N2: A is not determined. N3: closed
as handed, the whole is not held at its own J. N4: the whole's K is not bounded by its parts and its jitter. N5: the
handed closure rests at one point after all, something besides the count fixing it (the cycles' steps or bounds); then
say what. N6: holding the middles to their own J does not coarsen the whole.

**What it cannot show.** Every check on the series' own model; the closure q = J a premise with no number in it; the
jitter a fresh error each act, not a carried stream (OWJ's first passage is not in it); K₁, σ and the counts put in. The
ridge is argued from the two cycles' resting conditions, classical in form (an underdetermined pair of integrators).

### Run 5 (24 Dec 2026)

`python3 -I runs/cfk/cfk5.py | diff - runs/cfk/run5.txt` (9 s, the sixty runs side by side). N2 to N6 held; **N1
killed**: in condition 3 the middles of A had not settled.

- **N1 killed.** A's K₃ came within 10% everywhere (4.35 to 4.57 against 4.41; 5.80 to 6.11 against 6.02), and its K₂ in
  conditions 1 and 2 (47.7 to 49.6 against 48.9), but in condition 3 K₂ settled at 110.6 and 113.1 against 123.3, 0.90
  to 0.92. The step rule climbs slowly where J is small: from K₂ = 16 to 123 takes about 52,000 acts, and the settled
  half began at 50,000. The threshold was worked out; the settling time was not. Seen after (`runs/cfk/cfk5-settle.py`,
  `cfk5-settle.txt`, 400,000 acts, not a prediction): K₂ 1.024 of the law and K₃ 1.023, seeds 116 to 141.
- **N2 held.** A's two starts overlap in every condition: K₃ 4.35 to 4.57, 4.36 to 4.49, 5.80 to 6.11.
- **N3 held.** B held its whole at 0.98 to 1.03 times its own J, every condition and start; A at 1.00 to 1.01.
- **N4 held.** B's K₃ at most 35.8, 10.35 and 53.4 against ceilings of 38.8, 10.1 and 97.8. In condition 2 the jitter
  bound it: 9.4 to 10.4 where the parts allowed 38.8. In condition 3 the bound reached was not the parts': the script
  caps the middles' K at 2¹⁶ (run 4's cap, kept), and with the middles at that cap the law gives a ceiling of 48.8,
  against 43.3 to 53.4 found from the second start (seen after).
- **N5 held.** B's two starts do not overlap, every condition: K₃ 11.3 to 11.5 against 32.2 to 35.8; 9.4 to 9.6 against
  10.1 to 10.4; 26.9 to 29.8 against 43.3 to 53.4. Each start stayed near the bound of the middles' criterion it began
  by, 0.006 by the floor of 0.005 and 0.73 to 0.81 by the cap of 0.95, so where the handed closure rests is set by its
  start and the script's bounds, not by the count. Where the jitter binds the ridge is short (9.5 against 10.3).
- **N6 held.** B's K₃ above A's everywhere, 9.4 to 53.4 against 4.4 to 6.1.

**What it shows.** A whole that finds its own K by its own J can be closed two ways, and only one is determined. Closed
level by level, every level its own J, it is determined, K by the cube root at each level (A, within 3% given time to
settle), and the whole is coarse: parts at 2²⁰ give a whole of 6. Closed as handed, the middles' criterion from the
whole's count, the whole holds at its own J but rests on a ridge: one count fixes one number, and where on the ridge it
rests is set by where it started and by the bounds the script puts on the middles' criterion. What is determined either
way is the ceiling: the whole's K stays under what its parts, its jitter and its middles' finest allow.

**What it is not.** The series' own model; the closure q = J a premise; the jitter fresh each act, not OWJ's carried
stream; K₁, σ, the counts and the cycles' bounds put in. That a pair of integrators driven by one error is
underdetermined is classical; the reading of it as one count fixing one number is the series'.


### Run 6: predictions (24 Dec 2026, Tom: "plan what picks the point"; written and committed before the run)

**What picked it in run 5, by algebra.** The closed-as-handed nest moves two numbers by the whole's one count. After a
hold the whole's K goes finer by 0.25·J/(1 − J) and the middles' criterion down by 0.1·J/(1 − J); after a miss the K
goes coarser by 0.25 and the criterion up by 0.1. So every act moves log₂ q₂ by −0.4 times what it moves log₂ K₃:
**log₂ q₂ + 0.4 log₂ K₃ is kept exactly**, act by act, until a bound clips it. The nest settles where that line, fixed
at the start, meets the ridge. What picked the point was the start and the ratio of the two steps, 0.1 to 0.25, both
the script's; in run 5 each start's line met the ridge outside the criterion's bounds (0.005, 0.95), so the bound held
it. Nothing of the thing's picked it.

**The count rule.** A count fixes one number. Run 3's nest (the whole's K put in) has two counts, the whole's and the
middles', for two numbers, the middles' criterion and K: determined. Run 5's A (every level its own J) has two counts for
two Ks: determined. Run 5's B has two counts for three numbers (K₃, q₂, K₂): one short, and the kept line fills the gap.

**A closure with nothing to pick (C).** Let the whole hand down its J itself: the middles' criterion is J(K₃), the whole's
own J, with no cycle of its own. Two counts, two Ks, determined, no step ratio in it. The laws give its K: the middles
settle at K₂ = J(K₃)/E|e₁|, e₁ the middles' composed parts' error (E|e₁| = 0.4668/K₁ for four parts, the mean size of
four uniform errors), and the whole where K₃·E|e| = J(K₃) with the middles' lumping added. With J ≈ π²/(12K²) that is
K₃⁵ in proportion to K₁: over two levels the whole's K grows as the fifth root of the parts', between level by level's
ninth root (A) and the parts' ceiling's cube root.

**Measured.** Run 5's script, no jitter but in condition C3, 200,000 acts, the last half settled (the slowest climb,
C's middles at K₁ = 2²⁰ from K₂ = 16 to about 4,600 at a criterion near 0.002, takes about 20,000 acts; worked this time).
- **The kept line (B).** K₁ = 2¹⁶; the bounds on q₂ widened to 10⁻⁴ and 0.95; four starts at K₃ = 8 with q₂ chosen so
  that each line meets the ridge at K₃ = 8, 16, 24, 32 (q₂ there 0.00205, 0.0164, 0.0568, 0.158, from the ridge law
  K₃·√(2/π)·s = J(K₃), s the whole's spread, and the middles' q₂ = K₂·E|e₁|); and one start, that of 16, with the step on
  q₂ doubled (0.2), its line log₂ q₂ + 0.8 log₂ K₃, meeting the ridge at 14.88.
- **C.** K₁ = 2¹⁶ and 2²⁰ with no jitter, and 2¹⁶ with σ = 10⁻³; starts K₃ = 2 and 64; five seeds.

| C condition | K₁ | σ | K₃ | K₂ |
| --- | --- | --- | --- | --- |
| C1 | 65,536 | 0 | 11.54 | 864 |
| C2 | 1,048,576 | 0 | 20.12 | 4,563 |
| C3 | 65,536 | 10⁻³ | 9.75 | 1,210 |

**Predictions.** Thresholds from the laws: the kept line meets the ridge at a slope of about 3.2 in logs against 0.4, so
a tenth off in the ridge's q₂ moves K₃ about 3%: 10%. C's K₃ is a fifth root, so 10%; its K₂ goes as J(K₃), twice K₃'s
error in logs, so 15%. The miss ratio as runs 3 to 5: 15%.
- **W1 (the line is kept).** In every B run log₂ q₂ + r log₂ K₃ (r = 0.4, or 0.8 with the step doubled) is the same at
  every act to within 10⁻⁹, and no bound is reached.
- **W2 (the start and the step ratio pick the point).** Settled K₃ within 10% of 8, 16, 24, 32 for the four starts, and
  of 14.88 for the start with the step doubled.
- **W3.** The whole's misses within 15% of the mean J at its K, every B and C run.
- **W4 (C determined).** C's two starts overlap in range, every condition.
- **W5 (C's K from the laws).** Settled K₃ within 10% of 11.54, 20.12, 9.75 and K₂ within 15% of 864, 4,563, 1,210.

**Kills.** W1: the cycles are not as written (a script error). W2: the kept line does not set the point, and something
else does. W3: as before. W4: handing down the whole's own J does not determine the nest. W5: the fifth-root law is
wrong.

**What it cannot show.** The series' own model. That the middles' criterion is the whole's J is a premise with no number
in it, like the whole's own; C is determined, which says nothing of whether a thing hands its J down. The step ratio and
the start are the script's, and W2 is about the script, which is the point: in the handed closure the point is not the
thing's. A pair of integrators driven by one error keeping a line is classical.

### Run 6 (24 Dec 2026)

`python3 -I runs/cfk/cfk6.py | diff - runs/cfk/run6.txt` (24 s). W2 to W5 held; **W1 killed**. The first execution built
start 5 wrongly: it gave it the start whose doubled-step line meets the ridge at 16, not the plan's start (that of 16
with the step doubled), and it landed at 15.6 to 16.2, where its own line put it. The start was put right to the plan's
and the script run again; only start 5's rows changed, and the results below are that run.

- **W1 killed.** Starts 3, 4 and 5 kept their line to 10⁻¹¹ and reached no bound. Starts 1 and 2 did not: in three of
  their ten runs, within the first 360 acts, the whole's K was driven to its floor of 2 while the middles were still at
  their starting K of 16 to 23, and the clip moved the line by up to 0.075 and 0.030 bits. The start's transient was not
  worked out. Those shifts move the ridge points to 7.87 to 8.12 and 15.90 to 16.10 (seen after), inside W2's 10%.
- **W2 held.** Each start settled where its line meets the ridge: 7.89 to 8.15 against 8; 15.67 to 16.32 against 16;
  23.22 to 24.50 against 24; 30.62 to 32.56 against 32. Start 5, the same start as 2 with the step on the criterion
  doubled, settled at 14.79 to 15.25 against 14.88, with q₂ 0.0131 against start 2's 0.0165. So the same nest from the
  same start rests at a different point when only the ratio of the two steps changes.
- **W3 held.** The whole missed 0.998 to 1.016 times its own J in B and 1.000 to 1.003 in C.
- **W4 held.** C's two starts overlap in every condition: 11.45 to 11.84, 19.83 to 20.95, 9.81 to 10.03.
- **W5 held.** C's K₃ within 3% of 11.54, 20.12 and 9.75 (C3's 1.6% to 2.9% high), its K₂ within 4% of 864, 4,563 and
  1,210.

**What it shows.** In the nest closed as handed nothing of the thing's picks the point: its two cycles, moved by one
count, keep a line set by the start and the ratio of their steps, and the nest rests where that line meets the ridge, as
the laws place it to within 4% for five lines. Handing the whole's own J down as the middles' criterion leaves nothing
to pick: two counts for two Ks, determined from either start, the whole's K the fifth root of the parts' as the laws
give it (within 3%). So of the closures run, the one with no chosen number and no start in its answer is each level
taking the J of the level above as its criterion; level by level (A) is determined too but coarse, the ninth root.

**What it is not.** The series' own model. That the middles take the whole's J is a premise with no number in it, as the
whole's own is; that it determines the nest says nothing of whether a thing does it. The line is classical arithmetic of
two integrators on one error.


### Run 7: predictions (24 Dec 2026, Tom: "plan the third level"; written and committed before the run)

**The question.** Run 6's closure C, each level taking the J of the level above as its criterion, was determined over
two written levels, the whole's K the fifth root of the parts'. Run 7 adds a level: parts kept at K₁ (put in); level 2
of four parts at K₂, its criterion J(K₃); level 3 of four level-2 units at K₃, its criterion J(K₄); the whole of four
level-3 units at K₄, its criterion its own J(K₄). Each level's K moves by its own count. Three counts, three Ks: the
count rule says determined, and nothing numeric is chosen.

**The laws, compounded.** Each level misses K·E|e|, e its composed error: level 2's e the four parts' (E|e| = 0.4668/K₁);
level 3's the four level-2 lumps and their parts (spread s₃² = 4/(12K₂²) + 4·s₂²); the whole's the four level-3 lumps
and theirs (s₄² = 4/(12K₃²) + 4·s₃²), E|e| = √(2/π)·s above the bottom. Setting each miss to its criterion gives three
equations in K₂, K₃, K₄. With J ≈ π²/(12K²): the whole's gives K₃ ∝ K₄³, level 3's K₃³/K₁ ∝ K₄⁻², so **K₄¹¹ ∝ K₁**: over
three levels the whole's K grows as the eleventh root of the parts', against the fifth over two. Solved exactly:

| K₁ | K₂ | K₃ | K₄ | J(K₃), level 2's criterion | J(K₄), level 3's |
| --- | --- | --- | --- | --- | --- |
| 2¹⁶ | 178.3 | 25.44 | 3.490 | 1.27 × 10⁻³ | 0.0657 |
| 2²⁰ | 633.4 | 54.01 | 4.540 | 2.82 × 10⁻⁴ | 0.0393 |
| 2²⁴ | 2,238 | 114.9 | 5.869 | 6.23 × 10⁻⁵ | 0.0237 |

The slope of log K₄ against log K₁ from 2¹⁶ to 2²⁴ is 0.0937 (exactly 1/11 = 0.0909 only as J's leading term).

**Settling, worked this time.** The J flowing down makes the lower criteria small, and a cycle climbs by its criterion
times a quarter bit a hold: level 2 at 2²⁴ climbs at about 1.6 × 10⁻⁵ bits an act. So the lower levels start high,
the same for every condition (K₂ = 1,024, K₃ = 64), and come down by misses, fast, except level 2 at 2²⁴, which climbs
1.1 bits, about 72,000 acts; 600,000 acts, the last 300,000 settled. A level started far below its K at 2²⁴ would take
millions of acts: a deep nest under the J flowing down settles slowly from below, a cost of the closure.

**Measured.** Run 6's script with a third level: m = 4 at every level, no jitter; K₁ = 2¹⁶, 2²⁰, 2²⁴; the whole started
at K₄ = 2 and at 64; five seeds; caps on every K raised to 2⁴⁰.

**Predictions.** Thresholds from the laws: run 6 met C's K₃ within 3% and K₂ within 4%; the whole's K here is an
eleventh root, K₃ goes as its cube and K₂ as K₁ over K₃², so a few per cent in a constant becomes about 1% in K₄, 3% in
K₃, 6% in K₂; and K₄ near 3.5 sits between two whole Ks. So 10% for K₄ and K₃, 15% for K₂; the slope within 0.02 (three
points 8 bits apart, each to about 3%); each level's misses within 15% of its criterion, as runs 3 to 6.
- **T1 (the laws compound).** Settled K₄, K₃, K₂ within 10%, 10%, 15% of the table, every condition and start.
- **T2 (determined).** The whole's two starts overlap in range of settled K₄, every condition.
- **T3 (the eleventh root).** The slope of log K₄ against log K₁ (means of the ten runs at each K₁) within 0.02 of 0.0937.
- **T4 (each level holds at its criterion).** The whole misses within 15% of its own J; level 3 within 15% of J(K₄);
  level 2 within 15% of J(K₃), every run (each against the mean of its criterion over the settled acts).

**Kills.** T1: the J flowing down does not compound by the laws over three levels. T2: three counts do not fix three
Ks. T3: the whole's K does not go as the eleventh root. T4: a level is not held at the J of the level above.

**What it cannot show.** The series' own model; each level taking the J of the level above is a premise with no number
in it, and being determined says nothing of whether a thing does it; K₁ and the counts put in. That the whole of a
nest of three written levels is so coarse (about 6 from parts at 2²⁴) is a result about this closure, not about things.

### Run 7 (24 Dec 2026)

`python3 -I runs/cfk/cfk7.py | diff - runs/cfk/run7.txt` (2 min). **All four held.**

- **T1 held.** The whole's K 3.543 to 3.564 against 3.490, 4.586 to 4.628 against 4.540, 5.910 to 5.975 against 5.869
  (0.7% to 2.1% high); level 3's 1.6% to 2.8% high; level 2's 0.7% to 2.2% high.
- **T2 held.** The whole's two starts, K₄ = 2 and 64, overlap at every K₁.
- **T3 held.** The slope of log K₄ against log K₁, 0.0926 against 0.0937; the eleventh root, against two levels' fifth.
- **T4 held.** Level 2 missed 0.999 to 1.008 times J(K₃), level 3 1.003 to 1.011 times J(K₄), the whole 1.005 to 1.019
  times its own J.

**What it shows.** With each level taking the J of the level above as its criterion, a nest of three written levels is
determined with nothing numeric chosen and no start in its answer, and the laws compound: every level's K within 3% of
the three equations, the whole's K the eleventh root of the parts' as the two-level nest's was the fifth. Every level
holds at the J of the level above. The closure makes the whole coarse, about 6 from parts at 2²⁴, and the lower levels
slow to settle from below, their criteria small.

**What it is not.** The series' own model; the closure a premise with no number in it; K₁ and the counts put in; the
starts of the lower levels set high to settle in the run, as worked.

