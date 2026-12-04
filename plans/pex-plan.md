# PEX: the pool engine expanded, written as a tower of ratios

4 Dec 2026, SPN R1449. Tom: "Let's move to expland the pool engine to support more physics, and integrate
simplification ideas from the paper such as the tower." Asked which (Claude's options): all four physics (the cushion per
Han, squirt and swerve, spin decay and roll, pocket jaws); the tower as "ratios, one top"; built in `play-trick.html`.

## What is done

The trick-shot engine (`play-trick.html`, the engine ENG, PEB, NBS and CUE audited) gains four pieces of physics and is
rewritten so every amount it reads is a ratio to one top: the ball's radius R (a length) with the table's gravity G (so
the time unit √(R/G) and the speed unit √(GR) follow). A material constant is a pure number; the tick is a ratio of
the time unit; a threshold is a ratio of the unit it compares. The one amount carried in is R in metres, used only to
show metres. This is PTA's and MJA's finding turned round: there the scale test named the amounts where units entered;
here the engine is written so there are none but the top.

1. **The tower.** Every constant re-expressed: table lengths, pocket sizes, the cushion's height in R; the cloth's
   grip and drag, the spin's wear and the throw's fit in G (the fit's slide speed over √(GR), not in metres through
   `M_PER_UNIT`); the tick in √(R/G); the absolute thresholds (a slip of 10⁻¹², a bounce of 1.5 units a second, the
   gap's −10⁻³⁰⁰) as ratios of the unit they compare. A test hook builds the engine at any top and runs the same game.
2. **The cushion per Han (2005).** The rail meets the ball above its equator, at the cushion's nose (h = 1.27 R here):
   the contact's slope from the centre is a share, s = h/R − 1, its cosine √(1 − s²); Han's impulse with restitution e
   and friction μ in that frame (sticking or sliding), the vertical impulse taken by the slate as pooltool does. No
   angle: Han's θ_a enters only through s and √(1 − s²). Replaces the rail's restitution plus equator grip (CUE run 1
   found the old rail parting from Han at slow speeds).
3. **Squirt and swerve.** Side spin makes the white leave off the cue's line, tan α = (5/2)·b·√(1 − b²) / (1 + m/m_e +
   (5/2)(1 − b²)), b the tip's offset across in R, m/m_e the ball's mass over the cue's end mass (Alciatore, TP A-31):
   a slope, not an angle. Swerve is already the engine's (a raised cue's tilted spin axis and the cloth's grip); a small
   default elevation is not added.
4. **Spin decay and roll.** The spin about the vertical already wears (a ratio now); the cloth gains a slope σ
   (a share, default 0): a sliding ball's centre feels gσ, a rolling ball accelerates at (5/7)·gσ down the slope.
5. **Pocket jaws.** The rails end at jaw points; from each a facing runs into the pocket at the pocket's mouth angle
   (WPA: corner mouth 4.5 in, 142°; side 5 in, 104°), with a small round nose at the jaw point; a ball meets a rail, a
   facing or a nose by the share test (R over its distance to the segment or nose, contact at 1) and rebounds by Han;
   it drops when its centre is over the pocket's hole (a circle past the mouth). A ball can rattle in the jaws.

## Known beforehand

pooltool's `han2005` read in full (PTA's venv, `physics/resolve/ball_cushion/han_2005/model.py`; e_c 0.85, f_c 0.2 are its
defaults; its restitution and friction functions return the constants); Alciatore's squirt formula (TP A-31, from
memory); WPA pocket specifications (from memory); the engine's present constants and challenges (read for this plan).

## Predictions (committed before the engine is changed)

- **X1 (the tower, bitwise).** With the top scaled by k = 4 (R ×4, G unchanged, so times and speeds ×2), the fifteen
  challenges' reference shots and twenty seeded break shots give frames that, divided by 4, equal the unscaled frames
  bit for bit, every frame. Killed by any difference.
- **X1b (a threshold is a top).** With only the slip threshold left absolute (10⁻¹² units a second), at least one of
  those 35 shots parts from its scaled copy.
- **X2 (Han, carried exactly).** The page's cushion impulse equals pooltool's `han2005` to 10⁻¹² (relative, on the
  outgoing velocity and spin) for 200 seeded incoming states (speed 0.1–6 m/s, incidence over the half turn, spins
  ±3 rolling); the page's makes no trigonometric call.
- **X3 (squirt).** The white's departure off the cue's line has slope exactly the formula's (10⁻¹²) for offsets within
  the tip's grip, zero at b = 0, odd in b; at b = 0.5 and m/m_e = 20 it is 0.047 (about 2.7°).
- **X4 (roll).** On a cloth of slope σ = 0.005 a rolling ball's speed changes at (5/7)·gσ per unit time to 10⁻⁹ of it;
  a ball set down at rest starts to roll.
- **X5 (jaws).** (a) A ball rolled slowly along a corner pocket's bisector drops. (b) A ball frozen to the rail rolled
  into the corner pocket at a moderate speed (power ≤ 20 units a second) drops. (c) A ball aimed at a jaw nose, its
  line more than one radius off the pocket's centre, does not drop. (d) A ball rolled along the long rail, frozen,
  past the side pocket at power ≥ 10 does not drop (the side pocket refuses shallow, fast balls).
- **X6 (the game survives).** Every one of the fifteen challenges is solvable on the new engine (a reference shot found
  by search and recorded); the textbook spin checks (rolls at once 2/5 up, follow 2/7, stun, draw, side spin off a rail
  with the right sign) still hold.

## Runs

(none yet)
