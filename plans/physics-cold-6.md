# *Reads and Writes in Physics*, read cold: section 6.4.3

27 December 2026 (Tom, asked whether to read it next: "yes, read section 6.4.3 cold").
`papers/reads-and-writes-physics.md` as it stood at 4d3d3090, lines 1504 to 1602: §6.4.3, one curve, the joins with no
π, and the fine read. The opening and §1 to §6.4.2 were read before (`plans/physics-cold-1.md` to
`plans/physics-cold-5.md`), and §6.4.4 on is to follow. A Claude that had not seen the work read these pages too, with
what they lean on. My list was made first and was not shown to it. Each point below was then checked in the paper, in
the rulings, in the runs' own plans and outputs, or by calculation (`runs/physics-cold/sixth.py`, its parts named in
brackets). Line numbers are the paper's as it stood. There are 50 repairs. One of them touches a ruling's words (R1301),
and a wording for it is offered below; one puts right a finding that R1310 records. Nothing in the paper was changed by
the reading. The repairs were made the same day, below.

**In short.** Most of the figures were worked again, and they come out as the runs have them. What is wrong is what some
of them are said to be figures of. Four matter most. The section takes two sums for one: the pull at a place, which is
over the directions there, and Gauss's total through a surface, which is over the directions from each mass. What it
works out with no π is the second (row 4). The rows of "point masses" are rows of long rods seen end on. For masses in
space the law of parting that the section gives is not the law (row 16). It says that a read's own places never resonate
as even stations do. They do, less sharply: the check was made on a real number where the law's is complex (row 17). And
it says that the total of two overlapping lines "survives every method", where the second of two methods lost it, and
with it four predictions of five, which the section does not say (rows 28 and 29).

## What was done

