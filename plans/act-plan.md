# ACT: discreteness and density, two actors on the read's stage

29 Nov 2026. SPN R1302. Tom: "Seems to me that a gravity shows us that discreteness and density are actors on the
cauchy stage" (R1300, a reading); "1 2 3", the second step: test it.

## The question

GAR read one mass's pull, laid out as an array on a line, at the read's K equal-heat places (x_k = d·tan θ_k,
θ_k = −π/2 + (k + ½)π/K) from a standpoint at height d, and found the error one closed form set by |a| = tanh(D/2),
D the hyperbolic distance from the mass's mirror point to the standpoint, with the slowest decay from the
hyperbolically farthest mass (GAR, corrected R1302). Here the same total mass is laid on a segment of the line at depth
c two ways: smeared evenly (the density actor alone), and as N equal point masses at the midpoints of N equal pieces
(discreteness added). Which actor sets which feature of the read's error?

## Set-up

G = 1 in GAR's units (each point mass pulls 2π·M·C(x; m, c) on the line), segment [−3, 5], depth c = 1, read height
d = 1.5, total mass 1, N = 4, 8, 16, K = 2 … 600, mpmath at 80 digits. The smeared pull is
2λ·[atan((L₂ − x)/c) − atan((L₁ − x)/c)] with λ = 1/8, and its full read R_∞ = 2λ·[atan(L₂/(c + d)) − atan(L₁/(c + d))]
(the relay: heights add). The row's R_∞ is the sum of each mass's 2π·M·C(m; 0, c + d). E = R_K − R_∞.

## What I expect, worked out before the run

The smeared pull's continuation has branch points only at the ends' mirrors, so its error should fall at the far end's
rate |a_e| = tanh(D_e/2) with an extra 1/K (an endpoint, not a pole). The row's error is GAR's sum, at large K the
farthest mass's rate |a_N|, and that mass sits half a piece inside the end, so |a_N| < |a_e|. For small K the row should
read like the smear (the read cannot yet tell the pieces apart); it parts from the smear when the gap between the two
rates starts to tell, which should scale as 1/ln(|a_e|/|a_N|), roughly in proportion to N.

## Predictions (committed before the run)

