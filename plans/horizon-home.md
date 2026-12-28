# Home taken out to the horizon

*Working and plan, 28 December 2026 (Tom: "there is no actual join. that is just abstract mathematical space."; "here
is what you'd should prove. at any single vantage, of you were some how able to have the same single vantage file home
to horizon, that the home vantage meets with the vantage at the horizons."; asked whether to write it up with an exact
check and draft the paper's wording: "yes. and that this construction closes into a circle."). The proof is exact; the
check is written and merged before it is run.*

**What is to be shown.** At any single vantage, the read whose home is taken out to the horizon meets home's read: each
has the other's home as its horizon. And the construction closes. Nothing in the relation space moves: what is
compared is the read whose home is at t, for t further and further along.

## The proof

Write a place as the ratio s = b/a, home s = 0 and the horizon s = ∞; relations compose by the turn, s ⊕ t =
(s + t)/(1 − st) (R1686), which is the ratio of the pair product (a, b)·(c, d) = (ac − bd, ad + bc). The read's K
places have edges e₀ = 0, e₁, …, e_K = ∞, each the last composed with one step u: steps add, e_j ⊕ e_k = e_(j+k), and the
ring of 2K places round the whole line of ratios comes home, e_(j+2K) = e_j.

1. *A read with home at t* is home's read composed with t, s ↦ s ⊕ t. It takes home, 0, to t, and keeps the weight
   (classical: the turn's composition keeps the Cauchy), so its K places are as alike as home's.
2. *Out to the horizon.* With t = 1/ε, s ⊕ t = (sε + 1)/(ε − s), and at ε = 0 the read whose home is the horizon is
   s ↦ −1/s: in pairs (a, b) ↦ (−b, a), a turn like any other, so the end of the way is itself a read. For each s,
   s ⊕ t goes on without a jump as t goes out, so no read on the way breaks.
3. *They meet.* Under s ↦ −1/s the horizon read's home, 0, lands at ∞, home's horizon, and its horizon, ∞, lands at 0,
   home. Each is at the other's horizon.
4. *Its places are home's.* −1/e_j = e_j ⊕ e_K = e_(j+K): every edge of the horizon read lands on an edge of home's,
   K along. Nothing is added or cut; it is a turn, not a mirror, so the ring runs the same way round.
5. *It closes.* Taken on again, (a, b) ↦ (−a, −b), the same ratio: home taken out to the horizon and on comes back to
   home's own read. The homes on the way are every ratio once, with no end and no jump, and step by step the ring comes
   home after 2K steps, not before: the construction closes on itself.

Steps 1 to 5 use only composition. No join is put in: that home and the horizon meet is the composition itself. The step
u has a closed form only by the writer's trigonometry, u = tan(π/2K).

**"Closes into a circle."** Tom's word. As a shape with no ends, every home on it once and no point preferred, the homes
are what topology calls a circle, and the turns among them the circle's own. The paper's prose keeps "ring" for what
closes by composition from inside with no total, and "circle" for the dual vantage's, closed by a total (R1711), and
says the relation space cannot be put on a circle, which needs two apexes (R1731). Which word the paper uses here is for
Tom.

## The check (`runs/horizon-home/check.py`)

Exact: the edges' pairs held in Z[ζ], ζ a 4K-th root of unity standing for the step's pair, its minimal polynomial the
cyclotomic one, so nothing is rounded and no angle is used. K = 2 to 32, 48 and 64. The weight in floats, by the writer's
arctangent, which is no part of a read. A trial at K up to 8 was run once before this plan was merged, to time the
script; its figures were not read past the last line, "every K: True".

**Predictions** (kind: an identity; all exact):

- P1. In fractions, the ratio of the pair product is the turn's composition, on 10,000 pairs.
- P2. At every K: e₀ = 0 and e_K at the horizon; steps add one at a time, all the way round.
- P3. At every K: (a, b) ↦ (−b, a) takes each edge j to j + K (the horizon read's places are home's).
- P4. At every K: taken twice it gives (−a, −b), the same ratios.
- P5. At every K: the ratio 0 first comes back after exactly 2K steps (it closes, each home met once).
- P6. Home taken out to t, from 10⁻³ to 10³ and 10¹², each place keeps 1/(2K) of the whole round, to 10⁻⁹.

**Kills.** Any failure says the proof as written is wrong at that step.

**What it would not say.** Anything of the world: the relation space is mathematics, and so is this.

## Results

*Run 28 December 2026 (Tom: "yes"), `runs/horizon-home/check.txt`, two seconds.*

| | Found |
| --- | --- |
| P1, pair product's ratio is the composition, 10,000 pairs | yes |
| P2, home at 0, the horizon at K, steps add all round, every K | yes |
| P3, (a, b) ↦ (−b, a) takes edge j to j + K, every K | yes |
| P4, twice gives (−a, −b), every K | yes |
| P5, the ratio 0 first comes back after 2K steps, every K | yes (4 at K = 2, 128 at K = 64) |
| P6, each place keeps 1/(2K) with home out to t | worst off 2.4 × 10⁻¹⁶ |

**Held:** all six. **So.** The proof's steps hold exactly at every K tried: the read whose home is the horizon is home's
read laid K places on, home and the horizon each the other's horizon, and the construction closes after 2K steps. The
pieces are classical (the turn's composition, roots of unity, the Cauchy kept under it); what is the paper's is the
reading, that no join is needed for home and the horizon to meet. No R number is taken; a wording goes to Tom.

*Later, 28 December 2026* (R1946; Tom: "there is no join. in physical space, only in relational space."): the join
this proof does without is a place in relation space only. Nothing in physical space is joined there.
