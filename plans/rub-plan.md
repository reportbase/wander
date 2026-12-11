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

### Run 2: predictions (written 11 December 2026 after run 1's fault was found, before run 2 ran)

Run 1's scenes stop only when nothing breakable stands, so at the end no piece is 0.44 R or more: K3 held by construction
and K4 and K5 had no pieces to measure (see run 1). The questions, asked where pieces exist:

- **K6 (the floor band).** At the end, the cumulative slope of the rubble over 0.22–0.44 R differs between the draws 0.53
  and 1 by more than 0.3 (pooled over the four seeds of run 1). *Kill:* 0.3 or less.
- **K7 (before the floor).** Three seconds after the first charge alone, the cumulative slope over 0.44–1 R differs between
  the draws by more than 0.3; and the uniform draw's is not within 0.15 of the belt's −1.59. *Kill:* either fails.
