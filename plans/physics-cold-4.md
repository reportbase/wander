# *Reads and Writes in Physics*, read cold: section 6.4.1

27 December 2026 (Tom, asked whether to read it next: "yes, read section 6.4.1 cold").
`papers/reads-and-writes-physics.md` as it stood at 58372507, lines 1051 to 1225: the opening of §6.4, a pull on the
same stage, and §6.4.1, write geometry and the read–write cycle. The opening and §1 to §6.3 were read before
(`plans/physics-cold-1.md` to `plans/physics-cold-3.md`), and §6.4.2 on is to follow. A Claude that had not seen the
work read these pages, with what they lean on elsewhere in the paper. I read them too, and neither saw the other's
list first. Each point below was then checked in the paper, in the rulings, in the run's own plan, or by calculation
(`runs/physics-cold/fourth.py`, its parts named in brackets). Line numbers are the paper's as it stood. There are 41
repairs. One of them, row 7, changes the words of a ruling (R1576), and its wording is offered below for Tom to rule
on; the others are settled by the paper, by a ruling already there, or by calculation. Nothing in the paper was
changed by the reading. The repairs were made the same day, below.

**In short.** The formulas hold: each was worked again and is right. What is wrong is mostly what is said of them.
Three matter most. The part ends by saying that of the ways to read a pull "only the present read, Newton's, passes"
on the binary pulsars; Newton's pull gives an orbit no decay at all, and the double pulsar's decay is measured to one
part in 16,000. It says that a fixed tick turns an orbit's axis by 1.4·10⁻³ rad an orbit; the run divided a wrapped
angle by the orbits, and the turn is 2.4·10⁻², backward. And it says that the energy's error, in the cycle it
describes, shrinks as the step squared; that is so where the write is taken in two halves, as it was in the run, and
not of the cycle as it is described.

## What was done

27 December 2026 (Tom, asked whether to make them and record the wording as a ruling: "yes"). All 41 are made as
listed below, with these differences, and the wording is R1908 (R1907 was taken meanwhile).

- Rows 1 and 41: the decay by general relativity's late field is told in §13.4 (GWR), and the text points there, not
  to §6.4.2. TCK's first run is named with its third, since it is the first that excludes the late read, on the
  planets' orbits.
- Row 7: Newtonian cosmology is not named, since what the paper had it do was wrong and nothing leans on it. A cell's
  size is w and its distance ℓ, and p is how far the ball's centre lies off, so that s, D and c keep one meaning each.
- Row 10: the corner that stays where the column is alike in every direction is told under "A write is read with its
  faces cancelled", with the flat sheet, and not in the one telling of row 39.
- Row 21: "back to back" is said in the opening and once more where a pull is told from a look.
- Rows 35 and 38: the figure-eight is no longer named in §6.4.1, and §12.2 says what it is, with the paper cited.
- Row 36: the archive's file is the longer account and not the record run by run, which its own first lines leave to
  the runs file's §1. That part is no longer in the runs file, so the text says that each run's plan is its record.
  The two pointers seen on the way (lines 1613 and 3790) are put right the same way.
- Row 38: ORB is not added to "Code and data", its one use having gone with row 12. The figures for Mercury are from
  Iorio's table (arXiv:1612.03783), as TCK has them, which the two Fienga entries say. The second of them is given by
  its arXiv number (1601.00947), its volume being of 2017.

The lines of "Seen on the way" are put right too: *Reads and Writes* §11, §13 and §15, with claim C15.2 and a change
note; `plans/clk-plan.md`, a dated note under L1; essay 38; and SPN's R1506 and R1576, each with a line pointing here.
Checked: every figure in the section before and after, so that the only ones gone are 1.4·10⁻³ and "0.11 in 6283",
said now as a share of the time, and what the two checks taken out had given (the quadrature's, and the points thrown
at random); every ruling named before is still named but R900 and R1048; the map and the claims page. `npm test` was
not run, since no page is touched.

## The wording offered

For row 7, refining R1576, whose line now is "distance alone culls a pull only over a sheet or round a bounded
cluster":

> Distance alone culls a pull round a bounded cluster, and over a sheet only the part of it square to the sheet. The
> sum of the magnitudes over a sheet grows without end, slowly, as the logarithm of how far it reaches.

