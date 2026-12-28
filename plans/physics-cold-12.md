# *Reads and Writes in Physics*, read cold: section 10

28 December 2026 (Tom, asked whether to read it next: "yes, read section 10 cold"). `papers/reads-and-writes-physics.md`
as it stood at 4bbb203b, lines 2737 to 2881: contact read from inside, the engines, the flight, the Boris step, the
blast, the rubble, the cooling gas, the equation of state, the window, the moon and the flock. What stands before it was
read already (`plans/physics-cold-1.md` to `plans/physics-cold-11.md`), and §11 on is to follow. Two Claudes that had
not seen the work read these lines too, one to 2804 and one from there, neither with my list. Each point was then looked
up in the paper and in the runs' own plans, or worked again (`runs/physics-cold/twelfth.py`, its parts named in
brackets). Line numbers are the paper's as it stood. There are 50 repairs. None of them moves a ruling, so no wording is
offered for one. Nothing in the paper was changed by the reading. The repairs were made the same day, below.

**In short.** The physics reproduced here stands: the aim's formula, the scaling, the Boris step, Haff's law, the
equation of state and the flock's step all check. Five statements are wrong in themselves: that each simulation has a
referee (row 1); that no engine has an angle but a turn's (row 18); that every contact of the cooling gas was met at its
moment, which the plan had taken back (row 33); that a yield needs two amounts, where it needs three (row 26); and the
flock's density, which was 4 and not 0.4 (row 47). Four conclusions go past their runs: that the belt's median is the
belt's (row 29), that rubble's tail is set by the threshold (row 31), that the gas's shortfall has its cause found (row
36), and that the equation of state is reproduced within the noise at every filling (row 41). And the section is again
short of its kills: ENG, PEX, PTA, MJA, CNB, POL, POR, RUB, MRB, HAF's first, CFH and VSK each lost a prediction that is
not told, or not told as lost.

