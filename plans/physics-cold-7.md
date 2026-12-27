# *Reads and Writes in Physics*, read cold: section 6.4.4

27 December 2026 (Tom, asked whether to read it next: "yes, read section 6.4.4 cold").
`papers/reads-and-writes-physics.md` as it stood at 57651db0, lines 1650 to 1684: §6.4.4, what is taken as given, and
the runs on measured ground. The opening and §1 to §6.4.3 were read before (`plans/physics-cold-1.md` to
`plans/physics-cold-6.md`), and §6.5 on is to follow. A Claude that had not seen the work read these lines too, with
what they lean on. My list was made first and was not shown to it. Each point below was then checked in the paper, in
the rulings, in the runs' own plans and outputs, in the two sources that are open, or by calculation
(`runs/physics-cold/seventh.py`, its parts named in brackets). Line numbers are the paper's as it stood. There are 27
repairs. One of them touches a ruling's words (R1315), and a wording for it is offered below. Nothing in the paper was
changed by the reading. The repairs were made the same day, below.

**In short.** The figures come out as the runs have them, all but one, which is a rounding. What is wrong is what is
said of them. Four matter most. The section says that a curve's width tells where a thing is "unmoved by the
neighbours", and nineteen lines on that the neighbours move the depth 14%. The second is right, and in general a
neighbour moves the depth as well as the mass (row 1). It says that the Birmingham curve "held the whole site's mass",
which a fit over 8 m of road does not (row 2). It sets the Březno masses against 75 to 97 t/m "from the clay's measured
density", where the authors measured that density three ways. The one they take for the nearest gives 61 to 68, and the
run's 71 and 61 are at it and not short of it (row 6). And it does not say that at Březno the predictions were written
with the values already seen, nor that over the one other site where the rule was tried, a cave 24 ft down, it reads 7
ft (rows 9 and 10).

## What was done

