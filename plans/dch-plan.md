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

### Run 1 (19 Dec 2026; exact part `python3 runs/dch/dch.py`, output `runs/dch/run1.txt`, 5 s, the first and only
attempt; measured part `python3 -I runs/dch/dch_data.py <Kokorowski's figures> <Hornberger's figures>`, output
`runs/dch/run1-data.txt`, 30 s, executed twice: see "The script's fault")

**Killed: K2 (its envelope, at d/λ = 0.06), K3 (its fits), H2.** X1 to X4, K1 and H1 held.

- **X1 held.** At the twelve Pythagorean slopes, in fractions: the pair's reduced contrast is h, C² + D² = 1, and the
  mixture of (b) leaves the same reduced state, all exact. At the corner C = 0.70710678 and the record holds 0.39912396
  bits. At s = 1/1024 the bits for each unit of contrast lost are 1.44269493, 1.15·10⁻⁷ under 1/ln 2 (1.3627 at s = 1,
  1.4162 at ½, 1.4354 at ¼, 1.4422 at 1/16).
- **X2 held.** At s = 1/8 the joint state of the pair and n third parties, built for n = 1 to 10 (1,024 amplitudes a
  path at n = 10), has contrast hⁿ to 8·10⁻⁴¹. One meeting's record holds 0.011126 bits; n meetings hold less than n
  times that at every n from 2 to 64 (0.022138 against 0.022253 at n = 2; 0.5204 against 0.7121 at n = 64, the contrast
  then 0.6089), and 1 − 8.4·10⁻⁷ bits at n = 1,024.
- **X3 held.** g by quadrature of the pattern against the closed form: 1.5·10⁻³⁷ at worst, x = 0.01 to 20; the series
  to 2.7·10⁻¹⁰ at x = 0.1; first zero at x = 2.74370727, d/λ = 0.43667; the largest |g| past it 0.33548 at d/λ =
  0.6737. The Poisson sum against its closed form: 1.2·10⁻⁴¹. For each photon 0.096451, 0.403585, 0.566760 at d/λ =
  0.06, 0.13, 0.16.
- **X4 held.** 10⁶ seeded kicks from the pattern at each x: the mean of e^(i(1 − u)x) is e^(ix)·g(x) within 1.13
  standard errors in each part at x = 0.3, 1, 2.744, 4.25; the kick's variance 0.39977 k₀² (0.74 standard errors under
  2/5). Cauchy kicks: e^(−γd) by quadrature to 1.2·10⁻⁴¹ at d = 0.001 to 30, and eight kicks at 0.1 equal one at 0.8 to
  6·10⁻⁴². The dipole's g⁸ against the Gaussian of the same variance: 0.000525 under it at x = 0.3, 7.81% under it at x
  = 1 (0.186134 against 0.201897). The level start: (1 − |g|)/(x²/5) = 0.999995, 0.99946, 0.99519 at x = 0.01, 0.1,
  0.3.