## Repairs: said as so, and not so as it stands (19)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1222 to 1223 | "So only the present read, Newton's, passes." By itself it fails: it gives no decay, and the measured one, −1.24775·10⁻¹², is 15,794 of its errors from none [4]. The run's allowance is for a decay beyond general relativity's. Lines 1404 to 1405 have the same pulsar rejecting "the sum at the moment by 17.8σ". R1506 marks the sentence "Claude's reading, not ruled". And a third aim, with the acceleration carried too, was tried and excluded, and is not told. | As drafted below. |
| 2 | 1209 | "A fixed tick turns it 1.4·10⁻³ rad an orbit." The run took the axis's last angle, which is known only to a whole turn, and divided it by 1,000 orbits. Followed all the way, the axis turned −23.77 rad, −2.4·10⁻² an orbit, backward [13]. The paper's own C(e), eleven lines on, says −4.0·10⁻² to first order, and the two close up as the steps get finer. That there were 400 steps an orbit is not said. | As drafted below. |
| 3 | 1199 to 1200 | "The energy wanders in a band (no drift over 10⁴ orbits, shrinking as the step squared)." The cycle described reads, writes the whole step, and reads again. Its band shrinks as the step; as the square, only where each read stands between two half writes, which is the cycle that was run [1]. The two are one cycle met at different moments, so the turn goes as the square in both. And the band is there for fine steps only: at e = ½ with ten steps an orbit the body is thrown out [2]. | As drafted below. |
| 4 | 1199, 1215 to 1216, 1221, against 1208 to 1211 | "What no finite cycle keeps the limit adds", "closed only in the limit", "any tick". Nine lines on, a finite cycle keeps both the energy and the ellipse, the one stepped by the orbit's own clock. It does so with ten steps an orbit [14]. What is left over belongs to a tick even in seconds. And an orbit that "closes turned" does not close. | "an even tick" at each; as drafted below. |
| 5 | 1217 to 1218 | "Reads aimed where the partner is carried are third order." The angular momentum is; the momentum, for unequal masses, is second [16], as 2685 to 2687 have it. And 4π(μ/M)(v/c) is a share of the angular momentum near a circle, not an amount of it [12]. | As drafted below. |
| 6 | 1219 to 1222 | The bounds leave out what they rest on. They are at one error, where the aimed read beside them is judged at three, and at three errors they are 4.1 s and 0.089 s [5]. They are for the leapfrog's even tick. They bound what is left beyond general relativity's advance. And they use the older of the run's two tables, the newer giving 4.5 s. "Regresses C(e)·…" with C never above nought says backward twice. | As drafted below. |
| 7 | 1087 to 1092 | The sheet and the filled space are totalled by two rules. 2πGσ(1 − d/√(d² + R²)) is the part of the pull square to the sheet; space is totalled by magnitudes. By magnitudes the sheet has no limit either, πGσ·ln(1 + R²/d²) [15]. So over a sheet it is not distance alone that culls: the direction of each piece's pull does it too. And "the rest falling off as d/R" is what lies past R. | "Over a sheet d away the part of the pull square to it totals: …, half of it within √3·d and what lies past R falling off as d/R. The magnitudes there grow without end, as ln R." With the wording above. |
| 8 | 1095 to 1096 | "Opposite directions cancel only under that last choice", a ball centred on the place. They cancel in any region that is alike on both sides of the place: a box 6 by 2 by 1 centred there pulls nothing [8]. | "and nothing for a region the same on both sides of the place, such as a ball centred on it". |
| 9 | 1172 | "Direction comes back only by taking a facing, through the sign of F(n) − F(−n)." The pull is three numbers, as 1118 and 1167 say, and three numbers have a direction already: a plumb line hangs along it. F and n are not said. | "A direction faced gives the pull's part along it, the difference of its two halves (FCL run 6). The pull's own direction needs none: it is in the three numbers." |
| 10 | 1168 to 1170 | "With no face there is no complementary pair … and no median at 1." So of a flat sheet, whose column grows toward its rim. Where the column is alike in every direction, a round patch of radius a at a distance d pulls by π/(1 + s²), s = d/a, with the half at s = 1 and the exchange, and nothing is faced [17] (GRV V7). | "A flat sheet's pull loses the corner, its column growing toward the rim; where the column is alike in every direction the pull keeps it (GRV V7)." |
| 11 | 1112 to 1114 | A point mass's pull is even "because the same total crosses every surface round it". A push of (1 + cos)/r² has the same total through every ball round it, and nothing behind [7]. It is even because nothing about a point prefers a direction; the total gives the 1/d². And "light or sound from a point is the same" where it is sent alike every way. | "a point mass's pull because nothing about a point prefers a direction; that its total is kept, and the count of dimensions, are physics". |
| 12 | 1122 to 1124 | "An orbit's anomaly" falls as the Cauchy, "a play painting evenly about a point". It does so of the direction from the focus only if the eccentric anomaly is even, and nothing in an orbit is even in that. ORB found that the direction's law in time fits none of the family, 5% to 129% off. | Take the example out. |
| 13 | 1155 to 1157 | D = π(R/d)² is "the cosine-weighted share a ball fills". That is a solid angle; the share is (R/d)². "The read's own cosine weight" is the receiver's (§6.1, §6.2). And "a cube's not", of the light as well as the pull: a cube evenly bright gives B·D at every distance, with its own D, and it is only the pull over D that moves [6]. | "D = π(R/d)², the solid angle a ball fills, each direction counted by the receiver's cosine"; "a cube's light is B times its own D too, B the brightness, and its pull is no fixed amount times D". |
| 14 | 1161 | Gρ(4R/3)/B "is a mass-to-light ratio". It is 4πG times one [10]. | "is 4πG times its mass-to-light ratio". |
| 15 | 1095 to 1098 | The swindle is Jeans's, who asked when an even gas gathers. Newtonian cosmology keeps the pull, (4π/3)Gρr about any place taken as the middle. And Barnes and Hut put a cell's mass at its centre of mass, not "at its centre". | "Jeans, asking when an even gas gathers, set the even background aside, his 'swindle'"; "at its centre of mass". |
| 16 | 1202 to 1203 | "For one oscillator the finite cycle is an exact turn with cos φ = 1 − (ωh)²/2, a fraction." While ωh is under 2 [3], and a fraction where (ωh)² is one. | As drafted below. |
| 17 | 1126 | "One standpoint has from a pull only M/d²." GM/d², and a direction. | "only GM/d² and a direction". |
| 18 | 1138 to 1144 | An even spread lands "as the (D − 1)-dimensional Cauchy ½·c_D·…": as half of it, the other half going the other way [11]. "In any number of thumbs" is in any number of dimensions. "Per thumb the corner is at 1 in every dimension" is along one line across. | "as half the (D − 1)-dimensional Cauchy"; "in any number of dimensions"; "along one line across". |
| 19 | 1099 to 1101; 1224 | Two marks. "[exact …]" stands on a throw of points at random, which no plan or script here has, and whose noise has no standard error [9]; the ball centred to one side is Newton's theorem and needs no throw. "[exact: RWC runs 3–4]" is in float64. | "[exact: the shell theorem; the sheet's total, `runs/physics-cold/fourth.py`]"; "[float64: RWC runs 3–4]". |

