# TTC: the tilt table played by the SHV engine and by a DHV referee

*Plan, predictions and kills written 13 December 2026, before any script (Claude; Tom: "this seems very realistic.  how would
the dhv version work compared to this shv version", then "yes, write the plan for the tilt table comparison", to Claude's
offer to play the same tilt-table boards through the SHV engine and a plain DHV reference engine, comparing paths, which holes
fill and when, and what each costs). Nothing above the "Runs" line is edited after the run. The tilt table is a game in
the games repository; here it is only the test bed, reproduced in a script, and no game is added to wander.*

## The question

The pool engine (`pool-engine.js`) is the SHV in code (R1604): at a contact each ball holds only what arrives from the other,
its direction and v = r_b/d, and responds in its own radii, the other's motion converted by v/h and the mass ratio taken as
(h/v)³ (`image`, `respond`). The DHV way is the textbook's: one frame for the table, positions, radii and masses as amounts in
a shared unit, the line of centres from the difference of positions, and one impulse J = (1 + e)·m_a m_b/(m_a + m_b)·(Δu·n)
worked out once and shared between the two. The tilt table (games, `games.html`, as of games' main at 960cc4f, 13 Dec 2026)
puts the engine where it is most crowded and most varied: up to 48 balls on a tilted cloth, two sizes (a small ball 0.7 of
a ball across), holes that take one small ball each and then hold it fixed, big balls riding over the holes' mouths. The
question is the one R1606 asks: with the numbers expected the same, where, if anywhere, do the two vantages part on this
table, and what does each need and cost.

## Known beforehand

- POL run 1 (`plans/pol-plan.md`, 10 Oct 2026): the same comparison on a level table with a simpler model (16 balls, one
  heavy ball of radius 0.6 and mass (0.6/0.45)³, restitution and a plain slowing, no grip, spin, slope or holes): over 4.36
  million pair-substeps contact as h + v = 1 and as d < r_a + r_b never disagreed, and the two tables stayed within 1e-14
  for 8 s in all 20 breaks. This run is POL run 1 again on the engine as it now is, in the game where it is most loaded.
- EOS run 1 and the fix after it (`plans/eos-plan.md`, 11 Dec 2026): the one seam found so far. Each ball of a pair finds
  the moment of contact in its own frame; where it falls on the tick's edge the two could round either side, and the pair
  lost energy and momentum (one contact in 2.7 million at area fraction 0.64). Since the fix the second ball takes the first
  ball's path where its own disagrees (`want`). A DHV contact, worked out once, cannot have that seam.
- The engine is not purely one vantage. The normal push is the SHV's (`respond`); the grip between balls (`meet`, after
  `respond`) and a contact off the cloth (`inAir`) are written with masses and the shared frame, J = (1 + e)·v_r/(1/m_a +
  1/m_b). The referee below replaces only the normal push; the grip, the cloth, the slope, the cushions and the holes are
  shared code, so a difference can come only from the push.
- (h/v)³ is the mass ratio only for balls of one material, m ∝ r³. The tilt table's balls are (small m = 0.7³ = 0.343,
  big m = 1), as avalanche's are (r = R/2, m = 1/8). A ball whose mass does not follow its size is where the SHV contact
  needs something the read does not hold: its mass carried in, a write (R1607, R1625).
- R1615 (the vantages share every chart-free number), R1598 (a reproduction is the thesis; a new result only if predicted
  first and found unstated), R1606 (map where they part by what each needs), R1604 (the engine holds directions as pairs).

## Set-up

- **The SHV engine:** `pool-engine.js` as on wander's main when the run starts (its sha256 recorded), loaded into a fresh
  context as HAF and EOS do, at the page's top (R = 0.45, G = 154).
