# *Reads and Writes in Physics*, read cold: section 11

28 December 2026 (Tom, asked whether to read it next: "yes, read section 11 cold"). `papers/reads-and-writes-physics.md`
as it stood at 91b218bc, lines 3021 to 3121: "Where the sort failed", twelve failures and what each taught. What stands
before it was read already (`plans/physics-cold-1.md` to `plans/physics-cold-12.md`), and §12 on is to follow. A Claude
that had not seen the work read these lines too, without my list. Each point was then looked up in the paper and in the
runs' own plans, or worked again (`runs/physics-cold/thirteenth.py`, its parts named in brackets). Line numbers are the
paper's as it stood. There are 34 repairs. None of them moves a ruling, so no wording is offered for one. Nothing in the
paper was changed by the reading. The repairs were made the same day, below.

**In short.** No killed run is told as passed, and nearly every figure is its run's. Six statements are wrong as
written: which octave holds the airless bodies' most relief (row 5), how far the weak values stand from the bare curve
(row 15), what the failed χ² of 387 was over (row 24), what made the black hole's ring spread (row 13), that two
distance methods drift apart as such (row 12), and that every kill has a run that replaced it (row 34). Two leave out
what weakens them: 21 of the 35 seed fits ended on a bound (row 3), and the phase qubit's gap of 12 to 15% halves or
better once decay is kept (row 21). Causes found after a run, or given by a paper's authors, are told as if tested. And
eight of the twelve are told in full elsewhere, better since the repairs to §§5 to 9, so here a line and a pointer will
do.

