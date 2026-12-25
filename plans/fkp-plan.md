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