**Rows 2, 3, 4, 16 and the second half of 30, drafted**, for lines 1195 to 1211:

> Gravity plays that cycle, read, write, read, write, at its limit (R1318). At each body's place the pull of the
> others' current writes is read, and only the body's velocity changes by it, along the lines to its sources. Then
> comes the write, the body put down a step along its own velocity, and the pull is read again. This is Hamiltonian
> splitting, a symplectic integrator's step, and each finite cycle is a law of its own. At every step size it keeps
> momentum and angular momentum exactly, the kicks being equal and opposite along the lines between bodies. With an
> even tick h two things are left over. The energy stays in a band while the steps are fine, and the band shrinks as
> h, or as h² where each read stands between two half writes; that second cycle was run for 10⁴ orbits with no
> drift. And the ellipse turns, by an angle an orbit that goes as h², so it does not close. Newton's closed ellipse
> is the limit (R807, R1239), as e^(iπ) = −1 is the limit of (1 + iπ/n)ⁿ. For one oscillator of rate ω the finite
> cycle is an exact turn while ωh < 2, by an angle φ with cos φ = 1 − (ωh)²/2, a fraction where (ωh)² is one.
> Read-then-write and write-then-read are one cycle begun half a cycle apart, exactly, so no first term can be
> observed inside it. The cycle keeps its form when the world is made larger and its times are not (lengths × k,
> masses × k³, velocities × k, the tick as it was). Not shown: that the world steps. [float64: RWC runs 1–2]
>
> The ellipse can be kept short of the limit. Stepped by the orbit's own clock (the logarithmic Hamiltonian; Mikkola
> and Tanikawa 1999, Preto and Tremaine 1999), an orbit of eccentricity 0.88 keeps its energy and its shape to
> rounding: at 400 steps an orbit its pericentre turned 10⁻¹⁴ rad in 1,000 orbits, where an even tick of as many
> steps turns it back by 2.4·10⁻² rad every orbit. A tick set naively by the place drifts in energy. The orbit's
> clock parts from the seconds' by 1.8·10⁻⁵ of the time: the clock that keeps the shape is not the one that counts
> seconds. [float64: CLK]