27 December 2026 (Tom, asked whether to make them and record the wording: "yes, make the 27 repairs and record the
ruling"). All 27 are made as listed below, the section as drafted, and the wording is R1920. With these differences.

- The draft had "the data cannot tell the neighbours from a wall". That rested on DEN's lined figure, which row 4 has as
  wrong. In its place: the wall would account for about a third of what is short, (7,454 − 6,320)/(7,454 − 3,778).
- §6.4.3 said that "the one profile here on even stations over a depth known from plans" lies too deep for its stations
  to show anything. There are three, with Březno's two, and all lie too deep, their half-ripples under 10⁻⁷.
- The passage on Březno's depths says that the values, and not the half-width, were read from the figure and fitted.

The lines of "Seen on the way" are put right too: §1.3, §4.5, §6.4.1 and §6.5 of the paper; *Reads and Writes* §13, with
a change note; essays 4 and 33 and `papers/essays/corrections.md`; `papers/physics.md`; a note beside R1302, R1311 and
R1315; and a dated note at the end of `plans/den-plan.md`, `plans/ocd-plan.md` and `plans/abr-plan.md`.

Checked: each figure of the new section against the script's output or the runs'; the two new references by Crossref and
OpenAlex; every ruling named before is still named, but for R1435, which R1632 replaces; the map and the claims page.
`npm test` was not run, since no page is touched.

## Repairs: said as so, and not so as it stands (14)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1657 to 1658, against 1677 | "The width reads where, unmoved by the neighbours." Nineteen lines on, "The neighbours move the depth 14%". And in general it is not so: beside a rod one deep, a second with three tenths of its mass moves the depth read by 13 to 36% and the mass by 5 to 47%, and by its place it is now the one and now the other that moves more [5]. R1315 has the words, and in the same entry the 14%. | "A neighbour moves both", with the cases, as drafted. A wording for the ruling is offered below. |
| 2 | 1677 to 1679 | "The curve held the whole site's mass, and naming it the tunnel's made it 49% short." The fit is a rod's, over 8 m of line. It takes in something of whatever is near and is no body's mass, the site's neither. And the 14% and the 46% are of two computed curves. The readings, with the depth known to 24% and the mass to 38%, tell neither. With two walls put where the authors' model has them, at a made-up 600 kg/m³ over the soil, all the mass there is halved, and the fit reads 7% more [5]. | "What is short is mostly the site's doing"; the two curves said to be computed, as drafted. |
| 3 | 1677 | "The mass 46%", as the height's own. The height at the foot moves by 30%. The mass is the height times D₁D₂, so the depth comes into it a second time and brings the rest [4]. | As drafted. |
| 4 | 1676, 1678 | "Against the plans' −7,454." That is the authors' model, a void with no wall. Their article has a wall of concrete 0.2 m thick round a tunnel 2 m by 2 m inside, which makes it about −6,300, with the wall at 2,300 kg/m³, and the data 1.8 errors off [3]. It is not said that the figure is a model's, nor that the authors, putting the tunnel's size and the ground in, have the soil's density back from these same readings at 1.80 ± 0.15 g/cm³, no part of it short (Stray and others 2022, read for this). | As drafted. |
| 5 | 1676 | "Killed at 2.6 errors." The mass and the depth are tied, at 0.94, and the 2.6 is by the straight-line error. With the mass held at −7,454 and the depth let go where it will (2.38 m) the fit is worse by 4.5 in χ², 2.1 errors [3]. And with the depth held at the model's, as OCD held Březno's, the mass is −5,130 ± 680, 31% short and not 49%. The kill stands, by both its clauses. | "2.6 errors, or 2.1 where the depth is let move with the mass"; and the mass with the depth put in. |
| 6 | 1665 to 1666 | "75–97 t/m from the tunnel's size, lining and the clay's measured density." The range's low end takes the clay at 1,950 kg/m³, which no one measured. The authors measured it three ways. At the tunnel's level, read off their Figure 3, it is about 1,720 by the log in the borehole, 1,860 by water content and 2,170 by weighing, and these make 61 to 68, 70 to 77 and 89 to 97 t/m [2]. They take the log for the nearest and the weighing for too high. The plan had read a gap of 150 between the first two as one below the third. So 71 and 61 are not 5% and 19% short. They are what the log makes. | The three, as drafted, and that the log is preferred in part because it fits these same readings. |
| 7 | 1665 | "The curve's total gives the missing mass, 71 and 61 t/m." The area under the profiles is 36 and 29 t/m. It is doubled by the share worked out for the built depth, which the "But" that follows does not say. With the depth of each curve's own width it comes to 81 and 51 [2]. | "With the built depth put in"; and the other pair. |
| 8 | 1662 to 1663 | "1.2 and 2.0 of their errors." 1.1: (18.89 − 16.25)/2.33 is 1.13 [1]. | 1.1. |
| 9 | 1661 to 1663 | The Březno depths stand as a test under "[data]", which §1.4 keeps for predictions "written before the data were opened". They were not: the plan says that the values and a rough half-width were seen before. Essay 33 and `papers/physics.md` say so, and this paper does not. | Say it, as drafted. |
| 10 | 1661 to 1663 | The depth is "read" with the rod's law put in. A ball's curve fits as well, and puts the tunnel at 23.5 and 17.5 m. That the ball's mean depth would lie below the floor was foretold, and killed. And the one other site where the rule was tried, a cave 24 ft down that reads 7 ft, is left out of the paper. | Both, in two sentences. |
| 11 | 1671 to 1672 | "A gradient's zero crossings." The values are told from one station, so a constant is fitted with the curve, + 116 ± 9 E, and the crossings are the curve's less that. As given, one value of the seventeen is under nought [3]. | Say the constant. |
| 12 | 1653 to 1655 | "A shorter route in one place, the inside of a shell from a chord's two angles." Than what is not said, and it reads as this account's gain. It is Newton's own proof (Proposition 70), as the plan's search found; what it is shorter than is solving a field equation. | As drafted. |
| 13 | 1652 to 1653 | "What it takes as given" leaves out that pulls add, and all that §6.4.2 puts in past Newton: general relativity's rule from the sum to the metric, and the source at the second order. | Put in. |
| 14 | 1673 | "The tunnel alone 2.11 m, the walls and ground the rest." No run took the rest apart. The authors' model has basements and a drain in it too, and the two walls of the example under row 2 move the depth the other way, to 2.17 m [5]. | "The rest of the site". |

## Repairs: one line against another, or against a ruling (5)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 15 | 1657, against 1506 to 1514 | "The curve's two numbers." §6.4.3 has three, a width, a total and a height, and the mass is had here once from the total and once from the height. | As drafted. |
| 16 | 1668 | "O2 killed by my 15%." The work's own voice and its label in the body (R1235, R1901). | "Where no more than 15% was foretold, and killed." |
| 17 | 1671 to 1673 | The run's prediction that the site model's depth would lie within 10% of the measured one was killed, at 11%, and is not told; §1.4 wants it told. Nor is it told that the 1.64 m was had after the data were seen: the first fit gave 2.64 m, a mirror solution of the same curve, and was killed by it. | As drafted. |
| 18 | 1669 | "Holds for the whole plane." The total of a rod's curve is over a line (§6.4.3). | "Over the whole line." |
| 19 | 1653, 1668 to 1669 | "(R1183, R1435)" of a pull not being a look. Those are the older pair: R1632 retired R1435's "take", and by R1774 a pull is reads of two vantages, taken together. §6.4.1 has R1183, R1632 and R1774. | The three. |

## Repairs: cannot be followed as they stand (6)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 20 | 1671 to 1673 | D₁, D₂, "a sensor pair" and "the authors' site model" are not said; nor that both depths are from the lower sensor, half a metre over the road. From the road it is 1.14 m against 1.5, 24% short and not 18% [3]. | As drafted. |
| 21 | 1675 to 1676 | "The gradient's height gives the missing mass per metre, A = 2Gλ." A is not the height, which is A/(D₁D₂), and neither A nor λ is said. Four figures are given of a number known to 38%. | "The same fit's amplitude is 2Gλ"; −3,780 ± 1,430. |
| 22 | 1661 to 1662, 1665 to 1668 | Not said: what was measured, where, how many stations and how far apart; that 16.25 and 17.25 m are to the tunnel's mid-height; that the second line, over the tunnel where it is built a metre deeper, reads 5.3 m shallower. | As drafted. |
| 23 | 1657 | "Not found in the searches made (…, CLM's)." How deep they went is not said, nor that the first marks one part as partly found: an even spread from a point landing as the Cauchy, for light. | `plans/clm-plan.md`; one round each, mostly at snippet depth; and the part. |
| 24 | 1661 | Blecha and Mašín is not in the list of references. | *Near Surface Geophysics* 11(5), 569–578 (2013), doi:10.3997/1873-0604.2013032, by Crossref; and Butler 1983 with row 10. |
| 25 | 3911 on | "Code and data" has no `plans/ocd-plan.md`. | Add it, with `runs/ocd/` and `runs/physics-cold/seventh.py`. |

## Repairs: told more than once (2)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 26 | 1681 to 1684, and 665 to 682 | S2's orbit is told in §4.5 with the same figures and more: that the mass is within 4% of what S2's own orbit implies is there, and here the 8% stands alone. It is no curve's reading. | One sentence and "(§4.5)", as drafted. |
| 27 | 1655 to 1656 | The list of what is in print is §6.4.1's and §6.4.2's, each with its source. | "Each part is in print." |

## The section as it would stand

Rows 1 to 27 made, in place of lines 1652 to 1684:

> *What it takes as given.* The inverse square, as the column premise (§6.4.1) or as Gauss's law; that pulls add; the
> masses and G, as amounts; and, where §6.4.2 goes past Newton, general relativity's rule from the sum to the metric and
> its source at the second order. It gives no mechanism for why mass pulls, and a pull is still not a look (R1183,
> R1632, R1774). What it gives is the same results from one stage. In one place the way is shorter than solving a field
> equation: a shell does not pull what is inside it, since a chord meets a sphere at equal angles at its two ends, and
> that is Newton's own proof (Proposition 70; R1229). Outside the shell it is no shorter than Gauss's law. Each part is
> in print, and so, for light, is an even spread from a point landing as the Cauchy. Setting them on one stage beside
> the read was not found in two searches, one round each and mostly at snippet depth (`plans/fcl-literature.md`,
> `plans/clm-plan.md`).
>
> *Whose curve it is* (R1315, as refined). On measured ground a curve is drawn by everything near it. Its width tells
> how deep a rod is, and its height, with that depth, how much mass there is (§6.4.3). A neighbour moves both. Beside a
> rod one deep, a second as deep, with three tenths of its mass, moves the depth read by 20%, 36% and 13% from 1, 1.5
> and 3 to the side, and the mass by 41%, 47% and 5%. Only what is the same all along the line moves neither, where a
> constant is fitted. So a depth or a mass read from a curve is no one body's until the others are known and taken out,
> and naming it one body's is bookkeeping. [float64: `runs/physics-cold/seventh.py`]
>
> *A depth from a dip's width* (FCL run 11). Blecha and Mašín (2013) measured gravity at 21 stations 5 m apart on each
> of two lines across the railway tunnel at Březno, and took out the trend along each. Read from their figure and fitted
> with a rod's curve and a constant, the half-width gives the depth with no density: 18.9 ± 2.3 m and 13.6 ± 1.8 m,
> against 16.25 and 17.25 m to the bore's mid-height, the first 16% high and the second 21% low (1.1 and 2.0 of their
> errors). It was no blind test: the values and a rough half-width had been seen before the predictions were written.
> Nor does it test the rod's law, which is put in. A ball's curve fits as well and gives 23.5 and 17.5 m; that the
> ball's would lie under the tunnel's floor was foretold, and killed. And where neighbours make the dip the rule fails,
> as it was seen to before it was fitted: over Medford Cave, 24 ft down by borings, it gives 7 ± 1.6 ft, the dip being
> mostly of shallow clay pockets, by the surveyor's own account (Butler 1983). [data: FCL run 11]
>
> *A mass from the same profiles* (R1302; OCD). The curve's total tells the mass missing for each metre of tunnel, and
> over the whole line it would tell it with no depth. But 100 m of line, with the trend through its ends taken out, keep
> only about half the total, a share that hangs on the depth: from the tunnel's roof to its floor it moves 36%, where no
> more than 15% was foretold, and killed. So on a survey the depth is carried in (R1197). As they stand the totals are
> 36 and 29 t/m. Divided by the share kept at the built depth they are 71 ± 4 and 61 ± 4 t/m, and the heights that go
> with them are within 8% and 11% of the peaks; by the share at the depth of each curve's own width, 81 and 51. The
> tunnel's size, its lining and the clay's density make 61 to 68 t/m by the density logged in the borehole, 70 to 77 by
> water content and 89 to 97 by weighing. The authors take the log for the nearest, in part because it fits these same
> profiles. [data: OCD; the densities by eye from their Figure 3, `runs/physics-cold/seventh.py`]
>
> *A depth from a gradient* (FCL runs 13–14). Stray and others (2022) carried two sensors, 0.5 m and 1.5 m over a road,
> across a buried tunnel, and give the difference of the pulls on the two at 17 stations. Over a long rod that is nought
> at √(D₁D₂) to either side of the foot, D₁ and D₂ the sensors' heights over the rod. The values are told from one
> station, so a constant is fitted with the curve, and the crossings are the curve's less that constant. With no density
> and no G, D₁ is 1.64 ± 0.39 m, where the authors' model of the site, from building plans checked by radar, has 2.0 m:
> 0.9 of its error short, or 1.14 m under the road against 1.5. (The first fit gave 2.64 m, a mirror solution of the
> same curve, put right after the data were seen.) Curves computed from their model, with no noise, say what the site
> does: the tunnel alone gives 2.11 m, and with the rest of the site, its walls, basements, drain and sloping ground,
> 1.82 m, 14% less. The data, known to 24%, are too rough to show it. That the whole model's 1.82 m would lie within 10%
> of the measured depth was foretold, and killed at 11%. [data: FCL runs 13–14]
>
> *A mass from the same gradient* (R1311; DEN). The same fit's amplitude is 2Gλ, so with G carried in it gives the mass
> missing for each metre, λ = −3,780 ± 1,430 kg/m. The tunnel in the authors' model, 2.05 m by 2.02 m of nothing in soil
> of 1,800 kg/m³, lacks 7,450; the wall their article gives it, 0.2 m of concrete, would make that about 6,300. That the
> data would come within two errors of 7,450 was foretold, and killed: they are 49% short, 2.6 errors, or 2.1 where the
> depth is let move with the mass. With the model's depth put in they give −5,130 ± 680, 31% short. Read the same way,
> the whole model gives −4,380, within half an error of the data, and the tunnel alone −8,040. So what is short is
> mostly the site's doing, and the data cannot tell the neighbours from a wall. From the tunnel alone to the whole site
> the mass read moves 46%: 30% at the curve's height, and the rest by the depth, which the mass takes in too. No density
> comes from the curve without a cross-section put in. With the tunnel's size and the ground put in, the authors have
> the soil's from these same readings, 1.80 ± 0.15 g/cm³. [data: DEN; `runs/physics-cold/seventh.py`]
>
> *An orbit sorts the same way* (§4.5). The places of the star S2 about Sgr A\*, with their dates, give its period and
> its orbit's shape, and the size only as an angle. It takes amounts, its velocities along the line of sight, to give
> the distance and the mass. [data: KPL]

