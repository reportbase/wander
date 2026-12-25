# NTS: the nexus between two streams

*Plan, predictions and kills written 24 December 2026, before the run's script (Claude; Tom: "what's next", then "plan
the nexus between two streams"). The code was checked free first (no `plans/nts-plan.md`, no `runs/nts/`, no NTS in SPN
or `docs/files.md`). Nothing above the "Runs" line is edited after a run.*

## The question

Tom, earlier (OWJ): "a dynamically discovered j seems an interesting way to synchronize the discreet and continuous.
with no free parameters, and relation space than naturally could find the Nexus between two continuous streams." Every
cycle so far has read one stream. Here a cycle reads the relation between two amounts, a and b, their share b/a on the
stage, by the moved pivot (RTM's V), its depth set by its own count at its own J. A share is told only against another
(R1758): one stream alone has a place only against something held fixed, so the baseline is the same cycle reading a
against a fixed unit. When the two streams share a moving part, does it cancel in the relation, so that the cycle holds
deeper on the relation than on either stream?

## The streams

Two amounts with a shared part and their own parts: ln a = c − L/2 and ln b = c + L/2, c a walk with step σ_c a act (the
shared part), L = ln(b/a) a walk with step √2·σ_i (the two own parts, σ_i each, differenced). L starts at ln 3, c at 0.
The relation's place on the stage is u = (2/π) atan(b/a) = (2/π) atan(e^L), the equal-heat share, home at 0 and the
horizon at 1, the nexus a = b at ½; the baseline's is u_a = (2/π) atan(a). Neither is a direction round a ring: a and b
stay positive, so the stream never reaches the join. The shared part leaves L alone: the relation cancels it exactly, by
construction.

## Worked first

A share u = (2/π) atan(e^X) moves by du = (1/π) sech(X) dX. So the relation's step in u, at the act, is σ_r(t) = √2·σ_i
· sech(L)/π, and the baseline's is σ_a(t) = √(σ_c² + σ_i²/2) · sech(ln a)/π. The settled first-passage law (MBY) gives
the depth n*(σ) = −¼ log₂ 6 − ½ log₂ σ for a step σ held still; here the step changes slowly as the stream wanders, so
the law's depth is n*(σ(t)) taken act by act and averaged over the settled acts. That average is computed from the
streams alone, before any cycle reads them, and printed beside the depths.

At the start (L = ln 3, a = 1/√3) sech(L) = 0.6 and sech(ln a) = 0.866, so with the shared part ten times the own parts,
σ_c = 10σ_i, the relation should hold deeper than the baseline by ½ log₂(0.866·√100.5 / (0.6·√2)) = 1.68 bits; with no
shared part, σ_c = 0, shallower by 0.24 bits, since the relation carries both own parts and the baseline only half of
them. The streams wander, so the gap is taken from the act-by-act law, not from the start.

## Measured

`runs/nts/nts.py`: own parts σ_i = 10⁻⁴, 10⁻⁵, 10⁻⁶; shared part σ_c = 10σ_i and σ_c = 0; five seeds; the relation cycle
and the baseline cycle on the same streams; 4,000,000 acts, the last 2,000,000 settled. RTM's moved-pivot cycle,
unchanged. Kept: the depth each act, the law's depth each act, and the distance from the record to the stream.

## Predictions

- **N1 (the relation holds its own law).** The relation cycle's mean depth lies in [n̄* − 0.5, n̄* + 0.25], n̄* the
  act-by-act law averaged, at each σ_i, with and without the shared part.
- **N2 (so does the baseline).** The baseline cycle's mean depth lies in its own [n̄* − 0.5, n̄* + 0.25] at each σ_i,
  with and without the shared part.
- **N3 (the shared part cancels).** With σ_c = 10σ_i the relation holds deeper than the baseline at each σ_i, by the
  laws' gap to within 0.75 bits (the two bands' widths together).