## Repairs

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 3021 to 3025, 280 | "Where the sort failed" fits about half. The one-bit loop, the least squares, one quasar estimator and the weak value are predictions or methods of ours that failed; the sort was not at stake. "The test that could fail" is said of one, and every one here could. | "Where the predictions failed"; an opening that says there are two kinds, and the section in two parts by them. |
| 2 | 3025 to 3028 | The tail r⁻³ is of seeds per unit area, which is not said. | Say it. |
| 3 | 3029 to 3030 | "Median p 0.10" with no word that 21 of the 35 fits ended on a bound, 17 of them at the lowest p allowed, 0.02 [1]. The 14 that did not have a median of 0.61, near the ½ predicted, but five of them lie outside the band (seen after the run). The tail's slope is the median of 26 kernels, running from −5 to +20, and six kernels do not reach twice their own fitted scale. The kill stands; how fat the tail is, is less sure than it reads. Three more predictions could not be tried, the file having no heights. | As drafted. |
| 4 | 3030 to 3032 | "The fat tail there is a mixture over wind speeds": a cause, not tested. It could be: the turn's own kernel mixed over wide enough scales falls as r^(−2.3) [2]. "So a Cauchy-like law shows … only where the turn can be named" does not follow from one failure, and §12.1 has the rule. | "The literature reads … which would fit; not tested here", and a pointer. |
| 5 | 3044 to 3046 | "Their relief highest at a tenth to a fortieth of the radius" is true of the Moon alone. On Mercury, Vesta and Ceres the broadest octave has the most [3]. What stands high there is the relief above each body's own fitted line. It was seen after the run, on four bodies, and the lengths are wavelengths. | As drafted. |
| 6 | 3044 to 3045 | The slopes of the airless four, −0.21 to −0.98, are not given, though the prediction was of the slope, −1, and Vesta's −0.98 is the one inside its band. | Give them. |
| 7 | 3046 to 3047 | "How relief is shared across scales is the world's, and no reading predicts it": seven bodies, three predictions. The plan says too that two of the three could not be called beforehand. | "On these seven it follows no one law, and nothing in a read says what it should be". |
| 8 | 3044, 4408 | The seven models have no source. The plan asks for Hirt and Rexer (2015), and the six from Zenodo are under CC BY 4.0. "Code and data" leaves out the script's folder. | Name and list them; `plans/ref/`. |
| 9 | 3033 to 3035 | The quasar dipole is told in §5.2, with the odds and what others find. "By wider ones" is said of the colours and not of the direction, where it is as true: with errors 1.7 times wider the direction's circle would be about 31°, and it would not have failed (seen after the run). §5.2 leaves that out too. | A line and a pointer; add the direction to §5.2. |
| 10 | 3036 to 3038 | 1.23, "3 and 1.5", 2.58 and 1.10 are given with no word of what they are powers of. | "Number grows as flux to the −1.23"; "as distance to the 2.58, where an even spread gives 3". |
| 11 | 3038 to 3041 | "All four predictions failed", then causes for three. The fourth, the counts by light, passed its ceiling of 1.55 by 0.002 and 0.023. That the cut steepened the counts was seen after the run. §6.3 has the counts without the cut. | Say so, and point. |
| 12 | 3041 to 3043 | "Nor do two methods keep one factor between them on Cosmicflows-4." The two drift on the 58 galaxies that have both. Away from those neither drifts by more than 0.016 mag a magnitude, as §7.3 says now, and against the Hubble flow the prediction held. | As §7.3 has it, in a line. |
| 13 | 3050 to 3053 | "By 13.7% and 25% across 2017's days as the emission model grew." The 13.7% is the same ring as before, fitted to the closures alone; only the 25% has a richer ring. The first fit held 2017's days to 2.7%, which was predicted and is not said. | As drafted. |
| 14 | 3048 to 3049 | The near field's failure: what was predicted is not said, "switches off s = 1" reads as turns off, and "an angle" no longer agrees with §6.2, where a line has its half of the directions at s = 1 and its slope half way at 0.72. | As drafted. |
| 15 | 3055 to 3056 | "The points 15–30% above 1/tan φ between 10° and 45°." Seven of those sixteen are. They run from 0.71 to 1.45 of it, with a middle of 1.20, and the two at 50° stand at 0.58 [4]. The plan says it so too. | The spread; a dated note in WVD's plan. |
| 16 | 3054 to 3058 | A second killed prediction is not told: under 4° every point was to lie below 1/tan φ, and one did not, 15.96 against 14.52. The figure has no error bars. That the paper's own curve runs above the bare one, by 20 to 22%, was read after the run, and the points about it have a middle of 0.99 and scatter from 0.59 to 1.20 [4]. | Say so. |
| 17 | 3053, 3055 | "Read as the far reading", "the exchange's far reading 1/s": no word of what that means. | "1/tan φ, one over a slope". |
| 18 | 3059 to 3104 | One bullet of 46 lines, near half the section, holds four runs; §8.5 tells its conclusions and points here for the kills. "Lune", "the pair", "pure point" and "the quarter turn no purity can move" are never explained. | A heading of its own and four paragraphs, one a run. "The pair" and "the pure point" said once at the start. |
| 19 | 3061 to 3062 | "Slope 1.204 ± 0.003": on the line's own scatter it is ± 0.012, and it has an offset of 0.083 rad. | Both. |
| 20 | 3062 to 3065 | The simulation is the authors' and was not checked here, which the plan says and the text does not. "Brings the data onto the prediction" is too strong: with the drive fitted, χ² is 159 and 392 on 49. | "They report"; "to within about 3%, though not within the errors". |
| 21 | 3069 to 3077 | The measured share used is of the state's direction alone; the plan's rule leaves out that the state shrinks as it decays. With that kept the shares are 0.0689 and 0.1434, and the phase stands 2 to 7% above them and not 12 to 15%. The run reports it, and the text leaves it out. "The data's scatter parts them" leans on the larger gap. | Give both, and say that how decay is counted decides most of the gap. |
| 22 | 3073 | "3.3 errors at one tilt's point": the other's is 1.5, inside the bound. | Say so. |
| 23 | 3079 to 3091 | "One line … has slope 1.0065 ± 0.0025" is 2.6 errors from 1, inside the 3 allowed. Of the 60 theory curves two series' were drawn otherwise than their legend says, one of them the laser's, at purity 0.34 for 0.38. "The misses sit where" leaves out the entangled photons' purity 0.04, 3.4 and 3.7 errors off. | Add the three. |
| 24 | 3098 to 3099 | "The phase against the tilt at two purities fails (χ² 387 on 52)." The 387 is over all four panels, the two that passed among them. The two that fail have 201 and 179 on 13 each. | "380 on 26". |
| 25 | 3099 to 3102 | With the panels' titles exchanged "the misses come down to two points", and it is not said that the prediction still fails: χ² 105 on 52, two chances in a hundred thousand [5]. | Add it. |
| 26 | 3095 to 3096 | "The visibility there is the purity within those errors" stands in a sentence on the twelve phases, and that experiment gave no visibility. It is the other's nine, on errors of 0.1. | Name it and the error. |
| 27 | 3096 to 3097, 2334 | "The third sets its phase factors as a cone's … on the loop as set." No loop is run there: a partner spin is turned by the phase a cone would leave. §8.5's "whose cone's tilt varied" has the same slip. | Say it in both places. |
| 28 | 3105 to 3112 | Score, gain, 2/n, H₁, x₁, K, σ: §9.4 explains two of them. The recoveries and their kill are told there. | The kill and its cause here, the rest by a pointer. |
| 29 | 3107 to 3110 | "It is never faster" is of the three jumps tried, one, five and ten decades. The account by the drift, and its 17% [6], were worked out after the run; run 2 then foretold from it and held. | Say so: it is the best case here of a failure that led on. |
| 30 | 3112 | "The wander reaching the band a few σ before the mean path": a likely cause, not tested. | "Perhaps because". |
| 31 | 3113 to 3115 | "The chord pays a root in odd dimensions" is against the sentence before it, which says odd payloads pay none. Why the prediction fell was worked out after the run. "Simplex", "node" and "payload" are not explained; §12.3 has it whole. | "For the total, and for payloads of even degree"; point. |
| 32 | 3116 to 3117 | "Constructions carry systematics" is one simulation of our own (STC), told in §7.3. | A line, named, with a pointer. |
| 33 | 4408 | "Code and data" lists two of the section's twelve. The rest are under other sections. | "The others are under the sections named". |
| 34 | 3119 to 3121 | "Other kills were mine" says the ones above were not, and several were. "Each stays recorded beside the run that replaced it": many were replaced by none, the seeds', the relief's, the star counts' and the weak value's among them. The kills of §§4 to 10 are told now where they fell. | As drafted. |

