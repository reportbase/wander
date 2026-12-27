# *Reads and Writes in Physics*, read cold: sections 4 and 5

27 December 2026 (Tom, asked whether sections 4 and 5 of the physics paper should be read cold next: "yes").
`papers/reads-and-writes-physics.md` as it stood at 9bed28f1, lines 519 to 874: §4, motion and time, and §5, the
moving sky. The opening and §1 to §3 were read before (`plans/physics-cold-1.md`), and §6 on is to follow. A Claude
that had not seen the work read lines 1 to 518 for what these pages lean on, and then these straight through. I read
them too, and neither saw the other's list first. Each point below was then checked in the paper, in the rulings, in
the run's own plan, or by calculation (`runs/physics-cold/second.py`, its parts named in brackets). Line numbers are
the paper's as it stood. There are 46 repairs, and none of them needs a ruling: where a point turns on one, the ruling
is there already, and is named. Nothing in the paper was changed by the reading.

**In short.** The physics holds: nearly every figure in these pages was worked again and is right. Three things are
wrong as they stand and matter most. The loop of two quarter turns and back comes home turned 120°, not 90°, by the
paper's own formula 35 lines above. The passage on the quasars says that the excess over the background's speed "has
not been reproduced independently", and it has, on the same catalogue and in a second kind of source, while two other
samples do not show it; and the odds it gives against its colour slices are on errors that its own run found too
small. And "at the hemisphere", for the place where no purity moves a spin's phase, is half a hemisphere. Most of the
rest is a condition that a sentence has lost, as in the first reading.

## What was done

27 December 2026 (Tom, asked whether to make them: "yes, make the 46 repairs"). All 46 are made as listed below, with
these differences.

- Rows 13 and 43 together: γ² − (γβ)² = 1 is in §2 already, as the hyperbola, so §4.2 keeps only what κ = −1 says of
  1/γ².
- Row 24, the circle's sides: §3's table had "two shares of one circle" for the same pair, and says "two sides" now.
- Row 30: §12.1's "scale test" (2575) waits for that part's reading, with the two others in §6 and §10 (1144, 2406).
- Row 35: the star's shape. In saying what failed it was found that the paper gave e as "0.869 to 0.880" without the
  dates. Run 3 has 0.869 without them; 0.879 is with the dates and 0.880 with the velocities (KPL, runs 4b and 5). It
  says so now.
- Row 36: the two boosts' half-slopes are p and q and the turn Θ, as in *Reads and Writes* §10. The walker has no
  letters. The tetrahedron's a, b and e are said to be edges from one end.
- Row 41, the coiled fibre: the run's plan says why it has no numbers. The paper could not be opened, and no other
  source quoted them.
- Row 42: twelve references are added, the six, the four of row 2's passage, the table of row 10 and the single
  resonator of row 35. Carter et al. is 2017, its data 2016. Lopez et al. and Ungerer et al. are given by their
  datasets.
- Row 44: "Four later runs, on measurements of an NV centre, a phase qubit, light and nuclear spins": the runs are
  four, and the last kind has three papers of its own.
- *Reads and Writes* §10 has row 6's words, with a change note. In the file of changes a note of the same day on
  *Reads and Writes* stood at the end of the physics paper's part, and is moved above it (R1901).

Checked: each repair was found at its one place in the text, and every figure in §4 and §5 before and after was
compared, so that the only ones gone are those listed here. The titles and pages of the new references were taken from
Crossref, arXiv and Zenodo. `papers/physics.md`, the working record, is as it was. Not checked: the new papers beyond
their abstracts. `npm test` was not run, since no page is touched.

