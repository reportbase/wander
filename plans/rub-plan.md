# RUB: does the engine's cascade make the belt's tail, or only copy it?

*Plan, predictions and kills written 11 December 2026, before any script (Claude; Tom: "yes, do the rubble run", to Claude's
offer after Demolition: check whether the pieces' sizes after many charges settle toward the belt's tail, b = 0.53, which the
engine's draw sets by hand). Nothing above the "Runs" line is edited after the run.*

## The question

The engine's split rule (`breakUp`, DEM) draws each break's shares heavy-tailed at the belt's exponent b = 0.53 (CAS run
1), so a single break agrees with the belt by construction (DEM M7). Does repeated breaking, the cascade, produce a tail of
its own, or does what comes out of the engine only reflect the draw and the floor put into it? A toy is never evidence
about asteroids: this is a check of the engine against known mathematics, and of what the game's rubble may be said to show.

## Known beforehand

- Kolmogorov 1941 (Dokl. Akad. Nauk SSSR 31, 99, "On the logarithmically normal law of distribution of the size of particles
  under pulverization"): when every piece breaks again by shares independent of its size, the logarithm of a piece's size is a
  sum of independent terms, so the sizes tend to a log-normal, not a power law. Its skewness falls as 1/√g in the generations g.
- Dohnanyi 1969: the cascade's power law (cumulative slope −3b, b = 5/6 → −2.5) needs a steady state, a supply of large
  bodies and collisions whose outcome depends on size; CAS run 1 measured b = 0.53 on the belt over 10–100 km.
- DEM run 1, M7: single breaks with the engine's draw, cumulative slope −1.42 over 0.25–0.8 of the parent (a reading).

## Predictions

Measured on pieces' radii r in the engine's units (R a ball's radius). "Floor" is the engine's `minFrag` (0.22 R: below it,
dust) and "breakable" is r ≥ 2·minFrag (0.44 R). The draw's exponent is changed only in a copy of the engine's text read by the
run, never in `pool-engine.js`.

- **K1 (Kolmogorov, a reproduction).** Pure splitting with the engine's draw and no floor (every piece split each generation):
  the skewness of ln r falls with the generations as 1/√g. |skew(g = 8)| / |skew(g = 2)| between 0.35 and 0.65 (1/√4 = 0.5).
  *Kill:* outside.
- **K2 (no power law from splitting alone).** At g = 8 the cumulative count against r in levels is curved: the local slope
  over the middle 80% of pieces (in ln r) changes by more than 1.0 from its smaller to its larger end. *Kill:* a change under
  0.5 (it looks like one power law).
- **K3 (the game's rubble is the floor's).** With physics (a building of 25 breakable balls, charges of size 2 set by the
  steady hand of `games.html`'s Demolition until nothing breakable is left standing or 120 s pass, the engine's own rules only),
  at least 60% of the pieces on the table by count lie between the floor and breakable (0.22 R to 0.44 R). *Kill:* fewer.
- **K4 (the draw sets the tail).** The same scenes, four seeds, run with the draw's exponent 0.53 and again with 1 (shares
  uniform), give cumulative slopes over the pieces between 0.44 R and R that differ by more than 0.3. *Kill:* 0.3 or less (the
  cascade washes the draw out).
- **K5 (no Dohnanyi).** No run here gives a slope within 0.15 of the belt's −1.59 except by the draw put in: with the uniform
  draw the slope over 0.44 R to R is not within 0.15 of −1.59. *Kill:* within.

## What it can and cannot say

If K1–K5 hold: the engine reproduces Kolmogorov's theorem, and a tail in the game's rubble is the draw's and the floor's, so
the game's rubble shows nothing about the belt; DEM's draw at b = 0.53 is a choice to name, not a result. If K4 is killed,
the cascade sets its own tail in the engine, and that tail, not the belt's, is what the run measures.

## Runs

### Run 1 (11 December 2026)

`runs/rub/rub.mjs` → `runs/rub/run1.txt`.

- **K1 holds (a reproduction of Kolmogorov 1941).** Pure splitting with the engine's draw, no floor, four balls: the skewness
  of ln r goes −0.75, −0.60, −0.50, −0.45, −0.42, −0.42, −0.40, −0.39 over generations 1–8 (101,502 pieces at g = 8), the
  excess kurtosis to −0.03; |skew(8)/skew(2)| = 0.648, inside 0.35–0.65 at its edge: it falls slower than 1/√g, since the
  shares of one break are not independent (they add to 1) and k varies.
- **K2 holds.** At g = 8 the local cumulative slope runs from −0.15 at the small end to −1.40 at the large: a change of
  1.25, a log-normal's curve, not one power law.
- **K3 holds by construction, a fault of the plan.** The scenes stop only when nothing breakable stands, so every piece left
  is under 0.44 R: 100% between the floor and breakable on all eight scenes. The prediction tested nothing.
- **K4 and K5 killed as written: nothing to measure.** For the same reason no piece of 0.44 R or more is left (slope NaN).
  Run 2 asks again where pieces exist.
- The scenes: draw 0.53, 12–15 charges, 50–65 s, about 585 pieces; draw 1, 9–14 charges, 37–61 s, about 600 pieces.

### Run 2: predictions (written 11 December 2026 after run 1's fault was found, before run 2 ran)

Run 1's scenes stop only when nothing breakable stands, so at the end no piece is 0.44 R or more: K3 held by construction
and K4 and K5 had no pieces to measure (see run 1). The questions, asked where pieces exist:

- **K6 (the floor band).** At the end, the cumulative slope of the rubble over 0.22–0.44 R differs between the draws 0.53
  and 1 by more than 0.3 (pooled over the four seeds of run 1). *Kill:* 0.3 or less.
- **K7 (before the floor).** Three seconds after the first charge alone, the cumulative slope over 0.44–1 R differs between
  the draws by more than 0.3; and the uniform draw's is not within 0.15 of the belt's −1.59. *Kill:* either fails.

### Run 2 (11 December 2026)

`runs/rub/rub2.mjs` → `runs/rub/run2.txt`.

- **K6 holds.** At the end, over the floor band 0.22–0.44 R: slope −4.37 (draw 0.53) against −4.78 (draw 1), a difference of
  0.40, pooled over 2342 and 2401 pieces.
- **K7 killed.** Three seconds after the first charge, over 0.44–1 R: −3.50 against −3.65, a difference of 0.15 (under 0.3);
  the uniform draw's slope 2.06 from −1.59 (that part holds). Checked after the run, not part of the verdict: of the 175 pieces
  of 0.44 R or more in each, 11 and 12 are whole blocks never broken (r = R, tied at one size); without them the slopes are
  −2.85 and −2.97, a difference of 0.12, so the verdict stands either way.

## Reading

The engine reproduces Kolmogorov's theorem: splitting alone gives a log-normal, not a power law (K1, K2). On the table the
draw's exponent scarcely moves the tail above breaking (K7: 0.12–0.15 between b = 0.53 and uniform shares); what sets it is
which pieces break again, the threshold and the jolts, steepening it to about −2.9 over 0.44–1 R after one charge, and the
floor stacks the rest in its band, where the draw matters by 0.4 (K6). No slope here is the belt's −1.59 (CAS) or Dohnanyi's
−2.5 except as numbers passed on the way. So the game's rubble shows nothing about the belt, and DEM's draw at b = 0.53 is a
choice to name, mostly washed out by the physics, not a result. A toy, not evidence (CLAUDE.md, "real data or exact
mathematics"): the one claim here is the reproduction of Kolmogorov's log-normal on the engine's own split rule.
