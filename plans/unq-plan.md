# UNQ: only the Cauchy keeps the two routes together

19 Dec 2026. Tom asked: "yes, plan and run the uniqueness proof". This follows HOV (`plans/hov-plan.md`), which proved
one direction: on the Cauchy's face, the two routes of `browse-cycle.html` keep the same slot for every K = 2ⁿ and every
paint. UNQ asks for the converse. If the routes keep the same slot at every K, must the face be the Cauchy's?

The code was checked free first: no `plans/unq-plan.md`, no `runs/unq/`, and no "UNQ" in SPN.

## The question

A face is laid by a law F on the slope line:
- **The law.** F is continuous and strictly increasing, and its median is home. Route B's first read splits at home, so
  the median must be there.
- **The edges.** At K = 2ⁿ, the edges are F's quantiles j/K.
- **The middles.** Each slot's middle is its equal-heat midpoint, F's quantile (2j + 1)/2K, as on the page.
- **What is held.** Route A tips the beams over the paint held in F's slots. Route B reads at K = 2, splitting at home,
  and hands the slots' middles over by h(s) = ½(s − 1/s) between reads.

For which F do the routes keep the same slot for every paint, at one K, and at every K?

## Known beforehand

- **HOV run 1.** On the Cauchy's face, h carries the K face's edges onto the K/2 face's, and the routes agree.
- **The chord's face.** The routes part on the chord's middles from K = 32. That was HOV's P5, killed because it
  predicted K = 128.
- **Classical.** The Cauchy is the one law left unchanged by ½(x − 1/x):
  - Chin, Jung and Markowsky 2019, Lemma 6;
  - Umeno 1998;
  - Aaronson 1978.

  In the angle's chart, h is angle doubling, and the signs of its iterates are the angle's binary digits.

So the "only the Cauchy" direction is a reproduction under R1598. What UNQ adds is the statement in the read's terms, at
finite K: the criterion, the band and the rate. That part has not been searched for and is not claimed new.

## The argument, written before the script

- **U1. The two preimages.** h(x) = y has exactly two roots: x₊ = y + √(1 + y²) > 0 and x₋ = y − √(1 + y²) = −1/x₊.
  - x₊ is the page's far middle mid(y, ∞) = y + r_y.
  - h(−1/x) = h(x), and h(1/s) = −h(s), so the handover respects the exchange up to sign.
- **U2. The edge form is rigid.** Suppose h carries the positive edges of the K face onto the edges of the K/2 face,
  in order, at every level up to K. Start from the K = 2 face: −∞, home, ∞. Each new edge is then the unique positive
  or negative preimage of an edge one level up.
  - So the face's edges are forced, level by level, to be the Cauchy's: the corner 1 at K = 4, √2 ∓ 1 at K = 8, and
    so on.
  - The forced edges are reached by rational operations and the page's one square root, with no angle.
  - Any face whose K = 8 edges differ from √2 ∓ 1 already fails edge carriage at K = 8.
- **U3. The handover's address is the Cauchy's heat fraction, with no π.**
  - **Definition.** Let b_k(s) = 1 if h^(k−1)(s) > 0, else 0, and let A(s) = Σ b_k 2⁻ᵏ.
  - **Claim.** By HOV, the first n bits of A(s) are the index of the Cauchy slot holding s, at K = 2ⁿ. So A is the
    Cauchy's heat fraction from the left horizon, defined by signs alone.
  - **The DHV's name for it.** A(s) = ½ + arctan(s)/π. This is classical: the binary digits of angle doubling. The
    check uses the arctangent; the definition does not.
- **U4. The criterion at one K.** Route B uses only the signs of h's iterates at the middles' places. So it groups the
  slots by the middles' addresses, while route A groups them by their indices. The two agree for every paint exactly
  when every middle's address is its own index, that is, when every middle lies in the Cauchy slot of its own index.
  - **Why the condition suffices.** If every middle is in its slot, the groupings are the same tree, ties included, so
    the routes agree for every paint.
  - **Why a misplaced middle is enough to part them.** The addresses are monotone in j, because F and A are both
    increasing. So if any middle is misplaced, the address map is not the identity. A monotone map of {0, …, K − 1}
    into itself that is not the identity is not one to one, so the two groupings differ, and some paint parts the routes.
    The script searches three-slot paints for that paint.