- **The DHV referee:** the same text with one function changed: in `meet`, the two `respond` calls replaced by
  `respondDHV(A, B)`, worked out once in the table's frame: n = (p_B − p_A)/d; if closing, the moment of contact τ from
  |Δp − Δu·τ| = r_a + r_b within the tick (the same exact-contact rule as POL run 9, in world units), the impulse
  J = (1 + e)·(Δu·n)·m_a m_b/(m_a + m_b) along the line of centres then, each ball moved on with its new motion since τ; an
  overlap carried from before the tick pushed apart along n by the same share as the engine's; a fixed ball taking no push
  and giving the whole rebound, as the engine's `cOf` does. It hands the grip block the same `du` and `n` the engine's
  `respond` would. Nothing else differs.
- **The table:** the tilt table reproduced in `runs/ttc/table.mjs` from `games.html` at 960cc4f, named function by function:
  `ttLayout` (holes 6, 8, 10, 12, 14 by level, radii 0.46, 0.42, 0.38, 0.35, 0.32), `rackTiltMake` (16, 22, 30, 38, 48 balls,
  every other one small, `TT_SMALL` 0.7, m 0.343), `ttFrame` (open holes as the engine's plain holes; a small ball that drops
  sits fixed in its hole; a big ball over an open hole held at 0.3 of its radius, where the engine asks no drop), and the
  steady hand `ttBot`/`ttBotNow` (looks again every 0.35 s, tilt at most 0.06). Boards 0–99 at each level 1–5, seeded as
  the game seeds them; 60 s at most each; 60 frames a second, the engine's substeps.
- **Two ways of comparing:**
  - *Contact by contact:* during every SHV run, each ball–ball contact on the cloth is logged with the pair's state just
    before it; the referee's `respondDHV` is applied to a copy of that state, and the two balls' changes of motion are
    compared. This isolates the push from chaos.
  - *Game by game:* each board played start to end by each engine, the steady hand reading its own engine's state, so where
    the paths part the hand's choices part with them.

## Predictions

- **T1 (one contact, two vantages, the same push).** Over all logged contacts on the cloth, the SHV's and the referee's
  change of each ball's motion agree within 1e-12 relative (|Δ_SHV − Δ_DHV| ≤ 1e-12·|Δ_DHV| + 1e-15), and they agree on which
  contacts are exact and which are overlaps, except contacts where the SHV's second ball took the first's path (`want`
  used), which are counted and compared to 1e-9.
- **T2 (two sizes change nothing).** T1's bound holds on the big–small contacts taken alone (there are at least 1,000 of
  them), and on contacts with a ball fixed in a hole.
- **T3 (the same game until chaos).** Game by game, the two engines' positions agree within 1e-12 through each board's first
  contact. *Measured, not predicted:* the time each board's two runs first differ by more than 1e-3 in any ball's position.
  Predicted: the whole outcome (which ball fills which hole, in order, and the clear time to one frame) is identical on at
  least 80% of boards at levels 1 and 2, and at least 40% at levels 4 and 5, where 38 and 48 balls crowd the cloth.
- **T4 (where paths part, the play does not).** At each level, the 100 clear times by the two engines are alike: their means
  within 5% of each other and a two-sample Kolmogorov–Smirnov test with p > 0.01; the share of boards cleared within 60 s
  within 5 points.
- **T5 (what each costs).** The SHV works each push out twice, once per ball, the referee once; but the push is a small part
  of a tick (the cloth and the slope touch every ball every substep). Predicted: the whole run's time per tick, SHV over
  referee, between 0.8 and 1.5 at every level (median of five timings each), and the SHV's square roots per contact about
  twice the referee's (counted, not timed).
- **T6 (the seam by construction: a mass not from a size).** One extra set of contacts, not from the game: a small ball
  given the big ball's mass (m = 1 at r = 0.7 R, a "steel" ball), struck head-on and at 30° by a big ball at 5 units a second,
  e = 0.96. The referee uses the masses given; the SHV's push takes (h/v)³ from the sizes and so treats the steel ball as
  0.343. Predicted from the two formulas before running: the small ball's change of motion, SHV over referee, is
  (1 + 1)/(1 + 0.343) = 2/1.343 = 1.48920 exactly (to 1e-12), and the striking big ball's, 2·0.343/1.343 = 0.51080, at both
  angles, the struck ball's direction the same. (Corrected 13 Dec 2026 before any run: the first draft gave 0.51079 to the
  small ball, which is the big ball's ratio, misrounded.)
  This is not a fault of either engine but the place the SHV needs a carried amount (the mass) to agree, named.

