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