- **U5. The criterion at every K.** Let G = A∘F⁻¹ on [0, 1].
  - Middle j at K is misplaced exactly when |G(q) − q| ≥ 1/2K, where q = (2j + 1)/2K.
  - If F = A, then G is the identity, and no middle is ever misplaced.
  - If F ≠ A, then |G(u₀) − u₀| = δ > 0 at some u₀. G is continuous, so odd dyadics q near u₀ have |G(q) − q| > δ/2.
    Once 1/2K < δ/2, such a middle is misplaced, and the routes part.

  So **the routes keep the same slot at every K = 2ⁿ for every paint if and only if F is the Cauchy.**
- **U6. The band, and the rate.** Let δ = sup |G(u) − u|.
  - **Bound.** For every K ≤ 1/2δ no middle is misplaced, so the routes agree. This is a theorem.
  - **Prediction.** They first part at K* or 2K*, where K* is the least power of 2 above 1/2δ.
  - So any face near the Cauchy keeps the routes together up to a K set by its distance from the Cauchy. As K grows,
    the band closes on the Cauchy alone.

## The test faces

- **The Cauchy**, as a control. The page's recursion, in mpmath.
- **The chord**, a retrodiction of HOV. Its middles are (2i + 1)/(K − 2i − 1), i counted from home. Its δ is 0.022636,
  at s = 3.19 and its mirror, so 1/2δ = 22.09 and K* = 32. HOV saw 32.
- **The power faces.** σ = 1 ± 2⁻ᵐ, m = 1 to 7. Each lays the Cauchy's face with every edge raised to the power σ.
  - The heat is a hyperbolic secant in ln |s|, of width σ.
  - Every one keeps home, the corner, the horizon and the exchange s ↔ 1/s.
  - None is carried edge onto edge at K = 8.

  δ(σ) = max over s of |arctan(s^σ) − arctan(s)|/π, computed before the run from that formula alone, with no route run.

| σ | δ | 1/2δ | K* |
| --- | --- | --- | --- |
| 1.5 | 0.042351 | 11.81 | 16 |
| 0.5 | 0.071077 | 7.03 | 8 |
| 1.25 | 0.023467 | 21.31 | 32 |
| 0.75 | 0.030195 | 16.56 | 32 |
| 1.125 | 0.012413 | 40.28 | 64 |
| 0.875 | 0.014070 | 35.54 | 64 |
| 1.0625 | 0.006393 | 78.21 | 128 |
| 0.9375 | 0.006806 | 73.47 | 128 |
| 1.03125 | 0.003246 | 154.06 | 256 |
| 0.96875 | 0.003349 | 149.32 | 256 |
| 1.015625 | 0.001635 | 305.75 | 512 |
| 0.984375 | 0.001661 | 301.01 | 512 |
| 1.0078125 | 0.000821 | 609.13 | 1024 |
| 0.9921875 | 0.000827 | 604.39 | 1024 |

For small |σ − 1|, δ ≈ 0.1056 |σ − 1|, the slope at s ≈ 3.32 and its mirror. So 1/2δ ≈ 4.73/|σ − 1|.

## Predictions

- **Q1.** U1's identities reduce to 0 in sympy, with r² = 1 + y² imposed.
- **Q2.**
  - The edges forced by preimages from the K = 2 face equal the page's recursion within 10⁻¹⁰⁰ for K = 4 to 1024, in
    mpmath at 120 digits.
  - Every power face with σ ≠ 1 fails edge carriage at K = 8. Its top edge (√2 + 1)^σ is not sent to 1.
- **Q3.** A(s), computed from 380 sign bits, equals ½ + arctan(s)/π within 2⁻³⁶⁰ at 10,000 points: random rationals over
  ten decades, both signs.
- **Q4.** For every face in the list and every K = 4 to 4096, three conditions hold together or fail together:
  1. some middle is misplaced;
  2. route B's grouping, by addresses taken 30 bits past n, differs from route A's grouping by index;
  3. for K ≤ 64, a three-slot paint is found on which the page's two routes pick different slots.

  Where no middle is misplaced, 2,000 random dense paints give no disagreement, at K ≤ 256.
  - **The Cauchy face** has no misplaced middle at any K up to 4096.
- **Q5.**
  - Each power face first parts at K* or 2K* from the table.
  - None parts before K*, the theorem's bound.
  - The chord first parts at 32.

## Kills

- **KUA.** A Q1 identity is not 0.
- **KUB.** A forced edge differs from the page's by more than 10⁻¹⁰⁰, or a power face with σ ≠ 1 is carried at K = 8.
- **KUC.** A(s) differs from ½ + arctan(s)/π by more than 2⁻³⁶⁰ anywhere.
- **KUD.** Q4's three conditions disagree for some face and K, a dense paint parts routes with no misplaced middle, or
  the Cauchy face has a misplaced middle.
