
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
