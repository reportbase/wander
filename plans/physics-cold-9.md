# *Reads and Writes in Physics*, read cold: section 7

27 December 2026 (Tom, asked whether to read it next: "yes, read section 7 cold"). `papers/reads-and-writes-physics.md`
as it stood at 9a448cf9, lines 1876 to 2008: parallax as a sum of reads, the shape of its error with five runs on
measured data, and the distance ladder. What stands before it was read already (`plans/physics-cold-1.md` to
`plans/physics-cold-8.md`), and §8 on is to follow. Two Claudes that had not seen the work read these lines too, one
§7.1 and §7.3 and one §7.2. My list was made first and was not shown to them. Each point was then checked in the paper,
in the runs' own plans and outputs, or by calculation (`runs/physics-cold/ninth.py`, its parts named in brackets). Line
numbers are the paper's as it stood. There are 49 repairs. None of them moves a ruling, so no wording is offered for
one. Nothing in the paper was changed by the reading. The repairs were made the next day, below.

**In short.** The measured figures are nearly all as the runs have them. What is wrong is mostly what is said round
them. The circle on the step is called the place where a depth is told best, and that is so only for a thing straight
out from the step's middle (rows 1, 2, 17); PXC's own third run had shown it for the direction from the middle. Hubble's
slopes are put to Cosmicflows-4, which they were not measured on (row 41). Ten killed predictions are not told, one of
them under the words "every finding holds again" (rows 8, 17, 24, 32, 43, 46). The prior's coverage "7% to 79%, by where
its prior lies" sets the faintest stars of one run against brighter ones of another; at like errors it is 29% against
74%, and the point stands (row 33). And "all 27 clusters" are 26 (row 30).