- **KUE.** A power face parts before K*, which breaks the theorem, or after 2K*, which breaks the prediction. Or the
  chord parts anywhere but 32.

KUA to KUD would mean the proof is wrong as stated. KUE before K* would mean U6's bound is wrong. KUE after 2K* would
mean only that the prediction is too tight. Each kill is recorded as it falls.

## Runs

### Run 1 (19 Dec 2026)

The script is `runs/unq/unq.py` and its output `runs/unq/run1.txt`; the sha256 values are in `runs/unq/run1-sha256.txt`.
It used sympy 1.14.0 and mpmath 1.3.0 and took 55 s. **Q1, Q2, Q3 and Q5 held. Q4 was killed (KUD).**

- **Q1 held.** All five identities are 0. So the page's far middle y + r_y is the handover's positive preimage of y,
  and h(1/s) = −h(s).
- **Q2 held.**
  - The edges forced by preimages from the K = 2 face equal the page's recursion within 3.5·10⁻¹²⁰ for K = 4 to 1024.
  - No power face is carried at K = 8 (0 of 14). For example, σ = 1.5 sends (√2 + 1)^σ to 1.742, not to 1.
- **Q3 held.** A(s), computed from 380 sign bits, equals ½ + arctan(s)/π within 4.1·10⁻¹¹⁵ at all 10,000 points.
  The Cauchy's heat fraction is the handover's binary address.
- **Q4 killed (KUD), at one face and one K.** At σ = 0.5, K = 8, four middles are misplaced, yet no three-slot paint
  parts the routes. Route B's grouping is route A's.
  - **The middles' addresses** are 1, 1, 2, 2, 5, 5, 6, 6, against slot indices 0 to 7. Each misplaced middle has
    strayed into its sibling's slot: same pair, same slot of the K/2 face.
  - **What the diagnosis found after the run.** Route B does not stop at n bits. The page reads on, handing over, until
    one node is left, so it separates such a pair by deeper bits, in the right order. A search of every paint on three,
    four or five slots, with integer weights 1 to 7, found none that parts the routes.
  - **Where U4 went wrong.** It argued that a monotone address map that is not the identity is not one to one, and so
    the groupings differ. The first half is true; the second is not.
  - **Everywhere else the three conditions agreed.** At every other face and K, the first misplaced middle came with a
    different grouping, and at K ≤ 64 with a paint that parts the routes on the page's own routes.
  - **The Cauchy face** has no misplaced middle at any K up to 4096.
- **Q5 held.** Every face's first misplaced K was K* or 2K*, and none came before K*.

  | Face | First misplaced K |
  | --- | --- |
  | chord | 32 |
  | σ = 1.5 | 16 |
  | σ = 0.5 | 8 |
  | σ = 1.25, 0.75 | 32 |
  | σ = 1.125, 0.875 | 64 |
  | σ = 1.0625, 0.9375 | 128 |
  | σ = 1.03125, 0.96875 | 256 |
  | σ = 1.015625, 0.984375 | 512 |
  | σ = 1.0078125, 0.9921875 | 1024 |

  Measured by the grouping instead, every face parts at the same K, except σ = 0.5, which first parts at 16 (2K*). That
  is still in the band.

**What run 1 leaves standing.** U5's "every K iff the Cauchy" does not rest on the step that failed. If F ≠ A, the
deviation at some middle eventually exceeds 3/2K. The middle then leaves its own pair's slot of the K/2 face, and the
groupings differ. U6's bound also stands: with no middle misplaced, the routes agree.

What fails is U4's "only if". The criterion at one K is the K/2 face, not the K face: the routes agree at K for every
paint exactly when every middle lies in the Cauchy slot ⌊j/2⌋ of the K/2 face. Run 2 states this and tests it.

### Run 2, the prediction (19 Dec 2026, written before its script)

- **U4′. The corrected criterion.** At K, route A and route B keep the same slot for every paint if and only if every
  middle j lies in the Cauchy slot ⌊j/2⌋ of the K/2 face (call such a middle "out of its pair").
  - **If every middle is in its pair:** at every level above the last, route B's groups are route A's. Within a pair,
    the two middles are distinct points, so their addresses differ at some bit, and A is increasing, so that bit puts
    them in order. Route B therefore separates every pair, and the two hierarchies are the same.
  - **If some middle is out of its pair:** the addresses at n − 1 bits form a monotone map onto K/2 values that is not
    the pairing, so some cluster of route B is not one of route A's.