**Rows 1, 5, 6, 26 and 41, drafted**, for lines 1213 to 1224:

> *Reads and Writes* keeps as a separate hypothesis that the world is such cycles (R1320, R1484, R1745): one
> read–write cycle on one stage, played two ways (dynamics with no single face, faced observation), continuous laws
> their limit for a write that adds an amount (a write that keeps a slot has another limit; ZNO, *Reads and Writes*
> §15). The cycle has no tick (R1877), so what data give is a limit on any even tick that a law of motion might be
> given. On measured orbits (TCK) a leapfrog's tick h turns the periapsis by C(e)·(2πh/P)² an orbit, P the period, e
> the eccentricity and C(e) = (π/8)(1/γ⁴ − 5/γ⁶), γ² = 1 − e², which is under nought at every e: backward. What is
> left of the measured advance beyond general relativity's, at one error, puts h under 3.1·10⁻⁷ of Mercury's orbit
> (2.4 s by the ephemeris INPOP10a, 4.5 s by INPOP15a) and under 0.051 s for the double pulsar.
>
> Where the pull is read from is held by data too (RWC run 3, TCK run 3; told in full in §12.2). Read from the place
> the partner had a light-time ago, it adds 4π(μ/M)(v/c) of itself to the angular momentum every orbit near a
> circle, μ the reduced mass, M the whole mass and v the relative speed (Laplace 1805), and that is excluded. Read
> from where the partner's velocity would have carried it, it lengthens the period by π(4μ/M)(v/c)³ of itself an
> orbit, 1.2·10⁸ times what the double pulsar leaves beyond general relativity's decay; with the partner's
> acceleration carried too, 6·10⁷ times, the other way. Of the reads tried only the present one adds nothing there,
> and it does not pass by itself: it is Newton's, which has no decay, where the pulsar's is measured to one part in
> 16,000. General relativity's late field, with its velocity terms, gives that decay (§6.4.2). The nearest precedent
> for the hypothesis is Whitehead (1929). [float64: RWC runs 3–4; data: TCK]

