# SHN: a shock through the nest

26 December 2026. Tom: "Do both" (put the chain right, then plan a shock through the nest). The code was checked free
first: no `plans/shn-plan.md`, no `runs/shn/`, no "SHN" in SPN. Held with R1809, not ruled; nothing in the paper rests
on it. Synthetic data on the series' own model: it shows what follows from the premises and is never evidence about the
world.

## The question

BYT runs 7 and 12 found that a storm takes the cycle down several levels at once, and that the cycle carries the storm
for as long as its climb back lasts. FKP found that in the levels demo's nest every level finds its own K from its own
count, and that one criterion moved by the whole's own count holds the whole at its share. This asks what a shock does
to such a nest: after every level's K is knocked to 2 at once, how long does each level take to come back, in what
order, and does the handed criterion carry the shock after the levels are back?

## The test

`nested-levels.html`'s found panel, carried to Python (`runs/shn/shn.py`). Part 1 checks the carrying: the page's
mulberry32 and act, run as its `found()`, give FKP run 1's printed values for 4·4 and 2⁴ in the handed mode, to the
digits printed. That is a check, not a prediction, and it was seen before this plan (the port matched on the first try;
the reference strings typed into the check were wrong and were replaced with run 1's own).

Part 2: the same act, vectorised over 400 seeds with numpy's generator. The whole's K 8, q = 0.2, the nests 4·4, 4³, 2⁴,
2⁶ and 2⁸, both modes ("each to its own limit", each level's criterion q; "the whole held", one criterion q_h moved by
the whole's count). Settled for 8,000 acts, then every level's log₂ K set to 1 (K = 2) at once, the criterion left
where it is, and followed for 6,000 acts. Measured on the seeds' mean at each act:

- **T90** of a level: acts after the shock until its mean log₂ K is within 0.15 (about 10% in K) of its settled value,
  the mean over the 2,000 acts before the shock.
- **Overshoot**: the parts' highest mean log₂ K above their settled value.
- **Back**: acts until the parts' mean log₂ K, or the criterion's mean log₂ q_h, stays within 0.15 of settled for 300
  acts.
- **The whole missed** in the windows 0–100, 100–300, 300–1,000, 1,000–3,000 and 3,000–6,000 acts after the shock.

## Worked first, from the composition law

A level's miss chance is the composition law with its cap: p = E[min(1, |S|·K_above/π)], S the sum of the m lumping
errors, each even over a place of width π/K. It depends on m and K/K_above alone. The whole's, with the errors of all
N_L lumpings at every level summed as a bell: p_w = E[min(1, |Z|·σ·K_top/π)]. A level's log₂ K moves up 0.25 p and down
0.25 (1 − p) q/(1 − q) an act, as the page has it; in the handed mode log₂ q_h moves down 0.1 p_w and up
0.025 (1 − p_w). Iterated on the means (`meanfield` in the script, printed as the "law" row beside each run), this
gives:

- **Each to its own limit: a level adds a fixed time, not a fixed factor.** In K, a level's climb is first order:
  dK/dt ∝ (K_above · const − K), the time constant 1/(0.0625 ln 2) ≈ 23 acts at q = 0.2. Each level aims at a target set
  by the level above, so the levels come back top first, each about 29 acts after the one above. T90 is 54 acts at the
  top (51 with fours), and at the parts 89 at depth 2, 122 at 3 (fours), 152 at 4, 209 at 6 and 267 at 8. Depth 8 over
  depth 4 is 1.76. This is not BYT's climb: there a level is won by credits of 1/W(n), and W about quadruples a level, so
  each level takes about four times the one before. The found staircase moves log₂ K at a steady rate.
- **The whole held: the criterion carries the shock.** The shock makes the whole miss often (0.33 to 0.66 over the first
  100 acts), and each miss pushes the criterion down. The law has it fall from 0.155–0.166 to 0.039 at depth 2, 0.019 at
  3, 0.017 at 4, 0.0066 at 6, and to its floor, 0.005, at 8. A small criterion takes a level down slowly and up as fast
  as ever, so the levels climb past where they settled: the parts' log₂ K overshoots by 1.92 at depth 2, 3.39 at 3, 4.14
  at 4, 6.68 at 6 and 7.95 at 8 (K 2⁸ times too fine at depth 8). Meanwhile the whole misses far less than q: 0.13,
  0.082, 0.074, 0.045, 0.042 over acts 100 to 300. The criterion climbs back at most 0.025 an act and is back after
  302, 367, 378, 448 and 474 acts; the parts after 359, 438, 461, 638 and 747, against 89, 122, 152, 209 and 267 with
  each level to its own limit (2.8 to 4.0 times as long).

## Predictions

- **S1 (a level adds a time).** With each level to its own limit, the parts' T90 at depth 8 over depth 4 is between 1.4
  and 2.5 (law 1.76; a climb that took four times as long a level would give about 16; the band a choice).
- **S2 (the law's times).** With each level to its own limit, every level's T90 is within 40% of the law's (the line a
  choice; FKP found the staircase a few percent above the law at each level).
- **S3 (the parts overshoot).** In the handed mode the parts' mean log₂ K rises more than 1 above settled at every nest,
  and at depth 8 more than twice as far as at depth 2 (law 1.92 to 7.95).
- **S4 (the whole held too well).** In the handed mode the whole misses under 0.15 over acts 100 to 300 at depth 3 and
  deeper, and under 0.2 at depth 2 (law 0.042 to 0.082, and 0.13).
- **S5 (the criterion carries it).** In the handed mode the parts come back more than twice as late as with each level to
  its own limit, at every nest (law 2.8 to 4.0), and the criterion comes back within 40% of the law's time (the line a
  choice).

## Kills

S1: a level costs a factor, not a time, as BYT's climb does. S2: the law's mean field does not give the found
staircase's times. S3 or S4: a criterion moved by the whole's count does not carry a shock past the levels' own return.
S5: the parts come back when their own limits do, the criterion no slower.

## What it cannot show

The series' own model; the staircase's steps, the criterion's steps and floor, the start, the shock (every level to 2 at
once, the criterion left) and the whole's K are put in; q is chosen. That a nest of cycles carries a shock in its
criterion says nothing of whether a thing does (R1809). First-order cascades, staircases and loops with a slow outer
setting overshooting are classical (control theory; Levitt 1971); what is asked is only what the found nest does.

