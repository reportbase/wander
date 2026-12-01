# RGZ: is one read genus 0?

*1 December 2026. DEG (R1369, R1370) found the degree under the root, the genus, decides the kind of completion; RPT
(R1371, R1372) found the half-slope fills exactly the genus-0 curves. The read's one root, √(1 + s²), is genus 0. Claude
proposed testing whether everything one read holds is genus 0, its completions elementary (π, a logarithm, roots), and
named the case that could break it: a share of the read's heat over a region of the flat screen bounded by something
other than a circle about the look or a straight line. Tom: "2 and proceed". Predictions committed before any code.*

## Setting

The read in space, its heat on the flat screen square to the look at one thumb: density (1/2π)·(1 + r²)^(−3/2), total 1
over the front hemisphere (R700). The share of a region is its solid angle over 2π. Along a ray from the look at angle φ
on the screen, ∫ρ(1 + ρ²)^(−3/2) dρ = −1/√(1 + ρ²), so a region met by each ray in one stretch [ρ₁, ρ₂] has share
(1/2π)·∫ (1/√(1 + ρ₁²) − 1/√(1 + ρ₂²)) dφ.

## Known beforehand

- A cone of directions of half-angle α about any axis has solid angle 2π(1 − cos α), wherever it points; on the screen it
  is a conic (an ellipse when it does not reach the horizon).
- A polygon on the screen is a spherical polygon (its edges great circles); its solid angle is a sum of triangles'
  (Van Oosterom and Strackee 1983), each an arctangent of a ratio holding roots: elementary. A square of half-side 1
  centred on the look has solid angle 4·arcsin(½) = 2π/3, share ⅓ (the near field's third).
- A circular disc seen off its axis has a solid angle in complete elliptic integrals (Paxton 1959; Conway 2010): a circle
  on the flat screen whose centre is not the look is the oblique cone's section, not a round cone's.

## Predictions

- **G1 (the cone about the look).** The disc of radius 1 centred on the look: share 1 − 1/√2, by the azimuthal quadrature
  to 10⁻⁶⁰, algebraic, no π.
- **G2 (a round cone anywhere).** The cone of tan α = ½ about the screen point (1, 0), its image an ellipse off the look:
  share 1 − 2/√5 by the quadrature to 10⁻⁶⁰. Turned to about (3, 2): the same.
- **G3 (straight edges).** The square |x|, |y| ≤ 1: share ⅓ to 10⁻⁶⁰. The triangle (0, 0), (2, 0), (1, 3) (look at a
  vertex): the quadrature equals the Van Oosterom–Strackee sum to 10⁻⁶⁰, and PSLQ (80 digits, coefficients to 10⁸) finds
  share·π as a rational combination of the arctangents in that formula.
- **G4 (a circle on the screen off the look: the second length).** Centre (½, 0), radius 1: the share has no relation, up
  to 10¹² at 200 digits, with {1, π, 1/π, √2, √5, √13, π√2, π√5, π√13, ln 2, ln 3, ln 5, ln 13} (the roots and logarithms
  of the boundary's reaches ½, 3/2, 1 + ¼…). Its azimuthal integrand carries √(a² − c²sin²φ) inside √(1 + ρ²): a quartic
  under the root after t = tan(φ/2), genus 1 (DEG's rule).
- **G5 (the verdict).** What one read holds is genus 0: its heat, a pair's shares, the share of any cone of directions
  wherever it points, any region bounded by great circles (straight lines on the screen). The elliptic enters only with
  a region drawn on the flat screen by a second length (a circle whose centre is not the look: its radius and its offset),
  a writer's drawing on the read's chart, not a set of directions the read's measure makes round.
  - *Killed* if G1–G3 miss (my code), or if G4 has a real elementary relation (holding at 400 digits): then an off-centre
    screen circle is elementary and the second length did not bring the elliptic; or if G2 depends on where the cone points.

G1–G3 are classical (the cone's 2π(1 − cos α), Van Oosterom–Strackee); G4 is what can fail within its basis, and G5's
sorting is the reading.

## Runs

### Run 1 (1 December; `runs/rgz/rgz.py`, output `runs/rgz/rgz-run1.txt`)

G1–G3 not killed. G4's letter failed by my set-up, its kill condition not met.

- **G1 not killed.** The disc about the look: 1 − 1/√2, exactly to the precision carried.
- **G2 not killed.** The cone of tan α = ½ about (1, 0) and about (3/2, 1): both 1 − 2/√5 = 0.10557281, to 10⁻⁹¹.
- **G3 not killed.** The square ⅓; the triangle 0.11440407, the quadrature equal to Van Oosterom–Strackee to 10⁻⁹², and
  share·π = atan(6/15.9689…) exactly.
- **G4 by my set-up.** The off-centre circle's share is 0.26055312. PSLQ at 200 digits returned a "relation" with
  coefficients near 3·10¹¹ that leaves 1.2·10⁻¹⁵⁰ at 400 digits, where a real one would leave about 10⁻³⁸⁰: chance.
  Fourteen numbers at 200 digits admit chance relations near 10^(200/14) ≈ 10¹⁴, above my 10¹² bound, so "no relation
  found" was not a fair letter. The kill condition (a real relation) is not met.

## Run 2: prediction (committed before the run)

G4 only, at 400 digits (chance relations among fourteen numbers then near 10²⁸), the same basis and bound 10¹²: no
relation found; any found checked at 800 digits. G5 as before.

### Run 2 (1 December; `runs/rgz/rgz2.py`, output `runs/rgz/rgz-run2.txt`)

Nothing killed. The quadrature agrees with itself at 410 and 430 digits to 6·10⁻⁴¹², and at 400 digits PSLQ finds no
relation of the off-centre circle's share (0.2605531222316111990503759) with 1, π, 1/π, √2, √5, √13, π√2, π√5, π√13,
ln 2, ln 3, ln 5 or ln 13 up to 10¹². G4 and so G5 not killed.

So, within the bases searched:
- What one read holds is genus 0, its completions elementary: its heat, its shares, the share of any round cone of
  directions wherever it points (one number, 1 − cos α, unmoved by where), and any region bounded by great circles
  (straight lines on the screen; Van Oosterom–Strackee's arctangent).
- The elliptic enters with a region drawn on the flat screen by a second length, a circle whose centre is not the look:
  its offset and its radius. That is a drawing on the read's chart, not a set of directions the read's measure makes
  round. SEC's second length again, met inside one read's chart.

Classical (the cone's 2π(1 − cos α); Van Oosterom and Strackee 1983; the off-axis disc's elliptic solid angle, Paxton
1959). The absence of an elementary relation is bounded by the basis and the 10¹² norm, not proved, and the share's
elliptic form was not written down here. The sorting is Claude's reading. Since R1374 it is in *Reads and Writes* §9.
