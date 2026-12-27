# *Reads and Writes in Physics*, read cold: sections 6.1 to 6.3

27 December 2026 (Tom, asked whether to read them next: "yes, read sections 6.1 to 6.3 cold").
`papers/reads-and-writes-physics.md` as it stood at 61d4f01f, lines 905 to 1019: §6.1, the inverse square, §6.2, the
near field, and §6.3, the stars. The opening and §1 to §5 were read before (`plans/physics-cold-1.md`,
`plans/physics-cold-2.md`), and §6.4 on is to follow. A Claude that had not seen the work read lines 1 to 904 for what
these pages lean on, and then these straight through. I read them too, and neither saw the other's list first. Each
point below was then checked in the paper, in the rulings, in the run's own plan, or by calculation
(`runs/physics-cold/third.py`, its parts named in brackets). Line numbers are the paper's as it stood. There are 31
repairs, and none of them needs a ruling: where a point turns on one, the ruling is there already, and is named.
Nothing in the paper was changed by the reading.

**In short.** The geometry holds: every formula in §6.1 and §6.2 was worked again and is right. What is wrong is
mostly said about it, or about the data. Three matter most. §6.3 says that the K0 giants were taken "where the
catalogue is complete", and the run's own later note says that it is not complete there; none of the slopes has its
error, and one that is given as d^(−2.02) is −2.02 ± 0.16. §6.2 says that the corner holds "where the light counted is
a share of the directions", and one of its two counts that fail is just such a share. And the two sentences on
Kelvin's image give a grounded ball a potential it does not have.

## What was done

27 December 2026 (Tom, asked whether to make them: "yes"). All 31 are made as listed below, with these differences.

- Row 1: ESA 1997 stays, for the catalogue, with van Leeuwen 2007 for the distances.
- Row 5: "a receiver open to every direction, a distance d straight out from its middle", since the formula is for
  that place only.
- Row 7: the ratio of the two shares is "that of the discs' areas", which is what "leaves the sizes" meant.
- Row 13: "as an extent, from two standpoints a baseline apart, or as an amount, from a thing of known size or a
  baseline in a unit", which is §1.3's sorting.
- Row 14: the even spread is also "of one mix of brightnesses throughout", which the second reader had and the row
  left out.
- Row 24: a and b stay as lengths in §6.1 and §6.2, and the opening of §6.1 says that they are no members there. The
  two slopes of the thumb's sphere are s₁ and s₂, named once as §2's v/h and v₂/h.
- Row 27: the exponent is "within a few times 10⁻¹⁶ of 2". The paper cited was not opened.
- Row 28: all three of NRF's failures are in the paragraph on the corner, the third being that no switch would be as
  wide as the sphere's.
- Not on the list: "three cosines are the heat" in §6.1 is now "the Cauchy's", since §2's heat is two of them.

*Reads and Writes* §13 has the two phrases of "Seen on the way", with a change note. Checked: every figure in §6.1 to
§6.3 before and after, so that the only ones gone are 1.229 and 1.227, rounded to 1.23 with their errors, and one
telling of 1.2 and of 1.5. Titles and pages of the two references are from arXiv and Crossref. `papers/physics.md`,
the working record, is as it was. `npm test` was not run, since no page is touched.

