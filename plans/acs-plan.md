# ACS: ACT with stations spaced evenly on the ground, and Dampney's window

29 Nov 2026. Tom: "What's next", then "1 2" (this, and a citation trace in `plans/act-literature.md`). After ACT runs
1–3 (`plans/act-plan.md`; R1302–R1307) and its search (R1306): a survey's stations are spaced evenly along the ground,
not at the read's equal-heat places. What becomes of ACT's parting law then, and does Dampney's empirical window for
equivalent sources (sources 2.5 to 6 station spacings deep; Dampney 1969, seen at snippet depth only) fall out of it?

## Set-up

As ACT: G = 1 in GAR's units, a point mass M at (m, −c) pulls 2π·M·C(x; m, c) on the ground; total mass 1 on the
segment [L₁, L₂] = [−3, 5] at depth c = 1, smeared (λ = 1/8) or as N equal masses at the midpoints of N pieces
(spacing s = 8/N). The reader stands at height d over x = 0; d = 4 here (higher than ACT's 1.5, so the poles of the
read's own kernel at ±id stay far from the axis and the masses' poles set the error). The read is the Poisson average
of the pull from height d, R_∞ (exact: the heights add). Stations sit at x_j = jΔ, every whole j, and the read is
R_Δ = Δ·Σ_j P_d(x_j)·g(x_j), P_d(x) = d/(π(x² + d²)). For a point mass the integrand is rational, so
Δ·Σ_j f(jΔ) = −π·Σ_poles r_p·cot(πp/Δ) exactly (r_p the residues). The smear's read is ∫λ·R_Δ(m) dm. E = R_Δ − R_∞.
mpmath, 60 digits.

## What I expect, worked out before the run

For a point mass, E_point(m) is led by its own pole m + ic: E_point ∝ r(m)·e^(2πi·m/Δ)·e^(−2πc/Δ) (the read's poles
at ±id add e^(−2πd/Δ), smaller by e^(−6π/Δ)). The row sums this over the midpoints m_j, the smear integrates it, and
the midpoint sum of e^(iωm) against its integral is exactly (ωs/2)/sin(ωs/2) for any ω. So with x = π·s/Δ (π times the
stations per mass spacing):

E_row/E_smear → x/sin x,

the trigonometric twin of ACT's x/sinh x. On the read's equal-heat places the aliasing is hyperbolic and never
resonates; on even stations it is a sine, and it resonates where a station falls on every mass's period (s/Δ = 1,
x = π). The row parts from the smear where |x/sin x − 1| = 1, at x* = 1.8955, s/Δ = 0.6034 stations per mass.

Dampney's window, in the same terms: equivalent sources one per station (s = Δ) at depth z, u = z/Δ. The pull of such a
row of equal sources, read on the ground, is the periodic Cauchy (CDW): its half-ripple over its mean is exactly
1/sinh(2πu). The equivalent-source matrix of N sources under N stations (periodic, N even) is circulant with
eigenvalues Σ_n e^(−z|k + 2πn/Δ|)/Δ; its condition number is exactly cosh(πu). So both of Dampney's concerns (too
shallow: the field between stations not represented; too deep: ill-conditioned) are one exponential, and
ripple·cond² = coth(πu)/2 → ½. At his bounds: u = 2.5, ripple 3.0·10⁻⁷, condition 1.29·10³; u = 6, ripple
8.6·10⁻¹⁷, condition 7.7·10⁷. My expectation: the discreteness law does not explain his lower bound (at a survey's
precision of 10⁻³ the ripple is passed at u = 1.21, about half his 2.5), and his upper bound sits where the condition
number reaches single precision's reach (about 10⁸).

## Predictions (committed before the run)

- **E0 (check).** The cot closed form for one point mass equals the station sum taken directly (mpmath nsum) to 10⁻²⁵,
  at three Δ and three m.
- **E1 (the law on even stations).** For N = 64 (s = 0.125), E_row/E_smear (both real; their ratio) within 5% of
  x/sin x for x = π·s/Δ at twelve points in [0.2, 2.5].
