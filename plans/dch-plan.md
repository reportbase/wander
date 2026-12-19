# DCH: when a write lands, and how much of one

*Plan, predictions and kills written 19 December 2026, before the run's scripts and before any plotted point of the
two papers below was read (Claude; Tom: "explore the read write hypothesis", then "yes, write the DCH plan and run
it"). The code was checked free first (no `plans/dch-plan.md`, no `runs/dch/`, no DCH in SPN). Nothing above the
"Runs" line is edited after a run. It is a test under R1696: it puts a pair through the cycle's write as measured
events make it, and measures what is kept, what the record holds and what is paid, on paint that is not Cauchy.*

*Declared beforehand, so the predictions are read fairly.* In the session that proposed this plan (not recorded as a
run):
- the sources of four e-prints were downloaded and their file names and `%%Creator` lines looked at: Kokorowski,
  Cronin, Roberts and Pritchard (2001), arXiv quant-ph/0009044; Hornberger, Uttenthaler, Brezger, Hackermüller, Arndt
  and Zeilinger (2003), arXiv quant-ph/0303093; Hackermüller et al. (2004), quant-ph/0402146; Schwindt, Kwiat and
  Englert (1999), quant-ph/9908072. The last two are not used here;
- the text of the first two was read in their TeX: the apparatus, the formulas, the captions and the numbers the
  authors state. So these were seen: Kokorowski's fitted κ′ = 2.39(5) k₀ and 1.71(5) k₀ against its calculated
  2.5(1) k₀ and 1.8(1) k₀; its n̄ and σ_n for Fig. 4 (4.8(2) and 1.8(1); 8.1(3) and 3.5(1)); its detector acceptance
  κ_d = 3.3(1) k₀; the five n̄ of its Fig. 2 (0.9, 1.4, 1.8, 2.6, 8.2); the three separations of its Fig. 3 (d/λ =
  0.06, 0.13, 0.16); that its data "follow a nearly exponential decay with n̄" with an upward trend at large n̄.
  Hornberger's statements that the visibility falls exponentially with pressure, that its calculation "agrees well",
  the vacuum visibility 41%, the pressure range to 2.5·10⁻⁶ mbar and its table of C₆;
- no figure was opened as a picture, and no plotted point, tick label or curve was read from any figure file;
- one piece of arithmetic was done by machine: Hornberger's Eq. for σ_eff at methane's numbers (H1 below);
- the rest of the numbers under "Worked out before the run" were done by hand and are checked by the script.

## The question

The central hypothesis (*Reads and Writes* §15, R1320) says what happens in the world is reads and writes in turn.
Its two tests so far put the tick on by hand: TCK kicked an orbit once a tick, ZNO kept a slot once a tick. ZNO found
no tick, and found a pair that turned about 10¹³ times in 960 s with at most a fifth of a keeping write landed. So a
pair's own turning does not write. The hypothesis already says what does: a write records a read (R1319), and it
fails where a write has no read behind it. That clause has not been tested.

Physics has measured it, as decoherence: a pair (one thing on two paths) is met by a third party (a scattered photon,
a gas molecule), and the pair's contrast is what is left of the relation between its two paths. DCH asks three things
of the hypothesis on those measurements.

1. **When does a write land?** At a meeting with a third party, at the rate of the meetings, and not on a tick.
2. **How much of one lands?** As far as the third party is left holding the two paths apart. The third party leaves
   in one of two states, by which path it met. Those two states are anchored (one meeting, two ways) and turned, so
   they are h and v itself (R1693): h their overlap, v what is left, s = v/h the slope between them. The pair's
   contrast is multiplied by h = 1/√(1 + s²); the kept weight h² is the heat at that slope, Born's weight (R1558).
   Meetings compose as products.
3. **Are the two writes one event?** ZNO set a write that adds an amount beside a write that keeps a slot and found
   they go to different limits. In a meeting both happen: the third party adds an amount to the thing (a kick), and
   the same meeting keeps a slot, in part, on the thing's two paths. The contrast kept is the kick's characteristic
   function at the paths' separation (Stern, Aharonov and Imry 1990; Kokorowski et al. say the two pictures "are
   equally valid").

Everything here is decoherence theory (Joos and Zeh 1985; Gallis and Fleming 1990; Zurek 1991). The run is a
reproduction (R1598). What is the series' own is the reading: a write lands at a meeting, its size is a heat, and one
meeting is both of ZNO's writes.

## Letters

h and v here are unit relations (the third party's overlap and what is left of 1), as everywhere in the series but
ZNO and TCK, where h was a tick. x = 2πd/λ is the paths' separation d in the photon's own unit λ/2π, a number; k₀ =
2π/λ. C is a contrast normalized to 1 at no meeting. n̄ is the mean number of photons scattered, σ_n its spread.
"Whole write": a meeting with h = 0. "No write": h = 1.

## Worked out before the run (on paper)

**(a) One meeting.** The pair in equal parts, the third party in φ_A or φ_B with ⟨φ_A|φ_B⟩ = h real, 0 ≤ h ≤ 1. With
the third party not looked at, the pair's contrast is multiplied by h. What can be known of the path from the third
party alone is D = v = √(1 − h²) (the trace distance of its two states), so C² + D² = 1 (Englert 1996): the arc, h² +
v² = 1. The best K = 2 read of the third party names the path with weight (1 + v)/2 (Helstrom 1976), and the record
then holds I = 1 − H₂((1 + v)/2) bits about the path (H₂ the entropy of a bit).
- At the corner, s = 1: C = 1/√2 = 0.70711 is kept and the record holds 0.39912 bits.
- At home, s small: 1 − C ≈ s²/2 and I ≈ s²/(2 ln 2), so I/(1 − C) → 1/ln 2 = 1.4427 bits for each unit of contrast
  lost. Both go by the square of the slope: the map is level at home.

**(b) The same for the pair as a chance of a whole write.** With the third party not looked at, a meeting of overlap
h (0 ≤ h ≤ 1) and a whole write landing with chance q = 1 − h leave the pair in the same state. So "how much of a
write" is 1 − h, as a share of a whole one. A negative overlap is not of this kind: it is no write with chance 1 − q
and a half-turn of the pair's relation with chance q, q = (1 − h)/2.

**(c) Meetings compose as products.** n independent meetings of overlaps h_i: contrast Π h_i, and D = √(1 − Π h_i²).
The record's bits do not add: n meetings at one slope hold less than n times one meeting's.

**(d) A photon scattered.** The atom's paths at x and x + d; the photon absorbed from the beam and emitted with the
pattern of circular light about the beam's axis, (3/8)(1 + u²) in the direction cosine u. The emitted photon's two
states differ by a translation, and their overlap is the pattern's characteristic function,

  g(x) = (3/2)·[sin x/x + cos x/x² − sin x/x³] = 1 − x²/5 + (3/280)·x⁴ − …

(the paper's solid line in its Fig. 2 is |g|). The absorbed photon turns the pair's relation by x and loses nothing.
So one photon multiplies the pair's relation by e^(ix)·g(x). The variance of the kick along the beam is (2/5)·k₀² (the
paper's text has "σ_k = (2/5)k₀"; the pattern gives the variance 2/5, and that is what is used).
- g's first zero is where tan x = x/(1 − x²): x = 2.744, d/λ = 0.437. Past it g is negative, largest at x ≈ 4.25
  (d/λ ≈ 0.68), where |g| ≈ 0.335.
- n photons: (e^(ix) g)ⁿ. With the number scattered Poisson of mean n̄: C = exp(−n̄·(1 − g cos x)), exactly. With
  the paper's form, P(n) ∝ exp(−(n − n̄)²/2σ_n²) on n = 0, 1, 2, …: C = |Σ P(n) (e^(ix) g)ⁿ|.
- Many photons, small x: C = exp(−½ κ² d²), κ² = (n̄·(2/5) + σ_n²)·k₀² (the paper's Eq.), and with the detector's
  acceptance κ′² = κ²/(1 + κ²/κ_d²).

**(e) By hand.** Poisson, per photon, −ln C/n̄ = 1 − g cos x: 0.0965, 0.4036, 0.5668 at d/λ = 0.06, 0.13, 0.16. The
paper's two stated pairs give σ_n²/n̄ = 0.675 and 1.51, either side of Poisson's 1. For Fig. 4: κ′ = 1.87 k₀ (n̄ =
4.8, σ_n = 1.8) and 2.53 k₀ (n̄ = 8.1, σ_n = 3.5), with κ_d = 3.3 k₀.

**(f) Molecules in a gas.** Hornberger et al.: each collision leaves the gas particle holding the paths apart
entirely (h = 0 for every separation that matters), so the visibility is V₀ times the chance of no collision, V₀·
exp(−p/p₀), p₀ = k_B T/(2Lσ_eff), with σ_eff from the paper's Eq. and its table of C₆. For methane, C₆ = 3.3 meV nm⁶,
T = 300 K (the paper says room temperature), molecular speed 117 m/s, L = 0.22 m: gas speed 557.6 m/s, σ_eff =
9.83·10⁻¹⁷ m², p₀ = 0.957·10⁻⁶ mbar. The paper's own line also weights by a Monte Carlo of which molecules reach the
detector, which is not reproduced here.

**(g) The link to ZNO.** ZNO's survival P(t) is the squared size of the characteristic function of the play's spread
in energy, at the time t. DCH's contrast is the size of the characteristic function of the kick's spread, at the
separation d. A spread with a second moment starts level: 1 − (variance)·d²/2. A Cauchy spread of kicks would give
e^(−γd), first power, no level start, and would be the one for which separation and number trade exactly, n kicks at d
the same as one at nd. The dipole's is not Cauchy.

## Predictions and kills

Exact part (`runs/dch/dch.py`; fractions and mpmath at 40 digits; the writer's trigonometric forms are the paper's
and appear as the functions under test).

**X1. One meeting.** For third-party pairs at the rational slopes of twelve Pythagorean triples, in fractions: the
pair's reduced contrast is h; C² + D² = 1; the mixture of (b) leaves the same reduced state. At s = 1: C = 0.70711, I
= 0.39912 bits. I/(1 − C) is within 10⁻³ of 1/ln 2 at s = 1/1024.
- **Kill KX1:** any of these fails. (Identities; a kill would be a misstatement or a fault in the script.)

**X2. Products, and bits that do not add.** For n = 1 to 64 meetings at one slope s = 1/8, by building the joint
state of pair and n third parties for n ≤ 10 and by the product beyond: contrast hⁿ to 10⁻³⁰ where built; the record
of n meetings holds less than n times one meeting's bits at every n ≥ 2 (by hand 0.02214 against 0.02225 at n = 2,
0.52 against 0.71 at n = 64), and is within 10⁻⁶ of 1 bit at n = 1,024.
- **Kill KX2:** any fails.

**X3. The photon's overlap.** g(x) by quadrature of the pattern against the closed form, to 10⁻³⁰ at x = 0.01 to 20;
g = 1 − x²/5 + 3x⁴/280 to 10⁻⁸ at x = 0.1; first zero at d/λ = 0.437 ± 0.001; the largest |g| past it 0.335 ± 0.003
at d/λ = 0.68 ± 0.01. Poisson: the sum over n equals exp(−n̄(1 − g cos x)) to 10⁻³⁰; per photon 0.0965, 0.4036,
0.5668 (± 0.0005) at d/λ = 0.06, 0.13, 0.16.
- **Kill KX3:** any fails.

**X4. One event, two writes.** Draw the emitted photon's direction from the pattern (seeded, 10⁶ draws at each x):
the mean of the pair's turned relation, e^(i(1 − u)x), equals e^(ix)·g(x) within 4 standard errors in each of its two
parts at x = 0.3, 1, 2.744, 4.25, and the variance of the kick (1 − u)k₀ about its mean is (2/5)k₀² within 4 standard
errors. For Cauchy kicks of scale γ: contrast e^(−γd) by quadrature to 10⁻¹⁵, and n kicks at d equal one at nd. For
the dipole's kicks, gⁿ(x) against the Gaussian exp(−n x²/5) of the same variance: within 10⁻³ at n = 8, x = 0.3,
and 5 to 10% under it at n = 8, x = 1 (by hand 0.1861 against 0.2019).
- **Kill KX4:** any fails.

Measured part (`runs/dch/dch_data.py`; the plotted points recovered from the e-prints' figure files where those are
drawings; a figure that is a picture is recorded as not testable from the e-print, with no kill).

**K1. Many photons, nothing fitted** (Kokorowski Fig. 4). C = exp(−½ κ′² d²) with κ′ = 2.53 k₀ and 1.87 k₀ from the
paper's stated n̄, σ_n and κ_d.
- The level start: fit ln C = −A·(d/λ)^m to each series; m is 2 within 0.3. (First power would be Cauchy kicks.)
- The size: κ′ fitted through the origin on ln C against d² is within 10% of 2.53 k₀ and 1.87 k₀. Not blind: the
  paper's own fits, seen, are 5.5% and 8.6% under these.
- **Kill KK1:** either fails for either series.

**K2. Each photon the same factor** (Kokorowski Fig. 3; C against n̄ at d/λ = 0.06, 0.13, 0.16). The curve is
ln C = (ln of the sum in (d) with σ_n² = r·n̄) × 1/(1 + κ²/κ_d²), κ² = n̄(2/5 + r)k₀². r is not stated for this
figure; the envelope is r from 0.675 to 1.51 (the paper's two stated pairs).
- At least three quarters of each series' points lie inside the envelope widened by twice the point's bar (by 0.03
  in C where no bar is drawn).
- The ratio of the first-half slopes of ln C against n̄ (points with n̄ up to the series' median): 0.13 over 0.06
  between 4.0 and 4.9; 0.16 over 0.06 between 5.6 and 7.4. (The square of the separations gives 4.69 and 7.11;
  Poisson, exactly, 4.18 and 5.88.)
- **Kill KK2:** either fails.

**K3. A few photons, and the part that met none** (Kokorowski Fig. 2; |β| against d/λ for five n̄). One number is
fitted for each series, σ_n, with n̄ the caption's; this is a fit and is said to be one.
- With it, at least 80% of each series' points lie within the larger of twice the bar and 0.05 of the curve, and the
  fitted σ_n²/n̄ is between 0.4 and 2.5.
- The floor: the mean of the n̄ = 0.9 series' points at d/λ ≥ 1.0 is between 0.25 and 0.45 (the share that
  scattered no photon; Poisson gives 0.407).
- Reported, no kill: the same points against Poisson with nothing fitted; against a whole write for every photon
  (C = the share that scattered none, at every d > 0); and the record's bits a photon holds at each separation.
- **Kill KK3:** either of the first two fails.

**H1. Each collision a whole write** (Hornberger Fig. 2; visibility against methane pressure).
- ln V is a line in p: with a term in p² added to the fit, that term's size at the largest pressure plotted is under
  15% of the line's.
- The fitted p₀ is within 25% of 0.957·10⁻⁶ mbar, and V at zero pressure is at most 0.45.
- **Kill KH1:** either fails.

**H2. Other gases** (Hornberger Fig. 3). p₀ for each gas plotted, from the same formula and the paper's C₆, with the
molecular speed 117 m/s (the figure's own speed is not stated in the text; if the figure or caption gives another,
that one is used and the change recorded).
- At least three quarters of the gases' measured p₀ are within 30% of the formula's.
- **Kill KH2:** fails.

**R. Reported, no prediction.** ZNO's ion read in meetings: a contrast of 0.816 after 960 s is at most 0.204 of a
whole write's worth, Σ(−ln h_i), over every meeting in that time. The bits of record per unit of contrast lost at
each of Kokorowski's separations.

## Known beforehand

Decoherence by scattering (Joos and Zeh 1985; Gallis and Fleming 1990; Zurek 1991; Tegmark 1993); the single photon's
decoherence function measured (Pfau et al. 1994; Chapman et al. 1995, with the lost contrast regained by selecting on
the photon); which-way knowledge and visibility (Wootters and Zurek 1979; Greenberger and Yasin 1988; Englert 1996),
already in the series as WVP's 2hv; the kick and the which-path pictures as one (Stern, Aharonov and Imry 1990); the
best read of two states (Helstrom 1976). Kokorowski et al. and Hornberger et al. test their own theory on these very
figures, and report agreement. So every prediction above that is the papers' own is expected to hold, and the run is a
reproduction. These references are from memory but for the two e-prints read.

## What is not claimed

- Not that the hypothesis predicts anything decoherence theory does not. It is that theory, read as writes.
- Not that a meeting is a write in a sense beyond the pair's contrast with the third party not looked at. Chapman et
  al. regained the contrast by selecting on the photon; whether a record that is never read is a write is R1319's
  question and stays open.
- Nothing about a tick, a decay (R1435), or gravity.
- The points are recovered from drawings, to the drawings' precision, not from the authors' tables.

## Runs