## The passages, as they would stand

**Row 1.** "Every prediction here was written before its run, and some failed. Most are told where they fell, in §§4 to
10. Gathered here are those that teach most, in two parts: where the world did not do as a reading said, and where the
fault was in our own prediction or method."

**Rows 3 and 4.** "On Bullock et al.'s compiled kernels (2017), 38 were picked as wind-dispersed from their labels
alone, and 35 could be fitted. Their median p is 0.10, and the tail of the 26 that had one falls about as r⁻²: the
prediction was killed. The fits are poor. 21 ended on a bound, 17 of them at the lowest p allowed; the 14 that did not
have a median of 0.61, but five of those lie outside the band too. The wind's kernels were no nearer the turn's than
those carried by animals. The literature reads the fat tail as a mixture over wind speeds. That would fit, and it was
not tested here. A fat tail alone is no evidence of a turn (§12.1)."

**Rows 5 to 7.** "Earth, Mars and Venus hold near power laws, but with slopes of −0.34 to −0.44 and not −1. The airless
bodies' slopes run from −0.21 to −0.98, and their relief bends: at wavelengths of a tenth to a fortieth of the radius it
stands above the body's own line, and past them it falls below (seen after the run). On these seven it follows no one
law, and nothing in a read says what it should be."

**Row 13.** "The ring's diameter was predicted steady across 2017's days and against 2018's. A first fit held 2017's
days to 2.7% and put 2018's 7% larger. The same ring fitted to closures alone spread 2017's days by 13.7%, and one with
more structure by 25%. In these fits the hole's own geometry and its gas did not come apart (§5.5)."

**Row 14.** "A thin line, and a disc counted by plain solid angle, were predicted to turn from near to far at s = 1 as a
disc counted by the receiver's cosine does. Their slopes are half way at 0.72 and 0.79 (§6.2)."

**Rows 15 to 17.** "Iinuma et al.'s weak values (2011), read from the arXiv source's vector figure, were set against the
bare weak value 1/tan φ. They are odd in φ and grow toward 0. But from 10° to 45° they scatter from 0.71 to 1.45 of it,
with a middle of 1.20, and at 50° they are 0.58 of it; and one point under 4° stands above it where none was to. Two of
four predictions were killed. The figure has no error bars. Read after the run, the paper's own prediction for its
finite-strength measurement runs 20 to 22% above the bare value, and the points scatter about that: the predictions were
set against the wrong curve."

**Row 18, the start.** "A mixture's fringe holds both states' phases, each weighted by its click share. Call that the
pair. A series' pure point is the one measured at purity 1."

**Row 21.** "On that scatter the phase stands 12 to 15% above the measured share, if the share is of the state's
direction alone, as the rule fixed beforehand had it. If the state's shrinking by decay is kept, it stands 2 to 7%
above. So most of the gap hangs on how decay is counted, and that the two are one number is not shown, either way."

**Row 34.** "Others were slips of my own: a tolerance under the sampling error, a derivation, a test that left out a
term. Each stays recorded, with the run that replaced it where there is one."

## Seen on the way, outside these lines

- WVD's plan has the "15–30%" of row 15. It wants a dated note, and its predictions stay as written.
- §12.1 still says "unmoved by scaling" for the first test, which waits for the reading of §12.

## What was checked and stands

The seeds' count, middle and slope, and that p = ½ gives r⁻³; the quasars' 21 to 28° and 22%; the star counts' 1.23,
2.58 and 1.10, and the fifth that are white dwarfs; the slopes of Earth, Mars and Venus; the black hole's three spreads;
the weak values' median of 1.155 from 4° out; the loops' other figures, over four runs; the one-bit loop's recoveries,
its tie and its first step, x₁²/H₀; the chord's parity. Every work the section cites is in the list of references.

**Not checked.** No run was repeated and no dataset or figure opened: the runs' figures are as their plans and outputs
have them. No cited paper was opened, so what the authors are said to say rests on the plans.

## What was done

28 December 2026 (Tom, asked whether to make the 34 repairs: "yes, make the 34 repairs to section 11"). All 34. Where
the text went another way than the row, or further:

- Row 1: three parts and not two, the loop's leftover having one of its own (§11.2). The quasar dipole stands in two,
  for the sky's part and for our estimator's.
- Row 8: four entries are added to the references, for the seven models. Their titles, authors and licences are from the
  archives' own records and a catalogue of publications; no paper was opened.
- Row 14: the slopes and the want of symmetry; what else that run foretold is in §6.2.
- Row 28: three things that §9.4 does not have are kept, said in words: why the full step fails near the target, the
  early recoveries, and the first step's jump.
- Outside the lines: §5.2 has the direction on the wider errors, §8.5 that the third experiment ran no loop, §1.5 the
  section's new name, and WVD's plan a dated note.
