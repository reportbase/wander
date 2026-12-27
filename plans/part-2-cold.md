# Part II, read cold

27 December 2026 (Tom, asked whether to read it cold next: "yes, read Part II cold"). *Reads and Writes* as it stood
after R1888 (f3fa2ba1). A Claude that had not seen the work read the first page and then Part II, the geometry in §7
to §11, straight through. I read them too, and neither saw the other's list first. Each point below was then checked
in the paper, in the rulings, in the run it quotes, or by calculation (`runs/part-2-cold/check.py`, its parts named in
brackets). Line numbers are the paper's as it stood. Two points were for Tom to settle, with a wording drafted for
each, and are ruled now. The other 44 are repairs, all made on 27 December ("What was done", at the end).

Most of what is wrong is of one kind. Part II was cut down from longer records, and in the cutting a result was joined
to the wrong thing, or lost the condition it held under. The geometry itself holds.

## For Tom to settle (2), ruled as R1889 and R1890

**T1. Where the picked point is, 3779, 3797 and 4216 (R1590).** Part I puts it at the nexus: the thumb, "laid from
home it ends at the nexus, the selected point" (1340; R1703, R1743, R1822). Part II puts it at home. The density map
is "centred on the pick" (3779), and in §10 three surfaces, the screen among them, are "touching at the pick", which
is straight in front. The map is centred at home, and home is given by the orientation (R1744, R1757), so the pick
cannot be both. Part I stands where a later part conflicts with it, and three rulings later than R1590 agree with Part
I (this said four, and one of them, R1631, says only that the gap is the thumb). What would change is R1590's clause
that the picked point is the map's centre.

*A wording, if that is right:* "The picked point is the nexus, where the thumb laid from home ends. The density map is
centred at home, the direction faced, and not on the picked point." In §10 the three surfaces then touch "at the point
one thumb in front of the pivot, at home". Two things of R1590's stand: what is had is the whole relation space and
never one point in it, and the thumb is the gap. The same sentence calls the relation space "the whole density map".
The map is the weight laid on it (§2; R1881), so it would say "the whole relation space, with its density map".

**T2. "Every link is *s from its near end and 1/s from its far end*", 4056 (R1387, R1389).** Told as one slope, a link
reads s from one end and −s from the other. CHN found that on 12 of 12 links, and 1/s on none. What turns over is the
pair, z one way and 1/z the other, as the paper's own "Checked" says eight lines on. The words come from Tom's eight
points of 2 December.

*A wording, if that is right:* "Each link is told by the read that ends on it. Walked back, the pair is turned over, z
to 1/z. As one slope it changes sign, s to −s, and it is 1/s only where a and b change names."