- **K1 held** (Kokorowski Fig. 4; nothing fitted to set the prediction). Open circles (n̄ = 8.1, σ_n = 3.5; κ′ from the
  paper's stated numbers 2.5287 k₀), the six points with contrast at least 0.1: the power m = 1.891 ± 0.095, κ′ = 2.388
  ± 0.036 k₀, 5.55% under. Filled circles (n̄ = 4.8, σ_n = 1.8; 1.8711 k₀), nine points: m = 1.991 ± 0.112, κ′ = 1.770
  ± 0.035 k₀, 5.38% under. Reported, with the floor's threshold at 0.05, 0.15, 0.20 and with the fit made on the
  contrast itself over every point: m from 1.86 to 1.99, κ′ from 5.4% to 7.0% under. The paper's own fits, seen
  beforehand, are 2.39(5) and 1.71(5).
- **K2 killed, on its envelope at d/λ = 0.06** (Kokorowski Fig. 3). Inside the envelope widened by twice the bar: 5 of
  8 at d/λ = 0.06 (under three quarters), 10 of 10 at 0.13, 6 of 7 at 0.16. The three points out are those past seven
  photons, and they lie below the envelope, toward Poisson: 0.581, 0.563, 0.422 at n̄ = 7.2, 8.5, 11.5 against
  envelopes 0.660 to 0.726, 0.636 to 0.704, 0.597 to 0.663 and Poisson's 0.499, 0.442, 0.329. The ratios of the
  first-half slopes held: 4.047 for 0.13 over 0.06 (the band 4.0 to 4.9) and 7.264 for 0.16 over 0.06 (5.6 to 7.4); the
  slopes themselves −0.0758, −0.3066, −0.5503 a photon, 0.79, 0.76 and 0.97 of Poisson's. Reported: weighted by the
  bars 4.091 and 7.241; with an intercept 4.013 and 6.492; over every point 3.219 and 6.651, the first of which is
  outside its band.
- **K3 killed, on its fits** (Kokorowski Fig. 2; four series in the file, 26 points each past d = 0; n̄ the caption's,
  σ_n fitted). n̄ = 0.9: σ_n²/n̄ = 0.729, 19 of 26 points within 0.05 of the curve (0.731, under 0.80), rms 0.042. n̄ =
  1.4: σ_n²/n̄ = 0.120 (under the band's 0.4), 24 of 26. n̄ = 1.8: 0.288 (under), 25 of 26. n̄ = 2.6: 0.420, 26 of 26;
  this series alone held. The floor held: the mean of the n̄ = 0.9 series' seven points at d/λ ≥ 1.0 is 0.2893 (the
  band 0.25 to 0.45; Poisson's share that scattered none is 0.407). Reported: Poisson with nothing fitted is within
  0.05 at 7, 2, 4 and 13 of 26 points (rms 0.107, 0.128, 0.109, 0.061); a whole write for every photon has rms 0.176,
  0.231, 0.218, 0.197, and on the five points nearer than d/λ = 0.3 it has rms 0.32, 0.47, 0.46, 0.44 where the fitted
  form has 0.017, 0.033, 0.020, 0.019. The file's single-photon curve touches zero at d/λ = 0.4369 (g's first zero
  0.4367). One photon's record holds 0.033 bits at d/λ = 0.054, 0.42 at 0.208, 0.986 at 0.411, 0.81 at 0.675.
- **H1 held** (Hornberger Fig. 2; 17 points). ln V is a line in p: with a term in p² added, that term at the largest
  pressure plotted (2.376·10⁻⁶ mbar) is 0.147 of the line's, under the 0.15 allowed by 0.003; the term is −0.073 ±
  0.102, within its error of none. p₀ = 0.810 ± 0.029·10⁻⁶ mbar, 15.4% under the formula's 0.9575; V at zero pressure
  0.388 (the paper's 0.41); χ² 8.1 on 15. Reported: unweighted, p₀ = 0.819, V₀ = 0.378, and the p² term 0.200 of the
  line's, which would not have held. The visibility falls from 38.8% to 2.1% across the plot, 2.93 mean collisions.
- **H2 killed** (Hornberger Fig. 3; nine gases with a C₆ in the paper's table). Measured p₀ over the formula's: H₂
  0.501, D₂ 0.702, He 0.652, CH₄ 0.845, Ne 0.698, Ar 0.752, Kr 0.860, Xe 0.747, N₂ 0.852: every one under 1, and 6 of 9
  within 30% (0.667, under three quarters). The formula's σ_eff agrees with the figure's own at every gas to between
  0.2% and 1.2%. The paper's own plotted theory is 0.80 to 0.85 of the formula's p₀ at every gas; the measured over
  that plotted theory is 0.626 for H₂ and 0.77 to 1.04 for the other eight.
- **R.** ZNO's ion: −ln 0.8158 = 0.2036 of a whole write's worth, at most, over every meeting in 960 s. One photon at
  Kokorowski's separations: |g| = 0.9718, 0.8713, 0.8085 at d/λ = 0.06, 0.13, 0.16, slopes 0.243, 0.563, 0.728, bits
  0.0405, 0.1815, 0.2667, and 1.436, 1.410, 1.393 bits for each unit of contrast lost (1/ln 2 = 1.4427 at home).

**The sources.** arXiv e-print sources, fetched 19 Dec 2026 (the e-prints' licence is arXiv's non-exclusive licence to
distribute; nothing of them is committed): quant-ph/0009044, sha256
`758a29cb139a55e4c5d0c00da64ecaf53b768f20b365cf9f11557beb73bed3fb`, its `figure2.eps`
`0f4e4d971a32bb5ef2158569e533add0e8881ead0e72eae6d8a5da212e284d80`, `figure3.eps`
`485b2c0acad7e68ef40d3b43eb7ff20601bd1ace42a6736e109e1426008656ba`, `figure4.eps`
`a85b2073c180fbd505206c109711386449cc4c7702c7f5c9ec7f7cf5f7b3161d`; quant-ph/0303093, sha256
`d4325a9dbe4d6e225bc90b2e670e5e35f21bb8d0893a38679ae9721c13697e6a`, its `fig2.eps`
`6b5c170322c909b961f45710ff09e96c2bd9379d67363ac4c7dfb862d541ce76`, `fig3.eps`
`3c53dd95c885809ea8233a7a1205646b4ee523b3e3bb7a98afbe03e9e035f6af`. All five figures are drawings, so every measured
prediction was testable; the script checks each file's sha256.

**Seen before the measured predictions were evaluated.** The figures were opened only after the plan was merged, but
working out their axes and markers meant seeing points in numbers before the script was written, and the choices below
were made after that. Seen so: Fig. 4's open circles to d/λ = 0.19 beside the prediction's curve (the points a little
above it, and a floor of 0.03 to 0.06 in both series); Fig. 2's four series whole, with the n̄ = 0.9 series' floor near
0.29; Fig. 3's point positions in n̄; Hornberger Fig. 2's first and last points (37% and 2.5%, a p₀ near 0.87 from
those two alone); Hornberger Fig. 3's methane point (0.81) and the paper's plotted theory for it (0.79). Hornberger's
Fig. 2 was also redrawn from its outlines and looked at as a picture, to find its axes.

**Choices made on seeing the figures** (each marked CHOICE in the script). Fig. 4: the fits use the points with
contrast at least 0.1, since below that the drawing sits on a floor the form does not have, and are weighted by the
drawn bars; the other thresholds and the fit on the contrast itself are reported beside them. Fig. 3: the point at n̄ =
0 is the normalization and is not counted; the bar is the vertical one; the envelope is the least and greatest of the
curve over 41 values of r; the slope is the least-squares line through the origin, unweighted, since the plan did not
say (the plan's own comparison numbers are rates through the origin). Fig. 2: the series are matched to the caption by
marker (△ 0.9, ◇ 1.4, ○ 1.8, ▽ 2.6), which the order of their floors bears out; the caption's fifth series (n̄ = 8.2,
+) has no markers in the file and is not tested; no bars are drawn, so the allowance is 0.05 throughout; the point at d
= 0 is not counted; σ_n is fitted by least squares on the contrast over a grid of 0.005. Hornberger Fig. 2: the left
axis's labels are outlines, so its scale is read from its six long ticks, whose spacings are log 2 and log 2.5 of one
decade to four figures (1, 2, 5, 10, 20, 50 per cent; the paper's 41% then lies under the top one); the fit is weighted
by the drawn bars. Hornberger Fig. 3: the circles are taken in the file's order, which is the labels' order; the
squares are the paper's theory; air has no C₆ in the table and is not counted; the figure and caption give no molecular
speed, so the text's 117 m/s stands.

**The script's fault.** The first execution (3.8 s) counted the point at d = 0 in three of Fig. 2's four series,
against the script's own stated choice: those markers' centres are 0.01 of a point off the axis and passed a test meant
to drop them. It gave 20 of 27, 25 of 27 and 27 of 27 where the corrected script gives 19 of 26, 24 of 26 and 26 of 26.
No fitted number and no verdict changed; K2, K3 and H2 were killed in both. The committed script and output are the
corrected ones. With the correction, lines marked "added after the first execution, reported only" were added, to see
where the kills come from; they are not predictions and nothing is judged by them:
- Fig. 3: the paper's own theory lines, read from the file, pass within twice the bar of 7 of 8, 8 of 10 and 6 of 7
  points. At d/λ = 0.06 the paper's line is at 0.539 and 0.484 at 8.5 and 11.5 photons, where
  the plan's envelope is 0.636 to 0.704 and 0.597 to 0.663.
- Fig. 2: with both n̄ and σ_n fitted, as the paper did, n̄ comes back as 0.86, 1.26, 1.80, 2.62 beside the caption's
  0.9, 1.4, 1.8, 2.6, with σ_n²/n̄ = 0.67, 0.25, 0.29, 0.41.

**What the run shows.**
- On paper, exactly: for the pair, a meeting that leaves the third party at slope s is a whole write landing with
  chance 1 − h, h = 1/√(1 + s²); the kept weight is the heat; meetings compose as products; the record's bits do not
  add; and the same event is the amount added and the slot kept, the contrast being the kick's characteristic function
  at the separation.
- On Kokorowski's atoms: the contrast against separation has the level start (the second power, 1.89 ± 0.10 and 1.99 ±
  0.11, not the first), at a size within 5.6% of the one worked from the paper's stated photon numbers. The share that
  met no photon is what is left far apart. A whole write for every photon is excluded nearer than 0.3λ by 0.3 to 0.5 in
  contrast. The rates for each photon stand between separations in the ratios predicted.
- On Hornberger's molecules: the visibility is the chance of no collision, a line in ln V against pressure over 2.9
  mean collisions, at a p₀ 15% under the bare formula's.
- The three kills are of sizes the plan set for the apparatus, not for the meeting. K2: the plan's form for the
  detector's acceptance, the ln of the few-photon sum divided by 1 + κ²/κ_d², flattens the curve too much at the
  smallest separation. K3: the photon numbers' spread in the few-photon series is narrower than Poisson's (σ_n²/n̄ from
  0.12 to 0.73), where the plan took its band from the two many-photon pairs (0.675 and 1.51); and one series scatters
  more than 0.05. H2: the bare formula's p₀ is too high at every gas, by about the 15 to 20% that stands between it and
  the paper's own plotted theory, and for H₂ by more than that theory explains.

**What it does not show.**
- That the corrected forms would hold. The paper's own lines and the two-number fits were looked at after the kills; a
  prediction from them would be a new run with its own bands.
- Why the paper's plotted theory is 0.80 to 0.85 of the bare formula. The paper says its line weights by which
  molecules reach the detector; that this is the whole of the difference was not checked. Nor why H₂ stands apart.
- That K1's and H1's verdicts are free of the choices: K1's fits were made after the points had been seen beside the
  curve; H1's p² clause held by 0.003 and would not have held unweighted.
- Anything about whether a record that is never read is a write (R1319), a tick, or a decay (R1435).
- The points are recovered from drawings, to the drawings' precision. The references are from memory but for the two
  e-prints. `npm test` was not run.
