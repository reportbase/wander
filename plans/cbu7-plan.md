# CBU run 7: a word on the plane, equal-area with no root

*Plan, predictions and kills written 14 December 2026, before any script of the run and before any count from the data
(Claude; Tom: "plan cbu7"). Runs 1 to 6 are in `plans/cbu-plan.md` to `plans/cbu6-plan.md`, and their kills stay as
recorded there. Nothing above the "Runs" line is edited after a run.*

## The question

Runs 5 and 6 built the number system on one slope: a byte in eight rational cycles, fair and independent bits only on
the Cauchy. A direction in space, read from home, is two slopes, ξ and η, and their even law is the 2D Cauchy,
(1/2π)(1 + ξ² + η²)^(−3/2) (R1564; GSC). Two things follow, and this run checks them:
- **The naive word fails.** Each slope alone is the 1D Cauchy, so a byte of ξ and a byte of η are each fair, but they
  lean on each other: the near square |ξ|, |η| < 1 holds a third of the hemisphere, not a quarter (R221; the flashlight's
  1/3 against crossed dials' 1/4). Two bytes are not a word.
- **A word exists, with no root.** Read the plane by its own symmetry instead: the distance from home as
  q = ξ² + η², and the bearing as the ratio η/ξ. Under the 2D Cauchy the share inside q is 1 − (1 + q)^(−1/2), so equal
  shares j/K_r fall at q_j = 1/(1 − j/K_r)² − 1 = (2K_r·j − j²)/(K_r − j)², **rational**. The bearing is even (the law is
  round), so η/ξ within a quadrant is the half-Cauchy and run 2's bit reader slots it. A cell is then (face, ring,
  bearing): equal area on the sphere, fair and independent parts, and found by comparisons and the bit cycle alone, with
  no square root, no table of irrational edges and no call. The flashlight's screen takes a root a pixel; the cell's
  index needs none.
- **On measured directions.** Gamma-ray bursts arrive from all over the sky; read from the celestial poles, do they fill
  the word's cells evenly?

## Known beforehand

- Exact, from GSC's plan and `flashlight.html`: the gnomonic 2D Cauchy, its near square 1/3, each slope's 1D Cauchy.
- Exact, worked for this plan: the radial share 1 − (1 + q)^(−1/2) (the cap's area, 1 − cos θ with cos θ = (1 + q)^(−1/2),
  Archimedes' hat-box theorem in slope form), so the rational ring edges above; under a round law ring and bearing are
  independent.
- Exact, the naive word's first bits: with |ξ| < 1 and |η| < 1 as the two bits, the cells hold 1/3, 1/6, 1/6, 1/3, so
  their mutual information is (2/3)·log₂(4/3) + (1/3)·log₂(2/3) = 0.0817 bits (to four places, worked by hand).
- Classical pieces, named: Archimedes' hat-box theorem; equal-area sky pixelizations with rings in z (HEALPix, Górski et
  al. 2005), which use z = cos θ, a root away from slopes; the gnomonic projection. The rational ring edges in q, and the
  word as rings by comparison and bearings by the bit cycle, were not found stated; searched only in what the series cites
  and in HEALPix's paper as remembered, not fetched.
- The bursts' isotropy: BATSE's bursts isotropic (Briggs et al. 1996); the Fermi GBM catalogue (Gruber et al. 2014; von
  Kienlin et al. 2020) reports its sky distribution consistent with isotropy, with an exposure that is not exactly even
  (Earth occultation, the South Atlantic Anomaly). I have not counted this catalogue in any cells.
- Draw's labs (R342): `cauchy-tests.js` and the others hold nothing on two-slope words, rings in q or equal-area cells;
  searched "Archimedes", "equal-area", "hat-box".

## Keep the case

ξ, η, q and η/ξ are slopes and their squares and ratios; shares are counts over counts. No amount and no unit. The
catalogue's right ascension and declination are the writer's angles, turned to a unit vector once (two cosines and two
sines a burst, counted and named); everything after is the read's. No bridge to amounts is crossed.

## Data

