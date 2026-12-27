# *Reads and Writes in Physics*, read cold: section 6.4.2

27 December 2026 (Tom, asked whether to read it next: "yes"). `papers/reads-and-writes-physics.md` as it stood at
51802db5, lines 1245 to 1470: §6.4.2, read geometry reading gravity, and the two densities. The opening and §1 to §6.4.1
were read before (`plans/physics-cold-1.md` to `plans/physics-cold-4.md`), and §6.4.3 on is to follow. A Claude that had
not seen the work read these pages too, with what they lean on. My list was made first and was not shown to it. Late in
its reading it came on the end of my check script's output, and it says which of its points it had before that; one it
took from there. Each point below was then checked in the paper, in the rulings, in the run's own plan, or by
calculation (`runs/physics-cold/fifth.py`, its parts named in brackets). Line numbers are the paper's as it stood. There
are 49 repairs. None changes the words of a ruling. Nothing in the paper was changed by the reading. The repairs were
made the same day, below.

**In short.** The figures hold: each was worked again and is right, and so are the runs' verdicts. What is wrong is
what some of them are said to show, and conditions that have been dropped. Three matter most. The section says that
the double pulsar shows a payload to be "summed as it arrives, not as a world held at one moment". It does not: the
same motion comes out, exactly, with every sum taken at one moment, in other coordinates of general relativity (row
21). It says that Cassini's link chooses the tensor paint over two paints of mass alone; for a mass at rest the paint
is the same in all three, and what is chosen is the rule from the sum to the metric (row 17). And it says that a
ball's radius comes from two strengths inside it, which give nothing of the radius; it takes one inside and one
outside (row 1).

## What was done

27 December 2026 (Tom, asked whether to make them, with the cut in §13.4: "yes"). All 49 are made as listed below, with
these differences.

- Row 10: the row is named "Making the world k times larger", and its cell reads "the pull × k at one density, × 1/k²
  with the masses kept".
- Row 15: that the median is off by more or by less as the matter lies nearer or deeper is said in words. The three
  figures, 93%, 50% and 21%, are left to `runs/physics-cold/fifth.txt`.
- Rows 20 and 49: the pulsars' measured decay is out of §6.4.2, which points to §13.4, and is there said to be of the
  leading order's.
- Row 24: spin 1 is cancelled "by all but the pair, four being the fewest that do it", and spin 2 by the icosahedron and
  the dodecahedron alone.
- Row 27: the column is "a look's density", as drafted, and the π/2 in its total's row is said to be the relation
  space's, since a read is given no such number (R1603).
- Row 38: in the passage on one Cauchy reading another the vantage's height is d and the feet x₁ and x₂; the orbit's
  6πM/(a(1 − e²)) is 6πM/p, p its semi-latus rectum; the reader's speed is v, and β is left to the relativity parameter.
- Row 44: the root of h over v is out, and the light-cone's two shares are named in words. §13.2's table still has it.
- Row 46: Eötvös's entry is the paper of 1922 with Pekár and Fekete. It and Holtsmark's were found on Crossref and not
  opened, and the entries say so.
- Row 47: §13.4's passage, which was one paragraph, is five. The first says what the two routes need and points to
  §6.4.2 for the figures. The others keep what is told nowhere else, the three runs that go one hemisphere at a time
  (PSL, GWR, TWP). Tom's words at its head are out, by the rule of row 32.
- Row 48: §6.4.1 no longer speaks of the "different reasons" of the two densities, which §6.4.2 has stopped giving.

The lines of "Seen on the way" are put right too: two rows of §13.2's table; *Reads and Writes* §13, with a change note;
essays 6 and 33; and a dated note in `plans/twb-plan.md`, `plans/twp-plan.md`, `plans/crc-plan.md` and
`plans/frs-plan.md`. So are two lines of `papers/physics.md`, the older notes, which had rows 1 and 15 in the same
words. "Code and data" has the ten plans of §6.4.2 it lacked. Left for the reading of §13: "every facing" and "the delay
of arrival" in the table's other rows.

Checked: every ruling and every citation named before is still named in the two passages, and the only figures gone are
those of the rows above and the ones §13.4 now points to; the map and the claims page. `npm test` was not run, since no
page is touched.