## Repairs: said as so, and not so as it stands (24)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 769 to 770 | "Essay 13's quarter turns about h, then v, then back about each, coming home turned 90°, are the octant's loop." That loop leaves 120° [1], as the formula at 734 gives, and essay 13 says 120° itself. The octant's 90° is of another loop: a direction carried along its three sides. | "A direction carried along the octant's three sides, a quarter turn each, comes home turned 90°, its area π/2. (Quarter turns about h, then v, then back about each are another loop, and leave 120°, §5.3.)" |
| 2 | 702 to 708; 2445 | Three things about the quasars. "Has not been reproduced independently": it has, and it is contested. The odds of the colour slices, 2.6 × 10⁻⁴, are on errors from resampling, which leaving out parts of the sky shows to be 1.7 times too small; on the wider ones they are about 0.06 [10]. The 2.7 is by our own estimator, which gives 22% more than the amplitude the catalogue's makers publish; by their recipe it is 2.1. §11 says the second half of that and §5.2 does not. | Drafted below. |
| 3 | 805 to 806; 1999, 2493 to 2508 | The phase stands "at a quarter turn at the hemisphere for every purity". Each pure state has half the solid angle, so a hemisphere gives a half turn. The quarter turn is at a solid angle of π, which is a quarter of the sphere [18], as `plans/bwl-plan.md` has it (its share ¼, 180°). | "where the loop encloses a quarter of the sphere", in the three sections. |
| 4 | 599 to 602 | "The line's width Γ and the decay time τ are one quantity, the height γ … Their product is 1." Γ is the full width, twice γ, and the state empties at twice γ, as the square of the amplitude. With γ for the width the product would be ½ [8]. | "Γ, the full width, and 1/τ, the rate at which the excited state empties, are both twice the height γ of the point z". |
| 5 | 670 to 671, 739 | "Angles between nearby stars are kept." The angle between two stars is how far apart they stand, and a boost changes it: at 0.6 of light's speed one degree becomes a half ahead and two behind [2], as 858 says. What is kept is the shape of a small figure of stars. | "the shapes of small figures of stars are kept, though not their sizes", in both places. |
| 6 | 739 to 741 | "By Liouville (1850) every conformal map of the sphere is Möbius." His theorem is for three dimensions and up, as the title in our own list says. On the sphere it is so of the one-to-one maps of the whole, by complex analysis, and with the two sides of the sky kept. | "Every one-to-one conformal map of the whole sphere that keeps its handedness is Möbius (classical: the maps of the Riemann sphere), and those maps are the Lorentz group's that keep handedness and the direction of time". |
| 7 | 627 to 628 | "The only constant joining place to time is a speed." The line before names another, the walker's D, a length squared over a time, and §4.1's pull is a third. R362 has already said that this sentence ran two things together. | "and what joins place to time is an amount: here D, for light its speed, in §4.1 the pull". |
| 8 | 834 to 836 | √(36V²) is "rational exactly when it has rational coordinates, a new root otherwise". One way only. Edges square to one another with squared lengths 1, 3 and 3 give √(36V²) = 3, and no rational coordinates [11]. | "rational whenever it has rational coordinates, and at times when it has none; else a new root". |
| 9 | 812 to 814 | "Measured over Dirac is 1.0018, the rest QED." Dirac's value here is for a proton that never moves. The electron's moment adds 0.232% and the proton's motion takes off 0.054%, and together they make the 1.00177 found [13]. | "the rest the electron's own moment (QED), 0.23%, less 0.05% for the proton's motion". |
| 10 | 745 to 755 | Of the "whole family" three others were tried, and 15 and 42 are not their groups' sizes but how far they had grown after one step and two; the third gave 80. The list the argument then uses is of algebras near a point, as *Reads and Writes* says in its Closing, and it was checked in a later paper's table (arXiv:1508.00726), not in the one cited. | "(6; three others tried reach 15, then 42, and go on growing)"; "near any place on the sky, and so, joined up, on all of it"; the source said. |
| 11 | 586 to 587 | The turn's one invariant law is "the Cauchy, a median at the corner". What every turn leaves alone is the Cauchy on both sides of home, whose median is home. One side of it, whose median is the corner, is carried 39% past the horizon by a turn of slope 0.7 [19]. | "(the Cauchy on both sides of home, each side's median its corner)". |
| 12 | 763 to 764 | "Turns of the plane commute, so carrying a direction round any closed loop brings it home unturned." On a sphere too what is left is a turn about the place one stands on, and those commute. Nothing is left in the plane because it is flat, as the next sentence says. | "The plane is flat, so". At 766 the sphere's reason is that it is curved. |
| 13 | 585 to 586 | "1/γ² composing as a product, so γ² − (γβ)² = 1". Two speeds of 0.6 give 0.2215 and not 0.4096 [6]: there is a divisor, (1 + sa)². And the "so" does not follow, that identity being γ's definition. | "at κ = −1 it says how 1/γ² composes. The boost's Pythagoras is γ² − (γβ)² = 1." |
| 14 | 570 to 573 | "E + pc to (E + pc)/k", and "boosts compose by multiplying k". Both hold along the motion only. Square to it E + pc goes up, 2.41 to 3.23 at k = 2 [5]; the product is still kept. | "A boost along the motion"; "boosts along one line". |
| 15 | 526 to 535 | Time to contact "at every distance", two looks giving it "exactly", and how close a thing will pass. All three are for a straight course at a steady speed. A thing at 10 that is speeding up by a tenth a tick arrives at 7.3, and one that is slowing by it never comes [3]. And "a bearing that holds still is a collision" only while the distance shrinks. | One clause at the head, "for a straight course at a steady speed", and "while the distance shrinks". |
| 16 | 546 to 547 | One slope composed with itself lands on the corner or the horizon "only when it is 1". Also when it is −1 [4]. And in a passage on clocks it does not say what it has to do with one, as *Reads and Writes* §11 does. | "A clock that steps by one and the same slope, a fraction other than 1 or −1, never lands exactly on the corner or the horizon (Niven 1956)". |
| 17 | 540 to 541 | "The pull is an amount in a unit, so a bounce's ticks, counted, give its size." The length of a tick has to be carried in as well, if the pull is in metres and seconds. | "with the pull and the length of a tick carried in". |
| 18 | 610 to 622 | "Each pair is a width measured in frequency or energy." The pion's is not: it is worked out from how often two photons make one. And only the pion is said to be off, by 2.05 of its errors, where cadmium is off by 1.90 [9]. | "the pion's width worked out from how readily it is made"; "the pion's and cadmium's are 2 and 1.9 errors off, and the pion's is a tension known in the particle data". |
| 19 | 794 to 797 | Leek's points follow "twice the solid angle … with slope 1.013 ± 0.003". That is 4.3 of its errors from 1 [15], and the error is the points' scatter alone; the run's plan puts the reading of the axes at about 1%. "Twice" is not followed either: the phase between the two states is the whole solid angle, each having half, and the echo runs the loops twice. | "follow the solid angle of all the loops run, the echo's too, with slope 1.013, the figure's axes being good to about 1%". |
| 20 | 732 to 736 | The small loop of boosts "leaves a rotation". It leaves a boost too, 0.43ε³ to 0.75ε³ at the angles tried [12], since the four steps do not bring the speed back to nothing. The rotation given is what is left once that is taken out. | "leaves a boost of the order of ε³ and a rotation of". |
| 21 | 781 to 784 | "Two turns with half-slopes 2 and ¾ … leave cos(Θ/2) = 17/25; two boosts … leave tan²(Θ/2) = 20/2401." The first is a loop, there and back; joined, those two turns make a half turn [17]. The second is two boosts joined, and the angle between them is not given: it has the cosine 2/3 too, and at a right angle it would be 4/225 [16]. | "the loop of two turns there and back"; "two boosts joined, along lines whose cosine is 2/3 also". |
| 22 | 865 to 866 | Light that went round "once more" makes subrings "whose shape is set by the hole's geometry whatever the gas does". By the paper cited they come nearer to the shadow's edge with every orbit. The first is not there yet. | "once more, and more, forms ever thinner subrings that close in on a shape set by the hole's geometry". |
| 23 | 635 to 639 | Two of the resonance's figures are by a test that is not said. The two widths "agree within their errors on 96%" and are "past their own errors of 0.4% on a quarter": the run's test was three errors and 2% more. And 91.8° is across the full width, not "the half-width". | "within three errors and 2%"; "across the width at half height". |
| 24 | 528; 550; 559; 576; 611; 681; 701; 827 | Eight small ones. "Too long by π/2" is by a factor of it. A thing unchanged by the swap is stationary at the corner if it is smooth there. "Its two shares", pc/E and mc²/E, add to 1.41 at the corner [7]: they are the circle's sides, and the shares are their squares. e^(aτ) needs c, e^(aτ/c). The lifetimes run from 10⁻¹⁶ s, 8 × 10⁻¹⁷, as the eight powers of ten at 622 need [22]. The D⁴ is of the brightness over all colours together. "Nearly three times" is 2.6 to 3.3 by the slice [21]. The deficit a vertex falls as 1/r where the mesh's cells grow with r. | The words named. |