The Fermi GBM Burst Catalog (HEASARC table `fermigbrst`; NASA public data, no restriction on use; Gruber et al. 2014,
von Kienlin et al. 2020), fetched by TAP (`SELECT name, ra, dec, error_radius FROM fermigbrst`), frozen to triggers named
up to GRB261213999. On 14 December a trial fetch, made only to check the table is reachable and its size, returned 4,441
rows (no cells counted). The run writes the frozen (name, ra, dec) list, sorted by name, to a scratch file and records
its sha256 and count; the data is not committed.

## Part E: the word, exactly

With K_r rings and K_a = 4·2^m bearings per face (two sign bits, then m bits of |η/ξ| or its exchange by the tie-named
reader, the quadrant's bearing read on the half-line):
- **E1.** SymPy: 1 − (1 + q_j)^(−1/2) = j/K_r exactly for K_r = 2 to 16 and every j.
- **E2.** SymPy: the 2D Cauchy's mass in the cell (ring j, bearing slot k) is exactly 1/(2·K_r·K_a) of the sphere (per
  face 1/(K_r·K_a)), for K_r = 4 and K_a = 8 and 16, by integrating in q and the bearing's slope (the bearing's measure
  on the ratio r = η/ξ is the half-Cauchy, dr/(π(1 + r²))·2 per quadrant).
- **E3.** A simulation as a check of the code, not evidence: 10⁶ uniform directions (seed 20261216), each word read by
  comparisons and the bit cycle (0 calls, 0 roots), equals the 50-digit trigonometric reference cell (ring by
  1 − cos θ, bearing by atan2) for every direction off an edge, and the 64 cells' counts pass χ² at p > 0.001.

## Part N: the naive word's lean, exactly

The bytes of |ξ| and |η| to m bits each (m = 1 to 4), their joint cells' masses from the spherical quadrilaterals'
solid angles (Van Oosterom and Strackee's formula, mpmath at 50 digits; a cell with an edge at the horizon has that
vertex at the direction of the axis):
- **N1.** At m = 1 the masses are 1/3, 1/6, 1/6, 1/3 and the mutual information 0.0817… bits, to 10⁻⁴⁰ against the
  closed form.
- **N2.** The mutual information grows with m and stays below 0.5 bits at m = 4; each slope's own bits stay fair (the
  marginals the 1D Cauchy's equal slots, to 10⁻⁴⁰). Scored.

## Part D: the bursts

Each burst a unit vector; the face its hemisphere about the north celestial pole (z ≥ 0 north, else south, read from
the south pole), ξ = x/|z|, η = y/|z|, the word (face, ring of K_r = 4, bearing of K_a = 8): 64 cells.
- **D1.** Every burst's word, read with 0 calls and 0 roots after the vector, equals the 50-digit trigonometric
  reference cell, apart from any burst within 10⁻¹⁰ (relative) of an edge, each reported. Predicted none.
- **D2.** χ² of the 64 cells against even, p > 0.01. Scored: the exposure is not exactly even, and a failure is the
  play's (the instrument's sky), not the stage's.
- **D3.** The naive word on the same bursts: the near square's share in each face 1/3 ± 0.03 (two standard errors at
  about 2,200 a face). Scored.