## Repairs: said as so, and not so as it stands (26)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 1 | 1255 to 1256 | A ball's radius is what "a ratio of pull strengths inside it gives". Inside an even ball the pull goes as the distance from the centre, so two strengths there give only how far the two places are from it, at every radius [2]. It takes one strength inside and one outside, as GDI had it, and a ball that is even. | As drafted below. |
| 2 | 1253 to 1255 | "Two pulls cancel where the distances' ratio is the root of the masses'." Only at the one place on the line between the two. Anywhere else with that ratio the pulls are as strong and do not cancel; on the line outside the two they add [1]. It is of two masses at rest. That directions at four places give both was found by least squares in floating point, in twenty made cases of twenty, no second answer found, and the mark is [exact]. | As drafted below, with the mark split. |
| 3 | 1247 to 1251 | "Only the column inside the impact radius bends it." So where the column is alike all round the line of sight; half a ring outside it bends the ray too [16]. The two images multiplying to −1, one of each pair inside the ring, is a point lens's alone: an isothermal sphere's do not, and past its ring it has one image [4]. That light is bent twice what the pull gives is not said, here or in what "the pull's law" is. | As drafted below. |
| 4 | 1258 to 1259 | "A turning pair's mass ratio and places come from six directions." Six directions of the pull as it is felt turning with the pair, the outward part in it, at six places in its plane, the orbit a circle; and the run's clause was killed in its letter, a second answer being the same pair with the names exchanged (GDI D7). | As drafted below. |
| 5 | 1259 to 1260 | "One strength in a unit gives GM." With the distance in that length's unit; in steps it gives GM over the step squared [3]. As it stands "G and a length are carried in" leaves which does what unsaid. And ℓ is a step straight toward a point mass, or a ball from outside, which is not said. | "one strength, and the distance it is met at in the same unit of length, give GM, and the mass then needs G". |
| 6 | 1268 to 1270 | "A mass at rest but accelerating is looked at, and pulled by an opposite charge, toward ½aT²." It is a look at the mass, and a charge's pull on an opposite one, that point there. A mass at rest for the moment, and the ½ and the 7/2 counted from the place it has now, are not said; nor that the pair, where nothing that accelerates the masses is left out, agrees with Einstein, Infeld and Hoffmann at six places in fractions, for a test body at rest. | As drafted below, in the abstract's words, which have it right. |
| 7 | 1270 to 1271 | "Each departure is a ratio of lengths, a·r/c²." That is the accelerating mass's alone. The even motion's are v/c and its square [6], and have no a in them. "Which scaling moves nowhere" is so of lengths and times made larger together, or of a change of units; with the times kept both move. | As drafted below. |
| 8 | 1271 to 1273 | "Never less than Shapiro's delay", of the whole, is empty, since the whole has Shapiro's in it. What the run found is that the longer path's part, ½(q − 1/q), is never less than Shapiro's, ln q [5]. q and z are not said, and the size is M(1 + z), not "the mass alone". It is a point lens's: an isothermal sphere's delay is all Shapiro's. | As drafted below. |
| 9 | 1284 to 1285 | "A medium adding an amount per length breaks it." LGS's medium takes light away, a share for every length, and it breaks light's half; gravity's stands, as §6.4.1 says. | "a medium that dims light by a share for every length breaks it for light, and not for gravity (LGS)". |
| 10 | 1301 | "The pull × k as lengths × k." At one density. With the masses kept it is × 1/k² [15], as CRC has it (C5). | "moved: with lengths × k, the pull × k at one density, × 1/k² with the masses kept". |
| 11 | 1306 to 1308 | "Gravity's over a plane … a/(2π(a² + ρ²)^(3/2))." That is one point mass's, a above or below the plane, and the part of its pull square to the plane, as a share. In the line before, "gravity's density" is another thing, the law of directions with a column on each, "never a Cauchy". | "one point mass's pull through a plane, the part square to it, as a share", in place of "gravity's". |
| 12 | 1310 to 1311 | "A plumb line or a bent ray shows the look the whole sphere's columns summed at a place." A plumb line does. A bent ray shows the pull across it summed all along its way, and twice that [16]. | "a plumb line shows the whole sphere's columns summed at one place, a bent ray the pull across it summed along its way". |
| 13 | 1317 to 1323 | s = y/L is seen from the side, level with the hand and an arm off, and y/ẏ = t/2 "from straight above". Only from the place it was let go; from half a metre higher g is in it [7]. It is no "time to contact", since the rock goes away. And "scale arm and fall together and the readings stay" is so with g the same, the clock then being slower by √k, which is not said. | As drafted below. |
| 14 | 1327 to 1330 | "A read of one against the other stays at 1." Of how far each has fallen, with no air. "The pull at a place has three roles", and the third, the body, is "in neither" of the other two and no part of the pull. | "Three things are told apart at a place"; as drafted below. |
| 15 | 1347 to 1349 | "Misses by 59%", "82%", "96%", as if of the rule. Each is one made case, and the 59% is of the part square to the plane. Straight above one mass the median is off by 93%, 50% or 21% as the mass lies a quarter, one or four of the vantage's heights down [17]. The last two are the largest single part's miss; the whole's, which is what the plan said it would give, is 100% and 109% [20]. | "in the case worked, by 59% in the part square to the plane"; "by 100%"; "by 109%". |
| 16 | 1371 to 1374 | "Its flux through any closed surface is 4π times the mass inside", and then a divergence of −4πρ and −52.640 against −4πM. The first has the other sign [9]. From 1370 on G is 1, and from 1384 c, where GM and c³ stood above, and neither is said. | "Its flux outward through any closed surface is −4π times the mass inside". "G = c = 1 from here, and the ball's density 1." |
| 17 | 1375 to 1376, 1381 to 1387 | Light's full bend "needs the paint to be the whole source and not its mass alone", and of the three paints Cassini chooses the tensor. For a mass at rest the whole source is its mass: T_00 = ρ, the rest 0 (TNS X1). The three sums are one sum, 4M/r in the time part alone, and what differs is the rule from sum to metric. Nor is the "trace-reversed field" 2M/r in every part; that is the metric, with the trace put back [21]. | "needs general relativity's rule from the sum to the metric, and not the mass in g_00 alone"; the rest as drafted below. |
| 18 | 1381 to 1382, 1389 | "Sum it the same way: each component gives ∫ T_μν/\|x − x′\| dV." Not the same way. Columns times directions give the pull, 1/\|x − x′\|². For the field each length of a column has to count by its distance [8], as TNS's plan has it, ∫dΩ∫T r dr. So here a distance is in the sum, which the pull's had been without, and that is not said. | As drafted below. |
| 19 | 1401 to 1402, 1421 | "The 6π is the orbit's full turn." The 2π in it is; the 3 is the law's [10]. §13.4's table has it right, "3M/p of a turn". | "The 2π in the 6π is the orbit's full turn", once. |
| 20 | 1426 to 1427 | The double pulsar's measured decay is "0.99998 of the predicted". Of the leading-order one, which GWR works out. Of general relativity's with its next orders it is 0.99996, 0.6 of its errors off [11]. | "0.99998 of the leading order's". |
| 21 | 1409 to 1411, 1416 to 1424; 3472 | "The payload is summed as it arrives, not as a world held at one moment, and the double pulsar rejects the sum at the moment by 17.8σ." The term for the delay belongs to the coordinates. In the standard post-Newtonian ones every sum is taken at one moment, the momentum's part is −(7/2)V_j − ½W_j and not −4V_j, and the motion is the same, exactly [19]. What the pulsar rejects is the harmonic form with one of its terms left out, which is no form of general relativity. The figure is right and the reading does not follow from it. | As drafted below, with "summed at the moment instead of on arrival" made "without the term for the delay" at each place. |
| 22 | 1434 to 1435 | Under "one hemisphere at a time": "spin faces … weigh N/2 in every direction exactly". A spin's face reaches the hemisphere behind too, down to nothing straight behind. The face that stops at its hemisphere is Lambert's, the one that leaves something over. | "A spin's face, which reaches behind it as well, …". |
| 23 | 1416 to 1418 | "The pair's motion depends on the vantage's uniform motion, and the advance is 1 − 8η/3 of it." Then the factor does too. It is the one had where the centre of mass is at rest, and so is 1 + η/6. | Say so. |
| 24 | 1449 to 1450 | "Spin 1 needs the tetrahedron, spin 2 the icosahedron." An octahedron and a cube do for spin 1. What is so is that the fewest are four and twelve, and those two are the sets of that many that do it [12]. "Cancelled by any balanced set", where a balanced set is one whose directions add to nought, is not said. | "spin 1 needs four at the least, the tetrahedron's, spin 2 twelve, the icosahedron's". |
| 25 | 1459 to 1461 | A spin would "weigh more pointing toward a source than away from it, by its whole Newtonian energy". By twice it. The plan's face makes it nothing one way and double the other, so 5.04·10⁻³ eV and 0.65 eV are what lies to each side of the mean, and turning it round costs 1.01·10⁻² eV and 1.31 eV [13]. The bounds are right, being on the part to each side. | As drafted below. |
| 26 | 1465 to 1467 | ε < 0.14 and ε < 0.94 are both at two errors, where "(2σ)" stands on the second alone, and both take a body's leftover to point at the source, which the plan says makes them rough by √3. | "both at two errors, and rough to a factor of √3". |