## Repairs: one line against another, or against a ruling (14)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 20 | 1117 to 1118 | A look takes "the radiance of that first surface" and "no amount". Radiance is an amount by §1.2's test, and 1146 has light "carrying an amount". What has none is the directions. | "a look the first thing met, once, with no distance, and with light that surface's radiance, an amount, as its paint". |
| 21 | 1056, 1127 to 1129, 1165, 1178 | "A read at every place, its payload summed"; "a read focused on its place rather than a direction … a faceless sum"; "its read is focused on its place", with the ruling against it at the end of the same line. A pull at a place is the reads of two vantages there, back to back (R1774), and no read is without a face (R1632). At 1176 the pull has "no vantage and no facing". | "the reads of two vantages at every place, back to back, their payloads summed", said once at 1056; at 1127 and 1165 "the pull at a place"; at 1176 "no one vantage". |
| 22 | 1062 to 1063 | The DHV has "nothing to do with write geometry". Lines 1292 to 1296 have it giving a mass "a centre, a size and a place, mass with a geometry" (R1640 to R1642). | "It is no part of write geometry, though it is what gives a mass a centre, a size and a place (§6.4.2)." |
| 23 | 1070, 1081, 1103, against 1174 to 1175 | "A write's own heat: the pull", "one write's heat", "the two heats"; and then "The heat map is the read's alone … A thing has none". | "gravity's density", R1234's words, at the three. |
| 24 | 1174 to 1179 | "The point picked is where the look falls; the read is focused there, its grain finest there." The map is centred at home, the direction faced, and the picked point is one thumb off, at the nexus (R1889). | "The read is centred on the direction faced, its grain finest there, and the point picked lies one thumb off." |
| 25 | 1103, 1106 to 1107, 1177, 1184 | "A read takes one hemisphere"; "a read's two halves add to all there is"; "one heat over the whole hemisphere in front". In space a read is home and one place across, and the hemisphere is one vantage's reads taken together (R1772). And two halves that add to all there is are a vantage's and those of the one facing the other way. | "one vantage's reads, taken together", at each; "a look and the look the other way add to all there is". |
| 26 | 1216 to 1217 | "Its one handle on data is a bound on a tick." The cycle has no tick (R1877), and the bound is a limit on one put in by a law of motion, as *Reads and Writes* §15 has it. A second handle follows in the next sentence. | As drafted above. |
| 27 | 1055, 1106, 1128, 1166, 1172, 1177 | "Facing" for the direction faced. A facing is now a member (R1744), and the direction is the orientation, in one of its two senses (R1897). | "direction faced", and at 1055 "facing no one way". |
| 28 | 1093 to 1095, 1099, 1116 | "The taker" three times, "why gravity takes as it does", "what each takes". The word was retired (R1632). | "the place"; "why gravity pulls as it does"; "what each has". |
| 29 | 1059 to 1060, against 1072 | "A plumb line, a bent ray, a gradiometer: each is a body whose own pull is read." A ray is no body, and light "is no write" twelve lines on. "Whose own pull" reads as the pull it makes. | "A plumb line, a bent ray, a gradiometer: by each the pull on it is read." |
| 30 | 1079 to 1080; 1204 to 1205 | "Under the first the weight keeps its form at every size." The first test is now a change of units (R1902), and what the sentence does is make the world larger. "The scale test", of the cycle, is that too, with the tick left as it was, which is not said. | "Under the first, a change of units, the weight does not move, and the pull's number does." The second as drafted above. |
| 31 | 1138 to 1145, against 1149 to 1152 | "The inverse square is [the Cauchy's] height in space", and then "the geometry does not supply it". Both are so, of two things, and which is meant is not said. | "That an even spread thins so is geometry; that a pull is such a spread is given." Once, at 1147. |
| 32 | 1185 | "A leaf turned to the light grows", a living thing taken as an example of a write (R1747). | Take it out. |
| 33 | 1131, 1133 to 1134, 1191 to 1193, 1214 | A paper's own history, and instructions to its writers, in its body (R1235, R1489): "killed by my guess"; "Say that …, never that gravity uses the Cauchy"; "Claude's precisions, not ruled"; "two cycles until R1632". | The two statements stay, the instructing goes: "A pull read at a place, laid on a plane, has the stage's form." The third "[reading]". The fourth out. The first by row 37. |

## Repairs: cannot be followed as they stand (5)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 34 | throughout | Letters. D is a cell's distance (1097), the number of dimensions (1139) and a solid angle (1155). h is a height (1079, where d was that height five lines before) and the step (1203, 1220). G is Newton's constant and √(1 − e²) (1221). c is how far a ball's centre lies off, the speed of light and c_D; e the eccentricity and 2.718…; s a slope and a cell's size. Never said: k at 1079, ρ and R at 1157, B, μ, M, v and P. | The opening angle's distance ℓ; the solid angle D₀; the ripple e^(−kd), k its wave number; γ for √(1 − e²); the rest said where first met. |
| 35 | 1058, 1111 to 1112, 1129 to 1130, 1191 to 1193, 1210, 1219 | "The circle's equation divided by its length"; "a law of gravity is one …, by its way"; "R900's read, keep, read, keep"; "R1048's temporary writes"; "0.11 in 6283", which is 1,000 orbits with GM and a set to 1; "the figure-eight", three equal bodies chasing one another round one path. None can be followed from the page. | Out, or said: a² + b² = 1 divided by its length; "a synthesis, over every place at once"; the clock as a share of the time, as drafted above; the figure-eight with Chenciner and Montgomery (2000). |
| 36 | 1053, 1062, 1065 to 1066 | *Reads and Writes* §13 no longer has the three layers. "The run-by-run record is in `papers/reads-and-writes-runs.md`, §1": that file now starts at §73 and has nothing of gravity in it; the record is `papers/archive/rw/rw-gravity-record.md`. That this is where a reading of gravity "most often" goes wrong rests on one case, DEN. | Cite R1313 and R1314 alone; the archive's file; "a reading of gravity can go wrong here with every number right". |
| 37 | 1131, 1163, 1205 to 1206, 1211, 1224 | Failures not told, which §1.4 asks for. In RWC six predictions of the first two runs, the turn's order among them, first got with a sign wrong, and four of the last two; in TCK a clause of the bound's scaling, one at high eccentricity, and that an aim carrying the acceleration would gain an order; in CLK the energy, 1.02·10⁻¹² against 10⁻¹²; in CLM two, by the quadrature. GRV's is told without what was found: 12 of a cube shell's 40 opposite pairs differ, and not half. | A sentence at each mark. |
| 38 | 1062, 1095 to 1101, 1159, 1224 | Cited or leant on and not in the list: Newton 1687, Seeliger 1895, Jeans 1902, Whitehead 1929, Barnes and Hut 1986, Chenciner and Montgomery 2000, and Fienga and others 2011 and 2016 for Mercury. In the list and not cited where they are used: Laplace, Mikkola and Tanikawa, Preto and Tremaine. DEN, ZNO and ORB are not in "Code and data". | Add and cite. |