A wording for the ruling of row 1, Tom's to approve or change, refining R1315:

> On measured ground a curve is drawn by everything near it, and a neighbour moves its width as it moves its height.
> Only what is the same all along the line moves neither, where a constant is fitted. So neither the depth nor the mass
> read from a curve is one body's until the others are known and taken out, and naming it one body's is bookkeeping.
> Never say that the width is unmoved by the neighbours, nor that the curve holds the whole site's mass.

What it keeps of R1315 is its point, that a mass read from a curve is not one body's until the others are taken out.
What it takes back is "unmoved by the neighbours".

## Seen on the way, outside these lines

- §6.5 (1718 to 1721) has a measured wafer's dip as "the lesson of a curve's width and height in gravity (R1315), met
  again in optics": its place tells the material, its depth everything on the surface. The wafer's part stands by its
  own run. In gravity the place and the width are moved too, so what is alike is only that one body is named once the
  others are taken out. `plans/abr-plan.md` (243) has it as "untouched by the rest in view". It goes with the ruling.
- §1.3 (260 to 264) and §2 (468) have the two depths in short and point here. The figures stand. "The plans' depth" is
  the authors' model's, and "zero crossings" as in row 11.
- §4.5 (677): "a gap of 1–3% to the paper's orbit stays". In the fits that give 8.6 kpc it is about 0.5% in the shape
  and in the period, and 2% in the size [6]; `papers/physics.md` (356) has the phrase too.
