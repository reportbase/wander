# HPX: the plane word against HEALPix, head to head on the sky

*Plan, predictions and kills written 14 December 2026, before any script of the run (Claude; Tom: "1 than 2", the second
being the head-to-head offered after CNS: CBU run 7's sky word against HEALPix on the GBM bursts and on points placed at
cells' edges, counting disagreements, float64 depth and calls per point). No probe of either grid was made before this
plan; healpy 1.20.1 was installed and its version printed, nothing else. Nothing above the "Runs" line is edited after a
run.*

## The question

CBU run 7 built a word for a direction on the plane with no root and no call: the face by the sign of z, the ring by
q = ξ² + η² (ξ = x/|z|, η = y/|z|) against the rational edges (2K_r·j − j²)/(K_r − j)², the bearing by the quadrant and
then the bit cycle on η/ξ. Its cells are exactly equal-area. Equal-area grids on the sphere are classical and in daily
use: HEALPix (Górski et al. 2005), the standard of cosmology and of gamma-ray and gravitational-wave sky maps, built
from z = cos θ and the azimuth φ; and the "igloo" grids (Crittenden and Turok 1998), rings equal in z each cut into
equal azimuths, of which the plane word is one, laid about each face's pole and computed without the angle. So the word
reproduces a known kind of grid (R1598). What is not known is where the two routes part when both are run on the same
directions. This run maps that (R1606, R1627): which is exact against its own referee, how many float64 bits each keeps
at its cells' edges, how many calls each needs a point, and what shape its cells have. The SHV's word is expected to win
on calls from a direction held as a vector and to lose on calls from the catalog's angles and on the cells' shape; the
run measures each at its size.

## Two resolutions, equal counts

- **48 cells.** HEALPix N_side = 2 (12·N_side² = 48); the word with K_r = 3 rings and K_a = 8 bearings a face
  (2·3·8 = 48; edges q = 5/4 and 8; one bit of bearing within the quadrant, no doubling).
- **3072 cells.** HEALPix N_side = 16; the word with K_r = 12, K_a = 128 (2·12·128 = 3072; the quadrant, then five bits of
  bearing within it, 4·2⁵ = 128: the first bit by η/ξ ≥ 1, the other four after one doubling each).

HEALPix in its RING ordering, as healpy's `vec2pix(nside, x, y, z)` and `ang2pix(nside, θ, φ)` give it.

## The referees (the writer's, named)

Each grid is judged against its own exact cell, worked out at 170 bits in python-flint's arb from the float64 input:
- the word's: face by the sign of z; ring ⌊K_r(1 − |z|/|v|)⌋; bearing ⌊K_a·φ/2π⌋ with φ = atan2(y, x) taken to
  [0, 2π) (as CBU run 7's `ref_cell`, generalised to K_r and K_a);
- HEALPix's: Górski et al.'s ring-scheme formulas (their §4 and the library's `ang2pix_ring`) evaluated in arb from
  z = z/|v| and φ = atan2(y, x).

A referee whose ball straddles an integer (the point within the ball's width of an edge) is reported as undecided and
left out of the count. The two grids are different partitions, so a cell of one is never compared with a cell of the
other: "disagreement" here is each grid against its own referee.

## Keep the case

Everything here is a direction: a unit relation's ratios (ξ, η, the slope η/ξ, q), no breadth. The GBM catalog gives
RA and Dec, a writer's angles in degrees; they are turned to a vector once, counted, as in CBU run 7. HEALPix takes the
angles or the vector; θ, φ and z = cos θ are the DHV's coordinates, π entering in φ's share φ/(π/2). No conclusion here
crosses to amounts.

## Data

- **Fermi GBM bursts** from HEASARC's TAP service (`fermigbrst`, name, ra, dec), frozen to names up to GRB261213999 as
  in CBU run 7; the sha256 of the sorted (name, ra, dec) list checked against run 7's
  (e1212f14640e2724a0267637ca426fd91d0c2cb4ebc6d136a93827a4d93e7546; if the archive has changed, the new hash recorded
  and the run goes on). Not committed.
- **Simulation**, seeded (20261214): 10⁶ uniform directions for the referees, 4·10⁶ for the cells' shape and fill.
- **Edge points**, seeded: for each grid and resolution, 4,000 edge crossings found by bisection in arb (a random
  direction and a nearby one in another cell, the great-circle segment between them bisected to 2⁻¹⁰⁰ against the
  referee), then points at angular offsets δ = 2⁻ᵏ, k = 20 to 60, on both sides, each rounded to a float64 vector.

## Part H: the referees and the code

- **H1.** A numpy reproduction of HEALPix's `vec2pix` and `ang2pix` in RING order (Górski's formulas, with the library's
  pole refinement from sin θ where |z| > 0.99), written to count its calls, agrees with healpy on all 10⁶ simulated
  directions and the 4,441 bursts at both resolutions, 0 disagreements.
- **H2.** Each grid's float64 cell (healpy for HEALPix; the word for the SHV) agrees with its referee on the 10⁶ simulated
  directions at both resolutions, 0 off, with those undecided or within 10⁻¹⁰ rad of an edge reported.
- **H3.** The word's cells are equal-area exactly: E1 of CBU run 7 (1 − (1 + q_j)^(−½) = j/K_r at the rational edges)
  checked in SymPy at K_r = 3 and 12, and the bit cycle's bins equal angles (H2's agreement with the atan2 referee).
  HEALPix's by its construction (Górski et al., cited, not re-derived). Both checked by a χ² of the 4·10⁶ simulated
  directions over the cells: p > 0.001 for each grid at each resolution.
- **Kill KHPH:** any of H1 to H3 fails. (This kills the run's code, not a prediction about the routes.)

## Part D: the bursts

- **D1.** Each grid's cell for every burst agrees with its referee, 0 off at both resolutions (bursts within 10⁻¹⁰ rad
  of an edge reported; run 7 found 4 at its 64 cells).
- **D2.** At 48 cells both grids' counts are consistent with an even sky at p > 0.01 (χ² on 47 df), as run 7's 64 were
  (p = 0.19); GBM's exposure is uneven, so this is reported as a prediction and is not a kill.
- **Kill KHPD:** D1 fails for either grid.

## Part C: calls per point

Calls are counted by wrapping numpy's sqrt, the trigonometric and inverse trigonometric functions, exp, log and hypot,
as in CBU run 7, on the counting reproduction of H1 for HEALPix and on the word.
- **C1, from a vector** (the direction held as a pair or a triple, not normalised): the word 0 calls a point. HEALPix's
  `vec2pix`: one root for |v|, one atan2 for φ, one root in the polar caps (|z| > 2/3, a third of the sphere) and one
  more for sin θ near the poles (|z| > 0.99, 1%): predicted 2.30 to 2.40 a point on the bursts and on the simulation.
- **C2, from the catalog's angles** (RA, Dec): HEALPix's `ang2pix` needs z = cos θ (one call), the cap's root and the
  pole's sin θ: predicted 1.30 to 1.40 a point. The word needs the vector first: 4 calls a point (cos and sin of each
  angle, as in run 7), then none.
- So from vectors the SHV needs fewer calls, from the catalog's angles HEALPix does; the cost moves to whoever converts.
- **Kill KHPC:** the word's count from vectors not 0, or either HEALPix count outside its predicted band.

## Part F: float64 depth at the edges

For each grid, resolution and offset δ = 2⁻ᵏ, the number of edge points whose float64 cell differs from the referee's
(the referee decided). The depth is k_f − 1, where 2^(−k_f) is the largest offset with any mismatch (a grid that never
errs at k ≤ 60 has depth ≥ 60). HEALPix's errors come from |v|, atan2 and the products near its edges, a few ulps; the
word's from the divisions and q's sum, a few ulps, and in the bearing from the doublings, each about doubling the error
in the angle (CBU run 6: half a bit lost a doubling in the share, here up to a bit near the edge).
- **F1.** Every grid's depth is at least 46 bits at both resolutions (mismatches only within 2⁻⁴⁶ rad ≈ 1.4·10⁻¹⁴ of an
  edge, thousands of times finer than any catalog position).