## Repairs: said as so, and not so as it stands (16)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1006 to 1009 | "K0 giants where the catalogue is complete as d^(−1.93) (533)." Of the 533, 103 are fainter than the limit [12]. The run's plan says so in a later note, and `papers/physics.md` calls the premise false. The slopes have no errors: they are −2.02 ± 0.16 and −1.93 ± 0.15, and without the nearest star the dwarfs' is −1.94 ± 0.23. So what is checked is the bookkeeping, as the plan says, and not the law. | As drafted below. |
| 2 | 964 to 966, against 923 to 924 | "The corner holds where the light counted is a share of the directions." A plain solid angle is a share of the directions, and fails. And the angle that fails here is the line's of §6.1, whose "median is exactly at b = d". Two things are being asked, where the count is a half and where the light's slope is half way [3]: the disc by the cosine has both at 1; the line, all directions alike, at 1 and 0.72; the disc by plain solid angle at 0.58 and 0.79. | As drafted below. |
| 3 | 973 to 974; 984 to 985 | "The reason a point charge's potential outside a ball is that of its image inside." Outside a grounded ball the potential is the charge's own and the image's together. What the image stands for is the charge gathered on the ball [7]. And "the potential over the whole grounded sphere is a sum held whole": that potential is nought. | "the reason the charge gathered on a grounded ball acts, outside it, as one image inside"; "the charge gathered over the whole ball, which the image stands for, is a sum held whole". |
| 4 | 951 to 953 | "With the foot outside the source the exchange mirrors instead." Not for every source. A square beside the foot misses by 0.6% of its greatest light, a triangle by 1.1% [5]. The run's plan has the condition. | "With the foot outside, and the near and far edges' distances multiplying to c² along every direction, …". |
| 5 | 912 to 914, 923 to 925 | The bold line says that the paint per direction does not carry the law, being the same at every distance. Four bullets on, a line's paint falls "as 1/d on every direction it covers". A bare line has no breadth, and what falls is the angle that its breadth would cover [1]. Nor is it said that the receiver is open to every direction alike. On the flat receiver of the bullet before, the slope at b = d is −1.5 and not −1.637 [3]. "Its slope" is the light's and reads as the share's. | "An even line too thin to show a breadth … gives a receiver open to every direction …: light per angle along it falling as 1/d, the angle its breadth would cover, and …"; "The light's slope …". |
| 6 | 915 to 916; 939 to 940 | "Irradiance is the paint times the solid angle", and the disc's light "exactly its share of the front hemisphere". On a flat receiver each direction counts by its cosine. At d = a the plain solid angle is 0.59π and the light 0.50π; the plain share is 0.29 and not ½ [2, 3]. | "each direction counted by the receiver's cosine", in both places. |
| 7 | 944 to 945 | The product of the two reads gives "the distance in their geometric mean". Only far off: for discs of radii 1 and 2 it is out by 129% at a distance of 1, and by 2.5% at 10 [4]. The ratio is exact everywhere. And "two discs read each other", where no thing reads (R1679). | "Of two discs facing each other, each catches a share of the other's light. The ratio of the two shares leaves the sizes, at any distance; their product, far off, gives the distance in units of the sizes' geometric mean." |
| 8 | 1000 | "The same line runs through every law with a 4π in it." The uncertainty rule has h/4π, two turns of a phase, and nothing spread over a sphere [10]; Coulomb's 4π goes and comes with the units. | "through the laws whose 4π is a source's total spread over every direction". |
| 9 | 1013 to 1016 | "The 1.2 reads the world's shape, between a sphere's 1.5 and a slab's 1.0." A slab seen from inside flattens the count toward the poles and hardly at all in the plane [11], and the two are alike, 1.23 each. The run's reading says so: "The disc alone does not explain it." The range is not said: V 4 to 7.3. | As drafted below. |
| 10 | 957 to 958 | "All checked to 10⁻⁵⁰ in exact arithmetic." The paragraph before is at 40 digits, with two predictions killed; the arithmetic is at 50 digits and not exact; the lens's fourth cosine was in no run, and the plain solid angle in another, NRF. The run, ISR, is not named, and what was killed cannot be told from the words. | Above "Near and far": "The emitter, the line, the dimension and the counts were checked to 10⁻⁵⁰. One prediction failed, by my arithmetic: for a source sending by the cosine, half the light lies within d/√3 along one line across, and not √(2/3)·d. [exact: ISR]" |
| 11 | 950 | "At the power of the foot √(a² − b²)." The power is a² − b². | "at the root of the foot's power, √(a² − b²)". |
| 12 | 949, 953 to 954 | The corner is the geometric mean of the radii, and where a shape does not pair it misses by "about 0.16 times its third central moment", the square "at its own corner". At the geometric mean it is twice that, 0.31 to 0.33; the 0.16 is with c moved a little to make the worst miss least [6]. The unit, πL, is not said. | "by about a third of its third central moment, in units of πL, or half that with c moved to where the worst miss is least (the ellipse 1 : 2 then by 8·10⁻⁴, the square by 1.2·10⁻⁴)". |
| 13 | 934 to 936 | 1/d² needs d "from two standpoints a baseline apart or a kind carried in (a standard candle)". A candle gives d by 1/d² itself. And by §1.3 a kind gives an amount, a baseline alone an extent. | "from two standpoints a baseline apart, or from a thing of known size". |
| 14 | 912 to 913; 936 to 937 | Two conditions lost. Brightness along a direction is the same at every distance in clear space, as 1119 says. And N(> S) falls as S^(−3/2) for a spread that is even, without end and not dimmed on the way; one that ends flattens to nothing among the faint [11]. | "in clear space"; "spread evenly without end, with nothing dimmed on the way". |
| 15 | 932 to 933; 1141 | "The falloff belongs to every read", and the next bullet, "1/d² needs distance". No read has a falloff: it holds no distance. What is meant is that both counts have it. And the write "read at its place in all directions this way" is two vantages' reads (R1774). | "The falloff is in both counts, the corner only in the one with a face. A write is summed this second way, by the reads of two vantages at the place, back to back (R1774)"; at 1141 "in both counts". |
| 16 | 980 to 981 | The Cauchy on the screen is "open to a horizon it never reaches". In slopes; the pair reaches it, in K equal steps, as 306 and 103 say (R1736). | "open, its horizon at no distance along the screen, though the pair reaches it". |