## Repairs to §7.1: parallax is a sum of reads (15)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1896 to 1897 | "At the pair's corner, the circle on the step, the depth's point stays at the true distance, turned by twice the read's error angle." True at the top of that circle alone. At γ = 0.3, with the foot half and four fifths of the way from the middle to an end, its size is 1.05 and 1.24 times the distance, and its turn 1.12 and 1.43 times that angle [3]. The run tried the bisector only. | As drafted. |
| 2 | 1897 to 1898 | "Scale 2γ·cosh(ln k) … least at the corner." On the bisector only. With the foot x half-steps from the middle it is γ(k + (1 + x²)/k), least at k = √(1 + x²), which is outside the circle: at x = 0.8 it is 2.56γ there and 3.33γ on the circle [2, 11]. "To first order" also needs γ small beside both k and 1/k. | As drafted. |
| 3 | 1896 to 1897 | "Stays at the true distance" sounds as if the depth came out right. Its middle is d·cos 2φ, φ = arctan γ, a little short, and its scale d·sin 2φ. The plan says so. | Add it. |
| 4 | 1902 to 1903 | "Two standpoints' scales add, so … more standpoints improve the figure, never the scale." "Scale" is a law's width in the first half and the figure's size in the second, which does not follow from it. And what repeating does do is left out: the mean of many repeats is as wide as one, and their median narrows, 9.4 times over a hundred (PXS run 2; [4]). | As drafted; the figure's size is §7.3's. |
| 5 | 1883 to 1885 | "B/d = 1/s₁ + 1/s₂, the distance in links." The distance in links is d/B, its reciprocal, as §2 has it. d is not said to be from the link's line, nor the slopes to be taken inward, so that one is negative where the foot is past an end. | As drafted. |
| 6 | 1883 to 1892 | The one formula is worked twice, in slopes and then in cotangents, and §2 has it a third time. "The rest of this section is the same fact" is not so of the last paragraph. | Tell it once, in slopes. |
| 7 | 1892 to 1893 | "If each read is uncertain as a read from a height γ is" cannot be followed. What is put in is that each direction is off by an angle whose slope is a Cauchy of scale γ. Real instruments' errors are not of it: §7.2 finds Gaia's to be Gaussian. | Say both. |
| 8 | 1897 | "Checked at three γ and seven targets." Which run is not said, and that it is by seeded draws. Two of its predictions were killed, their bounds being tighter than the sampling, and were met by a second run's. | "(PXS; two bounds of its first run were too tight, were killed, and were set again and met)"; [exact; simulation]. |
| 9 | 1878 to 1883 | "A new trace" and "a sweep that places nothing" are dropped words. The link is "the write", where §2 says that two standpoints held at once need nothing kept: it is so only of one standpoint moved. | "A read from the same place in a new direction places nothing"; "one standpoint moved". |
| 10 | 1886 to 1888 | "Inside it the link is a ruler, outside it a fraction of the distance (the annual parallax)" cannot be followed without the other paper, and the annual parallax is half the link. The three levels are the abstract's sentence over again. | "Nearer than half a step the distance is told as a part of the step, farther the step as a part of the distance"; the levels in half a line. |
| 11 | 1900 to 1902 | "One facing's heat map (slopes 0 to ∞)": a facing is a member. "A depth whose tail falls as 1/d³": its density does, and the share past d as 1/d² [5]. | "Each turned evenly over a quarter turn only"; "whose density". |
| 12 | 1905 to 1907 | "One read gives a direction; two … a distance; three … a curvature." It is so in a plane; in space a direction takes two reads (R1772). And it is three points that fix a circle, with the lengths between them, not three reads. "In rationals" needs rational places. | "In the plane"; "three places on a curve". |
| 13 | 1908 to 1912 | area/R² is a sphere's; on another surface the turn is the curvature added up over the triangle. The half-slope is a fraction only where the corners' coordinates are. And the turn is not the curvature: that is the turn over the area, so much for each square step. | As drafted. |
| 14 | 1909 to 1911 | "Geodesy has used this since Legendre." The rule is older in use than Legendre's stating it, by the histories one reader found, which were not seen at first hand. What is done with it is left unfinished: with a third taken off each angle the triangle is worked out as a flat one. | "Surveyors have long used it (Legendre's rule, 1787)", and the rest of the rule. |
| 15 | 1884 to 1908 | Letters: a and b are the members, then the two angles, then two sides; a in §7.2 is the astronomical unit; c a cotangent and then a side; γ a scale here and the parallax angle in §7.2. | s₁, s₂ for the slopes; p, q, r for the sides; γ kept for the angle, g for the scale. |