## Said as exact, checked or measured, and not so as it stands (25)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 1 | §7 "The total and the one constant", 3842 | "No rational step of the turn reaches the horizon." The step 1 does, in two [1]. GEN tested which half-slopes come home, and that clause is right. Section 11 has "except at t = 1". | "but 1, which does in two" |
| 2 | §11 "What the one pole carried", 4502 | A step "never lands on the corner or the horizon except at t = 1", and in the same sentence "reaches the horizon". It has to be a fraction, since √2 − 1 lands on the corner and 1/√3 on the horizon [1]. | "a step whose slope is a fraction other than 1 never lands on either, and is past the horizon in …" |
| 3 | §11 "Pythagoras", 4487 | "No *rational direction* but the quarter turns closes a turn." The direction of slope 1 closes in eight [1]. | "no direction whose shares are both fractions" |
| 4 | §7 "The Cauchy family", 3888 | The lighthouse lands at m + d·s, with quartiles m ± d "where the slope is ∓1". By the same formula it is ±1. | ±1 |
| 5 | §7 "The routes to a Cauchy", 3898 (C7.13) | "On a flat boundary *they* agree in every dimension", said of five routes. CRT checked the even turn against the walk's kernel in 3, 4 and 5. A Möbius map does not keep the screen's law in two dimensions [10], and §10 says so (4277). | "the even turn and the walk agree there in every dimension; the Möbius map keeps the law only on a line" |
| 6 | §7 "What the density is counted per", 3914 | "Maps overlaid stay two peaks." Nearer than 2/√3 of a width they are one [4]. | "stay two peaks if their centres are more than 1.155 widths apart" |
| 7 | §7 "Read geometry and write geometry", 3964 | On M87\* the diameter moved "*with the emission model* by up to a quarter". The quarter is how far the fits of four days in one week lay apart, under the one richer model (EHO run 3). Under the simple one it was a seventh. | "the diameter fitted on four days of one week lay a quarter apart once the emission was given more room" |
| 8 | §8 "A is a zoom", 3994 (C8.3) | Three of KAL's results are joined to the wrong slots. The error of (ln K)/K, twice the least, is the even slots', and the ones laid by the square root of the density have the least, about 2.2/K [3]. The 0.05% is the even slots' on Lambert's face, where his own rings err 1.83 times as much. "All near the corner" is all but one in the near field. And which prediction died is not said: that half near and half far is best for a band with hard ends. | Each number given to its slots, and the prediction named |
| 9 | §8 "Something to read in every doubling", 3999 (C8.4) | "About 4.5 *doublings a factor* against π/ln 2." TWK measured a cost. With each doubling given its share, all of them together come to about 4.5 times the middle one [11]. | "all the doublings together, without end either way, cost about 4.5 times what the middle one does" |
| 10 | §8 "Density and paint", 4009 | "The best 85 circles held an outline … with eleven such terms, ten against nineteen of the even grid's." It is two results in one, and the last clause is the wrong way round (EPI). | "An outline with a sharp dent took 11 such terms where the best even circles took 85, to a part in a thousand. A broad one took 19 where they took 10." |
| 11 | §8 "The lighthouse and Mercator", 4013 | Mercator's chart "stretches latitude as tan ψ′ = tan ψ/c, Greenland some fourteen times its area". That formula is how a chart of any other stretch draws a compass bearing. Mercator's is the one with c = 1, which is why it draws them true [2]. Fourteen is Africa's area over Greenland's; Greenland itself is drawn 8.5 times its own at 70° north and 14.9 times at 75°. SPN and essay 7 have both right. | "A chart c times as stretched north as east draws a bearing ψ at tan ψ′ = tan ψ/c. Mercator's has c = 1 at every latitude, so bearings are true and areas are not" |
| 12 | §9 "Parallax", 4037 (C9.2); §11, 4498 | "The parallax depth has a 1/d³ tail", and then "parallax depth is exactly Cauchy", which has 1/d². Both are PXS's. The second is of reads taken every way round, and the first of two reads that each turn a quarter turn, ahead only [7]. | Say which at both places |
| 13 | §9 "Parallax", 4036 (C9.2) | "s₁·s₂ = 1 is the link's corner, where one thumb walked has *the least error*." That holds over the link's middle. Along the rest of that circle the error grows, to nearly five times as much at a fiftieth of the way in from one end [8]. | "over the link's middle the error is least one half-link off, and (k + 1/k)/2 times that a factor k away" |
| 14 | §9 "Moving toward a thing", 4041 | "Walked, *the gain* is about 2/x₀, exact in fractions at 3600/7, 18000/7 and 900000/7." The 2/x₀ is what the walk's turn falls short of a half circle by, begun x₀ corners out. The fractions are something else, the strides from the corner to the foot of a house, a tower and a mountain (WLK). | Two sentences, one for each |
| 15 | §9 "Extents by degrees", 4047 | "Turns, counts and corners as text ranked with ρ 0.85, 0.55, 0.59 and 0.00 by kind." Three nouns, four numbers. The length of a leaf file goes with how fast the outline turns, 0.845, and less with its corners, 0.552. An SVG's goes with its corners, 0.591, and not with the turning, 0.003 (TXT). | Say which goes with which |
| 16 | §10 "One K, and a ring of reads", 4179 | "To about 4° after 16 acts … and 0.12° after 32." These are the middle case. The worst were 27.2° and 3.76°. | "in the middle case", with the worst beside it |
| 17 | §10, after "What sets the place across", 4205 | Of the cube's dots, 436 are nearer than a thumb and 1,291 farther, "each field holding half the weight". Half is what each field holds along a direction without end. The box ends, and by distance the nearer dots hold a quarter of the dots' weight [13]. | "along any one direction each field holds half the weight, and the box, which ends, does not" |
| 18 | §10 "A sphere needs a mechanism", 4240 | "Writes laid evenly on a sphere are at most 60 marks in one orbit." Rings about one axis have any number [12]. | "but for rings about one axis" |
| 19 | §10 "Three loops", 4255 (C10.11) | A turn and an unequal stretch "close *only* at c = 1". They close at a half turn too, whatever c is [14], as the formula there shows and BRL found. | "only at c = 1 or a half turn" |
| 20 | §11 "What no record tells", 4335 | Two vantages in space, "*anywhere* and turned anyhow", leave seven numbers free. At one place they tell no distance and leave eleven for five things, and more for more [9]. | "standing apart, and turned anyhow" |
| 21 | The same, 4340 | "One vantage leaves each thing's distance free, and *a second gives them*." In the plane a second leaves six numbers free for good, four lines above and in the run. | "in space a second gives them, and in the plane where each vantage reads the other" |
| 22 | §11 "What no record tells about time", 4360 | "Let them pull on each other, and a start and a pace are left." The plan has the pull fall as the square of the distance. One that falls as the cube leaves the third number free as well [15]. | "pull on each other as gravity does" |
| 23 | §11 "The Tangent Bridge", 4426 | "A *tight* frame with bounds ½ and 1." Tight means that the two are equal [6]. Draw's `tb_algebra.md` and `tb_spectral.md` have the same word. | "a frame with bounds ½ and 1 at every even N"; draw's two papers want the same repair, in that repository |
| 24 | The same, 4429 | "a², b², ab and *b·c* held to 10⁻¹⁴." The run has b·c at 4·10⁻¹³ at every size. | "b·c to 4·10⁻¹³ and the others to about 10⁻¹⁴" |
| 25 | §11 "The Cauchy's constant", 4478 (C11.10) | The pole's transform "at t = 0 is the phasor 1: unique among familiar kernels". Every density's is 1 there [5]. What OPL found is that the Cauchy's is one phasor all along. | "one phasor at every t, and alone in that among the kernels tried" |