**Row 2, drafted**, from "Counted instead" to the end of the paragraph:

> Two things can be asked of any source: where the count of its directions is a half, and where its light's slope is
> half way. The disc, counted by the receiver's cosine, has both at s = 1. A thin line received from every direction
> alike has its half there (§6.1), and its slope half way at 0.72. A disc counted by plain solid angle has neither,
> 0.58 and 0.79, and no symmetry. So the corner is the cosine's: with it the count is one of two parts, 1/(1 + s²) and
> s²/(1 + s²), and the exchange swaps them. [exact: NRF; that the line and the plain disc would do as the first did
> was predicted, and failed]

**Rows 1, 9, 17 and 18, drafted**, the whole of §6.3:

> - **Light falls as the inverse square of distance, for one kind.** On the Hipparcos stars, with distance from
>   parallax (van Leeuwen 2007, through the HYG database) and kind from the spectrum, G0–G5 dwarfs within 23 pc fall
>   in light as d^(−2.02 ± 0.16) (83 stars). K0 giants from 20 to 140 pc fall as d^(−1.93 ± 0.15) (533). That range
>   was taken to be complete and is not: one giant in five there is fainter than the catalogue's limit. This checks
>   the bookkeeping, and not the law. A kind is a bridge with a spread: the giants' light scatters by 1.4 doublings,
>   where under one was predicted, and about one star in ten labelled K0 III is too faint to be a giant. [data: MAG,
>   CNT]
> - **Number grows nearly as the cube of distance, within 100 pc.** On the Gaia Catalogue of Nearby Stars (Gaia
>   Collaboration, Smart et al. 2021), four classes of main-sequence stars, told by colour and absolute magnitude,
>   grow in number within d as d^2.93 to d^3.00 from 25 to 100 pc. The four together do so alike in the plane (2.94 ±
>   0.03) and toward the poles (2.92 ± 0.02). This was looked at after the run. The run's own four predictions failed,
>   two of them through a quality cut that takes out more near stars than far ones, and one because a colour alone is
>   not a kind (§11). [GCN, not predicted]
> - **Counts by light need no distance.** From V 4 to 7.3 Hipparcos's stars grow in number as S^(−1.23) in flux, alike
>   in the plane (1.23 ± 0.03) and toward the poles (1.23 ± 0.04), where an even spread gives S^(−1.5). A flat layer
>   of stars would bring that down to 1.0 over the whole sky, but toward the poles first and in the plane last, so the
>   layer alone is not the account. Most of those stars lie past 100 pc, in a thin layer of luminous kinds seen
>   through dust. How much each does is open. [data: CNT]
>
> The distances are extents, in the baseline's length, and amounts once the parsec is in metres. No unit moves the
> exponents. A count by light is a count, and it was had with no distance.