## Repairs to §7.2: the error's shape, and the runs on data (25)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 16 | 1919 to 1920 | "A factor of about 1/ε to either side of the corner; its far edge is about B/ε." The factor is 2/ε [6]; the corner being at B/2, the two halves of the sentence do not agree. | "2/ε". |
| 17 | 1917 to 1919 | The error is of the depth, on the bisector. Across the line of sight it keeps falling with distance, and the two together are least at √2 half-steps (PXC run 3). That run 1's prediction was killed, by measuring from the middle, is not told. k is not defined, nor h² + v² = 1. | As drafted. |
| 18 | 1922 to 1925 | "The far limit of the exact ratio γ/sin γ": of what is not said, nor that p is half of γ. "The parallax p is a read": it is a ratio had of two. "A read taken for an extent" likewise. | As drafted. |
| 19 | 1925 to 1927 | "The missing mean with the median kept." It is kept only with the inverses in order on the line closed through ∞, the negative ones past the vertical. On the plain line, with the error as large as the parallax, the middle inverse is 0.71 of the distance, and of the positive ones alone 0.83 [13]. And the median is not Bailer-Jones's (2015) choice, who by one reader's account prefers the mode: it is this paper's. | As drafted. |
| 20 | 1929 to 1930 | "It is the one shown to cause a known difficulty." "It" falls on Lutz and Kelker's bias, just called another thing. The inversion is meant. | "The inversion is …". |
| 21 | 1932 to 1933 | "f = σ_ϖ/ϖ." The runs take the cluster's parallax and never the star's, or a star at or below zero would have no place. | "The error over the cluster's own parallax". |
| 22 | 1934 to 1936 | "The mean of 1/ϖ in groups of 64 no steadier than in groups of 4", and the index 1, are of f ≥ 1. Under f = 0.1 the same run found that mean settling (0.24 and 0.30 where four times is 0.25). | Say so; the same in §13.2's and §13.4's lines. |
| 23 | 1937 to 1938 | "Dropping the non-positive parallaxes and inverting overshoots by 55–270%." The mean of the inverses does, from f = 0.5 up. | "And averaging the inverses … from f = 0.5 up". |
| 24 | 1942 to 1947 | "Every finding holds again." One prediction of run 2 was killed: that run 1's faint offset would come back. The paper gives the change of sign and not the kill. | "All held but one", and the kill. |
| 25 | 1932 to 1969 | Gaia's published correction of the zero point, about 0.02 mas, is in every one of these figures and is not told. Without it 47 Tucanae would come out at 5.1 kpc and not 4.57 [17]. The median declares no prior and leans on that correction. | A sentence, with Lindegren et al. 2021. |
| 26 | 1936 to 1937, 1946 to 1947 | "Every bin's median stays at the cluster's", bounded "to about 0.04 mas at f ≥ 2". In NGC 6397 the bin from 1 to 2 is off by 0.037 already. That is a tenth of the one parallax and a sixth of the other. | "To 0.04 mas from f = 1 up", with the claim. |
| 27 | 1938 to 1939 | "The prior's 4.6 kpc" is the middle of the stars' distances, not the prior's length, which no run looked up. The cluster's 2.4 is not given. | "Sit near 4.6 kpc against the cluster's 2.4, drawn toward the prior". |
| 28 | 1950 to 1951 | "For exactly the share the error model says." In one bin it is 59.9% against 62.7%, 3.7 standard errors off [12], inside the 3 points the plan allowed. | "Within 3 points of the share". |
| 29 | 1955 to 1957 | "The prior's narrowness is what its coverage pays for." In the one bin where its interval is the wider it covers 51% against 67%. It is where the prior puts it that does it. The widths are over the stars whose read is finite. | "Its coverage falls by where its prior puts it, and not only by its narrowness". |
| 30 | 1964 | "In all 27 clusters at 6 kpc or more." The run judged 26 [16], and 26 of its 32 stand that far. The slip is the plan's. "Missing short": 99.5% to 100% of the misses. | "26". Also in §13.2, *Reads and Writes* twice, and two plans. |
| 31 | 1958 to 1964 | That 47 Tucanae, already SPX's, is 28.5% of these members is not told, nor the bin from 0.2 to 0.5 (65.3% against 63.8%). | A clause for each. |
| 32 | 1964 to 1969 | "The read held again." Two of OCB's five predictions were killed, that the prior would cover badly and that it would miss to one side in every cluster, and neither is told. The read's bands were wide, 57% to 76%, which the plan calls a weak test. The clusters' distances are by Gaia's own bright members, where the other runs' are not Gaia's. | As drafted. |
| 33 | 1968 to 1969 | "7% in the far halo to 79% here, is set by where its prior lies." The 7% is past f = 5 and the 79% from 0.5 to 1. At like errors: 64% and 79%, 52% and 74%, 29% and 74%. The 7% is of all 32 clusters besides. | "At f from 2 to 5, 29% there and 74% here". Also twice in §13. |
| 34 | 1969 to 1973 | "Each with its authors' quoted error": 26 of the 583 have none. Chen and Ratra's range begins at 67 and not 66. | "Nearly all"; "within one unit of". |
| 35 | 1974 to 1977 | "The inverse-variance mean … is 66.4." That is with the stray entry struck out after the run. By the rule as fixed it is 19.7. The prediction about it held only by the stray, and its second half fails without it. | Say which is which. |
| 36 | 1978 to 1980 | "Heavy enough for the median to hold and the mean to fail." With ν = 2.1 there is a mean and it settles; it is about 1.8 times as wide as the median [14], and its quoted error is far too small. | "For the median to do better and the mean's quoted error to be worthless". |
| 37 | 1980 to 1981 | "Bailey's 'newest heaviest' fails … with lighter tails." The marks are not round Bailey's words. The two halves' ν, 2.1 and 2.8, differ as much or more in about a quarter of pairs drawn from one law [15]. What does differ is the width, 1.71 and 1.04. | "Does not show in this list: the later half scatters less against its errors, and the tails cannot be told apart". |
| 38 | 1958 to 1981 | Harris, Gott et al., Chen and Ratra, Chen, Gott and Ratra, and Bailey are cited and not listed. "Code and data" has none of PLX, SPX, GCP, OCB and HMD under §7. | Add them, each looked up. |
| 39 | 1915, 1932 to 1981 | The heading says "[exact]" and most of the section is data. Five runs stand in one paragraph of fifty lines, "a reproduction" said five times. The last, the published values of H₀, is not about parallax. | "[exact, data]"; a paragraph a run; the coverages in one table; "all are reproductions" once; the H₀ list at the end of §7.3. |
| 40 | 1932 to 1981 | The same figures stand nearly whole in §13.2's rows. | Keep them here. Whether §13's rows are cut is left for the reading of §13. |

