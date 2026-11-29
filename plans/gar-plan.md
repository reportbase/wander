# GAR: gravity as the payload array, read at the read's own places

28–29 Nov 2026. Tom: "All the parts are there. Gravity is an enigma, it is both well understood and completely
misunderstood. The insight we have is that gravity is the payload, we can just create a place holder array to make the
math work, look for beautiful patterns."

## What is built

In the plane (masses as rods end on, GRV and `gravity-ring.html`): a ground line, masses M_i buried at (m_i, −c_i). The
payload array is gravity's own value at each place on the line, g(x) = Σ 2πG·M_i·C(x; m_i, c_i), the vertical pull
(GRV). It is a placeholder: an array with one value per slot, nothing said about how gravity puts it there.

The read stands at height d above the origin. Its heat on the line is C(x; 0, d). It holds K places, the equal-heat
places x_k = d·tan θ_k, θ_k = −π/2 + (k + ½)π/K (the read's K addresses, each 1/K of the heat). The read of the array
with K places is R_K = (1/K)·Σ_k g(x_k). With all places, R_∞ = ∫ g·C(x; 0, d) dx = Σ 2πG·M_i·C(m_i; 0, c_i + d), the
heights adding (CRC, SUM's relay; known).

## Known beforehand

- CRC (R1236): R_∞ above, heights adding.
- draw's *Tangent Bridge* §18, the aliasing law: a grid of K equal places in the turn keeps the spectrum mod the grid
  with a sign, and its error is the folded mass. The midpoint and trapezoid rules on a periodic analytic function
  converge geometrically (Trefethen and Weideman 2014, from memory). So R_K → R_∞ geometrically is expected.
- CDW (R1268): a read over writes at whole numbers, ripple 2e^(−2πH). Not used here.

What is new to check is the form of the folded mass for gravity's payload, worked out before any run.

## Worked out before the run

Put the line on the circle seen from the standpoint i·d: w = −(x − id)/(x + id) = e^(2iθ). The mass's own Cauchy on the
line is harmonic measure from its mirror point z₀ = m + ic, so on the circle it is the Poisson kernel of the point
a = −(z₀ − id)/(z₀ + id), |a| = tanh(D/2), D the hyperbolic distance between the read's standpoint id and the mirror z₀
(cosh D = 1 + (m² + (c − d)²)/(2cd)). With dx = (d/2)·sec²θ·dφ the payload value is
g(x)/(2πGM) = P_a(φ)·(2 + w + w̄)/(4πd), whose Fourier coefficient at n ≥ 1 is ā^(n−1)(1 + ā)²/(4πd). The K places are
the roots of w^K = ε, ε = (−1)^(K+1). So

  E_K = R_K − R_∞ = 2πGM·(1/(2πd))·Re[ (1 + ā)²·ε·ā^(K−1) / (1 − ε·ā^K) ],  R_∞ = 2πGM·(1 + Re a)/(2πd).

## Predictions (committed before the run)

- **G1 (the closed form).** E_K matches the formula above to 10⁻⁴⁰ (mpmath, 60 digits) for one mass at five
  configurations and K = 1 … 40.
- **G2 (only the standpoint pair matters).** The relative error E_K/R_∞ depends on a alone: two configurations with the
  same a (one a scaled copy, one a different (m, c, d) found by solving for the same a) give the same relative error to
  10⁻⁴⁰ at every K.
- **G3 (the corner).** With the read standing at the mass's mirror, straight above it at height equal to its depth
  (m = 0, d = c, a = 0), R_K is exact for every K ≥ 2 (to 10⁻⁵⁰), and K = 1 is off by exactly +R_∞ (twice the value).
- **G4 (which side).** For m = 0: with the read higher than the mass is deep (d > c, a > 0) the error alternates sign
  with K (positive for odd K, negative for even); lower (d < c, a < 0) the read is too high at every K.
- **G5 (many masses).** For 12 seeded masses the error is the sum of the single-mass formulas (to 10⁻⁴⁰), and
  |E_K|^(1/K) tends to max_i |a_i| (within 2% at K = 200), the nearest mass in the hyperbolic sense, not the heaviest
  or the nearest in the line.
- **G6 (nothing of N).** For 1, 12 and 120 masses the number of places needed for a relative error of 10⁻⁶ is set by
  max |a_i| alone: masses with |a| below the nearest one's change it by at most one place.

Kill: any clause failing its stated tolerance.

## Runs

### Run 1 (29 Nov 2026; `runs/gar/gar.py`, output `runs/gar/gar-run1.txt`)

- **G1 not killed.** The closed form holds to 7·10⁻⁵⁹ of R_∞ over five configurations and K = 1 … 40; |a| equals
  tanh(D/2) at every one.
- **G2 not killed**, but weaker than it was written: a fixes z₀/d, so the only other configuration with the same a is a
  scaled copy (agreement 4·10⁻⁶¹). It is the scale test, nothing more.
- **G3 not killed.** At the mirror (straight above the mass, height equal to its depth) every read with K ≥ 2 places is
  exact (3·10⁻⁶²), and one place reads exactly twice the value.
- **G4 not killed.** Higher than the mass is deep, the error alternates sign with K, odd too high; lower, too high at
  every K (four configurations, K 1 … 30).
- **G5 KILLED by my set-up.** The sum of single-mass formulas holds (9·10⁻⁶²), and the nearest mass in the hyperbolic
  sense (|a| = 0.9947, mass 1) is neither the heaviest (6) nor the nearest along the line (0). But |E_K|^(1/K) at
  K 190 … 210 is 0.9711, 2.4% under max |a|: my masses run to 20 along the line from a read 1.5 high, so |a| is close
  to 1 and the prefactor's K-th root, C^(1/K), still pulls the envelope down at K = 200. The bound was mine.
- **G6 KILLED by my set-up.** With |a| from 0.983 to 0.995 a relative error of 10⁻⁶ needs about 1,400 to 2,600 places;
  my cap was 400, so no count came back.

Post hoc, not counted: a mass far along the line is read worst, whatever its weight (m → ∞ sends |a| → 1, the
horizon), and so is a mass deep below the read (c ≫ d sends a → −1), but there the prefactor (1 + ā)² goes to zero.

### Run 2, planned (29 Nov 2026). Predictions written before the change

- **G5′.** The envelope of ln |E_K| (the largest value in each window of 25 places) fitted against K over 400 places
  starting at K₀ = 400 has slope ln max |a_i| within 1% of it, for the same 12 masses.
- **G6′.** G6 as written, with the cap raised to 20,000 places.

### Run 2 (29 Nov 2026; `runs/gar/gar2.py`, output `runs/gar/gar-run2.txt`)

- **G5′ not killed.** The envelope's slope over K 400 … 800 is −0.0052886 against ln max |a| = −0.0052922 (ratio
  0.9993): the read's error decays at the nearest mass's tanh(D/2) a place.
- **G6′ KILLED.** One mass: 1,250 places for 10⁻⁶, the same alone. Twelve: 607 and 607. A hundred and twenty: 1,185
  with all masses against 961 for the nearest alone: the second nearest has |a| 0.99417 against 0.99480, so close that
  it decays nearly as slowly and is not negligible at 10⁻⁶. "At most one place" was too strong where two masses are
  nearly as near; the count is still set by the |a| alone, never by N.

### What the two runs show

On the line, with gravity's pull laid out as an array and read at the read's own K equal-heat places:

1. The read's error is one closed form, Re[(1 + ā)²·ε·ā^(K−1)/(1 − ε·ā^K)], set by a single number a per mass: the
   mass's mirror point seen from the read's standpoint, |a| = tanh(D/2), D the hyperbolic distance between them.
2. Standing straight above a mass at a height equal to its depth (the mirror, a = 0: the read's height and the
   mass's depth at their corner, d/c = 1) two places already read its pull exactly, and every K after.
3. Higher than the mass is deep, the K-place read overshoots and undershoots alternately; lower, it always overshoots.
4. Many masses: the errors add, and how fast the read settles is set by the mass nearest in the hyperbolic sense, not
   the heaviest, not the nearest along the line. A mass far along the line, near the horizon, is read slowest.
5. Nothing depends on how many masses there are: N never enters, only the |a| of the nearest ones.

All of it is the aliasing law of the Tangent Bridge (§18) and the relay (CRC) applied to this payload; the closed form
and its reading by the hyperbolic distance were worked out here. Not in any paper.

### Correction (29 Nov 2026, after GSH; SPN R1302)

"Nearest" above is backwards. The rate is max |a_i| with |a| = tanh(D/2), which grows with D, so the mass that sets how
fast the read settles is the one **farthest** in the hyperbolic sense (point 4's own last sentence says it: a mass near
the horizon is read slowest). G5, G5′, G6, G6′ and points 4 and 5 should read "farthest" for "nearest"; the numbers and
verdicts are unchanged. Where the mass sits at the read's mirror (D = 0, a = 0) its share is read exactly, the fastest.