## Run 1 (26 Dec 2026)

`python3 -I runs/shn/shn.py | diff - runs/shn/run1.txt` (21 minutes), reproduced by diff. Part 1: the page's `found()`
carried to Python gave FKP run 1's printed values for 4·4 and 2⁴ in the handed mode, digit for digit. **S1 to S5 held.
With each level to its own limit, a shock to the nest is gone in a fixed time a level, top first: the parts of eight
levels of pairs are back after 320 acts, against 179 for four. With one criterion handed down from the whole's count,
the shock is carried by the criterion. The shock pushes it to between a sixth and a thirtieth of where it settled, and
at six and eight levels to its floor. The parts then climb 2.2 to 7.3 doublings too fine and hold the whole far below its
share. They come back 2.4 to 3.9 times as late as with each level to its own limit.**

| nest | parts' T90, own limit (law) | parts over, handed (law) | whole missed, acts 100–300, handed (law) | q_h lowest (law) | q_h back (law) | parts back: handed, own limit |
| --- | --- | --- | --- | --- | --- | --- |
| 4·4 | 100 (89) | +2.19 (+1.92) | 0.106 (0.130) | 0.0265 (0.0394) | 336 (302) | 386, 100 |
| 4³ | 129 (122) | +3.80 (+3.39) | 0.066 (0.082) | 0.0120 (0.0191) | 413 (367) | 487, 129 |
| 2⁴ | 179 (152) | +4.94 (+4.14) | 0.055 (0.074) | 0.0079 (0.0170) | 446 (378) | 539, 179 |
| 2⁶ | 257 (209) | +6.67 (+6.68) | 0.052 (0.045) | 0.0051 (0.0066) | 488 (448) | 626, 257 |
| 2⁸ | 320 (267) | +7.28 (+7.95) | 0.072 (0.042) | 0.0050 (0.0050) | 502 (474) | 779, 320 |