## Repairs to the end of §7.2 and to §7.3 (9)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 41 | 1995 to 1996 | "On Cosmicflows-4 …, Hubble's rungs are not (slopes 0.79 and 0.16)." They were set against the middle distances of NED-D 17.1, which the paper never names and which asks to be. The errors are left out: 0.79 ± 0.05 on 5 galaxies and 0.16 ± 0.23 on 14. Cosmicflows-4 is the next sentence's. | As drafted. |
| 42 | 1994 to 1997 | "Flat" is of an offset and "against 1" of a slope, and neither measure is said. "A stretch, a ruler of another kind" is not shown: 0.16 ± 0.23 is no slope at all, so those distances hardly rank the galaxies. That the nearer rung joins two calibrations is left out. | As drafted. |
| 43 | 1997 to 1998 | The drift "belongs to the 58 galaxies". Against what is not said (the Hubble flow past 3,000 km/s), nor that it was seen after the run, from a loop that failed to close and killed a prediction, after two more had been killed on the same table. Why those galaxies drift was not tested. | As drafted. |
| 44 | 1998 to 2001 | "A network of loops … locates a misread link", and two lines on "a misread link shows as a gap …, without saying which". One is of a network and the other of one loop, and it reads as a contradiction. It needs that one link alone is wrong; four methods did it and three never. | One sentence, as drafted. |
| 45 | 1991, 1999 to 2000 | "As a tower" is not explained. "Read as a chain of pivots, each rung is a link": a rung moves no pivot, it carries an amount to a farther kind. | Title "The distance ladder"; "as a chain of links, each a factor", [reading]. |
| 46 | 2003 to 2004 | "The shape improved as N^(−0.49)." That is the second run. The first gave −0.39 and was killed: its fit, by least squares on the lines, has a fault of its own that more standpoints do not take away. | As drafted. |
| 47 | 1983 to 1984 | "Lets a count (of light, as of ticks) give a length, d = √(L/4πF)." F is not defined and is no count: it is power for each area, an amount. It wants the collector's area and a clock carried in too. Also left out: light sent alike every way, none lost on the way, and no redshift. | As drafted. |
| 48 | 1984 to 1986 | "The receiver's own form … (Δ/d)², needs no π." Δ is not defined here. The share alone gives d in the source's breadths and no length, so it does not stand in for the candle. | "The share a source of half-breadth Δ fills goes as (Δ/d)², and gives d in Δ's". |
| 49 | 2003 to 2007 | "Statistical error, which more reads average down": where the errors have a finite spread, as these made ones have, and not by §7.1's. None of LTH, LTR and STC is named, so no figure can be traced from here. | Say it, and name them. |