- **E2 (the parting point).** Stepping Δ down, the first s/Δ at which |E_row − E_smear| ≥ |E_smear| is within 3% of
  0.6034.
- **E3 (per mass).** N = 32 (s = 0.25) gives the same curve in x as N = 64 within 5% at the same twelve x.
- **E4 (resonance).** At s/Δ = 1 (x = π), |E_row/E_smear| > 20 for N = 64, while on ACT's equal-heat places no such
  resonance exists (x/sinh x is monotone; checked on the formula, not rerun).
- **D1 (ripple).** The row of equal sources at depth z, one per station spacing, read on the ground at its masses and
  midway: half-ripple over mean equal to 1/sinh(2πu) to 10⁻²⁵ at u = 0.5, 1, 2.5, 6.
- **D2 (condition).** The circulant matrix for N = 64 sources under 64 stations (periodic): condition number equal to
  cosh(πu) to 10⁻²⁰ relative at the same u (exact for even N).
- **D3 (the window, read).** Dampney's bounds are not points of the discreteness law at a survey's working precision:
  the ripple at u = 2.5 is below 10⁻⁶, and the 10⁻³ point is at u < 1.3. His upper bound's condition number is between
  10⁷ and 10⁹.

Kill: any clause outside its tolerance. E1–E4 are the test that can fail: if the ratio is not x/sin x, ACT's law does not
carry to a real survey's spacing in this twin form. D3 is a reading of a rule seen only at snippet depth (his own
criterion and its reasons unread); D1, D2 are exact.

## Runs

(below this line, written after the run)

### Run 1 (`runs/acs/acs.py`, `runs/acs/acs1b.py`; outputs `acs-run1.txt`, `acs-run1b.txt`)

Run 1 was stopped by the ten-minute limit after E3; its second half ran as `acs1b.py` with the same predictions.

- **E0 not killed.** The cot closed form equals the direct station sum to 1.2·10⁻⁶¹.
- **E1 KILLED.** For N = 64 the ratio E_row/E_smear follows x/sin x within 1.4% at eleven of the twelve points
  (x = 0.2 to 2.2; 0.05% at x = 1.6), and is 12.9% off at x = 2.5 against my 5%.
- **E3 KILLED.** N = 32 strays up to 6.5% from x/sin x (5.8% at x = 0.8), and differs from N = 64 by 22% at x = 2.5.
- **E2 KILLED by my code.** The scan's refining loop stepped by 0.0025 past its own bracket by rounding and returned
  nothing; the law was not tested. Run 2 repeats it.
- **E4 not killed.** At one station per mass (x = π), |E_row/E_smear| = 1,234: the resonance.
- **D1 not killed.** The row of equal sources' half-ripple over its mean is 1/sinh(2πu) to 4·10⁻⁴²: 0.0866, 3.73·10⁻³,
  3.01·10⁻⁷, 8.48·10⁻¹⁷ at u = 0.5, 1, 2.5, 6.
- **D2 not killed.** The circulant matrix's condition number is cosh(πu) to 5·10⁻³⁴: 2.51, 11.6, 1,288, 7.68·10⁷;
  ripple × cond² = 0.545, 0.502, 0.5000002, 0.5.
- **D3 not killed.** At Dampney's lower bound the ripple is 3.0·10⁻⁷; the 10⁻³ point is u = 1.21; at his upper bound
  the condition number is 7.7·10⁷.