- **S1 held.** With each level to its own limit, the parts' T90 at depth 8 over depth 4 was 1.79 (law 1.76). The top
  came back in 62 to 68 acts at every depth, and each level below it 25 to 61 acts after the one above.
- **S2 held, at its edge.** Every level came back later than the law gives, by 6% to 40%. The largest, 40% (123 acts
  against 88), was the second level from the top in 2⁶, against a line of 40%.
- **S3 held.** The parts overshot by 2.19 at depth 2 rising to 7.28 at depth 8, more than twice as far.
- **S4 held.** Over acts 100 to 300 the whole missed 0.106 at depth 2 and 0.052 to 0.072 deeper.
- **S5 held.** The parts came back 2.43 to 3.86 times as late as with each level to its own limit, and the criterion in
  1.06 to 1.18 times the law's time.

**Seen after, not predicted.**
- *The law runs fast.* Every level, in both modes, came back later than the mean field gives: 6% to 40% with each to its
  own limit, and 17% to 94% in the handed mode, most at the top of the deep nests. Why was not worked out. The
  ordering, the steady time a level and the criterion's times are the law's.
- *The floor binds.* At depths 6 and 8 the criterion went to its floor, 0.005, which is put in (0.0051 and 0.0050).
  There the overshoot is set by the floor as much as by the shock: at depth 8 it was 7.28 against the law's 7.95, and
  the whole missed 0.072 over acts 100 to 300, more than the law's 0.042.
- *Once back, the whole holds at its share.* From act 300 to 1,000 the whole missed 0.185 to 0.202 in the handed mode,
  and 0.200 from act 1,000 on. The criterion is back within 336 to 502 acts and the parts within 386 to 779: the
  carrying is over, not a lasting change.

**What it shows.** In a nest whose levels each find their K from their own count, a shock that knocks every level coarse
is undone top first, since each level aims at the K of the one above. Each level adds a steady time, about 30 acts here
and up to 61 just below the top, not a factor: this staircase moves log₂ K at a steady rate, where BYT's cycle wins a
level with credits that take about four times as long a level. When the criterion is handed down from the whole's count,
the shock is carried by the criterion. It is pushed low while the whole misses, and a low criterion takes the levels
down slowly and up as fast as ever, so they climb past where they settled. The whole is then held far better than its
share until the criterion has climbed back, at most 0.025 in log₂ an act. So a nest that holds its whole at a share by
one handed criterion pays for a shock twice, in the misses during the shock and in parts held too fine after it, and the
deeper the nest the more.

**What it is not.** The series' own model; the staircase's steps, the criterion's steps and floor, the start and the
shock are put in; q is chosen. A slow outer setting that overshoots after a disturbance is classical in control. That a
nest of cycles carries a shock in its criterion says nothing of whether a thing does (R1809).

**In the chain** (26 Dec 2026, Tom: "Update the chain"): `plans/written-levels.md`, the nineteenth update, steps 7 and 9;
a sentence for §4 offered there, added the same day (Tom: "Add and record").

## Run 2: why the law runs fast (planned 26 Dec 2026)

Tom: "Work out why the law runs fast". Run 1 found every level coming back later than the mean field gives, 6% to 40%
with each level to its own limit and 17% to 94% handed. The law takes a level's miss chance to be the composition
law's, p = E[min(1, |S|·K_above/π)]: the lumping errors uniform and independent, and the slot's edge at a random place.
Two things in the act could break that, and they are told apart here.

