# RQF: a real quadratic field on the dial, Z[√2]

*Plan, predictions and kills written 17 December 2026, before the run's script and before any word or logarithm was
computed (Claude; Tom: "plan and run the real quadratic test", after CLS). The code was checked free first (no
`plans/rqf-plan.md`, no `runs/rqf/`, no RQF in SPN). The bands were simulated from the design alone (the count of split
primes by residue; `runs/rqf/bands.py`, `bands.txt`, R1668). Nothing above the "Runs" line is edited after a run.*

## The question

GPD, EIS and CLS ran the dial on imaginary quadratic fields, where a prime ideal has a direction and the stage is a
turn: the Cauchy, the reciprocal of the norm form. In a real quadratic field a number has no direction; it has a
conjugate. Z[√2] (class number 1, fundamental unit ε = 1 + √2, of norm −1) is the plainest case. For α = a + b√2 the
quantity Hecke's characters see is x = |α/α′|, taken up to the units: multiplying α by ε multiplies x by ε², so an
ideal's x lives on [1, ε²), a circle in log x of length 2 log ε. Hecke (1920) proved the prime ideals evenly spread in
log x there. Even in the logarithm is dx/x: the law the series gives scales and levels (dκ/κ; the doublings past the
corner), where the imaginary fields gave the turn's. Does the dial read it too, in integers?

## Worked out before the run

- **The phase.** φ = log x/(2 log ε) ∈ [0, 1). A split prime p ≡ ±1 (mod 8) gives two ideals, α and α′, at φ and 1 − φ
  (conjugation inverts x, and ε² brings it back): the mirror, word 4095 − w. The fixed points of the mirror are x = 1
  (φ = 0) and x = ε (φ = ½).
- **The dial.** Keep α > 0 with x in [1, ε²). The bit is x ≥ ε. The handover squares α (doubling log x, so φ) and, if x
  then reaches ε², multiplies by ε′ = 1 − √2 (dividing x by ε²). Both tests are signs of elements of Z[√2]: with
  n = |N(α)|, x = α²/n, so x ≥ ε^k is the sign of α² − n·ε^k = c + d√2, which is c, d's common sign, or, when they
  differ, the sign of the larger of c² and 2d². No √2, no logarithm, no π.
- **No edge, ever.** An edge would be x = ε^m for some step, so α^(2^j)/α′^(2^j) a unit times ±1: the ideal (α) equal to
  its conjugate, which a split prime's is not. So no split prime meets an edge at any depth.
- **The stage.** Hecke's evenness in φ is the heat 1/x on [1, ε²): the reciprocal of the ratio itself, the scale law.
  On the lower half [1, ε) its median is √ε = 1.553774; even in x itself it would be 1.707107. The mirror makes ε the
  whole circle's median by construction, so the lower half's median is the test.

## Known beforehand

- Hecke (1920): the prime ideals of a real quadratic field are evenly spread in log|α/α′| modulo the regulator.
- Pell's equation and the units of Z[√2] (ε = 1 + √2, norm −1); the split primes p ≡ ±1 (mod 8) (Fermat, for p = a² − 2b²).
- GPD, EIS, CLS: the dial exact on Z[i], Z[ω], Z[√−5]; Var/mean at K = 256 and 10⁸ 0.361, 0.374, 0.354 to 0.550.
- Variance in "sectors" of real quadratic fields: not searched before the run.

## The route

- Every split prime ideal with p ≤ X, X up to 10⁸: its generator brought into the lower half (1 ≤ x < ε, α > 0),
  given a 12-bit word by the dial (gmpy2); its conjugate 4095 − w, checked by dialling it directly to 10⁶. Inert and
  ramified primes (x = 1) left out.
- The logarithm's route: floor(4096 · log(α/|α′|)/(2 log ε)) at 50 digits for every ideal with p ≤ 10⁷, and in float64
  for all.
- Bytes: the 4,096 cells in 256 slots, at X = 10⁵, 10⁶, 10⁷. Variance: moving windows, K = 16 to 1,024, at 10⁷ and 10⁸.

## The bands (from `bands.txt`)

- Split primes: 332,213 to 10⁷, 2,880,376 to 10⁸.
- The lower half's median of x at 10⁸: 99% band 1.552734 to 1.554814 (log-even √ε = 1.553774; even in x 1.707107).
- Var/mean control 2.5% points, K = 16 … 1,024: at 10⁷ 0.368, 0.510, 0.661, 0.741, 0.825, 0.862, 0.898; at 10⁸ 0.375,
  0.529, 0.639, 0.728, 0.825, 0.886, 0.922.