**Row 2, drafted**, from "With the payload's part divided out" to the end of the section:

> With the payload's part divided out, four slices by brightness give one β, (3.31 ± 0.27) × 10⁻³, 2.7 times the speed
> read from the microwave background, as one motion of the observer should: the first test passed in a form that could
> have failed. The amplitudes are by our own estimator, which on the whole sample gives 22% more than Secrest et al.
> publish; by their recipe the whole sample gives 2.1 times. Slices by colour give 2.3, 2.8 and 4.6 times it, which no
> motion of the observer can do. On the errors fixed before the run the odds of that are 2.6 × 10⁻⁴, and the second
> test failed. Leaving out parts of the sky shows those errors to be about 1.7 times too small, and with that the
> odds are about 0.06: a doubt, and not a finding. The direction lies 21–28° from the background's. So part of the
> dipole may belong to what arrives, or to a selection that depends on colour. The sort does not settle where the
> dipole comes from. It says which part could be the observer's. Others find the same excess in this catalogue by
> another method, 2.7 times (Dam, Lewis and Brewer 2023), and one in radio galaxies, less surely (Secrest et al.
> 2022). Two other samples agree with the background's speed (Darling 2022; Mittal, Oayda and Lewis 2024). What makes
> them differ is open.

## Repairs: one line against another (10)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 25 | 722 to 723; 775 | "Whether this rotation is a reading in the paper's sense, and it is." 717, 731 and 779 say that it is a map between looks and not itself a read, as R825 and R826 do. And 775, "The turn is a direction". | "whether this rotation can be had from directions alone, and it can"; "The turn has no unit". |
| 26 | 713 | z ↦ k·z, where 669 and 677 have z ↦ z/k for the same boost on the same chart. | z/k. |
| 27 | 529 | Time to contact "is a count of the observer's own ticks". It is hardly ever whole, and §1.1's table makes a count discrete. R1243 calls it an extent. | "an extent, so many of the observer's own ticks, whole or not". |
| 28 | 543 to 544 | "One look, one sweep from the standpoint to what it picks." A look picks nothing (R1633, R1701), and the sweep is not a path (218). | "One look holds no time". |
| 29 | 753 to 755 | "An extent is a finite list of numbers." The premise at 746 is that a *change of standpoint* is fixed by finitely many, and 731 says such a map is no extent. And "what no read can hold makes no difference" is not one of the four as they are listed. | "that a change of standpoint is fixed by finitely many numbers"; say that the first is the first of the four, put as a fact about the world. |
| 30 | 776, 853; 2575 | "The scale test" is now the change of the units (R1902). And at 853 it does not sort the three things a number may carry: it parts an amount from a ratio, and what parts the other two is another route, as the third bullet says. | "The change of the units settles the first question: an image fixes only". |
| 31 | 842; 873 | §5.5 has read geometry and write geometry, a thing's own shape. §2 has the read's geometry and "physical geometry", a number line in a unit. Two names and two meanings (R1091). And "two writes, the hole's spacetime and its gas", where 852 has the gas as what the hole sends. | A clause at 842: "write geometry, a thing's own shape, which §2's physical geometry puts in a unit"; "the hole's spacetime and the light of its gas". |
| 32 | 791 | Berry's phase "(§8.4 …)". §8.4 is Born's weight. | §8.5. |
| 33 | 1526, against 655 to 657 | §6.4.4 has S2's distance and mass both "within 4% of the paper's". The mass is 7.5% above the one the paper gives, and 4% above what its S2 elements imply [20]. | "the distance within 4% of the paper's, and the mass 8% above it (§4.5)". |
| 34 | 677 to 680 | "Either way the rapidity is the coordinate of a map between the looks", where the first way takes only one look. | "of a map between two skies, the second one either looked at or put in". |