## Against a later ruling, or against another line (10)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 26 | §7 "The turn, and the premise it carries", 3814 (C7.5) | The round drawing is "§2's premise drawn", that a and b recombine linearly. That leaves two numbers free (R1887), and a round drawing with square legs has set both. | "drawn with both its free numbers set, the thumb at 1 and α at 0 (R1887)" |
| 27 | §7 "The total and the one constant", 3843 | 1/Ω is "the law's height *at the pivot* (R1591)". R1591 says at home. | "at home" |
| 28 | §7 "The plane", 3935 | Of s = 1 and d = A, "*a turn moves the first*". Eighty lines above, "a turn moves the paint, not the stage". | "the paint is moved past the first by a turn, and past the second by a change of thumb" |
| 29 | §8 "Near and far", 3973 | Told against each other are "*a thing's size A* and its distance d". A is the thumb (3784), a thing's own breadth is B\*, and the split is "at one thumb". | "the thumb, A, and a thing's distance, d" |
| 30 | §9, 4023 and 4029 (C9.1) | Every direction from a corner of the room is noted, and "that is *a read*". In space a read is home and one place across, one direction takes two, and all of them are one vantage's reads together (R1772). | "that is one vantage's reads, taken together", and an extent "two vantages' reads" |
| 31 | §10 "The sphere without B", 4207 (C10.7) | "*One vantage's* is the wedge with its cap", and without B "the cone, three flat faces". Sixty lines above, the wedge with its faces is the dual vantage's, and one vantage has the hemisphere's density. And a single vantage has no B. | Say it of the wedge as drawn: with a length it has a cap, and with none it is the cone |
| 32 | §7 "The plane", 3930; §11, 4313 and 4454 (C11.1) | "*A read* composes by ⊕, turns s to 1/s and orders readings." A read steps, counts and compares nothing (R1872). | "Read geometry", at the three places |
| 33 | §11 "What no record tells about time", 4350 | "Each act opens on the slot the last one kept." By the handover it does. By the first page's write, home goes to the middle of the kept place (R1882). The order is told either way. | "each act begins from what the ones before it kept" |
| 34 | §11 "One length counted", 4456 | "Halving *a length* is the read's." Read geometry has no length (3947). | "halving a ratio is read geometry's" |
| 35 | §7 "The Cauchy family", 3891 | "An amount … or *a sum of amounts* breaks it." The table's third row is amounts and is a Cauchy, and six lines on a sum of Cauchys is one of the routes. | "an edge, a square, or an amount of another law added on breaks it" |

## Hard for a new reader (9)