- **F2.** At 48 cells, where the word does no doubling, the word's depth is within 3 bits of HEALPix's.
- **F3.** At 3072 cells the word loses at most 6 bits to its own 48-cell depth (four doublings), and is within 6 bits of
  HEALPix's 3072-cell depth.
- **Kill KHPF:** any of F1 to F3 fails.

## Part S: the cells' shape

From the 4·10⁶ simulated directions, for each cell: its mean direction and the largest angle from it to a member; the
ratio r = that angle / √Ω, Ω = 4π/N the cell's solid angle. A square cell has r ≈ 0.71, a long wedge more. HEALPix was
designed for cells of nearly one shape; the word's bearings are equal at every ring, so near each face's pole its cells
are wedges from the pole outward (at K_r = 12, K_a = 128 the first ring reaches θ = arccos(11/12) ≈ 23.6° with wedges
2.8° wide, r ≈ 4).
- **S1.** HEALPix's largest r is at most 1.0 at both resolutions.
- **S2.** The word's largest r is at most 1.3 at 48 cells and at least 3 at 3072 cells.
- **Kill KHPS:** S1 or S2 fails.
- This is the cost of an igloo with equal bearings in every ring. An igloo whose rings carry different numbers of
  bearings (powers of two, chosen to keep cells square) is also root-free: any rational cumulative share c gives a
  rational edge q = 1/(1 − c)² − 1. It is noted for a later run, not built here.