Post hoc (not a prediction), N = 64 near x = 2.5: the deviation is 4.8%, 2.5%, 0.1%, 12.9%, 7.0%, 5.2%, 681% at
x = 2.3, 2.4, 2.45, 2.5, 2.55, 2.6, 2.7, and it is large exactly where the smear's error, stripped of its e^(−2πc/Δ),
is small (−4.4·10⁻⁴ at 2.5, −1.2·10⁻⁵ at 2.7, against about 10⁻³ elsewhere). The smear's error is the sum of its two
ends' terms, each carrying the phase e^(2πiL/Δ); where they nearly cancel, the leading term vanishes and the next one
(the residue's slope along the row, of order s·r′/r) is all that is left, which x/sin x does not include. So the
law is the ratio of the end terms, and judged on the sum it fails wherever the ends cancel; my twelve points did not
avoid those places, and the wider row (N = 32, twice the s) carries twice the next-order term. Not tested here: the
ratio taken end by end, which should hold everywhere.

### Run 2 (`runs/acs/acs2.py`, output `acs-run2.txt`)

E2 again, the same prediction, the points listed (s/Δ = 0.560 to 0.650 by 0.005).

- **E2′ not killed.** First parting at s/Δ = 0.610 against 0.6034 predicted (1.1% off). The gap is not monotone near
  the crossing (0.98 at 0.605, 1.29 at 0.61, 1.00 at 0.625), the same end-cancellation as E1's misses.

### What runs 1–2 show

On evenly spaced stations ACT's law has a trigonometric twin: the row's error against the smear's is x/sin x, x = π
times the stations per mass, where on the read's equal-heat places it was x/sinh x. It holds to about 1% wherever the
smear's two ends do not cancel, the row parts from the smear at 0.6 stations per mass (0.61 against 0.603), and at one
station per mass the even survey resonates (1,234 times), which the read's own spacing never does. The law in the sum
is killed where the ends cancel (E1, E3): the next-order term then dominates.

Dampney's window, exactly: the row's half-ripple 1/sinh(2πu) and the equivalent-source matrix's condition number
cosh(πu) are one exponential (ripple × cond² → ½), so "too shallow" and "too deep" are the two ends of one curve. His
lower bound sits at a ripple of 3·10⁻⁷ (a working precision of 10⁻³ is passed at 1.2 spacings), his upper at a
condition number of 7.7·10⁷. Discreteness does not explain his lower bound at any survey's precision; the exponential
explains why a window exists and why its two ends are tied. Classical in its parts (Feynman's grid, the circulant
structure); the closed forms and their product were not found in the citation trace (`plans/act-literature.md`,
Search 2), with Oliveira et al. 2026 still to read. Dampney's own criterion (2.5 or 2) and its reasons not read.

### Run 3, planned (29 Nov; Tom: "1 2"): the ratio taken end by end

Predictions written and committed before the run (`runs/acs/acs3.py`, not yet written when this was committed).

The aliasing from the mass's upper pole p = m + ic is complex, Z(m) = −π·r(m)·(cot(πp/Δ) + i), r(m) its residue, and
for a real point mass E_point(m) = 2·Re Z(m) + E_read(m), E_read the read's own poles' term (no phase in m, of order
e^(−2πd/Δ)). Z decays upward, so the smear's integral of Z splits exactly at its ends by deforming the path onto the
vertical lines through them: ∫_a^b Z dm = ∫_a^(a+i∞) Z − ∫_b^(b+i∞) Z + 2πi·Res_(m=3i) Z (r's one pole above the axis).
A ray of masses with one end (a, or b) and its far end 1,000 away gives the row's and the smear's terms of that end
alone (the far end's share 2.5·10⁻⁵ by |r(±1000)/r(end)|). Worked out before the run: by Poisson summation the
midpoint row's end term against the integral's, for h = r·e^(iωm), ω = 2π/Δ, x = ωs/2 = πs/Δ, is, at either end,

ρ_end = (x/sin x)·[1 + i·(r′/r)(end)·(s/2)·(cot x − 1/x) + O(s²)],

so the whole-segment law fails only by the phase: real parts taken of a sum of two end terms that rotate apart.
|r′/r| = 0.26 at a = −3 and 0.25 at b = 5, so the first-order term is about 1.6%·|cot x − 1/x| at s = 0.125
(2.8% at x = 2.5, 4% at 2.7) and twice that at s = 0.25. The second harmonic (weight e^(−2πc/Δ), its own factor
2x/sin 2x) adds under 0.1% at s = 0.125 and under 0.5% at s = 0.25 on this grid.

- **G0 (check).** 2·Re Z + E_read equals E_point (run 1's cot form) to 10⁻²⁵ at three Δ and three m.
- **F1 (no blow-up end by end).** For each end alone, |ρ_end/(x/sin x) − 1| ≤ 5% at s = 0.125 and ≤ 10% at s = 0.25,
  on run 1's twelve x and x = 2.3, 2.4, 2.45, 2.55, 2.6, 2.7 (where run 1's whole-segment ratio was off 4.8% to 681%).
- **F2 (the first order).** ρ_end against the first-order formula: within 1% at s = 0.125 on the same x and at x = 2.9,
  within 3% at s = 0.25 (x ≤ 2.7).
- **F3 (it is first order in s).** Where the deviation from x/sin x exceeds 0.5% at s = 0.125, the deviation at
  s = 0.25 over the one at s = 0.125 is within 20% of 2.
- **F4 (run 1's misses explained).** The whole-segment real ratio predicted from the two ends (each end's exact smear
  term times its first-order ρ_end, real parts taken, E_read added to both) is off the actual by at most a fifth of
  x/sin x's miss, at N = 64, x = 2.5 and 2.7, and N = 32, x = 2.5.

Kill: any clause outside its tolerance. F1 is the test that can fail: if an end's own ratio strays as the whole
segment's did, the cancellation reading (run 1, post hoc) is wrong.

### Run 3 (`runs/acs/acs3.py`, output `acs-run3.txt`)

- **G0 not killed.** 2·Re Z + E_read equals E_point to 4.9·10⁻³².
- **F1 not killed.** Each end alone stays near x/sin x everywhere: worst 3.9% at s = 0.125 (x = 2.7) and 7.7% at
  s = 0.25, growing smoothly with x, both ends alike (left and right within 0.1 percentage point). No blow-up where
  run 1's whole-segment ratio was off 12.9% (x = 2.5) and 681% (x = 2.7).
- **F2 not killed.** Against the first-order formula the ends are within 0.13% at s = 0.125 to x = 2.7 (0.51% at
  x = 2.9) and within 0.63% at s = 0.25.
- **F3 not killed.** At all 28 points with a deviation over 0.5%, doubling s doubles it: 1.978 to 2.02, worst
  |q/2 − 1| = 0.011.
- **F4 not killed.** The whole segment rebuilt from its two ends: 3.6370 against the actual 3.6382 (x/sin x 4.177) at
  N = 64, x = 2.5; 49.70 against 49.34 (x/sin x 6.318) at x = 2.7; 4.471 against 4.448 (x/sin x 4.177) at N = 32,
  x = 2.5. The misses are 0.09 to 0.0085 of x/sin x's (worst 0.085 of it, against my 0.2).

### What run 3 shows

The law of even stations is an end's law: each end's row term over its smear term is x/sin x to first order in s, its
correction i·(r′/r)·(s/2)·(cot x − 1/x) complex, so it turns the phase and hardly the size. A real reading adds two
such terms whose phases e^(2πiL₁/Δ) and e^(2πiL₂/Δ) rotate apart as Δ changes; where their real parts nearly cancel,
the small phase turn is all that is left, and the whole segment's ratio leaves x/sin x by any amount (run 1's 681%).
So E1's and E3's kills are explained, not repaired: judged on a whole segment the law fails wherever the ends cancel,
and that is a property of a real survey too. Classical in its parts (Poisson summation, end corrections of the
midpoint rule).

*27 December 2026, from the physics paper's cold reading (`plans/physics-cold-6.md`, `runs/physics-cold/sixth.py`): E4's
words on ACT's places, "no such resonance exists", were checked on x/sinh x for a real x, and the x of the law is
complex. The row's error at a read's own places does have a peak, a low one: at most 2.3 to 8.8 times the smear's in
five of ACT's six layouts, and hardly over it in the deeper one (part 14). E4 itself was of the even stations and
stands. The even stations' law wants the rods nearer the line than the standpoint is: read from 0.7 up over rods 1 deep,
row and smear have one error to a part in a thousand. Dampney's stand-ins are point masses on a plane, for which
ripple × condition² does not settle at ½ but grows (part 8).*