## Repairs: one line against another (6)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 17 | 933 to 937; 1013, 1018 to 1019 | "Counts by flux are a read", "counts by light are a read", "the distance-based results are extents". By §1.1's table a count is a count, a description laid over things, and a flux is an amount, which a change of units moves (R1902). The results are exponents, the same in parsecs and in metres; it is the distances that are extents. | "counts by flux need no distance", as drafted above; at 934 "Make the world k times as large with the paint fixed, and …". |
| 18 | 1010 to 1012, against 269 to 270 and §11 | Marked [data], which §1.4 keeps for a prediction written before the data were opened. All four of the run's predictions failed. These figures were looked at afterwards, and its plan says "None of it is a prediction". §11 tells the failures; here nothing does. "By colour" alone is what the fourth failure was about: it takes the absolute magnitude too. | As drafted above. |
| 19 | 975 to 976, 982, 989, 997 | "The read's law per unit of the sphere's area", "reached whole by one read, every direction in front landing once", "the read's two-dimensional Cauchy". In space a read is home and one place across, and the front hemisphere is the reads toward every place across, taken together (R1772). At 976 "its even law" is the sphere's. | "one vantage's reads, taken together", at each; "the sphere's even law". |
| 20 | 987, against 982 | "A third sphere sits between those two." The paragraph before names two spheres, and the thumb's sphere is one of them, "the sphere about the standpoint". The two it lies between are the screen and the sphere through P. R1512 has three surfaces. | "Between the screen and the sphere through P lies the sphere about P, touching both at the pick: the thumb's sphere, …". |
| 21 | 960 to 971 | One heading and two near fields. In the first paragraph near and far part at the corner, d = a, a source's distance against its size. In the second they are the parts of a ray nearer and farther than one thumb, and part at home and not at the corner. The change is not said. | "Near and far have another sense, by distance along a ray, d ≤ H and d ≥ H. These part at the pick and not at the corner, and have their own surfaces, both set by one pick." |
| 22 | 955 | "The rule a reading." §1.4's reading is neither proved nor tested, and this rule follows from the integral, both ways, and was tested. | "the rule follows from the integral; whether it is stated elsewhere was not searched for". |

## Repairs: cannot be followed as they stand (6)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 23 | 947 to 948 | "A flat source is met from the foot of the axis only through its edge's slope ρ(φ)/d." The foot lies in the source's own plane, where there is no d. It is met from a height d above the foot; and ρ is not said. | "met from a height d above the foot of the axis only through ρ(φ)/d, ρ(φ) how far the edge lies from the foot in the direction φ, crossed once in each". |
| 24 | throughout | Letters. E, L, λ and Δ are never said, nor σ, the slope. θ (926) and α (931) are one angle. a is the disc's radius and a slope (988), b half a line's length, the foot's distance from a centre and a slope, and the front matter says that a and b are the other paper's h and v. s is d/a at 963 and a slope off the look at 976. | Say E, the light on unit area; L, the brightness; λ, a line's power per length; Δ, half the source's breadth. Keep θ. The foot's distance f. The two slopes v/h and v₂/h, as at 314. At 976, "s here the slope off the look". |
| 25 | 940 to 942 | The disc's light is "the heat of §2, met as light". §2's is a weight per unit of slope, and this is a share, all that lies inside a cone whose edge stands at slope a/d, the other way up. They have one form. | "which has the form of §2's heat, though it is a share and not a weight per unit". |
| 26 | 964 | "A sphere counted from its surface does the same." The same middle and the same symmetry, by another slope, −2s/(1 + s), s the gap over the radius, with a switch twice as wide. | Say so. |
| 27 | 1006, 909; the runs | The stars' distances are of van Leeuwen's reduction of 2007 (α Centauri at 1.3248 pc and not 1.3475), taken from the HYG database v3.8, whose licence asks for its name. The paper has ESA 1997. That the exponent is tested "to extraordinary precision" has no source; it is the electric force's, to about 10⁻¹⁶ (Williams, Faller and Hill 1971). ISR, NRF, MAG, CNT and GCN are named only in "Code and data". | Cite the three, with HYG in "Code and data"; a mark with the run at each. |
| 28 | §6.2, §6.3; §11 | Failures told nowhere in the paper: the giants' scatter; the giants counted by distance, 2.58, and by light, 1.10, against 3 and 1.5, on that label; and that the thumb's sphere is the only surface on which the front lands evenly by area, where one swept round by a lemniscate does too. | The first as drafted above. The second in §11's "Star counts". The third, a sentence at 989. |

