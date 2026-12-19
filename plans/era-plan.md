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