- **A1 (check).** The row's E equals the sum of GAR's single-mass closed forms to 10⁻⁶⁰ at every K.
- **A2 (density sets the smear's rate).** The envelope of ln(K·|E_smear|) (the largest |E| over a window of 20 K) has a
  slope over K 300 … 600 within 2% of ln |a_e|, a_e the far end's (x = 5).
- **A3 (discreteness sets the row's rate).** For N = 4, the envelope slope of ln|E_row| over K 300 … 600 within 2% of
  ln |a_N|, the farthest mass's (x = 4).
- **A4 (the row reads as the smear at first).** For each N, |E_row − E_smear| ≤ 0.1·|E_smear| (envelopes) for every
  K ≤ N.
- **A5 (when discreteness shows).** K_part, the first K at which the envelopes of E_row − E_smear and E_smear are
  equal, grows with N: K_part(16)/K_part(4) between 2.5 and 8 (proportional to N would give 4).

Kill: any clause outside its tolerance. A2–A5 are the test of Tom's reading as I have put it: the extent of the matter
(where it ends) sets how slowly the read settles; its discreteness (how many pieces) sets when the read sees pieces.

## Runs

(below this line, written after the run)

### Run 1 (`runs/act/act.py`, output `runs/act/act-run1.txt`; 76 s)

|a| at the far end (x = 5) 0.89889; at the row's last mass 0.85460 (N = 4, x = 4), 0.87954 (N = 8), 0.88981 (N = 16).

- **A1 not killed.** The row's error equals GAR's closed forms summed, to 1.6·10⁻⁸¹.
- **A2 not killed.** The smear's ln(K·|E|) falls at 0.99630 of ln |a_e| over K 300 … 600 (without the K, 1.018): the
  far end's hyperbolic distance sets the rate, with the extra 1/K of an end.
- **A3 not killed.** The four-mass row falls at 0.99551 of ln |a_N|, its last mass's: inside the end, faster than the
  smear. At K = 512 the smear's error is 5.5·10⁻²⁸ and the row's 1.6·10⁻³⁷.
- **A4 KILLED.** For N = 4 the row and the smear part by more than 10% already at K = 2–4, for N = 8 at K = 8 (N = 16
  holds). My bound "the read cannot tell the pieces apart while K ≤ N" was too generous by a factor of about 2–3.
- **A5 not killed.** K_part 9, 27, 66 for N = 4, 8, 16; the ratio 7.3, inside [2.5, 8]. It grows faster than N
  (about N^1.4), and post hoc 1/ln(|a_e|/|a_N|) (20, 46, 98) tracks it within a factor of 2, not a constant one.

### What run 1 shows

Tom's reading holds in the form tested, with one bound of mine too loose. On the read's stage the matter's density (how
far it extends, where it ends) sets how slowly the read settles: the smear decays at its far end's tanh(D/2), with a
1/K for an end. Its discreteness (how many pieces) sets when the read starts to see pieces, and after that the rate:
the row decays at its last mass's tanh(D/2), half a piece inside the end, so faster. The more pieces, the later the
read parts from the smear (K_part grows a little faster than N). Both actors act through the same thing, a hyperbolic
distance from the standpoint; they differ in which point it is measured to. Classical (endpoint against pole
asymptotics of a quadrature); the sorting ours. Not in any paper.

### Run 2 predictions (committed before run 2; Tom: "1 2", the second: where ACT's N^1.4 comes from)

Worked out before the run, on paper. By linearity the smear's error is the integral, over the segment, of GAR's
single-mass closed form e(m, K), and the row's is that integral done by the midpoint rule with pieces Δ = 8/N. For large
K, e(m, K) ≈ Re[g(m)·e^{K·u(m)}], u = ln a. The integral is then ruled by its far end, g·e^{Ku}/(K·u′) at m = L₂ (A2's
extra 1/K). The midpoint rule's error is the sum of the aliased terms n ≠ 0 (Poisson summation); their endpoint parts
sum in closed form, Σₙ (−1)ⁿ/(w + 2πin/Δ) = Δ/(2·sinh(wΔ/2)) with w = K·u′(L₂). So, complex, with S the smear's complex
error,

  (row − smear)/smear → F(x) = x/sinh x − 1,  x = (K·Δ/2)·u′(L₂) = 4·(K/N)·u′(L₂),

u′(L₂) = conj(2id/(z² + d²)) at z = L₂ + ic, here 0.0380 − 0.0998i. Far out F ~ 2x·e^{−x}, the row's own rate
e^{K(u(L₂) − u′Δ/2)}, the last mass's (A3). So the parting is a scaling law in K/N: K_part = κ*·N, κ* the root of
|F(4κ·u′)| = 1, **κ* = 4.8072**. Run 1's K_part/N, 2.25, 3.38, 4.13 for N = 4, 8, 16, climbs toward it: the "N^1.4" is
the approach to a straight line through the origin, not a power law.

The complex error: each mass's closed form without the Re, E_c(m, K) = M·(1 + ā)²·ε·ā^{K−1}/(1 − ε·ā^K)/d (ā = conj a,
ε = (−1)^{K+1}); the row's the sum over its masses, the smear's the integral ∫λ·E_c dm (Gauss–Legendre, 4,000 nodes on
[−3, 5], double precision); ρ(K, N) = (row − smear)/smear. Same segment, c, d as run 1; N = 16, 32, 64, 128.

- **B0 (check).** The real parts of the row's and the smear's complex errors equal run 1's direct errors at N = 16,
  K = 8, 64, 256, within 10⁻⁹ relative.
