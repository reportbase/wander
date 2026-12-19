# ERA: what a later read of the record does to the pair

*Plan, predictions and kills written 19 December 2026, before the run's scripts and before any measured point of the
papers below was read (Claude; Tom: "what's next", then, to the proposal of this test, "Write ERA plan"). The code was
checked free first (no `plans/era-plan.md`, no `runs/era/`; ERA stands in SPN only as the name of this test, kept
for it since QND). Nothing above the "Runs" line is edited after a run. It is a test under R1696: it puts one cycle
through a measured play, a pair met by a third party that is read afterwards, and measures what the later read
holds, what it gives back to the pair and what is paid.*

*Declared beforehand, so the predictions are read fairly.*
- Two papers are used. Schwindt, Kwiat and Englert (1999), "Quantitative wave-particle duality and non-erasing
  quantum erasure", *Physical Review A* 60, 4285, arXiv quant-ph/9908072 (its source: `DUALITY.TEX` and four
  PostScript figures). Ma, Kofler, Qarry, Tetik, Scheidl, Ursin, Ramelow, Herbst, Ratschbacher, Fedrizzi, Jennewein
  and Zeilinger (2013), "Quantum erasure with causally disconnected choice", *PNAS* 110, 1221, arXiv 1206.6578 (its
  source: a TeX file and seven PDF figures).
- Read of Schwindt et al.: the whole TeX, so every number the authors state. Seen: the mean of V² + K² over the
  pure-state points, 0.976 ± 0.017; 0.998 at the least visibility; "V > 4.4% even though L > 99.9%"; the empty
  interferometer's visibility, about 98%; the mixed input's V² + K² = 0.003 ± 0.001 against the authors' 0.017 ±
  0.003, and its 4% left-over polarization; the purity 0.65 ± 0.01 of Fig. 3b; the settings of Fig. 4 (wave plate at
  45° and 10° on a pure input; 45° on a mixed one; 22.5° on one a third pure); the authors' formula for the
  analyser angles of no visibility; their theory, V² + D² = 2Tr(ρ²) − 1. No figure file was opened.
- Read of Ma et al.: the captions of Figs. 3 and 4, the two paragraphs of results and the supplement's paragraph on
  the inequality. Seen: P(a|V) = 0.023(5), P(b|V) = 0.978(5), I = 0.955(7) with the choice on the ways; P(a|R) =
  0.521(16), P(b|R) = 0.478(16), I = 0.077(22) and visibility 0.951(18) with the other choice; the correction
  factors 0.97 and 0.95 and their sources; the authors' curve V = 0.95·√(1 − (I/0.97)²). No figure file was opened.
- So the predictions on stated numbers (S1 to S3) are not blind, and the predictions on the figures' points (M1 to
  M4) are blind to the points and not to the authors' theory curves, which are the same arithmetic.
- Two more e-prints were downloaded in the session that proposed this (Kim, Yu, Kulik, Shih and Scully 2000,
  quant-ph/9903047; Walborn, Terra Cunha, Pádua and Monken 2002, quant-ph/0106078). Only their file lists were
  seen. They are not used here.
