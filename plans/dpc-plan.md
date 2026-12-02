# DPC: chaos on a measured double pendulum

*1 December 2026, SPN R1384. Tom: "Chaos", to Claude's proposal to take essay 21 §9's reading of chaos to data. The plan
and its predictions are written and committed before any trajectory is read. Nothing above the "Runs" line is edited
afterwards.*

## The question

Essay 21 §9 and R927 say that chaos's stretch belongs to the rule and its unpredictability to the record. The rule
stretches nearby states apart at a rate λ that does not depend on how carefully anyone measures. A run spends the
binary digits of its recorded start at λ/ln 2 a unit of time, so the horizon of prediction is the length of what was
written divided by that rate. CXB (R928) found that this holds for chaos in general (Pesin), and that the cleaner
picture, a chart in which the rule is one constant stretch, holds only for exceptional maps. All of that was exact
arithmetic on maps. Here it meets a measured chaotic system.

## Data

- **Source:** Kaheman, Fasel, Bramburger, Strom, Kutz and Brunton 2022, *The Experimental Multi-Arm Pendulum on a Cart*
  (Zenodo 6633719, DOI 10.5281/zenodo.6633719; arXiv:2205.06231), CC BY 4.0. These are the same deposit and encoders as
  PDM run 2.
- **Files:** `Datas/DoublePendulum/DoubleDataFreeSwing_{1,2,3,4}_Dt_0_001.mat`, four free swings of the double pendulum
  with the cart held still. Each file holds `Time`, `Theta1`, `Theta2`, `dTheta1`, `dTheta2` and `dt`, sampled at 1 kHz,
  with 170,834, 182,529, 150,020 and 208,921 samples (150 to 209 s). Not committed. sha256:
  - 1: 2af828048debc0ec33dcd9f46538b747a72a7bfaa3b333852cc474db5ada7633
  - 2: b0f94afdc6f1bb20285ca9fd416ddb249521ac678ac84f45c0881f4d9dcb8ff2
  - 3: 8e8369479e135b8bbd3fc292b051b314eec61e1ac98dc56cb871ceb8299978eb
  - 4: 2876a0d76708725723bf382dce3e42a1c37327d88775671abb6c9ebd448c77c6
- **What has been seen before this plan:** the folder's DataExplanation.md, the variable names and the array lengths. No
  value of any array has been read.

## Known beforehand

- The double pendulum is a standard chaotic system at large energy and quasi-periodic at small swings (Shinbrot et al.
  1992 measured its sensitivity on a real one). These are from memory and unchecked.