## Repairs to 2737 to 2804: contact, the engines, a flight, the Boris step (24)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 2737 to 2739 | "Each simulation here is checked against a referee that computes the known physics directly." Few are. The blast and the belt are measured data, the flight and the Boris step are exact, the rubble has no referee, and the three engines are each compared with a scaled copy of themselves. The heading's [simulation] stands over all of it. | As drafted; each passage keeps its own tag. |
| 2 | 2741 to 2750 | r_a/d and r_b/d are called shares. They are parts of one whole only at contact, where they add to 1. "The sum needs no square root" holds once they are had: from places, d takes a root. | "Ratios"; "given the two readings, the sum needs no square root". |
| 3 | 2744 to 2745 | "Equals the referee's to rounding, and scaling the world moves no reading" has no range. The rack of 16 keeps to rounding for its 8 seconds; a crowded field parts from its referee after about two. To the bit was shown at twice the size. At 7 and at a thousandth the crowded field's readings parted by up to 4.7·10⁻⁶, which killed POR's first prediction: rounding grown by the crowd, and no reading moved. | Give the range, the size and the kill. |
| 4 | 2751 to 2752 | s in the aim's formula is the striker's run to contact, a length [1]. It is not said, s is elsewhere v/h, and lower down it is h/R − 1. Also unsaid: equal balls, a striker started from rest at a known place, a still object ball, an error small enough for first order. | ℓ for the run, with the conditions. |
| 5 | 2753 to 2755 | "1.5 to 2 a contact on an open table" leaves out the first contact, which costs 3.1. The medians by depth are 3.1, 4.6, 6.8 and 8.6. "About the digits it started from" fails close in: a full hit spends log₂(2^L − 1), nothing at L = 1, and gains below. | "About 3 at the first contact and 1.5 to 2.2 at each after"; "about L, once L is 2 or more". |
| 6 | 2755 | "POL runs 8–9" hides that run 8 was killed: 92 of 180 contacts and 19 of 60 chains kept to the formula. The engine found its contacts at a fixed tick, already overlapping. It was changed to find the moment h + v = 1, and run 9 held on all. | Tell it: it is what makes the formula a test. |
| 7 | 2750 to 2751 | "MRL's two laws" is the one mention of MRL in the paper, and which laws is not said. | Cut the name. |
| 8 | 2757 to 2758 | "Trigonometry only turns the player's aim into a direction, a fixed 12 or 13 calls a shot." The thirteenth is an arcsine that writes the first cut in degrees for the record; ten are the aim's and two the start of the shot's. And it is of the engine as it stood in November: since PSV there are none, as §13 and *Reads and Writes* §14 say. | Say both. |
| 9 | 2756 to 2763 | ENG lost five predictions, four in run 1 and one in run 2, and the passage tells none. *Reads and Writes* §14 has the count. The stop and the order of pairs, told here as found, are what killed the fourth. | Tell them in a sentence. |
| 10 | 2759 to 2762 | "The same to the bit" and "parts only where contacts chain" are of two checks. With pairs resolved together 18 of 58 shots differ, 17 of them by no more than 1.2·10⁻¹⁴ and one, with chained contacts, by 0.47; two of the challenges' shots end 2.3 and 13.2 units away, and are still solved. | "Beyond rounding", with the figures. |
| 11 | 2764 to 2767 | "The two slopes" before contact are r_a/d and r_b/d, which are not slopes; the slope is their ratio. (v/h)³ is b's mass over a's, which is not said, and §13's table has it the other way up. The rest repeats the passage above. | Fold what is new, what a contact writes and what it takes as amounts, into "Contact read from inside". |
| 12 | 2768 to 2774 | [exact] and "CNB runs 1–2" stand over things no run tried. The vacuum is exact; the drag was integrated by steps; and wind, spin, telling causes apart from one path, and pool as the clean case are a reading. | Tag the three apart. |
| 13 | 2768 to 2770 | "g gives only size": v₀ and g do, as v₀²/g. With drag the shape hangs on β and on the launch slope, for a constant drag coefficient, even air and flat ground. L is the drag length and is not said. That one shape goes with one β is forced by the dimensions, as the plan says, so "to 10⁻¹¹" checks the code. | As drafted. |
| 14 | 2770 | 0.2100 is 0.21008 [3], so 0.2101 to four figures. The run's own figures were at the limit of its steps. Its first prediction here was killed by the same limit, and a second made; the text does not say so. | "≈ 1 − 0.210·β", and the kill. |
| 15 | 2771 to 2773 | "Possibly each source's share of the sky there times its amount, the inverse square's form." It is so only if the amount is per unit of the area that faces the place; taken as a mass, it counts the distance twice. | Cut it; §6 has the pull at a place. |
| 16 | 2775 to 2784 | The three engines' kills are not told: PEX's X1b, that the one threshold left as an amount would show (it never did), its X4 to the letter and part of its X5; PTA's A1 and A6; MJA's B2 to the letter. | Tell them; X1b and A1 bear on what is claimed. |
| 17 | 2781 to 2783 | Pooltool's three are "all the world's measured ones or a spacer", but the plan calls the spin's proportionality a modelling choice. MuJoCo's tick is no part of its contact, and its three are settings declared to the user, so not "hidden". | "One measured, one a choice of model, one a spacer"; "its tick and its soft contact". |
| 18 | 2784 to 2785 | "In all three, contact is the share test multiplied out and the only angle in a step is a turn written as one." Pooltool skips a pair of balls by comparing an arccosine with an angle, which is what killed A1. Our own engine decides by the share itself, and multiplied out only first, to skip; and it has no angle in a step. | As drafted. |
| 19 | 2775 to 2784 | Once every amount is scaled as its dimension asks, the game has to be the same. What can fail is that all of them have been found. And it is the same to the bit because the scale is 4, whose root is 2. | Say what the test is of. |
| 20 | 2785 to 2789 | "Buckingham's π groups the wedge's directions": §1.2 of this paper says they are so with one base unit and need not be with more, and here there are two, R and G. "The wedge" and "tower" are not defined. That a real table four times larger plays another game is argued, and not run. | As drafted; define the tower once. |
| 21 | 2794 to 2798 | That a step takes σ to σ ⊕ (−t) ⊕ (−t) holds for the magnetic part alone, with the field square to the velocity's plane; an electric field's two half-kicks come before and after. The drift is of even fields at right angles. Each is an identity, so that 963 cases agree checks the code. | "An identity", with the conditions. |
| 22 | 2797 to 2798 | The first checks of the drift and of the determinant missed their bounds, 6.2·10⁻⁹ against 10⁻⁹ and 2.2·10⁻¹¹ against 10⁻¹². They were replaced by exact ones, which for the drift ask something else, a fixed point and not a mean. | Say so. |
| 23 | 2799 to 2802 | That a step keeps volume is known (Qin et al. 2013), and that cosine and sine can be had with no trigonometry is in a paper the plan cites (JACoW WEP5134). Neither is named, so "determinant 1" reads as ours. arXiv 2108.02426 is Kato and Zenitani 2021, and the 2025 paper is Zenitani and Kato's. | Name them; "known" for the determinant. |
| 24 | 2792 to 2813 | Tom's questions are quoted in three passages, and the paper's body is kept clean of its history (R1235, R1489). | Cut them; the plans have them. |