- Arithmetic done by machine before this plan (scratch, floating point, not recorded as a run): every identity of
  X1 to X5 below on 2,000 to 3,000 random cases, the worst difference 2·10⁻¹⁴; a first form of X4 failed (the
  mixture's second state was reflected with the wrong sign) and was put right before anything was written here; the
  table under "Sizes". In the session that proposed the test: X1 and X2 in fractions on five cases.
- draw's labs were searched for an earlier answer (eraser, which-way, visibility, interferometer): none. WVP and DUO
  here treat one pair's own arc (the ways unequal from the start); DCH the meeting; neither a later read.
- No band here is sized from a simulation (R1668). The papers give no counts to simulate from: Schwindt et al.
  state rates only as "less than 50,000 s⁻¹", so its bands are set from its stated agreement ("at the percent
  level") and scatter (0.017), by judgment, written below. Ma et al. draw Poisson error bars, which are used.

## The question

DCH measured what a pair loses when a third party meets it: the pair's contrast is multiplied by h, the overlap of
the two states the third party is left in. It called that a write landing in the share 1 − h, and closed with what
it could not say: "nothing here says whether a record never read is a write" (R1435 open; Chapman et al. 1995
regained the contrast by selecting on the photon). QND then followed a write made of many reads and found the
record's gain never faster than the pair's loss.

ERA asks what happens between the meeting and the write. After the meeting the third party holds a relation of its
own (its two states, anchored and turned: h and v itself, R1693). It is then read at K = 2 at some pivot, and its
slot is kept. Four questions:

1. **Did the meeting keep anything?** If the 1 − h were kept at the meeting, no later read could give it back. If
   it stands in the third party's relation until that is read, a later read can.
2. **What does one later read hold, and what does it give back?** One K = 2 read of the third party sorts the pair
   in two halves by the slot kept. How much of the way each half tells, and how much contrast each half has, should
   be set by the pivot alone.
3. **Is the write the knowledge, or the slot?** If a third party that arrives as a mixture carries no knowledge of
   the way, is there anything for the later read to do?
4. **When has the write landed for good?** If the third party meets a fourth before it is read, what can a read of
   the third alone still give back?

All of it is the theory of which-way marking and erasure (Scully and Drühl 1982; Wootters and Zurek 1979; Englert
1996; Björk and Karlsson 1998; Englert and Bergou 2000). The run is a reproduction (R1598). The series' part is the
reading: the later read as the write of this cycle, its pivot as a slope, the arithmetic with no angle, and the
answer to what DCH left open, as far as the two measurements carry it.

## Letters and the model

- **The pair.** One thing on two ways, a and b, in equal parts. Its contrast is the size of its fringes, 0 to 1.
- **The third party.** It leaves the meeting in one of two states, by the way it met, at overlap h (0 ≤ h ≤ 1). The
  two states stand either side of their **midline** at the half-slope tφ, so h = (1 − tφ²)/(1 + tφ²) and what the
  third party alone can tell of the way is D = 2tφ/(1 + tφ²) (DCH's v): h² + D² = 1.
- **The later read.** A K = 2 read of the third party at a **pivot** that stands at the slope τ from the midline.
  The pivot's own pair is c = (1 − τ²)/(1 + τ²) and w = 2τ/(1 + τ²), c² + w² = 1. τ = 0 is the midline; τ = 1 is the
  **corner pivot**, c = 0, where the two states are told apart best.
- **The halves.** The read keeps one of two slots. The pairs whose third party was kept in the first slot are the
  first half, the rest the second. A half has a share p, a contrast V (signed: a half whose fringes are shifted half
  a period has V negative) and a lean P (how unequal its two ways are, 0 to 1).
- **Unsorted**, the pair has the contrast V_u; with a pure third party V_u = h.
- **What the read tells of the way**, K: the shares' sum of the leans, p₁P₁ + p₂P₂ (the guessing rule of Wootters
  and Zurek, as Schwindt et al. measure it). **What it gives back**, E: the shares' sum of the contrasts' sizes,
  p₁|V₁| + p₂|V₂|.
- **A mixed third party.** It arrives in a state of purity s (0 to 1): its state with the weight (1 + s)/2 and the
  state across it with (1 − s)/2, both met the same way (Schwindt et al.: a wave plate on one way).
- **A record met again.** Before it is read, the third party is met by a fourth, which is left in one of two states
  at overlap G by which of the third's two corner slots it met. n such meetings at overlap g give G = gⁿ (DCH).
- **⊞** is the composition x ⊞ y = (x + y)/(1 + xy), and x ⊟ y = (x − y)/(1 − xy). It is not tangent addition (the
  sign below is the other one). For x = (1 − u²)/(1 + u²) and y = (1 − u′²)/(1 + u′²) it is the product of
  the half-slopes: x ⊞ y = (1 − u²u′²)/(1 + u²u′²).
- **In the writer's chart** (angles, V = H declared, marked as the writer's): a half-wave plate at θ from the input
  polarization gives tφ = tan θ, h = cos 2θ, D = sin 2θ; an analyser at χ from the plate's axis gives τ = tan χ,
  c = cos 2χ, w = sin 2χ. A writer's angle is turned to a slope once, on the way in.
- h is a unit relation here (an overlap), as in DCH and QND.

## Worked out before the run

- **X1, the halves lie on the arc.** With a pure third party, the first half has V = (1 − t²)/(1 + t²) and
  P = 2t/(1 + t²), t = tφ·τ: the product of the two half-slopes. So V² + P² = 1 for each half at every pivot, and
  P/V = t ⊕ t, the handover of t. The second half is the same with τ exchanged for 1/τ and the sign of V turned.
- **X2, no later read moves the unsorted pair.** The shares are (1 ± c·h)/2. The halves' contrasts are h ⊞ c and
  h ⊟ c. Their signed sum by share is h, at every pivot: whoever does not hold the record has the pair that DCH
  left, whatever is read later and wherever.
- **X3, what one read tells and gives back.** K = D·w and E = max(|c|, h). At the midline (τ = 0) K = 0 and E = 1:
  both halves have full contrast, one shifted half a period, in shares (1 + h)/2 and (1 − h)/2. At the corner pivot
  K = D, the most, and E = h: nothing is given back. Between them the read falls short of the arc: E² + K² =
  1 − h²w² while |c| ≥ h, and 1 − D²c² while |c| ≤ h. It is on the arc only at the midline, at the corner pivot,
  or when h = 0 (then at every pivot).
- **X4, a mixed third party.** V_u = s·h; the most that can be told is s·D; so V_u² + (sD)² = s². The halves are
  V_u ⊞ c and V_u ⊟ c in shares (1 ± c·V_u)/2, K = s·D·w, E = max(|c|, V_u). At the midline both halves have full
  contrast for every s, s = 0 included, where the third party tells nothing of the way at any pivot. A half's
  contrast is nothing where c = −V_u.
- **X5, a record met again.** With the fourth party at overlap G, the halves are h ⊞ (G·c) and h ⊟ (G·c) in shares
  (1 ± h·G·c)/2: G multiplies the pivot's c. K is unchanged, D·w. E = max(G·|c|, h). At the midline the halves have
  the contrast (h ± G)/(1 ± hG) and no lean, so they lie inside the arc. Once G ≤ h no read of the third party
  alone, at any pivot, gives back anything: E = h. With G = gⁿ that is after n ≥ ln h/ln g further meetings.

## Predictions and kills

The exact part, `runs/era/era.py`, in fractions throughout: the pair and the third (and fourth) party built as a
joint state with rational entries, the read a projection, no root and no transcendental call (R1602, R1697).

- **X1.** For 400 rational pairs (tφ, τ), τ = 0 among them: both halves' V and P as stated, V² + P² = 1, and
  P/V = t ⊕ t. *Kill:* any not equal as fractions.
- **X2.** For the same pairs: the shares, h ⊞ c and h ⊟ c, and the signed sum h. *Kill:* any not equal.
- **X3.** For the same pairs: K = D·w, E = max(|c|, h), and the two forms of the shortfall on their sides of
  |c| = h. *Kill:* any not equal; a pair with 0 < h < 1, τ ≠ 0 and τ ≠ 1 found on the arc.
- **X4.** For 400 rational triples (tφ, τ, s), s = 0 and s = 1 among them: every statement of X4. *Kill:* any not
  equal; a half short of full contrast at the midline.
- **X5.** For 400 rational triples (tφ, τ, G): every statement of X5; for G = gⁿ built as n separate meetings, n =
  1 to 6, the same. *Kill:* any not equal; a pivot with E > h where G ≤ h.

The measured part, `runs/era/era_data.py`. A figure's points are taken from its file: where the file holds them as
coordinates they are taken as written, and where it is a picture a script reads it and the reading's precision is
added to the band. Each paper's axes and settings are taken as it states them. The origin and the sense of an
analyser's angle are fixed by the figure's own labels and by the two settings at which one way is blocked; that is
a choice of chart, recorded, and nothing else is fitted. Every predicted contrast of Schwindt et al. is multiplied
by V₀ = 0.98, the empty interferometer's stated visibility; K is not scaled. A point's distance from a curve is the
least over settings within 1° of its stated angle (the plates' setting, assumed). A prediction whose points cannot
be had from the file is recorded "not testable", neither held nor killed.

- **M1, one pair, a pure third party, three reads** (Schwindt Fig. 2; tφ the wave plate's slope).
  - (a) The visibility with the third party not read: V₀·h.
  - (b) K at the corner pivot (the authors' optimal basis): D.
  - (c) K at the pivot that stands at the wave plate's own slope from the midline, τ = tφ (the authors' fixed
    basis): D·w = D².
  - (d) With no setting used: where (b) and (c) are measured at one plate angle, (c) is the square of (b).
  - *Kill:* any of the four with a root-mean-square distance over 0.03, or a point over 0.08.
- **M2, a mixed third party** (Schwindt Fig. 3).
  - (a) s = 0: every V and K under 0.10.
  - (b) s = 0.65: V = V₀·s·h and K = s·D. *Kill:* root-mean-square over 0.03, or a point over 0.08.
  - (c) V² + K² against purity: each point between V₀²s² − 0.05 and s² + 0.05. *Kill:* more than one outside.
- **M3, the halves, as the pivot is moved** (Schwindt Fig. 4; one half measured, its contrast's size).
  - Pure, h = 0 (plate at 45°): V₀·|c|. Pure, plate at 10°: V₀·|h ⊞ c| with h = 0.9397. Mixed, s = 0, plate at
    45°: V₀·|c|. A third pure, plate at 22.5°: V₀·|V_u ⊞ c| with V_u = 0.2357, nothing at c = −0.2357.
  - *Kill:* any series with a root-mean-square distance over 0.05, or a point over 0.12. (A visibility is taken
    from a greatest and a least count, so near nothing it reads high; the wider band is for that and for the steep
    sides of the dips.)
- **M4, the arc as the pivot is moved, the third party a second photon read far away** (Ma Fig. 4; h = 0). With
  x = I/0.97 and y = V/0.95, I the paper's measure of the way and V its visibility, the factors the authors': each
  point lies on x² + y² = 1. In this plan's letters 0.95
  is a G (X5) and 0.97 scales the lean. *Kill:* more than one point farther from the arc than 3 of its own error
  bars (0.05 where a bar cannot be had); any point outside the bare arc I² + V² = 1 by more than 3 bars.

Stated numbers, not blind (seen above):

- **S1.** Schwindt's mean V² + K² over the pure points, 0.976 ± 0.017, against the model's mean over the same plate
  angles, 1 − (1 − V₀²)·mean(h²) (0.980 if the angles are even). *Kill:* farther than 0.017.
- **S2.** Schwindt's "V > 4.4% even though L > 99.9%": the arc allows it, since K = 2L − 1 > 0.998 leaves V up to
  √(1 − 0.998²) = 0.063. *Kill:* 0.044 outside.
- **S3.** Ma's two ends: (0.955/0.97)² + (V/0.95)² ≤ 1 leaves V up to 0.166 where the paper reports no fringes;
  (0.077/0.97)² + (0.951/0.95)² = 1.008, within its bars of 1 (the bar on V alone gives ± 0.038). *Kill:* outside.

Reported only: the bits one later read holds about the way at each pivot; the shortfall E² + K² − 1 at the pivots
Schwindt et al. used; n = ln h/ln g for DCH's measured overlaps.

## Sizes

The model at Schwindt et al.'s settings (scratch, to show the sizes; V₀ = 0.98):

| plate (writer's) | h | V₀·h | D | D² |
| --- | --- | --- | --- | --- |
| 0° | 1 | 0.980 | 0 | 0 |
| 10° | 0.9397 | 0.921 | 0.342 | 0.117 |
| 22.5° | 0.7071 | 0.693 | 0.707 | 0.500 |
| 30° | 0.5 | 0.490 | 0.866 | 0.750 |
| 45° | 0 | 0 | 1 | 1 |

A half's contrast (before V₀) with the pivot at 0°, 15°, …, 90° from the midline (writer's):

| series | 0° | 15° | 30° | 45° | 60° | 75° | 90° | nothing at |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pure, plate 45° | 1 | 0.866 | 0.5 | 0 | 0.5 | 0.866 | 1 | ± 45° |
| pure, plate 10° | 1 | 0.996 | 0.979 | 0.940 | 0.829 | 0.396 | 1 | ± 80° |
| mixed, plate 45° | 1 | 0.866 | 0.5 | 0 | 0.5 | 0.866 | 1 | ± 45° |
| a third pure, plate 22.5° | 1 | 0.915 | 0.658 | 0.236 | 0.300 | 0.792 | 1 | ± 51.82° |

## What it would show

If nothing is killed: the meeting keeps nothing by itself. What the pair lost stands in the third party's relation
until that is read, and one K = 2 read then sorts the pair, each half on the arc, by a slope that is the product of
the meeting's and the pivot's. The pivot sets what the write is: at the midline it gives every pair its contrast
back and tells nothing; at the corner it tells the most and gives nothing back; anywhere else it falls short of
both. For whoever does not hold the kept slot nothing changes at any pivot, so DCH's share 1 − h stands for the
unsorted pair and is settled only in the sorting. A mixed third party is sorted as well as a pure one, so the write
is the slot kept and not the knowledge. And a record met again gives back less, by DCH's own product, until
nothing: that is where the write has landed for a holder of the third party alone.

It would not show: that a record never read by anything is or is not a write (every record here is read; R1435
stays open at that point); anything about the order in time of the two reads beyond Ma et al.'s own statement of
it; a tick; the Cauchy's slots (K = 2 throughout); or the handover's route. The halves' composition law is stated
as arithmetic; nothing is claimed from its form.

## Runs

### Run 1 (19 Dec 2026; exact part `python3 runs/era/era.py`, output `runs/era/run1.txt`, 0.5 s, executed twice;
measured part `python3 -I runs/era/era_data.py <quant-ph/9908072's files> <1206.6578's files>`, output
`runs/era/run1-data.txt`, under a second, executed four times: see "Faults")

**Killed: X1 (the sign in its sentence on the second half) and M1d.** X2 to X5, M1a to M1c, M2, M3, M4 and S1 to S3
held; nothing was "not testable".

- **X1 killed, on a sign in its second sentence.** The first half held in all 400 pairs: V = (1 − t²)/(1 + t²), P =
  2t/(1 + t²) at t = tφ·τ, V² + P² = 1 and P/V = t ⊕ t, equal as fractions. The second half, "the same with τ exchanged
  for 1/τ and the sign of V turned", is not equal in any of the 386 pairs that have one. What the fractions give is the
  first half at the pivot −1/τ: the contrast (1 − t′²)/(1 + t′²) with its sign unturned and the lean −2t′/(1 + t′²), t′
  = tφ/τ; it is the lean's sign that turns. That form is equal in 386 of 386, on the arc, and it is what X2's h ⊟ c
  already said. A fault of the plan's wording, found by the run; the sizes were right.
- **X2 held.** 400 of 400: the shares (1 ± c·h)/2, the halves h ⊞ c and h ⊟ c, and their signed sum by share h, the
  unsorted pair's own contrast, at every pivot.
- **X3 held.** 400 of 400: K = D·w, E = max(|c|, h), E² + K² = 1 − h²w² while |c| ≥ h and 1 − D²c² while |c| ≤ h. On
  the arc in 129 cases, every one with τ = 0, τ = 1, h = 0 or h = 1; none with 0 < h < 1 and τ neither.
- **X4 held.** 400 triples (s = 0 in 75, s = 1 in 66): V_u = s·h, V_u² + (sD)² = s², the halves V_u ⊞ c and V_u ⊟ c in
  shares (1 ± c·V_u)/2, K = s·D·w, E = max(|c|, V_u); at the midline (28 cases) no half short of full contrast; where c
  = −V_u (4 cases) the half's contrast nothing. "The most that can be told" was checked among reads at a pivot only
  (s·D at the corner pivot); no wider class of reads was tried.
- **X5 held.** One meeting, 400 triples (tφ, τ, u), the fourth party's states (1, ±u) and G = (1 − u²)/(1 + u²), G = 0
  in 69 and G = 1 in 76: the halves h ⊞ (G·c) and h ⊟ (G·c), the shares (1 ± h·G·c)/2, K = D·w, E = max(G·|c|, h), the
  unsorted pair still at h; at the midline no lean and both halves inside the arc (15 of 15 with G < 1 and 0 < h < 1);
  G ≤ h in 206, a pivot giving back more than h in none. n separate meetings, each carried as its own party (2ⁿ terms),
  n = 1 to 6, 40 triples each: 240 of 240 with G = gⁿ. The triples are (tφ, τ, u), not (tφ, τ, G): a G that is not of
  the form (1 − u²)/(1 + u²) with u a fraction was not built.
- **M1a held** (Schwindt Fig. 2, seven plate settings; the reading's precision 0.002). The unread pair's contrast
  against 0.98·h: 0.980, 0.947, 0.843, 0.690, 0.475, 0.242, 0.045 against 0.980, 0.947, 0.849, 0.693, 0.490, 0.253, 0;
  distance rms 0.0041, worst 0.0109 (at the stated settings 0.0186 and 0.0451).
- **M1b held.** K at the corner pivot against D: 0.013, 0.260, 0.495, 0.707, 0.869, 0.967, 0.998 against 0, 0.259,
  0.500, 0.707, 0.866, 0.966, 1; rms 0.0007, worst 0.0018 (at the stated settings 0.0055 and 0.0131).
- **M1c held, by the allowance alone.** K at the pivot τ = tφ against D²: 0.040, 0.036, 0.214, 0.448, 0.715, 0.917,
  0.995 against 0, 0.067, 0.250, 0.500, 0.750, 0.933, 1; rms 0.0175, worst 0.0392 within the 1° allowed on a plate's
  setting; at the stated settings 0.0343 and 0.0526, which would not have held.
- **M1d killed.** With no setting used, K(τ = tφ) − K(corner)²: +0.040, −0.032, −0.031, −0.052, −0.041, −0.018, −0.000;
  rms 0.0344 against the band 0.030 (0.032 with the reading's precision), worst 0.0516 (band 0.080). The fixed-basis
  points sit under the square at five of the seven settings, and past their own bars at three (bars ±0.002, ±0.014,
  ±0.012 at 7.5°, 15°, 22.5°; ±0.101, ±0.032 at 30°, 37.5°). Worked after the verdict, and no verdict: with K = D·w,
  the w of the pivot the fixed basis stood at is K(τ = tφ)/K(corner) = 0.137, 0.432, 0.634, 0.822, 0.948 against 0.260,
  0.495, 0.707, 0.869, 0.967 if it stood at τ = tφ; as a writer's angle the pivot would be 3.6°, 2.1°, 2.8°, 2.5°, 1.8°
  off. Not established: the paper gives no account of its fixed-basis points, and its own dotted curve was not found in
  the file as a path and was not read.
- **M2a held** (Fig. 3a, s = 0). K: 0.036, 0.029, 0.029, 0.033, 0.041, 0.047, 0.052. The visibility's marks are not
  shapes the reader finds in this panel; V was had from the circles (V² + K²: 0.0026, 0.0026, 0.0026, 0.0010, 0.0026,
  0.0026, 0.0042) and the diamonds: 0.036, 0.042, 0.042, 0.000, 0.031, 0.019, 0.039. All under 0.10.
- **M2b held** (Fig. 3b, s = 0.65). V against 0.98·s·h: 0.628, 0.615, 0.540, 0.445, 0.289, 0.161, 0.044 against 0.637,
  0.615, 0.552, 0.450, 0.319, 0.165, 0; rms 0.0097, worst 0.0219 (stated settings 0.0209, 0.0442). K against s·D:
  0.033, 0.174, 0.323, 0.440, 0.524, 0.590, 0.639 against 0, 0.168, 0.325, 0.460, 0.563, 0.628, 0.650; rms 0.0169,
  worst 0.0318 (stated settings 0.0257, 0.0393). K sits under s·D at the four largest settings.
- **M2c held** (Fig. 3c). Nine points, s read from the circles' own places (0.007, 0.012, 0.041, 0.282, 0.334, 0.652,
  0.844, 1, 1): V² + K² = 0.001, 0.003, 0.003, 0.084, 0.101, 0.389, 0.650, 0.974, 0.995 against s² = 0, 0, 0.002,
  0.080, 0.111, 0.425, 0.712, 1, 1; none outside its band. Every point past s = 0.3 is under s².
- **M3 held** (Fig. 4; 80 points in four series; distance rms and worst within the 1° allowed, and at the stated
  settings). Pure, plate at 45°, 13 points, against 0.98·|c|: 0.0052 and 0.0114 (0.0239, 0.0456). Pure, plate at 10°,
  31 points, against 0.98·|h ⊞ c|: 0.0123 and 0.0435 (0.0489, 0.1525: at the stated settings the worst point, on a
  dip's side, would be outside its band). Mixed (s = 0), plate at 45°, 13 points, against 0.98·|c|: 0.0080 and 0.0192
  (0.0267, 0.0534). A third pure, plate at 22.5°, 23 points, against 0.98·|V_u ⊞ c|: 0.0051 and 0.0155 (0.0231,
  0.0493). The least contrasts read stand at +0.03 (0.058) and +19.95 (0.114) with the plate at 10°, the model's
  settings of none 0 and +20; and at −15.67 (0.038) and +60.70 (0.027) with the plate at 22.5°, the model's −15.68 and
  +60.68. The fully mixed series reads 0.981 and 0.975 at its midline and across it, against 0.98.
- **M4 held** (Ma Fig. 4; ten points, the scale from six ticks an axis, even to 0.0002). (I, V) = (0.077, 0.952),
  (0.268, 0.919), (0.429, 0.856), (0.605, 0.740), (0.673, 0.664), (0.830, 0.552), (0.873, 0.428), (0.923, 0.306),
  (0.951, 0.188), (0.973, 0.020); (I/0.97)² + (V/0.95)² = 1.010, 1.011, 1.007, 0.997, 0.971, 1.070, 1.013, 1.009,
  1.001, 1.007; off the arc by 0.26, 0.22, 0.11, 0.05, 0.38, 0.99, 0.21, 0.18, 0.02, 0.07 of each point's own bars,
  none past 3. I² + V² runs 0.895 to 0.994, none outside the bare arc. The last point has no bar on V in the file (0.05
  taken, as the plan says). The figure's last point stands at I = 0.973; the text's 0.955(7) is not that point.
- **S1, S2, S3 held** (not blind). S1: the model's mean over the seven plate settings 0.9802 against the paper's 0.976
  ± 0.017 (the circles read from Fig. 2 average 0.9748). S2: K > 0.998 leaves V up to 0.0632; the paper's 0.044, and
  0.045 read at 45°. S3: with I = 0.955 the scaled arc leaves V up to 0.166; (0.077/0.97)² + (0.951/0.95)² = 1.0084,
  the bar on V giving ± 0.038.
- **Reported only.** One later read of a pure third party, in fractions and then floats (the logarithm the writer's):
  at tφ = 1/2 (h = 0.6, D = 0.8) it holds 0, 0.159, 0.433, 0.531 bits about the way at τ = 0, 1/4, 1/2, 1, telling K =
  0, 0.376, 0.640, 0.800 and giving back E = 1, 0.882, 0.600, 0.600; E² + K² = 1, 0.920, 0.770, 1. At h = 0 a read at
  the corner pivot holds the whole bit. The shortfall at Fig. 2's pivot τ = tφ is −h²D²: 0, −0.062, −0.188, −0.250,
  −0.188, −0.062, 0 at the seven plate settings; over Fig. 4's pivots it is greatest where |c| = h, −0.103 with the
  plate at 10° and −0.250 at 22.5°. The further meetings after which a record met again gives nothing back, n = ln h/ln
  g, for DCH's overlap for each photon (g = 0.9035, 0.5964, 0.4332 at d/λ = 0.06, 0.13, 0.16): 0.61, 0.12, 0.07 at h =
  0.9397; 3.42, 0.67, 0.41 at h = 0.7071; 13.33, 2.62, 1.62 at h = 0.2588. Found by multiplying, with no logarithm: g =
  4/5 against h = 3/5 takes 3 meetings, g = 15/17 against h = 3/5 takes 5.

**Choices made at the run.**

- The chart of Fig. 4. The analyser's angle on the figure's axis is taken from the setting that blocks one way (0; ±90
  blocks the other), and the midline, the plate's own axis, stands at 90° + the plate's angle on it. The sense was
  fixed with the points in view, by the second setting of no contrast (+20 with the plate at 10°; −15.7 and +60.7 with
  the plate at 22.5°); the other sense puts them at −20 and elsewhere. The plan allowed this choice of chart and
  nothing else was fitted.
- Panel (a) of Fig. 4 has its points 0.65° to 0.77° off its own ticks (its ticks are spaced 31.62 where the other
  panels' are 31.82). Its origin was set by the circles, which are at the 15° settings (a mean shift of 0.713°). As
  drawn, with no shift: the plate at 45° has rms 0.0052 and worst 0.0139, the plate at 10° has 0.0045 and 0.0169; M3
  holds either way, and the triangles lie nearer the curve as drawn.
- Fig. 2's visibility has no marker shape of its own: its crosses are its error bars, and the middle of each bar was
  taken. A marker's middle and its bar's middle differ by 0.0013 at most; with the ticks' departure from an even scale
  (0.0007) that is the reading's precision, 0.002, added to the bands as the plan says of a reading. It changes no
  verdict.
- Fig. 3b holds a circle at (20.10°, 0.490) with no error bar, off the grid of plate settings. It was left out.
- Ma's points: a bar is the half-length between a point's two caps; "3 of its own error bars" was taken as three times
  the bars carried to the distance from the arc, √((x·σ_I/0.97)² + (y·σ_V/0.95)²)/r, a choice made at the run.
- The files were explored in scratch to write the readers (shapes counted, coordinates listed), so every point was seen
  before the comparisons were coded. The curves, V₀, the allowance and the bands were in the merged plan.

**Faults.**

- The exact part was executed twice. The first printing gave the second half's count a wrong denominator ("386 of 340")
  and two rows of the reported table twice; the tests and their results were the same.
- The measured part was executed four times. The first stopped at Ma's figure: the reader did not take a PDF rectangle
  for a path, so it found no squares; after that the script was tidied and the two reported tables added. Schwindt's
  verdicts were the same in every execution.
- Ma's Figure 4 was also drawn as a bitmap in scratch and looked at, to see what the file holds, before its paths were
  read.

**What run 1 shows.** A reproduction (R1598) of which-way marking and erasure on two measured plays. The meeting is the
loss: the pair's own contrast is h whether the third party is read or not, at whatever pivot, and a later K = 2 read
sorts the pair into halves on the arc at the product of the two half-slopes. A read at the midline tells nothing of the
way and gives everything back, as two halves half a period apart; a read at the corner pivot tells the most and gives
nothing back; between them one read falls short of the arc. A mixed third party, which tells nothing, is sorted as well
as a pure one (Fig. 4b). Measured to an rms of 0.001 to 0.017 on Schwindt's figures within the plan's allowance, and
within one error bar on Ma's ten points.

**What it does not show.** Whether a record never read is a write: X2 says the unsorted pair is the same either way, so
nothing measured on the pair alone can tell, and R1435 stays open at that point. X2's signed sum was not measured (one
half is measured in Fig. 4, and the unread pair in Figs. 2 and 3). X5, a record met again, was not measured at all. M1d
is killed and not explained. M1c and the plate-at-10° series hold only with the 1° allowed on a setting. Nothing here
bears on the order in time of the two reads, on a tick, on the Cauchy's slots (K = 2 throughout) or on the handover's
route. `npm test` was not run.
