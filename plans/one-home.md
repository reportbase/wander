# One home between two things

*Plan, 28 December 2026 (Tom, asked whether to plan a short check that one home read between two still things stays
about as wide as the gap between them: "Plan the check"). Written, committed and merged before the run.*

**What it checks.** R1933 says one home cannot follow two things that are apart: read between them, its steps stay about
the gap, so neither is told closer than that. That was argued from R1862 and R1898 and not run. This runs it. Kind: a
measure of what is kept or lost, on made-up places; never evidence about the world (R1698).

**Set-up** (`runs/one-home/check.py`). On a line, places even, for moves small beside the round, as in
`runs/one-write/check.py`'s first-page write. Two still things, A and B, a gap g apart. One home, by the first page's
write at the first count (R1898): each read's places as wide as home's last step, home at an edge of its own place, and
home to the middle of the kept place. Reads go A, B, A, B, … 2,000 reads a path, 200 paths (argv[1]), seed 37; A at a
random place, the first step 0.1 to 10 gaps, at g = 1/64, 1 and 64 (powers of two, so floats scale exactly). Controls,
in fractions, 30 reads of each thing on 50 paths: two homes, one a thing, each read in its turn; and one home on one
thing.

**Worked out before the run.** At a read with places w wide, home lands in the place the thing is in, at its middle, so
it is off by at most w/2, and by w/4 at the median where the thing falls evenly in its place. The step taken is (j + ½)w,
j the whole places between home and the thing, so it lies within w/2 of the distance d from home to the thing; and d is
the gap give or take the last read's off, at most half the step before. So each step is the gap give or take about the
two steps before it, halved and added: the places stay about the gap wide, sometimes much less (and the next read then
tells its thing closely) and sometimes more, and never keep shrinking, since every second read has to cross the gap. With
one thing (gap 0) or a home a thing, the first page's bound holds: closed in on by at least a half every two reads
(R1862), so after 30 reads off by at most 10 × 2⁻¹⁵ ≈ 3.1 × 10⁻⁴ of the gap, the first step being at most 10 gaps; one
bit a read is expected, far less.

**Predictions.** Bands marked "choice" are chosen around the reasoning above, not worked out from it.

- P1. One home: the median place over reads 1,000 to 2,000 is 0.5 to 1.5 g at each g (choice).
- P2. One home: the median off over reads 1,000 to 2,000 is 0.1 to 0.4 g (choice, about w/4), and against reads 100 to
  200 it is between 0.8 and 1.25 times as large: it does not shrink (choice).
- P3. The figures are the same at every g, to 10⁻⁹ (exact: nothing in the write has a size).
- P4. Two homes, one a thing, read in turn, and one home on one thing: worst off after 30 reads under 3.1 × 10⁻⁴ g
  (exact bound, R1862).
- Reported, no prediction: the share of reads that tell their thing to within 0.01 g.

**Kills.** P1 or P2 failing kills R1933's argued step as worded: a median place under 0.5 g, or a median off under 0.1 g
or shrinking by more than 0.8 from early to late, says one home does follow two things closer than the gap. P4 failing
says the script is wrong, not the ruling.

**What it would not say.** What in the world keeps one home or two; nor anything off the line or for things that move.

## Results

*Run 28 December 2026 (Tom: "yes", to running it), `runs/one-home/check.txt`, under a second.*

| | Predicted | Found |
| --- | --- | --- |
| P1, median place, reads 1,000–2,000 | 0.5 to 1.5 g | 0.786 g at every g |
| P2, median off, reads 1,000–2,000 | 0.1 to 0.4 g | 0.205 g |
| P2, late over early (reads 100–200, 0.202 g) | 0.8 to 1.25 | 1.013 |
| P3, the same at every g | to 10⁻⁹ | yes, at 1/64, 1 and 64 |
| P4, two homes read in turn, after 30 reads each | under 3.1 × 10⁻⁴ g | 9.3 × 10⁻⁹ g at worst |
| P4, one home on one thing, after 30 reads | under 3.1 × 10⁻⁴ g | 9.3 × 10⁻⁹ g at worst |
| reported: reads telling their thing within 0.01 g | — | 0.020 |

**Held:** all four. Nothing was killed.

**So.** Read in turn between two still things a gap apart, one home by the first page's write keeps places about four
fifths of the gap wide and leaves its thing about a fifth of the gap off at the median, as much after 2,000 reads as
after 100. Two homes, one a thing, close in as on one thing, to about 2⁻²⁷ of the gap in 30 reads each. About one read
in fifty tells its thing within a hundredth of the gap, after a short step, and the next crossing undoes it. This bears
out R1933's argued step on a line with places even; off the line, and for things that move, it was not run. No R number
is taken.