- **N4 (the record holds the stream as before).** On the relation, the root mean square of e/w over the held settled
  acts lies in [0.2176, 0.2887] at each σ_i, with and without the shared part (RTM W2's band, worked there).

Reported, not predicted: the gap without the shared part against the law's; the share of acts the relation spends on
each side of the nexus; the record's error in u.

## Kills

N1 or N2: a cycle on a share of two amounts is not held to the first-passage law at the step its share moves, the law
met on one direction not carried to a relation. N3: what two streams share does not leave the cycle's depth, and reading
a relation gains nothing over reading against a fixed unit. N4: the record does not hold the stream in the first-passage
shape on a relation.

## What it cannot show

The series' own model, Gaussian steps in the logarithm of each amount, the shared part put in by construction; the
closure on J a premise. That a relation cancels a common factor is classical (a ratio of two amounts scaled alike is
unchanged; common-mode rejection); what is tested is whether the cycle's depth follows it with nothing told. Nothing of
which streams in the world share a part.

## Runs

### Run 1 (24 Dec 2026)

`python3 -I runs/nts/nts.py | diff - runs/nts/run1.txt` (5 min), reproduced by diff. **All four held.**

- **N1 held.** The relation cycle's depth against the act-by-act law: 7.047 against 7.065 and 7.060 against 7.023 at σ_i
  = 10⁻⁴ (shared part ten times, none), 8.660 against 8.607 and 8.605 against 8.600 at 10⁻⁵, 10.108 against 10.263 and
  10.197 against 10.264 at 10⁻⁶. Within 0.16 bits everywhere, within 0.07 above 10⁻⁶.
- **N2 held.** The baseline's: 6.000 against 6.007 and 7.172 against 7.205; 6.940 against 6.949 and 8.836 against 8.837;
  8.686 against 8.582 and 10.070 against 10.499, the last 0.43 below, inside the band.
- **N3 held.** With the shared part, the relation deeper than the baseline by 1.047, 1.720, 1.421 bits against the laws'
  1.058, 1.658, 1.681.
- **N4 held.** On the relation the held stream's root mean square e/w is 0.2201 to 0.2393, inside [0.2176, 0.2887].

Seen after, not predicted: the law's gap at 10⁻⁴ is 1.06, not the 1.68 worked at the start: the shared walk carried a
far from 1/√3 over the run, and the act-by-act law followed it. With no shared part the relation is shallower than the
baseline by 0.11 and 0.23 at 10⁻⁴ and 10⁻⁵, as the law has it (0.18, 0.24); at 10⁻⁶ it is deeper by 0.13 against the
law's −0.24, the slowest drift's seeds spreading by half a bit. The relation never crossed its nexus (b stayed greater
than a in every act): the cycle placed the share on one side of the nexus throughout, a test of the relation's depth and
not of crossing. The record's error in u, with the shared part, is 2.0 × 10⁻³ on the relation against 4.9 × 10⁻³ on the
baseline at 10⁻⁴.

**What it shows.** A cycle reading the share of two amounts, told nothing of either, holds the depth the share's own
movement gives, by the same first-passage law as on one direction. What the two streams share leaves the share, and so
leaves the cycle's depth: with a shared part ten times their own, the relation is held 1.0 to 1.7 bits deeper than
either amount read against a fixed unit. With nothing shared it is held about a quarter of a bit shallower, since the
relation carries both own parts. The cycle finds what is steady between two streams by reading their relation, with no
free parameter.

**What it is not.** The series' own model, the shared part put in by construction, Gaussian steps in the logarithms;
nothing of which streams in the world share a part. That a ratio cancels a common factor is classical (common-mode
rejection); the assembly with the cycle is not searched.


### Run 2: predictions (24 Dec 2026, Tom: "plan the measured pair"; written and committed before the run)

A measured pair from the same Jena file (MBM's zip, sha256 checked): the actual vapour pressure VPact and the saturation
vapour pressure VPmax, 420,551 rows at 10 minutes, none zero. Their share VPact/VPmax is the relative humidity (the
file's own rh agrees to 0.0074). Both rise and fall with the temperature, VPmax by it alone, VPact as far as the air's
water follows it. The relation's place is u = (2/π) atan(VPact/VPmax); its nexus, VPact = VPmax, is saturation, which
the stream touches (0.44% of rows at a share of 1) and does not cross. Each pressure alone is read against a fixed unit,
its own median over the record (8.86 and 11.82 mbar), where its slope on the stage is steepest: the baseline's best
case. RTM's moved-pivot cycle, unchanged, at cadences of 1, 2, 4 and 8 rows.

**Worked first, from the streams alone** (no cycle run): MBM's law written without σ, the depth n_m where a stream's
mean time to leave a slot of width 2⁻ⁿ from its middle equals π²/(8J(2ⁿ)) acts, measured on each stream's own first
passages from about 4,000 evenly spaced starts and interpolated in half bits (a scratch run, its code carried into the
script):

| cadence | n_m humidity | n_m VPact | n_m VPmax |
| --- | --- | --- | --- |
| 1 | 3.100 | 3.251 | 2.944 |
| 2 | 2.875 | 2.989 | 2.677 |
| 4 | 2.682 | 2.740 | 2.425 |
| 8 | 2.504 | 2.498 | 2.204 |

So the law already says what the relation gains here. It is steadier than VPmax, by 0.16 to 0.30 bits: the temperature
that moves VPmax moves VPact partly with it, and that part leaves the share. It is not steadier than VPact by itself, by
0.15 bits at 10 minutes and nothing at 80: the air's water moves slowly, and the share carries the temperature's daily
swing that VPact does not. A shared part cancels only as far as it is shared.

- **M1 (each held to its stream's law).** Each of the three cycles' mean depth, over the settled acts (the first tenth
  burned, as in MBM), lies in [n_m − 0.5, n_m + 0.25] at each cadence (MBY's band, held on the wind in MBM Z1).
- **M2 (the relation deeper than VPmax).** The humidity cycle holds deeper than the VPmax cycle at each cadence, as the
  laws' gaps (+0.16 to +0.30) give.
- **M3 (VPact deeper than the relation).** The VPact cycle holds deeper than the humidity cycle at cadences 1 and 2,
  where the laws' gaps are 0.15 and 0.11 bits; none is predicted at 4 and 8 (0.06, −0.01).
- **M4 (the count exact).** Each cycle's count agrees with whether the stream is in its kept slot in every act, tested
  in whole numbers (the pressures are read to 0.01 mbar; RTM run 2's lesson).

Kills: M1, the law met on one measured direction is not carried to a measured relation or to an amount read against a
unit; M2 or M3, the cycle's depth does not follow what the two streams share, as the law has it; M4, a script error.
Reported, not predicted: the gaps at 4 and 8, and the acts at saturation, whether the humidity cycle's kept slot then
holds the nexus. Script `runs/nts/nts2.py`, output `run2.txt`.


### Run 2 (24 Dec 2026)

`python3 -I runs/nts/nts2.py <zip> | diff - runs/nts/run2.txt` (33 s), reproduced by diff. **All four held.** The
script's n_m came out as the plan's, to the third place.

- **M1 held.** Depth against n_m: the humidity 2.961, 2.679, 2.458, 2.217 (−0.14 to −0.29); VPact 3.255, 2.995, 2.750,
  2.512 (+0.004 to +0.015); VPmax 2.897, 2.611, 2.395, 2.137 (−0.03 to −0.07). All inside [n_m − 0.5, n_m + 0.25].
- **M2 held.** The humidity deeper than VPmax at every cadence, by 0.065, 0.068, 0.063, 0.080, against the laws' 0.156,
  0.199, 0.257, 0.301.
- **M3 held.** VPact deeper than the humidity at 10 and 20 minutes, by 0.293 and 0.315 against the laws' 0.151 and
  0.114. At 40 and 80, not predicted, by 0.292 and 0.295 against 0.058 and −0.007.
- **M4 held.** Each count agreed with the truth, in exact rational arithmetic, in every act of every cadence. The plan
  said whole numbers; the places are arctangents and have none, so the test was made in exact rational arithmetic on the
  floating values the cycle reads, the nearest exact test there is.

Seen after, not predicted: the two pressures sit on their laws (within 0.07 bits), and the humidity falls below its own
by more as the act lengthens (0.14 to 0.29). So the relation gains less over VPmax than the law gives and loses more to
VPact. One reading, not tested here: the humidity moves in spells, quick through the morning and evening as the
temperature turns and still through the night, and a law from one mean time to leave a slot sets such a stream too deep,
as the wind's spells did (MBM run 2). At saturation, where the stream touches its nexus, the humidity cycle's kept slot
held the nexus in 1,778 of 1,790 settled acts at 10 minutes, and 225 of 225 at 80.

**What it shows.** On a measured pair the cycle on the relation holds the depth the relation's own movement gives, as
each amount's cycle does, and it gains over an amount only as far as the two share their movement: over VPmax, which the
temperature moves and which VPact partly follows, a little; over VPact, whose water moves slowly by itself, nothing, the
relation carrying the temperature's swing instead. The relation is not steadier than its parts in general; it is
steadier than a part by what that part shares with the other.

**What it is not.** One measured pair, at one place; the cycle's K on these streams, never theirs (R1810); a median as
each amount's unit, the baseline's best case. That relative humidity is steadier than saturation pressure is
meteorology's, known.


### Run 3: predictions (24 Dec 2026, Tom: "plan the crossing"; written and committed before the run)

Runs 1 and 2 never crossed the nexus: on the model b stayed above a in every act, and at Jena the humidity touched
saturation and did not cross. Here the share wanders across it. ln a = −L/2 and ln b = L/2, L held about 0, the nexus a
= b, by a walk pulled back to 0 (an Ornstein–Uhlenbeck walk): step σ_L each act, settled spread 1, so L is drawn at the
start from its settled law and the share u = (2/π) atan(e^L) spends a fifth of its acts within |L| < 0.25 of the nexus
and crosses it again and again. RTM's moved-pivot cycle, unchanged; σ_L = 10⁻², 3 × 10⁻³, 10⁻³; ten seeds; 4,000,000
acts, the first tenth burned. Nothing in the cycle marks the nexus: it is a place on the stage like any other.

**Worked first.** The step in the share is σ_L sech(L)/π, largest at the nexus, sech 0 = 1. So the law's depth, n* = −¼
log₂ 6 − ½ log₂(σ_L sech(L)/π) = n₀ + ½ log₂ cosh L, is least where a = b: n₀ = 3.501, 4.370, 5.162 at the three steps.
Averaged over the settled law of L in bins of |L|, the law lies above n₀ by 0.007 (|L| < 0.25), 0.051 (0.25 to 0.5),
0.184 (0.5 to 1), 0.445 (1 to 1.5), 0.761 (1.5 to 2) and 1.179 (2 to 3): the cycle should hold 0.75 bits shallower at
the nexus than at 1.5 < |L| < 2. The walk relaxes in about 2/σ_L² acts (2 × 10⁴, 2.2 × 10⁵, 2 × 10⁶), against a depth
settling in about 4ⁿ acts (128, 428, 1,283), so the depth has time to follow the law as the share moves; at 10⁻³ each
seed has about two settled relaxations, ten seeds twenty. The law's depth is taken act by act in the script, from the
stream alone, and averaged in each bin beside the cycle's.

- **X1 (the law at every distance from the nexus).** In each of the six bins of |L|, on each side of the nexus, the
  cycle's mean depth over the bin's settled acts (ten seeds pooled) lies in [n̄* − 0.5, n̄* + 0.25], n̄* the act-by-act
  law averaged over the same acts, at each σ_L.
- **X2 (shallowest at the nexus).** At each σ_L the cycle holds shallower within |L| < 0.25 than within 1.5 < |L| < 2,
  the two sides pooled, by the laws' gap (about 0.75) to within 0.75 bits (the two bands' widths together).
- **X3 (the record holds the stream as before).** In the nexus bin and in the 1.5 to 2 bin the root mean square of e/w
  over the held settled acts lies in [0.2176, 0.2887] (RTM W2's band) at each σ_L.
- **X4 (the count exact).** The count agrees with whether the stream is in the kept slot in every act, tested in exact
  rational arithmetic on the values the cycle reads (as run 2).

Kills: X1, a cycle on a relation is not held to its law across the nexus, the nexus marking the read where the law has
nothing; X2, the depth does not dip where the share moves fastest; X3, the record leaves the first-passage shape near
the nexus; X4, a script error. Reported, not predicted: the number of crossings; the depth by side of the nexus; the
share of misses in acts that cross it. Script `runs/nts/nts3.py`, output `run3.txt`.


### Run 3 (24 Dec 2026)

`python3 -I runs/nts/nts3.py | diff - runs/nts/run3.txt` (5 min), reproduced by diff. **All four held.** A control (acts
that cross L = ±1) and a line on the nexus as an edge of the kept slot were added to the script after the first run, for
what is seen after below; the first run's lines are unchanged.

- **X1 held.** In every bin of |L| to 3, on each side of the nexus, at each step, the depth lies within −0.244 to +0.050
  of the act-by-act law, inside [−0.5, +0.25]; most within 0.05.
- **X2 held.** The cycle holds shallower at the nexus than at 1.5 < |L| < 2 by 0.717, 0.765, 0.786 bits, against the
  laws' 0.754, 0.753, 0.758.
- **X3 held.** The held stream's root mean square e/w is 0.2263 to 0.2401 at the nexus and 0.2270 to 0.2321 at 1.5 to 2,
  inside [0.2176, 0.2887].
- **X4 held.** The count agreed with the slot in all 120,000,000 acts.

**Seen after, not predicted: the cycle marks the nexus.** The plan said nothing in the cycle marks it, and that was
wrong. The share crossed the nexus 11,436, 3,279 and 1,337 times a seed. An act that crosses it is missed in 0.0256,
0.0226 and 0.0223 of cases, against 0.0059, 0.0018 and 0.0006 of all settled acts. That is not because a crossing is a
large step: acts that cross L = ±1, a point with no part in the stage, are missed at 0.0057, 0.0000 and 0.0000, as any
act. Near the nexus, |L| < 0.25, the nexus is exactly an edge of the kept slot in 0.082 to 0.090 of acts, and it is that
edge in 98% to 100% of the misses at a crossing. A point such as L = ±1 is never exactly an edge.

Why, from the script: the pivot starts at the stage's middle, so the whole slot, at depth 0, has its edge at the join,
home and the horizon at once; each add moves the pivot by a quarter of the slot, so every edge after is a fraction with
a power of 2 below it, and the first halving's edges are the join and the nexus. The nexus is the K = 2 read's edge
(R1677), and the cycle, built from halvings, meets it as an edge again and again. So the dip in depth at the nexus is
the slope's, as the law has it (X2), and the extra misses at a crossing are the stage's: the nexus marked as the edge of
the read at K = 2, not as the place where two amounts balance. Not tested: a cycle whose whole slot has its edge
elsewhere than at the join, which would mark another point.

**What it shows.** Across the nexus a cycle on a relation holds the law at every distance from it, shallowest at a = b,
where the share moves fastest, by what the slope gives. The nexus is also where the cycle's own halvings put an edge:
one in eleven acts near it, the kept slot ends exactly there, and nearly every miss on crossing it is a crossing of that
edge.

**What it is not.** The series' own model; the nexus marked by the cycle's halving from the join, a fact of the K = 2
read and the pivot's first place, never of the two amounts; that a = b is a balance (R1753) is not what is seen here.


### Run 4: predictions (24 Dec 2026, Tom: "yes", to testing whether moving the pivot's first place moves the mark; written and committed before the run)

Run 3 read the nexus's mark as the cycle's: the pivot starts at ½, so the whole slot's edge is the join and the first
halving's the nexus, and every later edge is ½ plus a fraction with a power of 2 below it. If so the mark is where the
pivot starts, not where a = b. Here the same streams as run 3 (its step sizes, ten seeds, 4,000,000 acts, the first
tenth burned; a new seed) are read by two cycles side by side, alike but for the pivot's first place: p₀ = ½, as before,
and p₀ = u(L = 1) = (2/π) atan e = 0.775582985671415 as a float. Each cycle's edges are then p₀ plus a multiple of
2^−(n+2) at depth n.

**Worked first.** For the moved start, ½ − p₀ is an odd multiple of 2⁻⁵³ (checked: no trailing zero bits), so the nexus
is never exactly an edge at any depth below 51; the cycle holds about 4 to 7. The moved start's coarse marks are p₀
itself (L = 1), p₀ − ½ = 0.2756 and p₀ ± ¼ = 0.5256 and 0.0256, none of them the nexus or u(L = −1) = 0.2244. So L = −1
is unmarked under both starts and is the control. The depth law does not depend on p₀ (it is the stream's), so run 3's
worked offsets stand.

- **Y1 (the mark at the start).** Under p₀ = ½ the nexus is exactly an edge of the kept slot in some acts with |L| <
  0.25, and acts that cross it are missed more often than acts that cross L = −1, at each step (run 3, again). Under p₀
  = u(1) the nexus is never exactly an edge (share 0), and L = 1 is exactly an edge in some acts with |L − 1| < 0.25.
- **Y2 (the mark moves).** Under p₀ = u(1), acts that cross L = 1 are missed more often than acts that cross the nexus,
  and more often than acts that cross L = −1, at each step; under p₀ = ½ acts that cross the nexus are missed more often
  than acts that cross L = 1. The order swaps with the start.
- **Y3 (the depth is the stream's).** Under both starts the cycle holds shallower at the nexus than at 1.5 < |L| < 2 by
  the laws' gap to within 0.75 bits, as X2, at each step.
- **Y4 (the count exact).** Both cycles' counts agree with the slot in every act; both pivots stay exact (asserted).

Kills: Y1 or Y2, the mark is not where the pivot starts, and run 3's reading is wrong; Y3, where the pivot starts
reaches the depth, which would make the depth the cycle's and not the stream's; Y4, a script error. Reported, not
predicted: the miss shares at each crossing and their ratios to all acts. Script `runs/nts/nts4.py`, output `run4.txt`.


### Run 4 (24 Dec 2026)

`python3 -I runs/nts/nts4.py | diff - runs/nts/run4.txt` (6 min), reproduced by diff. **All four held: the mark is where
the pivot starts.**

- **Y1 held.** Under p₀ = ½ the nexus was exactly an edge of the kept slot in 0.063 to 0.078 of acts near it, and acts
  crossing it were missed at 0.0249, 0.0158, 0.0174 against 0.0058, 0.0007, 0.0000 for L = −1. Under p₀ = u(1) the nexus
  was never an edge (0.0000 at every step), and L = 1 was one in 0.031 to 0.075 of acts near it.
- **Y2 held.** Under p₀ = u(1) acts crossing L = 1 were missed at 0.0214, 0.0123, 0.0154, more than crossing the nexus
  (0.0140, 0.0009, 0.0000) or L = −1 (0.0032, 0.0046, 0.0003); under p₀ = ½, crossing L = 1 at 0.0061, 0.0003, 0.0000.
  The order swapped with the start.
- **Y3 held.** The depth at the nexus below that at 1.5 < |L| < 2: 0.710, 0.746, 0.767 under p₀ = ½ and 0.713, 0.755,
  0.782 under p₀ = u(1), against the laws' 0.750, 0.754, 0.757. Where the pivot starts does not reach the depth.
- **Y4 held.** Both counts agreed with the slot in all 240,000,000 acts; both pivots stayed exact.

Seen after, not predicted: at the coarsest step, under the moved start, crossings of the nexus were still missed at
0.0140, more than all acts (0.0059) and L = −1 (0.0032), though less than L = 1. At that step the cycle holds about 3.5
bits, and the moved start's grid at that depth has edges within a step's reach of ½ (p₀ − 17/64 = 0.5100, p₀ − 18/64 =
0.4943); a reading, not tested. At the two finer steps the nexus was missed no more than L = −1.

**What it shows.** Run 3's reading holds: the cycle marks the point its pivot starts from and the points a halving puts
an edge at from there, and nothing else. Started at the stage's middle, with its whole slot's edge at the join, it marks
the nexus, the K = 2 read's edge (R1677); started elsewhere it marks there instead, and the nexus is a point like any
other to it. The depth is the stream's, the same under either start. What a cycle has of the nexus is the stage's K = 2
edge, not the two amounts' balance.

**What it is not.** The series' own model; one other start; the marks are the cycle's halvings, a fact of how the pivot
moves (RTM's V), not of relation space.


### Run 5: predictions (25 Dec 2026, Tom: "yes", to testing why the measured humidity sits below its law; written and committed before the run)

Run 2 left the humidity's cycle 0.14 to 0.29 bits below its law n_m, more as the act lengthened, while the two pressures
sat on theirs. The reading offered: the humidity moves in spells, quick while the temperature turns and still while it
holds, and one mean time to leave a slot, taken over all starts, is long in the still spells and sets the law too deep.
MBM run 3 tested the same reading on the wind and the spells carried the excess of misses there (S1, S3 held). Here it
is carried over to the humidity, with RTM's moved-pivot cycle of run 2, unchanged, and MBM run 3's law written over
spells, unchanged: its exits (starts every 10th act, slot widths on a grid of quarter bits), its two limits and its
bands.

**The spells are classed by the temperature, not the humidity:** by how far the air temperature moves across the hour
about the act, |T(t + 3 rows) − T(t − 3 rows)|, cut in thirds over the record (the ends left out). Each third k, a share
p_k of the settled acts, has its own mean time to leave a slot from its middle, T_k(2⁻ⁿ), and rate r_k = π²/(8T_k). If
the spells change faster than the cycle settles, it misses at the average rate R(n) = Σ p_k r_k(n) and settles where R
meets J: n_s. If slowly, it settles in each at its own n_k, and its mean depth is n̄ = Σ p_k n_k. By Jensen's inequality
n_s ≤ n̄ ≤ n_m (MBM run 3). All are computed in the script from the streams alone; none was computed before this was
written. The cycle's depths are run 2's and are known; the bands about them are the law's, not fitted.

- **H1 (the spells carry the shortfall).** At each cadence the cycle's miss rate, (misses/ΣJ)·J(2ᵐ) at the depth found
  m, over the spell-written rate R(m), lies in [0.8, 1.6] (MBM X4's range: memoryless jumps, 8/π², times bursts of at
  least 1, up to MBY's 1.53).
- **H2 (the depth lies between the limits).** At each cadence the depth found lies in [n_s − 0.25, n̄ + 0.08] (MBM S2's
  band: bursts lower a depth by up to a quarter bit on the fixed grid, fewer on the moved pivot; jumps lift it by up to
  0.08).
- **H3 (each spell its own depth).** At 10 minutes the cycle's mean depth over the acts in each third lies in [n_k −
  0.5, n_k + 0.25].
- **H4 (the order carries it).** On the humidity rebuilt from its own 10-minute steps in shuffled order (five shuffles,
  the first value kept, round the ring), with its law from its own first passages by the same rule, the miss rate over
  the law's rate from the mean T lies in [0.8, 1.6] at each cadence (mean over the shuffles).

Kills: H1, the temperature's spells do not carry the humidity's excess (it is in something they do not class, or the
reading is wrong); H2, the depth does not lie between the limits; H3, a spell's depth is not set by its own first
passages; H4, the excess is not in the order of the steps. Reported: the miss rate over the law's from the mean T on the
recorded stream (the size of the excess), and n_m, n_s, n̄ beside the depth. Script `runs/nts/nts5.py`, output
`run5.txt`; the same zip.


### Run 5 (25 Dec 2026)

`python3 -I runs/nts/nts5.py <zip> | diff - runs/nts/run5.txt` (5 min), reproduced by diff. Thirds of the temperature's
move across the hour cut at 0.29 and 0.79 °C. The cycle's depths are run 2's, as they must be (2.961, 2.679, 2.458,
2.217). **H2, H3 and H4 held; H1 killed at 20, 40 and 80 minutes.** The excess is in the order of the humidity's steps;
the temperature's spells carry little of it.

- **H1 killed.** The cycle's miss rate over the spell-written rate is 1.25, 1.67, 1.97, 2.91 at 10, 20, 40, 80 minutes,
  against [0.8, 1.6]; from the mean T, 1.49, 1.94, 2.22, 3.13. Written over the temperature's spells the excess falls by
  7% to 16%, not to the law's range, and it grows as the act lengthens, where the wind's fell (MBM run 2).
- **H2 held.** n_s 3.026, 2.817, 2.631, 2.457; n̄ 3.072, 2.849, 2.655, 2.487; the depth found lies in [n_s − 0.25, n̄ +
  0.08] at each cadence, at 80 minutes by 0.010 above the floor. The limits lie close together and close to n_m (within
  0.07): the temperature's spells spread the humidity's law little.
- **H3 held.** At 10 minutes the depth held by third, 3.175, 2.959, 2.744 (still, middle, turning), lies 0.07 to 0.14
  below each third's own n_k, 3.245, 3.086, 2.880. Where the temperature turns, the humidity moves faster and the cycle
  holds shallower, as its own law gives.
- **H4 held.** On the humidity rebuilt from its own steps in shuffled order the cycle misses 1.00, 0.93, 0.93, 0.99
  times the law's rate, and holds within +0.007 to +0.041 of its law. The shortfall goes with the order.

**What it shows.** The humidity's shortfall below its law is in the order of its steps, as the wind's excess was (H4,
MBM X4), and the law holds by spell where spells are classed (H3). But the temperature's spells, by how fast it moves,
are not what carries it (H1): they spread the law by under a tenth of a bit, and the excess, which grows with the act,
stays. A reading, not tested: at longer acts the humidity's steps follow the day's swing one way for hours, a drift with
memory, so the stream sits off-centre in the slot it is held in and leaves it sooner than a first passage from the
middle; the law, taken from the middle, then sets the depth too deep, more so the longer the act. That would be the
order of the steps without a spell of size.

**What it is not.** One measured stream, one class of spells; the shuffle removes every kind of order at once and does
not say which kind carried the excess.


### Run 6: predictions (25 Dec 2026, Tom: "yes", to the drift test; written and committed before the run)

Run 5 found the humidity's excess of misses over its law in the order of its steps (gone when shuffled, H4) and not in
the temperature's spells of size (H1 killed). The reading to test: the humidity drifts one way for hours, so its steps
carry the sign of the last; the stream then sits off-centre in the slot it is held in and leaves it sooner than a first
passage from the middle, which the law takes. If so the excess is in the order of the steps' signs, not their sizes.
Three surrogates of the humidity, each rebuilt from its own 10-minute steps (the first value kept, round the ring) and
read at cadences of 1, 2, 4 and 8 rows by run 2's cycle, with each surrogate's law from its own first passages by run
5's rule; three draws each:

- **signs drawn afresh:** each step's size kept in its place, its sign drawn at random; the sizes' order kept, the
  signs' memory lost;
- **day blocks:** the steps cut into blocks of 144 (a day), the blocks shuffled; memory within a day kept, across days
  lost;
- **hour blocks:** blocks of 6 (an hour), shuffled; memory beyond an hour lost. Reported, not predicted.

The miss rate over the law's, from the mean T, is run 5's measure; on the recorded humidity it was 1.49, 1.94, 2.22,
3.13, and on fully shuffled steps 0.93 to 1.00. The law's range is MBM X4's, [0.8, 1.6].

- **D1 (the steps run one way).** On the recorded humidity the 10-minute steps' lag-1 correlation is positive, and so is
  the sum of their correlations over lags 1 to 6 (an hour).
- **D2 (the signs carry it).** With the signs drawn afresh the miss rate over the law's lies in [0.8, 1.6] at every
  cadence (mean over the draws).
- **D3 (the day keeps it).** With day blocks shuffled the miss rate over the law's stays above 1.6 at 20, 40 and 80
  minutes (mean over the draws), where the recorded humidity's was.
- **D4 (the depth follows).** With the signs drawn afresh the depth found lies in [n_m − 0.5, n_m + 0.25] at every
  cadence and draw, and within 0.1 of n_m on average at 80 minutes, where the recorded humidity lay 0.29 below.

Kills: D1, the steps do not run one way, and the reading fails at its start; D2, the excess is in the sizes' order and
not the signs'; D3, the memory that carries it is longer than a day; D4, the depth does not follow the law when the
signs lose their memory. The 0.1 in D4 is the shuffled stream's own spread about its law in run 5 (+0.007 to +0.041),
rounded up. Script `runs/nts/nts6.py`, output `run6.txt`; the same zip.


### Run 6 (25 Dec 2026)

`python3 -I runs/nts/nts6.py <zip> | diff - runs/nts/run6.txt` (5 min), reproduced by diff. **D1, D2 and D4 held; D3
killed.** The excess goes with day blocks as with every other surrogate, so what carries it is longer than a day or is
something every surrogate breaks.

- **D1 held.** The recorded steps' correlation is +0.471 at one lag, then +0.208, +0.170, +0.163, +0.155, +0.145; summed
  over the hour, +1.313. The humidity's steps run one way.
- **D2 held.** Signs drawn afresh, sizes kept in order: the miss rate over the law's is 1.11, 1.05, 1.03, 1.01, inside
  [0.8, 1.6].
- **D3 killed.** Day blocks shuffled: 0.98, 0.99, 0.91, 0.97, not above 1.6. Hour blocks: 0.91 to 0.95. Memory within a
  day, kept, does not keep the excess.
- **D4 held.** Signs drawn afresh: the depth lies −0.052 to +0.027 from its law in every draw and cadence, +0.012 on
  average at 80 minutes, against −0.287 recorded.

**What the kill says.** D2 held, but D3's kill takes away what D2 seemed to show. Every surrogate, signs drawn or blocks
shuffled, rebuilds the humidity by adding steps freely round the ring, and all of them lose the excess. What they all
lose, besides any order, is the bound: the recorded humidity stays between 0.08 and 0.5 of the stage, and rests at the
nexus at saturation (run 2: 0.44% of rows), while each surrogate wanders over the whole ring. So the excess is in
something longer than a day or in that bound, and not shown to be in the signs' memory. A reading, not tested: the law's
mean time to leave a slot, over all starts, is long where the stream is held, still against saturation or turned back at
its bounds, and those starts set the law deeper than the cycle, which misses where the stream moves.

**What it is not.** One stream; three kinds of surrogate, all unbounded; the order of the steps within a day kept and
found not to matter, the rest not separated.


### Run 7: predictions (25 Dec 2026, Tom: "yes", to the bound test; written and committed before the run)

Run 6 left two places for the humidity's excess of misses over its law: memory longer than a day, or the bound. The
recorded humidity stays between its least share and saturation (u from 0.082 to 0.5, the nexus), resting at saturation
in 0.44% of rows, and every surrogate so far added its steps freely round the ring. The reading: where the stream is
held, still at saturation or turned back at an edge, a slot is left late, so those starts lengthen the law's mean time
to leave and set the law deeper than the cycle. Two tests, with run 5's law and cycle unchanged.

**A bounded surrogate.** The humidity's 10-minute steps in shuffled order (three shuffles, a new seed), walked from the
first value and held inside the recorded range, [least, saturation]: a step that would carry it past an edge leaves it
at the edge, where it rests until a step carries it back. Beside it, the same shuffled steps walked freely round the
ring, as in runs 5 and 6.

**The law written by nearness to saturation.** On the recorded humidity, the spells of MBM run 3 and run 5 classed
instead by the humidity's own share, in thirds over the record: the top third nearest saturation. Each third's own mean
time to leave, T_k, its rate r_k, the average rate R(n) and n_s, as before.

- **B1 (the bound keeps it).** On the bounded surrogate the miss rate over the law's from the mean T is above 1.6 at 20,
  40 and 80 minutes (mean over the shuffles), as the recorded humidity's was (1.94, 2.22, 3.13).
- **B2 (free, it goes).** On the same steps walked freely it lies in [0.8, 1.6] at every cadence (mean over the
  shuffles), as in run 5 (H4).
- **B3 (the starts near saturation are slow).** At each cadence, at the law's depth n_m, the mean time to leave a slot
  from starts in the top third is longer than from starts in the bottom third.
- **B4 (written by nearness, the law meets the cycle).** At each cadence the cycle's miss rate over the rate written by
  the humidity's thirds, R(m), lies in [0.8, 1.6].

Kills: B1, holding the steps inside the bound does not keep the excess, and it is not in the bound (then in memory
longer than a day); B2, a script fault, since run 5 found it; B3, the starts near saturation are not the slow ones; B4,
the law written by where the stream stands does not meet the cycle. B1 and B3 could hold while B4 fails: the bound would
then carry the excess without thirds of the share being the right classes. Script `runs/nts/nts7.py`, output `run7.txt`;
the same zip.


### Run 7 (25 Dec 2026)

`python3 -I runs/nts/nts7.py <zip> | diff - runs/nts/run7.txt` (10 min), reproduced by diff. **B2 and B3 held; B1
killed; B4 killed at 80 minutes only.** The bound does not carry the excess; where the humidity stands does, at 10 to 40
minutes.

- **B1 killed.** The shuffled steps held inside [0.0818, 0.5], resting at saturation in 0.87% to 0.94% of acts (recorded
  0.44%), give a miss rate over the law's of 1.16, 1.12, 1.11, 1.16: a little above the free walk's, far from above 1.6.
- **B2 held.** The same steps walked freely: 0.98, 0.93, 0.93, 0.98.
- **B3 held.** At the law's depth the mean time to leave a slot is 157.5, 101.5, 68.1, 45.7 acts from starts nearest
  saturation against 33.9, 21.5, 13.8, 9.7 from the driest third. But the slowest third is the middle one at three
  cadences (136.4, 117.3, 101.3, 87.7): the share leaves a slot soonest in dry air and latest in humid air, and the
  bound is not where it is slowest.
- **B4 killed at 80 minutes.** Written over thirds of the humidity's own share, the cycle's miss rate over the law's is
  0.91, 1.00, 1.03 at 10, 20, 40 minutes, inside [0.8, 1.6], and 1.60 at 80, over the edge in the third decimal (the
  verdict's test). From the mean T it was 1.49, 1.94, 2.22, 3.13. n_s, 2.913, 2.665, 2.451, 2.294, lies by the depth
  found (2.961, 2.679, 2.458, 2.217).

**What it shows.** The humidity's excess over its law, and so its shortfall in depth, is in how its pace differs with
where it stands: starts in dry air leave a slot four to nine times sooner than starts in humid air, and one mean time to
leave a slot over all starts is long, set by the slow humid starts, while the cycle misses at the average of the rates.
Written by the humidity's own level, the law meets the cycle at three cadences of four and nearly at the fourth: the
fast-spell limit n_s lies within 0.08 of the depth found at every cadence. Not the bound (B1), not the temperature's
pace (run 5, H1), not the order within a day (run 6, D3). A reading, not tested: the order of the steps mattered in runs
5 and 6 because every surrogate cut the tie between a step's size and where the stream stood when it took it.

**What it is not.** One measured stream; the classes are the stream's own level, a measured variable, cut in thirds and
not searched over; at 80 minutes the law written so is at the edge of its range.