**Rows 1, 2, 3, 4 and 5**, lines 1247 to 1261:

> *A lens reads the column.* Light passing a mass is bent by the column along the line of sight, laid on the sky's
> plane, by the pull's law one dimension down, 1/r, and by twice what the pull across it would give: 4GM/(c²b) in all
> for a point mass, b the distance it passes at. Where the column is alike all round that line, only what lies inside
> b bends the ray, the plane's shell theorem (LNS). A point lens's ring is where its two images exchange, their places
> multiplying to −1 in its units, so one of each pair lies inside it whatever the sky (FCL run 5). What a look sees
> bent is a column's pull, carried to it as directions. [exact, at small angles: LNS, FCL]
>
> *What directions give, and what is carried in.* Directions and ratios give places and ratios of masses, never a
> mass. On the line between two masses at rest the pulls cancel where the distances' ratio is √μ, μ the masses' ratio,
> an exchange's fixed point. The pull's directions at four places, a counted step apart, gave both masses' places and
> μ in each of twenty made cases (FCL runs 3, 9). Two plumb lines give a ball's centre, never its radius. An even
> ball's radius takes two strengths, one inside it and one outside; two inside give only how far each place is from
> the centre. A point lens's two images, θ₊ and θ₋ off it, give its ring √(θ₊|θ₋|), the geometric mean of their
> distances, and place it unseen by their brightness ratio, the square of their distances' ratio; an isothermal
> sphere's ring, while it has two images, is the arithmetic mean. A pair turning about each other gives its mass ratio
> and places from six directions of the pull as it is felt turning with them, the outward part in it (GDI). A mass
> stands to its pull as V to a read: one strength, and the distance it is met at in the same unit of length, give GM,
> and the mass then needs G. Two strengths g₁ and g₂ a counted step ℓ apart, the second nearer, straight toward the
> mass, give the nearer place's distance d in steps, d/ℓ = 1/(√(g₂/g₁) − 1), gravity's own parallax with no mass in it
> (FCL run 12). [exact: FCL, GDI; float64: FCL run 9 and GDI's pair]

**Rows 6, 7, 8 and 40**, lines 1263 to 1273:

> *Where a look and a pull part.* A look and the look the other way add to all there is (an order statistic), a pull's
> halves subtract (a first moment, a sum, gravity on the paint's side; FCL runs 6, 10). A hidden body adds nothing to
> a look and its whole share to a pull. Along one direction a pull counts every length of matter alike, near or far,
> where a read's places grow longer with distance, in thumbs (FCL run 12).
>
> When the source moves the directions part. A look at a mass in even motion points where its light left it. Its pull,
> while weak, points where the mass is now, off only at the speed's square (and past c/√3 a body at rest on the line
> of motion is pushed, a known result; MVM). Take next a mass at rest for the moment and speeding up at a, its light a
> time T on the way. From the place it has now, a look at it points ½aT² along the acceleration, and so does a
> charge's pull on an opposite charge; its gravity points (7/2)aT² along. That leaves out whatever speeds the mass up.
> In an orbiting pair, where each is the other's cause and nothing is left out at the first post-Newtonian order, the
> 7/2 stays, and the whole is the Einstein–Infeld–Hoffmann equation for a test body at rest, checked at six places in
> fractions (ACC). Each departure is a ratio with no unit: v/c and its square for the even motion, a·r/c² for the mass
> speeding up, r its distance.
>
> A point lens's two images arrive apart by ½(q − 1/q) + ln q in units of 4GM(1 + z)/c³, q the ratio of their
> distances from the lens and z the lens's redshift. The first part is the longer path's, the second Shapiro's, and
> the first is never the less. So the delay's shape comes from the images' directions and its size from M(1 + z), and
> no distance is in it (LDL). [exact: MVM, ACC, LDL]

**Rows 10, 27, 28 and 29**, lines 1291 to 1303, the first two columns (the third stands but for "facing", "no one way
faced"):

| | a look's density (one vantage's reads, taken together, R1772) | gravity's density (its payload, read at a place by two vantages back to back, R1774) |
|---|---|---|
| Directions | one hemisphere, about the direction faced | every direction, both hemispheres, summed |
| Where | a standpoint, now | one place, now |
| What it weighs | nothing: a law of directions | the column along each direction, an amount |
| How the halves join | a look and the look the other way add to all there is | opposites subtract, u against −u (nothing inside an even shell) |
| Its statistic | order, and no mean: the median at the corner in each read, at √3 over the hemisphere | a first moment: a sum, with a mean |
| Its symmetry | each read's exchange s ↔ 1/s, fixed at the corner | opposite directions u ↔ −u, fixed nowhere |
| Its total | a completion: π/2 for one read, the same in every chart and named so in the angle's (R1524, R1639); 2π for the hemisphere | the directions' 4π; the pull itself comes to three numbers |
| Making the world k times larger | unmoved | the pull × k at one density, × 1/k² with the masses kept |
| Who holds it | a standpoint | no one: the matter's, at a place (R950) |
| How it is met | a read's places are laid on it (R1881) | only through a read of its effects (a plumb line, a lens) |

**Rows 13, 14, 33, 36 and 37**, lines 1317 to 1333:

> *A rock dropped from the hand* (R1241). What is observed is gravity's effects, never its summed payload. From the
> side, level with the hand and an arm L off, a rock let go is a direction going down, s = y/L = (g/2L)·t², y the fall
> and t counted in a clock's beats. One standpoint reads g/L for a beat squared, never g: make arm and fall k times
> larger, and the rock goes through the same slopes with the clock √k times slower; g in m/s² needs L and the second
> carried in. The corner s = 1 is the rock fallen one arm, the near field the fall against the arm, the far field
> (1/s) the arm against the fall. From the place where it was let go, straight above it, the rock is its breadth over
> its distance. That ratio over its rate, which for a thing coming nearer is the time to contact (§4.1), is here
> y/ẏ = t/2, with the sign turned: half the time since the release, the same for every rock, height and steady pull,
> with g, size and distance in none of it (Galileo's fall). The landing is the write: a dent, a sound, the rock at
> rest. Gravity is in the paint; what is read is g/L and t/2, never the amount g (R1197).
>
> *Two apples: the stage, the play and the occupant* (R1446). Two apples of different mass let go together, with no
> air, stay level: how far the one has fallen to how far the other stays 1. Three things are told apart at a place.
> The stage is the weight per direction … The play is the column of mass met (R1192). The occupant is the body there,
> in neither: its mass multiplies pull and inertia alike and cancels, …

**Rows 17 and 18**, lines 1381 to 1387:

> *The tensor paint and light's full bend.* Let what is met along each direction be the whole source, energy, momentum
> and stress T_μν, and sum over every direction for the field and not for the pull. Each length of a column then
> counts by its distance, ∫∫ T_μν r dr dΩ = ∫ T_μν/|x − x′| dV, where for the pull it counts alike at any. Four times
> that is linearized general relativity's field with its trace reversed, in harmonic gauge. For a mass at rest the
> source is its mass alone, ρ, and this is 4M/r in the time part and nothing else. The trace put back,
> h_00 = h_ii = 2M/r, the Schwarzschild field's weak form in isotropic coordinates, PPN γ = 1, and light passing at b
> is bent 4M/b, rational in b with no π. The same sum carried into g_00 alone, 2M/r, gives γ = 0 and 2M/b; as
> Nordström's conformally flat scalar, γ = −1 and no bend. So for a mass at rest the three differ in the rule from sum
> to metric and not in the paint, and Cassini's link chooses the rule: … general relativity's lies 0.9σ from it, the
> two others about 4 × 10⁴ and 9 × 10⁴ σ. (That the paint has to be the whole source shows when a mass moves: TWB,
> QFC.)

**Rows 21, 23 and 49**, lines 1409 to 1411 and 1416 to 1424:

> … and, in the harmonic coordinates used here, the delay of arrival: the sum taken as it arrives, expanded once in
> the delay, adds ½∂²X/∂t² of the superpotential X = ∫ρ|x − x′| dV. … Each paint is needed in this form. Without the
> momentum read there is no centre of mass of that form, so the pair's motion depends on how the vantage moves, and
> with the centre of mass at rest the advance is 1 − 8η/3 of it; without the delay's term, again no centre of mass,
> and 1 + η/6. … the variants give 5.65 (865σ off) and 17.62 (17.8σ off). … The delay's term belongs to the
> coordinates. In the standard post-Newtonian ones (Will 2014) every sum is taken at one moment, the momentum's part
> of g_0j is −(7/2)V_j − ½W_j where the harmonic has −4V_j, V_j = Σ m v_j/r and W_j = Σ m n_j(n·v)/r, and the motion
> is the same exactly. So the pulsar refuses the harmonic form with a term left out, and does not say whether a
> payload is summed as it arrives or at one moment.

**Rows 25 and 26**, lines 1459 to 1468:

> *Is the cancellation complete?* (FRS). If the pull went through the spin face of electrons and nucleons, a spin
> would weigh nothing turned one way and twice Newton's turned the other: its whole Newtonian energy to each side of
> the mean, 5.04 × 10⁻³ eV for an electron and the Sun, 0.65 eV for a nucleon and the Earth. … A leftover ε in each
> smallest thing, in random directions fixed in the body, comes to ε/√N, N the number of them, and is bounded by
> MICROSCOPE (Touboul et al. 2022) to ε < 0.14 and by the Eöt-Wash balance (Schlamminger et al. 2008) to ε < 0.94,
> both at two errors and rough to a factor of √3; below 0.1 was foretold of each, and killed. Exact cancellation is
> not excluded. [data: FRS]

## Repairs: one line against another, or against a ruling (11)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 27 | 1291 to 1303 | The table's first column is "the read's density", and half its rows are one read's and half one vantage's. One hemisphere, and front and behind adding to all there is, are a vantage's reads taken together, whose total is 2π and whose half lies within √3. The median at the corner, the exchange and the total π/2 are one read's [14] (R1772). And "it is the read", of a density, against R1881: a read is laid on the map and is not it. | The column as drafted below. |
| 28 | 1300 | The row's first cell opens "once, at the total", which tells how often something enters that is not named (it was π). "Every facing's, the whole sphere" is the directions' total, 4π, and not the pull's, which is three numbers. | As drafted below. |
| 29 | 1262 to 1263, 1288, 1291 to 1300, 1372, 1378 to 1379, 1431 to 1432 | "Facing" for the direction faced, and "in every facing". A facing is now a member (R1744), and the direction is the orientation. The reads are "faced"; that verb stays. | "direction faced", "every direction". |
| 30 | 1266 to 1267, against 1378 to 1379 | A moving mass's pull points "where it is now (off at the speed's square)", and then "at its present place", with no more said. | "at its present place, but for the speed's square"; and "a steadily moving mass's". |
| 31 | 1309 to 1311, against 1303 and 1317 | "Observing gravity is a read of its payload"; "What is observed is gravity's effects, never its summed payload itself". "Reaching one hemisphere as directions", between them, cannot be followed. | "Observing gravity is a read of its effects"; the clause out. |
| 32 | 1311 to 1313 | Tom's words quoted in a gravity passage, where R1485 has the tag and no quotation. The line is 153 characters long. | "(R1640–R1642)", and what the words say, which the sentence already has. |
| 33 | 1332; 1246 to 1251, 1277 | "The body taking the pull"; the read geometry "takes only D". "Take" was retired for a pull (R1632). | "the body there"; row 39. |
| 34 | 1443 to 1444, against 1446 to 1447 | "No face tried is quadratic"; the next line's is, spin 1's (QFC, run the same day after it). | "and the quadratic face, tried next, is not tied to it". |
| 35 | 1305, 1340, 1348, 1403 to 1404, 1425 to 1426, 1451, 1467 | The work's history in the body (R1235, R1901): "were each found in their own run"; "Claude's reading, not ruled"; "(found after the run)"; "followed (TWB, next)", "was reached later" twice; "as R1679 revised it"; "I predicted below 0.1 from each and that was killed", which §1.4 wants kept, and without the I. | "rest on"; "[reading]"; out; "(TWB, below)", "radiation reaction is §13.4's"; "(R1621, R1679)"; "below 0.1 was foretold of each, and killed". |
| 36 | 1322 to 1323 | "Lee's τ on a body falling away." τ is told in §4.1, for a thing coming nearer, and is cited there. | Point to §4.1, as drafted below. |
| 37 | 1318 to 1323 | "Counted in ticks", "g/L per tick squared", "half the ticks". The ticks are a clock's, carried by whoever reads, and are no tick of the cycle's (R1877). | "beats of a clock". |

The total's row in the draft for row 27 is by §1.4's own way of saying it, R1639 and R1772. If Tom would keep "the
read's density" as the column's name, it is the smaller repair to give both figures in the three rows and leave the
heading.

## Repairs: cannot be followed as they stand (9)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 38 | throughout | Letters. ρ is the distances' ratio (1254), the strengths' (1261), a density (1330, 1368) and a distance in the plane (1308, 1343). a is an acceleration (1268), the vantage's height (1308, 1343), a ball's radius (1371) and an orbit's half-axis (1399). D is a solid angle (1277), a distance (1371) and again (1432). v is a speed and, in one line, a share on the chord (1455). β is a relativity parameter (1395) and a speed (1436), γ a parameter (1384) and a speed's factor (1454). Never said: T and c (1269), q and z (1271), p and h, X, c and m₂, which is a place there and reads as a mass (1344 to 1346), M, r, R and U (1393), η, n and ṙ (1414), v_z, and which index is summed at 1397. | A letter each where it can be had, and each said where it is first met. |
| 39 | 1277 | "It takes only D and, for a lens, the plane's law." D is not said here; §6.4.1 now calls it D₀, the solid angle a body fills with each direction counted by the receiver's cosine. | "a body comes into it only by the solid angle it fills, D₀ above". |
| 40 | 1265 to 1266 | "Gravity's depth is laid flat, every length of matter alike, a read's by the thumb." What is laid, and on what, cannot be told from the page. | "Along one direction a pull counts every length of matter alike, near or far, where a read's places grow longer with distance, in thumbs (FCL run 12)." |
| 41 | 1281 to 1282 | "The two meet only in what each direction carries, two factors on every direction." The factors are not named. | "the direction's weight, and the column met along it". |
| 42 | 1434 to 1435 | "Lambert faces keep RAD's residue." RAD is told in §8.1, 500 lines on. | "Lambert's face, cut off at its hemisphere, leaves something over on any finite set (RAD, §8.1)". |
| 43 | 1360 to 1364 | "Fingers reading fingers reading the payload." The word is not used anywhere else in the paper, and nothing says what a finger is. What the passage has beyond the one before it is one point: no vantage can count the planes between it and the matter, or share the height out among them. | That sentence, at the end of the passage before, with R1238 and R1197. |
| 44 | 1454 to 1455 | "√((1 − v)/(1 + v)), which is √(h/v) on the boost chord, e^{−w} in the rapidity." The v of the first is the speed and the v of the second a share, and h, w and the chord are not said. | "the Doppler factor, √(h/v) with h and v now the light-cone's two shares", or out. |
| 45 | 1470 | "What the faces are [open]. What the faces are is open." One line of 572 characters, and W is not said. | "[open]" once, W said as the summed weight, and the line broken. |
| 46 | 1335, 1357, 1378 | Named with a date or a result and not in the list: Eötvös; Holtsmark 1919 and Chandrasekhar 1943. | Add. |

## Repairs: told more than once (3)

| | Where | What is wrong | Repair |
|---|---|---|---|
| 47 | 1366 to 1457, and 3458 to 3492 | GEQ, TNS, SHF, QFC, PRH and TWB, here in full and in §13.4 again with the same figures. | Here in full. §13.4 keeps what it is for, what each route needs, and points here for the figures. (A cut, so for Tom to choose.) |
| 48 | 1306 to 1309, and 1115 to 1123 | That a look's density and a point mass's on a plane have one form for one reason, evenness from a point. | In §6.4.1. Here the form, and "§6.4.1". |
| 49 | 1420, 1424; 1403 to 1404, 1425 to 1426 | The 17.8σ twice in ten lines; that radiation is told elsewhere, twice. | Once each. |

## Seen on the way, outside these lines

- §13.2's table and §13.4 repeat rows 21 (3260, 3472), 25 (3265) and 35 (3470 to 3480). They go with those rows when
  they are made.
- *Reads and Writes* §13 has the harmonic form without its delay as "summed at the moment rather than on arrival"
  (5142 to 5143), and spin 1 and spin 2 as "the tetrahedron" and "the icosahedron" (5178). Essay 6 has the ball's
  radius from "a ratio of pull strengths inside it" (490) and essay 33 the 59% as the rule's (475). They go with those
  rows, with a change note.
- `plans/twb-plan.md` has row 21's reading under P4 and in "What it shows", and `plans/twp-plan.md` leans on it. They
  want a dated note; no verdict moves, since what was foretold was that the harmonic form fails without its term, and
  it does.
- `plans/crc-plan.md` says C4 is "in |R − g|/|g|" and the script takes the largest part. The verdict stands, both
  being far over 1%. A dated note.
- `plans/frs-plan.md` says its figure for the Eöt-Wash balance was garbled in what it was read from and is worth a
  check. Checked in the paper: η = (0.3 ± 1.8) × 10⁻¹³ for beryllium and titanium, as the plan has it.

## Set aside

- The reader found the matter's shape and size its own at 1277, and given it by the DHV at 1313. Both are R1640 to
  R1642's way of saying it: the matter has them, and a vantage that holds both hemispheres is what they are told from.
  Left.
- Whether §6.4.2 should have as many as fifteen runs in it. That is Tom's to say (row 47).

## Read and found to stand

Worked again by the reader or by me: the ring as the geometric mean, its brightness ratio, and the isothermal one's
arithmetic mean; the step count 1/(√ρ − 1); the push past c/√3; the ½ and the 7/2 and Einstein, Infeld and Hoffmann's
equation; the lens's delay; the two densities composing with heights added, and the mirror in the plane; Newton's
field from columns with no inverse square put in, and 52.638; γ = 1, 0 and −1, their bends, Cassini's 0.9σ and the two
others; the one-way Shapiro delay; the field's own energy summed, β = −1/4, 17/12 and 60.89″, the four times and the
sign, −7/(8π) and −1/(8π) giving β = 1, 42.98″, 0.5σ and 16,000σ; the relative acceleration as Kidder has it, 1 − 8η/3
and 1 + η/6, 0.49σ, 865σ and 17.8σ; (1 + |s|²)^(−3/2) and its total 1; 1 + β², 1 and 1 − β² and their bends; the faces
1/(1 + t²)^(2j) and which sets cancel them; the moving lens; and FRS's 19 to 21 orders. The figures quoted from Heckel
and others 2008, Schlamminger and others 2008 and Touboul and others 2022 were looked up in the papers and are as
printed.

## Not checked

The page and equation numbers given for Kellogg, Cauchy, Peters, Henderson and Zietz, Dean, Blakely, Dampney, Kakutani
and Spitzer were not opened. Cassini's figure, the ephemerides' β and the pulsar's masses are as the runs' plans have
them. The runs were not run again: their figures are the plans', worked again where the script says so. That the
coordinates of row 21 are the standard post-Newtonian ones is from general knowledge; that the two give one motion was
worked out. `npm test` was not run, since no page is touched.