## What it would and would not show

It would set two equal-area grids side by side on the same 4,441 bursts and the same edges: both exact against their
referees, both deep in float64 far past any catalog's precision, the word with no call from a vector and four from the
catalog's angles, HEALPix two or three from a vector and one or two from angles, and HEALPix's cells near-square where
the word's equal bearings make wedges near the poles. It would place the seam by kind (R1612): a need (the word needs
no angle, HEALPix needs z and φ), a number of calls, and a shape, the DHV's win. It is a reproduction: the word is an
igloo grid (Crittenden and Turok 1998) by the hat-box theorem (Archimedes), and HEALPix is Górski et al.'s. It shows
nothing of physics beyond the bursts' positions as directions; and it does not test HEALPix's other aims (nested
hierarchy, fast spherical harmonics), which the word's rings, equal in z and in azimuth, could share but are not run.

## Runs

### Run 1 (14 December 2026; Tom: "1 than 2"; `python3 runs/hpx/hpx.py`, output `runs/hpx/run1.txt`): KHPH killed, by H2, a fault in the script; stopped by hand there

- **H1: held.** The counting reproduction of HEALPix matched healpy's `vec2pix` and `ang2pix` on all 10⁶ simulated
  directions and all 4,441 bursts at both resolutions, 0 off. The bursts' sha256 was the same as CBU run 7's.
- **H2: KILLED.** At 48 cells HEALPix was off its referee 0 times in 10⁶, but the word was off 937,512 times. The cause
  is in the script, not the word: its bearing loop read m + 1 bits within the quadrant and placed the quadrant at
  2^(m+1), where the plan (and CBU run 7) has m = log₂(K_a/4) bits, m − 1 doublings. At K_a = 8 it read a second bit
  that does not belong, and the cell numbers ran past their face's range. **KHPH killed.** Every later part would have
  judged the faulty word, so the run was stopped there; Parts D, C, F and S did not run.

### Run 2's prediction (written before it runs)

`runs/hpx/hpx2.py` is run 1's script with the bearing read as the plan says: m bits within the quadrant (the first by
η/ξ ≥ 1, then m − 1 doublings), the quadrant at 2^m. Nothing else changes: the same seeds, data, referees, parts,
predictions and kills as above, H1 to S2 unchanged, judged afresh on run 2's output. Run 1's H1 is not counted for run 2;
it is run again.

### Run 2 (14 December 2026; `python3 runs/hpx/hpx2.py`, output `runs/hpx/run2.txt`, 59 s): KHPH and KHPC not killed; KHPD, KHPF and KHPS killed

- **H1 to H3: held. KHPH not killed.** The counting reproduction matched healpy everywhere. Each grid's float64 cell
  matched its referee on 10⁶ simulated directions at both resolutions: 0 off, 0 undecided, the word and HEALPix alike.
  E1 held exactly at K_r = 3 and 12. Both grids were even over 4·10⁶ directions at both resolutions.
- **D1: KILLED. KHPD killed.** Three cells, out of 4,441 bursts × 2 grids × 2 resolutions, were off their referee:
  HEALPix's for GRB210518545 at 48 and 3072 cells, and the word's for GRB081223419 at 3072 cells. Diagnosed after the
  run (`runs/hpx/run2.txt` gives the counts; the diagnosis is here and not a verdict): both bursts' catalogued positions
  lie on an edge. GRB210518545 is at RA 270.0°, where φ = 3π/2 is a HEALPix edge at both resolutions; its float vector's
  x is −1.2·10⁻¹⁶, about 10⁻¹⁶ rad from the edge, and the float route and the 170-bit referee fall on opposite sides of
  it. GRB081223419 is at RA 112.5°, a quadrant plus 22.5°, which is a bearing edge of the word at K_a = 128 (8 × 2.8125°).
  The plan set apart bursts within 10⁻¹⁰ rad of an edge (as CBU run 7 did: 4 at its 64 cells), but the script left that
  out and counted them. The kill stands as recorded. It is not run again, since the outcome is now known; read as the
  plan worded it, D1 would have held for both grids, three edge bursts reported.
