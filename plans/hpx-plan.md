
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