## Repairs: told more than once (3)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 39 | 1103 to 1107, 1115 to 1120, 1127 to 1129, 1165 to 1172, 1174 to 1180 | That a pull is not a look, five times, and again in §6.4.2's table, which calls itself "the one place the three are set apart" (R1489). | Once, at 1103, with the table pointed to. What is only in the others (the front for a look and the depth for a pull; rows 9 and 10) goes there. |
| 40 | 1073 to 1076, 1113 to 1114, 1138 to 1141; §6.1 | A point's pull on a plane as 2πGM times the Cauchy, twice; the inverse square as its height, three times. | At 1073 and 1139. |
| 41 | 1217 to 1223, and 2680 to 2691 | The late reads, here in brief with the slip of row 5, and in §12.2 in full and right. | The short form as drafted above, pointing there. |

## Seen on the way, outside these lines

- *Reads and Writes* has row 1's sentence in §15 ("The tick's bound", 5291) and in the claims' C15.2; row 2's figure
  at 4731; and row 7's in §13 (5008). They go with those rows when they are made, with a change note.
- `plans/clk-plan.md` has row 2's figure under L1, and wants a dated note. Its verdict stands: what was foretold was
  that the axis turns "by a nonzero amount each orbit". L2's angle did not pass a whole turn and is right.
- `papers/essays/38-the-pull-and-the-carried-sum.md`, line 173, has row 7's sentence.
- Lines 1613 and 3790 point to `papers/reads-and-writes-runs.md` for a record that is no longer there, as row 36 has
  it.

## Set aside

- The reader would have only the present read's sentence put right. The decay is the thing left out, so the draft
  gives it, with where it is told.
- The reader's own throw of 400,000 points agreed with the ball off centre, as the paper's did. Neither is a check:
  one point near the place can outweigh all the rest [9].
- Whether "heat" should go from these pages. It may stay in this paper (R1726), and row 23 asks only that a thing not
  be given one.
- That the part has more rulings named in it than a reader can use, 74 in 175 lines. They are how it is kept, and no
  rule is broken by them.

## Read and found to stand

Worked again by the reader or by me: the point mass as 2πGM times the two-dimensional Cauchy, half through any plane,
half of that within √3·d, and the height at the foot; the sheet's pull square to it, and its ripple; a shell of filled
space, 4πGρ·dr; the ball off centre, 8.4 and 12.6; inside a ball and out; c_D, and the shares and their exchange at D
= 3 only; the ball's B·D and Gρ(4R/3)·D; the cube's 76%; the shell theorems and which is which, and that the outside
one alone would allow a pull growing as r; momentum and angular momentum at every step; that the turn an orbit goes as
the step squared; read-then-write and write-then-read as one cycle; k, k³ and k; C(e); 3.1·10⁻⁷, 2.4 s and 0.051 s;
the aimed read's 1.2·10⁸; Laplace's 4π(μ/M)(v/c); the orbit's own clock, its 10⁻¹⁴ and its 0.11; and what is said of
GRV, FCL, COS, LGS, CLM, CDW and ISD against their plans.

## Not checked

No paper cited was opened. The details of Seeliger, Jeans, Barnes and Hut, and Chenciner and Montgomery are from
Crossref. What Jeans, Newtonian cosmology and Barnes and Hut do (row 15) is from general knowledge. The values for
Mercury and the pulsars are as TCK's plan has them. The late-read runs were not run again: their figures are the
plans'. `npm test` was not run, since no page is touched.