- **B1 (the law).** At K/N = 1, 2, 4, 8, |ρ − F(4(K/N)u′)|/(1 + |F|) falls from N = 32 to N = 128 at every K/N, and is
  below 0.05 at N = 128.
- **B2 (the constant).** K_part, the first K with |ρ| ≥ 1, over N: within 5% of 4.8072 at N = 128, and its distance
  from 4.8072 shrinks at each doubling 16 → 32 → 64 → 128.
- **B3 (run 1's measure).** Run 1's own definition (real envelopes over a window of 20 K) at N = 32 and 64: K_part/N
  within 15% of 4.8072 at N = 64.
- **B4 (no power law).** The local exponent ln(K_part(128)/K_part(64))/ln 2 within 0.1 of 1.

Kill: any clause outside its tolerance. Known beforehand: the midpoint rule's aliasing and the sinh sum (Poisson
summation, classical); run 1's numbers.

### Run 2 (`runs/act/act2.py`, output `runs/act/act-run2.txt`; 3 s)

u′(L₂) = 0.038020 − 0.099802i, κ* = 4.807226. The smear's quadrature, 20 against 40 panels, agrees to 6.8·10⁻¹⁴.

- **B0 not killed.** The complex errors' real parts equal the direct errors at N = 16 to 9.5·10⁻¹⁴.
- **B1 not killed.** |ρ − F|/(1 + |F|) at N = 16, 32, 64, 128: K/N = 1, 2.2·10⁻² → 8.6·10⁻⁴; K/N = 2, 2.0·10⁻² →
  2.1·10⁻³; K/N = 4, 9.8·10⁻² → 8.0·10⁻³; K/N = 8, 0.116 → 1.9·10⁻²; each halving at each doubling from N = 32.
- **B2 not killed.** K_part 71, 149, 303, 611 (K/N 4.438, 4.656, 4.734, 4.773), the distance from κ* 0.370, 0.151,
  0.073, 0.034, halving each doubling: an O(1/N) approach.
- **B3 not killed.** Run 1's measure: 66, 139, 284 at N = 16, 32, 64 (4.13, 4.34, 4.44), 7.7% from κ* at N = 64.
- **B4 not killed.** The local exponent from 64 to 128 is 1.012.

### What run 2 shows