## Repairs: cannot be followed as they stand (8)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 35 | 642 to 643, 659 to 660 | "R1, R3, R5, R9 and R13 killed", beside the ruling R362, read as rulings; V1 to Z3 are said nowhere. What failed is not said. "**Checked**" is not one of §1.4's marks. | Say in words what failed, and use [data]. For the wire and the resonators: the two widths parting, the fit's quality, the cable's delay. For the star: the shape without the focus given, the period and the size by the first estimator, and what freeing the frame, the amounts and the light's travel time did. |
| 36 | throughout | One letter for many things a few lines apart. D: a walk's constant (625), a Doppler factor (672), a distance (854). k: a scale (538), the ratio of four different pairs (550 to 553), a Doppler factor (570). τ: time to contact, proper time, a lifetime. a: an acceleration (576), a slope (584), a boost's half-slope (721), an edge (830). s: a stopping distance (532), a slope, half a triangle's way round (821). Ω: a turn (721), where §1.3 has the total. A and B at 822, and U at 551, never said. | A word at each. "The distance" and "the Doppler factor" written out in §5.5. Θ for the turn, as at 783. "W = A + iB". |
| 37 | 575 | "The read's own lay of the celerity" is said nowhere. It is the rule of MOT run 3, the slope itself up to the corner and 1 + ln s past it, and it is not the read's: the read's map gives arctan s [14]. | "never more than 1 − ln 2 nats from the rule that joins the two, s up to the corner and 1 + ln s past it". |
| 38 | 721, 781 | "Half-rapidity 1/5 and 2/3": these are the tanh of half the rapidity, as 721 has it. | "half-slope of the boost", as *Reads and Writes* §10 says it. |
| 39 | 543 to 548 | The clock. "Other clocks, other syntheses": other than what is not said. "[exact: CLK]" closes a passage of which only the one sentence on a slope is exact. | The mark on that sentence. "A dial, a law, an equation and a system's own cycle can each be one". |
| 40 | 685 to 689 | "Two echo times" are one sending and one return, and "the two clocks' counts … their geometric mean" is of two stamps on one clock. | "the times a pulse is sent and comes back"; "the two stamps' geometric mean is the other clock's count". |
| 41 | 553; 624; 634; 640; 658; 792; 838; 866 | Words nobody new can follow: "a baseline's conditioning"; "hidden in the same way"; "what that turn carries"; "the selection's floor"; "the missing amount"; "could not be reached as numbers"; "at snippet depth"; "a route test". | A few words at each. "Snippet depth" becomes "in a search that read abstracts and not papers". |
| 42 | 635 to 648, 845, 547; 744; 3736 on | Six papers cited and not in the list: Lopez, Rieger, Carter, Gillessen, Kerr and Niven. One path written `../plans/`. "Code and data" has the resonances under §8 and the star under §6, and no line for HLX, PYK or SRB. | Add them. |