## The passages, as they would stand

The error of a depth, in §7.1 (rows 1 to 4, 7, 8, 11):

> Let each direction be off by an angle whose slope is a Cauchy of scale g, the two apart from each other. This is put
> in, and is not what an instrument's errors are (§7.2). Then the depth worked out is exactly a Cauchy, at every g and
> not only at small ones, and its point is the same sum done on the reads' points: D = B/conj(w₁ + w₂), with
> w = (c + ig)/(1 − igc) and c = 1/s. Rays that do not meet ahead are part of the law, as negative depths (PXS, by
> seeded draws; two bounds of its first run were too tight, were killed, and were set again and met). For a thing
> straight out from the step's middle, at half a step, the point keeps the true distance as its size and is turned by
> 2·arctan g, so the middle depth, d·cos(2·arctan g), is a little short. For small g the depth's relative error there
> is a Cauchy of scale g(k + 1/k), k = d/(B/2), least at half a step. For a thing off to the side it is
> g(k + (1 + x²)/k), x how far its foot is from the middle in half-steps, and least farther out, at k = √(1 + x²).
>
> Two things leave the family. How far across the line of sight a thing lies is a ratio of two sums, with a density that
> grows without end over each standpoint. And two standpoints each turned evenly over a quarter turn only give a depth
> whose density falls as 1/d³, and which has a mean. Repeating the reads does not narrow the law by the mean: the mean
> of a hundred depths' inverses is as wide as one. Their median narrows, 9.4 times over a hundred.

The turn round a triangle, in §7.1 (rows 13, 14):