- **D4.** The rings alone (the polar distance, where the exposure's declination dependence would show): χ² of the 8
  (face, ring) counts, p > 0.01. Scored.

## Kills

| Kill | Condition | Consequence |
| --- | --- | --- |
| **KC7E** | E1 or E2 fails, or any E3 word off the reference other than an edge case | the root-free word is not equal-area as stated |
| **KC7N** | N1 off its closed form by more than 10⁻⁴⁰ | the naive word's lean was worked wrongly |
| **KC7D** | any D1 word off the reference other than a reported edge case, or any call or root after the vector | the reader is wrong on data |

N2 and D2 to D4 are scored. A failure among them kills its own prediction, not the plan.

## What it would and would not show

If KC7E, KC7N and KC7D hold:
- two slopes are not two bytes: read separately they lean (0.08 bits at the first bit), as the plane's law is not a
  product;
- the plane has its own word, (face, ring by q, bearing by η/ξ), equal-area on the sphere, its parts fair and
  independent, read with no root and no call: the 1D byte's property carried to the sphere, the ring edges rational
  because the cap's area is rational in cos θ and cos² θ is rational in q;
- measured burst directions land in it exactly, and D2 to D4 say how evenly.

It would not show:
- anything new as mathematics (Archimedes; equal-area pixelizations; the 2D Cauchy);
- that the bursts are isotropic beyond the counts here (the catalogue's own analyses stand);
- anything about nature (TCK).

## Runs

### Run 1 (14 December 2026; Tom: "run cbu7"; `python3 runs/cbu7/cbu7.py`, output `runs/cbu7/run1.txt`): KC7E, KC7N and KC7D not killed; every scored prediction held

- **E1: held.** 1 − (1 + q_j)^(−1/2) = j/K_r exactly at q_j = (2K·j − j²)/(K − j)², K_r = 2 to 16: the ring edges are
  rational.
- **E2: held.** Every (ring, bearing) cell holds exactly 1/(K_r·K_a) of its face, K_r = 4 with K_a = 8 and 16, SymPy.
- **E3: held** (a simulation, a check of the code). 10⁶ uniform directions: every word equals the 170-bit reference
  cell, none within 10⁻¹⁰ of an edge; the 64 cells χ² = 61.6 on 63 df, p = 0.53.
- **KC7E: not killed.**
- **N1: held.** At m = 1 the naive word's cells are 1/3, 1/6, 1/6, 1/3 and its mutual information 0.0817041659 bits,
  equal to the closed form to the 50-digit floor.
- **N2: held.** The two bytes' mutual information grows, 0.0817, 0.1849, 0.2501, 0.2858 bits at m = 1 to 4, each
  slope's own cells fair to 10⁻⁴⁰. Two slopes read separately are two fair bytes that share more than a quarter of a
  bit.
- **KC7N: not killed.**
- **D1: held.** 4,441 Fermi GBM bursts (all of the catalogue on 14 December; sha256 of the sorted (name, ra, dec) list
  `e1212f14640e2724a0267637ca426fd91d0c2cb4ebc6d136a93827a4d93e7546`): every word equals the 50-digit reference, 4
  bursts within 10⁻¹⁰ of an edge reported and set aside (the catalogue's positions are given to four decimals of a
  degree, so some sit on round bearings); 17,764 calls in the writer's turn of RA and Dec to vectors, 0 calls or roots in
  the word.
- **KC7D: not killed.**
- **D2: held.** The 64 cells hold 49 to 90 bursts against 69.4; χ² = 72.6 on 63 df, p = 0.19.
- **D3: held, at the edge of its band.** The near square holds 0.3559 of the north face and 0.3561 of the south, against
  1/3 ± 0.03: about 2.2 standard errors high on each face.
- **D4: held, narrowly.** The (face, ring) counts are 595, 593, 544, 510 north and 591, 535, 530, 543 south (ring 0 at
  the pole), against 555.1; χ² = 13.8 on 7 df, p = 0.055. Both faces have more bursts near the poles than near the
  equator, which also lifts D3's near square; whether this is GBM's exposure (the catalogue's own account) was not
  tested here.

What it shows: two slopes are not two bytes, and the plane has a word of its own, (face, ring by q against rational
edges, bearing by η/ξ through the bit cycle), equal-area on the sphere with independent parts, read with no root, no
call and no table of irrational edges; measured burst directions land in it exactly, and fill its cells evenly within
χ², with a pole-ward excess of a few per cent at p = 0.055 in the rings.
- **Read later** (22 Dec 2026, Tom: "Tie the sky word"; "Correct the paragraph"; *Reads and Writes* §5). By the closure
  of three members about one axis (R1737, R1738) the ring is the axis's share (even in its component, hence the
  rational edges this plan already credited to Archimedes), the bearing the pair's (the Cauchy in b/a at every height),
  their independence the a–b ring at every share of c, and the quadrants the quarter turns about the axis. The face, by
  |z|, is a mirror and not one of the closure's turns. The pole-ward excess (D4) is not read by it. An example, not
  evidence; no run, no new number.