## Repairs: history, and told more than once (4)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 43 | 583 to 591 | Velocity addition with one sign changed, its unchanged weight, no total and no π are in §2, "Boosts: the same package with no total". The last sentence says "that is §4.2's 'the sign is the world's'" inside §4.2, ten lines after it was said. | Keep the one rule with κ and the first correction, point to §2 for the rest, and cut the last sentence. |
| 44 | 797 to 807 | The four later loops are told here, in §8.5 and at length in §11. Here they cannot be followed without §11. | Keep Leek's, and one sentence: "Four later sets of measurements, on an NV centre, a phase qubit, light and nuclear spins, hold in part and miss in part; they are told in §8.5 and §11". Every figure cut here is there already. |
| 45 | 679, 717, 731, 779, 816 | "A map between the looks, not a read" five times. That a rate of turning needs a clock, twice (787, 818). "The velocity law, the tanh of the rapidities' sum" says its own sentence again. | Once each, at 717 and 787. |
| 46 | 632, 647 | Two sections begin with their own heading again in bold. | Cut the bold. |

## Seen on the way, outside these lines

- *Reads and Writes* §10, "Two boosts along one axis" (4390), gives Liouville for the sphere too. Row 6's words would
  do there, a phrase, with row 6 when it is made.
- `papers/physics.md` 326 to 328, the working record, has row 2's odds without the wider errors.
- §12.1 (2575) has "the scale test" as well. For that part's reading, with 2544's list.