- §6.4.1 (1163) has the inside of the shell as "the shorter route"; it goes with row 12.
- *Reads and Writes* §13 (5219 to 5222) has the masses "against −7,454, killed at 2.6σ" and "against 75–97", and a
  "quantum gravimeter" that is a gradiometer. It goes with rows 4 to 7, with a change note.
- Essay 33 §11 (277, 282) has the Březno mean "about 12% off" and the rule holding "to about an eighth". It is 7% short,
  as the essays' own list of corrections has had it (`papers/essays/corrections.md`, 396). Its §16 (594 to 604) and §17
  (633) have row 1's and row 2's words, and essay 04 (505) has "unmoved by its neighbours".
- `plans/den-plan.md` (86) has the mass with the depth held at 2.0 m as "−343 ± 670" and the fit as poor, χ² 75.5. The
  search had stuck at a wrong place along the line. Right are −5,130 ± 680 and 24.9 [3], and the reader found the same
  by another way. No verdict moves, the line being told after the fact. Its "lined" −4,077 (M5) puts the wall inside the
  void, where the article has it outside. Dated notes in that plan, and one in `plans/ocd-plan.md` on the clay's
  density.

## Set aside

- The reader would cut S2 to a pointer alone. Two sentences are kept, since they say what sorts with the rest: what is
  told with no amount and what needs one.