**Kill KT:** T1 with any contact outside the bound, or a disagreement on exact or overlap outside the counted `want` cases;
T2 likewise on its subsets, or fewer than 1,000 big–small contacts logged; T3 with any board apart by more than 1e-12 at its
first contact, or the identical-outcome shares below 80% (levels 1, 2) or 40% (levels 4, 5); T4 with any level's means more
than 5% apart, p ≤ 0.01, or the cleared shares more than 5 points apart; T5 with any level's ratio outside 0.8–1.5; T6 with
either ratio off 1.48920 or 0.51080 (exactly 2/1.343 and 0.686/1.343) by more than 1e-12 or the directions apart.

## What it would and would not show

Not killed: on the most crowded table the engine plays, with two sizes, fixed balls and a slope, the SHV's push from inside
and the DHV's push in one frame give the same numbers contact by contact, the same games until rounding grows, and the same
play where it does; the SHV pays about one push twice for not holding the frame, at a cost the tick hides. That is a
reproduction (R1598), the textbook's impulse got by SHV arithmetic, as POL run 1 found on a simpler table, and T6 names the
one thing the SHV contact needs that the DHV's has by declaration: a mass that does not follow from a size must be carried
in. None of it is a new result, and none of it says the SHV is preferred for game physics (R1627).

Killed in T1 or T2: the push differs somewhere the rulings say it should not, which is a fault to find in the engine or in
the referee before anything is read from it. Killed in T3's shares only: the table is more chaotic than predicted; the
divergence times stand as measured, and T4 is then the test that matters. Killed in T4: the vantages part in the game's
outcome, which would be a difference in a number and new only under R1598's test, so the first step would be to find which
contact starts it. Killed in T5: the cost is not what was predicted, recorded either way. Killed in T6: the formulas or the
engine are not what this plan says they are.

## Runs

(Results below this line.)

### Run 1 (13 December 2026; Tom: "yes", to starting the run; `runs/ttc/ttc.mjs`, `runs/ttc/table.js`, `runs/ttc/run1.txt`)

The engine as on wander's main (sha256 a0c18a2b…f1df), the table from games at 960cc4f (`table.js`, sha256 01c8fca8…89e7),
boards 0–99 at levels 1–5, 60 s at most. A trial on boards 0–2 ran first to check the script; its output is not the record.
**Kill KT: killed, by T1 and T2.** T3–T6 not killed.

| Level | Balls, holes | First contact within 1e-12 | Identical outcome | Parted past 1e-3 (median) | Clear mean SHV, referee | Cleared | KS p | ms a tick SHV / referee |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 16, 6 | 100/100 | 99/100 | never on 95 | 7.188 s, 7.043 s (+2.06%) | 100, 100 | 1.000 | 1.067 |
| 2 | 22, 8 | 100/100 | 96/100 | never on 88 | 8.957 s, 8.954 s (+0.03%) | 100, 99 | 1.000 | 0.961 |
| 3 | 30, 10 | 100/100 | 86/100 | never on 66 | 9.371 s, 9.317 s (+0.58%) | 100, 100 | 1.000 | 1.026 |
| 4 | 38, 12 | 100/100 | 63/100 | 10.48 s (never on 39) | 10.680 s, 10.388 s (+2.81%) | 100, 99 | 0.999 | 1.005 |
| 5 | 48, 14 | 100/100 | 48/100 | 8.60 s (never on 18) | 11.546 s, 11.603 s (−0.49%) | 98, 96 | 0.894 | 0.982 |