> On a sphere of radius R a direction carried round a triangle comes back turned by the triangle's excess, its area over
> R² (Girard), and where the corners' coordinates are fractions so is the slope of half that turn (Van
> Oosterom–Strackee). The turn over the area is the curvature, so much for each square step; in metres it needs a
> measured base, as parallax does. Surveyors have long used the excess: a third of it is taken from each angle and the
> triangle worked out as a flat one (Legendre's rule, 1787).

The error's shape, at the head of §7.2 (rows 16 to 20):

> For a thing on the bisector, at d = k half-steps, sin γ = 2/(k + 1/k), γ the angle the baseline fills. The relative
> error of its depth, for each unit of error in γ, is 1/sin γ, least at k = 1 and the same at k and 1/k. This is the
> depth's alone. Across the line of sight the error over the distance goes on falling with distance, and the two
> together are least at √2 half-steps (PXC; its first run took the distance from the baseline's middle, which mixes
> them, and a prediction was killed). With angles told to a step ε the relative error is under one over a factor of
> about 2/ε to either side of k = 1, out to about B/ε. Past it a thing has a direction and no distance.
>
> In practice d = a/tan p, a the astronomical unit, half the baseline, and p = γ/2. The parallax is a ratio, had of two
> reads and moved by no change of unit; d in astronomical units is an extent, and in metres an amount. The rule
> σ_d/d = σ_p/p is the far limit of an exact one, whose factor is γ/sin γ. An inverse of a parallax with a Gaussian
> error has no mean. Its median is kept, if the inverses stand in order on the line closed through ∞ with the negative
> ones past the vertical; on the plain line it is not.

What OCB found (rows 32, 33):

> In the disc (OCB: six open clusters at 3 to 4 kpc, chosen by a rule fixed first, 7,304 faint members, each cluster's
> place from its own bright members, so that a fault of Gaia's they share would not show) the read's interval held 67.7%
> to 71.3% from f = 0.5 to 5, inside bands so wide that this is a weak test. The prior's was foretold to cover badly and
> to miss to one side in every cluster, and both were killed: it held 78.8%, 74.2% and 73.9%, better than the read, for
> the clusters lie near the prior's length. At f from 2 to 5 it holds 74% here and 29% over the globular clusters.

The ladder, §7.3 (rows 41 to 46):

> A rung's error is one factor only if its distances rise one for one with distances had otherwise. Against the middle
> values of NED-D 17.1, Hubble's (1929) do not: in logarithms the slopes are 0.79 ± 0.05 for the five nearer galaxies
> and 0.16 ± 0.23 for the fourteen placed by their brightest stars. Those fourteen are hardly ranked at all, and the
> five join two calibrations (LTH, LTR). On Cosmicflows-4 (Tully et al. 2023) the Fundamental Plane and the type Ia
> supernovae drift apart with distance on the 58 galaxies that have both. Each was then set against the Hubble flow. A
> loop that should have closed did not, which killed a prediction, and it was seen afterward that away from those 58
> neither drifts by more than 0.016 mag a magnitude. Why the 58 do was not tested. A loop that does not close says that
> a link is wrong and not which. If one alone is wrong, loops that share links can name it: in exact arithmetic four
> methods did so every time, and three never.
>
> In a simulation of our own (STC) 20 landmarks were read by 16 to 4,096 standpoints, each direction off by a Gaussian
> error, with one length carried in at 1%. A first fit, least squares on the lines, improved the shape only as N^(−0.39)
> and was killed: it has a fault that more standpoints do not take away. By maximum likelihood it was N^(−0.49). The
> size kept the carried length's 1% all through.

## Seen on the way, outside these lines

- "27" for 26: §13.2's row, *Reads and Writes* 7241 and its table of runs, `plans/gcp-plan.md` and
  `plans/stock-take-2-dec-2026.md`; a dated note in the two plans, and a change note.
- §13.2 and §13.4, "the mean of the reciprocal never settles" with no f (row 22); §13.2 and §13.5, "7% to 79%"
  (row 33). They are the same slips and would go with these repairs.
- §13.5's first row, "it declares less": the zero point is declared by both routes (row 25).
- §11 names only Hubble's rungs among what the ladder's runs failed at (row 43).
- `plans/hmd-plan.md` gives Bailey's trend as the abstract's, and one reader found it not there. Not checked by me.

## Set aside

- That parallax should not be called a read at all, being two. The paper's own word for its interval, "the read's",
  names the route and is used all through §13.
- That §7.1's three levels be cut whole. They are the ruling's, and half a line keeps them.

## Read and found to stand

Worked again: 1/s₁ + 1/s₂ and the circle s₁·s₂ = 1; the exact law and its point; the density over each standpoint and
the tail of two quarter turns; 1/sin γ, the far edge B/ε, π/2 at the corner and 16% at or below zero; Menger's formula
and Girard's; d = √(L/4πF). Read against the runs' outputs: every figure of PLX, SPX, GCP, OCB and HMD but those in the
table; the 6.6% and the f ≥ 5 kills, told rightly; the 58 galaxies and the 0.016; the 1% and the 99%.

Not checked: the runs' data against their archives, or Legendre's and Girard's pieces in the original; Tully et al.'s
volume and page; STC's 99% by running it again.

## What was done

28 December 2026 (Tom, asked whether to make the 49 repairs: "yes"). All 49 are made, and §7 is written through again
besides the drafted passages. Otherwise than listed or drafted:

- Row 15: s₁, s₂ and p, q, r as said, and g for the scale, so that γ is the angle alone.

- Row 38: Hunt and Reffert, Menger and NED-D's own paper are added too, eight references in all, each looked up. Girard
and Legendre are named with no entry: neither was seen at first hand.

- Row 40: §13.2's rows are in step and not cut.

- Row 43: that a second prediction on Cosmicflows-4, on the size of the errors, was killed is told as well.

- What lies outside the lines is done: the 27 for 26, the "7% to 79%" and "never settles" wherever the papers have them,
and dated notes in two plans and the second stock-take. HMD's plan has one on Bailey, whose abstract was read and does
not have what the plan puts in it. SPN's old entries and the archive are left as they were.