- **D2 (reported):** at 48 cells, the word's counts gave χ² 46.9 on 47 df (p = 0.475) and HEALPix's 45.0 (p = 0.556).
- **C1, C2: held. KHPC not killed.** From a vector, the word took 0 calls a point and HEALPix's vec2pix 2.3652 on the
  bursts and 2.3419 on the simulation. From angles, HEALPix's ang2pix took 1.3537 and 1.3321, and the word's turn to a
  vector 4, then none.
- **F1 and F3 held, F2 KILLED. KHPF killed**, the prediction wrong in the word's favour. The word's depth is 50 bits at
  both resolutions (its first mismatch at a 2⁻⁵¹ offset; the four doublings cost no depth that can be measured).
  HEALPix's is 46 at both (its first mismatch at 2⁻⁴⁷: three edges at 3072 cells, one at 48). At 48 cells the word was
  4 bits deeper, outside the ±3 predicted. Of the points at offsets 2⁻⁵⁷ to 2⁻⁶⁰, the word mislays about 260 (48 cells)
  and 2,200 (3072) a level, HEALPix about 3,650. The referee left the word's points undecided 9,723 and 1,138 times
  (offset points rounded onto an edge, where a ball straddles it) and HEALPix's none; undecided points are not counted.
- **S2 held, S1 KILLED. KHPS killed**, narrowly. HEALPix's largest reach was 0.901 √Ω at 48 cells and 1.031 at 3072,
  over the bound of 1.0. The word's was 1.061 at 48 cells and 4.336 at 3072 (the polar wedges, as predicted). Medians:
  the word 0.833 and 0.820, HEALPix 0.818 and 0.758. The shape is the DHV's win, by a factor of 4.2 at 3072 cells.

### Run 3's prediction (written before it runs; Tom: "1 2", the first): an igloo whose rings carry different numbers of bearings

Run 2's one clear loss for the word was the cells' shape: every ring carried K_a = 128 bearings, so near each face's
pole the cells were long wedges (largest reach 4.34 √Ω against HEALPix's 1.03). Part S of this plan noted the remedy: let
ring j carry n_j = 4·2^(m_j) bearings and give it n_j cells' worth of the face, so the cumulative share after ring j is
c_j = (n_1 + … + n_j)/1536, rational, and its edge q_j = 1/(1 − c_j)² − 1 is rational too. The word stays a face, a ring by
q against rational edges, a quadrant and m_j bits of bearing by the bit cycle (m_j − 1 doublings): no root, no call.

- **The layout (3072 cells, 1536 a face).** Fixed once, before any point is read, by a writer's rule that uses the angle:
  from the face's pole outward, each ring takes the n = 4·2^m (m = 0 to 6) whose cells come nearest to square, the
  ring's width arccos(1 − c') − arccos(1 − c) against the bearing's width 2π·sin(mid-ring)/n, compared by |ln(w/b)|; n
  never more than the cells left. The angle enters the design once, as constants; the word reads only the rational
  edges and the counts. The layout is printed in the run's output.
- **Referee.** At 170 bits in arb: ring by 1 − |z|/|v| against c_j; bearing ⌊n_j·φ/2π⌋ with φ = atan2(y, x).
- **G1.** Exact equal area: 1 − (1 + q_j)^(−½) = c_j for every edge (SymPy), so every cell is 1/3072 of the sphere; and
  a χ² of the 4·10⁶ simulated directions over the 3072 cells has p > 0.001.
- **G2.** The word's float64 cell agrees with its referee on 10⁶ simulated directions, 0 off (undecided reported).
- **G3.** On the 4,441 bursts, 0 off its referee, bursts within 10⁻¹⁰ of an edge in the cell index's units (ring and
  bearing, as CBU run 7 counted) set apart and reported. Run 2's script left that carve-out out; this one has it.
- **G4.** Calls: 0 a point from a vector.
- **G5.** Float64 depth at the edges (4,000 crossings, the method of Part F): at least 47 bits, within 3 of run 2's 50.
- **G6.** The cells' shape (Part S's measure on the same 4·10⁶ directions): the largest reach at most 1.3 √Ω, against
  run 2's 4.34 for the equal-bearing word and 1.03 for HEALPix; the median within 0.1 of HEALPix's 0.758. A ring's
  power-of-two count leaves its cells up to √2 from square (half-diagonal 0.73 √Ω), and the pole's four quarter-caps
  reach about 0.9 √Ω.
- **Kills.** KHG1 (G1 or G2 or G4 fails: the grid or its code), KHG3 (G3), KHG5 (G5), KHG6 (G6).
- **What it would show.** That the shape lost in run 2 is the layout's, not the root-free route's: an equal-area grid
  with near-square cells, read with no call from a vector and as deep as before. It stays a reproduction: igloo grids
  with ring-varying azimuth counts are Crittenden and Turok's (1998), and HEALPix's own polar caps grow their counts ring
  by ring.