## Predictions

- **R1 (exact).** Every word equals the 50-digit logarithm's for every ideal with p ≤ 10⁷; no edge to 10⁸; every
  conjugate dialled gives 4095 − w.
- **R2 (the count).** The lower half holds one ideal for each split prime, exactly (the table).
- **R3 (Hecke).** The largest byte-slot deviation falls from 10⁵ to 10⁶ to 10⁷.
- **R4 (the stage is the scale law).** At 10⁸ the lower half's median of x lies inside the 99% band about √ε.
- **R5 (more even than chance).** Var/mean below the control's 2.5% point at every K from 16 to 1,024, at 10⁷ and 10⁸.

**Reported, not predicted:** Var/mean beside the three imaginary fields; the quartiles of x in the lower half against
ε^(1/4) and ε^(3/4); the float64 disagreements; the integers' size; the time.

## Kills

- **RK1:** a word differing from the 50-digit logarithm's, an edge met, or a conjugate not 4095 − w.
- **RK2:** the count not equal to the split primes'.
- **RK3:** the largest deviation not falling at each step.
- **RK4:** the median outside its 99% band.
- **RK5:** Var/mean at or above the control's 2.5% point at any K or X.

A reproduction whichever way it falls: Hecke's evenness for real quadratic fields, Pell's units and the split primes
are classical. What would be the series': the dial reading the scale law in integers as it read the turn, so that the
series' two laws, the turn's (the Cauchy) and the scale's (dx/x), are the imaginary and the real quadratic fields under
one dial.

## Runs

### Run 1 (17 December 2026): none killed

`runs/rqf/rqf.py`, `runs/rqf/run1.txt`; `runs/rqf/run1-slip.txt` (the first execution, stopped).

- **A slip, recorded.** The first execution's enumeration let in √2 (n = 2, the ramified prime, at x = 1), so R2's
  count came out one over (2,880,377 against 2,880,376; `run1-slip.txt`). It was stopped there, before any word was
  written, the ramified prime left out as the route says, and run again. The same stop changed the dial's tests from
  carrying the norm (which squares every step, too slow) to the sign of α − ε^k|α′|, a pair of integers: the same
  comparison, so the same words. Nothing in the plan was changed.
- **R2 held.** The lower half holds 2,880,376 ideals to 10⁸ (332,213 to 10⁷), one for each split prime p ≡ ±1 (mod 8).
- **R1 held.** Every word written in integers with no edge met (550 s on four processes; the largest integer 54,427
  bits); all 332,213 to 10⁷ equal the 50-digit logarithm's, which needs √2 and a logarithm; the float64 logarithm agrees
  on all 2.88 million; 39,221 conjugates dialled to 10⁶ all give 4095 − w.
- **R3 held.** The largest byte-slot deviation falls 0.893, 0.122, 0.043 at 10⁵, 10⁶, 10⁷.
- **R4 held.** The lower half's median of x is 1.553764 against √ε = 1.553774 (band 1.552734 to 1.554814); even in x
  would give 1.707107. Its quartiles are 1.246602 and 1.936799 against ε^(1/4) = 1.246505 and ε^(3/4) = 1.936787. The
  primes spread as dx/x: the scale law.
- **R5 held.** Var/mean below the control's 2.5% point at every K and both X; at K = 256 and 10⁸, 0.410, beside the
  imaginary fields' 0.361 (Z[i]), 0.374 (Z[ω]), 0.354 and 0.550 (Z[√−5]'s classes).
- **Reported.** The largest deviation sits at slot 0 at 10⁵ (z −5.46) and 10⁷ (z −2.21): x = 1, where the inert and
  ramified primes lie (their generators rational or √2, α′ = ±α). The split primes avoid it, as they avoid the axis on
  the imaginary lattices: the same hole, met on the scale's circle.
- **What it shows.** The dial reads a real quadratic field as it read the imaginary ones: the bit a sign of integers,
  the handover the ring's squaring with a unit turning it back, every word exact, no edge possible. What it reads there
  is the scale law, even in log x, where the imaginary fields gave the turn's Cauchy. The series' two laws, the turn's
  and the scale's, are the two kinds of quadratic field under one dial, and the doubling that the series' levels are
  made of is here the squaring that doubles log x. A reproduction: Hecke (1920), Pell's units, the split primes (Fermat).
  The reading is the series'.
