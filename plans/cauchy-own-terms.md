# The Cauchy on its own terms: what composing relations gives, with no geometry

18 Dec 2026 (Tom: "seems like cautchy is what emerges from relation space not geometry", then "if we can show cauchy is a
concept that emerges independent from geometry, it can than be easily conceptualized on it's own terms"). A working note,
no run; each step was checked symbolically (sympy) for this note. SPN R1686.

## The question
The series has stated the Cauchy's premise three ways (Part I §2): the weight the exchange and the doubling keep (CBU),
the weight every other is carried to (OBP), the weight under which the handover yields a whole bit (Parry, Zdunik). All
three take the handover, s ↦ 2s/(1 − s²), as given. That map came from geometry: it is the angle doubled. So the Cauchy
was still standing on geometry, one step back. This note asks what picks it with no angle, no circle and no point: from
relation a and relation b alone, and one premise about how relations compose, named.

## What relation space alone gives, and what it does not
Relation a and relation b, a + b = 1, the share s = b/a from home (0) to the horizon (∞), the exchange s ↔ 1/s, the
corner s = 1 (§1). From these alone: any weight the exchange keeps has its median at the corner and, if it does not vanish
at the horizon, no mean (R217; OFS Theorem 6(e)). But they do not pick the Cauchy. Bayes–Laplace, 1/(1 + s)², and Jeffreys,
1/(√s (1 + s)), are kept by the exchange too. And a fold alone does not pick it either: the tent on the chord, a ↦ 2a below
the corner and 2 − 2a above, keeps Bayes–Laplace (uniform in a), with fair independent bits, a whole bit a pass (classical:
the tent map and its uniform law). Something more is needed, and it is how relations compose.

## How relations compose
A relation is recombined when a and b are each replaced by a mixture of the two, a′ = pa + qb, b′ = ra + ub. Its share then
changes by a fractional-linear (Möbius) map, s ↦ (r + us)/(p + qs) (checked). That is the one premise: **relations
compose by linear recombination of their two parts.** It mentions no angle, no length and no point; it is how any two
quantities that stand to each other can be remixed (two ingredients, two components, two amplitudes).

A way of composing that can be repeated and run backwards is a one-parameter family of such maps. There are exactly three
kinds (classical: the conjugacy classes of one-parameter subgroups of PSL(2, ℝ), Klein's and Lie's), told apart by what
they hold fixed:

| Composition | Standard form | Holds fixed | Its weight (the density it leaves unchanged) | What composes this way |
| --- | --- | --- | --- | --- |
| adding | s ↦ s + t | the horizon only | 1 (even in s) | amounts: a difference added |
| scaling | s ↦ e^t s | home and the horizon | 1/s (even in ln s) | sizes: a ratio multiplied |
| relating | s ↦ (s + t)/(1 − st) | nothing | **1/(1 + s²)** | relations: one relation composed with another |

Each weight is found the same way: the family's rate of change at s, v(s), carries a density ρ unchanged only when
(v ρ)′ = 0, so ρ ∝ 1/v; for relating, v = 1 + s² (checked; and the full map, not only its rate, leaves 1/(1 + s²) ds
unchanged, exactly). The weights come with no constant and no π: the heat as the series has always written it.

## The premise that picks the Cauchy
Of the three, only relating **reaches every way of standing, the ends included**: it fixes no share, carries home to t
and the horizon to −1/t, and as t runs without end it contains the exchange itself, s ↦ −1/s (checked). Adding never moves
the horizon; scaling never moves home or the horizon, so it never reaches them, and its weight piles up at both ends
(1/s is not finite at either). So:

> **If relations compose by recombining their two parts, and the composition can carry any way of standing to any other,
> home and the horizon included, the composition is s ⊕ t = (s + t)/(1 − st), and the weight it leaves unchanged is the
> heat, 1/(1 + s²): the Cauchy.**

The one free number is a scale: conjugating by s ↦ s/c gives (s + t)/(1 − st/c²) and the weight c²/(c² + s²) (checked),
with its corner at s = c. That free number is the thumb, the series' one reference (R1580, R1631): nothing in the premise
sets it.

What follows, with no further premise:
- **The cycle's fold is composition with itself.** s ⊕ s = 2s/(1 − s²) (checked): the handover is a relation composed
  with itself. So CBU's doubling, OBP's carrying and Part C's whole bit a pass are consequences, not premises: the map they
  use is the composition's own square, and the law it keeps is the composition's weight.
- **The corner, the median, no mean, the cull.** As before (§2, §3); and the K equal-heat slots are the composition's K-th
  part repeated, which is why dividing needs a root and a K-way choice, a write (CBU run 6).
- **Why the tent's Bayes–Laplace is not the relation's.** The tent is not a composition of relations: its two branches are
  two different Möbius pieces joined at a kink, not one recombination repeated. Bayes–Laplace is the law of shares as
  splits of a total (the sum share's, FWD), not of relations composed.
- **Three laws, three ways of composing.** The even law is what adding leaves unchanged (amounts), dx/x what scaling leaves
  unchanged (sizes; the ray's, §15), the Cauchy what relating leaves unchanged (relations). FWD and HTS found exactly this
  split on data and in integers: a direction taken from two parts carries the turn's weight, a split of two totals the sum
  share's, a product with no total the ray's. This note gives the reason in one line each: each is the weight of the
  composition its quantities undergo.

## Where geometry comes in, and only there
Geometry is one way to *draw* the relating composition. Its additive parameter, the θ with s = tan θ for which composing is
θ + θ′, is the angle; the composition's period, counted in that parameter, is π; drawing it as a turn of a circle needs the
two relations given one size, V = H (R215). So the angle, the circle and π are the relating composition written in its
additive coordinate and drawn at a declared size. They are a picture of the composition, not its source. In the share,
the composition, its weight and every operation the cycle uses are rational; π enters only when the weight is normalized,
a declared total (R1639).

## How it stands
- **Premises, named.** (1) Relations compose by linear recombination of their two parts. (2) The composition reaches every
  way of standing, ends included. Neither mentions geometry. (1) is the strong one: it is why shares change by Möbius maps
  at all, and the series has taken it from geometry until now (SRB derived the Möbius maps from four premises about
  standpoints, one of them carrying physics; here it is one premise about mixing two relations). (2) is the relation
  space's own: home and the horizon are reached, both ends of the chord (R1630, R1639).
- **Classical pieces.** The Möbius action of linear maps on ratios; the three one-parameter subgroups (Klein, Lie); Haar
  measure (Haar 1933) and its uniqueness for a transitive compact group; the Cauchy as the Möbius-equivariant family
  (Knight 1976; McCullagh 1996); the tent map's uniform law. None is the series' (R1650).
- **What is the series'.** The reading: the Cauchy as the law of relations composed, beside the even law of amounts added
  and dx/x of sizes scaled, stated in a and b with no geometry, and the handover as a relation composed with itself, so that
  the cycle's three statements of the premise follow from one. Not searched for beyond the series; the classical pieces are
  standard, and whether the assembly is stated is open (R1619).
- **It moves the premise once more and does not remove it** (R1645): the weight is now the price of premise (1).

**Later** (22 Dec 2026, R1741, R1742; `plans/linear-premise.md`). Premise (1) comes out for three members, given that
any place can be home and any across, and that a read is every mixture, in shares, of its home and what lies across,
whatever the home; and for two, given that a pair is the same pair with or without a third member beside it.