- The draft is more than twice as long as what it replaces, by what was measured and by three killed predictions that
  §1.4 wants told. It could be cut by a third by leaving the two gradient paragraphs' models to the plans. I would keep
  them: without them the 14% and 46% cannot be followed.
- Two more killed predictions are not in the draft: the plan's comparison with a lined tunnel (M5), whose lined figure
  is the wrong one, and a condition on run 13's own set-up (J3).

## Read and found to stand

Worked again by the reader and by me: 18.9 ± 2.3 and 13.6 ± 1.8 m, 16% high and 21% low; 71 and 61 t/m from the areas at
the built depth, the 36%, and 8% and 11% at the peaks; ±√(D₁D₂); 1.64 ± 0.39 m, and 2.11 m for the tunnel alone; −3,778
± 1,434 kg/m, 2.6 errors, 49%; 0.47 and 0.42 of an error to the site model's figures; the chord's equal ends; S2's 8.6
kpc and 4.6·10⁶ suns, which need no G. Stray and others' article was read in its open text, and Blecha and Mašín's in
the preprint the plan names.

## Not checked

The site model's own column, and so 1.82 m, −4,377, the 14% and the 46%: they are as the runs' outputs have them, since
the article's data file could not be had again today (the publisher's site answered with an error). The clay's densities
were read off a figure by eye, to about 20 kg/m³. What Butler's report, Newton's Proposition 70 and the two searches say
is as the plans have it. S2's fits were not run again. `npm test` was not run, since no page is touched.