- **T1, killed.** 1,289,890 contacts on the cloth (exact 475,544, overlap 814,346; the SHV's `want` used 22 times). 1,068
  fall outside the bound, and 75 are classed differently (one engine exact, the other an overlap); of the 22 `want` cases 11
  are outside 1e-9 and classed differently. The two engines' gates never disagreed: no pair touched by d < r_a + r_b and
  not by h + v > 1. A diagnosis written after the run (`runs/ttc/diag.mjs`, `diag.txt`, the same games again) lists every
  contact classed differently and every `want` case, 97 in all, with each engine's moment of contact: in all 97 some τ lies
  within 1e-9 of the tick's edge (τ = tick). The SHV's pair is never split (`want` keeps its two balls on one path, as EOS's
  fix meant); what differs is which side of the edge the referee's one sum and the SHV's sums in its own radii round to.
  39 the SHV met exactly and the referee as an overlap, 36 the other way, and of the `want` cases 11 classed apart. On those
  the two pushes are the exact one and the overlap's, and a ball's move differs by up to 1.27e-2 (a big ball's radius is
  0.45). The rest, classed alike (`runs/ttc/diag2.mjs`, `diag2.txt`, the
  SHV's games again, the same 1,068 and 75 found): 993 of 1,289,793 outside the bound, all grazing (the closing speed along
  the line of centres at most 1.65e-2 of the pair's whole relative speed, median 7.2e-3), where the moment of contact is a
  small difference of large terms; the largest error 3.3e-10 relative and 2.1e-13 in absolute speed (speeds of order 1).
- **T2, killed** on its subsets: big–small 501,718 compared (more than the 1,000 asked), 712 outside; with a fixed ball
  47,086, 507 outside. Two sizes and fixed balls add no cause of their own: the misses are T1's two kinds.
- **T3, not killed.** Every board's two runs within 1e-12 through its first contact (largest 1.78e-15); identical outcomes
  99 and 96 of 100 at levels 1–2, 63 and 48 at levels 4–5, above the 80 and 40 asked. Where they part, they part late: at
  level 5 the median board is past 1e-3 at 8.6 s, and 18 boards never part.
- **T4, not killed.** The means within 2.81% at every level, KS p ≥ 0.894, the cleared shares within 2 points.
- **T5, not killed** by its kill (the time a tick within 0.8–1.5: 0.961–1.067). The count is not what was written: the SHV's
  square roots and hypots in `image` and `respond` come to 7.02 a push against the referee's 2.66 in `respondDHV`, 2.64
  times, not about twice (on boards 0–9 at each level, each engine's own games; the SHV reads v = r/d for each ball, two
  hypots, and each respond takes its own root, its own line of centres and a reading of h + v at contact).
- **T6, not killed.** The steel small ball's change of motion, SHV over referee, 1.48920327624721 at 0° and 30° (off 0 and
  4.4e-16), the big ball's 0.510796723752792 (off ≤ 3.3e-16), the directions the same to 1.1e-16.

**What it shows.** Contact by contact the SHV's push from inside and the DHV's push in one frame are the same push: where
they part it is the arithmetic of two places the bound did not allow for, not the push. A grazing contact makes the moment of
contact ill-conditioned, and the tick's edge is a knife edge that each engine's rounding settles its own way. The second is
EOS's seam again, now between the two engines rather than between the SHV's two balls: `want` mends the pair, and nothing
mends a rule with an edge, in either vantage; a DHV contact worked out once has the same edge, only one rounding of it. The
plan's prediction was too tight for both, and stays killed; a run with a bound that allows them would be a new run with its
own prediction. Game by game, the two play the same boards until rounding grows, and the same play after (T3, T4), and the
SHV costs the same a tick (T5). T6 is the one thing the SHV contact needs that the DHV's has by declaration: a mass that does
not follow from a size must be carried in. A reproduction (R1598), as POL run 1 was on a simpler table; no new result, and
nothing here says the SHV is preferred for game physics (R1627).

### Run 2: predictions (written 13 December 2026, after run 1, before run 2; Tom: "write the plan for TTC run 2 with a looser bound")

Run 1's T1 and T2 stay killed. Their bound, 1e-12 relative on every collision, allowed for neither of the two things the
diagnoses found: a grazing collision, where the moment of contact is ill-conditioned, and the tick's edge, where each
engine's rounding settles the exact-or-overlap question its own way. Run 2 asks whether a bound that allows for exactly
those two, and nothing else, holds on boards neither engine has played. The bound is written from the arithmetic, not from
run 1's errors. It is informed by run 1, and so it is tested only on fresh boards.

**Set-up.** As run 1, with the engine and `table.js` unchanged (their sha256 checked against run 1's) and the referee unchanged.
The boards are 100–199 at each of levels 1–5, none of them played in run 1. Each collision on the cloth is logged in the
SHV's games and compared with the referee's push on the same state, as in run 1. For each collision the log also records:
- g = |Δu·n| / |Δu|, the closing speed along the line of centres as a share of the pair's whole relative speed;
- each engine's moment of contact τ, as a share of the tick.

**The bound, from the arithmetic.** The line of centres at contact comes from a root that loses digits as the collision
grazes. An error of order ε in the positions and speeds turns the line by about ε/g. The push is the closing speed along that
line, of order g|Δu|, so its relative error grows as 1/g². The bound is therefore:

  |Δ_SHV − Δ_DHV| ≤ (1e-12 + 64·ε·g⁻²)·|Δ_DHV| + 1e-15,  ε = 2⁻⁵² ≈ 2.22e-16.

The 64 is a round margin (2⁶) for the handful of operations each engine does. It was not fitted to run 1, whose records do
not keep g for its worst collision. Where g is not small the bound is run 1's 1e-12.

**The edge, from the rule.** A collision is exact when its moment of contact lies within the tick (0 ≤ τ ≤ tick). A
collision either engine finds within 1e-9 of the tick's edge (|τ/tick − 1| ≤ 1e-9, the window run 1's diagnosis used) is an
edge case. On an edge case the two engines may class the collision apart, and then the bound does not apply. Edge cases are
counted and reported, not excused silently.

- **R1 (the push, wherever the classing agrees).** Every collision both engines class alike lies within the bound above. That
  includes the 22-or-so cases where the SHV's second ball takes its first ball's path (`want`), when they are classed alike.
- **R2 (classing apart only on the edge).** Every collision the two engines class differently, `want` cases included, is an
  edge case.
- **R3 (how often).** Edge cases classed apart number between 20 and 200 per million collisions over the whole run. Run 1 had
  86 classed apart (75, plus 11 `want` cases) in 1,289,890, which is 67 per million. The window allows for a fresh sample's
  spread and for the share of exact collisions changing with the boards.
- **R4 (two sizes, fixed balls).** R1 and R2 hold on the big–small collisions alone (at least 100,000 logged) and on the
  collisions with a fixed ball (at least 10,000).
- **R5 (the SHV's own pair).** The SHV never classes its two balls of one collision differently: `want` keeps them together on
  every collision, edge or not. This is EOS's fix, checked on a new table.
- **R6 (the games, again, on fresh boards).** T3's and T4's thresholds hold on boards 100–199, unchanged:
  - first collision within 1e-12 on every board;
  - identical outcomes on at least 80 of 100 boards at levels 1–2, and at least 40 at levels 4–5;
  - clear-time means within 5%, KS p > 0.01, and cleared shares within 5 points.

**Kill KR:** any one of the following.
- R1: any collision classed alike outside the bound.
- R2: any collision classed apart that is not an edge case.
- R3: the count outside 20–200 per million.
- R4: R1 or R2 failing on either subset, or fewer collisions logged than asked.
- R5: one SHV pair split.
- R6: any of T3's or T4's thresholds missed.

**What it would and would not show.**
- **Not killed:** on fresh boards, the only places the two engines' collisions differ are where the arithmetic says they
  must: in proportion to 1/g² as a collision grazes, and in the classing on the tick's edge. The push is then the same push
  everywhere else. That is still a reproduction (R1598), and a statement about two codes' rounding, not about the vantages.
- **Killed in R1:** something besides grazing separates the pushes, to be found before anything is read from it.
- **Killed in R2:** the classing parts away from the edge, which would mean the two exact-contact rules are not the same
  rule.
- **Killed in R3 alone:** the edge is commoner or rarer than run 1 suggested; the cases stand as counted.
- **Killed in R6:** run 1's game-level agreement does not carry to new boards, and T4 would need rerunning at a larger size.

Not planned: closing the edge in either engine. That would change the engine, and would be a plan of its own if Tom asks.

### Run 2 (13 December 2026; Tom: "yes", to starting it; `runs/ttc/ttc2.mjs`, `runs/ttc/run2.txt`)

The engine and `table.js` were run 1's (sha256 checked), boards 100–199 at levels 1–5. A trial on boards 100–101 ran first
to check the script, so two of the hundred fresh boards were seen before the run; its output is not the record.
**Kill KR: not killed.** R1–R6 all hold.

| Level | Identical outcome | Parted past 1e-3 (median) | Clear mean SHV, referee | Cleared | KS p |
| --- | --- | --- | --- | --- | --- |
| 1 | 99/100 | never on 95 | 7.066 s, 7.052 s (+0.20%) | 100, 100 | 1.000 |
| 2 | 97/100 | never on 84 | 8.560 s, 8.559 s (+0.00%) | 100, 100 | 1.000 |
| 3 | 88/100 | never on 58 | 9.295 s, 9.310 s (−0.16%) | 99, 99 | 1.000 |
| 4 | 76/100 | 11.15 s (never on 43) | 10.122 s, 10.004 s (+1.17%) | 99, 98 | 1.000 |
| 5 | 54/100 | 9.52 s (never on 22) | 11.928 s, 12.393 s (−3.75%) | 98, 99 | 0.992 |

- **R1 holds.** 2,035,142 collisions on the cloth (exact 700,385, overlap 1,334,757; `want` used 49). Of the 2,035,047
  classed alike, none is outside the bound. The largest error is 0.33 of its bound, at g = 0.888, a collision that is not
  grazing, where the bound is run 1's 1e-12. By g: 954 collisions below 1e-3, 8,797 from 1e-3 to 1e-2, 81,810 from 1e-2 to
  0.1, 409,431 from 0.1 to 0.5, and 1,534,150 above 0.5.
- **R2 holds.** 95 collisions classed apart, every one an edge case. 2,806 collisions were edge cases in all, so most edge
  cases round the same way in both engines.
- **R3 holds.** 95 in 2,035,142 is 46.7 per million, inside 20–200 (run 1: 67).
- **R4 holds.** Big–small: 932,625 collisions, none outside the bound, 48 classed apart, all on the edge. With a fixed ball:
  44,498, none outside, none classed apart; the largest error 0.022 of its bound, at g = 0.0076.
- **R5 holds.** No SHV pair split.
- **R6 holds.** Every board within 1.8e-15 through its first collision. Identical outcomes 99, 97, 88, 76 and 54. Means
  within 3.75%, KS p ≥ 0.992, the cleared shares within 1 board.

**What run 2 shows.** On boards neither engine had played, the bound written from the arithmetic held on every one of two
million collisions. Its largest use was a third of it, on a collision that does not graze, so the 64·ε/g² term was never
needed beyond its margin. The classing parted only on the tick's edge, at a rate like run 1's. The two engines' collisions
therefore differ only where the arithmetic says they must: in proportion to 1/g² as a collision grazes, and in the classing
on the tick's edge. The push is the same push everywhere else, with two sizes and fixed balls included. That is run 1's
diagnosis tested as a prediction and held. It is a reproduction (R1598) and a statement about two codes' rounding, not about
the vantages.
