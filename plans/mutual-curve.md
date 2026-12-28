# The mutual curve of three, and the fisheye

*Plan, 28 December 2026 (Tom: "there is something deeper going on, like the relation spaces Inherent curviture"; asked
whether to plan a check of the three bends: "yes, this is worth a deep dive. three things in a b c in a relation space
have a mutual curve. seems like the fisheye is related to that somehow"). Written, committed and merged before the run.*

**What it checks.** That the fisheye on one read and the curve of three members are one number. A pair composes as (a,
b)(c, d) = (ac − bd, ad + bc), on ratios s ⊕ t = (s + t)/(1 − st); with a bend k, (s + t)/(1 − kst), and any bend
rescales to k = +1, 0 or −1 (R1873: its strength is only the scale). On one read alone a bend is no curve: a line has
none of its own, and dt/(1 + t²) is only a way of counting along it. With three members it is one. The places of a, b
and c, as (a, b, c) up to a common factor (R1827), have the chart x = b/a, y = c/a, home at (0, 0), and the length that
comes with the bend, from ⟨u, v⟩ = aa′ + k(bb′ + cc′):

    g_k = [(1 + k r²)(dx² + dy²) − k (x dx + y dy)²] / (1 + k r²)²,   r² = x² + y².

Kind: an identity, with a measure; on made-up places, never evidence about the world (R1698). The pieces are classical
(Beltrami 1865, that a surface whose shortest ways can be drawn straight has the same curve everywhere; Klein 1871;
Girard 1629 for the triangles); what would be the paper's is the reading, that the fisheye is the trace on one read of
the curve three members have together.

**Worked out before the run.** On u = (1, x, y), ⟨u, u⟩ = 1 + kr², ⟨du, du⟩ = k(dx² + dy²), ⟨u, du⟩ = k(x dx + y dy),
and the length is (⟨u,u⟩⟨du,du⟩ − ⟨u,du⟩²)/⟨u,u⟩², divided by k, which is g_k, and dx² + dy² at k = 0. Along a read
through home, (x, y) = t(m, n) with m² + n² = 1, it is dt²/(1 + kt²)²: the fisheye at k = 1, the composition's own
weight. Its determinant is (1 + kr²)⁻³, so the area is (1 + kr²)^(−3/2) dx dy, the 2D Cauchy at k = 1 (R1564). The move
(a, b, c) ↦ (a − keb, b + ea, c) multiplies ⟨u, u⟩ by 1 + ke², so it keeps g_k, and on the read c = 0 it is s ↦ (s +
e)/(1 − kse): the composition is a move of the curve, and the fisheye is the same from every home because the curve is.
Straight lines in the chart are its shortest ways, since a line of the chart is the meeting of a flat through the origin
with ⟨u, u⟩ = const (Beltrami). By Gauss's theorem the curve is then k everywhere, and a triangle of three reads has
angles that add to π + k × its area. At k = +1 any two reads cross (lines of the chart meet, parallel ones at the
horizon); at k = −1 the places are r < 1 and two reads may never meet there; at k = 0 parallel reads never meet.

**Set-up** (`runs/mutual-curve/check.py`). P1 to P4 exact, with sympy, at k = +1, 0, −1. P5 in floats: 1,000 triangles a
bend (argv[1]), seed 41, corners uniform in [−2, 2]² (k = −1: within r² < 0.9), triangles of area under 10⁻³ skipped,
areas by 64 × 64 Gauss–Legendre on the triangle, angles by the length at each corner along the straight sides; angles
and π are the writer's, used to check (R1577). P6 at k = −1: 10,000 pairs of reads, each through two random places
inside the edge.

**Predictions.**

- P1. Every straight line of the chart is a shortest way of g_k, at every place, along every direction, at each k
  (exact).

- P2. The move composing a with b by e keeps g_k, and on the read c = 0 it is (s + e)/(1 − kse), at each k (exact).

- P3. The curve of g_k is k at every place (exact).

- P4. Along every read through home the length is dt/(1 + kt²), and the area (1 + kr²)^(−3/2) (exact).

- P5. Angles − π − k × area, as a share of the area, under 10⁻⁹ on every triangle at each k (the bound a choice, set by
  the float arithmetic, not by the laws).

- P6. At k = −1 a share of pairs of reads that cross inside the edge between 0.05 and 0.95 (a choice: the claim is only
  that some do not cross).

**Kills.** Any of P1 to P4 false: the fisheye and the curve are not one number in this form. P5 off: the angles do not
carry the curve as said. P6 at 1: the bent-the-other-way plane has no reads that miss, and only the sign of k would part
the three.

**What it would and would not say.** If all hold: the 1/(1 + t²) of the fisheye on one read and the curve +1 of three
members are one number, the sign in ac − bd; the fisheye is the same from every home because the curve is the same at
every place; and of the three bends only +1 has every two reads crossing, as R1827 says they do. Never that the relation
space lies on a circle or a ball (R1731): the curve is the relation's (R1690), the chart is a writer's, and the ball is
the dual vantage's drawing of it. Never that anything in the relation space moves: "the move" is the paper's word for a
map that takes reads to reads (R1826). Not that a read tells three at once, nor anything of why space has three
dimensions (R1794), nor of gravity. No R number is taken; a wording goes to Tom.

## Results

*Run 28 December 2026 (Tom: "yes, run it"), `runs/mutual-curve/check.txt`, four seconds.*

| | Found |
| --- | --- |
| P1, straight reads are the shortest ways, k = +1, 0, −1 | yes, all three |
| P2, the move composing a with b by e keeps the curve | **no** at k = +1 and −1; yes at 0. On the read it is (s + e)/(1 − kse) at all three |
| P3, the curve is k at every place | yes: 1, 0, −1 |
| P4, the fisheye dt/(1 + kt²) along every read through home; area (1 + kr²)^(−3/2) | yes, all three |
| P5, angles − π − k × area, as a share of the area, 1,000 triangles a bend | worst 2.6 × 10⁻¹³ (+1), 1.4 × 10⁻¹³ (0), 1.9 × 10⁻¹³ (−1) |
| P6, at k = −1, pairs of reads crossing inside the edge | 0.6843 of 10,000 |

**Held:** P1, P3, P4, P5, P6. **Failed:** P2 at k = +1 and −1. The plan's statement was wrong. It said the move (a, b,
c) ↦ (a − keb, b + ea, c) multiplies ⟨u, u⟩ by 1 + ke². It multiplies only the a, b part; kc² is left as it was. So that
map is no move of the curve. On the read c = 0 the c part is nothing, which is why the read's own composition still came
out.