### Run 3 (14 December 2026; `python3 runs/hpx/hpx3.py`, output `runs/hpx/run3.txt`, 17 s): KHG1, KHG3, KHG5 not killed; KHG6 killed by the layout's last two rings

- **Layout.** The greedy rule gave 27 rings a face, with bearings 4, 8, 16, 16, 32 ×4, 64 ×12, 128 ×4, 64, 16, 4. The
  last three were forced: with 84 cells left the rule could not place another 128, and its last two rings took 16 and 4.
  The rational edges run from 767/146689 to 147071/1 at the face's equator side (printed in full in the output).
- **G1 held.** 1 − (1 + q_j)^(−½) = c_j exactly at every edge; counts over the 4·10⁶ directions 1176 to 1455, χ² 2951.3
  on 3071 df, p = 0.938.
- **G2, G3, G4 held.** The word was 0 off its referee on 10⁶ directions (0 undecided) and on the bursts, 0 off with 6
  set apart within 10⁻¹⁰ of an edge (GRB081223419, GRB090305052, GRB210518545, GRB210625891, GRB230222404,
  GRB260403105). It took 0 calls a point from a vector.
- **G5 held.** Depth 49 bits (first mismatch at 2⁻⁵⁰, one point; 1,349 undecided).
- **G6 KILLED. KHG6 killed.** The median reach was 0.752 √Ω (HEALPix 0.758). Rings 0 to 24 all reached at most 0.855.
  Ring 25 (16 bearings) reached 3.16 and ring 26 (4 bearings, a thin ring a quarter-turn long at the face's edge) 12.65.
  The fault is the greedy rule's end, not the root-free route: every well-placed ring was as square as HEALPix's.

### Run 4's prediction (written before it runs): the layout chosen whole

`runs/hpx/hpx4.py` is run 3's script with one change, the layout. Each ring's score |ln(w/b)| depends only on the cells
used before it and its own count, so the whole layout is chosen by dynamic programming over the cells used (multiples of
4, up to 1536): counts 4·2^m (m = 0 to 7), summing to 1536 exactly, minimising the largest score over the rings. Ties
are broken toward fewer rings. Everything else is run 3's: the same seeds, data, referee, measures and bands.
- **G1 to G5** as run 3 predicted (depth at least 47 bits).
- **G6'.** The largest reach is at most 1.0 √Ω (every ring as square as run 3's well-placed ones, which reached 0.855 at
  most) and the median is within 0.1 of HEALPix's 0.758.
- **Kills.** KHG1, KHG3 and KHG5 as in run 3; KHG6' if G6' fails.

### Run 4 (14 December 2026; `python3 runs/hpx/hpx4.py`, output `runs/hpx/run4.txt`, about 20 s): KHG1, KHG3, KHG5 not killed; KHG6' killed by 0.022

- **Layout.** 24 rings a face, bearings 8, 8, 16, 32 ×5, 64 ×11, 128 ×5; largest ring score |ln(w/b)| 0.935 (the
  polar ring, where a wedge's width is not the ring's); edges from 383/36481 up, all rational.
- **G1 to G5 held.** Exact equal area (χ² 2959.0 on 3071 df, p = 0.925). 0 off the referee on 10⁶ directions and on the
  bursts (8 set apart within 10⁻¹⁰ of an edge). 0 calls a point from a vector. Depth 49 bits.
- **G6' KILLED. KHG6' killed.** Largest reach 1.022 √Ω, in ring 0 (8 polar wedges, median 1.003; ring 1 0.881, every
  other ring at most 0.78); median 0.750. The bound of 1.0 was tighter than HEALPix meets: in run 2 HEALPix's largest
  at 3072 cells was 1.031, its median 0.758. On shape, the whole-chosen layout is level with HEALPix (largest 1.022
  against 1.031, median 0.750 against 0.758).
- **Not run again.** A fifth run to clear 1.0 would chase the bound. The seam is recorded as closed: the shape lost in
  run 2 was the equal-bearing layout's, not the root-free route's. HEALPix keeps what this run did not test (its nested
  hierarchy, its use for spherical harmonics).
- **Read later** (22 Dec 2026, Tom: "Tie the sky word"; *Reads and Writes* §5). Run 2's polar wedges are the pair's
  ring shrinking to a point at the axis (R1738), where the four quadrants meet, so equal bearings on every ring thin
  there; run 4's rings of 4·2^m bearings, more away from the axis, size the bearings to the ring. No run, no new
  number.
