# PND: the large swing, one length turned and elliptic

*1 December 2026. SEC (R1365, R1366) placed the elliptic completion where a second length enters a curve (a stretch
V = cH, or the boost's sign), never on the one length turned. A pendulum on a large swing is one length turned, and its
period is elliptic: T/T₀ = (2/π)·K(k²), k = sin(θ₀/2), with T₀ = 2π√(L/g) the small swing's. Claude proposed it as a
test that can kill SEC's reading in its letter. Tom: "yes". Predictions committed before any code.*

## Known beforehand

- The large-swing period (Legendre's K; Huygens's small-swing T₀): T = 4√(L/g)·K(k²), k = sin(θ₀/2). The ratio
  R = T/T₀ = (2/π)·K(k²) depends on θ₀ alone, so scaling L and g together, or either, moves no R: a reading, as a
  direction is.
- The series R = Σ (binom(−½, n))²·k²ⁿ = 1 + k²/4 + 9k⁴/64 + …, every coefficient a fraction.
- Gauss's arithmetic–geometric mean: K(k²) = π/(2·AGM(1, k′)), k′ = cos(θ₀/2), so R = 1/AGM(1, k′). Each step takes an
  arithmetic mean (a fraction from fractions) and a geometric mean (a root); the gap squares a step.
- At θ₀ = 90° (k² = ½), K is lemniscatic: K(½) = Γ(¼)²/(4√π), so R = Γ(¼)²/(2π^(3/2)). Γ(¼) is algebraically
  independent of π (Chudnovsky 1976): an elliptic constant with a name, not π or a logarithm.
- PSLQ's reach as in ARC and SEC: 300 digits, coefficients up to 10¹², any relation rechecked at 600 digits.

## Predictions

- **N1 (scale).** The period computed by quadrature of the swing at (L, g) = (1, 1), (7, 1), (1, 1/3), (1000, 9.81)
  gives the same R to 10⁻²⁵⁰ at θ₀ with k = 3/5.
- **N2 (the elliptic on one length).** At k = 3/5, 5/13, 8/17 (k′ = 4/5, 12/13, 15/17: rational starts on the circle,
  θ₀/2 with rational cosine and sine), PSLQ at 300 digits on {R, 1, π, 1/π, π², ln 2, ln 3, ln 5, ln k′} finds no
  relation up to 10¹². So the period of one length turned needs the elliptic completion.
- **N3 (the lemniscatic case).** At θ₀ = 90°, PSLQ on {R, 1, π, 1/π, √2, ln(1 + √2)} finds nothing, and on
  {R, Γ(¼)²/π^(3/2)} finds R = ½·Γ(¼)²/π^(3/2).
- **N4 (the AGM: fractions and roots, never closed).** At k′ = 4/5, every arithmetic mean of the AGM is a fraction only
  at the first step, every geometric mean a root of a non-square; the gap a − b squares a step (digits double), never
  zero at a finite step (to 10 steps). A count of means completed.
- **N5 (the small swing).** (R − 1)/k² → ¼ as k → 0 (within 10⁻⁶ at k = 10⁻³), the departure second order in k, as
  SEC's was in 1 − c.
- **N6 (the verdict).** SEC's letter is killed: the elliptic completion appears on the one length turned, once the turn
  is held against time. The reading narrows: the elliptic enters where something besides the turn's own measure is held
  against it, a second length (SEC) or a count of ticks (the swing). *My prediction killed*, and SEC's letter standing,
  if N2 finds a real relation (holding at 600 digits) for any k.

N1, N3, N4 and N5 are classical, so a kill there would be my code. N2 is what can fail; N6's narrowing is the reading.

## Runs

### Run 1 (1 December; `runs/pnd/pnd.py`, output `runs/pnd/pnd-run1.txt`)

N3 and N5 not killed. N1, N2, N4 and so N6 killed, each by my set-up.

- **N1 killed by my quadrature.** The four (L, g) give the same R to 2.4·10⁻²⁷¹ (scaling moves nothing), but the
  quadrature met (2/π)·K only to 5·10⁻¹³⁸: cos t − cos θ₀ loses its digits by cancellation near the end.
- **N2 killed by my basis.** At k = 3/5 PSLQ found −2·ln 2 + ln 5 + ln(4/5) = 0 (holding at 600 digits), a relation
  among the basis's own logarithms with R's coefficient 0: ln k′ was not independent of ln 2 and ln 5. At k = 5/13 and
  8/17 (R = 1.04041637, 1.06353988) no relation.
- **N3 not killed.** At 90°, R = 1.18034060: nothing in the elementary basis, and R = ½·Γ(¼)²/π^(3/2).
- **N4 killed by my precision.** The first arithmetic mean is 9/10, the first geometric mean √(4/5), a root, and from
  there every mean carries roots. The gap squares a step (5.6·10⁻³, 4.3·10⁻⁶, 2.6·10⁻¹², 9.5·10⁻²⁵, 1.3·10⁻⁴⁹,
  2.2·10⁻⁹⁹) and 1/AGM(1, 4/5) is R to 10⁻³⁰¹; but by step 8 the gap is below the 300 digits carried and reads as 0.
- **N5 not killed.** (R − 1)/k² is 0.2514, 0.250014, 0.25000014 at k = 10⁻¹, 10⁻², 10⁻³.

## Run 2: predictions (committed before the run)

The same claims, the three faults repaired. N1′: the quadrature written with cos t − cos θ₀ = 2·sin((θ₀ + t)/2)·
sin((θ₀ − t)/2), which has no cancellation, and the same four (L, g); R within 10⁻²⁵⁰ of (2/π)·K. N2′: the basis
{R, 1, π, 1/π, π², ln 2, ln 3, ln 5, ln 13, ln 17} for all three k (its logarithms of distinct primes independent).
N4′: the AGM followed while the gap stays above 10⁻²⁸⁰, every gap there above zero and below twice the last one's square.
N3, N5 rerun unchanged. N6′ as N6: my prediction killed, and SEC's letter standing, if N2′ finds a real relation that
involves R.

### Run 2 (1 December; `runs/pnd/pnd.py`, output `runs/pnd/pnd-run2.txt`)

N2′, N3, N5 and N6′ not killed. N1′ and N4′ killed, by my code.

- **N2′ not killed.** At k = 3/5, 5/13, 8/17 (R = 1.11456449, 1.04041637, 1.06353988) PSLQ at 300 digits finds no
  relation with 1, π, 1/π, π², ln 2, ln 3, ln 5, ln 13 or ln 17 up to 10¹².
- **N1′ killed by my code.** The product form did not help: the error, 5·10⁻¹³⁸, is about √(10⁻²⁷⁰). The variable t is
  stored to 270 digits, so θ₀ − t near the singular end keeps only the digits left over, and the integrand ~ (θ₀ − t)^(−½)
  carries half of them. The singular end must be the quadrature's own origin.
- **N4′ killed by my code.** Eight steps took the gap below 10⁻²⁸⁰, each above zero and under twice the last one's
  square, and 1/AGM(1, 4/5) is R to 1.9·10⁻³⁰¹. But my loop applied "above zero" to the eighth gap too, the one already
  below the range, where 300 digits read it as 0.

## Run 3: predictions (committed before the run)

Only N1 and N4 again. N1″: the quadrature in u = θ₀ − t, the integrand 1/√(4·(g/L)·sin(θ₀ − u/2)·sin(u/2)), singular at
u = 0; the four (L, g) agree to 10⁻²⁵⁰ and R is within 10⁻²⁵⁰ of (2/π)·K. N4″: the checks (above zero, under twice the
last square) applied only to gaps above 10⁻²⁸⁰. N6″ is N6′, unchanged by these.

### Run 3 (1 December; `runs/pnd/pnd.py`, output `runs/pnd/pnd-run3.txt`)

N4″ not killed (eight steps above 10⁻²⁸⁰, each gap under twice the last one's square). N1″ killed by my quadrature
again, at the same 5.36·10⁻¹³⁸: mpmath's tanh-sinh reports its own error as 10⁻¹³⁸ at every degree tried (default, 10,
14), so it does not converge to 270 digits on a 1/√u end, cancellation or not. N2′, N3, N5, N6′ as in run 2.

## Run 4: prediction (committed before the run)

N1‴ only: u = w², so the integrand 2w/√(4·(g/L)·sin(θ₀ − w²/2)·sin(w²/2)) on [0, √θ₀] is smooth; the four (L, g) agree to
10⁻²⁵⁰ and R is within 10⁻²⁵⁰ of (2/π)·K.

### Run 4 (1 December; `runs/pnd/pnd.py`, output `runs/pnd/pnd-run4.txt`)

Nothing killed. N1‴ not killed: with u = w² the four (L, g) agree to 2.4·10⁻²⁷¹ and R meets (2/π)·K to 2.4·10⁻²⁷¹. The
others as in runs 2 and 3.

So, with every prediction standing:
- The large swing's period over the small swing's is a reading, moved by no scaling of L or g, and set by the start
  alone.
- At three rational starts it is related to no π, logarithm or fraction in the basis (300 digits, 10¹²); at 90° it is
  lemniscatic, ½·Γ(¼)²/π^(3/2). It is the elliptic, on one length turned.
- It is 1/AGM(1, k′): one arithmetic mean a fraction, then roots at every step, the gap squaring, never closed. A count
  of means completed, as SEC's Gauss–Kummer series was a count of fractions completed.
- Its departure from the small swing is second order, ¼·k².

So SEC's letter is killed: the elliptic is not only where a second length enters a curve. The swing's turn is held
against time (the tick's count, T₀ its unit), and that is where it enters. Claude's narrowed reading, not ruled: the
elliptic enters where something besides the turn's own measure is held against the turn, a second length (SEC) or a
count of ticks (PND). Run 1 was killed by my basis (a dependent logarithm), my quadrature and my precision, runs 2–3 by my
quadrature (tanh-sinh not converging past half the digits on a 1/√ end) and my loop. Classical throughout (Huygens,
Legendre, Gauss, Chudnovsky); the placing is Claude's. Since R1368 it is in *Reads and Writes* §9.
