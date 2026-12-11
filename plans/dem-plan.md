# DEM: breaking and blasting in the pool engine

*Plan, predictions and kills written 11 December 2026, after the engine code was written and before any check ran
(Claude; Tom: "yes, build demolition", the games page's Demolition on wander's `pool-engine.js`). Nothing above the "Runs"
line is edited after the run.*

## The question

Two additions to the pool engine (`breakUp`, the split rule; `charge` and `blastStep`, the blast ring) for a game. They
are engine work, so they must keep the engine's two rules: one top (every new constant a ratio in `RATIO`, R1449) and
directions held as pairs (R1604). And they carry two of the 11 December runs into play: the ring grows as t^(2/5) (TAY
run 1) and the rubble's sizes are drawn heavy-tailed at the belt's exponent b = 0.53 (CAS run 1). This is a check of
code against exact rules, not evidence about the world: a toy (the games' rubble) is never evidence.

## Known beforehand

- Sedov 1946, Taylor 1950, von Neumann 1941: R ∝ (E t²/ρ)^(1/5); TAY run 1 here.
- The cumulative count of a cascade's sizes, N(>D) ∝ D^(−3b) with b near 0.5 (Dohnanyi 1969; CAS run 1, b = 0.526).
- PEX (the tower), PSV (pairs) and EVT (events): the engine's reference record and its scale test, 15 of 15 bit for bit.

## Predictions

- **M1 (nothing else moves).** With no ball marked `brk` and no charge, every reference shot's record (both integrators),
  the scale test and the spin checks are identical to the engine before the change. *Kill:* any difference.
- **M2 (momentum).** A ball split by `breakUp` hands its momentum to its pieces plus its dust: Σ m·v over the pieces
  equals (M_pieces/M)·m_b·v_b, to 1e−12 of m_b·√(GR), over 1000 seeded breaks. *Kill:* past that.
- **M3 (volume).** Σ r³ over the pieces plus the dust's equals r_b³ to 1e−12 relative, every break; every piece is at
  least `minFrag`·R. *Kill:* past that, or a piece under the floor.
- **M4 (the ring's law).** The ring's reach read at t and 32t has the ratio 32^(2/5) = 4 to 1e−12, for any charge size;
  a charge of size 32 reaches twice as far as size 1 at the same time. *Kill:* past 1e−12.
- **M5 (the top).** A scene of a charge among breakable balls, ticked 200 frames at the page's top and at R ×4 (G kept,
  times and speeds ×√k as `scaleTest` scales them), with the same seeded draws, gives every piece's place ×4 to 1e−9 of
  the table length. *Kill:* past that. (Not bit for bit: k^(1/5) and √k are not exact powers in floating point.)
- **M6 (no angle).** `breakUp`, `charge` and `blastStep` call no trigonometric function (counted). *Kill:* one call.
- **M7 (heavy tail, a reading only).** Over many breaks of one large ball the pieces' radii, ranked, follow a cumulative
  slope near −3b = −1.6 in levels between the floor and the largest. Recorded, no kill: the draw is the belt's exponent
  set by hand, so agreement is by construction.

## Runs

### Run 1 (11 December 2026)

`runs/dem/dem.mjs` → `runs/dem/run1.txt`; M1 by `runs/psv/check.mjs` on the engine before and after (records compared
whole: shots on both integrators, scale test, spin checks).

- **M1 holds.** The fifteen reference shots on both integrators, the scale test (15 of 15 bit for bit) and the spin checks are
  identical before and after.
- **M2 holds.** Momentum over 1000 breaks: worst 1.13e−15 of m_b·√(GR).
- **M3 holds.** Volume, pieces and dust: worst 6.6e−16 relative; no piece of 3506 under the floor. (Checked on the shares
  redrawn as `breakUp` draws them, since the dust is not returned.)
- **M4 holds.** The reach at 32t over t is 4.000000000000000; charge 32 over charge 1, 2.000000000000000.
- **M5 holds, better than predicted.** 24 breakable balls and a charge, 200 frames: 140 balls and pieces at both tops, every
  place the same to the bit (the prediction allowed 1e−9 of the table).
- **M6 holds.** No trigonometric call.
- **M7 (reading).** Ranked radii, 0.25 to 0.8 of the parent: cumulative slope −1.42 over 2644 pieces, against −1.59 for a
  cascade; set by the draw, not a finding.