**The lattice (worked first).** Above the parts, a level's input is the wrapped sum of the lumped values below it, so it
lies on the lower level's grid, π/K below apart. Where the K's are small, as just after the shock, the errors are then
neither even nor independent, and the edges are not at random places. Worked in fractions: with every level of 4·4 at
K = 2, the parts' lumps are ±π/4, their sums of four wrap to −π/2 or 0, and at K = 2 both lump with the same error,
+π/4. Four such errors add to π, which wraps to nothing, so the top misses 0 times in 16 of the 16 inputs, against the
law's 0.836. A level waiting on the grid below it climbs late, and the law knows no grid. Settled, the K's are large
and not in whole ratios, so the grid hardly shows, as FKP found (the staircase a few percent above the law).

**The spread.** The law follows each level's mean log₂ K; the run has 400 seeds, each its own path, and the top steps
a whole +0.25 or −0.0625 an act. The miss chance is flat at 1 for small K and falls after, so a spread of paths can
move the mean slower or faster than the mean path; which, and by how much, was not worked out.

**The test** (`runs/shn/shn2.py`; 4,000 acts settled, 3,000 after the shock, 400 seeds; the five nests and two modes of
run 1). Three arms on the same shock, and one tally:
- **A, the act**, as run 1 (`shock()`, a new seed).
- **B, the law with each seed's noise**: each group's miss drawn with the law's p at that seed's own K and K above, and
  the whole's with the law's w. The spread kept, the grid taken away.
- **D, the act dithered**: each value lumped as lump(x + δ) − δ, δ even over one place and new for every value and act
  (subtractive dither, classical: Roberts 1962; Schuchman 1964), which makes the errors even and independent of the
  input. The act's own noise kept, the grid taken away.
- **The tally**: in arm A, over acts 0 to 100 after the shock, each level's misses against the law's p summed over the
  same groups at the same K and K above.

## Predictions, run 2

- **G1 (the worked case).** The act at fixed K, every level of 4·4 at 2: the top misses 0 in 400,000 draws (worked in
  fractions; edges a symmetry fixes, R1644, could give ties in floating point, and then the count is said).
- **G2 (the grid lowers the miss chance).** In arm A's tally the levels above the parts miss less often than the law
  gives at the same K's, at every nest, the parts' own level within 10% of it (the line a choice).
- **G3 (without the grid, the law).** With each level to its own limit, arms B and D bring every level back within 10%
  of the law's T90 (the line a choice; run 1's gaps were 6% to 40%).
- **G4 (the handed mode too).** Arms B and D bring the parts back within 15% of the law's time in the handed mode (the
  line a choice; run 1's gaps there were up to 94%).
- **G5 (the act as in run 1).** Arm A's T90s are within 10% of run 1's at every level (the line a choice: a new seed and
  a shorter settling).

**Kills.** G2: the grid does not lower the miss chance after the shock. G3 or G4 with B outside and D inside: the spread
matters. G3 or G4 with D outside: something in the act other than the grid and the spread.

**What it cannot show.** The series' own model, as run 1. Dither is put in to take the grid away and is not proposed for
the cycle. Why the run is slow says nothing of a thing (R1809).

## Run 2 (26 Dec 2026)

`python3 -I -u runs/shn/shn2.py > runs/shn/run2.txt` (13 minutes; plan a677945 and script pushed before the run), reproduced by diff.
**G1, G2, G3 and G5 held; G4 was killed, by arm B at one nest. The law runs fast because of the grid. Above the parts,
each level's input lies on the grid of the level below, and while the K's are small the lumping errors are neither even
nor independent. Then a level misses less often than the law gives at the same K's, and climbs late. Take the grid
away, by drawing the law's own miss chance at each seed's K's (B) or by dithering the act (D), and every level comes
back with the law.**

