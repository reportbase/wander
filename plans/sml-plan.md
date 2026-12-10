# SML: the smallest discrete thing, faced, and the faceless take as many faces summed

*Plan and predictions written 10 December 2026, before the script was written or run (Claude; Tom: "Each discrete thing
concists of discrete things.  That's were the no facing comes from..   but let's say when you get down to the    smallest
discrete thing, it has a facing and is an shv and uses cautchy to focus the take.", then "Yes, record it, and run it";
R1621). The physical case is spin-½: a pure state has a facing n, and the chance of finding it along u is
cos²(θ/2) (Pauli 1927; the Bloch sphere, Bloch 1946); the unpolarized beam is the equal mixture, ρ = I/2. Every piece is
textbook; what is checked is the structure R1621 proposes. Nothing above the "Runs" line is edited after the run.*

## Predictions

- **P1, the faced weight is the heat in the half-slope.** For the state |n⟩ (Pauli matrices, exact), the probability along
  u is (1 + n · u)/2 = cos²(θ/2), and with t = tan(θ/2) it is 1/(1 + t²): the heat, no root, no π (R1557's Born weight at
  one slope).
- **P2, the half-slope is the stereographic chart.** In the stereographic chart of the sphere about n, the radius r is
  t = tan(θ/2) exactly, so the spin's weight is 1/(1 + r²) on the chart's own coordinate, and the spinor itself is (1, t)
  up to its length √(1 + t²) and a phase.
- **P3, every facing summed is faceless.** Averaged over every facing n on the sphere, |n⟩⟨n| is I/2: the probability is
  ½ in every direction u (the unpolarized state).
- **P4, π only in the total.** In that chart the summed weight per dr dφ is 4r/(1 + r²)³, rational; its radial total from
  0 to ∞ is 1 exactly, and π enters only as the full turn, 2π, and the declared whole sphere, 4π.
- **P5, a balanced count cancels exactly (unlike RAD's Lambert face).** The spin's weight is linear in n, so any finite set
  of facings with Σn = 0 gives exactly I/2: two opposite facings, the octahedron's 6, the icosahedron's 12, the
  dodecahedron's 20, each with no residue (exact for the first two in sympy, to rounding for the others). RAD's Lambert
  face, max(0, n · u), cut off at its hemisphere, kept a residue for every finite set; the spin's face, reaching the whole
  sphere through the half-angle, does not. (This corrects what I said before writing the plan, that a finite mixture
  keeps a residue as in RAD's S6: for the spin it holds only for unbalanced sets.)
- **P6, an unbalanced count keeps a residue falling as 1/√N.** N facings drawn evenly at random leave a polarization
  |Σn|/N whose mean over trials is √(8/(3πN)) for large N (the length of a random walk of unit steps in three
  dimensions). Prediction: over N = 10, 100, 1,000, 10,000 (2,000 trials each, seeded), the fitted exponent is −0.5 ± 0.03
  and the constant √(8/(3π)) = 0.9213 within 3% at N ≥ 100.
- Kill **KS**: P1–P5 fail in exact arithmetic (or to rounding where stated), or P6 outside its bounds.

## What would matter

If P1–P5 hold: the smallest faced thing in quantum mechanics carries the heat on its own chart, its faced weight is
1/(1 + t²), and the faceless state is its facings summed, with π only in the declared total; and the face's reach decides
whether a count can cancel it: a face reaching the whole sphere (the spin's) cancels on any balanced count, a face cut
off at its hemisphere (Lambert's) only on the whole sphere. All reproductions; the structure (R1621) is the reading.

## Runs

(Results below this line.)

### Run 1 (10 December 2026)

`runs/sml/sml.py` → `runs/sml/sml.txt` (sympy 1.14 exact; numpy for P5's golden-ratio sets and P6's 8,000 trials, seed 2026;
about 4 s). **Not killed:** P1–P6 hold. The first run printed P2 False and the kill because sympy left sin θ/(1 + cos θ) −
tan(θ/2) unreduced (zero after a tan rewrite, and zero in the t chart); kept as `runs/sml/sml_first.txt`, the check
corrected, the prediction unchanged.

- **P1 holds.** The probability along u is (1 + n · u)/2 = cos²(θ/2), for a general facing; in t = tan(θ/2) it is 1/(1 + t²).
- **P2 holds.** The stereographic radius about the facing is tan(θ/2) = t; the spinor is (1, t)/√(1 + t²).
- **P3 holds.** Averaged over every facing, |n⟩⟨n| = I/2: ½ in every direction.
- **P4 holds.** Per dr dφ the summed weight is 4r/(1 + r²)³, rational; its radial total is 1 exactly; π enters only as the
  turn, 2π, and the declared 4π (½).
- **P5 holds.** Two opposite facings and the octahedron's six give I/2 exactly; the icosahedron's 12 and the dodecahedron's
  20 to 10⁻¹⁶. A balanced count cancels the spin's face exactly, where RAD's Lambert face needed the whole sphere.
- **P6 holds.** Mean polarization × √N: 0.9181, 0.9169, 0.9107, 0.9204 at N = 10, 100, 1,000, 10,000 against √(8/(3π)) =
  0.9213 (within 1.2%); fitted exponent −0.5000.