## Repairs to 2805 to 2881: breaking, a gas of discs, from one standpoint (26)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 25 | 2806 to 2808 | "Gives the Sedov–Taylor exponent from ratios alone … 0.426." That is not ⅖, and the prediction, 0.40 ± 0.02, was killed: the sentence claims it before it says so. The fit is of 21 frames, not the table's 25. "The same in metres, pixels or slopes" could not have failed. | "The exponent can be had from ratios alone, whatever the unit: 0.426 …, against ⅖". |
| 26 | 2808 to 2809 | "The yield needs two amounts carried in." Three: a length, a clock and the air's density. A clock wrong by k costs k². It takes the air's heat ratio too, 1.4, as a choice: Taylor's other one gave him 23,700 tons. | "Three amounts and a choice". |
| 27 | 2809 to 2810 | 18.1 against Taylor's 16.8 is in two different tons, 4.184 and 4.25·10⁹ J. In one it is 6.2% and not 8. The formula gives the blast's energy, and the accepted figures are of the whole, light and heat included, so coming under them is what is expected. | Both. |
| 28 | 2812 to 2814 | "Fall as D^(−1.58)" as if by one law. It is −1.88 from 10 to 30 km and −1.29 from 30 to 100. The fit is of 6,754 bodies, not 127,487, and to go from size to mass takes one density for all. | Give the three and the count. |
| 29 | 2815 to 2817 | "The carried mean is the largest bodies', the median the belt's." The median is the cut's: 13.6 km, where a law of that slope cut at 10 km has 14.5 [14]. Move the cut and it moves. What was shown is that, for one cut, another sample would give nearly the same median and not the same mean. That is R1609's, on heavy tails, beside R1605's. | As drafted. |
| 30 | 2818 to 2822 | [exact] is over a simulation with random draws. "Gives Kolmogorov's log-normal": after eight generations it is still skewed, −0.39, and it held its bound by 0.002. Of run 1's other predictions one could not fail and two had nothing to measure. | "[simulation]"; "tends to"; tell them. |
| 31 | 2819 to 2821 | "The tail above breaking is set by the threshold." The threshold was never changed. As foretold, the slopes were −3.50 and −3.65 and the prediction was killed; −2.9 leaves out the whole blocks, done afterwards. Each rests on about 163 pieces, so their difference is known to about 0.3 [13] and 0.12 to 0.15 is none. Below, in the floor's band, the draw does matter, by 0.40, as foretold. | As drafted. |
| 32 | 2822 to 2826 | The spheres' run has no name (MRB, run 1), no tag and no kill: the clock's form was killed at e = 0.7, 5.2% slow. "(1 − e²)/3 to 0.8%" is with the correction for a₂. Against the plain third it is 1.05% off at e = 0.8. The instability it came near is the shear one. | Name it; put in the correction, the kill and the word. |
| 33 | 2827 | "Each met at its exact moment within the tick" was taken back. The test was faulty, and read again about 0.15% of the contacts were met late (the plan's dated correction, and `run2-carried.txt`). 3.6·10⁻¹⁵ is the worst of four runs of about 4,500 contacts, not one of 18,000. | "All but about 0.15% met at their moment". |
| 34 | 2828 to 2829 | "Slow by Enskog's contact rate (−2.5%)" reads as a fault in Enskog's rate. That is for a gas with no walls. In a room 59 diameters wide 2.2% of the discs' circles of contact lie past a wall [10]. The run with no walls, below, has the rate to 0.1%. | "Slow by the walls' share of the contacts", marked as worked out afterwards. |
| 35 | 2829 to 2833 | "Growing as e falls" rests on 1.09 ± 0.29 against 0.73 ± 0.30, which does not show it. H3, killed at both, is not told; nor that run 2's bound was set after run 1, so that its one pass is weak. | Give the errors and the kill; "not shown to grow". |
| 36 | 2830 to 2839 | "Its cause not found" and, six lines on, "it is the gas's … the known cause … agrees in sign, size and cause". No run of ours shuffled the colliding pairs, which is how Nakanishi showed it. That contacts close more gently is the same loss said another way, not its cause. | "In sign and size; the cause Nakanishi gives was not tested here", once. |
| 37 | 2833 to 2834 | "Not the box's long shear flows" is told with the kill that suits it, H9. H8, that a larger box falls short by more, held, though barely: 1.00% in the smallest and 1.64% in the largest. | Tell both; "not mainly". |
| 38 | 2834 to 2839 | "Close more gently, by 1.0–1.7%" is of the closing speed's square, so half that of the speed. And "2.0–2.4% against the plain" leaves out runs 1 and 2 and a box of run 3: all of them give 1.7 to 2.4 [15]. | "In its square"; "1.7–2.4%". |
| 39 | 2840 to 2842 | "Agreeing within 0.6%" from filling 0.1: there they differ by 1.35%, and by 0.55% at most from 0.3 up. "Within 0.6% to area fraction 0.3": at 0.1 the first run was 1.07% low, which is part of E3's kill; 0.43% is a second run's, ± 0.76. | Give both figures. |
| 40 | 2843 to 2845 | That a disc's second contact in a tick is what loses the pressure is told as shown. The plan has it as a reading. What was shown is that the shortfall goes with the tick. | "Read as". |
| 41 | 2848 to 2851 | "Run 1's apparent remainder of 0.8%" has not been met before; it is a mean over three fillings. At 0.60 run 1 was 1.60% low, and the interpolation explains 0.1 of it. Together the three runs there are 0.35% ± 0.17 low [11]. 0.50, killed too at 1.17% low, was not run again. So "reproduced within the noise" is of one filling. | "At 0.60, to about half a percent; 0.50 not run again". |
| 42 | 2852 to 2853 | "Flat across to 0.1%" holds from 10 diameters in. The band from 3 to 10 is still 0.6% denser. The room is 99 diameters wide, not 98 [16]. | Both. |
| 43 | 2856 to 2863 | The window has no run's name (POL, 11 to 18) and lacks its conditions: a gas at rest with itself, in a world of 13,581 discs. The world 256 times larger was tried for the work alone. The window's count swings 12% less than the referee's, its band costs 2.5 times the bare window, and just after a pan it is 3.5% thin. It took five versions, four of them killed. | As drafted. |
| 44 | 2860 to 2863 | "It lost a pulse": killed, with both ways of holding the far field, over three runs. "Must be held at its own size until it arrives" is a lesson drawn, and the plan says it was not tested. | "Killed"; mark the last as a reading. |
| 45 | 2864 to 2868 | The moon has no run's name either (CFH run 1), and two kills are not told. One is the clause printed here, "tight where an edge touched the moon": 65% of those directions were within 3%, against 80% foretold. The other, 7 directions left bare, was a threshold set too fine. | Tell both. |
| 46 | 2865 to 2868 | "The face" is the 58% of the directions ever seen, 4% is its r.m.s. (the worst is 11%), and the moon neither spins nor changes its speed. The outline's figure is with the track given; told from the directions alone it matches the truth at 0.57 and not 0.87. | Say so. |
| 47 | 2876 | "ρ = 0.4, N = 400 and 4000": both runs have ρ = 4 (rooms 10 and 31.6 wide). So do the 1995 paper's five sizes [12]. The 0.4 is from its caption, against its own sizes. | "ρ = 4", with a word on the caption; a dated note in VSK's plan. |
| 48 | 2874 to 2881 | "Within the seeds' scatter": V4 was killed, 2 points of 24 parting by over three errors with 4 seeds. With 16 they did not. The exponents' two predictions were killed on both routes, and are not called kills. And no trigonometric call is not no root: each sum, and each draw of the noise, takes one. | Tell them. |
| 49 | 2805 to 2881 | Letters used and not said, or in two senses: a₂, e, τ, g(σ) and φ; η is a filling and then a noise; R a fireball, a ball and a range; L levels, a drag length and a room. "DEM", "the page's tick" and v_a are not said either. | A word for each at its first use; φ for every filling. |
| 50 | 2737 to 2881, 4261 | The list of code and data for §10 leaves out ENG, CNB, BOR, TAY, CAS, RUB, HAF, EOS, EVD, FLY and VSK. The works named here and not in the references are Boris, Zenitani and Umeda, Kato and Zenitani, Zenitani and Kato, Qin, Han, Alciatore, Kiefl (pooltool), Todorov (MuJoCo), Taylor, Sedov, Mack, Selby, Dohnanyi, Kolmogorov, van Noije and Ernst, and Enskog. The section is fifteen long passages with no headings. | List them; four headings: contact and the engines, breaking, a gas of discs, from one standpoint. |

## The passages, as they would stand

**Row 1.** "What is shown here is of three kinds, and each passage has its tag: exact arithmetic, measured data, and
simulations. A simulation is a toy, and what it can show is that the read's way of computing gives what a referee gives,
or what is known."

**Row 4.** "To first order, a contact multiplies an aim error by ℓ/(2r·√(1 − f²)), for two balls of radius r: ℓ the
striker's run from rest to contact, f the line's offset from the still ball's centre over 2r. For a full hit that is 2^L
− 1, L = log₂(1/(h + v)) the doublings the pair started from touching: about L digits spent once L is 2 or more, none at
L = 1, and digits gained below. In twelve scattered layouts the medians were about 3 digits at the first contact and 1.5
to 2.2 at each after, so that an error of a tenth of a degree is past half a pocket by the third; inside a rack contacts
gain digits. A first run lost its two predictions, 92 of 180 contacts and 19 of 60 chains keeping to the formula,
because the engine found its contacts a tick late, already overlapping. With contact found at h + v = 1 all 180 and all
60 do (POL runs 8 and 9)."

**Row 13.** "In a vacuum a cannonball's shape is its launch slope's alone, and v₀ and g give only its size, v₀²/g
[exact]. With drag that goes as the square of the speed, in even air over flat ground, the shape hangs on the launch
slope and on β = v₀²/(gℓ), ℓ the drag's own length, as the dimensions require. The best slope falls below the corner, as
1 − 0.210·β for a small β; a first try at that figure was killed by its own steps [simulation]. A real flight is written
by many things at once, and one read of its path cannot tell them apart; pool is the clean case. That is a reading, and
no run tried it."

**Row 18.** "In all three, contact is the share test, or that test multiplied out. The only angle in MuJoCo's step is a
turn written as one. Pooltool also skips pairs by an angle, the same test in content, which killed the prediction that
there would be none. Ours has no angle in a step."

**Row 20.** "Dimensional analysis is the classical form of this. With one base unit its groups are a read's directions;
with two, as here, they need not be (§1.2)."

**Row 26.** "The yield needs three amounts carried in, a length, a clock and the air's density, and a choice of the
air's heat ratio. A length wrong by k costs k⁵, and a clock wrong by k costs k²."

**Row 29.** "For one cut, another sample of the belt would give nearly the same median and not the same mean, which the
largest bodies carry (R1605, R1609). The median itself is the cut's: above 10 km it is a body of 13.6."

**Row 31.** "After one charge the slopes over 0.44 to 1 R were −3.50 and −3.65 for the two draws, and the prediction
that they would differ by 0.3 was killed. Each is known to about 0.2, so the run could not have told a smaller
difference. In the floor's band, below, the draw does matter, by 0.40, as foretold. What sets the tail was not tried."

**Row 36.** "Against the plain (1 − e²)/2 the engine's gas falls short by 1.7 to 2.4% at e = 0.9, over all its runs.
Nakanishi (2003) found about 2% at twice the filling, and put it to how colliding discs' velocities go together, by
shuffling them. The sign and the size agree. The cause given there was not tested here."

**Row 43.** "Beyond a window of discs round the standpoint the gas is held as totals in cells that grow with distance
(POL runs 11 to 15). At rest with itself, in a world of 13,581 discs, the window's density, warmth and contacts are
within 0.3% of a referee that computes every disc, and for a world 256 times larger the work is the same within 2%. Its
count swings 12% less than the referee's, and just after a pan it is 3.5% thin. Four versions were killed before this
one. A pulse coming toward the standpoint was lost by it (runs 16 to 18, killed). The reading drawn, not tested: what
travels toward a standpoint has to be held at its own size until it arrives."

## Seen on the way, outside these lines

- §13's table gives a contact's mass ratio as (h/v)³ where §10 has (v/h)³ (3629). They are the two balls', one the other
  turned over; each should say whose.
- `runs/vsk/sweep.py`'s heading and VSK's plan have ρ = 0.4 too. The plan wants a dated note, and its predictions stay
  as written.
- HAF's plan ends by saying that the cause agrees, as the paper does. It wants a dated note with row 36.
- "The scale test" is named at 2855 and in §12.1. It is the change of units of R1902, which waits for the reading of
  §12.

## Set aside

- That "it took four pieces of physics with no new top" wants the four counted. They are four: the cushion, squirt, the
  cloth's slope and the pockets.
- That the marbles' later runs lost predictions too (MRB, P9, P11 and P13). They are of heaps, which this section does
  not tell.
- That the program's stop still had a cap of 2,700 frames. It is a limit of the check and touched no shot.

## Read and found to stand

Worked again: the aim's formula, struck by hand at four geometries, and the full hit's form [1]; the corner's two values
[2]; Froude's twofold [4]; the Boris step with −t, its speed and its lag to 0.15% [5]; Taylor's slopes, 18.12 kt and the
shares under 21 and 24.8 [6]; b = 0.53 [7]; the loss a contact, (1 − e²)/3 for spheres and (1 − e²)/2 for discs, and
Nakanishi's 2% [8]; the noise's evenness in its angle [9]; the lattice's 1.1% [16]. Against the plans and outputs, by me
or by one of the two readers: PEX's 35 and none, and Han's cushion; PTA's and MJA's twenty shots; CAS's 118, 40%, 1.7%
and 42%; HAF's exponents, a₂ and halved tick; EOS's figures at the densest; EVD's 21 million contacts and its verdicts;
POL's figures apart from the rows above; CFH's 0.25%; VSK's one step, its count of steps and its exponents. R1774's
wording is kept.

Not checked: the works cited, which were not opened for this reading; pooltool's and MuJoCo's own source, taken from the
plans; the belt's data file, which is not kept here; whether the Boris step as slopes composed is in print; and no
simulation was run again.

## What was done

28 December 2026 (Tom, asked whether to make the 50 repairs: "yes, make the 50 repairs to section 10"). All 50, the
section written through again under four headings. It is longer by more than half, nearly all of it conditions and
killed predictions that were not told. Where the text went another way than the row, or further:

- Row 9: ENG's five are told each by what it said, and the fifth is that resolving pairs together would change no
  unchained shot by a bit.
- Row 15: the clause is cut, and R1774 keeps the rest.
- Row 28: the median is 13.6 km from the run's own 2,505.8 km³.
- Row 49: φ is every filling, η the flock's noise alone, w the cushion's ratio, λ the drag's length, ℓ the striker's
  run.
- Row 50: 15 references are added. Each was looked up, 11 in a catalogue of publications; Boris 1970, Kolmogorov 1941,
  Sedov 1959 and the first page of Selby et al. are partly from the plans or a review. None was opened for this but
  Taylor's second paper, whose table the run had checked against a scan. Mack, Enskog and Alciatore are named without a
  reference.
- Outside the lines: §13's row on a contact says whose mass ratio (h/v)³ is. VSK's and HAF's plans have a dated note
  each, and the heading of `runs/vsk/sweep.py` is put right. "The scale test" is gone from this section.