| nest | T90 over the law's, own limit: A (the act) | B | D | tally: levels above the parts, misses over the law's |
| --- | --- | --- | --- | --- |
| 4·4 | 1.13 to 1.25 | 1.08 | 1.02 to 1.04 | 0.840 |
| 4³ | 1.11 to 1.25 | 0.99 to 1.02 | 0.99 to 1.02 | 0.79 to 0.92 |
| 2⁴ | 1.07 to 1.31 | 0.92 to 0.99 | 0.94 to 0.97 | 0.73 to 0.93 |
| 2⁶ | 1.07 to 1.31 | 0.91 to 1.02 | 0.91 to 1.01 | 0.64 to 0.89 |
| 2⁸ | 1.22 to 1.40 | 1.01 to 1.06 | 0.98 to 1.02 | 0.58 to 0.83 |

- **G1 held.** With every level of 4·4 at K = 2 the top missed 0 times in 400,000 draws, as worked in fractions (the
  law: 0.836). The inputs above the parts were −π/2 and 0 alone. No ties flipped in floating point.
- **G2 held.** Over acts 0 to 100 after the shock, each to its own limit, the parts' own level missed 0.96 to 1.01 of the
  law's chance, and every level above them missed 0.58 to 0.92 of it, least in the middle of the deep nests.
- **G3 held.** With each level to its own limit, B brought every level back within 9% of the law's T90 and D within 9%;
  the act, A, came back 7% to 40% late, as in run 1.
- **G4 killed.** In the handed mode D brought the parts back within 6% of the law's time at every nest, and B within 6%
  at four. At 2⁴, B's parts came back in 552 acts against the law's 461 (1.20; the line was 15%). The plan said a
  kill with B outside and D inside would mean the spread matters. At the same nest B's every T90 was within 6% of the
  law's and its criterion back within 3%, while its parts' "back" (within 0.15 for 300 acts) came late. Whether that is
  the spread or the measure's own noise on one nest of 400 seeds was not settled. A new run with its own prediction would
  settle it, more seeds or several draws of B.
- **G5 held.** Arm A's T90s were within 10% of run 1's at every level, in both modes.

**Seen after, not predicted.**
- *The handed mode's T90s are the grid's too.* There A's T90s ran 17% to 97% over the law's, most at the top of the deep
  nests; B's and D's were within 9%.
- *The grid also raises where the levels settle.* Settled, each to its own limit, the act's parts sat 0.11 to 0.25 in
  log₂ K above D's (8% to 19% in K), and D's 0.11 to 0.21 above the law's. B's settled with D's. So FKP's "a few percent
  above the law at each level" is two things of about the same size: the grid, and the noise of single acts, which B
  and D both keep. It is not the staircase's own rule.
- *The handed mode's parts back hardly moved.* A's parts came back 0.97 to 1.12 of the law's time; the criterion's
  slow climb sets that time, and the grid adds little to it.

**What it shows.** The mean-field law assumes each level's lumping errors are even, independent and fall at random
against the edges of the level above. In the nest they are not: a level's input is the wrapped sum of the lumped values
below it, so it sits on that level's grid. Where the K's are small, after a shock, the grid lines up with the edges and
the errors pile up together. At every level at K = 2 in 4·4 the four errors are all +π/4, add to a whole π, and wrap to
nothing: the top cannot miss. A level then climbs only as fast as the grid below it fills in, and the deeper the nest
the more levels wait. Dither takes the grid away and the law is had back. The spread of the seeds' paths, which the law
also leaves out, moved the times by under a tenth here, with one measure at one nest unsettled (G4).

**What it is not.** The series' own model. Dither is put in to take the grid away and is not proposed for the cycle;
that a lumped sum sits on its grid is classical in quantization (Widrow 1956; Sripad and Snyder 1977, on when the
errors are even and independent; Schuchman 1964, dither). That the nest climbs late says nothing of a thing (R1809).
