# FKP: the found K panel in the levels demo

25 December 2026. Tom: "return to the demo"; "Plan the found K panel". The code was checked free first: no
`plans/fkp-plan.md`, no `runs/fkp/`, no "FKP" in SPN. Held with R1809, not ruled; nothing in the paper rests on it. Synthetic
data on the series' own model: it shows what follows from the premises and is never evidence about the world.

## The question

`nested-levels.html` hands each level its K from a search that compares written values with exact ones over 3,000
draws, a comparer outside the nest. Since it was built, CFK found that a cycle moved by its own count, the leftover read
one bit finer about the kept middle, finds the K its writes need (CFK run 1), and that a whole's count can hand the
levels below their criterion (CFK run 2). This plan adds a third panel in which every level finds its own K that way,
with nothing outside the nest, and asks whether it lands where the demo's search does.

## The panel

The demo's model is unchanged: N parts, turns in a half turn, composed by adding turns; a level's inputs written at its
K (the slot's middle) and composed m at a time; the whole read at the whole's K, given (4, 8 or 16). The panel shows the
packaging chosen, drawn as the nested panel is, its K values moving live. The figures are the same three: the whole
missed (over the last 2,000 wholes), K at the parts, and wholes. Each act is one whole.

- **Each level's K is found by its own count.** For each group of m inputs at a level, a hold means the composite of the
  m written inputs lies in the same slot of the level above as the composite of the inputs as they came. This is the
  demo's own test for a level, and the leftover read is the same identity (CFK F5). After each act, log₂ K moves up by
  a quarter for each miss and down by q/(1 − q) of a quarter for each hold, averaged over the level's groups. So it
  settles where the level misses q (CFK run 1's staircase). K is used as the nearest whole number, from 2 to 2²⁰. Every
  level starts at K = 2.
- **"Each level to its own limit"**: each level's criterion is the misses allowed, q. This is the found counterpart of
  the demo's first mode.
- **"The whole held"**: one criterion, q_h, shared by every level, is moved by the whole's own count. log₂ q_h falls 0.1
  after the whole misses and rises q/(1 − q) of 0.1 after it holds, from a start at q, held between 0.005 and 0.5. So
  the whole settles where it misses q (CFK run 2's handed criterion, turned to a top whose K is given). This is the
  found counterpart of the demo's second mode, which scales every level by one factor.
- Hook: `window.__nest.found(shape, Ktop, q, mode, acts, seed)`, returning each level's settled K (the geometric mean
  over the second half of the acts), the settled q_h and the whole's miss rate over the second half. No text on the
  page (21 Dec rule).

## Worked first, from the composition law

A level of m inputs written at K, against a slot of K_above, misses with chance about 0.230 √m · K_above/K (CFK run 1;
the linear law, loose where the miss rate is large). The whole's error is the sum of every lumping in it. A level whose
inputs number N_L in the whole adds N_L lumpings of width 1/K_L. So the whole misses with chance about
0.230 · K_top · √(Σ_L N_L/K_L²).

- **Each to its own limit.** Each level misses q against the level above. That is the demo's search (`levelK`): the
  same test, the same target. So the found K values should be the searched ones, the staircase's bias aside (CFK run
  1's found K ran 4% to 9% above the linear law).
- **The whole held, handed.** With one criterion q_h at every level, K_L = 0.230 √m_L · K_above/q_h. Writing r =
  q_h/0.230, and n_L for the number of levels from L to the top, K_L = K_top · √N_L / r^(n_L), and each level adds
  r^(2n_L)/K_top² to the sum. So the whole misses q when Σ_{n=1..D} r^(2n) = (q/0.230)², D the number of levels. The
  handed criterion depends only on q and the depth, not on how the parts are split. At q = 0.2: q_h = 0.163 at depth 2,
  0.155 at 3, 0.153 at 4, 0.151 at 6 and 8. At q = 0.1: 0.093 at depth 2, 0.092 at 3 and 4.
- **Handed against one factor.** The demo's "whole held" scales every level by one factor. The handed criterion instead
  makes each level the same ratio to the one above, so a deep nest compounds that ratio down to the parts. At q = 0.2,
  the law's parts' K for the handed nest over the demo's searched one-factor parts' K is 1.07 to 1.16 at depth 2, 1.30
  at 3, 1.45 and 1.64 at 4, 2.54 at 6 and 4.31 at 8. At q = 0.1 it is 0.85 to 1.08 at every depth to 6: there each
  level's own ratio is already large, and the one-factor scaling is small.

The demo's searched values used below come from its own `throttle` at the whole's K 8 (`runs/fkp/check.mjs` prints them
beside the found ones).

## Measured

`runs/fkp/check.mjs` drives the page's hook in headless Chromium. Settings: the whole's K 8; q = 0.2 for one level (16,
64, 256 parts) and the nests 4·4, 8·8, 16·16, 4³, 2⁴, 4⁴, 2⁶ and 2⁸; q = 0.1 for one level and the nests of depth 2 to 4
(the deeper ones need parts' K past the demo's searched cap of 16,384). 40,000 acts a setting, five seeds; the settled
values are the means over the seeds.

## Predictions

- **O1 (each to its own limit, found where searched).** Every level's found K is within 10% of the demo's searched K, at
  every setting (CFK run 1's bias 4% to 9%; the line a choice).
- **O2 (the same whole).** At every nested setting, the found whole misses within 0.03 of the searched panel's miss rate
  at its own K values (0.26 to 0.35 at q = 0.2; the binomial spread over 20,000 wholes is under 0.004; the line a choice).
- **H1 (the whole held by its own count).** In the handed mode, the whole misses within 0.02 of q at every nested setting
  (CFK G1's line).
- **H2 (the criterion handed is the law's).** q_h is within 25% of the law's value at every nested setting (CFK G2's
  line).
- **H3 (one depth, one criterion).** The depth-2 nests 4·4, 8·8 and 16·16 settle within 15% of each other in q_h, at each
  q. The depth-4 nests 2⁴ and 4⁴ do the same (CFK G3's line).
- **H4 (handing compounds).** At q = 0.2, the handed nest's parts' K over the demo's searched one-factor parts' K is
  below 1.5 at depth 2 and above 2 at depths 6 and 8 (the law's 1.07 to 1.16, 2.54 and 4.31; the lines are choices,
  between them).

## Kills

O1 or O2: a level's own count does not find the K the demo's outside search does. H1 or H2: the whole's count does not
hand the levels the criterion the composition law gives. H3: the criterion handed depends on more than depth. H4: a
shared handed criterion does not cost a deep nest finer parts than one factor does.

## What it cannot show

The series' own model; the staircase steps, the start at K = 2, the cap at 2²⁰ and the whole's K are put in; q is
chosen, as in the demo. That a nest of cycles can find its Ks from its own counts says nothing of whether a thing does
(R1809). Error budgets adding in quadrature and up-and-down staircases are classical (Levitt 1971; CFK).

## Run 1 (25 Dec 2026)

`node runs/fkp/check.mjs | diff - runs/fkp/run1.txt` (50 s), reproduced by diff. The first try stopped before any
setting ran (the ES import did not find the installed Playwright); the script was made to load it by `require` and
committed, and this is its first output. **O2 and H1 to H4 held; O1 was killed. Each level of the nest finds its own K
from its own count, nothing outside the nest, and the whole misses what the search's does. When the criterion is handed
down from the whole's count, the whole holds at q exactly, at the law's criterion, which depends only on depth.**

- **O1 killed.** The found K runs 0.95 to 1.45 times the searched, more the deeper the level. Split up (seen after,
  from the printed numbers): the top level is 0.95 to 1.21 times the searched, and each step down, found over searched,
  is 0.95 to 1.09, 1.03 on the mean over 34 steps. The staircase sits a few percent above the least K at every level,
  as CFK run 1's did, and down a nest of D levels that compounds. The line, 10% at every level, was set from CFK run 1's
  single level and was not worked through the compounding: a threshold not worked out from the law, recorded so. Where
  the top level runs farthest above, 1.11 to 1.21 at q = 0.1 with pairs or fours, the staircase's bias at a small K was
  not worked either.
- **O2 held.** The found whole missed 0.253 to 0.331 at q = 0.2 and 0.107 to 0.110 at q = 0.1, within 0.017 of the
  searched panel's 0.259 to 0.348 and 0.106 to 0.121.
- **H1 held.** In the handed mode the whole missed 0.200 at q = 0.2 and 0.100 at q = 0.1 at every nest.
- **H2 held.** The handed criterion was 0.976 to 0.997 times the law's (0.1485 to 0.1614 at q = 0.2; 0.0903 to 0.0925
  at q = 0.1).
- **H3 held.** The depth-2 nests 4·4, 8·8 and 16·16 handed down 0.1614, 0.1609, 0.1593 at q = 0.2 and 0.0925, 0.0918,
  0.0920 at q = 0.1, within 2%. The depth-4 nests 2⁴ and 4⁴: 0.1508 and 0.1512, 0.0903 and 0.0915.
- **H4 held.** At q = 0.2 the handed parts' K over the searched one-factor parts' K was 1.20 to 1.35 at depth 2, 1.54 at
  3, 1.99 and 1.93 at 4, 3.44 at 6 and 6.18 at 8. That is above the law's 2.54 and 4.31 at the deep end, since the
  staircase's few percent compound there too. At q = 0.1 it was 1.01 to 1.23.

**What it shows.** In the demo's nest every level can find its K by its own count, with no search and no exact values:
the levels settle where the search puts them to within a few percent a level, and the whole misses what it does. With
one criterion handed down from the whole's count, the whole holds at its allowed misses with nothing else chosen. The
criterion handed is the composition law's, set by q and the number of levels alone, not by how the parts are split. And
a shared criterion makes every level the same ratio to the one above, so a deep nest pays at its parts: at a fifth
missed, six levels of pairs need parts about 3.4 times finer than scaling every level by one factor, eight levels about
6.

**What it is not.** The series' own model; the staircase steps, the start at K = 2 and the cap are put in; q is chosen.
That a nest of cycles finds its Ks from its own counts says nothing of whether a thing does (R1809). Error budgets in
quadrature and staircases are classical; the panel is a demonstration, never evidence.
