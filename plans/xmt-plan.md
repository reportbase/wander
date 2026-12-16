# XMT: matching two star catalogues through the parallax index

*Plan, predictions and kills written 16 December 2026, before the run's script and before the data were fetched
(Claude; Tom: "Yes and proceed", to "Shall I write the catalogue-matching plan?"). The code was checked free first (no
`plans/xmt-plan.md`, no `runs/xmt/`, no XMT in SPN). Nothing above the "Runs" line is edited after a run.*

## The question

PBY and PIW: parallax carried on byte after byte gives each value its exact equal-heat address, and one index serves
streams that never meet (merged by address, looked up through it). Matching two star catalogues is that job on the sky,
done every day in astronomy with sky grids (HEALPix, HTM) or trees: two catalogues made apart, decades apart, by
different instruments, and every star of one to be found among the other's within a small radius. Can the parallax
index, laid on the stage before either catalogue is read, do it exactly, and does it agree with the published answer?

**The index on the sky.** The field is a cone about Alcyone (ra 56.871°, dec 24.105°, the centre `sky-browse.html`
uses). Each star is turned once from the catalogue's angles to a unit vector (the writers' angles, turned to a pair once,
R1604; the same for both routes) and from it to the field's two slopes, ξ = x/z and η = y/z in the frame whose pole is
the centre (the gnomonic plane: two ratios of the vector's parts, no root, no call). Each slope is addressed by
parallax, a sign and 16 reads (PBY's recurrence, one root a read, no call): a cell is a pair of slots, K = 2¹⁶ a
quarter turn each way. Near home a slot spans (π/2)/2¹⁶·(1 + s²) in slope, about 4.9″ times (1 + s²); an angular step
spans about the same (1 + s²) times its size in slope, so a star within r of a query lies in the query's cell or one of
its eight neighbours whenever r is under the cell, and the 3 × 3 block is searched. The thumb is the zoom (here 1, the
corner at 45° from the centre, far outside the field: the field is the near field, where the heat is nearly flat),
K the resolution, set after the thumb to put a cell just above the match radius (R1661, R1663).

**The match.** Hipparcos is carried from its epoch J1991.25 to Gaia's J2016.0 by its proper motion (a writer's step,
linear on the tangent plane, named). A pair matches when the chord between the two unit vectors is at most
2 sin(r/2), a squared chord against a constant fixed once; r = 2″. Each Hipparcos star's best neighbour is the nearest
Gaia star within r.

**The references (the DHV's routes).** (a) astropy's `search_around_sky` on the same vectors and r, a k-d tree on the
sphere held whole: every pair within r. (b) Gaia DR3's published `hipparcos2_best_neighbour` (Marrese et al. 2019;
Gaia Collaboration 2023), made with each star's errors, epoch propagation and a figure of merit: the answer the field
uses.

A reproduction: catalogue cross-matching on a gnomonic grid, the cell set by the radius (a zone or grid match; Gray et
al. 2007; Budavári and Lee 2013). The reading, the cells as equal-heat slots of two slopes laid by moved pivots, is ours.

## Known beforehand

- PBY run 1 and PIW run 1 (above): addresses exact to 24 bits; look-ups exact.
- The cross-match is classical; Gaia's best-neighbour table is the published result to reproduce.

## Data

- **Gaia DR3** `gaiadr3.gaia_source`, G < 13, within 15° of the centre: source_id, ra, dec (ICRS, J2016.0). ESA/Gaia/DPAC,
  CC BY-SA 3.0 IGO; from ESA's archive TAP (gea.esac.esa.int), in strips of declination under the sync limit.
- **Gaia DR3** `gaiadr3.hipparcos2_best_neighbour` for the Hipparcos stars in the cone (original_ext_source_id, the HIP
  number, and source_id).
- **Hipparcos, the new reduction** (van Leeuwen 2007; VizieR I/311/hip2): HIP, RArad, DErad (J1991.25), pmRA, pmDE,
  within the same cone, from CDS's TAP (tapvizier.cds.unistra.fr).
- Fetched to a cache outside the repository; each file's sha256 recorded in the run's output. Not committed.

## Predictions

- **P1 (the pairs).** The pairs within 2″ found through the index (each Hipparcos star's 3 × 3 block of cells in Gaia's
  index) are exactly astropy's `search_around_sky` pairs within 2″: the same set, no pair more or fewer.
- **P2 (the published answer).** For the Hipparcos stars in the cone that have a best neighbour in Gaia's table among
  the Gaia stars fetched, the index's nearest match within 2″ is Gaia's published best neighbour for at least 98%.
- **P3 (the cells suffice).** No pair within 2″ found by the brute-force check of every Gaia star against every
  Hipparcos star lies outside the query's 3 × 3 block (the brute force on the chord, the same test).
- **Reported, not predicted:** the counts (stars, pairs, matches, Hipparcos stars with no match within 2″); where P2's
  disagreements fall (doubles, separations, proper motions); the separations' median and spread; Gaia stars per cell
  and candidates examined per query against the brute force's; the cost (calls to turn angles to vectors, the same for
  both routes; roots and seconds for the index; astropy's seconds).

## Kills

- **KXA:** the index's pair set differing from astropy's in any pair.
- **KXB:** agreement with Gaia's published best neighbour under 98%.
- **KXC:** any brute-force pair within 2″ outside the query's 3 × 3 block.

## Runs

- **Run 1** (16 Dec 2026; `runs/xmt/fetch.py`, `runs/xmt/xmt.py`, `runs/xmt/run1.txt`). **None killed**: KXA, KXB, KXC
  not killed.
  - **Data.** Gaia DR3 G < 13 within 15°: 69,473 stars; Gaia's published Hipparcos-2 best neighbours in the cone: 1,494;
    Hipparcos-2 from the cone query: 1,813, of which 1,811 lie 10″ or more inside the cone's edge. CDS's TAP service
    reset every connection on the day; Hipparcos-2 came from VizieR's ASU service at the CfA mirror (the same table, a
    change of route, not of data). sha256 in `run1.txt`.
  - **P1 held.** Through the index 1,850 pairs within 2″; astropy's `search_around_sky` 1,850; no pair in one and not
    the other.
  - **P2 held.** Of the 1,491 Hipparcos stars whose published best neighbour is among the Gaia stars fetched, the
    index's nearest within 2″ is the published one for 1,487 (99.73%). Three chose a nearer Gaia star (0.141″ against
    the published 0.384″; 0.010″ against 0.685″; 0.018″ against 0.793″: close pairs, where Gaia's figure of merit
    weighs more than distance); one, HIP 21132, has no Gaia star within 2″, its published neighbour 8.46″ away.
  - **P3 held.** The brute force (every Gaia star against every Hipparcos star, the same chord test) finds the same
    1,850 pairs; none outside the query's 3 × 3 block.
  - **Reported.** The index: 2 × 16 reads a star, 2,281,088 roots, 0 transcendental calls, 0.07 s for both catalogues;
    69,038 cells used, 1.006 Gaia stars a used cell, at most 3; a look-up examined 1.06 candidates against the brute
    force's 69,473 (0.05 s for all, astropy 0.27 s, the brute force 1.8 s). Turning the catalogues' angles to vectors
    cost 286,961 calls, the same for every route. Separations to the nearest Gaia star: median 47.0 mas, 90th
    percentile 129.5 mas, largest 1.539″; 3 Hipparcos stars with no Gaia star within 2″, 42 with two or more.
  - **What it shows.** The parallax index, laid on the stage before either catalogue was read (the thumb at 1, K = 2¹⁶
    each way, set after it to put a cell just above the match radius), matches two catalogues made decades apart
    exactly as the DHV's routes do: the same pairs as a k-d tree on the sphere held whole and as the brute force, and
    the published best neighbour for 99.73%, the rest close pairs where the published match weighs more than
    distance. The heat's own stretch, (1 + s²), is the gnomonic plane's, so the 3 × 3 block always suffices. Two
    routes, one answer, on measured data. A reproduction (a gnomonic grid match); the reading is ours.