**Written after the run:** `runs/mutual-curve/move.py`, output `move.txt`. It takes the pair of length one, (α, β) with
α² + kβ² = 1, put rationally: α = (1 − ku²)/(1 + ku²), β = 2u/(1 + ku²). The move (a, b, c) ↦ (αa − kβb, βa + αb, c)
keeps ⟨u, u⟩ exactly and keeps the curve at all three bends, and on the read it is (s + e)/(1 − kse) with e = β/α. So
the composition is a move of the curve when its pair has length one, as `horizon-home.html` already takes it. The
failure is in the plan's map, not in the curve, but P2 as written did not hold.

**So.** Within these checks the fisheye on one read and the curve of three members' places are one number, k. Along any
read through home the length is dt/(1 + kt²), which is the fisheye at k = +1. Over the places the area is the 2D Cauchy,
and the curve is k at every place. Composition by a pair of length one is a move that keeps it, so the fisheye is the
same from every home. A triangle of three reads has angles adding to π + k × its area, to 3 × 10⁻¹³. At k = −1, about a
third of pairs of reads never cross inside the edge, so of the three bends only +1 has every two reads crossing (R1827).
The pieces are classical (Beltrami, Klein, Gauss, Girard). What is the paper's is the reading: the fisheye is what the
curve of three members leaves on one read. No R number is taken; a wording goes to Tom.
