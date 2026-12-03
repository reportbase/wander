# COA: an irregular outline from one standpoint and from several, on measured coastlines

3 Dec 2026. Tom: "1 2 then 5", item 5 of Claude's list: R1427 and R1431 tried on measured irregular outlines.

R1427: the SHV meets the irregular, built pivot by pivot and never closed; irregularity is what a read cannot see and a
write (a moved pivot) reveals. R1431: from a standpoint an irregular shape is drawn forward a pivot at a time, and what
limits it is the pivots ahead (hidden by the part in front, or in plain view but not yet read from), not the hemisphere
behind.

## Known beforehand

- PTB (`plans/ptb-plan.md`): one pivot reads every star-shaped perturbation alike; the U octagon is seen at most 70% from
  one pivot, whole from two, placed whole only from four; its visual hull is the convex hull.
- CHN (`plans/chn-plan.md`): the chain of pivots rebuilds an outline exactly from its reads plus one length; a misread
  link is detected, not placed.
- Classical: the art gallery theorem (Chvátal 1975, ⌊n/3⌋ guards suffice); coastlines are rough at every scale
  (Richardson 1961, Mandelbrot 1967), so finer maps show more inlets. Greedy guard placement is a heuristic, not optimal.

## Data

Natural Earth land polygons at three scales, 1:110m, 1:50m and 1:10m (public domain), from the GitHub mirror
`nvkelso/natural-earth-vector`, `geojson/ne_{110,50,10}m_land.geojson`; sha256s recorded below the runs, files not
committed. Sixteen islands, each taken as the land polygon containing a named point at each scale: Great Britain
(−1.5, 53), Iceland (−19, 65), Ireland (−8, 53.3), Madagascar (46.8, −19), Sri Lanka (80.7, 7.8), Tasmania (146.5, −42),
North Island (175.5, −38.5), South Island (170.5, −44), Hokkaido (143, 43.3), Cuba (−79, 21.8), Hispaniola (−71, 19),
Newfoundland (−56, 48.5), Sumatra (102, 0), Borneo (114, 1), Sicily (14, 37.5), New Guinea (143, −6). An island missing
at some scale, or whose polygon there contains other land joined to it, is dropped and the drop recorded; the tests then
run on the rest.

## Set-up