27 December 2026 (Tom, asked whether to make them and record the wording: "yes, make the 50 repairs and record the
ruling"). All 50 are made as listed below, the six passages as drafted, and the wording is R1917. With these
differences.

- Row 1: the spread that a height is the total over is said, 2πd² for the point's and πd for the rod's.
- Rows 4 and 5: what falls freely does not feel "the part of a pull that is the same from place to place", where the
  draft had "alike all round"; and that the π comes in with the counting against the whole round is said once more, with
  R1917.
- Row 17: "in five of the six layouts the row's error is at most 2 to 9 times the smear's, and in the deeper one hardly
  over it".
- Row 41: that K here is twice the count from home to the horizon is said in the passage; and the stretch is given by
  its two ends' distances from the foot, since x is wanted for the law.
- Row 43: the height a pull is met at is h in both passages, and no letter b.
- Row 44: six entries are added, Oliveira and others (2026) being the sixth, as its abstract alone. Ethanol's source is
  named in the text, as DEN's and the other data are.
- The section's title is "One curve, Gauss's total with no π, and the fine read".

The lines of "Seen on the way" are put right too: *Reads and Writes* §13, §16 and the closing, with claims C13.6 and
CL.3 and a change note; essays 17, 33 and 39, the essays' own list and `papers/essays/corrections.md`; a note beside
R1301 and R1310; and a dated note at the end of `plans/gsh-plan.md`, `plans/act-plan.md`, `plans/acs-plan.md` and
`plans/sep-plan.md`.

Checked: each figure of the new section against the script's output or the runs'; every ruling named before is still
named, but for four that hold up nothing now said (R1065, R1206, R1229, R1240); the map and the claims page. `npm test`
was not run, since no page is touched.

## Repairs: said as so, and not so as it stands (31)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1506 to 1512 | All three numbers are of the part of the pull square to the plane, and of a body wholly on one side of it, and neither is said. The whole pull's half-width is one depth for a point and 1.73 for a rod, not 0.766 and 1. With mass on both sides the total is of the difference: 3 below and 1 above give what 2 below give [1]. | As drafted below. |
| 2 | 1512 | "The width is a ratio, unmoved by scaling." It is a length: 23.0 m, or 75.4 ft, for a depth of 30 m. It is a ratio only against a counted step [2] (R1902). | "The width is a length, had as a ratio against a counted step". |
| 3 | 1512 to 1514 | "Size showing only as a departure from one Cauchy (FCL runs 8, 12)." A ball shows none at all, from any plane that misses it. Another shape departs by no more than about the square of its breadth over its depth: two equal masses a fifth of the depth to each side widen the curve along them by 8% [3]. FCL runs 8 and 12 are of balance points, lenses and plumb lines, and not of this curve. | As drafted below, the runs out. |
| 4 | 1521 to 1524 | "Gauss's 4πG is the DHV's account of that sum." It is another sum. The pull at a place is over the directions there, for all the masses. Gauss's total is over a closed surface, and each mass's share in it is the directions the surface fills as seen from the mass. The joins that follow work out the second. For a surface that does not go round the mass they end at "none", while the pull inside it is not none: GM/4 at two off [4]. The words are R1301's. | As drafted below, with a wording for the ruling. |
| 5 | 1522 to 1523 | "The uniform part cannot be felt at one point." By something that falls freely. A plumb line hangs along it (§6.4.1). | "by what falls freely". |
| 6 | 1524 to 1525 | "A point mass's pull through a patch is in proportion to the share of directions the patch fills." The part of the pull square to the patch, summed over it, with the inverse square put in; and the directions are the mass's, not those of the place the passage opened with. | As drafted below. |
| 7 | 1528 to 1531 | A closed surface round the mass comes to "a positive real number ('all')", one not round it "comes home with no pass ('none')". Both come to a positive number. What tells them apart is how many times the pair has gone round, kept as the triangles are joined [4]. | As drafted below. |
| 8 | 1529 to 1530 | "A cap whose rim lies in a plane through the mass" ends at "half". Only where the rim goes round the mass. Beside it the cap ends at "none" [5]. | "A cap whose rim goes round the mass in a plane through it". |
| 9 | 1536 to 1537 | "27 masses …, each mass's join ending all, none or half." 18 end at all and 9 at none, and none of the 27 at half. The half was one mass more, put on a face by itself (GSH run 3) [5]. | "18 ending all and 9 none; one more, put on a face, ends half". |
| 10 | 1535 to 1536 | "The same result derived more simply (R1229)." R1229 lets that be said only where it is shown, and it is not shown here. §6.4.4 has the shorter route in one place, the inside of a shell (1608), and *Reads and Writes* §16 has "On three cases, no". | Out. |
| 11 | 1534 to 1535 | "The reading beside Euler's identity was not found." No search for it is recorded, in GSH's plan or in R1301. | Out, or a search made and its depth given. |
| 12 | 1539 to 1542 | "Read alike at few places … (A4 killed by my bound, which had them part earlier, at K = N)." The other way round. A4 foretold them within a tenth of each other at every K up to N. With 4 masses they are over a tenth apart from K = 2, with 8 at K = 8, and only with 16 is it kept [6]. | As drafted below. |
| 13 | 1541 to 1545 | Two measures of parting are run together. 9, 27 and 66 are the first run's (the largest error in twenty K), 611 the second's (the complex error at each K); by the second 16 masses part at 71. And "the gap halving each doubling" is not so of the K: 5.9, 4.8, 4.7 and 4.3 at N = 16 to 128. It is so of the K for each mass: 0.37, 0.15, 0.07, 0.03 [6]. | As drafted below. |
| 14 | 1545 to 1547, 1566 | "The parting is set by layout, not by the number of masses." It is at K = 4.807·N. What the layout sets is the places for each mass. | "how many places a mass" at both. |
| 15 | 1545 to 1547 | "Predicted the parting from the slow end alone across six geometries." From that end's rate and the length of the row; five of the six were new; and one end has to be plainly farther off than the other. For a row from −4 to 4 the two ends' terms cancel, and the two are first apart at K = 23 with 64 masses, with 128 and with 256, where the law gives 3.37·N [14]. | As drafted below. |
| 16 | 1539, 1549, 1561, 1575 | "N point masses", "the classical pull of a row of masses", "a row of masses s apart". Each lays the line's Cauchy, so they are long thin rods seen end on, as GAR's plan says (`plans/gar-plan.md`), and not masses in space. It matters. For point masses the ripple is 2.4 to 5.1 times as large at u = ½ to 2½. And their law of parting is another: the smear's error falls as 1/K⁴ and not as tanh(D/2)ᴷ, and with 64 of them row and smear have not parted by K = 308, where rods part at 284 [7]. | "rods seen end on", at each place, and once that point masses do otherwise. |
| 17 | 1556 to 1557, 1566 | At one station a mass the row resonates, "which the read's own spacing never does". It does, less sharply. ACS checked x/sinh x for a real x, and the x of the law is complex. The row's error is up to 2.3 times the smear's in the first layout, 2.9 to 8.8 times in four of the others, and hardly over it in the deeper one [14]. | As drafted below, with a dated note in `plans/acs-plan.md`. |
| 18 | 1555 to 1561 | "1,234 times" what is not said (the smear's error), and it is for 64 rods: 605 for 32, 1,862 for 96 [9]. "Each end within 0.13%" is the left end's, at the finer spacing, up to x = 2.7 and after the correction; the right end's is 0.16%, the coarser spacing's 0.63%, and before the correction an end strays by up to 3.9% and 7.7%. "End by end it holds everywhere": as far as was tried. "Hardly the size" is so of ends far from the foot; under the read it is the size that is changed [9]. "Within a twelfth" is 0.085, a little more than one. | As drafted below. |
| 19 | 1555 to 1557 | That the rods are nearer the line than the standpoint is, 1 against 4, is not said. Read from 0.7 up, row and smear have one error to a part in a thousand, at one station a rod too: they do not part, and nothing resonates [14]. | As drafted below. |
| 20 | 1561 to 1564 | Dampney's window is put in terms of "a row of sources", and Dampney's are point masses on a plane, as the abstract says. For a row the ripple times the square of the condition does settle at ½. For a square grid of point masses it is 3.4, 167 and 1.5·10⁶ at depths of 1, 2.5 and 6 spacings [8]. So "the two ends of one exponential" is a row's, not Dampney's. And cosh(πu) is exact only for a row without end, or one closed on itself with an even count: with 5 to the round it is 9.63 where cosh gives 11.59 [8]. | As drafted below. |
| 21 | 1551 to 1552, 1563 | "Dampney 1969's 2.5 to 6 station spacings deep." The abstract, which is all that was read, gives no figure: the depth is to be "within certain limits relative to the station spacing". The figures came by way of a search's snippet, and a review has two to six. "Too shallow" and "too deep" stand in quotation marks as Dampney's, and are not known to be. | "within limits set by the station spacing (Dampney's abstract); 2.5 to 6 spacings, as the paper is quoted". The quotation marks out. |
| 22 | 1566 to 1569 | "On a finite survey the law holds where its ends do not cancel, a property of surveys." The stations ran without end. The ends are the row of matter's, and no finite survey was tried. "Untested: a measured evenly spaced profile with an independently known depth": §6.4.4 has one (DEN), too deep for its stations to show a ripple. | "for a finite row"; and what is untested, the law of parting, with DEN named. |
| 23 | 1573 to 1574 | "Past one write a thumb a read cannot tell its writes from a continuum." It hangs on how fine a ripple can be told. One part in a hundred is lost at 0.84 a thumb, one in a thousand at 1.21, one in a million at 2.3 [10]. §1.1 has it with the figures (157 to 160). | As drafted below. |
| 24 | 1576 to 1578 | "The total mass always comes back." To within the noise, for a row that repeats without end, at known places. §6.4.4's 100 m window keeps about half (1621). "The arrangement fails near u ≈ ln(1/σ)/π": foretold at 4.40 and 2.20, found at 5.0 and 2.75 [10]. "Masses told apart go as e^(−πu)": what goes so is how much of a difference between one mass and the next is left. | As drafted below. |
| 25 | 1578 to 1582 | "A chain of reads is one read: an objective h₁, …". So only where each blur is a Cauchy, which the run put in. Three bells of 0.3 come to 0.303 and not 0.36, and what a round lens passes is no Cauchy's [11]. No measured lens was in it. The pixels' "ripple, 2e^(−2πh₃/p)", is a half-ripple, and to first order; and their box does not "add" a factor. | "Blurs laid one after another, each a Cauchy, are one blur"; "a half-ripple of about"; "multiplies". |
| 26 | 1591 to 1593 | "A function of their half-plane distance alone." It is a bound (Cramér and Rao's) on how closely the split can be told, for lines whose shares are given: at a distance of 3 it is 0.877 with equal shares and 0.725 with shares of a tenth and nine tenths, per one count [12]. What it does not hang on is the ratio of the widths, which is what the run showed, at equal shares. | As drafted below. |
| 27 | 1594 to 1596 | "The same pairs part by 20–29%"; "nearby pairs to 0.6–4%, no more". These are the pairs that were tried, all near one place. Carried off by three half-widths, one pair's bound goes from 13.7 to 61.3 with channels even in frequency, and from 3.96 to 1.33 with channels even in the turn; counted, it stays at 3.92 [12]. | As drafted below. |
| 28 | 1596 | "The total survives every method." It did not. On ethanol the second method had the two totals at 1.13 to 1, where 0.667 is right, and the methods differ on a total by up to 40% [13]. | "By a fit the total is told far better than the split." |
| 29 | 1598 to 1599 | "Ethanol's ¹H … gave totals to 1.2% and splits to 6%." By the first of two methods. The second, the matrix pencil, failed, and by it four of the run's five predictions were killed. That is not said. And 1.2% is of the ratio of the two totals. | As drafted below. |
| 30 | 1599 to 1601 | "Gave its ½ back (median 0.474) above d ≈ 1.4." 0.474 is the median of all 17 doublets. Of the 14 above 1.4 it is 0.467, from 0.41 to 0.59; the three below gave 0.96, 1.39 and 1.66 [13]. The spacing of the two lines and one width were held at their known values, and this after a fit with nothing held had failed (0.33). | As drafted below. |
| 31 | 1537, 1553, 1569, 1588, 1602 | [exact] stands on whole paragraphs which hold readings (Euler's −1; "the DHV's statement"), sources, figures worked by quadrature, and a row pulled back out of made noise. | Mark sentence by sentence: [exact], [float64], [simulation], [reading], [data]. |

**Rows 1, 2, 3, 33, 40 and 48**, lines 1506 to 1519:

> *One curve: width, total, height* (R1300). A pull laid on a plane has the stage's form. Let all of a body lie on one
> side of a plane, and take at each point of the plane the part of its pull square to it. For a point mass M at depth d
> that is 2πGM times the 2D Cauchy of scale d (§6.4.1). For a long thin rod, on a line across it, it is 2πGλ times the
> Cauchy itself, λ the rod's mass for each unit of length. The curve tells three things. Its width tells how deep the
> mass is: along a line through the foot, the place nearest the mass, it is down to half at 0.766 d for the point and at
> d for the rod. Its total tells how much mass there is, 2πGM over the plane at any depth and for any shape (Gauss's
> law), and 2πGλ along the rod's line. Its height, at the foot, is the total over the spread, GM/d² for the point and
> 2Gλ/d for the rod. So of two equal masses the nearer pulls harder at its foot, and for a point the inverse square is
> that height. The width is a length, had as a ratio against a counted step; the total is an amount, with G and a unit
> carried in. The body's own size and shape are not told: a ball draws the curve of a point at its centre (R1197), and
> another shape leaves that curve by no more than about the square of its breadth over its depth. Each piece is textbook
> gravity prospecting, stated apart: the excess mass by Gauss's law with no assumption on shape or density (Hammer 1945;
> Blakely 1995, §3.4, eq. 3.25), the half-width depth rules (Blakely's ch. 10, about 1.3 half-widths to a ball's
> centre), a ball's peak, and upward continuation (Blakely's §12.1, after Henderson and Zietz 1949). Blakely names
> Cauchy only for the Cauchy–Riemann conditions. That they are one curve's width, total and height was not found stated
> there, nor in course notes or an encyclopedia's account (one search, 29 November 2026). [exact: GRV, FCL]

**Rows 4, 5, 6, 7, 8, 9, 10, 11, 32, 34 and 42**, lines 1521 to 1537:

> *Gauss's total with no π* (R1301; GSH). Two sums are to be told apart. The pull at a place is a sum over the
> directions there, of the column met along each. It is the reads of two vantages, back to back, whose ways of facing
> cancel (§6.4.1), with nothing hidden, and it comes to three numbers. (What falls freely does not feel the part of it
> that is alike all round, by the equivalence principle, but only how it differs from place to place.) Gauss's total is
> a sum over a closed surface, of the part of the pull square to it. With the inverse square put in, a point mass's
> share in that is the directions the surface fills, as seen from the mass: all of them for a mass inside, which counted
> against the whole round is 4πGM, inward, and none for a mass outside. Which of the two it is can be had with no π. Cut
> the surface into triangles. One that fills a solid angle Ω as seen from the mass has tan(Ω/2) = N/D (Van Oosterom and
> Strackee 1983), and N and D are whole numbers where its corners have whole coordinates and whole distances from the
> mass. Those distances are the only roots in it. Kept as the pair D + iN, two triangles' angles add by multiplying
> their pairs. Round a mass the product comes to a positive number after the pair has gone once round ("all"). Round
> none it comes to a positive number without having gone round ("none"), so the going round has to be kept as the
> triangles are joined. Over a cap whose rim goes round the mass in a plane through it, the product is a negative
> number, half way round ("half"). So Gauss's law stands beside Euler's e^(iπ) = −1, the cap half a round and the closed
> surface a whole one [reading]. Checked exactly on 200 tetrahedra round the mass and 200 beside it, an irregular
> octahedron and 20 caps, and on 27 masses and one octahedron, 18 ending all and 9 none, the total counting the 18; one
> more, put on a face, ends half. Newton's pull summed over triangles, no π in the code, gives the angle the pair names
> to 5.6·10⁻¹⁵ [float64]. Gauss's law and Heaviside's rationalized units, which move the 4π from the field's law to the
> point's, are in print, and no number differs. Nothing here says how gravity does its sum. [exact: GSH]

A wording for the ruling of row 4, Tom's to approve or change, refining R1301:

> Two sums are told apart. The pull at a place is over the directions there. It has no one vantage, being the reads of
> two, back to back. Gauss's total is over a closed surface, and each mass's share in it is the directions the surface
> fills as seen from the mass, all or none. Which it is can be had with no π, and π comes in where those directions are
> counted against the whole round. Never say that 4πG is an account of the pull at a place.

**Rows 12, 13, 14, 15, 16, 21, 34, 36, 41 and 44**, lines 1539 to 1553:

> *The fine read* (R1302, R1304, R1305; ACT runs 1–3). For a standpoint h above a line, lay K even places of the stage's
> density on it, to both sides of the foot, and take the mean of a pull over them. It is off from the mean over the
> whole line, which is the pull h up, by an error that falls as K grows. The pull here is that of N like rods, seen end
> on, spaced evenly from x = −3 to 5 in units of their depth, or of the same mass smeared evenly over that stretch, and
> h is 1.5. The mirror of a rod in the line is a point of the half-plane, as the standpoint is, and the half-plane
> distance D of the two sets how fast a rod's error falls, as tanh(D/2)ᴷ. The smear's falls by its far end's D, with a
> further 1/K, and the row's by its last rod's, half a space inside the end, and so faster.
>
> Row and smear do not go alike for long. Their errors are over a tenth apart from K = 2 for 4 rods and at K = 8 for 8,
> and not by K = 16 for 16 (that they would keep within a tenth up to K = N was foretold, and killed). They are apart by
> the whole of the smear's error at K = 9, 27 and 66, taking the largest of any twenty K together. That looks like a
> power of N, and is the approach to a line. The row is the smear's integral by the midpoint rule, and the difference is
> that rule's aliasing at the far end, which for many rods sums to x/sinh x − 1 times the smear's error. Here
> x = κLu′/2, κ = K/N, L is the stretch's length, and u′ is the rate, at the far end, at which the logarithm of the
> factor a place more brings changes as a rod is moved along. That factor is complex, tanh(D/2) its size, and so are u′
> and x. Row and smear part where |x/sinh x − 1| = 1, which for this layout is 4.807 places a rod: found, with the error
> taken as complex, 4.44, 4.66, 4.73 and 4.77 for 16 to 128 rods, the gap halving at each doubling. The 4.807 is the
> layout's. Worked out beforehand for six layouts, five of them new (a deeper row, a higher standpoint, short and long
> stretches, the far end on either side), it is from 2.53 to 38.3, and each was found within 0.4% with 256 rods: the
> first number here worked out ahead rather than recovered, and from the rods' classical pull, so the classical account
> gives it too (R1698; *Reads and Writes* §16). It wants one end plainly farther off than the other: where the two are
> alike their terms cancel, and row and smear can part far sooner. And it is a law of rods. For point masses in space
> the smear's error falls only as 1/K⁴ along the line over them, and with 64 of them the two have not parted by K = 308.
>
> The mechanism is in print, the midpoint rule by Poisson summation (Trefethen and Weideman 2014, whose own example, a
> Lorentzian summed at even steps, is a row of rods met at a height). Geophysics holds the question as rules of thumb:
> Dampney's stand-in masses, to lie "within certain limits relative to the station spacing" (1969, the abstract), 2.5 to
> 6 spacings deep as the paper is quoted; Uieda and others' ratio of distance to size (2016). The closed form was not
> found in two searches, mostly at snippet depth; Oliveira and others (2026), which may have it, is known by its
> abstract alone (`plans/act-literature.md`). [exact: ACT]

**Rows 17, 18, 19, 20, 22, 34, 41, 46 and 50**, lines 1555 to 1569:

> *The same row at a survey's stations* (R1310; ACS runs 1–3). A survey's stations are spaced evenly along the line. For
> rods nearer the line than the standpoint is, here 1 deep and read from 4 up, the law is then x/sin x, with x as π
> times the stations to a rod. Row and smear part at 0.61 stations a rod, where 0.603 was foretold. At one station a rod
> every station stands alike to the rods, and the row's error is many times the smear's, 1,234 times for 64 rods and in
> proportion to their number. A read's own places have a peak of the kind too, a low one, x being complex there: the
> row's error is at most 2 to 9 times the smear's in the six layouts, and hardly over it in the deeper one. The law of
> stations is an end's. As far as it was tried, to x = 2.9, one end's row over its smear is x/sin x to within 4% up to
> x = 2.7 with the rods an eighth of their depth apart, and 8% at a quarter. With the next term, i(r′/r)(s/2)(cot
> x − 1/x), s the spacing, r the end's weight in the sum and r′ its rate along the line, it is so to within 0.16% and
> 0.63%. That term goes as s, and at ends far from the foot it turns the phase and hardly changes the size. A finite row
> adds its two ends, which turn against each other as the stations' spacing changes. Where they nearly cancel the whole
> is off from x/sin x by any amount, and two of the run's predictions, made of the whole, were killed there; the two
> ends put together give those misses back to within 9%.
>
> Dampney's limits can be set beside this. A row of like rods, one to a station and u spacings deep, has a half-ripple
> of 1/sinh(2πu) of its mean, and the table that fits the rods to the stations' readings has a condition number of
> cosh(πu), for a row without end. The first times the square of the second settles at ½. So for a row the two faults,
> too shallow to pass for a sheet and too deep for the fit to bear any noise, are the two ends of one exponential:
> 3·10⁻⁷ and 1.3·10³ at u = 2.5, 8·10⁻¹⁷ and 7.7·10⁷ at u = 6. Dampney's own stand-ins are point masses on a plane, and
> there it is not so: on a square grid the product grows, 3.4 at u = 1 and 1.5·10⁶ at 6. On either, the ripple at 2.5
> spacings is far under what a survey can tell, so it is not what sets the lower limit (Dampney's reasons not read). The
> ripple is in print (Feynman, Leighton and Sands 1964, §7-5; Chapman, Hewett and Trefethen 2015); the product, and the
> law in stations to a rod, were not found. The law of parting is untested on a measured profile. The one here on even
> stations over a depth known from plans (DEN, §6.4.4) lies too deep for its stations to show anything of it, its
> half-ripple 2·10⁻⁹. [exact: ACS]

**Rows 23, 24, 25, 31, 35, 38, 39, 43 and 49**, lines 1571 to 1588:

> *What passes for a continuum* (R1268–R1271; CDW runs 1–3; on a line, `gravity-ring.html`'s row). Let marks stand at
> the whole numbers, and let the stage's density, scaled to a total of 1, its thumb H steps long and its home f of the
> way from one mark to the next, weigh them all. The sum is sinh(2πH)/(cosh(2πH) − cos(2πf)), the wrapped Cauchy
> (Poisson summation). Where home stands among the marks moves it by a half-ripple of about 2e^(−2πH) of the mean:
> 0.0037 at one mark a thumb, 3·10⁻²² at eight. So the marks pass for a continuum where that is too small to be told, at
> 0.84 marks a thumb for one part in a hundred and 2.3 for one in a million, and discreteness counts for something only
> where a finer ripple can be told. Rods s apart at depth d, their pull met b above the ground, do the same with
> u = (b + d)/s: the half-ripple is 1/sinh(2πu) of the mean, exactly. (Point masses in a row leave more, 3.3 times as
> much at u = 1.) Asked the other way, from the pull back to the rods, for a row that repeats and stands at known
> places, the total came back to within the noise at every depth tried. What is lost is how the mass is shared among
> them: a difference between one rod and the next reaches the line as e^(−πu), and with noise of σ, a share of the
> largest pull, it should be gone by about u = ln(1/σ)/π. Foretold, 4.4 spacings at σ = 10⁻⁶ and 2.2 at 10⁻³; found, 5.0
> and 2.75, the error in the shares growing at 0.925 of the foretold rate at the first and too soon lost to be timed at
> the second [simulation]. That is the inverse problem of the pull (R1197), as marks too fine to be told.
>
> Blurs laid one after another, each a Cauchy, are one blur. With h₁ the first, M a magnification and h₂ and h₃ the
> later ones, it is one of h₁ + (h₂ + h₃)/M (to 2·10⁻¹² of the peak), as a relay's heights add (§2). So the layers do
> not show, a later one counts 1/M, and none gives back what an earlier one smoothed. That each blur is a Cauchy is put
> in: a round lens's is not. A detector's pixels, p apart, keep amounts, and leave a half-ripple of their own of about
> 2e^(−2πh₃/p); the pixel's width multiplies a ripple whose marks stood 1 apart by sin(πp/M)/(πp/M). In print: upward
> continuation, by which a ripple of wavelength λ fades as e^(−2πh/λ) at h up; its way back down, ill-posed; the Poisson
> kernel; the wrapped Cauchy; Abel summation; the row's ripple; and the kernel as a point's geometry in part (an
> interval's harmonic measure in the half-plane is the angle it subtends over π; a double layer of unit moment has for
> its potential the solid angle it subtends, Kellogg 1929, p. 68, a 4π dividing it only where the unit is so chosen).
> Not found, at snippet depth: the continuation kernel named as the law of a standpoint's directions. [exact: CDW]

**Rows 26, 27, 28, 29, 30, 31, 34, 35, 37, 44 and 45**, lines 1590 to 1602:

> *Pulling overlapping Cauchys apart* (R1274, R1275, R1277, R1279–R1281; SEP runs 1–6; `separate.html`). Two rods under
> one profile are a sum of two Cauchys, and so are two lines of a spectrum that overlap (§4.3). Each has a place m and a
> half-width γ, together a point z = m + iγ of the half-plane, as a standpoint is, and it has an amount, its area. With
> no noise both come back exactly (Prony's method). With noise, the Cramér–Rao bound says how closely the split of the
> whole between them can be told. Where the noise is that of counting what arrives, the bound for two given shares hangs
> on one thing more, the half-plane distance of the two, cosh d = 1 + |z₁ − z₂|²/(2γ₁γ₂), and not on how much wider the
> one is (one bound at every ratio of widths tried, to 10⁻²⁵). Noise alike on every channel is an amount, and the
> channels are a chart, and then it hangs on more. With channels even in frequency, pairs at one distance were 20 to 29%
> apart. With channels even in the turn about one standpoint, pairs near it were 0.6 to 4% apart, where over 5% had been
> foretold, and one carried off by three half-widths by a factor of three. No chart of the line is kept by every map
> that keeps the distance. McCullagh's equivariance (1996) and the bound are classical, stated from no standpoint. What
> the read's terms add is the one distance in place of two places and two widths (R1281) [reading].
>
> Two measured spectra. Ethanol's protons (BMRB bmse000297): a fit of Cauchys gave the areas of its two groups as 0.675
> to 1, where the count of protons gives 0.667, and each line's share of its group to within 6%, the lines 5.5 apart. A
> second method, the matrix pencil, gave 1.13 to 1, and by it four of the run's five predictions were killed. By a fit,
> then, the total is told far better than the split. A counted Cu Kα doublet (PbSO₄; Hill 1992), whose two lines stand
> as 1 to ½: with nothing held, the fit failed (median 0.33). With their spacing and one width held at the known values,
> 14 reflections whose lines stood over 1.4 apart gave a median of 0.467, from 0.41 to 0.59, and three nearer ones 0.96
> to 1.66. That the scatter would be the count's was foretold, and killed: it is the lines' own shape. So what is said
> above of counted noise is untested on data. [exact, data: SEP]

## Repairs: one line against another, or against a ruling (8)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 32 | 1521 to 1522, against 1108 to 1112 | A pull "gives no vantage: no facing, no point picked, nothing hidden, no horizon". §6.4.1 has it as the reads of two vantages at the place, back to back (R1774, later than R1301), and a pull's ways of facing cancel, they are not lacking (R1624). A facing is a member now (R1744). "Turning the place changes nothing" is not to be followed: the three numbers change with the axes, and the pull does not. | "The reads of two vantages, back to back, whose ways of facing cancel." |
| 33 | 1506 | "Gravity's Cauchy on a plane." The stage's form is what a pull laid on a plane has (R1240), and §6.4.2 has gravity's own density as never a Cauchy. | "A pull laid on a plane has the stage's form." |
| 34 | 1533, 1541, 1555, 1560, 1567 to 1568, 1578, 1602 | The work's history in the body (R1235, R1901): "run 1's P3 killed by my code, P4 by my quadrature"; "killed by my bound"; "E2 by my code"; "Three of the four kills were Claude's", where the page names two; "untested by my window"; "Claude's reading, not ruled". And of the two-line runs no killed prediction is named. §1.4 wants a failed prediction told, and it can be without the I. | As drafted: A4, E1 and E3, ethanol's four, the even turn's and the doublet's, each with what killed it. The kills by a script's fault are in the plans. |
| 35 | 1549, 1571, 1575, 1578 to 1580, 1598, 1600 to 1601 | Things that read, and amounts called reads or writes. "An objective … and later reads"; "writes the read takes for a continuum"; "discreteness is an actor only for a read fine enough to see it"; "a filter a write read as a record"; ethanol's coupling "a read", which is a gap in hertz. A thing does not read (R1679), "take" is retired (R1632), an amount is an amount (R1902), and a mark at a whole number is no write (R896). | "blurs", "marks", "passes for", "amount"; the filter out. |
| 36 | 1550 to 1553 | "Not found in one search at snippet depth." There were two, and in the second papers were opened. Oliveira and others (2026), which may have it, is known by its abstract alone, as the plan says and the paper does not. "Whose own example is a Lorentzian row read from a height": their example is a Lorentzian summed at even steps, and the row is the series' reading of it. | As drafted. |
| 37 | 1590, 1596 to 1598, 1602 | "The DHV's statement", and "Claude's reading, not ruled", of a passage whose close is ruled (R1281: "Not new, but clarifying"). "R1274–R1281" takes in R1276 and R1278, which are of the pool table. | "classical, stated from no standpoint", and [reading]; the rulings by name. |
| 38 | 1586 to 1587, against 1564 to 1565 | "Not found: … the row's ripple as a lattice against a sheet." Twenty lines before, "The ripple is in print (Feynman's grid; Chapman, Hewett and Trefethen 2015)", which the later search found. | Out of "not found". |
| 39 | 1587 to 1588, against 1121 to 1123 | "The two densities share a form for different reasons." §6.4.1 has "one reason at root, evenness from a point". "This says what each reads of the other" is not to be followed. | Out. |

## Repairs: cannot be followed as they stand (8)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 40 | 1506 to 1519 | Letters and pointers. C(x; m, c), c, M′ and "its spread" are not said, nor that the line of mass has no end and lies square to the profile. "None of the four" is of three things or of the four pieces. "§12.1, after Henderson" is Blakely's §12.1 and reads as this paper's. "By R1206 …" and "the kernel the read's law" say nothing to who has not the ruling, and the depth of the search is not given. | As drafted. |
| 41 | 1539 to 1560 | What is read, from where and of what, what the "error" is, and what x runs along are nowhere said: the pull along a stretch from −3 to 5 depths, met from 1.5 depths up, its mean over K even places against its mean over the line. K here counts both sides of the foot, so it is twice the K from home to the horizon. Nor are D, a, u, κ, L, e, r and r′ said; nor that x is complex, without which \|x/sinh x − 1\| = 1 has no root. The law is given twice, in two forms. | As drafted. |
| 42 | 1526 to 1531 | "Join", which is the place that is home and the horizon at once (R1736), is here the adding of tangents and then a surface closing. "The horizon here is that of the slope tan(Ω/4) … and D + iN is its landing pair", and N/D, given just before as "the half-slope", is tan(Ω/2), whose horizon is passed twice [5]. "The one root in either a corner's distance": the adding of slopes needs no root. | As drafted: one angle, one ratio, and once round. |
| 43 | 1571 to 1588 | H, f, σ, a and p are not said; nor that the density is scaled to a total of 1; nor that the stars of the sinc stand 1 apart; nor what "e^(−kh) a wavelength" is. The ripple is a half one in one line and a whole one two lines on. "The inverse problem as discreteness falling below the read's reach"; "a lattice against a sheet, and the sorting". | As drafted. |
| 44 | 1516, 1550 to 1552, 1565, 1591, 1600 | Named and not in the list of references: Trefethen and Weideman 2014; Uieda and others 2016; Chapman, Hewett and Trefethen 2015; Hill 1992; Feynman's *Lectures*; and ethanol's data, whose source is not named at all. | Add: *SIAM Review* 56(3), 385–458; *Geophysics* 81(5), F41–F48; *SIAM Review* 57(3), 398–417; *Journal of Applied Crystallography* 25, 589–610; volume II, §7-5; BMRB entry bmse000297. |
| 45 | 1590 to 1602 | "Each line is a standpoint", of lines that nothing has said are a spectrum's, in a section on gravity. What ties it to gravity is one fact, that is not said: the profile over two rods is a sum of two such curves. A line is not a standpoint; its place and width are one number of the kind a standpoint is. | As drafted. |
| 46 | 1555 to 1569 | The paragraph runs to nearly 300 words, and no sentence says what is found. | As drafted: the law, where it holds, where it does not. |
| 47 | 3850 on | "Code and data" has none of the plans of §6.4.3 but CDW's, and that one under §1. | Add `plans/gsh-plan.md`, `plans/gar-plan.md`, `plans/act-plan.md`, `plans/acs-plan.md` and `plans/sep-plan.md`, with their `runs/`, and `runs/physics-cold/sixth.py`. |

## Repairs: told more than once (3)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 48 | 1506 to 1512, and §6.4.1 | That a point mass's pull on a plane is 2πGM times the 2D Cauchy, and the inverse square its height. | Here the three numbers, and "(§6.4.1)" for the form. |
| 49 | 1571 to 1575, and 157 to 160 | The ripple of marks a thumb apart. | Here in full. §1.1 keeps its figures and points here. |
| 50 | 1555 to 1560, and 1566 to 1567 | That the law is an end's and fails where two ends cancel, and the resonance, twice in ten lines. | Once. |

## Seen on the way, outside these lines

- *Reads and Writes* §13 has rows 4, 16, 23 and 26 in short: "the whole pull with no π" (5247), "a row of N masses"
  (5248), "past the corner a read cannot tell discrete writes from a continuum" (5242), and "a function of their
  half-plane distance alone" (5241). They go with those rows, with a change note. Its §16 has "a row of N masses" too
  (7207). That paper has x as complex, which this section does not.
- Essay 33 §16 has the whole pull as one sum (550 to 554), the cap without "round the mass" (552), "past one write a
  thumb" (486), masses for rods (569), the resonance "which the read's own places never do" (580), and Dampney's
  stand-ins as a row's (582 to 585).
- R1310 has the resonance as one "the read's spacing never has". A dated note beside it and in `plans/acs-plan.md` when
  row 17 is made. No verdict moves: E4 was of the even stations, and said of the read's places only that the formula was
  looked at.
- `plans/sep-plan.md` has the doublets above 1.4 at "0.43–0.59" (273), where the run's output has 0.41 to 0.59. A dated
  note.

## Set aside

- Whether two spectra and a bound on telling lines apart belong in a section on gravity. They could stand in §4.3, which
  has the Lorentzian as paint. Row 45 keeps them where they are and says the tie. That is Tom's to say.
- "The first number here worked out ahead rather than recovered." The reader found that it reads as more than it is,
  being a formula checked against its own direct sum. It is kept, since the same line says that the classical account
  gives it, as *Reads and Writes* §13 and §16 do.
- The reader would name every killed prediction of the two-line runs, thirteen of them. The drafts name those that bear
  on what the section says; the rest are in `plans/sep-plan.md`.

## Read and found to stand

Worked again by the reader or by me: 0.766 and 1.3 half-widths; GM/d² and 2Gλ/d as total over spread; which joins end at
a positive and which at a negative number, and 18 and 9 of the 27; 9, 27 and 66, and 71 to 611; 4.807 and the six
layouts' constants; x/sin x at 0.603 stations a rod, 1,234 at one, and the end's next term; 1/sinh(2πu), cosh(πu) and
their product at ½; the sum over marks at the whole numbers, 0.0037 and 3·10⁻²²; the ripple of rods; the heights
h₁ + (h₂ + h₃)/M; one bound on the split at every ratio of widths; ethanol's 5.5. The abstracts of Dampney 1969 and of
Uieda and others 2016 were read, and the entries for Trefethen and Weideman 2014, Chapman, Hewett and Trefethen 2015 and
Hill 1992 found on Crossref.

## Not checked

What Hammer, Blakely, Henderson and Zietz, Kellogg, Feynman, Van Oosterom and Strackee, Trefethen and Weideman and Hill
say was not looked at again. The searches' "not found" was not tried again. GSH's 5.6·10⁻¹⁵ and its 400 tetrahedra,
CDW's rows pulled back out of noise and SEP's fits are as their outputs have them, and the runs were not run again. `npm
test` was not run, since no page is touched.