## Repairs: told more than once (3)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 29 | 919 to 920, 928 to 929, 1109 to 1115 | That the height is 1/d² only in three dimensions, three times. | Cut the bullet at 928, its pointer to §6.4.1 going to 920. |
| 30 | 934 to 936 and 943; 936 to 937, 1014 and 1018; 976 to 977 and 992 to 994; 980 to 983 and 1002; 930 to 932 and 1138 to 1142 | Five more, twice or three times each: a source's size held fixed for 1/d²; counts by flux need no distance; the points match and the measure does not; which vantage holds which; a payload summed with no face. | Once each, at 934, 936, 992, 980 and 930. |
| 31 | 939 to 943 and 962 to 964 | One disc, on its axis, told as a share and then again as a slope with the same corner. | At 962, "§6.1's disc, told by its slope: …". |

## Seen on the way, outside these lines

- *Reads and Writes* §13, "Light: the inverse square as density and paint" (4823 to 4848), tells the same. It has the
  stars' two slopes with no errors and nothing of the giants (row 1), and "the falloff belongs to every read" (row
  15). A phrase each, with those rows when they are made.
- §6.4.1's "It keeps the inverse square and loses the corner" (1138 to 1142) is in row 15 and row 30. The rest of it
  is the next reading's.

## Set aside

- The reader has the K stars growing as 2.98 in the plane and 2.85 toward the poles, so that "alike" would be of the
  four classes together only. The two are 1.4 errors apart [13], so they are alike as far as this tells.
- The two M classes stand 3 to 4 errors under 3 (2.93 ± 0.02), as a layer that thins upward would have it. The draft
  says "nearly".
- The reader's errors for row 1 are by least squares, ± 0.13 and ± 0.12. Mine are by resampling the stars, since the
  giants do not scatter evenly.
- One check of ISD's is 1.5·10⁻³⁹ and not under 10⁻⁵⁰. It is on a number of 10¹², and holds to 10⁻⁵¹ of it.
- I had asked whether a glowing thumb's sphere lights the screen as the source at its centre does, as 990 to 992 have
  it. It does, exactly [8].

## Read and found to stand

Worked again by the reader or by me: P/2 times the Cauchy, the half caught and the cos³ law; the lens's fourth cosine;
−1 − 2/π; that sin^(D−1)θ has its exchange only at D = 3, and that along one line across it is the Cauchy at every D;
(1 − cos α)/2 and its (a/d)²/4 far off; 1/(1 + s²) and its exchange; the pairing, both ways, by the symmetry of ln ρ;
the shapes ½·cos nφ, √(a² − b²), the tangent length and √(r₁r₂); −2s²/(1 + s²) and its symmetry; the inversion, H²
along each ray, and which surface is within a thumb; the circle's even landing; √(1 + s²)/2; the thumb's sphere, its
area and 2πH²; 1 − 1/√(1 + r²) and its half at √3; and the stars' slopes and counts, against their runs' plans and on
the tables themselves. The pointers to §6.4.1, §6.5 and *Reads and Writes* §7 and §11 are right.

## Not checked

No paper cited was opened. The rule for which sources pair was not searched for. The table of nearby stars is a fresh
copy from VizieR, with the plan's 331,312 rows; its checksum is not the plan's, the file's heading having the day it
was fetched. No run was made again. `npm test` was not run, since no page is touched.