| | Where | What is wrong | Repair |
| --- | --- | --- | --- |
| 36 | §7, 3835 and 3869 against 3857 and 3888 | The one law has "median 1, quartiles √2 ∓ 1", and then "median 0.0001, width 0.999". The first is one side of home and the second is both. It is never said. | "one side of home" and "both sides" where each is given |
| 37 | §10, 4227, 4257, 4262 | One letter, two things. a, b and c are lengths in Menger's formula, against the paper's first rule about them; a and b are half-slopes of two boosts; and Ω is Thomas's turn beside Ω the total. | Other letters, each said |
| 38 | §7 "Between standpoints", 3903 | "At one foot *it* is |ln r|." It reads as the divergence. It is d, the half-plane's distance, which is not said, and d is a distance in thumbs elsewhere. | Name the distance, and give it a letter of its own |
| 39 | §10 "Gauss–Bonnet", 4273 | "The mutual rule", "the one-way rule", "S/3", "α·S/3 a round". None is said, and the 3 is three standpoints (TLP). | One sentence that says all four |
| 40 | §9, 4109; §7, 3801 | d_c = B\*·L/A has an L that is not said, the thumb's distance from the eye. And "the vertical" stands for the horizon. | Say L; "toward the horizon" |
| 41 | §8 "Near and far", 3978 | "Laid *by address count* the far field runs 1 + ln(d/A); laid *in place*, 2 − A/d." The words are gone from the paper, and why there are two is not said. | "Joined to the near field at one thumb, the far field can be laid by doublings, at 1 + ln(d/A), which has no end, or by what is read, at 2 − A/d, which ends at 2" |
| 42 | §8 "A is a zoom", 3992 | "23 tools at A = 8" has no unit and no page. The 8 is tools, and the page is `ring.html`. What "the line chart" is, is not said. | Say all three |
| 43 | §10, 4141 and 4171 | "Dimension is the number of thumbs square to the read's direction", which makes space two. It is the law's dimension. And K slots are "K *wedges* round the axis", where a wedge has been the octant. | "the law's dimension"; "K slices" |
| 44 | §7, 3813; §8, 4001; §11, 4319, 4434, 4504 | OFS is not spelled out. `dial.js` is another repository's. "One root remains" follows another root in the same line. "The toy's constant 8" has no toy: it is Tao's model on the circle. And "a orbit". | A few words at each |

Where a claim row says the same it changes with the passage: C7.5, C7.13, C8.3, C8.4, C9.1, C9.2, C10.7, C10.11, C11.1
and C11.10, and for T1 C7.1.

## Read and found to stand

The numbers were worked again and hold. In §7: the total on the chord, the standpoint map and 1 + i to −1 + 2i, the
gradients, the screen's 0.35, ⅛ and √3, the ratio of two normals, the divergence, and the Gudermannian. In §8: 0.295,
0.156 and 0.079, Lambert's 0.9, 3.4 and 7.6 in a hundred, 8.80 at K = 128, 0.881, and the moving sky's D². In §9: the
parallax formula, 10.025, 2n − 4, the shares of the discs, one in 769, and the mountain and the tower to the last
fraction. In §10: the wedge's three ways, the thirds and sixths, 0.343 and 0.233, 0.0817 and 0.3234, 0.491 and 0.376,
1.78 of 2π, the composition and the two quarter turns, 1.741° against 1.745°, 0.2086 against 0.2079, the boosts' turn,
and the bearings' 5 and 11. In §11: seven and four, the table of time's numbers, the orders of a, b and c, 0.44127, 84
as 50 and 34, −1.005, Machin's, 9,950, Student's peaks, and the runs UTS, DBR, MSR, SHD, RLY and Kepler's as quoted.
`runs/untold`, `runs/untold-time`, `runs/even-acts`, `runs/sharing-k` and `runs/place-across` say what the paper says
of them but for the points above.

Tried as a fault, and it stands: that the dual vantage "declares B = A". The Opening says that this is how the 1 made
a length is written (R1766), and Part II keeps to it.

*Not checked.* The sources and their dates, and every "not found on a search". The proof behind OFS 3(g). The Tangent
Bridge's own figures, which are draw's. HLX, TWG, THP, TLP and MNY beyond their plans, and CRV, ALG, PWL, FAB, WOS and
its ten fellows, TWK's runs 15 to 17 and POL's 8 and 9. `npm test` was not run, no page being changed.

## What was done

27 December 2026 (Tom, asked whether to make the 44 repairs and record both wordings as rulings: "yes"). The repairs
are made, and T1 and T2 are recorded as R1889 and R1890, in the wordings above. Among the claims C7.1, C7.5, C7.13,
C8.3, C8.4, C9.1, C9.2, C9.4, C10.7, C10.11, C11.1 and C11.10 are changed, and none is new. "Where K goes" is a
paragraph of its own in §8. Essays 17, 18, 26 and 34 had the same lines and are put right, and so are
`two-points.html`, `euler.html`, the physics paper's §6.2 and §13.3, and the rules of R1590 and R1788. A few repairs
came out a little other than the table has them: 17 and 13 name this script, 21 says also that two vantages at one
place give no distance, and 22 says what a pull that falls as the cube leaves. Not done: `tb_algebra.md` and
`tb_spectral.md` in the draw repository still say "tight" (23).