## Set aside

- The reader asked whether "eight orders of magnitude" is nine. It is eight, 8.3 [22]; it is the 10⁻¹⁷ that is wrong
  (row 24).
- The five lifetimes' χ² comes to 8.60 from the figures as printed, against 8.43. That is the rounding.
- I had asked whether home, the horizon and the corner may be said of the energy circle, which is no relation space.
  563 says that they name places on the arc and nothing more, so they stay.
- The reader has a second tetrahedron, with whole-number edges. Row 8's is simpler and was enough.

## Read and found to stand

Worked again by the reader or by me: x/ẋ, the two looks, τ̇ + 1 = d/2s and Lee's −½; ωτ/√(1 + (ωτ)²); 8A/P² and the
√k; the range's and the collision's forms; the corner's 0.2117 and 388.6 MeV; both forms 6.07% high there, and one
the other's under the reciprocal; γ, γβ and k; the rule for all three signs of κ and its first correction; 1 − ln 2;
the Lorentzian and its phasor; sodium's 1.0010 ± 0.0025, the pion's 1.076, krypton's 1.06 and p = 0.13; the walker's
landings and passage times; S2's 4.45 and 4.6 million suns; D²/4π, D⁴ = D²·D², ½·sech² and the slide; k² for the
hottest over the coldest, and 0.67 for 0.6; the radar's k² and τ²; 2β with no cut, 60–70%, 2.68; the Thomas–Wigner
formula and the triangle's area; both small loops' next terms, −1/12 and 1/3 + cos φ/4; the Galilean miss of 0.046;
Foucault's 357.6 ± 3.3 and 0.74; 10,969.045 and 0.501; the half-angle rule, (65/42)·i, the sign of tan(ε/2) and the
count of quarter turns; −r_s/2r³; the tetrahedron's factor and 2π − 5·arccos(1/3); 2GM/c² and √27·GM/c²; the ring's
0.05 μas; and the wire's, the star's and the ring's figures against their runs' plans.

## Not checked

The papers cited were not opened, but for seven abstracts on arXiv: Dam, Lewis and Brewer; Secrest et al. 2022;
Bashir et al. and von Hausegger et al. 2025, which look again at the same catalogue and find the excess less
unlikely (3.3 to 3.6 errors) and as large as it was; Mittal, Oayda and Lewis; Darling; and Johnson et al. No run was
made again. `npm test` was not run, since no page is touched.