- Measured systems have no repeated start, so λ is read from analogues: pairs of moments in one run whose states happen
  to lie close, followed forward (Lorenz 1969's analogues; Rosenstein, Collins and De Luca 1993; Kantz 1994). The method
  below is theirs.
- A free swing loses energy to friction, so the chaos is early in each run and the late swing is small.
- λ in reciprocal seconds is an amount in the observer's ticks (a write, by R649). The stretch per tick is the rule's,
  and changing the angle's unit cannot move it: that holds by construction (a ratio of distances), so it is stated, not
  tested.

## Method (fixed now)

1. **State.** x(t) = (θ₁, θ₂, ω₁, ω₂), each coordinate divided by its own root-mean-square over the window, so that no
   coordinate's unit weighs more than another's. The angles are unwrapped as given.
2. **Windows.** For each run, "early" is the first 20 s after the first sample whose |θ₁| exceeds half its run maximum.
   "Late" is the last 20 s of the run.
3. **Analogues.** Every 10th sample of a window is a reference. Its partner is the nearest state, in the same window,
   that is more than 2 s away in time and has at least 3 s of record after it. The pair is followed for k = 0 … 3 s.
4. **Rate.** L(k) is the mean over references of ln |x(i + k) − x(j + k)|. λ is the slope of L(k) fitted by least
   squares over the longest run of k on which L rises with local slope ≥ 0.5 of its maximum, which must start within
   the first 0.3 s.
5. **Digits.** For each early pair with d₀ = |x(i) − x(j)| below 0.05, record the first time t_p at which the distance
   passes D = 0.5. Bin the pairs by log₂(D/d₀) into half-bit bins with at least 20 pairs each. Fit the bins' medians of
   t_p against log₂(D/d₀) by least squares. The slope is the seconds a bit costs; the prediction is ln 2/λ.

## Predictions (P1–P5)

- **P1 (a stretch).** In every run's early window, L(k) rises linearly by at least 2 (a factor e² ≈ 7.4 in distance)
  before it levels off, and λ_early > 0.
- **P2 (one rate).** The four λ_early agree within a factor 1.5 (max/min ≤ 1.5).
- **P3 (none when small).** In every run, λ_late < 0.25·λ_early.
- **P4 (digits spent at the rule's rate).** The slope of t_p against log₂(D/d₀) is ln 2/λ_early within 30%, pooled over
  the four runs, with λ_early the pooled mean.
- **P5 (a straight line).** In that fit, the bins' medians lie within 25% of the line in every bin, over at least 3 bits
  of starting closeness.

A kill is reported with its cause, as mine (method, set-up, bound) or the data's. Run 2, if needed, gets new
predictions.

## Runs

### Run 1 (2 December 2026; `runs/dpc/dpc.py`, output `runs/dpc/dpc-run1.txt`)

| | run 1 | run 2 | run 3 | run 4 |
| --- | --- | --- | --- | --- |
| λ_early (/s), rule's span | 7.0, 0–0.09 s | 9.1, 0–0.10 s | 5.2, 0–0.09 s | 8.4, 0–0.11 s |
| rise of L over that span | 0.76 | 0.91 | 0.63 | 0.96 |
| λ_late (/s) | 20.4 | 17.5 | 28.6 | 1.4 |
| median d₀ early (late) | 0.073 (0.024) | 0.128 (0.025) | 0.124 (0.025) | 0.050 (0.000) |

- **P1 killed:** no early window rises by 2 on the rule's span.
- **P2 killed:** max/min 1.75.
- **P3 killed:** λ_late exceeds λ_early in runs 1–3.
- **P4:** not killed by its letter (slope 0.083 s a bit against ln 2/λ = 0.094, ratio 0.89). It means nothing, since λ is the
  transient's rate below.
- **P5 killed** by its span: only 1.5 bits of starting closeness had 20 pairs.

**Cause: my method, against a data set weaker than assumed.** The rate rule took the steepest stretch of L and required it
to start within 0.3 s. That stretch is the first 0.1 s in every window, early and late: the nearest-neighbour jump
Rosenstein et al. warn of, where the part of the starting distance off the attractor and the encoder's steps decay or
spread first. It is not a stretch of the rule. The late windows hang nearly still, and in run 4 the swing has stopped
(median d₀ 0.000), so λ_late measured nothing.

**Post hoc, no verdicts** (`dpc_diag`, read after the run):
- The releases are low: the first arm starts at 1.2–1.45 rad (70–80°) and the second arm ±1.9 rad, and both lose a third
  of their swing within 10 s.
- Past 0.2 s, L rises slowly over the 3 s: about 0.5 (run 1), 0.6 (run 2) and 1.5 (run 3), and not at all in run 4.
- The analogues start far apart (median d₀ 0.05–0.13 of a coordinate's RMS), so before saturation there is room for
  only a factor of about 10 to 20.
- Linear growth in t (a stretch) and in ln t (shear of a quasi-periodic swing) cannot be told apart over this range.
- So these free swings neither show nor exclude chaos at the measured energies, and the rate is not read from them.

### Run 2, planned (2 December 2026, before any triple-pendulum value is read)

The double pendulum's releases were low and faded fast. The same deposit has three free swings of the triple pendulum,
which is more sensitive. Only their names, shapes and sha256s have been read:
`Datas/TriplePendulum/TripleDataFreeSwing_{1,2,3}_Dt_0_0001.mat` hold `Theta1–3`, `dTheta1–3` and `Time`, 600,001
samples each at 10 kHz (60 s). Not committed. sha256:
- 1: 23b0685bf768e766056ac71bad8b883383531322dad5f21f59a46d4517389f2a
- 2: 4fd6d17dd230fa53aaefbad9ea4673ffcaef485f4e808a94cd0730ae0de2d437
- 3: b510d44b33005dae3344cc672af06786802c615c026416258f87108c9d784cb8

**Method (run 1's, with four changes):**
1. **State and sampling.** Six coordinates, each over its window's RMS, taken every 10th sample (1 kHz).
2. **Windows.** Early is the first 10 s after the first sample where |θ₁ − median| exceeds half its maximum. Middle is 30 to
   40 s after that same sample.
3. **Analogues.** Pairs with d₀ = 0 are dropped, since they are encoder steps and not states.
4. **Rate.** The first 0.2 s, the analogues' jump, is skipped. Let L_sat be the mean ln distance of 20,000 random pairs
   from the window. λ is the least-squares slope of L(t) from 0.2 s to the first time L reaches L_sat − 1 (or 3 s). The
   span must be at least 0.5 s, or the window has no rate.
5. **Stretch or shear.** Over the same span, L is also fitted against ln t. A stretch fits t better: lower RMS. Shear of a
   quasi-periodic swing fits ln t better.
6. **Digits.** D = exp(L_sat − 1). Pairs with d₀ < D/8 are kept, and t_p is the first time the distance passes D. Bins are
   half a bit wide with at least 10 pairs each.

**Predictions (Q1–Q5):**
- **Q1 (a stretch).** In every run's early window, L rises by at least 1.5 over the span, and the fit in t has a lower RMS
  than the fit in ln t.
- **Q2 (one rate).** The three λ_early lie within a factor 1.5.
- **Q3 (fading with the swing).** In every run, λ_middle < 0.5·λ_early. A run is void here if the middle window has no rate
  or a median d₀ below 10⁻³.
- **Q4 (digits spent at the rule's rate).** The pooled slope of median t_p against log₂(D/d₀) is ln 2/λ̄_early within 30%.
- **Q5 (a straight line).** The bins lie within 25% of that line over at least 2 bits.

### Run 2 (2 December 2026; `runs/dpc/dpc2.py`, output `runs/dpc/dpc-run2.txt`)

| | run 1 | run 2 | run 3 |
| --- | --- | --- | --- |
| max \|θ₁\|, first 10 s (30–40 s) | 0.66 (0.34) rad | 0.73 (0.28) rad | 0.51 (0.24) rad |
| early: L_sat, L(0), median d₀ | 1.13, 0.09, 1.13 | 1.15, −0.16, 0.81 | 1.14, 0.19, 1.28 |
| early span reaching L_sat − 1 | none (L(0.2) already past it) | 0.2–0.36 s, under 0.5 s | none |
| middle: λ (/s) over 0.2–3 s | −0.03 | −0.04 | −0.03 |

- **Q1 and Q2 killed:** no run has an early rate.
- **Q3:** printed "killed" in every run, but my code counts a missing early rate as a kill, where the plan's rule makes it
  void. Read correctly, Q3 is void.
- **Q4 and Q5:** not reached.

**Cause: the data set, which my plan did not check.**
- The triple pendulum's releases are lower than the double's (the first arm at 0.5–0.73 rad).
- In six coordinates, 10 s of record holds no near returns: the nearest analogues start about as far apart as random
  pairs (L(0) is within 1.2 of L_sat, against the 1 the rule needs before it can fit anything).
- The middle windows' analogues do not part at all (λ ≈ −0.03/s). That is what a regular swing gives, but by the plan it
  cannot be counted.

**Where DPC stands: untested, not refuted.** Neither of the deposit's free-swing sets can test essay 21 §9's reading:
- the releases are low and fade within tens of seconds;
- a single release has too few near returns for analogues.

A test needs one of two things:
- many releases from nearly the same start, so that twin runs replace analogues (the double pendulum videos of Asseman,
  Kornuta and Ozcan 2018, from memory, unchecked);
- or a long driven record that stays chaotic.

Nothing goes into any paper.