- **Predictions.**
  - **R1.** For every face below and every K = 4 to 4096, three conditions hold together or fail together:
    1. some middle is out of its pair;
    2. route B's grouping differs from route A's;
    3. at K ≤ 64, a three-slot paint parts the page's two routes.

    That includes σ = 0.5 at K = 8, which is known from run 1's diagnosis: 0 out of their pairs, no parting.
  - **R2.** On the twelve new power faces, the first K at which a middle is out of its pair is K* or 2K*, and never
    before K*. Their δ(σ) and K* were computed beforehand from the formula alone, as in run 1:

    | σ | δ | 1/2δ | K* |
    | --- | --- | --- | --- |
    | 11/8 | 0.033387 | 14.98 | 16 |
    | 5/8 | 0.048929 | 10.22 | 16 |
    | 19/16 | 0.018095 | 27.63 | 32 |
    | 13/16 | 0.021845 | 22.89 | 32 |
    | 35/32 | 0.009448 | 52.92 | 64 |
    | 29/32 | 0.010377 | 48.18 | 64 |
    | 67/64 | 0.004831 | 103.49 | 128 |
    | 61/64 | 0.005063 | 98.75 | 128 |
    | 131/128 | 0.002444 | 204.62 | 256 |
    | 125/128 | 0.002502 | 199.88 | 256 |
    | 259/256 | 0.001229 | 406.87 | 512 |
    | 253/256 | 0.001243 | 402.13 | 512 |

  - **R3.** The Cauchy face has no middle out of its pair, and no middle misplaced, at any K up to 4096.
  - **R4.** Run 1's faces, re-run under the corrected criterion, first part at their run 1 K. The exception is
    σ = 0.5, at 16. Those values are known from run 1; this is a consistency check, not a prediction.
- **Kills.**
  - **KUF.** R1's three conditions disagree anywhere.
  - **KUG.** A new face parts before K*, which breaks the bound, or after 2K*.
  - **KUH.** The Cauchy face has a middle out of its pair.

### Run 2 (19 Dec 2026)

The script is `runs/unq/unq2.py`, which keeps run 1's face, address and routes unchanged. Its output is
`runs/unq/run2.txt`, and the sha256 values are in `runs/unq/run2-sha256.txt`. It took 68 s. **R1 to R4 all held;
nothing was killed.**

- **R1 held.** For all 27 faces and every K = 4 to 4096, three conditions held together or failed together:
  - a middle out of its pair;
  - route B's grouping differing from route A's;
  - at K ≤ 64, a three-slot paint parting the page's two routes.

  Where no middle was out of its pair, none of the 2,000 dense random paints parted the routes (K ≤ 256).
  - At σ = 0.5, K = 8: 4 middles misplaced, 0 out of their pairs, no parting.
  - At σ = 11/8, K = 16: 4 misplaced, 0 out of their pairs, no parting. This case is new.
- **R2 held.** All twelve new power faces first part at K* or 2K*, none before K*:

  | Faces | First parting K | Where in the band |
  | --- | --- | --- |
  | σ = 11/8 | 32 | 2K* |
  | σ = 5/8 | 16 | K* |
  | 19/16 and 13/16 | 32 | K* |
  | 35/32 and 29/32 | 64 | K* |
  | 67/64 and 61/64 | 128 | K* |
  | 131/128 and 125/128 | 256 | K* |
  | 259/256 and 253/256 | 512 | K* |

- **R3 held.** The Cauchy face has nothing out of its pair and nothing misplaced, up to K = 4096.
- **R4 held.** Run 1's faces part where run 1 found, with σ = 0.5 at 16.

**What UNQ shows.**
1. **At one K.** The page's two routes keep the same slot for every paint exactly when every middle of the face lies in
   the Cauchy slot of its pair, at K/2. The Cauchy's slots are the handover's addresses, defined by signs alone (U3).
2. **At every K.** The routes keep the same slot for every K = 2ⁿ and every paint if and only if the face is the
   Cauchy's (U5).
3. **The band.** A face at distance δ from the Cauchy keeps the routes together for every K ≤ 1/2δ. In 27 of 27 faces
   it parted them at K* or 2K*.
4. **The edges.** The edge form is rigid. Carrying edges onto edges forces the Cauchy's edges from K = 8 on, and they
   are the page's recursion (Q2).

The proof uses tangent addition, the page's one square root and the signs of the handover. The arctangent enters only
the check of U3 and the predictions' δ. This is a reproduction under R1598: in the angle's chart, it is the uniqueness of
the measure that angle doubling leaves unchanged with a continuous conjugacy, which is classical. The finite-K criterion,
the band and its rate are the series' own statements, and were not searched for.