- Each polygon is projected to kilometres about its own centroid (equirectangular, cos of the centroid's latitude), its
  holes dropped (lakes are not coast). The coast is sampled at M = 800 points equally spaced along its length.
- A pivot sees a coast sample when the straight segment between them lies in the polygon (shapely `covers`, the polygon
  grown by 10⁻⁶ of its diameter). A pivot sees all directions at once here (every facing joined): what it misses is
  occlusion only, which is R1431's point; nothing is missed for being behind.
- Candidate pivots: a 24 × 24 grid over the bounding box, those inside the polygon, plus the coast samples themselves
  (standing on the coast).
- **Seen:** the share of coast samples a pivot sees, by length. The best single pivot is the candidate seeing most.
- **Pivots to see:** greedy (each step adds the candidate seeing most samples not yet seen) until 99% of the samples are
  seen; capped at 60.
- **Pivots to place:** a sample is placed when two chosen pivots see it with the rays crossing at between 30° and 150°.
  Greedy from the seeing set's first pivot, each step adding the candidate that places most samples not yet placed, until
  99% are placed; capped at 60.
- **Run ahead (R1431):** standing at coast sample k, walking forward along the coast, the run ahead is the length of
  coast from k to the first sample (in the walking direction) not seen from k. Its median over all k, in km.

## Predictions (committed before the data were fetched)

- **D1 (one pivot sees less of a finer coast).** The best single pivot's seen share is lower at 1:10m than at 1:110m for
  at least 80% of the islands kept, and its median over the islands falls 110m → 50m → 10m.
- **D2 (more pivots to see a finer coast).** Pivots to see at 1:10m ≥ at 1:110m for every island, and strictly more for at
  least 80%.
- **D3 (placing costs more than seeing).** Pivots to place > pivots to see for every island at every scale (unless both
  hit the cap); the median ratio place/see over all island-scales lies between 1.3 and 2.5.
- **D4 (the pivots ahead run out sooner on a finer coast).** The median run ahead in km is shorter at 1:10m than at
  1:110m for at least 80% of the islands.
- **C1 (a check, not a test: identities).** The 1:10m outline rebuilt from its chain reads z_k = a_{k+1}/a_k and one link
  length closes to 10⁻⁹ of its perimeter; with the reads from the last j links withheld the end is not placed (no
  closure can be formed), for every j ≥ 1.

Kill: any of D1–D4 failing its stated condition. A failure caused by my code or set-up is reported as such, and a fix is
a new run with its own prediction.

## Runs

(below this line, results as they came out; nothing above is edited after the run)

### Run 1 (3 Dec 2026; `runs/coa/coa.py`, scored by `runs/coa/score.py`; output `runs/coa/coa1.txt`, `score1.txt`, `coa1.json`)

Data (not committed): `ne_110m_land.geojson` 9e0729ee253ca7d7a5c4ae9395fb1902264c5377c52e224d13dd85010e2835d9,
`ne_50m_land.geojson` e874b27a51d146452be360cafb3cc50c86001074a67d534113e6534682f9826b, `ne_10m_land.geojson`
1ac90796408bc6ad6911d69448485d3c4dbf2190370080368a09976e1c9f7416 (`nvkelso/natural-earth-vector`, `master`, fetched
3 Dec 2026). No island dropped: all sixteen found at every scale, their areas within 30% across scales.

- **C1 (check):** every 1:10m outline (356 to 3,706 links) rebuilt from its reads and one link closes to under 1.2·10⁻¹⁵
  of its perimeter. An identity, as said.
- **D1 not killed.** The best single pivot sees less of the 1:10m coast than of the 1:110m for 16 of 16; medians 0.934,
  0.677, 0.511 at 110m, 50m, 10m. Six islands are seen whole from one pivot at 1:110m (Iceland, Ireland, Sri Lanka,
  Tasmania, South Island, Sicily), none at 1:50m.
- **D2 not killed.** Pivots to see 99%: 10m more than 110m for 16 of 16 (medians 2, 7, 31). Five islands reach the cap
  of 60 at 1:10m still short of 99% (Great Britain 0.973, Iceland 0.975, Ireland 0.989, Newfoundland 0.964, North Island
  hits 56 and makes it), so their true counts are higher; the prediction holds regardless.
- **D3 KILLED** (its ratio clause). Placing always took more pivots than seeing (48 of 48 island-scales), but the median
  ratio place/see is 3.24, outside my band 1.3–2.5. The cap only lowers it: over the 36 uncapped island-scales the median
  is 3.33 (3.0 at 110m, 3.39 at 50m). My band was guessed from PTB's octagon (2 to see, 4 to place), not derived.
- **D4 not killed in its letter, but degenerate at 1:10m: my set-up.** The run ahead is shorter at 1:10m for 16 of 16
  (medians 116.4, 14.5, 0.0 km). The 0.0 km medians (11 islands at 1:10m) mean the very next coast sample is hidden from
  the one before: at 1:10m my 800 samples are 1.2 to 12.7 km apart, coarser than the outline's own vertices (1.6 to
  3.6 km), so a chord between neighbouring samples crosses water at an inlet the sampling skips. The 110m → 50m fall
  (116 → 14.5 km, samples finer than vertices at both) is the meaningful part; the 10m comparison measures my sampling.

Post hoc, not tested: placing a coastline costs about three pivots for each pivot that sees it, at every scale, more than
the octagon's two; seeing and placing both grow fast with the map's detail (the coast's roughness, Richardson), so the
pivots ahead never run out on a finer map: R1431's reading holds on these outlines, its numbers are the coast's.
A run 2, if wanted: D3′ with a band derived beforehand (from the share of coast inside inlets narrower than 2·tan 15°
of their depth, which a pair at 30° cannot both see), and D4′ with the samples at the outline's own vertices.