Run 1's "about N^1.4" was not a law: it was the approach of K_part/N to a constant, 4.807 here. A row of masses is the
smear's integral done by the midpoint rule, and the read tells them apart exactly when the rule's aliasing at the far
end, x/sinh x − 1 in closed form, grows as large as the smear's own error. The constant is set by u′ at the far end, how
fast the hyperbolic rate changes along the matter: discreteness shows when the read has about 4.8 places for each piece.
Classical (Poisson summation, the midpoint rule's error); the sorting ours.

### Run 3 predictions (committed before run 3; Tom: "Yes", to predicting the parting constant across geometries)

Run 2's law, carried to any segment [L₁, L₂] at depth c read from height d over x = 0: the read's slowest end is the one
with the larger |a| = tanh(D/2), which is the end farther from the foot (|a(m)|² = (m² + (c − d)²)/(m² + (c + d)²) grows
with |m|); call it e. Then (row − smear)/smear → F(x) = x/sinh x − 1 with x = κ·L·u′(e)/2, κ = K/N, L = L₂ − L₁,
u′(e) = conj(2id/(z² + d²)), z = e + ic (F is even, so the end's side does not matter). The parting K_part = κ*·N, κ*
the root of |F| = 1, computed here before any run of the new geometries:

| | L₁ | L₂ | c | d | slow end | κ* |
|---|---|---|---|---|---|---|
| G1 (run 2's) | −3 | 5 | 1 | 1.5 | 5 | 4.8072 |
| G2 deeper | −3 | 5 | 2 | 1.5 | 5 | 6.6406 |
| G3 higher reader | −3 | 5 | 1 | 4 | 5 | 2.5319 |
| G4 short | −1 | 3 | 0.5 | 1 | 3 | 5.1005 |
| G5 slow end on the left | −10 | 2 | 1 | 1.5 | −10 | 11.1187 |
| G6 long, from the foot | 0 | 20 | 1 | 1 | 20 | 38.3257 |

N = 64, 128, 256; the smear's integral by Gauss–Legendre, 40 panels × 200 nodes.

- **C0 (check).** The smear's complex error at 40 and 80 panels agrees to 10⁻⁹ relative at the largest K used, in every
  geometry.
- **C1 (the constant).** K_part/N within 3% of κ* at N = 256 in all six, and its distance from κ* shrinking from N = 64
  to N = 256 in each.
- **C2 (the law).** |ρ − F|/(1 + |F|) below 0.05 at N = 256, at K/N = κ*/2 and at κ*, in all six.
- **C3 (order).** The six K_part/N at N = 256 in the order of their κ*: G3 < G1 < G4 < G2 < G5 < G6.

Kill: any clause outside its tolerance. What could fail: the far end's term being the whole of the aliasing (the near end's,
or the matter's interior, could weigh in where the two ends' |a| are close), and the law holding off run 2's one geometry.

### Run 3 (`runs/act/act3.py`, output `runs/act/act-run3.txt`; 160 s)

The smear's quadrature, 40 against 80 panels, agrees to 6·10⁻¹² or better in every geometry (C0 not killed).

| | κ* predicted | K_part/N at N = 64, 128, 256 | off at 256 | law dev at κ*/2, κ* |
|---|---|---|---|---|
| G1 | 4.8072 | 4.7344, 4.7734, 4.7891 | 0.38% | 1.4·10⁻³, 6.3·10⁻³ |
| G2 | 6.6406 | 6.5625, 6.6016, 6.6211 | 0.29% | 1.2·10⁻³, 2.6·10⁻³ |
| G3 | 2.5319 | 2.5156, 2.5234, 2.5273 | 0.18% | 9.5·10⁻⁴, 5.1·10⁻³ |
| G4 | 5.1005 | 5.0469, 5.0781, 5.0859 | 0.29% | 1.2·10⁻³, 5.7·10⁻³ |
| G5 | 11.1187 | 11.0312, 11.0781, 11.0977 | 0.19% | 1.1·10⁻³, 6.3·10⁻³ |
| G6 | 38.3257 | 38.2500, 38.2578, 38.2930 | 0.09% | 9.5·10⁻⁴, 5.7·10⁻³ |

- **C1 not killed.** Every K_part/N within 0.4% of its predicted κ* at N = 256, approaching from below in all six.
- **C2 not killed.** The law x/sinh x − 1 holds to under 0.7% in all six at N = 256.
- **C3 not killed.** The order is the predicted one, G3 < G1 < G4 < G2 < G5 < G6, over a fifteenfold range of κ*.

### What run 3 shows

The parting constant is a law of the geometry, predicted before each run from the slow end alone: the end of the matter
farther from the foot, its hyperbolic rate's change u′ there, the segment's length L, and the root of |x/sinh x − 1| = 1
at x = κ·L·u′/2. A deeper mass, a higher reader, a shorter or longer segment, the slow end on either side: each read
parts from its smear where the formula says, to 0.1–0.4% at 256 masses. Discreteness becomes visible to the read at a
number of places per piece fixed by where the read stands and where the matter ends, nothing else. Classical (the
midpoint rule's aliasing, Poisson summation); the reading ours.

*27 December 2026, from the physics paper's cold reading (`plans/physics-cold-6.md`, `runs/physics-cold/sixth.py`): the
masses here lay the line's own Cauchy each, so they are long thin rods seen end on, as `plans/gar-plan.md` says. For
point masses in space the smear's error along the line over them falls as 1/K⁴, and with 64 of them row and smear have
not parted by K = 308. And the law wants one end plainly farther off than the other: from −4 to 4 the ends cancel, and
the two are first apart at K = 23 with 64, 128 or 256 rods. The runs and their verdicts stand.*
